# HRM - RD Review Standard

| Metadata | Value |
| --- | --- |
| Document ID | HRM-RD-REVIEW |
| Version | 1.0 |
| Status | Approved — Baseline |
| Source | User task S4.4, 2026-12-10 Asia/Tokyo; source register in section 2 |
| Related Documents | [RD Standard](rd-standard.md), [RD Templates](templates.md), [RD Generation Prompt](generation-prompt.md), [Shared Review Standard](../../shared/review-standard.md), [Analysis Review Standard](../analysis/review-standard.md), [CLAUDE.md](../../CLAUDE.md) |
| Domain | HRM SDLC Support - RD Review |
| Owner | Project Owner; creator: Codex |
| Handoff | S4.1–S4.5 complete; RD Standard V1.0 baseline established |

## 1. Purpose, scope and inheritance

Provide the RD Review Prompt, CORE checklist with mandatory source mapping, report format, existing quality gate handling and targeted re-review. Apply CORE First and Reference Don't Duplicate. The review target is a business RD Draft and its exact revision, compared against approved upstream requirements and applicable standards.

Inherit the existing RD gate and the Shared Review Standard; introduce no gate, scoring threshold, severity or finding classification. Creator and independent reviewer must differ. Reviewer writes only the authorized report and never edits the target, decides missing business rules or approves an artifact.

This S4.4 task creates this Standard only. It does not run Independent Review, review a business RD, run Demo Test, create a schema or execute S4.5.

## 2. Source register and approval status

| Source | Observed approval / use |
| --- | --- |
| [CLAUDE.md](../../CLAUDE.md) | Approved S1 execution and reporting controls. |
| [RD Standard](rd-standard.md), [RD Templates](templates.md), [Generation Prompt](generation-prompt.md), each 0.1 | Each records Independent Review PASS and Human Approval; preserve exact revision and scope. Historical Draft wording does not approve generated business RD. |
| [Analysis Review Standard](../analysis/review-standard.md) 1.0 | Approved - Baseline; structure reference for prompt, mapping, report and approval. Its Analysis criteria are not new RD gates. |
| [Shared Review Standard](../../shared/review-standard.md) 1.0 | Approved - Baseline; inherits severity/results/gates/approval. Embedded Proposed/Pending notes remain visible, not silently promoted to approved source policy. |
| [RD Review Checklist](../../ai/checklists/rd-review-checklist.md) 1.0 | Approved for AI Review; checklist approval record Pending. Map all RD-01-54 below without treating it as approved baseline. |
| [RD Rules](../../ai/rules/phases/rd-rules.md) 1.0 | Approved - In AI Review; PHASE-RD-01-15 remain source references, not newly approved here. |
| [review-rd Skill](../../.agents/skills/review-rd/SKILL.md) | EXISTS - Pending Human Approval, operational status UNVERIFIED per Shared Review Standard; review/report-only workflow reference. |
| [Requirement Review Checklist](../../ai/checklists/requirement-review-checklist.md) 1.0 | Approved for AI Review; review-rd explicitly requires the whole checklist. Assess applicable upstream Requirement/Q&A criteria with evidence; do not replace them with the CORE summary. |
| [Review Report Template](../../ai/templates/review-report-template.md) | Approved - In AI Review; existing report structure referenced in section 5. |
| [Quality Gates](../../ai/quality-gates.md) | Shared Review Standard records v1.1 Draft - Pending Human Approval. Reference existing rd/common/decision/approval/failure definitions without claiming this draft approves them. |

For each actual review, verify current source versions and approval evidence. Missing evidence or an unresolved conflict affecting mandatory applicability blocks a reliable PASS; report the affected criterion for Human decision through existing governance.

## 3. RD Review Prompt

### 3.1 Reviewer instructions

```text
You are an independent RD Reviewer for HRM, different from the RD creator. Review the specified RD revision against Approved Confirmed Requirements, approved Requirement/Q&A/PERM sources, RD Standard, RD Templates and the applicable Shared Review Standard. Use the RD Generation Prompt only to verify expected creator output and evidence; do not execute it.

Verify target and upstream IDs, revisions/hashes, scope and approval evidence first. Read the CORE mapping in section 4 of standards/rd/review-standard.md and the referenced source criteria, including RD-01-54 and the whole Requirement Review Checklist required by review-rd. Record per-source-item results and evidence; grouped CORE rows must not hide unassessed mandatory items.

Compare business content in both directions, not merely headings: no lost requirements or invented behavior; correct use cases, BR, observable AC, measurable NFR, logical data/ownership, authorization/state behavior, exceptions and dependencies. Verify the exact 10-column matrix defined by approved RD Standard/Templates, real links and version consistency. Do not request BD/DD design as RD content.

Apply existing Shared Review Standard results, severity, finding priority and gate rules; do not invent thresholds or downgrade findings to obtain PASS. Explain N/A; missing mandatory evidence cannot be converted to N/A. Keep source conflicts visible and use NEED_HUMAN where a binding decision is required. Do not resolve business uncertainty yourself.

Write an evidence-based report using section 5 and the existing Review Report Template. Each finding identifies source expectation, actual content, affected ID, severity, impact, proposed correction and status. Report actual scenario/document evidence without claiming a runtime test. Never expose secrets.

Do not modify the target or upstream artifacts, auto-fix, self-approve, advance to BD, commit, push, merge or deploy. If re-reviewing, verify old findings on the new revision plus changed and dependent content, preserve history and justify scope. Stop after saving and verifying the authorized report; Human Approval remains Pending.
```

### 3.2 Review task input

```text
Review RD: {{path, Document ID, version, revision/hash, creator}}
Review scope: {{domain and assigned scope}}
Approved Confirmed Requirements: {{path, exact revision, approval evidence}}
Source Requirement / Q&A / PERM: {{paths, revisions and review/approval evidence}}
Applicable standards: {{exact versions/revisions and approval scope}}
Creator self-check / generation evidence: {{references}}
Previous review and change scope: {{report, findings, diff/Impact Analysis; or initial review}}
Authorized report path: {{ai/reviews/rd-{domain}-{revision}.md}}
Apply the RD Review Standard. Report findings and readiness; do not edit the RD.
```

## 4. CORE checklist and mandatory mapping

The source IDs below belong to the existing RD Review Checklist; they are not RD Standard rule IDs. For each mapped source item record PASS / FAIL / UNVERIFIED / NEED_HUMAN / N/A, evidence at exact revision/section/line and a reason for N/A. Read source text rather than infer compliance from this summary. CORE grouping does not remove mandatory checks; include an item-by-item appendix or linked assessment in the actual report.

| Review area / CORE question | RD checklist source IDs | RD Rules source | Approved RD Standard / Templates mapping |
| --- | --- | --- | --- |
| Input approval: exact Confirmed Requirements, REQ/Q&A/PERM scope/revision and approval evidence; no blocking Open/Answered Q&A | RD-01-02, RD-41 | PHASE-RD-01,15 | RD-01; Templates input section 2, output section 1 |
| UC identity and source integrity: unique stable IDs, containing RD and upstream mapping; preserve approved business meaning | RD-03, RD-42 | PHASE-RD-02,15 | RD-02,04; output sections 1-2 |
| UC completeness: actor, trigger, purpose, pre/postconditions, ordered main flow, separate alternative/exception behavior and all required business fields | RD-04-06, RD-43 | PHASE-RD-03,15 | RD-03; output section 2, NFR linked from section 4 |
| Business rules: all applicable BR, stable IDs, source links, condition/outcome and separation from FR | RD-07-10, RD-44 | PHASE-RD-04,15 | RD-02-03; output sections 2,7 |
| AC: unique/reused IDs, observable GWT or measurable result, source mapping and applicable happy/validation-boundary/exception/authorization/state coverage | RD-11-14, RD-45 | PHASE-RD-05,15 | RD-02-04; output section 3; justified N/A only |
| NFR: sourced requirement, measurable confirmed target and verification method; no invented threshold | RD-15-16, RD-46 | PHASE-RD-06,15 | RD-02-03; output section 4 |
| Data: logical concepts/attributes/types/constraints, relationships, ownership and cross-reference; no physical design | RD-17-20, RD-47 | PHASE-RD-07,15 | RD-03,05; output section 5 |
| Authorization: approved PERM, resource/action/role/scope, applicable default deny and backend enforcement intent; no security design | RD-21-25, RD-48 | PHASE-RD-08,15 | RD-02-03,05; output section 6 |
| Traceability: 10 named columns, backward/forward coverage, Q&A impact links, real evidence and synchronized revisions; downstream Pending when absent | RD-26-29, RD-49 | PHASE-RD-09,15 | RD-04; output section 10 |
| Boundary: no class/API schema/physical database/SQL/regex/technical error mapping/transaction/concurrency/component/security configuration design | RD-30-33, RD-50 | PHASE-RD-10,15 | RD-05; Templates output business-only fields |
| BD sufficiency: no unanswered CORE decision needed for BD; constraints/out-of-scope reasons and Q&A blocked scope explicit | RD-34-35 | PHASE-RD-11 | RD-01-03,05-06; output sections 1,8-9 |
| States: values, transitions, triggers and authorization; diagram remains recommended rather than a new mandatory artifact | RD-36-37, RD-51 | PHASE-RD-12,15 | RD-03; output section 6 |
| Errors: sourced conditions, observable user/business outcomes and resulting state; technical error contracts excluded | RD-38-39, RD-52 | PHASE-RD-13,15 | RD-03,05; output section 2; source conflict handling below |
| Cross-domain dependencies: owner, required business capability/information, impact, source/Q&A and blocked scope; no invented contract | RD-40, RD-53 | PHASE-RD-14,15 | RD-03,05; output section 9 |
| Self-check and metadata: source/ID/version/status/domain/owner, actual creator evidence and Pending approval fields | RD-41-54 | PHASE-RD-15 | RD-06; Templates metadata and output section 11 |

### 4.1 Additional mandatory source mapping

| Source | Checks to retain in actual review |
| --- | --- |
| review-rd sections 3-6; Requirement Review Checklist Parts A and B | Assess all source items: requirement completeness, scope, gap/Q&A process, no guessing, Q&A resolution and gate impact. Use approved upstream review evidence; do not rerun Analysis or invent missing answers. Explicitly document inapplicable items and any gaps. |
| Shared Review Standard section 8: PHASE-REVIEW-01-09,11-12 | Reviewer independence; evidence; finding format; existing severity; no auto-approve; re-review; report record; Human Approval; applicable checklist; no default PASS; conflict/exception handling. |
| Shared Review Standard section 8: PHASE-REVIEW-10,13 | Backward/forward/cross-reference trace, no orphan/fake links, source/matrix revision synchronization; 10 columns per its documented discrepancy resolution. |
| Shared Review Standard section 8: PHASE-REVIEW-14 | Scenario validation: Scenario ID, Input, Expected, Actual, Evidence, Result. For document review, Actual is the observed RD content at the reviewed revision, not a fabricated application run. Missing required evidence remains unresolved; do not run Demo Test without authorization. |
| Shared Review Standard sections 3,7 and 8 | Apply referenced common and traceability checklist items through the RD gate; keep evidence and source-item mapping in the report, not separate invented gates. |
| Generation Prompt steps 01-06 | Verify input validation, actual saved RD, integrity/AC/traceability self-check, handback of business gaps and stopping before review/approval. Prompt content alone is not execution evidence. |

### 4.2 Known differences and applicability

- The old checklist RD-26/49 says 11 columns while naming 10. Use the 10-column resolution already documented by Shared Review Standard and approved RD Standard/Templates; do not add a reserved column.
- RD-03 mentions a 1:1 REQ mapping while PHASE-RD-02 mentions UC/RD mapping. Verify each UC's containing RD and complete source mappings under RD Standard RD-04; do not force invented 1:1 business relationships. If a binding source decision is still needed for the target, record NEED_HUMAN instead of silently waiving it.
- RD-38/39 and PHASE-RD-13 request technical HTTP/error details conflicting with the RD business/design boundary. Verify business errors under the approved RD Standard/Templates; do not add DD design to satisfy the older wording. Record the difference and exact approved applicability evidence. Any unresolved mandatory conflict goes to Human and blocks PASS for the affected scope.
- review-rd requires the whole Requirement Review Checklist, whereas Shared Review Standard also maps the dedicated RD checklist. Keep both assessments; this CORE summary replaces neither. Checklist shorthand such as PASS -> BD never replaces Human Approval.

Do not promote Pending source criteria, invent exemptions or resolve an approval ambiguity merely because this Standard is being drafted. Follow existing conflict governance; no source files are edited here.

## 5. Review Report Format

Use the [existing Review Report Template](../../ai/templates/review-report-template.md) at the authorized `ai/reviews/rd-{domain}-{revision}.md` path. Preserve its sections; add the input evidence and source mapping needed below. Rebase copied links to the report location.

```markdown
# Review Report - RD - {{Scope}}

| Metadata | Value |
| --- | --- |
| Document ID / Version | {{Report ID / revision}} |
| Status | {{PASS / FAIL / NEED_HUMAN; no default PASS}} |
| Source / Target | {{Task; RD ID/path/version/hash; creator}} |
| Related Documents | {{Upstream exact revisions and review/approval evidence; applicable standards; prior review}} |
| Domain / Owner | {{Scope / independent reviewer}} |
| Timestamp + Timezone | {{Actual review time}} |

## 1. Checklist Coverage

| Source / Criterion ID | Result | Expected / Source Evidence | Actual RD Evidence | N/A Reason / Finding ID |
| --- | --- | --- | --- | --- |
| {{Every applicable mapped source item}} | {{Existing result value}} | {{Revision/section/link}} | {{Target revision/section/line}} | {{Reason or finding}} |

| Scenario ID | Input | Expected | Actual | Evidence | Result |
| --- | --- | --- | --- | --- | --- |
| {{Scenario}} | {{Source / conditions}} | {{Approved expected behavior}} | {{Observed RD statement}} | {{Revision/section/line}} | {{Existing result value}} |

## 2. Findings

| Finding ID | Severity | Fix Priority | Affected ID | Upstream Expected / Evidence | Actual / Evidence | Impact | Fix Proposal | Status / Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| {{RR-{domain}-{nnn}}} | {{Existing severity}} | {{Existing Shared priority; applicability noted}} | {{RD/UC/AC or missing ID}} | {{Source}} | {{Target}} | {{Gate/readiness impact}} | {{Proposal only}} | {{Actual status / owner}} |

## 3. Fixes & Open Questions

{{Old finding IDs, new revision/diff, verification evidence; outstanding Q&A and blocked scope. Preserve history.}}

## 4. Traceability Verification

{{10-column matrix reference/version; forward/backward/source coverage; missing/orphan IDs; Q&A cross-links; downstream Pending; no fabricated execution evidence.}}

## 5. Readiness Assessment

{{Mandatory criteria coverage, source applicability conflicts, unresolved Critical/Major/NEED_HUMAN or mandatory UNVERIFIED items, limits and BD blocker scope.}}

## 6. Review Conclusion

{{Existing gate result with evidence; open severity/priority counts; accepted Minor evidence; no percentage-only PASS. AI PASS does not authorize BD.}}

## 7. Sign-off

{{Independent reviewer identity and timestamp; target exact revision; report evidence.}}

| Human Decision | Stage / Scope / Version | Approver | Timestamp + Timezone | Review Link | Evidence | Accepted Minor |
| --- | --- | --- | --- | --- | --- | --- |
| Pending | {{Exact RD revision/scope}} | Pending | Pending | {{Report link}} | Pending | Pending |
```

Record real decisions only. Redact secrets and sensitive data in evidence. UNVERIFIED is a criterion result/limitation under Shared guidance, not a new Overall gate value or evidence of PASS.

## 6. Quality Gate and Human Approval

Use Shared Review Standard sections 4-6 and 9, with source approval limitations in section 2. Critical/Major findings and unmet mandatory requirements block PASS. NEED_HUMAN blocks the gate until an authorized decision; unresolved mandatory evidence cannot support Overall PASS. N/A needs a valid reason; Minor is allowable only with documented non-blocking impact and existing gate requirements satisfied. Do not relabel a mandatory violation NICE TO HAVE/DEFERRED or lower severity to pass.

No score or coverage percentage substitutes for evidence for every applicable mandatory criterion. A review report can identify a Human decision needed while recording the gate as blocked/FAIL according to Shared rules; never interpret NEED_HUMAN as permission to proceed.

Independent Review PASS completes AI Review only. BD requires Human Approval covering the exact reviewed RD revision/scope and the required upstream gates. The approval record retains the seven Shared fields: Stage/Scope/Version, Approver, Timestamp+Timezone, Decision, Review Link, Evidence and Accepted Minor. Approval does not authorize commit/push/merge/deployment or execution of the next task.

## 7. Targeted Re-review

After an independently authorized fix, record the new target revision/hash, prior review, old finding IDs, actual diff and Impact Analysis. Recheck old findings plus changed sections, affected requirements/AC, source/matrix versions and dependent mappings. Preserve old evidence and finding history; close findings only after verification. Record new issues under existing severity/priority rules.

Targeted scope requires evidence that unchanged areas and their upstream dependencies remain valid; reference their prior exact-revision assessment. If changes reach other mandatory criteria, expand re-review to those criteria; do not claim whole-RD PASS from a narrow fix check while other findings or mandatory assessments remain unresolved. Human Approval must cover the final reviewed revision, not an earlier hash.

## 8. CORE Impact Analysis and self-check scope

Before creation: add only `standards/rd/review-standard.md` under user S4.4 authorization. Reference existing RD/Analysis/Shared sources without editing them. No business, API/schema, runtime, security, Git or CI/CD change; no Demo Test or S4.5. Risks are dropped mandatory criteria, silent source conflict resolution or auto-approval; mitigate with complete source ID mapping, explicit applicability notes and Pending approval defaults. If rejected, revise only this draft under Human instruction; no automatic rollback.

Traceability: user S4.4 -> approved RD Standard/Templates/Generation Prompt + Shared Review Standard + existing RD Rules/Checklist/review-rd -> sections 3-7 -> creator CORE self-check -> Independent Review Pending -> Human Approval Pending. This is a Standard mapping, not a business RD review result.

## 9. Review and Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Timestamp + Timezone | Evidence / Scope |
| --- | --- | --- | --- | --- |
| Creator CORE self-check / HRM-RD-REVIEW 0.1 | Pending | Pending | 2026-12-10 Asia/Tokyo | Required sections, source mapping RD-01-54, local references and Git scope; actual results in chat. Not Independent Review or Demo Test. |
| Independent Review / HRM-RD-REVIEW 0.1 | PASS (22/22) | Independent Reviewer | 2026-12-10 Asia/Tokyo | 22/22 PASS; 0 MUST FIX; 2 NICE TO HAVE deferred. |
| Human Approval / HRM-RD-REVIEW 0.1 | APPROVE | Project Owner | 2026-12-10 Asia/Tokyo | User approval message confirming Independent Review PASS; artifact standards/rd/review-standard.md; Version 0.1 retained. |
| Final Independent Review (S4.5) / HRM-RD-REVIEW 1.0 | PASS (18/18) | Independent Reviewer | 2026-12-10 Asia/Tokyo | All 4 Standard artifacts (RD Standard, Templates, Generation Prompt, Review Standard) and 1 Demo artifact (d01-auth-rd-demo) reviewed as V1.0 baseline; 0 MUST FIX. |
| Final Human Approval (S4.5) / HRM-RD-REVIEW 1.0 | APPROVE RD STANDARD V1.0 | Project Owner | 2026-12-10 Asia/Tokyo | User approval message "APPROVE S4 — RD STANDARD V1.0" with 5 execution requirements; covers entire S4.1–S4.5 baseline. |

S4.4 — RD REVIEW STANDARD APPROVED.
READY FOR S4.5 — FINAL REVIEW & APPROVAL.
S4.5 — FINAL REVIEW & APPROVAL COMPLETE.
RD STANDARD V1.0 BASELINE ESTABLISHED.
