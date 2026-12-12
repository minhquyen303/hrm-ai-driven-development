# Q&A Addendum — D01 Basic Design

| Metadata | Value |
| --- | --- |
| Document ID | QA-D01-AUTH-BD |
| Version | 0.1 |
| Status | Draft — Pending Answer / Review |
| Related Documents | [Requirement v0.2](../requirements/d01-auth-requirement.md), [Approved Q&A v0.2](d01-auth-qa.md), [RD v0.1](../rd/d01-auth-rd.md), [Permission Matrix v0.1](../design/permission-matrix-d01.md), [BD v0.2 draft](../bd/d01-auth-bd.md) |
| Domain / Scope | D01 Authorization and login failure handling; manager employee/request scope and unknown-email counter behavior |
| Owner / Updated | Pending / 2026-12-06 Asia/Tokyo |

This addendum does not revise or replace approved QA-D01-AUTH v0.2. The question below records a conflict/omission found while preparing BD-D01-AUTH v0.2. No answer is assumed.

## Question

| Q&A ID | Affected sources / IDs | Question and reason | Options to clarify | Recommendation | Impact / blocked scope | Answerer | Status / answer | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| QA-D01-21 | REQ-D01-24; RD-D01-04; AC-D01-10,11; PERM-D01-AUTH §§2,3,6,11,12; BD-D01-FN-04 | What exactly defines a Manager's "managed employees/requests" set? The approved matrix §11 suggests filtering by `employees.manager_id = current_user.employeeId`; §12 says manager assignment is through `departments.manager_employee_id` and D02 organizational hierarchy. The approved Q&A confirms only the abstract managed scope. Clarify direct reports vs descendants, department membership, employees in multiple departments, and how request scope follows its requester/assignment. | A. Direct reports only via D02 manager relationship. B. Employees in department(s) assigned through D03 manager_employee_id. C. Defined hierarchy combining D02 reporting and D03 department/subdepartment relations. Specify exact membership and request inheritance for the chosen option; other options may be supplied by the owner. | No recommendation: the choices change authorization/data exposure and the approved sources do not select one. | Blocks only calculation of manager-scoped employee/request access and related authorization checks; other D01 functions can be designed independently. | Project Owner / D02 Owner / D03 Owner (confirm accountable answerer) | Open; no human answer | Pending |
| QA-D01-22 | REQ-D01-24; RD-D01-04; AC-D01-10,11; QA-D01-08; PERM-D01-AUTH §6; BD-D01-FN-04 | For request authorization, does "Manager approves assigned requests" mean only requests explicitly assigned to that Manager, or any request owned by a managed employee? The Q&A describes assigned requests; the matrix also describes managed-only request scope. | A. Only explicitly assigned requests. B. Any request whose requester is in the Manager's managed employee set. C. Both conditions must hold. Define read, approve/reject, update and cancel scope separately if they differ. | No recommendation: approved sources do not resolve the difference. | Blocks exact Manager request read/approve/reject scope; does not change Employee self scope or Admin permission. | Project Owner / D04 Owner / D05 Owner (confirm accountable answerer) | Open; no human answer | Pending |
| QA-D01-23 | REQ-D01-11,19; QA-D01-03,11; RD UC-D01-01 A1/A4; AC-D01-02/03; BD-D01-FN-01 | The brute-force policy counts by email, and RD says an unknown email receives LOGIN_FAILED and increments `failed_login_count`; however, no Account row exists for that address and the approved account model has no separate unknown-address counter store. Should the 5-failure/15-minute lock also apply to unknown email addresses, and where/how may that counter be retained? | A. Apply counters only to existing accounts; unknown addresses are logged but do not have persistent lockout state. B. Track normalized unknown addresses separately with an approved privacy/retention design. C. Owner-specified alternative. | **Recommendation: Option A (Minimal, Safe)** — Only track failed attempts for existing accounts. Unknown emails: log LOGIN_FAILED event (audit), return generic 401, no persistent counter. Rationale: (1) No schema change needed; (2) Avoids privacy/retention concerns for unknown PII; (3) Attack surface reduction — attacker cannot enumerate valid emails via lockout side-channel; (4) Existing account brute-force protection (REQ-D01-11) remains fully effective. | Blocks exact failed-login counter behavior/storage for unknown email; valid-account login remains designable. Requires affected DD/data/security/test review. | Project Owner / Security Lead / DBA (confirm accountable answerer) | **Proposed: Option A** — Minimal safe default for Login MVP | Pending |

## Downstream impact and gate

Affected BD IDs: BD-D01-FN-01, FN-04, BD-D01-DATA-01/03, AUTH-04; traceability rows for REQ-D01-11,19,24, RD-D01-03/04/07, AC-D01-02/03/10/11/17. DD authorization/data/counter design and corresponding tests remain Pending until answers are confirmed and affected artifacts are reviewed. No change is made to approved REQ, QA, RD or Permission Matrix in this addendum.

## Review and Human Approval

| AI Review / version | Human decision | Approver | Timestamp + timezone | Evidence |
| --- | --- | --- | --- | --- |
| Pending | Pending | To be assigned | Pending | Pending |

This Q&A must be reviewed and answered/confirmed by the appropriate human owners. It is not an approval of the BD.