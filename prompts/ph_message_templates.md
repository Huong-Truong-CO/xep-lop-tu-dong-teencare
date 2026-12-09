# Mẫu tin gửi phụ huynh (nháp, người duyệt rồi mới gửi)

**Kênh gửi:** Pancake, nick **«Xếp Lớp - Vận Hành»**, nhắn vào nhóm Zalo của PH và **tag PH** ở đầu tin (`@<tên PH>`). Chỉ nhắn 8h–22h. Repo không chứa id page, id nhóm, token hay tên/SĐT PH.

Quy ước chung (CO chốt): xưng «cô», gọi PH là «ba mẹ», gọi HS là «con» hoặc «bạn» (không dùng «bé»); mở đầu đúng «Cô chào ba mẹ bạn {HS} ạ», **không tự giới thiệu**; chỉ nhắn trong khung 8h–22h. `{HS}` là biến điền tên HS (trong repo này không có tên thật).
Bản đầy đủ toàn bộ kịch bản (M01–M10, P01–P14, N01–N03, C01–C05 và 37 câu hỏi PH & trả lời sẵn), chép nguyên văn từ sheet nội bộ và đã ẩn thông tin: [`docs/kich_ban_nhan_tin.md`](../docs/kich_ban_nhan_tin.md). Dưới đây là các mẫu dùng trong bộ kiểm (văn bản gốc đã bỏ mọi tên/mã thật) và mẫu CO bổ sung sau (M11).

## M01 – 1-1: mentor kín lịch đúng giờ PH chọn, còn lịch khác
```
Cô chào ba mẹ bạn {HS} ạ,
Cô rất xin lỗi ba mẹ, khung {gio_cu} ba mẹ chọn hiện tại các thầy cô đều có lớp dạy, mong ba mẹ thông cảm giúp cô ạ.
Để bạn sớm được học đều đặn với mentor phù hợp với mình, cô đã tìm một vài lớp còn lịch trống cho con:
1. {lua_chon_1}
2. {lua_chon_2}
3. {lua_chon_3}
Ba mẹ thấy lịch nào tiện thì nhắn cô nhé. Nếu lịch trên không hợp lý, ba mẹ cho cô biết thêm giờ con rảnh, cô sẽ cố gắng xếp lớp phù hợp cho con.
```

## M02 – 1-1: không còn mentor trống, hỏi lịch rảnh cả tuần
```
Cô chào ba mẹ bạn {HS} ạ,
Cô rất xin lỗi ba mẹ, khung {gio_cu} ba mẹ chọn hiện tại các thầy cô đều có lớp dạy, cô chưa xếp được mentor phù hợp cho con, mong ba mẹ thông cảm giúp cô ạ.
Để con sớm được học đều đặn với mentor phù hợp với mình, ba mẹ cho cô xin toàn bộ lịch rảnh của con trong tuần nhé:
- Các ngày con có thể học (T2 → CN)
- Khung giờ rảnh từng ngày (vd. T3 sau 19:00, T7 cả sáng)
Ba mẹ gửi càng nhiều khung, cô càng dễ tìm mentor hợp với con. Có lịch là cô sẽ cố gắng xếp lớp phù hợp cho con và báo lại ba mẹ ngay ạ.
```

## M04 – KNS: không có lớp đúng khung PH chọn → gửi TOÀN BỘ lớp cùng khối còn chỗ
```
Cô chào ba mẹ bạn {HS} ạ,
[nếu 1-1 đã xếp được: «Buổi Mentor 1-1 của con cô đã xếp được đúng khung {gio_1_1} ba mẹ chọn ạ.»]
Cô rất xin lỗi ba mẹ, lớp Kỹ năng sống khung {gio_kns} ba mẹ chọn hiện không có lớp [nếu giờ lẻ: (các lớp Kỹ năng sống chỉ mở vào giờ chẵn :00 hoặc :30)], mong ba mẹ thông cảm giúp cô ạ.
Để con sớm được học cùng các bạn đúng lứa tuổi, cô gửi ba mẹ toàn bộ các lớp cùng khối còn chỗ trống:
1. {thu}, {gio} (buổi đầu {ngay})
2. ...
Ba mẹ thấy lớp nào tiện thì nhắn cô nhé. Vì các lớp Kỹ năng sống hiện đã ổn định lịch học, cô mong ba mẹ thông cảm cố gắng chọn giúp con 1 trong các lớp còn trống trên, để con được vào học ngay cùng các bạn đúng lứa tuổi ạ.
```
Ghi chú: ở khung không có lớp, tin ghi «không còn lớp trống» (không ghi «đã đủ sĩ số») vì DB không phân biệt lớp đầy với lớp chưa mở; không hứa mở lớp mới.

## M06 – lịch OB mơ hồ / chưa có → hỏi lại PH (có thể kèm danh sách lớp KNS còn chỗ)
```
Cô chào ba mẹ bạn {HS} ạ. Cảm ơn ba mẹ đã tin tưởng đồng hành cùng TeenCare ạ.
[nếu 1-1 đã xếp: «Buổi Mentor 1-1 của con cô đã xếp được đúng khung {gio_1_1} con chọn ạ.»]
Để xếp lớp Kỹ năng sống (1 buổi/tuần) thật phù hợp với con, ba mẹ chọn giúp cô 1 khung con học được trong các lớp cùng khối còn chỗ nhé:
1. {thu}, {gio} (buổi đầu {ngay})
...
Ba mẹ nhắn kiểu «T3 20:00» là cô hiểu ngay ạ. Có lịch là cô sẽ xếp lớp cho con và báo lại ba mẹ liền ạ.
```

## M10 – PH muốn hoãn ngày bắt đầu / muốn bảo lưu → kịch bản thuyết phục (nguyên văn sheet «AI deal lịch PH»)
```
{nick PH} Cô chào ba mẹ bạn {HS} ạ.
Cô nhận được thông tin {ba mẹ/mẹ} muốn cho con bắt đầu học sau ngày {ngay_muon_hoc}, khi {ly_do}, tức là {ba mẹ/mẹ} muốn bảo lưu khóa học của con trước, đúng không ạ?
Về bảo lưu, cô gửi {ba mẹ/mẹ} quy định của TeenCare (Điều 1 và Điều 4 – Điều khoản sử dụng dịch vụ):
- Thời hạn khóa học được tính từ buổi học đầu tiên, hoặc tối đa 10 ngày kể từ khi kích hoạt tài khoản; nếu muốn lùi ngày bắt đầu thì cần làm bảo lưu.
- Mỗi khóa học chỉ được bảo lưu 1 lần, tối đa 01 tháng tính từ ngày làm bảo lưu; khi bảo lưu gia đình cần cung cấp lý do/bằng chứng chính đáng.
- Hết thời gian bảo lưu mà con chưa học lại thì khóa học vẫn tự động tính thời gian sử dụng.
Chi tiết {ba mẹ/mẹ} xem tại: https://www.teencare.vn/dieukhoan
{Ba mẹ/Mẹ} phản hồi giúp cô: mình vẫn cho con bảo lưu đến sau {ngay_muon_hoc}, hay cho con học luôn ạ? Nếu học luôn, mỗi tuần con chỉ có 1 buổi Kỹ năng sống 1 tiếng và 1 buổi học với mentor 1-1 30 phút, cô sẽ xếp khung giờ nhẹ nhàng để con vẫn giữ được nhịp ôn thi ạ.
```
- Biến: {nick PH} (tag Zalo), {HS}, {ba mẹ/mẹ} (nhóm chỉ có nick mẹ → thân tin gọi «mẹ»), {ngay_muon_hoc}, {ly_do} (vd «con thi khảo sát xong»)
- PH chọn **học luôn** → hỏi lịch như bình thường (M06 / `lay_lich_trong`).
- PH **vẫn nhất quyết bảo lưu** → lên **ticket Intercom MỚI** (tìm/gắn contact bằng **SĐT HS**; mô tả: **mã HS + chi tiết vấn đề**), ticket type **«Bảo lưu»** (**không chọn Assignee / Team inbox** – Intercom tự chuyển theo ticket type) → ticket «Xếp lớp tự động» hiện tại: **note lại thông tin, gồm việc đã lên ticket mới (kèm id/link ticket mới), rồi RESOLVE** – không đổi type ticket xếp lớp; không xếp lớp (rule STT 70).
- Toàn bộ kịch bản trong sheet (32 mẫu tin + 37 câu hỏi PH & trả lời sẵn): [`docs/kich_ban_nhan_tin.md`](../docs/kich_ban_nhan_tin.md).

## M11 – Đang deal lịch, PH muốn hoàn học phí / dừng học / khiếu nại (Sale, mentor, dịch vụ) (CO bổ sung 07/12, mở rộng khiếu nại mentor 16:31)
```
Dạ em xin phép ghi nhận thông tin từ phía gia đình và báo lại nhà trường để, sau đó sẽ phản hồi lại gia đình trong thời gian sớm nhất. Em xin phép gửi gia đình mình file điều khoản dịch vụ, để cập nhật thông tin quyền lợi trước ạ
https://www.teencare.vn/dieukhoan
```
- Nguyên văn CO đưa; dòng cuối là link điều khoản dịch vụ (chỗ CO ghi «gắn link điều khoản dịch vụ»).
- Sau khi gửi → dừng deal lịch, lên **ticket Intercom MỚI** (tìm/gắn contact bằng **SĐT HS**; mô tả: **mã HS + chi tiết vấn đề**), ticket type **«Hoàn phí trong giai đoạn chưa xếp lớp»** (**không chọn Assignee / Team inbox** – Intercom tự chuyển theo ticket type) → ticket «Xếp lớp tự động» hiện tại: **note lại thông tin, gồm việc đã lên ticket mới (kèm id/link ticket mới), rồi RESOLVE** – không đổi type ticket xếp lớp; không tự trả lời thêm về học phí / quyền lợi (rule STT 71).

## P09 + ticket «Mở lớp KNS» – Lớp KNS full, PH không nhận lớp khác (CO bổ sung 09/12, rule STT 74)
Điều kiện: lớp KNS đúng khối ở khung PH muốn đã full 10/10 (tính cả bảo lưu), không còn lớp cùng khối trống ở khung đó, PH đã từ chối dứt khoát toàn bộ lớp cùng khối còn chỗ sau khi thuyết phục (P14). PH hay nói: «Con chỉ học được đúng giờ đó thôi» / «Mở lớp giờ đó cho con đi» (Q09).
```
Dạ cô hiểu rồi ạ, cô cảm ơn ba mẹ đã chia sẻ rõ lịch của con. Cô rất xin lỗi vì hiện chưa có lớp Kỹ năng sống còn trống phù hợp với khung {gio_PH}, mong ba mẹ thông cảm giúp cô ạ.
Cô đã ghi nhận mong muốn của ba mẹ và chuyển bộ phận phụ trách xem xét, có thông tin cô sẽ báo lại ba mẹ ngay. Trong thời gian này, nếu con sắp xếp được 1 trong các lớp còn trống cô gửi trước đó, ba mẹ cứ nhắn cô để con được vào học sớm nhé ạ.
```
- Tin PH giữ nguyên P09 (không hứa mở lớp, không hứa ngày).
- Sau khi gửi → lên **ticket Intercom MỚI** (tìm/gắn contact bằng **SĐT HS**; mô tả: **mã HS + khối, thứ + giờ PH muốn, lớp đã full (sĩ số), các khung đã đề xuất PH từ chối, đã gửi P09**), ticket type **«Mở lớp KNS»** (**không chọn Assignee / Team inbox** – Intercom tự chuyển theo ticket type).
- Ticket «Xếp lớp tự động»: note gồm id/link ticket «Mở lớp KNS»; phần Mentor 1-1 vẫn xếp nếu đã chốt (tin chốt C01/C02 thiếu link KNS → need_check); resolve khi 1-1 xong hoặc không có 1-1, 1-1 còn deal thì chưa resolve. Dựng kế hoạch: `ke_hoach_mo_lop_kns` (`src/chuyen_ticket.py`).

## C01 / C02 – Tin chốt lịch: biến cần điền (nội dung mẫu: nguyên văn trong [`docs/kich_ban_nhan_tin.md`](../docs/kich_ban_nhan_tin.md), không sửa)
- C01: HS khối 2-3 / 4-6 (link Thể chất lớp Kid); C02: HS khối 7-9 / 10-12 (link Thể chất lớp Teen, mỗi link kèm mã GV).
- {HS}, {ma_HS}
- {thu_KNS}, {gio_bat_dau_KNS}, {gio_ket_thuc_KNS}, {ngay_KNS}, **{link_meet_KNS}**: lớp KNS vừa xếp; link = meeting_url buổi hợp lệ đầu của lớp (cột `link_meet`, SQL `01_kns_lop_trong`).
- {thu_1_1}, {gio_bat_dau_1_1}, {gio_ket_thuc_1_1}, {ngay_1_1}, **{link_meet_1_1}**: lớp Mentor 1-1 vừa tạo bằng «Xếp lớp» (STT 33); link lấy ngay từ kết quả tạo lớp, không kèm link thì đọc lại buổi 1-1 đầu (`src/sql/04_link_meet_1_1_lop_moi.sql.tpl`, chỉ SELECT).
- {link_meet_clb} ×3 (+ ({ma_gv}) ×3 ở C02): 3 link CLB Thể chất cố định theo khối (STT 60), theo dòng «Lịch lớp thể chất» tab RULE XỬ LÝ SỐ.
- Thứ tự: chốt lịch → tạo lớp 1-1 + lấy link → xếp KNS + lấy link → gửi C01/C02 (rule STT 72). **Thiếu bất kỳ link nào → không gửi, need_check.** Dựng nháp: `src/tin_chot_lich.py` (`dung_tin_chot`).

## Mẫu note ticket (audit log, thay CRM)
- `Đã nhắn PH: "<nội dung tin>" - chờ phản hồi`
- `PH chọn <lịch>`
- `Đã xếp lớp <mã lớp> - lịch <thứ, giờ> (buổi đầu dd/mm)` → chuyển ticket sang resolved
- `Chuyển CO: <lý do: nghi quá hạn học phí / chưa có hồ sơ LMS / deal chưa thanh toán ...> - chưa nhắn PH`
- Mô tả ticket mới (cả 2 nhánh): `Mã HS: <mã HS>` + `Chi tiết: <vấn đề>` (bảo lưu: lý do, thời gian bảo lưu PH muốn, ngày học lại dự kiến; hoàn phí: yêu cầu, tóm tắt nội dung PH nhắn, tin M11 đã gửi)
- `PH nhất quyết bảo lưu - chi tiết: <...> - đã lên ticket mới type «Bảo lưu»: <id/link ticket mới> - không xếp lớp - resolve ticket này (rule STT 70)` → resolve ticket xếp lớp
- `Đã nhắn PH mẫu M11 (kèm link điều khoản) - PH muốn hoàn phí / dừng học / khiếu nại (Sale, mentor) - chi tiết: <...> - đã lên ticket mới type «Hoàn phí trong giai đoạn chưa xếp lớp»: <id/link ticket mới> - không xếp lớp - resolve ticket này (rule STT 71)` → resolve ticket xếp lớp
- `Trước giai đoạn deal lịch - thông tin <hoàn phí / dừng học / khiếu nại>: <chi tiết> - chưa nhắn PH, chưa lên ticket mới - hẹn 24h sau check lại` → không resolve, không nhắn PH (rule STT 73; bảo lưu không dùng mẫu này – STT 70)
- `PH hỏi học phí / gói: <tóm tắt câu hỏi> - không trả lời, để Sale trả lời` (rule STT 43)
- Mô tả ticket «Mở lớp KNS»: `Mã HS: <mã HS>` + `Chi tiết: PH cần mở lớp KNS khối <khối> - lịch PH muốn: <thứ giờ>` + `Lớp đã full ở khung này: <mã lớp> (10/10, gồm bảo lưu)` + `Các khung đã đề xuất, PH từ chối: <...>` + `Đã gửi PH tin P09`
- `KNS khối <khối> - lịch PH muốn <thứ giờ>: lớp đã full, PH từ chối các lớp còn chỗ - đã gửi PH P09 - đã lên ticket mới type «Mở lớp KNS»: <id/link> - [Đã xếp lớp Mentor 1-1 <mã lớp> - tin chốt C01/C02 chờ lớp KNS (need_check) -] KNS theo dõi ở ticket «Mở lớp KNS» - resolve ticket này (rule STT 74)` (1-1 còn deal: `... - phần Mentor 1-1 đang deal, chưa resolve`)
