"""Test bước tin chốt sau khi chốt lịch (src/tin_chot_lich.py) – link/lịch giả, không gọi DB/API."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
import tin_chot_lich as T

L11 = {'thu_iso': 6, 'ngay': '2026-12-12', 'gio_bat_dau': '15:00', 'gio_ket_thuc': '15:30', 'link_meet': 'https://meet.example/demo-1-1'}
LKNS = {'thu_iso': 2, 'ngay': '2026-12-15', 'gio_bat_dau': '20:00', 'gio_ket_thuc': '21:00', 'link_meet': 'https://meet.example/demo-kns'}
CLB = [{'link': f'https://meet.example/demo-clb-{i}', 'ma_gv': f'GV_DEMO_{i}'} for i in (1, 2, 3)]


def test_c01_du_link_dung_nguyen_van_mau():
    r = T.dung_tin_chot(hs='An', ma_hs='HS_DEMO', khoi='4-6', lop_1_1=L11, lop_kns=LKNS, clb=CLB)
    assert r['status'] == 'ok' and r['mau'] == 'C01'
    t = r['tin']
    assert t.startswith('Cô gửi ba mẹ lịch học tại TeenCare của con An (HS_DEMO)')
    assert '- Lịch học: 20:00 – 21:00 thứ 3 bắt đầu từ ngày 15/12/2026\n👉 Link học: https://meet.example/demo-kns' in t
    assert '- Lịch học: 15:00 – 15:30 thứ 7 bắt đầu từ ngày 12/12/2026\n👉Link học: https://meet.example/demo-1-1' in t
    assert 'Link Học : 5h30-6h00: https://meet.example/demo-clb-1' in t and 'Link Học: 21h15-21h45: https://meet.example/demo-clb-3' in t
    assert '{' not in t
    # phần còn lại giữ nguyên văn mẫu
    assert t.splitlines()[-1] == 'Cô cảm ơn ba mẹ nhiều ạ 💖'


def test_c02_khoi_teen_can_ma_gv():
    r = T.dung_tin_chot(hs='An', ma_hs='HS_DEMO', khoi='10-12', lop_1_1=L11, lop_kns=LKNS, clb=CLB)
    assert r['status'] == 'ok' and r['mau'] == 'C02'
    assert 'Link Học (GV_DEMO_2): 6h00-6h30: https://meet.example/demo-clb-2' in r['tin']
    r2 = T.dung_tin_chot(hs='An', ma_hs='HS_DEMO', khoi='7-9', lop_1_1=L11, lop_kns=LKNS, clb=[{'link': c['link']} for c in CLB])
    assert r2['status'] == 'need_check' and r2['thieu'] == ['ma_gv_clb'] and r2['tin'] is None


def test_thieu_link_thi_need_check_khong_gui():
    for thieu, l11, lk, clb in [('link_meet_1_1', {**L11, 'link_meet': ''}, LKNS, CLB),
                                ('link_meet_KNS', L11, {**LKNS, 'link_meet': None}, CLB),
                                ('link_meet_clb', L11, LKNS, CLB[:2])]:
        r = T.dung_tin_chot(hs='An', ma_hs='HS_DEMO', khoi='2-3', lop_1_1=l11, lop_kns=lk, clb=clb)
        assert r['status'] == 'need_check' and thieu in r['thieu'] and r['tin'] is None


def test_lay_link_1_1_tu_ket_qua_tao_lop_khong_doc_db():
    def runner(sql):
        raise AssertionError('không được đọc DB khi kết quả tạo lớp đã có link')
    r = T.lay_link_1_1({'meeting_url': 'https://meet.example/demo-1-1', 'thu_iso': 6}, ma_hs='HS_DEMO', runner=runner)
    assert r['link_meet'] == 'https://meet.example/demo-1-1' and r['_source'] == 'ket_qua_tao_lop'


def test_lay_link_1_1_doc_lai_db_chi_select():
    seen = {}
    def runner(sql):
        seen['sql'] = sql
        return [{'lop': 'LOP_DEMO', 'thu_iso': '6', 'ngay': '2026-12-12', 'gio_bat_dau': '15:00', 'gio_ket_thuc': '15:30',
                 'link_meet': 'https://meet.example/demo-1-1'}]
    r = T.lay_link_1_1({}, ma_hs='HS_DEMO', runner=runner)
    s = seen['sql']
    body = '\n'.join(l for l in s.splitlines() if not l.lstrip().startswith('--')).upper()
    assert 'SELECT *' not in body and not any(w in body for w in ('INSERT', 'UPDATE', 'DELETE', ' DROP', 'ALTER'))
    assert "'HS_DEMO'" in s and 'meeting_url' in s
    assert r['_source'] == 'db_doc_lai' and r['thu_iso'] == 6 and r['link_meet'].endswith('demo-1-1')
    # DB chưa có link → rỗng → dung_tin_chot sẽ need_check
    r2 = T.lay_link_1_1({}, ma_hs='HS_DEMO', runner=lambda sql: [{'link_meet': ''}])
    assert r2['link_meet'] == ''
    assert T.lay_link_1_1({}, ma_hs='HS_DEMO', runner=lambda sql: [])['_source'] == 'thieu'


def test_lop_kns_tu_slot_lay_meeting_url():
    slot = {'start_time': '20:00', 'end_time': '21:00', 'first_session_at': '2026-12-15T20:00:00+07:00', 'meeting_url': 'https://meet.example/demo-kns'}
    assert T.lop_kns_tu_slot(slot) == LKNS
    r = T.dung_tin_chot(hs='An', ma_hs='HS_DEMO', khoi='4-6', lop_1_1=L11, lop_kns=T.lop_kns_tu_slot({**slot, 'meeting_url': None}), clb=CLB)
    assert r['status'] == 'need_check' and r['thieu'] == ['link_meet_KNS']


def test_tham_so_sql_sai_bi_chan():
    for bad in ["HS'; DROP", '']:
        try:
            T.lay_link_1_1({}, ma_hs=bad or 'x' * 30, runner=lambda sql: [])
        except ValueError:
            continue
        raise AssertionError('phải chặn tham số sai')


if __name__ == '__main__':
    for name, fn in list(globals().items()):
        if name.startswith('test_'):
            fn(); print('OK', name)
