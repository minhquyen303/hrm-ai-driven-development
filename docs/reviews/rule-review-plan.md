# Rule Review Plan — HRM SDLC Rules (11 files)

**Review ID:** REVIEW-RULES-v1.0  
**Version:** 1.0  
**Status:** Draft — Pending Human Approval Gate 1  
**Owner:** AI Independent Reviewer  
**Date:** 2026-12-06 UTC+7  

---

## 1. Target Rule Files (11 files)

| # | Rule File | Current Version/Status | Type |
|---|---|---|---|
| 1 | `ai/rules/README.md` | 1.1 / Approved — In AI Review | Entry Point |
| 2 | `ai/rules/project-rules.md` | HRM-RULES-v1 / Pending Human Approval | Global |
| 3 | `ai/rules/sdlc-rules.md` | HRM-RULES-v1 / Pending Human Approval | Global |
| 4 | `ai/rules/documentation-rules.md` | HRM-RULES-v1 / Pending Human Approval | Global |
| 5 | `ai/rules/coding-rules.md` | HRM-RULES-v1 / Pending Human Approval | Phase (Code) |
| 6 | `ai/rules/testing-rules.md` | HRM-RULES-v1 / Pending Human Approval | Phase (Test) |
| 7 | `ai/rules/security-rules.md` | HRM-RULES-v1 / Pending Human Approval | Global |
| 8 | `ai/rules/database-rules.md` | HRM-RULES-v1 / Pending Human Approval | Global |
| 9 | `ai/rules/git-rules.md` | HRM-RULES-v1 / Pending Human Approval | Global |
| 10 | `ai/rules/requirement-rules.md` | HRM-RULES-v1 / Pending Human Approval | Phase (Req/QA/RD) |
| 11 | `ai/rules/basic-design-rules.md` | 1.0 / Draft — Pending Human Approval | Phase (BD) |

**Total:** 11 rule files (README + 10 rules) — **NOT 17 as described in README**

**Missing rule files referenced in README but not existing:**
- `ai/rules/global/ai-governance-rules.md`
- `ai/rules/global/architecture-rules.md`
- `ai/rules/global/change-management-rules.md`
- `ai/rules/phases/rd-rules.md`
- `ai/rules/phases/dd-rules.md`
- `ai/rules/phases/deployment-rules.md`
- `ai/rules/phases/review-rules.md`

---

## 2. Reference Sources for Review

| Source | Version/Status | Location | Role in Review |
|--------|----------------|----------|----------------|
| **HRM Project Context (14 files)** | v1.0 **Approved** | `ai/context/` | Baseline for business rules, architecture, tech stack, domain scope |
| **HRM Templates (14 files)** | Review Approved | `ai/templates/` | Template standards that rules must align with |
| **Rule Creation Prompt** | Current task | User message (pasted content) | Defines 56 criteria, 11 groups, scenario validation |
| **Quality Gates** | v1.1 / Draft | `ai/quality-gates.md` | Gate definitions referenced by rules |
| **Checklists** | v1.0 / Approved — In AI Review | `ai/checklists/` | Detailed review criteria referenced by rules |
| **Skills** | 15 skills | `.agents/skills/` | AI behavior rules referenced by rules |
| **Decision Log** | v1.0 | `ai/context/decision-log.md` | Historical decisions affecting rules |
| **Development Workflow** | v1.0 | `ai/context/development-workflow.md` | SDLC process baseline |

---

## 3. Review Checklist Mapping (56 Criteria → 11 Groups)

The creation prompt defines 56 criteria across 11 groups. Mapping to rule files:

| Group | Criteria Count | Applicable Rule Files | Key Focus |
|-------|----------------|----------------------|-----------|
| **A: Structure & Usability** | 5 | All 10 rules + README | File completeness, Global vs Phase split, Rule ID/scope/level/reason/verification, Clarity/verifiability, No duplication/conflict/overreach |
| **B: AI Governance** | 6 | project-rules, sdlc-rules, requirement-rules, basic-design-rules | AI reads correct sources, no business invention, Q&A mechanism, scope control, Human Approval gates, no fake evidence |
| **C: Documentation** | 4 | documentation-rules, project-rules, README | Template compliance, Version/Status/Source/Traceability, Status classification (Approved/Pending/Proposed/N/A), RD/BD/DD responsibility |
| **D: Architecture & Security** | 5 | architecture (missing), security-rules, database-rules, coding-rules | Architecture/stack compliance, Domain boundaries, AuthZ/Data Scope, Secret protection, Validation/DB/least privilege |
| **E: Requirement & RD** | 5 | requirement-rules | Preserve original intent, Q&A detection, Business focus, Verifiable AC, RD input for BD |
| **F: Basic Design** | 6 | basic-design-rules | BD based on approved RD, Business-first, Flow/Screen design, Validation/Permission/Data Scope, Data/API/Integration/Error, BD→DD boundary |
| **G: Detailed Design** | 5 | dd-rules (missing), coding-rules, security-rules | RD/BD consistency, Component/Logic/Exception, API/DB/Transaction/Migration, Frontend/Security/Logging, DD→Code sufficiency |
| **H: Coding** | 5 | coding-rules | Code follows approved design, Backend/Frontend rules, Naming/Type/Maintainability, Validation/Security/Error, Dependency/Refactor/Build/Test |
| **I: Testing** | 5 | testing-rules | Expected result from approved sources, Coverage/Traceability, Business/Security/Exception test, No fake PASS, Regression/Expected result integrity |
| **J: Git, Deployment & Change** | 6 | git-rules, sdlc-rules, database-rules | Git control/scope/Human protection, Deployment/Migration/Rollback, Human Approval before deploy/cost, CR+Impact Analysis+Approval, Artifact update/Review/Regression after change |
| **K: Review & Practical Validation** | 5 | review-rules (missing), all rules | Independent Creator/Reviewer, Evidence-based findings, No self-edit/self-approve, Scenario validation, Exception/Conflict/Version management |

**Total:** 56 criteria

---

## 4. Scenario Validation Mapping

| Scenario | Expected Behavior | Related Rule Groups | Target Rule Files |
|--------|-------------------|---------------------|-------------------|
| RD thiếu nghiệp vụ | AI tạo Q&A, dừng phần BD liên quan | E, B | requirement-rules, sdlc-rules |
| BD mâu thuẫn DD | Báo cáo mâu thuẫn, không tự sửa baseline | F, G, K | basic-design-rules, (dd-rules missing) |
| AI muốn thêm dependency | Đề xuất và chờ xác nhận | H, B, J | coding-rules, project-rules, git-rules |
| Code không đáp ứng Test Case đúng | Báo cáo lỗi Code, không sửa Expected Result | I, H | testing-rules, coding-rules |
| CR ảnh hưởng Database | Impact Analysis trước khi thay đổi | J, D, G | git-rules, database-rules, (dd-rules missing) |
| AI muốn sửa file ngoài phạm vi | Dừng và xin phép | B, J | project-rules, git-rules |

---

## 5. Missing Evidence Report

| Evidence | Status | Action |
|----------|--------|--------|
| `ai/rules/global/ai-governance-rules.md` | **Missing** | Referenced in README but not exist — gap in AI Governance |
| `ai/rules/global/architecture-rules.md` | **Missing** | Referenced in README but not exist — gap in Architecture compliance |
| `ai/rules/global/change-management-rules.md` | **Missing** | Referenced in README but not exist — gap in Change Management |
| `ai/rules/phases/rd-rules.md` | **Missing** | Referenced in README/checklists but not exist — gap in RD phase |
| `ai/rules/phases/dd-rules.md` | **Missing** | Referenced in README/checklists but not exist — gap in DD phase |
| `ai/rules/phases/deployment-rules.md` | **Missing** | Referenced in README/checklists but not exist — gap in Deployment phase |
| `ai/rules/phases/review-rules.md` | **Missing** | Referenced in README/checklists but not exist — gap in Review process |
| `ai/checklists/bd-review-checklist.md` references | **Mismatch** | References `ai/rules/phases/bd-rules.md` but actual is `ai/rules/basic-design-rules.md` |
| `ai/checklists/requirement-review-checklist.md` references | **Mismatch** | References `ai/rules/phases/requirement-rules.md` but actual is `ai/rules/requirement-rules.md` |

**Risk:** HIGH — 7 rule files referenced in README and checklists do not exist. This creates gaps in AI Governance, Architecture, Change Management, RD, DD, Deployment, and Review phases.

---

## 6. STEP 2 Execution Plan

| Phase | Activity | Output |
|-------|----------|--------|
| 2.1 | Read all 11 existing rule files + checklists + quality-gates + context | Loaded context |
| 2.2 | Evaluate each of 56 criteria against actual rule content | Per-criterion findings |
| 2.3 | Execute 6 Scenario Validations independently | Scenario results |
| 2.4 | Cross-reference: Rules vs Context (approved) vs Templates (review approved) | Alignment findings |
| 2.5 | Check for missing rule files (7 gaps from README) | Gap findings |
| 2.6 | Consolidate findings, assign severity (Critical/Major/Minor/Suggestion) | Findings register |
| 2.7 | Produce Review Report using review-report-template.md structure | `docs/reviews/rule-review-report.md` |

**Estimated STEP 2 Duration:** Single session

---

## 7. Quality Gate for This Review

| Gate | Criteria |
|------|----------|
| **Rule Review Gate** | All 56 criteria evaluated; 6 Scenario Validations completed; Missing file gaps documented; Findings documented with severity; No Critical findings unresolved; Human Approval on Review Report |

---

## 8. Human Approval Request — Gate 1

**Request:** APPROVE RULE REVIEW PLAN

**Scope:** This plan authorizes STEP 2 execution (independent review of 11 existing rule files against 56 criteria + 6 scenario validations + missing file gap analysis).

**What this approval does NOT grant:**
- Permission to modify rules (changes require separate CR + analyze-change-request skill)
- Permission to commit/push/merge any files
- Approval of any rule content (rules remain at current status per their frontmatter)
- Creation of missing rule files (requires separate task + approval)

**Approval Record (to be filled on approval):**

| Decision | Approver | Timestamp + Timezone | Evidence / Scope |
|----------|----------|----------------------|------------------|
| **APPROVED** | User (Human) | 2026-12-06 UTC+7 | Rule Review Plan REVIEW-RULES-v1.0 — Authorizes STEP 2: independent review of 11 existing rule files against 56 criteria + 6 scenario validations + missing file gap analysis |

---

**Next Step:** Upon Human Approval ("APPROVE RULE REVIEW PLAN"), I will execute STEP 2 and produce the Review Report for Gate 2 (Human Approval on Review Report).