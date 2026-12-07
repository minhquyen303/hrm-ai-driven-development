# Change Request Gate (QG-11)

| Metadata | Value |
| --- | --- |
| Document ID | HRM-QG-11-CHANGE-REQUEST |
| Version | 1.0 |
| Status | Draft — Pending Human Approval |
| Gate ID | QG-11 |
| Phase | Cross-cutting: Applies when any baseline artifact requires change |
| Related Documents | [Common Gate Policy](common-gate-policy.md), [Change Management Rules](ai/rules/global/change-management-rules.md), [Change Request Template](ai/templates/change-request-template.md), [Impact Analysis Template](ai/templates/impact-analysis-template.md), [Change Impact Review Checklist](ai/checklists/change-impact-review-checklist.md) |

---

## 1. Objective

Provide a controlled, auditable process for changing any approved baseline artifact. This gate has **two distinct sub-gates** that must both PASS:

- **Gate A (Before Change)**: Validate the Change Request (CR) and Impact Analysis before any modification
- **Gate B (After Change)**: Validate that all affected artifacts are updated, traceability synchronized, reviews passed, and new baseline approved

**CR Approval ≠ Artifact Approval**. Gate A approval only authorizes the change to proceed. Gate B approval is required for the new baseline.

---

## 2. Scope

Applies to any change to approved baselines: Requirements, Q&A, RD, BD, DD, Code, Test Cases, Deployment Design, Quality Gates, Rules, Templates, Prompts, Checklists, Context documents.

**Gate Structure**: QG-11 consists of two mandatory sub-gates:
- **Gate A (Before Change)**: Authorizes change execution per approved Impact Analysis. Does **not** approve artifact changes.
- **Gate B (After Change)**: Authorizes new baseline acceptance for all affected artifacts. Requires Gate A PASS + all updated artifacts reviewed + regression tests PASS + traceability synchronized.
- **Critical**: Gate A approval ≠ Gate B approval. Gate A cannot substitute for Gate B.

---

## 3. Entry Conditions

### Gate A Entry Conditions

| ID | Condition | Verification |
|---|---|---|
| EC-11A-01 | Change Request (CR) documented using template | Uses `ai/templates/change-request-template.md` |
| EC-11A-02 | Current baseline artifacts identified | Traceability matrix current |
| EC-11A-03 | CR submitted for analysis (may be unapproved for analysis phase) | CR status = "Submitted" |

### Gate B Entry Conditions

| ID | Condition | Verification |
|---|---|---|
| EC-11B-01 | Gate A = PASS (CR + IA approved) | Check Gate A record |
| EC-11B-02 | All affected artifacts updated per IA | Artifact versions incremented |
| EC-11B-03 | Related reviews completed for affected artifacts | Review reports exist |

---

## 4. Required Inputs

### Gate A Inputs

| ID | Artifact | Status Required | Location |
|---|---|---|---|
| IN-11A-01 | Change Request Document | Draft — Pending Review | `docs/changes/CR-*.md` |
| IN-11A-02 | Impact Analysis Document | Draft — Pending Review | `docs/changes/IA-*.md` |
| IN-11A-03 | Current Baseline Artifacts | Approved (various QG PASS) | Various |
| IN-11A-04 | Change Request Template | Approved — In AI Review | `ai/templates/change-request-template.md` |
| IN-11A-05 | Impact Analysis Template | Approved — In AI Review | `ai/templates/impact-analysis-template.md` |
| IN-11A-06 | Change Impact Review Checklist | Approved for AI Review | `ai/checklists/change-impact-review-checklist.md` |
| IN-11A-07 | Change Management Rules | Approved — In AI Review | `ai/rules/global/change-management-rules.md` |
| IN-11A-08 | Traceability Matrix | Current | `docs/traceability/*.md` |

### Gate B Inputs

| ID | Artifact | Status Required | Location |
|---|---|---|---|
| IN-11B-01 | Updated Affected Artifacts | Draft — Pending Review | Various |
| IN-11B-02 | Review Reports for Affected Artifacts | AI Review PASS | `ai/reviews/review-*-*.md` |
| IN-11B-03 | Regression Test Results | PASS | `docs/test/results/` |
| IN-11B-04 | Updated Traceability Matrix | Current | `docs/traceability/*.md` |
| IN-11B-05 | Gate A Approval Record | PASS | QG-11 Gate A record |

---

## 5. Mandatory Criteria

### Gate A — Before Change

| ID | Criterion | Checklist Ref | Evidence | Severity |
|---|---|---|---|---|
| MC-11A-01 | **CR Clear & Sourced**: CR describes what, why, who, urgency; sourced from stakeholder | CI-01 | CR document §Description + Source | Critical |
| MC-11A-02 | **Impact Analysis Complete**: Covers Business, API, Data, Security, Test, Infra, Docs | CI-02 | IA document: all 7 dimensions | Critical |
| MC-11A-03 | **Affected Artifacts Identified**: Every artifact ID, version, change type (add/modify/delete) | CI-03 | IA §Affected Artifacts table | Critical |
| MC-11A-04 | **Dependencies Mapped**: Upstream/downstream dependencies, cross-artifact impacts | CI-04 | IA §Dependency Graph | Critical |
| MC-11A-05 | **Compatibility Assessed**: Backward/forward compatibility, versioning, migration | CI-05 | IA §Compatibility Analysis | Critical |
| MC-11A-06 | **Risk Evaluated**: Risk level (Low/Medium/High/Critical), blast radius, mitigation | CI-06 | IA §Risk Assessment | Critical |
| MC-11A-07 | **Recovery Plan Defined**: Rollback procedure, data recovery, timeline, owner | CI-07 | IA §Recovery/Rollback Plan | Critical |
| MC-11A-08 | **Regression Scope Defined**: Which tests, which gates need re-evaluation | CI-08 | IA §Regression Scope | Critical |
| MC-11A-09 | **Sequence Defined**: Order of artifact updates, gate re-evaluations, deployments | CI-09 | IA §Implementation Sequence | Major |
| MC-11A-10 | **Q&A Captured**: Open questions for stakeholders, NEED_HUMAN items | CI-10 | CR §Open Questions | Major |
| MC-11A-11 | **Reapproval Plan**: Which gates need re-approval, which Human Approvers | CI-11 | IA §Reapproval Plan | Major |
| MC-11A-12 | **Template Compliance**: CR and IA templates fully populated | CI-12 | Section-by-section check | Major |
| MC-11A-13 | **No Baseline Edits During Analysis**: Baseline unchanged during Gate A | CI-13 | Git status + baseline hashes | Critical |
| MC-11A-14 | **Review Complete**: AI Review using change-impact-review-checklist.md | CI-14 | AI Review report | Critical |
| MC-11A-15 | **Version Control**: CR and IA versioned, hashed | CI-15 | Git commit + hashes | Minor |

### Gate B — After Change

| ID | Criterion | Checklist Ref | Evidence | Severity |
|---|---|---|---|---|
| MC-11B-01 | **All Affected Artifacts Updated**: Every artifact in IA §Affected Artifacts updated to new version | CI-16 | Artifact versions + diffs | Critical |
| MC-11B-02 | **Traceability Synchronized**: All traceability matrices updated bidirectionally | CI-17 | Updated traceability matrices | Critical |
| MC-11B-03 | **Related Reviews PASS**: Each updated artifact has AI Review PASS for its gate | CI-18 | Review reports per artifact | Critical |
| MC-11B-04 | **Regression Tests PASS**: All tests in IA §Regression Scope executed PASS | CI-19 | Test Result Gate (QG-08) for scope | Critical |
| MC-11B-05 | **Related Gates Re-evaluated**: Each affected Quality Gate re-evaluated per IA §Reapproval Plan | CI-20 | Gate re-evaluation records | Critical |
| MC-11B-06 | **No Undocumented Changes**: Git diff matches IA scope exactly; no scope creep | CI-21 | Git diff vs IA scope | Critical |
| MC-11B-07 | **Baseline Integrity**: New artifact versions hashed, recorded, baselined | CI-22 | New baseline hashes | Major |
| MC-11B-08 | **Stakeholder Sign-off**: Affected stakeholders confirm changes meet intent | CI-23 | Sign-off records | Major |
| MC-11B-09 | **Documentation Updated**: User guides, runbooks, ADRs updated if affected | CI-24 | Documentation diffs | Minor |
| MC-11B-10 | **Review Complete**: AI Review of Gate B package | CI-25 | AI Review report | Critical |
| MC-11B-11 | **Version Control**: All changes committed, tagged, hashed | CI-26 | Git tags + hashes | Minor |

---

## 6. Evidence Requirements

### Gate A Evidence

| Evidence | Format | Source |
|---|---|---|
| Change Request Document | Markdown per template | `docs/changes/CR-*.md` |
| Impact Analysis Document | Markdown per template | `docs/changes/IA-*.md` |
| AI Review Report | Per review-report-template.md | `ai/reviews/review-cr-*.md` |
| Checklist Evaluation | Each CI-XX criterion: PASS/FAIL/N/A + evidence | Change Impact Review Checklist |
| Dependency Graph | Mermaid / PlantUML | IA §Dependency Graph |
| Risk Assessment Matrix | Likelihood × Impact with mitigations | IA §Risk Assessment |

### Gate B Evidence

| Evidence | Format | Source |
|---|---|---|
| Updated Artifacts | Markdown/code with new versions | Various |
| Review Reports | Per artifact review | `ai/reviews/review-*-*.md` |
| Regression Test Results | Test Result Gate records | `docs/test/results/` |
| Gate Re-evaluation Records | Per gate re-assessment | QG records |
| Git Diff Report | `git diff baseline..new` | Git |
| Updated Traceability Matrices | All matrices current | `docs/traceability/*.md` |
| Stakeholder Sign-offs | Recorded approvals | `docs/changes/signoffs/` |
| AI Review Report (Gate B) | Per review-report-template.md | `ai/reviews/review-cr-gateB-*.md` |
| Checklist Evaluation | Each CI-XX criterion: PASS/FAIL/N/A + evidence | Change Impact Review Checklist |

---

## 7. Blocking Conditions

### Gate A

| Condition | Decision |
|---|---|
| CR unclear or unsourced (MC-11A-01 FAIL) | FAIL |
| IA incomplete (any dimension missing) (MC-11A-02 FAIL) | FAIL |
| Affected artifacts not identified (MC-11A-03 FAIL) | FAIL |
| Risk not evaluated (MC-11A-06 FAIL) | FAIL |
| Recovery plan missing (MC-11A-07 FAIL) | FAIL |
| Baseline edited during analysis (MC-11A-13 FAIL) | FAIL |
| AI Review not PASS (MC-11A-14 FAIL) | FAIL |
| Human Approval not obtained | FAIL |

### Gate B

| Condition | Decision |
|---|---|
| Any affected artifact not updated (MC-11B-01 FAIL) | FAIL |
| Traceability not synchronized (MC-11B-02 FAIL) | FAIL |
| Any related review not PASS (MC-11B-03 FAIL) | FAIL |
| Regression tests not PASS (MC-11B-04 FAIL) | FAIL |
| Related gates not re-evaluated (MC-11B-05 FAIL) | FAIL |
| Scope creep detected (MC-11B-06 FAIL) | FAIL |
| AI Review not PASS (MC-11B-10 FAIL) | FAIL |
| Human Approval not obtained | FAIL |

---

## 8. Decision Rules

### Gate A

| Decision | Conditions |
|---|---|
| **PASS** | All Critical criteria PASS + All Major criteria PASS or accepted Minor + AI Review PASS + Human Approval |
| **FAIL** | Any Critical FAIL OR Any Major FAIL (not accepted) OR AI Review FAIL |

### Gate B

| Decision | Conditions |
|---|---|
| **PASS** | All Critical criteria PASS + All Major criteria PASS or accepted Minor + AI Review PASS + Human Approval |
| **FAIL** | Any Critical FAIL OR Any Major FAIL (not accepted) OR AI Review FAIL |

> **Both Gate A and Gate B must PASS** for the change to be fully accepted into baseline.

---

## 9. Exception Handling

| Exception | Handling |
|---|---|
| Emergency fix (security/production down) | Expedited Gate A (verbal + written within 24h); Gate B still required |
| Minor typo/formatting fix | Lightweight CR; Gate A+B combined; Human Approval still required |
| Scope change during implementation | New CR required; original Gate B FAIL; restart process |
| Stakeholder unavailable for sign-off | Escalate to sponsor; document; Gate B FAIL until resolved |

---

## 10. Human Approval

### Gate A Approval

| Requirement | Detail |
|---|---|
| Approver | Change Control Board (CCB): Architecture Lead + Product Owner + Security Lead + relevant Tech Lead |
| Scope | Authorization to proceed with change per IA |
| Record | Approvers, timestamp, CR/IA versions, decision, conditions |
| Without Approval | Change cannot proceed |

### Gate B Approval

| Requirement | Detail |
|---|---|
| Approver | Same CCB + QA Lead (for regression confirmation) |
| Scope | Acceptance of new baseline for all affected artifacts |
| Record | Approvers, timestamp, new artifact versions, decision, accepted Minors |
| Without Approval | New baseline not accepted; rollback per recovery plan |

---

## 11. Exit Conditions

### Gate A Exit

| ID | Condition |
|---|---|
| EX-11A-01 | Gate A Decision = PASS recorded |
| EX-11A-02 | Human Approval recorded |
| EX-11A-03 | AI Review Report archived |
| EX-11A-04 | Implementation authorized per IA sequence |

### Gate B Exit

| ID | Condition |
|---|---|
| EX-11B-01 | Gate B Decision = PASS recorded |
| EX-11B-02 | Human Approval recorded |
| EX-11B-03 | AI Review Report archived |
| EX-11B-04 | New baseline established for all affected artifacts |
| EX-11B-05 | All traceability matrices current |
| EX-11B-06 | Related Quality Gates updated to reference new versions |

---

## 12. Next Phase Authorization

**Gate A PASS → Authorizes Change Implementation per IA Sequence**  
**Gate B PASS → Authorizes New Baseline for all Affected Artifacts** (and triggers downstream gate re-evaluations)

---

## 13. Traceability

| Maps To | IDs |
|---|---|
| Rules | GLOBAL-CHANGE-01 to GLOBAL-CHANGE-10 |
| Skills | analyze-change-request |
| Prompts | change-request-prompt, impact-analysis-prompt, change-review-prompt |
| Checklists | change-impact-review-checklist.md (CI-01 to CI-42) |
| Templates | change-request-template.md, impact-analysis-template.md |
| Quality Gates | All gates (as upstream/downstream per IA) |
| Context | change-management-rules.md |

---

## 14. Review Record

### Gate A

| Field | Value |
|---|---|
| Gate ID | QG-11A |
| CR ID | |
| CR Version/Hash | |
| IA Version/Hash | |
| Review Date | |
| AI Reviewer | |
| AI Review Decision | PASS / FAIL |
| Human Approver(s) | |
| Human Decision | Approve / Request Changes / Reject |
| Human Decision Date | |
| Gate Decision | PASS / FAIL |

### Gate B

| Field | Value |
|---|---|
| Gate ID | QG-11B |
| CR ID | |
| New Artifact Versions | |
| Review Date | |
| AI Reviewer | |
| AI Review Decision | PASS / FAIL |
| Human Approver(s) | |
| Human Decision | Approve / Request Changes / Reject |
| Human Decision Date | |
| Gate Decision | PASS / FAIL |

---

## 15. Version History

| Version | Date | Author | Changes |
|---|---|---|---|
| 1.0 | 2026-12-07 | AI Assistant | Initial creation per approved Quality Gate Creation Plan |

---

## 16. Approval

| Role | Name | Decision | Date |
|---|---|---|---|
| Architecture Lead | | Pending | |
| Product Owner | | Pending | |
| Security Lead | | Pending | |
| Tech Lead (relevant) | | Pending | |
| QA Lead (Gate B) | | Pending | |