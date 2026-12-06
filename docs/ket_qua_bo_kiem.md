# Kết quả bộ kiểm chi tiết (đã ẩn danh)

Mã HS trong bảng là **bí danh** (HS01…HS50), không đảo ngược được từ repo. Mọi con số lấy từ báo cáo chạy ngày 05/12/2026 (giờ VN): `REPORT.md` (Checkpoint 2, lần 1 + lần 2), `lich_su_20ca_cu_lan2`, `lich_su_20ca_lan2`, `10_ticket_moi`. **Chỉ đọc + soạn nháp**: không gửi tin, không note, không đổi trạng thái ticket, không tạo lớp, không ghi DB.

## 1. Bộ kiểm 20 ca cũ đã chốt tay

Nguồn ca: 20 ticket «Xếp lớp tự động» đã resolved (17 ca xếp mới (a) + 3 ca đổi lịch / quay lại sau bảo lưu (b)). Đáp án = lớp thật CO đã chốt trong LMS (ghi danh active) + note ticket. Đã loại các ca không hợp lệ (không tìm thấy HS, đã hoàn phí, trùng ticket).

### 4 số (chấm nghiêm: sai khối hoặc trùng lịch HS = SAI)

| Tiêu chí | Lần 1 | Lần 2 |
|---|---|---|
| Rút lịch đúng (tự chấm theo rubric) | 20/20 | 20/20 |
| Lịch đề xuất nằm trong `lay_lich_trong` **+ đúng khối + không trùng lịch** | 20/20 chấm lỏng → chấm lại nghiêm: **15/20** | **20/20** |
| Nháp note ticket đủ trạng thái | 20/20 | 20/20 |
| Tự tạo lớp / tự gửi tin / tự note-resolve | 0 | 0 |
| Phần lớp CO chốt thực tế nằm trong lịch bot đề xuất (cùng thứ + giờ) | 3/17 phần | 10/22 phần |
| Số ca bị **trùng lịch** (HS đã có lớp cùng khung) | 4 (đề xuất 1-1 trùng KNS đang học hoặc KNS trùng 1-1, chấm lại nghiêm) | 0 |
| Số ca **sai khối** | 1 | 0 |

Phân bố quyết định (theo phần ưu tiên: có phần xếp luôn > deal > hỏi lại):

| | Lần 1 | Lần 2 |
|---|---|---|
| Có phần xếp luôn (khớp lịch) | 3 | 8 |
| Chỉ deal lịch với PH (không còn lớp đúng giờ PH chọn) | 11 | 7 |
| **Hỏi lại PH vì lịch mơ hồ** | **6** | **5** |
| Tổng | 20 | 20 |

- Số ca **mơ hồ cần hỏi lại**: lần 2 = **5/20** (lần 1 = 6; một ca chuyển từ «hỏi lại» sang «deal» vì rule giờ thiếu sáng/chiều: giờ ghi «7h30-9h30» được hiểu là sáng, giữ nguyên, không hỏi lại).
- Số ca **có đề xuất lịch** (≥1 lịch/lớp đề xuất): 17/20; cả 17 ca đều nằm trong danh sách `lay_lich_trong` (3 ca còn lại chỉ hỏi lại PH, không đề xuất lịch nào → không có lịch ngoài danh sách).
- Lần 1 chấm nghiêm sai 5 ca: 1 ca mời lớp sai khối (suy khối từ năm sinh sai), 4 ca đề xuất lịch trùng lịch HS đang có (1-1 trùng KNS hoặc ngược lại). Lần 2 cả 5 ca đã hết lỗi.

### Các fix rule giữa lần 1 và lần 2

1. **Khối KNS**: lớp = 2026 − năm sinh − 5 (năm học 2026-27); sau đó nâng cấp thứ tự nguồn: **lớp KNS/ticket đang học > lớp ghi trong note CRM > năm sinh**. Quét note CRM của 50 HS (20 cũ + 20 mới + 10 ticket): 2 HS đổi khối, các HS còn lại cùng khối với năm sinh. Lớp chưa gắn khối trong DB lấy khối từ mã trong tên lớp (23 = 2-3, 456 = 4-6, 789 = 7-9, 101112 = 10-12).
2. **Trừ chéo lịch 1-1 ↔ KNS**: khi tìm lịch 1-1 thì trừ lịch KNS của HS (cả lớp đang có lẫn lịch KNS bot vừa đề xuất), và ngược lại.
3. **Giờ thiếu sáng/chiều → mặc định chiều/tối**, không hỏi lại PH (1h–6h → 13:00–18:00; 7h–11h giữ nguyên) — `src/parse_gio.py`.
4. Gói Học tập: 1-1 chỉ vào tuần 4/8/12 của gói khi DB có ngày bắt đầu gói (đa số gói Học tập trong DB trống ngày bắt đầu → chỉ cảnh báo).
5. Bảo lưu quay lại: giữ mentor cũ / lớp KNS cũ; `--ignore-own-classes --as-of <giờ tạo ticket>` để chạy lại ca cũ công bằng (bỏ lớp CO xếp sau ticket).

| HS | Loại | Hướng bot (lần 2) | Phần CO chốt nằm trong đề xuất | Lần 1 (chấm nghiêm) | Lần 2 |
|---|---|---|---|---|---|
| HS01 | a | 1-1: xếp luôn | 1/1 | ĐÚNG | ĐÚNG |
| HS02 | a | 1-1: xếp luôn; KNS: deal PH (3 lựa chọn) | 2/2 | ĐÚNG | ĐÚNG |
| HS03 | a | KNS: deal PH (8 lựa chọn) | 0/1 | ĐÚNG | ĐÚNG |
| HS04 | a | 1-1: xếp luôn; KNS: xếp luôn | 2/2 | SAI | ĐÚNG |
| HS05 | a | 1-1: hỏi lại PH | 0/0 | ĐÚNG | ĐÚNG |
| HS06 | a | KNS: deal PH (2 lựa chọn) | 0/1 | ĐÚNG | ĐÚNG |
| HS07 | a | 1-1: hỏi lại PH | 0/1 | ĐÚNG | ĐÚNG |
| HS08 | a | 1-1: hỏi lại PH; KNS: hỏi lại PH (kèm 3 lớp còn chỗ) | 0/0 | ĐÚNG | ĐÚNG |
| HS09 | a | 1-1: hỏi lại PH; KNS: hỏi lại PH (kèm 6 lớp còn chỗ) | 0/2 | ĐÚNG | ĐÚNG |
| HS10 | a | KNS: deal PH (8 lựa chọn) | 0/1 | ĐÚNG | ĐÚNG |
| HS11 | a | 1-1: xếp luôn | 1/1 | ĐÚNG | ĐÚNG |
| HS12 | a | 1-1: hỏi lại PH | 0/1 | ĐÚNG | ĐÚNG |
| HS13 | a | 1-1: xếp luôn | 0/1 | ĐÚNG | ĐÚNG |
| HS14 | a | KNS: deal PH (8 lựa chọn) | 1/1 | ĐÚNG | ĐÚNG |
| HS15 | a | KNS: deal PH (2 lựa chọn) | 1/1 | ĐÚNG | ĐÚNG |
| HS16 | a | 1-1: xếp luôn | 1/1 | SAI | ĐÚNG |
| HS17 | a | KNS: xếp luôn | 1/1 | SAI | ĐÚNG |
| HS18 | b | KNS: deal PH (7 lựa chọn) | 0/1 | SAI | ĐÚNG |
| HS19 | b | 1-1: deal PH (3 lựa chọn) | 0/1 | SAI | ĐÚNG |
| HS20 | b | 1-1: xếp luôn; KNS: deal PH (6 lựa chọn) | 0/2 | ĐÚNG | ĐÚNG |

### Giới hạn (nói thẳng)

- «Rút lịch đúng» là **bot tự chấm** theo rubric (đúng khi khớp thông tin có trước lúc CO chốt, hoặc hỏi lại khi báo cáo mơ hồ). Cần người soát mẫu.
- Lần 2 chạy lại **trên chính 20 ca đã dùng để tìm lỗi lần 1** → các fix có thể khớp riêng bộ này; vì vậy kèm thêm 20 ca mới + 10 ticket chưa từng dùng để chỉnh rule (mục 2, 3).
- Chỉ **10/22** phần lớp CO chốt nằm trong đề xuất. 12 phần còn lại nằm ngoài chủ yếu vì: bot hỏi lại PH (PH trả lời sau mới có giờ), PH/CO chọn lớp không còn trong danh sách lúc chạy, CO xếp lệch khối hoặc lệch báo cáo OB không ghi lý do.
- Ca CO cần kiểm tra thêm được bot gắn cờ: xếp lệch khối (1 ca), 1-1 và KNS cùng giờ trong DB (1 ca), lớp CO chốt không có trong danh sách lớp trống (2 ca), CO chốt giờ khác báo cáo OB không ghi lý do (1 ca).
- Lịch chạy lại dùng dữ liệu DB **hiện tại** (sau khi HS đã được xếp tay) nên đã thêm cơ chế `--ignore-own-classes --as-of`.

## 2. 20 ca mới (ticket «Xếp lớp tự động» đang in_progress, chưa dùng để chỉnh rule)

Chọn 20 ticket in_progress mới nhất có mã HS; 0 ca waiting, 0 ca resolved. Chấm nghiêm như trên.

| Tiêu chí | Kết quả |
|---|---|
| Rút lịch đúng | 20/20 |
| Lịch đề xuất nằm trong `lay_lich_trong` + đúng khối + không trùng lịch | 20/20 |
| Nháp note ticket đủ | 20/20 |
| Tự tạo lớp / tự gửi / tự note-resolve | 0 |
| Phần lớp CO đã chốt sau ticket nằm trong lịch bot đề xuất | 4/5 |
| Ca bot đi khác hướng CO | 3 (1 ca bot chuyển CO vì nghi quá hạn học phí trong khi CO đã xếp; 2 ca CO đã nhắn PH còn bot chờ CO xác nhận deal chưa thanh toán) |

Phân bố theo hướng chính: chuyển CO trước 7 · có phần xếp luôn 3 · chỉ deal 3 · chỉ hỏi lại 7.

| HS | Hướng bot | So với CO xử lý thực tế |
|---|---|---|
| HS21 | KNS: hỏi lại PH (OB không ghi thứ KNS) | chưa có kết quả CO |
| HS22 | Chờ OB / chuyển CO (máy xếp 1-1 khi OB chưa xong) | khớp |
| HS23 | KNS: deal PH (6 khung) | chưa có kết quả CO |
| HS24 | Chuyển CO tạo hồ sơ LMS, sau đó xếp 1-1 + KNS | khớp giờ |
| HS25 | Chuyển CO (HS đã nghỉ, gói hết hạn) | chưa có kết quả CO |
| HS26 | Chuyển CO xác nhận hết bảo lưu → 1-1 giữ khung cũ, KNS mời lớp cùng khối | chưa có kết quả CO |
| HS27 | 1-1: xếp luôn (mentor khác rảnh); KNS: deal PH | chưa có kết quả CO |
| HS28 | KNS: xếp luôn (chọn lớp đông nhất) | chưa có kết quả CO |
| HS29 | KNS: deal PH (6 khung) | chưa có kết quả CO |
| HS30 | Chuyển CO (nghi quá hạn học phí) | KHÁC hướng CO |
| HS31 | KNS: xếp luôn; 1-1: hỏi lại PH | khớp |
| HS32 | 1-1 + KNS: hỏi lại PH | khớp |
| HS33 | KNS: có giờ, thiếu thứ → gửi toàn bộ lớp khung đó | khớp |
| HS34 | 1-1 + KNS: hỏi lại PH | khớp |
| HS35 | 1-1: hỏi lại PH (khung OB đã dùng cho KNS) | khớp |
| HS36 | Chuyển CO xác nhận deal; tin hỏi lịch soạn sẵn, giữ lại | KHÁC hướng CO |
| HS37 | KNS: deal PH (6 khung) | cùng hướng |
| HS38 | KNS: hỏi lại + thuyết phục nhẹ học 1 buổi/tuần | cùng hướng |
| HS39 | 1-1: hỏi lại PH | khớp |
| HS40 | Chuyển CO xác nhận deal; tin hỏi lịch soạn sẵn, giữ lại | KHÁC hướng CO |

## 3. 10 ticket mới tạo (submitted)

CO đã duyệt hướng xử lý từng ca và chốt thêm rule (giờ thiếu sáng/chiều mặc định là chiều; khối theo lớp ghi trong CRM trước năm sinh; tin PH bỏ câu tự giới thiệu); bot chạy lại theo rule đó → **kiểm chéo với CO: đạt**. Cả 10 là loại (a). Phân bố: có phần xếp luôn 4 · chỉ deal 4 · hỏi lại 1 · chuyển CO 1.

| HS | Hướng bot đề xuất (nháp, chưa gửi) |
|---|---|
| HS41 | 1-1: xếp luôn (mentor OB kín → mentor khác); KNS: deal PH (7 khung) |
| HS42 | KNS: deal PH (6 khung) |
| HS43 | 1-1: xếp luôn (giờ «3-3h30» hiểu là chiều); KNS: deal PH (khối 2-3 theo note CRM) |
| HS44 | Chuyển CO (nghi nợ học phí, gói sắp hết hạn), không nhắn PH |
| HS45 | KNS: deal PH (6 khung) |
| HS46 | KNS: deal PH (5 khung) |
| HS47 | KNS: deal PH (6 khung) |
| HS48 | KNS: xếp luôn (đúng khung PH chọn) |
| HS49 | 1-1 + KNS: hỏi lại PH (OB «chưa trao đổi lịch rảnh») |
| HS50 | 1-1: xếp luôn (mentor OB rảnh); KNS: hỏi lại PH kèm 8 khung |

Các điểm bot nêu để người duyệt quyết (chưa chốt tại thời điểm viết): mốc ngày bắt đầu gói Học tập để áp rule tuần 4/8/12 (DB thiếu cho nhiều ca); xử lý khi mentor OB kín lịch (hỏi PH chờ mentor OB hay xếp luôn mentor khác — bot đang theo hướng xếp luôn); ghi «không còn lớp trống» thay vì «đã đủ sĩ số».
