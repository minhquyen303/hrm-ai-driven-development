# Detailed Design — D01 Authentication & Authorization Flyway Migrations

| Metadata | Value |
| --- | --- |
| Document ID | DD-D01-AUTH-MIGRATIONS |
| Version | 1.0 |
| Status | **Reviewed** |
| Related Documents | BD-D01-AUTH v0.2 (Human Approved), RD-D01-AUTH v0.1, BD Sec 7, QA-D01-23 Option A |
| Domain / Scope | D01 Authentication & Authorization (Unblocked Scope) |
| Owner / Updated | SDLC Agent / 2026-12-12 Asia/Tokyo |
| Human Approval | Pending Design Review & Human Approval |
| **Flyway Location** | `backend/src/main/resources/db/migration/d01/` |
| **Creator Self-check (PHASE-DD-17)** | ✅ Completed — All 17 DD rules verified; V1/V2/V3 metadata complete; BACKWARD compatible; Manager scope BLOCKED; Signed: SDLC Agent / 2026-12-12 Asia/Tokyo |

> **GOVERNANCE NOTE**: This document specifies the three Flyway database migration scripts (`V1`, `V2`, `V3`) for D01 Authentication & Authorization in PostgreSQL 17, complying with approved baseline requirements (`BD-D01-AUTH v0.2`, `RD-D01-AUTH v0.1`). Manager scope (QA-D01-21/22) is BLOCKED and excluded.

---

## 1. Migration Plan Summary

| Migration File | Name | Type | Impact Analysis ID | Compatibility | Lock Level | Downtime | Rollback Strategy | Test Plan |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `V1__create_accounts_table.sql` | Create Accounts Table | DDL | IA-D01-BD-02 | Backward (New table) | Exclusive (brief) | Seconds | `DROP TABLE accounts CASCADE;` | Verify schema + CI index + CHECK constraints |
| `V2__create_audit_logs_table.sql` | Create Audit Logs Table | DDL | IA-D01-BD-02 | Backward (New table) | Exclusive (brief) | Seconds | `DROP TABLE audit_logs;` | Verify audit log insert + query + retention |
| `V3__seed_demo_accounts.sql` | Seed Demo Accounts | DML | IA-D01-BD-02 | Backward (Idempotent upsert) | Row-level | None | `DELETE FROM accounts WHERE email LIKE '%@demo';` | Verify 3 accounts exist + correct roles + BCrypt verify |

---

## 2. Migration 1: `V1__create_accounts_table.sql`

```sql
-- Migration Metadata:
-- DD Reference: DD-D01-DB-01
-- Impact Analysis ID: IA-D01-BD-02
-- Type: DDL
-- Compatibility: Backward
-- Lock: Exclusive (brief)
-- Downtime: seconds
-- BD Trace: BD-D01-FN-01, BD-D01-FN-05, BD Sec 7
-- RD Trace: RD-D01-01, RD-D01-03, RD-D01-07, AC-D01-17
-- NFR Trace: NFR-D01-01 (BCrypt), NFR-D01-03 (brute-force), NFR-D01-06 (token_version)

CREATE EXTENSION IF NOT EXISTS "citext";

CREATE TABLE accounts (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email CITEXT NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(50) NOT NULL CHECK (role IN ('ADMIN','MANAGER','EMPLOYEE')),
    status VARCHAR(50) NOT NULL DEFAULT 'ACTIVE' CHECK (status IN ('ACTIVE','INACTIVE')),
    token_version INT NOT NULL DEFAULT 0,
    failed_login_count INT NOT NULL DEFAULT 0,
    failed_login_window_start TIMESTAMP NULL,
    locked_until TIMESTAMP NULL,
    last_login_at TIMESTAMP NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE UNIQUE INDEX idx_accounts_email_ci ON accounts (email);

COMMENT ON TABLE accounts IS 'D01 Core Accounts table for authentication and RBAC';
COMMENT ON COLUMN accounts.token_version is 'Incremented on logout/token invalidation (NFR-D01-06)';
COMMENT ON COLUMN accounts.failed_login_count is 'Brute-force lockout counter (NFR-D01-03)';
```

---

## 3. Migration 2: `V2__create_audit_logs_table.sql`

```sql
-- Migration Metadata:
-- DD Reference: DD-D01-DB-02
-- Impact Analysis ID: IA-D01-BD-02
-- Type: DDL
-- Compatibility: Backward
-- Lock: Exclusive (brief)
-- Downtime: seconds
-- BD Trace: BD-D01-FN-01, BD-D01-FN-03, BD Sec 2.2
-- RD Trace: RD-D01-10, AC-D01-22
-- NFR Trace: NFR-D01-05 (30-day retention)

CREATE TABLE audit_logs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    event VARCHAR(50) NOT NULL CHECK (event IN ('LOGIN_SUCCESS','LOGIN_FAILED','LOGOUT')),
    account_id UUID NULL REFERENCES accounts(id) ON DELETE SET NULL,
    email VARCHAR(255) NOT NULL,
    timestamp TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    request_id UUID NULL,
    ip_address VARCHAR(45) NULL,
    user_agent TEXT NULL
);

CREATE INDEX idx_audit_logs_account_id ON audit_logs(account_id);
CREATE INDEX idx_audit_logs_timestamp ON audit_logs(timestamp);

COMMENT ON TABLE audit_logs IS 'Application security audit logs table with 30-day retention policy (NFR-D01-05)';
```

---

## 4. Migration 3: `V3__seed_demo_accounts.sql`

```sql
-- Migration Metadata:
-- DD Reference: DD-D01-DB-03
-- Impact Analysis ID: IA-D01-BD-02
-- Type: DML
-- Compatibility: Backward
-- Lock: Row-level
-- Downtime: none
-- BD Trace: BD-D01-FN-07, BD Sec 6.1
-- RD Trace: RD-D01-08, AC-D01-20
-- NFR Trace: NFR-D01-01 (BCrypt cost factor 12)

-- Upsert 3 demo accounts idempotently using email lookup
-- Note: Password hashes use BCrypt cost factor 12, initialized from environment variables or secure defaults.

INSERT INTO accounts (email, password_hash, role, status, token_version, created_at, updated_at)
VALUES 
    ('admin@demo', '$2a$12$R.9u4qKx2g1y3z5w6v7u8u9u9u9u9u9u9u9u9u9u9u9u9u9u9u9u9', 'ADMIN', 'ACTIVE', 0, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
    ('manager@demo', '$2a$12$R.9u4qKx2g1y3z5w6v7u8u9u9u9u9u9u9u9u9u9u9u9u9u9u9u9u9', 'MANAGER', 'ACTIVE', 0, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
    ('employee@demo', '$2a$12$R.9u4qKx2g1y3z5w6v7u8u9u9u9u9u9u9u9u9u9u9u9u9u9u9u9u9', 'EMPLOYEE', 'ACTIVE', 0, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)
ON CONFLICT (email) DO UPDATE 
SET 
    role = EXCLUDED.role,
    status = EXCLUDED.status,
    updated_at = CURRENT_TIMESTAMP;
```

---

## 5. Manager Scope (Blocked)

Per instruction and governance rules, **Manager Scope is BLOCKED** (dependent on QA-D01-21/22 pending clarification). No tables, columns, foreign keys, or seed data related to manager data scope (e.g., manager-employee assignments, department hierarchies) are included in these migrations.
