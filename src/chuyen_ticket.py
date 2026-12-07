"""Kế hoạch xử lý ticket cho 2 nhánh ngoài deal lịch (rule STT 70–71, CO chốt 07/12/2026 16:06).

Hàm chỉ DỰNG KẾ HOẠCH (dict) – không gọi Intercom, không tạo ticket, không gửi tin.
Người/bot vận hành làm theo kế hoạch, rồi điền id/link ticket mới vào note ticket «Xếp lớp tự động».

Hai nhánh:
- "bao_luu"  : PH vẫn nhất quyết bảo lưu sau kịch bản M10.
- "hoan_phi" : đang deal lịch mà PH muốn hoàn học phí / dừng học / khiếu nại Sale (gửi M11 trước).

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
}


def _chuan_sdt(sdt):
    s = re.sub(r'[\s.\-]', '', str(sdt or ''))
    if s.startswith('+84'):
        s = '0' + s[3:]
    if not re.fullmatch(r'0\d{9}', s):
        raise ValueError('SĐT HS không hợp lệ (cần 10 số, bắt đầu bằng 0 hoặc +84)')
    return s


def ke_hoach_chuyen_ticket(nhanh, *, ma_hs, sdt_hs, chi_tiet):
    """Trả về kế hoạch: tin gửi PH (nếu có), ticket mới cần lên, việc làm với ticket xếp lớp hiện tại."""
    if nhanh not in NHANH:
        raise ValueError(f'nhánh không hợp lệ: {nhanh!r} (chỉ "bao_luu" hoặc "hoan_phi")')
    if not str(ma_hs or '').strip() or not str(chi_tiet or '').strip():
        raise ValueError('cần mã HS và chi tiết vấn đề cho phần mô tả ticket mới')
    cfg = NHANH[nhanh]
    return {
        'nhanh': nhanh,
        'rule': cfg['rule'],
        'tin_gui_ph': M11 if nhanh == 'hoan_phi' else None,  # hoàn phí: gửi M11 TRƯỚC khi lên ticket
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
    }


def note_ticket_xep_lop(nhanh, *, chi_tiet, ticket_moi):
    """Note cho ticket «Xếp lớp tự động» sau khi đã lên ticket mới (ticket_moi = id hoặc link ticket mới)."""
    if not str(ticket_moi or '').strip():
        raise ValueError('cần id/link ticket mới trước khi note + resolve ticket xếp lớp')
    cfg = NHANH[nhanh]
    dau = 'PH nhất quyết bảo lưu' if nhanh == 'bao_luu' else 'Đã nhắn PH mẫu M11 (kèm link điều khoản) - PH muốn hoàn phí / dừng học / khiếu nại Sale'
    return (f'{dau} - chi tiết: {chi_tiet.strip()} - đã lên ticket mới type «{cfg["ticket_type"]}»: {ticket_moi} '
            f'- không xếp lớp - resolve ticket này (rule {cfg["rule"]})')
