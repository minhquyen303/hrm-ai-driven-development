# STEP 03 INDEPENDENT GIT STANDARDIZATION REVIEW PLAN — HRM

**Review ID:** REVIEW-STEP03-GIT-STANDARDIZATION  
**Version:** 1.0  
**Status:** **Approved — Human Approved 2026-12-07**  
**Phase B Authorized:** 2026-12-07 — Executor performed Git Standardization, Independent Review completed  
**Phase B Completed:** 2026-12-07 — Independent Review Verdict: PASS  
**Reviewer:** Independent Reviewer (Senior Git, DevOps, Security Engineering)  
**Date:** 2026-12-07 UTC+7  

---

## 1. Input Documents Reviewed

| Document | Version | Status | Location |
|---|---|---|---|
| AGENTS.md | — | Approved — In AI Review | Root |
| Global Rules (8 files) | v1.0-v1.2 | Approved — In AI Review | `ai/rules/global/` |
| Project Context (11 files) | v1.0 | Approved/Approved — In AI Review | `ai/context/` |
| Step 01 Baseline Inspection Report | 1.1 | **Approved — Human Approved 2026-12-07** | `ai/reviews/ci-step-01-baseline-inspection-report.md` |
| Step 01 Independent Review Report | 1.1 | **Approved — Human Approved 2026-12-07** | `ai/reviews/independent-baseline-review-report.md` |
| Step 02 Local Validation Report | 1.0 | **Approved — Human Approved 2026-12-07** | `ai/reviews/local-build-test-validation-report.md` |
| Step 02 Independent Review Report | 1.0 | **Approved — Human Approved 2026-12-07** | `ai/reviews/independent-local-validation-review-report.md` |
| Git Rules (GLOBAL-GIT) | 1.1 | Approved — In AI Review | `ai/rules/global/git-rules.md` |
| Security Rules (GLOBAL-SEC) | 1.1 | Approved — In AI Review | `ai/rules/global/security-rules.md` |
| Current Git State | — | Live | `git status`, `git ls-files`, `git check-ignore` |
| Repository Files | — | Live | `.gitignore`, `.gitattributes`, `.github/workflows/ci.yml`, `.env.example` |

> **Note:** No "Git Standardization Report" or "Step 03 Execution Plan" exists yet. The Executor will perform Git Standardization per this Review Plan's expectations, then produce the report for independent review. This Review Plan defines what the Independent Review will verify once the Executor completes the work.

---

## 2. Current Repository State (Baseline)

| Item | Current State | Evidence |
|---|---|---|
| **Tracked Files** | 1 file: `README.md` | `git ls-files` |
| **Untracked Directories/Files** | 14 items: `.agents/`, `.env.example`, `.gitattributes`, `.github/`, `.gitignore`, `AGENTS.md`, `ai/`, `backend/`, `docker-compose.yml`, `docs/`, `frontend/`, `infra/`, `pilot/`, `tests/` | `git status` |
| **Modified Files** | `README.md` (substantial updates) | `git diff README.md` |
| **Current Branch** | `main` (up to date with origin) | `git status` |
| **Current Commit** | `5d43647` (Initial commit) | `git log --oneline -1` |
| **Remote** | `https://github.com/minhquyen303/hrm-ai-driven-development.git` | `git remote -v` |
| **.gitignore** | Comprehensive (secrets, build outputs, node_modules, target/, IDE, keys) | File content reviewed |
| **.gitattributes** | Line endings: `text=auto`, shell scripts LF, Maven wrapper LF, Windows cmd CRLF, YAML LF | File content reviewed |
| **CI Workflow** | `.github/workflows/ci.yml` exists with hardcoded `ci_test_password` | File content reviewed |

---

## 3. Review Plan Matrix

| Review ID | Review Item | Verification Method | Evidence Source | Read-Only Git Commands |
|---|---|---|---|---|
| **RV-01** | AGENTS.md & Project Standards Compliance | Verify Git workflow follows GLOBAL-GIT rules; no auto-commit/push; focused changes | Executor Report, git log, git status | `git log --oneline -10`, `git status`, `git diff --stat` |
| **RV-02** | Git Repository Status Accuracy | Cross-reference Executor's reported status with actual `git status`, `git ls-files`, `git diff` | Executor Report §Git Status, live repo | `git status`, `git ls-files`, `git diff --name-only`, `git diff --stat` |
| **RV-03** | Execution Plan Compliance | Verify each action in Executor Report matches approved Execution Plan scope | Executor Report vs (future) Execution Plan | `git diff --name-only` (verify only planned files changed) |
| **RV-04** | .gitignore Completeness | Verify patterns cover: secrets (.env, .pem, .key), build outputs (node_modules, dist, target, test-results), IDE (.idea, .vscode), OS files; test with `git check-ignore` | `.gitignore` file, Executor Report, `git check-ignore -v <file>` | `git check-ignore -v .env`, `git check-ignore -v node_modules`, `git check-ignore -v target`, `git ls-files --ignored --exclude-standard` |
| **RV-05** | Important Files Not Ignored by Mistake | Verify source code, lock files, wrappers, migrations, docs, config templates NOT ignored | `.gitignore`, `git ls-files --others --ignored --exclude-standard` | `git ls-files --others --ignored --exclude-standard \| head -50` |
| **RV-06** | Generated/Sensitive Files Not Tracked | Verify no build artifacts, dependencies, secrets, local config in tracked files | `git ls-files`, Executor Report security scan | `git ls-files`, `git check-ignore -v <sensitive-file>` |
| **RV-07** | Secrets & Sensitive Data Assessment | Scan for: hardcoded passwords, tokens, API keys, JWT keys, DB credentials in tracked files AND history; check CI workflow for test credentials | Executor Report security scan, `git log --all --full-history --grep=secret`, `git grep -i password\|token\|secret\|key` (tracked only) | `git grep -i "password\|secret\|token\|apikey\|apikey" -- "*.yml" "*.yaml" "*.json" "*.java" "*.ts" "*.tsx" "*.xml" "*.properties" "*.yml.example"` (tracked files only) |
| **RV-08** | Git Attributes, Encoding, Line Endings | Verify `.gitattributes` handles: shell scripts (LF), Maven wrapper (LF), Windows cmd (CRLF), YAML (LF), text=auto; check encoding for VN/JP | `.gitattributes`, file command on sample files | `git check-attr -a -- <file>`, `file <sample-file>` |
| **RV-09** | Branch Strategy | Verify branch naming aligns with GLOBAL-GIT-05 (pending Human Decision); current state: only `main` | Executor Report, `git branch -a` | `git branch -a` |
| **RV-10** | Commit Convention | Verify commits follow Conventional Commits (after Human Decision per GLOBAL-GIT-05) or best-effort before decision | Executor Report, `git log --oneline --format="%s"` | `git log --oneline --format="%s" -20` |
| **RV-11** | Working Tree Classification | Categorize each untracked item: source code, config, docs, build artifacts, test files, secrets, other; recommend include/exclude for baseline | Executor Report classification, `git status --porcelain` | `git status --porcelain`, `find . -maxdepth 1 -type f -not -path "./.git/*" \| sort` |
| **RV-12** | Unauthorized Changes | Verify no files modified outside Execution Plan scope; no history rewrite; no force push | Executor Report, `git diff`, `git log --oneline`, `git reflog` | `git diff --name-only`, `git log --oneline -5`, `git reflog -5` |
| **RV-13** | Recommended Commit Scope for Baseline | Define: what to include in initial baseline commit (Step 04), what to exclude, what needs Human review, security blockers | Executor Report classification, security assessment | N/A (analysis only) |
| **RV-14** | Readiness for Step 04 (Baseline Commit) | Assess: all security issues resolved, .gitignore complete, no sensitive data tracked, commit scope defined, Human approvals obtained | Executor Report, all above RVs | N/A (assessment) |

---

## 4. Evidence Gap Analysis (Pre-Review)

| Gap | Description | Impact | Resolution in Review |
|---|---|---|---|
| **No Step 03 Execution Plan** | Executor hasn't produced Execution Plan yet | Cannot verify RV-03 compliance until plan exists | Review Plan will note this; compliance verified against plan once available |
| **No Git Standardization Report** | Executor hasn't performed standardization work yet | All RVs depend on Executor Report as primary evidence | Review executed AFTER Executor produces report |
| **Git History Scan for Secrets** | Only 1 commit (initial); no history to scan | Low risk for historical exposure | Verify current tracked files only; note limitation |
| **CI Workflow Hardcoded Password** | `ci_test_password` in `.github/workflows/ci.yml` | GLOBAL-SEC-01 violation (even for test) | Must be addressed in Standardization (use GitHub secrets) |

---

## 5. Proposed Read-Only Verification Commands

### 5.1 Git Configuration & Status
```bash
# Repository state
git status
git ls-files
git status --porcelain
git branch -a
git log --oneline -10
git reflog -5
git remote -v

# Diff verification
git diff --name-only
git diff --stat
```

### 5.2 .gitignore Verification
```bash
# Test ignore patterns
git check-ignore -v .env
git check-ignore -v frontend/node_modules
git check-ignore -v backend/target
git check-ignore -v .github/workflows/ci.yml

# List all ignored files
git ls-files --ignored --exclude-standard

# List untracked files (should match ignored + intentional untracked)
git ls-files --others --exclude-standard
```

### 5.3 Security Scan (Tracked Files Only)
```bash
# Scan for secret patterns in tracked files
git grep -i "password\|secret\|token\|apikey\|api_key\|private_key\|access_key" -- "*.yml" "*.yaml" "*.json" "*.java" "*.ts" "*.tsx" "*.xml" "*.properties" "*.yml.example" 2>/dev/null || echo "No matches"

# Check CI workflow specifically
cat .github/workflows/ci.yml | grep -i password
```

### 5.4 Git Attributes & Encoding
```bash
# Check attributes
git check-attr -a -- mvnw
git check-attr -a -- frontend/package.json
git check-attr -a -- backend/src/main/java/com/hrm/platform/health/HealthController.java

# Sample file encoding
file README.md
file backend/mvnw
file frontend/package.json
```

### 5.5 Working Tree Classification
```bash
# Top-level inventory
find . -maxdepth 1 -type f -not -path "./.git/*" | sort
find . -maxdepth 2 -type d -not -path "./.git/*" -not -path "./frontend/node_modules*" -not -path "./backend/target*" | sort
```

---

## 6. Acceptance Criteria

| Criterion | Definition |
|---|---|
| **Git Configuration = PASS** | No unauthorized changes; only Execution Plan scope modified; git history clean |
| **Gitignore Validation = PASS** | All secrets, build artifacts, dependencies, IDE files ignored; no source/config/docs incorrectly ignored; `git check-ignore` confirms |
| **Security Readiness = PASS** | No secrets in tracked files; CI workflow uses GitHub secrets (not hardcoded); .env ignored; .env.example has placeholders only |
| **Project Standards Compliance = PASS** | Follows GLOBAL-GIT rules (no auto-commit, focused changes, best-effort commit convention pre-decision); follows GLOBAL-SEC rules |
| **Branch Strategy = PASS** | Only `main` branch exists (no feature branches yet); aligns with GLOBAL-GIT-05 pending decision |
| **Commit Convention = PASS** | Best-effort Conventional Commits or clear descriptive messages (pre-GLOBAL-GIT-05 decision) |
| **Baseline Scope Defined = PASS** | Clear INCLUDE/EXCLUDE/HUMAN REVIEW classification for all untracked items; security blockers resolved |
| **Ready for Step 04 = YES** | All above PASS; no security blockers; Human approvals for Git baseline commit and Quality Gates obtained |

---

## 7. Risk Assessment

| Risk | Likelihood | Impact | Mitigation in Review |
|---|---|---|---|
| Hardcoded `ci_test_password` in CI workflow committed | HIGH | MEDIUM (test-only but violates GLOBAL-SEC-01 hygiene) | RV-07 must flag; require GitHub secret before baseline commit |
| Executor modifies files outside scope | LOW | HIGH | RV-12 verifies `git diff --name-only` matches plan |
| .gitignore misses sensitive pattern | MEDIUM | HIGH | RV-04, RV-06 verify with `git check-ignore` |
| Executor auto-commits without Human instruction | LOW | HIGH (violates GLOBAL-GIT-02) | RV-01, RV-12 verify no commits made |
| Line ending issues Windows ↔ Linux CI | MEDIUM | MEDIUM | RV-08 verifies `.gitattributes` config |

---

## 8. Human Approval Request

**Request:** APPROVE STEP 03 REVIEW PLAN

**Scope:** This plan authorizes Phase B — Independent Review of Git Standardization once the Executor completes the work and produces the Git Standardization Report. Review will use read-only Git commands only.

**What this approval does NOT grant:**
- Permission to modify any files, Git config, or Git index
- Permission to commit, push, merge, create branches, or rewrite history
- Permission to scan Git history beyond current commit (only 1 commit exists)
- Approval of the Git Standardization Report itself (separate gate)
- Auto-advancement to Step 04

---

## 9. Next Steps After Approval

1. **Executor** performs Git Standardization per AGENTS.md, GLOBAL-GIT, GLOBAL-SEC
2. **Executor** produces **Git Standardization Report** and **Step 03 Execution Plan**
3. **Independent Reviewer** executes this Review Plan (Phase B)
4. **Independent Reviewer** produces **Independent Git Standardization Review Report**
5. Present for **APPROVE STEP 03 — GIT STANDARDIZATION**

---

**File Path:** `ai/reviews/step-03-independent-git-standardization-review-plan.md`  
**Reviewer:** Independent Reviewer (Senior Git, DevOps, Security Engineering)  
**Date:** 2026-12-07 UTC+7