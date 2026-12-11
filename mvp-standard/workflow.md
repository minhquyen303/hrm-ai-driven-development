# MVP Workflow

| Metadata | Value |
| --- | --- |
| Document ID | MVP-WORKFLOW |
| Version / Status | 0.1 / Proposed — inactive |
| Source | User M1.1 approval / M1.2, 2026-12-11 Asia/Tokyo |
| Domain / Owner | Login MVP support / Project Owner; creator: Codex |
| Related Documents | [Context](context.md), [Rules](rules.md), [Templates](templates.md), [Review](review.md) |

Activation follows Context: exact seven-file approval after M1 Independent Review PASS plus merge. Until then use existing governance. This workflow groups work for one agent; it does not erase phase gates or authorize an entire chain from one task.

## Input and process
For each assigned step verify source/revision, approved scope, prior review/approval, branch/worktree, applicable rules/skill/template and permitted commands/environment. Keep human decisions separate from AI recommendations. Use the smallest sufficient context; retain source IDs and approvals in Trace.

**Analysis/RD -> Requirement Approval -> BD/DD -> Design Review/Approval -> Code/Test -> Code/Test Review/Approval -> CI/CD.**

| Work / input | Process and output | Gate / handoff |
| --- | --- | --- |
| Analysis: sourced Login need | Extract REQ FR/NFR/BR/CON/DR; identify gaps; draft Q&A; consolidate only confirmed answers | Preserve Requirement review/approval before Q&A progression, Q&A review/approval before RD; early questions may be gathered without assuming answers. Use Analysis Standard. |
| RD: reviewed/approved Requirement and Q&A/Confirmed Requirements | Draft business-only RD: UC/BR/AC/NFR/logical data/permissions, Trace and open issues; self-check | RD AI Review PASS + **Human Requirement Approval** for exact version/scope before any BD/DD. Existing Requirement/Q&A approvals do not automatically approve RD. |
| BD: approved RD/architecture | Draft behavior, screens, flows, logical data, API overview, authorization and Trace | BD review PASS + Human Approval before DD. BD/DD grouping does not skip this gate. |
| DD: approved RD/BD | Draft implementable contracts/OpenAPI, data/Flyway, validation/errors, security and Trace | SDLC **Design Review** covers RD consistency, BD and DD; DD review PASS + Human Design Approval before Code. M1 review is not this review. |
| Code: approved designs/task | Implement only approved scope; unit tests, relevant build/lint and checks; update code/migration Trace | Independent Code Review PASS + Human Approval before formal Test stage. No code or dependency selection from unresolved design. |
| Test: approved Code, AC/design and environment | Draft TC/coverage from approved expectations; review/approve cases before formal execution; record actual integration/E2E/security results and defects | Review Test results; required checks PASS + Human Code/Test Approval of exact build/results before CI/CD handoff. Code approval does not approve results. |
| CI/CD: approved Code/Test/build and deployment design/runbook | Local Compose verification; permitted pipeline checks; prepare release/migration/backup/tested rollback and environment readiness | Security/manual staging/production gates retained; explicit scoped deployment instruction required. Design approval/green CI does not authorize deployment. Record smoke/monitoring/release and review results. |

Single Agent may create, implement and self-check when separately authorized. **Independent review remains by a reviewer other than creator**; stop and hand off when required. No self-approval; do not spawn reviewers automatically. Formal review only reports; fixes require a separate authorized task, then re-review.

## Output and handoff
Deliver artifact IDs/links/revisions, input/approval evidence, source-to-output Trace, actual verification, findings and blocked scope, next required reviewer/decision. Use [Review gates](review.md). Human approvals identify decision, approver, timestamp/timezone, exact scope/version/hash, review/evidence and accepted Minor/conditions.

Missing information/approval: stop dependent work, Q&A/impact and report; do not manufacture progress. Changed baseline: CR/IA + approval before editing and re-review affected scope. Test failures: preserve expected results, record defect, fix under authorization and rerun affected checks. Follow Rules execution control for tool/error/timebox blockers.

## M1.2 stop
Create five MVP files plus reduced AGENTS/CLAUDE only. Self-check all seven for content consistency, routing/activation, Requirement/Design/Code/Test/security/CI/CD gates, references/size and Git scope. Report actual evidence. **STOP — Waiting for Independent Review** of all seven files. No Login artifact, code, CI/CD, old standard or stash change; no branch switch/commit/push/merge.

## Review and Human Approval
| Target | AI Review | Human Decision | Approver / Timestamp | Evidence / Scope |
| --- | --- | --- | --- | --- |
| MVP-WORKFLOW 0.1 | Pending Independent Review | Pending | Pending | M1 seven-file review; inactive |
