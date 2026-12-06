#!/usr/bin/env python3
"""Runner chỉ đọc (bản tham chiếu): python3 run_readonly.py query.sql out.tsv

- DSN lấy từ biến môi trường DATABASE_URL_READONLY (tài khoản DB chỉ có quyền SELECT). KHÔNG ghi DSN vào repo.
- Từ chối mọi câu lệnh không bắt đầu bằng SELECT/WITH; mở phiên READ ONLY.
- Ghi TSV có dòng tiêu đề (định dạng mà lay_lich_trong.read_tsv đọc).
Lưu ý: ở Checkpoint 2 truy vấn thực tế chạy qua một runner khác trên máy của người dùng; file này là bản tham chiếu
để người khác dựng lại, CHƯA được kiểm trên DB thật trong repo này (cần psycopg2: pip install -r requirements.txt)."""
import os, re, sys

def main(q_path, out_path):
    sql = open(q_path, encoding='utf-8').read()
    body = re.sub(r'--[^\n]*', '', sql).strip().lower()
    if not re.match(r'^(select|with)\b', body):
        sys.exit('Chỉ chấp nhận SELECT/WITH')
    if re.search(r'\b(insert|update|delete|drop|alter|truncate|create|grant|copy)\b', body):
        sys.exit('Phát hiện từ khóa ghi/DDL – từ chối')
    dsn = os.environ.get('DATABASE_URL_READONLY')
    if not dsn:
        sys.exit('Thiếu biến môi trường DATABASE_URL_READONLY (xem .env.example)')
    import psycopg2
    con = psycopg2.connect(dsn)
    con.set_session(readonly=True, autocommit=True)
    try:
        cur = con.cursor(); cur.execute(sql)
        cols = [c[0] for c in cur.description]
        with open(out_path, 'w', encoding='utf-8', newline='') as f:
            f.write('\t'.join(cols) + '\n')
            for r in cur.fetchall():
                f.write('\t'.join('' if v is None else str(v).replace('\t', ' ').replace('\n', ' ') for v in r) + '\n')
    finally:
        con.close()

if __name__ == '__main__':
    if len(sys.argv) != 3: sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
