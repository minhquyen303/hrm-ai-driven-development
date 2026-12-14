# WP-B Database Recovery ? execution evidence

Date: 2026-12-14 Asia/Tokyo. Result: **READY for required Code/Review/Human gates; not release approval**.
Input: [approved proposal v0.1](../reviews/wp-b-database-recovery-proposal-v0.1.md), [Human Approval](../approvals/wp-b-database-recovery-v0.1.md). Baseline: 98ab8001a5c5089f63bfe2cac063b894fe606052.

## Backup and restore ? PASS

- Encrypted source archive: `/opt/hrm/backups/wp-b/wpb-20261214-01/source.pgdump.cms` on EC2 i-00f6f2048fad68aa4; directory 0700/file 0600. Local retained ciphertext/manifest/key directory: `C:/Users/minhq/AppData/Local/HRM-Recovery/WP-B/wpb-20261214-01` (operator-only Windows ACL).
- SHA-256: `afe91ae2cd9c13b76c25b6b2c9907604c85e31d255d6d95f798ba8b0ac653f54`; encrypted bytes: 5304. Encryption: CMS RSA3072/AES256-CBC. Only public recipient certificate sent to EC2. No plaintext dump/private key file, password arguments or secret-bearing SSM payload.
- Private recipient key is DPAPI-protected for the operator Windows account, outside repo and independently of EC2. New-process key recovery, ciphertext verification and in-memory decryption/restore PASS. Preserve operator account/profile and key; retain all backups and recovery material beyond Real CD. No automatic deletion.
- Restored into PostgreSQL 17.12 on internal Docker network `hrm-wpb-net-20261214-01`, separate volume `hrm-wpb-data-20261214-01`, no published ports. Restored source table counts/content digests and column schema fingerprints matched, including the original V1 history row and test_marker.
- Backup commands: 915fee65-0169-4612-9a1a-9f96d65b1acb; ciphertext transfer 2f8a2ec9-43d8-4db6-8fbe-057695059d77. Full retained nonsecret manifests and recovery instructions are in the directory above.

## Migration implementation ? PASS

- Added `backend/src/main/resources/application-demo-legacy.yml`: explicit opt-in profile, isolated migration location, baseline disabled, clean disabled, validate-on-migrate enabled.
- Added `db/migration/demo-legacy/`: original skeleton V1 unchanged; d01 accounts V1 copied as V2; d01 audit V2 copied as V3; d01 optimistic-version V4 copied as V4. All four copies are byte-identical to their source SQL; no checksum rewriting.
- Actual Flyway migration/validation preserved original V1 checksum **-1621213858**, full V1 row and test_marker data. Clone history now V1?V4; source history remains original V1.
- Legacy SQL contains no placeholder seed. Existing DemoSeedService remains opt-in; OFF leaves accounts/audit empty, ON creates three synthetic canonical roles with valid BCrypt(12). Restart with different configured seed passwords preserved original account hashes and all account state.
- Default application.yml, d01 V1?V4 and project dependencies unchanged; historical fresh-d01 placeholder migration behavior preserved exactly as approved, not silently altered.
- Added LegacyMigrationIT; opt-in via SPRING_PROFILES_ACTIVE=demo-legacy prevents interference with the default fresh suite. Trace: DD-D01-DB-01/02, DD-D01-AUTH-MIG, BD-D01-FN-07.

## Actual validation ? PASS

- Existing Maven wrapper `mvnw.cmd -B -ntp verify`: packaged backend build and 10 unit tests PASS.
- Isolated Maven/Java21 integration: restored legacy 2 tests, fresh legacy 2 tests, fresh d01 4 existing PostgresHealthIT tests; zero failures/errors/skips. Actual Flyway migrate/validate and Hibernate schema validation PASS.
- Real packaged backend `/api/health` returned UP on restored clone (seed OFF, ON, restart), fresh legacy and fresh d01. No app/DB port published.
- BCrypt verification used the backend's existing crypto and spring-jcl jars with passwords/hashes only over protected stdin. Harness waits for seed transaction completion separately from HTTP health. No production source-code workaround or added project dependencies.
- Final read-only source check command 61823853-7dd9-4387-9970-1bb5c02c1001: source fingerprints/history unchanged, original backend stopped. GitHub CD state disabled_manually. No IAM/credentials changes, source repair/baseline/migration, merge or deploy.
- All newly created WP-B validation containers stopped; isolated volumes retained. Temporary plaintext env files removed; encrypted backup/key/manifest retained. Protected nonsecret test logs and validation.json retained locally. git diff --check PASS; existing d01/config/infra/workflows unchanged.

Required independent Code Review/Human Approval and release gates remain pending; this execution record does not self-approve them. Non-CORE review/audit/refactor is PENDING.
