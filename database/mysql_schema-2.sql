-- ============================================================
-- Approval Register — Complete Database Schema (MySQL)
-- DCM Shriram, Sugar & Distillery Unit, Hariawan
-- ============================================================

SET NAMES utf8mb4;

-- ---------------------------------------------------
-- USERS
-- One account per person. No shared logins — this is
-- required for the audit trail to mean anything.
-- ---------------------------------------------------
CREATE TABLE users (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    full_name       VARCHAR(150) NOT NULL,
    email           VARCHAR(150) NOT NULL UNIQUE,
    password_hash   VARCHAR(255) NOT NULL,          -- bcrypt hash, NEVER plain text
    role            ENUM('INITIATOR', 'AUTH1', 'UNIT_HEAD') NOT NULL,
    is_active       TINYINT(1) NOT NULL DEFAULT 1,  -- 0 = disabled account, kept for history
    created_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ---------------------------------------------------
-- ANNUAL_BUDGET
-- Stores the allocated budget per fiscal year. "Used" and
-- "Remaining" are NOT stored here — they're calculated from
-- the entries table at query time (see explanation below).
-- ---------------------------------------------------
CREATE TABLE annual_budget (
    id                  INT AUTO_INCREMENT PRIMARY KEY,
    fiscal_year         VARCHAR(20) NOT NULL UNIQUE,   -- e.g. 'FY2026-27'
    allocated_amount    DECIMAL(14,2) NOT NULL,         -- e.g. 8500000.00 for ₹85,00,000
    set_by              INT,                             -- who entered/updated this (Unit Head)
    created_at          TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at          TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (set_by) REFERENCES users(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ---------------------------------------------------
-- ENTRIES
-- One row = one register entry moving through the
-- Initiator -> Authority 1 -> Authority 2 chain.
-- ---------------------------------------------------
CREATE TABLE entries (
    id                  INT AUTO_INCREMENT PRIMARY KEY,   -- this is your "sr no", system-assigned
    pr_no               VARCHAR(50) NOT NULL,             -- manually entered by Initiator
    entry_date          DATE NOT NULL,
    cost                DECIMAL(14,2) NOT NULL,
    budget              DECIMAL(14,2) NOT NULL,
    remarks             TEXT,

    status              ENUM('DRAFT', 'PENDING_AUTH1', 'PENDING_AUTH2', 'COMPLETED', 'REJECTED')
                         NOT NULL DEFAULT 'DRAFT',

    -- Initiator signature
    initiator_id        INT NOT NULL,
    initiator_signed_at TIMESTAMP NULL,

    -- Authority 1 signature
    auth1_id            INT NULL,
    auth1_signed_at     TIMESTAMP NULL,
    auth1_remark        TEXT,      -- required if this stage rejects

    -- Authority 2 signature
    auth2_id            INT NULL,
    auth2_signed_at     TIMESTAMP NULL,
    auth2_remark        TEXT,      -- required if this stage rejects

    created_at          TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at          TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,

    FOREIGN KEY (initiator_id) REFERENCES users(id),
    FOREIGN KEY (auth1_id) REFERENCES users(id),
    FOREIGN KEY (auth2_id) REFERENCES users(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ---------------------------------------------------
-- AUDIT LOG
-- Append-only. No UPDATE or DELETE should ever be run
-- against this table — only INSERT. This is what makes
-- the digital signature meaningful: a permanent record
-- of who did what, and when.
-- ---------------------------------------------------
CREATE TABLE audit_log (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    entry_id    INT NULL,     -- NULL for login events, not tied to an entry
    user_id     INT NULL,
    action      VARCHAR(50) NOT NULL,   -- e.g. 'LOGIN_SUCCESS','LOGIN_FAILED','SUBMIT','APPROVE_AUTH1','REJECT_AUTH1','APPROVE_AUTH2','REJECT_AUTH2'
    details     TEXT,                    -- optional free-text context (e.g. rejection reason)
    created_at  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (entry_id) REFERENCES entries(id),
    FOREIGN KEY (user_id) REFERENCES users(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ---------------------------------------------------
-- Helpful indexes — these tables will be queried by
-- status and by role constantly, so index them.
-- ---------------------------------------------------
CREATE INDEX idx_entries_status ON entries(status);
CREATE INDEX idx_entries_initiator ON entries(initiator_id);
CREATE INDEX idx_audit_entry ON audit_log(entry_id);
CREATE INDEX idx_audit_user ON audit_log(user_id);
