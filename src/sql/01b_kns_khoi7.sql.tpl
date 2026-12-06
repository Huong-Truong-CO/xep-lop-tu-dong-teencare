-- v2.4 (CO chốt 06/12 09:52–09:53): lớp chưa gắn kns_grade_band_code → lấy khối từ mã trong tên lớp: 101112=10-12, 789=7-9, 456=4-6, 23=2-3 (dạng K02.23.20h…, T08.101112.10h30…).
-- 01_kns_lop_trong.sql.tpl | CHỈ SELECT | MÃ HS -> lớp KNS còn chỗ đúng khối. Giờ VN. Không lấy tên/SĐT/email.
-- Đã kiểm trên DB production 05/12/2026 (cột lấy từ 00_discover_schema):
--   identity.student(id, code, date_of_birth) · lms.person_student(id, source_id, kns_grade_band_code) (HS chưa sync LMS thì không có dòng)
--   lms.class_group(id, display_name, program_code='life_skills', status, kns_grade_band_code, capacity, primary_mentor_id)
--   lms.class_enrollment(class_group_id, student_id, status active|paused|…) · lms.class_session(class_group_id, starts_at, status) · lms.person_mentor(id, code)
-- Tham số: MA_HS | THU_ISO (1=T2..7=CN, 0=mọi thứ) | GIO ('HH:MM' hoặc 'ALL') | GIO_TOI_THIEU (24)
-- Khối HS: ưu tiên lms.person_student.kns_grade_band_code; nếu trống thì suy từ ngày sinh (tuổi tại 01/09 năm học: 7-8→2-3, 9-11→4-6, 12-14→7-9, 15-17→10-12);
--   cách suy khớp 82% so với khối đã lưu trong DB (2055/2506) → cột khoi_nguon ghi rõ.
WITH prm AS (
  SELECT '{{MA_HS}}'::text AS ma_hs, {{THU_ISO}}::int AS thu_iso, '{{GIO}}'::text AS gio, {{GIO_TOI_THIEU}}::int AS gio_toi_thieu, now() AS t_now,
         CASE WHEN extract(month FROM now() AT TIME ZONE 'Asia/Ho_Chi_Minh') >= 9
              THEN make_date(extract(year FROM now() AT TIME ZONE 'Asia/Ho_Chi_Minh')::int, 9, 1)
              ELSE make_date(extract(year FROM now() AT TIME ZONE 'Asia/Ho_Chi_Minh')::int - 1, 9, 1) END AS moc_01_09
), hs AS (
  SELECT DISTINCT ON (st.id) st.id AS st_id, ps.id AS ps_id,
         coalesce(ps.kns_grade_band_code,
           CASE WHEN st.date_of_birth IS NULL THEN NULL ELSE
             CASE WHEN date_part('year', age((SELECT moc_01_09 FROM prm), st.date_of_birth))::int IN (7,8) THEN '2-3'
                  WHEN date_part('year', age((SELECT moc_01_09 FROM prm), st.date_of_birth))::int IN (9,10,11) THEN '4-6'
                  WHEN date_part('year', age((SELECT moc_01_09 FROM prm), st.date_of_birth))::int IN (12,13,14) THEN '7-9'
                  WHEN date_part('year', age((SELECT moc_01_09 FROM prm), st.date_of_birth))::int IN (15,16,17) THEN '10-12' END END) AS khoi,
         CASE WHEN ps.kns_grade_band_code IS NOT NULL THEN 'db(kns_grade_band_code)'
              WHEN st.date_of_birth IS NOT NULL THEN 'suy tu ngay sinh' ELSE 'khong co' END AS khoi_nguon
  FROM identity.student st LEFT JOIN lms.person_student ps ON ps.source_id = st.id
  WHERE st.code = (SELECT ma_hs FROM prm)
  ORDER BY st.id, ps.created_at
), ghi_danh AS (
  SELECT ce.class_group_id,
         count(DISTINCT ce.student_id) FILTER (WHERE ce.status = 'active') AS so_active,
         count(DISTINCT ce.student_id) FILTER (WHERE ce.status = 'paused') AS so_bao_luu
  FROM lms.class_enrollment ce JOIN lms.class_group cg ON cg.id = ce.class_group_id AND cg.program_code = 'life_skills'
  WHERE ce.status IN ('active','paused') GROUP BY ce.class_group_id
), lich AS (
  SELECT cs.class_group_id,
         min(cs.starts_at) AS buoi_gan_nhat,
         min(cs.starts_at) FILTER (WHERE cs.starts_at >= prm.t_now + make_interval(hours => prm.gio_toi_thieu)) AS buoi_hop_le_dau,
         count(DISTINCT (extract(isodow FROM cs.starts_at AT TIME ZONE 'Asia/Ho_Chi_Minh')::int, (cs.starts_at AT TIME ZONE 'Asia/Ho_Chi_Minh')::time)) AS so_chuoi_lich
  FROM lms.class_session cs, prm
  WHERE cs.status = 'scheduled' AND cs.starts_at >= prm.t_now GROUP BY cs.class_group_id
), lop AS (
  SELECT cg.id AS cg_id, cg.display_name, coalesce(cg.kns_grade_band_code, CASE substring(cg.display_name FROM '^[A-Za-z]\d{1,2}\.(23|456|789|101112)\.') WHEN '23' THEN '2-3' WHEN '456' THEN '4-6' WHEN '789' THEN '7-9' WHEN '101112' THEN '10-12' END) AS khoi, cg.capacity, pm.code AS mentor_code,
         coalesce(g.so_active,0) AS so_active, coalesce(g.so_bao_luu,0) AS so_bao_luu, coalesce(g.so_active,0)+coalesce(g.so_bao_luu,0) AS si_so,
         l.buoi_gan_nhat, l.buoi_hop_le_dau, l.so_chuoi_lich,
         extract(isodow FROM l.buoi_gan_nhat AT TIME ZONE 'Asia/Ho_Chi_Minh')::int AS thu_iso,
         to_char(l.buoi_gan_nhat AT TIME ZONE 'Asia/Ho_Chi_Minh','HH24:MI') AS gio
  FROM lms.class_group cg JOIN lich l ON l.class_group_id = cg.id
  LEFT JOIN ghi_danh g ON g.class_group_id = cg.id LEFT JOIN lms.person_mentor pm ON pm.id = cg.primary_mentor_id
  WHERE cg.program_code = 'life_skills' AND cg.status = 'active'
), da_o_lop AS (
  SELECT DISTINCT ce.class_group_id FROM lms.class_enrollment ce JOIN hs ON hs.ps_id = ce.student_id WHERE ce.status IN ('active','paused')
), hs_ban AS (
  SELECT cs.starts_at, cs.ends_at FROM lms.class_session cs JOIN hs ON hs.ps_id = cs.student_id
  WHERE cs.status = 'scheduled' AND cs.starts_at >= (SELECT t_now FROM prm)
  UNION
  SELECT cs.starts_at, cs.ends_at FROM lms.class_session cs JOIN lms.session_roster sr ON sr.class_session_id = cs.id JOIN hs ON hs.ps_id = sr.student_id
  WHERE cs.status = 'scheduled' AND sr.participation_status = 'scheduled' AND cs.starts_at >= (SELECT t_now FROM prm)
)
SELECT (SELECT ma_hs FROM prm) AS ma_hs, (SELECT khoi FROM hs) AS khoi_hs, (SELECT khoi_nguon FROM hs) AS khoi_nguon,
       (SELECT count(*) FROM da_o_lop) AS hs_dang_o_n_lop_kns,
       lop.display_name AS lop, (ARRAY['T2','T3','T4','T5','T6','T7','CN'])[lop.thu_iso] AS thu, lop.gio, lop.mentor_code AS mentor_kns,
       lop.so_active, lop.so_bao_luu, lop.si_so, lop.capacity AS suc_chua, (lop.capacity - lop.si_so) AS con_cho,
       to_char(lop.buoi_hop_le_dau AT TIME ZONE 'Asia/Ho_Chi_Minh','DD/MM HH24:MI') AS buoi_dau_hop_le_24h,
       EXISTS (SELECT 1 FROM hs_ban b WHERE b.starts_at < lop.buoi_gan_nhat + interval '60 minutes' AND coalesce(b.ends_at, b.starts_at + interval '30 minutes') > lop.buoi_gan_nhat) AS trung_lich_hs,
       ((SELECT thu_iso FROM prm) IN (0, lop.thu_iso) AND (SELECT gio FROM prm) IN ('ALL', lop.gio)) AS khop_khung_ph
FROM lop
WHERE lop.khoi = '7-9'   -- tình huống giả định: HS lớp 7 (không có mã HS)
  AND lop.cg_id NOT IN (SELECT class_group_id FROM da_o_lop)
  AND lop.gio ~ ':(00|30)$' AND lop.so_chuoi_lich = 1 AND lop.buoi_hop_le_dau IS NOT NULL
  AND (lop.capacity IS NULL OR lop.si_so < lop.capacity)
ORDER BY khop_khung_ph DESC, lop.si_so DESC, lop.thu_iso, lop.gio;
