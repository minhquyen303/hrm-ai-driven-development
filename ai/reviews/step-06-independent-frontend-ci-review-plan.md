# INDEPENDENT FRONTEND CI REVIEW PLAN — HRM STEP 06 (Phase A)

| Metadata | Value |
| --- | --- |
| Document ID | INDEPENDENT-FRONTEND-CI-REVIEW-PLAN |
| Version | 1.0 |
| Status | **Draft — Pending Human Approval** |
| Source | Step 06 Independent Review per Approved Execution Plan |
| Related Documents | [AGENTS.md](../AGENTS.md), [Frontend CI Implementation Report](frontend-ci-implementation-report.md), [CI Setup Branch Creation Report](ci-setup-branch-creation-report.md), [Final Baseline Verification Report](final-baseline-verification-report.md), [Independent Baseline Review Report](independent-baseline-review-report-step04.md), [Project Baseline Commit Push Report](project-baseline-commit-push-report.md), [Tech Stack Context](../context/tech-stack.md), [Project Status](../context/project-status.md) |
| Planning Date | 2026-12-07 |
| Reviewer | Independent Reviewer (Senior Frontend Engineer + QA + DevOps + Security) |

---

## Section 1 — Review Scope & Objectives

This Review Plan defines the independent verification of the **Frontend CI Foundation** implemented in Step 06. The candidate consists of **1 staged file** (`.github/workflows/ci.yml`) on branch `chore/setup-ci` at HEAD `46bdd1d02e24b04024be235b24f33f0bb446156f`, with staged tree ID to be verified at execution time.

**Objective**: Confirm the Frontend CI workflow is syntactically correct, semantically sound, secure, compatible with the actual frontend configuration, and ready for commit and push to trigger GitHub Actions validation.

**Scope Boundaries**:
- **IN SCOPE**: Frontend CI workflow (`.github/workflows/ci.yml`), its configuration, triggers, jobs, steps, permissions, security posture, and alignment with `frontend/package.json` scripts and tooling.
- **OUT OF SCOPE**: Backend CI (preserved in baseline commit `46bdd1d` for future step), Docker CI, E2E CI, Security Scans, Coverage Gates, AWS Deployment CI — all explicitly deferred per Implementation Report Section 7.
- **NO SOURCE CODE CHANGES**: Only the workflow YAML is modified; no frontend source, config, or lockfile changes.

---

## Section 2 — Review Items & Methods

| Review ID | Review Item | Verification Method | Commands / Evidence | Acceptance Criteria |
| --- | --- | --- | --- | --- |
| **RV-01** | Project Standards Compliance | 1. Verify workflow follows AGENTS.md conventions<br>2. Verify naming, structure, and documentation standards<br>3. Cross-reference with Project Rules (project-rules.md, git-rules.md, security-rules.md) | `cat .github/workflows/ci.yml`<br>`git diff --cached .github/workflows/ci.yml`<br>Compare with AGENTS.md §15 (git conventions) and §3 (core rules) | Workflow uses Conventional Commits job naming, minimal permissions, no hardcoded secrets, pinned action SHAs |
| **RV-02** | Execution Plan Compliance | 1. Verify implementation matches Step 06 Execution Plan (from Frontend CI Implementation Report)<br>2. Verify all FE-CI-01 through FE-CI-07 configured<br>3. Verify deferred items explicitly documented | Compare `ci.yml` with Implementation Report Section 3 table<br>Check FE-CI-01..08 mapping | All 7 mandatory checks (Checkout, Node.js Setup, Install, Lint, Type Check via Build, Build, Unit Tests) present and in correct order; E2E explicitly NOT CONFIGURED |
| **RV-03** | Workflow YAML Syntax | 1. Validate YAML syntax<br>2. Validate GitHub Actions schema (required fields, valid keys)<br>3. Verify no YAML anchors/aliases or complex constructs | `yamllint .github/workflows/ci.yml` (if available)<br>Visual inspection<br>GitHub Actions schema reference | Valid YAML; all required fields (`on`, `jobs`, `jobs.<id>.runs-on`, `jobs.<id>.steps`) present; no syntax errors |
| **RV-04** | Workflow Triggers | 1. Verify `push` triggers on `chore/setup-ci` and `main`<br>2. Verify `pull_request` triggers on `main`<br>3. Verify no `pull_request_target` or `workflow_dispatch` without reason | `cat .github/workflows/ci.yml \| grep -A 10 '^on:'` | Triggers exactly: `push: [chore/setup-ci, main]`, `pull_request: [main]`; no other triggers |
| **RV-05** | Node.js and Runner Compatibility | 1. Verify Node.js version 24 is LTS (Krypton, Maintenance LTS per nodejs.org)<br>2. Verify runner `ubuntu-latest` supports Node.js 24<br>3. Verify `package.json#engines` compatibility (`^20.19.0 || >=22.12.0` includes 24) | Check Node.js Release Schedule<br>`cat frontend/package.json \| grep -A 2 '"engines"'`<br>GitHub Actions runner images documentation | Node.js 24 is Maintenance LTS (EOL 2028-04-30); `engines` field satisfied; `ubuntu-latest` has Node.js 24 available via `setup-node` |
| **RV-06** | Package Manager and Lock File | 1. Verify `npm ci` used (not `npm install`)<br>2. Verify `package-lock.json` exists and is tracked<br>3. Verify `cache: 'npm'` with correct `cache-dependency-path` | `cat .github/workflows/ci.yml \| grep -A 5 'Install dependencies'`<br>`ls -la frontend/package-lock.json` | `npm ci` command; lockfile present at `frontend/package-lock.json`; cache path points to it |
| **RV-07** | Dependency Installation and Cache | 1. Verify `actions/setup-node` uses `cache: 'npm'`<br>2. Verify `cache-dependency-path: frontend/package-lock.json`<br>3. Verify `working-directory: frontend` default for job | `cat .github/workflows/ci.yml \| grep -B 5 -A 10 'setup-node'` | Cache configured correctly; dependency path matches actual lockfile location; working directory set at job level |
| **RV-08** | Working Directory | 1. Verify job-level `defaults.run.working-directory: frontend`<br>2. Verify all steps run in correct context<br>3. Verify no manual `cd frontend` needed | `cat .github/workflows/ci.yml \| grep -A 3 'defaults:'` | Job defaults set to `frontend`; all `run` commands execute from `frontend/` |
| **RV-09** | Lint Configuration | 1. Verify `npm run lint` command exists in `package.json`<br>2. Verify ESLint config (`eslint.config.js`) valid<br>3. Verify lint step is mandatory (no `continue-on-error`) | `cat frontend/package.json \| grep '"lint"'`<br>`cat frontend/eslint.config.js`<br>`cat .github/workflows/ci.yml \| grep -A 2 'Run ESLint'` | Script `"lint": "eslint ."` present; config valid flat config; step fails fast on error |
| **RV-10** | Type Check Configuration | 1. Verify Type Check is integrated in Build via `tsc -b`<br>2. Verify `tsconfig.json` references valid project config<br>3. Verify no separate Type Check step (COVERED_BY_BUILD) | `cat frontend/package.json \| grep '"build"'`<br>`cat frontend/tsconfig.json`<br>`cat frontend/vite.config.ts` | Build script runs `tsc -b && vite build`; `tsconfig.json` uses project references; no duplicate type check step |
| **RV-11** | Build Configuration | 1. Verify `npm run build` command<br>2. Verify Vite config valid for production build<br>3. Verify build step is mandatory | `cat frontend/package.json \| grep '"build"'`<br>`cat frontend/vite.config.ts`<br>`cat .github/workflows/ci.yml \| grep -A 2 'Build frontend'` | Build script present; Vite config has no dev-only settings that break CI; step fails fast |
| **RV-12** | Test Configuration | 1. Verify `npm run test` command runs `vitest run`<br>2. Verify Vitest config in `vite.config.ts` (test section)<br>3. Verify test step is mandatory; no tests skipped | `cat frontend/package.json \| grep '"test"'`<br>`cat frontend/vite.config.ts \| grep -A 10 'test:'`<br>`cat .github/workflows/ci.yml \| grep -A 2 'Run unit tests'` | Test script runs `vitest run`; config includes jsdom environment, setup files, include pattern; step fails fast |
| **RV-13** | Error Propagation | 1. Verify no `continue-on-error: true` on mandatory steps<br>2. Verify no `|| true` or shell tricks hiding exit codes<br>3. Verify job fails on any step failure | `cat .github/workflows/ci.yml \| grep -i 'continue-on-error'`<br>`cat .github/workflows/ci.yml \| grep '|| true'`<br>Visual inspection of all `run:` commands | Zero `continue-on-error: true`; zero exit code masking; all steps fail-fast |
| **RV-14** | Security and Permissions | 1. Verify `permissions: contents: read` at workflow level<br>2. Verify `persist-credentials: false` on checkout<br>3. Verify action SHAs pinned to specific commit hashes (v7)<br>4. Verify no secrets referenced in workflow<br>5. Verify no `pull_request_target` trigger | `cat .github/workflows/ci.yml \| grep -A 5 'permissions:'`<br>`cat .github/workflows/ci.yml \| grep -A 5 'actions/checkout'`<br>`cat .github/workflows/ci.yml \| grep 'uses:'` | Minimal permissions; credentials not persisted; both actions pinned to full SHA (v7.0.1, v7.2.0); no secrets; no `pull_request_target` |
| **RV-15** | CI Foundation Scope | 1. Verify only Frontend job exists (no Backend, Docker, E2E, Security jobs)<br>2. Verify Backend CI preserved in baseline commit `46bdd1d` for recovery<br>3. Verify scope matches "CI Foundation" — minimal viable pipeline | `cat .github/workflows/ci.yml \| grep 'jobs:' -A 50`<br>`git show 46bdd1d:.github/workflows/ci.yml \| grep 'jobs:' -A 50` | Single `frontend` job; baseline commit contains previous `frontend` + `backend` jobs; scope documented as Foundation |
| **RV-16** | Future Backend/Docker Extensibility | 1. Verify workflow structure allows adding jobs without refactor<br>2. Verify job ID `frontend` is stable for Required Status Checks<br>3. Verify no hardcoded assumptions preventing multi-job | `cat .github/workflows/ci.yml`<br>Visual inspection of job structure | Job ID is simple string; no matrix/strategy that would complicate adding jobs; permissions at workflow level allow extension |
| **RV-17** | Staged Candidate Integrity | 1. Verify current branch is `chore/setup-ci`<br>2. Verify HEAD matches baseline commit `46bdd1d02e24b04024be235b24f33f0bb446156f`<br>3. Verify staged tree ID computed<br>4. Verify only `.github/workflows/ci.yml` staged<br>5. Verify no untracked files accidentally staged | `git branch --show-current`<br>`git rev-parse HEAD`<br>`git write-tree`<br>`git diff --cached --name-only`<br>`git status --porcelain` | Branch = `chore/setup-ci`; HEAD = baseline commit; staged tree ID recorded; exactly 1 staged file; working tree clean except review artifacts |
| **RV-18** | Commit and Push Readiness | 1. Aggregate all RV results<br>2. Identify any BLOCKER findings<br>3. Confirm proposed commit message follows Conventional Commits<br>4. Confirm ready for push to trigger GitHub Actions | Review Results table (Section 3)<br>Proposed message: `ci: add frontend CI workflow with Node.js 24 LTS` | All RV = PASS; zero BLOCKER findings; commit message valid Conventional Commits (`ci` type); ready for push |

---

## Section 3 — Review Execution Sequence

| Phase | Action | Dependency |
| --- | --- | --- |
| **Phase A.1** | Read-only repository state capture (branch, HEAD, remote, status, staged tree ID) | None |
| **Phase A.2** | Workflow Structure Review (RV-01 to RV-05) | Phase A.1 |
| **Phase A.3** | Frontend Configuration Alignment Review (RV-06 to RV-12) | Phase A.1 |
| **Phase A.4** | Quality & Security Review (RV-13 to RV-14) | Phase A.1, A.2 |
| **Phase A.5** | Scope & Git Readiness Review (RV-15 to RV-18) | Phase A.1, A.2, A.3, A.4 |

---

## Section 4 — Evidence Collection Checklist

| Evidence Item | Source | Collected (Y/N) |
| --- | --- | --- |
| Staged tree ID (`git write-tree`) | Live repo | ☐ |
| Staged file list (`git diff --cached --name-only`) | Live repo | ☐ |
| Workflow YAML content | Live repo | ☐ |
| Frontend package.json scripts/config | Live repo | ☐ |
| ESLint, TypeScript, Vite, Vitest configs | Live repo | ☐ |
| Baseline commit workflow (for comparison) | Git history | ☐ |
| Security scan of workflow (secrets, pins) | Live repo | ☐ |
| Git status and branch verification | Live repo | ☐ |

---

## Section 5 — Constraints & Boundaries

- **Read-only**: No `git add`, `git commit`, `git push`, `git reset`, `git checkout`, file edits, or workflow modifications.
- **No secrets exposure**: Redact credential values in findings; reference only patterns/locations.
- **No auto-approval**: Final verdict = PENDING HUMAN APPROVAL.
- **Timebox**: 180 seconds per review item if stuck; escalate to BLOCKED per AI Governance Rules (GLOBAL-AI-16 to GLOBAL-AI-25).
- **No GitHub Actions execution**: Validation is static analysis only; actual GH Actions run occurs AFTER commit/push (Phase B of Step 06).
- **Deferred items are NOT blockers**: FIND-004, FIND-005–010 from Implementation Report are explicitly deferred and documented; they do not block this review.

---

## Section 6 — Approval Gate

**Required Human Decision**: `APPROVE STEP 06 REVIEW PLAN`

Upon approval, Phase B (Execute Independent Review) will commence using this plan.

---

## Approval Record

| Role | Decision | Date | Evidence |
| --- | --- | --- | --- |
| Independent Reviewer | Plan drafted | 2026-12-07 | This document |
| Human | **PENDING** | — | — |