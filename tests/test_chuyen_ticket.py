"""Test kế hoạch chuyển ticket 2 nhánh bảo lưu / hoàn phí (src/chuyen_ticket.py) – dữ liệu giả, không gọi mạng."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
import chuyen_ticket as C

SDT = '+84 900 000 000'  # số giả


def test_bao_luu_len_ticket_moi_va_resolve_ticket_xep_lop():
    k = C.ke_hoach_chuyen_ticket('bao_luu', ma_hs='HS_DEMO', sdt_hs=SDT, chi_tiet='con ôn thi, muốn bảo lưu 1 tháng')
    t = k['ticket_moi']
    assert k['tin_gui_ph'] is None
    assert t == {'contact_sdt': '0900000000', 'ticket_type': 'Bảo lưu',
                 'mo_ta': 'Mã HS: HS_DEMO\nChi tiết: con ôn thi, muốn bảo lưu 1 tháng'}  # không assignee / team inbox
    assert k['ticket_xep_lop']['doi_type'] is False and k['ticket_xep_lop']['resolve'] is True
    assert 'đã lên ticket mới type «Bảo lưu»' in k['ticket_xep_lop']['note_mau']


def test_hoan_phi_gui_m11_truoc_roi_len_ticket_moi():
    k = C.ke_hoach_chuyen_ticket('hoan_phi', ma_hs='HS_DEMO', sdt_hs='0900000000', chi_tiet='PH muốn hoàn học phí')
    assert k['tin_gui_ph'].endswith('https://www.teencare.vn/dieukhoan')
    assert k['tin_gui_ph'].startswith('Dạ em xin phép ghi nhận thông tin từ phía gia đình')
    t = k['ticket_moi']
    assert t['ticket_type'] == 'Hoàn phí trong giai đoạn chưa xếp lớp'
    assert 'assignee' not in t and 'team_inbox' not in t  # Intercom tự chuyển theo ticket type
    assert k['ticket_xep_lop']['resolve'] is True and k['ticket_xep_lop']['doi_type'] is False


def test_note_ticket_xep_lop_can_id_ticket_moi():
    n = C.note_ticket_xep_lop('hoan_phi', chi_tiet='khiếu nại Sale', ticket_moi='TICKET_MOI_DEMO')
    assert 'TICKET_MOI_DEMO' in n and 'resolve' in n and 'Hoàn phí trong giai đoạn chưa xếp lớp' in n
    try:
        C.note_ticket_xep_lop('bao_luu', chi_tiet='x', ticket_moi='')
    except ValueError:
        pass
    else:
        raise AssertionError('phải báo lỗi khi chưa có id/link ticket mới')


def test_dau_vao_sai():
    bad = [dict(nhanh='doi_lich', ma_hs='HS_DEMO', sdt_hs=SDT, chi_tiet='x'),
           dict(nhanh='hoan_phi', ma_hs='HS_DEMO', sdt_hs='12345', chi_tiet='x'),
           dict(nhanh='hoan_phi', ma_hs='', sdt_hs=SDT, chi_tiet='x')]
    for kw in bad:
        n = kw.pop('nhanh')
        try:
            C.ke_hoach_chuyen_ticket(n, **kw)
        except ValueError:
            continue
        raise AssertionError(f'phải báo lỗi: {n} {kw}')


def test_khieu_nai_trong_deal_xu_ly_nhu_hoan_phi():
    k = C.ke_hoach_chuyen_ticket('khieu_nai', ma_hs='HS_DEMO', sdt_hs=SDT, chi_tiet='PH khiếu nại mentor vào trễ')
    assert k['giai_doan'] == 'deal' and k['rule'] == 'STT 71'
    assert k['tin_gui_ph'] == C.M11
    assert k['ticket_moi']['ticket_type'] == 'Hoàn phí trong giai đoạn chưa xếp lớp'
    assert k['ticket_xep_lop']['resolve'] is True and k['recheck_sau_gio'] is None
    assert 'PH khiếu nại' in k['ticket_xep_lop']['note_mau']


def test_truoc_deal_khong_nhan_chi_note_va_hen_24h():
    for nhanh in ('hoan_phi', 'khieu_nai'):
        k = C.ke_hoach_chuyen_ticket(nhanh, ma_hs='HS_DEMO', chi_tiet='báo cáo OB ghi PH muốn hoãn', giai_doan='truoc_deal')
        assert k['tin_gui_ph'] is None and k['ticket_moi'] is None
        assert k['ticket_xep_lop'] == {'doi_type': False, 'resolve': False, 'note_mau': k['ticket_xep_lop']['note_mau']}
        assert k['recheck_sau_gio'] == 24 and k['rule'] == 'STT 73'
        assert 'chưa nhắn PH' in k['ticket_xep_lop']['note_mau'] and '24h' in k['ticket_xep_lop']['note_mau']
    try:
        C.ke_hoach_chuyen_ticket('hoan_phi', ma_hs='HS_DEMO', chi_tiet='x', giai_doan='sau_xep')
    except ValueError:
        pass
    else:
        raise AssertionError('phải chặn giai_doan sai')


def test_bao_luu_mot_rule_chung_khong_co_nhanh_truoc_deal():
    try:
        C.ke_hoach_chuyen_ticket('bao_luu', ma_hs='HS_DEMO', chi_tiet='báo cáo OB ghi PH muốn bảo lưu', giai_doan='truoc_deal')
    except ValueError as e:
        assert 'STT 70' in str(e)
    else:
        raise AssertionError('bảo lưu không có nhánh trước deal')
    k = C.ke_hoach_chuyen_ticket('bao_luu', ma_hs='HS_DEMO', sdt_hs=SDT, chi_tiet='PH xác nhận bảo lưu sau M10')
    assert k['rule'] == 'STT 70' and k['ticket_moi']['ticket_type'] == 'Bảo lưu' and k['ticket_xep_lop']['resolve'] is True


if __name__ == '__main__':
    for name, fn in list(globals().items()):
        if name.startswith('test_'):
            fn(); print('OK', name)
