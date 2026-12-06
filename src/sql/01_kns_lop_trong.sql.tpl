-- v2.5 (06/12 09:5x): thêm cột link_meet (meeting_url buổi đầu hợp lệ) cho tin chốt cuối có full link (CO 09:33).
-- v2.4 (CO chốt 06/12 09:52–09:53): lớp chưa gắn kns_grade_band_code → lấy khối từ mã trong tên lớp: 101112=10-12, 789=7-9, 456=4-6, 23=2-3 (dạng K02.23.20h…, T08.101112.10h30…).
-- 01_kns_lop_trong.sql.tpl v2.3 (06/12 09:30: thêm buoi_cuoi/so_buoi_con – lớp sắp hết lịch) | v2 (05/12 22:xx) | CHỈ SELECT, cột tường minh | MÃ HS -> lớp KNS còn chỗ đúng khối. Giờ VN. Không lấy tên/SĐT/email.
-- v2.2 (CO chốt 05/12 22:51): THỨ TỰ NGUỒN KHỐI KNS: (1) lớp KNS HS đang/đã học (trước AS_OF) hoặc khối ghi trên ticket
--   > (2) lớp ghi trong note CRM: crm.deal.parent_message («Lớp N» form lead) trước, rồi crm.deal_note.body mới nhất (note trước 01/09 năm học
--   hiện tại → +1 lớp) > (3) công thức năm sinh: lớp = 2026 - năm sinh - 5 (chỉ khi không có note) > kns_grade_band_code > grade_level.
--   Khối 2-3 / 4-6 / 7-9 / 10-12. Nguồn lệch nhau → ghi khoi_cac_nguon để «cần CO kiểm tra».
--   (2) trừ lịch 1-1 + KNS của HS theo mẫu tuần (thứ+giờ, 28 ngày tới) (4) BAO_LUU=true: lớp KNS cũ của HS được đề xuất trước (la_lop_cu)
--   (5) AS_OF: ghi danh của HS tạo từ AS_OF trở đi bị BỎ QUA (không bận, không chiếm chỗ, không làm nguồn khối) – dùng khi chạy lại ca cũ (--ignore-own-classes).
--       AS_OF='infinity' = không bỏ qua gì; '-infinity' = bỏ qua mọi lớp của HS.
-- Tham số: MA_HS | THU_ISO | GIO | GIO_TOI_THIEU | KHOI_TICKET ('' nếu không có) | AS_OF | BAO_LUU (true/false)
WITH prm AS (
  SELECT '{{MA_HS}}'::text AS ma_hs, {{THU_ISO}}::int AS thu_iso, '{{GIO}}'::text AS gio, {{GIO_TOI_THIEU}}::int AS gio_toi_thieu, now() AS t_now,
         nullif('{{KHOI_TICKET}}','')::text AS khoi_ticket, timestamptz '{{AS_OF}}' AS as_of, {{BAO_LUU}}::boolean AS bao_luu,
         CASE WHEN extract(month FROM now() AT TIME ZONE 'Asia/Ho_Chi_Minh') >= 9
              THEN make_date(extract(year FROM now() AT TIME ZONE 'Asia/Ho_Chi_Minh')::int, 9, 1)
              ELSE make_date(extract(year FROM now() AT TIME ZONE 'Asia/Ho_Chi_Minh')::int - 1, 9, 1) END AS moc_01_09
), hs0 AS (
  SELECT DISTINCT ON (st.id) st.id AS st_id, ps.id AS ps_id, coalesce(st.date_of_birth, ps.date_of_birth) AS dob, ps.kns_grade_band_code AS ps_khoi,
         (SELECT string_agg(e.k||'='||e.v, ';') FROM jsonb_each_text(coalesce(ps.kns_grade_band_provenance,'{}'::jsonb)) e(k,v) WHERE e.v ~ '^[0-9A-Za-z_:.\-]{1,30}$') AS ps_khoi_nguon,
         coalesce(nullif(ps.grade_level,''), nullif(st.grade_level,'')) AS lop_hoc
  FROM identity.student st LEFT JOIN lms.person_student ps ON ps.source_id = st.id
  WHERE st.code = (SELECT ma_hs FROM prm) ORDER BY st.id, ps.created_at
), own AS (
  SELECT ce.id AS ce_id, ce.class_group_id, ce.status, ce.created_at, cg.program_code, coalesce(cg.kns_grade_band_code, CASE substring(cg.display_name FROM '^[A-Za-z]\d{1,2}\.(23|456|789|101112)\.') WHEN '23' THEN '2-3' WHEN '456' THEN '4-6' WHEN '789' THEN '7-9' WHEN '101112' THEN '10-12' END) AS khoi_lop, (ce.created_at >= prm.as_of) AS bo_qua
  FROM lms.class_enrollment ce JOIN hs0 ON hs0.ps_id = ce.student_id JOIN lms.class_group cg ON cg.id = ce.class_group_id CROSS JOIN prm
), bo_qua AS (SELECT ce_id, class_group_id FROM own WHERE bo_qua
), lop_kns_truoc AS (
  SELECT o.class_group_id, o.khoi_lop, o.status FROM own o
  WHERE NOT o.bo_qua AND o.program_code = 'life_skills' AND o.khoi_lop IS NOT NULL
  ORDER BY (o.status IN ('active','paused')) DESC, o.created_at DESC LIMIT 1
), crm_d AS (
  SELECT DISTINCT d.id, d.parent_message, d.created_at FROM crm.deal d JOIN hs0 h ON d.student_id = h.st_id
     OR d.id IN (SELECT l.deal_id FROM crm.deal_student_link l WHERE l.student_id = h.st_id)
), crm_m AS (
  SELECT 1 AS uu_tien, d.created_at, substring(d.parent_message FROM '(?i)l[ớo]p\s*(\d{1,2})(?![\d:h-])')::int AS lop FROM crm_d d
  WHERE substring(d.parent_message FROM '(?i)l[ớo]p\s*(\d{1,2})(?![\d:h-])') IS NOT NULL
  UNION ALL
  SELECT 2, n.created_at, substring(n.body FROM '(?i)l[ớo]p\s*(\d{1,2})(?![\d:h-])')::int FROM crm.deal_note n JOIN crm_d d ON d.id = n.deal_id
  WHERE substring(n.body FROM '(?i)l[ớo]p\s*(\d{1,2})(?![\d:h-])') IS NOT NULL
), crm_lop AS (
  SELECT m.lop + CASE WHEN m.created_at < (SELECT moc_01_09 FROM prm) THEN 1 ELSE 0 END AS lop_crm,
         (SELECT string_agg(DISTINCT x.lop::text, ',') FROM crm_m x) AS crm_cac_lop
  FROM crm_m m WHERE m.lop BETWEEN 1 AND 12 ORDER BY m.uu_tien, m.created_at DESC LIMIT 1
), hs AS (
  SELECT h.st_id, h.ps_id, x.khoi_lop_kns, (SELECT khoi_ticket FROM prm) AS khoi_ticket, h.ps_khoi, h.lop_hoc,
         CASE WHEN substring(h.lop_hoc FROM '(\d{1,2})')::int IN (2,3) THEN '2-3' WHEN substring(h.lop_hoc FROM '(\d{1,2})')::int IN (4,5,6) THEN '4-6'
              WHEN substring(h.lop_hoc FROM '(\d{1,2})')::int IN (7,8,9) THEN '7-9' WHEN substring(h.lop_hoc FROM '(\d{1,2})')::int IN (10,11,12) THEN '10-12' END AS khoi_lop_hoc,
         (extract(year FROM (SELECT moc_01_09 FROM prm))::int - extract(year FROM h.dob)::int - 5) AS lop_nam_sinh,
         CASE WHEN h.dob IS NULL THEN NULL
              WHEN (extract(year FROM (SELECT moc_01_09 FROM prm))::int - extract(year FROM h.dob)::int - 5) IN (2,3) THEN '2-3'
              WHEN (extract(year FROM (SELECT moc_01_09 FROM prm))::int - extract(year FROM h.dob)::int - 5) IN (4,5,6) THEN '4-6'
              WHEN (extract(year FROM (SELECT moc_01_09 FROM prm))::int - extract(year FROM h.dob)::int - 5) IN (7,8,9) THEN '7-9'
              WHEN (extract(year FROM (SELECT moc_01_09 FROM prm))::int - extract(year FROM h.dob)::int - 5) IN (10,11,12) THEN '10-12' END AS khoi_dob,
         h.ps_khoi_nguon, c.lop_crm, c.crm_cac_lop,
         CASE WHEN c.lop_crm IN (2,3) THEN '2-3' WHEN c.lop_crm IN (4,5,6) THEN '4-6' WHEN c.lop_crm IN (7,8,9) THEN '7-9' WHEN c.lop_crm IN (10,11,12) THEN '10-12' END AS khoi_crm,
         (SELECT string_agg(DISTINCT o.khoi_lop, ',') FROM own o WHERE o.bo_qua AND o.program_code = 'life_skills') AS khoi_lop_sau_as_of,
         (SELECT string_agg(DISTINCT substring(b.notes FROM '(?i)l[ớo]p\s*(\d{1,2})\M'), ',') FROM scheduling.booking b WHERE b.student_id = h.st_id) AS lop_ghi_booking
  FROM hs0 h LEFT JOIN (SELECT khoi_lop AS khoi_lop_kns FROM lop_kns_truoc) x ON true LEFT JOIN crm_lop c ON true
), hsk AS (
  SELECT hs.*, coalesce(khoi_lop_kns, khoi_ticket, khoi_crm, khoi_dob, ps_khoi, khoi_lop_hoc) AS khoi,
         CASE WHEN khoi_lop_kns IS NOT NULL THEN 'lop_kns_cua_hs' WHEN khoi_ticket IS NOT NULL THEN 'ticket'
              WHEN khoi_crm IS NOT NULL THEN 'note_crm(lop='||lop_crm||')' WHEN khoi_dob IS NOT NULL THEN 'nam_sinh(lop='||lop_nam_sinh||')'
              WHEN ps_khoi IS NOT NULL THEN 'db(kns_grade_band_code)' WHEN khoi_lop_hoc IS NOT NULL THEN 'grade_level' ELSE 'khong co' END AS khoi_nguon
  FROM hs
), ghi_danh AS (
  SELECT ce.class_group_id,
         count(DISTINCT ce.student_id) FILTER (WHERE ce.status = 'active') AS so_active,
         count(DISTINCT ce.student_id) FILTER (WHERE ce.status = 'paused') AS so_bao_luu
  FROM lms.class_enrollment ce JOIN lms.class_group cg ON cg.id = ce.class_group_id AND cg.program_code = 'life_skills'
  WHERE ce.status IN ('active','paused') AND ce.id NOT IN (SELECT ce_id FROM bo_qua) GROUP BY ce.class_group_id
), ros AS (
  SELECT n.class_group_id, count(DISTINCT sr.student_id) FILTER (WHERE sr.participation_status = 'scheduled') AS r_sched
  FROM (SELECT DISTINCT ON (cs.class_group_id) cs.class_group_id, cs.id AS session_id FROM lms.class_session cs, prm
        WHERE cs.status = 'scheduled' AND cs.starts_at >= prm.t_now ORDER BY cs.class_group_id, cs.starts_at) n
  JOIN lms.session_roster sr ON sr.class_session_id = n.session_id
  WHERE NOT (sr.student_id IS NOT DISTINCT FROM (SELECT ps_id FROM hs0) AND n.class_group_id IN (SELECT class_group_id FROM bo_qua))
  GROUP BY n.class_group_id
), lich AS (
  SELECT cs.class_group_id, min(cs.starts_at) AS buoi_gan_nhat,
         min(cs.starts_at) FILTER (WHERE cs.starts_at >= prm.t_now + make_interval(hours => prm.gio_toi_thieu)) AS buoi_hop_le_dau,
         count(DISTINCT (extract(isodow FROM cs.starts_at AT TIME ZONE 'Asia/Ho_Chi_Minh')::int, (cs.starts_at AT TIME ZONE 'Asia/Ho_Chi_Minh')::time)) AS so_chuoi_lich,
         max(cs.starts_at) AS buoi_cuoi, count(*) AS so_buoi_con
  FROM lms.class_session cs, prm WHERE cs.status = 'scheduled' AND cs.starts_at >= prm.t_now GROUP BY cs.class_group_id
), lop AS (
  SELECT cg.id AS cg_id, cg.display_name, coalesce(cg.kns_grade_band_code, CASE substring(cg.display_name FROM '^[A-Za-z]\d{1,2}\.(23|456|789|101112)\.') WHEN '23' THEN '2-3' WHEN '456' THEN '4-6' WHEN '789' THEN '7-9' WHEN '101112' THEN '10-12' END) AS khoi, cg.capacity, pm.code AS mentor_code,
         coalesce(g.so_active,0) AS so_active, coalesce(g.so_bao_luu,0) AS so_bao_luu,
         GREATEST(coalesce(g.so_active,0)+coalesce(g.so_bao_luu,0), coalesce(ro.r_sched,0)+coalesce(g.so_bao_luu,0)) AS si_so,
         l.buoi_gan_nhat, l.buoi_hop_le_dau, l.so_chuoi_lich, l.buoi_cuoi, l.so_buoi_con,
         (SELECT cs2.meeting_url FROM lms.class_session cs2 WHERE cs2.class_group_id = cg.id AND cs2.status = 'scheduled' AND cs2.starts_at >= l.buoi_hop_le_dau ORDER BY cs2.starts_at LIMIT 1) AS link_meet,
         extract(isodow FROM l.buoi_gan_nhat AT TIME ZONE 'Asia/Ho_Chi_Minh')::int AS thu_iso,
         to_char(l.buoi_gan_nhat AT TIME ZONE 'Asia/Ho_Chi_Minh','HH24:MI') AS gio,
         (l.buoi_gan_nhat AT TIME ZONE 'Asia/Ho_Chi_Minh')::time AS gio_t
  FROM lms.class_group cg JOIN lich l ON l.class_group_id = cg.id
  LEFT JOIN ghi_danh g ON g.class_group_id = cg.id LEFT JOIN ros ro ON ro.class_group_id = cg.id LEFT JOIN lms.person_mentor pm ON pm.id = cg.primary_mentor_id
  WHERE cg.program_code = 'life_skills' AND cg.status = 'active'
), da_o_lop AS (SELECT DISTINCT class_group_id FROM own WHERE NOT bo_qua AND status IN ('active','paused')
), lop_cu AS (SELECT class_group_id, bool_or(status = 'paused') AS dang_bao_luu FROM own WHERE NOT bo_qua AND program_code = 'life_skills' GROUP BY class_group_id
), hs_ban AS (   -- lịch HS (1-1 qua class_session.student_id, KNS qua session_roster), 28 ngày tới, bỏ lớp bị bỏ qua
  SELECT DISTINCT extract(isodow FROM cs.starts_at AT TIME ZONE 'Asia/Ho_Chi_Minh')::int AS thu, (cs.starts_at AT TIME ZONE 'Asia/Ho_Chi_Minh')::time AS bd,
         (coalesce(cs.ends_at, cs.starts_at + interval '30 minutes') AT TIME ZONE 'Asia/Ho_Chi_Minh')::time AS kt
  FROM lms.class_session cs, prm
  WHERE cs.status = 'scheduled' AND cs.starts_at >= prm.t_now AND cs.starts_at < prm.t_now + interval '28 days'
    AND coalesce(cs.class_group_id::text,'') NOT IN (SELECT class_group_id::text FROM bo_qua)
    AND (cs.student_id = (SELECT ps_id FROM hs0)
         OR cs.id IN (SELECT sr.class_session_id FROM lms.session_roster sr WHERE sr.student_id = (SELECT ps_id FROM hs0) AND sr.participation_status = 'scheduled'))
), kq AS (
  SELECT lop.display_name AS lop, (ARRAY['T2','T3','T4','T5','T6','T7','CN'])[lop.thu_iso] AS thu, lop.gio, lop.khoi AS khoi_lop, lop.mentor_code AS mentor_kns,
         lop.so_active, lop.so_bao_luu, lop.si_so, lop.capacity AS suc_chua, (lop.capacity - lop.si_so) AS con_cho,
         to_char(lop.buoi_hop_le_dau AT TIME ZONE 'Asia/Ho_Chi_Minh','YYYY-MM-DD"T"HH24:MI') AS buoi_dau_iso,
         EXISTS (SELECT 1 FROM hs_ban b WHERE b.thu = lop.thu_iso AND b.bd < lop.gio_t + interval '60 minutes' AND b.kt > lop.gio_t) AS trung_lich_hs,
         (lc.class_group_id IS NOT NULL) AS la_lop_cu, coalesce(lc.dang_bao_luu,false) AS hs_bao_luu_o_lop,
         to_char(lop.buoi_cuoi AT TIME ZONE 'Asia/Ho_Chi_Minh','YYYY-MM-DD') AS buoi_cuoi, lop.so_buoi_con, lop.link_meet
  FROM lop LEFT JOIN lop_cu lc ON lc.class_group_id = lop.cg_id AND (SELECT bao_luu FROM prm)
  WHERE (lop.khoi = (SELECT khoi FROM hsk) OR lc.class_group_id IS NOT NULL)
    AND (lop.cg_id NOT IN (SELECT class_group_id FROM da_o_lop) OR lc.class_group_id IS NOT NULL)
    AND lop.gio ~ ':(00|30)$' AND lop.so_chuoi_lich = 1 AND lop.buoi_hop_le_dau IS NOT NULL
    AND (lop.capacity IS NULL OR lop.si_so < lop.capacity OR coalesce(lc.dang_bao_luu,false))
)
SELECT 'meta' AS loai, (SELECT ma_hs FROM prm) AS ma_hs, (SELECT khoi FROM hsk) AS khoi_hs, (SELECT khoi_nguon FROM hsk) AS khoi_nguon,
       concat_ws('|', 'lop='||coalesce((SELECT khoi_lop_kns FROM hsk),'-'), 'ticket='||coalesce((SELECT khoi_ticket FROM hsk),'-'), 'ps='||coalesce((SELECT ps_khoi FROM hsk),'-'),
                 'grade_level='||coalesce((SELECT khoi_lop_hoc FROM hsk),'-'), 'nam_sinh='||coalesce((SELECT khoi_dob FROM hsk),'-'),
                 'lop_nam_sinh='||coalesce((SELECT lop_nam_sinh::text FROM hsk),'-'), 'crm='||coalesce((SELECT khoi_crm FROM hsk),'-'), 'crm_lop='||coalesce((SELECT crm_cac_lop FROM hsk),'-'), 'ps_nguon='||coalesce((SELECT ps_khoi_nguon FROM hsk),'-'),
                 'lop_kns_sau_ticket='||coalesce((SELECT khoi_lop_sau_as_of FROM hsk),'-'), 'booking_lop='||coalesce((SELECT lop_ghi_booking FROM hsk),'-')) AS khoi_cac_nguon,
       (SELECT count(*) FROM own WHERE bo_qua)::text AS n_ghi_danh_bo_qua, (SELECT count(*) FROM hs_ban)::text AS n_khung_hs_ban,
       '' AS lop, '' AS thu, '' AS gio, '' AS khoi_lop, '' AS mentor_kns, NULL::int AS si_so, NULL::int AS suc_chua, NULL::int AS con_cho, '' AS buoi_dau_iso,
       NULL::boolean AS trung_lich_hs, NULL::boolean AS la_lop_cu, NULL::boolean AS hs_bao_luu_o_lop, '' AS buoi_cuoi, NULL::int AS so_buoi_con, '' AS link_meet
UNION ALL
SELECT 'lop', (SELECT ma_hs FROM prm), (SELECT khoi FROM hsk), (SELECT khoi_nguon FROM hsk), '', '', '',
       kq.lop, kq.thu, kq.gio, kq.khoi_lop, kq.mentor_kns, kq.si_so::int, kq.suc_chua, kq.con_cho::int, kq.buoi_dau_iso, kq.trung_lich_hs, kq.la_lop_cu, kq.hs_bao_luu_o_lop, kq.buoi_cuoi, kq.so_buoi_con::int, kq.link_meet
FROM kq;
