import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from parse_gio import parse_khung

CASES = [('T7 3-3h30', ('15:00', '15:30')), ('8h', ('08:00', None)), ('7h30-9h30', ('07:30', '09:30')),
         ('19h30 tối CN', ('19:30', None)), ('6h sáng', ('06:00', None)), ('8h tối', ('20:00', None)),
         ('T5 2h-3h', ('14:00', '15:00')), ('10h30 sáng', ('10:30', None)), ('16h', ('16:00', None)),
         ('20-21h', ('20:00', '21:00')), ('11h-12h', ('11:00', '12:00'))]

def test_parse_khung():
    for text, exp in CASES:
        assert parse_khung(text) == exp, (text, parse_khung(text), exp)

if __name__ == '__main__':
    test_parse_khung(); print('OK', len(CASES), 'ca')
