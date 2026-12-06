"""parse_gio.py – chuẩn hoá giờ PH/OB ghi tắt về "HH:MM-HH:MM" (bước parse JSON preferred_time_slots).
Rule do CO chốt 05/12 22:50 (sheet STT 67): giờ KHÔNG kèm sáng/chiều → mặc định chiều/tối, KHÔNG hỏi lại PH (need_clarify=False):
  1h–6h → 13:00–18:00 ; 7h–11h giữ nguyên (giờ học hợp lý) ; 12h → 12:00 ; 0h/nửa đêm/rạng sáng → PM.
  Có chữ sáng/trưa/chiều/tối/đêm → theo đúng chữ PH ("6h sáng" giữ 06:00; "8h tối" → 20:00).
Ví dụ: "T7 3-3h30" → T7 15:00-15:30 ; "8h" → 08:00 ; "7h30-9h30" → 07:30-09:30 ; "19h30" → 19:30."""
import re
_T = re.compile(r'(\d{1,2})\s*(?:h|g|giờ|:)\s*(\d{2})?|(\d{1,2})(?=\s*[-–]\s*\d)')
_RANGE = re.compile(r'(\d{1,2})(?:\s*(?:h|g|giờ|:)\s*(\d{2})?)?\s*(?:h|g|giờ)?\s*[-–đến ]+\s*(\d{1,2})\s*(?:h|g|giờ|:)\s*(\d{2})?|(\d{1,2})\s*(?:h|g|giờ|:)\s*(\d{2})?')

def _buoi(text):
    t = text.lower()
    if re.search(r'sáng', t): return 'sang'
    if re.search(r'trưa', t): return 'trua'
    if re.search(r'chiều', t): return 'chieu'
    if re.search(r'tối|đêm', t): return 'toi'
    return None

def to24(h, buoi=None):
    h = int(h)
    if buoi == 'sang': return h % 12 if h != 12 else 12
    if buoi in ('chieu', 'toi'): return h + 12 if h < 12 else h
    if buoi == 'trua': return 12 if h == 12 else (h + 12 if h <= 2 else h)
    if h >= 13: return h                      # đã là 24h
    if 1 <= h <= 6: return h + 12             # 1h–6h → chiều
    if h == 0: return 12                      # nửa đêm → PM (12:00) – hiếm, để CO soát
    return h                                  # 7h–12h giữ nguyên

def parse_khung(text):
    """'3-3h30' → ('15:00','15:30'); '19h30' → ('19:30', None). Trả None nếu không thấy giờ."""
    b = _buoi(text)
    m = re.search(r'(\d{1,2})(?:\s*(?:h|g|:)\s*(\d{2})?)?\s*(?:h|g)?\s*(?:-|–|đến)\s*(\d{1,2})\s*(?:h|g|:)?\s*(\d{2})?', text)
    if m:
        h1, m1, h2, m2 = int(m[1]), int(m[2] or 0), int(m[3]), int(m[4] or 0)
        H1 = to24(h1, b); H2 = to24(h2, b)
        if H2 < H1: H2 += 12
        return f'{H1:02d}:{m1:02d}', f'{H2:02d}:{m2:02d}'
    m = re.search(r'(\d{1,2})\s*(?:h|g|giờ|:)\s*(\d{2})?', text)
    if m: return f'{to24(m[1], b):02d}:{int(m[2] or 0):02d}', None

if __name__ == '__main__':
    for s, exp in [('T7 3-3h30', ('15:00', '15:30')), ('8h', ('08:00', None)), ('7h30-9h30', ('07:30', '09:30')), ('19h30 tối CN', ('19:30', None)),
                   ('6h sáng', ('06:00', None)), ('8h tối', ('20:00', None)), ('T5 2h-3h', ('14:00', '15:00')), ('10h30 sáng', ('10:30', None)), ('16h', ('16:00', None)),
                   ('20-21h', ('20:00', '21:00')), ('11h-12h', ('11:00', '12:00'))]:
        r = parse_khung(s); print('OK ' if r == exp else 'SAI', s, r)
