# CI Foundation Validation Test Plan — HRM Step 09

**Date:** 2026-12-08
**Author:** Senior QA Engineer / DevOps Engineer
**Status:** DRAFT — Pending Human Approval (Updated per REQUEST CHANGES)

---

## 1. Baseline Identification

| Item | Value |
|------|-------|
| **Local main commit** | `46bdd1d` (chore: establish project baseline before CI setup) |
| **Remote main commit** | `46bdd1d` (origin/main) — synchronized |
| **Local chore/setup-ci commit** | `89737c5` (fix(ci): correct Docker image verification and job summary) |
| **Remote chore/setup-ci commit** | `89737c5` (origin/chore/setup-ci) — synchronized |
| **Approved Step 08 commit SHA** | `89737c51cc33c20cadc7af5ab8f93c8b2cda8490` |
| **Approved Step 08 Tree ID** | `90a9c3b39c541597e19e2cf2ee46c556e9acff8d` |
| **Original Docker CI Commit (FAILURE)** | `2d31ab2` (ci: add docker build validation) — Run ID: 47966753414 (FAILURE) |
| **Fix Commit (SUCCESS)** | `89737c5` (fix(ci): correct Docker image verification and job summary) — Run ID: 47968753613 (SUCCESS) |
| **Workflow file path** | `.github/workflows/ci.yml` |
| **Latest verified successful Workflow Run** | Run ID: 47968753613 (success, all 3 jobs PASS) |
| **Working tree status** | **Tracked files: CLEAN** (no modifications). **Untracked files**: reports (`ai/reviews/*.md`), docs (`docs/*.md`), `actionlint*`, `LICENSE.txt`, `man/` — these are NOT part of repository baseline. |

**Verification:** chore/setup-ci HEAD matches Approved Step 08 commit (`89737c5`). main has not changed since baseline (`46bdd1d`). No staged changes. Untracked files do not affect CI execution.

**Final Human Approval STEP 08:** ✅ APPROVED (2026-12-08) — Per `final-docker-ci-verification-report-step08.md` Section 12.

---

## 2. Mandatory Jobs and Checks

| Job ID | Job Name | Mandatory Steps | Notes |
|--------|----------|-----------------|-------|
| `frontend` | Frontend CI | Lint (ESLint), Type Check + Build (tsc -b via npm run build), Unit Tests (Vitest 10/10) | 7 steps total |
| `backend` | Backend CI | PostgreSQL service healthy, Maven Build, Unit Tests (Surefire 3/3), Integration Tests (Failsafe 3/3), Flyway Validation | 8 steps + service |
| `docker` | Docker CI | Compose Config Validation, Frontend Image Build, Backend Image Build, Image Verification, Job Summary | 9 steps |

**Deferred Items (NOT mandatory for Step 09):**
- Smoke Test (Container startup/health) — **DEFERRED to Deployment Design** (per NEW-DOCKER-001, FIND-006 from Step 08)
- Node.js version sync (frontend: 22.22.0 vs CI: 24) — Documented in Step 08 (NEW-DOCKER-002)

---

## 3. Test Branch Strategy

| Item | Value |
|------|-------|
| **Current Test Branch** | `test/ci-foundation-validation` (HEAD: `b7b41fc` — contains TC-CI-03 to TC-CI-07 test commits from prior exploration) |
| **New Test Branch** | `test/ci-foundation-validation-v2` (to be created from Approved Step 08 commit) |
| **Base Commit for New Branch** | `89737c5` (Approved Step 08 fix commit on chore/setup-ci) |
| **Draft PR Base Branch** | `main` |
| **Draft PR Head Branch** | `test/ci-foundation-validation-v2` |
| **Draft PR Title** | `TEST ONLY — CI Foundation Validation — DO NOT MERGE` |
| **Auto-merge** | Disabled |

**Git History Protection — Mandatory:**
- ❌ NO `git reset --hard` on `chore/setup-ci`
- ❌ NO `git branch -D` on existing test branch
- ❌ NO `git push -f` on any branch
- ❌ NO history rewriting on `main` or `chore/setup-ci`
- ✅ Create NEW branch `test/ci-foundation-validation-v2` from `89737c5`
- ✅ Preserve existing `test/ci-foundation-validation` branch and its commits as historical evidence

**Existing Test Branch Analysis (`test/ci-foundation-validation` at `b7b41fc`):**
- Contains commits: TC-CI-03 (lint), TC-CI-04 (TypeScript), TC-CI-05 (Vitest), TC-CI-06 (Java unit), TC-CI-07 (Java integration)
- These commits were created during exploration phase but **no CI execution evidence exists** (branch not in workflow triggers)
- Intentional defects still present in those commits
- No Draft PR created yet
- **Reuse Decision**: Evidence NOT reusable — no baseline alignment, no CI runs, no execution evidence. New branch required.

---

## 4. Test Plan Table

### 4.1 Positive Tests

| Test ID | Objective | Precondition | Target File | Test Modification | Trigger | Expected Job/Step | Expected Result | Restoration |
|---------|-----------|--------------|-------------|-------------|-------------------|---------|-------------------|-----------------|-------------|
| **TC-CI-01** | Push Validation | chore/setup-ci at `89737c5` (already pushed) | N/A (existing run) | None | Existing push to chore/setup-ci (already done) | All 3 jobs: frontend, backend, docker | **SUCCESS** — All mandatory steps PASS | N/A (uses existing Run 47968753613) |
| **TC-CI-02** | Pull Request Validation | New test branch created from `89737c5` | N/A | None | PR created: test/ci-foundation-validation-v2 → main | All 3 jobs execute on PR trigger | **SUCCESS** — All mandatory steps PASS on PR trigger | Close Draft PR after validation |

### 4.2 Negative Tests (9 tests — TC-CI-03 through TC-CI-11)

| Test ID | Objective | Precondition | Target File (Verified Exists) | Test Modification (Single Defect) | Trigger | Expected Failed Job/Step | Expected Result | Restoration |
|---------|-----------|--------------|-------------------------------|-----------------------------------|---------|--------------------------|-----------------|-------------|
| **TC-CI-03** | Frontend Lint Failure | Test branch at baseline | `frontend/src/pages/HomePage.tsx` | Add unused variable: `const unused = 'lint-error';` inside component | Push to test branch → PR update | `frontend` / `Run ESLint` | **FAILURE** — ESLint reports unused variable error | Revert file change |
| **TC-CI-04** | TypeScript Failure | Test branch at baseline | `frontend/src/pages/HomePage.tsx` | Add type error: `const x: number = "string";` inside component | Push to test branch → PR update | `frontend` / `Build frontend (includes Type Check via tsc -b)` | **FAILURE** — `tsc -b` reports type mismatch (ESLint PASS, Type Check FAIL) | Revert file change |
| **TC-CI-05** | Frontend Test Failure | Test branch at baseline | `frontend/src/pages/HomePage.test.tsx` | Change assertion line 10: `'Backend Connected'` → `'Backend WRONG'` | Push to test branch → PR update | `frontend` / `Run unit tests (Vitest)` | **FAILURE** — Vitest reports assertion mismatch (1 of 10 tests fail) | Revert file change |
| **TC-CI-06** | Java Compilation Failure | Test branch at baseline | `backend/src/main/java/com/hrm/platform/health/HealthController.java` | Add syntax error: `invalid syntax;` inside `health()` method body | Push to test branch → PR update | `backend` / `Build, Unit Tests, Integration Tests, and Verify` (Maven compile phase) | **FAILURE** — Maven `compile` phase fails with syntax error | Revert file change |
| **TC-CI-07** | Backend Unit Test Failure | Test branch at baseline | `backend/src/test/java/com/hrm/platform/health/HealthControllerTest.java` | Change line 29: `isOk()` → `isServiceUnavailable()` in `anonymousHealthIsUpWithoutDetails` | Push to test branch → PR update | `backend` / `Build...` (Surefire phase) | **FAILURE** — Surefire reports 1 unit test failure (3 tests, 1 fail) | Revert file change |
| **TC-CI-08** | Database Integration Test Failure | Test branch at baseline | `backend/src/test/java/com/hrm/platform/health/PostgresHealthIT.java` | Change line 26: `hasSize(1)` → `hasSize(999)` in `postgresIsReachableAndFlywayAppliedExactlyOnce` | Push to test branch → PR update | `backend` / `Build...` (Failsafe phase) | **FAILURE** — Failsafe reports 1 integration test failure (3 tests, 1 fail) | Revert file change |
| **TC-CI-09** | Flyway Migration Validation Failure | Test branch at baseline | `backend/src/main/resources/db/migration/V1__verify_migration_pipeline.sql` | Change SQL to invalid: `INVALID SQL STATEMENT;` | Push to test branch → PR update | `backend` / `Build...` (Flyway `validate()` in integration test) | **FAILURE** — Flyway validation fails (validation runs in IT, not compile phase) | Revert file change |
| **TC-CI-10** | Frontend Docker Build Failure | Test branch at baseline | `frontend/Dockerfile` | Change line 6: `RUN npm run build` → `RUN npm run invalid-command` | Push to test branch → PR update | `docker` / `Build Docker images (frontend + backend)` | **FAILURE** — Docker build fails on frontend stage (build stage) | Revert file change |
| **TC-CI-11** | Backend Docker Build Failure | Test branch at baseline | `backend/Dockerfile` | Change line 9: `RUN ./mvnw -B -ntp verify` → `RUN ./mvnw -B -ntp invalid-goal` | Push to test branch → PR update | `docker` / `Build Docker images (frontend + backend)` | **FAILURE** — Docker build fails on backend stage (build stage) | Revert file change |

---

### 4.3 Expected Result Matrix (All Test Cases)

| Test ID | Expected Frontend CI | Expected Backend CI | Expected Docker CI | Expected Failed Step | Expected Error Pattern | Expected Skipped Steps | Expected Workflow Conclusion |
|---------|---------------------|---------------------|-------------------|---------------------|----------------------|----------------------|----------------------------|
| **TC-CI-01** | SUCCESS | SUCCESS | SUCCESS | — | — | None | SUCCESS |
| **TC-CI-02** | SUCCESS | SUCCESS | SUCCESS | — | — | None | SUCCESS |
| **TC-CI-03** | **FAILURE** (ESLint) | SKIPPED (no code change) | SKIPPED (no code change) | `frontend` / `Run ESLint` | `unused variable` / `no-unused-vars` | Build, Test steps skipped due to fail-fast | FAILURE |
| **TC-CI-04** | **FAILURE** (Type Check) | SKIPPED | SKIPPED | `frontend` / `Build frontend (tsc -b)` | `Type.*number.*assignable.*string` / `ts(2322)` | ESLint PASS, Test skipped | FAILURE |
| **TC-CI-05** | **FAILURE** (Vitest) | SKIPPED | SKIPPED | `frontend` / `Run unit tests (Vitest)` | `expect.*Backend Connected.*Backend WRONG` / assertion mismatch | Lint PASS, Build PASS | FAILURE |
| **TC-CI-06** | SKIPPED | **FAILURE** (compile) | SKIPPED | `backend` / Maven `compile` | `invalid syntax` / `cannot find symbol` / compile error | Test, verify skipped | FAILURE |
| **TC-CI-07** | SKIPPED | **FAILURE** (Surefire) | SKIPPED | `backend` / Surefire unit test | `status().isOk().*isServiceUnavailable` / assertion mismatch | Compile PASS, Failsafe skipped | FAILURE |
| **TC-CI-08** | SKIPPED | **FAILURE** (Failsafe) | SKIPPED | `backend` / Failsafe integration test | `hasSize(1).*hasSize(999)` / assertion mismatch | Compile PASS, Surefire PASS | FAILURE |
| **TC-CI-09** | SKIPPED | **FAILURE** (Flyway validate in IT) | SKIPPED | `backend` / Failsafe (Flyway `validate()`) | `Flyway.*validate.*failed` / `Migration.*checksum` / validation error | Compile PASS, Surefire PASS | FAILURE |
| **TC-CI-10** | SKIPPED | SKIPPED | **FAILURE** (frontend build) | `docker` / `Build Docker images` (frontend stage) | `npm run invalid-command` / `missing script` / build stage fail | Compose config PASS, backend not reached | FAILURE |
| **TC-CI-11** | SKIPPED | SKIPPED | **FAILURE** (backend build) | `docker` / `Build Docker images` (backend stage) | `invalid-goal` / `Unknown lifecycle phase` / build stage fail | Compose config PASS, frontend build PASS | FAILURE |
| **TC-CI-12** | SUCCESS | SUCCESS | SUCCESS | — | — | None | SUCCESS |
| **TC-CI-13** | N/A (local verify) | N/A | N/A | — | — | — | PASS |

> **Notes on "SKIPPED"**: Jobs still execute but early steps pass; failure occurs at target step. Downstream steps in same job are skipped due to fail-fast (no `continue-on-error`). Other jobs run independently (no `needs:`).

---

### 4.4 Recovery Tests

| Test ID | Objective | Precondition | Target File | Test Modification | Trigger | Expected Job/Step | Expected Result | Restoration |
|---------|-----------|--------------|-------------|-------------|-------------------|---------|-------------------|-----------------|-------------|
| **TC-CI-12** | Recovery Validation | After TC-CI-11 completed | All test files modified in TC-CI-03 to TC-CI-11 | Restore all files to baseline state (match `89737c5` tree ID `90a9c3b39c541597e19e2cf2ee46c556e9acff8d`) | Push recovery commit to test branch | All 3 jobs on PR | **SUCCESS** — All mandatory steps PASS | N/A (final state) |
| **TC-CI-13** | Repository Integrity | After TC-CI-12 | N/A | Verify: main unchanged (`46bdd1d`), chore/setup-ci unchanged (`89737c5`), workflow unchanged, no test mods in recovery snapshot | N/A (local verification) | N/A | **PASS** — All integrity checks pass | N/A |

---

## 5. Test Isolation Protocol

**Before Each Negative Test (TC-CI-03 to TC-CI-11):**
1. Restore all files to Approved Step 08 baseline (`git checkout 89737c5 -- <files>` or equivalent)
2. Verify `git diff 89737c5` shows **zero changes**
3. Apply **exactly one** intentional defect for current Test Case
4. Verify `git diff 89737c5` shows **only the current test modification**
5. Stage **only the modified test file** (`git add <specific-file>`)
6. Commit with message: `TEST ONLY: TC-CI-XX — <description>`

**After Each Negative Test:**
1. Wait for PR workflow run to reach terminal conclusion (SUCCESS/FAILURE)
2. Collect evidence: Run ID, URL, Job conclusions, Failed step, Error output
3. Record Test Case Verdict (PASS/FAIL/INCONCLUSIVE/BLOCKED)
4. Restore defect by committing reversion: `git checkout 89737c5 -- <file>` then commit
   - **Alternative**: Combine restoration + next defect in single commit if final snapshot contains only the new defect
   - **Never** use `git reset`, `git rebase`, or `git push -f`

**No overlapping defects**: Only one intentional defect exists at any time on the test branch.

---

## 6. Push and PR Validation

### TC-CI-01 — Push Validation
- Uses **existing successful Step 08 evidence** (Run 47968753613)
- **No new push** to `chore/setup-ci` required
- Baseline commit `89737c5` already pushed and validated

### TC-CI-02 — Pull Request Validation
- Create **Draft PR** from `test/ci-foundation-validation-v2` → `main`
- Verify:
  - ✅ Workflow triggers on `pull_request` to `main`
  - ✅ PR Head SHA matches test branch commit
  - ✅ Workflow execution Checkout SHA = PR Head SHA
  - ✅ PR Base SHA = `main` (`46bdd1d`)
  - ✅ `CI_DB_PASSWORD` available in same-repository PR (not fork)
  - ✅ Auto-merge **disabled**
  - ✅ **NO merge** of test PR under any circumstances
- Distinguish: CI failure detection ≠ merge blocking (Required Status Checks belong to Step 10+)
- If Required Status Checks not yet configured: record as `NOT_YET_VERIFIED`, do NOT modify repo settings

---

## 7. Deferred Docker Smoke Test

| Item | Status | Basis |
|------|--------|-------|
| **NEW-DOCKER-001** (Smoke Test in CI) | **DEFERRED** | Human Approval in Step 08 Execution Plan Section 4 |
| **FIND-006** (Docker build validated, smoke test deferred) | **ADDRESSED in Step 08** | Build validated; smoke test to Step 09/Deployment Design |
| **Step 09 Roadmap** | **NOT REQUIRED** | Step 09 = CI Foundation Validation only. Smoke Test = Deployment Design Step (per Step 08 approval) |
| **Action** | **EXCLUDE from Step 09** | No smoke test execution in this plan. Document as deferred with approved basis. |

---

## 8. Resource Estimation (Corrected)

| Metric | Estimate | Basis |
|--------|----------|-------|
| **Negative Tests** | **9** (TC-CI-03 to TC-CI-11) | Not 10 — TC-CI-09 is Flyway validation failure, distinct from migration execution |
| **Positive Test Runs** | 2 (TC-CI-01 existing + TC-CI-02 PR) | |
| **Recovery Test Runs** | 1 (TC-CI-12) | |
| **Total CI Runs** | **~12** | 1 existing + 1 PR creation + 9 negative + 1 recovery |
| **Expected Runner Minutes** | ~120-180 min | Each run ~8-12 min (3 parallel jobs) |
| **Maximum Timeout-Based Minutes** | ~360 min | 12 runs × 30 min (sum of job timeouts) |
| **GitHub Actions Quota** | **TO BE VERIFIED** | Check repo Settings → Actions → Quota before execution. Do NOT assume free tier sufficient. |

---

## 9. Recovery and Cleanup

| Requirement | Verification Method |
|-------------|---------------------|
| Final Recovery Tree matches Approved Tree ID | `git log -1 --format=%T test/ci-foundation-validation-v2` == `90a9c3b39c541597e19e2cf2ee46c556e9acff8d` |
| Final Recovery CI: All 3 jobs PASS | PR workflow run conclusion = SUCCESS, all job conclusions = SUCCESS |
| main branch unchanged | `git rev-parse main` == `46bdd1d02e24b04024be235b24f33f0bb446156f` |
| chore/setup-ci unchanged | `git rev-parse chore/setup-ci` == `89737c51cc33c20cadc7af5ab8f93c8b2cda8490` |
| Workflow file unchanged | `git diff 89737c5 -- .github/workflows/ci.yml` == empty |
| No test modifications in recovery | `git diff 89737c5` == empty |
| Draft PR not merged | PR state = CLOSED (not MERGED) |
| Test commits preserved | Branch `test/ci-foundation-validation-v2` and `test/ci-foundation-validation` retained |
| No history rewriting | No force push, no reset on protected branches |

**Cleanup Plan (Post-Validation):**
1. Close Draft PR via `gh pr close <number>` (do NOT use `--delete-branch` until Human approves)
2. Switch back to `chore/setup-ci`
3. Verify working tree clean on `chore/setup-ci`
4. Preserve ALL evidence: this test plan, run URLs, commit SHAs, log excerpts, screenshots
5. Do NOT delete local or remote test branches until Human approves cleanup
6. Do NOT rewrite Git history

---

## 10. Security and Quality Validation Checklist

| Check ID | Review Item | Method | Expected |
|----------|-------------|--------|----------|
| SQ-01 | Workflow syntax | `actionlint .github/workflows/ci.yml` | PASS (no errors) |
| SQ-02 | Workflow triggers | Review `on:` section | push: chore/setup-ci, main; pr: main |
| SQ-03 | Action sources & SHAs | Review `uses:` lines | All pinned to full SHA (v7.0.1, v7.2.0, v6.3.0) |
| SQ-04 | Runner versions | Review `runs-on:` | `ubuntu-latest` (pinned via runner image) |
| SQ-05 | Job dependencies | Review `needs:` | None (all parallel) |
| SQ-06 | Permissions | Review `permissions:` | `contents: read` (minimal) |
| SQ-07 | Mandatory checks | Review job steps | All 3 jobs have required steps |
| SQ-08 | Continue-on-error | Grep for `continue-on-error: true` | None found |
| SQ-09 | Conditional job skipping | Review `if:` conditions | Only Job Summary has `if: always()` |
| SQ-10 | Test counts | Verify test commands | Frontend: `npm run test` (10); Backend: `verify -Pintegration` (3+3) |
| SQ-11 | Build artifact deps | Review Dockerfile COPY | No CI artifact dependencies |
| SQ-12 | PostgreSQL isolation | Review service config | Dedicated service container per backend job |
| SQ-13 | Docker security | Review Dockerfiles | Non-root users, pinned bases, no secrets |
| SQ-14 | Secrets in workflow | Review env vars | Only `${{ secrets.CI_DB_PASSWORD }}` used |
| SQ-15 | Timeout & error propagation | Review timeouts, no `|| true` | All jobs have timeout; fail-fast |
| SQ-16 | Extensibility | Review structure | Jobs independent, ready for domain jobs |

---

## 11. Execution Details

### 11.1 Git Commands (No History Rewriting)

```bash
# 1. Create NEW test branch from Approved Step 08 commit (no force, no reset on protected branches)
git checkout 89737c5 -b test/ci-foundation-validation-v2
git push origin test/ci-foundation-validation-v2

# 2. Create Draft PR (via gh CLI or manual UI)
gh pr create --base main --head test/ci-foundation-validation-v2 \
  --title "TEST ONLY — CI Foundation Validation — DO NOT MERGE" \
  --draft

# 3. For each Negative Test (TC-CI-03 to TC-CI-11):
git checkout test/ci-foundation-validation-v2
# Restore baseline first (if not first test):
git checkout 89737c5 -- <previous-test-file>
# Apply single defect:
# ... edit specific file ...
# Verify diff:
git diff 89737c5
# Stage only the test file:
git add <specific-file>
git commit -m "TEST ONLY: TC-CI-XX — <description>"
git push origin test/ci-foundation-validation-v2
# Wait for PR workflow run, verify failure, collect evidence

# 4. Recovery (TC-CI-12):
git checkout test/ci-foundation-validation-v2
# Restore ALL files to baseline:
git checkout 89737c5 -- .
# Verify clean diff:
git diff 89737c5  # should be empty
git add -A
git commit -m "TEST ONLY: TC-CI-12 — Recovery to baseline"
git push origin test/ci-foundation-validation-v2
# Verify PR workflow PASS

# 5. Cleanup (after Human approval):
# gh pr close <pr-number>  (keep branch)
# git checkout chore/setup-ci
```

### 11.2 Evidence Collection (Per Test Case)

- Workflow Run ID and URL
- Commit SHA that triggered the run (PR Head SHA)
- Base SHA (main)
- Job conclusions (frontend, backend, docker)
- Failed step name and error output (for negative tests)
- Screenshot or log excerpt showing expected failure reason
- Test Case Verdict: PASS / FAIL / INCONCLUSIVE / BLOCKED / NOT_APPLICABLE / DEFERRED

### 11.3 Test Execution Order

1. **TC-CI-01** — Verify existing push run (already complete: Run 47968753613)
2. **TC-CI-02** — Create test branch + Draft PR, verify PR workflow PASS
3. **TC-CI-03** through **TC-CI-11** — Execute sequentially (one error at a time)
   - After each: verify failure, collect evidence, revert change via commit
4. **TC-CI-12** — Recovery commit, verify all PASS, tree ID matches
5. **TC-CI-13** — Final integrity verification
6. **Cleanup** — Close Draft PR, return to chore/setup-ci (await Human approval for branch deletion)

---

## 12. Blockers and Risk Mitigation

| Blocker | Mitigation |
|---------|------------|
| GitHub CLI not available in session | Provide manual commands for Human to execute via terminal/UI |
| PR workflow doesn't trigger | Verify `pull_request` trigger on `branches: [main]` in workflow; check PR base branch |
| Base branch (main) changes during testing | Verify main commit hash before/after each test; pause if changed |
| Flaky test infrastructure | Re-run failed negative test once if INCONCLUSIVE; document |
| Docker build timeout | Current 20 min timeout sufficient; builds take ~1-2 min |
| GitHub Actions quota exceeded | Check quota BEFORE execution; pause if near limit |
| CI_DB_PASSWORD not available in PR | Same-repo PR has access; verify in first PR run |

---

## 13. Approval Gate

**Required Human Authorization:** `APPROVE STEP 09 TEST PLAN`

After approval, proceed to Phase B — Execute CI Validation.

---

*Test Plan Version: 2.0 (Updated per REQUEST CHANGES)*  
*Baseline Commit: 89737c51cc33c20cadc7af5ab8f93c8b2cda8490*  
*Approved Tree ID: 90a9c3b39c541597e19e2cf2ee46c556e9acff8d*  
*Workflow: .github/workflows/ci.yml (HRM CI)*  
*Latest Verified Run: https://github.com/minhquyen303/hrm-ai-driven-development/actions/runs/47968753613*  
*Failed Run (2d31ab2): https://github.com/minhquyen303/hrm-ai-driven-development/actions/runs/47966753414*