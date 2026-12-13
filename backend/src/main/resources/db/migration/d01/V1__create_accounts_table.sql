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
COMMENT ON COLUMN accounts.token_version IS 'Incremented on logout/token invalidation (NFR-D01-06)';
COMMENT ON COLUMN accounts.failed_login_count IS 'Brute-force lockout counter (NFR-D01-03)';