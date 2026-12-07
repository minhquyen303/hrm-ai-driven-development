# Database Rules — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | GLOBAL-DB |
| Version | 1.0 |
| Status | **Approved — In AI Review** |
| Related Documents | `ai/rules/README.md`, `ai/rules/global/project-rules.md`, `ai/rules/global/architecture-rules.md`, `ai/rules/global/security-rules.md`, `ai/rules/phases/dd-rules.md`, `ai/rules/phases/coding-rules.md`, `ai/templates/migration-template.md`, `ai/context/architecture.md §7` |

---

## Mục đích

Định nghĩa quy tắc cơ sở dữ liệu: naming convention, migration, ownership, constraints, performance, security.

---

## Rules

| Rule ID | Rule | Level | Reason | Verification Method |
|---|---|---|---|---|
| GLOBAL-DB-01 | **Naming Convention**: Table: snake_case, plural (employees, leave_requests). Column: snake_case. PK: `id` (UUID). FK: `{ref_table}_id` (manager_id). Index: `idx_{table}_{columns}`. Constraint: `ck_{table}_{condition}`, `uk_{table}_{columns}`, `fk_{table}_{ref_table}`. | MUST | Consistency; architecture-rules.md GLOBAL-ARCH-07, 08 | Schema inspection: all names match convention |
| GLOBAL-DB-02 | **Domain-Owned Tables**: Mỗi domain owns tables của mình (prefix domain: d01_, d02_, d03_, d04_, d05_ hoặc schema per domain). Cross-domain FK: read-only (SELECT only). Cross-domain write CẤM — dùng service interface. | MUST | Architecture-rules.md GLOBAL-ARCH-08; domain isolation | Schema: table owner clear; no cross-domain INSERT/UPDATE/DELETE |
| GLOBAL-DB-03 | **Flyway Migration Only**: Mọi schema change QUA Flyway (`db/migration/d{domain}/`). File: `V{version}__{description}.sql` (versioned) hoặc `R__{description}.sql` (repeatable). `hibernate.ddl-auto=validate`. KHÔNG auto-create/update. Migration metadata per `ai/templates/migration-template.md`. | MUST | Architecture-rules.md GLOBAL-ARCH-07; dd-rules.md PHASE-DD-06 | Flyway history: all changes via migration; ddl-auto=validate |
| GLOBAL-DB-04 | **Soft Delete Preferred**: Business entity dùng `status` column (ACTIVE, INACTIVE, DELETED) thay vì hard delete. Hard delete chỉ cho audit log, temp data. `deleted_at` timestamp optional. | MUST | Data retention; audit trail | Entity: status column present; no hard delete in service |
| GLOBAL-DB-05 | **Constraints at DB Level**: PK, FK, UNIQUE, CHECK, NOT NULL bắt buộc định nghĩa ở DB. Không chỉ rely JPA annotation. CHECK constraint cho business rule (ví dụ: leave_end >= leave_start). | MUST | Data integrity; defense in depth | Schema: constraints present; JPA annotation matches |
| GLOBAL-DB-06 | **Index Strategy**: PK auto index. FK index bắt buộc. UNIQUE index cho business key. Composite index cho query pattern phổ biến (WHERE + ORDER BY). Không over-index — mỗi index có justification trong DD. | MUST | Performance; dd-rules.md PHASE-DD-05 | Index list: each has DD reference; query plan uses index |
| GLOBAL-DB-07 | **Audit Columns**: Mọi business table có: `created_at` (TIMESTAMPTZ, default now()), `created_by` (UUID, FK to d01_user), `updated_at` (TIMESTAMPTZ, auto update), `updated_by` (UUID). Audit log table riêng cho business event. | MUST | Audit trail; security-rules.md GLOBAL-SEC-10 | Table: audit columns present; trigger/function for updated_at |
| GLOBAL-DB-08 | **Enum as CHECK Constraint**: Enum type dùng CHECK constraint (`status IN ('ACTIVE','INACTIVE')`) hoặc separate lookup table (nếu shared). Không dùng PostgreSQL ENUM type (khó migrate). | MUST | Migration simplicity; dd-rules.md PHASE-DD-05 | Schema: enum as CHECK or lookup table |
| GLOBAL-DB-09 | **No Real Data in Migration**: Migration file KHÔNG chứa real employee data, real password, real PII. Seed data chỉ synthetic. Reference data (lookup) synthetic hoặc minimal. | MUST | Security-rules.md GLOBAL-SEC-01, 03; project-rules.md GLOBAL-PROJ-04 | Migration file scan: no real PII pattern |
| GLOBAL-DB-10 | **Connection Pool**: HikariCP config: max pool size per env (dev: 10, staging: 20, prod: 50). Timeout 30s. Idle timeout 10min. Leak detection threshold 60s. | MUST | Performance; reliability | application.yml: pool config per env |
| GLOBAL-DB-11 | **Backup & PITR**: PostgreSQL: WAL archiving, base backup daily, PITR enabled. RDS: automated backup 30 days retention, point-in-time recovery. Test restore hàng quý. | MUST | Disaster recovery; deployment-rules.md PHASE-DEPLOY-11 | Backup config verified; restore test record |
| GLOBAL-DB-12 | **Data Retention**: Audit log: 30 days (GLOBAL-SEC-10). Business data: per BR retention rule. Soft delete entities: purge sau retention period via batch job. | MUST | Compliance; storage management | Retention policy documented; purge job exists |

---

## Exceptions

| Exception ID | Rule ID | Lý do | Phạm vi | Thời hạn | Approver / Ngày | Status |
|---|---|---|---|---|---|---|---|
| (none) | — | — | — | — | — | — | — |

---

## Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-GLOBAL-DB v1.0 / Draft 2026-12-06 | **APPROVE RULES FOR REVIEW** | minhquyen3031994 | 2026-12-06 16:00 UTC+7 | Created per fix plan; approved for AI Review |

> **Versioning per** `change-management-rules.md` GLOBAL-CM-10: Version chỉ tăng khi có Human Approve. AI Review PASS ≠ version bump.