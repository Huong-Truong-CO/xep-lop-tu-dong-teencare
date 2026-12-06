# Mẫu tin gửi phụ huynh (nháp, người duyệt rồi mới gửi)

Quy ước chung (CO chốt): xưng «cô», gọi PH là «ba mẹ», gọi HS là «con» hoặc «bạn» (không dùng «bé»); mở đầu đúng «Cô chào ba mẹ bạn {HS} ạ», **không tự giới thiệu**; chỉ nhắn trong khung 8h–22h. `{HS}` là biến điền tên HS (trong repo này không có tên thật).
Bản đầy đủ các mẫu (M01–M10, C01–C03) nằm ở sheet nội bộ của đội; dưới đây là các mẫu dùng trong bộ kiểm, văn bản gốc đã bỏ mọi tên/mã thật. TODO: bổ sung M03, M05, M07–M10, C01–C03 nếu cần nộp đủ bộ mẫu.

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

## Mẫu note ticket (audit log, thay CRM)
- `Đã nhắn PH: "<nội dung tin>" - chờ phản hồi`
- `PH chọn <lịch>`
- `Đã xếp lớp <mã lớp> - lịch <thứ, giờ> (buổi đầu dd/mm)` → chuyển ticket sang resolved
- `Chuyển CO: <lý do: nghi quá hạn học phí / chưa có hồ sơ LMS / deal chưa thanh toán ...> - chưa nhắn PH`
