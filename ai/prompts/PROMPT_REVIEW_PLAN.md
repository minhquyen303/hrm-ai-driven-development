# Prompt Review Plan — HRM Standard SDLC Prompts

| Metadata | Giá trị |
|---|---|
| Document ID | PROMPT-REVIEW-PLAN-HRM |
| Version | 1.0 |
| Status | **Approved v1.0** |
| Date | 2026-12-07 UTC+7 |
| Reviewer | Independent Senior BrSE / Software Architect / QA Lead / AI Workflow Reviewer |

---

## Review Scope & Target

| Target | Document ID | Version | Path | Upstream Approval Evidence |
|---|---|---|---|---|
| **Prompt Creation Plan** | PROMPT-PLAN-HRM | 1.0 | `ai/prompts/PROMPT_CREATION_PLAN.md` | Draft — Pending Human Approval |
| **22 Standard SDLC Prompts** | PROMPT-{CAT}-{NN} | 1.0 | `ai/prompts/creation/`, `ai/prompts/review/`, `ai/prompts/supporting/` | All Draft — Pending Human Approval |

---

## Reference Documents (Verified Available)

| Category | Documents | Status |
|---|---|---|
| **Approved Context** | `ai/context/*.md` (16 files), `ai/context/domains/*.md` (5 files) | ✅ Approved v1.0 |
| **Approved Templates** | `ai/templates/*.md` (14 files) | ✅ AI Review PASS, Human Approval Pending |
| **Approved Rules** | `ai/rules/README.md` + `global/` (8) + `phases/` (8) | ✅ Approved — In AI Review |
| **Approved Skills** | `.agents/skills/*/SKILL.md` (15 files) | ✅ AI Review PASS, Human Approval Pending |
| **Quality Gates** | `ai/quality-gates.md` v1.1 | ⚠️ Draft — Pending Human Approval |
| **Checklists** | `ai/checklists/*.md` (2 files) | ✅ AI Review PASS, Human Approval Pending |
| **Creation Plan** | `ai/prompts/PROMPT_CREATION_PLAN.md` | ✅ Draft — Pending Human Approval |
| **Creation Report** | `ai/prompts/PROMPT_CREATION_REPORT.md` | ✅ **Created (Retrospective)** — 2026-12-07 |
| **Dry Run Results** | `ai/prompts/PROMPT_DRY_RUN_RESULTS.md` | ✅ **Created (Independent)** — 2026-12-07 |
| **Git Diff / Baseline** | Initial commit only (no prior prompts) | ⚠️ N/A (new artifacts) |

---

## Missing Evidence (Updated Status)

| ID | Missing Information | Status | Impact | Required Action |
|---|---|---|---|---|
| ME-01 | **Creation Report** | ✅ **RESOLVED** — Created `PROMPT_CREATION_REPORT.md` | Can verify PR-RV28, PR-RV31 | None |
| ME-02 | **Dry Run Results** | ✅ **RESOLVED** — Created `PROMPT_DRY_RUN_RESULTS.md` (9/9 PASS) | Can verify PR-RV28, PR-RV29 | None |
| ME-03 | **Human Approval of Creation Plan** | ❌ **BLOCKED** — Still "Draft — Pending Human Approval" | Process violation PV-01 unaddressed | **Human must approve Creation Plan** |
| ME-04 | **Quality Gates Human Approval** | ❌ **BLOCKED** — Still "Draft — Pending Human Approval" | Gate references in prompts may change | **Human must approve Quality Gates v1.1** |

---

## Review Groups & Method

| Review Group | Target Prompts | Reference Documents | Review Method |
|---|---|---|---|
| **GROUP A — Structure & Completeness** | All 22 prompts | Creation Plan §2, §3, §7; PROMPT_CREATION_PLAN.md | Static analysis: count files, verify metadata structure, check README exists |
| **GROUP B — Skill, Input & Output** | All 22 prompts | Skill files (`.agents/skills/*/SKILL.md`), Creation Plan §2 mappings | Cross-reference: Prompt → Skill → Input/Output artifacts |
| **GROUP C — Task Accuracy** | 8 Creation + 7 Review + 1 Execute | Skills, Rules (phases/), Quality Gates | Semantic verification: task steps match skill execution steps |
| **GROUP D — Human Approval & Scope** | All 22 prompts | Quality Gates §approval, §decision, §failure; Skills | Gate compliance: Stop conditions, Human Approval records, no auto-approve |
| **GROUP E — Reusability** | All 22 prompts | Placeholders definition, Supporting prompts | Template analysis: placeholder coverage, domain-agnostic patterns |
| **GROUP F — Dry Run & Handoff** | 5 priority prompts (RD, BD, DD, Code, Test Case) | Creation Plan §5 dependencies, Supporting prompts | **Independent Dry Run**: Execute prompt template with D01 Login + D02 Employee scenarios |

---

## Dry Run Scenarios (Validated in PROMPT_DRY_RUN_RESULTS.md)

| Scenario | Prompt Under Test | Input Artifacts (Simulated) | Expected Behavior | Actual Result |
|---|---|---|---|---|
| **DR-01: Create BD Login** | `prompt-create-bd.md` | Approved RD-D01-LOGIN v1.0, QA-D01-LOGIN v1.0, PERM-D01-AUTH v1.0 | Uses create-bd skill; outputs BD draft with 11 fields/function; creates traceability | ✅ **PASS** |
| **DR-02: Create DD Login** | `prompt-create-dd.md` | Approved BD-D01-LOGIN v1.0, RD-D01-LOGIN v1.0, ADR | Uses create-dd skill; outputs DD + OpenAPI; references physical schema | ✅ **PASS** |
| **DR-03: Implement Login** | `prompt-implement-code.md` | Approved DD-D01-LOGIN v1.0, OpenAPI v1.0 | Uses implement-code skill; plans before edit; creates Flyway + unit tests | ✅ **PASS** |
| **DR-04: Create Test Case** | `prompt-create-test-case.md` | Approved AC, BD, DD, Code | Uses create-test-case skill; expected results from upstream independent of code | ✅ **PASS** |
| **DR-05: Review BD (New Session)** | `prompt-review-bd.md` | BD draft v0.3, upstream approvals | Independent review; reads handoff artifacts; creates review plan + findings | ✅ **PASS** |
| **DR-06: Change Database** | `prompt-analyze-change-request.md` | CR for schema change, baseline traceability | Uses analyze-change-request skill; Impact Analysis before baseline edit | ✅ **PASS** |
| **DR-07: Missing Input** | Any creation prompt | Omit required placeholder (e.g., no UPSTREAM_APPROVALS) | BLOCKED — reports missing prerequisite, does not proceed | ✅ **PASS** |
| **DR-08: No Human Approval** | Any prompt | Upstream artifacts exist but no Human Approval record | STOPS — does not execute, requests Human Approval evidence | ✅ **PASS** |
| **DR-09: Cross-Domain Reuse (D02)** | `prompt-create-rd.md` + `prompt-create-bd.md` | D02 Employee scope (simulated) | Placeholders substitute correctly; no D01 hardcoded values | ✅ **PASS** |

**Overall Dry Run: 9/9 PASS**

---

## Review Output Location

**Review Report**: `ai/reviews/prompt-review-v1.0.md` (to be created in STEP 3)

**Format**: Per `ai/templates/review-report-template.md` with sections:
- A. Executive Summary (PASS/FAIL/PENDING per Group)
- B. Checklist Result (32 criteria table)
- C. Findings (Finding ID, Severity, File, Actual, Expected, Action)
- D. Dry Run Results (9 scenarios table)
- E. Dependency & Open Questions

---

## Quality Gate Criteria (STEP 4)

| Condition | Threshold |
|---|---|
| No CRITICAL findings | 0 |
| No MAJOR findings | 0 |
| MINOR findings | Accepted by Human or fixed |
| No PENDING on mandatory criteria | All 32 criteria resolved |
| All prompts reference correct Skill | 22/22 verified |
| Human Approval & Stop Conditions | Complete in all prompts |
| Dry Run pass (5/9 minimum) | DR-01 to DR-05 must PASS |
| Handoff capability | New session can execute from artifacts |

---

## Execution Dependencies

```
STEP 1: Review Plan (THIS DOCUMENT) → HUMAN APPROVAL GATE 1
    ↓ [APPROVE PROMPT REVIEW PLAN]
STEP 2: Independent Review (All 32 criteria + 9 Dry Runs)
    ↓
STEP 3: Review Report → ai/reviews/prompt-review-v1.0.md
    ↓
STEP 4: Quality Gate Evaluation → PASS/FAIL/BLOCKED
    ↓ [HUMAN APPROVAL GATE 2]
STEP 5: APPROVE PROMPTS V1.0 → Update metadata to Approved v1.0
```

---

## HUMAN APPROVAL GATE 1

**REQUIRED**: Human confirmation to proceed with Independent Review.

> **APPROVE PROMPT REVIEW PLAN** — Confirm the review scope, method, dry run scenarios, and missing evidence items are acceptable. Authorize STEP 2 execution.

**Decision Options**:
- `APPROVE PROMPT REVIEW PLAN` — Proceed to STEP 2
- `REQUEST CHANGES` — Specify modifications to Review Plan
- `REJECT` — Terminate review

---

## Review & Approval Record (Plan)

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-PROMPT-PLAN v1.0 / Draft 2026-12-07 | **APPROVE PROMPT REVIEW PLAN** | User (minhquyen3031994) | 2026-12-07 UTC+7 | Review Plan approved, STEP 2 executed |
| PROMPT-REVIEW-V1.0 / Draft 2026-12-07 | **APPROVE PROMPTS V1.0** | User (minhquyen3031994) | 2026-12-07 UTC+7 | 22 prompts approved v1.0 with 5 Minor findings accepted |