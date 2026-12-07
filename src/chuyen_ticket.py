"""Kế hoạch xử lý ticket cho 2 nhánh ngoài deal lịch (rule STT 70–71, CO chốt 07/12/2026 16:06).

Hàm chỉ DỰNG KẾ HOẠCH (dict) – không gọi Intercom, không tạo ticket, không gửi tin.
Người/bot vận hành làm theo kế hoạch, rồi điền id/link ticket mới vào note ticket «Xếp lớp tự động».

Các nhánh:
- "bao_luu"   : PH vẫn nhất quyết bảo lưu sau kịch bản M10 (STT 70) – 1 rule chung cho cả trước và trong deal lịch
                (tin M10 đã xác nhận với PH; CO chốt 07/12 16:39).
- "hoan_phi"  : trong lúc deal lịch, PH muốn hoàn học phí / dừng học (gửi M11 trước, STT 71).
- "khieu_nai" : PH khiếu nại (Sale, mentor, dịch vụ) – xử lý như hoan_phi (gửi M11 trước, STT 71; CO chốt 07/12 16:31).

Khiếu nại / hoàn phí / dừng học phát sinh TRƯỚC giai đoạn nhắn deal lịch (vd thông tin từ báo cáo OB / ticket, chưa nhắn PH)
– giai_doan="truoc_deal" (STT 73, chỉ cho "hoan_phi" / "khieu_nai"; "bao_luu" không có nhánh này):
KHÔNG nhắn gì cho PH, KHÔNG lên ticket mới, chỉ note vào ticket «Xếp lớp tự động», hẹn 24h sau check lại (không resolve).

Cả hai: (1) lên ticket Intercom MỚI, contact tìm/gắn bằng SĐT HS, mô tả = mã HS + chi tiết vấn đề,
type «Bảo lưu» / «Hoàn phí trong giai đoạn chưa xếp lớp». KHÔNG chọn Assignee / Team inbox: Intercom tự chuyển
theo ticket type (CO chốt 07/12 16:07); (2) ticket «Xếp lớp tự động» hiện tại:
note lại (gồm việc đã lên ticket mới + id/link) rồi RESOLVE, KHÔNG đổi type ticket xếp lớp.
"""
import re

LINK_DIEU_KHOAN = 'https://www.teencare.vn/dieukhoan'
M11 = ('Dạ em xin phép ghi nhận thông tin từ phía gia đình và báo lại nhà trường để, sau đó sẽ phản hồi lại gia đình '
       'trong thời gian sớm nhất. Em xin phép gửi gia đình mình file điều khoản dịch vụ, để cập nhật thông tin quyền lợi trước ạ\n'
       + LINK_DIEU_KHOAN)

NHANH = {
    'bao_luu': {'ticket_type': 'Bảo lưu', 'rule': 'STT 70'},
    'hoan_phi': {'ticket_type': 'Hoàn phí trong giai đoạn chưa xếp lớp', 'rule': 'STT 71'},
    'khieu_nai': {'ticket_type': 'Hoàn phí trong giai đoạn chưa xếp lớp', 'rule': 'STT 71'},
}
GIAI_DOAN = ('deal', 'truoc_deal')
RECHECK_GIO = 24   # STT 73: trước giai đoạn deal → 24h sau check lại


def _chuan_sdt(sdt):
    s = re.sub(r'[\s.\-]', '', str(sdt or ''))
    if s.startswith('+84'):
        s = '0' + s[3:]
    if not re.fullmatch(r'0\d{9}', s):
        raise ValueError('SĐT HS không hợp lệ (cần 10 số, bắt đầu bằng 0 hoặc +84)')
    return s


def ke_hoach_chuyen_ticket(nhanh, *, ma_hs, chi_tiet, sdt_hs=None, giai_doan='deal'):
    """Trả về kế hoạch: tin gửi PH (nếu có), ticket mới cần lên, việc làm với ticket xếp lớp hiện tại."""
    if nhanh not in NHANH:
        raise ValueError(f'nhánh không hợp lệ: {nhanh!r} (chỉ "bao_luu", "hoan_phi" hoặc "khieu_nai")')
    if giai_doan not in GIAI_DOAN:
        raise ValueError(f'giai_doan không hợp lệ: {giai_doan!r} (chỉ "deal" hoặc "truoc_deal")')
    if giai_doan == 'truoc_deal' and nhanh == 'bao_luu':
        raise ValueError('bảo lưu dùng 1 rule chung STT 70 (thuyết phục M10 → vẫn nhất quyết → ticket mới «Bảo lưu»), '
                         'không có nhánh trước deal (STT 73 chỉ cho khiếu nại / hoàn phí / dừng học)')
    if not str(ma_hs or '').strip() or not str(chi_tiet or '').strip():
        raise ValueError('cần mã HS và chi tiết vấn đề cho phần mô tả ticket mới')
    cfg = NHANH[nhanh]
    if giai_doan == 'truoc_deal':
        return {
            'nhanh': nhanh, 'giai_doan': giai_doan, 'rule': 'STT 73',
            'tin_gui_ph': None,            # không nhắn gì cho PH
            'ticket_moi': None,            # không lên ticket mới
            'ticket_xep_lop': {'doi_type': False, 'resolve': False,
                               'note_mau': note_truoc_deal(nhanh, chi_tiet=chi_tiet)},
            'recheck_sau_gio': RECHECK_GIO,
        }
    return {
        'nhanh': nhanh,
        'giai_doan': giai_doan,
        'rule': cfg['rule'],
        'tin_gui_ph': None if nhanh == 'bao_luu' else M11,  # hoàn phí / khiếu nại: gửi M11 TRƯỚC khi lên ticket
        'ticket_moi': {
            'contact_sdt': _chuan_sdt(sdt_hs),           # tìm/gắn contact bằng SĐT HS
            'ticket_type': cfg['ticket_type'],
            'mo_ta': f'Mã HS: {ma_hs.strip()}\nChi tiết: {chi_tiet.strip()}',
            # không có assignee / team_inbox: Intercom tự chuyển theo ticket type
        },
        'ticket_xep_lop': {
            'doi_type': False,                            # KHÔNG đổi type ticket «Xếp lớp tự động»
            'resolve': True,
            'note_mau': note_ticket_xep_lop(nhanh, chi_tiet=chi_tiet, ticket_moi='{id/link ticket mới}'),
        },
        'recheck_sau_gio': None,
    }


def note_ticket_xep_lop(nhanh, *, chi_tiet, ticket_moi):
    """Note cho ticket «Xếp lớp tự động» sau khi đã lên ticket mới (ticket_moi = id hoặc link ticket mới)."""
    if not str(ticket_moi or '').strip():
        raise ValueError('cần id/link ticket mới trước khi note + resolve ticket xếp lớp')
    cfg = NHANH[nhanh]
    dau = {'bao_luu': 'PH nhất quyết bảo lưu',
           'hoan_phi': 'Đã nhắn PH mẫu M11 (kèm link điều khoản) - PH muốn hoàn phí / dừng học',
           'khieu_nai': 'Đã nhắn PH mẫu M11 (kèm link điều khoản) - PH khiếu nại'}[nhanh]
    return (f'{dau} - chi tiết: {chi_tiet.strip()} - đã lên ticket mới type «{cfg["ticket_type"]}»: {ticket_moi} '
            f'- không xếp lớp - resolve ticket này (rule {cfg["rule"]})')


def note_truoc_deal(nhanh, *, chi_tiet):
    """Note ticket «Xếp lớp tự động» khi khiếu nại / hoàn phí / dừng học phát sinh TRƯỚC giai đoạn nhắn deal lịch (STT 73)."""
    if nhanh == 'bao_luu':
        raise ValueError('bảo lưu không dùng note trước deal (rule chung STT 70)')
    loai = {'hoan_phi': 'hoàn phí / dừng học', 'khieu_nai': 'khiếu nại'}[nhanh]
    return (f'Trước giai đoạn deal lịch - thông tin {loai}: {chi_tiet.strip()} - chưa nhắn PH, chưa lên ticket mới '
            f'- hẹn {RECHECK_GIO}h sau check lại (rule STT 73)')
