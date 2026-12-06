"""parse_ob_ph.py – bước «rút lịch rảnh»: báo cáo OB + tin PH (văn bản) → JSON theo prompts/parse_ob_ph.md.

Hai chế độ (trường "_source" trong kết quả cho biết đã chạy chế độ nào):
  • "llm"           – có biến môi trường LLM_API_KEY: gọi API chat completions kiểu OpenAI
                      (LLM_BASE_URL, mặc định https://api.openai.com/v1; LLM_MODEL, mặc định gpt-4o-mini),
                      system prompt lấy nguyên văn từ prompts/parse_ob_ph.md, bật JSON mode.
  • "offline_rules" – không có key: bộ luật regex đơn giản (thứ T2..CN, khung giờ «3-3h30», «14h00-15h00», «20h»…).
                      Chỉ rút những gì có chữ trong văn bản; không chắc thì need_clarify=true. KHÔNG thay được LLM.
Cả hai chế độ đều kiểm tra schema rồi chuẩn hoá giờ bằng src/parse_gio.py (giờ thiếu sáng/chiều → chiều/tối).

Dùng:
  from parse_ob_ph import parse_ob_ph; parse_ob_ph("Mentor 1-1: thứ 7, 3-3h30. KNS: thứ 3, 20h.", student_id="HS_DEMO")
  python3 -m src.parse_ob_ph "Mentor 1-1: thứ 7, 3-3h30"      (hoặc đưa văn bản qua stdin) → in JSON
"""
import json, os, re, sys, urllib.request

try:
    from .parse_gio import parse_khung
except ImportError:  # chạy khi src/ nằm trong sys.path
    from parse_gio import parse_khung

HERE = os.path.dirname(os.path.abspath(__file__))
PROMPT_PATH = os.path.join(HERE, '..', 'prompts', 'parse_ob_ph.md')
DAYS = ['T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN']
PARTS = ('1-1', 'KNS')
DUR = {'1-1': 30, 'KNS': 60}            # khung 1-1 dài 30 phút, KNS dài 60 phút (quy tắc 4 của prompt)
SLOT_RE = re.compile(r'^\d{2}:\d{2}-\d{2}:\d{2}$')
CLARIFY_Q = 'Ba mẹ cho cô xin các khung con rảnh trong tuần (thứ + giờ) cho {parts} ạ?'
PART_NAME = {'1-1': 'Mentor 1-1', 'KNS': 'Kỹ năng sống'}


class ParseError(ValueError):
    """JSON từ LLM không hợp lệ hoặc sai schema."""


def load_system_prompt(path=PROMPT_PATH):
    """Lấy khối ``` đầu tiên dưới mục «## System prompt» trong prompts/parse_ob_ph.md."""
    with open(path, encoding='utf-8') as f:
        md = f.read()
    m = re.search(r'## System prompt\s*```[a-z]*\n(.*?)```', md, re.S)
    if not m:
        raise RuntimeError('Không tìm thấy System prompt trong ' + path)
    return m.group(1).strip()


# ---------------- LLM ----------------
def _call_llm(system_prompt, user_text):
    """Gọi /chat/completions (OpenAI-compatible) bằng urllib, JSON mode. Trả chuỗi content."""
    base = os.environ.get('LLM_BASE_URL', 'https://api.openai.com/v1').rstrip('/')
    body = {'model': os.environ.get('LLM_MODEL', 'gpt-4o-mini'), 'temperature': 0,
            'response_format': {'type': 'json_object'},
            'messages': [{'role': 'system', 'content': system_prompt}, {'role': 'user', 'content': user_text}]}
    req = urllib.request.Request(base + '/chat/completions', data=json.dumps(body).encode('utf-8'),
                                 headers={'Content-Type': 'application/json',
                                          'Authorization': 'Bearer ' + os.environ['LLM_API_KEY']})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode('utf-8'))['choices'][0]['message']['content']


# ---------------- kiểm tra + chuẩn hoá ----------------
def _norm_slot(slot, part, source_text):
    """'15:00-15:30' giữ nguyên; '3-3h30' / '03:00-03:30' (không có chữ sáng) → '15:00-15:30'; '20h' → '20:00-21:00' (KNS)."""
    s = str(slot).strip()
    hint = ' sáng' if 'sáng' in source_text.lower() and re.match(r'^0?[1-6]\D', s) else ''
    k = parse_khung(s + hint)
    if not k:
        raise ParseError(f'Khung giờ không đọc được: {slot!r}')
    a, b = k
    if b is None:
        h, mi = map(int, a.split(':')); t = h * 60 + mi + DUR[part]
        b = f'{t // 60:02d}:{t % 60:02d}'
    return f'{a}-{b}'


def validate_and_normalize(obj, source_text='', source='llm'):
    if isinstance(obj, str):
        try:
            obj = json.loads(obj)
        except json.JSONDecodeError as e:
            raise ParseError(f'Không phải JSON hợp lệ: {e}') from None
    if not isinstance(obj, dict):
        raise ParseError('JSON phải là object')
    for key in ('student_id', 'per_part', 'need_clarify'):
        if key not in obj:
            raise ParseError(f'Thiếu khoá bắt buộc: {key}')
    if not isinstance(obj['per_part'], dict) or not isinstance(obj['need_clarify'], bool):
        raise ParseError('per_part phải là object, need_clarify phải là true/false')
    out = {'student_id': obj['student_id'], 'reason_for_reschedule': obj.get('reason_for_reschedule', ''), 'per_part': {}}
    for part, v in obj['per_part'].items():
        if part not in PARTS:
            raise ParseError(f'Phần lạ trong per_part: {part!r} (chỉ nhận "1-1", "KNS")')
        if not isinstance(v, dict) or not isinstance(v.get('preferred_days'), list) or not isinstance(v.get('preferred_time_slots'), list):
            raise ParseError(f'per_part[{part}] phải có preferred_days[] và preferred_time_slots[]')
        bad = [d for d in v['preferred_days'] if d not in DAYS]
        if bad:
            raise ParseError(f'Thứ không hợp lệ ở {part}: {bad}')
        slots = [s if SLOT_RE.match(str(s)) and not re.match(r'^0[0-6]:', str(s)) else _norm_slot(s, part, source_text)
                 for s in v['preferred_time_slots']]
        out['per_part'][part] = {'preferred_days': list(v['preferred_days']), 'preferred_time_slots': slots}
    out['need_clarify'] = obj['need_clarify']
    if obj.get('clarify_question'):
        out['clarify_question'] = obj['clarify_question']
    out['_source'] = source
    return out


# ---------------- offline rules ----------------
_LABEL = re.compile(r'(?i)(?:mentor\s*)?\b1\s*[-:]\s*1\b|\bKNS\b|kỹ năng sống|\bGDTC\b')
_D = r'[2-7](?!\s*(?:h|g|giờ)|:\d|\d)'   # 1 chữ số thứ, không phải giờ («3h», «20»…)
_DAY = re.compile(r'(?i)\bthứ\s*(' + _D + r'(?:\s*(?:[-/]|và)\s*' + _D + r')*)(?:\s*(?:[-/]|và)\s*(chủ nhật|cn))?|\bT([2-7])\b|chủ nhật|\bCN\b')
_TIME = re.compile(r'\d{1,2}\s*(?:h|g|giờ|:)\s*\d{0,2}(?:\s*(?:-|–|đến)\s*\d{1,2}\s*(?:h|g|giờ|:)?\s*\d{0,2})?|\d{1,2}\s*(?:-|–|đến)\s*\d{1,2}\s*(?:h|g|giờ)\s*\d{0,2}')


def _label_part(lbl):
    l = lbl.lower()
    if 'kns' in l or 'kỹ năng' in l: return 'KNS'
    if 'gdtc' in l: return None          # môn khác, bỏ qua
    return '1-1'


def _days(seg):
    found = []
    for m in _DAY.finditer(seg):
        g = m.group(0).lower()
        if m.group(1):
            found += ['T' + d for d in re.findall(r'[2-7]', m.group(1))]
            if m.group(2): found.append('CN')
        elif m.group(3):
            found.append('T' + m.group(3))
        elif 'chủ nhật' in g or g == 'cn':
            found.append('CN')
    return [d for d in DAYS if d in found]


def _offline(text, student_id):
    marks = list(_LABEL.finditer(text))
    segs = [(_label_part(m.group(0)), text[m.end():(marks[i + 1].start() if i + 1 < len(marks) else len(text))])
            for i, m in enumerate(marks)]
    per_part, unsure = {}, []
    for part, seg in segs:
        if part is None:
            continue
        if re.search(r'(?i)bận|chưa trao đổi|chưa có lịch', seg):
            per_part[part] = {'preferred_days': [], 'preferred_time_slots': []}; unsure.append(part); continue
        days = _days(seg)
        rest = _DAY.sub(' ', seg)
        slots = []
        for t in _TIME.finditer(rest):
            try:
                slots.append(_norm_slot(t.group(0), part, seg))
            except ParseError:
                pass
        p = per_part.setdefault(part, {'preferred_days': [], 'preferred_time_slots': []})
        p['preferred_days'] = [d for d in DAYS if d in set(p['preferred_days'] + days)]
        p['preferred_time_slots'] += [s for s in slots if s not in p['preferred_time_slots']]
        if not days or not slots:
            unsure.append(part)
    if not per_part:                      # không có nhãn 1-1/KNS → không tự gán phần nào
        unsure = list(PARTS)
    sid = student_id
    if sid is None:
        m = re.search(r'(?i)mã\s*HS\s*:\s*(\S+)', text)
        sid = m.group(1) if m else ''
    obj = {'student_id': sid, 'reason_for_reschedule': '', 'per_part': per_part, 'need_clarify': bool(unsure)}
    if unsure:
        obj['clarify_question'] = CLARIFY_Q.format(parts=' và '.join(PART_NAME[p] for p in dict.fromkeys(unsure)))
    return validate_and_normalize(obj, text, source='offline_rules')


# ---------------- API ----------------
def parse_ob_ph(text, *, llm=None, student_id=None):
    """Văn bản báo cáo OB / tin PH → dict đã kiểm schema + chuẩn hoá giờ.
    llm: hàm (system_prompt, user_text) -> chuỗi JSON; để None thì tự chọn: có LLM_API_KEY → gọi API, không có → offline_rules.
    student_id: mã HS (bí danh) nếu biết; LLM/offline cũng tự đọc «Mã HS: …» trong văn bản."""
    if llm is None and os.environ.get('LLM_API_KEY'):
        llm = _call_llm
    if llm is None:
        return _offline(text, student_id)
    user = text if student_id is None else f'Mã HS: {student_id}\n{text}'
    out = validate_and_normalize(llm(load_system_prompt(), user), text, source='llm')
    if student_id is not None and not out['student_id']:
        out['student_id'] = student_id
    return out


if __name__ == '__main__':
    src = ' '.join(sys.argv[1:]) if len(sys.argv) > 1 else sys.stdin.read()
    print(json.dumps(parse_ob_ph(src), ensure_ascii=False, indent=2))
