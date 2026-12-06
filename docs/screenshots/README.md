# Ảnh demo (đã có 5 ảnh; video tùy chọn: chưa có)

Chụp từ lần chạy thật hoặc từ `python3 demo.py`; **che trước khi commit**: tên và SĐT PH/HS, mã HS thật, id ticket, tên nhóm chat, tên mentor, URL nội bộ, thanh địa chỉ/tab. Ảnh gốc chưa che bỏ vào `docs/screenshots/_raw/` (đã nằm trong `.gitignore`).

| File | Nội dung | Trạng thái |
|---|---|---|
| `01_ticket_intercom.png` | 1 ticket «Xếp lớp tự động» (tiêu đề + lý do máy không xếp được + báo cáo OB), đã che mã HS/tên/SĐT | ✅ có |
| `02_prompt_va_json.png` | Prompt rút lịch (`prompts/parse_ob_ph.md`) + JSON bot trả về cho 1 tin PH/báo cáo OB mẫu | ✅ có |
| `03_demo_terminal.png` | Kết quả chạy `python3 demo.py` (báo cáo OB mẫu → JSON → `lay_lich_trong` → đề xuất + nháp tin PH) — có sẵn nội dung ở `docs/demo_output.txt` | ✅ có |
| `04_nhap_tin_note.png` | Nháp tin PH + nháp note ticket cho 1 ca deal lịch (đã che tên) | ✅ có |
| `05_ket_qua_bo_kiem.png` | Bảng 4 số của bộ kiểm 20 ca (lần 1 vs lần 2) trong `docs/ket_qua_bo_kiem.md` | ✅ có |
| (tùy chọn) `demo.mp4` | Video ≤ 1 phút: dán 1 tin PH mẫu → thấy JSON → đề xuất lịch | chưa có |

Ảnh 02–05 dựng từ nội dung thật trong repo (`prompts/parse_ob_ph.md`, output chạy `python3 demo.py`, README mục 5). Ảnh 01 dựng lại từ 1 ticket thật trên Intercom (đọc chỉ-đọc), đã che mã HS (→ HS_DEMO), SĐT PH, số ticket, người nhận.
