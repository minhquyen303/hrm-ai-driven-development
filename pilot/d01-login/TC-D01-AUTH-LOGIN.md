# Test Case — D01 Authentication Login

| Metadata | Giá trị |
| --- | --- |
| Document ID | TC-D01-AUTH-LOGIN |
| Version | 0.1 |
| Status | Draft |
| Related Documents | REQ-D01-AUTH-LOGIN v0.1, RD-D01-AUTH-LOGIN v0.1, BD-D01-AUTH-LOGIN v0.1, DD-D01-AUTH-LOGIN v0.1 |
| Domain / Scope | D01 Authentication & Authorization — Login Function |
| Owner / Updated | AI Assistant / 2026-12-06 10:00 UTC+7 |

> Pilot test artifact for template validation.

## 1. Phạm vi & Môi trường

| Trường | Giá trị |
| --- | --- |
| Test Level | Integration (primary), Unit (service), E2E (smoke) |
| Target Artifact | AuthController, AuthService, BruteForceService, JwtService, AccountRepository |
| Environment | Testcontainers (PostgreSQL 17), SpringBootTest, JUnit 5 |
| Code/Build Revision | Pilot validation (no actual code yet) |
| Setup | Start PostgreSQL container, run Flyway migrations (V1, V2), seed test accounts |
| Cleanup | Stop container, drop schema |

## 2. Test Cases

### TC-D01-01: Valid Credentials - Happy Path

| Thuộc tính | Nội dung |
| --- | --- |
| Test Case ID / Tên | TC-D01-01 / Valid Credentials - Happy Path |
| Requirement / RD / AC ID | REQ-D01-01, RD-D01-AC-01, AC-D01-01 |
| BD / DD ID | BD-D01-FN-01, DD-D01-01/02/03 |
| Code / Automation Reference | `AuthControllerIntegrationTest.shouldReturnTokenWhenValidCredentials()` |
| Loại / Mục tiêu / Ưu tiên | Integration / Functional / High |
| Tiền điều kiện | Account exists: email=user@test.com, password=hashed("ValidPass123"), status=ACTIVE, failed_count=0 |
| Dữ liệu tổng hợp | AccountTestBuilder.anAccount().withEmail("user@test.com").withPassword("ValidPass123").withStatus(ACTIVE).build() |
| Cleanup | @Transactional rollback |

| Bước | Thao tác / Input | Expected Result | Nguồn AC/DD |
| --- | --- | --- | --- |
| 1 | POST /api/auth/login {email: "user@test.com", password: "ValidPass123"} | 200 OK, JSON: {token: "eyJ...", accountId: UUID, email: "user@test.com", role: "EMPLOYEE", employeeId: null} | AC-D01-01 |
| 2 | Verify JWT claims | token contains: accountId, email, role, employeeId, iat, exp (iat+30min) | DD-D01-03 |
| 3 | Verify DB state | Account: failed_login_count=0, locked_until=null, last_login_at=now, token_version=1 | BR-D01-05 |
| 4 | Verify audit log | AuditLog exists: event_type=LOGIN_SUCCESS, account_email="user@test.com", actor_account_id=accountId | AC-D01-13 |

### TC-D01-02: Invalid Password & Brute-force Lockout

| Thuộc tính | Nội dung |
| --- | --- |
| Test Case ID / Tên | TC-D01-02 / Invalid Password & Brute-force Lockout |
| Requirement / RD / AC ID | REQ-D01-11, RD-D01-AC-11, AC-D01-02, AC-D01-11 |
| BD / DD ID | BD-D01-FN-01, DD-D01-02/04/05 |
| Code / Automation Reference | `AuthControllerIntegrationTest.shouldLockoutAfterFiveFailedAttempts()` |
| Loại / Mục tiêu / Ưu tiên | Integration / Functional-Negative / High |
| Tiền điều kiện | Account exists: email=user@test.com, status=ACTIVE, failed_count=0 |
| Dữ liệu tổng hợp | AccountTestBuilder.anAccount().withEmail("user@test.com").withStatus(ACTIVE).build() |
| Cleanup | @Transactional rollback |

| Bước | Thao tác / Input | Expected Result | Nguồn AC/DD |
| --- | --- | --- | --- |
| 1-5 | POST /api/auth/login {email: "user@test.com", password: "WrongPass123"} (5 times) | Each: 401 Unauthorized, failed_login_count increments 1→5, locked_until set on 5th | AC-D01-02, AC-D01-11, BR-D01-02 |
| 6 | POST /api/auth/login {email: "user@test.com", password: "WrongPass123"} (6th time) | 423 Locked, response: {type: ".../locked", title: "Locked", status: 423, detail: "Account locked. Try again in 15 minutes."} | AC-D01-05, BR-D01-04 |
| 7 | Wait 15 minutes (or time travel in test) | - | - |
| 8 | POST /api/auth/login {email: "user@test.com", password: "ValidPass123"} | 200 OK, failed_login_count=0, locked_until=null, token_version incremented | AC-D01-06, BR-D01-05 |
| 9 | Verify audit logs | 6× LOGIN_FAILED, 1× LOGIN_SUCCESS | AC-D01-13 |

### TC-D01-03: JWT Token Generation & Validation

| Thuộc tính | Nội dung |
| --- | --- |
| Test Case ID / Tên | TC-D01-03 / JWT Token Generation & Validation |
| Requirement / RD / AC ID | REQ-D01-01, RD-D01-AC-01, NFR-D01-02, NFR-D01-03 |
| BD / DD ID | BD-D01-FN-01, DD-D01-03 |
| Code / Automation Reference | `JwtServiceUnitTest.shouldGenerateValidTokenWithClaims()` |
| Loại / Mục tiêu / Ưu tiên | Unit / Security / High |
| Tiền điều kiện | Account entity with id, email, role, employeeId=null |
| Dữ liệu tổng hợp | AccountTestBuilder.anAccount().withId(UUID).withEmail("user@test.com").withRole(EMPLOYEE).build() |
| Cleanup | N/A (unit test) |

| Bước | Thao tác / Input | Expected Result | Nguồn AC/DD |
| --- | --- | --- | --- |
| 1 | JwtService.generate(account) | Returns non-empty String, 3 parts separated by "." | DD-D01-03 |
| 2 | Parse token (without verification) | Header: alg=HS256, typ=JWT | NFR-D01-03 |
| 3 | Verify claims | sub=accountId, email, role=EMPLOYEE, employeeId=null, iat, exp=iat+30min | DD-D01-03, AC-D01-01 |
| 4 | Verify signature with correct secret | Valid signature | NFR-D01-03 |
| 5 | Verify signature with wrong secret | Invalid signature | NFR-D01-03 |
| 6 | Expired token (manipulate exp) | Validation fails | NFR-D01-03 |

### TC-D01-04: Audit Logging

| Thuộc tính | Nội dung |
| --- | --- |
| Test Case ID / Tên | TC-D01-04 / Audit Logging for Login Events |
| Requirement / RD / AC ID | REQ-D01-13, RD-D01-AC-13, AC-D01-13 |
| BD / DD ID | BD-D01-FN-01, DD-D01-05 |
| Code / Automation Reference | `AuditServiceIntegrationTest.shouldLogLoginSuccessAndFailure()` |
| Loại / Mục tiêu / Ưu tiên | Integration / Audit / High |
| Tiền điều kiện | Clean audit_logs table |
| Dữ liệu tổng hợp | N/A |
| Cleanup | @Transactional rollback |

| Bước | Thao tác / Input | Expected Result | Nguồn AC/DD |
| --- | --- | --- | --- |
| 1 | POST /api/auth/login (valid) | 200 OK | AC-D01-01 |
| 2 | Query audit_logs | 1 record: event_type=LOGIN_SUCCESS, account_email="user@test.com", actor_account_id=accountId, ip="127.0.0.1", success=true | AC-D01-13 |
| 3 | POST /api/auth/login (invalid password) | 401 Unauthorized | AC-D01-02 |
| 4 | Query audit_logs | 1 additional record: event_type=LOGIN_FAILED, account_email="user@test.com", actor_account_id=accountId, success=false, details contains "reason: INVALID_PASSWORD" | AC-D01-13 |
| 5 | Verify no secrets in audit | password_hash NOT in details, raw password NOT in details | Security Rules |

### TC-D01-05: Account Entity Persistence

| Thuộc tính | Nội dung |
| --- | --- |
| Test Case ID / Tên | TC-D01-05 / Account Entity CRUD & Constraints |
| Requirement / RD / AC ID | REQ-D01-19, RD-D01-DATA-Account |
| BD / DD ID | BD-D01-DATA-01, DD-D01-08 |
| Code / Automation Reference | `AccountRepositoryIntegrationTest.shouldEnforceConstraints()` |
| Loại / Mục tiêu / Ưu tiên | Integration / Data / High |
| Tiền điều kiện | Clean accounts table |
| Dữ liệu tổng hợp | AccountTestBuilder |
| Cleanup | @Transactional rollback |

| Bước | Thao tác / Input | Expected Result | Nguồn AC/DD |
| --- | --- | --- | --- |
| 1 | Save Account with duplicate email (case-insensitive) | ConstraintViolationException (UK violation) | DD-D01-08 |
| 2 | Save Account with invalid role | ConstraintViolationException (CHECK violation) | DD-D01-08 |
| 3 | Save Account with invalid status | ConstraintViolationException (CHECK violation) | DD-D01-08 |
| 4 | Save valid Account | Success, id generated, created_at/updated_at set, version=0 | DD-D01-08 |
| 5 | Update Account (change email) | updated_at changed, version incremented | DD-D01-08 (optimistic lock) |
| 6 | Concurrent update simulation | Second update throws ObjectOptimisticLockingFailureException | DD-D01-08 |

### TC-D01-06: Unknown Email Handling (QA-D01-23 Dependent)

| Thuộc tính | Nội dung |
| --- | --- |
| Test Case ID / Tên | TC-D01-06 / Unknown Email Login Attempt |
| Requirement / RD / AC ID | REQ-D01-01, RD-D01-AC-03, AC-D01-03 |
| BD / DD ID | BD-D01-FN-01, BD-D01-RULE-01 (Q&A), DD-D01-02/04 |
| Code / Automation Reference | `AuthControllerIntegrationTest.shouldReturnSameErrorForUnknownEmail()` |
| Loại / Mục tiêu / Ưu tiên | Integration / Security / High |
| Tiền điều kiện | No account with email="unknown@test.com" |
| Dữ liệu tổng hợp | N/A |
| Cleanup | N/A |

| Bước | Thao tác / Input | Expected Result | Nguồn AC/DD |
| --- | --- | --- | --- |
| 1 | POST /api/auth/login {email: "unknown@test.com", password: "AnyPass123"} | 401 Unauthorized (same as wrong password) | AC-D01-03, BR-D01-01 (QA-D01-23) |
| 2 | Verify NO account lookup timing difference | Response time similar to invalid password (prevent user enumeration) | Security Rules |
| 3 | Verify audit log | LOGIN_FAILED with account_email="unknown@test.com", actor_account_id=null | AC-D01-13 |
| 4 | **BLOCKED**: Brute-force counter for unknown email | **PENDING QA-D01-23 DECISION** | QA-D01-23 |

### TC-D01-07: Account Locked (INACTIVE Status)

| Thuộc tính | Nội dung |
| --- | --- |
| Test Case ID / Tên | TC-D01-07 / Inactive Account Login Attempt |
| Requirement / RD / AC ID | REQ-D01-01, RD-D01-AC-04, AC-D01-04 |
| BD / DD ID | BD-D01-FN-01, BD-D01-RULE-03, DD-D01-02 |
| Code / Automation Reference | `AuthControllerIntegrationTest.shouldRejectInactiveAccount()` |
| Loại / Mục tiêu / Ưu tiên | Integration / Functional-Negative / High |
| Tiền điều kiện | Account exists: email=user@test.com, status=INACTIVE |
| Dữ liệu tổng hợp | AccountTestBuilder.anAccount().withStatus(INACTIVE).build() |
| Cleanup | @Transactional rollback |

| Bước | Thao tác / Input | Expected Result | Nguồn AC/DD |
| --- | --- | --- | --- |
| 1 | POST /api/auth/login {email: "user@test.com", password: "ValidPass123"} | 403 Forbidden, response: {type: ".../forbidden", title: "Forbidden", status: 403, detail: "Account is inactive"} | AC-D01-04, BR-D01-03 |
| 2 | Verify audit log | LOGIN_FAILED, success=false, details.reason="ACCOUNT_INACTIVE" | AC-D01-13 |
| 3 | Verify NO brute-force counter increment | failed_login_count unchanged | BR-D01-03 |

## 3. Coverage Matrix

| Requirement / AC / NFR ID | Test Case IDs | Coverage Type | Status |
| --- | --- | --- | --- |
| REQ-D01-01 / AC-D01-01 | TC-D01-01, TC-D01-03 | Happy Path | Covered |
| REQ-D01-01 / AC-D01-02 | TC-D01-02 | Negative | Covered |
| REQ-D01-01 / AC-D01-03 | TC-D01-06 | Negative (Q&A dependent) | Gap (QA-D01-23 Open) |
| REQ-D01-01 / AC-D01-04 | TC-D01-07 | Negative | Covered |
| REQ-D01-01 / AC-D01-05 | TC-D01-02 | Negative | Covered |
| REQ-D01-01 / AC-D01-06 | TC-D01-02 | Negative (recovery) | Covered |
| REQ-D01-01 / AC-D01-07 | TC-D01-01 (validation) | Edge | Covered |
| REQ-D01-11 / AC-D01-11 | TC-D01-02 | Negative (brute-force) | Covered |
| REQ-D01-13 / AC-D01-13 | TC-D01-01, TC-D01-02, TC-D01-04, TC-D01-06, TC-D01-07 | Audit | Covered |
| NFR-D01-02 | TC-D01-03 | Security | Covered |
| NFR-D01-03 | TC-D01-03 | Security | Covered |

## 4. Execution Record

| Run ID / Thời điểm + Múi giờ | Case ID | Code/Build + Case Version | Environment / Command / Exit Code | Actual Result / Evidence | Kết quả | Defect / Retry Reason |
| --- | --- | --- | --- | --- | --- | --- |
| PILOT-001 / 2026-12-06 10:00 UTC+7 | TC-D01-01 | Pilot / v0.1 | N/A (no code yet) | Template validation only | NOT RUN | No implementation yet |
| PILOT-001 / 2026-12-06 10:00 UTC+7 | TC-D01-02 | Pilot / v0.1 | N/A | Template validation only | NOT RUN | No implementation yet |
| PILOT-001 / 2026-12-06 10:00 UTC+7 | TC-D01-03 | Pilot / v0.1 | N/A | Template validation only | NOT RUN | No implementation yet |
| PILOT-001 / 2026-12-06 10:00 UTC+7 | TC-D01-04 | Pilot / v0.1 | N/A | Template validation only | NOT RUN | No implementation yet |
| PILOT-001 / 2026-12-06 10:00 UTC+7 | TC-D01-05 | Pilot / v0.1 | N/A | Template validation only | NOT RUN | No implementation yet |
| PILOT-001 / 2026-12-06 10:00 UTC+7 | TC-D01-06 | Pilot / v0.1 | N/A | Template validation only | BLOCKED | QA-D01-23 Open |
| PILOT-001 / 2026-12-06 10:00 UTC+7 | TC-D01-07 | Pilot / v0.1 | N/A | Template validation only | NOT RUN | No implementation yet |

### 4.1 Summary
| Tổng case | PASS | FAIL | BLOCKED | NOT RUN | Pass Rate | Rủi ro còn mở |
| --- | --- | --- | --- | --- | --- | --- |
| 7 | 0 | 0 | 1 | 6 | 0% | QA-D01-23 blocks TC-D01-06; No code implemented |

## 5. Review & Human Approval Record

### 5.1 AI Review
| Review ID / Version | Result | Findings | Independent Reviewer / Date |
| --- | --- | --- | --- |
| Pending | Pending | - | - |

### 5.2 Human Approval
| Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
| --- | --- | --- | --- |
| Pending | Unassigned | Pending | Pending |