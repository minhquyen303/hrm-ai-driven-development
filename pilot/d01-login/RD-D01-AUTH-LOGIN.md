# Requirements Definition — D01 Authentication Login

| Metadata | Giá trị |
| --- | --- |
| Document ID | RD-D01-AUTH-LOGIN |
| Version | 0.1 |
| Status | Draft |
| Related Documents | REQ-D01-AUTH-LOGIN v0.1 (Approved), QA-D01-AUTH-LOGIN v0.1 (3 Answered, 1 Open) |
| Domain / Scope | D01 Authentication & Authorization — Login Function |
| Owner / Updated | AI Assistant / 2026-12-06 10:00 UTC+7 |

> Pilot test artifact for template validation.

## 1. Overview & Traceability

### 1.1 Source Requirements
| Requirement ID | Version | Approval Evidence | Scope Covered |
| --- | --- | --- | --- |
| REQ-D01-01 | 0.1 | REQ-D01-AUTH-LOGIN | User Login |
| REQ-D01-11 | 0.1 | REQ-D01-AUTH-LOGIN | Brute-force Protection |
| REQ-D01-13 | 0.1 | REQ-D01-AUTH-LOGIN | Audit Logging |

### 1.2 Resolved Q&A Applied
| Q&A ID | Decision | Applied To |
| --- | --- | --- |
| QA-D01-01 | BCrypt cost=12 | Password hashing in DD |
| QA-D01-02 | HS256, 30min, no refresh | JWT config in DD |
| QA-D01-03 | 5 fails/15min → 15min lockout | Brute-force logic in DD |

### 1.3 Open Q&A (Blocking)
| Q&A ID | Question | Blocks RD Section |
| --- | --- | --- |
| QA-D01-23 | Unknown email login failure counter | AC-D01-03, Brute-force detail |

> QA-D01-23 Open chặn DD/Code implementation cho brute-force detail.

## 2. Use Cases

| UC ID | Name | Actor | Trigger | Primary Outcome | Priority | Source Req/AC |
| --- | --- | --- | --- | --- | --- | --- |
| UC-D01-01 | Sign In (Login) | Employee | POST /api/auth/login | JWT token issued, audit logged | High | REQ-D01-01, AC-D01-01/02/03 |

### 2.1 Use Case Details

#### UC-D01-01: Sign In (Login)
| Field | Description |
| --- | --- |
| Actor | Employee (Admin/Manager/Employee roles) |
| Preconditions | Account exists, status=ACTIVE, not locked |
| Postconditions | JWT issued (HS256, 30min), audit LOGIN_SUCCESS recorded |
| Main Flow | 1. Client POST /api/auth/login {email, password}<br>2. Server validates email format<br>3. Server looks up account by email (CI)<br>4. Server verifies password with BCrypt cost=12<br>5. Server checks account status=ACTIVE, not locked<br>6. Server increments token_version (if first login after disable)<br>7. Server generates JWT with claims: accountId, email, role, employeeId<br>8. Server returns 200 OK + JWT<br>9. Server records audit LOGIN_SUCCESS |
| Alternative Flows | A1: Invalid email format → 400 Bad Request<br>A2: Account not found → 401 Unauthorized (same as wrong password)<br>A3: Wrong password → 401 + increment failed_login_count + audit LOGIN_FAILED<br>A4: Account INACTIVE → 403 Forbidden<br>A5: Account locked (failed_login_count ≥ 5, locked_until > now) → 423 Locked |
| Exception Flows | E1: DB unavailable → 503 Service Unavailable<br>E2: JWT signing key missing → 500 Internal Server Error |
| Business Rules | BR-D01-01, BR-D01-02, BR-D01-03 |
| Data Concepts | Account, AuditLog |

## 3. Acceptance Criteria

| AC ID | UC ID | Scenario | Given / When / Then | Test Type | Priority | Source Q&A |
| --- | --- | --- | --- | --- | --- | --- |
| AC-D01-01 | UC-D01-01 | Valid credentials | Given ACTIVE account, When POST correct credentials, Then 200 + JWT + LOGIN_SUCCESS | Integration | High | QA-D01-01,02 |
| AC-D01-02 | UC-D01-01 | Invalid password | Given ACTIVE account, When POST wrong password, Then 401 + LOGIN_FAILED + counter++ | Integration | High | QA-D01-03 |
| AC-D01-03 | UC-D01-01 | Unknown email | Given email not in DB, When POST, Then 401 (same as invalid) | Integration | High | QA-D01-23 (Open) |
| AC-D01-04 | UC-D01-01 | Account INACTIVE | Given INACTIVE account, When POST correct credentials, Then 403 | Integration | High | QA-D01-06 |
| AC-D01-05 | UC-D01-01 | Account locked | Given locked account (5 fails), When POST, Then 423 Locked | Integration | High | QA-D01-03 |
| AC-D01-06 | UC-D01-01 | Lockout expires | Given locked, wait 15min, When POST correct, Then 200 + counter reset | Integration | High | QA-D01-03 |
| AC-D01-07 | UC-D01-01 | Invalid email format | When POST malformed email, Then 400 Bad Request | Unit | Medium | - |
| AC-D01-11 | UC-D01-01 | Brute-force counter | 5 fails in 15min → lockout 15min per email | Integration | High | QA-D01-03 |
| AC-D01-13 | UC-D01-01 | Audit log | Every attempt creates audit record | Integration | High | - |

## 4. Non-Functional Requirements

| NFR ID | Category | Requirement | Metric / Threshold | Verification Method | Source Req/Q&A | Status |
| --- | --- | --- | --- | --- | --- | --- |
| NFR-D01-01 | Performance | Login response time | < 500ms p95 | Load test | REQ-D01-01 | Confirmed |
| NFR-D01-02 | Security | Password hash | BCrypt cost=12 | Code review | QA-D01-01 | Confirmed |
| NFR-D01-03 | Security | JWT signing | HS256, ≥256-bit key | Config review | QA-D01-02 | Confirmed |
| NFR-D01-04 | Security | HTTPS mandatory | Production only | Deployment check | QA-D01-04 | Confirmed |
| NFR-D01-05 | Availability | Login endpoint | 99.9% uptime | Monitoring | NFR | Confirmed |

## 5. Data Dictionary (Logical)

| Entity / Concept | Owner | Attributes (Logical) | Relationships | Constraints / Rules | Source |
| --- | --- | --- | --- | --- | --- |
| Account | D01 | id: UUID, email: String(CI unique), password_hash: String, role: Enum(ADMIN/MANAGER/EMPLOYEE), status: Enum(ACTIVE/INACTIVE), failed_login_count: Int, failed_login_window_start: Timestamp, locked_until: Timestamp, token_version: Int, created_at, updated_at, last_login_at | 1:0..1 → Employee (D02 owns FK) | email CI unique; status default ACTIVE; token_version default 0 | REQ-D01-19, QA-D01-11 |
| AuditLog | D01 | id: UUID, event_type: Enum(LOGIN_SUCCESS/LOGIN_FAILED/LOGOUT), account_email: String, actor_account_id: UUID(nullable), ip_address: String, user_agent: String, timestamp: Timestamp, details: JSON | - | Retention 30 days; no secrets | REQ-D01-13, QA-D01-05 |

## 6. API Contracts (High-Level)

| API ID | Operation | Purpose | Input Concepts | Output Concepts | Error Scenarios | AuthZ Intent | Source UC/AC |
| --- | --- | --- | --- | --- | --- | --- | --- |
| API-D01-01 | POST /api/auth/login | Authenticate user, issue JWT | email, password | JWT token, account summary | 400, 401, 403, 423, 500 | Public (no auth required) | UC-D01-01, AC-D01-01..07 |

## 7. Business Rules (Consolidated)

| Rule ID | Condition | Required Outcome | Source AC/QA | Status |
| --- | --- | --- | --- | --- |
| BR-D01-01 | Email not in DB | 401 Unauthorized (indistinguishable from wrong password) | AC-D01-03, QA-D01-23 | Q&A (Open) |
| BR-D01-02 | 5 failed attempts in 15min window | Lockout 15min for that email | AC-D01-11, QA-D01-03 | Confirmed |
| BR-D01-03 | Account status = INACTIVE | 403 Forbidden | AC-D01-04, QA-D01-06 | Confirmed |
| BR-D01-04 | Account locked_until > now | 423 Locked | AC-D01-05, QA-D01-03 | Confirmed |
| BR-D01-05 | Successful login after lockout | Reset failed_login_count, locked_until=null | AC-D01-06, QA-D01-03 | Confirmed |

## 8. Constraints & Assumptions

| ID | Statement | Type | Source | Affected Scope | Status |
| --- | --- | --- | --- | --- | --- |
| CON-D01-01 | No MFA, no refresh token, no SSO | Constraint | QA-D01-18,20 | All login flows | Confirmed |
| CON-D01-02 | Demo accounts seeded for local/test only | Assumption | QA-D01-14 | Local dev | Confirmed |

## 9. Dependencies

| Dependency ID | External System / Domain | Interface / Contract | Impact if Unavailable | Mitigation | Source |
| --- | --- | --- | --- | --- | --- |
| DEP-D01-01 | Database (PostgreSQL) | JDBC / JPA | Login unavailable | Health check, circuit breaker | NFR-D01-05 |
| DEP-D01-02 | D02 Employee (for employeeId) | Internal API / DB join | employeeId=null in JWT | Graceful degradation | UC-D01-01 |

## 10. Traceability Matrix

| Requirement / Q&A / AC ID | UC ID | NFR ID | Data Concept | API ID | BR ID | BD ID | DD ID | Code | Test Case |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| REQ-D01-01 | UC-D01-01 | NFR-D01-01 | Account | API-D01-01 | BR-D01-01..05 | BD-D01-FN-01 | DD-D01-01 | TC-D01-01 |
| REQ-D01-11 | UC-D01-01 | - | Account, AuditLog | API-D01-01 | BR-D01-02,04,05 | BD-D01-FN-01 | DD-D01-01 | TC-D01-02 |
| REQ-D01-13 | UC-D01-01 | - | AuditLog | API-D01-01 | - | BD-D01-FN-01 | DD-D01-01 | TC-D01-03 |
| QA-D01-23 | - | - | - | - | BR-D01-01 | - | DD-D01-01 | TC-D01-04 |

## 11. Review & Human Approval Record

### 11.1 AI Review
| Review ID / Version | Result | Findings | Independent Reviewer / Date |
| --- | --- | --- | --- |
| Pending | Pending | - | - |

### 11.2 Human Approval
| Decision | Approver | Timestamp + Timezone | Exact Version/Scope | Evidence |
| --- | --- | --- | --- | --- |
| Pending | Unassigned | Pending | v0.1 / Login RD | Pending |