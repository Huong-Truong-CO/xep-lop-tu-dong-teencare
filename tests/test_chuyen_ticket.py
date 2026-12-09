"""Test kế hoạch chuyển ticket nhánh bảo lưu / hoàn phí / mở lớp KNS (src/chuyen_ticket.py) – dữ liệu giả, không gọi mạng."""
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


# --- Nhánh «Mở lớp KNS» (STT 74, CO chốt 09/12) ---
LOP_FULL = [{'ma_lop': 'KNS_DEMO_T3_20', 'si_so': 10, 'suc_chua': 10}]   # 10/10 gồm bảo lưu – dữ liệu giả
DE_XUAT = ['T7 20:00–21:00', 'CN 09:00–10:00']


def _mo_lop(**kw):
    a = dict(ma_hs='HS_DEMO', sdt_hs=SDT, khoi='4-6', lich_ph_muon='thứ 3 20:00', lop_full=LOP_FULL,
             khung_da_de_xuat=DE_XUAT, ph_tu_choi_dut_khoat=True)
    a.update(kw)
    return C.ke_hoach_mo_lop_kns(**a)


def test_mo_lop_kns_ticket_moi_type_mo_lop_kns_khong_assignee():
    k = _mo_lop()
    t = k['ticket_moi']
    assert k['rule'] == 'STT 74' and set(t) == {'contact_sdt', 'ticket_type', 'mo_ta'}   # không assignee / team inbox
    assert t['contact_sdt'] == '0900000000' and t['ticket_type'] == 'Mở lớp KNS'
    for x in ('Mã HS: HS_DEMO', 'khối 4-6', 'thứ 3 20:00', 'KNS_DEMO_T3_20 (10/10', 'T7 20:00–21:00, CN 09:00–10:00'):
        assert x in t['mo_ta'], x
    # tin PH giữ nguyên P09 (ghi nhận, báo lại), không hứa mở lớp
    assert 'thứ 3 20:00' in k['tin_gui_ph'] and 'báo lại ba mẹ' in k['tin_gui_ph'] and 'mở lớp' not in k['tin_gui_ph'].lower()


def test_mo_lop_kns_ticket_xep_lop_theo_phan_1_1():
    k = _mo_lop()                                     # không có 1-1 → note + resolve
    x = k['ticket_xep_lop']
    assert x['doi_type'] is False and x['resolve'] is True and k['tin_chot'] is None
    assert '«Mở lớp KNS»: {id/link ticket mới}' in x['note_mau'] and 'resolve' in x['note_mau']
    k = _mo_lop(phan_1_1='da_xep', ma_lop_1_1='1-1_DEMO')   # 1-1 đã xếp → vẫn resolve, tin chốt need_check (STT 72)
    assert k['ticket_xep_lop']['resolve'] is True and k['tin_chot'] == 'need_check'
    assert '1-1_DEMO' in k['ticket_xep_lop']['note_mau']
    k = _mo_lop(phan_1_1='dang_deal')                 # 1-1 còn deal → chưa resolve
    assert k['ticket_xep_lop']['resolve'] is False and 'chưa resolve' in k['ticket_xep_lop']['note_mau']
    n = C.note_mo_lop_kns(khoi='4-6', lich_ph_muon='thứ 3 20:00', ticket_moi='https://example.invalid/ticket/1')
    assert 'https://example.invalid/ticket/1' in n


def test_mo_lop_kns_chan_ca_chua_du_dieu_kien():
    cases = [dict(ph_tu_choi_dut_khoat=False),                                   # chưa từ chối dứt khoát → P14
             dict(lop_full=[{'ma_lop': 'KNS_DEMO', 'si_so': 9, 'suc_chua': 10}]),  # lớp còn chỗ → xếp luôn
             dict(phan_1_1='da_xep'),                                             # thiếu mã lớp 1-1
             dict(phan_1_1='xyz'), dict(khoi=''), dict(sdt_hs='123')]
    for kw in cases:
        try:
            _mo_lop(**kw)
        except ValueError:
            pass
        else:
            raise AssertionError(f'phải chặn: {kw}')
    try:
        C.note_mo_lop_kns(khoi='4-6', lich_ph_muon='thứ 3 20:00', ticket_moi='')
    except ValueError:
        pass
    else:
        raise AssertionError('phải có id/link ticket mới')


if __name__ == '__main__':
    for name, fn in list(globals().items()):
        if name.startswith('test_'):
            fn(); print('OK', name)
