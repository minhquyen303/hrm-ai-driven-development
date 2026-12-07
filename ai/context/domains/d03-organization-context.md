# Domain Context — D03 Organization Management

| Metadata | Giá trị |
|---|---|
| Document ID | CTX-D03-ORGANIZATION |
| Version | 1.0 |
| Status | **Approved** |
| Source | Human-approved project charter (task §3.2 D03); D01 approved cross-domain decisions (QA-D01-13, QA-D01-16, PERM-D01-AUTH §4,5); No D03-owned approved artifacts yet |
| Related Documents | project-overview.md, business-context.md, architecture.md, tech-stack.md, glossary.md, decision-log.md, domains/d01-auth-context.md, domains/d02-employee-context.md, domains/d04-leave-context.md |

---

## 1. Domain Overview

**D03 Organization Management** là domain quản lý phân cấp department, master position, phân công department manager. Cung cấp nền tảng dữ liệu tổ chức cho employee belonging, Manager scope judgment, workflow approver determination.

---

## 2. Business Objective

| Objective ID | Description |
|---|---|
| BO-D03-01 | Quản lý department hierarchy (parent-child), biểu diễn org chart |
| BO-D03-02 | Quản lý position master (job title), phân loại role nhân viên |
| BO-D03-03 | Phân công department manager (1 người/dept), dùng cho D01/D02/D05 approver determination |
| BO-D03-04 | Cấu trúc dữ liệu hỗ trợ reorganization (new/abolish/move/merge dept) |

---

## 3. Actors

| Actor | Role in D03 | Expected Permissions (from PERM-D01-AUTH) |
|---|---|---|
| **Admin** | Organization master full quyền | Department/Position Create/Read/Update/Delete/List All; Assign Manager |
| **HR** | Organization restructuring | Tạo/cập nhật department/position, thay đổi hierarchy, gán manager (Admin hoặc role riêng sau này) |
| **Manager** | Được gán làm department manager | Department/Position Read Only; quản lý cấp dưới qua D02/D04/D05 permissions |
| **Employee** | Nhân viên | Department/Position Read Only (master data công khai cho toàn nhân viên) |

---

## 4. Business Scope

### 4.1 In Scope (MVP) — To Be Confirmed via Requirement Phase

| Feature Area | Expected Functions | Status |
|---|---|---|
| **Department Hierarchy** | Tạo/cập nhật/xóa department, parent-child (tree), depth limit, circular ref prevention, display order | **Pending** |
| **Department Manager** | `departments.manager_employee_id` FK → D02 `employees.id`; 1 dept 1 manager; change history | **Approved** (QA-D01-13, DEC-119) |
| **Position Master** | Tạo/cập nhật/xóa position, display order, hierarchy (director > manager > lead > member...) | **Pending** |
| **Department Members** | Lấy nhân viên thuộc dept qua D02 `employees.department_id`; transfer history | **Pending** |
| **Organization Chart** | Cung cấp tree data cho frontend rendering | **Pending** |
| **Search / List** | Tìm kiếm department/position, paging, sort | **Pending** |

### 4.2 Out of Scope (MVP)

| Feature | Reason |
|---|---|
| Multiple assignments (employee in multiple depts) | Phase 2 candidate. MVP = single dept. |
| Concurrent/secondment/complex org relations | Phase 2+ |
| Dept budget/cost center | Finance/accounting domain (Out of Scope) |
| Org simulation/reorg planning | Phase 2+ |
| Dept custom attributes/extended fields | Phase 2 candidate |

---

## 5. Main Responsibilities

| Responsibility | Description |
|---|---|
| **R-D03-01** | Department hierarchy CRUD (Admin/HR full, Manager/Employee read only) |
| **R-D03-02** | Department manager assignment/change (`manager_employee_id` mgmt, D02 employee existence check) |
| **R-D03-03** | Position master CRUD |
| **R-D03-04** | Org chart data provider (tree, display order, depth) |
| **R-D03-05** | Support D02 employee dept membership queries (dept members, etc.) |
| **R-D03-06** | Support D05 workflow approver determination (get dept manager, parent dept manager) |

---

## 6. Main Functions (Expected — To Be Defined in RD)

| Function ID | Name | Description | Status |
|---|---|---|---|
| FN-D03-01 | Department Management | Create/update/delete/hierarchy move/display order change. Circular check. | **Pending** |
| FN-D03-02 | Department Manager Assignment | Set/change 1 manager per dept (D02 Employee). History kept. | **Pending** |
| FN-D03-03 | Position Management | Create/update/delete/hierarchy order/display order. | **Pending** |
| FN-D03-04 | Org Chart Retrieval | Return tree data for frontend rendering. | **Pending** |
| FN-D03-05 | Department Members Retrieval | Get employee IDs in dept (include descendants or not). | **Pending** |
| FN-D03-06 | Approver Determination Support | Called by D05, return dept manager or parent dept manager. | **Pending** |

---

## 7. Main Business Entities

| Entity | Owner | Key Attributes (Expected) | Relationships |
|---|---|---|---|
| **Department** | D03 | id, code (unique), name, parent_id (FK self, nullable), manager_employee_id (FK → D02.employees, nullable), display_order, status (ACTIVE/INACTIVE), created_at, updated_at, version | parent_id → Department (self); manager_employee_id → D02.Employee |
| **Position** | D03 | id, code (unique), name, hierarchy_level (int, e.g., 1=director, 2=manager...), display_order, status (ACTIVE/INACTIVE), created_at, updated_at, version | Referenced by D02.Employee.position_id |

> **Note**: Physical schema, column types, indexes, constraints confirmed in DD.

---

## 8. Related Domains

| Domain | Relationship | Integration Point |
|---|---|---|
| **D01 Auth** | D03 `departments.manager_employee_id` → D02 `employees.id`; D01 AuthZ uses for Manager scope | D01 Permission Matrix §4 "Assign Manager"; D01 AuthZ queries D03 for Manager hierarchy |
| **D02 Employee** | D02 `employees.department_id` → D03 `departments.id`; D02 `employees.position_id` → D03 `positions.id` | Employee dept/position; dept manager is D02 Employee |
| **D04 Leave** | D04 leave requests reference Department for reporting/routing | Dept-level leave aggregation, approval route |
| **D05 Workflow** | D05 approval routing may use Department hierarchy/manager | Org criteria for approver auto-determination rules |

---

## 9. Related Documents

| Document | Status | Note |
|---|---|---|
| Project Charter (task §3.2) | **Approved** | D03 definition only |
| QA-D01-13 | **Approved** | Department manager FK decision |
| PERM-D01-AUTH §4,5 | **Approved** | Department/Position permissions |
| D03 Requirement (REQ-D03-ORG) | **Not Created** | Next: analyze-requirement skill |
| D03 Q&A (QA-D03-ORG) | **Not Created** | After Requirement |
| D03 RD (RD-D03-ORG) | **Not Created** | After Q&A Approval |

---

## 10. Confirmed Decisions (from D01)

| Decision | Value | Source |
|---|---|---|
| Department Manager Link | D03 `departments.manager_employee_id` FK → D02 `employees.id`; 1 dept max 1 manager | QA-D01-13, DEC-119 |
| No Direct Account↔Department | Account và Department không link trực tiếp. Manager xác định qua Employee. | QA-D01-13, DEC-119 |
| Permission: Department Create/Update/Delete | Admin only | PERM-D01-AUTH §4 |
| Permission: Department Read All/One | All roles (Admin/Manager/Employee) Read Only | PERM-D01-AUTH §4 |
| Permission: Assign Manager | Admin only | PERM-D01-AUTH §4 |

---

## 11. Open Questions (To Be Resolved in D03 Requirement Phase)

| Question ID | Question | Impact |
|---|---|---|
| **D03-Q01** | Department hierarchy max depth limit? Circular ref prevention logic? | FN-D03-01, FN-D03-04 |
| **D03-Q02** | Department code system (auto sequence/manual/format "DEPT{001}") | FN-D03-01 |
| **D03-Q03** | Department status definitions (ACTIVE/INACTIVE/ARCHIVED...) & transition rules | FN-D03-01 |
| **D03-Q04** | Dept abolition handling (children, members, manager assignment) | FN-D03-01, FN-D03-02 |
| **D03-Q05** | Position hierarchy level definition (numeric rank? string code?) | FN-D03-03 |
| **D03-Q06** | Dept manager mandatory or optional? Workflow behavior when unset? | FN-D03-02, D05 routing |
| **D03-Q07** | Manager change history retention period & granularity (audit) | FN-D03-02 |
| **D03-Q08** | Org chart API response format (full tree/subtree/flat+parentId) | FN-D03-04 |
| **D03-Q09** | Dept members retrieval: include descendants? Paging/filter spec? | FN-D03-05 |
| **D03-Q10** | How D05 approver rules specify "dept manager"/"parent dept manager"? | FN-D03-06 |

---

## 12. Implementation Status

| Component | Status |
|---|---|
| Backend: Department/Position Entity/Repository | ❌ Not Created |
| Backend: Department/Position Service/Controller | ❌ Not Created |
| Backend: Manager Assignment Logic | ❌ Not Created |
| Backend: Organization Chart Provider | ❌ Not Created |
| Backend: Flyway Migrations (D03) | ❌ Not Created |
| Backend: OpenAPI Spec (D03) | ❌ Not Created |
| Frontend: Department Tree/Position List Pages | ❌ Not Created |
| Frontend: Manager Assignment UI | ❌ Not Created |
| Integration Tests | ❌ Not Created |

---

## 13. Key Constraints

| Constraint | Description |
|---|---|
| **D03 Owns Department/Position Data** | D01/D02/D04/D05 không write trực tiếp Department/Position table |
| **Manager is D02 Employee** | `manager_employee_id` reference D02 Employee. Không reference Account trực tiếp. |
| **Single Manager per Department** | MVP = 1 dept 1 manager. Multiple managers/proxy = Phase 2. |
| **Hierarchy Integrity** | Circular ref & orphan prevention. Deletion child handling rule required. |
| **Read-Only for Most Roles** | Manager/Employee chỉ read department/position. |

---

## 14. Related Documents

- [Project Overview](../project-overview.md)
- [Business Context](../business-context.md)
- [Architecture](../architecture.md)
- [D01 Auth Context](d01-auth-context.md)
- [D02 Employee Context](d02-employee-context.md)
- [D04 Leave Context](d04-leave-context.md)
- [Glossary](../glossary.md)
- [Decision Log](../decision-log.md)
- [Project Status](../project-status.md)