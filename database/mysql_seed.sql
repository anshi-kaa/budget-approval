-- ============================================================
-- Seed data — REAL NAMES, but still for local/testing setup.
--
-- IMPORTANT: All three accounts below share the SAME password
-- ('11223344') for now, hashed with bcrypt. This is fine to
-- get the app running end-to-end, but before this goes live
-- for actual daily use at the plant, each person should be
-- given their own unique password — sharing one password
-- across accounts means if it ever leaks, all three accounts
-- are compromised at once, not just one.
--
-- To generate a bcrypt hash for a different password (Python):
--   import bcrypt
--   bcrypt.hashpw(b"new_password", bcrypt.gensalt())
--
-- NOTE ON ROLES:
-- Only 3 roles — Authority 2 and Unit Head are the same
-- person, so Pradeep Tyagi is stored as role UNIT_HEAD
-- (there's no separate AUTH2 role).
-- ============================================================

INSERT INTO users (full_name, email, password_hash, role) VALUES
('Vishal Gupta', 'vishalgupta@test.local', '$2b$12$DkBipFddP/FkyajgBSL5r.sNPYlZozV5Cax1BNkQGeIFPe3gyvhG2', 'INITIATOR'),
('Naveen Bansal', 'naveenbansal@test.local', '$2b$12$DkBipFddP/FkyajgBSL5r.sNPYlZozV5Cax1BNkQGeIFPe3gyvhG2', 'AUTH1'),
('Pradeep Tyagi', 'pradeeptyagi@test.local', '$2b$12$DkBipFddP/FkyajgBSL5r.sNPYlZozV5Cax1BNkQGeIFPe3gyvhG2', 'UNIT_HEAD');

-- Annual budget for testing — replace with the real figure
-- the Unit Head confirms before this goes live.
INSERT INTO annual_budget (fiscal_year, allocated_amount, set_by)
VALUES ('FY2026-27', 8500000.00, 3);

-- Sample entries sitting at each stage, so the frontend has
-- something to render immediately for every role/view.
-- auth2_id below points to Pradeep Tyagi (id 3), since he
-- performs the final sign-off as Unit Head.

INSERT INTO entries (pr_no, entry_date, cost, budget, remarks, status, initiator_id, initiator_signed_at)
VALUES ('PR-1001', '2026-07-20', 45000.00, 50000.00, 'Routine maintenance purchase', 'PENDING_AUTH1', 1, NOW());

INSERT INTO entries (pr_no, entry_date, cost, budget, remarks, status, initiator_id, initiator_signed_at, auth1_id, auth1_signed_at)
VALUES ('PR-1002', '2026-07-21', 120000.00, 150000.00, 'Spare parts for CBG plant', 'PENDING_AUTH2', 1, NOW(), 2, NOW());

INSERT INTO entries (pr_no, entry_date, cost, budget, remarks, status, initiator_id, initiator_signed_at, auth1_id, auth1_signed_at, auth2_id, auth2_signed_at)
VALUES ('PR-1003', '2026-07-18', 30000.00, 30000.00, 'Lab equipment calibration', 'COMPLETED', 1, NOW(), 2, NOW(), 3, NOW());
