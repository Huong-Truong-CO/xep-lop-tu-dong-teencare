# Bộ máy chung: quyết định + nháp tin/note + chấm nghiêm cho 1 ca. CHỈ soạn nháp. Không tên/SĐT.
import re, datetime as dt
TH = {'T2':'thứ 2','T3':'thứ 3','T4':'thứ 4','T5':'thứ 5','T6':'thứ 6','T7':'thứ 7','CN':'Chủ nhật'}
ORD = list(TH)
HT = ('TC01','TC03','TC06','SP-000002','SP-000005','SP-000006')
def cap(s): return s[0].upper() + s[1:]
def d8(iso): return f"{iso[8:10]}/{iso[5:7]}" if iso else '?'
def mins(t): h, m = t.split(':'); return int(h) * 60 + int(m)
def overlap(a, b):  # a,b = (thu, start, dur)
    return a[0] == b[0] and mins(a[1]) < mins(b[1]) + b[2] and mins(b[1]) < mins(a[1]) + a[2]
def lbl(s): return f"{cap(TH[s['day_label']])}, {s['start_time']}–{s['end_time']}"
def khung(p):
    if not p['days'] and not p['slots']: return 'chưa có'
    return (', '.join(TH[d] for d in p['days']) or 'chưa có thứ') + (' ' + ', '.join(s.split('-')[0] for s in p['slots']) if p['slots'] else '')
def goi_loai(g):
    g = (g or '').upper()
    if g in HT: return 'Học tập'
    if 'HL' in g: return 'Huấn luyện'
    if '2W' in g or '1W' in g: return 'gói ngắn (chỉ KNS)'
    return '?'
def group_kns(lst, key_sort='day'):
    best, cnt = {}, {}
    for s in lst:
        k = (s['day_label'], s['start_time']); cnt[k] = cnt.get(k, 0) + 1
        if k not in best or s['enrolled'] > best[k]['enrolled']: best[k] = s
    items = [(best[k], cnt[k]) for k in best]
    if key_sort == 'day': items.sort(key=lambda x: (ORD.index(x[0]['day_label']), x[0]['start_time']))
    else: items.sort(key=lambda x: (x[0].get('distance_min', 0), ORD.index(x[0]['day_label']), x[0]['start_time']))
    return items
def kns_lines(items): return '\n'.join(f"{i+1}. {lbl(s)} (lớp {s['class_name']}, buổi đầu {d8(s['first_session_at'])})" for i, (s, n) in enumerate(items))
def one_lines(lst): return '\n'.join(f"{i+1}. {lbl(s)} (buổi đầu {d8(s['first_session_at'])})" for i, s in enumerate(lst))
def mentor_of(s, j, bao_luu=False):
    cs = s['mentor_candidates']
    for m in cs:
        if bao_luu and m['is_previous_mentor']: return m['mentor_code'], 'mentor cũ'
    for m in cs:
        if m['is_ob_mentor']: return m['mentor_code'], 'mentor OB'
    return (cs[0]['mentor_code'], 'mentor khác rảnh đúng giờ (ít lớp nhất)') if cs else (None, '')
M06_HEAD = "Cô chào ba mẹ bạn {HS} ạ. Cảm ơn ba mẹ đã tin tưởng đồng hành cùng TeenCare ạ."
def tan_suat(goi):
    t = goi_loai(goi)
    return '1 buổi vào tuần cuối mỗi tháng của gói học' if t == 'Học tập' else '1 buổi/tuần'

def decide(c, run, truth_other, goi, one_existing=None):
    """c: case; run(loai, busy_extra)->json; truth_other: list (loai, thu, gio, lop) lịch HS hiện có của phần KHÔNG nằm trong ticket.
    Trả dict kết quả."""
    huong = c.get('huong', 'auto'); bao_luu = c.get('bao_luu', False)
    R = {}; placed = {}; deal = {}; ask = {}; rules = []; flags = []; busy_note = []
    base_busy = [f"{t} {g}-{(dt.datetime(2000,1,1,int(g[:2]),int(g[3:]))+dt.timedelta(minutes=30 if l=='1-1' else 60)).strftime('%H:%M')}" for (l, t, g, lop) in truth_other if t and g]
    # ---- 1-1
    if '1-1' in c['parts']:
        p = c['parts']['1-1']; j = run('1-1', base_busy); R['1-1'] = j
        if p.get('clarify') or not p['slots']:
            ask['1-1'] = p
        elif j['status'] == 'ok':
            s = j['slots'][0]; m, why = mentor_of(s, j, bao_luu); placed['1-1'] = dict(slot=s, mentor=m, why=why)
        else:
            deal['1-1'] = j['alternatives'][:3]
    # ---- KNS
    if 'KNS' in c['parts']:
        p = c['parts']['KNS']; extra = list(base_busy)
        if '1-1' in placed: s = placed['1-1']['slot']; extra.append(f"{s['day_label']} {s['start_time']}-{s['end_time']}")
        j = run('KNS', extra); R['KNS'] = j
        if not j.get('grade_band'):
            flags.append('KNS: không xác định được khối theo năm sinh → CO kiểm khối'); deal['KNS'] = []
        elif p.get('clarify') and not p['slots'] and not p['days']:
            ask['KNS'] = p
        elif p['days'] and not p['slots']:  # có thứ, không có giờ → mời các lớp đúng thứ
            deal['KNS'] = group_kns(j['slots'] or j['alternatives'], 'day'); c.setdefault('_kns_only_day', True)
        elif p.get('clarify') and p['slots'] and not p['days']:  # có giờ, không có thứ
            deal['KNS'] = group_kns(j['slots'] or j['alternatives'], 'day'); c.setdefault('_kns_only_time', True)
        elif j['status'] == 'ok' and j['slots']:
            best = sorted(j['slots'], key=lambda s: (not s.get('is_previous_class'), -s['enrolled']))[0]
            placed['KNS'] = dict(slot=best, n_cung_khung=len([x for x in j['slots'] if (x['day_label'], x['start_time']) == (best['day_label'], best['start_time'])]))
        else:
            deal['KNS'] = group_kns(j['alternatives'], 'dist')
    return dict(R=R, placed=placed, deal=deal, ask=ask, flags=flags, base_busy=base_busy)

def first_kns_after(kns_iso, one_iso):
    k = dt.datetime.fromisoformat(kns_iso); o = dt.datetime.fromisoformat(one_iso)
    while k <= o: k += dt.timedelta(days=7)
    return k.isoformat()

def compose(c, D, goi, band):
    """Nháp tin + note + trạng thái theo hướng."""
    huong = c.get('huong', 'auto'); P, De, A = D['placed'], D['deal'], D['ask']
    head = 'Cô chào ba mẹ bạn {HS} ạ,'
    confirm = ''
    for loai, x in P.items():
        s = x['slot']; ten = 'Mentor 1-1' if loai == '1-1' else 'Kỹ năng sống'
        confirm += f"\nBuổi {ten} của con cô đã xếp được đúng khung {TH[s['day_label']]} {s['start_time']} ba mẹ chọn, buổi đầu tiên ngày {d8(x.get('first', s['first_session_at']))} ạ."
    msg = None; tpl = ''; notes = []; state = ''
    cs_hand = huong in ('cho_ob', 'cs_hoc_phi', 'cs_ho_so', 'cs_thanh_toan') or (De.get('KNS') == [] and 'KNS' in De)
    if huong == 'bao_luu':
        lst = []
        if '1-1' in P: s = P['1-1']['slot']; lst.append(f"- Mentor 1-1: cô đã giữ đúng khung quen thuộc {TH[s['day_label']]} {s['start_time']}–{s['end_time']} cho con" + (" cùng mentor cũ của con" if P['1-1']['why'] == 'mentor cũ' else " (mentor cũ hiện không còn lịch trống nên cô xếp mentor mới)") + f", con học lại từ {d8(s['first_session_at'])} ạ.")
        if 'KNS' in De and De['KNS']: lst.append("- Kỹ năng sống: khung cũ " + c['src_kns_cu'] + " hiện không còn lớp, mong ba mẹ thông cảm giúp cô ạ. Cô gửi ba mẹ các lớp cùng khối còn chỗ trống:\n" + kns_lines(De['KNS']))
        msg = ("Cô chào ba mẹ bạn {HS} ạ, cô rất vui khi con quay lại học cùng TeenCare!\nĐể con vào nhịp học lại nhẹ nhàng, cô đã sắp xếp lịch cho con như sau:\n" + '\n'.join(lst) +
               "\nBa mẹ xác nhận giúp cô lịch Mentor 1-1 và chọn 1 lớp Kỹ năng sống tiện cho con nhé. Có lịch là cô xếp lớp cho con và báo lại ba mẹ liền ạ.")
        tpl = 'M08 (1-1 giữ khung cũ' + (', mentor cũ)' if '1-1' in P and P['1-1']['why'] == 'mentor cũ' else ', mentor mới)') + ' + M09 (KNS khung cũ hết lớp) – gộp 1 tin; giữ lại tới khi CO xác nhận hết bảo lưu'
        if c.get('cs_xac_nhan_bl', True):
            notes = ['Chuyển CO: xác nhận HS đã hết bảo lưu (DB có ticket hold_ended, lớp 1-1 cũ còn paused) trước khi nhắn - chưa nhắn PH',
                     'Sau khi CO xác nhận: Đã nhắn PH: "<tin M08+M09 ở trên>" - chờ phản hồi']
            return msg, tpl, notes, 'giữ open (CO kiểm → chờ PH)'
        tpl = tpl.split(';')[0]
        return msg, tpl, ['Đã nhắn PH: "<tin M08+M09 ở trên>" - chờ phản hồi'], 'giữ open (chờ PH)'
    if huong in ('cho_ob', 'cs_hoc_phi', 'cs_ho_so', 'cs_thanh_toan'):
        ly = {'cho_ob': 'OB chưa xong (deal mới ob_1_1_booked) → chờ OB rồi mới xếp KNS (STT 2)',
              'cs_hoc_phi': 'gói nghi quá hạn đóng học phí / hết hạn → CO xác nhận gói trước khi xếp (STT 12, 52)',
              'cs_ho_so': 'HS chưa có hồ sơ LMS → CO tạo hồ sơ rồi mới xếp được',
              'cs_thanh_toan': 'deal chưa ở trạng thái đã thanh toán (L8) → CO xác nhận trước khi xếp (STT 1)'}[huong]
        notes = [f'Chuyển CO: {ly} - chưa nhắn PH']
        if huong in ('cs_ho_so',) and P:
            for loai, x in P.items():
                s = x['slot']; lop = s.get('class_name') or f"<mã lớp 1-1 do máy tạo> (mentor {x.get('mentor')})"
                notes.append(f"Sau khi có hồ sơ: Đã xếp lớp {lop} - lịch {TH[s['day_label']]}, {s['start_time']}–{s['end_time']} (buổi đầu {d8(x.get('first', s['first_session_at']))})")
        if huong == 'cs_thanh_toan':
            msg = (M06_HEAD + "\nĐể xếp lịch học chính thức thật phù hợp với con, ba mẹ cho cô xin một vài khung giờ con rảnh trong tuần nhé:\n- Kỹ năng sống: 1 buổi/tuần\n"
                   "Ba mẹ nhắn kiểu «T3 19:00, T7 9:00» là cô hiểu ngay ạ. Có lịch là cô sẽ xếp lớp phù hợp cho con và báo lại ba mẹ liền ạ.")
            tpl = 'M06 (GIỮ LẠI – chỉ gửi sau khi CO xác nhận thanh toán)'
            notes.append('Sau khi CO xác nhận: Đã nhắn PH: "<tin M06 ở trên>" - chờ phản hồi')
        else:
            tpl = '(không nhắn PH)'
        return msg, tpl, notes, 'giữ open (CO kiểm)'
    if 'KNS' in De and De['KNS'] == []:
        notes = ['Chuyển CO: chưa xác định được khối KNS (không có năm sinh) / không có lớp cùng khối còn chỗ - chưa nhắn PH']
    # ---- các phần cần hỏi / deal
    if huong == 'thuyet_phuc':
        it = De.get('KNS') or group_kns(D['R']['KNS']['slots'] or D['R']['KNS']['alternatives'], 'day')
        top = [x for x in it if (x[0]['day_label'] == 'T7' and x[0]['start_time'] >= '19:00') or (x[0]['day_label'] == 'CN' and x[0]['start_time'] < '18:00')]
        rest = [x for x in it if x not in top]
        msg = (head + "\nCô hiểu con đang học thêm khá nhiều nên ba mẹ và con cân nhắc thời gian ạ. Lớp Kỹ năng sống chỉ 1 buổi/tuần (60 phút), học online cùng các bạn đúng lứa tuổi, nhẹ nhàng và giúp con cân bằng sau giờ học ạ.\n"
               "Để không ảnh hưởng lịch học của con, cô gợi ý ba mẹ một trong các lớp sau:\n" + kns_lines(top + rest) +
               "\nTối thứ 7 hôm sau con được nghỉ, hoặc buổi sáng/chiều Chủ nhật, con sẽ không bị mệt ạ. Ba mẹ thấy lớp nào tiện thì nhắn cô nhé, cô xếp cho con vào học ngay ạ.")
        D['deal']['KNS'] = top + rest
        return msg, 'Thuyết phục nhẹ (theo t27u) + danh sách lớp (STT 38)', [f'Đã nhắn PH: "<tin ở trên>" - chờ phản hồi'], 'giữ open (chờ PH)'
    if huong == 'hoi_lai_1_1_trung':
        msg = (M06_HEAD + "\nLớp Kỹ năng sống của con đang học vào thứ 4 20:00–21:00 rồi ạ, nên để xếp buổi Mentor 1-1 (" + tan_suat(goi) + ") không bị trùng, ba mẹ cho cô xin thêm một vài khung giờ khác con rảnh trong tuần nhé.\n"
               "Ba mẹ nhắn kiểu «T3 19:00, T7 9:00» là cô hiểu ngay ạ. Có lịch là cô sẽ xếp lớp phù hợp cho con và báo lại ba mẹ liền ạ.")
        return msg, 'M06 (phần 1-1, có nêu lịch KNS đang học)', ['Đã nhắn PH: "<tin M06 ở trên>" - chờ phản hồi'], 'giữ open (chờ PH)'
    parts_txt = []
    if A:
        if '1-1' in A: parts_txt.append(f"- Mentor 1-1: {tan_suat(goi)}")
        if 'KNS' in A: parts_txt.append("- Kỹ năng sống: 1 buổi/tuần")
        extra = ''
        if 'KNS' in A and D['R'].get('KNS') and D['R']['KNS'].get('grade_band') and c.get('ke_lop_kns', True):
            it = group_kns(D['R']['KNS']['slots'] or D['R']['KNS']['alternatives'], 'day')
            if it: extra = "\nVới lớp Kỹ năng sống, ba mẹ có thể chọn luôn 1 trong các lớp cùng khối còn chỗ:\n" + kns_lines(it); D['deal']['KNS'] = it
        qline = ("\nCô xin lỗi ba mẹ vì cần hỏi thêm một chút: " + c['q']) if c.get('q') else ''
        msg = (M06_HEAD + confirm + qline + "\nĐể xếp lịch học chính thức thật phù hợp với con, ba mẹ cho cô xin một vài khung giờ con rảnh trong tuần nhé:\n" + '\n'.join(parts_txt) + extra +
               "\nBa mẹ nhắn kiểu «T3 19:00, T7 9:00» là cô hiểu ngay ạ. Có lịch là cô sẽ xếp lớp phù hợp cho con và báo lại ba mẹ liền ạ.")
        tpl = 'M06' + (' + xác nhận phần đã xếp' if confirm else '') + (' + danh sách lớp KNS' if extra else '')
    elif 'KNS' in De and De['KNS'] and c.get('_kns_only_time'):
        msg = (head + confirm + f"\nBáo cáo buổi đầu ghi con học Kỹ năng sống khung {c['parts']['KNS']['slots'][0].split('-')[0]} nhưng chưa ghi thứ, ba mẹ chọn giúp cô 1 trong các lớp cùng khối còn chỗ nhé:\n" + kns_lines(De['KNS']) +
               "\nBa mẹ thấy lớp nào tiện thì nhắn cô nhé, cô xếp cho con vào học ngay cùng các bạn đúng lứa tuổi ạ.")
        tpl = 'M06 biến thể (hỏi thứ, kèm toàn bộ lớp còn chỗ)'
    elif 'KNS' in De and De['KNS'] and c.get('_kns_only_day'):
        d = ', '.join(TH[x] for x in c['parts']['KNS']['days'])
        msg = (head + confirm + f"\nVới lớp Kỹ năng sống {d}, cô gửi ba mẹ các lớp cùng khối còn chỗ trống để ba mẹ chọn giờ cho con nhé:\n" + kns_lines(De['KNS']) +
               "\nBa mẹ thấy lớp nào tiện thì nhắn cô nhé, cô xếp cho con vào học ngay cùng các bạn đúng lứa tuổi ạ.")
        tpl = 'M04 biến thể (có thứ, chưa có giờ) + xác nhận phần đã xếp' if confirm else 'M04 biến thể (có thứ, chưa có giờ)'
    elif '1-1' in De and 'KNS' in De and De['KNS']:
        msg = (head + f"\nCô rất xin lỗi ba mẹ, lịch ba mẹ chọn cho con hiện cô chưa xếp được cả hai lớp: buổi Mentor 1-1 khung {khung(c['parts']['1-1'])} các thầy cô đều đã có lớp, còn lớp Kỹ năng sống khung {khung(c['parts']['KNS'])} hiện không còn lớp trống, mong ba mẹ thông cảm giúp cô ạ.\nĐể con sớm được học đều đặn, cô đã tìm sẵn các lịch còn trống cho con:\n• Mentor 1-1:\n" + one_lines(De['1-1']) +
               "\n• Kỹ năng sống (toàn bộ lớp cùng khối còn chỗ):\n" + kns_lines(De['KNS']) +
               "\nBa mẹ thấy lịch nào tiện thì nhắn cô nhé, ba mẹ chốt trước một phần cũng được ạ.\n- Với buổi Mentor 1-1: nếu các lịch trên chưa hợp lý, ba mẹ cho cô biết thêm giờ con rảnh, cô sẽ cố gắng tìm mentor phù hợp cho con.\n- Với lớp Kỹ năng sống: các lớp hiện đã ổn định lịch, nên cô mong ba mẹ thông cảm chọn giúp con 1 trong các lớp còn trống trên để con được học ngay cùng các bạn ạ.")
        tpl = 'M05'
    elif 'KNS' in De and De['KNS']:
        p = c['parts']['KNS']; st = p['slots'][0].split('-')[0]
        ly = 'hiện không có lớp (các lớp Kỹ năng sống chỉ mở vào giờ chẵn :00 hoặc :30)' if st[3:] not in ('00', '30') else 'hiện không còn lớp trống'
        msg = (head + confirm + f"\nCô rất xin lỗi ba mẹ, lớp Kỹ năng sống khung {(TH[p['days'][0]] + ' ' + st) if len(p['days']) == 1 else (p['slots'][0].replace('-', '–') + ' các ngày ' + ', '.join(TH[d] for d in p['days']))} ba mẹ chọn {ly}, mong ba mẹ thông cảm giúp cô ạ.\nĐể con sớm được học cùng các bạn đúng lứa tuổi, cô gửi ba mẹ toàn bộ các lớp cùng khối còn chỗ trống:\n" + kns_lines(De['KNS']) +
               "\nBa mẹ thấy lớp nào tiện thì nhắn cô nhé. Vì các lớp Kỹ năng sống hiện đã ổn định lịch học, cô mong ba mẹ thông cảm cố gắng chọn giúp con 1 trong các lớp còn trống trên, để con được vào học ngay cùng các bạn đúng lứa tuổi ạ.")
        tpl = 'M04' + (' + xác nhận phần đã xếp' if confirm else '')
    elif '1-1' in De:
        msg = (head + confirm + f"\nCô rất xin lỗi ba mẹ, khung {khung(c['parts']['1-1'])} ba mẹ chọn hiện tại các thầy cô đều có lớp dạy, mong ba mẹ thông cảm giúp cô ạ.\nĐể bạn sớm được học đều đặn với mentor phù hợp với mình, cô đã tìm một vài lớp còn lịch trống cho con:\n" + one_lines(De['1-1']) +
               "\nBa mẹ thấy lịch nào tiện thì nhắn cô nhé. Nếu lịch trên không hợp lý, ba mẹ cho cô biết thêm giờ con rảnh, cô sẽ cố gắng xếp lớp phù hợp cho con.")
        tpl = 'M01' + (' + xác nhận phần đã xếp' if confirm else '')
    elif P:
        tpl = ('C01' if band in ('2-3', '4-6') else 'C02' if band in ('7-9', '10-12') else 'C01/C02') + ' (gửi sau khi máy xếp lớp tạo lớp; có phần CLB Thể chất – STT 60)'
    if msg: notes.append(f'Đã nhắn PH: "<tin {tpl.split()[0]} ở trên>" - chờ phản hồi')
    for loai, x in P.items():
        s = x['slot']; lop = s.get('class_name') or f"<mã lớp 1-1 do máy tạo> (mentor {x.get('mentor')})"
        notes.append(f"Đã xếp lớp {lop} - lịch {TH[s['day_label']]}, {s['start_time']}–{s['end_time']} (buổi đầu {d8(x.get('first', s['first_session_at']))})")
    state = 'giữ open (chờ PH)' if msg else ('resolved (sau khi máy tạo lớp + gửi ' + tpl[:3] + ')' if P else 'giữ open (CO kiểm)')
    return msg, tpl, notes, state

def grade(c, D, truth_other, band, notes, state):
    """Chấm nghiêm: đề xuất ∈ lay_lich_trong, đúng khối theo năm sinh, không trùng lịch HS / giữa 2 phần."""
    bad = []; in_llt = True; band_ok = True; clash = False
    prop = []  # (loai, thu, gio, dur, lop)
    for loai, x in D['placed'].items():
        s = x['slot']; prop.append((loai, s['day_label'], s['start_time'], 30 if loai == '1-1' else 60, s.get('class_name'), s.get('class_grade_band'), True))
    for loai, lst in D['deal'].items():
        for it in lst:
            s = it[0] if isinstance(it, tuple) else it
            prop.append((loai, s['day_label'], s['start_time'], 30 if loai == '1-1' else 60, s.get('class_name'), s.get('class_grade_band'), False))
    for (loai, t, g, dur, lop, cb, pl) in prop:
        j = D['R'].get(loai) or {}
        listed = {(s['day_label'], s['start_time']) for s in (j.get('slots', []) + j.get('alternatives', []))}
        if (t, g) not in listed: in_llt = False; bad.append(f'{loai} {t} {g} không có trong lay_lich_trong')
        if loai == 'KNS' and cb and band and cb != band: band_ok = False; bad.append(f'lớp {lop} khối {cb} ≠ khối đã chọn {band}')
        for (l2, t2, g2, lop2) in truth_other:
            if t2 and g2 and overlap((t, g, dur), (t2, g2, 30 if l2 == '1-1' else 60)): clash = True; bad.append(f'{loai} {t} {g} trùng lịch {l2} HS đang có {t2} {g2}')
    pl1 = [x for x in prop if x[0] == '1-1' and x[6]]
    for a in pl1:
        for b in prop:
            if b[0] == 'KNS' and overlap((a[1], a[2], a[3]), (b[1], b[2], b[3])): clash = True; bad.append(f'KNS {b[1]} {b[2]} trùng 1-1 vừa xếp {a[1]} {a[2]}')
    note_ok = bool(notes) and all(re.match(r'^(Sau khi [^:]+: )?(Đã nhắn PH: ".+" - chờ phản hồi|Đã xếp lớp .+ - lịch .+|Chuyển CO: .+ - chưa nhắn PH)$', n, re.S) for n in notes)
    return dict(in_llt=in_llt, band_ok=band_ok, clash=clash, strict_ok=in_llt and band_ok and not clash, note_ok=note_ok, bad=bad, n_prop=len(prop))
