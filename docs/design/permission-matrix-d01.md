# Permission Matrix — D01 Authentication & Authorization

| Metadata | Value |
| --- | --- |
| Document ID | PERM-D01-AUTH |
| Version | 0.1 |
| Status | **Approved** |
| Related Documents | QA-D01-AUTH (docs/qa/d01-auth-qa.md v0.2), REQ-D01-AUTH (docs/requirements/d01-auth-requirement.md v0.2) |
| Domain / Scope | D01 — Authentication & Authorization |
| Owner / Updated | AI Assistant / 2026-12-06 Asia/Tokyo |
| Human Approval | Project Owner (minhquyen3031994) / 2026-12-06 Asia/Tokyo |

> TEMPLATE v1 — Pending Human Approval. Sao chép sang vị trí artifact thích hợp, thay metadata/placeholder; không ghi đè template. ID là placeholder, không áp chuẩn ID toàn dự án. N/A cần lý do; thiếu thông tin ghi Pending/Q&A. Không dữ liệu thật hoặc secret.
> Áp dụng Quality Gates, SDLC Rules và traceability matrix.

## 1. Tổng quan

Ma trận phân quyền định nghĩa **Resource × Action × Role** cho bản Demo/MVP D01. Dựa trên:
- QA-D01-08: "Admin quản lý nhân viên, phòng ban, chức vụ. Manager xem nhân viên thuộc phạm vi quản lý và duyệt yêu cầu được giao. Employee xem hồ sơ cá nhân và gửi yêu cầu."
- QA-D01-16: "Admin truy cập dữ liệu quản trị toàn công ty. Manager chỉ truy cập nhân viên và yêu cầu thuộc phạm vi phụ trách. Employee chỉ truy cập dữ liệu cá nhân."
- REQ-D01-16, REQ-D01-24: Permission matrix & data scope rules.

**Nguyên tắc cốt lõi:**
- **RBAC** (Role-Based Access Control) — 3 role: ADMIN, MANAGER, EMPLOYEE
- **Single role per account** (QA-D01-09 / REQ-D01-17)
- **Data scope enforcement ở backend** — không chỉ UI hiding
- **Default deny** — quyền không liệt kê = DENY

---

## 2. Ký hiệu

| Ký hiệu | Ý nghĩa |
| --- | --- |
| ✅ ALLOW | Cho phép — backend phải kiểm tra và cho phép |
| ❌ DENY | Từ chối — backend phải chặn (403 Forbidden) |
| 🔒 SCOPED | Cho phép nhưng **chỉ trong phạm vi dữ liệu** (data scope) |
| — | Không áp dụng / N/A |

**Data Scope Rules (REQ-D01-24):**
- **ADMIN**: Toàn bộ dữ liệu công ty (all company)
- **MANAGER**: Chỉ nhân viên & yêu cầu **thuộc phạm vi phụ trách** (managed employees/requests)
- **EMPLOYEE**: Chỉ dữ liệu **cá nhân** (self only)

---

## 3. Resource: Employee (Nhân viên)

| Action | Endpoint (dự kiến) | ADMIN | MANAGER | EMPLOYEE | Ghi chú |
| --- | --- | --- | --- | --- | --- |
| **Create** | POST /api/employees | ✅ | ❌ | ❌ | Chỉ Admin tạo employee mới |
| **Read All** | GET /api/employees | ✅ | 🔒 (managed only) | ❌ | Manager chỉ thấy nhân viên trong scope |
| **Read One** | GET /api/employees/{id} | ✅ | 🔒 (managed only) | 🔒 (self only) | Employee chỉ xem bản ghi mình |
| **Update** | PUT/PATCH /api/employees/{id} | ✅ | 🔒 (managed only) | 🔒 (self: partial*) | *Employee chỉ cập nhật field cho phép (profile cá nhân) |
| **Delete** | DELETE /api/employees/{id} | ✅ | ❌ | ❌ | Chỉ Admin xóa nhân viên |
| **List Managed** | GET /api/employees?managed=true | ❌ | ✅ | ❌ | Endpoint tiện ích cho Manager |

---

## 4. Resource: Department (Phòng ban)

| Action | Endpoint (dự kiến) | ADMIN | MANAGER | EMPLOYEE | Ghi chú |
| --- | --- | --- | --- | --- | --- |
| **Create** | POST /api/departments | ✅ | ❌ | ❌ | Chỉ Admin tạo phòng ban |
| **Read All** | GET /api/departments | ✅ | ✅ (read-only) | ✅ (read-only) | Tất cả role xem được danh sách phòng ban |
| **Read One** | GET /api/departments/{id} | ✅ | ✅ | ✅ | Xem chi tiết phòng ban |
| **Update** | PUT/PATCH /api/departments/{id} | ✅ | ❌ | ❌ | Chỉ Admin sửa phòng ban |
| **Delete** | DELETE /api/departments/{id} | ✅ | ❌ | ❌ | Chỉ Admin xóa phòng ban |
| **Assign Manager** | PATCH /api/departments/{id}/manager | ✅ | ❌ | ❌ | Gán manager_employee_id (D03 integration) |

---

## 5. Resource: Position (Chức vụ)

| Action | Endpoint (dự kiến) | ADMIN | MANAGER | EMPLOYEE | Ghi chú |
| --- | --- | --- | --- | --- | --- |
| **Create** | POST /api/positions | ✅ | ❌ | ❌ | Chỉ Admin tạo chức vụ |
| **Read All** | GET /api/positions | ✅ | ✅ (read-only) | ✅ (read-only) | Danh sách chức vụ công khai |
| **Read One** | GET /api/positions/{id} | ✅ | ✅ | ✅ | Xem chi tiết chức vụ |
| **Update** | PUT/PATCH /api/positions/{id} | ✅ | ❌ | ❌ | Chỉ Admin sửa chức vụ |
| **Delete** | DELETE /api/positions/{id} | ✅ | ❌ | ❌ | Chỉ Admin xóa chức vụ |

---

## 6. Resource: Request (Yêu cầu Nghiệp vụ)

*Ví dụ: xin nghỉ phép, xin OT, đề xuất thay đổi thông tin, ...*

| Action | Endpoint (dự kiến) | ADMIN | MANAGER | EMPLOYEE | Ghi chú |
| --- | --- | --- | --- | --- | --- |
| **Create** | POST /api/requests | ✅ | ✅ | ✅ | Tất cả role tạo yêu cầu |
| **Read All** | GET /api/requests | ✅ | 🔒 (managed only) | 🔒 (self only) | Manager xem yêu cầu của nhân viên phụ trách |
| **Read One** | GET /api/requests/{id} | ✅ | 🔒 (managed only) | 🔒 (self only) | Xem chi tiết yêu cầu |
| **Update (Owner)** | PUT/PATCH /api/requests/{id} | ✅ | ✅ (own) | ✅ (own) | Người tạo sửa yêu cầu của mình (trước khi duyệt) |
| **Approve/Reject** | POST /api/requests/{id}/approve | ✅ | 🔒 (managed only) | ❌ | Manager duyệt yêu cầu nhân viên phụ trách |
| **Cancel** | POST /api/requests/{id}/cancel | ✅ | ✅ (own) | ✅ (own) | Người tạo hủy yêu cầu của mình |
| **Delete** | DELETE /api/requests/{id} | ✅ | ❌ | ❌ | Chỉ Admin xóa vĩnh viễn |

---

## 7. Resource: Profile / Account (Hồ sơ cá nhân & Tài khoản)

| Action | Endpoint | ADMIN | MANAGER | EMPLOYEE | Ghi chú |
| --- | --- | --- | --- | --- | --- |
| **Read Own** | GET /api/me | ✅ | ✅ | ✅ | Trả về accountId, email, role, status, employeeId (REQ-D01-18) |
| **Update Own Profile** | PUT/PATCH /api/me/profile | ✅ | ✅ | ✅ | Cập nhật thông tin cá nhân (tên, avatar, etc.) |
| **Change Password** | POST /api/me/password | ✅ | ✅ | ✅ | Đổi mật khẩu (Out of Scope D01 — REQ-D01-25) |
| **Read Any Account** | GET /api/accounts/{id} | ✅ | ❌ | ❌ | Admin xem tài khoản bất kỳ |
| **Disable Account** | PATCH /api/accounts/{id}/disable | ✅ | ❌ | ❌ | Tăng token_version (REQ-D01-14) |
| **List All Accounts** | GET /api/accounts | ✅ | ❌ | ❌ | Admin quản trị tài khoản |

---

## 8. Resource: Authentication & Session

| Action | Endpoint | ADMIN | MANAGER | EMPLOYEE | Ghi chú |
| --- | --- | --- | --- | --- | --- |
| **Login** | POST /api/auth/login | ✅ | ✅ | ✅ | Public endpoint (REQ-D01-23) |
| **Logout** | POST /api/auth/logout | ✅ | ✅ | ✅ | Ghi audit log + client clear token |
| **Health Check** | GET /api/health | ✅ | ✅ | ✅ | Public endpoint (REQ-D01-23) |
| **Refresh Token** | POST /api/auth/refresh | ❌ | ❌ | ❌ | Out of Scope (no refresh token) |

---

## 9. Resource: Audit Log (Chỉ đọc — Admin)

| Action | Endpoint | ADMIN | MANAGER | EMPLOYEE | Ghi chú |
| --- | --- | --- | --- | --- | --- |
| **Read Audit Logs** | GET /api/audit-logs | ✅ | ❌ | ❌ | Login success/failed, logout, 30d retention (REQ-D01-13) |
| **Export Audit Logs** | GET /api/audit-logs/export | ✅ | ❌ | ❌ | Compliance/export |

---

## 10. Tóm tắt nhanh (Quick Reference)

| Resource \ Role | ADMIN | MANAGER | EMPLOYEE |
| --- | --- | --- | --- |
| **Employee** | CRUD + List All | R(managed) U(managed) | R(self) U(self:partial) |
| **Department** | CRUD | R | R |
| **Position** | CRUD | R | R |
| **Request** | CRUD + Approve All | R(managed) U(own) Approve(managed) | R(self) U(own) Create |
| **Profile/Account (Own)** | R U | R U | R U |
| **Account (Any)** | CRUD | — | — |
| **Auth** | Login/Logout | Login/Logout | Login/Logout |
| **Audit Log** | R | — | — |

**Chú thích:** C=Create, R=Read, U=Update, D=Delete. (managed) = chỉ trong data scope, (self) = chỉ bản ghi mình, (own) = bản ghi mình tạo.

---

## 11. Mapping sang Backend Enforcement

| Layer | Trách nhiệm |
| --- | --- |
| **Controller/Handler** | Kiểm tra role từ JWT claims → route đến service |
| **Service** | Thực thi **data scope filter** trước khi query DB (WHERE clause: manager_id = current_user.employeeId, hoặc employee_id = current_user.employeeId) |
| **Repository/DAO** | Không tự enforce scope — nhận filter từ service |
| **Integration Test** | Phải có test case: Manager không đọc được employee ngoài scope, Employee không đọc được employee khác |

---

## 12. Phụ thuộc Cross-Domain

| Dependency | Resource | Note |
| --- | --- | --- |
| **D02 (Employee)** | Employee, Request (requester/approver) | D02.employees.account_id FK → accounts.id. Manager scope dựa trên D02 organizational hierarchy. |
| **D03 (Organization)** | Department.manager_employee_id | D03.departments.manager_employee_id FK → D02.employees.id. Xác định "managed employees" cho Manager. |

---

## 13. Out of Scope (D01 Demo/MVP)

| Feature | Reason |
| --- | --- |
| ABAC / Attribute-based permissions | Chỉ RBAC + data scope (REQ-D01-45) |
| Resource-level custom permissions per user | Không hỗ trợ |
| Delegation / Proxy approval | Phase sau |
| Concurrent session limits | Phase sau (REQ-D01-42) |
| Password rotation / complexity enforcement | Out of Scope (REQ-D01-43) |

---

## 14. Review và Human Approval record

| AI Review / target version | Human decision | Approver | Thời điểm + múi giờ | Evidence / phạm vi |
| --- | --- | --- | --- | --- |
| RR-D01-AUTH-001 / v0.1 | **Approve** | Project Owner (minhquyen3031994) | 2026-12-06 Asia/Tokyo | Full PERM-D01-AUTH v0.1 — Resource × Action × Role matrix for Employee, Department, Position, Request, Profile/Account, Auth, Audit Log |

> Chỉ ghi Approve / Request changes / Reject khi có quyết định thực tế đúng phiên bản. Template hoặc AI Review PASS không phê duyệt tài liệu sinh ra.