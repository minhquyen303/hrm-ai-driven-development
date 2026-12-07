# Q&A — D01 Authentication & Authorization

| Metadata | Value |
| --- | --- |
| Document ID | QA-D01-AUTH |
| Version | 0.2 |
| Status | **Approved** |
| Related Documents | REQ-D01-AUTH (docs/requirements/d01-auth-requirement.md v0.2), PERM-D01-AUTH (docs/design/permission-matrix-d01.md v0.1), ai/context/business-context.md, ai/context/security-rules.md, ai/rules/database-rules.md |
| Domain / Scope | D01 — Authentication & Authorization |
| Owner / Updated | AI Assistant / 2026-12-06 Asia/Tokyo |
| Human Approval | Project Owner (minhquyen3031994) / 2026-12-06 Asia/Tokyo |

> TEMPLATE v1 — Pending Human Approval. Sao chép sang vị trí artifact thích hợp, thay metadata/placeholder; không ghi đè template. ID là placeholder, không áp chuẩn ID toàn dự án. N/A cần lý do; thiếu thông tin ghi Pending/Q&A. Không dữ liệu thật hoặc secret.
Áp dụng Quality Gates, SDLC Rules và traceability matrix.

## Phạm vi làm rõ

Domain D01 — Authentication & Authorization. Nguồn: Requirement REQ-D01-AUTH v0.1 từ khách hàng (pasted content 2026-12-06). Artifact bị ảnh hưởng: RD, BD, DD, Code, Test cho D01; phụ thuộc cross-domain với D02 (Employee), D03 (Organization).

## Câu hỏi và câu trả lời

| Q&A ID | Affected ID / nguồn | Câu hỏi | Người trả lời | Trạng thái | Câu trả lời | Evidence / ngày xác nhận | Phần bị chặn |
| --- | --- | --- | --- | --- | --- | --- | --- |
| QA-D01-01 | REQ-D01-01 | Mật khẩu hash thuật toán gì? (bcrypt cost factor? argon2 params?) | Chủ dự án / Security lead | **Confirmed** | Sử dụng BCrypt, cost factor = 12. Không lưu mật khẩu dạng plaintext. | Khách hàng (pasted content 2026-12-06) | RD: password storage, login verify |
| QA-D01-02 | REQ-D01-01, REQ-D01-06 | JWT: thuật toán ký (RS256/HS256), access token TTL, refresh token TTL, revocation strategy, key management (rotation, JWKS?) | Chủ dự án / Security lead | **Confirmed** | HS256, Access Token hết hạn sau 30 phút. Không sử dụng Refresh Token, JWKS. Signing key ngẫu nhiên tối thiểu 256 bit, lưu qua environment variable; khi lên AWS sử dụng Secrets Manager. Chưa tự động rotation. | Khách hàng (pasted content 2026-12-06) | RD: token design, BD: security config |
| QA-D01-03 | REQ-D01-03 | Rate limiting / brute-force protection: ngưỡng (số lần), window (thời gian), lockout duration, áp dụng cho IP hay account? | Chủ dự án / Security lead | **Confirmed** | Sau 5 lần đăng nhập sai liên tiếp trong 15 phút, tạm khóa đăng nhập của email đó trong 15 phút. Reset bộ đếm khi đăng nhập thành công. Chưa cần rate limiting theo IP. | Khách hàng (pasted content 2026-12-06) | RD: security requirements |
| QA-D01-04 | REQ-D01-01..08 | HTTPS enforcement, cookie secure flags, SameSite, CORS policy (allowed origins), CSP | Chủ dự án / Infra lead | **Confirmed** | Local cho phép HTTP. Khi deploy AWS bắt buộc HTTPS. JWT lưu trong bộ nhớ frontend, gửi qua Authorization Bearer Header; không dùng cookie nên cookie flags không áp dụng. CORS chỉ cho phép origin được cấu hình. CSP giới hạn tài nguyên từ nguồn tin cậy. | Khách hàng (pasted content 2026-12-06) | BD: infra/security config |
| QA-D01-05 | REQ-D01-01, REQ-D01-05 | Audit log: ghi gì (login success/failed, logout, password change, token refresh), retention (bao lâu), storage (DB table, file, SIEM?) | Chủ dự án / Compliance | **Confirmed** | Ghi nhận Login Success, Login Failed, Logout, thời gian và account ID nếu xác định được. Sử dụng application log, retention 30 ngày. Không ghi password hoặc JWT. Sau này tích hợp CloudWatch Logs. | Khách hàng (pasted content 2026-12-06) | RD: audit requirements, BD: logging design |
| QA-D01-06 | REQ-D01-04, REQ-D01-05 | Token revocation: khi đổi mật khẩu, disable account, logout — invalidate all sessions? Cần token blacklist/denylist hay short TTL + refresh token rotation? | Chủ dự án / Security lead | **Confirmed** | Logout chỉ xóa token phía client. Không dùng blacklist. Backend kiểm tra account status và token version mỗi lần xác thực. Khi disable account, tăng token version để vô hiệu hóa token cũ. Password Change ngoài phạm vi hiện tại. | Khách hàng (pasted content 2026-12-06) | RD: session management, BD: token store design |
| QA-D01-07 | REQ-D01-01 | Password policy: min length, complexity (upper/lower/digit/special), expiration (days), history (không reuse N lần cuối) | Chủ dự án / Security lead | **Confirmed** | Tối thiểu 12 ký tự, tối đa 72 byte UTF-8 do giới hạn BCrypt. Không bắt buộc tổ hợp ký tự đặc biệt, không yêu cầu đổi mật khẩu định kỳ hoặc password history. | Khách hàng (pasted content 2026-12-06) | RD: validation rules |
| QA-D01-08 | REQ-D01-02, REQ-D01-04 | Permission matrix: Admin/Manager/Employee được làm gì cụ thể? Danh sách permission per resource/action. Resource-level permissions có không? | Chủ dự án / Business lead | **Confirmed** | Admin quản lý nhân viên, phòng ban, chức vụ. Manager xem nhân viên thuộc phạm vi quản lý và duyệt yêu cầu được giao. Employee xem hồ sơ cá nhân và gửi yêu cầu. Manager cũng có quyền nghiệp vụ cá nhân như Employee. Chi tiết tại Permission Matrix (bổ sung). | Khách hàng (pasted content 2026-12-06) | RD: authorization rules, BD: permission model |
| QA-D01-09 | REQ-D01-02, REQ-D01-04 | Role có thể combine không? (User có thể là cả Manager và Employee?) Nếu có, priority/union logic thế nào? | Chủ dự án / Business lead | **Confirmed** | Mỗi tài khoản chỉ có một Role: ADMIN, MANAGER hoặc EMPLOYEE. Không hỗ trợ kết hợp nhiều Role. | Khách hàng (pasted content 2026-12-06) | RD: role model, BD: data model |
| QA-D01-10 | REQ-D01-06 | "Thông tin người dùng hiện tại" (/api/me) bao gồm gì? Chỉ account info (email, role, status) hay cả employee profile (tên, org unit, manager)? | Chủ dự án / Business lead | **Confirmed** | /api/me trả về accountId, email, role, status và employeeId nếu đã liên kết. Chưa trả về thông tin phòng ban hoặc hồ sơ nhân viên chi tiết. | Khách hàng (pasted content 2026-12-06) | RD: API contract, BD: data model |
| QA-D01-11 | REQ-D01-07 | Schema bảng account: fields nào? (id, email, password_hash, full_name?, role, status, created_at, updated_at, last_login_at, failed_login_count, locked_until?) Email unique? Status enum values? | Chủ dự án / DBA | **Confirmed** | Bao gồm id, email, password_hash, role, status, created_at, updated_at, last_login_at, failed_login_count, failed_login_window_start, locked_until, token_version. Email unique, không phân biệt hoa thường. Status: ACTIVE, INACTIVE. | Khách hàng (pasted content 2026-12-06) | BD: database design, DD: Flyway migration |
| QA-D01-12 | REQ-D01-07 | Quan hệ Account ↔ Employee (D02): 1-1? FK ở đâu? Tự động tạo account khi tạo employee? Account tồn tại độc lập employee? | Chủ dự án / D02 Owner | **Confirmed** | Quan hệ 1-1, không bắt buộc liên kết ngay. Bảng employees của D02 sẽ chứa account_id là FK, UNIQUE và nullable. Không tự động tạo account khi tạo employee trong phạm vi hiện tại. | Khách hàng (pasted content 2026-12-06) | BD: cross-domain model, D02 dependency |
| QA-D01-13 | REQ-D01-07 | Quan hệ Account ↔ Organization (D03): Manager quản lý org unit nào? FK manager_id ở org_unit hay mapping table? | Chủ dự án / D03 Owner | **Confirmed** | Không liên kết trực tiếp Account với Department. D03 sẽ hỗ trợ manager_employee_id trong bảng departments khi tích hợp với D02. Mỗi phòng ban có tối đa một Manager trong bản demo. | Khách hàng (pasted content 2026-12-06) | BD: cross-domain model, D03 dependency |
| QA-D01-14 | REQ-D01-08 | Demo account: credentials cố định hay random? Seed qua Flyway migration hay script riêng? Môi trường nào có demo (local, staging, production)? | Chủ dự án / DevOps | **Confirmed** | Tạo 3 tài khoản demo tương ứng 3 Role bằng seeding script riêng. Mật khẩu được cung cấp qua environment variables. Chỉ seed ở local/test, không tự động seed production. | Khách hàng (pasted content 2026-12-06) | BD: seed strategy, DD: migration |
| QA-D01-15 | REQ-D01-03 | "Chức năng nghiệp vụ" bao gồm endpoint nào? /api/health cũng bị chặn không? (Hiện tại SecurityConfiguration cho permitAll GET /api/health) | Chủ dự án / Tech lead | **Confirmed** | Cho phép public POST /api/auth/login và GET /api/health. Các API nghiệp vụ khác bắt buộc xác thực và kiểm tra quyền. Health endpoint không trả về thông tin nhạy cảm. | Khách hàng (pasted content 2026-12-06) | RD: endpoint classification, BD: security config |
| QA-D01-16 | REQ-D01-04 | "Phạm vi quyền hạn" = resource-level (org unit, department, own data)? Cần data scope rules: Manager xem được employee nào? Employee chỉ xem profile mình? | Chủ dự án / Business lead | **Confirmed** | Admin truy cập dữ liệu quản trị toàn công ty. Manager chỉ truy cập nhân viên và yêu cầu thuộc phạm vi phụ trách. Employee chỉ truy cập dữ liệu cá nhân. Backend phải thực thi kiểm tra này. | Khách hàng (pasted content 2026-12-06) | RD: authorization rules, BD: permission model |
| QA-D01-17 | REQ-D01-05 | Logout: client-side clear token, hay server-side blacklist/revocation? Nếu server-side: store revoked token đến khi hết hạn? | Chủ dự án / Security lead | **Confirmed** | Frontend gọi Logout API để ghi audit log, sau đó xóa JWT và chuyển về Login. JWT đã cấp vẫn có thể sử dụng đến khi hết hạn nếu tài khoản còn hợp lệ. Không sử dụng token blacklist. | Khách hàng (pasted content 2026-12-06) | RD: logout flow, BD: token store |
| QA-D01-18 | REQ-D01-01 | Forgot/Reset password: có trong phạm vi D01 phase 1 không? Nếu có: flow như nào (email link, token expiry, rate limit)? | Chủ dự án / Business lead | **Confirmed** | Out of Scope. Chưa triển khai trong bản demo. | Khách hàng (pasted content 2026-12-06) | RD: scope boundary |
| QA-D01-19 | REQ-D01-01 | Account registration: self-service hay admin tạo? Email verification required? Approval workflow? | Chủ dự án / Business lead | **Confirmed** | Không hỗ trợ self-registration, email verification hoặc registration approval. D01 chỉ sử dụng tài khoản được provision thông qua seeding. Chức năng Admin tạo tài khoản sẽ xem xét ở D02 hoặc phase mở rộng. | Khách hàng (pasted content 2026-12-06) | RD: scope boundary |
| QA-D01-20 | REQ-D01-01 | MFA/2FA: phase 1 hay phase sau? Nếu phase 1: TOTP, SMS, email OTP? Backup codes? | Chủ dựãn / Security lead | **Confirmed** | Out of Scope. Chưa triển khai MFA/2FA trong bản demo. | Khách hàng (pasted content 2026-12-06) | RD: scope boundary |

Answered chỉ ghi nhận có câu trả lời; Confirmed cần bằng chứng xác nhận thực tế. Không dùng câu trả lời chưa xác nhận làm business rule.

## Quyết định và tác động

| Q&A ID | Requirement / RD / BD / DD cần cập nhật | Quyết định / tác động | CR nếu đổi baseline |
| --- | --- | --- | --- |
| QA-D01-01 | REQ-D01-01, RD, BD, DD | BCrypt cost=12; cập nhật NFR-D01-01, BD security config, DD Flyway | N/A |
| QA-D01-02 | REQ-D01-01, REQ-D01-06, RD, BD, DD | HS256, 30min access token, no refresh token, env var signing key; cập nhật NFR-D01-02 | N/A |
| QA-D01-03 | REQ-D01-03, RD, BD | 5 attempts / 15min window, 15min lockout per email; cập nhật NFR-D01-03 | N/A |
| QA-D01-04 | REQ-D01-01..08, BD, DD | HTTPS production only, Bearer header, CORS configured, CSP; cập nhật NFR-D01-04 | N/A |
| QA-D01-05 | REQ-D01-01, REQ-D01-05, RD, BD | Audit: login success/failed, logout, 30d retention, app log, no secrets; cập nhật NFR-D01-05 | N/A |
| QA-D01-06 | REQ-D01-04, REQ-D01-05, RD, BD, DD | Client-side logout, token_version for disable account, no blacklist; cập nhật NFR-D01-06 | N/A |
| QA-D01-07 | REQ-D01-01, RD, DD | Min 12 chars, max 72 bytes, no complexity/expiry/history; cập nhật NFR-D01-07 | N/A |
| QA-D01-08 | REQ-D01-02, REQ-D01-04, RD, BD, DD | Permission matrix defined (see 1.2); Admin/Manager/Employee scoped | N/A |
| QA-D01-09 | REQ-D01-02, REQ-D01-04, RD, BD | Single role per account (ADMIN/MANAGER/EMPLOYEE); no combine | N/A |
| QA-D01-10 | REQ-D01-06, RD, BD, DD | /api/me returns accountId, email, role, status, employeeId (nullable) | N/A |
| QA-D01-11 | REQ-D01-07, BD, DD | Account schema: id, email, password_hash, role, status(ACTIVE/INACTIVE), timestamps, failed_login_count, failed_login_window_start, locked_until, token_version; email unique CI | N/A |
| QA-D01-12 | REQ-D01-07, BD, DD, D02 | 1-1 optional; D02.employees.account_id FK UNIQUE nullable; no auto-create | N/A |
| QA-D01-13 | REQ-D01-07, BD, DD, D03 | No direct Account↔Department; D03.departments.manager_employee_id FK to D02 | N/A |
| QA-D01-14 | REQ-D01-08, BD, DD | 3 demo accounts via separate seed script, passwords from env vars, local/test only | N/A |
| QA-D01-15 | REQ-D01-03, RD, BD | Public: POST /api/auth/login, GET /api/health; rest authenticated + authorized | N/A |
| QA-D01-16 | REQ-D01-04, RD, BD, DD | Data scope: Admin=all, Manager=managed, Employee=self; backend enforcement | N/A |
| QA-D01-17 | REQ-D01-05, RD, BD, DD | Logout API for audit log + client token clear; no blacklist; token valid until expiry | N/A |
| QA-D01-18 | REQ-D01-01, RD | Out of scope for demo | N/A |
| QA-D01-19 | REQ-D01-01, RD | Out of scope for demo; admin create account deferred to D02/phase 2 | N/A |
| QA-D01-20 | REQ-D01-01, RD | Out of scope for demo | N/A |

Các câu hỏi đã giải quyết, câu hỏi mở, phần phải dừng; link review/approval Q&A trước RD.

## Review và Human Approval record

| AI Review / target version | Human decision | Approver | Thời điểm + múi giờ | Evidence / phạm vi |
| --- | --- | --- | --- | --- |
| RR-D01-AUTH-001 / v0.2 | **Approve** | Project Owner (minhquyen3031994) | 2026-12-06 Asia/Tokyo | Full QA-D01-AUTH v0.2 — all 20 Q&A, decisions, impact analysis |

Chỉ ghi Approve / Request changes / Reject khi có quyết định thực tế đúng phiên bản. Template hoặc AI Review PASS không phê duyệt tài liệu sinh ra.