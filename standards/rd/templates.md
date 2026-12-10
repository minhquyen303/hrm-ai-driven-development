# HRM - RD Templates

| Metadata | Value |
| --- | --- |
| Document ID | HRM-RD-TEMPLATES |
| Version | 1.0 |
| Status | Approved — Baseline |
| Source | User task S4.2, 2026-12-10 Asia/Tokyo; references below |
| Related Documents | [RD Standard](rd-standard.md), [Analysis Templates](../analysis/templates.md), [Existing RD Template](../../ai/templates/rd-template.md), [CLAUDE.md](../../CLAUDE.md), [Document Standard](../../shared/document-standard.md), [Review Standard](../../shared/review-standard.md) |
| Domain | HRM SDLC Support - RD |
| Owner | Project Owner; creator: Codex |

## 1. Purpose and use

Provide an RD Input Template and an RD Output Template using CORE First and Reference Don't Duplicate. Fill only from approved sources; preserve IDs, meaning, scope and evidence. Replace placeholders with real evidence or justified N/A, never invented business decisions. Use synthetic examples only.

Input references the existing Approved Confirmed Requirements document instead of copying its requirements. Output adapts the existing RD Template to RD Standard RD-01 through RD-06. This draft does not approve populated documents or change source artifacts. Rebase relative links when copying the output into `docs/rd/`.

## 2. RD Input Template

Use this intake record with the existing [Confirmed Requirements Template, section 4](../analysis/templates.md). Do not regenerate or rename the approved Analysis artifact. Copy the following block as needed; the intake record itself starts Draft and does not replace upstream approvals.

```markdown
# RD Input - {{Title}}

| Metadata | Value |
| --- | --- |
| Document ID | {{Intake record ID under approved conventions}} |
| Version | 0.1 |
| Status | Draft |
| Source | {{Confirmed Requirements ID, exact version/revision and link}} |
| Related Documents | {{Requirement, Q&A, PERM and review/approval links}} |
| Domain / Scope | {{Assigned domain and approved scope}} |
| Owner / Updated | {{Owner / timestamp + timezone}} |

## 1. Source and Approval Register

| Source Artifact | Document ID / Link | Version / Revision | AI Review Result / Evidence | Human Decision / Approver / Timestamp + Timezone / Scope / Evidence |
| --- | --- | --- | --- | --- |
| Confirmed Requirements | {{REQ-CONFIRMED ID / link}} | {{Exact revision}} | {{PASS evidence}} | {{Approval evidence}} |
| Source Requirement | {{REQ document ID / link}} | {{Exact revision}} | {{Requirement Gate PASS evidence}} | {{Approval evidence}} |
| Q&A Log | {{QA document ID / link or justified N/A}} | {{Revision or N/A}} | {{Q&A Gate evidence or approved N/A rationale}} | {{Approval evidence or approved N/A rationale}} |
| Permission Matrix | {{PERM ID / link where applicable}} | {{Revision or justified N/A}} | {{Review evidence or N/A}} | {{Approval evidence or N/A}} |

## 2. Approved Content References

| Input Content | Exact Section / IDs / Link | Assigned RD Scope |
| --- | --- | --- |
| Domain, objective, in/out scope and exclusion reasons | {{Approved source references}} | {{Covered scope}} |
| Confirmed FR / NFR / BR / CON / DR | {{Original IDs and source sections}} | {{Covered requirement IDs}} |
| AC and authorization requirements | {{Original AC IDs, PERM and scope references}} | {{Covered behavior}} |
| Logical data, ownership, relationships and lifecycle | {{Source references}} | {{Covered concepts}} |
| Source references and traceability matrix | {{Sections / links}} | {{REQ/Q&A to RD mapping scope}} |
| Outstanding issues | {{None in assigned CORE scope, with evidence; otherwise issue IDs}} | {{Affected IDs and blocked scope}} |

## 3. Intake Decision

| Check | Result / Evidence |
| --- | --- |
| Exact upstream versions and approval scope verified | {{Verified / Missing; evidence}} |
| Requirement Gate, Q&A Gate and Confirmed Requirements approval verified | {{Verified / Missing; evidence}} |
| Required data, authorization and measurable targets available | {{Verified / Missing; evidence}} |
| No Open/Answered Q&A or outstanding CORE issue blocking assigned RD scope | {{Verified / Blocked; IDs and evidence}} |
| Intake outcome | {{READY FOR RD DRAFT / BLOCKED; reason and affected scope}} |
```

Only mark READY when the required gates are evidenced. A document named Confirmed Requirements is insufficient. Missing or contradictory decisions return to Analysis/Human via Q&A; stop dependent work. Upstream artifacts and their IDs remain unchanged.

## 3. RD Output Template

Copy the following block into `docs/rd/` under the approved naming convention. It starts Draft. N/A requires a reason; unresolved information must reference Q&A and identify blocked scope. Do not hand off to BD until review and Human Approval cover the exact RD revision.

```markdown
# Requirement Definition - {{Title}}

| Metadata | Value |
| --- | --- |
| Document ID | {{RD-D{domain}-{shortname}}} |
| Version | 0.1 |
| Status | Draft |
| Source | {{Approved Confirmed Requirements ID, revision, link and approval evidence}} |
| Related Documents | {{Requirement/Q&A/PERM, applicable standards and review links}} |
| Domain / Scope | {{Assigned domain and MVP scope}} |
| Owner / Updated | {{Owner / timestamp + timezone}} |

## 1. Overview and Sources

Business objective: {{Approved objective / source}}.

| In Scope | Out of Scope | Exclusion Reason | Source |
| --- | --- | --- | --- |
| {{Covered requirements}} | {{Excluded functionality}} | {{Approved reason}} | {{IDs / links}} |

| Source Artifact / ID | Link | Version / Revision | Review / Human Approval Evidence | Scope Applied |
| --- | --- | --- | --- | --- |
| {{Confirmed Requirements / Requirement / Q&A / PERM}} | {{Link}} | {{Exact revision}} | {{Decision, approver, timestamp/timezone, scope and evidence}} | {{RD sections / IDs}} |

| Confirmed Q&A ID | Decision | Applied RD / UC / AC IDs |
| --- | --- | --- |
| {{QA ID or N/A with reason}} | {{Confirmed answer / evidence}} | {{Affected IDs}} |

| Blocking Issue / Q&A ID | Missing or Conflicting Decision | Affected IDs / Blocked Scope | Owner / Resolution Reference |
| --- | --- | --- | --- |
| {{Issue ID or None with evidence}} | {{Description}} | {{Blocked RD / BD scope}} | {{Analysis / Human reference}} |

## 2. Use Cases

| UC ID | Containing RD ID | Name / Purpose | Actor | Trigger | Primary Outcome | Source REQ / AC IDs |
| --- | --- | --- | --- | --- | --- | --- |
| {{UC ID}} | {{RD ID}} | {{Business purpose}} | {{Actor}} | {{Trigger}} | {{Business result}} | {{Source IDs}} |

### {{UC ID}} - {{Name}}

Repeat for each UC. Reference consolidated sections for shared rules and data.

| Field | Description |
| --- | --- |
| UC ID / RD ID | {{Stable IDs}} |
| Purpose | {{Business objective}} |
| Actor / Trigger | {{Who / initiating event}} |
| Preconditions | {{Required business conditions}} |
| Main Flow | 1. {{Action and outcome}}<br>2. {{Action and outcome}} |
| Alternative Flows | A1: {{Condition, originating step, business behavior and outcome; or justified N/A}} |
| Exception Flows | E1: {{Condition, originating step, observable result and resulting business state; or justified N/A}} |
| Functional Requirements | {{Original FR / REQ IDs and behavior covered}} |
| Business Rules | {{BR IDs; section 7}} |
| Logical Data | {{Input/output concepts, ownership and relationships; section 5}} |
| Authorization | {{Resource, action, role, scope, approved PERM reference; section 6}} |
| Postconditions | {{Business state after success and applicable failure}} |
| Acceptance Criteria | {{AC IDs; section 3}} |
| Sources | {{Approved REQ / Q&A / source AC IDs and links}} |

## 3. Acceptance Criteria

| AC ID | RD / UC IDs | Source REQ / Q&A / AC IDs | Scenario / Coverage Type | Given / When / Then or Measurable Criterion |
| --- | --- | --- | --- | --- |
| {{Retained AC ID or mapped new ID}} | {{IDs}} | {{IDs / links}} | {{Happy path / business validation-boundary / exception / authorization / state transition}} | {{Confirmed conditions, action and observable outcome}} |

Coverage: {{Applicable types covered by AC IDs; N/A types with reasons}}.
Reuse source AC IDs. Do not invent targets or outcomes. If an AC must be split, retain its original mapping. Missing business decisions require Q&A.

## 4. Non-Functional Requirements

| NFR ID | RD / UC IDs | Category / Requirement | Confirmed Metric / Threshold | Verification Method | Source REQ / Q&A |
| --- | --- | --- | --- | --- | --- |
| {{NFR ID}} | {{IDs}} | {{Requirement}} | {{Approved target}} | {{Measurement / review method}} | {{IDs / links}} |

## 5. Logical Data Requirements

| Concept | Owner / Cross-domain Reference | Logical Attributes / Business Types | Relationships | Business Constraints / Lifecycle | Source IDs |
| --- | --- | --- | --- | --- | --- |
| {{Concept}} | {{Owning domain; reference use if applicable}} | {{Name, business type, required meaning}} | {{Business relationship / cardinality}} | {{Confirmed business rules}} | {{REQ / Q&A / BR}} |

No physical columns/types, lengths, indexes, SQL or implementation constraints.

## 6. Authorization and State Requirements

| RD / UC IDs | Resource / Action | Role | Data Scope | Approved PERM Reference / Source |
| --- | --- | --- | --- | --- |
| {{IDs}} | {{Business resource / action}} | {{Approved role}} | {{Approved scope}} | {{PERM revision / source IDs}} |

Reference approved default-deny and backend enforcement requirements where applicable; do not design endpoints or security configuration.

| Concept / State Values | Transition | Business Trigger / Conditions | Authorized Role / Scope | Outcome | Source IDs |
| --- | --- | --- | --- | --- | --- |
| {{Concept and allowed states or justified N/A}} | {{From -> To}} | {{Approved trigger / conditions}} | {{Permission reference}} | {{Business state / result}} | {{REQ / QA / BR / AC}} |

## 7. Business Rules

| BR ID | Condition | Required Outcome | Applies to RD / UC IDs | Source REQ / Q&A |
| --- | --- | --- | --- | --- |
| {{Retained / mapped BR ID}} | {{Approved condition}} | {{Approved business result}} | {{IDs}} | {{IDs / links}} |

## 8. Constraints and Assumptions

| ID | Statement | Type / Status | Source | Affected RD / UC / AC IDs |
| --- | --- | --- | --- | --- |
| {{ID}} | {{Confirmed constraint or explicitly unresolved assumption}} | {{Constraint / Assumption; Confirmed / Pending Q&A}} | {{Source / Q&A}} | {{IDs / blocked scope}} |

An unconfirmed assumption cannot supply expected behavior or satisfy an AC; stop its dependent scope.

## 9. Dependencies

| Dependency ID | Domain / External Party | Required Business Capability / Information | Business Impact if Unavailable | Source / Q&A | Blocked Scope |
| --- | --- | --- | --- | --- | --- |
| {{ID or justified N/A}} | {{Owner}} | {{Approved dependency at business level}} | {{Confirmed impact}} | {{IDs / links}} | {{IDs or None with evidence}} |

Do not invent interface contracts, protocols, queues or fallback designs.

## 10. Traceability Matrix

| Requirement | Q&A | RD / AC | BD | DD / API | Code / Migration | Test Case | Execution Result | Review / Approval Evidence | Coverage / Gap |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| {{Original REQ ID / link}} | {{Confirmed QA ID / justified N/A}} | {{RD / UC / AC and linked BR / NFR sections}} | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created | {{Source review/approval; RD Pending until actual decision}} | {{Covered IDs / missing IDs and blocked scope}} |

Check both directions: every applicable approved requirement is covered; every RD requirement/BR/AC/NFR traces to approved sources. Record real downstream references only when they exist.

## 11. Review and Human Approval Record

### 11.1 AI Review

| Review ID / Target Revision | Result | Findings / Evidence | Independent Reviewer / Timestamp + Timezone |
| --- | --- | --- | --- |
| Pending | Pending | Pending | Pending |

### 11.2 Human Approval

| Decision | Approver | Timestamp + Timezone | Exact Version / Scope | Evidence |
| --- | --- | --- | --- | --- |
| Pending | Pending | Pending | {{RD revision / scope}} | Pending |

Creator self-check is not Independent Review. AI PASS is not Human Approval. Blocking Q&A/gaps prevent RD approval and BD handoff. Record actual decisions only.
```

## 4. Inheritance and Impact Analysis CORE

| Existing RD Template Section | Adaptation in this Output Template |
| --- | --- |
| 1. Overview and sources | Retained; add approved Confirmed Requirements, objective and explicit in/out scope. |
| 2-5. UC, AC, NFR, logical data | Retained; add explicit RD/UC/source mapping, business authorization and observable error outcomes; omit test implementation choices and physical data details. |
| 6. API Contracts | Replaced by authorization and state requirements at business level; no API ID/endpoint/method/schema/error-code design. |
| 7-9. BR, constraints, dependencies | Retained at business level; no interface contract, protocol or implementation fallback selection. |
| 10. Traceability | Use the exact 10 column names in Shared Document Standard section 7 and RD Standard RD-04. |
| 11. Review and approval | Retained with Pending defaults and exact-revision approval evidence. |

Source statuses: RD Standard 0.1 records Independent Review PASS and Human Approval; Analysis Templates 1.0 and Shared Standards are approved baselines. Existing `ai/templates/rd-template.md` v2 remains Pending Human Approval. This adaptation does not approve or edit that source.

Impact Analysis before creation: only add `standards/rd/templates.md` under explicit S4.2 authorization. Existing files, business requirements, APIs, schema, runtime and downstream artifacts remain unchanged. Risks are design leakage and losing source evidence; mitigate through business-only fields, source mappings and Pending approval defaults. No migration or runtime regression test is needed for these Markdown templates. If rejected, revise only this draft under Human instruction. No automatic rollback or S4.3 execution.

Traceability: user S4.2 -> RD Standard RD-01-06 + Analysis Templates section 4 + existing RD Template + Shared Document/Review Standards -> templates sections 2-3 -> creator CORE self-check -> Independent Review Pending -> Human Approval Pending.

## 5. Review and Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Timestamp + Timezone | Evidence / Scope |
| --- | --- | --- | --- | --- |
| Creator CORE self-check / HRM-RD-TEMPLATES 0.1 | Pending | Pending | 2026-12-10 Asia/Tokyo | Input compatibility, business-only output, 10-column matrix, local references and Git scope; actual result reported in chat. Not Independent Review. |
| Independent Review / HRM-RD-TEMPLATES 0.1 | PASS (18/18) | Independent Reviewer | 2026-12-10 Asia/Tokyo | 18/18 PASS; 0 MUST FIX; 3 NICE TO HAVE deferred. |
| Human Approval / HRM-RD-TEMPLATES 0.1 | APPROVE | Project Owner | 2026-12-10 Asia/Tokyo | User approval message confirming Independent Review PASS; artifact standards/rd/templates.md; Version 0.1 retained. |
| Final Independent Review (S4.5) / HRM-RD-TEMPLATES 1.0 | PASS (18/18) | Independent Reviewer | 2026-12-10 Asia/Tokyo | All 4 Standard artifacts (RD Standard, Templates, Generation Prompt, Review Standard) and 1 Demo artifact (d01-auth-rd-demo) reviewed as V1.0 baseline; 0 MUST FIX. |
| Final Human Approval (S4.5) / HRM-RD-TEMPLATES 1.0 | APPROVE RD STANDARD V1.0 | Project Owner | 2026-12-10 Asia/Tokyo | User approval message "APPROVE S4 — RD STANDARD V1.0" with 5 execution requirements; covers entire S4.1–S4.5 baseline. |

S4.2 — RD TEMPLATES APPROVED.

READY FOR S4.3 — GENERATION PROMPT.

S4.5 — FINAL REVIEW & APPROVAL COMPLETE.

RD STANDARD V1.0 BASELINE ESTABLISHED.
