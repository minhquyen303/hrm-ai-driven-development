# Basic Design — D01 Authentication Login

| Metadata | Giá trị |
| --- | --- |
| Document ID | BD-D01-AUTH-LOGIN |
| Version | 0.1 |
| Status | Draft |
| Related Documents | RD-D01-AUTH-LOGIN v0.1 (Approved), QA-D01-AUTH-LOGIN v0.1 |
| Domain / Scope | D01 Authentication & Authorization — Login Function |
| Owner / Updated | AI Assistant / 2026-12-06 10:00 UTC+7 |

> Pilot test artifact for template validation.

## 1. Business Overview & Scope

### 1.1 Purpose & Outcome
Cung cấp đăng nhập email/password → JWT cho nhân viên truy cập hệ thống HRM. Tham chiếu REQ-D01-01, RD-D01-AC-01..07.

### 1.2 MVP Scope
| In Scope | Out of Scope / Deferred | Source ID / Decision | Status |
| --- | --- | --- | --- |
| Login endpoint, JWT issue, brute-force, audit | Forgot password, MFA, SSO, refresh token | QA-D01-18,20 | Confirmed |

### 1.3 Constraints & Open Questions
| ID | Statement / Question | Source | Affected Scope | Status / Owner |
| --- | --- | --- | --- | --- |
| QA-D01-23 | Unknown email login failure counter | QA-D01-AUTH-BD | Brute-force detail | Open / Security Architect |

## 2. Actors & Roles
| Actor / Role | Approved Responsibility | Allowed Outcome / Data Scope | Source ID | Status |
| --- | --- | --- | --- | --- |
| Employee (All) | Đăng nhập hệ thống | Own account only | PERM-D01-AUTH §6 | Confirmed |
| System | Xác thực, phát token, ghi audit | Full access to auth data | BD-D01-FN-01 | Confirmed |

## 3. Function List
| Function ID | Name | User Goal / Outcome | Actor | Screen/API | RD / AC IDs | MVP Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BD-D01-FN-01 | Sign In (Login) | Đăng nhập nhận JWT | Employee | POST /api/auth/login | UC-D01-01, AC-D01-01..07 | In |

## 4. Overall Business Flow
```mermaid
flowchart LR
  A["Employee"] --> B["POST /api/auth/login"] --> C["JWT Token + Audit"]
```

| Flow ID | Step | Actor / Responsibility | What Happens / Decision | Next Outcome | Source / Function ID |
| --- | --- | --- | --- | --- | --- | --- |
| BD-D01-FLOW-01 | 1 | Employee | Nhập email/password, submit | Request sent | BD-D01-FN-01 |
| BD-D01-FLOW-01 | 2 | System | Validate, authenticate, check brute-force | Allow/Deny | BD-D01-FN-01 |
| BD-D01-FLOW-01 | 3 | System | Issue JWT, record audit | Response returned | BD-D01-FN-01 |

## 5. Screen List & Navigation
| Screen ID | Name / Purpose | Actor | Entry / Exit | Function IDs | Status |
| --- | --- | --- | --- | --- | --- | --- |
| BD-D01-SCR-01 | Login Page | Employee | Entry: direct URL / Exit: dashboard | BD-D01-FN-01 | Confirmed |

```mermaid
flowchart LR
  A["Login Page"] -->|"Submit credentials"| B["Dashboard (on success)"]
  A -->|"Error"| A
```

N/A rationale: API-only endpoints (logout, /api/me) không có screen riêng.

## 6. Function Business Design

### 6.1 BD-D01-FN-01 — Sign In (Login)

| Field | Description |
| --- | --- |
| Requirement / RD / AC | REQ-D01-01, RD-D01-AC-01..07 |
| Purpose / User Outcome | Nhân viên xác thực danh tính, nhận JWT để truy cập hệ thống |
| Actor | Employee (Admin/Manager/Employee) |
| Preconditions / Trigger | Có tài khoản ACTIVE, không bị khóa; trigger: POST /api/auth/login |
| Postconditions | JWT issued (HS256, 30min), audit LOGIN_SUCCESS; hoặc error + audit LOGIN_FAILED |
| Screen / Wireframe | BD-D01-SCR-01 (see below) |
| Input / Output | Input: email, password; Output: JWT, accountId, email, role, employeeId(nullable) |
| Authorization Intent | Public endpoint (no auth required) |

#### Wireframe
```text
+------------------------------------------------+
| HRM - Đăng nhập                                |
| Email    [ user@example.com              ]     |
| Mật khẩu [ ********                       ]     |
| [ Đăng nhập ]                                  |
| {{Validation / error message area}}             |
+------------------------------------------------+
```

#### Screen Items
| Item ID | Label / Purpose | Type / Display Intent | Required / Editable | Validation & Source ID |
| --- | --- | --- | --- | --- |
| BD-D01-ITEM-01 | Email | Text input, email format | Required, Editable | RFC 5322, AC-D01-07 |
| BD-D01-ITEM-02 | Mật khẩu | Password input, masked | Required, Editable | Min 12 chars, AC-D01-01 |
| BD-D01-ITEM-03 | Đăng nhập | Primary button | - | Submits form |

#### Screen Events
| Event ID | Trigger | Preconditions | Business Response / Visible Result | Function / Rule ID |
| --- | --- | --- | --- | --- |
| BD-D01-EVT-01 | Click Đăng nhập | Form valid | Call API, show loading, on success redirect, on error show message | BD-D01-FN-01 |

#### Processing Flow
```mermaid
flowchart TD
  A["POST /api/auth/login"] --> B{"Email format valid?"}
  B -->|No| C["400 Bad Request"]
  B -->|Yes| D{"Account exists?"}
  D -->|No| E["401 Unauthorized + audit LOGIN_FAILED"]
  D -->|Yes| F{"Account ACTIVE?"}
  F -->|No| G["403 Forbidden"]
  F -->|Yes| H{"Account locked?"}
  H -->|Yes| I["423 Locked"]
  H -->|No| J{"Password correct?"}
  J -->|No| K["Increment counter, check lockout, 401 + audit LOGIN_FAILED"]
  J -->|Yes| L["Reset counter, generate JWT, 200 OK + audit LOGIN_SUCCESS"]
```

| Step | Actor / Responsibility | Processing & Decision in Business Terms | Source ID |
| --- | --- | --- | --- |
| 1 | System | Validate email format | AC-D01-07 |
| 2 | System | Lookup account by email (case-insensitive) | RD-D01-AC-03 |
| 3 | System | Check status=ACTIVE | BR-D01-03, AC-D01-04 |
| 4 | System | Check locked_until > now | BR-D01-04, AC-D01-05 |
| 5 | System | Verify BCrypt password | BR-D01-01, AC-D01-01/02 |
| 6 | System | On fail: increment counter, check 5/15min | BR-D01-02, AC-D01-11 |
| 7 | System | On success: reset counter, generate JWT | BR-D01-05, AC-D01-01 |

#### Business Rules
| Rule ID | Condition | Required Outcome | Source / Approval | Status |
| --- | --- | --- | --- | --- | --- |
| BD-D01-RULE-01 | 5 failed attempts in 15min | Lockout 15min for that email | QA-D01-03 | Confirmed |
| BD-D01-RULE-02 | Unknown email | Same response as wrong password (401) | QA-D01-23 | Q&A (Open) |
| BD-D01-RULE-03 | Account INACTIVE | 403 Forbidden | QA-D01-06 | Confirmed |
| BD-D01-RULE-04 | Successful login | Reset failed_login_count, locked_until=null | QA-D01-03 | Confirmed |

#### Exception Flow
| Exception ID | Condition | User/System Outcome | Recovery / Next State | Source ID / Q&A |
| --- | --- | --- | --- | --- | --- |
| BD-D01-EX-01 | DB unavailable | 503 Service Unavailable | Retry later | NFR-D01-05 |
| BD-D01-EX-02 | JWT key missing | 500 Internal Server Error | Alert ops, fix config | NFR-D01-03 |

#### Data Processing
| Data Concept | Owner | Read / Create / Change / Retire Intent | Source / Lifecycle Rule | Downstream Use |
| --- | --- | --- | --- | --- |
| Account | D01 | Read (lookup), Change (counter, last_login_at, token_version) | RD-D01-AC-01, QA-D01-11 | JWT claims, audit |
| AuditLog | D01 | Create (LOGIN_SUCCESS/LOGIN_FAILED) | QA-D01-05 | Security monitoring |

#### Function Traceability
| BD Function/Rule/Screen/Data ID | Requirement / Q&A / RD / AC | DD / API | Test Case |
| --- | --- | --- | --- | --- |
| BD-D01-FN-01 | REQ-D01-01, UC-D01-01, AC-D01-01..07 | DD-D01-01, API-D01-01 | TC-D01-01..04 |
| BD-D01-RULE-01 | QA-D01-03, BR-D01-02 | DD-D01-01 (brute-force) | TC-D01-02 |
| BD-D01-SCR-01 | REQ-D01-01 | - | TC-D01-05 (E2E) |

## 7. Database Design & ERD (Logical)
| Entity ID / Name | Business Meaning | Owning Domain | Relationships / Lifecycle | Source IDs |
| --- | --- | --- | --- | --- |
| BD-D01-DATA-01 Account | Tài khoản đăng nhập | D01 | 1:0..1 → Employee (D02) | REQ-D01-19 |
| BD-D01-DATA-02 AuditLog | Nhật ký bảo mật | D01 | Referenced by Account (email) | REQ-D01-13 |

```mermaid
erDiagram
  Account ||--o{ Employee : "optional 1:1"
  Account ||--o{ AuditLog : "logs"
```

## 8. Authorization Design
| Authorization ID | Actor | Action | Business Resource / Scope | Expected Allow/Deny Outcome | Source / Q&A |
| --- | --- | --- | --- | --- | --- | --- |
| BD-D01-AUTH-01 | Anonymous | Login | /api/auth/login | Allow (public) | PERM-D01-AUTH |
| BD-D01-AUTH-02 | Authenticated | Access protected | All other endpoints | Per RBAC + Data Scope | PERM-D01-AUTH |

## 9. API Design & System Architecture

### 9.1 System Context
```mermaid
flowchart LR
  U["Employee"] --> UI["Login Page (React)"] --> API["POST /api/auth/login"] --> MOD["Auth Module (Spring)"] --> DB[("PostgreSQL")]
```

| Component / Interface | Responsibility | Dependency | Function IDs | Status / Decision |
| --- | --- | --- | --- | --- | --- |
| Login Page (FE) | Collect credentials, call API, store JWT in memory | Auth API | BD-D01-FN-01 | Confirmed |
| Auth Controller | Validate request, delegate to service | Auth Service | BD-D01-FN-01 | Confirmed |
| Auth Service | Business logic: lookup, verify, lockout, JWT | AccountRepo, JwtService, AuditService | BD-D01-FN-01 | Confirmed |
| Account Repository | CRUD Account entity | PostgreSQL | BD-D01-FN-01 | Confirmed |

### 9.2 API Interaction Summary
| Interaction ID | Initiator | Business Purpose | Information Exchanged at Concept Level | Authorization Intent | DD / OpenAPI |
| --- | --- | --- | --- | --- | --- | --- |
| BD-D01-API-01 | Employee (via FE) | Authenticate, get JWT | email, password → JWT, account summary | Public | DD-D01-01 / OpenAPI-D01-01 |

## 10. Non-Functional Requirements
| NFR ID | Approved Quality / Constraint | BD-Level Response | Source / Decision / Q&A | Status |
| --- | --- | --- | --- | --- | --- |
| NFR-D01-01 | Response time < 500ms p95 | Async audit logging, connection pooling | RD-NFR-D01-01 | Confirmed |
| NFR-D01-02 | BCrypt cost=12 | Configure in SecurityConfig | QA-D01-01 | Confirmed |
| NFR-D01-03 | JWT HS256, 30min, ≥256-bit key | JwtService with env key | QA-D01-02 | Confirmed |

## 11. Dependencies & Impact Analysis
| Dependency / Affected Artifact | Direction / Owner | Effect on Function/Data/API | Risk / Mitigation | Source / Status |
| --- | --- | --- | --- | --- | --- |
| QA-D01-23 (Open) | Security Architect | Blocks brute-force detail in DD/Code | Defer unknown-email counter decision | QA-D01-AUTH-BD | Open |

Impact Analysis: N/A (new BD, no existing baseline change).

## 12. Traceability, Q&A, Review & Human Approval

### 12.1 Traceability Summary
| Requirement / Q&A / RD / AC ID | BD Function / Rule / Screen / Data / API ID | DD / API | Code | Test Case / Result |
| --- | --- | --- | --- | --- | --- |
| REQ-D01-01, UC-D01-01, AC-D01-01..07 | BD-D01-FN-01, RULE-01..04, SCR-01, DATA-01..02, API-01 | DD-D01-01, OpenAPI-D01-01 | Pending | Pending |

### 12.2 Open Q&A
| Q&A ID | Question / Decision | Affected IDs / Blocked Scope | Answerer / Status | Evidence |
| --- | --- | --- | --- | --- | --- |
| QA-D01-23 | Unknown email login failure counter | BD-D01-RULE-02, DD-D01-01 brute-force | Security Architect / Open | QA-D01-AUTH-BD v0.1 |

### 12.3 AI Review
| Review ID / Version | Result | Findings | Independent Reviewer / Date |
| --- | --- | --- | --- |
| Pending | Pending | - | - |

### 12.4 Human Approval
| Decision | Approver | Timestamp + Timezone | Exact Version/Scope | Evidence |
| --- | --- | --- | --- | --- | --- |
| Pending | Unassigned | Pending | v0.1 / Login BD | Pending |