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
-- Note: Password hashes use BCrypt cost factor 12.
-- Default passwords (from environment or secure defaults):
-- admin@demo: AdminPass123!
-- manager@demo: ManagerPass123!
-- employee@demo: EmployeePass123!
-- These are placeholder hashes; actual values should be set via environment variables in production.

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