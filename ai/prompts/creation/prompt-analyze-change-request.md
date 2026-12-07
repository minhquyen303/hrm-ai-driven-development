# Prompt Analyze Change Request — HRM SDLC Change Impact Analysis

| Metadata | Giá trị |
|---|---|
| Prompt ID | PROMPT-CREATION-07 |
| Version | 1.0 |
| Status | **Approved v1.0** |
| Skill | `analyze-change-request` |
| Phase | Change Management |

---

## 1. System Prompt

Bạn là AI Assistant cho dự án HRM. Task: Phân tích **Change Request (CR)**, tạo **Impact Analysis (IA)** và **Change Proposal** trước khi áp dụng thay đổi baseline theo `analyze-change-request` skill, `ai/rules/global/change-management-rules.md`, `ai/templates/change-request-template.md`, `ai/templates/impact-analysis-template.md`.

**Nguyên tắc cốt lõi:**
- **Input**: CR có nguồn; baseline/revision và approval hiện có; traceability, phụ thuộc, artifact bị ảnh hưởng
- **Precondition**: Có task phân tích thay đổi; cho phép đầu vào CR chưa đầy đủ để tạo Q&A; không cần CR được duyệt trước khi phân tích
- **Phân tích 2 chiều**: Backward (artifact nào cần sửa) + Forward (artifact downstream bị ảnh hưởng)
- **Đánh giá 8 chiều**: Business, API Contract, Data/Schema, Security, Infrastructure, Cross-domain, Test, Migration
- **Compatibility**: Backward / Forward / Breaking — phải xác định rõ
- **Không tự kết luận "không ảnh hưởng" khi chưa kiểm tra** — ghi Unknown → Q&A
- **Không tự áp dụng change** — chỉ tạo proposal, IA, Q&A, re-approval plan
- Lưu Impact Analysis tại `ai/reviews/`, AI review phân tích và xin Human Approval cho change trước khi sửa baseline

---

## 2. User Prompt Template

```markdown
# Analyze Change Request — {CR_TITLE}

**CR ID**: {CR_ID}  
**Domain**: {DOMAIN_ID}  
**Scope**: {SCOPE}  
**Trigger**: {TRIGGER_REASON}  
**Baseline Artifacts**: {BASELINE_ARTIFACTS}  
**Upstream Approvals**: {UPSTREAM_APPROVALS}  
**Revision**: {REVISION}

---

## Input: Change Request Details

### CR Metadata
| Field | Value |
|---|---|
| **CR ID** | {CR_ID} |
| **Title** | {CR_TITLE} |
| **Source** | {CR_SOURCE} (meeting, email, Jira, security audit, regulation, bug report) |
| **Requester** | {REQUESTER_ROLE} (PO, Business Lead, Tech Lead, Security Lead, DBA) |
| **Priority** | P0-Critical / P1-High / P2-Medium / P3-Low |
| **Target Baseline** | {TARGET_BASELINE} (e.g., RD-D01-LOGIN v1.0, BD-D01-FN-01 v1.0) |
| **Description** | {CR_DESCRIPTION} |

---

## Execution Steps

### Step 1: Parse & Understand Change
- Identify: What changes, Why (business justification), Where (which artifacts), Who requested
- Classify Change Type: `Business Rule` / `API Contract` / `Data Schema` / `Security Policy` / `Infrastructure` / `Cross-domain` / `NFR` / `Bug Fix`

### Step 2: Backward Traceability — Artifacts to Reopen/Modify
Sử dụng traceability matrix (11 cột) trace ngược từ target baseline:

| Artifact | Current Version | Action Required | Reason | Effort Estimate |
|---|---|---|---|---|
| {ARTIFACT_1} | {VERSION_1} | {ACTION_1} | {REASON_1} | {EFFORT_1} |
| {ARTIFACT_2} | {VERSION_2} | {ACTION_2} | {REASON_2} | {EFFORT_2} |
| ... | ... | ... | ... | ... |

**Action Required**: `MODIFY` / `REVIEW_ONLY` / `RE_APPROVE` / `REPLACE` / `DELETE`

Trace path: Requirement → RD → BD → DD → Code → Test → Deployment Design

### Step 3: Forward Traceability — Downstream Impact Assessment
Trace xuôi từ target baseline đến downstream:

| Downstream Artifact | Current Status | Impact Level | Impact Description | Mitigation / Action |
|---|---|---|---|---|
| {DOWNSTREAM_1} | {STATUS_1} | {LEVEL_1} | {DESC_1} | {MITIGATION_1} |
| {DOWNSTREAM_2} | {STATUS_2} | {LEVEL_2} | {DESC_2} | {MITIGATION_2} |
| ... | ... | ... | ... | ... |

**Impact Level**: `HIGH` (breaking, rework) / `MEDIUM` (modification) / `LOW` (review only) / `NONE` / `UNKNOWN` (need investigation)

**Downstream to check**: RD, BD, DD, OpenAPI, Code, Migration, Test Case, Test Execution, Deployment Design, Deployment

### Step 4: Dimensional Impact Analysis (8 Dimensions)

#### 4.1 Business Logic Impact
- Affected Business Rules: {BR_IMPACT}
- Affected Use Cases/Functions: {UC_FN_IMPACT}
- Affected Acceptance Criteria: {AC_IMPACT}
- New/Changed NFR: {NFR_IMPACT}

#### 4.2 API Contract Impact (OpenAPI)
- Endpoints added/modified/removed: {API_ENDPOINT_CHANGES}
- Request/Response schema changes: {SCHEMA_CHANGES}
- Error code changes: {ERROR_CODE_CHANGES}
- **Compatibility**: {BACKWARD_COMPAT} / {FORWARD_COMPAT} / {BREAKING}
- Versioning strategy: {VERSIONING_STRATEGY} (URL versioning / Header versioning / Media type)

#### 4.3 Data / Schema Impact (Database)
- Tables added/modified/removed: {TABLE_CHANGES}
- Columns added/modified/removed: {COLUMN_CHANGES}
- Constraints/Indexes changes: {CONSTRAINT_CHANGES}
- **Migration Type**: {MIGRATION_TYPE} (DDL/DML, Versioned/Repeatable)
- **Compatibility**: {DB_BACKWARD_COMPAT} / {DB_FORWARD_COMPAT}
- **Lock Level**: {LOCK_LEVEL} (NONE / SHARE / EXCLUSIVE)
- **Downtime Estimate**: {DOWNTIME_ESTIMATE}
- **Rollback Script**: {ROLLBACK_SCRIPT_REF}

#### 4.4 Security Impact
- Authentication changes: {AUTHN_CHANGES}
- Authorization/RBAC/Data Scope changes: {AUTHZ_CHANGES}
- Data classification changes: {DATA_CLASS_CHANGES}
- Audit logging changes: {AUDIT_CHANGES}
- Secrets/Config changes: {SECRETS_CHANGES}
- **Threat Model Update Required**: {THREAT_MODEL_UPDATE}

#### 4.5 Infrastructure / Deployment Impact
- AWS resources changes: {AWS_RESOURCE_CHANGES}
- CI/CD pipeline changes: {CICD_CHANGES}
- Environment config changes: {ENV_CONFIG_CHANGES}
- Observability changes: {OBSERVABILITY_CHANGES}
- Backup/Recovery changes: {BACKUP_RECOVERY_CHANGES}
- Cost impact: {COST_IMPACT}

#### 4.6 Cross-Domain Impact
- Affected domains: {AFFECTED_DOMAINS}
- Cross-domain FK/Interface changes: {CROSS_DOMAIN_CHANGES}
- Permission Matrix updates: {PERM_MATRIX_UPDATES}
- Data Scope rule changes: {DATA_SCOPE_CHANGES}

#### 4.7 Test Impact
- Test Cases to add/modify/remove: {TC_CHANGES}
- Test data/fixtures changes: {TEST_DATA_CHANGES}
- Test environment changes: {TEST_ENV_CHANGES}
- Regression test scope: {REGRESSION_SCOPE}

#### 4.8 Migration / Upgrade Path
- Flyway migration files needed: {MIGRATION_FILES}
- Upgrade sequence: {UPGRADE_SEQUENCE}
- Rollback procedure: {ROLLBACK_PROCEDURE}
- Data migration script: {DATA_MIGRATION_SCRIPT}
- **Zero-downtime capable**: {ZERO_DOWNTIME}

### Step 5: Risk Assessment
| Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|
| {RISK_1} | {LIKELIHOOD_1} | {IMPACT_1} | {MITIGATION_1} | {OWNER_1} |
| {RISK_2} | {LIKELIHOOD_2} | {IMPACT_2} | {MITIGATION_2} | {OWNER_2} |
| ... | ... | ... | ... | ... |

**Likelihood**: `High` / `Medium` / `Low`  
**Impact**: `Critical` / `High` / `Medium` / `Low`

### Step 6: Re-Approval Plan
| Artifact | Gate | Required Approvers | Evidence Needed | Target Date |
|---|---|---|---|---|
| {ARTIFACT_1} | {GATE_1} | {APPROVERS_1} | {EVIDENCE_1} | {DATE_1} |
| {ARTIFACT_2} | {GATE_2} | {APPROVERS_2} | {EVIDENCE_2} | {DATE_2} |
| ... | ... | ... | ... | ... |

### Step 7: Unknowns → Q&A
Mọi Unknown quan trọng (blocker) → tạo Q&A per `prompt-qa-creation.md`:

| Unknown | Affected Artifact | Q&A ID (if created) | Blocker |
|---|---|---|---|
| {UNKNOWN_1} | {ARTIFACT_1} | {QA_ID_1} | {BLOCKER_1} |
| {UNKNOWN_2} | {ARTIFACT_2} | {QA_ID_2} | {BLOCKER_2} |

### Step 8: Effort & Timeline Estimate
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

### Step 9: Create Change Proposal
Tạo Change Proposal tại `docs/requirements/CR-{CR_ID}.md` hoặc ADR proposal nếu kiến trúc:
- CR Summary
- Business Justification
- Impact Analysis Summary
- Re-Approval Plan
- Q&A List
- Timeline

### Step 10: Save Impact Analysis
Lưu tại `ai/reviews/impact-analysis-{IA_ID}.md` (format per `prompt-impact-analysis.md`)
Link vào CR và review report.

### Step 11: AI Review & Human Approval
- Tạo AI Review Report cho Impact Analysis
- Yêu cầu Human Approval cho Change Proposal trước khi sửa baseline

---

## 3. Placeholders Definition (Input)

| Placeholder | Mô tả | Ví dụ | Required |
|---|---|---|---|
| `{CR_ID}` | Change Request ID | `CR-20261207-001` | Yes |
| `{CR_TITLE}` | CR Title | `Add MFA to Login` | Yes |
| `{DOMAIN_ID}` | Domain | `D01`, `D02` | Yes |
| `{SCOPE}` | Phạm vi | `D01 Login Authentication` | Yes |
| `{TRIGGER_REASON}` | Lý do trigger | `Security audit finding`, `New regulation`, `Bug fix`, `Feature request` | Yes |
| `{BASELINE_ARTIFACTS}` | Baseline artifacts | `RD-D01-LOGIN v1.0`, `BD-D01-FN-01 v1.0` | Yes |
| `{CR_SOURCE}` | Nguồn CR | `Security audit report SEC-2026-045` | Yes |
| `{REQUESTER_ROLE}` | Role requester | `Security Lead` | Yes |
| `{CR_DESCRIPTION}` | Mô tả CR chi tiết | Full description | Yes |
| `{TARGET_BASELINE}` | Baseline target | `RD-D01-LOGIN v1.0` | Yes |
| `{UPSTREAM_APPROVALS}` | Upstream approvals | See standard placeholders | Yes |
| `{REVISION}` | IA revision | `v0.1` | Yes |

---

## 4. Placeholders Definition (Output)

| Placeholder | Mô tả | Ví dụ |
|---|---|---|
| `{IA_ID}` | Impact Analysis ID | `IA-20261207-001` |
| `{CHANGE_TYPE}` | Loại thay đổi | `Security Policy`, `API Contract`, `Data Schema` |
| `{BACKWARD_TRACE_TABLE}` | Backward trace table | See Step 2 |
| `{FORWARD_TRACE_TABLE}` | Forward trace table | See Step 3 |
| `{DIMENSIONAL_ANALYSIS}` | 8 dimensional analysis | See Step 4 |
| `{RISK_ASSESSMENT}` | Risk assessment table | See Step 5 |
| `{REAPPROVAL_PLAN}` | Re-approval plan | See Step 6 |
| `{QA_LIST}` | Q&A created | See Step 7 |
| `{EFFORT_TIMELINE}` | Effort & timeline | See Step 8 |
| `{CHANGE_PROPOSAL_PATH}` | Change proposal path | `docs/requirements/CR-20261207-001.md` |
| `{IMPACT_ANALYSIS_PATH}` | IA path | `ai/reviews/impact-analysis-IA-20261207-001.md` |
| `{REVIEW_REPORT_PATH}` | Review report path | `ai/reviews/change-cr-20261207-001-v0.1.md` |

---

## 5. Quality Gates Reference

- `ai/quality-gates.md#change` — Change gate
- `ai/quality-gates.md#common` — Common gate
- `ai/quality-gates.md#decision` — NEED_HUMAN handling
- `ai/quality-gates.md#approval` — Human Approval requirements

---

## 6. Templates & Contexts Reference

- `ai/templates/change-request-template.md` (CR template)
- `ai/templates/impact-analysis-template.md` (IA template)
- `ai/templates/traceability-matrix-template.md` (Traceability matrix)
- `ai/templates/qa-template.md` (Q&A template)
- `ai/templates/review-report-template.md` (Review report)
- `ai/rules/global/change-management-rules.md` (Change management rules)
- `ai/rules/global/project-rules.md` (GLOBAL-PROJ-03, 04)
- `ai/context/requirement-context.md`
- `ai/context/architecture.md`

---

## 7. Output Specification

**Artifacts Created:**
1. `ai/reviews/impact-analysis-{IA_ID}.md` — Impact Analysis document
2. `docs/requirements/CR-{CR_ID}.md` — Change Proposal (hoặc ADR proposal)
3. Q&A entries append vào `docs/qa/QA-D{domain}-{shortname}.md`
4. `ai/reviews/change-{cr-id}-{revision}.md` — AI Review Report

**Contents IA:**
- Change Summary
- Backward/Forward Traceability Tables
- 8 Dimensional Analysis
- Risk Assessment
- Re-Approval Plan
- Unknowns/Q&A
- Effort/Timeline

**Next Step:** Human Approval Change Proposal → Apply changes per re-approval plan (re-run create-rd, create-bd, create-dd, implement-code, create-test-case, execute-test as needed)

---

## 8. Stop Conditions

- Không xác định được affected baseline artifact → dừng, cần traceability trước
- Có Unknown quan trọng (blocker) chưa tạo Q&A → dừng, tạo Q&A trước
- Không có re-approval plan rõ ràng → dừng
- Phát hiện breaking change mà không có migration/versioning strategy → dừng, cần design
- Phát hiện secret/dữ liệu thật trong analysis → FAIL, mask, báo security

---

## Review & Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-PROMPT-ANALYZE-CR v1.0 / Draft 2026-12-07 | **PENDING** | - | - | - |