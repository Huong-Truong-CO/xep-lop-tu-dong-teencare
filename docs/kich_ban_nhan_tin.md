# Kịch bản nhắn tin deal lịch với phụ huynh (toàn bộ)

Nguồn: Google Sheet nội bộ «AI deal lịch PH – Rule & Tin nhắn mẫu» (CO và trợ lý soạn, CO chốt), tab «Tin nhắn mẫu» và «Câu hỏi PH & trả lời sẵn», chép nguyên văn ngày 07/12/2026. Chỉ thay thông tin không được công khai bằng biến: mã HS thật → `{ma_hs}`, link Google Meet lớp CLB → `{link_meet_clb}`, mã giáo viên → `{ma_gv}`. Các biến sẵn có trong sheet (`{HS}`, `{gio_cu}`, `{mentor_OB}`…) giữ nguyên. Hotline và link điều khoản là thông tin công khai của TeenCare nên giữ nguyên.

Kênh gửi: Pancake, nick «Xếp Lớp - Vận Hành», nhắn vào nhóm Zalo của PH và tag PH; chỉ 8h–22h. Bản rút gọn dùng trong bộ kiểm và các mẫu CO bổ sung sau (M11): [`prompts/ph_message_templates.md`](../prompts/ph_message_templates.md).

> Các mẫu P13, Q12, Q23, Q24, Q25, Q27 đã được cập nhật ngay trong sheet ngày 07/12/2026 theo rule mới [`docs/rules.md`](rules.md) STT 70 (bảo lưu) và STT 71 (hoàn học phí / dừng học / khiếu nại Sale), bản sửa 16:07: lên ticket mới bằng SĐT HS, note + resolve ticket «Xếp lớp tự động»; bản sửa 16:39: bảo lưu là 1 rule chung (STT 70) cho cả trước và trong deal lịch; khiếu nại / hoàn phí / dừng học (gồm khiếu nại mentor) trong deal theo STT 71, trước giai đoạn nhắn deal lịch thì không nhắn PH, note ticket, 24h sau check lại (STT 73); PH hỏi học phí → không trả lời, Sale trả lời (Q24).

**Số mẫu:** 32 tin nhắn mẫu + 37 câu hỏi PH & trả lời sẵn.

## Mục lục

- Mẫu M – Tin mở đầu deal lịch (bot gửi trước): [M01](#m01), [M02](#m02), [M03](#m03), [M04](#m04), [M05](#m05), [M06](#m06), [M07](#m07), [M08](#m08), [M09](#m09), [M10](#m10)
- Mẫu P – Trả lời khi PH phản hồi: [P01](#p01), [P02](#p02), [P03](#p03), [P04](#p04), [P05](#p05), [P06](#p06), [P07](#p07), [P08](#p08), [P09](#p09), [P10](#p10), [P11](#p11), [P12](#p12), [P13](#p13), [P14](#p14)
- Mẫu N – Nhắc khi PH chưa phản hồi: [N01](#n01), [N02](#n02), [N03](#n03)
- Mẫu C – Chốt lịch và sau khi chốt: [C01](#c01), [C02](#c02), [C03](#c03), [C04](#c04), [C05](#c05)
- Câu hỏi PH & trả lời sẵn: [Q01](#q01), [Q02](#q02), [Q03](#q03), [Q04](#q04), [Q05](#q05), [Q06](#q06), [Q07](#q07), [Q08](#q08), [Q09](#q09), [Q10](#q10), [Q11](#q11), [Q12](#q12), [Q13](#q13), [Q14](#q14), [Q15](#q15), [Q16](#q16), [Q17](#q17), [Q18](#q18), [Q19](#q19), [Q20](#q20), [Q21](#q21), [Q22](#q22), [Q23](#q23), [Q24](#q24), [Q25](#q25), [Q26](#q26), [Q27](#q27), [Q28](#q28), [Q29](#q29), [Q30](#q30), [Q31](#q31), [Q32](#q32), [Q33](#q33), [Q34](#q34), [Q35](#q35), [Q36](#q36), [Q37](#q37)

## Mẫu M – Tin mở đầu deal lịch (bot gửi trước)

### M01

**Tình huống:** [1-1] Mở đầu – Mentor kín lịch: các thầy cô đều có lớp đúng giờ ba mẹ chọn (MẪU CHUẨN CO 05/12)  
**Áp dụng cho:** 1-1  
**Khi nào dùng:** 1-1 ca (c): không còn mentor nào trống đúng giờ ba mẹ chọn, nhưng còn lịch trống khác để đưa. Không có lịch trống nào để đưa → gửi thẳng M02. Nếu cùng lúc phần còn lại (KNS / 1-1) cũng không xếp được → dùng M05 (tin gộp), không gửi 2 tin rời.

```
Cô chào ba mẹ bạn {HS} ạ,
Cô rất xin lỗi ba mẹ, khung {gio_cu} ba mẹ chọn hiện tại các thầy cô đều có lớp dạy, mong ba mẹ thông cảm giúp cô ạ.
Để bạn sớm được học đều đặn với mentor phù hợp với mình, cô đã tìm một vài lớp còn lịch trống cho con:
1. {lua_chon_1}
2. {lua_chon_2}
3. {lua_chon_3}
Ba mẹ thấy lịch nào tiện thì nhắn cô nhé. Nếu lịch trên không hợp lý, ba mẹ cho cô biết thêm giờ con rảnh, cô sẽ cố gắng xếp lớp phù hợp cho con.
```

**Ý chính bắt buộc:** MẪU CHUẨN cho mọi tin: 1) Chào «Cô chào ba mẹ bạn {HS} ạ». 2) Xin lỗi + lý do nhẹ + mong ba mẹ thông cảm. 3) Lợi ích cho con. 4) Lựa chọn (1-1: tối đa 3; KNS: toàn bộ lớp trống). 5) Mời chọn + mời báo thêm giờ con rảnh.

**Biến cần điền:** {HS}, {gio_cu}, {lua_chon_1..3} (tối đa 3 lịch, dạng: Thứ – giờ – mentor; chỉ mentor đã khai lịch rảnh, không Matching)

### M02

**Tình huống:** [1-1] Mở đầu – Không có mentor nào trống đúng giờ ba mẹ chọn (ca c: hỏi lịch rảnh cả tuần)  
**Áp dụng cho:** 1-1  
**Khi nào dùng:** 1-1 ca (c): không còn mentor nào trống đúng giờ ba mẹ chọn VÀ (không có lịch trống nào để đưa, hoặc ba mẹ báo các lịch ở M01/P05/P06 không hợp). Nếu cùng lúc phần còn lại (KNS / 1-1) cũng không xếp được → dùng M05 (tin gộp), không gửi 2 tin rời.

```
Cô chào ba mẹ bạn {HS} ạ,
Cô rất xin lỗi ba mẹ, khung {gio_cu} ba mẹ chọn hiện tại các thầy cô đều có lớp dạy, cô chưa xếp được mentor phù hợp cho con, mong ba mẹ thông cảm giúp cô ạ.
Để con sớm được học đều đặn với mentor phù hợp với mình, ba mẹ cho cô xin toàn bộ lịch rảnh của con trong tuần nhé:
- Các ngày con có thể học (T2 → CN)
- Khung giờ rảnh từng ngày (vd. T3 sau 19:00, T7 cả sáng)
Ba mẹ gửi càng nhiều khung, cô càng dễ tìm mentor hợp với con. Có lịch là cô sẽ cố gắng xếp lớp phù hợp cho con và báo lại ba mẹ ngay ạ.
```

**Ý chính bắt buộc:** Theo cấu trúc mẫu chuẩn M01: 1) Chào. 2) Xin lỗi + lý do nhẹ (các thầy cô đều có lớp) + mong thông cảm. 3) Lợi ích cho con. 4) Xin TOÀN BỘ lịch rảnh trong tuần (ngày + khung giờ), có ví dụ. 5) Hẹn xếp lớp phù hợp và báo lại.

**Biến cần điền:** {HS}, {gio_cu}

### M03

**Tình huống:** [1-1] Mở đầu – Mentor OB/demo không có lớp đúng giờ ba mẹ chọn (ca a, bước 1: hỏi học khung trống của mentor)  
**Áp dụng cho:** 1-1  
**Khi nào dùng:** Mentor đã dạy OB/demo kín đúng khung PH chọn nhưng còn trống khung khác (STT 34, bước 1). Deal 1-1 trường hợp (a). Nếu cùng lúc phần còn lại (KNS / 1-1) cũng không xếp được → dùng M05 (tin gộp), không gửi 2 tin rời.

```
Cô chào ba mẹ bạn {HS} ạ,
Cô rất xin lỗi ba mẹ, khung {gio_cu} ba mẹ chọn thì mentor {mentor_OB}, người đã dạy buổi đầu của con, hiện đã có lớp dạy, mong ba mẹ thông cảm giúp cô ạ.
Mentor {mentor_OB} đã hiểu con từ buổi đầu, để con được học tiếp cùng mentor quen và vào nhịp học nhanh hơn, cô đã tìm các khung mentor còn trống:
1. {lua_chon_1}
2. {lua_chon_2}
3. {lua_chon_3}
Ba mẹ thấy lịch nào tiện thì nhắn cô nhé. Nếu lịch trên không hợp lý, cô sẽ xếp mentor khác dạy đúng khung {gio_cu} cho con ạ.
```

**Ý chính bắt buộc:** Cấu trúc mẫu chuẩn M01: 1) Chào. 2) Xin lỗi + lý do nhẹ (mentor buổi đầu đã có lớp) + mong thông cảm. 3) Lợi ích giữ mentor quen. 4) Tối đa 3 khung trống của chính mentor đó. 5) Phương án 2: đổi mentor khác dạy đúng khung ba mẹ chọn.

**Biến cần điền:** {HS}, {gio_cu}, {mentor_OB}, {lua_chon_1..3} (tối đa 3 khung trống của mentor OB/demo, dạng: Thứ – giờ)

### M04

**Tình huống:** [KNS] Mở đầu – Hết lớp KNS đúng giờ  
**Áp dụng cho:** KNS  
**Khi nào dùng:** Không còn lớp KNS đang mở đúng thứ + giờ + khối HS đăng ký, hoặc lớp đã đủ sĩ số. Nếu cùng lúc phần còn lại (KNS / 1-1) cũng không xếp được → dùng M05 (tin gộp), không gửi 2 tin rời.

```
Cô chào ba mẹ bạn {HS} ạ,
Cô rất xin lỗi ba mẹ, lớp Kỹ năng sống khung {gio_cu} ba mẹ chọn hiện đã đủ sĩ số, mong ba mẹ thông cảm giúp cô ạ.
Để con sớm được học cùng các bạn đúng lứa tuổi, cô gửi ba mẹ toàn bộ các lớp cùng khối còn chỗ trống:
{danh_sach_lop_trong}
Ba mẹ thấy lớp nào tiện thì nhắn cô nhé. Vì các lớp Kỹ năng sống hiện đã ổn định lịch học, cô mong ba mẹ thông cảm cố gắng chọn giúp con 1 trong các lớp còn trống trên, để con được vào học ngay cùng các bạn đúng lứa tuổi ạ.
```

**Ý chính bắt buộc:** 1) Chào. 2) Xin lỗi + mong thông cảm. 3) Lý do: lớp khung đã chọn đã đủ chỗ. 4) Lợi ích: học đúng lứa tuổi. 5) Toàn bộ lớp cùng khối còn chỗ (không giới hạn 3). 6) Nhờ ba mẹ thông cảm chọn 1 trong các lớp còn trống (lớp đã ổn định lịch, con học ngay cùng bạn đúng tuổi) – không mời báo giờ khác, không hứa mở lớp (STT 27).

**Biến cần điền:** {HS}, {gio_cu}, {danh_sach_lop_trong} (TOÀN BỘ lớp KNS đúng khối, còn chỗ, khung :00/:30; mỗi lớp 1 dòng: Thứ – giờ)

### M05

**Tình huống:** [Cả hai] Mở đầu – CẢ 1-1 VÀ KNS đều không xếp được đúng lịch ba mẹ chọn (MỘT tin gộp)  
**Áp dụng cho:** Cả hai (gộp)  
**Khi nào dùng:** HS thiếu cả 1-1 và KNS, và cả hai đều không xếp được đúng giờ PH chọn: 1-1 rơi vào ca a/b/c (STT 44) VÀ KNS hết lớp đúng giờ. Gửi 1 tin gộp, KHÔNG gửi M01/M02/M03 + M04 rời.

```
Cô chào ba mẹ bạn {HS} ạ,
Cô rất xin lỗi ba mẹ, lịch ba mẹ chọn cho con hiện cô chưa xếp được cả hai lớp: buổi Mentor 1-1 khung {gio_1_1} {ly_do_1_1}, còn lớp Kỹ năng sống khung {gio_KNS} đã đủ sĩ số, mong ba mẹ thông cảm giúp cô ạ.
Để con sớm được học đều đặn, cô đã tìm sẵn các lịch còn trống cho con:
• Mentor 1-1:
{phan_1_1}
• Kỹ năng sống (toàn bộ lớp cùng khối còn chỗ):
{danh_sach_lop_KNS}
Ba mẹ thấy lịch nào tiện thì nhắn cô nhé, ba mẹ chốt trước một phần cũng được ạ.
- Với buổi Mentor 1-1: nếu các lịch trên chưa hợp lý, ba mẹ cho cô biết thêm giờ con rảnh, cô sẽ cố gắng tìm mentor phù hợp cho con.
- Với lớp Kỹ năng sống: các lớp hiện đã ổn định lịch, nên cô mong ba mẹ thông cảm chọn giúp con 1 trong các lớp còn trống trên để con được học ngay cùng các bạn ạ.
```

**Ý chính bắt buộc:** Cùng giọng M01: 1) Chào. 2) Xin lỗi 1 lần, nêu nhẹ cả 2 lý do, mong thông cảm. 3) Lợi ích cho con. 4) Phần 1-1 theo đúng ca a/b/c. 5) Phần KNS: toàn bộ lớp trống đúng khối. 6) Mời chọn (chốt trước 1 phần cũng được). Phần 1-1: mời báo thêm giờ rảnh. Phần KNS: nhờ thông cảm chọn 1 lớp còn trống, không mời báo giờ khác, không hứa mở lớp (STT 27).

**Biến cần điền:** {HS}, {gio_1_1}, {gio_KNS}, {ly_do_1_1}: ca a «thì mentor {mentor_OB}, người đã dạy buổi đầu của con, đã có lớp dạy»; ca b «hơi {som_muon} so với lịch học của trường»; ca c «các thầy cô đều có lớp dạy». {phan_1_1}: ca a = tối đa 3 khung trống của mentor OB/demo + câu «Nếu các khung này chưa tiện, cô sẽ xếp mentor khác dạy đúng khung {gio_1_1} cho con ạ.»; ca b = tối đa 3 lịch trong khung giờ của trường; ca c còn lịch = tối đa 3 lịch (Thứ – giờ – mentor); ca c không còn lịch = «Ba mẹ cho cô xin toàn bộ lịch rảnh của con trong tuần (các ngày con học được + khung giờ rảnh từng ngày) để cô tìm mentor phù hợp ạ.». {danh_sach_lop_KNS}: toàn bộ lớp KNS đúng khối, còn chỗ, khung :00/:30 (STT 38).

### M06

**Tình huống:** [Cả hai] Mở đầu – Báo cáo OB lịch chưa rõ / chưa có lịch rảnh  
**Áp dụng cho:** Cả hai  
**Khi nào dùng:** Báo cáo OB ghi lịch không chắc, thiếu, hoặc chưa có lịch rảnh của HS, VÀ tin nhắn cũ của PH trên Pancake cũng chưa báo lịch rảnh. KHÔNG dùng M06 khi báo cáo OB/tin PH chỉ ghi giờ thiếu sáng/chiều (vd «T7 3-3h30») – hiểu theo STT 67, không hỏi lại.

```
Cô chào ba mẹ bạn {HS} ạ. Cảm ơn ba mẹ đã tin tưởng đồng hành cùng TeenCare ạ.
Để xếp lịch học chính thức thật phù hợp với con, ba mẹ cho cô xin một vài khung giờ con rảnh trong tuần nhé:
- Mentor 1-1: {tan_suat_1_1}
- Kỹ năng sống: 1 buổi/tuần
Ba mẹ nhắn kiểu «T3 19:00, T7 9:00» là cô hiểu ngay ạ. Có lịch là cô sẽ xếp lớp phù hợp cho con và báo lại ba mẹ liền ạ.
```

**Ý chính bắt buộc:** 1) Chào «Cô chào ba mẹ bạn {HS} ạ.» + cảm ơn (KHÔNG tự giới thiệu tên/vai trò – CO 05/12 22:52). 2) Xin khung giờ rảnh cho 1-1 (theo gói) và KNS. 3) Gợi ý cách ghi «Thứ – giờ». 4) Hẹn báo lại ngay.

**Biến cần điền:** {HS}, {tan_suat_1_1} (theo gói: mỗi tuần / tuần cuối mỗi tháng / 1 buổi mỗi tháng với gói mới ≥1 tháng; gói chỉ KNS thì bỏ dòng 1-1)

### M07

**Tình huống:** [Cả hai] Mở đầu – PH chủ động xin đổi lịch  
**Áp dụng cho:** Cả hai  
**Khi nào dùng:** PH nhắn xin đổi lịch (trước buổi đầu hoặc khi đang học).

```
Dạ cô chào ba mẹ bạn {HS} ạ, cô đã nhận được lời nhắn đổi lịch của ba mẹ rồi, ba mẹ yên tâm nhé.
Lịch hiện tại của con là: {lich_hien_tai}. Ba mẹ muốn đổi buổi Mentor 1-1, lớp Kỹ năng sống hay cả hai ạ? Cô đã tìm một vài lịch còn trống cho con:
{danh_sach_lich}
Ba mẹ thấy lịch nào tiện thì nhắn cô nhé. {cau_ket}
```

**Ý chính bắt buộc:** 1) Xác nhận đã nhận yêu cầu, trấn an. 2) Nhắc lịch hiện tại. 3) Hỏi đổi phần nào. 4) danh sách lịch (1-1: 3; KNS: toàn bộ lớp trống) còn trống. 5) (1-1: được mời báo thêm giờ rảnh; KNS: nhờ thông cảm chọn 1 lớp còn trống, không mời báo giờ khác – STT 27).

**Biến cần điền:** {HS}, {lich_hien_tai}, {danh_sach_lich} (1-1: tối đa 3 lịch; KNS: toàn bộ lớp trống đúng khối, còn chỗ, khung :00/:30 – STT 38); {cau_ket}: deal 1-1 = «Nếu lịch trên không hợp lý, ba mẹ cho cô biết thêm giờ con rảnh, cô sẽ cố gắng xếp lớp phù hợp cho con.» / deal KNS = «Riêng lớp Kỹ năng sống, các lớp đã ổn định lịch nên ba mẹ thông cảm chọn giúp cô 1 trong các lớp còn trống trên để con chuyển sang học ngay nhé ạ.» / deal cả hai = ghép 2 câu (1-1 trước, KNS sau). KNS không mời báo giờ khác, không hứa mở lớp (STT 27).

### M08

**Tình huống:** [Cả hai] Mở đầu – HS quay lại sau bảo lưu (xếp được đúng khung giờ cũ)  
**Áp dụng cho:** Cả hai  
**Khi nào dùng:** HS hết bảo lưu; lớp KNS cũ / mentor cũ còn chỗ, hoặc xếp được lớp KNS khác / mentor khác đúng khung giờ cũ (STT 34, 50).

```
Cô chào ba mẹ bạn {HS} ạ, cô rất vui khi con quay lại học cùng TeenCare!
Để con vào nhịp học lại nhẹ nhàng, cô đã xếp con về đúng khung giờ quen thuộc:
- Mentor 1-1: {lich_1_1}, mentor {mentor}
- Kỹ năng sống: {lich_KNS}
Con bắt đầu học lại từ {ngay_bat_dau}. Ba mẹ xác nhận giúp cô lịch này còn phù hợp không nhé. {cau_ket}
```

**Ý chính bắt buộc:** 1) Chào + vui mừng bạn quay lại. 2) Lịch đúng khung giờ cũ (1-1 + KNS, tên mentor). 3) Ngày học lại. 4) Xin xác nhận. Nếu đổi mentor/lớp: nói rõ tên mentor mới.

**Biến cần điền:** {HS}, {lich_1_1}, {mentor}, {lich_KNS}, {ngay_bat_dau} (≥24h sau lúc chốt); {cau_ket}: 1-1 = «Nếu cần đổi buổi Mentor 1-1, ba mẹ cho cô biết giờ con rảnh, cô sẽ cố gắng xếp lớp phù hợp cho con ạ.» / KNS = «Nếu cần đổi lớp Kỹ năng sống, cô gửi ba mẹ các lớp cùng khối còn trống để ba mẹ chọn giúp con 1 lớp nhé ạ.» / cả hai = ghép 2 câu. KNS không mời báo giờ khác (STT 27).

### M09

**Tình huống:** [Cả hai] Mở đầu – HS quay lại sau bảo lưu (khung giờ cũ hết)  
**Áp dụng cho:** Cả hai  
**Khi nào dùng:** HS hết bảo lưu nhưng không còn lớp KNS / mentor nào đúng khung giờ cũ.

```
Cô chào ba mẹ bạn {HS} ạ, cô rất vui khi con quay lại học cùng TeenCare!
Cô rất xin lỗi ba mẹ, khung giờ cũ của con ({lich_cu}) hiện {ly_do_ngan}, mong ba mẹ thông cảm giúp cô ạ.
Để con sớm học lại đều đặn, cô đã tìm một vài lớp còn lịch trống cho con:
{danh_sach_lich}
Ba mẹ thấy lịch nào tiện thì nhắn cô nhé. {cau_ket}
```

**Ý chính bắt buộc:** 1) Chào + mừng quay lại. 2) Xin lỗi + mong thông cảm vì lịch cũ không còn. 3) Lý do ngắn. 4) danh sách lịch (1-1: 3; KNS: toàn bộ lớp trống) còn trống. 5) Mời chọn (1-1: được mời báo thêm giờ rảnh; KNS: nhờ thông cảm chọn 1 lớp còn trống, không mời báo giờ khác – STT 27).

**Biến cần điền:** {HS}, {lich_cu}, {ly_do_ngan} (vd: lớp đã đủ chỗ / các mentor đều kín lịch), {danh_sach_lich} (1-1: tối đa 3 lịch; KNS: toàn bộ lớp trống đúng khối, còn chỗ, khung :00/:30 – STT 38); {cau_ket}: deal 1-1 = «Nếu lịch trên không hợp lý, ba mẹ cho cô biết thêm giờ con rảnh, cô sẽ cố gắng xếp lớp phù hợp cho con.» / deal KNS = «Với lớp Kỹ năng sống, vì các lớp đã ổn định lịch học, ba mẹ thông cảm cố gắng chọn giúp con 1 lớp còn trống trên để con sớm học lại cùng các bạn nhé ạ.» / deal cả hai = ghép 2 câu (1-1 trước, KNS sau). KNS không mời báo giờ khác, không hứa mở lớp (STT 27).

### M10

**Tình huống:** [Bảo lưu] PH muốn hoãn ngày bắt đầu học – hỏi xác nhận bảo lưu hay học luôn (STT 69, ca mẫu {ma_hs})  
**Áp dụng cho:** Cả hai  
**Khi nào dùng:** PH / báo cáo OB ghi muốn cho con bắt đầu học sau 1 ngày (vd sau 18/12, con ôn thi). Gửi từ nick Xếp Lớp - Vận Hành, tag nick PH.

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

**Ý chính bắt buộc:** 1) Chào «Cô chào ba mẹ bạn {HS} ạ», không tự giới thiệu. 2) Xác nhận PH muốn bảo lưu. 3) Quy định bảo lưu theo Điều khoản Điều 1, 4 + link. 4) Nhịp học nhẹ (1 KNS 1 tiếng + 1 buổi 1-1 30 phút/tuần; gói không có 1-1 thì bỏ phần 1-1). 5) Mời chọn bảo lưu hay học luôn.

**Biến cần điền:** {nick PH} (tag Zalo), {HS}, {ba mẹ/mẹ} (nhóm chỉ có nick mẹ → thân tin gọi «mẹ»), {ngay_muon_hoc}, {ly_do} (vd «con thi khảo sát xong»)

## Mẫu P – Trả lời khi PH phản hồi

### P01

**Tình huống:** [Cả hai] PH chọn 1 lựa chọn (còn trống)  
**Áp dụng cho:** Cả hai  
**Khi nào dùng:** PH chọn đúng 1 lựa chọn đã gửi và kiểm lại lịch vẫn còn trống.

```
Dạ cô cảm ơn ba mẹ đã phản hồi ạ! Cô chốt lịch {lua_chon_PH} cho con ngay, lát nữa cô gửi ba mẹ tin xác nhận đầy đủ nhé.
```

**Ý chính bắt buộc:** 1) Cảm ơn. 2) Xác nhận lịch ba mẹ chọn. 3) Hẹn gửi tin xác nhận (C01/C02).

**Biến cần điền:** {lua_chon_PH}

### P02

**Tình huống:** [Cả hai] PH chỉ chốt 1 phần (sau tin gộp M05, hoặc khi deal cả 1-1 và KNS)  
**Áp dụng cho:** Cả hai  
**Khi nào dùng:** PH chốt được 1 phần (1-1 hoặc KNS), phần còn lại chưa chọn / chưa hợp.

```
Dạ cô cảm ơn ba mẹ ạ! Cô chốt {phan_da_chot} {lich_da_chot} cho con trước nhé, lát nữa cô gửi ba mẹ tin xác nhận.
Với {phan_con_lai}, ba mẹ xem giúp cô các lịch còn trống dưới đây ạ:
{danh_sach_lich}
Ba mẹ thấy lịch nào tiện thì nhắn cô nhé. {cau_ket}
```

**Ý chính bắt buộc:** 1) Cảm ơn. 2) Xác nhận chốt phần đã chọn trước. 3) Nhắc lại lựa chọn cho phần còn lại (1-1: theo ca a/b/c; KNS: toàn bộ lớp trống). 4) Mời chọn (1-1: được mời báo thêm giờ rảnh; KNS: nhờ thông cảm chọn 1 lớp còn trống, không mời báo giờ khác – STT 27).

**Biến cần điền:** {phan_da_chot} (buổi Mentor 1-1 / lớp Kỹ năng sống), {lich_da_chot}, {phan_con_lai}, {danh_sach_lich} (1-1: tối đa 3 lịch, ca c không còn lịch thì thay bằng lời xin lịch rảnh cả tuần; KNS: toàn bộ lớp trống đúng khối – STT 38); {cau_ket}: deal 1-1 = «Nếu lịch trên không hợp lý, ba mẹ cho cô biết thêm giờ con rảnh, cô sẽ cố gắng xếp lớp phù hợp cho con.» / deal KNS = «Các lớp Kỹ năng sống hiện đã cố định lịch, ba mẹ thông cảm chọn giúp con 1 trong những lớp còn trống trên nhé ạ.» / deal cả hai = ghép 2 câu (1-1 trước, KNS sau). KNS không mời báo giờ khác, không hứa mở lớp (STT 27).

### P03

**Tình huống:** [Cả hai] PH chọn 1 lựa chọn nhưng lịch vừa hết  
**Áp dụng cho:** Cả hai  
**Khi nào dùng:** Kiểm lại thì lịch PH chọn vừa có HS khác lấy / mentor vừa kín.

```
Dạ cô rất xin lỗi ba mẹ, trong lúc chờ thì lịch {lua_chon_PH} vừa có bạn khác đăng ký mất rồi, mong ba mẹ thông cảm giúp cô ạ.
Để con không phải chờ lâu, cô đã tìm thêm một vài lịch còn trống gần nhất:
{danh_sach_lich}
Ba mẹ thấy lịch nào tiện thì nhắn cô nhé, cô chốt cho con ngay ạ.
```

**Ý chính bắt buộc:** 1) Xin lỗi + mong thông cảm. 2) Lý do: lịch vừa có người đăng ký. 3) Danh sách lịch gần nhất. 4) Mời chọn.

**Biến cần điền:** {lua_chon_PH}, {danh_sach_lich} (1-1: tối đa 3 lịch; KNS: toàn bộ lớp trống đúng khối, còn chỗ, khung :00/:30 – STT 38)

### P04

**Tình huống:** [Cả hai] PH đưa giờ khác – còn trống  
**Áp dụng cho:** Cả hai  
**Khi nào dùng:** PH đưa khung giờ khác (hoặc tin cũ của PH đã báo lịch – STT 47), và khung đó còn trống đúng rule.

```
Dạ cô cảm ơn ba mẹ ạ! Khung {gio_PH} ba mẹ chọn vẫn còn trống{, con sẽ học cùng mentor {mentor}}. Cô chốt lịch cho con và gửi xác nhận ngay sau đây nhé ạ.
```

**Ý chính bắt buộc:** 1) Cảm ơn. 2) Báo khung còn trống (+ tên mentor nếu 1-1). 3) Hẹn gửi xác nhận. Nếu mentor OB/demo bận khung này → không dùng P04, làm theo STT 34 (M03 → P07).

**Biến cần điền:** {gio_PH}, {mentor} (nếu là 1-1)

### P05

**Tình huống:** [Cả hai] PH đưa giờ khác – không còn trống  
**Áp dụng cho:** Cả hai (chủ yếu KNS)  
**Khi nào dùng:** Khung PH đưa nằm trong khung lịch của trường nhưng không còn mentor rảnh / lớp KNS đúng khối đã đủ chỗ.

```
Dạ cô cảm ơn ba mẹ đã báo giờ ạ. Cô rất xin lỗi ba mẹ, khung {gio_PH} hiện {ly_do_ngan}, mong ba mẹ thông cảm giúp cô ạ.
Để con không phải xáo trộn giờ sinh hoạt nhiều, cô đã tìm một vài lịch còn trống gần khung đó nhất:
{danh_sach_lich}
Ba mẹ thấy lịch nào tiện thì nhắn cô nhé. {cau_ket}
```

**Ý chính bắt buộc:** 1) Cảm ơn. 2) Xin lỗi + mong thông cảm. 3) Lý do nhẹ nhàng (mentor kín / lớp đủ chỗ). 4) Danh sách lịch gần giờ ba mẹ muốn nhất. 5) Mời chọn.

**Biến cần điền:** {gio_PH}, {ly_do_ngan} (các thầy cô đều có lớp dạy / lớp đã đủ sĩ số), {danh_sach_lich} (1-1: tối đa 3 lịch; KNS: toàn bộ lớp trống đúng khối, còn chỗ, khung :00/:30 – STT 38); {cau_ket}: deal 1-1 = «Nếu lịch trên không hợp lý, ba mẹ cho cô biết thêm giờ con rảnh, cô sẽ cố gắng xếp lớp phù hợp cho con.» / deal KNS = «Mong ba mẹ thông cảm, các lớp Kỹ năng sống đều đã ổn định lịch nên cô chỉ xếp được con vào các lớp còn trống trên, ba mẹ cố gắng chọn giúp con 1 lớp để con vào học sớm nhé ạ.» / deal cả hai = ghép 2 câu (1-1 trước, KNS sau). KNS không mời báo giờ khác, không hứa mở lớp (STT 27).

### P06

**Tình huống:** [Cả hai] Giờ PH chọn chưa có lịch (sớm / muộn quá)  
**Áp dụng cho:** Cả hai (1-1 ca b)  
**Khi nào dùng:** Deal 1-1 trường hợp (b): giờ PH chọn sớm/muộn quá so với khung lịch của trường, không có mentor/lớp (kể cả ca hệ thống từ chối như {ma_hs}).

```
Dạ cô cảm ơn ba mẹ đã báo giờ ạ. Cô rất xin lỗi ba mẹ, khung {gio_PH} hơi {som_muon} so với lịch học của trường nên hiện cô chưa xếp được {loai_lop} cho con, mong ba mẹ thông cảm giúp cô ạ.
Để con sớm được học đều đặn, cô đã tìm một vài lớp còn lịch trống trong khung giờ học của trường:
{danh_sach_lich}
Ba mẹ thấy lịch nào tiện thì nhắn cô nhé. {cau_ket}
```

**Ý chính bắt buộc:** 1) Cảm ơn. 2) Xin lỗi + mong thông cảm. 3) Lý do nhẹ nhàng: giờ sớm/muộn so với lịch trường. 4) Lợi ích: học đều đặn. 5) Danh sách lịch (1-1: 3; KNS: toàn bộ lớp trống) trong khung của trường. 6) Mời chọn (1-1: được mời báo thêm giờ rảnh; KNS: nhờ thông cảm chọn 1 lớp còn trống, không mời báo giờ khác – STT 27).

**Biến cần điền:** {gio_PH}, {som_muon} (sớm / muộn), {loai_lop} (Mentor 1-1 / Kỹ năng sống), {danh_sach_lich} (1-1: tối đa 3 lịch; KNS: toàn bộ lớp trống đúng khối, còn chỗ, khung :00/:30 – STT 38); {cau_ket}: deal 1-1 = «Nếu lịch trên không hợp lý, ba mẹ cho cô biết thêm giờ con rảnh, cô sẽ cố gắng xếp lớp phù hợp cho con.» / deal KNS = «Các lớp Kỹ năng sống trên là những lớp còn chỗ trong khung học của trường, ba mẹ thông cảm chọn giúp con 1 lớp để con được học ngay cùng các bạn đúng lứa tuổi nhé ạ.» / deal cả hai = ghép 2 câu (1-1 trước, KNS sau). KNS không mời báo giờ khác, không hứa mở lớp (STT 27).

### P07

**Tình huống:** [1-1] Bước 2 – Đổi mentor dạy đúng khung PH chọn  
**Áp dụng cho:** 1-1  
**Khi nào dùng:** PH không học được các khung trống của mentor OB/demo (sau M03) → đổi sang mentor khác rảnh đúng khung PH đã chọn (STT 34, bước 2).

```
Dạ cô cảm ơn ba mẹ đã phản hồi ạ. Để con vẫn học đúng khung {gio_cu} ba mẹ chọn, cô xếp con học cùng mentor {mentor_moi} nhé ạ. {gioi_thieu_mentor}
Cô chốt lịch và gửi ba mẹ tin xác nhận ngay sau đây ạ.
```

**Ý chính bắt buộc:** 1) Cảm ơn. 2) Giữ đúng khung ba mẹ chọn. 3) Báo rõ tên mentor mới. 4) Hẹn gửi xác nhận (C01/C02).

**Biến cần điền:** {HS}, {gio_cu}, {mentor_moi}, {gioi_thieu_mentor} (tùy chọn: 1 câu ngắn về mentor nếu có thông tin thật; không có thì bỏ)

### P08

**Tình huống:** [1-1] Phản hồi sau khi ba mẹ gửi lịch rảnh cả tuần (ca c)  
**Áp dụng cho:** 1-1  
**Khi nào dùng:** PH đã gửi lịch rảnh trong tuần sau M02 (hoặc M06); công cụ đã tìm được lịch mentor khớp.

```
Dạ cô cảm ơn ba mẹ đã gửi lịch chi tiết ạ. Theo lịch rảnh của con, cô đã tìm được một vài lớp còn trống phù hợp:
1. {lua_chon_1}
2. {lua_chon_2}
3. {lua_chon_3}
Ba mẹ thấy lịch nào tiện thì nhắn cô nhé, cô chốt lịch cho con ngay ạ.
```

**Ý chính bắt buộc:** 1) Cảm ơn ba mẹ đã gửi lịch. 2) Tối đa 3 lịch mentor khớp lịch rảnh ba mẹ gửi. 3) Mời chọn để chốt.

**Biến cần điền:** {HS}, {lua_chon_1..3} (tối đa 3 lịch khớp lịch rảnh PH gửi, dạng: Thứ – giờ – mentor)

### P09

**Tình huống:** [KNS] PH đã từ chối DỨT KHOÁT mọi lớp KNS còn trống (sau khi đã thuyết phục – P14) → cô ghi nhận + lên ticket «Mở lớp KNS» + note ticket «Xếp lớp tự động» (không hứa mở lớp)  
**Áp dụng cho:** KNS  
**Khi nào dùng:** Chỉ dùng khi đã gửi danh sách lớp còn trống (M04 / M05 / P05 / P06) VÀ đã thuyết phục (P14), mà PH vẫn nói rõ con không học được lớp nào (vd. «con chỉ học được 19h thôi», «cuối tuần con cũng không học được»). Còn đang deal / PH mới chỉ chê giờ → KHÔNG dùng P09, dùng P14 (STT 63).

```
Dạ cô hiểu rồi ạ, cô cảm ơn ba mẹ đã chia sẻ rõ lịch của con. Cô rất xin lỗi vì hiện chưa có lớp Kỹ năng sống còn trống phù hợp với khung {gio_PH}, mong ba mẹ thông cảm giúp cô ạ.
Cô đã ghi nhận mong muốn của ba mẹ và chuyển bộ phận phụ trách xem xét, có thông tin cô sẽ báo lại ba mẹ ngay. Trong thời gian này, nếu con sắp xếp được 1 trong các lớp còn trống cô gửi trước đó, ba mẹ cứ nhắn cô để con được vào học sớm nhé ạ.
```

**Ý chính bắt buộc:** 1) Thấu hiểu + cảm ơn. 2) Xin lỗi + mong thông cảm. 3) Cô ghi nhận, chuyển bộ phận phụ trách xem xét – KHÔNG hứa mở lớp, không hứa ngày. 4) Vẫn để ngỏ các lớp còn trống đã gửi.

**Biến cần điền:** {gio_PH}

**Bước tiếp theo của công cụ (CO bổ sung 09/12, rule STT 74):** Lớp đúng khối ở khung {gio_PH} đã full 10/10 (tính cả bảo lưu) và không còn lớp cùng khối trống ở khung đó → sau khi gửi P09, lên **ticket Intercom MỚI** (tìm/gắn contact bằng SĐT HS; mô tả: mã HS + khối, thứ + giờ PH muốn, lớp đã full, các khung đã đề xuất PH từ chối), ticket type **«Mở lớp KNS»**, không chọn Assignee / Team inbox. Ticket «Xếp lớp tự động»: note kèm id/link ticket «Mở lớp KNS»; 1-1 vẫn xếp nếu đã chốt; resolve khi 1-1 xong hoặc không có 1-1 (1-1 còn deal thì chưa resolve).

### P10

**Tình huống:** [1-1] PH muốn đổi mentor  
**Áp dụng cho:** 1-1  
**Khi nào dùng:** PH nói muốn mentor khác (không phải khiếu nại).

```
Dạ cô cảm ơn ba mẹ đã chia sẻ ạ, cô hiểu ba mẹ luôn mong con được học với mentor hợp nhất.
Khung {gio_hoc} hiện còn các mentor sau:
1. {mentor_1}
2. {mentor_2}
3. {mentor_3}
Ba mẹ chọn giúp cô nhé. Nếu ba mẹ có mong muốn gì thêm về mentor, ba mẹ cứ chia sẻ, cô sẽ cố gắng tìm mentor phù hợp cho con ạ.
```

**Ý chính bắt buộc:** 1) Cảm ơn + thể hiện thấu hiểu. 2) 3 mentor còn trống đúng khung học. 3) Mời chọn hoặc chia sẻ mong muốn.

**Biến cần điền:** {gio_hoc}, {mentor_1..3} (3 nếu đủ)

### P11

**Tình huống:** [Cả hai] PH trả lời mơ hồ  
**Áp dụng cho:** Cả hai  
**Khi nào dùng:** Tin PH không rõ thứ/giờ (vd. «tuần sau», «buổi tối», «lúc nào cũng được»).

```
Dạ cô cảm ơn ba mẹ ạ. Để cô xếp lớp phù hợp với con nhất, ba mẹ cho cô xin cụ thể hơn một chút: con rảnh vào thứ mấy, khoảng mấy giờ ạ? Ví dụ «T3 sau 19:00» hay «T7 buổi sáng» là cô tìm được ngay ạ.
```

**Ý chính bắt buộc:** 1) Cảm ơn. 2) Hỏi lại thứ + giờ cụ thể, có ví dụ.

**Biến cần điền:** (không có)

### P12

**Tình huống:** [Cả hai] PH hỏi học phí / gói học  
**Áp dụng cho:** Cả hai  
**Khi nào dùng:** PH hỏi giá, gói, khuyến mãi, thanh toán, số buổi còn lại.

```
(Không gửi tin cho PH – Rule STT 43.)
```

**Ý chính bắt buộc:** Không gửi tin.

**Biến cần điền:** (không có)

### P13

**Tình huống:** [Cả hai] PH muốn tạm hoãn / dừng học  
**Áp dụng cho:** Cả hai  
**Khi nào dùng:** PH nói tạm nghỉ, bảo lưu, dừng, hoàn phí.

```
Theo ý PH:
• Bảo lưu / tạm nghỉ / hoãn học → gửi kịch bản bảo lưu M10.
• Hoàn học phí / dừng học / khiếu nại Sale → gửi tin:
Dạ em xin phép ghi nhận thông tin từ phía gia đình và báo lại nhà trường để, sau đó sẽ phản hồi lại gia đình trong thời gian sớm nhất. Em xin phép gửi gia đình mình file điều khoản dịch vụ, để cập nhật thông tin quyền lợi trước ạ
https://www.teencare.vn/dieukhoan
```

**Ý chính bắt buộc:** Bảo lưu (1 rule chung, trước hay trong deal lịch đều vậy – STT 70): gửi kịch bản M10 xác nhận + thuyết phục; PH vẫn nhất quyết bảo lưu → lên ticket Intercom MỚI bằng SĐT HS (mô tả: mã HS + chi tiết vấn đề), ticket type «Bảo lưu» – không chọn Assignee / Team inbox (Intercom tự chuyển theo type) → ticket «Xếp lớp tự động» hiện tại: note lại thông tin, gồm việc đã lên ticket mới (kèm id/link), rồi resolve; không đổi type ticket xếp lớp; không xếp lớp.
Hoàn học phí / dừng học / khiếu nại (Sale, mentor) TRONG lúc deal lịch (STT 71): gửi tin ghi nhận + link điều khoản → lên ticket Intercom MỚI bằng SĐT HS (mô tả: mã HS + chi tiết vấn đề), ticket type «Hoàn phí trong giai đoạn chưa xếp lớp» – không chọn Assignee / Team inbox (Intercom tự chuyển theo type) → ticket «Xếp lớp tự động» hiện tại: note lại thông tin, gồm việc đã lên ticket mới (kèm id/link), rồi resolve; không đổi type ticket xếp lớp; dừng deal lịch.
Hoàn học phí / dừng học / khiếu nại phát sinh TRƯỚC giai đoạn nhắn deal lịch (vd từ báo cáo OB / ticket, chưa nhắn PH) → không nhắn gì cho PH, chỉ note vào ticket «Xếp lớp tự động», hẹn 24h sau check lại (không resolve, không lên ticket mới) – STT 73.
(Rule STT 70, 71, 73 – chị chốt 07/12, sửa 16:39)

**Biến cần điền:** (không có)

### P14

**Tình huống:** [KNS] PH chê giờ lớp KNS còn trống (muộn / không hợp) hoặc hỏi khung khác đã hết, nhưng CHƯA nói rõ không học được các lớp còn trống → khéo léo thuyết phục chọn 1 lớp  
**Áp dụng cho:** KNS  
**Khi nào dùng:** Sau M04 / M05 (phần KNS) / P05 / P06: PH chê giờ (vd. «20h muộn quá», «có ngày nào 19h không», «thứ 7 sáng/chiều còn không») mà khung PH hỏi không còn lớp trống. Chưa có câu từ chối dứt khoát mọi lớp còn trống.

```
Dạ cô vừa kiểm tra giúp ba mẹ rồi ạ. Lớp Kỹ năng sống {khung_ph} dành cho các bạn {khoi} hiện đều đã đủ bạn, cô rất xin lỗi ba mẹ, mong ba mẹ thông cảm giúp cô ạ.
Cô gợi ý ba mẹ hai hướng này cho con nhé:
1. Lớp tối thứ 7, 20:00–21:00: mỗi tuần con chỉ học 1 buổi, hôm sau Chủ nhật con được nghỉ nên không ảnh hưởng giờ ngủ hay việc dậy sớm của con ạ.
2. Lớp Chủ nhật ban ngày, {cac_khung_CN}: học ban ngày nên con sẽ thoải mái, tỉnh táo hơn.
Các lớp này đều là các bạn cùng lứa tuổi với con, con vào học được ngay từ tuần này. Ba mẹ cân nhắc giúp cô chọn 1 lớp phù hợp nhất để con không bị lỡ chương trình nhé ạ.
```

**Ý chính bắt buộc:** 1) Đã kiểm lại giúp ba mẹ. 2) Khung ba mẹ hỏi đã đủ bạn + xin lỗi + mong thông cảm. 3) Gợi ý 2 hướng theo lớp THỰC TẾ còn trống, mỗi hướng có lợi ích cho con (tối T7: 1 buổi/tuần, hôm sau CN nghỉ; CN ban ngày: tỉnh táo). 4) Cùng lứa tuổi, học ngay tuần này. 5) Nhờ ba mẹ cân nhắc chọn 1 lớp, không lỡ chương trình. TUYỆT ĐỐI KHÔNG viết «cô ghi nhận mong muốn / báo nhà trường / báo lại khi có lớp» (STT 63).

**Biến cần điền:** {khung_ph} (khung ba mẹ hỏi, vd. «19:00 thứ 2», «thứ 7 buổi sáng và buổi chiều»), {khoi} (vd. «lớp 7»), {cac_khung_CN} (các lớp CN ban ngày còn trống, vd. «9:00–10:00 hoặc 14:00–15:00»). Gợi ý theo lớp thực tế còn trống: không có lớp tối T7 20:00 còn chỗ → thay dòng 1 bằng lớp tối còn trống gần nhất, giữ ý «mỗi tuần con chỉ học 1 buổi» (bỏ ý «hôm sau Chủ nhật được nghỉ» nếu không phải tối T7); không có lớp CN ban ngày → bỏ dòng 2 và đưa các lớp còn trống khác. Không bịa lớp.

## Mẫu N – Nhắc khi PH chưa phản hồi

### N01

**Tình huống:** [Cả hai] Nhắc lần 1 – sau 4 tiếng  
**Áp dụng cho:** Cả hai  
**Khi nào dùng:** Đã gửi tin cho PH được 4 tiếng chưa có phản hồi.

```
Cô chào ba mẹ bạn {HS} ạ. Chắc ba mẹ đang bận, cô nhắn lại để ba mẹ tiện xem lịch học của con lúc rảnh nhé:
{danh_sach_lich}
Ba mẹ thấy lịch nào tiện thì nhắn cô nhé. {cau_ket} Cô cảm ơn ba mẹ nhiều ạ!
```

**Ý chính bắt buộc:** 1) Chào, thấu hiểu ba mẹ bận. 2) Gửi lại danh sách lịch (1-1: 3; KNS: toàn bộ lớp trống) (kiểm còn trống). 3) Mời chọn (1-1: được mời báo thêm giờ rảnh; KNS: nhờ thông cảm chọn 1 lớp còn trống, không mời báo giờ khác – STT 27). 4) Cảm ơn. Không hối thúc.

**Biến cần điền:** {HS}, {danh_sach_lich} (1-1: tối đa 3 lịch; KNS: toàn bộ lớp trống đúng khối, còn chỗ, khung :00/:30 – STT 38); ca M06/M02 thì bỏ danh sách, chỉ xin lịch rảnh; {cau_ket}: deal 1-1 = «Nếu lịch trên không hợp lý, ba mẹ chỉ cần báo cô giờ con rảnh, cô sẽ cố gắng xếp lớp phù hợp cho con.» / deal KNS = «Các lớp Kỹ năng sống đã ổn định lịch nên ba mẹ chọn giúp cô 1 trong những lớp còn trống trên là con vào học được ngay ạ.» / deal cả hai = ghép 2 câu (1-1 trước, KNS sau). KNS không mời báo giờ khác, không hứa mở lớp (STT 27).

### N02

**Tình huống:** [Cả hai] Nhắc lần 2 – ngày hôm sau  
**Áp dụng cho:** Cả hai  
**Khi nào dùng:** Sang ngày hôm sau PH vẫn chưa phản hồi.

```
Cô chào ba mẹ bạn {HS} ạ, chúc ba mẹ một ngày nhẹ nhàng. Hôm qua cô có gửi một vài lịch học cho con, cô gửi lại đây để ba mẹ tiện xem ạ:
{danh_sach_lich}
Ba mẹ thấy lịch nào tiện thì nhắn cô nhé. {cau_ket}
```

**Ý chính bắt buộc:** 1) Chào ấm. 2) Nhắc hôm qua đã gửi lịch, gửi lại danh sách lịch (1-1: 3; KNS: toàn bộ lớp trống). 3) Mời chọn (1-1: được mời báo thêm giờ rảnh; KNS: nhờ thông cảm chọn 1 lớp còn trống, không mời báo giờ khác – STT 27). Không hối thúc.

**Biến cần điền:** {HS}, {danh_sach_lich} (1-1: tối đa 3 lịch; KNS: toàn bộ lớp trống đúng khối, còn chỗ, khung :00/:30 – STT 38); {cau_ket}: deal 1-1 = «Nếu lịch trên không hợp lý, ba mẹ cho cô biết thêm giờ con rảnh, cô sẽ cố gắng xếp lớp phù hợp cho con.» / deal KNS = «Lớp Kỹ năng sống thì các lớp đã cố định lịch, ba mẹ thông cảm chọn 1 lớp còn trống trên giúp cô nhé, để con không lỡ thêm buổi học nào ạ.» / deal cả hai = ghép 2 câu (1-1 trước, KNS sau). KNS không mời báo giờ khác, không hứa mở lớp (STT 27).

### N03

**Tình huống:** [Cả hai] Nhắc lần 3 – 2 ngày sau (nhắc thời hạn khóa học)  
**Áp dụng cho:** Cả hai  
**Khi nào dùng:** 2 ngày sau PH vẫn chưa phản hồi.

```
Cô chào ba mẹ bạn {HS} ạ,
Cô xin phép nhắn thêm ba mẹ một thông tin quan trọng: gói học của con đã bắt đầu được tính thời hạn khóa học rồi ạ. Ba mẹ phản hồi sớm giúp cô để nhà trường xếp lớp cho con, đảm bảo con được học trọn vẹn quyền lợi của khóa học nhé.
Cô gửi lại một vài lớp còn lịch trống cho con:
{danh_sach_lich}
Ba mẹ thấy lịch nào tiện thì nhắn cô nhé. {cau_ket} Cô cảm ơn ba mẹ ạ!
```

**Ý chính bắt buộc:** 1) Chào. 2) Nói rõ: gói học / tài khoản của con đã bắt đầu tính thời hạn khóa học (STT 40). 3) Mời phản hồi sớm để xếp lớp, đảm bảo quyền lợi của con. 4) Danh sách lịch (1-1: 3; KNS: toàn bộ lớp trống). 5) Mời chọn (1-1: được mời báo thêm giờ rảnh; KNS: nhờ thông cảm chọn 1 lớp còn trống, không mời báo giờ khác – STT 27). 6) Cảm ơn. Giọng mềm, không dọa, không hối thúc.

**Biến cần điền:** {HS}, {danh_sach_lich} (1-1: tối đa 3 lịch; KNS: toàn bộ lớp trống đúng khối, còn chỗ, khung :00/:30 – STT 38); ca M06/M02 thì thay danh sách bằng lời xin lịch rảnh; {cau_ket}: deal 1-1 = «Nếu lịch trên không hợp lý, ba mẹ chỉ cần báo cô giờ con rảnh, cô sẽ cố gắng xếp lớp phù hợp cho con.» / deal KNS = «Với lớp Kỹ năng sống, ba mẹ thông cảm chọn giúp con 1 trong những lớp còn trống trên nhé, vì các lớp đã ổn định lịch và con vào học được ngay ạ.» / deal cả hai = ghép 2 câu (1-1 trước, KNS sau). KNS không mời báo giờ khác, không hứa mở lớp (STT 27).

## Mẫu C – Chốt lịch và sau khi chốt

### C01

**Tình huống:** [Cả hai] Chốt lịch – Tin 1: lịch học cố định (khối 2-3 / 4-6, link Thể chất lớp Kid)  
**Áp dụng cho:** Cả hai  
**Khi nào dùng:** Đã xếp lớp thành công (sau P01 / P04 / P07 / P08, hoặc M08 ba mẹ đồng ý). HS khối 2-3 hoặc 4-6.

```
Cô gửi ba mẹ lịch học tại TeenCare của con {HS} ({ma_HS}) sẽ được diễn ra theo lịch cố định như sau:

1. Lớp Kỹ năng sống & Giáo dục giới tính toàn diện (học qua Google meet - 1 buổi/tuần):
- Lịch học: {gio_bat_dau_KNS} – {gio_ket_thuc_KNS} {thu_KNS} bắt đầu từ ngày {ngay_KNS}
👉 Link học: {link_meet_KNS}

2. Lớp Mentor 1-1 (học qua Google Meet - 1 buổi/tuần):
- Lịch học: {gio_bat_dau_1_1} – {gio_ket_thuc_1_1} {thu_1_1} bắt đầu từ ngày {ngay_1_1}
👉Link học: {link_meet_1_1}

3. CLB Thể chất (học qua Google Meet - 4 buổi/tuần): Có thể chọn 1 trong 3 khung giờ:
- Lịch học: thứ 3, thứ 4, thứ 5, thứ 6, thứ 7, Chủ nhật
Link Học : 5h30-6h00: {link_meet_clb}
Link Học : 6h00-6h30: {link_meet_clb}
Link Học: 21h15-21h45: {link_meet_clb}

✨Gia đình vui lòng kiểm tra và xác nhận lại giúp cô để đảm bảo mọi hoạt động học tập của con diễn ra thuận lợi nhất nhé!
Cô cảm ơn ba mẹ nhiều ạ 💖
```

**Ý chính bắt buộc:** Giữ nguyên văn mẫu gốc: lịch + link KNS, lịch + link Mentor 1-1, mục CLB Thể chất (lịch T3–CN, 3 khung, 3 link), lời nhờ xác nhận, cảm ơn.

**Biến cần điền:** {HS}, {ma_HS}, {gio_bat_dau_KNS}, {gio_ket_thuc_KNS}, {thu_KNS}, {ngay_KNS}, {link_meet_KNS}, {gio_bat_dau_1_1}, {gio_ket_thuc_1_1}, {thu_1_1}, {ngay_1_1}, {link_meet_1_1} (link Meet lấy từ lớp trên hệ thống; 3 link Thể chất cố định, không điền)

### C02

**Tình huống:** [Cả hai] Chốt lịch – Tin 1: lịch học cố định (khối 7-9 / 10-12, link Thể chất lớp Teen)  
**Áp dụng cho:** Cả hai  
**Khi nào dùng:** Như C01, HS khối 7-9 hoặc 10-12.

```
Cô gửi ba mẹ lịch học tại TeenCare của con {HS} ({ma_HS}) sẽ được diễn ra theo lịch cố định như sau:

1. Lớp Kỹ năng sống & Giáo dục giới tính toàn diện (học qua Google meet - 1 buổi/tuần):
- Lịch học: {gio_bat_dau_KNS} – {gio_ket_thuc_KNS} {thu_KNS} bắt đầu từ ngày {ngay_KNS}
👉 Link học: {link_meet_KNS}

2. Lớp Mentor 1-1 (học qua Google Meet - 1 buổi/tuần):
- Lịch học: {gio_bat_dau_1_1} – {gio_ket_thuc_1_1} {thu_1_1} bắt đầu từ ngày {ngay_1_1}
👉Link học: {link_meet_1_1}

3. CLB Thể chất (học qua Google Meet - 4 buổi/tuần): Có thể chọn 1 trong 3 khung giờ:
- Lịch học: thứ 3, thứ 4, thứ 5, thứ 6, thứ 7, Chủ nhật
Link Học ({ma_gv}): 5h30-6h00: {link_meet_clb}
Link Học ({ma_gv}): 6h00-6h30: {link_meet_clb}
Link Học ({ma_gv}): 21h15-21h45: {link_meet_clb}

✨Gia đình vui lòng kiểm tra và xác nhận lại giúp cô để đảm bảo mọi hoạt động học tập của con diễn ra thuận lợi nhất nhé!
Cô cảm ơn ba mẹ nhiều ạ 💖
```

**Ý chính bắt buộc:** Giữ nguyên văn mẫu gốc: lịch + link KNS, lịch + link Mentor 1-1, mục CLB Thể chất (lịch T3–CN, 3 khung, 3 link), lời nhờ xác nhận, cảm ơn.

**Biến cần điền:** {HS}, {ma_HS}, {gio_bat_dau_KNS}, {gio_ket_thuc_KNS}, {thu_KNS}, {ngay_KNS}, {link_meet_KNS}, {gio_bat_dau_1_1}, {gio_ket_thuc_1_1}, {thu_1_1}, {ngay_1_1}, {link_meet_1_1} (link Meet lấy từ lớp trên hệ thống; 3 link Thể chất cố định, không điền)

### C03

**Tình huống:** [Cả hai] Chốt lịch – Tin 2: lưu ý tài khoản + điều khoản dịch vụ  
**Áp dụng cho:** Cả hai  
**Khi nào dùng:** Gửi ngay sau C01 / C02 (cùng lần), và sau C05 khi đổi lịch.

```
LƯU Ý: Tài khoản của con được kích hoạt từ ngày {ngay_kich_hoat} và hạn sử dụng đến ngày {ngay_het_han}. Ba mẹ vui lòng xác nhận thông tin trên và hỗ trợ con vào lớp đúng giờ.
Mọi vấn đề cần hỗ trợ ba mẹ vui lòng liên hệ số hotline trong thời gian từ 8h30 – 22h: 1900099900

Cô gửi ba mẹ điều khoản sử dụng dịch vụ , nội quy lớp học TeenCare:
https://teencare.co/vn/dieukhoandichvu
```

**Ý chính bắt buộc:** Giữ nguyên văn: ngày kích hoạt + hạn sử dụng, hotline 1900099900 (8h30–22h), link điều khoản.

**Biến cần điền:** {ngay_kich_hoat}, {ngay_het_han}

### C04

**Tình huống:** [Cả hai] PH đổi ý ngay sau khi đã chốt  
**Áp dụng cho:** Cả hai  
**Khi nào dùng:** PH vừa nhận tin C01/C02 xong lại xin đổi.

```
Dạ không sao đâu ạ, cô đổi lại cho con được ạ. Ba mẹ muốn đổi {phan_doi} sang khung nào ạ? Cô đã tìm một vài lịch còn trống cho con:
{danh_sach_lich}
Ba mẹ thấy lịch nào tiện thì nhắn cô nhé, cô cập nhật ngay cho con ạ.
```

**Ý chính bắt buộc:** 1) Trấn an, sẵn sàng đổi. 2) Hỏi đổi phần nào / khung nào. 3) Danh sách lịch (1-1: 3; KNS: toàn bộ lớp trống) còn trống.

**Biến cần điền:** {phan_doi} (buổi 1-1 / lớp Kỹ năng sống / cả hai), {danh_sach_lich} (1-1: tối đa 3 lịch; KNS: toàn bộ lớp trống đúng khối, còn chỗ, khung :00/:30 – STT 38)

### C05

**Tình huống:** [Cả hai] Xác nhận lịch mới sau khi đổi + ghim  
**Áp dụng cho:** Cả hai  
**Khi nào dùng:** Đã xếp lại lịch mới thành công sau M07 / C04.

```
Dạ cô đã đổi xong lịch cho con rồi ạ:
- {lich_moi}
Lịch mới áp dụng từ {ngay_ap_dung}, lịch cũ ({lich_cu}) không còn nữa ạ. Cô ghim tin này để ba mẹ tiện theo dõi. Cô cảm ơn ba mẹ đã báo sớm cho cô ạ!
```

**Ý chính bắt buộc:** 1) Báo đã đổi. 2) Lịch mới + ngày áp dụng. 3) Lịch cũ không còn. 4) Báo đã ghim. 5) Cảm ơn.

**Biến cần điền:** {lich_moi}, {ngay_ap_dung}, {lich_cu}

## Câu hỏi PH & trả lời sẵn

### Q01

**PH nói/hỏi (cách diễn đạt thường gặp):** «Con không còn lịch rảnh nào khác đâu» / «Chỉ học được đúng giờ đó thôi» / «Ngoài giờ đó con kín lịch rồi»  
**Mã tình huống liên quan:** M01, M02, P05, P08  
**Áp dụng cho:** 1-1

```
Dạ cô hiểu ạ, lịch của con trong tuần đã khá kín, cô cảm ơn ba mẹ đã chia sẻ rõ với cô. Cô rất xin lỗi vì khung {gio_cu} các thầy cô đều đã có lớp dạy, mong ba mẹ thông cảm giúp cô ạ.
Ba mẹ xem giúp cô con còn khoảng trống nào khác không, dù chỉ 1 tiếng hoặc vào cuối tuần (T7, CN) cũng được ạ. Có thêm khung là cô sẽ cố gắng tìm mentor phù hợp cho con ngay.
```

**Bước tiếp theo của công cụ:** PH đưa thêm khung → kiểm → P04 / P08. Vẫn không có khung nào khác → note vào ticket «Xếp lớp tự động» hiện có (STT 59: nhờ mentor mở thêm lịch / hướng xử lý); báo PH đã chuyển nhà trường tìm thêm mentor, KHÔNG hứa ngày.

**Ghi chú chị sửa:** Chờ chị chốt: STT 59 – ca 1-1 lịch cả tuần không khớp mentor nào (hiện: dừng + note ticket).

### Q02

**PH nói/hỏi (cách diễn đạt thường gặp):** «Cho con học giờ đó với mentor nào cũng được» / «Mentor nào cũng được, miễn đúng giờ»  
**Mã tình huống liên quan:** M01, M03, P08  
**Áp dụng cho:** 1-1

```
Dạ cô cảm ơn ba mẹ ạ! Cô tìm ngay mentor còn trống đúng khung {gio_PH} cho con và báo lại ba mẹ liền nhé.
```

**Bước tiếp theo của công cụ:** Tìm mentor rảnh đúng giờ (không Matching, đã khai lịch rảnh, ít lớp hơn – STT 28, 31, 35). Có → P07/P04 → C01/C02 + C03. Không → M02 (ca c).

### Q03

**PH nói/hỏi (cách diễn đạt thường gặp):** «Cho con học 2 buổi/tuần được không?» / «Học thêm buổi 1-1 được không?»  
**Mã tình huống liên quan:** M01, M02, M03, P06  
**Áp dụng cho:** 1-1

```
Dạ cô cảm ơn ba mẹ đã quan tâm đến việc học của con ạ. Số buổi Mentor 1-1 của con đang theo gói học hiện tại, cô xin phép chuyển câu hỏi của ba mẹ cho bộ phận tư vấn để hỗ trợ ba mẹ chính xác nhất nhé. Trong lúc đó cô vẫn xếp lịch học theo gói hiện tại cho con ạ.
```

**Bước tiếp theo của công cụ:** Số buổi theo gói (STT 13–18). Thêm buổi = đổi gói/học phí → note vào ticket «Xếp lớp tự động» hiện có cho CS (STT 43). Tiếp tục deal lịch theo gói hiện tại.

**Ghi chú chị sửa:** Câu này đụng gói → chỉ báo chuyển tư vấn, không báo giá/không hứa.

### Q04

**PH nói/hỏi (cách diễn đạt thường gặp):** «Lịch con thay đổi theo tuần» / «Con học ca xoay, không cố định» / «Tuần nào biết tuần đó»  
**Mã tình huống liên quan:** M02  
**Áp dụng cho:** 1-1

```
Dạ cô hiểu ạ, lịch của con thay đổi nên ba mẹ khó báo trước, mong ba mẹ thông cảm vì lớp Mentor 1-1 cần một khung cố định hằng tuần để mentor giữ lịch cho con ạ.
Ba mẹ xem giúp cô khung nào tuần nào con cũng rảnh (vd. tối CN, sáng T7) nhé, cô sẽ cố gắng xếp lớp phù hợp cho con ạ.
```

**Bước tiếp theo của công cụ:** PH đưa khung cố định → P08 / P04. Không có khung cố định nào → note vào ticket «Xếp lớp tự động» hiện có cho CS.

**Ghi chú chị sửa:** Lớp 1-1 là lịch cố định (theo mẫu C01/C02 «lịch cố định»).

### Q05

**PH nói/hỏi (cách diễn đạt thường gặp):** «Cho con học với cô/thầy buổi đầu được không?» / «Con quen mentor đó rồi, giữ mentor cũ nhé» / «Không đổi mentor được à?»  
**Mã tình huống liên quan:** M03, P07  
**Áp dụng cho:** 1-1

```
Dạ cô hiểu ạ, con đã quen mentor {mentor_OB} từ buổi đầu nên ba mẹ muốn giữ là rất hợp lý. Cô rất xin lỗi vì khung {gio_cu} mentor đã có lớp dạy, mong ba mẹ thông cảm giúp cô ạ.
Để con vẫn học cùng mentor {mentor_OB}, mentor hiện còn trống các khung sau:
1. {lua_chon_1}
2. {lua_chon_2}
3. {lua_chon_3}
Ba mẹ xem con sắp xếp được khung nào thì nhắn cô nhé. Nếu các khung này chưa tiện, cô sẽ xếp mentor khác dạy đúng khung {gio_cu} cho con ạ.
```

**Bước tiếp theo của công cụ:** PH chọn khung của mentor OB → P01. Không học được khung nào → P07 (đổi mentor đúng giờ PH chọn). Mentor OB không còn khung trống nào → M01/M02 (ca c). Note ticket «Xếp lớp tự động» (STT 54): Đã nhắn PH: "<nội dung>" - chờ phản hồi / PH chọn <khung>.

### Q06

**PH nói/hỏi (cách diễn đạt thường gặp):** «Lớp KNS bao nhiêu bạn?» / «Lớp đông không?» / «Con học với bao nhiêu bạn?»  
**Mã tình huống liên quan:** M04, P05  
**Áp dụng cho:** KNS

```
Dạ lớp Kỹ năng sống của con học cùng các bạn đúng lứa tuổi qua Google Meet, mỗi tuần 1 buổi ạ. Lớp {lop_KNS} hiện có {si_so_lop} bạn, đủ để các con tương tác, thảo luận cùng nhau ạ.
```

**Bước tiếp theo của công cụ:** Trả lời xong → quay lại mời PH chọn lớp (M04 / P05).

**Ghi chú chị sửa:** Chờ chị chốt: có báo sĩ số cụ thể cho PH không, và sĩ số tối đa lớp KNS là bao nhiêu (rule hiện chỉ nói «không vượt sức chứa»).

### Q07

**PH nói/hỏi (cách diễn đạt thường gặp):** «Lớp KNS học gì?» / «Kỹ năng sống dạy những gì?» / «Học online hay offline?»  
**Mã tình huống liên quan:** M04, C01, C02  
**Áp dụng cho:** KNS

```
Dạ lớp của con là lớp Kỹ năng sống & Giáo dục giới tính toàn diện, học qua Google Meet, 1 buổi/tuần cùng các bạn đúng lứa tuổi ạ. {noi_dung_KNS}
Ba mẹ cần thêm thông tin chương trình, cô gửi bộ phận tư vấn hỗ trợ ba mẹ chi tiết nhé ạ.
```

**Bước tiếp theo của công cụ:** Tên lớp + hình thức lấy đúng từ mẫu C01/C02. Nội dung chi tiết chưa có rule → bỏ {noi_dung_KNS} hoặc dùng câu chị chốt. Hỏi sâu về chương trình → note vào ticket «Xếp lớp tự động» hiện có cho CS.

**Ghi chú chị sửa:** Chờ chị chốt: 1–2 câu giới thiệu nội dung KNS chuẩn để điền {noi_dung_KNS}.

### Q08

**PH nói/hỏi (cách diễn đạt thường gặp):** «Con học lớp anh/chị lớn hơn được không?» / «Cho con học lớp em nhỏ hơn giờ đó» / «Con học trước 1 lớp rồi, cho lên lớp trên»  
**Mã tình huống liên quan:** M04, P05  
**Áp dụng cho:** KNS

```
Dạ cô cảm ơn ba mẹ ạ. Lớp Kỹ năng sống được chia theo khối để nội dung bài học phù hợp với độ tuổi của con, nên cô rất xin lỗi là chưa xếp con vào lớp khác khối được, mong ba mẹ thông cảm giúp cô ạ.
Các lớp đúng khối của con còn chỗ:
{danh_sach_lop_KNS}
Ba mẹ thấy lớp nào tiện thì nhắn cô nhé, cô chốt cho con ngay ạ.
```

**Bước tiếp theo của công cụ:** Rule: KNS chỉ xếp đúng khối/nhóm tuổi (STT 25–26, bắt buộc, không lệch khối). PH chê giờ các lớp đúng khối → P14 (thuyết phục, STT 63); từ chối dứt khoát mọi lớp → P09 (ghi nhận + ticket «Mở lớp KNS» + note ticket, không hứa mở lớp – STT 27, 74).

### Q09

**PH nói/hỏi (cách diễn đạt thường gặp):** «Con chỉ học được đúng giờ đó thôi» / «Không còn giờ nào khác» / «Mở lớp giờ đó cho con đi»  
**Mã tình huống liên quan:** M04, P05, P09  
**Áp dụng cho:** KNS

```
Dạ cô hiểu ạ, lịch của con khá kín nên ba mẹ mong con học đúng khung {gio_PH}. Cô rất xin lỗi vì lớp khung này đã đủ bạn, mong ba mẹ thông cảm giúp cô ạ.
Cô gợi ý ba mẹ thử sắp xếp cho con theo một trong hai hướng này nhé:
1. {huong_1}
2. {huong_2}
Các lớp đều là các bạn cùng lứa tuổi với con, con vào học được ngay từ tuần này. Ba mẹ cân nhắc giúp cô 1 lớp để con không bị lỡ chương trình nhé ạ.
```

**Bước tiếp theo của công cụ:** Chưa gửi P14 → trả lời như trên (thuyết phục, STT 63). {huong_1}/{huong_2} như P14 (vd. «Lớp tối thứ 7, 20:00–21:00: mỗi tuần con chỉ học 1 buổi, hôm sau Chủ nhật con được nghỉ…»; «Lớp Chủ nhật ban ngày, {cac_khung_CN}: học ban ngày con tỉnh táo hơn»), chỉ lấy lớp thực tế còn trống. Không hứa mở lớp, không ghi nhận / báo nhà trường (STT 27, 63). PH chọn → P01. Đã thuyết phục mà PH vẫn khẳng định không học được lớp nào → P09 (ghi nhận) + lên ticket mới type «Mở lớp KNS» bằng SĐT HS (STT 74). Note ticket «Xếp lớp tự động» kèm id/link ticket «Mở lớp KNS» (STT 54, 74).

### Q10

**PH nói/hỏi (cách diễn đạt thường gặp):** «Giờ tối muộn quá, có lớp sớm hơn không?» / «20h muộn quá con không học được, có ngày nào 19h không?» / «Lớp cuối tuần có không?»  
**Mã tình huống liên quan:** M04, P05  
**Áp dụng cho:** KNS

```
Dạ cô hiểu ạ, học buổi tối muộn ba mẹ lo con mệt là rất đúng. Cô đã kiểm tra lại, các lớp Kỹ năng sống {khung_ph} cho các bạn {khoi} hiện đều đã đủ bạn, cô rất xin lỗi ba mẹ ạ.
Ba mẹ cân nhắc giúp cô một trong hai cách này nhé:
1. Lớp tối thứ 7, 20:00–21:00: mỗi tuần con chỉ học 1 buổi, hôm sau Chủ nhật được nghỉ nên con không bị mệt hay ảnh hưởng giờ dậy ạ.
2. Lớp Chủ nhật ban ngày, {cac_khung_CN}: học ban ngày con sẽ tỉnh táo, thoải mái hơn.
Con được học ngay cùng các bạn đúng lứa tuổi, ba mẹ chọn giúp cô 1 lớp tiện nhất cho con nhé ạ.
```

**Bước tiếp theo của công cụ:** Như P14 (STT 63): gợi ý theo lớp THỰC TẾ còn trống đúng khối (STT 38); không có lớp T7 20h / CN ban ngày thì đổi dòng tương ứng theo ghi chú biến của P14. Không mời báo giờ khác, không ghi nhận / báo nhà trường (STT 27, 63). PH chọn → P01. Từ chối dứt khoát mọi lớp → P09 (ghi nhận) + ticket «Mở lớp KNS» + note ticket (STT 74).

### Q11

**PH nói/hỏi (cách diễn đạt thường gặp):** «Chốt 1-1 trước, KNS để ba mẹ xem lại» / «Lịch KNS ok, còn 1-1 chưa được»  
**Mã tình huống liên quan:** M05, P02  
**Áp dụng cho:** Cả hai

```
Dạ cô cảm ơn ba mẹ ạ! Cô chốt {phan_da_chot} {lich_da_chot} cho con trước nhé, lát nữa cô gửi ba mẹ tin xác nhận.
Với {phan_con_lai}, ba mẹ cứ thong thả xem lại, có lịch tiện thì nhắn cô, cô xếp cho con ngay ạ.
```

**Bước tiếp theo của công cụ:** P02: xếp phần đã chốt → C01/C02 (chỉ mục đã có lịch) + C03. Phần còn lại deal tiếp; 1 chuỗi nhắc chung, note chung trên 1 ticket «Xếp lớp tự động» cho HS (STT 54, 62).

### Q12

**PH nói/hỏi (cách diễn đạt thường gặp):** «Sao cả 2 lớp đều không xếp được?» / «Đăng ký rồi mà chưa có lớp nào»  
**Mã tình huống liên quan:** M05  
**Áp dụng cho:** Cả hai

```
Dạ cô rất xin lỗi ba mẹ vì chưa xếp được lịch như mong muốn, mong ba mẹ thông cảm giúp cô ạ. Khung ba mẹ chọn thì buổi Mentor 1-1 {ly_do_1_1}, còn lớp Kỹ năng sống đã đủ sĩ số. Cô đã tìm sẵn các lịch còn trống gần nhất cho cả hai lớp ở tin trên, ba mẹ chọn giúp cô nhé, chốt trước một phần cũng được ạ.
```

**Bước tiếp theo của công cụ:** Nhắc lại lựa chọn của M05 (kiểm còn trống). PH đòi hoàn học phí / dừng học hoặc khiếu nại (Sale, mentor) → theo P13 (gửi tin ghi nhận + link điều khoản, lên ticket mới type «Hoàn phí trong giai đoạn chưa xếp lớp» bằng SĐT HS, note + resolve ticket «Xếp lớp tự động» – STT 71). Note ticket (STT 54).

### Q13

**PH nói/hỏi (cách diễn đạt thường gặp):** «Cho 2 lớp học cùng 1 ngày» / «Học liền nhau 1-1 rồi KNS được không?»  
**Mã tình huống liên quan:** M05, P02  
**Áp dụng cho:** Cả hai

```
Dạ vâng ạ, cô sẽ ưu tiên tìm 2 lớp cùng ngày cho con tiện sắp xếp nhé. Các lịch còn trống phù hợp:
{danh_sach_lich}
Ba mẹ xem giúp cô ạ.
```

**Bước tiếp theo của công cụ:** Lọc lịch 1-1 + KNS cùng ngày, không trùng giờ (rule: không đề xuất lịch trùng lịch HS đang có). Không có cặp nào → báo PH và đưa lựa chọn gần nhất.

### Q14

**PH nói/hỏi (cách diễn đạt thường gặp):** «Tối các ngày trong tuần» / «Cuối tuần» / «Sau 8h tối»  
**Mã tình huống liên quan:** M06, P11  
**Áp dụng cho:** Cả hai

```
Dạ cô cảm ơn ba mẹ ạ. Theo khung ba mẹ báo, cô tìm được các lịch còn trống cho con:
{danh_sach_lich}
Ba mẹ thấy lịch nào tiện thì nhắn cô nhé, cô chốt cho con ngay ạ.
```

**Bước tiếp theo của công cụ:** Khung chung chung → gửi lựa chọn khớp nhất (P11). 1-1: tối đa 3; KNS: toàn bộ lớp đúng khối (STT 38).

### Q15

**PH nói/hỏi (cách diễn đạt thường gặp):** «Lịch rảnh đã báo mentor hôm OB rồi mà» / «Sao hỏi lại?»  
**Mã tình huống liên quan:** M06  
**Áp dụng cho:** Cả hai

```
Dạ cô rất xin lỗi ba mẹ vì phải hỏi lại ạ. Hôm buổi đầu cô chưa nhận đủ lịch rảnh của con nên muốn xác nhận lại để xếp lớp thật chính xác cho con. Ba mẹ nhắn giúp cô vài khung con rảnh (vd. «T3 19:00, T7 9:00») nhé ạ.
```

**Bước tiếp theo của công cụ:** Đọc lại tin cũ của PH + báo cáo OB trước khi hỏi (STT 47). Có lịch → P04/P05/P06.

### Q16

**PH nói/hỏi (cách diễn đạt thường gặp):** «Đổi lịch từ tuần này luôn được không?» / «Mai đổi luôn nhé»  
**Mã tình huống liên quan:** M07, C04  
**Áp dụng cho:** Cả hai

```
Dạ cô sẽ cố gắng đổi sớm nhất cho con ạ. Để mentor/lớp kịp chuẩn bị, buổi học theo lịch mới sẽ bắt đầu sau ít nhất 24 giờ kể từ lúc chốt, mong ba mẹ thông cảm giúp cô ạ. Các lịch còn trống gần nhất:
{danh_sach_lich}
```

**Bước tiếp theo của công cụ:** Buổi đầu lịch mới ≥24h (STT 5). Chốt → C05 + gửi lại C01/C02 + C03.

### Q17

**PH nói/hỏi (cách diễn đạt thường gặp):** «Học lại với mentor/lớp cũ được không?» / «Con muốn học đúng lớp cũ»  
**Mã tình huống liên quan:** M08, M09  
**Áp dụng cho:** Cả hai

```
Dạ cô hiểu ạ, con quen lớp cũ nên ba mẹ muốn giữ là rất hợp lý. {tinh_trang_lop_cu} Cô đã tìm các lịch gần nhất với lịch cũ của con:
{danh_sach_lich}
Ba mẹ xem giúp cô nhé ạ.
```

**Bước tiếp theo của công cụ:** Lớp/mentor cũ còn chỗ → xếp lại (M08). Hết → M09: lớp KNS khác đúng khối / mentor khác đúng khung cũ (STT 50). {tinh_trang_lop_cu}: còn chỗ = «Lớp/mentor cũ của con vẫn còn chỗ, cô xếp con về lại nhé ạ.» (gửi M08); hết = «Cô rất xin lỗi, lớp cũ hiện đã đủ sĩ số, mong ba mẹ thông cảm ạ.» (theo M09).

### Q18

**PH nói/hỏi (cách diễn đạt thường gặp):** «Để ba mẹ hỏi con đã» / «Tối ba mẹ trả lời nhé» / «Để xem lịch rồi báo»  
**Mã tình huống liên quan:** Mọi mẫu mở đầu, P01–P11  
**Áp dụng cho:** Cả hai

```
Dạ vâng ạ, ba mẹ cứ thong thả trao đổi với con nhé. Có lịch phù hợp ba mẹ nhắn cô, cô xếp lớp cho con ngay ạ. Cô cảm ơn ba mẹ!
```

**Bước tiếp theo của công cụ:** Không gửi thêm lựa chọn. Note ticket «Xếp lớp tự động» «PH hẹn trả lời sau» (STT 54). Giữ chuỗi nhắc STT 40 (N01 sau 4 tiếng…).

### Q19

**PH nói/hỏi (cách diễn đạt thường gặp):** «Con muốn học sớm từ 5h sáng» / «Cho con học 5h–6h được không?» / «Học sáng sớm trước giờ đi học»  
**Mã tình huống liên quan:** P06, M01, M04  
**Áp dụng cho:** Cả hai

```
Dạ cô cảm ơn ba mẹ đã báo giờ ạ. Cô rất xin lỗi ba mẹ, khung 5h sáng hơi sớm so với lịch học của trường (các lớp {loai_lop} hiện học trong khung {khung_gio_truong}) nên cô chưa xếp được cho con, mong ba mẹ thông cảm giúp cô ạ.
Cô đã tìm một vài lịch còn trống gần nhất với mong muốn của ba mẹ:
{danh_sach_lich}
Ba mẹ thấy lịch nào tiện thì nhắn cô nhé. {cau_ket}
```

**Bước tiếp theo của công cụ:** Trước khi trả lời: kiểm có mentor/lớp đúng giờ PH chọn không (có → xếp, P04). Không → P06. PH vẫn chỉ học được giờ đó: KNS: chưa từ chối dứt khoát → P14 (thuyết phục, STT 63); từ chối dứt khoát mọi lớp → P09 (ghi nhận + ticket «Mở lớp KNS» + note ticket, không hứa mở lớp – STT 74); 1-1 → M02 (lịch cả tuần) → STT 59 nếu vẫn không khớp. {cau_ket}: 1-1 = «Nếu lịch trên không hợp lý, ba mẹ cho cô biết thêm giờ con rảnh, cô sẽ cố gắng xếp lớp phù hợp cho con.» / KNS = «Các lớp Kỹ năng sống trên đã ổn định lịch, ba mẹ thông cảm chọn giúp con 1 lớp còn trống để con vào học ngay nhé ạ.»

**Ghi chú chị sửa:** Chờ chị chốt: {khung_gio_truong} – khung giờ học của trường cho 1-1 và KNS (rule chưa có số cụ thể, không tự điền).

### Q20

**PH nói/hỏi (cách diễn đạt thường gặp):** «Cho con học sau 22h được không?» / «Con học thêm tới 21h30 mới về»  
**Mã tình huống liên quan:** P06  
**Áp dụng cho:** Cả hai

```
Dạ cô hiểu ạ, con học thêm về muộn nên ba mẹ muốn xếp lớp tối hơn. Cô rất xin lỗi ba mẹ, khung {gio_PH} hơi muộn so với lịch học của trường ({khung_gio_truong}) nên cô chưa xếp được cho con, mong ba mẹ thông cảm ạ.
Để con vẫn học đều mà không quá muộn, cô gửi ba mẹ các lịch còn trống gần nhất:
{danh_sach_lich}
Ba mẹ thấy lịch nào tiện thì nhắn cô nhé ạ.
```

**Bước tiếp theo của công cụ:** Như Q19 (P06). Không bịa khung giờ trường – dùng {khung_gio_truong}. KNS: PH chê giờ lớp còn trống nhưng chưa từ chối dứt khoát → P14 (STT 63), không ghi nhận / báo nhà trường.

**Ghi chú chị sửa:** Chờ chị chốt: {khung_gio_truong} (như Q19).

### Q21

**PH nói/hỏi (cách diễn đạt thường gặp):** «Lớp thể chất 5h30 có mà, sao 1-1/KNS không học sớm được?»  
**Mã tình huống liên quan:** P06  
**Áp dụng cho:** Cả hai

```
Dạ đúng rồi ạ, CLB Thể chất có khung 5h30–6h00 sáng ạ. Còn lớp {loai_lop} học theo khung {khung_gio_truong} của trường nên cô chưa xếp sớm hơn được, mong ba mẹ thông cảm giúp cô ạ. Cô gửi ba mẹ các lịch gần nhất còn trống:
{danh_sach_lich}
```

**Bước tiếp theo của công cụ:** Khung Thể chất lấy đúng STT 60 (5h30–6h00 / 6h00–6h30 / 21h15–21h45). Tiếp tục như P06.

**Ghi chú chị sửa:** Chờ chị chốt: {khung_gio_truong}.

### Q22

**PH nói/hỏi (cách diễn đạt thường gặp):** «Mentor mới là ai?» / «Thầy cô đó dạy có kinh nghiệm không?» / «Cho xin thông tin mentor»  
**Mã tình huống liên quan:** P07, P10  
**Áp dụng cho:** 1-1

```
Dạ, con sẽ học cùng mentor {mentor_moi} ạ. {gioi_thieu_mentor}
Trong buổi học đầu mentor sẽ làm quen và tìm hiểu kỹ về con, ba mẹ yên tâm nhé. Nếu ba mẹ có mong muốn gì thêm về mentor, ba mẹ cứ chia sẻ để cô hỗ trợ con tốt nhất ạ.
```

**Bước tiếp theo của công cụ:** Chỉ dùng thông tin mentor có thật trên hệ thống ({gioi_thieu_mentor}); không có thì bỏ câu đó, KHÔNG tự viết kinh nghiệm/bằng cấp. PH đồng ý → xếp → C01/C02 + C03. PH muốn mentor khác → P10.

**Ghi chú chị sửa:** Chờ chị chốt: nguồn thông tin giới thiệu mentor (hồ sơ nào được phép gửi PH).

### Q23

**PH nói/hỏi (cách diễn đạt thường gặp):** «Mentor dạy không hợp» / «Con không thích thầy/cô» / «Mentor vào trễ»  
**Mã tình huống liên quan:** P10  
**Áp dụng cho:** 1-1

```
Dạ em xin phép ghi nhận thông tin từ phía gia đình và báo lại nhà trường để, sau đó sẽ phản hồi lại gia đình trong thời gian sớm nhất. Em xin phép gửi gia đình mình file điều khoản dịch vụ, để cập nhật thông tin quyền lợi trước ạ
https://www.teencare.vn/dieukhoan
```

**Bước tiếp theo của công cụ:** Khiếu nại mentor TRONG lúc deal lịch → xử lý như nhánh khiếu nại/hoàn phí (STT 71, theo P13): gửi tin ghi nhận + link điều khoản (cột E), lên ticket Intercom MỚI bằng SĐT HS (mô tả: mã HS + chi tiết vấn đề), ticket type «Hoàn phí trong giai đoạn chưa xếp lớp» – không chọn Assignee / Team inbox (Intercom tự chuyển theo type) → ticket «Xếp lớp tự động» hiện tại: note lại thông tin, gồm việc đã lên ticket mới (kèm id/link), rồi resolve; không đổi type ticket xếp lớp. Trước giai đoạn nhắn deal lịch → không nhắn PH, note ticket, 24h sau check lại (STT 73). Chỉ dùng P10 khi PH muốn đổi mentor mà KHÔNG khiếu nại. (Rule STT 70, 71, 73 – chị chốt 07/12, sửa 16:39)

### Q24

**PH nói/hỏi (cách diễn đạt thường gặp):** «Học phí bao nhiêu?» / «Gói này còn mấy buổi?» / «Có khuyến mãi không?»  
**Mã tình huống liên quan:** P12  
**Áp dụng cho:** Cả hai

```
(Không gửi tin – bot không trả lời câu hỏi học phí / gói / khuyến mãi; Sale trả lời PH.)
```

**Bước tiếp theo của công cụ:** Không trả lời PH, không gửi câu báo chuyển bộ phận – Sale trả lời (chị chốt 07/12 16:39). Note vào ticket «Xếp lớp tự động» hiện có: PH hỏi học phí/gói – để Sale trả lời (STT 43; 1 HS = 1 ticket, STT 62 – không mở ticket mới).

### Q25

**PH nói/hỏi (cách diễn đạt thường gặp):** «Cho con nghỉ một thời gian» / «Bảo lưu giúp ba mẹ» / «Không học nữa, hoàn phí»  
**Mã tình huống liên quan:** P13  
**Áp dụng cho:** Cả hai

```
• «Cho con nghỉ một thời gian» / «Bảo lưu giúp ba mẹ» → gửi kịch bản bảo lưu M10.
• «Không học nữa, hoàn phí» → gửi tin:
Dạ em xin phép ghi nhận thông tin từ phía gia đình và báo lại nhà trường để, sau đó sẽ phản hồi lại gia đình trong thời gian sớm nhất. Em xin phép gửi gia đình mình file điều khoản dịch vụ, để cập nhật thông tin quyền lợi trước ạ
https://www.teencare.vn/dieukhoan
```

**Bước tiếp theo của công cụ:** Theo P13. Bảo lưu (1 rule chung, trước hay trong deal lịch đều vậy – STT 70): gửi kịch bản M10 xác nhận + thuyết phục; PH vẫn nhất quyết bảo lưu → lên ticket Intercom MỚI bằng SĐT HS (mô tả: mã HS + chi tiết vấn đề), ticket type «Bảo lưu» – không chọn Assignee / Team inbox (Intercom tự chuyển theo type) → ticket «Xếp lớp tự động» hiện tại: note lại thông tin, gồm việc đã lên ticket mới (kèm id/link), rồi resolve; không đổi type ticket xếp lớp; không xếp lớp. Hoàn học phí / dừng học / khiếu nại (Sale, mentor) TRONG lúc deal lịch (STT 71): gửi tin ghi nhận + link điều khoản → lên ticket Intercom MỚI bằng SĐT HS (mô tả: mã HS + chi tiết vấn đề), ticket type «Hoàn phí trong giai đoạn chưa xếp lớp» – không chọn Assignee / Team inbox (Intercom tự chuyển theo type) → ticket «Xếp lớp tự động» hiện tại: note lại thông tin, gồm việc đã lên ticket mới (kèm id/link), rồi resolve; không đổi type ticket xếp lớp; dừng deal lịch. Dừng xếp + dừng nhắc (STT 12). Hoàn học phí / dừng học / khiếu nại phát sinh TRƯỚC giai đoạn nhắn deal lịch (vd từ báo cáo OB / ticket, chưa nhắn PH) → không nhắn gì cho PH, chỉ note vào ticket «Xếp lớp tự động», hẹn 24h sau check lại (không resolve, không lên ticket mới) – STT 73. (Rule STT 70, 71, 73 – chị chốt 07/12, sửa 16:39)

### Q26

**PH nói/hỏi (cách diễn đạt thường gặp):** «Ok» / «Ừ» / «👍» (không chọn lịch)  
**Mã tình huống liên quan:** N01, N02, N03  
**Áp dụng cho:** Cả hai

```
Dạ cô cảm ơn ba mẹ ạ. Ba mẹ chọn giúp cô lịch số mấy để cô chốt cho con nhé ạ?
```

**Bước tiếp theo của công cụ:** Chưa đủ để chốt → hỏi lại (giống P11). Vẫn tính trong chuỗi nhắc STT 40.

### Q27

**PH nói/hỏi (cách diễn đạt thường gặp):** «Chờ lâu quá!» / «Nhắn mãi chưa xếp được lớp» / «Sao chậm vậy?»  
**Mã tình huống liên quan:** N01, N02, N03, M01–M09  
**Áp dụng cho:** Cả hai

```
Dạ cô rất xin lỗi ba mẹ vì để ba mẹ và con phải chờ lâu, mong ba mẹ thông cảm giúp cô ạ. Cô đang ưu tiên xếp lớp cho con ngay đây. Các lịch còn trống gần nhất:
{danh_sach_lich}
Ba mẹ chọn giúp cô một lịch, cô chốt và gửi xác nhận cho con liền ạ.
```

**Bước tiếp theo của công cụ:** Ưu tiên ca này; kiểm lại lịch còn trống. PH đòi hoàn học phí / dừng học hoặc khiếu nại (Sale, mentor, dịch vụ khác) → theo P13 (gửi tin ghi nhận + link điều khoản, lên ticket mới type «Hoàn phí trong giai đoạn chưa xếp lớp» bằng SĐT HS, note + resolve ticket «Xếp lớp tự động» – STT 71). Note ticket (STT 54).

### Q28

**PH nói/hỏi (cách diễn đạt thường gặp):** «Sao gói học đã tính hạn rồi?» / «Chưa học buổi nào mà đã tính thời hạn?»  
**Mã tình huống liên quan:** N03  
**Áp dụng cho:** Cả hai

```
Dạ cô hiểu băn khoăn của ba mẹ ạ. Tài khoản học của con được kích hoạt từ ngày {ngay_kich_hoat} nên thời hạn khóa học đã bắt đầu tính từ ngày đó, cô nhắn để ba mẹ chốt lịch sớm, giúp con học trọn vẹn quyền lợi của khóa học ạ. Thông tin chi tiết về thời hạn gói, cô xin phép chuyển bộ phận chăm sóc hỗ trợ ba mẹ chính xác nhất nhé.
```

**Bước tiếp theo của công cụ:** Thời hạn/gói → note vào ticket «Xếp lớp tự động» hiện có cho CS (STT 43); vẫn có thể chốt lịch nếu PH chọn. Không hứa gia hạn.

**Ghi chú chị sửa:** Chờ chị chốt: có được giải thích ngày kích hoạt hay chỉ chuyển CS.

### Q29

**PH nói/hỏi (cách diễn đạt thường gặp):** «Link học ở đâu?» / «Vào lớp bằng cách nào?» / «Mất link rồi»  
**Mã tình huống liên quan:** C01, C02  
**Áp dụng cho:** Cả hai

```
Dạ cô gửi lại ba mẹ link học của con nhé:
- Kỹ năng sống ({thu_KNS} {gio_bat_dau_KNS}): {link_meet_KNS}
- Mentor 1-1 ({thu_1_1} {gio_bat_dau_1_1}): {link_meet_1_1}
Đến giờ học con bấm vào link Google Meet là vào lớp ạ. Tin lịch học cô đã ghim trong nhóm để ba mẹ tiện xem lại nhé.
```

**Bước tiếp theo của công cụ:** Link lấy từ lớp trên hệ thống (như C01/C02), không tự tạo link. Không có link → note vào ticket «Xếp lớp tự động» hiện có cho CS.

### Q30

**PH nói/hỏi (cách diễn đạt thường gặp):** «Link lớp thể chất?» / «Con học thể chất giờ nào?» / «Thể chất học mấy buổi?»  
**Mã tình huống liên quan:** C01, C02  
**Áp dụng cho:** Cả hai

```
Dạ CLB Thể chất học qua Google Meet, 4 buổi/tuần, lịch học thứ 3, thứ 4, thứ 5, thứ 6, thứ 7, Chủ nhật; con chọn 1 trong 3 khung giờ ạ:
{link_the_chat}
Ba mẹ cho con vào đúng link của khung giờ con chọn nhé ạ.
```

**Bước tiếp theo của công cụ:** {link_the_chat} = đúng 3 dòng link theo khối (STT 60): Kid (2-3, 4-6) như C01; Teen (7-9, 10-12) như C02. Giữ nguyên, không đổi link.

### Q31

**PH nói/hỏi (cách diễn đạt thường gặp):** «Con lỡ buổi thì học bù được không?» / «Hôm đó con ốm, có học bù không?»  
**Mã tình huống liên quan:** C01, C02  
**Áp dụng cho:** Cả hai

```
Dạ cô cảm ơn ba mẹ đã báo trước ạ. Về việc học bù khi con vắng, cô xin phép chuyển bộ phận chăm sóc để hỗ trợ ba mẹ theo đúng quy định của khóa học nhé ạ.
```

**Bước tiếp theo của công cụ:** Chưa có rule học bù → không hứa; note vào ticket «Xếp lớp tự động» hiện có cho CS.

**Ghi chú chị sửa:** Chờ chị chốt: chính sách học bù / báo vắng (rule chưa có).

### Q32

**PH nói/hỏi (cách diễn đạt thường gặp):** «Sau này đổi lịch được không?» / «Lịch có cố định luôn không?»  
**Mã tình huống liên quan:** C01, C02, C05  
**Áp dụng cho:** Cả hai

```
Dạ lịch học của con là lịch cố định hằng tuần ạ. Nếu sau này lịch của con thay đổi, ba mẹ nhắn cô sớm, cô sẽ cố gắng tìm lịch còn trống phù hợp cho con nhé ạ.
```

**Bước tiếp theo của công cụ:** Rule hiện có: PH xin đổi → M07 (buổi đầu mới ≥24h). Chưa có giới hạn số lần / thời hạn báo trước → không hứa thêm.

**Ghi chú chị sửa:** Chờ chị chốt: chính sách đổi lịch sau khi chốt (số lần, báo trước bao lâu).

### Q33

**PH nói/hỏi (cách diễn đạt thường gặp):** «Lịch đúng rồi» / «Xác nhận» / «Ok cô»  
**Mã tình huống liên quan:** C01, C02  
**Áp dụng cho:** Cả hai

```
Dạ cô cảm ơn ba mẹ đã xác nhận ạ! Chúc con có buổi học đầu tiên thật vui. Có gì cần hỗ trợ ba mẹ cứ nhắn cô nhé ạ.
```

**Bước tiếp theo của công cụ:** Note ticket «Xếp lớp tự động»: «PH đã xác nhận lịch» (STT 54); nếu đã note «Đã xếp lớp <mã lớp> - lịch <thứ, giờ>» thì chuyển ticket sang resolved. Kết thúc luồng.

### Q34

**PH nói/hỏi (cách diễn đạt thường gặp):** «Ngày hết hạn sao ngắn vậy?» / «Tài khoản kích hoạt sai ngày»  
**Mã tình huống liên quan:** C03  
**Áp dụng cho:** Cả hai

```
Dạ cô cảm ơn ba mẹ đã kiểm tra kỹ ạ. Cô xin phép chuyển thông tin cho bộ phận chăm sóc kiểm tra lại tài khoản của con và phản hồi ba mẹ sớm nhất nhé ạ.
```

**Bước tiếp theo của công cụ:** Không trả lời nội dung. Note vào ticket «Xếp lớp tự động» hiện có cho CS theo STT 43 (1 HS = 1 ticket, STT 62 – không mở ticket mới).

### Q35

**PH nói/hỏi (cách diễn đạt thường gặp):** «Đổi sang thứ khác nhưng giữ mentor nhé» / «Đổi giờ KNS thôi, 1-1 giữ nguyên»  
**Mã tình huống liên quan:** C04, C05, M07  
**Áp dụng cho:** Cả hai

```
Dạ vâng ạ, cô giữ nguyên {phan_giu} và chỉ đổi {phan_doi} cho con nhé. Các lịch còn trống:
{danh_sach_lich}
Ba mẹ chọn giúp cô ạ.
```

**Bước tiếp theo của công cụ:** Chỉ đổi phần PH yêu cầu. 1-1 giữ mentor: chỉ đưa khung trống của mentor đó; không có → hỏi PH đổi mentor (P10). Chốt → C05 + gửi lại C01/C02 + C03.

### Q36

**PH nói/hỏi (cách diễn đạt thường gặp):** Tin không liên quan lịch học (hỏi điểm, app lỗi, hỏi chương trình khác…)  
**Mã tình huống liên quan:** Mọi mẫu  
**Áp dụng cho:** Cả hai

```
Dạ cô cảm ơn ba mẹ ạ, cô chuyển câu hỏi cho bộ phận phụ trách hỗ trợ ba mẹ nhé. Về lịch học của con, ba mẹ chọn giúp cô lịch phù hợp để cô chốt cho con ạ.
```

**Bước tiếp theo của công cụ:** Note vào ticket «Xếp lớp tự động» hiện có cho CS phần ngoài phạm vi (không mở ticket mới); vẫn tiếp tục luồng deal lịch.

### Q37

**PH nói/hỏi (cách diễn đạt thường gặp):** «Thứ 7 còn lịch sáng hoặc chiều không?» / «Có ngày nào học 19h không?» / «Còn lớp nào sớm hơn không?» (khung PH hỏi đã hết lớp trống)  
**Mã tình huống liên quan:** P14, M04, P05, P06  
**Áp dụng cho:** KNS

```
Dạ cô vừa kiểm tra giúp ba mẹ rồi ạ. Lớp Kỹ năng sống {khung_ph} dành cho các bạn {khoi} hiện đều đã đủ bạn, cô rất xin lỗi ba mẹ, mong ba mẹ thông cảm giúp cô ạ.
Cô gợi ý ba mẹ hai hướng này cho con nhé:
1. Lớp tối thứ 7, 20:00–21:00: mỗi tuần con chỉ học 1 buổi, hôm sau Chủ nhật con được nghỉ nên không ảnh hưởng giờ ngủ hay việc dậy sớm của con ạ.
2. Lớp Chủ nhật ban ngày, {cac_khung_CN}: học ban ngày nên con sẽ thoải mái, tỉnh táo hơn.
Các lớp này đều là các bạn cùng lứa tuổi với con, con vào học được ngay từ tuần này. Ba mẹ cân nhắc giúp cô chọn 1 lớp phù hợp nhất để con không bị lỡ chương trình nhé ạ.
```

**Bước tiếp theo của công cụ:** Dùng P14 (STT 63): thay {khung_ph}, {khoi}, {cac_khung_CN} theo lớp thực tế còn trống. KHÔNG trả lời kiểu «cô ghi nhận mong muốn / báo lại khi có lớp». PH chọn → P01. Từ chối dứt khoát mọi lớp còn trống → P09 (ghi nhận) + ticket «Mở lớp KNS» (STT 74). Note ticket «Xếp lớp tự động» (STT 54).

**Ghi chú chị sửa:** Thêm 05/12 sau role-play (câu PH hỏi thật lúc test). Mã nối tiếp sau Q36.
