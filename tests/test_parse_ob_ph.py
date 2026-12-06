"""Test bước rút lịch (src/parse_ob_ph.py) – không gọi mạng: LLM được giả lập bằng hàm truyền vào."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
import parse_ob_ph as P

OB = 'Mentor 1-1: thứ 7, 3-3h30. KNS: thứ 3, 20h.'
TICKET_OB = 'Lịch PH ghi trong báo cáo OB: 1:1 Thứ 7 : 3-3h30\nKNS T4: 14h00-15h00\nGDTC : 6h00'


def test_mock_llm_dung_prompt_va_chuan_hoa_gio():
    seen = {}
    def fake_llm(system_prompt, user_text):
        seen['sys'], seen['user'] = system_prompt, user_text
        # LLM trả giờ chưa chuẩn hoá ("3-3h30", "20h") → hàm phải chuẩn hoá bằng parse_gio
        return json.dumps({'student_id': 'HS_DEMO', 'reason_for_reschedule': '',
                           'per_part': {'1-1': {'preferred_days': ['T7'], 'preferred_time_slots': ['3-3h30']},
                                        'KNS': {'preferred_days': ['T3'], 'preferred_time_slots': ['20h']}},
                           'need_clarify': False})
    out = P.parse_ob_ph(OB, llm=fake_llm, student_id='HS_DEMO')
    assert 'Bạn là bộ rút lịch rảnh' in seen['sys'] and OB in seen['user']
    assert out['_source'] == 'llm'
    assert out['per_part']['1-1'] == {'preferred_days': ['T7'], 'preferred_time_slots': ['15:00-15:30']}
    assert out['per_part']['KNS'] == {'preferred_days': ['T3'], 'preferred_time_slots': ['20:00-21:00']}
    assert out['need_clarify'] is False


def test_llm_tra_json_hong_hoac_sai_schema_thi_bao_loi():
    for bad in ['không phải json', '{"student_id": "HS_DEMO"}',
                '{"student_id":"x","per_part":{"1-1":{"preferred_days":["Thu7"],"preferred_time_slots":[]}},"need_clarify":false}',
                '{"student_id":"x","per_part":{"GDTC":{"preferred_days":[],"preferred_time_slots":[]}},"need_clarify":false}']:
        try:
            P.parse_ob_ph(OB, llm=lambda s, u, b=bad: b)
        except P.ParseError:
            continue
        raise AssertionError('phải báo lỗi: ' + bad)


def test_offline_mau_demo():
    os.environ.pop('LLM_API_KEY', None)
    out = P.parse_ob_ph(OB, student_id='HS_DEMO')
    assert out['_source'] == 'offline_rules'
    assert out['per_part']['1-1'] == {'preferred_days': ['T7'], 'preferred_time_slots': ['15:00-15:30']}
    assert out['per_part']['KNS'] == {'preferred_days': ['T3'], 'preferred_time_slots': ['20:00-21:00']}
    assert out['need_clarify'] is False


def test_offline_dinh_dang_ticket():
    os.environ.pop('LLM_API_KEY', None)
    out = P.parse_ob_ph(TICKET_OB)
    assert out['per_part']['1-1']['preferred_time_slots'] == ['15:00-15:30']   # «1:1 Thứ 7 : 3-3h30» → T7 15:00-15:30
    assert out['per_part']['1-1']['preferred_days'] == ['T7']
    assert out['per_part']['KNS'] == {'preferred_days': ['T4'], 'preferred_time_slots': ['14:00-15:00']}
    assert 'GDTC' not in out['per_part']


def test_offline_khong_chac_thi_hoi_lai_khong_doan():
    os.environ.pop('LLM_API_KEY', None)
    for text in ['Chưa trao đổi lịch rảnh với học sinh.', '1-1: thứ 5', 'Con chỉ có giờ bận: T2, T4 19h']:
        out = P.parse_ob_ph(text)
        assert out['need_clarify'] is True and out.get('clarify_question'), text


if __name__ == '__main__':
    n = 0
    for name, fn in list(globals().items()):
        if name.startswith('test_'):
            fn(); n += 1
    print('OK', n, 'test')
