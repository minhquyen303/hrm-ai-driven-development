# HRM - RD Standard

| Metadata | Value |
| --- | --- |
| Document ID | HRM-PHASE-RD |
| Version | 1.0 |
| Status | Approved — Baseline |
| Source | User request: Phase S4.1 - Complete RD Standard, 2026-12-10 Asia/Tokyo; references in section 6 |
| Related Documents | [CLAUDE.md](../../CLAUDE.md), [Phase Standard Structure](../../shared/phase-standard-structure.md), [Analysis Standard](../analysis/analysis-standard.md) |
| Domain | HRM SDLC Support; RD for the assigned business scope |
| Owner | Project Owner; creator: Codex |
| Handoff | S4.1–S4.5 complete; RD Standard V1.0 baseline established |

## 1. Purpose and CORE scope

Combine RD Context, RD Rules and RD Skills to transform APPROVED Confirmed Requirements from the Analysis Agent into a Requirement Definition - Draft, ready for review before BD.

Apply **CORE First - Minimum Acceptable Standard - Continuous Improvement**: specify the confirmed behavior needed for the demo, retain mandatory gates, and improve only from actual findings or approved needs. Do not invent requirements or unnecessary edge cases.

This S4.1 deliverable is a draft Standard, not a business RD, RD Template or implemented Agent. It does not modify S1-S3 or Phase 0, create other Standard files, or authorize S4.2.

## 2. RD Context

| Component | Definition |
| --- | --- |
| Role | RD Agent (Requirement Agent) specifies confirmed requirements. Analysis owns clarification; BD/DD own design. |
| Objective | Produce a Human-readable, Business-first, Requirement-driven RD with verifiable acceptance criteria and preserved source meaning. |
| Input | Confirmed Requirements from the Analysis Agent with AI Review PASS and Human Approval for the exact version/scope, using [Analysis Templates section 4](../analysis/templates.md). Include approved source Requirement/Q&A, approval evidence and approved Permission Matrix where applicable. |
| Output | Requirement Definition - Draft in `docs/rd/`, containing metadata, use cases, BR, AC, NFR, logical data, authorization, scope/dependencies, traceability and Pending approval records. |
| Responsibility | Validate the input gate; organize and specify requirements; preserve source IDs and evidence; check coverage and consistency; self-check; hand over the draft with actual gaps and blockers. |
| Boundary | Do not decide business requirements, change approved meaning, create BD/DD, physical schema, API schema, code, test cases or deployment; do not self-approve or advance to BD. |

### 2.1 Input Gate and Analysis compatibility

Verify Requirement Gate, Q&A Gate, and review/approval of the Confirmed Requirements document. Evidence must identify version/revision, scope, approver, timestamp/timezone and decision. A Confirmed label or approved template does not approve its populated document. Outstanding CORE issues blocking RD prevent handoff.

| Analysis input | RD use |
| --- | --- |
| Domain / Scope, In Scope / Out of Scope | Preserve scope, exclusion reasons and confirmed constraints. |
| FR / NFR / BR / CON / DR | Map FR to use cases, NFR to measurable targets, BR to rules, CON to constraints and DR to logical data. Preserve source classification and meaning. |
| AC and Authorization Requirements | Reuse approved AC IDs and outcomes; map to RD/UC; reference approved PERM and data scope. |
| Source References, Q&A, Review & Human Approval | Preserve links, versions and evidence. Apply only Confirmed Q&A with the required gate evidence. |
| Traceability Matrix and Outstanding Issues | Extend REQ/Q&A mappings to RD/UC/AC; leave downstream Pending; confirm no CORE blocker remains. |

If specification reveals missing or conflicting information, return it to Analysis/Human through Q&A with affected IDs and blocked scope. Stop dependent work rather than fill assumptions; independently authorized work may continue.

## 3. RD Rules

RD-01 through RD-06 are proposed rules for this draft Standard. References retain their own approval status; this document grants no new approval or instruction hierarchy.

### RD-01 - Input Integrity

Validate section 2.1 before creating RD. Record source document IDs, revisions, links and approval evidence for Confirmed Requirements, Requirement/Q&A and applicable PERM. Do not treat Proposed/Open/Answered as Confirmed. S1-S3 approval does not approve business RD inputs.

References: [Analysis Standard: AN-05](../analysis/analysis-standard.md), [Requirement Context](../../ai/context/requirement-context.md), [PHASE-RD-01](../../ai/rules/phases/rd-rules.md).

### RD-02 - Requirement Integrity

Preserve approved meaning, values/thresholds, permissions, states and scope. Reorganize or clarify wording only with full source traceability. Do not invent rules, thresholds, priorities or exceptions. Separate BR from FR and distinguish confirmed constraints from assumptions. Missing decisions require Q&A; baseline changes require Impact Analysis and Human Approval through [Global Rules](../../shared/global-rules.md).

References: [Requirement Context](../../ai/context/requirement-context.md), [PHASE-RD-04,06,12](../../ai/rules/phases/rd-rules.md).

### RD-03 - Requirement Structure

Reference the [existing RD Template](../../ai/templates/rd-template.md); do not create a new template. Cover the following business content, using N/A with a reason when genuinely inapplicable:

- Overview: business objective, domain, in/out scope, sources and revision/approval evidence.
- Each UC: ID, purpose, actor/trigger, preconditions, numbered main flow, alternative/exception flows, FR/BR, logical data, authorization, postconditions, AC and source IDs.
- BR: condition and required outcome. AC: Given/When/Then or a measurable observable outcome. NFR: confirmed target and verification method.
- Logical data: concepts/attributes, relationships, ownership and business constraints. Authorization: resource/action/role/scope and approved PERM reference. Applicable states: values, transition triggers and permission requirements.
- Constraints, dependencies including cross-domain dependencies, explicit out-of-scope reasons, traceability and review/approval records.

Assess AC coverage for happy path, business validation/boundary, exception, authorization and state transition as applicable to approved scope. Record justified N/A; do not invent scenarios to meet a count. Describe error conditions and business outcomes; technical error codes, HTTP mapping and transaction design belong to design.

References: [PHASE-RD-03-08,10-15](../../ai/rules/phases/rd-rules.md), [Requirement Context](../../ai/context/requirement-context.md), [create-rd](../../.agents/skills/create-rd/SKILL.md). Source limitations are recorded in section 6.

### RD-04 - Traceability

Preserve upstream IDs; assign stable RD/UC/AC/NFR/BR IDs using [Document Standard section 2](../../shared/document-standard.md) and the approved domain conventions. Do not rename source IDs to match template examples. New IDs must be unique and mapped to sources. A document may contain multiple UCs; each UC identifies its containing RD.

Every applicable approved REQ/Q&A must map into RD; every RD statement, BR, AC and NFR must trace backward to a source. Reuse approved AC IDs; if splitting content requires new IDs, preserve the original AC mapping and approved meaning.

Use the **10-column** matrix in [Shared Document Standard section 7](../../shared/document-standard.md): Requirement, Q&A, RD / AC, BD, DD / API, Code / Migration, Test Case, Execution Result, Review / Approval Evidence, Coverage / Gap. Leave absent downstream artifacts Pending / Not created. Link UC/BR/NFR details without inventing an eleventh column or execution evidence. Check both forward coverage and backward source integrity.

### RD-05 - Scope & Boundary

RD defines required behavior and business outcomes. Keep data at logical level and authorization as approved business intent. Do not decide endpoints/methods, request/response schemas, physical database/indexes, validation regex, error code mapping, transactions/concurrency, classes/components or security configuration.

Reference only approved technical constraints from [Technical Standard](../../shared/technical-standard.md); do not create new technology decisions. Unclear ownership or required cross-domain behavior needs Q&A with blocked scope, not an invented interface or fallback.

References: [Requirement Context](../../ai/context/requirement-context.md), [PHASE-RD-07,10,11,14](../../ai/rules/phases/rd-rules.md), [Project Context](../../shared/project-context.md).

### RD-06 - Review & Handover

Workflow: validate input -> create RD Draft -> creator self-check -> Independent AI Review -> authorized fixes/re-review -> Human Approval for the exact revision/scope -> BD handoff when instructed. Creator self-check does not replace Independent Review; AI PASS does not replace Human Approval.

For business RD, use [create-rd](../../.agents/skills/create-rd/SKILL.md) self-check guidance and the existing [Requirement Review Checklist](../../ai/checklists/requirement-review-checklist.md). Independent review follows [review-rd](../../.agents/skills/review-rd/SKILL.md), [Review Standard](../../shared/review-standard.md) and [RD Gate](../../ai/quality-gates.md#rd). Reviewer reports findings without editing the target. Do not hand off to BD with missing upstream approval, blocking Q&A/CORE gaps, failed review or missing RD Human Approval. Report draft path/revision, coverage, evidence and actual blockers.

## 4. RD Skills

These are CORE capabilities, not newly installed SKILL.md files or proof of an operational Agent. Generation and review remain separate tasks; references do not authorize automatic execution of subsequent phases.

| Skill | CORE method | Required result |
| --- | --- | --- |
| Requirement Classification | Read FR/NFR/BR/CON/DR classification from Confirmed Requirements; organize by purpose and flag inconsistencies without silently changing meaning. | Organized requirements with original IDs and sources. |
| Requirement Specification | Describe actor/trigger, conditions, ordered main/alternative/exception flows and outcomes; attach applicable BR, logical data, authorization and NFR. | Business behavior sufficient for BD without detailed design. |
| Requirement Identification | Reuse source IDs; assign unique new IDs under approved conventions; preserve mappings when splitting or consolidating content. | Stable RD/UC/BR/AC/NFR IDs with retrievable sources. |
| Acceptance Criteria Definition | Reuse approved AC; express observable/measurable conditions, actions and outcomes; assess coverage under RD-03 without inventing targets or expected behavior. | Verifiable AC mapped to RD/UC and REQ/Q&A/source AC. |
| Traceability & Consistency | Compare input against RD/UC/AC/NFR/BR in both directions; check terminology, scope, thresholds, permissions and states; record gaps and leave downstream Pending. | Complete coverage without orphan content, lost requirements or unsupported additions. |

## 5. Shared Standard Compliance

| Shared source | Application |
| --- | --- |
| [Global Rules](../../shared/global-rules.md), [CLAUDE.md](../../CLAUDE.md) | Governance, execution, evidence, safety and change control; no expanded authority. |
| [Project Context](../../shared/project-context.md) | Project/domain scope and relevant context references. |
| [Technical Standard](../../shared/technical-standard.md) | Approved architecture/constraints; no implementation design in RD. |
| [Document Standard](../../shared/document-standard.md) | Metadata, naming/IDs, status/version, terminology, 10-column traceability and approval record. |
| [Review Standard](../../shared/review-standard.md) | Creator/reviewer separation, evidence, findings, gates and Human Approval. |
| [Phase Standard Structure](../../shared/phase-standard-structure.md) | Input/output gates, Context/Rules/Skills, workflow and handoff. Other components are referenced rather than created in S4.1. |

Handle source conflicts through Shared Global Rules section 6 and the environment instruction hierarchy. Do not invent a new hierarchy or relax gates.

## 6. References, source status and CORE Impact Analysis

| Source | Observed status / use |
| --- | --- |
| S1 CLAUDE.md; S2 shared/*; S3 Analysis Standard and Templates section 4 | Approved baseline; user confirms S1-S3 COMPLETED & APPROVED in the S4.1 request. |
| [Requirement Context](../../ai/context/requirement-context.md) | Reference for audience, business-first approach, boundaries and gates; unchanged. |
| [RD Rules](../../ai/rules/phases/rd-rules.md) v1.0 | Approved - In AI Review; not promoted to approved baseline by this Standard. |
| [create-rd](../../.agents/skills/create-rd/SKILL.md), [review-rd](../../.agents/skills/review-rd/SKILL.md) | EXISTS - Pending Human Approval; operational status UNVERIFIED per Shared Technical Standard. |
| [RD Template](../../ai/templates/rd-template.md) v2 | Pending Human Approval; structure reference only; neither edited nor approved here. |

Source differences remain visible: Shared Document Standard section 7 already addresses the old 11-column label using 10 named columns. RD Template includes API/error details and create-rd mentions indexes, while Requirement Context and PHASE-RD-10 exclude detailed design. RD-03-05 propose business intent/logical detail for this draft; they do not amend Phase 0 or settle an unresolved baseline conflict. Independent Review/Human Approval must confirm applicability before baseline adoption; unresolved conflicts still block dependent business work.

**Impact Analysis before draft creation:** add only `standards/rd/rd-standard.md` under user task S4.1. Reference upstream S1-S3/Phase 0 without edits. Do not execute or change BD/DD/Code/Test/Deployment artifacts. Main risks are mixing business with design or inheriting approval incorrectly; mitigate with explicit boundaries and source status. No API, schema, data, security, runtime, Git or CI/CD changes. If rejected, revise or remove only this draft under Human instruction; no automatic rollback. Keep this analysis in the single requested file instead of creating a separate artifact.

Standard traceability: user S4.1 -> Analysis Standard/Templates section 4 + Shared Standard + existing RD references -> HRM-PHASE-RD 0.1 sections 2-5 -> CORE self-check -> Independent Review Pending -> Human Approval Pending. This traces the Standard; business RD matrices follow RD-04 without fabricated business REQ/RD entries here.

## 7. Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Timestamp + Timezone | Evidence / Scope |
| --- | --- | --- | --- | --- |
| Creator CORE self-check / HRM-PHASE-RD 0.1 | Pending | Pending | 2026-12-10 Asia/Tokyo | Context, six rules, five skills, Analysis compatibility, local links and Git scope verified; actual results reported in chat. This is not Independent Review. |
| Independent Review (S4.1) / HRM-PHASE-RD 0.1 | PASS (18/18) | Independent Reviewer | 2026-12-10 Asia/Tokyo | 18/18 PASS; 0 MUST FIX; 3 NICE TO HAVE deferred. |
| Human Approval (S4.1) / HRM-PHASE-RD 0.1 | APPROVE | Project Owner | 2026-12-10 Asia/Tokyo | User approval message confirming Independent Review PASS; artifact standards/rd/rd-standard.md; Version 0.1 retained. |
| Final Independent Review (S4.5) / HRM-PHASE-RD 1.0 | PASS (18 items) | Independent Reviewer | 2026-12-10 Asia/Tokyo | S4.1–S4.5 complete; all CORE criteria PASS; 0 MUST FIX; Minor Findings deferred. |
| Human Approval (S4.5 — Final) / HRM-PHASE-RD 1.0 | APPROVE | Project Owner | 2026-12-10 Asia/Tokyo | User approval message approving S4.1–S4.5; Version bumped to 1.0 per Document Standard; RD Standard V1.0 baseline established. |

S4.1–S4.5 — RD STANDARD V1.0 APPROVED.

BASELINE ESTABLISHED — READY FOR USE.

WAITING FOR HUMAN INSTRUCTION TO MERGE.
