-- 02_mentor_1_1_ranh.sql.tpl | CHỈ SELECT | MÃ HS + khung PH chọn -> khung mentor 1-1 rảnh + ca a/b/c. Giờ VN. Không lấy tên/SĐT/email (chỉ mã mentor MT-xxxxxx).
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
-- Tham số: MA_HS | THU_ISO (1=T2..7=CN; 0 = lấy thứ của buổi OB gần nhất) | GIO ('HH:MM' hoặc 'OB' = giờ buổi OB gần nhất) | PHUT (30) | GIO_SOM/GIO_MUON (khung trường, GIẢ ĐỊNH) | NGAY (số ngày xét, 14)
WITH prm0 AS (
  SELECT '{{MA_HS}}'::text AS ma_hs, {{THU_ISO}}::int AS thu_p, '{{GIO}}'::text AS gio_p, {{PHUT}}::int AS phut,
         '{{GIO_SOM}}'::time AS gio_som, '{{GIO_MUON}}'::time AS gio_muon, {{NGAY}}::int AS ngay, now() AS t_now
), hs AS (
  SELECT DISTINCT ON (st.id) st.id AS st_id, ps.id AS ps_id
  FROM identity.student st LEFT JOIN lms.person_student ps ON ps.source_id = st.id
  WHERE st.code = (SELECT ma_hs FROM prm0) ORDER BY st.id, ps.created_at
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
), slot_trong AS (
  SELECT s.* FROM slot s, prm0 p
  WHERE NOT EXISTS (SELECT 1 FROM lms.class_session cs
                    WHERE cs.mentor_id = s.pm_id AND cs.status = 'scheduled'
                      AND cs.starts_at < s.bd + make_interval(mins => p.phut) AND coalesce(cs.ends_at, cs.starts_at + interval '30 minutes') > s.bd
                      AND cs.starts_at >= p.t_now - interval '1 day' AND cs.starts_at < p.t_now + make_interval(days => p.ngay + 2))
    AND NOT EXISTS (SELECT 1 FROM scheduling.mentor_time_off t WHERE t.mentor_id = s.im_id AND t.starts_at < s.bd + make_interval(mins => p.phut) AND t.ends_at > s.bd)
    AND NOT EXISTS (SELECT 1 FROM lms.class_session hb WHERE hb.student_id = (SELECT ps_id FROM hs) AND hb.status = 'scheduled'
                    AND hb.starts_at < s.bd + make_interval(mins => p.phut) AND coalesce(hb.ends_at, hb.starts_at + interval '30 minutes') > s.bd)
), cand AS (   -- gộp theo mẫu tuần (thứ + giờ VN) của từng mentor đủ điều kiện
  SELECT m.mentor_code, m.nhan_phan_bo, m.teaching_type, coalesce(sl.n_lop, 0) AS n_lop,
         extract(isodow FROM st.bd AT TIME ZONE 'Asia/Ho_Chi_Minh')::int AS thu_iso,
         (st.bd AT TIME ZONE 'Asia/Ho_Chi_Minh')::time AS gio,
         min(st.bd) AS buoi_dau, count(*) AS so_tuan_trong,
         coalesce((m.mentor_code = (SELECT ob_code FROM prm)), false) AS la_mentor_ob
  FROM slot_trong st JOIN mentor m ON m.pm_id = st.pm_id
  LEFT JOIN so_lop sl ON sl.pm_id = m.pm_id
  WHERE NOT m.chi_matching AND NOT m.ngung_nhan AND m.co_role_1_1
  GROUP BY m.mentor_code, m.nhan_phan_bo, m.teaching_type, sl.n_lop, 5, 6
), tong AS (
  SELECT bool_or(thu_iso = (SELECT thu_iso FROM prm) AND gio = (SELECT gio FROM prm) AND la_mentor_ob) AS ob_dung_gio,
         bool_or(la_mentor_ob AND NOT (thu_iso = (SELECT thu_iso FROM prm) AND gio = (SELECT gio FROM prm))) AS ob_con_gio_khac,
         bool_or(thu_iso = (SELECT thu_iso FROM prm) AND gio = (SELECT gio FROM prm) AND NOT la_mentor_ob) AS khac_dung_gio
  FROM cand
), ob_info AS (
  SELECT m.mentor_code, m.chi_matching, m.ngung_nhan FROM mentor m WHERE m.mentor_code = (SELECT ob_code FROM prm) LIMIT 1
), xep AS (
  SELECT c.*,
         CASE WHEN c.thu_iso = (SELECT thu_iso FROM prm) AND c.gio = (SELECT gio FROM prm) THEN 'dung_gio_ph'
              WHEN c.la_mentor_ob THEN 'mentor_ob_khung_khac' ELSE 'gan_gio_ph' END AS loai,
         abs(c.thu_iso - (SELECT thu_iso FROM prm)) * 1440 + abs(extract(epoch FROM (c.gio - (SELECT gio FROM prm)))/60) AS khoang_cach_phut
  FROM cand c
), top AS (
  SELECT x.*, row_number() OVER (PARTITION BY x.loai ORDER BY CASE WHEN x.loai = 'dung_gio_ph' THEN 0 ELSE x.khoang_cach_phut END, x.la_mentor_ob DESC, x.n_lop, x.mentor_code) AS rn
  FROM xep x
)
SELECT (SELECT ma_hs FROM prm) AS ma_hs,
       ('PH chon: '||(ARRAY['T2','T3','T4','T5','T6','T7','CN'])[(SELECT thu_iso FROM prm)]||' '||to_char((SELECT gio FROM prm),'HH24:MI')) AS khung_ph,
       coalesce((SELECT ob_code FROM prm),'(khong co mentor OB)') AS mentor_ob,
       CASE WHEN (SELECT gio FROM prm) < (SELECT gio_som FROM prm) OR (SELECT gio FROM prm) > (SELECT gio_muon FROM prm) THEN 'b: gio PH chon som/muon qua (STT 49, P06)'
            WHEN coalesce((SELECT ob_dung_gio FROM tong), false) THEN 'xep luon: mentor OB ranh dung gio (khong deal)'
            WHEN (SELECT ob_code FROM prm) IS NOT NULL AND coalesce((SELECT ob_con_gio_khac FROM tong), false) THEN 'a: mentor OB/demo ban dung gio, con khung khac (STT 34)'
            WHEN coalesce((SELECT khac_dung_gio FROM tong), false) THEN 'xep luon: mentor khac ranh dung gio (khong deal)'
            ELSE 'c: khong mentor nao trong dung gio PH chon (STT 56)' END AS ca_deal,
       coalesce((SELECT 'OB: '||(CASE WHEN chi_matching THEN 'Chi nhan Matching (loai) ' ELSE '' END)||(CASE WHEN ngung_nhan THEN 'ngung nhan/khong active (loai)' ELSE 'hop le' END) FROM ob_info), '') AS mentor_ob_hop_le,
       (SELECT count(DISTINCT mentor_code) FROM cand WHERE thu_iso = (SELECT thu_iso FROM prm) AND gio = (SELECT gio FROM prm)) AS n_mentor_dung_gio,
       t.loai, t.mentor_code, t.la_mentor_ob, (ARRAY['T2','T3','T4','T5','T6','T7','CN'])[t.thu_iso] AS thu, to_char(t.gio,'HH24:MI') AS gio,
       (SELECT count(DISTINCT m2.mentor_code) FROM slot_trong st2 JOIN mentor m2 ON m2.pm_id = st2.pm_id WHERE NOT m2.chi_matching AND NOT m2.ngung_nhan
          AND extract(isodow FROM st2.bd AT TIME ZONE 'Asia/Ho_Chi_Minh')::int = (SELECT thu_iso FROM prm) AND (st2.bd AT TIME ZONE 'Asia/Ho_Chi_Minh')::time = (SELECT gio FROM prm)) AS n_dung_gio_truoc_loc_role,
       t.teaching_type, t.n_lop, t.nhan_phan_bo, to_char(t.buoi_dau AT TIME ZONE 'Asia/Ho_Chi_Minh','DD/MM HH24:MI') AS buoi_dau_24h, t.so_tuan_trong
FROM (SELECT 1) one LEFT JOIN top t ON t.rn <= 6
ORDER BY t.loai, t.rn;
