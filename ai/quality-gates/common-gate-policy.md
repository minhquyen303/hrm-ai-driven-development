# Common Gate Policy

| Metadata | Value |
| --- | --- |
| Document ID | HRM-COMMON-GATE-POLICY |
| Version | 1.0 |
| Status | **Approved — Human Approved 2026-12-07** |
| Effective Date | 2026-12-07 |
| Related Documents | [Quality Gates README](README.md), [Review Rules](ai/rules/global/review-rules.md), [Change Management Rules](ai/rules/global/change-management-rules.md), [AI Governance Rules](ai/rules/global/ai-governance-rules.md) |
| Human Approval | minhquyen3031994 at 2026-12-07 UTC+7 (per Independent Review REVIEW-QUALITY-GATES-INDEPENDENT-2026-12-07) |

---

## 1. Objective

Define the common policy, terminology, decision framework, and exception handling that applies to **all Quality Gates** in the HRM AI-Driven Development lifecycle. This policy ensures consistency, traceability, and auditability across every phase gate.

---

## 2. Scope

Applies to all **12 Phase Gates** (QG-00 through QG-11):
- QG-00: Project Readiness Gate
- QG-01: Requirement Gate
- QG-02: Q&A Gate
- QG-03: RD Approval Gate
- QG-04: BD Approval Gate
- QG-05: DD Approval Gate
- QG-06: Code Approval Gate
- QG-07: Test Case Gate
- QG-08: Test Result Gate
- QG-09: Deployment Readiness Gate
- QG-10: Release Acceptance Gate
- QG-11: Change Request Gate (comprises **Gate A** and **Gate B** — both must PASS)

> **Note**: The Common Gate Policy is a separate policy document (not a Gate ID). Supporting documents include: README.md (Index), integration-mapping.md, scenario-validation-report.md, creation-report.md.

---

## 3. Key Definitions

| Term | Definition |
| --- | --- |
| **AI Review PASS** | AI reviewer confirms the artifact meets all review checklist criteria with no Critical or Major findings. AI Review PASS does **not** equal Human Approval or Gate PASS. |
| **Human Approval** | An authorized human explicitly decides **Approve / Request Changes / Reject** for the exact artifact version/hash. Recorded with approver, timestamp, scope, review link, decision, and accepted conditions. |
| **Gate PASS** | All **Mandatory Conditions** (Entry Conditions, Required Inputs, Mandatory Criteria, Evidence, Blocking Conditions resolved) are satisfied. Requires both AI Review PASS **and** Human Approval. |
| **FAIL** | One or more Mandatory Criteria not met, Critical/Major finding exists, or blocking unknown/unassessed scope. Gate cannot proceed. |
| **BLOCKED** | Prerequisite missing (upstream approval, evidence, decision, or required artifact). Not a quality judgment — a dependency issue. |
| **N/A** | Criterion does not apply to current scope **and** a valid, documented reason is provided. N/A never masks a missing mandatory item. |
| **NEED_HUMAN** | Authorized human judgment/answer required; AI cannot resolve. If it blocks the gate, aggregate remains FAIL until answered and re-reviewed. |

---

## 4. Decision Rules

| Decision | Conditions |
| --- | --- |
| **PASS** | ✅ All Mandatory Criteria met + ✅ AI Review PASS + ✅ Human Approval + ✅ No Critical/Major/Blocking Unknown |
| **FAIL** | ❌ Any Mandatory Criteria not met OR ❌ Critical finding OR ❌ Major finding (mandatory criteria) unresolved OR ❌ Blocking unknown/unassessed scope OR ❌ AI Review not PASS OR ❌ Human Approval not obtained |
| **BLOCKED** | ⏸ Upstream approval missing OR ⏸ Required evidence/artifact missing OR ⏸ Required human decision pending |
| **N/A** | Criterion genuinely not applicable + documented reason + does not hide a mandatory gap |

### Finding Severity & Gate Impact

| Severity | Gate Impact | Human Acceptance |
|---|---|---|
| **CRITICAL** | Immediate FAIL — gate cannot PASS | **Never** — must be fixed |
| **MAJOR** (mandatory criteria) | FAIL — gate cannot PASS unless formal exception | **Only via Formal Exception Record** (see §10.1) |
| **MAJOR** (non-mandatory) | FAIL — gate cannot PASS unless accepted | Human may accept with documented impact/handling |
| **MINOR** | Does not block PASS | Human may accept with documented rationale |
| **SUGGESTION** | Does not block PASS | Optional improvement |

### Decision Precedence
1. **BLOCKED** takes precedence — resolve dependencies first
2. **FAIL** — fix findings, re-review
3. **PASS** — only when all conditions satisfied
4. **N/A** — only for truly non-applicable items with reason

> **Key Principle**: Human Approval **cannot bypass mandatory criteria**. Critical findings must be fixed. Major findings on mandatory criteria require a Formal Exception Record (see §10.1). Minor findings and suggestions may be accepted with documented rationale.

---

## 5. Entry Conditions (Common to All Gates)

| # | Condition | Verification |
|---|---|---|
| EC-01 | Upstream Quality Gate(s) PASS confirmed | Check upstream Gate PASS record |
| EC-02 | Required input artifacts exist at approved versions | Verify artifact IDs, versions, hashes |
| EC-03 | Upstream Human Approvals recorded | Verify approver, timestamp, scope |
| EC-04 | Traceability matrix current for this phase | Check traceability links |
| EC-05 | No unauthorized baseline edits detected | Git status, baseline integrity check |

---

## 6. Required Inputs (Common to All Gates)

| # | Input | Description |
|---|---|---|
| IN-01 | Task/Scope definition | Clear statement of what this gate covers |
| IN-02 | Artifact ID, Version, Hash | Exact artifact under review |
| IN-03 | Source references | Upstream artifacts, requirements, decisions |
| IN-04 | Upstream approval evidence | Links to prior Gate PASS records, Human Approvals |
| IN-05 | Applicable review checklist | Phase-specific checklist |
| IN-06 | Traceability matrix (current phase) | Requirement ↔ Design ↔ Code ↔ Test links |
| IN-07 | Impact Analysis (if change) | For CR-affected gates |
| IN-08 | Review report (AI Review output) | From applicable review skill/prompt |

---

## 7. Mandatory Criteria Framework (Common)

Each gate defines its own Mandatory Criteria. Common framework:

| Category | Requirement |
|---|---|
| **Completeness** | All required sections/fields populated; no placeholders blocking next phase |
| **Accuracy** | Content matches approved upstream artifacts; no invented business rules |
| **Consistency** | No contradictions within artifact or with upstream |
| **Verifiability** | Acceptance criteria testable; evidence referenceable |
| **Traceability** | Bidirectional links to upstream/downstream artifacts |
| **Security** | No secrets, real data, unauthorized access patterns |
| **Compliance** | Follows applicable rules, templates, architecture decisions |
| **Evidence** | Actual artifacts, logs, test results — not assertions |

---

## 8. Evidence Standards

| Evidence Type | Standard |
|---|---|
| **Document** | Versioned, approved, hash-recorded |
| **Review Report** | Uses [Review Report Template](templates/review-report-template.md); includes scope, upstream approval, target revision/hash, affected IDs, expected/actual evidence, severity, proposed fix, readiness |
| **Test Result** | Actual command, environment, revision, exit code; never change expected results; skip ≠ pass |
| **Build/Lint/TypeCheck** | Actual tool output, not summary |
| **Deployment** | Artifact/version, health checks, migration logs, smoke test results |
| **Human Approval** | Approver name, timestamp (with timezone), artifact version/hash, scope, review link, decision, accepted conditions |

**Empty templates cannot pass.** Placeholders blocking next phase = FAIL.

---

## 9. Blocking Conditions (Common)

| Condition | Gate Decision |
|---|---|
| Upstream Gate not PASS | BLOCKED |
| Required input artifact missing or not approved | BLOCKED |
| Critical finding unresolved | FAIL |
| Major finding unresolved | FAIL |
| Blocking unknown / unassessed scope | FAIL |
| NEED_HUMAN blocking gate | FAIL (until resolved) |
| AI Review not completed or not PASS | FAIL |
| Human Approval not obtained | FAIL |
| Traceability broken | FAIL |
| Unauthorized baseline edit detected | FAIL |

---

## 10. Exception Handling

### 10.1 Formal Exception Record (Required for Major Findings on Mandatory Criteria)

When a Major finding on a mandatory criterion cannot be fixed but the Human determines the gate should PASS, a **Formal Exception Record** must be created and attached to the Gate Review Record. The Exception Record must contain:

| Field | Required |
|---|---|
| Exception ID | EXC-YYYYMMDD-NNN |
| Gate ID & Criterion ID | e.g., QG-04 MC-04-09 |
| Finding Summary | What the Major finding is |
| Business Justification | Why fix is deferred/not feasible |
| Risk Assessment | Likelihood × Impact if exception granted |
| Mitigation Plan | Compensating controls, monitoring, timeline |
| Owner | Role + name responsible for resolution |
| Approval Evidence | Approver, timestamp, review link, decision |
| Expiry / Review Date | When exception must be re-evaluated |

> **Rule**: Without a Formal Exception Record, Major findings on mandatory criteria = FAIL. Human Approval alone is insufficient.

### 10.2 Standard Exception Handling

| Exception Type | Handling |
|---|---|
| **Minor Finding Accepted** | Human explicitly accepts Minor with documented impact/handling; Gate can PASS if no Critical/Major |
| **Major Finding Accepted (non-mandatory)** | Human accepts with documented rationale; Gate can PASS if no Critical/Major on mandatory criteria |
| **NEED_HUMAN** | Record question, escalate to authorized human; gate stays FAIL/BLOCKED until answered + re-review |
| **Scope Change** | Requires new CR, Impact Analysis, review, and re-approval of affected content |
| **Emergency Fix** | Still requires CR + proportional Impact Analysis + Human Approval before application; expedited review allowed but no steps skipped |
| **Tool/Environment Failure** | Document as BLOCKED; resolve environment, re-run; do not infer PASS |

---

## 11. Human Approval Requirements

| Requirement | Detail |
|---|---|
| **Authorized Approver** | Must be actually authorized for this artifact/scope; HRM role name ≠ approval authority |
| **Explicit Decision** | Approve / Request Changes / Reject — no implicit approval |
| **Record Keeping** | Approver, timestamp/timezone, artifact version/hash, scope, review link, decision, accepted Minor/conditions |
| **Pending = Stop** | Unknown approver or missing record = Pending = cannot proceed |
| **No Auto-Approval** | CI green, silence, template approval, AI Review PASS alone never constitute Human Approval |

---

## 12. Exit Conditions (Common)

| # | Condition |
|---|---|
| EX-01 | Gate Decision = PASS recorded |
| EX-02 | Human Approval recorded with all required fields |
| EX-03 | Review report archived with findings and evidence |
| EX-04 | Traceability matrix updated for this phase |
| EX-05 | Downstream gate Entry Conditions satisfiable |
| EX-06 | No Critical/Major/Blocking Unknown outstanding |

---

## 13. Next Phase Authorization

| Gate PASS | Authorizes Next Phase |
|---|---|
| QG-00 Project Readiness | Phase 1: Requirement Analysis |
| QG-01 Requirement | Phase 2: Q&A Collection |
| QG-02 Q&A | Phase 3: RD Creation |
| QG-03 RD Approval | Phase 4: BD Creation |
| QG-04 BD Approval | Phase 5: DD Creation |
| QG-05 DD Approval | Phase 6: Code Implementation |
| QG-06 Code Approval | Phase 7: Test Case Creation |
| QG-07 Test Case | Phase 8: Test Execution |
| QG-08 Test Result | Phase 9: Deployment Readiness |
| QG-09 Deployment Readiness | Phase 10: Deployment Execution |
| QG-10 Release Acceptance | Phase 11: Production Release / Operations |
| QG-11 Change Request (Gate B) | Updated baseline for affected phases |

---

## 14. Traceability Requirements

Each gate must maintain traceability to:
- **Rules**: Applicable global and phase-specific rules (Rule IDs)
- **Skills**: SDLC Skills used in this phase (Skill names)
- **Prompts**: Creation/Review prompts used (Prompt IDs)
- **Checklists**: Review checklist applied (Checklist IDs)
- **Templates**: Templates used for artifact creation (Template IDs)
- **Upstream Gates**: Prior Gate PASS records
- **Downstream Gates**: Next Gate Entry Conditions
- **Artifacts**: Input/Output artifact IDs, versions, hashes

---

## 15. Review Record Template

Each gate review must produce a record containing:

| Field | Description |
|---|---|
| Gate ID | e.g., QG-04 |
| Artifact ID | e.g., HRM-BD-D02-v1.0 |
| Artifact Version/Hash | Exact version under review |
| Review Date | ISO 8601 with timezone |
| Reviewer (AI) | AI reviewer identifier |
| Review Checklist | Checklist ID and version used |
| Findings | List: ID, Severity, Summary, Evidence, Proposed Fix |
| AI Review Decision | PASS / FAIL |
| Human Approver | Name and role |
| Human Decision | Approve / Request Changes / Reject |
| Human Decision Date | ISO 8601 with timezone |
| Gate Decision | PASS / FAIL / BLOCKED |
| Accepted Minors | List of Minor findings accepted with handling |
| Next Gate | Authorized next phase |

---

## 16. Environment Applicability

Quality Gates apply differently based on deployment target environment. Gates must specify which criteria are environment-dependent.

| Environment | Applicable Gates | Notes |
|---|---|---|
| **Local Development** | QG-01 to QG-08 (Code, Test) | AWS-specific criteria (Secrets Manager, RDS, CloudFormation) = N/A with rationale |
| **CI Pipeline** | QG-06, QG-07, QG-08 | Build, lint, type-check, unit/integration tests mandatory |
| **Staging** | QG-09 (Deployment Readiness) | Full infrastructure criteria apply; smoke tests mandatory |
| **Production** | QG-09, QG-10 (Release) | All criteria apply; rollback drill, RPO/RTO verification mandatory |

> **Rule**: Criteria marked N/A for environment must have documented rationale in the Gate Review Record. Security, Data Integrity, Backup/Recovery requirements that are genuinely needed (not environment-specific) cannot be N/A'd.

---

## 17. Artifact Applicability & N/A Handling

Criteria that do not apply to a specific artifact scope may be marked **N/A** only when:

| N/A Condition | Required Evidence |
|---|---|
| Function has no UI | "No UI for this function" + BD Category 5 N/A with reason |
| Function has no API | "No external API for this function" + BD Category 10 N/A with reason |
| No database change | "Read-only cross-ref entity, no migration needed" + DD-25/30 N/A with reason |
| No deployment | "Documentation-only change, no deployment evidence required" + QG-09 N/A with reason |
| Non-functional change (docs only) | "No REQ/AC in scope, no Test Case needed" + TC-03/04 N/A with reason |

> **Rule**: N/A must have **rationale + evidence** in the Gate Review Record. N/A never masks a missing mandatory item. Invalid N/A = FAIL.

---

## 18. Architecture & Security References (No Hardcoding)

Quality Gates **verify compliance** with approved technical standards — they do **not** define or duplicate them.

| Technical Standard | Authoritative Source | Gate Verification |
|---|---|---|
| JWT Algorithm (HS256), Token Lifetime (30min) | `ai/rules/global/security-rules.md` | QG-06 MC-06-10, QG-05 MC-05-10 |
| BCrypt Cost (12) | `ai/rules/global/security-rules.md` | QG-06 MC-06-10 |
| Database Naming (snake_case, d01_ prefix) | `ai/rules/global/database-rules.md` | QG-05 MC-05-06, QG-06 MC-06-03 |
| AWS Services (ECS Fargate, RDS, ALB, etc.) | `ai/templates/deployment-design-template.md` + ADR | QG-09 MC-09-04, MC-09-05 |
| RBAC + Data Scope (Admin/Manager/Employee) | `ai/rules/global/security-rules.md` | QG-05 MC-05-09, QG-06 MC-06-10 |

> **Rule**: If a technical standard changes, update the authoritative source (Rules/Template/ADR). Quality Gates automatically enforce the new standard via their checklist references. No gate file edits required for standard updates.

---

## 19. Human Approver Role Mapping

HRM project may have a single Human Project Owner fulfilling multiple roles. This is permitted under the following conditions:

| Condition | Requirement |
|---|---|
| **Single Human, Multiple Roles** | Allowed if Human has demonstrated competency for each role |
| **Role Separation in Records** | Each approval record must specify **which role** the Human is acting as (e.g., "Approver: minhquyen3031994 as Architecture Lead") |
| **AI Review Independence** | AI Reviewer (this agent) remains independent — Human Approval does not substitute for AI Review |
| **Conflict of Interest** | If Human is also the artifact Author, a second Human or escalated approval is required for that gate |

> **Rule**: Role separation is maintained in **approval records**, not by requiring multiple Humans. AI Review independence is preserved.

---

## 20. Referenced Artifact Versions (Centralized Management)

To avoid hardcoding artifact versions in every Quality Gate, referenced versions are managed centrally:

| Mechanism | Location | Purpose |
|---|---|---|
| **Integration Mapping** | `ai/quality-gates/integration-mapping.md` | Maps Gate ↔ Artifact ↔ Version at baseline approval time |
| **Baseline Registry** | `docs/baseline/registry.md` (to be created) | Single source of truth for all approved artifact versions/hashes |
| **Gate Review Record** | Per-gate §14/§15 | Records exact artifact version/hash under review for that gate evaluation |

> **Rule**: Quality Gates reference artifact IDs and versions **in their Review Records only**. The Integration Mapping and Baseline Registry provide the authoritative version mapping. Gates do not maintain version tables internally.

---

## 21. Lightweight Automated Validation (Optional)

For ongoing maintenance, the following simple validations can be scripted (no complex framework required):

| Check | Tool/Method | Frequency |
|---|---|---|
| File existence (all 17 Quality Gate docs) | `ls ai/quality-gates/*.md` | Pre-commit / CI |
| Broken internal references | `grep -r "\[.*\](.*\.md)" ai/quality-gates/ \| check target exists` | Pre-commit / CI |
| Duplicate Criterion IDs | `grep -h "^| MC-" ai/quality-gates/*.md \| sort \| uniq -d` | Pre-commit / CI |
| Missing mandatory metadata (Document ID, Version, Status, Gate ID) | `grep -L "Document ID\|Version\|Status\|Gate ID" ai/quality-gates/*.md` | Pre-commit / CI |
| Gate dependency cycles | Custom script on Integration Mapping §5 | On Mapping change |
| Version/approval mismatches | Cross-check Gate Review Records vs Baseline Registry | Pre-deployment |

> **Rule**: Automation is **optional and lightweight**. It supplements, not replaces, Human Review. No framework if cost > benefit.

---

## 22. Version History

| Version | Date | Author | Changes |
|---|---|---|---|
| 1.0 | 2026-12-07 | AI Assistant | Initial creation per approved Quality Gate Creation Plan |
| 1.1 | 2026-12-07 | AI Assistant | Remediation per Human Decisions: Gate count fix, QG-11 sub-gates, Condition ID fix, Phase 0 label, Major Finding policy, Formal Exception Record, Environment/Artifact applicability, Architecture references, Human multi-role, Centralized versions, Lightweight validation |

---

## 23. Approval

| Role | Name | Decision | Date |
|---|---|---|---|
| Project Owner | | Pending | |
| Architecture Lead | | Pending | |
| Quality Lead | | Pending | |

> This policy must be **Human Approved** before any Quality Gate can be evaluated.