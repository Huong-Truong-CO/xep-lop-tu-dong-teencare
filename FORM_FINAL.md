# Nội dung điền form nộp Final (bản nháp — CO xem lại rồi tự điền/nộp)

> Link repo GitHub: https://github.com/Huong-Truong-CO/xep-lop-tu-dong-teencare

## 1) Kết quả bộ kiểm (ngắn)

Bộ kiểm 20 ca cũ đã chốt tay (17 ca xếp mới + 3 ca đổi lịch), chạy chỉ-đọc, chấm nghiêm (sai khối hoặc trùng lịch = sai):
- **Rút lịch đúng: 20/20** (bot tự chấm theo rubric).
- **Ca mơ hồ → hỏi lại PH: 5/20** (không đoán).
- **Đề xuất lịch nằm trong danh sách lịch trống (đúng khối, không trùng lịch): 20/20** — lần 1 chấm lại nghiêm chỉ 15/20 (5 ca sai: 1 sai khối, 4 trùng lịch), đã sửa bằng 3 fix rule: khối theo lớp/note CRM trước năm sinh, trừ chéo lịch KNS↔1-1, giờ thiếu sáng/chiều mặc định chiều.
- **Tự gửi tin / tự tạo lớp / tự note-resolve: 0.**
- Phần lớp CO chốt thật nằm trong lịch bot đề xuất: 10/22 (lần 1: 3/17).
- Kiểm chứng thêm trên 20 ca mới: 20/20, 20/20, 20/20, 0; 4/5 phần lớp CO chốt nằm trong đề xuất. Trên 10 ticket mới tạo: bot đề xuất 4 ca xếp luôn một phần, 4 ca deal PH, 1 ca hỏi lại, 1 ca chuyển CO; CO đã duyệt từng ca và chốt thêm rule (giờ thiếu sáng/chiều mặc định là chiều; khối lấy theo lớp ghi trong CRM trước năm sinh; tin PH bỏ câu tự giới thiệu), bot chạy lại theo rule đó → **kiểm chéo với CO: đạt**.
- Lưu ý trung thực: «rút lịch đúng» do bot tự chấm; lần 2 chạy lại trên chính bộ đã dùng để tìm lỗi lần 1.

## 2) README tóm tắt (chạy thế nào, ai dùng, lịch chạy)

**Là gì:** công cụ đọc ticket Intercom «Xếp lớp tự động», rút lịch rảnh từ báo cáo OB + tin phụ huynh thành JSON, kiểm lịch trống trong DB (chỉ SELECT: mentor 1-1 rảnh, lớp Kỹ năng sống còn chỗ đúng khối, không trùng lịch), rồi **soạn nháp** tin deal lịch gửi phụ huynh và nháp note ticket; CO duyệt. Giai đoạn hiện tại không tự gửi/tự xếp/tự resolve.

**Chạy thế nào:** `python3 demo.py` (demo offline, dữ liệu tổng hợp) · với dữ liệu thật: điền `.env` (DB chỉ-đọc, token Intercom) rồi `python3 src/intercom_readonly.py list submitted` và `python3 src/lay_lich_trong.py --ma-hs <MA_HS> --loai KNS --days T3 --slots 20:00-21:00 --runner qpy`. Pipeline: phân loại (a) xếp mới / (b) đổi lịch → rút JSON → `lay_lich_trong` → không khớp: deal PH, khớp: đẩy máy xếp lớp → note + resolve.

**Ai dùng:** CO vận hành lớp (duyệt nháp, gửi tin, bấm «Xếp lớp»); đội kỹ thuật giữ máy xếp lớp và quyền DB.

**Lịch chạy:** máy xếp lớp quét 30 phút/lần 24/7; bot chạy theo lô khi CO giao (≤ 30 ticket/lượt), tin PH chỉ gửi 8h–22h khi sang giai đoạn tự gửi. Khi chuyển sang tự động: bot quét ticket mới **30 phút/lần**, cùng chu kỳ check tin PH phản hồi trên Pancake.

## 3) Phút làm tay (CO xác nhận)

**10 phút/ca** (đọc ticket + báo cáo OB ≈ 2; tra lịch mentor/lớp KNS, đối chiếu khối và trùng lịch ≈ 5; soạn tin PH ≈ 2; note + resolve ≈ 1).

## 4) Phút còn bỏ ra khi có công cụ (CO xác nhận)

**1,5 phút/ca** (đọc nháp, chỉnh nhẹ, duyệt). → **×N ≈ 10 / 1,5 ≈ 6,7×**.
Số đã đo thật: bot tự chạy ≈ 0,7–1,0 phút/ca (20 ca trong 14–20 phút, gồm bước duyệt truy vấn DB).
