# Quality Gates

| Metadata | Value |
| --- | --- |
| Document ID | HRM-QUALITY-GATES |
| Version | 1.1 |
| Status | Draft — Pending Human Approval |
| Related Documents | [Workflow](context/development-workflow.md), [Review Template](templates/review-report-template.md), [Matrix](templates/traceability-matrix-template.md), [Design Context](context/design-principles.md), [BD Rules](ai/rules/phases/bd-rules.md), [BD Checklist](checklists/bd-review-checklist.md) |

This document specifies evidence/checks for existing gates; it does not alter SDLC order, approval authority, Q&A, traceability or Impact Analysis policy. Every stage requires AI Review and Human Approval for exact scope/version. NEED_HUMAN identifies required human judgment; it is not approval or permission to proceed.

## common
### Input/output and checklist
- Input includes task/scope, artifact ID, version/hash, source and required upstream approval evidence. Initial Requirement, Q&A and CR analysis may accept incomplete information for clarification.
- Output includes Document ID, Version, Status, Related Documents, scope/source, applicable template, traceability to current stage, Q&A and proportional Impact Analysis. Code uses file/symbol/build references instead of Markdown metadata per source file.
- Placeholders are for incomplete drafts/templates only. Unknowns blocking the next stage FAIL. N/A needs a reason; downstream artifacts not yet created remain Pending and do not fail an earlier gate.
- Review upstream coverage, missing requirements, inconsistency, incorrect logic, readiness, ownership/dependencies, verifiability, privacy/security, traceability, evidence and approval.
- No inferred business rules, secrets or real employee data; schema changes use Flyway. No unauthorized approved-baseline edits or commit/push/merge/deploy.

## requirement
| Input | Output | Review checklist / exit |
| --- | --- | --- |
| Sourced stakeholder need/context | Requirement, Q&A link, coverage and AI Review | Objective/actor/scope/constraints/questions clear, no invented answer; AI Review + Human Approval before Q&A |
Template: [Requirement](templates/requirement-template.md). Skill: analyze-requirement. Early Q&A collection does not remove the Requirement → Q&A gate.

## qa
| Input | Output | Review checklist / exit |
| --- | --- | --- |
| Requirement reviewed/approved for scope; questions may be gathered early | Q&A, sourced answer/answerer, affected IDs, AI Review | No unanswered question blocks RD in scope; update evidence/impact. Review + Human Approval before RD |
Template: [Q&A](templates/qa-template.md). Skill: analyze-requirement.

## rd
| Input | Output | Review checklist / exit |
| --- | --- | --- |
| Requirement/Q&A approved | RD, AC/NFR, matrix, review-rd report | Complete use cases, rules, data/permission scope, main/exception flow and testable AC; enough for BD; no inferred requirements |
Template: [RD](templates/rd-template.md). Skills: create-rd, review-rd. PASS + Human Approval before BD.

## bd
| Input | Output | Review checklist / exit |
| --- | --- | --- |
| Approved RD, relevant approved architecture/ADR; existing target and Impact Analysis for changes | Function-driven business-first BD, traceability and review report; Q&A/Impact Analysis as needed | Evaluate every item in [BD Checklist](checklists/bd-review-checklist.md): Requirement Coverage, Business Accuracy, Business Completeness, Human Readability, Screen Design, Processing Flow, Business Rules, Exception Handling, Data Design, API Design, Authorization, Cross-section Consistency, Traceability, DD Readiness, Design Boundary, MVP Scope, Open Q&A. Check per-function fields in [BD Rules](ai/rules/phases/bd-rules.md). |
Template: [BD](templates/bd-template.md). Context: [Design Context](context/design-principles.md). Skills: create-bd → independent review-bd. FAIL stops DD; a separate fix task creates a new revision, then reviewer rechecks old/new findings. Only PASS + Human Approval of exact revision allows DD. If human judgment blocks completeness, report NEED_HUMAN and aggregate gate FAIL until answered/reviewed. N/A requires a reason; proposal is not baseline.

## dd
| Input | Output | Review checklist / exit |
| --- | --- | --- |
| Approved RD/BD and decisions | DD/OpenAPI, data/Flyway design, matrix, review-dd report | Contract/validation/authorization/error/state/transaction/concurrency/schema precise, consistent and implementable without guessing |
Template: [DD](templates/dd-template.md). Skills: create-dd, review-dd. PASS + Human Approval before Code.

## code
| Input | Output | Review checklist / exit |
| --- | --- | --- |
| Approved DD/OpenAPI/upstream; clear task | Code/migration/tests, build evidence, matrix, review-code report | Matches DD/domain/stack/policy, Flyway valid, no secrets/real data; relevant checks have actual evidence |
Templates: [Matrix](templates/traceability-matrix-template.md), [Review](templates/review-report-template.md). Skills: implement-code, review-code. Unit tests in Code are allowed. PASS + Human Approval before Test; report unavailable runner, never infer pass.

## test-case
| Input | Output | Review checklist / exit |
| --- | --- | --- |
| Code approved for Test; approved RD/AC and BD/DD/API | Test Cases, coverage, review-test-case report | Expected results from upstream independent of code; setup/cleanup/synthetic data; normal/negative/boundary/authorization; IDs/version clear |
Template: [Test Case](templates/test-case-template.md). Skills: create-test-case, review-test-case. PASS + Human Approval before execute-test; does not block unit tests in Code.

## test
| Input | Output | Review checklist / exit |
| --- | --- | --- |
| Approved Code/build and cases/plan; permitted environment/command | Run records, defects/evidence, coverage and result review | Actual command/environment/revision/exit code; never change expected results or treat skip as pass; distinguish product/environment failure |
Templates: [Test Case execution record](templates/test-case-template.md), [Review](templates/review-report-template.md). Skill: execute-test. Case result PASS/FAIL/BLOCKED/NOT RUN; aggregate review PASS/FAIL/NEED_HUMAN. Required non-PASS blocks Test/Deployment. Human Approval after review before Deployment.

## change
| Input | Output | Review checklist / exit |
| --- | --- | --- |
| Sourced CR/task, baseline/traceability; CR may be unapproved for analysis | CR proposal, Impact Analysis, affected IDs, Q&A, reapproval plan, review | Cover business/API/data/security/test/infra/docs, dependencies, compatibility, risk/recovery; do not edit baseline during analysis |
Templates: [CR](templates/change-request-template.md), [Impact Analysis](templates/impact-analysis-template.md). Skill: analyze-change-request. Every change gets proportional analysis; approved baseline change requires reviewed proposal/Human Approval before application and re-review of affected content.

## deployment-design
| Input | Output | Review checklist / exit |
| --- | --- | --- |
| Approved RD/NFR, BD/DD/ADR; sourced environment decisions | Design/runbook, matrix, readiness checklist, review report | AWS/CloudFormation/CI/CD, network/IAM/secrets, Flyway order, health/observability, backup/recovery/abort and cost assumptions explicit |
Template: [Deployment Design](templates/deployment-design-template.md). Skills: create-deployment-design, review-deployment-design. Design may precede Test approval; design PASS is not release-ready. Blocking unknown → FAIL/Q&A.

## deployment
- Input: reviewed/approved build and Code/Test, approved design/runbook and recovery plan, explicit scoped instruction and environment. Design approval does not authorize deployment.
- Output: release record, actual health/smoke/migration evidence, incident/recovery and post-run review.
- Checklist: correct artifact/version, permissions/secrets/environment, abort/recovery/owner; CI cannot bypass approval.
- Human Approval before execution and after results. Deployment Design template is not an execution mechanism.

## decision
| Severity / state | Meaning / decision |
| --- | --- |
| Critical | Data loss/exposure, privilege bypass or serious incorrect behavior; FAIL |
| Major | Missing/incorrect approved requirement, logic or contract blocks next stage; FAIL |
| Minor | Presentation/wording issue does not change meaning/block stage; state handling |
| NEED_HUMAN | Authorized human judgment/answer is required; no AI resolution. If it blocks gate, aggregate remains FAIL until answer and re-review. |
| Missing upstream/approval/evidence or blocking unknown | FAIL; identify unassessed scope, never infer PASS |

PASS requires sufficient evidence/coverage through current gate and no Critical/Major/blocking unknown. Minor may remain with impact/handling documented. NEED_HUMAN never bypasses PASS/Human Approval. Do not lower severity or invent thresholds. Empty templates cannot pass. Review report uses [template](templates/review-report-template.md): scope, upstream approval, target revision/hash, affected IDs, expected/actual evidence, severity, proposed fix, readiness. Reviewer does not edit target.

## approval
- After AI Review PASS, an actually authorized person decides Approve / Request changes / Reject; do not infer authority from HRM role names. Unknown approver means Pending and stop.
- Record approver, timestamp/timezone, artifact version/hash, scope, review link, decision and accepted Minor/conditions per SDLC Rules.
- Pending until evidence exists. PASS, CI green, silence or template approval does not approve. No next stage on FAIL/blocker.
- Scope/version change requires Impact Analysis, review and reapproval for affected content.

## failure
1. Record FAIL/findings/evidence/affected IDs, stop dependent downstream work and report blocker.
2. Assign separate fix task; reviewer does not edit target. Missing requirement → Q&A, never guess.
3. Approved baseline changes need CR/Impact Analysis and Human Approval before application. Preserve review history.
4. Create new revision, update traceability and check impacts; do not weaken gate/expected result.
5. Independently re-review old findings and new impacts against current approved upstream. Continue only after PASS + Human Approval of exact revision.
