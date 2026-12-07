# Requirement — D01 Authentication & Authorization

| Metadata | Value |
| --- | --- |
| Document ID | REQ-D01-AUTH |
| Version | 0.2 |
| Status | **Approved** |
| Related Documents | ai/context/project-overview.md, ai/context/business-context.md, ai/context/tech-stack.md, ai/context/architecture.md, ai/context/security-rules.md, QA-D01-AUTH (docs/qa/d01-auth-qa.md v0.2), PERM-D01-AUTH (docs/design/permission-matrix-d01.md v0.1) |
| Domain / Scope | D01 — Authentication & Authorization |
| Owner / Updated | AI Assistant / 2026-12-06 Asia/Tokyo |
| Human Approval | Project Owner (minhquyen3031994) / 2026-12-06 Asia/Tokyo |

> TEMPLATE v1 — Pending Human Approval. Sao chép sang vị trí artifact thích hợp, thay metadata/placeholder; không ghi đè template. ID là placeholder, không áp chuẩn ID toàn dự án. N/A cần lý do; thiếu thông tin ghi Pending/Q&A. Không dữ liệu thật hoặc secret.
Áp dụng Quality Gates, SDLC Rules và traceability matrix.

## Mục tiêu và phạm vi

**Vấn đề**: Cung cấp cơ chế xác thực (authentication) và phân quyền (authorization) cho hệ thống HRM, đảm bảo chỉ người dùng hợp pháp truy cập được chức năng nghiệp vụ theo vai trò và phạm vi dữ liệu được phép.

**Kết quả mong muốn**: Nhân viên đăng nhập bằng email/mật khẩu, hệ thống cấp JWT token (HS256, 30 phút), kiểm soát truy cập theo 3 role (Admin, Manager, Employee), hỗ trợ đăng xuất (client-side clear + audit log) và lấy thông tin người dùng hiện tại (/api/me). Thông tin tài khoản lưu bền vững trong PostgreSQL với BCrypt cost=12. Có tài khoản demo cho 3 role (seed script riêng, local/test only). Brute-force protection: 5 lần sai/15 phút → khóa 15 phút.

**Actor / Stakeholder**: Nhân viên (Employee), Quản lý (Manager), Quản trị viên (Admin), Hệ thống.

**Trong phạm vi** (Demo/MVP):
- Đăng nhập bằng email + mật khẩu (POST /api/auth/login)
- Phân quyền dựa trên Role (RBAC) — single role per account
- Bảo vệ endpoint nghiệp vụ (chặn anonymous) — public: POST /api/auth/login, GET /api/health
- Đăng xuất (POST /api/auth/logout — ghi audit log + client clear token)
- Lấy thông tin user hiện tại (GET /api/me — accountId, email, role, status, employeeId nullable)
- Lưu tài khoản trong PostgreSQL (schema: id, email, password_hash, role, status, timestamps, failed_login_count, failed_login_window_start, locked_until, token_version)
- Tài khoản demo cho 3 role (seed script, env var passwords, local/test only)
- Brute-force protection (5 attempts/15min window → 15min lockout per email)
- Audit log (login success/failed, logout, 30d retention, application log)
- Token version invalidation khi disable account (không dùng blacklist)
- Permission matrix & data scope (Admin=all, Manager=managed, Employee=self)
- HTTPS bắt buộc production; CORS configured; CSP; Bearer header auth

**Ngoài phạm vi** (Out of Scope cho Demo/MVP):
- Đăng ký tài khoản (self-registration), email verification, approval workflow
- Quên mật khẩu / đặt lại mật khẩu (Forgot/Reset password)
- SSO / OAuth2 / LDAP
- MFA / 2FA
- Session management chi tiết (timeout, concurrent sessions)
- Password rotation, history, complexity enforcement
- Refresh token, JWKS, automatic key rotation
- Phân quyền dựa trên attribute (ABAC) — chỉ RBAC + data scope
- Admin tạo tài khoản (xem xét ở D02 hoặc phase mở rộng)

## Yêu cầu ban đầu

| Requirement ID | Nhu cầu / kết quả | Nguồn evidence | Ưu tiên đã chốt | Xác nhận |
| --- | --- | --- | --- | --- |
| REQ-D01-01 | Nhân viên đăng nhập bằng email và mật khẩu | Khách hàng (pasted content) | High | Confirmed |
| REQ-D01-02 | Hệ thống có 3 Role: Admin, Manager, Employee | Khách hàng (pasted content) | High | Confirmed |
| REQ-D01-03 | Người dùng chưa đăng nhập không được truy cập chức năng nghiệp vụ | Khách hàng (pasted content) | High | Confirmed |
| REQ-D01-04 | Người dùng chỉ được sử dụng chức năng phù hợp với Role và phạm vi quyền hạn | Khách hàng (pasted content) | High | Confirmed |
| REQ-D01-05 | Hệ thống hỗ trợ đăng xuất | Khách hàng (pasted content) | High | Confirmed |
| REQ-D01-06 | Hệ thống có thể lấy thông tin người dùng hiện tại | Khách hàng (pasted content) | High | Confirmed |
| REQ-D01-07 | Thông tin tài khoản được lưu bền vững trong PostgreSQL | Khách hàng (pasted content) | High | Confirmed |
| REQ-D01-08 | Cần có tài khoản demo để kiểm tra từng Role | Khách hàng (pasted content) | Medium | Confirmed |

## Yêu cầu bổ sung từ Q&A (Confirmed via Answered)

| Requirement ID | Nhu cầu / kết quả | Nguồn evidence | Ưu tiên | Xác nhận |
| --- | --- | --- | --- | --- |
| REQ-D01-09 | Mật khẩu hash bằng BCrypt cost factor = 12 | QA-D01-01 | High | **Confirmed** |
| REQ-D01-10 | JWT: HS256, Access Token TTL 30 phút, không Refresh Token, signing key ≥256-bit từ env var | QA-D01-02 | High | **Confirmed** |
| REQ-D01-11 | Brute-force: 5 lần sai/15 phút → khóa 15 phút per email; reset counter khi login thành công | QA-D01-03 | High | **Confirmed** |
| REQ-D01-12 | HTTPS bắt buộc production; Bearer header auth; CORS configured; CSP | QA-D01-04 | High | **Confirmed** |
| REQ-D01-13 | Audit log: login success/failed, logout; retention 30 ngày; application log; không ghi secret | QA-D01-05 | Medium | **Confirmed** |
| REQ-D01-14 | Token revocation: logout client-side clear + audit log; disable account → tăng token_version; không blacklist | QA-D01-06 | High | **Confirmed** |
| REQ-D01-15 | Password policy: min 12 chars, max 72 bytes UTF-8; không complexity/expiry/history | QA-D01-07 | Medium | **Confirmed** |
| REQ-D01-16 | Permission matrix: Admin/Manager/Employee per resource/action (xem Permission Matrix 1.2) | QA-D01-08 | High | **Confirmed** |
| REQ-D01-17 | Single role per account: ADMIN, MANAGER, hoặc EMPLOYEE; không combine | QA-D01-09 | High | **Confirmed** |
| REQ-D01-18 | /api/me trả về accountId, email, role, status, employeeId (nullable) | QA-D01-10 | High | **Confirmed** |
| REQ-D01-19 | Account schema: id, email(unique CI), password_hash, role, status(ACTIVE/INACTIVE), timestamps, failed_login_count, failed_login_window_start, locked_until, token_version | QA-D01-11 | High | **Confirmed** |
| REQ-D01-20 | Account ↔ Employee (D02): 1-1 optional; D02.employees.account_id FK UNIQUE nullable; không auto-create | QA-D01-12 | High | **Confirmed** |
| REQ-D01-21 | Account ↔ Organization (D03): không direct link; D03.departments.manager_employee_id FK to D02.employees | QA-D01-13 | High | **Confirmed** |
| REQ-D01-22 | Demo accounts: 3 accounts via separate seed script, passwords from env vars, local/test only | QA-D01-14 | Medium | **Confirmed** |
| REQ-D01-23 | Public endpoints: POST /api/auth/login, GET /api/health; rest authenticated + authorized | QA-D01-15 | High | **Confirmed** |
| REQ-D01-24 | Data scope: Admin=all company, Manager=managed employees/requests, Employee=self only; backend enforcement | QA-D01-16 | High | **Confirmed** |
| REQ-D01-25 | Forgot/Reset password: Out of Scope | QA-D01-18 | N/A | **Confirmed** |
| REQ-D01-26 | Self-registration/Admin create account: Out of Scope (deferred to D02/phase 2) | QA-D01-19 | N/A | **Confirmed** |
| REQ-D01-27 | MFA/2FA: Out of Scope | QA-D01-20 | N/A | **Confirmed** |

## Ràng buộc và NFR (Đã cập nhật theo Q&A)

| ID | Ràng buộc / NFR | Cách đo / mục tiêu đã chốt | Nguồn / Q&A |
| --- | --- | --- | --- |
| NFR-D01-01 | Mật khẩu không được lưu plaintext | BCrypt cost=12, verify tại login | QA-D01-01 / REQ-D01-09 |
| NFR-D01-02 | Token JWT an toàn | HS256, Access Token 30 phút, no refresh, signing key ≥256-bit env var, Secrets Manager trên AWS | QA-D01-02 / REQ-D01-10 |
| NFR-D01-03 | Bảo vệ brute-force / rate limiting | 5 attempts / 15 min window → 15 min lockout per email; reset on success | QA-D01-03 / REQ-D01-11 |
| NFR-D01-04 | HTTPS bắt buộc production | TLS termination tại ALB/CloudFront; local cho HTTP; Bearer header; CORS configured; CSP | QA-D01-04 / REQ-D01-12 |
| NFR-D01-05 | Audit log cho login/logout/failed attempts | Login success/failed, logout; 30 ngày retention; application log; no password/JWT | QA-D01-05 / REQ-D01-13 |
| NFR-D01-06 | Token revocation khi disable account | Logout client-side + audit log; disable account → tăng token_version; không blacklist | QA-D01-06 / REQ-D01-14 |
| NFR-D01-07 | Password policy | Min 12 chars, max 72 bytes UTF-8; không complexity/expiry/history | QA-D01-07 / REQ-D01-15 |

## Câu hỏi, phụ thuộc và bàn giao

| Q&A ID / link | Requirement ID | Vấn đề / phụ thuộc | Phần bị chặn |
| --- | --- | --- | --- |
| QA-D01-01 | REQ-D01-01, REQ-D01-09 | Mật khẩu hash thuật toán gì? | RD: password storage, login verify |
| QA-D01-02 | REQ-D01-01, REQ-D01-06, REQ-D01-10 | JWT: thuật toán, TTL, refresh, key management | RD: token design, BD: security config |
| QA-D01-03 | REQ-D01-03, REQ-D01-11 | Rate limiting / brute-force protection | RD: security requirements |
| QA-D01-04 | REQ-D01-01..08, REQ-D01-12 | HTTPS, CORS, CSP, cookie flags | BD: infra/security config |
| QA-D01-05 | REQ-D01-01, REQ-D01-05, REQ-D01-13 | Audit log: scope, retention, storage | RD: audit requirements, BD: logging design |
| QA-D01-06 | REQ-D01-04, REQ-D01-05, REQ-D01-14 | Token revocation strategy | RD: session management, BD: token store design |
| QA-D01-07 | REQ-D01-01, REQ-D01-15 | Password policy | RD: validation rules |
| QA-D01-08 | REQ-D01-02, REQ-D01-04, REQ-D01-16 | Permission matrix | RD: authorization rules, BD: permission model |
| QA-D01-09 | REQ-D01-02, REQ-D01-04, REQ-D01-17 | Role combination | RD: role model, BD: data model |
| QA-D01-10 | REQ-D01-06, REQ-D01-18 | Current user API contract | RD: API contract, BD: data model |
| QA-D01-11 | REQ-D01-07, REQ-D01-19 | Account schema | BD: database design, DD: Flyway migration |
| QA-D01-12 | REQ-D01-07, REQ-D01-20 | Account ↔ Employee (D02) | BD: cross-domain model, D02 dependency |
| QA-D01-13 | REQ-D01-07, REQ-D01-21 | Account ↔ Organization (D03) | BD: cross-domain model, D03 dependency |
| QA-D01-14 | REQ-D01-08, REQ-D01-22 | Demo account strategy | BD: seed strategy, DD: migration |
| QA-D01-15 | REQ-D01-03, REQ-D01-23 | Endpoint classification | RD: endpoint classification, BD: security config |
| QA-D01-16 | REQ-D01-04, REQ-D01-24 | Resource-level permission / data scope | RD: authorization rules, BD: permission model |
| QA-D01-17 | REQ-D01-05 | Logout strategy | RD: logout flow, BD: token store |
| QA-D01-18 | REQ-D01-01, REQ-D01-25 | Forgot/Reset password | RD: scope boundary |
| QA-D01-19 | REQ-D01-01, REQ-D01-26 | Account registration | RD: scope boundary |
| QA-D01-20 | REQ-D01-01, REQ-D01-27 | MFA/2FA | RD: scope boundary |

---

Link matrix Requirement → Q&A → RD; chưa có RD ghi Pending, không tự tạo RD trong Requirement.

## Review và Human Approval record

| AI Review / target version | Human decision | Approver | Thời điểm + múi giờ | Evidence / phạm vi |
| --- | --- | --- | --- | --- |
| RR-D01-AUTH-001 / v0.2 | **Approve** | Project Owner (minhquyen3031994) | 2026-12-06 Asia/Tokyo | Full REQ-D01-AUTH v0.2 — all 27 requirements (8 original + 19 supplemental), NFRs, dependencies |

Chỉ ghi Approve / Request changes / Reject khi có quyết định thực tế đúng phiên bản. Template hoặc AI Review PASS không phê duyệt tài liệu sinh ra.