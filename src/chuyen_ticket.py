"""Kế hoạch xử lý ticket cho các nhánh ngoài deal lịch (rule STT 70–71, CO chốt 07/12/2026 16:06)
và nhánh «Mở lớp KNS» (rule STT 74, CO chốt 09/12/2026 – `ke_hoach_mo_lop_kns`, cuối file).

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


# ---------------------------------------------------------------------------
# Nhánh «Mở lớp KNS» (rule STT 74, CO chốt 09/12/2026)
# ---------------------------------------------------------------------------
# Lớp KNS đúng khối ở khung PH muốn đã FULL (sĩ số tính cả HS bảo lưu, 10/10), khung đó không còn lớp cùng khối nào
# còn chỗ, và PH đã từ chối DỨT KHOÁT toàn bộ lớp cùng khối còn chỗ (đã gửi danh sách + thuyết phục P14 – STT 27, 63)
# → (1) vẫn gửi PH tin P09 như hiện tại (cô ghi nhận, kiểm tra lịch rồi báo lại; KHÔNG hứa mở lớp, không hứa ngày);
#   (2) lên ticket Intercom MỚI: contact tìm/gắn bằng SĐT HS, type «Mở lớp KNS», mô tả = mã HS + chi tiết (khối,
#       thứ + giờ PH muốn, lớp đã full, các khung đã đề xuất PH từ chối); KHÔNG chọn Assignee / Team inbox;
#   (3) ticket «Xếp lớp tự động» hiện tại: note (gồm id/link ticket «Mở lớp KNS») – phần Mentor 1-1 vẫn xếp bình thường
#       nếu đã chốt; resolve khi phần 1-1 đã xong (hoặc không có 1-1); 1-1 còn đang deal → chưa resolve.
#       Không đổi type ticket xếp lớp. Việc mở lớp / ghi danh KNS sau đó theo dõi ở ticket «Mở lớp KNS».

P09 = ('Dạ cô hiểu rồi ạ, cô cảm ơn ba mẹ đã chia sẻ rõ lịch của con. Cô rất xin lỗi vì hiện chưa có lớp Kỹ năng sống '
       'còn trống phù hợp với khung {gio_PH}, mong ba mẹ thông cảm giúp cô ạ.\n'
       'Cô đã ghi nhận mong muốn của ba mẹ và chuyển bộ phận phụ trách xem xét, có thông tin cô sẽ báo lại ba mẹ ngay. '
       'Trong thời gian này, nếu con sắp xếp được 1 trong các lớp còn trống cô gửi trước đó, ba mẹ cứ nhắn cô để con '
       'được vào học sớm nhé ạ.')
TICKET_TYPE_MO_LOP_KNS = 'Mở lớp KNS'
SUC_CHUA_KNS = 10
PHAN_1_1 = ('khong_co', 'da_xep', 'dang_deal')


def ke_hoach_mo_lop_kns(*, ma_hs, sdt_hs, khoi, lich_ph_muon, lop_full, khung_da_de_xuat,
                        ph_tu_choi_dut_khoat, phan_1_1='khong_co', ma_lop_1_1=None):
    """Kế hoạch nhánh «Mở lớp KNS» (STT 74). Chỉ DỰNG KẾ HOẠCH – không gọi Intercom, không gửi tin.

    lop_full: các lớp KNS cùng khối ở đúng khung PH muốn, mỗi lớp {'ma_lop', 'si_so', 'suc_chua'} (sĩ số gồm bảo lưu);
              rỗng = khung đó chưa có lớp nào của khối.
    khung_da_de_xuat: các khung (cùng khối, còn chỗ) đã gửi PH và PH từ chối, vd ['T7 20:00–21:00', 'CN 09:00–10:00'];
              rỗng chỉ khi khối không còn lớp nào còn chỗ.
    phan_1_1: 'khong_co' (gói không có 1-1 / đã xếp từ trước) | 'da_xep' (vừa tạo lớp 1-1, cần ma_lop_1_1) | 'dang_deal'.
    """
    if not ph_tu_choi_dut_khoat:
        raise ValueError('PH chưa từ chối dứt khoát các lớp còn chỗ → tiếp tục thuyết phục (P14, STT 63), chưa lên ticket')
    if not str(ma_hs or '').strip() or not str(khoi or '').strip() or not str(lich_ph_muon or '').strip():
        raise ValueError('cần mã HS, khối và thứ + giờ PH muốn cho mô tả ticket «Mở lớp KNS»')
    for lop in lop_full:
        suc_chua = lop.get('suc_chua') or SUC_CHUA_KNS
        if lop['si_so'] < suc_chua:
            raise ValueError(f'lớp {lop["ma_lop"]} còn chỗ ({lop["si_so"]}/{suc_chua}) → xếp vào lớp đó, không lên ticket')
    if phan_1_1 not in PHAN_1_1:
        raise ValueError(f'phan_1_1 không hợp lệ: {phan_1_1!r} (chỉ {", ".join(PHAN_1_1)})')
    if phan_1_1 == 'da_xep' and not str(ma_lop_1_1 or '').strip():
        raise ValueError('phần 1-1 đã xếp thì cần mã lớp 1-1 để note')

    full_txt = ('; '.join(f'{l["ma_lop"]} ({l["si_so"]}/{l.get("suc_chua") or SUC_CHUA_KNS}, gồm bảo lưu)' for l in lop_full)
                or 'khung này chưa có lớp nào của khối')
    de_xuat_txt = ', '.join(khung_da_de_xuat) or 'khối không còn lớp nào còn chỗ để đề xuất'
    mo_ta = (f'Mã HS: {ma_hs.strip()}\n'
             f'Chi tiết: PH cần mở lớp KNS khối {khoi.strip()} - lịch PH muốn: {lich_ph_muon.strip()}\n'
             f'Lớp đã full ở khung này: {full_txt}\n'
             f'Các khung đã đề xuất, PH từ chối: {de_xuat_txt}\n'
             f'Đã gửi PH tin P09 (ghi nhận, kiểm tra lịch rồi báo lại; không hứa mở lớp)')
    resolve = phan_1_1 != 'dang_deal'
    return {
        'nhanh': 'mo_lop_kns', 'rule': 'STT 74',
        'tin_gui_ph': P09.replace('{gio_PH}', lich_ph_muon.strip()),
        'ticket_moi': {
            'contact_sdt': _chuan_sdt(sdt_hs),
            'ticket_type': TICKET_TYPE_MO_LOP_KNS,
            'mo_ta': mo_ta,
            # không có assignee / team_inbox: Intercom tự chuyển theo ticket type
        },
        'ticket_xep_lop': {
            'doi_type': False,
            'resolve': resolve,
            'note_mau': note_mo_lop_kns(khoi=khoi, lich_ph_muon=lich_ph_muon, ticket_moi='{id/link ticket mới}',
                                        phan_1_1=phan_1_1, ma_lop_1_1=ma_lop_1_1),
        },
        # STT 72: tin chốt C01/C02 cần cả link 1-1 lẫn link KNS → chưa có lớp KNS thì không gửi, đánh need_check
        'tin_chot': 'need_check' if phan_1_1 == 'da_xep' else None,
        'recheck_sau_gio': None,
    }


def note_mo_lop_kns(*, khoi, lich_ph_muon, ticket_moi, phan_1_1='khong_co', ma_lop_1_1=None):
    """Note ticket «Xếp lớp tự động» sau khi đã lên ticket «Mở lớp KNS» (ticket_moi = id hoặc link)."""
    if not str(ticket_moi or '').strip():
        raise ValueError('cần id/link ticket «Mở lớp KNS» trước khi note ticket xếp lớp')
    dau = (f'KNS khối {str(khoi).strip()} - lịch PH muốn {str(lich_ph_muon).strip()}: lớp đã full, PH từ chối các lớp còn chỗ '
           f'- đã gửi PH P09 - đã lên ticket mới type «{TICKET_TYPE_MO_LOP_KNS}»: {ticket_moi}')
    if phan_1_1 == 'da_xep':
        return (f'{dau} - Đã xếp lớp Mentor 1-1 {str(ma_lop_1_1).strip()} - tin chốt C01/C02 chờ lớp KNS (need_check) '
                f'- KNS theo dõi ở ticket «{TICKET_TYPE_MO_LOP_KNS}» - resolve ticket này (rule STT 74)')
    if phan_1_1 == 'dang_deal':
        return f'{dau} - phần Mentor 1-1 đang deal, chưa resolve (rule STT 74)'
    return f'{dau} - KNS theo dõi ở ticket «{TICKET_TYPE_MO_LOP_KNS}» - resolve ticket này (rule STT 74)'
