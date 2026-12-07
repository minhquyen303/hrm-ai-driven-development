# Domain Context — D02 Employee Management

| Metadata | Giá trị |
|---|---|
| Document ID | CTX-D02-EMPLOYEE |
| Version | 1.0 |
| Status | **Approved** |
| Source | Human-approved project charter (task §3.2 D02); D01 approved cross-domain decisions (QA-D01-12, QA-D01-13, QA-D01-16, PERM-D01-AUTH §3,6,11); No D02-owned approved artifacts yet |
| Related Documents | project-overview.md, business-context.md, architecture.md, tech-stack.md, glossary.md, decision-log.md, domains/d01-auth-context.md, domains/d03-organization-context.md, domains/d04-leave-context.md |

---

## 1. Domain Overview

**D02 Employee Management** là domain quản lý profile nhân viên, vòng đời (hired/transfer/terminated), liên kết tổ chức, liên kết tài khoản. Hợp tác với D01 auth foundation, cung cấp dữ liệu nền tảng cho D03 Organization, D04 Leave, D05 Workflow.

---

## 2. Business Objective

| Objective ID | Description |
|---|---|
| BO-D02-01 | Quản lý tập trung thông tin cơ bản nhân viên (họ tên, liên lạc, ngày vào...) |
| BO-D02-02 | Quản lý employee code system & lifecycle status (active/on leave/terminated...) |
| BO-D02-03 | Biểu diễn phân cấp tổ chức qua department, position, reporting line |
| BO-D02-04 | Cung cấp liên kết 1:1 tùy chọn với D01 account (account_id FK) |
| BO-D02-05 | Cung cấp dữ liệu quan hệ tổ chức cần thiết để D01/D03/D05 xác định "managed employees" của Manager |

---

## 3. Actors

| Actor | Role in D02 | Expected Permissions (from PERM-D01-AUTH) |
|---|---|---|
| **Admin** | Toàn quyền employee master | Create/Read/Update/Delete/List All employees |
| **HR** | Vận hành nhân sự | Đăng ký/cập nhật/điều động/nghỉ việc nhân viên, tổ chức (Admin hoặc role riêng sau này) |
| **Manager** | Quản lý cấp dưới | Đọc/cập nhật nhân viên trong phạm vi quản lý, **định nghĩa đang QA-D01-21 Open** |
| **Employee** | Nhân viên | Xem profile mình, cập nhật hạn chế (họ tên, liên lạc... field cho phép) |

---

## 4. Business Scope

### 4.1 In Scope (MVP) — To Be Confirmed via Requirement Phase

| Feature Area | Expected Functions | Status |
|---|---|---|
| **Employee Profile** | Họ tên (kanji/kana/english), giới tính, DOB, liên lạc (email, phone), địa chỉ, emergency contact, hire date, employment type, status | **Pending** — Requirement phase not started |
| **Employee Code** | Auto-generate hoặc manual, unique, format rule | **Pending** |
| **Lifecycle** | Hired (register) → Transfer (dept/position change) → Leave/Return → Terminated (date, reason) | **Pending** |
| **Organization Link** | Department (single or multiple?), position, manager (direct) | **Pending** — QA-D01-21 related |
| **Account Link** | `employees.account_id` FK → `accounts.id` (UNIQUE, nullable), D01 chỉ read | **Approved** (QA-D01-12, DEC-118) |
| **Manager Scope Data** | Cung cấp interface "managed employee IDs" cho D01 AuthZ | **Pending** — QA-D01-21 Open |
| **Search / List** | Tìm kiếm (dept, position, status, name), paging, sort | **Pending** |
| **Import / Export** | CSV import/export (cho kỳ điều động) | **Pending** — Phase 2 candidate |

### 4.2 Out of Scope (MVP)

| Feature | Reason |
|---|---|
| Salary/bonus/allowance | Payroll domain (Out of Scope) |
| Attendance actuals/overtime | Attendance domain (Out of Scope) |
| Skills/qualifications/career history detail | Performance/Talent domain (Out of Scope) |
| Candidate management | Recruitment domain (Out of Scope) |
| Profile photo/file management | File storage integration (Phase 2 candidate) |

---

## 5. Main Responsibilities

| Responsibility | Description |
|---|---|
| **R-D02-01** | Employee profile CRUD (Admin/HR full, Manager managed scope, Employee self-limited) |
| **R-D02-02** | Employee code generation & uniqueness |
| **R-D02-03** | Lifecycle state transitions (hired → active → on_leave → returned → terminated) |
| **R-D02-04** | Organization membership mgmt (department, position, manager) |
| **R-D02-05** | D01 account link (account_id FK set/unset, uniqueness) |
| **R-D02-06** | Manager scope data provider (interface cho D01 AuthZ) |
| **R-D02-07** | Employee master reference API cho D03/D04/D05 |

---

## 6. Main Functions (Expected — To Be Defined in RD)

| Function ID | Name | Description | Status |
|---|---|---|---|
| FN-D02-01 | Employee Registration | Admin/HR tạo nhân viên mới (account_id optional, link later) | **Pending** |
| FN-D02-02 | Employee Info View | List/detail search. Permission scope applied. | **Pending** |
| FN-D02-03 | Employee Info Update | Profile, dept, position, manager, status update. History kept. | **Pending** |
| FN-D02-04 | Employee Termination | Termination date/reason, status change, account unlink decision. | **Pending** |
| FN-D02-05 | Account Linking | D01 account 1:1 link set/unset (account_id FK mgmt). | **Pending** |
| FN-D02-06 | Managed Employees Retrieval | D01 AuthZ gọi, trả về tập Employee ID do Manager quản lý. | **Pending** — QA-D01-21 dependent |

---

## 7. Main Business Entities

| Entity | Owner | Key Attributes (Expected) | Relationships |
|---|---|---|---|
| **Employee** | D02 | id, employee_code (unique), last_name, first_name, last_name_kana, first_name_kana, email, phone, address, emergency_contact, hire_date, employment_type, status (ACTIVE/ON_LEAVE/TERMINATED), termination_date, termination_reason, department_id (FK), position_id (FK), manager_employee_id (FK self, nullable), account_id (FK → D01.accounts, UNIQUE nullable), created_at, updated_at, version | department_id → D03.departments; position_id → D03.positions; manager_employee_id → Employee (self); account_id → D01.accounts |
| **EmployeeHistory** | D02 | id, employee_id, changed_field, old_value, new_value, changed_by, changed_at | Audit trail for profile/org changes |

> **Note**: Physical schema, column types, indexes, constraints confirmed in DD. Above is logical design level.

---

## 8. Related Domains

| Domain | Relationship | Integration Point |
|---|---|---|
| **D01 Auth** | D02 owns `employees.account_id` FK → D01 `accounts.id` | D01 `/api/me` resolves `employeeId`; D01 AuthZ queries D02 for Manager scope |
| **D03 Organization** | D02 `employees.department_id` → D03 `departments.id`; D03 `departments.manager_employee_id` → D02 `employees.id` | Employee dept/position; dept manager is D02 Employee |
| **D04 Leave** | D04 `leave_requests.employee_id` → D02 `employees.id` (requester); `leave_requests.approver_id` → D02 `employees.id` | Requester & approver employee info |
| **D05 Workflow** | D05 approval tasks reference Employee IDs for assignees | Task assignment & notification |

---

## 9. Related Documents

| Document | Status | Note |
|---|---|---|
| Project Charter (task §3.2) | **Approved** | D02 definition only |
| QA-D01-12,13,16 | **Approved** | Cross-domain decisions only |
| PERM-D01-AUTH §3,6,11 | **Approved** | Employee/Request permissions for Manager/Employee |
| D02 Requirement (REQ-D02-EMP) | **Not Created** | Next: analyze-requirement skill |
| D02 Q&A (QA-D02-EMP) | **Not Created** | After Requirement |
| D02 RD (RD-D02-EMP) | **Not Created** | After Q&A Approval |

---

## 10. Confirmed Decisions (from D01)

| Decision | Value | Source |
|---|---|---|
| Account ↔ Employee Link | Optional 1:1; D02 owns `account_id` FK (UNIQUE nullable); no auto-create on employee insert | QA-D01-12, DEC-118 |
| Department Manager | D03 `departments.manager_employee_id` FK → D02 `employees.id` | QA-D01-13, DEC-119 |
| Data Scope (Employee) | Admin=All, Manager=Managed (scope TBD), Employee=Self | QA-D01-16, PERM-D01-AUTH §3, DEC-115 |
| Permission: Employee Create | Admin only | PERM-D01-AUTH §3 |
| Permission: Employee Read All | Admin; Manager=Managed only; Employee=Deny | PERM-D01-AUTH §3 |
| Permission: Employee Read One | Admin; Manager=Managed only; Employee=Self only | PERM-D01-AUTH §3 |
| Permission: Employee Update | Admin; Manager=Managed only; Employee=Self (partial fields) | PERM-D01-AUTH §3 |
| Permission: Employee Delete | Admin only | PERM-D01-AUTH §3 |

---

## 11. Open Questions (To Be Resolved in D02 Requirement Phase)

| Question ID | Question | Impact |
|---|---|---|
| **D02-Q01** | Required profile fields? (min set: name, email, hire_date...) | FN-D02-01, FN-D02-02 |
| **D02-Q02** | Employee code generation rule (auto sequence/manual/format "EMP{00001}") | FN-D02-01 |
| **D02-Q03** | Lifecycle state definitions & transition rules (ACTIVE, ON_LEAVE, TERMINATED...) | FN-D02-03, FN-D02-04 |
| **D02-Q04** | Who registers/updates/terminates employees? (Admin/HR role split) | FN-D02-01, FN-D02-04 |
| **D02-Q05** | Department assignment: single or multiple? History mgmt how? | FN-D02-03, R-D02-04 |
| **D02-Q06** | Manager (manager_employee_id): direct only? Multiple managers (matrix)? | FN-D02-03, R-D02-06, QA-D01-21 |
| **D02-Q07** | Employee self-updatable fields scope (name, contact, address...) | PERM-D01-AUTH §3 "Employee: partial self-update" |
| **D02-Q08** | Employee search/list conditions, paging, sort spec | FN-D02-02 |
| **D02-Q09** | Transfer/history retention period & granularity | EmployeeHistory entity |
| **D02-Q10** | D01 AuthZ "managed employees retrieval" interface spec (sync query/async/cache) | FN-D02-06, QA-D01-21 |

---

## 12. Implementation Status

| Component | Status |
|---|---|
| Backend: Employee Entity/Repository | ❌ Not Created |
| Backend: Employee Service/Controller | ❌ Not Created |
| Backend: Account Link Management | ❌ Not Created |
| Backend: Manager Scope Provider Interface | ❌ Not Created (requires QA-D01-21) |
| Backend: Flyway Migrations (D02) | ❌ Not Created |
| Backend: OpenAPI Spec (D02) | ❌ Not Created |
| Frontend: Employee List/Detail/Form Pages | ❌ Not Created |
| Frontend: Employee Search/Filter | ❌ Not Created |
| Integration Tests | ❌ Not Created |

---

## 13. Key Constraints

| Constraint | Description |
|---|---|
| **D02 Owns Employee Data** | D01/D03/D04/D05 không write trực tiếp Employee table |
| **Account Link is Optional** | `account_id` nullable; employee tạo trước OK. D01 không giữ employee_id |
| **Manager Scope via D02/D03** | D01 AuthZ dùng interface D02/D03 để judge managed (impl detail DD/ADR) |
| **No Real Employee Data** | Toàn bộ synthetic data. Production migration separate plan. |
| **Soft Delete Preferred** | Termination = `status=TERMINATED` + `termination_date`. Không hard delete. |

---

## 14. Related Documents

- [Project Overview](../project-overview.md)
- [Business Context](../business-context.md)
- [Architecture](../architecture.md)
- [D01 Auth Context](d01-auth-context.md)
- [D03 Organization Context](d03-organization-context.md)
- [D04 Leave Context](d04-leave-context.md)
- [Glossary](../glossary.md)
- [Decision Log](../decision-log.md)
- [Project Status](../project-status.md)