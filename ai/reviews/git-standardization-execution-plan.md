# GIT STANDARDIZATION — EXECUTION PLAN (Step 03 Phase A)

| Metadata | Value |
| --- | --- |
| Document ID | GIT-STANDARDIZATION-PLAN |
| Version | 1.0 |
| Status | **Approved — Human Approved 2026-12-07** |
| Related Documents | ai/reviews/ci-step-01-baseline-inspection-report.md, ai/reviews/local-build-test-validation-report.md, ai/rules/global/git-rules.md |
| Planning Date | 2026-12-07 |
| Planner | AI Creator (Senior SW Engineer + DevOps) |
| Human Approval Date | 2026-12-07 |

---

## Section 1 — Git Repository Status (Verified)

| Item | Current State | Evidence |
| --- | --- | --- |
| Repository Root | `C:\Users\minhq\Downloads\HRM-Project\hrm-ai-driven-development` | `git rev-parse --show-toplevel` |
| Current Branch | `main` | `git branch -a` |
| Default Branch | `main` (remote HEAD → origin/main) | `git branch -a` |
| HEAD Commit | `5d43647` (Initial commit) | `git log --oneline -1` |
| Remote | `https://github.com/minhquyen303/hrm-ai-driven-development.git` | `git remote -v` |
| Working Tree | **Modified**: README.md<br>**Untracked**: 14 dirs/files | `git status --porcelain` |
| Staged Changes | None | `git status` |
| Branch Protection | Unknown (needs GitHub UI check) | Cannot verify locally |

---

## Section 2 — .gitignore Standardization Assessment

### 2.1 Current .gitignore Analysis

| Line | Pattern | Purpose | Status |
| --- | --- | --- | --- |
| 1-7 | `.env`, `.env.*`, `**/.env`, `**/.env.*`, `!.env.example` | Secrets exclusion | ✅ Correct |
| 8-9 | `*.pem`, `*.key` | Private keys | ✅ Correct |
| 10-16 | `**/node_modules/`, `**/dist/`, `**/coverage/`, `**/target/`, `**/test-results/`, `**/playwright-report/`, `**/*.tsbuildinfo` | Build/test artifacts | ✅ Correct |
| 17 | `*.log` | Application logs | ✅ Correct |
| 18-19 | `.idea/`, `.vscode/` | IDE files | ✅ Correct |
| 20-21 | `.DS_Store`, `Thumbs.db` | OS files | ✅ Correct |
| 23 | `.fake` | **Unclear purpose** | ⚠️ **Review needed** |

### 2.2 Validation Results

| Validation ID | Check | Expected | Actual | Result |
| --- | --- | --- | --- | --- |
| GI-01 | Frontend node_modules ignored | Yes | Yes (line 11) | ✅ PASS |
| GI-02 | Frontend dist/ ignored | Yes | Yes (line 12) | ✅ PASS |
| GI-03 | Frontend test-results/ ignored | Yes | Yes (line 15) | ✅ PASS |
| GI-04 | Frontend tsbuildinfo ignored | Yes | Yes (line 17) | ✅ PASS |
| GI-05 | Backend target/ ignored | Yes | Yes (line 14) | ✅ PASS |
| GI-06 | Backend surefire/failsafe reports ignored | Via `**/target/` | Yes | ✅ PASS |
| GI-07 | Coverage reports ignored | Yes (line 13) | Yes | ✅ PASS |
| GI-08 | Playwright reports ignored | Yes (line 16) | Yes | ✅ PASS |
| GI-09 | .env files ignored | Yes (lines 1-7) | Yes | ✅ PASS |
| GI-10 | .env.example NOT ignored | Yes (negation patterns) | Yes | ✅ PASS |
| GI-11 | Source code NOT ignored | No source patterns | Confirmed | ✅ PASS |
| GI-12 | Docs/specs NOT ignored | No doc patterns | Confirmed | ✅ PASS |
| GI-13 | Lock files NOT ignored | No lock file patterns | Confirmed | ✅ PASS |
| GI-14 | Maven wrapper NOT ignored | No wrapper patterns | Confirmed | ✅ PASS |
| GI-15 | Migration files NOT ignored | No migration patterns | Confirmed | ✅ PASS |
| GI-16 | Dockerfiles/Compose NOT ignored | No docker patterns | Confirmed | ✅ PASS |
| GI-17 | GitHub Actions NOT ignored | No workflow patterns | Confirmed | ✅ PASS |
| GI-18 | `.fake` pattern purpose | Documented | **Undocumented** | ⚠️ **REVIEW** |

### 2.3 Proposed Changes to .gitignore

| Action ID | Target | Change | Reason | Risk |
| --- | --- | --- | --- | --- |
| GI-A01 | Line 23 (`.fake`) | **Remove** or **document purpose** | Undocumented pattern; could be mistaken for test artifact | LOW — removal safe if unused |

---

## Section 3 — Secrets and Sensitive Data Assessment

### 3.1 Repository History Scan

| Check | Result | Details |
| --- | --- | --- |
| `.env` in history | **NEVER COMMITTED** | `git log --all --full-history -- .env` → empty |
| Hardcoded passwords in source | **NONE FOUND** | Only `${DB_PASSWORD}` env var usage |
| API keys/tokens in source | **NONE FOUND** | Grep scan clean |
| JWT secrets in source | **NONE FOUND** | — |
| AWS credentials in source | **NONE FOUND** | — |
| Private keys in source | **NONE FOUND** | — |
| Personal/business data | **NONE FOUND** | — |

### 3.2 Current Working Tree Findings

| Finding ID | File/Location | Type | Risk | Status |
| --- | --- | --- | --- | --- |
| SEC-001 | `.env` (local, ignored) | DB_PASSWORD=localdev123 | LOW — local only, ignored | ✅ SAFE |
| SEC-002 | `.github/workflows/ci.yml:56,95,104` | POSTGRES_PASSWORD=ci_test_password | MEDIUM — test-only credential in workflow YAML | ⚠️ **DEFERRED to Step 03 CI Setup** |
| SEC-003 | `backend/src/main/resources/application.yml:7` | `password: ${DB_PASSWORD}` | NONE — env var reference | ✅ CORRECT |

> **Note:** SEC-002 is FIND-004 from CI Baseline Inspection. Per GLOBAL-SEC-01, test-only ephemeral credentials in CI workflow are not "secrets in source code" but violate hygiene. **Resolution deferred to Step 03** (use GitHub Actions secrets).

---

## Section 4 — .gitattributes and Line Endings

### 4.1 Current .gitattributes

```gitattributes
* text=auto
*.sh text eol=lf
mvnw text eol=lf
*.cmd text eol=crlf
*.yml text eol=lf
*.yaml text eol=lf
```

### 4.2 Verification

| File | Expected | Actual | Result |
| --- | --- | --- | --- |
| `backend/mvnw` | LF | LF (POSIX shell script) | ✅ PASS |
| `backend/mvnw.cmd` | CRLF | CRLF (Windows batch) | ✅ PASS |
| `.github/workflows/ci.yml` | LF | LF (ASCII text) | ✅ PASS |
| `docker-compose.yml` | LF | LF (ASCII text) | ✅ PASS |
| `README.md` | LF | LF (ASCII text) | ✅ PASS |

### 4.3 Assessment

- Line endings are **correct and consistent** with `.gitattributes`
- Windows/Linux compatibility maintained
- Vietnamese/Japanese documentation encoding preserved (UTF-8)
- **No changes proposed** to `.gitattributes`

---

## Section 5 — Branch Strategy

### 5.1 Current State (per GLOBAL-GIT-05)

| Aspect | Status | Details |
| --- | --- | --- |
| Branch Strategy | **Pending Human Decision** | GLOBAL-GIT-05 level SHOULD |
| Proposed Model | Simple trunk-based | `main` (protected), `feature/{task-id}`, `fix/{issue-id}`, `release/{version}` |
| Current Branches | `main` only | `git branch -a` confirms |
| Branch Protection | Unknown (GitHub) | Rule GLOBAL-GIT-09a requires config |

### 5.2 Recommendation

**No branch creation at Step 03.** Per constraints, branch strategy enforcement waits for Human Decision on GLOBAL-GIT-05. Current `main` branch is acceptable for initial commit.

---

## Section 6 — Commit Convention

### 6.1 Current State (per GLOBAL-GIT-05)

| Aspect | Status | Details |
| --- | --- | --- |
| Commit Convention | **Pending Human Decision** | GLOBAL-GIT-05 level SHOULD |
| Proposed Convention | Conventional Commits | `feat:`, `fix:`, `docs:`, `refactor:`, `test:`, `chore:`, `ci:` + scope |
| Current Commits | 1 commit (`5d43647 Initial commit`) | Non-conventional |

### 6.2 Recommendation

**No convention enforcement at Step 03.** First commit will use descriptive message per best effort (per GLOBAL-GIT-05 pre-decision guidance). Convention enforcement starts after Human Decision.

---

## Section 7 — Working Tree Classification

| File/Group | Category | Recommended Action | Reason |
| --- | --- | --- | --- |
| `README.md` (modified) | PROJECT DOCUMENTATION | **INCLUDE** in initial commit | Substantial documentation update |
| `.agents/` | AI PROJECT STANDARDS | **INCLUDE** | 15 Skills (SKILL.md each) |
| `.env.example` | CONFIGURATION | **INCLUDE** | Safe template, no secrets |
| `.gitattributes` | CONFIGURATION | **INCLUDE** | Line ending rules |
| `.github/` | CI/CD CONFIGURATION | **INCLUDE** | GitHub Actions workflow |
| `.gitignore` | CONFIGURATION | **INCLUDE** | Ignore rules |
| `AGENTS.md` | AI PROJECT STANDARDS | **INCLUDE** | Project instructions |
| `ai/` | AI PROJECT STANDARDS | **INCLUDE** | Rules, Context, Templates, Checklists, Reviews, Quality Gates |
| `backend/` | SOURCE CODE | **INCLUDE** | Spring Boot application |
| `docker-compose.yml` | CONFIGURATION | **INCLUDE** | Local dev stack |
| `docs/` | PROJECT DOCUMENTATION | **INCLUDE** | Requirements, QA, RD, BD, Design, Reviews |
| `frontend/` | SOURCE CODE | **INCLUDE** | React TypeScript application |
| `infra/` | INFRASTRUCTURE CONFIG | **INCLUDE** | PowerShell local env scripts |
| `pilot/` | PROJECT DOCUMENTATION | **INCLUDE** | Empty placeholder (gitkeep) |
| `tests/` | TEST FILES | **INCLUDE** | E2E and integration test specs |
| `.env` | SENSITIVE FILE | **EXCLUDE** (ignored) | Contains local password |
| `backend/target/` | GENERATED ARTIFACT | **EXCLUDE** (ignored) | Build output |
| `frontend/dist/` | GENERATED ARTIFACT | **EXCLUDE** (ignored) | Build output |
| `frontend/node_modules/` | GENERATED ARTIFACT | **EXCLUDE** (ignored) | Dependencies |
| `frontend/test-results/` | GENERATED ARTIFACT | **EXCLUDE** (ignored) | Test output |
| `frontend/*.tsbuildinfo` | GENERATED ARTIFACT | **EXCLUDE** (ignored) | TS build cache |
| `vitest.config.debug.ts` | TEMPORARY FILE | **REMOVED** | Debug artifact (already deleted) |

---

## Section 8 — Execution Plan (Action Table)

| Action ID | Target File | Current Issue | Proposed Change | Reason | Risk | Validation |
| --- | --- | --- | --- | --- | --- | --- |
| **PLAN-01** | `.gitignore` | Line 23: undocumented `.fake` pattern | Remove line 23 (or document if purpose known) | Eliminate ambiguity; pattern not standard | LOW | `git check-ignore` confirms no impact |
| **PLAN-02** | (No file) | Quality Gates baseline not approved | **No action in Step 03** — requires separate Human Approval of `ai/quality-gates/` | Per FIND-002 baseline inspection | N/A | Human Approval gate |
| **PLAN-03** | (No file) | Git commit of all project files | **Prepare for Step 04** — stage all classified INCLUDE files | Per FIND-001 baseline inspection (ACT-001) | N/A | `git status` clean after commit |
| **PLAN-04** | (No file) | CI workflow hardcoded test password | **Deferred to Step 03 CI Setup** — use GitHub Actions secrets | Per FIND-004, GLOBAL-SEC-01 | N/A | Separate task |

### Files to Create/Modify (Phase B)
| File | Change Type | Description |
| --- | --- | --- |
| `.gitignore` | **MODIFY** | Remove undocumented `.fake` pattern (PLAN-01) |

### Files NOT to Modify
| File | Reason |
| --- | --- |
| Source code (`backend/src/`, `frontend/src/`) | Out of scope |
| `ai/rules/`, `ai/context/`, `ai/templates/`, `ai/checklists/` | Approved standards |
| `docs/`, `tests/` | Documentation and test specs |
| `docker-compose.yml`, `pom.xml`, `package.json` | Build configuration |
| `.github/workflows/ci.yml` | CI changes in Step 03 CI Setup, not here |

---

## Section 9 — Sensitive Data Findings Summary

| Finding ID | File/Location | Risk | Status | Required Action |
| --- | --- | --- | --- | --- |
| SEC-001 | `.env` (local) | LOW | IGNORED | None — already in .gitignore |
| SEC-002 | `.github/workflows/ci.yml` | MEDIUM | DEFERRED | Step 03 CI Setup: move to GitHub secrets |
| SEC-003 | `application.yml` | NONE | CORRECT | None — uses env var |

---

## Section 10 — Rollback Plan

| Scenario | Rollback Action |
| --- | --- |
| `.gitignore` change breaks build | `git checkout -- .gitignore` (restore from HEAD) |
| Accidental staging of sensitive file | `git reset HEAD <file>` (unstage) |
| Human rejects execution plan | No changes made — plan discarded |

---

## Section 11 — Blockers Requiring Human Confirmation

| Blocker | Finding ID | Required Decision |
| --- | --- | --- |
| Quality Gates baseline (`ai/quality-gates/`) approval | FIND-002 (Baseline) | **Separate Human Approval** before any gate enforcement |
| Git commit authorization (all project files) | FIND-001 (Baseline) | **Confirm roadmap handling** — commit in Step 04 per ACT-001 |
| Branch Strategy (GLOBAL-GIT-05) | GLOBAL-GIT-05 | **Human Decision** on proposed model |
| Commit Convention (GLOBAL-GIT-05) | GLOBAL-GIT-05 | **Human Decision** on Conventional Commits |

---

## Section 12 — Phase A Conclusion

| Item | Status |
| --- | --- |
| Mandatory Preparation | ✅ COMPLETE |
| Git Repository Inspection | ✅ COMPLETE |
| .gitignore Standardization | ✅ ASSESSED — 1 minor change (PLAN-01) |
| Secrets Inspection | ✅ COMPLETE — 1 deferred (SEC-002) |
| .gitattributes Validation | ✅ PASS — No changes |
| Branch Strategy | ✅ DOCUMENTED — Pending Human Decision |
| Commit Convention | ✅ DOCUMENTED — Pending Human Decision |
| Working Tree Classification | ✅ COMPLETE |
| Execution Plan Output | ✅ READY FOR REVIEW |

---

## NEXT STEP

**Awaiting: `APPROVE STEP 03 EXECUTION PLAN`**

Upon approval, Phase B will:
1. Execute PLAN-01 (remove `.fake` from .gitignore)
2. Verify no unintended changes
3. Prepare working tree for Step 04 commit (no commit in Phase B)
4. Self-check and produce final Git Standardization Report

---

## Approval Record

| Role | Decision | Date | Evidence |
| --- | --- | --- | --- |
| AI Creator | Plan drafted | 2026-12-07 | This document |
| Human | **PENDING** | — | — |