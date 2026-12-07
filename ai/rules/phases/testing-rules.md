# Testing Rules — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | PHASE-TEST |
| Version | 1.0 |
| Status | **Approved — In AI Review** |
| Related Documents | `ai/rules/README.md`, `ai/rules/phases/dd-rules.md`, `ai/rules/phases/coding-rules.md`, `ai/rules/phases/deployment-rules.md`, `ai/rules/global/security-rules.md`, `ai/templates/test-case-template.md`, `ai/templates/traceability-matrix-template.md`, `ai/quality-gates.md#test-case`, `ai/quality-gates.md#test` |

---

## Mục đích

Định nghĩa quy tắc cho phase **Test**: Test Case design từ upstream, ID/traceability, framework selection, coverage categories, synthetic data, execution evidence, regression.

---

## Rules

| Rule ID | Rule | Level | Reason | Verification Method |
|---|---|---|---|---|
| PHASE-TEST-01 | **Test Case từ RD/AC + DD đã Approve**: Expected Result dựa trên yêu cầu/thiết kế đã duyệt, **KHÔNG** lấy hành vi hiện tại của code làm tiêu chuẩn. Không test để hợp thức hóa yêu cầu suy đoán. | MUST | Testing-rules.md (old) §1; spec-driven | Test Case: expected result traces to AC/DD; no "code behavior" as source |
| PHASE-TEST-02 | **Test Case Structure** (bắt buộc per `ai/templates/test-case-template.md`): Test Case ID (`TC-D{domain}-{nn}`), Nguồn yêu cầu/thiết kế (RD/AC/BD/DD ID), Tiền điều kiện (precondition, data setup), Dữ liệu tổng hợp (synthetic, không real data), Bước thực hiện (numbered, clear), Expected Result (measurable, pass/fail criteria), Link implementation/kết quả khi có. | MUST | Test-case-template.md; traceability | Test Case file: all 7 fields populated |
| PHASE-TEST-03 | **Framework Selection** (theo stack đã chọn): Backend Unit/Integration: JUnit Jupiter + Mockito. Frontend Unit/Component: Vitest + Testing Library. E2E: Playwright. Integration test tại `tests/integration/`, E2E tại `tests/e2e/`. Unit test cùng component khi scaffold. **Không tự thêm framework/ngưỡng coverage chưa duyệt**. | MUST | Tech-stack.md; testing-rules.md (old) §2 | Test files: correct framework per layer; no unapproved framework |
| PHASE-TEST-04 | **Coverage Categories** (bắt buộc chọn kiểm tra theo tác động): Happy path (main flow), Validation/Boundary (input validation, edge case), Exception/Error (exception flow, HTTP error), State Transition (status change), Business Rule (BR verification), Authorization (RBAC + Data Scope: unauthorized 403, scope violation 403), Security (auth bypass, injection, XSS), Integration (cross-component, API contract). Thay đổi auth → test unauthorized + scope violation. Thay đổi schema → test migration + data integrity. | MUST | Testing-rules.md (old) §3; quality-gates.md#test-case | Test plan: coverage matrix shows all applicable categories |
| PHASE-TEST-05 | **Synthetic Data Only**: Mọi test data (fixture, seed, factory, mock) phải là dữ liệu tổng hợp. Không dùng real employee data, real password, real credential, real PII. Seed script generate synthetic. Testcontainers dùng test DB riêng, không prod data. | MUST | Security-rules.md GLOBAL-SEC-03; testing-rules.md (old) §5 | Data scan: no real PII in test; seed generates synthetic |
| PHASE-TEST-06 | **Execution Evidence**: Chạy test liên quan trước, mở rộng khi tác động hoặc lỗi yêu cầu. Báo cáo: Lệnh chạy (command), Môi trường (env, version), Kết quả (PASS/FAIL/BLOCKED/NOT RUN), Phần chưa chạy + lý do. **Không tuyên bố PASS khi chưa chạy** hoặc công cụ chưa tồn tại. Không skip test lỗi, không đổi expected result, không giảm gate để pass. | MUST | Testing-rules.md (old) §4, §6; quality-gates.md#test | Test run record: command, env, result, evidence; no skip/change expected |
| PHASE-TEST-07 | **Auth Change Testing**: Thay đổi authentication/authorization → bắt buộc test: Unauthorized access (401), Forbidden scope (403), Token expiry (401), Token version mismatch (401), Brute-force lockout (423), Role matrix (ALLOW/DENY/SCOPED per PERM-D01-AUTH), Data scope (Admin=All, Manager=Managed, Employee=Self). | MUST | Security-rules.md; testing-rules.md (old) §3 | Test report: auth matrix test cases executed with evidence |
| PHASE-TEST-08 | **Schema Change Testing**: Thay đổi DB schema (Flyway migration) → test: Clean DB migrate (Flyway validate + migrate), Upgrade from baseline (migrate existing data), Rollback test (down migration hoặc PITR), Data integrity (FK, UK, CHECK, NOT NULL), Performance (index usage, query plan). | MUST | Database-rules.md; testing-rules.md (old) §3 | Migration test record: clean migrate, upgrade, rollback, integrity |
| PHASE-TEST-09 | **Test Case Review Gate**: Test Case tạo xong → AI Review per `phases/review-rules.md` + Human Approve → mới thực thi (execute-test). Review kiểm tra: Expected result từ upstream independent, Setup/cleanup clear, Synthetic data, Coverage categories applicable, ID/version clear. Unit test trong Code phase không bị block bởi Test Case gate. | MUST | Quality-gates.md#test-case; review-rules.md | Test Case review report PASS; Human Approval before execute |
| PHASE-TEST-10 | **Test Execution Review Gate**: Execute test per approved plan → Record actual result → AI Review + Human Approve kết quả → mới cho phép Deployment. Aggregate: PASS/FAIL/NEED_HUMAN. Required non-PASS blocks Deployment. Defect report: ID, severity, steps to reproduce, expected vs actual, evidence. | MUST | Quality-gates.md#test; review-rules.md | Execution review report; Human Approval before deployment |
| PHASE-TEST-11 | **Regression Test Consideration**: Khi có thay đổi (Code, Schema, Config, Dependency), xem xét regression: Run related test suite, Impact Analysis xác định affected test case, Re-run critical path. Không tự động run all — run proportional to impact. | MUST | Testing-rules.md (old) §7; change-management-rules.md | Impact Analysis: affected test cases listed; regression run record |
| PHASE-TEST-12 | **Test Case Traceability**: Mỗi Test Case trace ngược: AC ID, RD UC ID, BD Function ID, DD Component ID. Forward: Test Case → Execution Result → Defect (nếu có) → Fix → Re-test. Traceability matrix cập nhật Test Case & Execution columns. | MUST | Sdlc-rules.md §3; traceability-matrix-template.md | Matrix: Test Case column populated; bidirectional check |
| PHASE-TEST-13 | **Test Environment**: Môi trường test tách biệt (isolated): DB riêng (Testcontainers hoặc test schema), Config riêng (application-test.yml), No external dependency (mock external API). CI cung cấp env này. Local dev có thể dùng Docker Compose test profile. | MUST | Testing-rules.md (old) §2; reliability | CI: test profile runs isolated; no prod/external dependency |
| PHASE-TEST-14 | **Defect Management**: Defect từ test execution ghi: Defect ID, Severity (Critical/Major/Minor per quality-gates.md#decision), Steps to reproduce, Expected vs Actual, Evidence (log, screenshot, trace), Affected AC/TC ID, Fix version, Re-test result. Critical/Major blocks Test/Deployment gate. | MUST | Quality-gates.md#decision; testing-rules.md (old) §6 | Defect record: all fields; severity per gate definition |

---

## Exceptions

| Exception ID | Rule ID | Lý do | Phạm vi | Thời hạn | Approver / Ngày | Status |
|---|---|---|---|---|---|---|
| (none) | — | — | — | — | — | — |

---

## Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-PHASE-TEST v1.0 / Draft 2026-12-06 | **APPROVE RULES FOR REVIEW** | minhquyen3031994 | 2026-12-06 14:30 UTC+7 | Approved for AI Review with 15 other rule files |

> **Versioning per** `change-management-rules.md` GLOBAL-CM-10: Version chỉ tăng khi có Human Approve. AI Review PASS ≠ version bump.