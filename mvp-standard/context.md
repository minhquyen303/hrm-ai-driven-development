# MVP Context

| Metadata | Value |
| --- | --- |
| Document ID | MVP-CONTEXT |
| Version / Status | 0.1 / Proposed — inactive |
| Source | User: APPROVE M1.1 — EXECUTE M1.2, 2026-12-11 Asia/Tokyo |
| Domain / Owner | D01 Login MVP / Project Owner; creator: Codex |
| Related Documents | [Rules](rules.md), [Templates](templates.md), [Workflow](workflow.md), [Review](review.md) |

## Scope and activation
Single Agent supports Login MVP end-to-end; human owns business decisions/approvals. This Standard defines support, not approved Login requirements or an implemented agent. No auto-delegation or next-phase execution.

**Inactive until BOTH exact-revision Human Approval after M1 Independent Review PASS AND merge are evidenced.** M1.1 authorizes drafting seven files only. Until activation, existing governance applies via frozen [AGENTS](../AGENTS.md) and [CLAUDE](../CLAUDE.md). Missing evidence = inactive; don't infer from branch/CI/silence. Record approval scope/hash, approver, timestamp/timezone, review evidence, merged revision before using this routing.

## Stack and architecture
Reuse [technical baseline](../shared/technical-standard.md) and [stack source](../ai/context/tech-stack.md): React/TS/Vite SPA; Java 21, Spring Boot, Maven; PostgreSQL/Flyway; REST/OpenAPI 3.0; Spring Security/JWT, RBAC + Data Scope. Modular Monolith, single backend JAR, domain-owned data; cross-domain via published interfaces. Backend enforces security/business rules. Docker Compose local first; AWS/GitHub Actions only via approved design/release gates. No pending libs/config/version changes without approval.

Login capability, outcomes, lockout, session, exclusions from exact approved Requirement/Q&A/RD and security decisions. No derivation from examples. MFA/SSO/OAuth2, other HRM capabilities, real employee data outside this task unless approved via change control.

## Routing after activation
Read these five MVP files once per task; then only relevant approved sources/sections. Do not repeat unchanged context.

**Common entry (required before any task):**
1. [Shared README](../shared/README.md) §4–6 (Global vs Phase scope, Mandatory reading order, Conflict resolution)
2. [Global Rules](../shared/global-rules.md) §5 (Mandatory reading order: 10 common reads before phase rules)
3. This file `context.md` and [MVP Rules](rules.md)

After common entry, read only task-relevant sections below. Broad mandatory-read directives in Shared/Global rules (e.g., global-rules.md §5 ten-step sequence) are **referenced, not expanded** — satisfied by reading the listed MVP files and cited source sections, not re-reading full upstream hierarchy.

| Task | Reuse source (read only cited sections) |
| --- | --- |
| Common context/rules | [Shared entry](../shared/README.md) §4–6, [global rules](../shared/global-rules.md) §5; relevant `ai/context/` and `ai/rules/global/` per task |
| Analysis/Q&A | [Analysis Standard](../standards/analysis/analysis-standard.md), [templates](../standards/analysis/templates.md) |
| RD | [RD Standard](../standards/rd/rd-standard.md), [templates](../standards/rd/templates.md); **requirement content only** (no endpoint/schema/SQL/class/component/transaction/detailed security) |
| BD/DD | Relevant `ai/rules/phases/`, `ai/templates/`, `ai/checklists/`; approved architecture and RD |
| Code/Test | Coding/testing/security rules and relevant skills under `.agents/skills/` |
| Review/CI/CD | [MVP review](review.md), [Shared review](../shared/review-standard.md), relevant deployment/security/Git rules |

Read explicitly invoked/applicable skill; preserve its approval limits. Source drafts stay drafts. [Login Pilot](../pilot/d01-login/REQ-D01-AUTH-LOGIN.md) is **Draft reference only**, never approved inputs/answers/test oracles. New BD proposals don't retroactively govern existing BD. Conflicts: stop dependent work, Q&A + impact, human decision; no silent precedence.

## M1 change and impact record
CR-M1 / IA-M1 embedded under seven-file scope. Baseline: `0a69bb362ccca337df031f3b83bc9fa9a8090a5b`; request/approval: user message above; exact time unavailable. M1.1 plan approved; M1.2 pending independent review + Human Approval.

Impact: Docs/process/routing change in 5 new files + 2 instructions. Business, API, schema/data, runtime security, code/tests, infra, dependencies: no baseline change. Risks: premature activation, omitted safeguards, design leaking into RD; mitigate with frozen fallback, explicit gates, seven-file review. No migration/runtime regression. Validate links, size, gate consistency, Git scope. Rejection: authorized draft fixes/re-review; no auto rollback. Later work needs own evidence; old standards and S5 stash preserved.

## Review and Human Approval
| Target | AI Review | Human Decision | Approver / Timestamp | Evidence / Scope |
| --- | --- | --- | --- | --- |
| MVP-CONTEXT 0.1 | Pending Independent Review | Pending | Pending | M1 full seven-file review; no activation |
