#!/usr/bin/env python3
"""Demo offline (dữ liệu TỔNG HỢP, không cần DB): báo cáo OB mẫu -> JSON rút lịch -> lay_lich_trong -> đề xuất + nháp tin.
Chạy: python3 demo.py   (in ra màn hình; dùng để chụp ảnh cho docs/screenshots/03_demo_terminal.png)"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'src'))
from parse_gio import parse_khung
from lay_lich_trong import lay_lich_trong, read_tsv

OB = "Mentor 1-1: thứ 7, 3-3h30. KNS: thứ 3, 20h."   # báo cáo OB mẫu (tổng hợp)
print('1) Báo cáo OB mẫu :', OB)

# Bước rút lịch (trong pipeline thật do LLM parser làm theo prompts/parse_ob_ph.md; ở demo gán tay kết quả mong đợi, giờ chuẩn hoá bằng parse_gio)
g11 = parse_khung('3-3h30'); gk = parse_khung('20h')
extract = {"student_id": "HS_DEMO", "reason_for_reschedule": "KNS: không có lớp khối 4-6 T3 20:00",
           "per_part": {"1-1": {"preferred_days": ["T7"], "preferred_time_slots": [f"{g11[0]}-{g11[1]}"]},
                        "KNS": {"preferred_days": ["T3"], "preferred_time_slots": ["20:00-21:00"]}},
           "need_clarify": False}
print('2) JSON rút lịch  :', json.dumps(extract, ensure_ascii=False))

r11 = lay_lich_trong('HS_DEMO', ['T7'], [f"{g11[0]}-{g11[1]}"], '1-1', rows=read_tsv(os.path.join(HERE, 'data/sample/one_to_one_rows_synthetic.tsv')))
rk = lay_lich_trong('HS_DEMO', ['T3'], ['20:00-21:00'], 'KNS', rows=read_tsv(os.path.join(HERE, 'data/sample/kns_rows_synthetic.tsv')))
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
print('6) Chế độ hiện tại: CHỈ NHÁP – tự gửi tin / tự tạo lớp / tự note-resolve = 0')
