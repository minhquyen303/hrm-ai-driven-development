# Impact Analysis — D01 Basic Design v0.2

| Metadata | Value |
| --- | --- |
| Document ID | IA-D01-BD-02 |
| Version | 1.0 |
| Status | Draft — Pending Review |
| Related Documents | [BD changelog/history](../../docs/bd/d01-auth-bd-changelog.md), [Requirement v0.2](../../docs/requirements/d01-auth-requirement.md), [Q&A v0.2](../../docs/qa/d01-auth-qa.md), [RD v0.1](../../docs/rd/d01-auth-rd.md), [Permission Matrix v0.1](../../docs/design/permission-matrix-d01.md), [Q&A addendum](../../docs/qa/d01-auth-bd-questions.md) |
| Domain / Scope | D01 Authentication & Authorization; documentation only |

## Source and baseline

Change instruction: owner requests redesign of the approved D01 BD using the function-driven format, increase version, set Pending Review, self-check and changelog. Upstream approval evidence is recorded in the metadata/review records of REQ-D01-AUTH v0.2, QA-D01-AUTH v0.2, RD-D01-AUTH v0.1 and PERM-D01-AUTH v0.1. Baseline target: BD-D01-AUTH v0.1, whose metadata says Approved; prior verified SHA256 is `52B06C15F9A7BC3023BE9F3C5CF9BF2D5A485EA0E2070C581A134B14831FF0DD`.

This instruction authorizes preparation of a new draft revision, not approval of its contents or the new design standards. During preparation, an attempted v0.1 copy was made after the canonical file had begun changing; it was identified, removed, and is not represented as an archive. Record the v0.1 approval/hash in the changelog; its original content is not retained as a separate file. Do not edit Requirement, approved Q&A, RD, Permission Matrix, DD or source.

## Impact matrix

| Area / affected IDs | Finding / impact | Treatment in v0.2 |
| --- | --- | --- |
| BD identifiers / all functions | v0.1 reuses BD-D01-01…07 for inconsistent concerns and lacks stable per-function mapping. | Replace with consistent local `BD-D01-FN-01…07`, screen/data/event/interface IDs; map to existing upstream IDs. |
| Screens / REQ-D01-01,05,06 | v0.1 lacks screen items/events/wireframes. | Describe only login screen elements supported by approved requirements. Mark other screen designs N/A where UI behavior/layout is not specified; no invented UX. |
| Account↔Employee / REQ-D01-18…21, QA-D01-10,12,13 | v0.1 places `employee_id` on accounts, duplicating/conflicting with approved D02 `employees.account_id` FK. | Use one optional 1:1 relationship with FK owned by D02; `/api/me.employeeId` is resolved through that link. No physical schema detail. |
| Manager data scope / REQ-D01-24, RD-D01-04, PERM-D01-AUTH §§11–12 | Matrix says `employees.manager_id` filtering and also points to D03 department manager relationship/organizational hierarchy. Exact membership/traversal is not resolved. | Add QA-D01-21/22; retain abstract approved “managed” access, mark exact scope calculation blocked; do not select a strategy. |
| D02/D03 boundaries / REQ-D01-20,21 | v0.1 makes D01 read/join domain tables and muddles data ownership/dependency order. | D02 owns employee-account link; D03 owns department-manager link; D01 owns neither. Cross-domain read interface/query mechanism remains a design proposal for DD/ADR, subject to architecture review. |
| Audit / REQ-D01-13, RD-D01-10, QA-D01-05 | v0.1 invents PostgreSQL `audit_logs` table/retention job contrary to approved application-log requirement. | Retain approved application log events/retention; remove database table/cleanup mechanism from BD. Details of log fields beyond approved content remain out of scope. |
| Authorization / PERM-D01-AUTH v0.1 | Matrix is source; v0.1 only references it and adds controller/service/repository implementation layers. | Add readable resource/action/role summary and abstract backend enforcement; no controller/class/annotation/query design. Preserve Matrix decisions and note provisional endpoints are not contracts. |
| Traceability / all REQ, Q&A, RD, AC, NFR | Old mapping skips many links and mixes technical details. | Add per-function mapping covering all approved REQ-D01-01…27, QA-D01-01…20, RD-D01-01…12, AC-D01-01…23 and NFR-D01-01…07; DD/API/Code/Test remain Pending. |
| API/security/NFR | JWT/password/lockout/HTTPS/CORS/CSP are approved constraints; implementation choice must stay in DD. | State approved behavior in business-readable summary and trace IDs; omit libraries, annotations, claims internals, SQL, transaction and response schema detail except approved interface outcomes. |
| Login counter / REQ-D01-11,19; QA-D01-03,11; RD UC-D01-01 A1 | Unknown email has no Account row for the approved counter fields; tracking/storage policy is unresolved. | Add QA-D01-23; do not assume persistence or new schema. |
| Runtime/schema/security/infra | Documentation-only change. | No runtime/API/schema/source/test/deployment change. No secrets or real employee data. |

## Risks, review and reapproval

Open questions QA-D01-21/22 block exact Manager employee/request scope; QA-D01-23 blocks unknown-email lockout persistence. Other login/current-user/logout/demo/security design can proceed independently. Record them in the Q&A addendum and stop only dependent scope. New BD status remains Pending Review; this creator self-check is not independent review. Human Approval is Pending. Review v0.2 against approved upstream and this impact record; only after PASS and separate Human Approval may downstream DD begin.

## Approval record

| Change scope | Human decision | Evidence |
| --- | --- | --- |
| Prepare BD-D01-AUTH v0.2 draft, Q&A addendum and changelog | Authorized by the current owner instruction; BD content approval Pending | Conversation instruction; no approval of generated BD recorded |
