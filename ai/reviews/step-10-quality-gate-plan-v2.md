# Step 10 — CI Quality Gate Plan (Revised for Public Repository)

**Version:** 2.0 — Automated Quality Gate via Branch Protection  
**Date:** 2026-12-08  
**Status:** DRAFT — Pending Human Approval  
**Prerequisite:** Repository must be PUBLIC (see `repository-public-readiness-report.md`)

---

## 1. Repository Precondition Check (Post-Public)

| Item | Expected Value | Verification |
|------|----------------|--------------|
| Repository visibility | **PUBLIC** | `gh repo view --json visibility` |
| GitHub Plan | **FREE** (Personal) | Public repos get Branch Protection on Free |
| Current branch | `chore/setup-ci` | `git branch` |
| Working tree | Clean (tracked) | `git status` |
| Local main commit | `46bdd1d` (or new SHA after history rewrite) | `git rev-parse main` |
| Local chore/setup-ci commit | `89737c5` (or new SHA after history rewrite) | `git rev-parse chore/setup-ci` |
| Remote main commit | Synced with local | `git ls-remote origin main` |
| Remote chore/setup-ci commit | Synced with local | `git ls-remote origin chore/setup-ci` |
| **Approved CI Candidate Commit SHA** | `89737c51cc33c20cadc7af5ab8f93c8b2cda8490` (or new) | Step 09 Report |
| **Tested Base Commit SHA** | `46bdd1d02e24b04024be235b24f33f0bb446156f` (or new) | Step 09 Test Plan |
| Workflow file | `.github/workflows/ci.yml` (3 jobs) | Verified |
| Mandatory CI checks | Frontend CI, Backend CI, Docker CI | Step 09: 13/13 PASS |
| Approved deferred items | Docker Smoke Test → Deployment Design | Step 08 approval |
| Step 09 Test PR | Closed, not merged | PR #2 closed |

---

## 2. GitHub Capability Assessment (Public + Free)

| Capability | Status | Evidence |
|------------|--------|----------|
| Repository visibility | PUBLIC | Required for Free plan Branch Protection |
| GitHub Plan | FREE (Personal) | Public repos: Branch Protection ✅, Rulesets ✅ |
| Admin permissions | ✅ ADMIN | `viewerCanAdminister: true` |
| GitHub Actions | ✅ Available | 12+ runs executed |
| Branch Protection | ✅ **SUPPORTED** | Public repo on Free plan |
| Rulesets | ✅ **SUPPORTED** | Public repo on Free plan |
| Existing branch protection | None | Clean slate |
| Existing rulesets | None | Clean slate |
| Merge methods | Merge, Squash, Rebase | All available |
| Auto-merge | Available | **NOT USED** for this task |

**Conclusion:** **AUTOMATED QUALITY GATE: SUPPORTED** via Branch Protection (preferred over Rulesets for simplicity).

---

## 3. Official Pull Request Design

| Field | Value |
|-------|-------|
| **Base branch** | `main` |
| **Head branch** | `chore/setup-ci` |
| **Title** | `CI Foundation v1.0 — Establish HRM Continuous Integration` |
| **Draft** | No (Ready for Review) |
| **Auto-merge** | Disabled |

**PR Body Sections:**
1. **Objective**: Merge validated CI Foundation into main
2. **Scope**: `.github/workflows/ci.yml` + Maven wrapper, Dockerfiles, docker-compose.yml
3. **Changes**: Frontend CI (Node 24, ESLint, tsc, Vitest), Backend CI (Java 21, Maven verify+IT, Flyway), Docker CI (Compose build, verify)
4. **Test Evidence**: 13/13 Test Cases PASS (Run IDs documented)
5. **Security**: Pinned SHAs, minimal permissions, no secrets in workflow
6. **Deferred**: Docker Smoke Test → Deployment Design
7. **Approvals**: Step 09 Human Approved (2026-12-08)
8. **Verified Commit**: Candidate SHA from Step 09
9. **Run URLs**: Step 08 baseline (47968753613), Step 09 recovery (47984349202)
10. **Merge Checklist**: All 3 checks PASS, Manual review complete, Human Approval obtained

---

## 4. Required Status Checks (Exact Names from GitHub Actions)

| Check Name (Exact) | Job ID | Workflow | Verified in Step 09 |
|--------------------|--------|----------|---------------------|
| **Frontend CI** | `frontend` | HRM CI | ✅ 4 scenarios (Lint, Type, Build, Test) |
| **Backend CI** | `backend` | HRM CI | ✅ 4 scenarios (Compile, Unit, IT, Flyway) |
| **Docker CI** | `docker` | HRM CI | ✅ 2 scenarios (Frontend build, Backend build) |

**Validation:**
- ✅ Unique names (single workflow, no duplicates)
- ✅ Source: GitHub Actions (configurable as required checks)
- ✅ All run on `pull_request` to `main` trigger
- ✅ No `needs:` dependencies — independent parallel execution
- ✅ No `continue-on-error: true` — fail-fast verified
- ✅ No conditional `if:` skipping mandatory steps

---

## 5. Branch Protection Configuration (Single Mechanism)

**Mechanism:** **Branch Protection Rules** (not Rulesets — simpler for single branch)

**Target Branch:** `main`

### 5.1 Required Settings

| Setting | Value | Rationale |
|---------|-------|-----------|
| **Require a pull request before merging** | ✅ ON | Enforce PR workflow |
| **Require status checks to pass before merging** | ✅ ON | Core Quality Gate |
| **Require branches to be up to date before merging** | ✅ ON | Prevent stale merges |
| **Status checks required** | `Frontend CI`, `Backend CI`, `Docker CI` | Exact job names |
| **Required approving reviews** | **0** | Single developer project; Human Approval tracked in SDLC, not GitHub review |
| **Dismiss stale PR approvals when new commits pushed** | ✅ ON | Safety |
| **Require review from Code Owners** | ❌ OFF | No CODEOWNERS file |
| **Restrict who can dismiss PR reviews** | ❌ OFF | Single developer |
| **Do not allow bypassing the above settings** | ✅ ON | No admin bypass |
| **Allow force pushes** | ❌ OFF | GLOBAL-GIT-03 |
| **Allow deletions** | ❌ OFF | GLOBAL-GIT-03 |
| **Block creations** | ❌ OFF | Allow feature branches |

### 5.2 Ruleset Alternative (If Preferred)

If Rulesets preferred over Branch Protection:

| Ruleset Field | Value |
|---------------|-------|
| Name | `main-protection` |
| Target | `refs/heads/main` |
| Enforcement | `ACTIVE` |
| Rules | `required_status_checks` (3 checks), `required_pull_requests`, `non_fast_forward` (block force push), `deletion_restriction` |
| Bypass | None |
| Priority | Highest |

**Decision:** Use **Branch Protection** (simpler, well-understood, sufficient).

---

## 6. Public Repository CI Security

### 6.1 Fork Pull Request Handling

| Aspect | Configuration |
|--------|---------------|
| **Workflow trigger on fork PR** | ✅ Enabled (default for public repo) |
| **Secrets for fork PR** | ❌ **NOT PASSED** — GitHub automatically withholds secrets from fork PRs |
| **CI_DB_PASSWORD for fork PR** | ❌ Not available — workflow will fail at Backend CI (PostgreSQL auth) |
| **Required approval for external fork runs** | ✅ Default: first-time contributor requires approval |

**Implication:** External contributors cannot run full CI (Backend needs DB password). This is **correct and secure** — secrets not leaked.

### 6.2 Workflow Security Hardening (Already Implemented)

| Control | Status | Evidence |
|---------|--------|----------|
| Pinned action SHAs | ✅ | All `uses:` have full SHA comments |
| Minimal permissions | ✅ | `permissions: contents: read` |
| No `pull_request_target` | ✅ | Uses `pull_request` trigger |
| No secrets in workflow | ✅ | Only `${{ secrets.CI_DB_PASSWORD }}` |
| Non-root Docker users | ✅ | `USER hrm` in backend, nginx unprivileged |
| Fail-fast behavior | ✅ | No `continue-on-error` |

### 6.3 No Weakening for PASS

- ❌ Will NOT add `continue-on-error` to pass failing jobs
- ❌ Will NOT use `pull_request_target` to access secrets
- ❌ Will NOT skip mandatory checks
- ❌ Will NOT reduce required checks count

---

## 7. Automated Quality Gate Validation Test Plan

### 7.1 Test Cases (Must Demonstrate Automated Enforcement)

| Test ID | Objective | Method | Automated Evidence Required |
|---------|-----------|--------|----------------------------|
| **QG-TC-01** | Required Checks Configured | Query branch protection API | API returns 3 required checks |
| **QG-TC-02** | CI FAIL Blocks Merge | Create test PR with TC-CI-03 defect | Merge button disabled; "Required status check 'Frontend CI' failed" |
| **QG-TC-03** | CI PENDING Blocks Merge | Observe test PR during CI run | Merge button disabled; "Waiting for status checks" |
| **QG-TC-04** | Required Check Missing Blocks | Temporarily remove check from protection | Merge blocked; "Required status check 'Backend CI' not found" |
| **QG-TC-05** | Direct Push to Main Blocked | Attempt `git push origin main` | Push rejected: "protected branch" |
| **QG-TC-06** | Admin Bypass Disabled | Attempt bypass via API/UI | Bypass not available |
| **QG-TC-07** | Recovery — CI PASS Allows Merge | Fix defect, verify all PASS, merge allowed | Merge button enabled; all checks ✅ |
| **QG-TC-08** | Official PR Validation | Create official PR `chore/setup-ci` → `main` | All 3 checks PASS; ready for merge |

### 7.2 Test Execution Protocol

**Test Branch Strategy:**
- Create temporary branch from approved candidate: `test/quality-gate-validation`
- Apply single defect per test (reuse Step 09 patterns)
- Create **Draft PR** initially → convert to Ready for Review after CI failure confirmed
- **NO MERGE** of any test PR
- **NO FORCE PUSH** to main or chore/setup-ci
- Cleanup: Close test PR, delete test branch after evidence collected

**Evidence per Test:**
- PR number and URL
- Head SHA, Base SHA
- Workflow Run ID and URL
- GitHub API response for branch protection (`gh api repos/.../branches/main/protection`)
- Merge button state (screenshot or API: `mergeable_state`)
- Required check statuses (`gh pr checks <pr>`)

### 7.3 Distinction: Draft PR vs Branch Protection

| Scenario | Draft PR Block | Branch Protection Block |
|----------|----------------|-------------------------|
| CI fails | Merge disabled (Draft) | Merge disabled (Required check failed) |
| CI pending | Merge disabled (Draft) | Merge disabled (Waiting for checks) |
| **Evidence for Automated Gate** | ❌ NOT SUFFICIENT | ✅ REQUIRED |

**Only Branch Protection behavior counts as Automated Quality Gate evidence.**

---

## 8. Quality Gate Plan Output — Action Table

| Action ID | Operation | Target | Proposed Command/Config | Risk | Validation |
|-----------|-----------|--------|-------------------------|------|------------|
| **QG-01** | Verify Public Repo | GitHub Settings | `gh repo view --json visibility` | Low | `visibility: "PUBLIC"` |
| **QG-02** | Configure Branch Protection | `main` branch | `gh api -X PUT repos/minhquyen303/hrm-ai-driven-development/branches/main/protection --input protection.json` | Medium | API returns config with 3 required checks |
| **QG-03** | Create Official PR | `chore/setup-ci` → `main` | `gh pr create --base main --head chore/setup-ci --title "CI Foundation v1.0..." --body-file PR_BODY.md` | Low | PR created, CI triggers |
| **QG-04** | Execute QG-TC-01 | Verify protection | `gh api repos/.../branches/main/protection \| jq '.required_status_checks.contexts'` | Low | Returns `["Frontend CI","Backend CI","Docker CI"]` |
| **QG-05** | Execute QG-TC-02 | CI FAIL blocks | Create test PR with lint defect → wait for FAIL → verify merge blocked | Medium | `mergeable_state: "dirty"` or "checks_failed" |
| **QG-06** | Execute QG-TC-03 | CI PENDING blocks | Observe test PR during run → verify merge blocked | Low | `mergeable_state: "checking"` or "pending" |
| **QG-07** | Execute QG-TC-04 | Missing check blocks | Temporarily remove "Docker CI" from protection → verify blocked | Medium | API shows missing check error |
| **QG-08** | Execute QG-TC-05 | Direct push blocked | `git push origin main` from local | Medium | Push rejected |
| **QG-09** | Execute QG-TC-06 | Admin bypass disabled | Attempt bypass via API | Low | No bypass option |
| **QG-10** | Execute QG-TC-07 | Recovery allows merge | Fix test PR defect → verify PASS → merge enabled | Low | `mergeable_state: "clean"` |
| **QG-11** | Execute QG-TC-08 | Official PR validates | Verify official PR all checks PASS | Low | All 3 checks ✅ |
| **QG-12** | Cleanup Test Artifacts | Test PRs, branches | `gh pr close <test-pr>`, `git push origin --delete test/quality-gate-validation` | Low | No test PRs open, no test branches |
| **QG-13** | Generate Implementation Report | Documentation | Write `ci-quality-gate-implementation-report.md` | Low | Report complete |

**Protection JSON (protection.json):**
```json
{
  "required_status_checks": {
    "strict": true,
    "contexts": ["Frontend CI", "Backend CI", "Docker CI"]
  },
  "enforce_admins": true,
  "required_pull_request_reviews": {
    "required_approving_review_count": 0,
    "dismiss_stale_reviews": true
  },
  "restrictions": null,
  "allow_force_pushes": false,
  "allow_deletions": false,
  "block_creations": false
}
```

---

## 9. Parameters & Evidence

| Parameter | Value |
|-----------|-------|
| **Approved Candidate SHA** | `89737c51cc33c20cadc7af5ab8f93c8b2cda8490` (post-rewrite if applicable) |
| **Base SHA** | `46bdd1d02e24b04024be235b24f33f0bb446156f` (post-rewrite if applicable) |
| **GitHub Capability** | Public, Free, Branch Protection ✅ |
| **Existing Protection** | None |
| **Required Check Names** | `Frontend CI`, `Backend CI`, `Docker CI` |
| **Test Branch** | `test/quality-gate-validation` (new) |
| **Test PRs** | 2-3 Draft → Ready PRs (closed after) |
| **Estimated CI Runs** | ~6 runs |
| **Estimated Minutes** | ~60-90 min |
| **Remote Ops** | Branch protection API, PR create, push test branch, close PR |
| **Required Permissions** | Admin (available) |
| **Rollback** | Delete protection via API, close PRs, no main changes |
| **Evidence Location** | `ai/reviews/ci-quality-gate-implementation-report.md` |

---

## 10. Blocker Status

| Blocker | Status | Resolution |
|---------|--------|------------|
| Repository not public | **BLOCKED** | Requires SEC-001 remediation + Human public switch |
| Branch Protection unavailable | **RESOLVED** | Public repo enables on Free plan |
| Company email in history | **BLOCKED** | Must remediate per `repository-public-readiness-report.md` |

---

## 11. Approval Gate

**Required Human Authorizations:**

1. `APPROVE REPOSITORY PUBLIC SWITCH` — After SEC-001 remediation
2. `APPROVE STEP 10 QUALITY GATE PLAN v2` — This plan
3. `APPROVE FORCE PUSH FOR HISTORY REWRITE` — If Option A chosen in readiness report

**Execution Order:**
1. Remediate SEC-001 (history rewrite) + force-push with approval
2. Switch repository to PUBLIC
3. Rotate `CI_DB_PASSWORD`
4. **Then** execute Phase B of this plan

**Current Phase:** Phase A — Plan Creation (STOP HERE)

---

**DỪNG — CHỜ HUMAN APPROVAL:**

1. Xem `ai/reviews/repository-public-readiness-report.md` → Chọn Option A/B/C
2. Nếu Option A: Execute history rewrite + force-push
3. Switch repo to PUBLIC
4. `APPROVE STEP 10 QUALITY GATE PLAN v2`
5. Tiến hành Phase B