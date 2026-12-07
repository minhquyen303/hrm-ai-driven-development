# Domain Context — D05 Workflow Management

| Metadata | Giá trị |
|---|---|
| Document ID | CTX-D05-WORKFLOW |
| Version | 1.0 |
| Status | **Approved** |
| Source | Human-approved project charter (task §3.2 D05, §3.3 Workflow Demo); D01 approved cross-domain decisions (PERM-D01-AUTH §6); No D05-owned approved artifacts yet |
| Related Documents | project-overview.md, business-context.md, architecture.md, tech-stack.md, glossary.md, decision-log.md, domains/d01-auth-context.md, domains/d02-employee-context.md, domains/d03-organization-context.md, domains/d04-leave-context.md |

---

## 1. Domain Overview

**D05 Workflow Management** cung cấp engine định nghĩa & thực thi approval flow chung. **Ứng dụng đầu tiên là D04 Leave Management**. Chịu trách nhiệm: step definition, approver determination rules, execution control, delegation/proxy (Phase 2), nhằm mục đích reusable approval foundation độc lập với business domain.

---

## 2. Business Objective

| Objective ID | Description |
|---|---|
| BO-D05-01 | Cho phép định nghĩa approval steps per request type (order, approver rule, conditions) |
| BO-D05-02 | Khởi động workflow instance khi tạo request, generate & assign approval tasks theo step order |
| BO-D05-03 | Điều khiển state transition bằng approve/reject/return, notify business domain (D04...) kết quả |
| BO-D05-04 | Cho phép định nghĩa linh hoạt approver determination rules (role, dept manager, parent dept manager, specific user, requester's manager) |
| BO-D05-05 | Ghi audit trail: ai, khi nào, action gì (approve/reject/return/delegate) |

---

## 3. Actors

| Actor | Role in D05 | Expected Permissions |
|---|---|---|
| **Admin** | Workflow definition full quyền, all instances view/manage | Workflow Definition: CRUD; Workflow Instance: Read All; Task: Read All |
| **HR / Workflow Admin** | Operation mgmt, definition maintenance | Definition create/update, instance monitoring, task reassign (Admin level or dedicated role TBD) |
| **Approver (Manager)** | Approval task executor | Assigned tasks: Read/Approve/Reject/Return — **scope QA-D01-22 Open** |
| **Applicant (Employee)** | Request creator, progress tracking | Own request-linked instances: Read/Progress Tracking/Cancel(own) |

---

## 4. Business Scope

### 4.1 In Scope (MVP) — To Be Confirmed via Requirement Phase

| Feature Area | Expected Functions | Status |
|---|---|---|
| **Workflow Definition** | Per request type definition: step array (order, approver rule, no conditional branch), versioning, active/inactive | **Pending** |
| **Approver Rules** | Approver determination: fixed user, requester's direct manager, dept manager, parent dept manager, role-based (Manager...) | **Pending** — QA-D01-22 related |
| **Instance Execution** | Request triggers start → step order execution → task generation → approve/reject → next step or complete/reject finalize | **Pending** |
| **Task Management** | Task create, assign, notification, due date, escalation (MVP: due only), proxy response (Out of Scope) | **Pending** |
| **State Sync** | Business domain (D04) callback for approval result (approve→APPROVED, reject→REJECTED, return→RETURNED) | **Pending** |
| **Audit Trail** | Per instance/task action history (who, when, what, with comment) | **Pending** |
| **Monitoring** | Running/stalled/completed instances list, bottleneck visibility | **Pending** — Phase 2 candidate |

### 4.2 Out of Scope (MVP)

| Feature | Reason |
|---|---|
| Conditional branching (amount threshold, leave type, dept...) | Avoid complexity. MVP = linear steps only. |
| Parallel approval (multiple approvers AND/OR) | Phase 2+ |
| Delegation/proxy/out-of-office delegate | Out of Scope (PERM-D01-AUTH §13) |
| SLA/due date alert/auto escalation | Phase 2+ |
| Visual workflow designer | Phase 2+ (JSON/YAML definition for MVP) |
| Dynamic form generation/field-level approval | Phase 2+ |
| External system integration (API call step) | Phase 2+ |

---

## 5. Main Responsibilities

| Responsibility | Description |
|---|---|
| **R-D05-01** | Workflow definition CRUD (steps, approver rules, conditions, versioning) |
| **R-D05-02** | Workflow instance start & execution control (step transition, task generation, complete/reject judgment) |
| **R-D05-03** | Approval task lifecycle mgmt (create, assign, respond, due, reassign) |
| **R-D05-04** | Approver rule engine (resolve role, org hierarchy, fixed user...) |
| **R-D05-05** | Business domain integration interface (start request, result callback, status inquiry) |
| **R-D05-06** | Audit trail recording (instance/task level action history) |

---

## 6. Main Functions (Expected — To Be Defined in RD)

| Function ID | Name | Description | Status |
|---|---|---|---|
| FN-D05-01 | Workflow Definition Management | Create/update/delete/versioning/activate. Step order & approver rule definition. | **Pending** |
| FN-D05-02 | Workflow Start | Receive biz domain start request, create instance, generate initial step tasks. | **Pending** |
| FN-D05-03 | Approval Task Processing | Receive approve/reject/return, next step transition or complete/reject finalize, callback biz domain. | **Pending** |
| FN-D05-04 | Approver Determination | Resolve approver Employee ID per rule (direct manager, dept manager, parent dept manager, fixed ID, role). | **Pending** — QA-D01-21/22 dependent |
| FN-D05-05 | Task Management | Task list (assignee/non-assignee), due mgmt, reassign (Admin), comment required config. | **Pending** |
| FN-D05-06 | Progress & History Inquiry | Instance progress (current step, history), task history, audit log export. | **Pending** |

---

## 7. Main Business Entities

| Entity | Owner | Key Attributes (Expected) | Relationships |
|---|---|---|---|
| **WorkflowDefinition** | D05 | id, code (unique), name, version, status (DRAFT/ACTIVE/ARCHIVED), steps (JSON: ordered list of {step_order, name, approver_rule, conditions}), created_by, created_at, updated_at | Referenced by WorkflowInstance |
| **WorkflowInstance** | D05 | id, definition_id (FK), definition_version, business_ref_type (e.g., LEAVE_REQUEST), business_ref_id, current_step_order, status (RUNNING/APPROVED/REJECTED/CANCELLED/SUSPENDED), started_at, completed_at, created_at, updated_at | definition_id → WorkflowDefinition; business_ref → D04.LeaveRequest (etc.) |
| **ApprovalTask** | D05 | id, instance_id (FK), step_order, name, assignee_employee_id (FK → D02.employees), status (PENDING/APPROVED/REJECTED/RETURNED/REASSIGNED), action (APPROVE/REJECT/RETURN), comment, acted_at, due_at, created_at, updated_at | instance_id → WorkflowInstance; assignee_employee_id → D02.Employee |
| **WorkflowAuditLog** | D05 | id, instance_id (FK), task_id (FK nullable), actor_employee_id (FK → D02.employees), action (START/APPROVE/REJECT/RETURN/REASSIGN/CANCEL), from_step, to_step, comment, timestamp | instance_id → WorkflowInstance; task_id → ApprovalTask; actor_employee_id → D02.Employee |

> **Note**: Physical schema, column types, indexes, constraints confirmed in DD. `steps` JSON structure detailed in DD.

---

## 8. Related Domains

| Domain | Relationship | Integration Point |
|---|---|---|
| **D01 Auth** | D01 Permission Matrix §6 permission applied; D01 AuthZ judges task execution | Approver permission check; task API protection |
| **D02 Employee** | Approvers & applicants are D02 Employee; approver rules resolve Employee ID | `assignee_employee_id` FK; `approver_rule` references Employee |
| **D03 Organization** | Approver determination uses "dept manager", "parent dept manager" | `departments.manager_employee_id`, dept hierarchy reference |
| **D04 Leave** | **First applied business**. Request triggers workflow start; approval result callback syncs state | **Core integration**: D04 request = D05 instance start trigger |

---

## 9. Related Documents

| Document | Status | Note |
|---|---|---|
| Project Charter (task §3.2, §3.3) | **Approved** | D05 definition + Workflow demo business 지정 |
| PERM-D01-AUTH §6 | **Approved** | Generic Request permissions only |
| D05 Requirement (REQ-D05-WORKFLOW) | **Not Created** | Next: analyze-requirement skill |
| D05 Q&A (QA-D05-WORKFLOW) | **Not Created** | After Requirement |
| D05 RD (RD-D05-WORKFLOW) | **Not Created** | After Q&A Approval |

---

## 10. Confirmed Decisions (from D01)

| Decision | Value | Source |
|---|---|---|
| Permission: Request Approve/Reject | Admin; Manager=Managed only; Employee=Deny | PERM-D01-AUTH §6 |
| Delegation/Proxy | Out of Scope (MVP) | PERM-D01-AUTH §13 |
| Data Scope for Requests | Admin=All, Manager=Managed, Employee=Self | QA-D01-16, DEC-115 |

---

## 11. Open Questions (To Be Resolved in D05 Requirement Phase)

| Question ID | Question | Impact |
|---|---|---|
| **D05-Q01** | Workflow definition granularity: per biz type (leave, expense...) or generic template? | FN-D05-01 |
| **D05-Q02** | Max approval steps, step reorder allowed? | FN-D05-01 |
| **D05-Q03** | Approver rule types & params: fixed Employee ID, requester's direct manager (D02 manager_employee_id), requester's dept manager (D03 manager_employee_id), parent dept manager (how many levels recursive?), role-based (Manager: multiple matches handling) | FN-D05-04, QA-D01-21/22 |
| **D05-Q04** | Conditional branching needed: amount threshold, leave type, dept step branching? | FN-D05-01 |
| **D05-Q05** | Return behavior: back to previous step? back to requester? specify arbitrary step? | FN-D05-03 |
| **D05-Q06** | Task due mgmt: unit (day/hour), overdue auto action (escalate/auto-approve/none)? | FN-D05-05 |
| **D05-Q07** | Reassign permission: Admin only? Approver self? Audit requirements? | FN-D05-05 |
| **D05-Q08** | Biz domain integration interface spec: start `POST /api/workflow/instances` {definition_code, business_ref_type, business_ref_id, payload}, callback `POST /api/domains/{domain}/workflow-callback` {instance_id, status, step_order}, inquiry `GET /api/workflow/instances/{id}` | FN-D05-02, FN-D05-03 |
| **D05-Q09** | Audit log retention, export format, export feature | FN-D05-06 |
| **D05-Q10** | Concurrent instance limits (same requester same type multiple requests blocked) | FN-D05-02 |
| **D05-Q11** | Manager approval scope detail: "assigned tasks" vs "managed employees' request tasks" — **QA-D01-22 straight** | FN-D05-03, FN-D05-04, QA-D01-22 |

---

## 12. Implementation Status

| Component | Status |
|---|---|
| Backend: WorkflowDefinition/Instance/Task/AuditLog Entity/Repository | ❌ Not Created |
| Backend: Workflow Engine (start, step transition, task generation) | ❌ Not Created |
| Backend: Approver Rule Resolver | ❌ Not Created (requires QA-D01-21/22) |
| Backend: Domain Callback Client / Webhook | ❌ Not Created |
| Backend: Flyway Migrations (D05) | ❌ Not Created |
| Backend: OpenAPI Spec (D05) | ❌ Not Created |
| Frontend: Workflow Definition Admin UI | ❌ Not Created |
| Frontend: Approval Inbox (My Tasks) | ❌ Not Created |
| Frontend: Instance Progress Tracking | ❌ Not Created |
| Integration Tests | ❌ Not Created |

---

## 13. Key Constraints

| Constraint | Description |
|---|---|
| **D05 Owns Workflow Data** | D01/D02/D03/D04 không write trực tiếp Workflow table |
| **Domain-Agnostic Engine** | D05 không biết business content. Dùng business_ref_type/id để generic reference. |
| **Callback Contract** | Biz domains (D04...) implement callback endpoint, receive result notification from D05. |
| **Linear Steps Only (MVP)** | No parallel, no branch, no loop. Execute in step order. |
| **Audit Trail Mandatory** | All actions (start, approve, reject, return, reassign, cancel) recorded. |
| **No Delegation in MVP** | No proxy/delegation. Phase 2 consideration. |

---

## 14. Related Documents

- [Project Overview](../project-overview.md)
- [Business Context](../business-context.md)
- [Architecture](../architecture.md)
- [D01 Auth Context](d01-auth-context.md)
- [D02 Employee Context](d02-employee-context.md)
- [D03 Organization Context](d03-organization-context.md)
- [D04 Leave Context](d04-leave-context.md)
- [Glossary](../glossary.md)
- [Decision Log](../decision-log.md)
- [Project Status](../project-status.md)