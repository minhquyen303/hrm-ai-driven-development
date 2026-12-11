# MVP Review and Gates

| Metadata | Value |
| --- | --- |
| Document ID | MVP-REVIEW |
| Version / Status | 0.1 / Proposed — inactive |
| Source | User M1.1 approval / M1.2, 2026-12-11 Asia/Tokyo |
| Domain / Owner | Login MVP support / Project Owner; creator: Codex |
| Related Documents | [Context](context.md), [Rules](rules.md), [Templates](templates.md), [Workflow](workflow.md), [Shared Review](../shared/review-standard.md) |

Inactive until Context activation. Reuse source rules/checklists; no approval transfers from templates, Standard, Pilot or other revisions. Self-check is not Independent Review. Independent reviewer reports only; fixes and re-review are separate tasks.

## M1 Independent Review — governance deliverables
Review **all seven files**: five `mvp-standard/` files (context, rules, templates, workflow, review) and root AGENTS.md/CLAUDE.md. Identify path/revision/hash; check substance and cross-file behavior.

- Single Agent Login support; no business approval.
- Seven files consistent; valid links/statuses. Targets <=5KB/Standard, <=2KB/instruction; safeguards take priority.
- Pre-activation fallback can retrieve exact existing instructions; governance stays current until seven-file approval **and** merge. No circular routing or activation inferred from M1.1 approval.
- Requirement Approval explicitly precedes BD/DD; RD is requirements only. Preserve phase subgates, security, Code/Test and CI/CD approvals.
- Templates retain source/metadata, business/design boundaries, Q&A, test expectations, ten-column Trace and Pending defaults.
- Git diff includes only seven files; old standards/source/CI/CD/S5 stash preserved. No branch switch, commit/push/merge.
- CR-M1/IA-M1: scope/risk/compatibility/recovery/verification; plan approval is not deliverable approval.

**M1 Independent Review is not SDLC Design Review** and approves no Login requirement/design/code/test/deployment. Single Agent does not waive independent review or Human Approval.

## SDLC checklist and gates after activation
| Gate | Minimum evidence / exit |
| --- | --- |
| Requirement/Q&A | Sourced FR/NFR/BR/CON/DR, scope/actors/flows/data/auth; no guessing; confirmed Q&A evidence. Separate AI Review + Human Approval at source gates. |
| RD / Requirement Approval | Coverage and business-only UC/BR/AC/NFR/logical data/permissions, no design leakage; no blocking Q&A. RD review PASS + Human Approval of exact RD before BD/DD. |
| BD -> DD | Approved RD, business-first function/screen/flow/data/API overview/permissions consistent; no detailed implementation. BD review PASS + Human Approval before DD. |
| Design -> Code | Approved RD/BD; implementable DD/OpenAPI/schema/Flyway/validation/errors/security/state/transactions + Trace. Design Review PASS + DD Human Approval before Code. |
| Code -> Test | Approved DD matches code/migrations; relevant build/lint/unit/security evidence and Trace. Independent Code Review PASS + Human Approval before formal Test. |
| Test cases -> execution | Expected results from approved AC/design, synthetic setup/cleanup and relevant normal/negative/boundary/auth coverage. Case review PASS + Human Approval before formal execution. |
| Code/Test -> CI/CD | Actual build/revision/environment/results, integration/E2E/security and coverage; no required failed/skipped/unverified checks. Result review PASS + Human Code/Test Approval before CI/CD handoff. |
| Release/deployment | Local Compose, approved build/Code/Test/design/runbook/environment, migration/backup/tested rollback, least privilege/secrets, scans and manual approvals; explicit deployment authorization. Post-deploy smoke/monitoring/release evidence and review. |

Check Trace, source approvals and requirement/test coverage. Future stages stay Pending; justify N/A, never hide required work. Source statuses unchanged; Draft quality-gates/BD proposals are reference only.

## Findings, verdict and approval
Use [review template](../ai/templates/review-report-template.md): target/hash, scope, upstream evidence, reviewer, timestamp/timezone, assessed checks/limits.

Finding: ID | Rule | location/affected IDs | expected/actual/evidence | severity | MUST FIX/NICE TO HAVE | fix | owner/status.
Critical/Major or missing required decision/approval/evidence => FAIL. NEED_HUMAN blocks dependent gates. Minor needs impact/handling. No severity downgrade. PASS needs evidence and no MUST FIX; BLOCKED/UNVERIFIED is never required-scope PASS.

After PASS, human decides Approve/Request Changes/Reject; record versions/hashes/scope, review, decision, approver, timestamp/timezone, evidence and accepted Minor/conditions. Otherwise Pending. Changes need impact/reapproval. M1 also needs merge evidence; approval grants no Git/release permission.

## Review and Human Approval
| Target | AI Review | Human Decision | Approver / Timestamp | Evidence / Scope |
| --- | --- | --- | --- | --- |
| MVP-REVIEW 0.1 and seven-file M1 set | Pending | Pending | Pending | Self-check in chat only; no activation |
