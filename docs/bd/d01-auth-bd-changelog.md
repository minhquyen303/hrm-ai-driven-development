# Changelog — BD-D01-AUTH

| Metadata | Value |
| --- | --- |
| Document ID | BD-D01-AUTH-CHANGELOG |
| Version | 1.0 |
| Status | Draft — Pending Review |
| Related Documents | [Current BD v0.2](d01-auth-bd.md), [v0.1 approval record/hash](../../ai/reviews/d01-auth-bd-v0.2-impact.md), [Q&A addendum](../qa/d01-auth-bd-questions.md) |
| Domain / Scope | D01 — Authentication & Authorization |

## Version history

| Version | State | Summary |
| --- | --- | --- |
| 0.1 | Approved historical baseline | Project Owner approval recorded 2026-12-06 Asia/Tokyo; prior verified SHA256: `52B06C15F9A7BC3023BE9F3C5CF9BF2D5A485EA0E2070C581A134B14831FF0DD`. Original content is not retained as a separate file. |
| 0.2 | Pending Review | Reorganized around business functions and approved inputs; creator self-check only; Human Approval Pending. |

## Changes in v0.2

| Area | Change | Source / rationale |
| --- | --- | --- |
| Function IDs | Replaced ambiguous/reused `BD-D01-01…07` labels with stable `BD-D01-FN-01…07`, plus screen/event/data/API/authorization IDs. | Clarifies traceability to UC/RD/AC and avoids ID collision. |
| Business readability | Added business purpose, actors, function list, overall flows, screen list, sign-in wireframe/items/events, per-function processing/rules/exceptions/data before architecture. | New BD context/template and requested audience. Unspecified UI details remain proposals/N/A. |
| Account/employee relation | Removed duplicate `accounts.employee_id` concept. Account remains D01-owned; optional 1:1 link is D02-owned `employees.account_id` nullable/unique; `/api/me.employeeId` resolves through it. | REQ-D01-20; QA-D01-10,12; corrects v0.1 conflict. |
| Audit processing | Removed assumed PostgreSQL `audit_logs` entity/table and cleanup mechanism; records approved events through application logging with 30-day retention. | REQ-D01-13; QA-D01-05; corrects v0.1 conflict. |
| D02/D03 dependencies | Clarified domain ownership and removed selected direct joins/repository ownership. Exact scope lookup mechanism remains a DD/architecture proposal. | Architecture, REQ-D01-20/21, QA-D01-12/13. |
| Manager scope | Kept approved abstract “managed” permission but did not invent hierarchy/request membership. Added QA-D01-21 (employee membership), QA-D01-22 (assigned vs managed requests), and QA-D01-23 (unknown-email counter storage). | Conflicting/underspecified PERM §§6,11,12 and QA-D01-08/16. |
| Technical depth | Removed class/method/annotation, physical schema/column types, SQL/query, transaction and implementation prescriptions. | Restored BD/DD boundary. |
| Traceability | Added mapping for REQ-D01-01…27, QA-D01-01…20 plus QA-D01-21…23 open, RD-D01-01…12, AC-D01-01…23 and NFR-D01-01…07; downstream artifacts Pending. | Approved upstream documents and SDLC traceability rule. |
| Scope | Preserved approved roles, credential policy, token policy, brute-force rule, permissions, data scope abstraction, demo environment and out-of-scope items. | No business requirement changed. |

## Review state

Creator self-check is included in section 12 of BD v0.2. It is not an independent review or Human Approval. QA-D01-21/22/23 remain open and block final Manager scope and unknown-email counter details. No DD, source, API contract, migration or test case was created. The v0.2 status remains Pending Review.
