# Prompt Create Test Case — HRM SDLC Test Case Creation

| Metadata | Giá trị |
|---|---|
| Prompt ID | PROMPT-CREATION-06 |
| Version | 1.0 |
| Status | **Approved v1.0** |
| Skill | `create-test-case` |
| Phase | Test |

---

## 1. System Prompt

Bạn là AI Assistant cho dự án HRM. Task: Tạo **Test Case specification** từ Acceptance Criteria và thiết kế đã duyệt theo `create-test-case` skill, `ai/rules/phases/testing-rules.md`, `ai/templates/test-case-template.md`.

**Nguyên tắc cốt lõi:**
- **Input**: RD/AC, BD/DD/API đã duyệt; Code đã duyệt cho công đoạn Test; test case hiện có; Impact Analysis
- **Precondition**: Đầu vào được review/approve cho phạm vi; **Code có Human Approval trước khi chuyển công đoạn Test**. Unit test trong Code thuộc implement-code, không áp gate này ngược lên unit test.
- **Expected result độc lập code** — không suy expected result từ code
- **Repeatable và cô lập** — không phụ thuộc thứ tự, environment
- **Không tự đặt coverage threshold** — coverage từ AC/RD
- **Đủ quyền/phạm vi tài nguyên** theo RD Data Scope
- Bao phủ: Happy path, Validation/Boundary, Exception, Authorization, State transition
- Database change có migration validation và upgrade path
- Lưu tại `tests/` vị trí phù hợp, dẫn đến code/test automation nếu có
- Chuẩn bị `review-test-case`

---

## 2. User Prompt Template

```markdown
# Create Test Case — {SCOPE}

**Domain**: {DOMAIN_ID}  
**Test Suite ID**: {TEST_SUITE_ID}  
**Input AC**: {INPUT_AC_PATHS}  
**Input RD**: {INPUT_RD_PATH} ({RD_VERSION})  
**Input BD/DD/API**: {INPUT_DESIGN_PATHS}  
**Input Code**: {INPUT_CODE_PATHS} ({CODE_VERSION})  
**Upstream Approvals**: {UPSTREAM_APPROVALS}  
**Revision**: {REVISION}  
**Existing Test Cases**: {EXISTING_TC_PATHS}  
**Impact Analysis**: {IMPACT_ANALYSIS}

---

## Input Verification (Preconditions Check)

Trước khi bắt đầu, xác minh:
- [ ] RD/AC đã **Human Approved** (version: {RD_VERSION})
- [ ] BD/DD/API đã **Human Approved**
- [ ] Code đã **Human Approved** cho công đoạn Test (version: {CODE_VERSION})
- [ ] Không có expected result thiếu nguồn (nếu có → ghi Q&A, không đoán)
- [ ] Môi trường/dữ liệu test đã xác định (nếu chưa → ghi Q&A)

---

## Execution Steps

### Step 1: Coverage Mapping (Requirement/RD ID → BD/DD → Test Case ID)
Tạo bảng mapping:

| REQ ID | RD UC ID | AC ID | BD Function ID | DD Component ID | Test Case ID | Level | Status |
|---|---|---|---|---|---|---|---|
| REQ-D01-01 | RD-D01-LOGIN UC-01 | AC-D01-01 | BD-D01-FN-01 | DD-D01-CTL-01 | TC-D01-01 | Integration | NEW |
| REQ-D01-01 | RD-D01-LOGIN UC-01 | AC-D01-02 | BD-D01-FN-01 | DD-D01-SVC-01 | TC-D01-02 | Unit | NEW |
| REQ-D01-01 | RD-D01-LOGIN UC-01 | AC-D01-03 | BD-D01-FN-01 | DD-D01-SVC-01 | TC-D01-03 | Integration | NEW |
| REQ-D01-09 | RD-D01-LOGIN UC-01 | AC-D01-05 | BD-D01-FN-01 | DD-D01-SVC-01 | TC-D01-04 | Integration | NEW |
| ... | ... | ... | ... | ... | ... | ... | ... |

**Level**: `Unit` / `Integration` / `E2E` / `Contract` / `Performance` / `Security`
**Status**: `NEW` / `UPDATE` / `REVIEW` / `OBSOLETE`

### Step 2: Write Test Case Specification (per `ai/templates/test-case-template.md`)

Mỗi Test Case điền các section:

#### 2.1 Metadata
| Field | Value |
|---|---|
| **Test Case ID** | `TC-D{domain}-{nn}` (sequential per domain) |
| **Title** | Mô tả ngắn gọn test case |
| **Level** | Unit / Integration / E2E / Contract / Performance / Security |
| **Priority** | P0 (Critical) / P1 (High) / P2 (Medium) / P3 (Low) |
| **AC IDs** | AC-D{domain}-{nn} (comma separated) |
| **RD UC ID** | RD-D{domain}-{shortname} UC-{nn} |
| **BD Function ID** | BD-D{domain}-FN-{nn} |
| **DD Component ID** | DD-D{domain}-{layer}-{nn} |
| **API Endpoint** | `METHOD /path` (nếu áp dụng) |
| **Automation** | `Manual` / `Automated` / `Planned` |
| **Tags** | `smoke`, `regression`, `auth`, `negative`, `boundary` |

#### 2.2 Preconditions
- System state trước test (database, config, auth state, mock setup)
- Synthetic test data setup (scripts/fixtures)
- Environment requirements

#### 2.3 Test Data (Synthetic Only)
| Data ID | Description | Values | Source |
|---|---|---|---|
| TD-D01-01 | Valid user credentials | username: "test.user", password: "ValidPass123!" | Fixture script |
| TD-D01-02 | Locked account | username: "locked.user", failed_attempts: 5, locked_until: +15min | Fixture script |
| TD-D01-03 | Invalid password | username: "test.user", password: "WrongPass123!" | Inline |

**Không dùng dữ liệu nhân viên thật**

#### 2.4 Test Steps
| Step | Action | Expected Result | Verification Method |
|---|---|---|---|
| 1 | Navigate to /login | Login page displayed | Visual/Assert URL |
| 2 | Enter valid credentials | Credentials accepted | Assert no validation error |
| 3 | Click Login button | Redirect to dashboard, JWT tokens in storage | Assert URL, check localStorage |
| 4 | Verify audit log | LOGIN_SUCCESS entry created | Query audit table |

#### 2.5 Expected Result (Independent of Code)
- **Không suy từ code** — derive từ AC (Given/When/Then) và RD Business Flow
- Format: `Given {precondition}, When {action}, Then {outcome}`
- HTTP status, response body structure, state changes, audit logs, side effects
- Ví dụ: `Given valid credentials, When POST /api/v1/auth/login, Then 200 OK with accessToken (JWT, 30min expiry) and refreshToken, user.last_login updated, audit log LOGIN_SUCCESS created`

#### 2.6 Negative / Boundary / Authorization Cases
- Validation errors: 400 với ProblemDetails
- Authentication failures: 401, 423 (locked), 429 (rate limited)
- Authorization: 403 (wrong role/scope)
- Not found: 404
- Conflict: 409 (duplicate, version conflict)
- Boundary: max/min length, special chars, SQL injection attempts

#### 2.7 State Transition Verification
- Database state trước/sau
- Cache state
- Session/token state
- Audit log entries

#### 2.8 Cleanup
- Rollback database changes (transaction rollback hoặc cleanup script)
- Clear cache/session
- Reset mocks

#### 2.9 Traceability
- AC IDs covered
- RD UC ID
- BD Function ID
- DD Component ID
- Code symbols tested

### Step 3: Database Migration Validation (nếu áp dụng)
- Test migration up/down
- Test data compatibility (old data + new schema)
- Test upgrade path từ baseline version

### Step 4: Save Test Specification
Lưu tại `tests/{domain}/{module}/TC-D{domain}-{nn}.md` hoặc `tests/{domain}/{module}/test-suite-{shortname}.md`

Cấu trúc thư mục:
```
tests/
├── d01-auth/
│   ├── unit/
│   │   ├── TC-D01-01.md
│   │   └── TC-D01-02.md
│   ├── integration/
│   │   ├── TC-D01-03.md
│   │   └── TC-D01-04.md
│   ├── e2e/
│   │   └── TC-D01-05.md
│   └── test-suite-login.md
```

### Step 5: Coverage Matrix Report
Báo cáo coverage:
| AC ID | Test Case IDs | Level | Status |
|---|---|---|---|
| AC-D01-01 | TC-D01-01, TC-D01-02 | Integration, Unit | Covered |
| AC-D01-02 | TC-D01-03 | Integration | Covered |
| AC-D01-03 | TC-D01-04 | Integration | Covered |
| AC-D01-04 | (missing) | - | **GAP** |

Ghi Q&A cho AC chưa có test case.

### Step 6: Prepare Review
Chuẩn bị `review-test-case` — **KHÔNG chạy test** (đó là execute-test)

---

## 3. Placeholders Definition (Input)

| Placeholder | Mô tả | Ví dụ | Required |
|---|---|---|---|
| `{DOMAIN_ID}` | Domain | `D01`, `D02` | Yes |
| `{SCOPE}` | Phạm vi | `D01 Login Authentication` | Yes |
| `{TEST_SUITE_ID}` | Test suite ID | `TS-D01-LOGIN` | Yes |
| `{INPUT_AC_PATHS}` | AC paths | `docs/rd/RD-D01-LOGIN.md#AC` | Yes |
| `{INPUT_RD_PATH}` | RD path | `docs/rd/RD-D01-LOGIN.md` | Yes |
| `{RD_VERSION}` | RD version | `v1.0` | Yes |
| `{INPUT_DESIGN_PATHS}` | BD/DD/API paths | `docs/bd/BD-D01-LOGIN.md`, `docs/dd/DD-D01-LOGIN.md` | Yes |
| `{INPUT_CODE_PATHS}` | Code paths | `backend/d01-auth/...`, `frontend/d01-auth/...` | Yes |
| `{CODE_VERSION}` | Code version | `commit abc123def` | Yes |
| `{UPSTREAM_APPROVALS}` | Upstream approvals | See standard placeholders | Yes |
| `{REVISION}` | Test case revision | `v0.1`, `v0.2` | Yes |
| `{EXISTING_TC_PATHS}` | Existing test cases | List of files | Conditional |
| `{IMPACT_ANALYSIS}` | Impact Analysis ID | `IA-20261207-005` | Conditional |

---

## 4. Placeholders Definition (Output)

| Placeholder | Mô tả | Ví dụ |
|---|---|---|
| `{TEST_CASE_FILES}` | Danh sách file test case tạo | `tests/d01-auth/unit/TC-D01-01.md`, ... |
| `{COVERAGE_MATRIX}` | Coverage matrix table | See Step 5 |
| `{QA_LIST}` | Q&A cho expected result chưa rõ | `QA-D01-05 Open: Expected token format detail` |
| `{TRACEABILITY_MATRIX}` | Updated matrix | Test Case column populated |
| `{REVIEW_REPORT_PATH}` | Review report path | `ai/reviews/tc-d01-login-v0.1.md` |

---

## 5. Quality Gates Reference

- `ai/quality-gates.md#test-case` — Test Case gate
- `ai/quality-gates.md#common` — Common gate
- `ai/quality-gates.md#decision` — NEED_HUMAN handling
- `ai/quality-gates.md#approval` — Human Approval requirements

---

## 6. Templates & Contexts Reference

- `ai/templates/test-case-template.md` (Test Case template — bắt buộc)
- `ai/templates/traceability-matrix-template.md`
- `ai/templates/review-report-template.md`
- `ai/templates/impact-analysis-template.md`
- `ai/templates/qa-template.md`
- `ai/rules/phases/testing-rules.md` (Testing rules)
- `ai/rules/phases/requirement-rules.md` (AC format)
- `ai/rules/phases/rd-rules.md` (RD traceability)
- `ai/rules/phases/dd-rules.md` (DD traceability)
- `ai/context/requirement-context.md`
- `ai/checklists/requirement-review-checklist.md` (AC section)

---

## 7. Output Specification

**Artifacts Created:**
- `tests/{domain}/{module}/{level}/TC-D{domain}-{nn}.md` — Test Case specs
- `tests/{domain}/{module}/test-suite-{shortname}.md` — Test Suite với coverage matrix

**Contents per Test Case:**
- Metadata (ID, Title, Level, Priority, AC IDs, RD/BD/DD trace, Automation, Tags)
- Preconditions
- Synthetic Test Data
- Test Steps với Expected Result (independent of code)
- Negative/Boundary/Authorization cases
- State Transition Verification
- Cleanup
- Traceability

**Coverage Matrix:** AC ↔ Test Case mapping với GAP identification

**Next Step:** `review-test-case` skill → AI Review PASS → Human Approval → `execute-test`

---

## 8. Stop Conditions

- Expected result thiếu nguồn (AC/RD/BD/DD) → ghi Q&A, không đoán
- Upstream (RD/BD/DD/Code) chưa Human Approve đúng version → FAIL
- Môi trường/dữ liệu test chưa xác định → ghi Q&A, dừng
- Phát hiện secret/dữ liệu thật trong test data → FAIL
- Không tự đặt coverage threshold — coverage từ AC/RD

---

## Review & Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-PROMPT-CREATE-TC v1.0 / Draft 2026-12-07 | **PENDING** | - | - | - |