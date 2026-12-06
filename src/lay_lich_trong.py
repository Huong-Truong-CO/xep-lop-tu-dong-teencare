#!/usr/bin/env python3
"""lay_lich_trong(hoc_sinh, preferred_days, preferred_time_slots, loai) -> JSON danh sách khung trống hợp lệ.
CHỈ ĐỌC DB (SELECT, cột tường minh, không tên/SĐT PH; đầu ra chỉ mã HS + mã mentor + tên lớp KNS).
Nguồn dữ liệu (skill xep-lop-tu-dong mục 0, bước 4):
  1-1 : lms.mentor_availability_window (+exception, mentor_time_off), mentor_program_role (chỉ mentor có nhãn nhóm 1-1),
        person_mentor.class_intake_scope (loại «Chỉ nhận Matching»), class_session (mentor bận), buổi đầu >= 24h.
  KNS : lms.class_group + class_session (khung) + sĩ số = GREATEST(class_enrollment, session_roster) + bảo lưu; đúng khối; còn chỗ; buổi đầu >= 24h.
Chạy DB: tạo SQL từ template -> chạy bằng runner chỉ đọc (src/run_readonly.py, đọc DSN từ biến môi trường) -> đọc TSV.
Cách dùng:
  python3 lay_lich_trong.py --ma-hs <MA_HS> --loai 1-1 --days T5 --slots 20:00-21:00 --dry-sql out_dir     # chỉ tạo SQL
  python3 lay_lich_trong.py --ma-hs <MA_HS> --loai 1-1 --days T5 --slots 20:00-21:00 --tsv ket_qua.tsv      # đọc kết quả đã chạy
  python3 lay_lich_trong.py --ma-hs <MA_HS> --loai KNS --days T2,T3 --slots 19:00-21:00 --runner qpy        # chạy trực tiếp (cần DATABASE_URL_READONLY)
v2.4 (CO chốt 06/12 09:52–09:53): lớp chưa gắn kns_grade_band_code → khối từ mã trong tên lớp (23=2-3, 456=4-6, 789=7-9, 101112=10-12), cột meeting_url (link buổi đầu hợp lệ).
v2.2 (CO chốt 05/12 22:51): --khoi-ticket (khối ghi trên ticket). Thứ tự nguồn khối KNS: (1) lớp KNS HS đang học hoặc ticket > (2) lớp ghi trong note CRM
  (crm.deal.parent_message, rồi crm.deal_note.body) > (3) năm sinh: lớp = 2026 - năm sinh - 5 (chỉ khi không có note). Nguồn khác ghi khối khác → grade_mismatch (CO kiểm),
  --busy "T6 20:00-21:00" (lịch đã chốt/đang đề xuất của phần kia → loại khung trùng; SQL đã trừ lịch 1-1 + KNS sẵn có của HS),
  --goi TC01 [--pkg-start YYYY-MM-DD] (gói Học tập: 1-1 chỉ tuần 4, 8, 12… của gói), --bao-luu (HS quay lại sau bảo lưu: lớp KNS cũ / mentor cũ lên đầu),
  --ignore-own-classes [--as-of ISO] (chạy lại ca cũ: bỏ qua ghi danh của HS tạo từ as-of trở đi; không có --as-of = bỏ qua mọi lớp của HS).
Lưu ý: shape JSON là phiên bản GẦN với lms-api mentor-candidates/available-slots theo mô tả trong skill; chưa đối chiếu với schema thật của lms-api (chưa có tài liệu)."""
import argparse, csv, json, os, re, subprocess, sys, tempfile
from datetime import datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
VN = timezone(timedelta(hours=7))
DAYS = {'T2': 1, 'T3': 2, 'T4': 3, 'T5': 4, 'T6': 5, 'T7': 6, 'CN': 7}
LABEL = {v: k for k, v in DAYS.items()}
SCHOOL = {'1-1': ('08:00', '21:30')}   # GIẢ ĐỊNH chờ CO chốt (xem tab Nguồn dữ liệu)
MIN_LEAD_HOURS = 24
SAP_HET_BUOI = 8   # 06/12 09:36 CO chốt: KNS không bao giờ hết lịch → vẫn xếp như thường; lớp còn < 8 buổi chỉ đưa vào classes_ending_soon để báo CO, không nhắc trong tin PH
HOC_TAP = {'TC01', 'TC03', 'TC06', 'SP-000005', 'SP-000006', 'SP-000002'}   # skill mục 3; tên gói không có HL/Huấn luyện


def la_goi_hoc_tap(goi):
    g = (goi or '').strip().upper()
    if not g: return False
    if 'HL' in g: return False
    return g in HOC_TAP


def _chk(v, rx, name):
    if not re.fullmatch(rx, str(v)): raise ValueError(f'tham số {name} không hợp lệ: {v!r}')
    return str(v)


def render(tpl, params):
    s = open(os.path.join(HERE, 'sql', tpl), encoding='utf-8').read()
    for k, v in params.items(): s = s.replace('{{' + k + '}}', v)
    assert '{{' not in s, 'còn tham số chưa thay'
    return s


def _as_of(ignore_own, as_of):
    if not ignore_own: return 'infinity'
    if not as_of: return '-infinity'
    return _chk(as_of, r'\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}(:\d{2})?([+-]\d{2}(:?\d{2})?)?', 'as_of')


def build_sql(ma_hs, loai, top_n=5, ngay=14, khoi_ticket='', ignore_own=False, as_of=None, goi='', pkg_start='', bao_luu=False):
    ma_hs = _chk(ma_hs, r'TC\d{1,7}', 'ma_hs')
    khoi_ticket = _chk(khoi_ticket, r'(|2-3|4-6|7-9|10-12)', 'khoi_ticket'); pkg_start = _chk(pkg_start or '', r'(|\d{4}-\d{2}-\d{2})', 'pkg_start')
    ao = _as_of(ignore_own, as_of); bl = 'true' if bao_luu else 'false'
    if loai == 'KNS':
        return render('01_kns_lop_trong.sql.tpl', {'MA_HS': ma_hs, 'THU_ISO': '0', 'GIO': 'ALL', 'GIO_TOI_THIEU': str(MIN_LEAD_HOURS),
                      'KHOI_TICKET': khoi_ticket, 'AS_OF': ao, 'BAO_LUU': bl})
    if loai == '1-1':
        ht = la_goi_hoc_tap(goi)
        return render('03_lich_trong_1_1_tuan.sql.tpl', {'MA_HS': ma_hs, 'THU_ISO': '0', 'GIO': 'OB', 'PHUT': '30', 'NGAY': str(int(max(ngay, 45) if ht else ngay)),
                      'GIO_SOM': SCHOOL['1-1'][0], 'GIO_MUON': SCHOOL['1-1'][1], 'TOP_N': str(int(top_n)),
                      'AS_OF': ao, 'HOC_TAP': 'true' if ht else 'false', 'PKG_START': pkg_start, 'BAO_LUU': bl})
    raise ValueError("loai phải là '1-1' hoặc 'KNS'")


def read_tsv(path):
    with open(path, encoding='utf-8-sig', newline='') as f:
        lines = [l for l in f.read().splitlines() if l and not l.startswith('#####')]
    return [dict(zip(lines[0].split('\t'), l.split('\t'))) for l in lines[1:]] if lines else []


def run_qpy(sql):
    runner = os.environ.get('QPY_RUNNER') or os.path.join(HERE, 'run_readonly.py')
    d = tempfile.mkdtemp(prefix='llt_'); q = os.path.join(d, 'q.sql'); o = os.path.join(d, 'q.tsv')
    open(q, 'w', encoding='utf-8').write(sql)
    subprocess.run([sys.executable, runner, q, o], check=True, capture_output=True)
    return read_tsv(o)


def parse_prefs(days, slots):
    ds = []
    for d in (days or []):
        d = d.strip().upper()
        if d not in DAYS: raise ValueError(f'preferred_days không hợp lệ: {d!r} (T2..T7, CN)')
        ds.append(DAYS[d])
    ws = []
    for s in (slots or []):
        m = re.fullmatch(r'(\d{1,2}):(\d{2})-(\d{1,2}):(\d{2})', s.strip())
        if not m: raise ValueError(f'preferred_time_slots không hợp lệ: {s!r} (HH:MM-HH:MM)')
        a = int(m[1]) * 60 + int(m[2]); b = int(m[3]) * 60 + int(m[4])
        if not (0 <= a < b <= 1440): raise ValueError(f'khung giờ sai: {s!r}')
        ws.append((a, b))
    return ds, ws


def _min(hhmm): h, m = hhmm.split(':'); return int(h) * 60 + int(m)
def _fmt(m): return f'{m // 60:02d}:{m % 60:02d}'
def _iso(s): return (s + ':00+07:00') if s else None


def _fit(thu, start, dur, ds, ws):
    """(khớp, khoảng cách phút tới nguyện vọng gần nhất)"""
    best = None
    for d in (ds or [thu]):
        for (a, b) in (ws or [(0, 1440)]):
            out = 0 if (start >= a and start + dur <= b) else (a - start if start < a else start + dur - b)
            dist = abs(thu - d) * 1440 + out
            best = dist if best is None else min(best, dist)
    return best == 0, best


def parse_busy(busy):
    out = []
    for b in (busy or []):
        m = re.fullmatch(r'(T[2-7]|CN)\s+(\d{1,2}:\d{2})-(\d{1,2}:\d{2})', b.strip().upper())
        if not m: raise ValueError(f'busy không hợp lệ: {b!r} (vd "T6 20:00-21:00")')
        out.append((DAYS[m[1]], _min(m[2]), _min(m[3])))
    return out


def _clash(thu, start, dur, busy):
    return any(thu == d and start < b and start + dur > a for d, a, b in busy)


def _ten_gio(name):   # giờ trong tên lớp KNS, vd 'T08.101112.10h15 - 11h15.1' -> 615
    m = re.search(r'\.(\d{1,2})h(\d{2})?\s*-', name or '')
    return int(m[1]) * 60 + int(m[2] or 0) if m else None


def _lech_khoi(meta):
    """Nguồn khác (lớp KNS của HS, ticket, note CRM, năm sinh, kns_grade_band_code, grade_level, lớp KNS chốt sau ticket) ghi khối khác khối đã chọn
    (thứ tự lớp/ticket > note CRM > năm sinh) → trả list để ghi «cần CO kiểm tra»."""
    src = dict(kv.split('=', 1) for kv in (meta.get('khoi_cac_nguon') or '').split('|') if '=' in kv)
    chon = meta.get('khoi_hs') or ''
    if not chon or chon == '-': return []
    out = []
    for k in ('lop', 'ticket', 'crm', 'nam_sinh', 'ps', 'grade_level', 'lop_kns_sau_ticket'):
        for v in (src.get(k) or '-').split(','):
            if v not in ('-', '', chon): out.append(f'{k}={v}')
    return out


def lay_lich_trong(ma_hs, preferred_days=None, preferred_time_slots=None, loai='1-1', runner=None, top_n=5, max_alt=5, rows=None,
                   khoi_ticket='', busy=None, goi='', pkg_start='', bao_luu=False, ignore_own=False, as_of=None):
    """runner(sql)->list[dict]; hoặc rows = kết quả đã có (list[dict]) để kiểm/offline."""
    ds, ws = parse_prefs(preferred_days, preferred_time_slots); bz = parse_busy(busy)
    if rows is None:
        rows = (runner or run_qpy)(build_sql(ma_hs, loai, top_n, khoi_ticket=khoi_ticket, ignore_own=ignore_own, as_of=as_of, goi=goi, pkg_start=pkg_start, bao_luu=bao_luu))
    now = datetime.now(VN).isoformat(timespec='seconds')
    base = {'student_id': ma_hs, 'type': 'one_to_one' if loai == '1-1' else 'life_skills', 'generated_at': now, 'timezone': 'Asia/Ho_Chi_Minh',
            'min_lead_hours': MIN_LEAD_HOURS, 'preferred_days': [LABEL[d] for d in ds], 'preferred_time_slots': [f'{_fmt(a)}-{_fmt(b)}' for a, b in ws],
            'ignore_own_classes': bool(ignore_own), 'as_of': _as_of(ignore_own, as_of) if ignore_own else None, 'bao_luu_quay_lai': bool(bao_luu),
            'busy_extra': list(busy or [])}
    if loai == '1-1':
        meta = next((r for r in rows if r.get('loai') == 'meta'), {})
        if rows and meta.get('n_hs_tim_thay') in ('0', 0): base['warning'] = 'khong_tim_thay_ma_hs'
        ob = meta.get('mentor_ob') or None
        all_slots = []; n_busy = 0
        ht = la_goi_hoc_tap(goi); cu = [c for c in (meta.get('mentor_cu') or '').split(';') if c]
        for r in rows:
            if r.get('loai') != 'slot': continue
            thu = int(r['thu_iso']); start = _min(r['gio']); dur = 30
            if _clash(thu, start, dur, bz): n_busy += 1; continue
            ok, dist = _fit(thu, start, dur, ds, ws)
            school = SCHOOL['1-1'][0] <= r['gio'] <= SCHOOL['1-1'][1]
            all_slots.append({'type': 'one_to_one', 'day_of_week': thu, 'day_label': LABEL[thu], 'start_time': r['gio'], 'end_time': _fmt(start + dur), 'duration_min': dur,
                              'first_session_at': _iso(r['buoi_dau']), 'matches_preference': ok, 'distance_min': dist, 'in_school_hours_assumed': school,
                              'mentor_count': int(r['n_mentor']), 'has_ob_mentor': r['co_mentor_ob'] in ('t', 'true', 'True', 'TRUE'), 'has_previous_mentor': r.get('co_mentor_cu') in ('t', 'true', 'True', 'TRUE'),
                              'mentor_candidates': [{'mentor_code': c, 'is_ob_mentor': c == ob, 'is_previous_mentor': c in cu, 'rank': i + 1} for i, c in enumerate(r['mentors'].split(';') if r['mentors'] else [])]})
        hit = sorted([s for s in all_slots if s['matches_preference']], key=lambda s: (not s['has_previous_mentor'], s['day_of_week'], s['start_time']))
        alt = sorted([s for s in all_slots if not s['matches_preference'] and s['in_school_hours_assumed']], key=lambda s: (not s['has_previous_mentor'], s['distance_min'], not s['has_ob_mentor']))[:max_alt]
        ob_hit = any(s['has_ob_mentor'] for s in hit)
        ob_any = any(s['has_ob_mentor'] for s in all_slots)
        if bao_luu and cu and hit and hit[0]['has_previous_mentor']: case = 'mentor_cu_ranh_dung_khung'
        elif bao_luu and cu and not hit and alt and alt[0]['has_previous_mentor']: case = 'mentor_cu_ranh_khung_khac'
        elif hit: case = 'ob_mentor_ranh_dung_khung' if ob_hit else ('ob_ban_dung_khung_con_khung_khac(a)' if ob and ob_any else 'mentor_khac_ranh_dung_khung')
        else: case = 'khong_mentor_trong_dung_khung(c)'
        base.update({'previous_mentor_codes': cu, 'package': goi or None, 'package_hoc_tap': ht, 'package_start': meta.get('pkg_start') or None,
                     'excluded_busy_extra': n_busy})
        if ht and not meta.get('pkg_start'): base['warning_package'] = 'goi_hoc_tap_khong_co_pkg_start'
        base.update({'status': 'ok' if hit else 'no_match', 'case': case, 'ob_mentor_code': ob, 'ob_mentor_note': meta.get('ob_loai_ly_do') or None,
                     'slots': hit, 'alternatives': alt if not hit else [], 'total_weekly_slots_found': len(all_slots),
                     'rules_applied': ['mentor co nhan nhom 1-1 (mentor_program_role)', "loai person_mentor.class_intake_scope='matching_only'", 'loai mentor ngung nhan/dang nghi', 'buoi dau >= 24h', 'khong trung lich mentor/HS (ca 1-1 + KNS)']
                     + (['goi Hoc tap: chi tuan 4/8/12... cua goi'] if ht else []) + (['bao luu quay lai: mentor cu len dau'] if bao_luu else [])})
    else:
        slots = []; excluded = 0; n_busy = 0
        meta = next((r for r in rows if r.get('loai') == 'meta'), {})
        for r in rows:
            if r.get('loai') == 'meta': continue
            if r.get('trung_lich_hs') in ('t', 'true', 'True'): excluded += 1; continue
            thu = DAYS[r['thu']]; start = _min(r['gio']); dur = 60
            if _clash(thu, start, dur, bz): n_busy += 1; continue
            ok, dist = _fit(thu, start, dur, ds, ws)
            tg = _ten_gio(r['lop'])
            slots.append({'type': 'life_skills', 'class_name': r['lop'], 'grade_band': r['khoi_hs'], 'day_of_week': thu, 'day_label': r['thu'], 'start_time': r['gio'], 'end_time': _fmt(start + dur), 'duration_min': dur,
                          'first_session_at': _iso(r.get('buoi_dau_iso')), 'capacity': int(r['suc_chua']) if r['suc_chua'] else None, 'enrolled': int(r['si_so']), 'seats_left': int(r['con_cho']) if r['con_cho'] else None,
                          'mentor_code': r['mentor_kns'] or None, 'matches_preference': ok, 'distance_min': dist,
                          'class_grade_band': r.get('khoi_lop') or None, 'is_previous_class': r.get('la_lop_cu') in ('t', 'true', 'True'),
                          'meeting_url': r.get('link_meet') or None,
                          'warning_name_time_mismatch': (tg is not None and tg != start),
                          'last_session_on': r.get('buoi_cuoi') or None, 'sessions_left': int(r['so_buoi_con']) if r.get('so_buoi_con') else None,
                          'warning_class_ending_soon': bool(r.get('so_buoi_con')) and int(r['so_buoi_con']) < SAP_HET_BUOI})
        slots = [s for s in slots if not s['warning_name_time_mismatch']] + []   # lớp có tên ≠ giờ buổi: không đề xuất, ghi vào excluded_name_time
        n_name = sum(1 for r in rows if r.get('loai') != 'meta') - excluded - n_busy - len(slots)
        hit = sorted([s for s in slots if s['matches_preference']], key=lambda s: (not s['is_previous_class'], -s['enrolled'], s['day_of_week'], s['start_time']))
        rest = sorted([s for s in slots if not s['matches_preference']], key=lambda s: (not s['is_previous_class'], s['distance_min'], -s['enrolled']))
        base.update({'status': 'ok' if hit else ('no_match' if slots else 'no_class'), 'slots': hit,
                     'alternatives': rest if not hit else [],   # KNS: khong ep khung gan nhat; deal PH bang TAT CA lop con trong
                     'grade_band': meta.get('khoi_hs') or None, 'grade_source': meta.get('khoi_nguon') or None, 'grade_all_sources': meta.get('khoi_cac_nguon') or None,
                     'grade_mismatch': _lech_khoi(meta),
                     'classes_ending_soon': sorted({(s['class_name'], s['last_session_on'], s['sessions_left']) for s in slots if s.get('warning_class_ending_soon')}),   # chỉ để báo CO, KHÔNG nhắc trong tin PH,
                     'excluded_trung_lich_hs': excluded, 'excluded_busy_extra': n_busy, 'excluded_name_time_mismatch': n_name,
                     'ignored_own_enrollments': int(meta['n_ghi_danh_bo_qua']) if meta.get('n_ghi_danh_bo_qua') else None,
                     'previous_class_available': any(s['is_previous_class'] for s in slots) if bao_luu else None,
                     'rules_applied': ['khoi theo nam sinh: lop = nam hoc - nam sinh - 5', 'khung :00/:30, 1 chuoi lich', 'si so = GREATEST(class_enrollment, session_roster)+bao luu < suc chua', 'buoi dau >= 24h', 'khong trung lich HS (1-1 + KNS)', 'uu tien lop dong hon', f'lop con < {SAP_HET_BUOI} buoi: van xep binh thuong (KNS khong bao gio het lich - chi Huong 06/12 09:36), chi bao chi qua classes_ending_soon']
                     + (['bao luu quay lai: lop KNS cu len dau'] if bao_luu else [])})
    return base


if __name__ == '__main__':
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('--ma-hs', required=True); a.add_argument('--loai', required=True, choices=['1-1', 'KNS'])
    a.add_argument('--days', default=''); a.add_argument('--slots', default='')
    a.add_argument('--runner', choices=['qpy'], help='chạy DB qua runner chỉ đọc'); a.add_argument('--tsv', help='đọc kết quả đã chạy (TSV có dòng tiêu đề)')
    a.add_argument('--dry-sql', metavar='DIR', help='chỉ ghi SQL vào thư mục này'); a.add_argument('--top-n', type=int, default=5)
    a.add_argument('--khoi-ticket', default=''); a.add_argument('--busy', action='append', default=[], help='"T6 20:00-21:00", lặp lại được')
    a.add_argument('--goi', default=''); a.add_argument('--pkg-start', default=''); a.add_argument('--bao-luu', action='store_true')
    a.add_argument('--ignore-own-classes', action='store_true'); a.add_argument('--as-of', default=None)
    x = a.parse_args()
    if x.dry_sql:
        os.makedirs(x.dry_sql, exist_ok=True)
        p = os.path.join(x.dry_sql, f"{x.ma_hs}_{x.loai.replace('-', 'to')}.sql"); open(p, 'w', encoding='utf-8').write(build_sql(x.ma_hs, x.loai, x.top_n, khoi_ticket=x.khoi_ticket, ignore_own=x.ignore_own_classes, as_of=x.as_of, goi=x.goi, pkg_start=x.pkg_start, bao_luu=x.bao_luu)); print(p); sys.exit(0)
    days = [d for d in x.days.split(',') if d]; slots = [s for s in x.slots.split(',') if s]
    res = lay_lich_trong(x.ma_hs, days, slots, x.loai, rows=read_tsv(x.tsv) if x.tsv else None, top_n=x.top_n, khoi_ticket=x.khoi_ticket, busy=x.busy, goi=x.goi, pkg_start=x.pkg_start, bao_luu=x.bao_luu, ignore_own=x.ignore_own_classes, as_of=x.as_of) if (x.tsv or x.runner) else sys.exit('cần --runner qpy hoặc --tsv hoặc --dry-sql')
    print(json.dumps(res, ensure_ascii=False, indent=2))
