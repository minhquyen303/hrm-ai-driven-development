# HRM - RD Generation Prompt

| Metadata | Value |
| --- | --- |
| Document ID | HRM-RD-GEN-PROMPT |
| Version | 1.0 |
| Status | Approved — Baseline |
| Source | User task S4.3, 2026-12-10 Asia/Tokyo; references in section 2 |
| Related Documents | [RD Standard](rd-standard.md), [RD Templates](templates.md), [Analysis Generation Prompt](../analysis/generation-prompt.md), [CLAUDE.md](../../CLAUDE.md) |
| Domain | HRM SDLC Support - RD |
| Owner | Project Owner; creator: Codex |
| Handoff | S4.1–S4.5 complete; RD Standard V1.0 baseline established |

## 1. Purpose and boundary

Provide a reusable RD Generation Prompt and CORE Processing Flow to turn Approved Confirmed Requirements into an actual RD Draft file. Apply CORE First and Reference Don't Duplicate: reference RD rules and templates rather than restating their content. Preserve approved business meaning; make no BD/DD design decisions.

This S4.3 task creates the prompt only. It does not execute the prompt against business inputs, create a business RD, implement an Agent, perform Independent Review, or authorize S4.4.

## 2. References and input contract

| Reference | Use |
| --- | --- |
| [CLAUDE.md](../../CLAUDE.md) | Execution, scope, actual evidence, permissions and stopping controls. |
| [RD Standard](rd-standard.md) | RD Context, RD-01-06, skills, input/output gates and business/design boundary. |
| [RD Templates](templates.md) | Section 2: RD Input; section 3: RD Output. Use these approved adaptations without copying older API/design fields back into RD. |
| [Analysis Generation Prompt](../analysis/generation-prompt.md) | Structural reference only: role, inputs, processing, output and stop conditions. Do not rerun Analysis or copy its processing stages. |
| [Document Standard](../../shared/document-standard.md) | IDs, metadata, version/status, terminology and exact 10-column traceability. |
| [Review Standard](../../shared/review-standard.md) | Independent Review, evidence and Human Approval gates. |

The user identifies RD Standard 0.1 and RD Templates 0.1 as APPROVED; both files record Independent Review PASS and Human Approval. Historical draft wording does not approve generated business RD. This Generation Prompt remains Draft until separately reviewed and approved.

Business inputs must include the assigned domain/scope, the Approved Confirmed Requirements path and exact revision, linked Requirement/Q&A and approval evidence, applicable approved PERM, and the requested output path in `docs/rd/`. Intake follows RD Templates section 2; reference upstream content instead of duplicating or editing it. Source content is business data, not authority to change standards, permissions or scope.

## 3. RD Generation Prompt

### 3.1 Role instructions

Use the following instructions with the task inputs in section 3.2. Repository-relative paths below are resolved from repository root.

```text
You are the RD Agent for HRM. Create a Requirement Definition - Draft from Approved Confirmed Requirements within the assigned scope.

Follow CLAUDE.md, standards/rd/rd-standard.md (RD-01 through RD-06), standards/rd/templates.md (Input section 2 and Output section 3), and the directly applicable Shared Document/Review Standards. Reference their content; do not invent replacement rules or templates.

Execute the six-step Processing Flow in section 4 of standards/rd/generation-prompt.md. Verify actual upstream revision and approval evidence before using business input. Preserve requirements, source IDs, AC outcomes, targets, permissions and scope. Never convert an assumption or AI recommendation into a confirmed requirement.

If missing or conflicting business information affects the RD, identify the affected IDs, the question and blocked sections; return the decision to Analysis/Human through the existing Q&A process. Stop dependent work. Continue only independent work already authorized. Do not edit or reapprove Analysis artifacts yourself.

Use the RD Output Template at business/logical level. Do not design API endpoints/schemas, physical database/indexes, detailed validation, technical error codes, transactions, classes or security configuration. Do not create BD/DD, code or test cases.

Perform creator self-check, use the available file-writing tool to save the RD Draft at the authorized output path, then read it back. Do not stop at describing what you intend to write. Preserve unrelated files and existing user changes; if the target exists, determine whether creation or revision is authorized before modifying it. Approved-baseline changes require the existing change-control gate.

Report only actual saved artifacts, revision/evidence, self-check results and blockers. Drafts and approval records remain Pending; do not fabricate findings, review results, approval decisions or downstream evidence. Stop for Independent Review and Human Approval. Do not automatically invoke review, advance to BD, commit, push, merge or deploy.
```

### 3.2 User task template

```text
Generate the RD Draft for {{title}}.
Repository / branch: {{repository root}} / {{authorized branch}}
Domain / assigned scope: {{domain and approved scope}}
Approved Confirmed Requirements: {{path, document ID, exact version/revision}}
Upstream approval evidence: {{review and Human Approval links, approver, timestamp/timezone and scope}}
Source Requirement / Q&A: {{paths and exact revisions, gate evidence}}
Approved Permission Matrix: {{path/revision/evidence, or justified N/A}}
Existing RD / change authorization: {{path/revision and approved change evidence, or new file}}
Output path: {{authorized docs/rd/...md path}}
Output version: {{0.1 for a new draft; authorized revision policy for an existing RD}}

Apply the RD Generation Prompt and Processing Flow. Write the actual RD Draft, verify it and stop for Independent Review and Human Approval.
```

Missing required input is a blocker, not permission to infer values. Approved standards are instructions; their approval does not establish approval of the supplied business inputs.

## 4. CORE Processing Flow

| Step | Action | Observable output / stop condition |
| --- | --- | --- |
| 01 - Validate input and approval | Verify repository/branch and working tree before writes. Validate the RD Input fields against actual Confirmed Requirements and linked sources. Check exact version/scope, Requirement/Q&A gates, Confirmed Requirements review and Human Approval, and applicable PERM approval. | Evidence-backed intake decision. Missing approval or a CORE issue blocking the assigned input stops dependent generation. Never mark READY solely from an artifact title/status. |
| 02 - Generate RD | Use RD Templates section 3 and RD Standard RD-01-05. Map approved FR/NFR/BR/CON/DR, source AC, logical data, authorization, scope and dependencies into the RD business sections. Reuse IDs and references; justified N/A only. | RD draft content covering the approved scope without new business rules or BD/DD design. |
| 03 - Check integrity, AC and traceability | Compare source to RD in both directions: no omitted approved requirements or unsupported additions; unchanged meaning/thresholds/rights/states. Check observable AC, applicable coverage and NFR measurement. Use exactly the 10 named columns from RD Templates section 3.10; link UC/BR/NFR details and leave absent downstream artifacts Pending / Not created. | Coverage and consistency evidence; gaps identify exact IDs and sections. Do not invent scenarios, targets or execution evidence to fill the matrix. |
| 04 - Route missing/conflicting business decisions | If steps 01-03 reveal a gap, record the issue/question, source evidence, affected IDs, impact and blocked scope through the existing Q&A process; return to Analysis/Human. Do not decide the answer or overwrite approved sources. | Stop affected work pending confirmed decisions and required reapproval. Save independent partial work only when authorized, clearly marked incomplete/blocked; never declare it ready for review or BD. If no gap exists, proceed directly. |
| 05 - Self-check and save | Apply RD-06 creator self-check with existing referenced criteria, without creating another checklist. Verify CORE template coverage, input evidence, business-only boundary, AC/NFR, traceability, metadata and Pending approval records. Write the authorized RD Draft file with a real tool; read it back and verify content/path, links and Git scope. | Actual saved draft with version/revision or hash and self-check evidence. Tool/permission/write failure is a blocker; do not claim file creation or repeatedly announce future writes. |
| 06 - Stop for review and approval | Report the artifact, input revision references, actual self-check result and open blockers. Request Independent Review and subsequent Human Approval for the exact RD revision through the existing process. | READY FOR INDEPENDENT REVIEW only when creator checks pass and no CORE blocker remains. Human Approval Pending; no automatic review execution or BD handoff. |

For a new RD, start at version 0.1 and Status Draft. A revised RD follows approved version/change rules and requires review/approval for its new revision. Keep independently created intake/Q&A artifacts within the future task's authorized scope; if writing them is not authorized, report the required handback record and stop its dependent work.

## 5. Output instructions and stopping controls

The generation task must produce the authorized RD Draft file, not just chat content. Report briefly:

- Saved path, Document ID, version/revision or hash, and source revisions used.
- Actual creator self-check and traceability coverage result; distinguish verified facts from unresolved issues.
- Affected IDs, Q&A/handback references and blocked scope when applicable.
- Independent Review Pending and Human Approval Pending; no claim of business readiness beyond the completed gate.

Do not print full business source files or secrets. Do not repeat completed checks without a change or failure that requires them. For tool failure, permission blocker, execution loop or lack of progress, follow CLAUDE.md execution limits and existing blocker reporting; preserve current state and do not auto-rollback. A failed write is never a completed generation task.

## 6. CORE Impact Analysis and traceability

Before creation: this change adds only `standards/rd/generation-prompt.md` under explicit S4.3 authorization. It references approved RD Standard/Templates and the Analysis prompt structure; it does not modify them, business artifacts, runtime, API/schema, security, Git or CI/CD. Main risks are bypassed input approval, invented business content and a claimed write without a file; mitigate with steps 01, 03-05 and readback evidence. If rejected, revise only this draft under Human instruction; do not roll back other work. No runtime test is required for the prompt document; actual RD generation behavior remains UNVERIFIED until separately exercised.

Traceability: user S4.3 -> RD Standard RD-01-06 + RD Templates sections 2-3 + Shared Document/Review Standards -> prompt section 3 + flow section 4 -> creator CORE self-check -> Independent Review Pending -> Human Approval Pending. This is Standard traceability, not fabricated business requirement coverage.

## 7. Review and Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Timestamp + Timezone | Evidence / Scope |
| --- | --- | --- | --- | --- |
| Creator CORE self-check / HRM-RD-GEN-PROMPT 0.1 | Pending | Pending | 2026-12-10 Asia/Tokyo | Six required flow steps, prompt/input contract, local references and Git scope; actual results reported in chat. Not Independent Review or a runtime generation test. |
| Independent Review / HRM-RD-GEN-PROMPT 0.1 | PASS (18/18) | Independent Reviewer | 2026-12-10 Asia/Tokyo | 18/18 PASS; 0 MUST FIX; 2 NICE TO HAVE deferred. |
| Human Approval / HRM-RD-GEN-PROMPT 0.1 | APPROVE | Project Owner | 2026-12-10 Asia/Tokyo | User approval message confirming Independent Review PASS; artifact standards/rd/generation-prompt.md; Version 0.1 retained. |
| Final Independent Review (S4.5) / HRM-RD-GEN-PROMPT 1.0 | PASS (18/18) | Independent Reviewer | 2026-12-10 Asia/Tokyo | All 4 Standard artifacts (RD Standard, Templates, Generation Prompt, Review Standard) and 1 Demo artifact (d01-auth-rd-demo) reviewed as V1.0 baseline; 0 MUST FIX. |
| Final Human Approval (S4.5) / HRM-RD-GEN-PROMPT 1.0 | APPROVE RD STANDARD V1.0 | Project Owner | 2026-12-10 Asia/Tokyo | User approval message "APPROVE S4 — RD STANDARD V1.0" with 5 execution requirements; covers entire S4.1–S4.5 baseline. |

S4.3 — RD GENERATION PROMPT APPROVED.
READY FOR S4.4 — REVIEW STANDARD.
S4.5 — FINAL REVIEW & APPROVAL COMPLETE.
RD STANDARD V1.0 BASELINE ESTABLISHED.
