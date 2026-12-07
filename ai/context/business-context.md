# Business Context — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | CTX-BUSINESS |
| Version | 1.0 |
| Status | **Approved — In AI Review** |
| Related Documents | `ai/context/requirement-context.md`, `ai/context/architecture.md`, `ai/rules/global/architecture-rules.md`, `ai/rules/global/security-rules.md`, `ai/rules/phases/requirement-rules.md`, `ai/rules/phases/rd-rules.md`, `ai/rules/phases/bd-rules.md` |

---

## 1. Tổng quan nghiệp vụ

**HRM (Human Resource Management)** — Hệ thống quản trị nhân sự cho tổ chức vừa và nhỏ (SMB). MVP tập trung 5 domain:

| Domain | Mã | Mô tả | Scope MVP |
|---|---|---|---|
| Auth & Authorization | D01 | Đăng nhập, JWT, RBAC, Data Scope, User management | ✅ Full |
| Employee Management | D02 | Hồ sơ nhân viên, thông tin cá nhân, hợp đồng, nhân sự | ✅ Core |
| Organization Management | D03 | Cấu trúc tổ chức, phòng ban, vị trí, cấp bậc, quản lý trực tuyến | ✅ Core |
| Leave Management | D04 | Đăng ký nghỉ phép, duyệt, quy hoạch, cân bằng | ✅ Core |
| Workflow Management | D05 | Quy trình phê duyệt, biểu mẫu, trạng thái, эскалация | ✅ Core |

**Out of Scope MVP** (DEC-014): Attendance, Payroll, Recruitment, Performance, AI Agent, Advanced Auth (MFA/SSO/OAuth2), Complex Workflow, Real Data.

---

## 2. Business Rules (BR) — Context Level

### BR-CTX-01: Organization Hierarchy
- Mỗi Employee thuộc về **một** Department.
- Department có thể có parent Department (cấu trúc cây).
- Manager quản lý Department → Data Scope "Managed" = tất cả Employee trong Department và sub-department.

### BR-CTX-02: Authorization Enforcement Point
- **Backend Service Layer** là enforcement point cho RBAC + Data Scope.
- Frontend chỉ ẩn/hiện UI — không phải security gate.
- Default Deny: Permission không khai báo = DENY.

### BR-CTX-03: Data Scope Rules
| Role | Scope | Mô tả |
|---|---|---|
| **Admin** | All | Truy cập toàn bộ dữ liệu tổ chức |
| **Manager** | Managed | Chỉ nhân viên trực tiếp/gián tiếp quản lý (theo org hierarchy) |
| **Employee** | Self | Chỉ dữ liệu của chính mình |

### BR-CTX-04: Leave Request Lifecycle
- Trạng thái: `DRAFT` → `SUBMITTED` → `APPROVED`/`REJECTED` → `CANCELLED`.
- Chỉ Owner hoặc Manager có thể cancel.
- Approval workflow: Employee submit → Manager approve/reject → HR confirm (optional).

### BR-CTX-05: Employee Status
- Trạng thái: `ACTIVE` → `ON_LEAVE` → `RESIGNED` → `TERMINATED`.
- Chỉ Admin/HR mới chuyển `RESIGNED`/`TERMINATED`.
- Soft delete: status `TERMINATED` + `deleted_at`.

### BR-CTX-06: Workflow Instance
- Mỗi workflow instance gắn với một business object (LeaveRequest, EmployeeChange, etc.).
- Trạng thái: `PENDING` → `IN_PROGRESS` → `APPROVED`/`REJECTED` → `COMPLETED`.
- Escalation: timeout → auto-escalate to next approver.

---

## 3. Permission Matrix — Context Level (PERM-D01-AUTH)

| Resource | Action | Admin | Manager | Employee |
|---|---|---|---|---|
| **User** | READ | ALLOW (All) | ALLOW (Managed) | ALLOW (Self) |
| | UPDATE | ALLOW (All) | ALLOW (Managed, limited fields) | ALLOW (Self, limited fields) |
| | DELETE | ALLOW (All) | DENY | DENY |
| **Employee** | READ | ALLOW (All) | ALLOW (Managed) | ALLOW (Self) |
| | CREATE | ALLOW | ALLOW (Managed) | DENY |
| | UPDATE | ALLOW | ALLOW (Managed) | ALLOW (Self, limited) |
| | DELETE | ALLOW | DENY | DENY |
| **Department** | READ | ALLOW | ALLOW | ALLOW (Own) |
| | CREATE | ALLOW | DENY | DENY |
| | UPDATE | ALLOW | DENY | DENY |
| | DELETE | ALLOW | DENY | DENY |
| **LeaveRequest** | READ | ALLOW (All) | ALLOW (Managed) | ALLOW (Self) |
| | CREATE | ALLOW | ALLOW (Managed) | ALLOW (Self) |
| | APPROVE | ALLOW | ALLOW (Managed) | DENY |
| | CANCEL | ALLOW | ALLOW (Managed) | ALLOW (Self, if DRAFT/SUBMITTED) |
| **Workflow** | READ | ALLOW | ALLOW (Related) | ALLOW (Self) |
| | CREATE | ALLOW | ALLOW (Managed) | DENY |
| | EXECUTE | ALLOW | ALLOW (Assigned) | ALLOW (Assigned) |

> **Note**: Matrix chi tiết per domain/function tại BD/DD. Context level này là baseline.

---

## 4. Entity Relationships — Logical Level

```mermaid
erDiagram
    USER ||--|| EMPLOYEE : "1:1"
    EMPLOYEE }|--|| DEPARTMENT : "belongs to"
    DEPARTMENT ||--o{ DEPARTMENT : "parent/child"
    EMPLOYEE }|--o{ LEAVE_REQUEST : "owner"
    EMPLOYEE }|--o{ LEAVE_REQUEST : "approver"
    LEAVE_REQUEST }|--|| WORKFLOW_INSTANCE : "triggers"
    WORKFLOW_INSTANCE ||--o{ WORKFLOW_STEP : "has steps"
    WORKFLOW_STEP }|--|| EMPLOYEE : "assignee"
```

### Key Entities (Logical)

| Entity | Attributes (Logical) | Ownership |
|---|---|---|
| **User** | id, email, password_hash, token_version, status, roles[], created_at | D01 |
| **Employee** | id, user_id, employee_code, full_name, department_id, position_id, manager_id, hire_date, status, created_at | D02 |
| **Department** | id, code, name, parent_id, manager_id, created_at | D03 |
| **Position** | id, code, name, level, created_at | D03 |
| **LeaveRequest** | id, employee_id, leave_type, start_date, end_date, reason, status, approver_id, workflow_instance_id, created_at | D04 |
| **WorkflowInstance** | id, workflow_def_id, business_object_type, business_object_id, status, current_step, created_at | D05 |
| **WorkflowDefinition** | id, code, name, version, steps[], created_at | D05 |

---

## 5. Glossary — Business Terms (English / Vietnamese / Japanese)

| English | Vietnamese | Japanese | Định nghĩa |
|---|---|---|---|
| Employee | Nhân viên | 社員 | Người làm việc cho tổ chức |
| Department | Phòng ban | 部署 | Đơn vị tổ chức |
| Manager | Quản lý | 管理者 | Người quản lý phòng ban/nhóm |
| Leave Request | Đơn xin nghỉ | 休暇申請 | Yêu cầu nghỉ phép |
| Workflow | Quy trình | ワークフロー | Luồng phê duyệt |
| Data Scope | Phạm vi dữ liệu | データ範围 | Dữ liệu user được phép truy cập |
| RBAC | Phân quyền theo vai trò | ロールベースアクセス制御 | Role-Based Access Control |

---

## 6. Assumptions & Constraints

| ID | Assumption/Constraint | Impact |
|---|---|---|
| ASM-01 | Single tenant (một tổ chức per deployment) | Schema đơn giản, no multi-tenant isolation |
| ASM-02 | Org hierarchy depth ≤ 5 levels | Query recursive CTE hiệu quả |
| ASM-03 | Leave types fixed per config (Annual, Sick, Unpaid, etc.) | Lookup table, không hardcode |
| ASM-04 | Workflow definition versioned, instance references version | Hỗ trợ chạy parallel version |
| CON-01 | PostgreSQL 17 only | Dùng features: CTE, JSONB, advisory lock |
| CON-02 | JWT stateless, no server session | Token version cho revocation |
| CON-03 | No real data in any env | Synthetic data only |

---

## Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-CTX-BUSINESS v1.0 / Draft 2026-12-06 | **APPROVE FOR AI REVIEW** | minhquyen3031994 | 2026-12-06 16:30 UTC+7 | Created per fix plan; approved for AI Review |