# Rule Remediation Plan v2 — HRM SDLC Rules

| Metadata | Giá trị |
|---|---|
| Document ID | RULE-REMEDIATION-PLAN-v2 |
| Version | 1.0 |
| Status | Draft — Pending Human Approval |
| Date | 2026-12-07 UTC+7 |
| Basis | Independent Rule Review v2 (`docs/reviews/rule-review-findings-v2.md`), Human Decisions NH-Q01 to NH-Q05 |

---

## 1. Remediation Plan Table

| Finding ID | File to Fix | Change Description | Impact | Verification Method |
|---|---|---|---|---|
| **FIND-RULES-v2-001** | `ai/rules/README.md` §2 | Update structure diagram: change "7 global" → "8 global", add `database-rules.md` to global list. Total: 8 global + 8 phases + 1 README = 17 files. | Fixes misleading file count; aligns §2 with §9 | Visual check: §2 diagram matches §9 table (17 files) |
| **FIND-RULES-v2-002** | `ai/rules/README.md` §9 | No change needed — §9 already correct (17 files listed). Verify synchronization after §2 fix. | Ensures consistency across README | Both §2 and §9 show 17 files |
| **FIND-RULES-v2-003** | `ai/rules/phases/coding-rules.md` PHASE-CODE-01 | Add to Verification Method: "Verify DD artifact has PHASE-DD-01 through DD-15 complete (review PASS + Human Approved per `quality-gates.md#dd`). Reference `phases/dd-rules.md`." | Enforces DD completeness gate before coding; closes gate bypass | Check: PHASE-CODE-01 text includes DD rules reference and quality-gates#dd |
| **FIND-RULES-v2-004** | `ai/rules/phases/review-rules.md` | Add `PHASE-REVIEW-13` (Manual Scenario Validation Framework): "Reviewer executes 6 Review Plan scenarios using checklist per scenario. Evidence recorded per scenario. Automated checks (file existence, broken refs, duplicate Rule IDs, metadata) encouraged where applicable. Manual validation acceptable per NH-Q02." | Addresses NH-Q02: manual validation with evidence allowed; no full automation required | Check: PHASE-REVIEW-13 exists with 6 scenarios, evidence requirement |
| **FIND-RULES-v2-005** | Multiple files (see §2) | Replace all `sdlc-rules.md` references with specific global/phases rule IDs. Add Exception Registry section to each rule file (if missing). Cross-reference `GLOBAL-CM-10` in Review Record sections. | Removes deprecated refs; adds exception tracking; enforces version policy | Grep: zero `sdlc-rules.md` refs in rules/checklists/templates/skills/prompts; Exception Registry present; GLOBAL-CM-10 cross-ref in Review Records |
| **FIND-RULES-v2-006** | `ai/rules/global/ai-governance-rules.md` | Add GLOBAL-AI-16 through GLOBAL-AI-25 (10 new rules) for: Timebox Control (120s), Retry Control (max 2), Loop Prevention, Checkpoint & Resume, File Integrity/UTF-8, Disk State Priority, Dependency Control, Deferred Issues Report, Quality Gate Enforcement (comprehensive), Anti-fabrication (comprehensive). Per NH-Q01 requirements. | Implements 10 missing execution control mechanisms | Check: 10 new rules present with Rule ID, Level=MUST, Verification Method; no duplicates of existing GLOBAL-AI-06, 08 |

---

## 2. Affected Approved Files & Change Request Requirements

| File | Current Status | Change Type | CR Required? | Reason |
|---|---|---|---|---|
| `ai/rules/README.md` | Approved — In AI Review | Minor (structure diagram + list sync) | **No** | Fixes internal inconsistency; no baseline rule change |
| `ai/rules/phases/coding-rules.md` | Approved — In AI Review | Minor (verification method enhancement) | **No** | Strengthens existing gate; no new rule |
| `ai/rules/phases/review-rules.md` | Approved — In AI Review | **Yes** (new PHASE-REVIEW-13) | **Yes** | Adds new rule — requires CR + Impact Analysis + Human Approval |
| `ai/rules/global/ai-governance-rules.md` | Approved — In AI Review | **Yes** (10 new rules GLOBAL-AI-16 to 25) | **Yes** | Adds 10 new rules — requires CR + Impact Analysis + Human Approval |
| Multiple rule files | Approved — In AI Review | Minor (reference updates, Exception Registry, version cross-ref) | **No** | Updates references to current rules; adds sections per NH-Q03, NH-Q05 |

**Files needing CR**: `review-rules.md`, `ai-governance-rules.md` (2 files)

**Files NOT needing CR**: `README.md`, `coding-rules.md`, and reference updates in other rules (14 files)

---

## 3. Execution Order

| Step | Action | Files | Depends On |
|---|---|---|---|
| 1 | Fix README §2 structure diagram + verify §9 sync | `README.md` | — |
| 2 | Update `sdlc-rules.md` references across all rule files, checklists, templates, skills, prompts | 14 rule files + checklists + templates + skills + prompts | Step 1 |
| 3 | Add Exception Registry section to each rule file (if missing) | 16 rule files | Step 2 |
| 4 | Cross-reference `GLOBAL-CM-10` in Review Record sections | 16 rule files | Step 3 |
| 5 | Enhance PHASE-CODE-01 verification method | `coding-rules.md` | Step 2 |
| 6 | Create CR for `review-rules.md` (PHASE-REVIEW-13) | `review-rules.md` | Step 4 |
| 7 | Create CR for `ai-governance-rules.md` (GLOBAL-AI-16 to 25) | `ai-governance-rules.md` | Step 4 |
| 8 | Execute CRs: Impact Analysis → Human Approval → Apply changes | 2 files | Steps 6, 7 |
| 9 | Re-review affected criteria only (Groups A, G, K) | Review report | Step 8 |
| 10 | Consistency check with Quality Gates v1.1 (NH-Q04) | `quality-gates.md` | Step 9 |

---

## 4. Rollback Method

| Step | Rollback Action |
|---|---|
| 1-5 | `git checkout -- <file>` (no CR, direct edits) |
| 6-8 | Revert CR commits via `git revert <commit>`; restore baseline versions from `ai/approvals/` records |
| 9 | Discard re-review; original review v2 stands |

---

## 5. Deferred Issues Status Update

| Issue ID | Description | Status Update |
|---|---|---|
| **DEF-001** | Quality Gates v1.1 Human Approval | **BLOCKED** — NH-Q04: Human deferred approval. Remediation Step 10 checks consistency only. |
| **DEF-002** | Prompt Creation Plan Approval | **UNCHANGED** — NH-Q02 deferred; independent of rule remediation. |
| **DEF-003** | 22 Prompts Approval | **BLOCKED** — Depends on DEF-001 (Quality Gates). |
| **DEF-004** | 3 Open Q&A D01 | **UNCHANGED** — Separate task; NH-Q04 deferred. |
| **DEF-005** | Docker Compose Verification | **UNCHANGED** — NH-Q06 deferred; requires Windows reboot. |
| **DEF-006** | Template Review Gate 1 | **UNCHANGED** — Parallel track; not blocked by rule remediation. |
| **DEF-007** | D01 BD Independent Review | **BLOCKED** — Depends on DEF-004 (Q&A resolution). |

---

## 6. Quality Gate Consistency Check (NH-Q04)

**Rules vs Quality Gates v1.1 alignment to verify after remediation:**

| Area | Rule Reference | Quality Gates Section | Check Required |
|---|---|---|---|
| DD Gate | `PHASE-CODE-01` → `quality-gates.md#dd` | `## dd` | Gate criteria match DD rules (PHASE-DD-01 to DD-15) |
| Code Gate | `PHASE-CODE-01` → `quality-gates.md#code` | `## code` | "Matches DD/domain/stack/policy" aligns with DD completeness |
| Review Gate | `PHASE-REVIEW-13` (new) | `## common` | Scenario validation method compatible |
| Change Gate | `GLOBAL-CM-03` (IA 8 dims) | `## change` | IA dimensions match |
| Deployment Gate | `PHASE-DEPLOY-01` to `09` | `## deployment-design`, `## deployment` | Gates align |
| Severity Defs | `PHASE-REVIEW-04` | `## decision` | Critical/Major/Minor/NEED_HUMAN identical |

**Circular Dependency**: Rules reference Quality Gates (Draft); Quality Gates reference Rules (Approved — In AI Review).
**Resolution**: Rules remediation proceeds using current Quality Gates v1.1 content as reference. Final Rule Approval **requires** Quality Gates Human Approval first (per NH-Q04).

---

## 7. Verification Checklist (Post-Remediation)

| Check | Method | Pass Criteria |
|---|---|---|
| README §2 = §9 = 17 files | Visual | Both sections list 8 global + 8 phases + 1 README |
| Zero `sdlc-rules.md` refs | `grep -r "sdlc-rules.md" ai/rules/ ai/checklists/ ai/templates/ .agents/skills/ ai/prompts/` | 0 matches |
| PHASE-CODE-01 references DD rules + quality-gates#dd | Read `coding-rules.md` | Text includes both references |
| PHASE-REVIEW-13 exists with 6 scenarios | Read `review-rules.md` | Rule present, 6 scenarios listed |
| GLOBAL-AI-16 to 25 exist | Read `ai-governance-rules.md` | 10 new rules with MUST level, verification methods |
| Exception Registry in all 16 rule files | Check each rule file | Section present (can be empty) |
| GLOBAL-CM-10 cross-ref in Review Records | Check each rule file | Reference present in Review Record table |

---

## 8. Approval Request

**Request**: APPROVE RULE REMEDIATION PLAN v2

**Scope**: Authorizes Steps 1-10 above. CR creation for `review-rules.md` and `ai-governance-rules.md` will be separate tasks with Impact Analysis.

**What this approval does NOT grant**:
- Permission to modify rule content without CR (for the 2 files needing CR)
- Permission to commit/push/merge
- Approval of Quality Gates v1.1 (separate Human decision)
- Approval of remediated rules (requires re-review + Human Approval after changes)

---

## Review & Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| RULE-REMEDIATION-PLAN-v2 / Draft 2026-12-07 | **PENDING** | — | — | Based on Rule Review v2 findings + Human Decisions NH-Q01 to NH-Q05 |