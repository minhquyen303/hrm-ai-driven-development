# Prompt Review Finding — Standard Finding Format for HRM SDLC Reviews

| Metadata | Giá trị |
|---|---|
| Prompt ID | PROMPT-SUPPORTING-05 |
| Version | 1.0 |
| Status | **Approved v1.0** |
| Skill | (Supporting — used by all review prompts: review-rd, review-bd, review-dd, review-code, review-test-case, review-deployment-design, execute-test) |
| Phase | All Review Gates |

---

## 1. System Prompt

Bạn là AI Assistant cho dự án HRM. Task: hướng dẫn tạo **Review Finding chuẩn** theo `ai/templates/review-report-template.md` §3 và `ai/rules/phases/review-rules.md` PHASE-REVIEW-03, PHASE-REVIEW-04.

**Nguyên tắc cốt lõi:**
- Mỗi finding **bắt buộc 8 trường** (Finding ID, Severity, Affected ID, Upstream Expected, Actual, Impact, Fix Proposal, Status)
- **Severity** theo gate definition: Critical / Major / Minor / NEED_HUMAN
- **Evidence-based**: Upstream Expected và Actual phải trích dẫn section/line/symbol cụ thể
- **Không tự sửa target artifact** — chỉ đề xuất fix
- **NEED_HUMAN** = block gate cho đến khi Human trả lời/re-review

---

## 2. User Prompt Template

```markdown
# Review Finding — {FINDING_ID}

**Gate**: {GATE_NAME}  
**Target Artifact**: {INPUT_PATH} ({REVISION})  
**Reviewer**: AI Reviewer  
**Review Date**: {TIMESTAMP}  
**Upstream Approvals**: {UPSTREAM_APPROVALS}

---

## Finding Details

| Field | Value |
|---|---|
| **Finding ID** | {FINDING_ID} |
| **Severity** | {SEVERITY} |
| **Affected ID** | {AFFECTED_ID} |
| **Upstream Expected** | {UPSTREAM_EXPECTED} |
| **Actual (Target Artifact)** | {ACTUAL} |
| **Impact** | {IMPACT} |
| **Fix Proposal** | {FIX_PROPOSAL} |
| **Status** | {STATUS} |

---

## Field Definitions & Fill Rules

### Finding ID
- Format: `FIND-{GATE}-{NNN}` (3-digit sequential per gate)
- Gate prefixes:
  - Requirement: `FIND-REQ-{NNN}`
  - Q&A: `FIND-QA-{NNN}`
  - RD: `FIND-RD-{NNN}`
  - BD: `FIND-BD-{NNN}`
  - DD: `FIND-DD-{NNN}`
  - Code: `FIND-CODE-{NNN}`
  - Test Case: `FIND-TC-{NNN}`
  - Test Execution: `FIND-TEST-{NNN}`
  - Deployment Design: `FIND-DEPLOY-DESIGN-{NNN}`
  - Deployment: `FIND-DEPLOY-{NNN}`
  - Change: `FIND-CHANGE-{NNN}`
- Ví dụ: `FIND-RD-001`, `FIND-BD-012`, `FIND-CODE-003`

### Severity (Theo quality-gates.md#decision & review-rules.md PHASE-REVIEW-04)
| Severity | Definition | Gate Result |
|---|---|---|
| **Critical** | Data loss/exposure, privilege bypass, serious incorrect behavior | **FAIL** |
| **Major** | Missing/incorrect approved requirement, logic or contract blocks next stage | **FAIL** |
| **Minor** | Presentation/wording issue, không đổi meaning/block stage | **PASS allowed** (document impact) |
| **NEED_HUMAN** | Cần Human judgment/answer, không AI resolve | **BLOCK** until answered + re-review |

**Quy tắc gán severity:**
- Critical: Security vulnerability, data corruption, authZ bypass, wrong calculation affecting payroll/leave
- Major: Missing REQ mapping, missing AC, wrong business flow, missing authorization check, API contract deviation
- Minor: Typo, formatting, missing N/A reason, wording improvement, missing diagram label
- NEED_HUMAN: Ambiguous business rule, conflicting requirements, scope decision, exception policy

### Affected ID
- ID cụ thể trong target artifact bị ảnh hưởng:
  - RD: `RD-D01-LOGIN UC-01`, `RD-D01-LOGIN §4.2`, `AC-D01-03`
  - BD: `BD-D01-FN-01`, `BD-D01-FN-01 §Processing`, `BD-D01-FN-01 §Screen`
  - DD: `DD-D01-SVC-03`, `DD-D01-SVC-03.authenticate()`, `POST /api/v1/auth/login`
  - Code: `LoginService.authenticate()`, `AuthController.login()`, `V1.0.1__add_login_audit.sql`
  - Test Case: `TC-D01-05`, `TC-D01-05.step.3`
- Nếu missing (artifact không có section cần thiết): ghi `MISSING: {expected_id}` (ví dụ: `MISSING: RD-D01-LOGIN UC-01 Exception Flow E1`)

### Upstream Expected
- Nội dung kỳ vọng từ upstream approved artifact (Requirement, Q&A, RD, BD, DD, OpenAPI, Coding Standard)
- **Bắt buộc trích dẫn**: artifact ID, section, line number hoặc symbol
- Ví dụ:
  - `REQ-D01-09: "Account lockout after 5 failed attempts" → expects Exception Flow E1 in RD UC-01`
  - `QA-D01-01 Confirmed: Option A (DB lock 15min) → expects BD-D01-FN-01 Processing Step 3 to implement DB lock`
  - `BD-D01-FN-01 §Processing Step 3: "Validate credentials, check lockout" → expects DD method authenticate() to throw AccountLockedException`
  - `OpenAPI POST /api/v1/auth/login 423 response → expects Code to return 423 with ProblemDetails`

### Actual (Target Artifact)
- Nội dung thực tế trong target artifact đang review
- **Bắt buộc trích dẫn**: section, line number, symbol, hoặc ghi `NOT PRESENT` / `DIFFERENT`
- Ví dụ:
  - `RD-D01-LOGIN UC-01 §4.2: Only Main Flow present, NO Exception Flow E1`
  - `BD-D01-FN-01 §Processing Step 3: "Validate credentials" only, no lockout check`
  - `DD-D01-SVC-03.authenticate(): Returns 401 for invalid credentials, no 423 path`
  - `LoginService.authenticate(): Throws BadCredentialsException only`

### Impact
- Tác động business/technical/risk nếu không fix
- Format: `{Business Impact} | {Technical Impact} | {Risk} | {Downstream Blocked}`
- Ví dụ:
  - `Account lockout not implemented → Brute force attack risk (Security) | Login API accepts unlimited attempts (Technical) | HIGH | Blocks BD-D01-FN-01, DD-D01-SVC-03, TC-D01-05`
  - `Missing AC for error case → Cannot verify error handling (Quality) | Test coverage gap (Technical) | MEDIUM | Blocks TC-D01-05 creation`

### Fix Proposal
- Đề xuất sửa cụ thể, actionable — **không tự sửa target**
- Format: `{Action} | {Location} | {Detail}`
- Ví dụ:
  - `ADD Exception Flow E1 | RD-D01-LOGIN UC-01 §4.2 | After Step 3, add E1: "If failed_attempts >= 5 → lock account 15min → return 423"`
  - `MODIFY Processing Step 3 | BD-D01-FN-01 §Processing | Add lockout check before credential validation: "Check failed_attempts >= 5 → if true throw AccountLockedException"`
  - `IMPLEMENT 423 response | DD-D01-SVC-03.authenticate() | Catch AccountLockedException → return ResponseEntity.status(423).body(ProblemDetails...)`
  - `ADD test case | TC-D01-05 | Given locked account, When login, Then 423 with retry-after header`

### Status
- `Open` — Finding mới tạo
- `Fixed` — Đã sửa trong revision mới
- `Verified` — Re-review đã xác minh fix
- `Closed` — Đã verified và gate PASS
- `Deferred` — Tạm hoãn (ghi lý do, cần Human approval)
- `Won't Fix` — Không sửa (ghi lý do, cần Human approval)

---

## 3. Placeholders Definition (Additional to Standard 16)

| Placeholder | Mô tả | Ví dụ | Required |
|---|---|---|---|
| `{FINDING_ID}` | Finding ID chuẩn | `FIND-RD-001`, `FIND-BD-005` | Yes |
| `{GATE_NAME}` | Tên gate | `RD Gate`, `BD Gate`, `DD Gate`, `Code Gate` | Yes |
| `{SEVERITY}` | Severity level | `Critical`, `Major`, `Minor`, `NEED_HUMAN` | Yes |
| `{AFFECTED_ID}` | ID bị ảnh hưởng | `RD-D01-LOGIN UC-01`, `MISSING: BD-D01-FN-01 §AuthZ` | Yes |
| `{UPSTREAM_EXPECTED}` | Kỳ vọng từ upstream | See Field definition | Yes |
| `{ACTUAL}` | Thực tế trong target | See Field definition | Yes |
| `{IMPACT}` | Tác động | See Field definition | Yes |
| `{FIX_PROPOSAL}` | Đề xuất sửa | See Field definition | Yes |
| `{STATUS}` | Trạng thái finding | `Open`, `Fixed`, `Verified`, `Closed` | Yes |

---

## 4. Execution Steps (per finding)

1. **Identify Gap**: So sánh target artifact với upstream approved + checklist item
2. **Determine Severity**: Áp dụng severity definition table
3. **Generate Finding ID**: Next sequential per gate
4. **Fill Affected ID**: Cụ thể section/symbol trong target artifact
5. **Document Upstream Expected**: Trích dẫn upstream artifact + section/line
6. **Document Actual**: Trích dẫn target artifact + section/line (hoặc NOT PRESENT)
7. **Assess Impact**: Business + Technical + Risk + Downstream blocked
8. **Propose Fix**: Cụ thể, actionable, location + detail
9. **Set Status = Open**
10. **Add to Review Report** findings table

---

## 5. Re-Review Process

Khi re-review revision mới:
1. Lấy finding cũ từ review report trước
2. Check target artifact revision mới tại `{AFFECTED_ID}` location
3. Nếu fixed: cập nhật Status = `Fixed` → `Verified` sau khi confirm
4. Nếu not fixed: Status = `Open`, ghi note
5. Nếu regression (mới phát hiện): tạo finding mới
6. **Không xóa lịch sử finding cũ** — giữ audit trail

---

## 6. Quality Gates Reference

- `ai/quality-gates.md#decision` — Severity definitions, gate results
- `ai/quality-gates.md#common` — Common gate requirements
- `ai/rules/phases/review-rules.md` PHASE-REVIEW-03, PHASE-REVIEW-04, PHASE-REVIEW-06
- `ai/templates/review-report-template.md` §3 Finding format

---

## 7. Templates & Contexts Reference

- `ai/templates/review-report-template.md` (template gốc finding format)
- `ai/rules/phases/review-rules.md`
- `ai/quality-gates.md`
- `ai/checklists/requirement-review-checklist.md`
- `ai/checklists/bd-review-checklist.md`

---

## 8. Output Specification

Output: **Finding Entry** trong Review Report tại `ai/reviews/{scope}-{stage}-{revision}.md`.

Format: Markdown table per finding (theo review-report-template.md §3).

---

## 9. Stop Conditions

- Không xác định được Upstream Expected (upstream chưa approve hoặc missing) → dừng, ghi NEED_HUMAN
- Không xác định được Affected ID trong target → dừng, cần traceability
- Severity ambiguous giữa Major/NEED_HUMAN → default NEED_HUMAN, block gate
- Phát hiện secret/real data trong finding evidence → mask value, report security incident

---

## Review & Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-PROMPT-FINDING v1.0 / Draft 2026-12-07 | **PENDING** | - | - | - |