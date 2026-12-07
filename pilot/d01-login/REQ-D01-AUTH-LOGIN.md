# Requirement — D01 Authentication Login

| Metadata | Giá trị |
| --- | --- |
| Document ID | REQ-D01-AUTH-LOGIN |
| Version | 0.1 |
| Status | Draft |
| Related Documents | Project Charter §3.2 D01; BD-D01-AUTH v0.2 (Pending Review) |
| Domain / Scope | D01 Authentication & Authorization — Login Function |
| Owner / Updated | AI Assistant / 2026-12-06 10:00 UTC+7 |

> Pilot test artifact for template validation. Not for approval.

## 1. Business Context

### 1.1 Business Need & Outcome
Nhân viên cần đăng nhập vào hệ thống HRM bằng email/password để nhận JWT token, từ đó truy cập các tính năng nghiệp vụ theo quyền hạn. Pain point: hiện chưa có authentication mechanism.

### 1.2 Stakeholders & Actors
| Actor / Role | Trách nhiệm nghiệp vụ | Nguồn phê duyệt | Trạng thái |
| --- | --- | --- | --- |
| Employee (All roles) | Đăng nhập để truy cập hệ thống | Project Charter §3.2 | Confirmed |
| System | Xác thực, phát token, ghi audit | BD-D01-AUTH §6 | Confirmed |

### 1.3 Constraints & Assumptions
| ID | Ràng buộc / Giả định | Nguồn | Phạm vi ảnh hưởng | Trạng thái |
| --- | --- | --- | --- | --- |
| CON-D01-01 | Chỉ hỗ trợ email/password (không MFA, SSO) | QA-D01-01, QA-D01-18 | FN-D01-01 | Confirmed |
| CON-D01-02 | JWT HS256, TTL 30 phút, không refresh token | QA-D01-02 | FN-D01-01 | Confirmed |
| CON-D01-03 | Brute-force: 5 fails/15min → lockout 15min per email | QA-D01-03 | FN-D01-01 | Confirmed |

## 2. Scope

### 2.1 In Scope (MVP)
| Feature Area | Expected Functions | Source ID / Decision | Status |
| --- | --- | --- | --- |
| Login | POST /api/auth/login — email/password → JWT | REQ-D01-01, QA-D01-01 | Confirmed |
| Brute-force Protection | Lockout sau 5 lần sai trong 15 phút | REQ-D01-11, QA-D01-03 | Confirmed |
| Audit Log | Ghi LOGIN_SUCCESS, LOGIN_FAILED | REQ-D01-13, QA-D01-05 | Confirmed |

### 2.2 Out of Scope (MVP)
| Feature | Lý do | Nguồn quyết định |
| --- | --- | --- |
| Forgot/Reset password | Out of Scope | QA-D01-18 |
| MFA/2FA | Out of Scope | QA-D01-20 |
| Self-registration | Deferred to D02/Phase 2 | QA-D01-19 |

## 3. Functional Requirements

| Req ID | Name | Description | Actor | Priority | Acceptance Criteria IDs | Source / Status |
| --- | --- | --- | --- | --- | --- | --- |
| REQ-D01-01 | User Login | Nhân viên đăng nhập email/password, nhận JWT | Employee | High | AC-D01-01, AC-D01-02 | Confirmed |
| REQ-D01-11 | Brute-force Protection | Khóa tài khoản tạm thời sau nhiều lần sai | System | High | AC-D01-11, AC-D01-12 | Confirmed |
| REQ-D01-13 | Audit Logging | Ghi log đăng nhập thành công/thất bại | System | High | AC-D01-13 | Confirmed |

## 4. Non-Functional Requirements

| NFR ID | Category | Requirement | Threshold / Metric | Source / Decision | Status |
| --- | --- | --- | --- | --- | --- |
| NFR-D01-01 | Performance | Login response time | < 500ms (p95) | BD-D01-AUTH NFR | Confirmed |
| NFR-D01-02 | Security | Password hash | BCrypt cost=12 | QA-D01-01 | Confirmed |
| NFR-D01-03 | Security | JWT signing key | ≥256-bit, env var, Secrets Manager | QA-D01-02 | Confirmed |
| NFR-D01-04 | Availability | Login endpoint availability | 99.9% | NFR | Confirmed |

## 5. Business Rules

| Rule ID | Condition | Required Outcome | Source / Approval | Status |
| --- | --- | --- | --- | --- |
| BR-D01-01 | Email không tồn tại trong DB | Trả về 401 Unauthorized (không phân biệt user tồn tại/không) | QA-D01-23 (Open) | Q&A |
| BR-D01-02 | Password sai 5 lần trong 15 phút | Lockout 15 phút cho email đó | QA-D01-03 | Confirmed |
| BR-D01-03 | Tài khoản INACTIVE | Từ chối đăng nhập, trả về 403 | QA-D01-06 | Confirmed |

## 6. Data Requirements (Logical)

| Data Concept | Owner | Attributes (Logical) | Relationships | Lifecycle Rules | Source |
| --- | --- | --- | --- | --- | --- |
| Account | D01 | id, email(CI unique), password_hash, role, status, failed_login_count, locked_until, token_version | 1:0..1 → Employee (D02 owns FK) | Created by Admin/D02; status managed by Admin | REQ-D01-19 |

## 7. Acceptance Criteria

| AC ID | Requirement ID | Scenario | Given / When / Then | Priority | Status |
| --- | --- | --- | --- | --- | --- |
| AC-D01-01 | REQ-D01-01 | Valid credentials | Given account ACTIVE, When POST /api/auth/login with correct email/password, Then 200 OK + JWT + LOGIN_SUCCESS audit | High | Confirmed |
| AC-D01-02 | REQ-D01-01 | Invalid password | Given account ACTIVE, When POST /api/auth/login with wrong password, Then 401 + LOGIN_FAILED audit | High | Confirmed |
| AC-D01-03 | REQ-D01-01 | Unknown email | Given email not in DB, When POST /api/auth/login, Then 401 (same as invalid password) | High | Q&A (QA-D01-23) |
| AC-D01-11 | REQ-D01-11 | Lockout after 5 fails | Given 4 failed attempts, When 5th failed attempt, Then 423 Locked + lockout 15min | High | Confirmed |
| AC-D01-12 | REQ-D01-11 | Lockout reset on success | Given account locked, When correct password, Then lockout cleared, 200 OK | High | Confirmed |
| AC-D01-13 | REQ-D01-13 | Audit log recorded | Given login attempt, When processed, Then audit record created with timestamp, email, result | High | Confirmed |

## 8. Open Questions (Q&A)

| Q&A ID | Question / Decision | Affected Req/AC IDs | Answerer / Status | Evidence / Link |
| --- | --- | --- | --- | --- |
| QA-D01-23 | Unknown email login failure counter: only existing accounts? unknown emails also locked? storage? | REQ-D01-01, AC-D01-03, BR-D01-01 | Pending / Open | QA-D01-AUTH-BD v0.1 |

## 9. Traceability Summary

| Requirement ID | Q&A ID | RD / AC ID | BD ID | DD / API ID | Code | Test Case |
| --- | --- | --- | --- | --- | --- | --- |
| REQ-D01-01 | QA-D01-23 | RD-D01-AC-01 | BD-D01-FN-01 | DD-D01-01 | Pending | Pending |
| REQ-D01-11 | - | RD-D01-AC-11 | BD-D01-FN-01 | DD-D01-01 | Pending | Pending |

## 10. Review & Human Approval Record

### 10.1 AI Review
| Review ID / Version | Result | Findings | Independent Reviewer / Date |
| --- | --- | --- | --- |
| Pending | Pending | - | - |

### 10.2 Human Approval
| Decision | Approver | Timestamp + Timezone | Exact Version/Scope | Evidence |
| --- | --- | --- | --- | --- |
| Pending | Unassigned | Pending | v0.1 / Login scope | Pending |