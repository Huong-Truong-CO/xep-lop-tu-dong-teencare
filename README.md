# Xếp lớp / xếp lịch tự động cho phụ huynh (PH)

Bài nộp **Final – AI Builder Camp**. Công cụ hỗ trợ CO (Class Operations – vận hành lớp học) xếp lớp **Kỹ năng sống (KNS)** và **Mentor 1-1** cho học sinh sau buổi học thử (OB): đọc ticket «Xếp lớp tự động» trên Intercom, rút lịch rảnh từ báo cáo OB + tin phụ huynh, kiểm lịch trống trong DB (chỉ đọc), rồi **soạn nháp** tin deal lịch gửi PH và nháp note ticket cho CO duyệt.

> **Giai đoạn hiện tại: chỉ soạn nháp, người duyệt.** Bot không tự gửi tin PH, không tự tạo lớp, không tự note/resolve ticket, không ghi DB (đo trong bộ kiểm: 0 lần). Dữ liệu trong repo đã ẩn danh (mã HS dạng `HSxx`).

## 1. Mô tả dự án

**Bài toán.** Mỗi ngày có nhiều học sinh vừa học OB xong cần được xếp lớp chính thức. Máy xếp lớp tự động (luật v3) xếp được phần lớn, nhưng các ca không xếp được (mentor OB kín lịch, hết lớp KNS đúng giờ PH chọn, báo cáo OB mơ hồ, CO cần kiểm…) sinh ra ticket Intercom loại «Xếp lớp tự động». CO phải đọc từng ticket, tra lịch mentor/lớp, đối chiếu khối và trùng lịch, nhắn PH, rồi ghi chú — mất nhiều phút mỗi ca và dễ sót.

**Mục tiêu.** Tự động hoá cho tới khi CO chỉ cần **duyệt**: với mỗi ticket, bot (1) phân loại ca, (2) rút lịch rảnh có cấu trúc, (3) lấy các lịch trống *hợp lệ*, (4) đề xuất xử lý (xếp luôn / deal PH / hỏi lại / chuyển CO), (5) soạn tin PH + note ticket. Mục tiêu dài hạn: 100% tự động (tự gửi, tự xếp, tự resolve) khi được cấp quyền.

**Nguyên tắc thiết kế.** Luật xếp lớp chỉ có **một nơi** là máy xếp lớp; bot chỉ đề xuất những lịch nằm trong danh sách lịch trống thật (`lay_lich_trong`), không dựng bộ luật song song. Mơ hồ thì hỏi lại PH, không đoán.

### Sơ đồ pipeline

```mermaid
flowchart TD
    A[Ticket Intercom «Xếp lớp tự động»<br/>1 ticket = 1 HS] --> B{Phân loại}
    B -->|a: xếp mới bị ra ticket| C
    B -->|b: đổi lịch / quay lại sau bảo lưu| C
    C[Rút JSON lịch rảnh<br/>từ báo cáo OB + tin PH<br/>prompts/parse_ob_ph.md] --> D{Mơ hồ?}
    D -->|có| Q[Soạn tin hỏi lại PH<br/>mẫu M06]
    D -->|không| E[lay_lich_trong<br/>DB chỉ đọc: mentor rảnh,<br/>lớp KNS còn chỗ đúng khối,<br/>trừ chéo lịch 1-1 ↔ KNS]
    E -->|không khớp| F[Deal PH: gửi TOÀN BỘ lịch/lớp còn chỗ<br/>mẫu M01/M04 + nháp note «Đã nhắn PH …»]
    E -->|khớp| G[Chốt lịch với PH xong<br/>→ tạo lớp Mentor 1-1 «Xếp lớp» STT 33<br/>+ lấy link Meet từ lớp vừa tạo]
    G --> K[Xếp lớp KNS<br/>+ lấy link Meet buổi hợp lệ đầu]
    K --> T{Đủ link 1-1, KNS,<br/>3 link Thể chất theo khối?}
    T -->|đủ| TC[Gửi tin chốt C01 / C02<br/>src/tin_chot_lich.py]
    T -->|thiếu| NC[need_check: không gửi tin<br/>CO kiểm link]
    TC --> H[Note «Đã xếp lớp … – lịch …»<br/>+ resolve ticket]
    F -->|PH trả lời| C
    Q -->|PH trả lời| C
    E -->|nghi quá hạn học phí, chưa có hồ sơ LMS,<br/>deal chưa thanh toán…| X[Chuyển CO xác nhận<br/>không nhắn PH]
    F -->|PH nhất quyết bảo lưu<br/>sau kịch bản M10| BL[Lên ticket MỚI bằng SĐT HS, type «Bảo lưu»<br/>Intercom tự chuyển theo type<br/>→ note + resolve ticket Xếp lớp tự động]
    F -->|PH muốn hoàn học phí / dừng học /<br/>khiếu nại Sale, mentor| HP[Gửi mẫu M11 + link điều khoản<br/>→ lên ticket MỚI bằng SĐT HS, type<br/>«Hoàn phí trong giai đoạn chưa xếp lớp»<br/>Intercom tự chuyển theo type<br/>→ note + resolve ticket Xếp lớp tự động]
    F -->|KNS: lớp đúng giờ full 10/10,<br/>PH từ chối dứt khoát mọi lớp còn chỗ| MK[Gửi P09 ghi nhận, báo lại<br/>→ lên ticket MỚI bằng SĐT HS, type «Mở lớp KNS»<br/>Intercom tự chuyển theo type<br/>→ note ticket Xếp lớp tự động; 1-1 vẫn xếp<br/>resolve khi 1-1 xong]
    C -->|trước khi nhắn deal: OB/ticket ghi<br/>hoàn phí, dừng học, khiếu nại| TD[Không nhắn PH<br/>note ticket Xếp lớp tự động<br/>24h sau check lại]
    subgraph NHAP[Giai đoạn hiện tại: CHỈ SOẠN NHÁP — người duyệt mọi bước gửi/xếp/note/resolve]
      F
      Q
      G
      K
      TC
      NC
      H
      X
      BL
      TD
      HP
    end
```

Chi tiết rule: [`docs/rules.md`](docs/rules.md) · hướng dẫn cho bot: [`prompts/bot_instructions.md`](prompts/bot_instructions.md).

**Kênh nhắn PH:** Pancake, nick «Xếp Lớp - Vận Hành», nhắn vào nhóm Zalo của PH và tag PH; chỉ 8h–22h. Kịch bản và mẫu tin: [`prompts/ph_message_templates.md`](prompts/ph_message_templates.md); **toàn bộ kịch bản** (32 mẫu tin + 37 câu hỏi PH & trả lời sẵn, nguyên văn sheet nội bộ, đã ẩn thông tin): [`docs/kich_ban_nhan_tin.md`](docs/kich_ban_nhan_tin.md).

**Sau khi chốt lịch** (rule STT 72): chốt lịch với PH xong → tạo lớp Mentor 1-1 (thao tác «Xếp lớp», STT 33) + lấy link Meet ngay từ lớp vừa tạo → xếp lớp KNS + lấy link (meeting_url buổi hợp lệ đầu) → gửi tin chốt C01/C02 với đủ link 1-1, link KNS và 3 link CLB Thể chất cố định theo khối (STT 60).
- `src/tin_chot_lich.py`: `lay_link_1_1(...)` lấy link từ kết quả tạo lớp, không có thì đọc lại buổi 1-1 đầu của lớp vừa tạo (`src/sql/04_link_meet_1_1_lop_moi.sql.tpl`, chỉ SELECT); `lop_kns_tu_slot(slot)` lấy lịch + link KNS từ kết quả `lay_lich_trong`; `dung_tin_chot(...)` điền nguyên văn mẫu C01/C02. Thiếu link nào → `need_check`, không dựng tin. Module không tạo lớp, không gửi tin.

**Hai nhánh ngoài deal lịch** (rule STT 70–71, 73): bảo lưu là 1 rule chung (STT 70) cho cả trước và trong deal lịch; khiếu nại / hoàn phí / dừng học tách trong deal (STT 71) và trước deal (STT 73):
- PH muốn bảo lưu (trước hay trong deal lịch) → gửi kịch bản M10 xác nhận + thuyết phục; PH vẫn nhất quyết bảo lưu → lên **ticket Intercom MỚI** (tìm/gắn contact bằng **SĐT HS**; mô tả: **mã HS + chi tiết vấn đề**), ticket type **«Bảo lưu»** (**không chọn Assignee / Team inbox** – Intercom tự chuyển theo ticket type) → ticket «Xếp lớp tự động» hiện tại: **note lại thông tin, gồm việc đã lên ticket mới (kèm id/link ticket mới), rồi RESOLVE** – không đổi type ticket xếp lớp; không xếp lớp.
- Trong lúc deal lịch, PH muốn hoàn học phí, dừng học hoặc khiếu nại (Sale, mentor, dịch vụ) → gửi mẫu M11 kèm link điều khoản dịch vụ, rồi lên **ticket Intercom MỚI** (tìm/gắn contact bằng **SĐT HS**; mô tả: **mã HS + chi tiết vấn đề**), ticket type **«Hoàn phí trong giai đoạn chưa xếp lớp»** (**không chọn Assignee / Team inbox** – Intercom tự chuyển theo ticket type) → ticket «Xếp lớp tự động» hiện tại: **note lại thông tin, gồm việc đã lên ticket mới (kèm id/link ticket mới), rồi RESOLVE** – không đổi type ticket xếp lớp.
- **Hoàn phí / dừng học / khiếu nại TRƯỚC giai đoạn nhắn deal lịch** (vd báo cáo OB / ticket ghi; chưa nhắn PH) → **không nhắn gì cho PH**, không lên ticket mới, chỉ note vào ticket «Xếp lớp tự động» và **24h sau check lại** (STT 73; `giai_doan="truoc_deal"` → `recheck_sau_gio=24`; bảo lưu không có nhánh này).
- PH hỏi học phí / gói / khuyến mãi → bot không trả lời, Sale trả lời; chỉ note ticket (STT 43).
- **KNS full, PH không nhận lớp khác** (STT 74, CO chốt 09/12): lớp KNS đúng khối ở khung PH muốn đã full 10/10 (tính cả bảo lưu), không còn lớp cùng khối trống ở khung đó, PH từ chối dứt khoát toàn bộ lớp cùng khối còn chỗ (đã thuyết phục P14) → vẫn gửi P09 (cô ghi nhận, kiểm tra lịch rồi báo lại; không hứa mở lớp) rồi lên **ticket Intercom MỚI** (SĐT HS; mô tả: mã HS + khối, thứ + giờ PH muốn, lớp đã full, các khung đã đề xuất PH từ chối), ticket type **«Mở lớp KNS»** (không chọn Assignee / Team inbox) → ticket «Xếp lớp tự động»: note kèm id/link ticket «Mở lớp KNS»; Mentor 1-1 vẫn xếp nếu đã chốt (tin chốt C01/C02 thiếu link KNS → need_check); resolve khi 1-1 xong hoặc không có 1-1, 1-1 còn deal thì chưa resolve. Dựng bằng `ke_hoach_mo_lop_kns(...)`.
- Kế hoạch từng bước dựng bằng `src/chuyen_ticket.py` (`ke_hoach_chuyen_ticket`): dữ liệu ticket mới (SĐT, type, mô tả), tin M11 và note mẫu cho ticket xếp lớp; hàm **không** gọi Intercom, không tạo ticket. Thiếu mã HS / chi tiết, SĐT sai, hoặc thiếu id/link ticket mới → báo lỗi, không tự đoán.

## 2. Hướng dẫn sử dụng

**Ai dùng.** CO vận hành lớp (duyệt nháp, gửi tin, bấm «Xếp lớp»); đội kỹ thuật giữ máy xếp lớp (luật v3) và quyền DB. Bot chạy ở vai trợ lý cho CO.

**Lịch chạy.**
- Máy xếp lớp (có sẵn, không thuộc repo này): quét **30 phút/lần, 24/7**.
- Bot (giai đoạn nháp): chạy theo lô khi CO giao việc (Checkpoint 2 chạy 10–20 ticket/lượt; giới hạn thiết kế ≤ 30 ticket/lượt). Tin gửi PH chỉ trong khung 8h–22h (khi sang giai đoạn tự gửi).
- Khi chuyển sang tự động (CO xác nhận): bot quét ticket mới **30 phút/lần**, cùng chu kỳ check tin PH phản hồi trên Pancake.

**Chạy thử không cần DB/token (dữ liệu tổng hợp):**

```bash
python3 demo.py                 # báo cáo OB mẫu -> JSON -> lay_lich_trong -> đề xuất + nháp tin PH
python3 tests/test_parse_gio.py # test chuẩn hoá giờ thiếu sáng/chiều
python3 tests/test_parse_ob_ph.py # test bước rút lịch (LLM giả lập, JSON hỏng, luật offline) – không gọi mạng
python3 tests/test_chuyen_ticket.py # test kế hoạch ticket nhánh bảo lưu / hoàn phí / mở lớp KNS – dữ liệu giả
python3 tests/test_tin_chot_lich.py # test tin chốt C01/C02: đủ link mới dựng tin, thiếu link → need_check – link giả
python3 -m src.parse_ob_ph "1:1 Thứ 7 : 3-3h30. KNS T4: 14h00-15h00"   # rút lịch 1 đoạn văn bản -> JSON
```

Bước rút lịch (`src/parse_ob_ph.py`): có `LLM_API_KEY` (+ tuỳ chọn `LLM_BASE_URL`, `LLM_MODEL`, xem `.env.example`) thì gọi LLM theo `prompts/parse_ob_ph.md`; không có key thì dùng luật offline đơn giản, kết quả ghi `"_source": "offline_rules"` và không chắc thì `need_clarify=true`.

**Chạy với DB/Intercom thật (đọc-only):**

```bash
cp .env.example .env            # điền DATABASE_URL_READONLY, INTERCOM_ACCESS_TOKEN, INTERCOM_TICKET_TYPE_ID
set -a; . ./.env; set +a
pip install -r requirements.txt

# 1) liệt kê ticket đang chờ / xem 1 ticket (SĐT đã che)
python3 src/intercom_readonly.py list submitted
python3 src/intercom_readonly.py get <ticket_id>

# 2) lấy lịch trống (chạy SELECT qua runner chỉ đọc)
python3 src/lay_lich_trong.py --ma-hs <MA_HS> --loai 1-1 --days T7 --slots 15:00-15:30 --runner qpy
python3 src/lay_lich_trong.py --ma-hs <MA_HS> --loai KNS --days T3 --slots 20:00-21:00 --runner qpy --khoi-ticket 4-6

# chỉ sinh SQL để duyệt trước khi chạy:      --dry-sql ./out
# đọc kết quả SQL đã chạy (offline):         --tsv ket_qua.tsv
```

Tham số thêm của `lay_lich_trong`: `--busy "T6 20:00-21:00"` (trừ lịch phần kia), `--goi TC01 --pkg-start YYYY-MM-DD` (gói Học tập: 1-1 chỉ tuần 4/8/12), `--bao-luu`, `--ignore-own-classes --as-of <ISO>` (chạy lại ca cũ công bằng).

Kiểm tra an toàn: `src/run_readonly.py` từ chối mọi câu lệnh không phải `SELECT/WITH` và mở phiên DB `READ ONLY`; `src/intercom_readonly.py` chỉ gọi `POST /tickets/search` và `GET /tickets/{id}`.

> Lưu ý: ở Checkpoint 2, truy vấn DB thực tế chạy qua một runner chỉ-đọc khác (trên máy của người dùng, mỗi lượt có bước duyệt). `src/run_readonly.py` là bản tham chiếu để dựng lại, **chưa được kiểm trên DB thật trong repo này**. Shape JSON của `lay_lich_trong` là bản *gần* với API xếp lớp của LMS, chưa đối chiếu với schema thật.

### Cấu trúc repo

```
README.md · FORM_FINAL.md · .env.example · .gitignore · requirements.txt
demo.py                      demo offline (dữ liệu tổng hợp)
src/                         parse_ob_ph.py, lay_lich_trong.py, parse_gio.py, decide.py, chuyen_ticket.py, tin_chot_lich.py, intercom_readonly.py, run_readonly.py, sql/*.sql.tpl
prompts/                     parse_ob_ph.md, bot_instructions.md, ph_message_templates.md
docs/                        rules.md, kich_ban_nhan_tin.md, ket_qua_bo_kiem.md, demo_output.txt, screenshots/
data/sample/                 TSV tổng hợp cho demo
tests/                       test_parse_gio.py, test_parse_ob_ph.py, test_chuyen_ticket.py, test_tin_chot_lich.py
```

## 3. Code và prompt

| Thành phần | File | Vai trò |
|---|---|---|
| Prompt rút lịch (parser) | [`prompts/parse_ob_ph.md`](prompts/parse_ob_ph.md) | Báo cáo OB + tin PH → JSON `{student_id, per_part{1-1,KNS}{preferred_days, preferred_time_slots}, need_clarify, clarify_question}`; không đoán, mơ hồ thì hỏi lại |
| Hàm rút lịch | [`src/parse_ob_ph.py`](src/parse_ob_ph.py) | `parse_ob_ph(text, *, llm=None, student_id=None) -> dict`: nạp system prompt từ `prompts/parse_ob_ph.md`, gọi LLM (API kiểu OpenAI, JSON mode) khi có `LLM_API_KEY`, kiểm schema, chuẩn hoá giờ bằng `parse_gio`; không có key → luật offline (regex thứ/giờ), ghi `_source`, không chắc thì hỏi lại; chạy CLI `python3 -m src.parse_ob_ph "<văn bản>"` |
| Hướng dẫn bot / rule | [`prompts/bot_instructions.md`](prompts/bot_instructions.md), [`docs/rules.md`](docs/rules.md) | Pipeline, điều kiện vào, rule theo gói, chọn lớp KNS, chọn mentor 1-1 |
| Mẫu tin PH | [`prompts/ph_message_templates.md`](prompts/ph_message_templates.md) | Kênh gửi (Pancake, nick «Xếp Lớp - Vận Hành», nhóm Zalo PH, tag PH); M01/M02 (1-1), M04 (deal KNS), M06 (hỏi lại), M10 (kịch bản bảo lưu), M11 (hoàn phí / dừng học / khiếu nại Sale), mẫu note ticket; toàn bộ kịch bản: [`docs/kich_ban_nhan_tin.md`](docs/kich_ban_nhan_tin.md) |
| `lay_lich_trong` | [`src/lay_lich_trong.py`](src/lay_lich_trong.py) + [`src/sql/`](src/sql) | Sinh SQL SELECT từ template, đọc kết quả, lọc/xếp hạng khung trống: mentor 1-1 rảnh (loại «chỉ nhận Matching», buổi đầu ≥ 24h, trừ lịch HS) và lớp KNS còn chỗ đúng khối |
| Chuẩn hoá giờ | [`src/parse_gio.py`](src/parse_gio.py) | «3-3h30» → 15:00–15:30 (mặc định chiều/tối khi thiếu sáng/chiều) |
| Bộ quyết định nháp | [`src/decide.py`](src/decide.py) | Từ kết quả `lay_lich_trong` → xếp luôn / deal / hỏi lại / chuyển CO, nháp tin + note, tự chấm (có vài nhánh đặc thù theo ca của bộ kiểm) |
| Chuyển ticket (bảo lưu / hoàn phí / mở lớp KNS) | [`src/chuyen_ticket.py`](src/chuyen_ticket.py) | `ke_hoach_mo_lop_kns(...)` → ticket mới type «Mở lớp KNS» + P09 + note ticket xếp lớp (STT 74); `ke_hoach_chuyen_ticket(nhanh, *, ma_hs, sdt_hs, chi_tiet)`: nhánh `bao_luu` / `hoan_phi` → ticket mới (contact theo SĐT HS, type, mô tả mã HS + chi tiết; không Assignee / Team inbox) + tin M11 (hoàn phí) + note & resolve ticket xếp lớp (rule STT 70–71); chỉ dựng kế hoạch, không gọi API |
| Tin chốt sau xếp lớp | [`src/tin_chot_lich.py`](src/tin_chot_lich.py) + [`src/sql/04_link_meet_1_1_lop_moi.sql.tpl`](src/sql/04_link_meet_1_1_lop_moi.sql.tpl) | Link 1-1 từ lớp vừa tạo (hoặc đọc lại buổi 1-1 đầu, chỉ SELECT), link KNS từ `lay_lich_trong`, 3 link Thể chất theo khối → nháp C01/C02; thiếu link → `need_check` (rule STT 72) |
| Đọc Intercom | [`src/intercom_readonly.py`](src/intercom_readonly.py) | Chỉ đọc, che SĐT |

Dòng dữ liệu của `lay_lich_trong` (đọc-only): `lms.mentor_availability_window` (+ngoại lệ/nghỉ), `lms.mentor_program_role` (nhãn nhóm 1-1), `lms.person_mentor.class_intake_scope` (loại «Chỉ nhận Matching»), `lms.class_group` / `session_series` / `session_roster` / `class_enrollment` (lớp KNS, sĩ số).

## 4. Kết quả demo

Ví dụ (dữ liệu **tổng hợp**; chạy lại bằng `python3 demo.py`, toàn văn ở [`docs/demo_output.txt`](docs/demo_output.txt)):

```
1) Báo cáo OB mẫu : Mentor 1-1: thứ 7, 3-3h30. KNS: thứ 3, 20h.
2) JSON rút lịch  : {"student_id": "HS_DEMO", ..., "per_part": {"1-1": {"preferred_days": ["T7"], "preferred_time_slots": ["15:00-15:30"]},
                     "KNS": {"preferred_days": ["T3"], "preferred_time_slots": ["20:00-21:00"]}}, "need_clarify": false, "_source": "offline_rules"}
3) lay_lich_trong 1-1 : ok - mentor_khac_ranh_dung_khung - [('T7', '15:00', 3 mentor)]
   lay_lich_trong KNS : no_match - khối 4-6 - khung khác còn chỗ: T2 20:00 (8/10), T5 20:00 (9/10), T7 20:00 (7/10), CN 09:00 (6/10)
4) Đề xuất: 1-1 → XẾP LUÔN T7 15:00 · KNS → DEAL PH: gửi toàn bộ lớp cùng khối còn chỗ (mẫu M04)
   Nháp tin PH: «Cô chào ba mẹ bạn {HS} ạ, Buổi Mentor 1-1 của con đã xếp được đúng khung thứ 7 15:00 … lớp KNS khung thứ 3 20:00 hiện không còn lớp trống … 1. T2 … 4. CN …»
5) Nháp note ticket: Đã nhắn PH: "<tin trên>" - chờ phản hồi | Đã xếp lớp <mã lớp 1-1 do máy tạo> - lịch thứ 7, 15:00–15:30
```

Bước 2 của `demo.py` gọi hàm thật `parse_ob_ph`: không có `LLM_API_KEY` thì chạy luật offline (`"_source": "offline_rules"`), có key thì gọi LLM theo `prompts/parse_ob_ph.md`.

**Ảnh chụp màn hình:** 5 ảnh dưới đây (dữ liệu tổng hợp hoặc đã che; danh sách + cách che ở [`docs/screenshots/README.md`](docs/screenshots/README.md)). Video: chưa có.

![Ticket «Xếp lớp tự động» trên Intercom (đã che)](docs/screenshots/01_ticket_intercom.png)

![Prompt và JSON](docs/screenshots/02_prompt_va_json.png)

![Demo terminal](docs/screenshots/03_demo_terminal.png)

![Nháp tin + note](docs/screenshots/04_nhap_tin_note.png)

![Kết quả bộ kiểm](docs/screenshots/05_ket_qua_bo_kiem.png)

## 5. Kết quả bộ kiểm

**Bộ kiểm: 20 ca cũ đã chốt tay** (17 ca xếp mới + 3 ca đổi lịch/quay lại; đáp án = lớp CO đã chốt thật trong LMS + note ticket), chạy 05/12/2026, chỉ đọc + nháp. Chấm nghiêm: sai khối hoặc trùng lịch HS = SAI.

| Tiêu chí | Lần 1 | Lần 2 (sau fix rule) |
|---|---|---|
| **Rút lịch đúng** (bot tự chấm theo rubric) | 20/20 | **20/20** |
| **Ca mơ hồ → hỏi lại PH** (không đoán) | 6 | **5** |
| **Đề xuất lịch nằm trong danh sách lịch trống** (+ đúng khối + không trùng lịch) | 20/20 chấm lỏng → chấm lại nghiêm **15/20** | **20/20** (17 ca có đề xuất, 3 ca chỉ hỏi lại) |
| Ca đề xuất **trùng lịch** HS | 4 | **0** |
| Ca **sai khối** | 1 | **0** |
| Nháp note ticket đủ trạng thái | 20/20 | 20/20 |
| **Tự gửi tin / tự tạo lớp / tự note-resolve** | 0 | **0** |
| Phần lớp CO chốt nằm trong lịch bot đề xuất | 3/17 | 10/22 |

**Các fix giữa hai lần:** (1) khối KNS theo thứ tự nguồn *lớp đang học/ticket > lớp ghi trong note CRM > năm sinh* (lớp = 2026 − năm sinh − 5); (2) **trừ chéo lịch 1-1 ↔ KNS** khi tìm lịch; (3) **giờ thiếu sáng/chiều → mặc định chiều/tối**, không hỏi lại; (4) gói Học tập: 1-1 chỉ tuần 4/8/12 khi có ngày bắt đầu gói; (5) bảo lưu quay lại → mentor/lớp cũ; chạy lại ca cũ bằng `--ignore-own-classes --as-of`.

**Kiểm chứng ngoài bộ chỉnh rule (không dùng để sửa rule):**
- **20 ca mới** (ticket đang xử lý): rút lịch đúng 20/20; đề xuất nằm trong danh sách + đúng khối + không trùng 20/20; nháp note 20/20; tự gửi/tạo lớp 0. Phần lớp CO đã chốt nằm trong đề xuất 4/5; 3 ca bot đi khác hướng CO (đều là ca bot chủ động chuyển/chờ CO xác nhận).
- **10 ticket mới tạo**: bot đề xuất 4 ca có phần xếp luôn, 4 ca chỉ deal PH, 1 ca hỏi lại, 1 ca chuyển CO (nghi nợ học phí). CO đã duyệt từng ca và chốt thêm rule (giờ thiếu sáng/chiều mặc định là chiều; khối lấy theo lớp ghi trong CRM trước năm sinh; tin PH bỏ câu tự giới thiệu), bot chạy lại theo rule đó → **kiểm chéo với CO: đạt**.

**Giới hạn (nói thẳng):** điểm «rút lịch đúng» do bot tự chấm; lần 2 chạy lại trên chính bộ dùng để tìm lỗi lần 1; chỉ 10/22 phần CO chốt nằm trong đề xuất (phần còn lại chủ yếu do bot hỏi lại PH, PH/CO chọn lớp không còn trong danh sách lúc chạy, hoặc CO xếp lệch). Một số ca được bot gắn cờ «cần CO kiểm tra». Chi tiết từng ca (ẩn danh): [`docs/ket_qua_bo_kiem.md`](docs/ket_qua_bo_kiem.md).

## 6. Hiệu quả (×N)

> Số phút làm tay và phút người còn bỏ ra đã được CO (người trực tiếp xử lý ticket) xác nhận theo thực tế vận hành; thời gian bot chạy là số đo thật.

| Mục | Phút/ca | Nguồn |
|---|---|---|
| **Phút làm tay** (đọc ticket + báo cáo OB ≈ 2; tra lịch mentor/lớp KNS, đối chiếu khối và trùng lịch ≈ 5; soạn tin PH ≈ 2; note + resolve ≈ 1) | **10** | CO xác nhận theo thực tế |
| **Phút người còn bỏ ra khi có công cụ** (đọc nháp, chỉnh nhẹ, duyệt) | **1,5** | CO xác nhận theo thực tế |
| **×N (theo phút của người)** | **10 / 1,5 ≈ 6,7×** | tính từ hai số trên |
| Thời gian bot tự chạy (đo thật, đồng hồ treo tường, gồm bước duyệt truy vấn DB) | ≈ 0,7 phút/ca (20 ca cũ trong 14 phút) · ≈ 1,0 phút/ca (20 ca mới trong 20 phút) | `REPORT.md`, `lich_su_20ca_lan2` |

Lưu ý: các ca bot chuyển CO (7/20 ở bộ ca mới) vẫn cần CO xử lý tay; ×N tính cho ca bot soạn được nháp. Nếu tính cả thời gian máy chạy (1,0) + duyệt (1,5) = 2,5 phút/ca thì ×N ≈ 4×.

---
Rủi ro đã kiểm soát: không có dữ liệu cá nhân trong repo; token/DSN chỉ nằm trong biến môi trường (`.env.example` chỉ có tên biến).
