-- 03_lich_trong_1_1_tuan.sql.tpl (dẫn xuất từ 02, dùng cho lay_lich_trong: gộp theo khung tuần thứ+giờ, đã lọc role 1-1, matching_only, ngừng nhận, ≥24h) | CHỈ SELECT | MÃ HS + khung PH chọn -> khung mentor 1-1 rảnh + ca a/b/c. Giờ VN. Không lấy tên/SĐT/email (chỉ mã mentor MT-xxxxxx).
-- Nguồn (đã kiểm 05/12/2026):
--   Lịch rảnh: lms.mentor_availability_window (mentor_subject_id→lms.person_mentor.subject_id, program_id, day_of_week 0=T2..6=CN [khớp 71% buổi 1-1 đã xếp, quy ước 0=CN chỉ khớp 48%],
--              start_time, end_time, timezone [Asia/Ho_Chi_Minh hoặc Asia/Manila], valid_from, valid_to, status='active'); program 1-1 = program_id của class_group.program_code='one_to_one'.
--   Ngoại lệ:  lms.mentor_availability_exception (is_available=false → trừ). is_available=true (mở thêm) CHƯA xử lý. scheduling.mentor_time_off (qua identity.mentor.code = person_mentor.code).
--   Nhãn:      «Chỉ nhận Matching» = lms.person_mentor.class_intake_scope='matching_only' (nguồn skill mục 0; đối chiếu 05/12: trùng 100% với sự kiện mới nhất mentor_class_intake_event, 78/78 mentor, không lệch); «ngừng nhận» = person_mentor.status<>'active' hoặc identity.mentor.is_active=false.
--              lms.mentor_allocation_assignment.label_code (onboard|partner) chỉ HIỂN THỊ, chưa dùng để loại (chưa rõ nghĩa «Mentor 1-1»/«chỉ OB-demo»).
--   Mentor bận: lms.class_session(mentor_id=person_mentor.id, starts_at, ends_at, status='scheduled'); lớp: lms.class_group.primary_mentor_id.
--   Mentor OB:  scheduling.booking (mentor_id=identity.mentor.id) completed, event_type OB hoặc New _ Mentor Demo.
-- LOẠI HÌNH MENTOR (CO chốt 05/12 20:55): lớp 1-1 CHỈ tìm mentor có lms.mentor_program_role.program_id = program 1-1 (nguồn chính, 'role').
--   Lịch rảnh window gắn program KHÔNG đáng tin để suy loại hình (45/257 mentor có window 1-1 không có role 1-1, vd MT-xxxxxx là mentor KNS). teaching_type chỉ hiển thị để đối chiếu.
-- v2 (05/12): (2) trừ lịch HS gồm cả buổi KNS (session_roster) (3) HOC_TAP=true: buổi 1-1 chỉ rơi vào tuần 4, 8, 12… của gói
--   (ngày d với (d - PKG_START) mod 28 ∈ [21,27]; PKG_START '' = lms.person_student.pkg_start) (4) BAO_LUU=true: mentor 1-1 cũ của HS xếp đầu (la_mentor_cu)
--   (5) AS_OF: ghi danh của HS tạo từ AS_OF trở đi bị BỎ QUA (lịch HS + lịch mentor của lớp đó không tính bận) – chạy lại ca cũ.
-- Tham số: MA_HS | THU_ISO (1=T2..7=CN; 0 = lấy thứ của buổi OB gần nhất) | GIO ('HH:MM' hoặc 'OB' = giờ buổi OB gần nhất) | PHUT (30) | GIO_SOM/GIO_MUON (khung trường, GIẢ ĐỊNH) | NGAY (số ngày xét, 14)
WITH prm0 AS (
  SELECT '{{MA_HS}}'::text AS ma_hs, {{THU_ISO}}::int AS thu_p, '{{GIO}}'::text AS gio_p, {{PHUT}}::int AS phut,
         '{{GIO_SOM}}'::time AS gio_som, '{{GIO_MUON}}'::time AS gio_muon, {{NGAY}}::int AS ngay, now() AS t_now,
         timestamptz '{{AS_OF}}' AS as_of, {{HOC_TAP}}::boolean AS hoc_tap, nullif('{{PKG_START}}','')::date AS pkg_start_p, {{BAO_LUU}}::boolean AS bao_luu
), hs AS (
  SELECT DISTINCT ON (st.id) st.id AS st_id, ps.id AS ps_id, ps.pkg_start AS pkg_start_db
  FROM identity.student st LEFT JOIN lms.person_student ps ON ps.source_id = st.id
  WHERE st.code = (SELECT ma_hs FROM prm0) ORDER BY st.id, ps.created_at
), own AS (
  SELECT ce.id AS ce_id, ce.class_group_id, ce.status, cg.program_code, cg.primary_mentor_id, (ce.created_at >= p.as_of) AS bo_qua
  FROM lms.class_enrollment ce JOIN hs ON hs.ps_id = ce.student_id JOIN lms.class_group cg ON cg.id = ce.class_group_id CROSS JOIN prm0 p
), bo_qua AS (SELECT class_group_id FROM own WHERE bo_qua
), mentor_cu AS (   -- mentor 1-1 cũ (lớp 1-1 không bị bỏ qua): mentor chính của lớp + mentor đã dạy buổi của lớp
  SELECT primary_mentor_id AS pm_id FROM own WHERE NOT bo_qua AND program_code = 'one_to_one' AND primary_mentor_id IS NOT NULL
  UNION SELECT cs.mentor_id FROM lms.class_session cs JOIN own o ON o.class_group_id = cs.class_group_id AND NOT o.bo_qua AND o.program_code = 'one_to_one' WHERE cs.mentor_id IS NOT NULL
), goi AS (SELECT coalesce((SELECT pkg_start_p FROM prm0), (SELECT pkg_start_db FROM hs)) AS pkg_start
), ob AS (   -- buổi OB/demo hoàn thành gần nhất có mentor
  SELECT DISTINCT ON (b.student_id) b.student_id, im.code AS mentor_code,
         extract(isodow FROM b.starts_at AT TIME ZONE 'Asia/Ho_Chi_Minh')::int AS thu_iso,
         (b.starts_at AT TIME ZONE 'Asia/Ho_Chi_Minh')::time AS gio
  FROM scheduling.booking b
  JOIN scheduling.event_type et ON et.id = b.event_type_id
  JOIN identity.mentor im ON im.id = b.mentor_id
  WHERE b.student_id = (SELECT st_id FROM hs) AND b.status::text = 'completed'
    AND et.code IN ('booking-7b8a22fb-4609-4d11-bf31-d2c4f61eab74','booking-e64dcc0e-e773-43e3-bff7-b738fd9a858e')
  ORDER BY b.student_id, b.starts_at DESC
), prm AS (
  SELECT p.*, (SELECT mentor_code FROM ob) AS ob_code,
         CASE WHEN p.thu_p = 0 THEN (SELECT thu_iso FROM ob) ELSE p.thu_p END AS thu_iso,
         CASE WHEN p.gio_p = 'OB' THEN (SELECT gio FROM ob) ELSE p.gio_p::time END AS gio
  FROM prm0 p
), prog AS (
  SELECT program_id FROM lms.class_group WHERE program_code = 'one_to_one' GROUP BY program_id ORDER BY count(*) DESC LIMIT 1
), mentor AS (
  SELECT pm.id AS pm_id, pm.subject_id, coalesce(pm.code, 'id:'||left(pm.id::text, 8)) AS mentor_code, im.id AS im_id,
         (coalesce(pm.class_intake_scope,'') = 'matching_only') AS chi_matching,
         (pm.status <> 'active' OR coalesce(im.is_active, true) = false) AS ngung_nhan,
         (pm.id IN (SELECT pm_id FROM mentor_cu) AND (SELECT bao_luu FROM prm0)) AS la_mentor_cu,
         al.label_code AS nhan_phan_bo, pm.teaching_type,
         EXISTS (SELECT 1 FROM lms.mentor_program_role r WHERE r.mentor_subject_id = pm.subject_id AND r.program_id = (SELECT program_id FROM prog)) AS co_role_1_1
  FROM lms.person_mentor pm
  LEFT JOIN identity.mentor im ON im.code = pm.code
  LEFT JOIN lms.mentor_allocation_assignment al ON al.mentor_id = pm.id
), so_lop AS (
  SELECT cg.primary_mentor_id AS pm_id, count(*) AS n_lop
  FROM lms.class_group cg WHERE cg.program_code = 'one_to_one' AND cg.status = 'active' GROUP BY cg.primary_mentor_id
), ngay AS (
  SELECT d::date AS d FROM prm0, generate_series((now() AT TIME ZONE 'Asia/Ho_Chi_Minh')::date, (now() AT TIME ZONE 'Asia/Ho_Chi_Minh')::date + (SELECT ngay FROM prm0), interval '1 day') g(d)
), occ AS (   -- cửa sổ rảnh cụ thể từng ngày (ngày d = ngày theo múi giờ của window)
  SELECT m.pm_id, m.im_id, m.subject_id, w.program_id,
         ((n.d + w.start_time) AT TIME ZONE w.timezone) AS bd, ((n.d + w.end_time) AT TIME ZONE w.timezone) AS kt, w.start_time AS w_bd, w.end_time AS w_kt, n.d
  FROM ngay n
  JOIN lms.mentor_availability_window w ON w.day_of_week = extract(isodow FROM n.d)::int - 1
  JOIN mentor m ON m.subject_id = w.mentor_subject_id
  WHERE w.status = 'active' AND w.program_id = (SELECT program_id FROM prog)
    AND (w.valid_from IS NULL OR w.valid_from <= n.d) AND (w.valid_to IS NULL OR w.valid_to >= n.d)
    AND NOT EXISTS (SELECT 1 FROM lms.mentor_availability_exception ex
                    WHERE ex.mentor_subject_id = w.mentor_subject_id AND ex.applies_on = n.d AND ex.is_available = false
                      AND (ex.program_id IS NULL OR ex.program_id = w.program_id)
                      AND (ex.start_time IS NULL OR (ex.start_time < w.end_time AND ex.end_time > w.start_time)))
), slot AS (
  SELECT o.pm_id, o.im_id, g.s AS bd
  FROM occ o, prm0 p
  CROSS JOIN LATERAL generate_series(o.bd, o.kt - make_interval(mins => p.phut), interval '30 minutes') g(s)
  WHERE extract(minute FROM g.s AT TIME ZONE 'Asia/Ho_Chi_Minh')::int IN (0, 30)
    AND g.s >= p.t_now + interval '24 hours'
    AND (NOT p.hoc_tap OR (SELECT pkg_start FROM goi) IS NULL OR (((g.s AT TIME ZONE 'Asia/Ho_Chi_Minh')::date - (SELECT pkg_start FROM goi)) >= 0
         AND mod(((g.s AT TIME ZONE 'Asia/Ho_Chi_Minh')::date - (SELECT pkg_start FROM goi)), 28) BETWEEN 21 AND 27))
), hs_buoi AS (   -- buổi của HS: 1-1 (class_session.student_id) + KNS (session_roster), bỏ lớp bị bỏ qua (AS_OF)
  SELECT cs.starts_at, coalesce(cs.ends_at, cs.starts_at + interval '30 minutes') AS ends_at
  FROM lms.class_session cs, prm0 p
  WHERE cs.status = 'scheduled' AND cs.starts_at >= p.t_now - interval '1 day' AND cs.starts_at < p.t_now + make_interval(days => p.ngay + 2)
    AND coalesce(cs.class_group_id::text,'') NOT IN (SELECT class_group_id::text FROM bo_qua)
    AND (cs.student_id = (SELECT ps_id FROM hs)
         OR cs.id IN (SELECT sr.class_session_id FROM lms.session_roster sr WHERE sr.student_id = (SELECT ps_id FROM hs) AND sr.participation_status = 'scheduled'))
), slot_trong AS (
  SELECT s.* FROM slot s, prm0 p
  WHERE NOT EXISTS (SELECT 1 FROM lms.class_session cs
                    WHERE cs.mentor_id = s.pm_id AND cs.status = 'scheduled'
                      AND coalesce(cs.class_group_id::text,'') NOT IN (SELECT class_group_id::text FROM bo_qua)
                      AND cs.starts_at < s.bd + make_interval(mins => p.phut) AND coalesce(cs.ends_at, cs.starts_at + interval '30 minutes') > s.bd
                      AND cs.starts_at >= p.t_now - interval '1 day' AND cs.starts_at < p.t_now + make_interval(days => p.ngay + 2))
    AND NOT EXISTS (SELECT 1 FROM scheduling.mentor_time_off t WHERE t.mentor_id = s.im_id AND t.starts_at < s.bd + make_interval(mins => p.phut) AND t.ends_at > s.bd)
    AND NOT EXISTS (SELECT 1 FROM hs_buoi hb WHERE hb.starts_at < s.bd + make_interval(mins => p.phut) AND hb.ends_at > s.bd)
), cand AS (   -- gộp theo mẫu tuần (thứ + giờ VN) của từng mentor đủ điều kiện
  SELECT m.mentor_code, m.la_mentor_cu, m.nhan_phan_bo, m.teaching_type, coalesce(sl.n_lop, 0) AS n_lop,
         extract(isodow FROM st.bd AT TIME ZONE 'Asia/Ho_Chi_Minh')::int AS thu_iso,
         (st.bd AT TIME ZONE 'Asia/Ho_Chi_Minh')::time AS gio,
         min(st.bd) AS buoi_dau, count(*) AS so_tuan_trong,
         coalesce((m.mentor_code = (SELECT ob_code FROM prm)), false) AS la_mentor_ob
  FROM slot_trong st JOIN mentor m ON m.pm_id = st.pm_id
  LEFT JOIN so_lop sl ON sl.pm_id = m.pm_id
  WHERE NOT m.ngung_nhan AND (m.la_mentor_cu OR (NOT m.chi_matching AND m.co_role_1_1))
  GROUP BY m.mentor_code, m.la_mentor_cu, m.nhan_phan_bo, m.teaching_type, sl.n_lop, 6, 7
), ob_info AS (
  SELECT m.mentor_code, m.chi_matching, m.ngung_nhan FROM mentor m WHERE m.mentor_code = (SELECT ob_code FROM prm) LIMIT 1
)
SELECT 'meta' AS loai, (SELECT count(*) FROM hs WHERE st_id IS NOT NULL) AS n_hs_tim_thay, coalesce((SELECT ob_code FROM prm),'') AS mentor_ob,
       coalesce((SELECT (CASE WHEN chi_matching THEN 'chi_nhan_matching ' ELSE '' END)||(CASE WHEN ngung_nhan THEN 'ngung_nhan' ELSE '' END) FROM ob_info),'') AS ob_loai_ly_do,
       0 AS thu_iso, '' AS gio, 0 AS n_mentor, '' AS mentors, '' AS buoi_dau, false AS co_mentor_ob,
       coalesce((SELECT string_agg(DISTINCT coalesce(pm.code,'id:'||left(pm.id::text,8)), ';') FROM lms.person_mentor pm WHERE pm.id IN (SELECT pm_id FROM mentor_cu)),'') AS mentor_cu,
       false AS co_mentor_cu, coalesce(to_char((SELECT pkg_start FROM goi),'YYYY-MM-DD'),'') AS pkg_start, (SELECT count(*) FROM own WHERE bo_qua)::int AS n_ghi_danh_bo_qua
UNION ALL
SELECT 'slot', 0, '', '', c.thu_iso, to_char(c.gio,'HH24:MI'), count(*)::int,
       array_to_string((array_agg(c.mentor_code ORDER BY c.la_mentor_cu DESC, c.la_mentor_ob DESC, c.n_lop, c.mentor_code))[1:{{TOP_N}}], ';'),
       to_char(min(c.buoi_dau) AT TIME ZONE 'Asia/Ho_Chi_Minh','YYYY-MM-DD"T"HH24:MI'), bool_or(c.la_mentor_ob),
       '', bool_or(c.la_mentor_cu), '', 0
FROM cand c GROUP BY c.thu_iso, c.gio
ORDER BY 1, 5, 6;
