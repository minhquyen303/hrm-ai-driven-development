# MVP Templates

| Metadata | Value |
| --- | --- |
| Document ID | MVP-TEMPLATES |
| Version / Status | 0.1 / Proposed — inactive |
| Source | User M1.1 approval / M1.2, 2026-12-11 Asia/Tokyo |
| Domain / Owner | Login MVP support / Project Owner; creator: Codex |
| Related Documents | [Context](context.md), [Rules](rules.md), [Workflow](workflow.md), [Review](review.md) |

After activation: source templates/mandatory sections, no guessed Pilot content. Justify N/A, rebase links, preserve IDs/revisions/docs locations. No M1.2 business artifacts.

## Common envelope


```markdown
# {{Artifact title}}
| Metadata | Value |
| --- | --- |
| Document ID | {{Stable ID}} |
| Version / Status | 0.1 / Draft |
| Source | {{Source ID, revision, link, scope and approval evidence}} |
| Related Documents | {{Upstream, Q&A, applicable standards, trace and review links}} |
| Domain / Owner | {{D01 scope / accountable owner}} |

{{Artifact body from the outline/source below}}

## Review and Human Approval
| AI Review / Target Revision | Result / Findings | Human Decision | Approver | Timestamp + Timezone | Evidence / Scope / Accepted Minor |
| --- | --- | --- | --- | --- | --- |
| Pending | Pending | Pending | Pending | Pending | Pending |
```

Actual decisions/results only; scope/version/hash/review required. Changes need reapproval. State open Q&A/blocked scope.

## REQ
Use [Analysis templates](../standards/analysis/templates.md).

- Business problem/objective, actor/stakeholder, in/out scope with reasons and source.
- Requirement table: ID | FR/NFR/BR/CON/DR | statement | source/evidence | status | AC.
- Actor/trigger, pre/postconditions, main/alternative/exception flows, logical data, PERM, measurable NFR and dependencies.
- Gaps/conflicts and Q&A links; source coverage and review/approval records. Never derive business values from an example.

## Q&A
Reuse [Q&A template](../ai/templates/qa-template.md).

Table fields: QA ID | Affected IDs | Question | Reason | Options (at least two + trade-offs where meaningful) | AI Recommendation | Impact RD/BD/DD/API/Test | Answerer/Role | Human Answer | Evidence/Date | Status | Blocked Scope.
Open -> Answered -> Confirmed with Human evidence. Recommendation is not answer. Record decision impact/CR; blocking answers stop dependent work.

## RD — requirements only
Use [RD templates](../standards/rd/templates.md).

Sections: overview/sources/scope; UC; AC; NFR; logical data; authorization/business states; BR; constraints/assumptions; dependencies; Trace; review/approval.
UC: ID/purpose, actor/trigger, preconditions, numbered flows, alternatives/exceptions, FR/BR, logical I/O, permissions, postconditions, AC/sources.
AC: ID | UC/REQ/QA | Given/When/Then. NFR: ID | measurable confirmed target | verification | source.
No API/physical schema/SQL, regex/error codes, component/class, transaction or implementation design. Exact RD Human Requirement Approval before BD/DD.

## BD
Use [BD template](../ai/templates/bd-template.md) and approved BD rules; new proposals need separate approval.
Approved RD scope; function purpose/actors/trigger/I/O, screens/actions/messages, main/alternative/exception flows, BR/AC; logical data, authorization/API overview/dependencies; Trace/issues/review.
Business-first; detailed contracts/validation/errors/schema/transactions belong to DD.

## DD
Use [DD](../ai/templates/dd-template.md) and [OpenAPI](../ai/templates/openapi-template.md) templates.
Approved RD/BD; implementation units, API contracts, validation/errors, authorization, schema/Flyway/indexes, states/transactions/concurrency, frontend integration, security/config/dependencies, test implications, Trace/Q&A/review. Preserve business/architecture; unresolved design blocks Code.

## Test
Reuse [Test Case template](../ai/templates/test-case-template.md).
TC ID | AC/REQ/DD | purpose/type | preconditions | synthetic data | steps | expected result from approved source | cleanup.
Execution: TC/revision/build | command/environment | actual result | PASS/FAIL/BLOCKED/NOT RUN | evidence | defect/owner.
Cover happy/negative/boundary/authentication/authorization and FE/API/DB integration. No guessed expectations/unrun PASS. Approve reviewed cases before execution; unit tests allowed in Code.

## Trace
Use [Shared Document Standard section 7](../shared/document-standard.md): ten columns, no eleventh:

| Requirement | Q&A | RD / AC | BD | DD / API | Code / Migration | Test Case | Execution Result | Review / Approval Evidence | Coverage / Gap |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| {{ID/link}} | {{ID or justified N/A}} | {{IDs}} | Pending | Pending | Pending | Pending | NOT RUN | Pending | {{Gap/blocked scope}} |

Check both directions; downstream stays Pending until created. No orphan requirement or unapproved implementation.

## Standard review and Human Approval
MVP-TEMPLATES 0.1: Independent Review, Human Decision/Approver/Timestamp/Evidence Pending. M1: seven files; templates never approve content.
