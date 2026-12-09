# INDEPENDENT PROJECT BASELINE REVIEW PLAN — HRM STEP 04 (Phase A)

| Metadata | Value |
| --- | --- |
| Document ID | INDEPENDENT-BASELINE-REVIEW-PLAN |
| Version | 1.0 |
| Status | **Draft — Pending Human Approval** |
| Source | Step 04 Independent Review per Approved Execution Plan |
| Related Documents | [Project Baseline Plan](project-baseline-plan.md), [Project Baseline Preparation Report](project-baseline-preparation-report.md), [CI Baseline Inspection Report](ci-step-01-baseline-inspection-report.md), [Local Build & Test Validation Report](local-build-test-validation-report.md), [Git Standardization Report](git-standardization-report.md) |
| Planning Date | 2026-12-07 |
| Reviewer | Independent Reviewer (Senior SW Engineer + QA + DevOps + Security) |

---

## Section 1 — Review Scope & Objectives

This Review Plan defines the independent verification of the **Project Baseline Candidate** prepared in Step 04 Phase B. The baseline consists of **281 staged files** (1 modified + 280 new) on branch `main` at HEAD `5d43647`, with staged tree ID to be verified at execution time.

**Objective**: Confirm the baseline is safe, complete, and ready for commit and push to `origin/main`.

---

## Section 2 — Review Items & Methods

| Review ID | Review Item | Verification Method | Commands / Evidence | Acceptance Criteria |
| --- | --- | --- | --- | --- |
| **RV-01** | Project Standards Compliance | 1. Verify all 16 global/phase rule files staged<br>2. Verify AI Standards structure (rules, context, templates, checklists, prompts, skills, quality-gates, reviews)<br>3. Cross-reference AGENTS.md routing table | `git diff --cached --name-only \| grep -E 'ai/rules/|ai/context/|ai/templates/|ai/checklists/|ai/prompts/|.agents/skills/|ai/quality-gates/|ai/reviews/'`<br>`git diff --cached AGENTS.md` | All 8 global + 8 phase rules staged; all AI Standards directories present; AGENTS.md references valid |
| **RV-02** | Baseline Scope Completeness | 1. Compare staged files vs Baseline Plan Section 8 (278 enumerated + 2 additional)<br>2. Verify no critical source/config files missing<br>3. Verify documentation coverage | `git diff --cached --name-only \| sort > staged.txt`<br>Compare with plan list<br>`git diff --cached --name-only \| grep -E 'backend/src/|frontend/src/|docker-compose|pom.xml|package.json'` | All 280 files from plan + `.github/workflows/.gitkeep` + `.github/workflows/ci.yml` present; all source/config/doc categories covered |
| **RV-03** | Approved File Scope | 1. Verify only INCLUDE-category files staged<br>2. Verify no EXCLUDE-category files staged<br>3. Cross-reference Git Standardization Report Section 7 | `git diff --cached --name-only \| grep -E '\.env$|target/|dist/|node_modules/|\.tsbuildinfo|\.log$|\.idea/|\.vscode/'` | Zero matches for excluded patterns; all staged files match INCLUDE groups |
| **RV-04** | Staged Files Accuracy | 1. Verify staged tree ID matches Preparation Report<br>2. Verify file count (281 expected)<br>3. Verify no unintended modifications | `git write-tree`<br>`git diff --cached --name-only \| wc -l`<br>`git diff --cached README.md` | Tree ID matches; count = 281; only README.md modified (pre-existing change) |
| **RV-05** | Excluded Files Validation | 1. Verify `.env` not staged<br>2. Verify build artifacts not staged<br>3. Verify IDE configs not staged | `git diff --cached --name-only \| grep '^\.env$'`<br>`git diff --cached --name-only \| grep -E 'backend/target/|frontend/dist/|frontend/node_modules/'`<br>`git check-ignore -v .env` | `.env` absent from staged; all build/IDE paths absent; `.env` confirmed ignored |
| **RV-06** | Secrets and Sensitive Data | 1. Scan staged diff for passwords, tokens, API keys, JWT secrets<br>2. Scan for private keys (*.pem, *.key)<br>3. Verify only env var refs (${DB_PASSWORD}) and test-only CI password | `git diff --cached \| grep -iE 'password|secret|token|apikey|jwt' \| grep -v '\${DB_PASSWORD}\|ci_test_password'`<br>`git diff --cached --name-only \| grep -E '\.pem$|\.key$'`<br>`git diff --cached backend/src/main/resources/application.yml \| grep password` | Zero real secrets; only `${DB_PASSWORD}` env var ref in application.yml; `ci_test_password` only in CI workflow (documented deferred) |
| **RV-07** | Git History Security | 1. Verify `.env` never committed<br>2. Verify no sensitive files in history<br>3. Verify initial commit only contains safe files | `git log --all --full-history -- .env`<br>`git log --all --full-history -- '*secret*' '*password*' '*key*' -- '*.pem' '*.key'`<br>`git show --name-only 5d43647` | `.env` never committed; no secrets in history; initial commit clean |
| **RV-08** | Build and Test Evidence | 1. Verify Step 02 evidence is current (no relevant changes since)<br>2. Verify test fixes from FIND-001 are staged<br>3. Confirm no re-validation needed for staged changes | Compare staged files vs Step 02 validation scope<br>`git diff --cached --name-only \| grep -E 'setup\.ts|HomePage\.test\.tsx|health\.test\.ts'`<br>Review Local Build & Test Validation Report Section 7 | All 3 test fix files staged; no source code changes requiring re-test; Step 02 evidence current |
| **RV-09** | Documentation Approval Status | 1. Verify all AI Standards docs show "Approved" or "Approved — In AI Review"<br>2. Verify Quality Gates baseline approval status<br>3. Verify project docs (requirements, RD, BD, QA) have approval records | `git diff --cached ai/rules/global/*.md \| grep -E 'Status.*Approved'`<br>`git diff --cached ai/quality-gates/*.md \| grep -E 'Status.*Approved'`<br>`git diff --cached docs/requirements/d01-auth-requirement.md` | Global/phase rules: Approved — In AI Review; Quality Gates: Human Approved 2026-12-07 (per Preparation Report); D01 docs: Approved |
| **RV-10** | Git Configuration | 1. Verify `.gitignore` cleaned (no `.fake`)<br>2. Verify `.gitattributes` present<br>3. Verify no local git config anomalies | `git diff --cached .gitignore`<br>`git diff --cached .gitattributes`<br>`git config --local --list` | `.gitignore` clean; `.gitattributes` staged; no anomalous local config |
| **RV-11** | Branch and Remote Readiness | 1. Verify current branch = `main`<br>2. Verify HEAD = `5d43647`<br>3. Verify remote `origin` = GitHub URL<br>4. Verify target branch = `main` | `git branch`<br>`git log --oneline -1`<br>`git remote -v`<br>Baseline Plan Section 7 | Branch = main; HEAD = 5d43647; origin = https://github.com/minhquyen303/hrm-ai-driven-development.git; target = main |
| **RV-12** | Unauthorized Changes | 1. Verify no files modified beyond README.md<br>2. Verify no new files outside approved scope<br>3. Verify no submodule/link changes | `git diff --cached --name-only \| grep -v '^README.md$' \| grep -E '^M '`<br>`git diff --cached --name-only \| grep -v -f <(cat plan-include-list.txt)` | Zero modified files except README.md; all staged files in approved scope; no submodules |
| **RV-13** | Commit Message | 1. Verify proposed message follows Conventional Commits<br>2. Verify message matches approved convention from Step 03 | Baseline Plan Section 7<br>Git Standardization Report Section 6 | Message = `chore: establish project baseline before CI setup`; type `chore` valid; scope implicit |
| **RV-14** | Baseline Candidate Identity | 1. Record reviewed branch, HEAD, staged tree ID<br>2. Record approved file scope<br>3. Record intended remote and target branch | `git branch`<br>`git log --oneline -1`<br>`git write-tree`<br>`git remote -v`<br>Baseline Plan Sections 7, 8 | All identity attributes recorded and match plan |
| **RV-15** | Commit and Push Readiness | 1. Aggregate all RV results<br>2. Identify any BLOCKER findings<br>3. Confirm no mandatory corrections pending | Review Results table (Section 3)<br>Review Findings table (Section 4) | All RV = PASS; zero BLOCKER findings; zero mandatory corrections |

---

## Section 3 — Review Execution Sequence

| Phase | Action | Dependency |
| --- | --- | --- |
| **Phase A.1** | Read-only repository state capture (branch, HEAD, remote, status) | None |
| **Phase A.2** | Scope Review (RV-01 to RV-05) | Phase A.1 |
| **Phase A.3** | Security Review (RV-06 to RV-07) | Phase A.1 |
| **Phase A.4** | Quality Review (RV-08 to RV-09) | Phase A.2 |
| **Phase A.5** | Git Readiness Review (RV-10 to RV-15) | Phase A.1, A.2, A.3, A.4 |

---

## Section 4 — Evidence Collection Checklist

| Evidence Item | Source | Collected (Y/N) |
| --- | --- | --- |
| Staged tree ID (`git write-tree`) | Live repo | ☐ |
| Staged file list (`git diff --cached --name-only`) | Live repo | ☐ |
| Security scan output | Live repo | ☐ |
| Git history scan output | Live repo | ☐ |
| Step 02 test evidence currency | Report cross-ref | ☐ |
| Documentation approval status | Staged files | ☐ |
| Git configuration diffs | Staged files | ☐ |
| Commit message verification | Plan document | ☐ |

---

## Section 5 — Constraints & Boundaries

- **Read-only**: No `git add`, `git commit`, `git push`, `git reset`, `git checkout`, file edits
- **No secrets exposure**: Redact credential values in findings; reference only patterns/locations
- **No auto-approval**: Final verdict = PENDING HUMAN APPROVAL
- **Timebox**: 180 seconds per review item if stuck; escalate to BLOCKED per AI Governance Rules

---

## Section 6 — Approval Gate

**Required Human Decision**: `APPROVE STEP 04 REVIEW PLAN`

Upon approval, Phase B (Execute Independent Review) will commence using this plan.

---

## Approval Record

| Role | Decision | Date | Evidence |
| --- | --- | --- | --- |
| Independent Reviewer | Plan drafted | 2026-12-07 | This document |
| Human | **PENDING** | — | — |