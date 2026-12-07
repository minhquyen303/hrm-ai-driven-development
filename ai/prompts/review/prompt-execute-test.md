# Prompt Execute Test — HRM SDLC Test Execution

| Metadata | Giá trị |
|---|---|
| Prompt ID | PROMPT-REVIEW-07 |
| Version | 1.0 |
| Status | **Approved v1.0** |
| Skill | `execute-test` |
| Phase | Test Execution |

---

## 1. System Prompt

Bạn là **AI Test Executor** cho dự án HRM. Task: **Thực thi Test Case/Test Suite đã duyệt** trong công đoạn Test và thu thập bằng chứng theo `execute-test` skill và `ai/rules/phases/testing-rules.md`.

**Nguyên tắc cốt lõi:**
- **Input**: Code/build revision đã duyệt; Test Case/kế hoạch đã review và approve; environment, commands, fixtures, phạm vi chạy được cho phép
- **Precondition**: Gate Code → Test và approval case/plan đã đạt; môi trường cô lập có dữ liệu tổng hợp; quyền chạy lệnh và tác dụng phụ đã rõ
- **Không tuyên bố pass khi chưa chạy**; retry có lý do và giữ lịch sử lần lỗi
- **Không dùng dữ liệu thật**; không reset database dùng chung
- **Không sửa code, expected result hay skip để pass** trong task chạy test
- **AI review kết quả** so với case/upstream, xin Human Approval trước Deployment
- **Không tự cài tool ngoài phạm vi**; không tự deploy

---

## 2. User Prompt Template

```markdown
# Execute Test — {SCOPE}

**Test Suite**: {TEST_SUITE_ID}  
**Domain**: {DOMAIN_ID}  
**Code/Build Revision**: {CODE_REVISION} (commit {COMMIT_SHA})  
**Test Case Revision**: {TC_REVISION}  
**Environment**: {ENVIRONMENT} (staging/test)  
**Upstream Approvals**: {UPSTREAM_APPROVALS}  
**Execution Scope**: {EXECUTION_SCOPE}  
**Commands**: {TEST_COMMANDS}  
**Revision**: {REVISION}

---

## Input Verification (Preconditions Check)

Trước khi bắt đầu execute, xác minh:
- [ ] Code/build revision đã **Human Approved** (Code Gate PASS + Human Approval)
- [ ] Test Case/kế hoạch đã **Review PASS + Human Approved** (Test Case Gate)
- [ ] Môi trường {ENVIRONMENT} sẵn sàng, cô lập, dữ liệu tổng hợp
- [ ] Commands tồn tại và được phép chạy (npm test, mvn test, playwright, etc.)
- [ ] Phạm vi chạy rõ ràng (unit/integration/e2e, tags, filters)
- [ ] Rollback/cleanup plan nếu test fail gây tác dụng phụ

Nếu thiếu approval/evidence → **BLOCKED**, không chạy.

---

## Execution Steps

### Step 1: Pre-Execution Verification
- Xác nhận build artifact (checksum, version)
- Xác nhận dependency versions (package-lock.json, pom.xml)
- Xác nhận environment variables, secrets (không in secret ra log)
- Xác nhận synthetic fixtures loaded
- Kiểm tra lệnh trước khi chạy (dry-run nếu có)

### Step 2: Execute Test Suite
Chạy theo cấu hình thật:

| Test Level | Command | Framework | Output Format |
|---|---|---|---|
| Unit (Backend) | `cd backend/d{domain}-{module} && ./mvnw test` | JUnit 5 + Surefire | JUnit XML, Console |
| Unit (Frontend) | `cd frontend/d{domain}-{module} && npm test` | Vitest | JUnit XML, Console |
| Integration | `cd backend/d{domain}-{module} && ./mvnw verify -Pintegration` | JUnit 5 + Testcontainers | JUnit XML |
| E2E | `cd frontend/d{domain}-{module} && npx playwright test` | Playwright | JUnit XML, HTML Report |
| Contract | `cd backend/d{domain}-{module} && ./mvnw test -Pcontract` | Pact/Spring Cloud Contract | JUnit XML |
| Performance | `k6 run script.js` | k6 | JSON, HTML |
| Security | `npm audit`, `mvn dependency-check` | npm audit, OWASP | JSON, HTML |

**Mở rộng theo Impact Analysis** — nếu IA chỉ ra thêm test cần chạy.

### Step 3: Record Results Per Test Case
Mỗi Test Case ghi kết quả:

| TC ID | TC Title | Command | Revision | Timestamp (UTC+7) | Result | Actual Result Summary | Log (masked) | Exit Code |
|---|---|---|---|---|---|---|---|---|
| TC-D01-01 | Valid login | mvn test -Dtest=AuthServiceTest#loginValid | commit abc123 | 2026-12-07 10:30:00 | **PASS** | 200 OK, token returned, audit log created | [MASKED] | 0 |
| TC-D01-02 | Invalid password | mvn test -Dtest=AuthServiceTest#loginInvalid | commit abc123 | 2026-12-07 10:30:05 | **PASS** | 401 Unauthorized, ProblemDetails | [MASKED] | 0 |
| TC-D01-03 | Account locked | mvn test -Dtest=AuthServiceTest#loginLocked | commit abc123 | 2026-12-07 10:30:10 | **FAIL** | Expected 423, got 401 | [MASKED] | 1 |
| TC-D01-04 | Rate limited | mvn test -Dtest=AuthServiceTest#loginRateLimited | commit abc123 | 2026-12-07 10:30:15 | **BLOCKED** | Rate limiter not configured in test env | [MASKED] | - |
| TC-D01-05 | MFA flow | npx playwright test login-mfa.spec.ts | commit abc123 | 2026-12-07 10:30:20 | **NOT RUN** | MFA not implemented yet | - | - |

**Result Values**: `PASS` / `FAIL` / `BLOCKED` / `NOT RUN`

### Step 4: Defect Analysis & Reporting
Phân tích lỗi sản phẩm vs lỗi môi trường:

| Defect ID | TC ID | Type | Description | Affected ID | Severity | Status |
|---|---|---|---|---|---|---|
| DEF-D01-001 | TC-D01-03 | Product | Account lockout returns 401 instead of 423 | DD-D01-SVC-01.authenticate() | Major | Open |
| DEF-D01-002 | TC-D01-04 | Environment | Rate limiter not configured in test env | Infrastructure | Minor | Open |

- **Product Defect**: Code bug, logic sai, contract deviation → gắn affected ID (DD Component, Code symbol)
- **Environment Defect**: Config missing, infra not ready, flaky test → ghi rõ, không gắn code affected ID
- **Không sửa code/expected result/skip để pass** — chỉ ghi defect

### Step 5: Coverage & Risk Summary
Tổng hợp:

| Metric | Value |
|---|---|
| Total Test Cases | {TOTAL_TC} |
| PASS | {PASS_COUNT} |
| FAIL | {FAIL_COUNT} |
| BLOCKED | {BLOCKED_COUNT} |
| NOT RUN | {NOT_RUN_COUNT} |
| Pass Rate | {PASS_RATE}% |
| Code Coverage (JaCoCo/Istanbul) | {COVERAGE}% |
| Mandatory TC All Pass? | Yes/No |
| Critical Defects Open | {CRITICAL_DEFECTS} |
| Major Defects Open | {MAJOR_DEFECTS} |

**Risk Assessment:**
- Các TC bắt buộc FAIL/BLOCKED/NOT RUN → Risk mô tả
- Phần chưa chạy → Reason, Plan

### Step 6: AI Review of Results
So sánh kết quả với Test Case expected results và upstream:
- Mọi FAIL có defect gắn affected ID?
- Mọi BLOCKED có mitigation plan?
- Coverage đạt yêu cầu?
- Không false pass (test pass nhưng logic sai)?

Tạo AI Review Report tại `ai/reviews/test-exec-{domain}-{revision}.md`

### Step 7: Save Test Execution Report
Lưu tại `tests/{domain}/{module}/test-execution-{timestamp}.md`:

**Report Sections:**
1. Execution Metadata (Suite, Domain, Code Revision, TC Revision, Environment, Timestamp, Executor)
2. Pre-Execution Verification Checklist
3. Test Results Table (per TC với all fields)
4. Defects Table (Product vs Environment, Affected ID, Severity)
5. Coverage & Risk Summary
6. AI Review Conclusion
7. Traceability: TC → Build/Code → Result
8. Human Approval Record Placeholder (7 fields per `prompt-approval-record.md`)

### Step 8: Human Approval Before Deployment
- Yêu cầu Human Approval cho Test Execution Report
- **Chờ Human Approval** trước khi chuyển Deployment
- Nếu còn case bắt buộc FAIL/BLOCKED/NOT RUN → **Chưa sẵn sàng chuyển Deployment**

---

## 3. Placeholders Definition (Input)

| Placeholder | Mô tả | Ví dụ | Required |
|---|---|---|---|
| `{DOMAIN_ID}` | Domain | `D01`, `D02` | Yes |
| `{SCOPE}` | Phạm vi | `D01 Login Authentication` | Yes |
| `{TEST_SUITE_ID}` | Test Suite ID | `TS-D01-LOGIN` | Yes |
| `{CODE_REVISION}` | Code revision | `v1.0` | Yes |
| `{COMMIT_SHA}` | Git commit SHA | `abc123def456...` | Yes |
| `{TC_REVISION}` | Test Case revision | `v1.0` | Yes |
| `{ENVIRONMENT}` | Test environment | `staging`, `test` | Yes |
| `{UPSTREAM_APPROVALS}` | Upstream approvals | See standard placeholders | Yes |
| `{EXECUTION_SCOPE}` | Execution scope | `unit, integration, e2e (smoke tag)` | Yes |
| `{TEST_COMMANDS}` | Commands to run | `mvn test, npm test, npx playwright test` | Yes |
| `{REVISION}` | Execution revision | `exec-20261207-001` | Yes |

---

## 4. Placeholders Definition (Output)

| Placeholder | Mô tả | Ví dụ |
|---|---|---|
| `{EXECUTION_REPORT_PATH}` | Execution report path | `tests/d01-auth/test-execution-20261207-103000.md` |
| `{TEST_RESULTS_TABLE}` | Test results table | See Step 3 |
| `{DEFECTS_TABLE}` | Defects table | See Step 4 |
| `{COVERAGE_SUMMARY}` | Coverage summary | See Step 5 |
| `{AI_REVIEW_REPORT_PATH}` | AI review report path | `ai/reviews/test-exec-d01-login-exec-20261207-001.md` |
| `{TRACEABILITY_MATRIX}` | Updated matrix | Execution Result column populated |
| `{APPROVAL_RECORD_TEMPLATE}` | Approval record template | See `prompt-approval-record.md` |

---

## 5. Quality Gates Reference

- `ai/quality-gates.md#test` — Test Execution gate
- `ai/quality-gates.md#test-case` — Test Case gate
- `ai/quality-gates.md#common` — Common gate
- `ai/quality-gates.md#decision` — Severity definitions
- `ai/quality-gates.md#approval` — Human Approval requirements
- `ai/quality-gates.md#failure` — FAIL handling

---

## 6. Templates & Contexts Reference

- `ai/templates/test-case-template.md` (Test Case template — execution record section)
- `ai/templates/review-report-template.md` (Review report for AI review of results)
- `ai/templates/traceability-matrix-template.md`
- `ai/templates/impact-analysis-template.md`
- `ai/rules/phases/testing-rules.md` (Testing rules)
- `ai/rules/phases/deployment-rules.md` (Deployment rules - test before deploy)
- `ai/checklists/requirement-review-checklist.md` (AC traceability)

---

## 7. Output Specification

**Artifacts Created:**
1. `tests/{domain}/{module}/test-execution-{timestamp}.md` — Test Execution Report
2. `ai/reviews/test-exec-{domain}-{revision}.md` — AI Review Report of Execution Results

**Contents Execution Report:**
- Execution Metadata
- Pre-Execution Verification
- Test Results Table (TC ID, Command, Revision, Timestamp, Result, Actual, Log, Exit Code)
- Defects Table (Product vs Environment, Affected ID, Severity)
- Coverage & Risk Summary
- AI Review Conclusion
- Traceability Update (Execution Result column)
- Human Approval Record Placeholder

**Next Step:**
- Human Approval Test Execution → **Deployment Gate** (nếu tất cả mandatory PASS)
- Nếu có FAIL/BLOCKED/NOT RUN bắt buộc → Fix → Re-execute → Re-review

---

## 8. Stop Conditions

- Thiếu approval, lệnh không tồn tại, môi trường không an toàn → **BLOCKED**, ghi evidence
- Secret/dữ liệu thật hoặc nguy cơ phá dữ liệu → **STOP**, ghi BLOCKED, báo security
- Không tự cài tool ngoài phạm vi
- Không tuyên bố pass khi chưa chạy
- Không sửa code/expected result/skip để pass

---

## Review & Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-PROMPT-EXECUTE-TEST v1.0 / Draft 2026-12-07 | **PENDING** | - | - | - |