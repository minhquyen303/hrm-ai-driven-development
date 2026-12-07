# Domain Context — D04 Leave Management

| Metadata | Giá trị |
|---|---|
| Document ID | CTX-D04-LEAVE |
| Version | 1.0 |
| Status | **Approved** |
| Source | Human-approved project charter (task §3.2 D04, §3.3 Workflow Demo); D01 approved cross-domain decisions (PERM-D01-AUTH §6); No D04-owned approved artifacts yet |
| Related Documents | project-overview.md, business-context.md, architecture.md, tech-stack.md, glossary.md, decision-log.md, domains/d01-auth-context.md, domains/d02-employee-context.md, domains/d03-organization-context.md, domains/d05-workflow-context.md |

---

## 1. Domain Overview

**D04 Leave Management** là domain quản lý master leave type, grant/carryover/balance, leave request create/approve/cancel. Là **demo business cho workflow**, tích hợp với D05 Workflow Management, là domain đầu tiên implement approval flow.

---

## 2. Business Objective

| Objective ID | Description |
|---|---|
| BO-D04-01 | Master leave type (annual, special, condolence...), define grant rules |
| BO-D04-02 | Quản lý chính xác leave balance per employee (grant, taken, carryover, expiry) |
| BO-D04-03 | Quản lý vòng đời leave request (create → approve → cancel) under D05 workflow control |
| BO-D04-04 | Tính ngày công tính working day/holiday/company holiday |
| BO-D04-05 | Thực hiện quyền Manager approve/reject request của managed employees |

---

## 3. Actors

| Actor | Role in D04 | Expected Permissions (from PERM-D01-AUTH §6) |
|---|---|---|
| **Admin** | Leave master full quyền, all requests view/manage | Generic Request: CRUD + Approve All |
| **HR** | Leave operation, grant mgmt, balance adjustment | Leave type mgmt, bulk grant, manual balance adjust, all requests view (Admin hoặc role riêng sau này) |
| **Manager** | Approve subordinate requests | Managed employees' requests: Read/Update(own)/Approve/Reject/Cancel(own) — **scope QA-D01-22 Open** |
| **Employee** | Own requests & balance view | Own requests: Create/Read/Update(own before approval)/Cancel(own); Own balance Read |

---

## 4. Business Scope

### 4.1 In Scope (MVP) — To Be Confirmed via Requirement Phase

| Feature Area | Expected Functions | Status |
|---|---|---|
| **Leave Type Master** | Type code/name, unit (day/half-day/hour), paid/unpaid, applicable employment types, application required, attachment required, display order | **Pending** |
| **Grant / Balance** | Hire grant, fiscal year grant, carryover limit, expiry rules, manual adjust, balance inquiry | **Pending** |
| **Leave Request** | Create (type, period, unit, reason, attachment), cancel (before/after approval), modify (before approval) | **Pending** |
| **Approval Flow** | D05 workflow integration: request → Manager approve → confirm. Reject = return. | **Pending** — D05 integration |
| **Calendar / Holiday** | Working day calendar, holiday master, company holiday, day calc (unit conversion) | **Pending** |
| **Balance Check** | Insufficient balance check at request (warn/block configurable) | **Pending** |
| **Report / Export** | Dept/individual usage, balance list, CSV export | **Pending** — Phase 2 candidate |

### 4.2 Out of Scope (MVP)

| Feature | Reason |
|---|---|
| Hourly annual leave detail mgmt (1-hour grant/take) | Complexity avoidance. Day/half-day for MVP. |
| Compensatory leave/substitute holiday auto generation | Phase 2 candidate |
| Long leave workflow (childcare/nursing care) | Separate biz flow. Phase 2+ |
| Annual leave 5-day mandatory alert/report | Labor law compliance. Phase 2+ |
| Proxy request/proxy approval | Delegation feature. Out of Scope (PERM-D01-AUTH §13) |
| Attachment file storage integration | File mgmt foundation not ready. Phase 2 candidate |

---

## 5. Main Responsibilities

| Responsibility | Description |
|---|---|
| **R-D04-01** | Leave type master mgmt (Admin/HR) |
| **R-D04-02** | Leave grant & balance mgmt (periodic grant, carryover, manual adjust, expiry batch) |
| **R-D04-03** | Leave request lifecycle mgmt (create, pending, approved, rejected, cancelled, completed) |
| **R-D04-04** | D05 workflow integration (request triggers workflow start, receive approval result, state sync) |
| **R-D04-05** | Calendar & holiday mgmt & working day calculation |
| **R-D04-06** | Balance check & over-request prevention at request time |
| **R-D04-07** | Permission scope enforcement (Admin=All, Manager=Managed, Employee=Self) |

---

## 6. Main Functions (Expected — To Be Defined in RD)

| Function ID | Name | Description | Status |
|---|---|---|---|
| FN-D04-01 | Leave Type Management | Create/update/delete/activate toggle. Unit & grant rule definition. | **Pending** |
| FN-D04-02 | Leave Grant Processing | Hire grant, fiscal year bulk grant, carryover, manual adjust, expiry batch. | **Pending** |
| FN-D04-03 | Leave Balance Inquiry | Per employee per type balance (granted/taken/remaining/carryover planned) display. | **Pending** |
| FN-D04-04 | Leave Request Creation | Type select, period (start-end, unit), reason, attachment, balance check. | **Pending** |
| FN-D04-05 | Leave Request Approve/Reject | Manager approve/reject managed requests. Reject reason required. State transition. | **Pending** — QA-D01-22 dependent |
| FN-D04-06 | Leave Request Cancel/Modify | Requester cancel (before/after approval different flow), modify (before approval only). | **Pending** |
| FN-D04-04 | Calendar Management | Working day/holiday/company holiday setup, fiscal year calendar. | **Pending** |
| FN-D04-05 | Day Calculation | Working days from period (unit conversion: 1 day=1, half-day=0.5, hour conversion). | **Pending** |

---

## 7. Main Business Entities

| Entity | Owner | Key Attributes (Expected) | Relationships |
|---|---|---|---|
| **LeaveType** | D04 | id, code (unique), name, unit (DAY/HALF_DAY/HOUR), is_paid (boolean), applicable_employment_types, requires_attachment, display_order, status (ACTIVE/INACTIVE), created_at, updated_at | Referenced by LeaveRequest, LeaveBalance |
| **LeaveBalance** | D04 | id, employee_id (FK → D02.employees), leave_type_id (FK), fiscal_year, granted_days, carried_over_days, used_days, remaining_days, expires_at, last_updated_at | employee_id → D02.Employee; leave_type_id → LeaveType; UNIQUE (employee_id, leave_type_id, fiscal_year) |
| **LeaveRequest** | D04 | id, request_number (unique), employee_id (FK requester), leave_type_id (FK), start_date, end_date, unit, total_days, reason, attachment_url, status (DRAFT/SUBMITTED/APPROVED/REJECTED/CANCELLED/EXPIRED), workflow_instance_id (FK → D05), submitted_at, approved_at, approved_by, rejected_at, rejected_by, reject_reason, cancelled_at, cancelled_by, created_at, updated_at, version | employee_id → D02.Employee (requester); leave_type_id → LeaveType; workflow_instance_id → D05.WorkflowInstance; approved_by/rejected_by/cancelled_by → D02.Employee |
| **Calendar** | D04 | id, date (unique), day_type (WORKDAY/HOLIDAY/COMPANY_HOLIDAY), name, description, created_at | Referenced by day calculation logic |

> **Note**: Physical schema, column types, indexes, constraints confirmed in DD. `LeaveRequest.status` syncs with D05 workflow state.

---

## 8. Related Domains

| Domain | Relationship | Integration Point |
|---|---|---|
| **D01 Auth** | D01 Permission Matrix §6 defines permission scope | Admin/Manager/Employee request permission scope |
| **D02 Employee** | Requester/approver are D02 Employee; balance per Employee | `employee_id` FK reference; Manager managed judgment via D02/D03 |
| **D03 Organization** | Dept-level aggregation/reporting; approval route (dept manager) | Dept hierarchy & manager info reference |
| **D05 Workflow** | Request triggers workflow instance start; approval steps execute; result callback | **Core integration**: D04 request = D05 workflow trigger |

---

## 9. Related Documents

| Document | Status | Note |
|---|---|---|
| Project Charter (task §3.2, §3.3) | **Approved** | D04 definition + Workflow demo business 지정 |
| PERM-D01-AUTH §6 | **Approved** | Generic Request permissions only |
| D04 Requirement (REQ-D04-LEAVE) | **Not Created** | Next: analyze-requirement skill |
| D04 Q&A (QA-D04-LEAVE) | **Not Created** | After Requirement |
| D04 RD (RD-D04-LEAVE) | **Not Created** | After Q&A Approval |

---

## 10. Confirmed Decisions (from D01)

| Decision | Value | Source |
|---|---|---|
| Permission: Request Create | All roles (Admin/Manager/Employee) | PERM-D01-AUTH §6 |
| Permission: Request Read All | Admin; Manager=Managed only; Employee=Self only | PERM-D01-AUTH §6 |
| Permission: Request Read One | Admin; Manager=Managed only; Employee=Self only | PERM-D01-AUTH §6 |
| Permission: Request Update (Owner) | All roles (own request, before approval) | PERM-D01-AUTH §6 |
| Permission: Request Approve/Reject | Admin; Manager=Managed only; Employee=Deny | PERM-D01-AUTH §6 |
| Permission: Request Cancel | All roles (own request) | PERM-D01-AUTH §6 |
| Permission: Request Delete | Admin only | PERM-D01-AUTH §6 |
| Data Scope | Admin=All, Manager=Managed, Employee=Self | QA-D01-16, DEC-115 |

---

## 11. Open Questions (To Be Resolved in D04 Requirement Phase)

| Question ID | Question | Impact |
|---|---|---|
| **D04-Q01** | Leave type list & each type attributes (unit, paid/unpaid, applicable, application required, attachment required) | FN-D04-01, FN-D04-02 |
| **D04-Q02** | Grant rules: immediate on hire? pro-rated by hire month? fiscal year bulk? employment type differences? | FN-D04-02 |
| **D04-Q03** | Carryover rules: max days, carryover deadline, expiry timing, auto expiry batch spec | FN-D04-02 |
| **D04-Q04** | Manual adjust (HR balance inc/dec) permissions & audit requirements | FN-D04-02 |
| **D04-Q05** | Request unit: day/half-day/hour combination allowed? minimum unit? | FN-D04-04, FN-D04-08 |
| **D04-Q06** | Period spec: start-end (inclusive), half-day AM/PM distinction? | FN-D04-04, FN-D04-08 |
| **D04-Q07** | Insufficient balance behavior: warn only? block? configurable? | FN-D04-04, FN-D04-06 |
| **D04-Q08** | Working day calc: holiday master mgmt, company holiday, cross-fiscal-year request calc | FN-D04-07, FN-D04-08 |
| **D04-Q09** | Post-approval cancel flow: return approval needed? immediate balance restore? | FN-D04-06, D05 integration |
| **D04-Q10** | Request number generation rule (format, fiscal year reset) | FN-D04-04 |
| **D04-Q11** | Manager approval scope detail: "assigned requests" vs "managed employees' requests" — **QA-D01-22 straight** | FN-D04-05, QA-D01-22 |
| **D04-Q12** | Concurrent/overlap check (same employee same day double-booking prevention) | FN-D04-04 |

---

## 12. Implementation Status

| Component | Status |
|---|---|
| Backend: LeaveType/LeaveBalance/LeaveRequest/Calendar Entity/Repository | ❌ Not Created |
| Backend: Leave Service/Controller | ❌ Not Created |
| Backend: Balance Calculation / Grant Batch | ❌ Not Created |
| Backend: D05 Workflow Integration (start instance, callback) | ❌ Not Created |
| Backend: Flyway Migrations (D04) | ❌ Not Created |
| Backend: OpenAPI Spec (D04) | ❌ Not Created |
| Frontend: Leave Request Form / Balance View / Calendar | ❌ Not Created |
| Frontend: Manager Approval Inbox | ❌ Not Created |
| Integration Tests | ❌ Not Created |

---

## 13. Key Constraints

| Constraint | Description |
|---|---|
| **D04 Owns Leave Data** | D01/D02/D03/D05 không write trực tiếp Leave table |
| **Workflow Integration Mandatory** | Request approval qua D05 workflow. D04 không tự đổi approval state. |
| **Balance Consistency** | Approve = balance deduction, reject/cancel = balance restore. Transaction boundary in DD. |
| **Calendar as Reference** | Calendar read-only master. Working day calc logic common function. |
| **No File Storage in MVP** | Attachment URL reference only (actual file storage Phase 2). |
| **Synthetic Data Only** | All leave master/balance/requests are mock data. |

---

## 14. Related Documents

- [Project Overview](../project-overview.md)
- [Business Context](../business-context.md)
- [Architecture](../architecture.md)
- [D01 Auth Context](d01-auth-context.md)
- [D02 Employee Context](d02-employee-context.md)
- [D03 Organization Context](d03-organization-context.md)
- [D05 Workflow Context](d05-workflow-context.md)
- [Glossary](../glossary.md)
- [Decision Log](../decision-log.md)
- [Project Status](../project-status.md)