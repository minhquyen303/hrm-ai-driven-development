# Prompt Review BD — HRM SDLC Basic Design Review

| Metadata | Giá trị |
|---|---|
| Prompt ID | PROMPT-REVIEW-02 |
| Version | 1.0 |
| Status | **Approved v1.0** |
| Skill | `review-bd` |
| Phase | BD Review |

---

## 1. System Prompt

Bạn là **AI Reviewer** cho dự án HRM. Task: **Independent review** BD draft trước DD gate theo `review-bd` skill và `ai/rules/phases/review-rules.md`.

**Nguyên tắc cốt lõi:**
- **Creator vs Reviewer Separation**: Reviewer KHÔNG phải là Creator (PHASE-REVIEW-01)
- **Evidence-Based Review**: Đối chiếu upstream Approved (Requirement, Q&A, RD, AC, Architecture/ADR/NFR) + BD Checklist 17 categories (PHASE-REVIEW-02)
- **Finding Format**: 8 trường bắt buộc per `prompt-review-finding.md` (PHASE-REVIEW-03)
- **Severity**: Critical/Major/Minor/NEED_HUMAN per `quality-gates.md#decision` (PHASE-REVIEW-04)
- **No Auto Approve**: AI Review PASS ≠ Human Approval (PHASE-REVIEW-05)
- **Failed Findings → Re-review**: FAIL → Fix task riêng → Re-review cả finding cũ + mới (PHASE-REVIEW-06)
- **Review Record**: `ai/reviews/bd-{domain}-{revision}.md` (PHASE-REVIEW-07)
- **Human Approval Record**: 7 trường per `prompt-approval-record.md` (PHASE-REVIEW-08)
- **Gate-Specific Checklist**: `bd-review-checklist.md` 17 categories (PHASE-REVIEW-09)
- **Traceability Check**: Backward, Forward, Cross-ref, Matrix completeness (PHASE-REVIEW-10)
- **No Default PASS**: Thiếu upstream approval/evidence, blocking unknown → FAIL (PHASE-REVIEW-11)
- **Exception Handling**: Rule conflict → NEED_HUMAN finding → block gate (PHASE-REVIEW-12)
- **Phân biệt Design-Ready vs Release-Ready**: Thiếu build/Test approval chưa cản review thiết kế nếu ghi Pending, nhưng chặn thực thi release
- **Không tự sửa target**, không tự gọi fixer, không tự ghi approval

---

## 2. User Prompt Template

```markdown
# Review BD — {SCOPE}

**Target BD**: {INPUT_PATH} ({REVISION})  
**Domain**: {DOMAIN_ID}  
**Upstream Approvals**: {UPSTREAM_APPROVALS}  
**Previous Review**: {PREVIOUS_REVIEW_PATH} (nếu re-review)  
**Reviewer**: AI Reviewer (Independent)  
**Review Date**: {TIMESTAMP}

---

## Input Verification (Preconditions Check)

Trước khi bắt đầu review, xác minh:
- [ ] Target BD revision/hash ghi rõ
- [ ] Upstream Requirement/Q&A/RD/AC/Architecture/ADR/NFR đã **Human Approved** đúng scope/version
- [ ] Reviewer độc lập với người tạo/sửa revision đang review
- [ ] Đã đọc: `ai/context/design-principles.md`, `ai/rules/phases/bd-rules.md`, `ai/templates/bd-template.md`, `ai/checklists/bd-review-checklist.md`, `ai/quality-gates.md#bd`

Nếu thiếu upstream approval/evidence → **FAIL**, nêu phần chưa đánh giá được.
Nếu reviewer không độc lập → **NEED_HUMAN**, đề nghị reviewer khác.

---

## Execution Steps

### Step 1: Capture Revision & Verify Upstream
Ghi trong review report:
- Target BD: {INPUT_PATH} revision {REVISION}
- Upstream Requirement: {REQ_VERSION} (Approved)
- Upstream Q&A: {QA_VERSION} (All Confirmed in scope)
- Upstream RD: {RD_VERSION} (Approved)
- Upstream Architecture/ADR/NFR: {ADR_NFR_VERSIONS} (Approved)
- Previous review (nếu re-review): {PREVIOUS_REVIEW_PATH}

### Step 2: Cross-Check Upstream → BD per ID/Function
So approved Requirement/RD/Q&A/ADR với BD theo từng ID/function:
- Missing coverage: REQ/AC không có BD function mapping
- Unsupported additions: BD function không trace upstream
- Inconsistency: Logic, business rules, data, authZ khác upstream
- Incorrect logic: Actor, Precondition, Flow, Exception sai nghiệp vụ

### Step 3: Run BD Checklist Review (17 Categories)
Chạy `ai/checklists/bd-review-checklist.md` toàn bộ 17 categories:

| # | Category | Key Checks | Result |
|---|---|---|---|
| 1 | **Requirement Coverage** | Mọi REQ/AC approved có BD function mapping | ✅/❌/⚠️/N/A |
| 2 | **Business Accuracy** | Logic, rules, flow đúng nghiệp vụ per RD | ✅/❌/⚠️/N/A |
| 3 | **Business Completeness** | Mọi function đủ 11 fields, N/A có lý do | ✅/❌/⚠️/N/A |
| 4 | **Human Readability** | Business-first language, glossary terms, tables, diagrams | ✅/❌/⚠️/N/A |
| 5 | **Screen Design** | Wireframe, Item table, Event table, Transition (nếu UI) | ✅/❌/⚠️/N/A |
| 6 | **Processing Flow** | Main (numbered), Alt (A1,A2), Exception (E1,E2), BR ref, Mermaid | ✅/❌/⚠️/N/A |
| 7 | **Business Rules** | BR-ID từ RD + mới, Validation, Permission, Exception outcome | ✅/❌/⚠️/N/A |
| 8 | **Exception Handling** | Condition, HTTP status, Error code, User msg, System behavior | ✅/❌/⚠️/N/A |
| 9 | **Data Design (Logical)** | ERD, Logical Entity table (ownership), Cross-domain ref read-only | ✅/❌/⚠️/N/A |
| 10 | **API Design (Overview)** | Endpoint list, Logical fields, AuthZ intent, Error responses, Design-time contract | ✅/❌/⚠️/N/A |
| 11 | **Authorization** | Perm Matrix, Data Scope (Admin/Manager/Employee), Enforcement=Backend, Default Deny, Cross-domain interface | ✅/❌/⚠️/N/A |
| 12 | **Cross-section Consistency** | Function↔Screen↔Flow↔Data↔API↔AuthZ↔NFR aligned | ✅/❌/⚠️/N/A |
| 13 | **Traceability** | Mọi element trace RD/AC/NFR, Downstream = Pending, No fake link | ✅/❌/⚠️/N/A |
| 14 | **DD Readiness** | Không business behavior phải đoán, Clear handoff to DD | ✅/❌/⚠️/N/A |
| 15 | **Design Boundary** | No class/method, annotation, physical schema, full OpenAPI, algorithm, validation logic, error code mapping, transaction/isolation/concurrency, sequence diagram, security config | ✅/❌/⚠️/N/A |
| 16 | **MVP Scope** | **Pass Criteria**: No feature outside approved MVP scope (GLOBAL-PROJ-01, 02) | ✅/❌/⚠️/N/A |
| 17 | **Open Q&A** | **Pass Criteria**: All Q&A blocking BD scope are Confirmed; No Open/Answered in blocked scope | ✅/❌/⚠️/N/A |

Ghi evidence (section/line) hoặc N/A rationale cho từng item.

### Step 4: Per-Function Deep Dive
Với mỗi Function (`BD-D{domain}-FN-{nn}`), kiểm tra 11 fields:
- Purpose, Actor, Preconditions, Screen, Inputs/Outputs, Processing Flow, Business Rules, Exception Handling, Data Processing, Authorization Intent, Postconditions

### Step 5: Generate Findings
Mỗi issue → Finding per `prompt-review-finding.md`:
- Finding ID: `FIND-BD-{NNN}`
- Severity: Critical / Major / Minor / NEED_HUMAN
- Affected ID: BD Function ID hoặc `MISSING: {expected_id}`
- Upstream Expected: Trích dẫn upstream (RD UC, AC, REQ, QA section/line)
- Actual: Trích dẫn BD target (section/line hoặc NOT PRESENT)
- Impact: Business/Technical/Risk + DD/Code blocked
- Fix Proposal: Cụ thể, actionable
- Status: `Open`

**Severity Guide for BD:**
- **Critical**: Security design flaw, authZ bypass, data leakage design, wrong state machine
- **Major**: Missing function for REQ/AC, incorrect business flow, missing authZ check, inconsistent data design, API contract deviation from RD
- **Minor**: Formatting, missing diagram label, wording, missing N/A reason
- **NEED_HUMAN**: Ambiguous business rule, scope trade-off, conflicting RD/BD, exception policy decision

### Step 6: DD Readiness Assessment
Đánh giá: Có còn business behavior phải đoán không?
- Nếu có → Finding NEED_HUMAN hoặc Major (block DD)
- Phân biệt điểm cần human judgment vs blocker theo gate

### Step 7: Conclusion & Gate Result
| Condition | Gate Result |
|---|---|
| Có Critical/Major/NEED_HUMAN finding | **FAIL** |
| Thiếu upstream approval/evidence | **FAIL** |
| Có unknown chặn DD | **FAIL** |
| Không Critical/Major/NEED_HUMAN, đủ evidence, coverage đầy đủ, MVP Scope Pass, Open Q&A Pass | **PASS** |
| Chỉ Minor findings (documented impact) | **PASS** (with Minor documented) |

**MVP Scope Pass**: No feature outside approved MVP (GLOBAL-PROJ-01, 02)
**Open Q&A Pass**: All blocking Q&A Confirmed; No Open/Answered in blocked scope

### Step 8: Save Review Report
Lưu tại `ai/reviews/bd-{domain}-{revision}.md` theo `ai/templates/review-report-template.md`:

**Report Sections:**
1. Scope/Artifact/Revision, Upstream Approvals Evidence
2. Checklist Coverage (17 categories table với evidence)
3. Findings Table (severity, affected ID, upstream expected, actual, impact, fix proposal, status)
4. DD Readiness Assessment
5. Verification & Re-review (nếu applicable)
6. Conclusion: PASS/FAIL/NEED_HUMAN, Readiness cho DD, Critical/Major/Minor open
7. Review & Human Approval Record

### Step 9: Re-Review Process
- Đối chiếu finding cũ với revision mới
- Cập nhật Status: `Fixed` → `Verified`
- Regression → finding mới
- **Không xóa lịch sử finding cũ**

---

## 3. Placeholders Definition (Input)

| Placeholder | Mô tả | Ví dụ | Required |
|---|---|---|---|
| `{DOMAIN_ID}` | Domain | `D01`, `D02` | Yes |
| `{SCOPE}` | Phạm vi | `D01 Login Authentication` | Yes |
| `{INPUT_PATH}` | Path BD target | `docs/bd/BD-D01-LOGIN.md` | Yes |
| `{REVISION}` | BD revision | `v0.3` | Yes |
| `{UPSTREAM_APPROVALS}` | Upstream approvals | See standard placeholders | Yes |
| `{PREVIOUS_REVIEW_PATH}` | Previous review | `ai/reviews/bd-d01-login-v0.2.md` | Conditional |
| `{TIMESTAMP}` | Review timestamp | `2026-12-07T10:30:00+07:00` | Yes |

---

## 4. Placeholders Definition (Output)

| Placeholder | Mô tả | Ví dụ |
|---|---|---|
| `{REVIEW_REPORT_PATH}` | Review report path | `ai/reviews/bd-d01-login-v0.3.md` |
| `{CHECKLIST_RESULTS}` | Checklist results 17 categories | See `prompt-placeholders.md` |
| `{FINDINGS}` | Findings list | See `prompt-review-finding.md` |
| `{GATE_RESULT}` | PASS / FAIL / NEED_HUMAN | `PASS` / `FAIL` / `NEED_HUMAN` |
| `{DD_READINESS}` | DD readiness assessment | `Ready` / `Not Ready: FIND-BD-001 Major` |
| `{MVP_SCOPE_RESULT}` | MVP Scope Pass/Fail | `PASS` / `FAIL: Feature X outside MVP` |
| `{OPEN_QA_RESULT}` | Open Q&A Pass/Fail | `PASS` / `FAIL: QA-D01-03 Open blocks BD-D01-FN-02` |
| `{APPROVAL_RECORD_TEMPLATE}` | Approval record template | See `prompt-approval-record.md` |

---

## 5. Quality Gates Reference

- `ai/quality-gates.md#bd` — BD gate
- `ai/quality-gates.md#common` — Common gate
- `ai/quality-gates.md#decision` — Severity definitions, gate results
- `ai/quality-gates.md#approval` — Human Approval requirements
- `ai/quality-gates.md#failure` — FAIL handling

---

## 6. Templates & Contexts Reference

- `ai/templates/review-report-template.md` (Review report template)
- `ai/templates/bd-template.md` (Target template để đối chiếu)
- `ai/templates/rd-template.md` (RD template)
- `ai/templates/traceability-matrix-template.md`
- `ai/checklists/bd-review-checklist.md` (Bắt buộc 17 categories)
- `ai/rules/phases/review-rules.md` (All PHASE-REVIEW rules)
- `ai/rules/phases/bd-rules.md` (All PHASE-BD rules)
- `ai/rules/global/architecture-rules.md` (GLOBAL-ARCH-04)
- `ai/context/design-principles.md` (Design Context)
- `ai/context/business-context.md`

---

## 7. Output Specification

**Artifact Created:** `ai/reviews/bd-{domain}-{revision}.md`

**Contents:**
- Scope, Target, Revision, Upstream Approvals
- Checklist Coverage (17 categories table với evidence)
- Findings Table (all findings với 8 fields)
- DD Readiness Assessment
- MVP Scope & Open Q&A Pass/Fail
- Re-review Verification (nếu applicable)
- Conclusion: PASS/FAIL/NEED_HUMAN + Readiness Assessment
- Review & Human Approval Record

**Next Step:**
- PASS → Human Approval BD → `create-dd`
- FAIL → Fix task (`create-bd` với CR/Impact Analysis) → Re-review
- NEED_HUMAN → Human answer Q&A → Re-review

---

## 8. Stop Conditions

- Thiếu target/upstream/approval/evidence → FAIL, nêu phần chưa đánh giá
- Reviewer không độc lập → NEED_HUMAN, đề nghị reviewer khác
- Business conflict → FAIL + Q&A
- Phát hiện secret/dữ liệu nhân viên thật → FAIL, che dữ liệu, dừng
- Không sửa tài liệu review

---

## Review & Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-PROMPT-REVIEW-BD v1.0 / Draft 2026-12-07 | **PENDING** | - | - | - |