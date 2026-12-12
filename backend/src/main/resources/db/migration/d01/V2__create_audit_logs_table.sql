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