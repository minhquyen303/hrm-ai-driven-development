# HRM — Analysis Review Standard

| Metadata | Giá trị |
| --- | --- |
| Document ID | HRM-ANALYSIS-REVIEW |
| Version | 1.0 |
| Status | **Approved — Baseline** |
| Source | Phase S3.4 — Review Standard Build; references S1 (`CLAUDE.md`), S2 (`shared/review-standard.md`), S3.1 (`analysis-standard.md`), S3.2 (`templates.md`), S3.3 (`generation-prompt.md`), Phase 0 (`ai/rules/phases/review-rules.md`, `ai/rules/phases/requirement-rules.md`, `ai/checklists/requirement-review-checklist.md`, `ai/quality-gates.md`) |
| Related Documents | [Global Rules](../shared/global-rules.md), [Project Context](../shared/project-context.md), [Technical Standard](../shared/technical-standard.md), [Document Standard](../shared/document-standard.md), [Shared Review Standard](../shared/review-standard.md), [Phase Standard Structure](../shared/phase-standard-structure.md), [Analysis Standard](analysis-standard.md), [Analysis Templates](templates.md), [Analysis Generation Prompt](generation-prompt.md) |
| Domain / Owner | Governance HRM / Project Owner |
| Handoff | S3.5 — Final Review & Approval |

---

## 1. Mục đích

File này định nghĩa **Review Standard cho Analysis Phase** — áp dụng cho 2 Quality Gates của Analysis:
- **Requirement Gate** (REQ-INPUT → REQ-CONFIRMED)
- **Q&A Gate** (Q&A Log validation)

Tuân thủ `shared/review-standard.md` (12 Gates, Severity, Decision Rules, Finding Classification) và mở rộng quy tắc cụ thể cho Analysis Agent artifacts.

---

## 2. Scope & Gate Mapping

| Gate | Artifact | Checklist | Review Skill | Prompt | Quality Gate Source |
|---|---|---|---|---|---|
| **Requirement** | `REQ-CONFIRMED-D{domain}-{shortname}.md` | `requirement-review-checklist.md` (Part A) | `analyze-requirement` (review mode) | `prompt-review-requirement.md` | `shared/review-standard.md` §2 (Requirement Gate); `requirement-review-checklist.md` Part A (Approved for AI Review) |
| **Q&A** | `QA-D{domain}-{shortname}.md` | `requirement-review-checklist.md` (Part B) | `analyze-requirement` (review mode) | `prompt-review-requirement.md` | `shared/review-standard.md` §2 (Q&A Gate); `requirement-review-checklist.md` Part B (Approved for AI Review) |

> **Lưu ý**: Analysis phase dùng **cùng một skill/prompt/checklist** cho cả 2 gates. Skill `analyze-requirement` có chế độ review (xem `.agents/skills/analyze-requirement/SKILL.md`).

---

## 3. Analysis-Specific Review Rules

### 3.1 Boundary Enforcement (AN-01)

| Rule ID | Rule | Level |
|---|---|---|
| AN-REVIEW-01 | **No RD/BD/DD Creation**: Reviewer MUST verify Analysis Agent did NOT create RD, BD, DD artifacts. Any design content in REQ-CONFIRMED → FAIL (Major) | MUST |
| AN-REVIEW-02 | **No Technical Decision**: Reviewer MUST verify no technical solution/architecture decision in REQ-CONFIRMED. NFR/BR only — no implementation detail | MUST |
| AN-REVIEW-03 | **No Auto Confirmation**: Reviewer MUST verify no requirement marked Confirmed without Human evidence (AN-05.1, PHASE-REQ-07) | MUST |

### 3.2 Requirement Integrity (AN-02)

| Rule ID | Rule | Level |
|---|---|---|
| AN-REVIEW-04 | **Source Traceability**: Every requirement MUST trace to Input Template source + Q&A Confirmed. Orphan requirement → FAIL (Major) | MUST |
| AN-REVIEW-05 | **Classification Correctness**: FR/NFR/BR/CON/DR classified correctly per `templates.md` Section 4 tables. Misclassification → FAIL (Major) | MUST |
| AN-REVIEW-06 | **AC Measurability**: All AC MUST be Given/When/Then or measurable. Vague AC → FAIL (Major) | MUST |
| AN-REVIEW-07 | **NFR Testability**: All NFR MUST have measurable criteria (threshold, metric). Non-measurable NFR → FAIL (Major) | MUST |
| AN-REVIEW-08 | **BR Separation**: Business Rules MUST be separate table with BR-ID, not embedded in FR. Missing BR-ID → FAIL (Major) | MUST |

### 3.3 Clarification & Detection (AN-03)

| Rule ID | Rule | Level |
|---|---|---|
| AN-REVIEW-09 | **12-Point Checklist Executed**: Reviewer MUST verify Gap Detection ran 12-point checklist (PHASE-REQ-04). Missing checklist → FAIL (Major) | MUST |
| AN-REVIEW-10 | **Q&A Completeness**: Every finding from checklist MUST have Q&A entry or valid N/A reason. Missing Q&A → NEED_HUMAN | MUST |
| AN-REVIEW-11 | **Q&A Structure**: All Q&A entries MUST have 11 fields + Blocked Scope per `templates.md` Section 3. Incomplete Q&A → FAIL (Major) | MUST |
| AN-REVIEW-12 | **Options Reality**: Q&A Options MUST be real (cost, complexity, infra, UX, security). Fake/placeholder options → FAIL (Major) | MUST |
| AN-REVIEW-13 | **AI Recommendation ≠ Answer**: AI Recommendation present but clearly marked NOT the answer. Missing or confused → FAIL (Minor) | MUST |

### 3.4 Business Decision & Q&A (AN-04)

| Rule ID | Rule | Level |
|---|---|---|
| AN-REVIEW-14 | **No AI Self-Answer**: Reviewer MUST verify NO Q&A answered by AI. All answers from designated Answerer Role (PHASE-REQ-06). Self-answer → FAIL (Critical) | MUST |
| AN-REVIEW-15 | **Human Confirmation Evidence**: Confirmed Q&A MUST have Human evidence (Approval record, meeting minutes, email). Missing evidence → FAIL (Major) | MUST |
| AN-REVIEW-16 | **Impact Analysis Present**: Decision Impact Table (AN-04.4) MUST exist for Confirmed Q&As. Missing → FAIL (Major) | MUST |
| AN-REVIEW-17 | **No Delegation as Requirement**: Unconfirmed assumptions/delegations MUST NOT appear as Requirements in REQ-CONFIRMED. Violation → FAIL (Major) | MUST |

### 3.5 Confirmation & Handoff (AN-05)

| Rule ID | Rule | Level |
|---|---|---|
| AN-REVIEW-18 | **Handoff Gate Check**: BOTH Requirement Gate PASS + Q&A Gate PASS + Human Approval MUST be satisfied before RD handoff. Missing any → FAIL (Major) | MUST |
| AN-REVIEW-19 | **Traceability Matrix 10-cols**: REQ-CONFIRMED MUST have complete 10-column matrix (per `shared/document-standard.md` §7). Missing column → FAIL (Major) | MUST |
| AN-REVIEW-20 | **No Orphan Links**: Traceability matrix MUST have no orphan (target without source or vice versa). Orphan → FAIL (Major) | MUST |
| AN-REVIEW-21 | **Self-check Complete**: All 13 self-check items (Step 06, AN-05.5) MUST be verified. Missing check → FAIL (Minor) | MUST |

---

### 3.6 AN-RV ↔ AN-REVIEW Mapping Table

The following table maps the **12 AN-RV Criteria** (Analysis Reviewer review areas) to the **21 AN-REVIEW Rules** for traceability. This enables the Reviewer to verify all 12 criteria are covered.

| AN-RV Criterion | Description | Covered by AN-REVIEW Rules | Applicable Artifact |
|---|---|---|---|
| **AN-RV-01** | **Reviewer Role & Boundary** — Reviewer knows role, scope, and must not create RD/BD/DD, make technical decisions, or self-approve | AN-REVIEW-01, 02, 03 | All |
| **AN-RV-02** | **Review Execution Guidance** — Reviewer has equivalent prompt/skill guidance (analyze-requirement review mode) | §2 Gate Mapping, §5.2 | All |
| **AN-RV-03** | **Input Artifacts** — Reviewer knows required inputs: REQ-CONFIRMED, QA Log, upstream REQ-INPUT, Q&A Confirmed | §5.1 Step 1 | REQ-CONFIRMED, QA |
| **AN-RV-04** | **Missing/Deviating/Contradictory/Self-Added Detection** — Detect orphan requirements, scope creep, contradictions, self-added content | AN-REVIEW-04, 09, 17, 19, 20 | REQ-CONFIRMED |
| **AN-RV-05** | **Unconfirmed Marked as Confirmed** — Detect AI self-confirmation, missing Human evidence on Confirmed items | AN-REVIEW-03, 15, 18 | REQ-CONFIRMED, QA |
| **AN-RV-06** | **Q&A Quality & Consistency** — 11 fields complete, options real, AI Rec ≠ Answer, Answerer Role correct | AN-REVIEW-10, 11, 12, 13, 14, 15, 16 | QA Log |
| **AN-RV-07** | **Confirmed Requirements & Traceability** — All requirements traced to Input + Q&A, 10-column matrix complete, no orphans | AN-REVIEW-04, 18, 19, 20 | REQ-CONFIRMED |
| **AN-RV-08** | **Distinct Criteria per Artifact** — Separate checklist Part A (Requirement) vs Part B (Q&A) applied correctly | §2 Gate Mapping, §4.1/4.2 | REQ-CONFIRMED, QA |
| **AN-RV-09** | **CORE Checklist Coverage** — All mandatory CORE criteria from approved checklists covered | `requirement-review-checklist.md` Part A (REQ-01 to 28), Part B (QA-01 to 11) | REQ-CONFIRMED, QA |
| **AN-RV-10** | **Review Output Completeness** — Finding format (8 fields), Report sections (7 sections per §9.2) | §6, §9.2, PHASE-REVIEW-03, 07 | Review Report |
| **AN-RV-11** | **Gate Decision Rules** — PASS/FAIL/NEED_HUMAN per shared standard, MUST FIX/NICE TO HAVE/DEFERRED classification | §7, shared/review-standard.md §5,6,6.1 | Gate Decision |
| **AN-RV-12** | **Reviewer Non-Interference** — Reviewer does not answer Q&A, fix Output, make business decisions, or Human Approve | AN-REVIEW-01, 02, 14, PHASE-REVIEW-01, 05 | All |

> **Note**: The 12 AN-RV criteria above are the Analysis Reviewer's review areas (per original S3.4 requirement). They are distinct from the 18 RV criteria used for this Independent Review (RV-01 to RV-18 in Independent Review report).

---

## 4. Analysis Quality Gates Definition

### 4.1 Requirement Gate

Criteria derived from **Approved for AI Review** sources: `requirement-review-checklist.md` Part A (REQ-01 to REQ-28), `shared/review-standard.md` §2 (Approved — Baseline), `analysis-standard.md` AN-05, AN-06 (Approved — In AI Review).

| Criterion | Check | Evidence Required | Source Rule |
|---|---|---|---|
| **Business Objective Clear** | REQ-CONFIRMED §2 Business Objective specific, measurable | Objective statement + stakeholder confirmation | REQ-05 |
| **Scope Defined** | In/Out Scope with reasons (AN-02.3) | Scope table with reason per item | REQ-06, REQ-07 |
| **Requirements Complete** | All FR/NFR/BR/CON/DR from Input + Q&A Confirmed | Traceability matrix: Input → Q&A → Requirement | REQ-01, AN-REVIEW-04 |
| **AC Measurable** | All AC Given/When/Then or quantitative | AC table validation | AN-REVIEW-06 |
| **NFR Testable** | All NFR have threshold/metric | NFR table validation | REQ-18, AN-REVIEW-07 |
| **BR Separated** | BR table with BR-ID, not in FR | BR table exists | REQ-03, AN-REVIEW-08 |
| **Data Requirements** | Logical, ownership, retention per template | Data table validation | REQ-16, AN-REVIEW-04 |
| **AuthZ Referenced** | Permission Matrix reference | AuthZ table validation | REQ-17 |
| **Out of Scope** | Explicit list with reasons | Out of Scope table | REQ-06, REQ-07 |
| **Input Readiness** | Stakeholder need/context exists and is sufficient to begin analysis. | Stakeholder input source documentation. | PHASE-REQ-01, AN-02.3 |
| **No Design Leakage** | No RD/BD/DD content (AN-REVIEW-01, 02) | Content scan | AN-REVIEW-01, 02 |
| **Traceability 10-cols** | Complete matrix per `document-standard.md` §7 | Matrix validation | AN-REVIEW-19, 20 |

### 4.2 Q&A Gate

Criteria derived from **Approved for AI Review** sources: `requirement-review-checklist.md` Part B (QA-01 to QA-11), `shared/review-standard.md` §2 (Approved — Baseline), `analysis-standard.md` AN-03, AN-04 (Approved — In AI Review).

| Criterion | Check | Evidence Required | Source Rule |
|---|---|---|---|
| **All Findings Addressed** | Every Gap Finding has Q&A or valid N/A | Checklist → Q&A mapping | REQ-09, REQ-10, AN-REVIEW-09, 10 |
| **11 Fields Complete** | All Q&A entries have 11 fields + Blocked Scope | Q&A table validation | REQ-22, AN-REVIEW-11 |
| **Options Real** | Options reflect real trade-offs (cost, complexity, infra, UX, security) | Options table validation | REQ-25, AN-REVIEW-12 |
| **AI Rec ≠ Answer** | AI Recommendation labeled, not Answer | Field validation | REQ-23, AN-REVIEW-13 |
| **Answerer Role Correct** | PO/Business Lead/Tech Lead/Security Lead/DBA | Role field validation | REQ-22, QA-06 |
| **Human Evidence** | Confirmed Q&A has Human confirmation evidence | Approval record / meeting minutes | REQ-23, AN-REVIEW-15 |
| **Impact Analysis** | Decision Impact Table for Confirmed Q&As | Impact table validation | REQ-24, AN-REVIEW-16 |
| **No Re-ask** | No duplicate Q&A for resolved issues | Q&A log scan | QA-11 |
| **Status Correct** | Open/Answered/Confirmed/Deferred per PHASE-REQ-07 | Status field validation | REQ-23, QA-11 |
| **Blocked Scope Specific** | Specific artifact/section blocked | Blocked Scope field validation | REQ-22, QA-08, AN-REVIEW-11 |

---

## 5. Review Process for Analysis

### 5.1 Review Flow

```
1. INPUT: REQ-CONFIRMED-D{domain}-{shortname}.md + QA-D{domain}-{shortname}.md
         + Upstream: Stakeholder input/source evidence or REQ-INPUT-D{domain}-{shortname}.md (if used; no separate Human Approval required)
         + Upstream: QA-D{domain}-{shortname}.md (Confirmed items)

2. REVIEWER: analyze-requirement skill (review mode) — MUST be DIFFERENT instance
   from Creator (PHASE-REVIEW-01)

3. EXECUTE:
   a. Run Requirement Gate checklist (Part A)
   b. Run Q&A Gate checklist (Part B)
   c. Verify Traceability Matrix (10 cols, no orphan)
   d. Verify Self-check 13 items completed
   e. Verify no design leakage (AN-REVIEW-01, 02)
   f. Verify Human Approval evidence on Q&A Confirmed

4. OUTPUT: Review Report (PASS/FAIL/NEED_HUMAN) with Findings

5. IF PASS:
   → Human Approver review (PHASE-REVIEW-05, 08)
   → Human Approval Record (7 fields)
   → Ready for RD Agent

6. IF FAIL/NEED_HUMAN:
   → Fix task (new revision)
   → Re-review ALL findings (old + new) per PHASE-REVIEW-06
```

### 5.2 Reviewer Separation (PHASE-REVIEW-01)

| Artifact | Creator | Reviewer |
|---|---|---|
| `REQ-CONFIRMED` | `analyze-requirement` (generation mode) | `analyze-requirement` (review mode) — DIFFERENT instance |
| `QA-D{domain}` | `analyze-requirement` (generation mode) | `analyze-requirement` (review mode) — DIFFERENT instance |

> **Enforcement**: Reviewer instance MUST NOT have write access to target artifact. Only produces Review Report.

---

## 6. Finding Format (per `review-report-template.md`)

| Field | Required | Description |
|---|---|---|
| Finding ID | Yes | `FIND-REQ-{NNN}` or `FIND-QA-{NNN}` |
| Severity | Yes | Critical / Major / Minor / NEED_HUMAN (per §4) |
| Affected ID | Yes | Artifact section, requirement ID, or Q&A ID |
| Upstream Expected | Yes | Requirement rule, template spec, or Q&A rule |
| Actual | Yes | Current artifact content |
| Impact | Yes | Business/technical/risk impact |
| Fix Proposal | Yes | Specific, actionable fix |
| Status | Yes | Open / Fixed / Verified / Closed |

---

## 7. Severity & Gate Decision (per `shared/review-standard.md` §4, §5, §6)

### 7.1 Severity Definitions

| Severity | Meaning | Gate Decision |
|---|---|---|
| **CRITICAL** | AI self-answer, data exposure, security bypass | FAIL |
| **MAJOR** | Missing required requirement, broken traceability, no Human evidence, classification error | FAIL |
| **MINOR** | Wording, presentation, missing self-check item (non-blocking) | PASS (documented) |
| **NEED_HUMAN** | Missing Human confirmation, ambiguous requirement, exception request | FAIL (blocks) |

### 7.2 Gate Decision Rules

| Rule | Description |
|---|---|
| **Overall PASS** | All applicable criteria PASS (Minor allowed with documented impact) |
| **Overall FAIL** | Any FAIL or NEED_HUMAN |
| **UNVERIFIED blocks** | Mandatory/CORE criterion UNVERIFIED → No Overall PASS |
| **Never lower severity** | No severity downgrade to pass gate |
| **Never N/A to hide gaps** | N/A requires valid justification |
| **No percentage PASS** | Each criterion needs evidence |

### 7.3 Finding Classification (per `shared/review-standard.md` §6.1)

| Fix Priority | Definition |
|---|---|
| **MUST FIX** | CRITICAL/MAJOR/NEED_HUMAN affecting mandatory gate; violates MUST-level rule; misses mandatory AC |
| **NICE TO HAVE** | MINOR not affecting mandatory criteria; presentation; optimization |
| **DEFERRED** | Human-authorized defer; out of scope for current phase; dependency not ready |

---

## 8. Traceability Requirements (per `shared/document-standard.md` §7)

### 8.1 Matrix 10 Columns

| Col | Name | Source → Target |
|---|---|---|
| 1 | Requirement | REQ-CONFIRMED ID |
| 2 | Q&A | QA-D{domain}-{nn} |
| 3 | RD / AC | RD-D{domain}-{nn} (Pending) |
| 4 | BD | BD-D{domain}-{nn} (Pending) |
| 5 | DD / API | DD-D{domain}-{nn} / OpenAPI (Pending) |
| 6 | Code / Migration | Code files / Migration scripts (Pending) |
| 7 | Test Case | TC-D{domain}-{nn} (Pending) |
| 8 | Execution Result | Test run ID (Pending) |
| 9 | Review / Approval Evidence | Review report + Approval record |
| 10 | Coverage / Gap | Coverage % / Gap description |

### 8.2 Traceability Validation

- **Backward**: Every Requirement → Input Template + Q&A Confirmed
- **Forward**: Every Requirement → RD/BD/DD placeholders (Pending)
- **Cross-ref**: Q&A Affected ID → Requirement ID
- **No orphan**: Every matrix cell has valid reference
- **Version sync**: Matrix Version in frontmatter matches upstream

---

## 9. Review Record & Approval (per PHASE-REVIEW-07, 08)

### 9.1 Review Report Location

`ai/reviews/analysis-requirement-{domain}-{shortname}-v{revision}.md`

### 9.2 Review Report Sections (Bắt buộc)

1. Scope / Artifact / Revision
2. Upstream Approved Inputs (IDs, versions, approval evidence)
3. Checklist Coverage (Requirement Gate + Q&A Gate)
4. Findings (per §6 format)
5. Fixes / Open Questions
6. Readiness: PASS / FAIL / NEED_HUMAN
7. Design-Ready Assessment (for RD handoff)

### 9.3 Human Approval Record (7 fields)

1. Stage/Scope/Version
2. Approver (thực tế, có thẩm quyền)
3. Timestamp + Timezone
4. Decision (Approve / Request Changes / Reject)
5. Review Link
6. Evidence
7. Accepted Minor / Conditions

---

## 10. Common Checklist Integration

Cross-cutting checks từ `common-review-checklist.md` áp dụng:

| Category | Check |
|---|---|
| Metadata | Document ID, Version, Status, Source, Related, Domain, Owner |
| ID Format | `REQ-INPUT-D{domain}-{shortname}`, `QA-D{domain}-{nn}`, `REQ-CONFIRMED-D{domain}-{shortname}` |
| Versioning | Draft 0.x → Baseline 1.0 on Human Approve only |
| Status Labels | Draft / Pending Review / Approved — In AI Review / Approved — Baseline |
| No Secrets | No real credentials, PII, keys |
| Terminology | Per `ai/context/glossary.md` |
| Document Standard | All `shared/document-standard.md` §5 requirements met |

---

## 11. Blocker Reporting (per GLOBAL-AI-16 to 24)

- Timebox 180s no meaningful progress → Stop, Blocker Report
- Same action fail 2× → Different approach or stop
- Blocker Report: `ai/blockers/BLOCKER-YYYYMMDD-NNN.md` per template
- State: **BLOCKED — WAITING FOR HUMAN DECISION**
- No auto rollback/commit/push

---

## 12. Versioning & Maintenance

- **Version**: Semantic (0.1 draft → 1.0 approved baseline)
- **Update**: Only on Human Approved baseline change
- **Traceability**: Changes logged in `../ai/context/decision-log.md` with Decision ID
- **No silent changes**: Only reflect Approved or Implemented state

---

## 13. Reference Status Table

| Artifact | Version | Status | Reference | Authority in S3.4 |
|---|---|---|---|---|
| `shared/review-standard.md` | 1.0 | **Approved — Baseline** | S2.6 | Binding (Gate definitions, Severity, Decision Rules) |
| `review-rules.md` | 1.3 | **Approved — In AI Review** | Phase 0 | Binding (Review process, Finding format, Re-review) |
| `requirement-rules.md` | 1.0 | **Approved** | Phase 0 | Binding (PHASE-REQ-01 to 20 referenced by AN rules) |
| `requirement-review-checklist.md` | 1.0 | **Approved for AI Review** | Phase 0 | Binding (Part A = Requirement Gate, Part B = Q&A Gate) |
| `quality-gates.md` | 1.1 | **Draft — Pending Human Approval** | Phase 0 | **Reference only (NOT binding authority)** |
| `review-report-template.md` | v1 | **Pending Human Approval** | Phase 0 | Reference (Finding format) |
| `traceability-matrix-template.md` | v1 | **Pending Human Approval** | Phase 0 | Reference (10-column matrix) |
| `analyze-requirement` Skill | — | **EXISTS — Pending Human Approval (UNVERIFIED)** | S2.4 | Reference (Skill review mode) |

---

## 14. Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| Independent Review PASS / 0.1 | **APPROVE S3.4** | Project Owner | 2026-12-10 Asia/Tokyo | 16/18 PASS initial; MF-01, MF-02 resolved; Final Targeted Re-review 8/8 PASS; File hash 26c6bd5b48e7c01269cb6f5a0494ad96eb174be8 verified; All MUST FIX closed; NICE TO HAVE deferred |
| Final Independent Review (S3.5) / 1.0 | **APPROVE ANALYSIS STANDARD V1.0** | Project Owner | 2026-12-10 Asia/Tokyo | S3.1–S3.4 PASS; S3.5 Demo Test PASS (Requirement Gate APPROVED, Q&A Gate APPROVED, Consolidation complete); 0 remaining MUST FIX; Deferred Minor accepted; Demo Evidence exported SHA-256 4f02614d0fad4fa28ffd3b59bcfc74a80b4fbac5103d0e3c85f36b298026900a |

---

## 15. Phụ lục: Mapping tới Phase 0 & Shared Standard

| S3.4 Section | Source | Content | Status |
|---|---|---|---|
| Scope & Gate Mapping (§2) | `shared/review-standard.md` §7 | Requirement + Q&A Gates | **Approved v1.0** |
| Analysis Rules (§3) | `analysis-standard.md` AN-01 to AN-06 | 21 Analysis-specific review rules | **Approved v1.0** (via AN rules) |
| Quality Gates (§4) | `requirement-review-checklist.md` Part A/B (Approved for AI Review); `shared/review-standard.md` §2 (Approved Baseline) | Requirement Gate + Q&A Gate criteria | **Approved for AI Review / Approved Baseline** |
| Review Process (§5) | `review-rules.md` PHASE-REVIEW-01 to 14 | Creator/Reviewer separation, evidence, re-review | **Approved — In AI Review** |
| Finding Format (§6) | `review-report-template.md` | 8-field finding format | **Pending Human Approval** |
| Severity/Gate Decision (§7) | `shared/review-standard.md` §4,5,6 | Severity, Decision Rules, Fix Priority | **Proposed/Pending** |
| Traceability (§8) | `shared/document-standard.md` §7 | 10-column matrix, validation rules | **Approved — Baseline** |
| Review Record (§9) | `review-rules.md` PHASE-REVIEW-07,08 | Report location, Human Approval 7 fields | **Approved — In AI Review** |
| Common Checklist (§10) | `shared/review-standard.md` §3 | `common-review-checklist.md` | **Approved for AI Review** |
| Blocker (§11) | `shared/review-standard.md` §10 | GLOBAL-AI-16 to 24 | **Approved** |

> **Lưu ý**: S3.4 **tham chiếu** Shared Review Standard và Phase 0 rules, **mở rộng** 21 quy tắc cụ thể cho Analysis (AN-REVIEW-01 đến 21). Không duplicate checklist chi tiết — chỉ liệt kê tiêu chí gate trong §4. **`ai/quality-gates.md` chỉ dùng làm tham chiếu Draft, không phải binding authority.**