# Prompt Creation Plan — HRM Standard SDLC Prompts

| Metadata | Giá trị |
|---|---|
| Document ID | PROMPT-PLAN-HRM |
| Version | 1.0 |
| Status | **Draft — Pending Human Approval** |
| Created | 2026-12-07 UTC+7 |
| Author | AI (Claude Opus 5.5) |

---

## 1. Mục đích

Tạo 22 standard prompt trong thư mục `ai/prompts/` để hỗ trợ quy trình SDLC AI-driven của HRM. Mỗi prompt là một file markdown có cấu trúc chuẩn, chứa system prompt, user prompt template với placeholders, và hướng dẫn thực thi cho từng skill SDLC.

---

## 2. Phân loại 22 Prompt

### 2.1 Creation Prompts (8) — `ai/prompts/creation/`

| # | Prompt ID | Skill Mapping | Input Artifacts | Output Artifacts | Dependencies |
|---|---|---|---|---|---|
| 1 | `prompt-analyze-requirement.md` | analyze-requirement | Stakeholder needs, Domain scope, Context files | Requirement draft, Q&A draft | ai/context/*, requirement-template.md, qa-template.md |
| 2 | `prompt-create-rd.md` | create-rd | Approved Requirement, Approved Q&A, PERM Matrix | RD draft | requirement-template.md, rd-template.md, traceability-matrix-template.md |
| 3 | `prompt-create-bd.md` | create-bd | Approved RD, Approved Requirement/Q&A | BD draft | bd-template.md, design-principles.md |
| 4 | `prompt-create-dd.md` | create-dd | Approved BD, Approved RD, ADR | DD draft, OpenAPI draft | dd-template.md, openapi-template.md, migration-template.md |
| 5 | `prompt-implement-code.md` | implement-code | Approved DD, OpenAPI, ADR | Source code, Migration, Unit tests | coding-standard-template.md, dd-template.md |
| 6 | `prompt-create-test-case.md` | create-test-case | Approved AC, BD, DD, Code | Test Case spec, Coverage matrix | test-case-template.md, traceability-matrix-template.md |
| 7 | `prompt-analyze-change-request.md` | analyze-change-request | Change Request, Baseline, Traceability | Change Proposal, Impact Analysis | change-request-template.md, impact-analysis-template.md |
| 8 | `prompt-create-deployment-design.md` | create-deployment-design | Approved NFR, BD, DD, ADR | Deployment Design, Runbook | deployment-design-template.md |

### 2.2 Review Prompts (7) — `ai/prompts/review/`

| # | Prompt ID | Skill Mapping | Input Artifacts | Output Artifacts | Dependencies |
|---|---|---|---|---|---|
| 9 | `prompt-review-rd.md` | review-rd | RD draft, Approved Requirement/Q&A/PERM | Review Report | review-report-template.md, requirement-review-checklist.md |
| 10 | `prompt-review-bd.md` | review-bd | BD draft, Approved upstream | Review Report | review-report-template.md, bd-review-checklist.md |
| 11 | `prompt-review-dd.md` | review-dd | DD draft, OpenAPI draft, Approved upstream | Review Report | review-report-template.md, dd-template.md |
| 12 | `prompt-review-code.md` | review-code | Code changes, Approved DD/OpenAPI | Review Report | review-report-template.md, coding-standard-template.md |
| 13 | `prompt-review-test-case.md` | review-test-case | Test Case draft, Approved upstream | Review Report | review-report-template.md, test-case-template.md |
| 14 | `prompt-review-deployment-design.md` | review-deployment-design | Deployment Design draft, Approved upstream | Review Report | review-report-template.md, deployment-design-template.md |
| 15 | `prompt-execute-test.md` | execute-test | Approved Test Cases, Approved Code | Test Execution Report | review-report-template.md, test-case-template.md |

### 2.3 Supporting Prompts (7) — `ai/prompts/supporting/`

| # | Prompt ID | Purpose | Used By |
|---|---|---|---|
| 16 | `prompt-placeholders.md` | Định nghĩa chuẩn các placeholder (DOMAIN_ID, FUNCTION_ID, INPUT_PATH, REVISION, APPROVAL_EVIDENCE, etc.) | All prompts |
| 17 | `prompt-traceability-matrix.md` | Hướng dẫn điền traceability matrix 11 cột | create-rd, create-bd, create-dd, create-test-case, analyze-change-request |
| 18 | `prompt-qa-creation.md` | Hướng dẫn tạo Q&A theo template 11 trường | analyze-requirement, all review prompts |
| 19 | `prompt-impact-analysis.md` | Hướng dẫn tạo Impact Analysis | analyze-change-request, all creation prompts (khi sửa baseline) |
| 20 | `prompt-review-finding.md` | Format finding chuẩn (FIND-{GATE}-{NNN}, severity, evidence) | All review prompts |
| 21 | `prompt-gate-checklist.md` | Mapping gate → checklist/file | All prompts (reference) |
| 22 | `prompt-approval-record.md` | Format Human Approval record (7 trường bắt buộc) | All prompts |

---

## 3. Cấu trúc chuẩn mỗi Prompt File

Mỗi file prompt tuân thủ cấu trúc sau:

```markdown
# {Prompt Title}

| Metadata | Giá trị |
|---|---|
| Prompt ID | PROMPT-{CATEGORY}-{NN} |
| Version | 1.0 |
| Status | Draft / Approved |
| Skill | {skill-name} |
| Phase | {SDLC Phase} |

---

## 1. System Prompt
[System instructions for AI agent]

## 2. User Prompt Template
[Template với placeholders như {DOMAIN_ID}, {FUNCTION_ID}, {INPUT_PATH}, {REVISION}, {APPROVAL_EVIDENCE}, {UPSTREAM_APPROVALS}, {SCOPE}, {TRACEABILITY_MATRIX}, {QA_LIST}, {IMPACT_ANALYSIS}, {CHECKLIST_RESULTS}, {FINDINGS}, {APPROVAL_RECORD}]

## 3. Placeholders Definition
[Bảng định nghĩa từng placeholder, ví dụ, required/optional]

## 4. Execution Steps
[Các bước thực thi theo skill]

## 5. Quality Gates Reference
[Link đến quality-gates.md gate liên quan]

## 6. Templates & Contexts Reference
[Danh sách template/context file liên quan]

## 7. Output Specification
[Định dạng output mong đợi]

## 8. Stop Conditions
[Điều kiện dừng theo skill]
```

---

## 4. Placeholders chuẩn toàn hệ thống

| Placeholder | Mô tả | Ví dụ | Required |
|---|---|---|---|
| `{DOMAIN_ID}` | Domain identifier | D01, D02, D03, D04, D05 | Yes |
| `{FUNCTION_ID}` | Function identifier | BD-D01-FN-01, DD-D01-SVC-03 | Conditional |
| `{REQUIREMENT_ID}` | Requirement ID | REQ-D01-05 | Conditional |
| `{RD_ID}` | RD identifier | RD-D01-LOGIN | Conditional |
| `{BD_ID}` | BD identifier | BD-D01-LOGIN | Conditional |
| `{DD_ID}` | DD identifier | DD-D01-LOGIN | Conditional |
| `{INPUT_PATH}` | Đường dẫn artifact input | docs/requirements/REQ-D01-LOGIN.md | Yes |
| `{OUTPUT_PATH}` | Đường dẫn artifact output | docs/rd/RD-D01-LOGIN.md | Yes |
| `{REVISION}` | Revision/hash artifact | v0.3, abc123def | Yes |
| `{UPSTREAM_APPROVALS}` | Danh sách upstream đã approve | REQ-D01-LOGIN v1.0 (Approved 2026-12-06), QA-D01-01 Confirmed | Yes |
| `{APPROVAL_EVIDENCE}` | Bằng chứng approval (approver, timestamp, scope) | minhquyen3031994, 2026-12-06 14:30 UTC+7, REQ-D01-LOGIN v1.0 | Yes |
| `{SCOPE}` | Phạm vi task | D01 Login, D02 Employee CRUD | Yes |
| `{TRACEABILITY_MATRIX}` | Ma trận traceability (11 cột) | Markdown table | Conditional |
| `{QA_LIST}` | Danh sách Q&A liên quan | QA-D01-01 Confirmed, QA-D01-02 Open | Conditional |
| `{IMPACT_ANALYSIS}` | Impact Analysis ID | IA-20261206-001 | Conditional |
| `{CHECKLIST_RESULTS}` | Kết quả checklist | ✅/❌/⚠️/N/A per item | Review prompts |
| `{FINDINGS}` | Các finding đã phát hiện | FIND-RD-001 Major... | Review prompts |
| `{APPROVAL_RECORD}` | Bản ghi Human Approval | Approver, Decision, Timestamp, Scope, Evidence | Output |

---

## 5. Thứ tự thực hiện (Dependencies)

```
STEP 1: prompt-placeholders.md (foundation)
    ↓
STEP 2: prompt-traceability-matrix.md, prompt-qa-creation.md, prompt-impact-analysis.md, prompt-review-finding.md, prompt-gate-checklist.md, prompt-approval-record.md (supporting)
    ↓
STEP 3: Creation prompts (8) — có thể song song
    ↓
STEP 4: Review prompts (7) — cần creation prompts đã xong
    ↓
STEP 5: prompt-execute-test.md (cuối cùng)
```

---

## 6. Quality Gates & Checklist Mapping

| Gate | Checklist File | Template File | Quality Gates Section |
|---|---|---|---|
| Requirement | requirement-review-checklist.md (Sec 1-5,13,18) | requirement-template.md | quality-gates.md#requirement |
| Q&A | requirement-review-checklist.md (Sec 6-12) | qa-template.md | quality-gates.md#qa |
| RD | requirement-review-checklist.md (All) | rd-template.md | quality-gates.md#rd |
| BD | bd-review-checklist.md (17 items) | bd-template.md | quality-gates.md#bd |
| DD | quality-gates.md#dd checklist | dd-template.md, openapi-template.md | quality-gates.md#dd |
| Code | quality-gates.md#code checklist | coding-standard-template.md | quality-gates.md#code |
| Test Case | test-case-template.md validation rules | test-case-template.md | quality-gates.md#test-case |
| Test Execution | quality-gates.md#test checklist | test-case-template.md | quality-gates.md#test |
| Deployment Design | deployment-design-template.md readiness | deployment-design-template.md | quality-gates.md#deployment-design |
| Deployment | quality-gates.md#deployment checklist | - | quality-gates.md#deployment |
| Change | quality-gates.md#change checklist | change-request-template.md, impact-analysis-template.md | quality-gates.md#change |

---

## 7. Kế hoạch tạo file (22 files)

| Order | File Path | Category | Est. Lines | Priority |
|---|---|---|---|---|
| 1 | ai/prompts/supporting/prompt-placeholders.md | Supporting | ~150 | P0 |
| 2 | ai/prompts/supporting/prompt-traceability-matrix.md | Supporting | ~200 | P0 |
| 3 | ai/prompts/supporting/prompt-qa-creation.md | Supporting | ~180 | P0 |
| 4 | ai/prompts/supporting/prompt-impact-analysis.md | Supporting | ~180 | P0 |
| 5 | ai/prompts/supporting/prompt-review-finding.md | Supporting | ~150 | P0 |
| 6 | ai/prompts/supporting/prompt-gate-checklist.md | Supporting | ~200 | P0 |
| 7 | ai/prompts/supporting/prompt-approval-record.md | Supporting | ~150 | P0 |
| 8 | ai/prompts/creation/prompt-analyze-requirement.md | Creation | ~300 | P1 |
| 9 | ai/prompts/creation/prompt-create-rd.md | Creation | ~350 | P1 |
| 10 | ai/prompts/creation/prompt-create-bd.md | Creation | ~350 | P1 |
| 11 | ai/prompts/creation/prompt-create-dd.md | Creation | ~400 | P1 |
| 12 | ai/prompts/creation/prompt-implement-code.md | Creation | ~300 | P1 |
| 13 | ai/prompts/creation/prompt-create-test-case.md | Creation | ~300 | P1 |
| 14 | ai/prompts/creation/prompt-analyze-change-request.md | Creation | ~300 | P1 |
| 15 | ai/prompts/creation/prompt-create-deployment-design.md | Creation | ~350 | P1 |
| 16 | ai/prompts/review/prompt-review-rd.md | Review | ~300 | P2 |
| 17 | ai/prompts/review/prompt-review-bd.md | Review | ~300 | P2 |
| 18 | ai/prompts/review/prompt-review-dd.md | Review | ~300 | P2 |
| 19 | ai/prompts/review/prompt-review-code.md | Review | ~300 | P2 |
| 20 | ai/prompts/review/prompt-review-test-case.md | Review | ~300 | P2 |
| 21 | ai/prompts/review/prompt-review-deployment-design.md | Review | ~300 | P2 |
| 22 | ai/prompts/review/prompt-execute-test.md | Review | ~300 | P2 |

**Total estimado: ~6,500 lines**

---

## 8. Human Approval Required

**APPROVE PROMPT CREATION PLAN** hoặc **REQUEST CHANGES** hoặc **REJECT**

Plan này cần được Human Approve trước khi tiến hành STEP 3 (Create Prompts).

---

## 9. Review & Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-PROMPT-PLAN v1.0 / Draft 2026-12-07 | **PENDING** | - | - | - |