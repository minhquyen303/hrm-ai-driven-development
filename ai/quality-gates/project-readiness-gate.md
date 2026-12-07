# Project Readiness Gate (QG-00)

| Metadata | Value |
| --- | --- |
| Document ID | HRM-QG-00-PROJECT-READINESS |
| Version | 1.0 |
| Status | **Approved — Human Approved 2026-12-07** |
| Gate ID | QG-00 |
| Phase | Phase 0: Project Initialization → Phase 1: Requirement Analysis |
| Related Documents | [Common Gate Policy](common-gate-policy.md), [Development Workflow](context/development-workflow.md), [Project Rules](ai/rules/global/project-rules.md), [AI Governance Rules](ai/rules/global/ai-governance-rules.md) |
| Human Approval | minhquyen3031994 at 2026-12-07 UTC+7 (per Independent Review REVIEW-QUALITY-GATES-INDEPENDENT-2026-12-07) |

---

## 1. Objective

Confirm that the project foundation is complete and approved before initiating Requirement Analysis (Phase 1). This gate validates that all prerequisite contexts, rules, templates, skills, prompts, checklists, and quality gates are in place and approved.

---

## 2. Scope

Applies once per project initialization. Must PASS before any Requirement analysis begins.

---

## 3. Entry Conditions

| ID | Condition | Verification |
|---|---|---|
| EC-00-01 | Project repository initialized with standard structure | Verify directory structure matches [Development Workflow](context/development-workflow.md) |
| EC-00-02 | Git baseline established (initial commit) | `git log --oneline -1` shows initial commit |
| EC-00-03 | AGENTS.md (Codex Instructions) present and current | Read AGENTS.md, verify version |

---

## 4. Required Inputs

| ID | Artifact | Status Required | Location |
|---|---|---|---|
| IN-00-01 | Development Workflow Context | Approved | `ai/context/development-workflow.md` |
| IN-00-02 | Design Principles Context | Approved | `ai/context/design-principles.md` |
| IN-00-03 | Requirement Context | Approved | `ai/context/requirement-context.md` |
| IN-00-04 | Global Rules (8 files) | Approved — In AI Review | `ai/rules/global/*.md` |
| IN-00-05 | Phase-Specific Rules (9 files) | Approved — In AI Review | `ai/rules/phases/*.md` |
| IN-00-06 | Templates (14 files) | Approved — In AI Review | `ai/templates/*.md` |
| IN-00-07 | Prompts (22 files) | Approved for AI Review | `ai/prompts/*.md` |
| IN-00-08 | Checklists (11 files) | Approved for AI Review | `ai/checklists/*.md` |
| IN-00-09 | Quality Gates (this gate + 10 others) | Draft — Pending Human Approval | `ai/quality-gates/*.md` |
| IN-00-10 | Skills (15 skills) | Available | `.agents/skills/*/SKILL.md` |
| IN-00-11 | Pilot Validation Report | Completed | `pilot/validation-report.md` (if applicable) |

---

## 5. Mandatory Criteria

| ID | Criterion | Evidence | Severity if Failed |
|---|---|---|---|
| MC-00-01 | All 8 Global Rules exist, versioned, and in **Approved — In AI Review** status | File listing + status in each file header | Critical |
| MC-00-02 | All 9 Phase-Specific Rules exist, versioned, and in **Approved — In AI Review** status | File listing + status in each file header | Critical |
| MC-00-03 | All 14 Templates exist, versioned, and in **Approved — In AI Review** status | File listing + status in each file header | Critical |
| MC-00-04 | All 22 Prompts exist, versioned, and **Approved for AI Review** | File listing + status in each file header | Critical |
| MC-00-05 | All 11 Checklists exist, versioned, and **Approved for AI Review** (AI Review PASS) | File listing + AI Review reports in `ai/reviews/` | Critical |
| MC-00-06 | All 15 Skills present at `.agents/skills/<name>/SKILL.md` | Directory listing + SKILL.md readability | Critical |
| MC-00-07 | Skill-to-Prompt mapping complete and consistent (16 placeholders) | Mapping table in Integration Mapping | Major |
| MC-00-08 | Pilot validation completed (if pilot defined) | Pilot validation report with PASS | Major |
| MC-00-09 | No placeholder/TODO blocking Phase 1 start | Grep for `TODO`, `FIXME`, `<<PLACEHOLDER>>` in Phase 1 artifacts | Major |
| MC-00-10 | Human confirmation to proceed to Phase 1 | Explicit Human Approval record | Critical |

---

## 6. Evidence Requirements

| Evidence | Format | Location |
|---|---|---|
| Artifact Inventory | Markdown table with file, version, status, hash | This gate record |
| AI Review Reports (Checklists) | 11 reports | `ai/reviews/review-*-checklist-v1.0-*.md` |
| Skill Inventory | Markdown table | Integration Mapping |
| Prompt-Checklist Mapping | Markdown table | Integration Mapping |
| Pilot Report | Markdown report | `pilot/validation-report.md` |
| Human Confirmation | Signed approval record | This gate record |

---

## 7. Blocking Conditions

| Condition | Decision |
|---|---|
| Any Global Rule not in Approved — In AI Review | BLOCKED |
| Any Phase Rule not in Approved — In AI Review | BLOCKED |
| Any Template not in Approved — In AI Review | BLOCKED |
| Any Prompt not Approved for AI Review | BLOCKED |
| Any Checklist not Approved for AI Review (or AI Review not PASS) | BLOCKED |
| Any Skill missing or SKILL.md unreadable | BLOCKED |
| Pilot validation not completed (if required) | BLOCKED |
| Human confirmation not obtained | BLOCKED |

---

## 8. Decision Rules

| Decision | Conditions |
|---|---|
| **PASS** | All MC-00-01 through MC-00-10 satisfied + AI Review PASS + Human Approval |
| **FAIL** | Any Critical criterion failed |
| **BLOCKED** | Any Blocking Condition true |

---

## 9. Exception Handling

| Exception | Handling |
|---|---|
| Rule/Template/Prompt/Checklist in Draft but content complete | Escalate to Human for expedited review; cannot PASS until status updated |
| Pilot not defined for project | Document as N/A with reason; MC-00-08 = N/A |
| Minor gaps in non-blocking artifacts | Human may accept with documented handling; gate can PASS |

---

## 10. Human Approval

| Requirement | Detail |
|---|---|
| Approver | Project Owner + Architecture Lead |
| Scope | Entire Phase 0 foundation |
| Record | Approver, timestamp, artifact versions, decision, accepted conditions |
| Without Approval | Gate = FAIL, Phase 1 cannot start |

---

## 11. Exit Conditions

| ID | Condition |
|---|---|
| EX-00-01 | Gate Decision = PASS recorded |
| EX-00-02 | Human Approval recorded |
| EX-00-03 | Artifact inventory archived |
| EX-00-04 | Phase 1 Entry Conditions satisfiable (Requirement Gate ready) |

---

## 12. Next Phase Authorization

**QG-00 PASS → Authorizes Phase 1: Requirement Analysis** (Requirement Gate QG-01)

---

## 13. Traceability

| Maps To | IDs |
|---|---|
| Rules | GLOBAL-PROJECT-01, GLOBAL-AI-01 through GLOBAL-AI-25, PHASE-REQ-01 |
| Skills | analyze-requirement (preparation) |
| Prompts | requirement-analysis-prompt, qa-collection-prompt |
| Checklists | requirement-review-checklist.md |
| Quality Gates | QG-01 (Requirement Gate) Entry Conditions |
| Context | development-workflow.md, requirement-context.md |

---

## 14. Review Record

| Field | Value |
|---|---|
| Gate ID | QG-00 |
| Review Date | |
| AI Reviewer | |
| AI Review Decision | PASS / FAIL |
| Human Approver | |
| Human Decision | Approve / Request Changes / Reject |
| Human Decision Date | |
| Gate Decision | PASS / FAIL / BLOCKED |
| Accepted Minors | |

---

## 15. Version History

| Version | Date | Author | Changes |
|---|---|---|---|
| 1.0 | 2026-12-07 | AI Assistant | Initial creation per approved Quality Gate Creation Plan |

---

## 16. Approval

| Role | Name | Decision | Date |
|---|---|---|---|
| Project Owner | | Pending | |
| Architecture Lead | | Pending | |