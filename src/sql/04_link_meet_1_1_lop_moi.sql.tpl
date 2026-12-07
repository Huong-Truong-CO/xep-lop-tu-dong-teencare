-- 04_link_meet_1_1_lop_moi.sql.tpl | CHỈ SELECT | đọc lại link Meet buổi 1-1 ĐẦU TIÊN của lớp 1-1 vừa tạo (rule STT 72, CO chốt 07/12 16:22).
-- Chỉ dùng khi kết quả thao tác «Xếp lớp» (STT 33) không trả kèm link. Không lấy tên/SĐT/email; cột tường minh.
-- Tham số: MA_HS | CLASS_GROUP_ID (uuid lớp 1-1 vừa tạo, lấy từ kết quả tạo lớp; '' = lớp 1-1 active ghi danh mới nhất của HS)
WITH prm AS (
  SELECT '{{MA_HS}}'::text AS ma_hs, nullif('{{CLASS_GROUP_ID}}','')::uuid AS cg_p, now() AS t_now
), hs AS (
  SELECT DISTINCT ON (st.id) ps.id AS ps_id
  FROM identity.student st JOIN lms.person_student ps ON ps.source_id = st.id
  WHERE st.code = (SELECT ma_hs FROM prm) ORDER BY st.id, ps.created_at
), lop AS (
  SELECT cg.id AS cg_id, cg.display_name
  FROM lms.class_enrollment ce JOIN hs ON hs.ps_id = ce.student_id
  JOIN lms.class_group cg ON cg.id = ce.class_group_id AND cg.program_code = 'one_to_one' AND cg.status = 'active'
  CROSS JOIN prm
  WHERE ce.status = 'active' AND (prm.cg_p IS NULL OR cg.id = prm.cg_p)
  ORDER BY ce.created_at DESC LIMIT 1
)
SELECT lop.display_name AS lop,
       extract(isodow FROM cs.starts_at AT TIME ZONE 'Asia/Ho_Chi_Minh')::int AS thu_iso,
       to_char(cs.starts_at AT TIME ZONE 'Asia/Ho_Chi_Minh','YYYY-MM-DD') AS ngay,
       to_char(cs.starts_at AT TIME ZONE 'Asia/Ho_Chi_Minh','HH24:MI') AS gio_bat_dau,
       to_char(cs.ends_at AT TIME ZONE 'Asia/Ho_Chi_Minh','HH24:MI') AS gio_ket_thuc,
       coalesce(cs.meeting_url, '') AS link_meet
FROM lop JOIN lms.class_session cs ON cs.class_group_id = lop.cg_id, prm
WHERE cs.status = 'scheduled' AND cs.starts_at >= prm.t_now
ORDER BY cs.starts_at LIMIT 1;
