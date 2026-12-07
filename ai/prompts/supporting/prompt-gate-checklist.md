# Prompt Gate Checklist Mapping — Gate to Checklist/File Reference for HRM SDLC

| Metadata | Giá trị |
|---|---|
| Prompt ID | PROMPT-SUPPORTING-06 |
| Version | 1.0 |
| Status | **Approved v1.0** |
| Skill | (Supporting — used by all prompts as reference) |
| Phase | All Gates |

---

## 1. System Prompt

Bạn là AI Assistant cho dự án HRM. File này là **bảng tra cứu nhanh (reference)** mapping từng Quality Gate đến:
- Checklist file bắt buộc chạy
- Template file để đối chiếu
- Quality Gates section
- Rule file liên quan

Sử dụng file này để xác định checklist/template nào áp dụng cho gate đang thực hiện.

---

## 2. User Prompt Template (Reference Table)

> **LƯU Ý**: File này là reference — không phải prompt thực thi. Copy thông tin cần thiết vào prompt khác.

---

## 3. Gate → Checklist/Template/Rule Mapping

| Gate | Phase | Checklist File | Template File(s) | Quality Gates Section | Rule File(s) | Review Skill |
|---|---|---|---|---|---|---|
| **Requirement** | Requirement | `ai/checklists/requirement-review-checklist.md` (Sec 1-5, 13, 18) | `ai/templates/requirement-template.md` | `quality-gates.md#requirement` | `phases/requirement-rules.md` | `review-rd` (covers Requirement) |
| **Q&A** | Requirement | `ai/checklists/requirement-review-checklist.md` (Sec 6-12) | `ai/templates/qa-template.md` | `quality-gates.md#qa` | `phases/requirement-rules.md` | `review-rd` (covers Q&A) |
| **RD** | RD | `ai/checklists/requirement-review-checklist.md` (All 19 sections) | `ai/templates/rd-template.md`, `ai/templates/traceability-matrix-template.md` | `quality-gates.md#rd` | `phases/rd-rules.md`, `phases/requirement-rules.md` | `review-rd` |
| **BD** | BD | `ai/checklists/bd-review-checklist.md` (17 categories) | `ai/templates/bd-template.md`, `ai/templates/traceability-matrix-template.md` | `quality-gates.md#bd` | `phases/bd-rules.md`, `global/architecture-rules.md` | `review-bd` |
| **DD** | DD | `quality-gates.md#dd` checklist (inline) | `ai/templates/dd-template.md`, `ai/templates/openapi-template.md`, `ai/templates/migration-template.md`, `ai/templates/coding-standard-template.md` | `quality-gates.md#dd` | `phases/dd-rules.md`, `global/database-rules.md`, `global/security-rules.md` | `review-dd` |
| **Code** | Code | `quality-gates.md#code` checklist (inline) | `ai/templates/coding-standard-template.md`, `ai/templates/dd-template.md` | `quality-gates.md#code` | `phases/coding-rules.md`, `global/security-rules.md` | `review-code` |
| **Test Case** | Test | `ai/templates/test-case-template.md` validation rules & structure | `ai/templates/test-case-template.md`, `ai/templates/traceability-matrix-template.md` | `quality-gates.md#test-case` | `phases/testing-rules.md` | `review-test-case` |
| **Test Execution** | Test | `quality-gates.md#test` checklist (inline) | `ai/templates/test-case-template.md` (execution record) | `quality-gates.md#test` | `phases/testing-rules.md`, `phases/deployment-rules.md` | `execute-test` |
| **Deployment Design** | Deployment | `ai/templates/deployment-design-template.md` readiness checklist | `ai/templates/deployment-design-template.md`, `ai/templates/traceability-matrix-template.md` | `quality-gates.md#deployment-design` | `phases/deployment-rules.md`, `global/security-rules.md` | `review-deployment-design` |
| **Deployment** | Deployment | `quality-gates.md#deployment` checklist (inline) | - | `quality-gates.md#deployment` | `phases/deployment-rules.md`, `global/security-rules.md` | (Manual/Release Manager) |
| **Change** | Change | `quality-gates.md#change` checklist (inline) | `ai/templates/change-request-template.md`, `ai/templates/impact-analysis-template.md` | `quality-gates.md#change` | `global/change-management-rules.md` | `analyze-change-request` (produces IA) |

---

## 4. Checklist Category Details (Summary)

### Requirement Review Checklist (`requirement-review-checklist.md`) — 19 Sections
1. Source Evidence & Traceability
2. Requirement Classification (FR/NFR/BR/CON/DR)
3. Scope & Out of Scope
4. Gap Detection (12 checks)
5. Q&A Structure & Process
6. Q&A Status Management
7. Q&A Decision Impact Table
8. RD Use Case Completeness (11 sections)
9. Business Rules Separation
10. Acceptance Criteria (Given/When/Then)
11. NFR Measurability
12. Data Requirements (Logical)
13. Authorization Requirements
14. Traceability Matrix (11 cols)
15. Consistency Checks
16. Versioning
17. Design Boundary
18. Self-check (Metadata, Terminology, Secrets)
19. Review Readiness

### BD Review Checklist (`bd-review-checklist.md`) — 17 Categories
1. Requirement Coverage
2. Business Accuracy
3. Business Completeness
4. Human Readability
5. Screen Design
6. Processing Flow
7. Business Rules
8. Exception Handling
9. Data Design (Logical)
10. API Design (Overview)
11. Authorization
12. Cross-section Consistency
13. Traceability
14. DD Readiness
15. Design Boundary
16. **MVP Scope** (Pass: No feature outside approved MVP)
17. **Open Q&A** (Pass: All blocking Q&A Confirmed)

### DD Gate Checklist (`quality-gates.md#dd`) — Key Items
- Component responsibility table complete
- Method specs: all 7 elements (signature, pre/post, logic, exceptions, transaction, concurrency)
- OpenAPI 3.0.3 valid, x-hrm-traceability present
- Physical schema: all columns, PK, FK, index, check, partition
- Flyway migration: metadata complete, per-domain folder
- Transaction: boundary, isolation, rollback, timeout per UC
- Concurrency: strategy per entity/operation
- Frontend component: all 8 elements
- Validation: Bean Validation + custom + frontend mirror
- Security: 9 controls implemented
- Logging/Error: JSON log, exception hierarchy, ProblemDetails
- Data mapping: MapStruct/manual, rules documented
- Test seams: interfaces for all external deps
- Traceability: DD column populated, bidirectional
- No business change from approved RD/BD
- Coding standard compliance

### Code Gate Checklist (`quality-gates.md#code`) — Key Items
- Matches DD/OpenAPI exactly
- No business logic deviation
- Validation implemented per DD
- Authorization enforced per DD
- Error handling per DD (ProblemDetails)
- Logging per DD (JSON, key events)
- Migration files correct (Flyway)
- Unit tests exist for business logic
- Build/lint/type-check pass
- No secrets, no real data
- Traceability: DD↔Code↔Test mapped

### Test Case Gate (`quality-gates.md#test-case`) — Key Items
- TC traces to AC (Given/When/Then)
- Expected result independent of code
- Preconditions, synthetic data, steps, expected, cleanup
- Covers: Happy path, Validation/Boundary, Exception, Authorization, State transition
- Repeatable, isolated
- Database changes have migration validation
- Resource permissions per RD data scope

### Test Execution Gate (`quality-gates.md#test`) — Key Items
- All mandatory TC executed
- PASS/FAIL/BLOCKED/NOT RUN recorded with evidence
- Defects linked to affected ID
- Coverage reported
- No environment/flaky failures misclassified
- Human Approval before Deployment

### Deployment Design Gate (`quality-gates.md#deployment-design`) — Key Items
- AWS mapping complete (S3, CloudFront, ECR, ECS Fargate, RDS, ALB, CloudWatch, CFN)
- GitHub Actions: build/test/package/release with gates
- Secrets: Secrets Manager, least privilege
- TLS/Network: VPC, SG, ALB, Private subnets
- Observability: Logs, Metrics, Traces, Alerts
- Flyway: Sequencing, compatibility, health checks, rollback
- Runbook: Responsibilities, approvals, abort conditions
- Release-readiness checklist (Pending items marked)
- Cost estimate with parameters

### Deployment Gate (`quality-gates.md#deployment`) — Key Items
- Code/Test gates PASS + Human Approved
- Deployment Design PASS + Human Approved
- Build artifact verified (checksum, signature)
- Migration tested on staging
- Rollback tested
- Smoke tests pass
- Monitoring alerts active
- Stakeholder sign-off

### Change Gate (`quality-gates.md#change`) — Key Items
- CR has source, scope, baseline reference
- Impact Analysis complete (all 8 dimensions)
- Backward/Forward traceability done
- Risks assessed with mitigation
- Re-approval plan with approvers
- Unknowns → Q&A created
- Human Approval before applying change

---

## 5. Common Gate Requirements (All Gates)

Per `quality-gates.md#common`:
- [ ] Upstream approvals verified (correct version, scope, approver, timestamp)
- [ ] No secret/real data in artifact
- [ ] Terminology per `ai/context/glossary.md`
- [ ] Traceability matrix updated (no orphan, no fake link)
- [ ] Self-check completed by Creator
- [ ] Review Report created by Independent Reviewer
- [ ] No Critical/Major/NEED_HUMAN findings open
- [ ] Minor findings documented with impact
- [ ] Human Approval record complete (7 fields)

---

## 6. Decision Gate (`quality-gates.md#decision`)

| Finding Severity | Gate Result | Action |
|---|---|---|
| Critical | **FAIL** | Fix → Re-review → Human Approve |
| Major | **FAIL** | Fix → Re-review → Human Approve |
| Minor | **PASS** (with impact doc) | Document, proceed |
| NEED_HUMAN | **BLOCK** | Human answer → Re-review → Human Approve |
| No findings + all checks pass | **PASS** | Human Approve |

**AI Review PASS ≠ Human Approval** — luôn cần Human Approval.

---

## 7. Approval Gate (`quality-gates.md#approval`)

Human Approval Record **bắt buộc 7 trường**:
1. Stage/Scope/Version
2. Approver (thẩm quyền thực tế)
3. Timestamp + Timezone
4. Decision (APPROVE / REQUEST CHANGES / REJECT)
5. Review Link (ai/reviews/...)
6. Evidence (checklist passed, findings resolved)
7. Accepted Minor/conditions (nếu có)

Thiếu evidence → Pending. AI không ghi Approve.

---

## 8. Failure Gate (`quality-gates.md#failure`)

FAIL handling:
- Finding Critical/Major/NEED_HUMAN → FAIL
- Fix task riêng (revision mới) — không sửa trong review
- Independent Reviewer re-review **cả finding cũ + mới**
- PASS → Human Approve exact revision
- Reviewer không tự sửa target, không tự gọi fixer

---

## 9. Placeholders Definition (Reference Only)

| Placeholder | Mô tả | Used In |
|---|---|---|
| `{GATE_NAME}` | Tên gate (Requirement, QA, RD, BD, DD, Code, Test Case, Test, Deployment Design, Deployment, Change) | All prompts |
| `{CHECKLIST_FILE}` | Path checklist file | All prompts |
| `{TEMPLATE_FILE}` | Path template file | Creation prompts |
| `{QUALITY_GATES_SECTION}` | Section trong quality-gates.md | All prompts |
| `{RULE_FILE}` | Path rule file | All prompts |
| `{REVIEW_SKILL}` | Skill name cho review | Review prompts |

---

## 10. Quality Gates Reference

- `ai/quality-gates.md` (all sections)
- `ai/checklists/requirement-review-checklist.md`
- `ai/checklists/bd-review-checklist.md`
- `ai/rules/phases/review-rules.md`

---

## 11. Templates & Contexts Reference

All template files listed in Section 3 mapping table.

---

## 12. Output Specification

File này là **reference document** — không có output artifact.

---

## 13. Stop Conditions

N/A (reference file)

---

## Review & Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-PROMPT-GATE-CHECKLIST v1.0 / Draft 2026-12-07 | **PENDING** | - | - | - |