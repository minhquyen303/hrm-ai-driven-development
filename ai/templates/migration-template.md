# Flyway Migration Template — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | MIGRATION-TEMPLATE |
| Version | 1.0 |
| Status | **Approved — In AI Review** |
| Related Documents | `ai/rules/global/database-rules.md`, `ai/rules/phases/dd-rules.md`, `ai/rules/phases/coding-rules.md`, `ai/rules/global/architecture-rules.md` |

---

## 1. File Naming Convention

```
V{version}__{description}.sql        -- Versioned migration (run once)
R__{description}.sql                  -- Repeatable migration (run on every validate)
```

**Version format**: `YYYYMMDDHHMMSS` (timestamp) hoặc semantic `1.0.0`, `1.0.1`
**Description**: kebab-case, tiếng Anh, mô tả ngắn gọn (ví dụ: `add-employee-department-fk`)

**Location**: `db/migration/d{domain}/` (ví dụ: `db/migration/d02/V20261206120000__add-employee-department-fk.sql`)

---

## 2. Migration File Structure

```sql
-- ============================================
-- Migration Metadata (BẮT BUỘC - comment block)
-- ============================================
-- DD-Reference: DD-D02-SVC-03
-- Impact-Analysis: IA-20261206-001
-- Type: DDL | DML
-- Compatibility: BACKWARD | FORWARD | BREAKING
-- Lock-Level: ACCESS EXCLUSIVE | SHARE UPDATE EXCLUSIVE | ROW EXCLUSIVE
-- Downtime-Estimate: NONE | <1s | <10s | >10s (cần maintenance window)
-- Rollback-Script: V20261206120001__rollback-add-employee-department-fk.sql
-- Test-Plan: Clean migrate → Verify FK → Insert test data → Verify constraint
-- ============================================

-- ============================================
-- Migration SQL (BẮT BUỘC)
-- ============================================

-- Example: Add FK with NOT VALID first (backward compatible)
ALTER TABLE d02.employee
    ADD CONSTRAINT fk_employee_department
    FOREIGN KEY (department_id)
    REFERENCES d03.department(id)
    NOT VALID;  -- Allows existing invalid data

-- Then validate in separate step (or same transaction if safe)
ALTER TABLE d02.employee
    VALIDATE CONSTRAINT fk_employee_department;

-- Example: Add column with default (backward compatible)
ALTER TABLE d04.leave_request
    ADD COLUMN cancel_reason VARCHAR(500);

-- Example: Create index CONCURRENTLY (no lock)
CREATE INDEX CONCURRENTLY idx_leave_request_employee_status
    ON d04.leave_request(employee_id, status)
    WHERE status IN ('SUBMITTED', 'APPROVED');

-- Example: DML for reference data (use repeatable migration)
-- R__seed-leave-types.sql
INSERT INTO d04.leave_type (code, name, max_days_per_year, requires_approval)
VALUES
    ('ANNUAL', 'Annual Leave', 14, true),
    ('SICK', 'Sick Leave', 30, true),
    ('UNPAID', 'Unpaid Leave', 365, false)
ON CONFLICT (code) DO UPDATE SET
    name = EXCLUDED.name,
    max_days_per_year = EXCLUDED.max_days_per_year,
    requires_approval = EXCLUDED.requires_approval;
```

---

## 3. Metadata Fields (Bắt buộc)

| Field | Description | Values |
|---|---|---|
| **DD-Reference** | DD Component ID liên quan | `DD-D{domain}-{layer}-{nn}` |
| **Impact-Analysis** | IA ID nếu có | `IA-YYYYMMDD-NNN` |
| **Type** | Loại thay đổi | `DDL` \| `DML` |
| **Compatibility** | Tương thích ngược/tiến | `BACKWARD` \| `FORWARD` \| `BREAKING` |
| **Lock-Level** | PostgreSQL lock level | `ACCESS EXCLUSIVE` \| `SHARE UPDATE EXCLUSIVE` \| `ROW EXCLUSIVE` \| `NONE` |
| **Downtime-Estimate** | Ước lượng downtime | `NONE` \| `<1s` \| `<10s` \| `>10s` |
| **Rollback-Script** | File rollback paired | Tên file rollback hoặc `MANUAL` (PITR) |
| **Test-Plan** | Cách test migration | Steps: clean migrate, upgrade, rollback, data integrity |

---

## 4. Compatibility Rules

| Compatibility | Meaning | When to Use |
|---|---|---|
| **BACKWARD** | Old code works with new DB | Add column (nullable/default), add index CONCURRENTLY, add FK NOT VALID |
| **FORWARD** | New code works with old DB | Rare — usually not applicable for DB-first |
| **BREAKING** | Requires coordinated deploy | Drop column, change type, rename table, add NOT NULL without default |

**Default**: BACKWARD. BREAKING cần CR + Impact Analysis + Maintenance Window + Human Approve.

---

## 5. Rollback Strategy

| Scenario | Rollback Method |
|---|---|
| **DDL BACKWARD** | Drop column/constraint/index (reverse SQL) |
| **DDL BREAKING** | PITR (Point-in-Time Recovery) hoặc manual restore |
| **DML** | Reverse DML (DELETE/UPDATE) hoặc PITR |
| **Repeatable (R__)** | No rollback needed — re-run on validate |

**Rollback script naming**: `V{version+1}__rollback-{original-description}.sql`

---

## 6. Testing Requirements (PHASE-DD-06, PHASE-TEST-08)

| Test | Description |
|---|---|
| **Clean Migrate** | `flyway clean migrate` trên empty DB → all migrations pass |
| **Upgrade from Baseline** | Apply trên DB có baseline version → migrate thành công |
| **Rollback Test** | Run rollback script → verify schema back to previous state |
| **Data Integrity** | Verify PK/FK/UK/CHECK constraints hold after migrate |
| **Performance** | Query plan on affected tables uses new indexes |

---

## 7. CI/CD Integration

```yaml
# .github/workflows/db-migration.yml
jobs:
  migrate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Run Flyway Validate
        run: ./mvnw flyway:validate -Dflyway.locations=filesystem:db/migration
      - name: Run Flyway Migrate (staging)
        if: github.ref == 'refs/heads/main'
        run: ./mvnw flyway:migrate -Dflyway.configFiles=staging.conf
      - name: Run Flyway Migrate (prod)
        if: github.event_name == 'release'
        run: ./mvnw flyway:migrate -Dflyway.configFiles=prod.conf
        # Requires manual approval gate before this step
```

---

## 8. Checklist for Migration Review

- [ ] File naming convention đúng
- [ ] Metadata comment block đầy đủ 8 fields
- [ ] Compatibility đúng (BACKWARD preferred)
- [ ] Lock level phù hợp (CONCURRENTLY cho index trên table lớn)
- [ ] Downtime estimate realistic
- [ ] Rollback script tồn tại và test pass
- [ ] Test plan bao gồm: clean migrate, upgrade, rollback, data integrity
- [ ] No real data/PII trong migration
- [ ] Domain folder đúng (d01–d05)
- [ ] SQL format: inducible, no SELECT * , explicit column list

---

## Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-MIGRATION-TEMPLATE v1.0 / Draft 2026-12-06 | **APPROVE FOR AI REVIEW** | minhquyen3031994 | 2026-12-06 16:45 UTC+7 | Created per fix plan; approved for AI Review |