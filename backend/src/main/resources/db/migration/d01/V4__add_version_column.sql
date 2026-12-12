-- Add version column for optimistic locking (separate from token_version)
ALTER TABLE accounts ADD COLUMN version INTEGER NOT NULL DEFAULT 0;