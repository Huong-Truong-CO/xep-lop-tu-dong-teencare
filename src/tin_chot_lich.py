"""Bước sau khi chốt lịch với PH (rule STT 72, CO chốt 07/12/2026 16:22):

    chốt lịch với PH xong
    → tạo lớp Mentor 1-1 (thao tác «Xếp lớp» của hệ thống, STT 33; tạo xong là có link Meet) + lấy link Meet ngay từ lớp vừa tạo
    → xếp lớp KNS + lấy link (meeting_url buổi hợp lệ đầu, cột link_meet của SQL 01_kns_lop_trong)
    → gửi tin chốt C01 (khối 2-3 / 4-6) hoặc C02 (khối 7-9 / 10-12) với đủ link 1-1, link KNS và 3 link CLB Thể chất cố định theo khối (STT 60).

Module này KHÔNG tạo lớp, KHÔNG gửi tin, KHÔNG gọi API: chỉ đọc link (từ kết quả tạo lớp đưa vào, hoặc đọc lại DB
bằng SQL SELECT 04_link_meet_1_1_lop_moi qua runner chỉ-đọc) và dựng nháp tin. Thiếu link nào → status need_check, tin = None.
Nội dung C01/C02 lấy nguyên văn từ docs/kich_ban_nhan_tin.md (không sửa mẫu). 3 link Thể chất (+ mã GV cho C02) do người vận hành
truyền vào từ dòng «Lịch lớp thể chất» tab RULE XỬ LÝ SỐ – không lưu trong repo.
"""
import os, re, sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
DOC = os.path.join(HERE, '..', 'docs', 'kich_ban_nhan_tin.md')
THU = {1: 'thứ 2', 2: 'thứ 3', 3: 'thứ 4', 4: 'thứ 5', 5: 'thứ 6', 6: 'thứ 7', 7: 'Chủ nhật'}
KHOI_MAU = {'2-3': 'C01', '4-6': 'C01', '7-9': 'C02', '10-12': 'C02'}


def _co_link(v):
    return bool(re.fullmatch(r'https://\S+', str(v or '').strip()))


def mau_chot(ma):
    """Đọc nguyên văn khối ``` đầu tiên dưới heading ### C01 / ### C02."""
    s = open(DOC, encoding='utf-8').read()
    m = re.search(r'^### ' + re.escape(ma) + r'\n.*?^```\n(.*?)^```', s, re.S | re.M)
    if not m:
        raise ValueError(f'không tìm thấy mẫu {ma} trong docs/kich_ban_nhan_tin.md')
    return m.group(1).rstrip('\n')


def lay_link_1_1(ket_qua_tao_lop=None, *, ma_hs=None, class_group_id='', runner=None):
    """Link Meet buổi 1-1 đầu của lớp vừa tạo.
    Ưu tiên lấy thẳng từ kết quả tạo lớp (khoá 'link_meet' hoặc 'meeting_url'); không có thì đọc lại DB bằng SQL 04 (chỉ SELECT).
    Trả dict {link_meet, thu_iso, ngay, gio_bat_dau, gio_ket_thuc, _source} (thiếu → link_meet '')."""
    k = dict(ket_qua_tao_lop or {})
    link = k.get('link_meet') or k.get('meeting_url') or ''
    if _co_link(link):
        return {**k, 'link_meet': link.strip(), '_source': 'ket_qua_tao_lop'}
    if runner is None or not ma_hs:
        return {**k, 'link_meet': '', '_source': 'thieu'}
    import lay_lich_trong as L
    sql = L.render('04_link_meet_1_1_lop_moi.sql.tpl', {
        'MA_HS': L._chk(ma_hs, r'[A-Za-z0-9_\-]{2,20}', 'MA_HS'),
        'CLASS_GROUP_ID': L._chk(class_group_id or k.get('class_group_id') or '', r'([0-9a-fA-F\-]{36})?', 'CLASS_GROUP_ID')})
    rows = runner(sql) or []
    r = dict(rows[0]) if rows else {}
    if r.get('thu_iso') not in (None, ''):
        r['thu_iso'] = int(r['thu_iso'])
    return {**k, **r, 'link_meet': (r.get('link_meet') or '').strip(), '_source': 'db_doc_lai' if rows else 'thieu'}


def lop_kns_tu_slot(slot):
    """Slot KNS đã chốt (kết quả lay_lich_trong, loai KNS) → dict lịch + link cho tin chốt.
    Link = meeting_url của buổi hợp lệ đầu (cột link_meet, SQL 01_kns_lop_trong)."""
    s = slot or {}
    ngay = str(s.get('first_session_at') or '')[:10]
    thu = date.fromisoformat(ngay).isoweekday() if re.fullmatch(r'\d{4}-\d{2}-\d{2}', ngay) else None
    return {'thu_iso': thu, 'ngay': ngay, 'gio_bat_dau': s.get('start_time') or '', 'gio_ket_thuc': s.get('end_time') or '',
            'link_meet': (s.get('meeting_url') or '').strip()}


def dung_tin_chot(*, hs, ma_hs, khoi, lop_1_1, lop_kns, clb):
    """Dựng nháp tin chốt C01/C02.
    lop_1_1 / lop_kns: dict {thu_iso, ngay (YYYY-MM-DD), gio_bat_dau, gio_ket_thuc, link_meet}
    clb: list 3 dict {link, ma_gv} theo thứ tự 5h30-6h00, 6h00-6h30, 21h15-21h45 (C02 cần cả ma_gv).
    Trả {status: 'ok'|'need_check', mau, thieu: [...], tin}."""
    mau = KHOI_MAU.get(str(khoi))
    thieu = []
    if not mau:
        thieu.append('khoi')
    if not _co_link((lop_1_1 or {}).get('link_meet')):
        thieu.append('link_meet_1_1')
    if not _co_link((lop_kns or {}).get('link_meet')):
        thieu.append('link_meet_KNS')
    clb = list(clb or [])
    if len(clb) != 3 or not all(_co_link(c.get('link')) for c in clb):
        thieu.append('link_meet_clb')
    elif mau == 'C02' and not all(str(c.get('ma_gv') or '').strip() for c in clb):
        thieu.append('ma_gv_clb')
    for ten, lop in (('1_1', lop_1_1 or {}), ('KNS', lop_kns or {})):
        if not all(str(lop.get(x) or '').strip() for x in ('thu_iso', 'ngay', 'gio_bat_dau', 'gio_ket_thuc')):
            thieu.append(f'lich_{ten}')
    if thieu:
        return {'status': 'need_check', 'mau': mau, 'thieu': thieu, 'tin': None}

    def ngay(s):
        y, m, d = s.split('-'); return f'{d}/{m}/{y}'
    t = mau_chot(mau)
    vals = {'HS': hs, 'ma_HS': ma_hs}
    for ten, lop in (('KNS', lop_kns), ('1_1', lop_1_1)):
        vals.update({f'gio_bat_dau_{ten}': lop['gio_bat_dau'], f'gio_ket_thuc_{ten}': lop['gio_ket_thuc'],
                     f'thu_{ten}': THU[int(lop['thu_iso'])], f'ngay_{ten}': ngay(lop['ngay']),
                     f'link_meet_{ten}': lop['link_meet'].strip()})
    for k, v in vals.items():
        t = t.replace('{' + k + '}', v)
    for c in clb:   # 3 chỗ {link_meet_clb} (và {ma_gv} ở C02) điền lần lượt theo 3 khung giờ
        t = t.replace('{ma_gv}', c.get('ma_gv', ''), 1).replace('{link_meet_clb}', c['link'].strip(), 1)
    con = re.findall(r'\{[A-Za-z_0-9]+\}', t)
    if con:
        return {'status': 'need_check', 'mau': mau, 'thieu': con, 'tin': None}
    return {'status': 'ok', 'mau': mau, 'thieu': [], 'tin': t}
