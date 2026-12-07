# Requirements Definition — D01 Authentication & Authorization

| Metadata | Value |
| --- | --- |
| Document ID | RD-D01-AUTH |
| Version | 0.1 |
| Status | **Approved** |
| Related Documents | REQ-D01-AUTH (docs/requirements/d01-auth-requirement.md v0.2 **Approved**), QA-D01-AUTH (docs/qa/d01-auth-qa.md v0.2 **Approved**), PERM-D01-AUTH (docs/design/permission-matrix-d01.md v0.1), ai/context/project-overview.md, ai/context/business-context.md, ai/context/security-rules.md, ai/rules/sdlc-rules.md, ai/quality-gates.md |
| Domain / Scope | D01 — Authentication & Authorization |
| Owner / Updated | AI Assistant / 2026-12-06 Asia/Tokyo |
| Human Approval | Project Owner (minhquyen3031994) / 2026-12-06 Asia/Tokyo |

> TEMPLATE v1 — Pending Human Approval. Sao chép sang vị trí artifact thích hợp, thay metadata/placeholder; không ghi đè template. ID là placeholder, không áp chuẩn ID toàn dự án. N/A cần lý do; thiếu thông tin ghi Pending/Q&A. Không dữ liệu thật hoặc secret.
Áp dụng Quality Gates, SDLC Rules và traceability matrix.

## Phạm vi và coverage

| RD ID | Requirement ID / Q&A xác nhận | Nội dung | Xác nhận |
| --- | --- | --- | --- |
| RD-D01-01 | REQ-D01-01, REQ-D01-09, QA-D01-01 | Đăng nhập email/mật khẩu, BCrypt cost=12 | Confirmed |
| RD-D01-02 | REQ-D01-02, REQ-D01-17, QA-D01-09 | 3 Role: ADMIN, MANAGER, EMPLOYEE; single role per account | Confirmed |
| RD-D01-03 | REQ-D01-03, REQ-D01-11, QA-D01-03 | Brute-force: 5 attempts/15min → 15min lockout per email | Confirmed |
| RD-D01-04 | REQ-D01-04, REQ-D01-16, REQ-D01-24, QA-D01-08, QA-D01-16 | Permission matrix & data scope (Admin=all, Manager=managed, Employee=self) | Confirmed |
| RD-D01-05 | REQ-D01-05, REQ-D01-14, QA-D01-17 | Đăng xuất: POST /api/auth/logout, audit log + client clear token | Confirmed |
| RD-D01-06 | REQ-D01-06, REQ-D01-10, REQ-D01-18, QA-D01-02, QA-D01-10 | JWT HS256, 30min TTL, no refresh, /api/me response | Confirmed |
| RD-D01-07 | REQ-D01-07, REQ-D01-19, REQ-D01-20, REQ-D01-21, QA-D01-11, QA-D01-12, QA-D01-13 | Account schema, cross-domain FK (D02, D03) | Confirmed |
| RD-D01-08 | REQ-D01-08, REQ-D01-22, QA-D01-14 | 3 Demo accounts via seed script, env vars, local/test only | Confirmed |
| RD-D01-09 | REQ-D01-12, REQ-D01-23, QA-D01-04, QA-D01-15 | Endpoint classification: public POST /api/auth/login, GET /api/health; rest authenticated+authorized | Confirmed |
| RD-D01-10 | REQ-D01-13, REQ-D01-14, QA-D01-05, QA-D01-06 | Audit log (login success/failed, logout, 30d), token_version invalidation on disable | Confirmed |
| RD-D01-11 | REQ-D01-15, QA-D01-07 | Password policy: min 12 chars, max 72 bytes, no complexity/expiry/history | Confirmed |
| RD-D01-12 | REQ-D01-25, REQ-D01-26, REQ-D01-27, QA-D01-18, QA-D01-19, QA-D01-20 | Out of Scope: forgot password, registration, MFA/2FA | Confirmed |

---

## Use case

### UC-D01-01: Đăng nhập (Login)

| Thuộc tính | Nội dung |
| --- | --- |
| Use Case / RD ID | UC-D01-01 / RD-D01-01, RD-D01-03, RD-D01-06 |
| Actor / trigger | Nhân viên (Employee/Manager/Admin) — gửi POST /api/auth/login với email + password |
| Tiền điều kiện | 1. Account tồn tại trong DB với status = ACTIVE<br>2. Email chưa bị khóa (locked_until < now)<br>3. failed_login_count < 5 trong window 15 phút |
| Hậu điều kiện | 1. Trả về JWT access token (HS256, 30 phút)<br>2. Cập nhật last_login_at = now<br>3. Reset failed_login_count = 0, failed_login_window_start = null<br>4. Ghi audit log: LOGIN_SUCCESS |
| Luồng chính | 1. Client gửi POST /api/auth/login {email, password}<br>2. Server validate input (email format, password length ≥12, ≤72 bytes)<br>3. Tìm account theo email (case-insensitive)<br>4. Kiểm tra status = ACTIVE<br>5. Kiểm tra locked_until < now (nếu có)<br>6. Verify BCrypt(password, password_hash) với cost=12<br>7. Nếu verify thành công: tạo JWT (sub=accountId, role, token_version, exp=now+30min), ký HS256 với key ≥256-bit từ env<br>8. Trả về {access_token, token_type: "Bearer", expires_in: 1800}<br>9. Cập nhật last_login_at, reset failed_login_count<br>10. Ghi audit log LOGIN_SUCCESS |
| Thay thế / ngoại lệ | **A1**: Email không tồn tại → 401 Unauthorized, ghi audit LOGIN_FAILED (account_id=null), tăng failed_login_count<br>**A2**: Status ≠ ACTIVE → 403 Forbidden, ghi audit LOGIN_FAILED<br>**A3**: Account bị khóa (locked_until ≥ now) → 423 Locked, ghi audit LOGIN_FAILED<br>**A4**: Sai mật khẩu → 401 Unauthorized, tăng failed_login_count, cập nhật failed_login_window_start nếu null, nếu count ≥ 5 → set locked_until = now + 15min, ghi audit LOGIN_FAILED<br>**A5**: Password length < 12 hoặc > 72 bytes → 400 Bad Request<br>**A6**: Input validation fail (email format) → 400 Bad Request |
| Business Rule ID / nguồn | BR-D01-01 (BCrypt cost=12), BR-D01-02 (5 attempts/15min lockout), BR-D01-03 (JWT HS256 30min), BR-D01-04 (single role per account), BR-D01-05 (email unique CI), BR-D01-06 (password min 12, max 72 bytes) — REQ-D01-09,11,10,17,19,15 / QA-D01-01,03,02,09,11,07 |
| Dữ liệu / quyền / phạm vi tài nguyên | Input: email (unique CI), password (≥12 chars, ≤72 bytes)<br>Output: JWT (sub=accountId, role, token_version, exp)<br>Quyền: Anonymous (public endpoint POST /api/auth/login)<br>Account fields: id, email, password_hash, role, status, token_version, failed_login_count, failed_login_window_start, locked_until, last_login_at |

---

### UC-D01-02: Lấy thông tin người dùng hiện tại (Get Current User)

| Thuộc tính | Nội dung |
| --- | --- |
| Use Case / RD ID | UC-D01-02 / RD-D01-06 |
| Actor / trigger | Người dùng đã xác thực — gửi GET /api/me với Authorization: Bearer <token> |
| Tiền điều kiện | 1. JWT hợp lệ (chữ ký HS256 đúng, chưa hết hạn exp)<br>2. Account tương ứng tồn tại và status = ACTIVE<br>3. token_version trong JWT khớp với DB |
| Hậu điều kiện | 1. Trả về 200 OK với account info<br>2. Không ghi audit log (read-only) |
| Luồng chính | 1. Client gửi GET /api/me, header Authorization: Bearer <token><br>2. Server verify JWT signature (HS256, key từ env)<br>3. Kiểm tra exp < now<br>4. Extract accountId từ sub claim<br>5. Query account từ DB<br>6. Kiểm tra status = ACTIVE<br>7. Kiểm tra token_version khớp DB<br>8. Trả về {accountId, email, role, status, employeeId (nullable)} |
| Thay thế / ngoại lệ | **A1**: Token thiếu/invalid signature → 401 Unauthorized<br>**A2**: Token hết hạn (exp < now) → 401 Unauthorized<br>**A3**: Account không tồn tại hoặc status ≠ ACTIVE → 401 Unauthorized<br>**A4**: token_version mismatch (account disabled/rotated) → 401 Unauthorized |
| Business Rule ID / nguồn | BR-D01-03 (JWT HS256 30min), BR-D01-07 (token_version validation), BR-D01-08 (/api/me response shape) — REQ-D01-10,14,18 / QA-D01-02,06,10 |
| Dữ liệu / quyền / phạm vi tài nguyên | Input: JWT Bearer token<br>Output: accountId, email, role, status, employeeId (nullable)<br>Quyền: Authenticated (any role)<br>Data scope: Chỉ account của chính user |

---

### UC-D01-03: Đăng xuất (Logout)

| Thuộc tính | Nội dung |
| --- | --- |
| Use Case / RD ID | UC-D01-03 / RD-D01-05 |
| Actor / trigger | Người dùng đã xác thực — gửi POST /api/auth/logout với Authorization: Bearer <token> |
| Tiền điều kiện | 1. JWT hợp lệ (chữ ký, exp, token_version)<br>2. Account status = ACTIVE |
| Hậu điều kiện | 1. Trả về 200 OK (hoặc 204 No Content)<br>2. Ghi audit log: LOGOUT (accountId, timestamp)<br>3. Client xóa token local |
| Luồng chính | 1. Client gửi POST /api/auth/logout, header Authorization: Bearer <token><br>2. Server verify JWT (signature, exp, token_version)<br>3. Ghi audit log LOGOUT<br>4. Trả về 200 OK {message: "Logged out"}<br>5. Client xóa token khỏi memory/storage |
| Thay thế / ngoại lệ | **A1**: Token invalid/expired/mismatch → 401 Unauthorized (vẫn ghi audit LOGIN_FAILED nếu token invalid? No, chỉ ghi khi login)<br>**A2**: Client không gửi token → 401 Unauthorized |
| Business Rule ID / nguồn | BR-D01-09 (logout = client clear + audit log), BR-D01-10 (no server-side blacklist) — REQ-D01-05,14 / QA-D01-05,17 |
| Dữ liệu / quyền / phạm vi tài nguyên | Input: JWT Bearer token<br>Output: 200 OK + audit log entry<br>Quyền: Authenticated (any role) |

---

### UC-D01-04: Kiểm soát truy cập endpoint nghiệp vụ (Authorization Enforcement)

| Thuộc tính | Nội dung |
| --- | --- |
| Use Case / RD ID | UC-D01-04 / RD-D01-04, RD-D01-09 |
| Actor / trigger | Hệ thống — intercept mọi request đến API nghiệp vụ |
| Tiền điều kiện | 1. Request đến endpoint không phải public (POST /api/auth/login, GET /api/health) |
| Hậu điều kiện | 1. Cho phép tiếp tục nếu JWT hợp lệ + quyền phù hợp<br>2. Chặn 401/403 nếu không hợp lệ/không đủ quyền |
| Luồng chính | 1. Security filter intercept request<br>2. Nếu endpoint ∈ public list (POST /api/auth/login, GET /api/health) → pass through<br>3. Extract JWT từ Authorization: Bearer header<br>4. Verify JWT (signature HS256, exp, token_version khớp DB)<br>5. Extract role, accountId từ claims<br>6. Kiểm tra account status = ACTIVE<br>7. Áp dụng Permission Matrix (PERM-D01-AUTH): so sánh role + resource/action với quy tắc<br>8. Áp dụng Data Scope: Admin=all, Manager=managed employees/requests, Employee=self<br>9. Nếu pass → tiếp tục controller<br>10. Nếu fail → 403 Forbidden |
| Thay thế / ngoại lệ | **A1**: Không có Authorization header → 401 Unauthorized<br>**A2**: JWT invalid/expired → 401 Unauthorized<br>**A3**: token_version mismatch → 401 Unauthorized<br>**A4**: Role không có permission cho resource/action → 403 Forbidden<br>**A5**: Data scope violation (Manager truy cập employee không quản lý, Employee truy cập data người khác) → 403 Forbidden |
| Business Rule ID / nguồn | BR-D01-11 (public endpoints), BR-D01-12 (permission matrix), BR-D01-13 (data scope enforcement), BR-D01-14 (RBAC + data scope) — REQ-D01-03,04,16,23,24 / QA-D01-08,15,16 |
| Dữ liệu / quyền / phạm vi tài nguyên | Quyền: Authenticated + Role-based + Data-scope<br>Public endpoints: POST /api/auth/login, GET /api/health<br>Protected: Tất cả /api/** khác<br>Permission Matrix: PERM-D01-AUTH v0.1 |

---

### UC-D01-05: Quản lý trạng thái tài khoản (Account Status & Token Version) — Internal/Backend

| Thuộc tính | Nội dung |
| --- | --- |
| Use Case / RD ID | UC-D01-05 / RD-D01-07, RD-D01-10 |
| Actor / trigger | Hệ thống / Admin action (disable account) |
| Tiền điều kiện | 1. Account tồn tại |
| Hậu điều kiện | 1. Status cập nhật (ACTIVE ↔ INACTIVE)<br>2. Nếu disable (ACTIVE → INACTIVE): token_version++<br>3. Tất cả JWT cũ trở nên invalid (token_version mismatch) |
| Luồng chính | 1. Admin action (hoặc hệ thống) cập nhật account status<br>2. Nếu status = INACTIVE: token_version = token_version + 1<br>3. Lưu DB<br>4. Các request sau với JWT cũ sẽ bị 401 do token_version mismatch |
| Thay thế / ngoại lệ | **A1**: Enable account (INACTIVE → ACTIVE): không đổi token_version (tùy policy, hiện tại không đổi) |
| Business Rule ID / nguồn | BR-D01-15 (token_version invalidation on disable), BR-D01-16 (status enum ACTIVE/INACTIVE) — REQ-D01-07,14,19 / QA-D01-06,11 |
| Dữ liệu / quyền / phạm vi tài nguyên | Dữ liệu: account.status, account.token_version<br>Quyền: Admin (via future D02 admin function) hoặc hệ thống |

---

## Acceptance criteria và NFR

| AC / NFR ID | RD ID | Given / When / Then hoặc tiêu chí đo | Nguồn xác nhận |
| --- | --- | --- | --- |
| AC-D01-01 | RD-D01-01 | Given valid email/password, When POST /api/auth/login, Then 200 + JWT (HS256, exp=30min) | REQ-D01-01,09,10 / QA-D01-01,02 |
| AC-D01-02 | RD-D01-01 | Given wrong password, When POST /api/auth/login, Then 401, failed_login_count++, audit LOGIN_FAILED | REQ-D01-01,11 / QA-D01-03 |
| AC-D01-03 | RD-D01-03 | Given 5 failed attempts in 15min, When 6th attempt, Then 423 Locked, locked_until = now+15min | REQ-D01-11 / QA-D01-03 |
| AC-D01-04 | RD-D01-03 | Given locked account, When POST /api/auth/login before lockout expiry, Then 423 Locked | REQ-D01-11 / QA-D01-03 |
| AC-D01-05 | RD-D01-03 | Given locked account, When POST /api/auth/login after lockout expiry, Then allow attempt (reset window) | REQ-D01-11 / QA-D01-03 |
| AC-D01-06 | RD-D01-06 | Given valid JWT, When GET /api/me, Then 200 + {accountId, email, role, status, employeeId?} | REQ-D01-10,18 / QA-D01-02,10 |
| AC-D01-07 | RD-D01-06 | Given expired JWT, When GET /api/me, Then 401 | REQ-D01-10 / QA-D01-02 |
| AC-D01-08 | RD-D01-06 | Given JWT with stale token_version, When GET /api/me, Then 401 | REQ-D01-14 / QA-D01-06 |
| AC-D01-09 | RD-D01-05 | Given valid JWT, When POST /api/auth/logout, Then 200 + audit LOGOUT | REQ-D01-05,14 / QA-D01-05,17 |
| AC-D01-10 | RD-D01-04 | Given Manager JWT, When GET /api/employees (managed), Then 200 | REQ-D01-16,24 / QA-D01-08,16 |
| AC-D01-11 | RD-D01-04 | Given Manager JWT, When GET /api/employees (not managed), Then 403 | REQ-D01-24 / QA-D01-16 |
| AC-D01-12 | RD-D01-04 | Given Employee JWT, When GET /api/employees (any), Then 403 | REQ-D01-24 / QA-D01-16 |
| AC-D01-13 | RD-D01-04 | Given Employee JWT, When GET /api/me, Then 200 (own data only) | REQ-D01-24 / QA-D01-16 |
| AC-D01-14 | RD-D01-09 | When GET /api/health (no auth), Then 200 + {status: "UP"} | REQ-D01-23 / QA-D01-15 |
| AC-D01-15 | RD-D01-09 | When POST /api/auth/login (no auth), Then 200/401 per credentials | REQ-D01-23 / QA-D01-15 |
| AC-D01-16 | RD-D01-09 | When GET /api/employees (no auth), Then 401 | REQ-D01-03,23 / QA-D01-15 |
| AC-D01-17 | RD-D01-07 | Account schema has all fields: id, email(CI unique), password_hash, role, status(ACTIVE/INACTIVE), timestamps, failed_login_count, failed_login_window_start, locked_until, token_version | REQ-D01-19 / QA-D01-11 |
| AC-D01-18 | RD-D01-07 | D02.employees.account_id FK UNIQUE nullable, no auto-create on employee insert | REQ-D01-20 / QA-D01-12 |
| AC-D01-19 | RD-D01-07 | D03.departments.manager_employee_id FK to D02.employees, no direct Account link | REQ-D01-21 / QA-D01-13 |
| AC-D01-20 | RD-D01-08 | 3 demo accounts seeded via script, passwords from env vars, local/test only | REQ-D01-22 / QA-D01-14 |
| AC-D01-21 | RD-D01-11 | Password < 12 chars → 400; > 72 bytes → 400; valid 12-72 → accept | REQ-D01-15 / QA-D01-07 |
| AC-D01-22 | RD-D01-10 | Audit log entries for LOGIN_SUCCESS, LOGIN_FAILED, LOGOUT with accountId, timestamp; retention 30d app log | REQ-D01-13 / QA-D01-05 |
| AC-D01-23 | RD-D01-10 | Disable account → token_version++ → old JWT returns 401 | REQ-D01-14 / QA-D01-06 |
| NFR-D01-01 | RD-D01-01 | BCrypt cost=12, no plaintext password storage | REQ-D01-09 / QA-D01-01 |
| NFR-D01-02 | RD-D01-06 | JWT HS256, 30min TTL, no refresh, signing key ≥256-bit env var, Secrets Manager AWS | REQ-D01-10 / QA-D01-02 |
| NFR-D01-03 | RD-D01-03 | 5 attempts / 15min window → 15min lockout per email, reset on success | REQ-D01-11 / QA-D01-03 |
| NFR-D01-04 | RD-D01-09 | HTTPS production only, Bearer header, CORS configured, CSP | REQ-D01-12 / QA-D01-04 |
| NFR-D01-05 | RD-D01-10 | Audit log: login success/failed, logout, 30d retention, app log, no secrets | REQ-D01-13 / QA-D01-05 |
| NFR-D01-06 | RD-D01-10 | Logout client-side + audit; disable → token_version++; no blacklist | REQ-D01-14 / QA-D01-06 |
| NFR-D01-07 | RD-D01-11 | Min 12 chars, max 72 bytes UTF-8, no complexity/expiry/history | REQ-D01-15 / QA-D01-07 |

---

## Traceability và điểm mở

```mermaid
flowchart LR
  REQ[REQ-D01-AUTH v0.2] <--> QA[QA-D01-AUTH v0.2]
  QA --> RD[RD-D01-AUTH v0.1]
  RD --> BD[BD-D01-AUTH Pending]
  BD --> DD[DD-D01-AUTH Pending]
  DD --> CODE[Code/Migration Pending]
  CODE --> TC[Test Case Pending]
  RD -. Expected result .-> TC
  TC --> RUN[Execution Result Pending]
```

| Requirement | Q&A | RD / AC | BD | DD / API | Code file/symbol / migration | Test Case | Execution result | Review / approval evidence | Coverage / gap |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| REQ-D01-01..08 | QA-D01-01..20 | RD-D01-01..12 / AC-D01-01..23, NFR-D01-01..07 | Pending | Pending | Pending | Pending | Pending | REQ **Approved** (Owner 2026-12-06), QA **Approved** (Owner 2026-12-06) | Covered: All 27 REQ mapped to 12 RD, 23 AC, 7 NFR |
| PERM-D01-AUTH | (from QA-D01-08,16) | RD-D01-04 (UC-D01-04) | Pending | Pending | Pending | Pending | Pending | Permission Matrix v0.1 referenced | Covered: Matrix defines permissions per role/resource |

**Coverage gaps**: None — all approved requirements and Q&A have corresponding RD entries. BD/DD/Code/Test are Pending (next phases).

---

## Review và Human Approval record

| AI Review / target version | Human decision | Approver | Thời điểm + múi giờ | Evidence / phạm vi |
| --- | --- | --- | --- | --- |
| Pending (this draft v0.1) | **Approve** | Project Owner (minhquyen3031994) | 2026-12-06 Asia/Tokyo | Full RD-D01-AUTH v0.1 — 12 RD IDs, 5 Use Cases, 23 AC, 7 NFR, traceability to REQ/QA |

Chỉ ghi Approve / Request changes / Reject khi có quyết định thực tế đúng phiên bản. Template hoặc AI Review PASS không phê duyệt tài liệu sinh ra.