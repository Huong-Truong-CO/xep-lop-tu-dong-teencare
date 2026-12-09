#!/usr/bin/env python3
"""Demo offline (dữ liệu TỔNG HỢP, không cần DB): báo cáo OB mẫu -> JSON rút lịch -> lay_lich_trong -> đề xuất + nháp tin.
Chạy: python3 demo.py   (in ra màn hình; dùng để chụp ảnh cho docs/screenshots/03_demo_terminal.png)"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'src'))
from parse_ob_ph import parse_ob_ph
from lay_lich_trong import lay_lich_trong, read_tsv

OB = "Mentor 1-1: thứ 7, 3-3h30. KNS: thứ 3, 20h."   # báo cáo OB mẫu (tổng hợp)
print('1) Báo cáo OB mẫu :', OB)

# Bước rút lịch: gọi hàm thật src/parse_ob_ph.py (có LLM_API_KEY → LLM theo prompts/parse_ob_ph.md; không có → luật offline, "_source" ghi rõ)
extract = parse_ob_ph(OB, student_id='HS_DEMO')
print('2) JSON rút lịch  :', json.dumps(extract, ensure_ascii=False))

p11, pk = extract['per_part']['1-1'], extract['per_part']['KNS']
r11 = lay_lich_trong('HS_DEMO', p11['preferred_days'], p11['preferred_time_slots'], '1-1', rows=read_tsv(os.path.join(HERE, 'data/sample/one_to_one_rows_synthetic.tsv')))
rk = lay_lich_trong('HS_DEMO', pk['preferred_days'], pk['preferred_time_slots'], 'KNS', rows=read_tsv(os.path.join(HERE, 'data/sample/kns_rows_synthetic.tsv')))
print('3) lay_lich_trong 1-1 :', r11['status'], '-', r11['case'], '-', [(s['day_label'], s['start_time'], len(s['mentor_candidates'])) for s in r11['slots']])
print('   lay_lich_trong KNS :', rk['status'], '- khối', rk['grade_band'], '- khung khác còn chỗ:', [(s['day_label'], s['start_time'], f"{s['enrolled']}/{s['capacity']}") for s in rk['alternatives']])

print('4) Đề xuất:')
if r11['status'] == 'ok':
    s = r11['slots'][0]; print(f"   1-1  -> XẾP LUÔN {s['day_label']} {s['start_time']} (mentor khác rảnh đúng giờ)")
if rk['status'] == 'no_match':
    print('   KNS  -> DEAL PH: gửi toàn bộ lớp cùng khối còn chỗ (mẫu M04); không tự xếp khung gần nhất')
    lines = '\n'.join(f"{i+1}. {s['day_label']}, {s['start_time']}–{s['end_time']}" for i, s in enumerate(sorted(rk['alternatives'], key=lambda s: (s['day_of_week'], s['start_time']))))
    msg = ["Cô chào ba mẹ bạn {HS} ạ,", "Buổi Mentor 1-1 của con đã xếp được đúng khung thứ 7 15:00 ba mẹ chọn ạ.",
           "Cô rất xin lỗi ba mẹ, lớp Kỹ năng sống khung thứ 3 20:00 hiện không còn lớp trống, mong ba mẹ thông cảm giúp cô ạ.",
           "Cô gửi ba mẹ toàn bộ các lớp cùng khối còn chỗ:"] + lines.split('\n') + ["Ba mẹ thấy lớp nào tiện thì nhắn cô nhé."]
    print('   Nháp tin PH:\n' + '\n'.join('   | ' + l for l in msg))
print('5) Nháp note ticket: Đã nhắn PH: "<tin trên>" - chờ phản hồi | Đã xếp lớp <mã lớp 1-1 do máy tạo> - lịch thứ 7, 15:00–15:30')
print('6) Nếu PH đã được thuyết phục (P14) mà vẫn từ chối dứt khoát mọi lớp KNS còn chỗ (rule STT 74, dữ liệu giả):')
from chuyen_ticket import ke_hoach_mo_lop_kns
km = ke_hoach_mo_lop_kns(ma_hs='HS_DEMO', sdt_hs='0900000000', khoi=str(rk['grade_band']), lich_ph_muon='thứ 3 20:00',
                         lop_full=[{'ma_lop': 'KNS_DEMO_T3_20', 'si_so': 10, 'suc_chua': 10}],
                         khung_da_de_xuat=[f"{s['day_label']} {s['start_time']}" for s in sorted(rk['alternatives'], key=lambda s: (s['day_of_week'], s['start_time']))],
                         ph_tu_choi_dut_khoat=True, phan_1_1='da_xep', ma_lop_1_1='<mã lớp 1-1 do máy tạo>')
print('   Tin PH (P09):\n' + '\n'.join('   | ' + l for l in km['tin_gui_ph'].split('\n')))
print(f"   Ticket MỚI (nháp, không tạo thật): type «{km['ticket_moi']['ticket_type']}», contact theo SĐT HS, không Assignee/Team inbox")
print('\n'.join('   | ' + l for l in km['ticket_moi']['mo_ta'].split('\n')))
print(f"   Ticket «Xếp lớp tự động»: resolve={km['ticket_xep_lop']['resolve']} - note: {km['ticket_xep_lop']['note_mau']}")
print('7) Chế độ hiện tại: CHỈ NHÁP – tự gửi tin / tự tạo lớp / tự tạo ticket / tự note-resolve = 0')
