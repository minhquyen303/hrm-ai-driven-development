# Impact Analysis — Basic Design Standards v1

| Metadata | Value |
| --- | --- |
| Document ID | HRM-BD-STANDARDS-IA-01 |
| Version | 1.0 |
| Status | Draft — Pending Human Approval |
| Related Documents | [AGENTS](../../AGENTS.md), [Workflow](../context/development-workflow.md), [Quality Gates](../quality-gates.md), [Existing D01 BD](../../docs/bd/d01-auth-bd.md) |

## Source and baseline

Source: user request for human-readable, business-first, function-driven BD standards. Surveyed AGENTS.md, six context documents, eight existing rules, BD/general templates, quality gates, create-bd/review-bd and change-analysis Skills, workflow and `docs/bd/d01-auth-bd.md`. Existing worktree included unrelated modified/untracked skeleton files; they are outside scope.

## Impact

| Area | Impact | Decision |
| --- | --- | --- |
| Context | Defines audience, business-first order, MVP and RD/BD/DD boundary. | New proposal; prospective application. |
| Rules | Adds function fields and no-assumption/review requirements without duplicating global gates. | New basic-design-rules.md. |
| Template | Replaces existing generic BD template with the requested 12 sections and repeatable function section. | Update existing path; no duplicate. |
| Checklist | No specialized BD checklist found in surveyed files. | Add one with 17 requested dimensions. |
| Skills/gates/workflow/AGENTS | Routes creators/reviewers and defines PASS/FAIL/NEED_HUMAN plus handoff. | Existing Skills/gate/workflow updated; no new SDLC stage or Skill trigger. |
| Existing business artifacts | User explicitly excludes existing RD/BD/DD and code. | No edits; prospective only. |
| Runtime/business/API/data/security/infra | Standards-only task. | No runtime/source/schema/API/AWS change. |

Risk: standards may be mistaken as approved content. Mitigations: Pending status, proposal labeling, exact-version Human Approval and no retroactive application. NEED_HUMAN cannot bypass SDLC gate; if blocking, aggregate remains FAIL. Verify cross-links, section/checklist coverage, routing and exclusion of business/source artifacts.

Human Approval for this standards proposal and this analysis: Pending. This record does not approve workflow or business design.
