#!/usr/bin/env python3
"""Đọc ticket Intercom CHỈ ĐỌC (giai đoạn nháp): POST /tickets/search và GET /tickets/{id}. Không có hàm reply/note/đổi state.
Biến môi trường (xem .env.example): INTERCOM_ACCESS_TOKEN, INTERCOM_TICKET_TYPE_ID. Không in token.
Cách dùng:  python3 src/intercom_readonly.py list submitted   |   python3 src/intercom_readonly.py get <ticket_id>"""
import html, json, os, re, sys, urllib.request

API = 'https://api.intercom.io'
STATES = ('submitted', 'in_progress', 'waiting_on_customer', 'resolved')


def _call(method, path, body=None):
    token = os.environ.get('INTERCOM_ACCESS_TOKEN')
    if not token: sys.exit('Thiếu INTERCOM_ACCESS_TOKEN (xem .env.example)')
    if method not in ('GET', 'POST') or (method == 'POST' and path != '/tickets/search'):
        raise ValueError('Chỉ cho phép GET và POST /tickets/search (read-only)')
    req = urllib.request.Request(API + path, method=method, data=json.dumps(body).encode() if body else None,
                                 headers={'Authorization': 'Bearer ' + token, 'Intercom-Version': '2.11',
                                          'Accept': 'application/json', 'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=60) as r: return json.load(r)


def mask(text):
    """Che SĐT và thẻ HTML trước khi đưa vào prompt/log."""
    t = html.unescape(re.sub(r'<[^>]+>', ' ', text or ''))
    return re.sub(r'(\+?84|0)[\s.]?\d{2,3}[\s.]?\d{3}[\s.]?\d{3,4}', '<SĐT>', t)


def search_tickets(state, per_page=150):
    tt = os.environ.get('INTERCOM_TICKET_TYPE_ID')
    if not tt: sys.exit('Thiếu INTERCOM_TICKET_TYPE_ID (id loại ticket «Xếp lớp tự động»)')
    out, start = [], None
    while True:
        body = {'query': {'operator': 'AND', 'value': [{'field': 'ticket_type_id', 'operator': '=', 'value': tt},
                                                       {'field': 'state', 'operator': '=', 'value': state}]},
                'pagination': {'per_page': per_page}}
        if start: body['pagination']['starting_after'] = start
        d = _call('POST', '/tickets/search', body)
        out += d.get('tickets', [])
        nx = (d.get('pages') or {}).get('next')
        start = nx.get('starting_after') if isinstance(nx, dict) else None
        if not start: return out


def get_ticket(ticket_id):
    t = _call('GET', f'/tickets/{int(ticket_id)}')
    parts = [{'type': p.get('part_type'), 'by': (p.get('author') or {}).get('type'), 'body': mask(p.get('body'))}
             for p in (t.get('ticket_parts') or {}).get('ticket_parts', [])]
    attrs = {k: mask(str(v)) for k, v in (t.get('ticket_attributes') or {}).items()}
    return {'state': t.get('ticket_state'), 'attributes': attrs, 'parts': parts}


def ma_hs_from_title(title):
    """Mã HS nằm trong tiêu đề ticket, dạng «[Tool xếp lớp] <MÃ_HS> – <lý do>»; DB không lưu id ticket nên ghép theo mã HS."""
    m = re.search(r'\bTC\d{3,7}\b', title or ''); return m.group(0) if m else None


if __name__ == '__main__':
    if len(sys.argv) >= 3 and sys.argv[1] == 'list' and sys.argv[2] in STATES:
        print(len(search_tickets(sys.argv[2])), 'ticket')
    elif len(sys.argv) >= 3 and sys.argv[1] == 'get':
        print(json.dumps(get_ticket(sys.argv[2]), ensure_ascii=False, indent=1))
    else:
        sys.exit(__doc__)
