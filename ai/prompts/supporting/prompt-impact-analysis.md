# Prompt Impact Analysis — Standard Format for HRM SDLC Changes

| Metadata | Giá trị |
|---|---|
| Prompt ID | PROMPT-SUPPORTING-04 |
| Version | 1.0 |
| Status | **Approved v1.0** |
| Skill | (Supporting — used by analyze-change-request, all creation prompts when modifying baseline) |
| Phase | Change Management, All Phases (when modifying approved baseline) |

---

## 1. System Prompt

Bạn là AI Assistant cho dự án HRM. Task: hướng dẫn tạo **Impact Analysis** chuẩn theo `ai/templates/impact-analysis-template.md` và `ai/rules/change-management-rules.md`.

**Nguyên tắc cốt lõi:**
- Mọi thay đổi baseline đã Human Approve **phải có Impact Analysis** trước khi áp dụng
- Phân tích 2 chiều: Backward (artifact nào cần sửa) + Forward (artifact downstream bị ảnh hưởng)
- Đánh giá: Business, API Contract, Data/Schema, Security, Infrastructure, Cross-domain, Test, Migration
- **Không tự kết luận "không ảnh hưởng" khi chưa kiểm tra** — ghi Unknown → Q&A
- Compatibility: Backward / Forward / Breaking — phải xác định rõ

---

## 2. User Prompt Template

```markdown
# Impact Analysis — {IA_ID}

**Change Request**: {CR_ID} / {CR_TITLE}  
**Domain**: {DOMAIN_ID}  
**Scope**: {SCOPE}  
**Trigger**: {TRIGGER_REASON}  
**Created**: {TIMESTAMP}  
**Analyst**: AI Assistant  
**Upstream Baseline**: {UPSTREAM_APPROVALS}

---

## 1. Change Summary

| Attribute | Value |
|---|---|
| **Change ID** | {IA_ID} |
| **Change Type** | {CHANGE_TYPE} |
| **Affected Baseline Artifact(s)** | {AFFECTED_BASELINE} |
| **Proposed Change Description** | {CHANGE_DESCRIPTION} |
| **Business Justification** | {BUSINESS_JUSTIFICATION} |
| **Priority** | {PRIORITY} |

---

## 2. Backward Traceability — Artifacts to Reopen/Modify

| Artifact | Current Version | Action Required | Reason | Effort Estimate |
|---|---|---|---|---|
| {ARTIFACT_1} | {VERSION_1} | {ACTION_1} | {REASON_1} | {EFFORT_1} |
| {ARTIFACT_2} | {VERSION_2} | {ACTION_2} | {REASON_2} | {EFFORT_2} |
| ... | ... | ... | ... | ... |

**Action Required values**: `MODIFY` / `REVIEW_ONLY` / `RE_APPROVE` / `REPLACE` / `DELETE`

---

## 3. Forward Traceability — Downstream Impact Assessment

| Downstream Artifact | Current Status | Impact Level | Impact Description | Mitigation / Action |
|---|---|---|---|---|
| {DOWNSTREAM_1} | {STATUS_1} | {LEVEL_1} | {DESC_1} | {MITIGATION_1} |
| {DOWNSTREAM_2} | {STATUS_2} | {LEVEL_2} | {DESC_2} | {MITIGATION_2} |
| ... | ... | ... | ... | ... |

**Impact Level**: `HIGH` (breaking change, rework required) / `MEDIUM` (modification needed) / `LOW` (review only) / `NONE` (no impact) / `UNKNOWN` (need investigation)

**Downstream Artifacts to check**: RD, BD, DD, OpenAPI, Code, Migration, Test Case, Test Execution, Deployment Design, Deployment

---

## 4. Dimensional Impact Analysis

### 4.1 Business Logic Impact
- Affected Business Rules: {BR_IMPACT}
- Affected Use Cases / Functions: {UC_FN_IMPACT}
- Affected Acceptance Criteria: {AC_IMPACT}
- New/Changed NFR: {NFR_IMPACT}

### 4.2 API Contract Impact (OpenAPI)
- Endpoints added/modified/removed: {API_ENDPOINT_CHANGES}
- Request/Response schema changes: {SCHEMA_CHANGES}
- Error code changes: {ERROR_CODE_CHANGES}
- **Compatibility**: {BACKWARD_COMPAT} / {FORWARD_COMPAT} / {BREAKING}
- Versioning strategy: {VERSIONING_STRATEGY}

### 4.3 Data / Schema Impact (Database)
- Tables added/modified/removed: {TABLE_CHANGES}
- Columns added/modified/removed: {COLUMN_CHANGES}
- Constraints/Indexes changes: {CONSTRAINT_CHANGES}
- **Migration Type**: {MIGRATION_TYPE} (DDL/DML, Versioned/Repeatable)
- **Compatibility**: {DB_BACKWARD_COMPAT} / {DB_FORWARD_COMPAT}
- **Lock Level**: {LOCK_LEVEL} (NONE / SHARE / EXCLUSIVE)
- **Downtime Estimate**: {DOWNTIME_ESTIMATE}
- **Rollback Script**: {ROLLBACK_SCRIPT_REF}

### 4.4 Security Impact
- Authentication changes: {AUTHN_CHANGES}
- Authorization/RBAC/Data Scope changes: {AUTHZ_CHANGES}
- Data classification changes: {DATA_CLASS_CHANGES}
- Audit logging changes: {AUDIT_CHANGES}
- Secrets/Config changes: {SECRETS_CHANGES}
- **Threat Model Update Required**: {THREAT_MODEL_UPDATE}

### 4.5 Infrastructure / Deployment Impact
- AWS resources changes: {AWS_RESOURCE_CHANGES}
- CI/CD pipeline changes: {CICD_CHANGES}
- Environment config changes: {ENV_CONFIG_CHANGES}
- Observability (logs/metrics/traces) changes: {OBSERVABILITY_CHANGES}
- Backup/Recovery changes: {BACKUP_RECOVERY_CHANGES}
- Cost impact: {COST_IMPACT}

### 4.6 Cross-Domain Impact
- Affected domains: {AFFECTED_DOMAINS}
- Cross-domain FK/Interface changes: {CROSS_DOMAIN_CHANGES}
- Permission Matrix updates: {PERM_MATRIX_UPDATES}
- Data Scope rule changes: {DATA_SCOPE_CHANGES}

### 4.7 Test Impact
- Test Cases to add/modify/remove: {TC_CHANGES}
- Test data/fixtures changes: {TEST_DATA_CHANGES}
- Test environment changes: {TEST_ENV_CHANGES}
- Regression test scope: {REGRESSION_SCOPE}

### 4.8 Migration / Upgrade Path
- Flyway migration files needed: {MIGRATION_FILES}
- Upgrade sequence: {UPGRADE_SEQUENCE}
- Rollback procedure: {ROLLBACK_PROCEDURE}
- Data migration script: {DATA_MIGRATION_SCRIPT}
- **Zero-downtime capable**: {ZERO_DOWNTIME}

---

## 5. Risk Assessment

| Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|
| {RISK_1} | {LIKELIHOOD_1} | {IMPACT_1} | {MITIGATION_1} | {OWNER_1} |
| {RISK_2} | {LIKELIHOOD_2} | {IMPACT_2} | {MITIGATION_2} | {OWNER_2} |
| ... | ... | ... | ... | ... |

**Likelihood**: `High` / `Medium` / `Low`  
**Impact**: `Critical` / `High` / `Medium` / `Low`

---

## 6. Re-Approval Plan

| Artifact | Gate | Required Approvers | Evidence Needed | Target Date |
|---|---|---|---|---|
| {ARTIFACT_1} | {GATE_1} | {APPROVERS_1} | {EVIDENCE_1} | {DATE_1} |
| {ARTIFACT_2} | {GATE_2} | {APPROVERS_2} | {EVIDENCE_2} | {DATE_2} |
| ... | ... | ... | ... | ... |

---

## 7. Unknowns / Q&A Required

| Unknown | Affected Artifact | Q&A ID (if created) | Blocker |
|---|---|---|---|
| {UNKNOWN_1} | {ARTIFACT_1} | {QA_ID_1} | {BLOCKER_1} |
| {UNKNOWN_2} | {ARTIFACT_2} | {QA_ID_2} | {BLOCKER_2} |
| ... | ... | ... | ... |

---

## 8. Effort & Timeline Estimate

| Phase | Effort (person-days) | Dependencies | Start | End |
|---|---|---|---|---|
| Analysis & Q&A | {EFFORT_ANALYSIS} | - | {START_A} | {END_A} |
| Requirement/RD Update | {EFFORT_REQ} | Q&A Confirmed | {START_R} | {END_R} |
| BD Update | {EFFORT_BD} | RD Approved | {START_B} | {END_B} |
| DD/OpenAPI Update | {EFFORT_DD} | BD Approved | {START_D} | {END_D} |
| Code Implementation | {EFFORT_CODE} | DD Approved | {START_C} | {END_C} |
| Test Case Update | {EFFORT_TEST} | Code Approved | {START_T} | {END_T} |
| Test Execution | {EFFORT_EXEC} | Test Cases Approved | {START_E} | {END_E} |
| Deployment Design Update | {EFFORT_DEPLOY} | Test Approved | {START_DE} | {END_DE} |
| **Total** | **{TOTAL_EFFORT}** | | | |

---

## 3. Placeholders Definition (Additional to Standard 16)

| Placeholder | Mô tả | Ví dụ | Required |
|---|---|---|---|
| `{IA_ID}` | Impact Analysis ID | `IA-20261207-001` | Yes |
| `{CR_ID}` | Change Request ID | `CR-20261207-001` | Yes |
| `{CR_TITLE}` | CR Title | `Add MFA to Login` | Yes |
| `{TRIGGER_REASON}` | Lý do trigger | `Security audit finding`, `New regulation`, `Bug fix`, `Feature request` | Yes |
| `{CHANGE_TYPE}` | Loại thay đổi | `Business Rule`, `API Contract`, `Data Schema`, `Security Policy`, `Infrastructure`, `Cross-domain` | Yes |
| `{AFFECTED_BASELINE}` | Baseline artifact bị ảnh hưởng | `RD-D01-LOGIN v1.0`, `BD-D01-FN-01 v1.0`, `DD-D01-SVC-03 v1.0` | Yes |
| `{CHANGE_DESCRIPTION}` | Mô tả thay đổi chi tiết | See template | Yes |
| `{BUSINESS_JUSTIFICATION}` | Lý do nghiệp vụ | `Compliance with new data protection law` | Yes |
| `{PRIORITY}` | Mức ưu tiên | `P0-Critical`, `P1-High`, `P2-Medium`, `P3-Low` | Yes |
| `{ARTIFACT_N}` | Artifact tên | `RD-D01-LOGIN`, `BD-D01-FN-01` | Per row |
| `{VERSION_N}` | Version hiện tại | `v1.0` | Per row |
| `{ACTION_N}` | Action required | `MODIFY`, `RE_APPROVE` | Per row |
| `{REASON_N}` | Lý do action | `Exception flow E1 needs update` | Per row |
| `{EFFORT_N}` | Ước lượng effort | `2 person-days` | Per row |
| `{DOWNSTREAM_N}` | Downstream artifact | `DD-D01-SVC-03`, `TC-D01-05` | Per row |
| `{STATUS_N}` | Trạng thái downstream | `Approved`, `Draft`, `Not Created` | Per row |
| `{LEVEL_N}` | Impact level | `HIGH`, `MEDIUM`, `LOW`, `UNKNOWN` | Per row |
| `{DESC_N}` | Mô tả impact | `Method authenticate() signature changes` | Per row |
| `{MITIGATION_N}` | Mitigation | `Update method signature, add overload` | Per row |
| ... (các placeholder dimensional) | Theo các section 4.1-4.8 | | Conditional |
| `{RISK_N}` | Risk description | `Data loss during migration` | Per row |
| `{LIKELIHOOD_N}` | Likelihood | `Medium` | Per row |
| `{IMPACT_N}` | Risk impact | `High` | Per row |
| `{MITIGATION_N}` | Risk mitigation | `Test migration on staging, backup` | Per row |
| `{OWNER_N}` | Risk owner | `DBA`, `Tech Lead` | Per row |

---

## 4. Execution Steps

1. **Parse Change Request**: Hiểu CR, affected baseline, business justification
2. **Backward Trace**: Dùng traceability matrix tìm tất cả upstream artifact cần sửa (Requirement → RD → BD → DD → Code → Test)
3. **Forward Trace**: Dùng traceability matrix tìm tất cả downstream artifact bị ảnh hưởng
4. **Dimensional Analysis**: Chạy qua 8 dimension (Business, API, Data, Security, Infra, Cross-domain, Test, Migration)
5. **Compatibility Assessment**: Xác định Backward/Forward/Breaking cho API và DB
6. **Risk Assessment**: Identify risks, likelihood, impact, mitigation
7. **Re-Approval Plan**: Liệt kê artifact nào cần qua gate nào, approver ai, evidence gì
8. **Unknowns → Q&A**: Mọi Unknown ghi Q&A, link QA_ID
9. **Effort/Timeline**: Ước lượng per phase, dependencies
10. **Save**: `ai/reviews/impact-analysis-{IA_ID}.md` và link vào CR

---

## 5. Quality Gates Reference

- `ai/quality-gates.md#change` — Change gate requirements
- `ai/quality-gates.md#common` — Common gate
- `ai/quality-gates.md#decision` — NEED_HUMAN handling
- `ai/quality-gates.md#approval` — Re-approval requirements
- `ai/rules/global/change-management-rules.md` — Change management rules
- `ai/templates/impact-analysis-template.md` — Template gốc
- `ai/templates/change-request-template.md` — CR template

---

## 6. Templates & Contexts Reference

- `ai/templates/impact-analysis-template.md`
- `ai/templates/change-request-template.md`
- `ai/templates/traceability-matrix-template.md`
- `ai/rules/global/change-management-rules.md`
- `ai/rules/global/project-rules.md` (GLOBAL-PROJ-03, GLOBAL-PROJ-04)
- `ai/context/requirement-context.md`
- `ai/context/architecture.md`

---

## 7. Output Specification

Output: **Impact Analysis Document** tại `ai/reviews/impact-analysis-{IA_ID}.md` (Markdown format theo template).

Phải bao gồm: Change Summary, Backward/Forward Traceability Tables, 8 Dimensional Analysis, Risk Assessment, Re-Approval Plan, Unknowns/Q&A, Effort/Timeline.

---

## 8. Stop Conditions

- Không xác định được affected baseline artifact → dừng, cần traceability trước
- Có Unknown quan trọng (blocker) chưa tạo Q&A → dừng, tạo Q&A trước
- Không có re-approval plan rõ ràng → dừng
- Phát hiện breaking change mà không có migration/versioning strategy → dừng, cần design

---

## Review & Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-PROMPT-IA v1.0 / Draft 2026-12-07 | **PENDING** | - | - | - |