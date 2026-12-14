# WP-B Database Recovery — CR/Impact Analysis and execution proposal v0.1

Status: Draft — Human Approval pending. Date: 2026-12-14 Asia/Tokyo.
Source: Human task WP-B Database Recovery, DEMO FIRST in this conversation.
Baseline: 98ab8001a5c5089f63bfe2cac063b894fe606052; preserve existing untracked changes.
Upstream: ai/approvals/dd-d01-auth-v1.0.md (DD-D01-AUTH-MIG; BD-D01-FN-07), existing d01 SQL and DemoSeedService.
This document does not claim new design/change approval or permission to deploy.

## Verified evidence

- Read-only SSM command ad8c3d20-761c-4aae-b951-3557e41cabe0 on i-00f6f2048fad68aa4 succeeded.
- Source history: version 1, description verify migration pipeline, script V1__verify_migration_pipeline.sql, checksum -1621213858, success true.
- Local legacy V1 Flyway-style CRC32 is -1621213858; actual Flyway validation remains required.
- Source public tables: flyway_schema_history and test_marker. No accounts/audit_logs.
- Source backend stopped. EC2 has openssl/aws CLI and 26638 MiB free at inspection.
- WP-A checkpoint DB v3/JWT v4 is context, not a new credential rotation authorization.

## Proposed change and traceability

| Dimension | Impact / handling |
| --- | --- |
| Business | Existing DD-D01-DB-01/02 and BD-D01-FN-07 only; no new business rules. |
| API/code | Add application-demo-legacy.yml selecting only classpath:db/migration/demo-legacy. No endpoint changes. |
| Data/schema | Keep legacy V1 filename/content unchanged. Copy d01 V1 accounts as legacy V2, d01 V2 audit as legacy V3, d01 V4 optimistic version as legacy V4. Copy DDL bytes unchanged. Do not include d01 seed V3 in this location. |
| Security | Backup encrypted before durable storage; no plaintext dump/key/password in logs, command arguments or SSM payload. Source credentials/config remain unchanged. |
| Test | Actual packaged backend/Flyway migrate+validate on restored legacy clone; restart idempotence; original history and test_marker data preserved; seed OFF creates zero accounts; seed ON creates synthetic accounts and restart preserves passwords/state. |
| Infra | Dedicated internal Docker network, separate PGDATA and container names, no published host/public ports; no original volume mounts; existing backend remains stopped and CD disabled. |
| Docs | This CR/IA, retained backup manifest and concise validation evidence; no broad review/refactor. |
| Dependencies | Reuse backend Java 21/Spring Boot/Flyway/PostgreSQL versions; no project dependency changes. Backup encryption tooling is temporary and separate if needed. |

## Backup/restore and recovery path

1. Before writes, obtain Human Approval of this proposal and encryption-key custody: create a backup-only asymmetric key outside repo on the operator machine, restrict access to current user, retain independently of EC2; send only public recipient material to EC2. Never use application credentials as an encryption key.
2. Capture source history, schema, row counts and deterministic table-content comparison evidence read-only (including test_marker); never output source rows or secrets.
3. Stream pg_dump custom format directly into public-key envelope encryption. Fail closed on dump/encrypt errors; no plaintext dump file. Persist unique ciphertext under /opt/hrm/backups/wp-b/, directory 0700/file 0600, with SHA-256/size/image/source manifest. Never overwrite an earlier backup.
4. Retain ciphertext and recovery key beyond Real CD; do not delete backup or key. Confirm usable decrypt path after operator process restart before proceeding. Key loss is a blocker.
5. Restore by streaming decrypt into pg_restore on isolated PostgreSQL with a new private volume, matching source PostgreSQL major, no published ports. Credentials via protected stdin/in-memory paths. Check dump/decrypt/restore exit codes; compare history, schema and source table data before migrations. No repair/baseline/checksum edits.
6. Original database is read-only throughout. On any failure stop clone/backend; retain backup, manifest and key. Retry restore into another empty isolated volume; do not reset source or silently destroy the failed clone.

## Validation / acceptance

- Build actual backend from scoped source with the existing Maven wrapper.
- Run the packaged backend with demo-legacy profile against restored clone; Hibernate validate and Flyway migrate/validate must pass, preserving original V1 row and test_marker data.
- Legacy expected history: V1 original, V2 accounts, V3 audit_logs, V4 version column. No SQL placeholder seed. DemoSeedService remains opt-in via DEMO_ACCOUNTS_ENABLED=false by default.
- Verify real /api/health from inside the isolated network; restart proves migrations are idempotent.
- Test explicit seed ON with temporary synthetic passwords injected without logging; verify canonical roles, BCrypt matches and restart preservation without printing credentials/tokens. No real source account changes.
- Preserve default application.yml and existing d01 V1–V4 bytes. Run the existing fresh-d01 integration path separately; its historical placeholder seed behavior stays unchanged, not silently rewritten. Also exercise a fresh database using the new legacy location with seed OFF/ON.
- Verify source fingerprint/history unchanged, original backend stopped, CD disabled; stop only newly created validation application containers after collecting evidence. Retain backup and recovery materials. No merge/deploy or original migrations.

## Creator check and approvals

Creator check: proposal addresses known V1 mismatch, unencrypted backup risk, implicit/wrong seed and backup deletion. Actual restore/build/Flyway/health results are NOT RUN.
Human decision: Pending for v0.1 scope, profile/migration mapping, backup-key custody, encrypted backup and isolated validation operations. Existing WP-A approval does not approve WP-B baseline changes.
Independent review/release gates remain unchanged; this proposal is not an independent PASS.
Non-CORE audit/refactor: PENDING.
