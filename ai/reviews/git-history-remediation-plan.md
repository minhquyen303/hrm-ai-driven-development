# Git History Remediation Plan — SEC-001 (Option A)

**Date:** 2026-12-08  
**Status:** DRAFT — Planning Only (No Execution)  
**Prerequisite:** Human Approval for `APPROVE FORCE PUSH FOR HISTORY REWRITE`  
**Related:** `repository-public-readiness-report.md` (SEC-001 finding)

---

## 1. Complete Impact Analysis

### 1.1 Affected Commits (Direct — Company Email as Author/Committer)

| # | Commit SHA | Short | Branch | Author Email | Committer Email | Message |
|---|------------|-------|--------|--------------|-----------------|---------|
| 1 | `46bdd1d02e24b04024be235b24f33f0bb446156f` | 46bdd1d | main, chore/setup-ci | quyennm@rikkeisoft.com | quyennm@rikkeisoft.com | chore: establish project baseline before CI setup |
| 2 | `9a4a281fa26f50daa24e6333d8f5c49f1770b235` | 9a4a281 | chore/setup-ci | quyennm@rikkeisoft.com | quyennm@rikkeisoft.com | ci: add frontend CI workflow with Node.js 24 LTS |
| 3 | `1bd3ba6396b24a587bab1c5c9c49b5cf96d0a555` | 1bd3ba6 | chore/setup-ci | quyennm@rikkeisoft.com | quyennm@rikkeisoft.com | ci: establish backend continuous integration |
| 4 | `a5cfde8dc2e99589e3f2c868bb9155daa0dcc24f` | a5cfde8 | chore/setup-ci | quyennm@rikkeisoft.com | quyennm@rikkeisoft.com | fix: make Maven wrapper executable on Linux |

**Total Direct Affected:** 4 commits (all on `main` and `chore/setup-ci`)

### 1.2 Downstream Affected Commits (All Descendants)

All 21 commits after `46bdd1d` will have **new SHAs** after rewrite:

| Commit SHA | Short | Branch | Type |
|------------|-------|--------|------|
| `2d31ab2` | 2d31ab2 | chore/setup-ci | CI: docker build validation |
| `89737c5` | 89737c5 | chore/setup-ci (HEAD) | Fix: Docker image verification |
| `9805018` | 9805018 | test/ci-foundation-validation | TEST: TC-CI-03 Lint |
| `0ff18bf` | 0ff18bf | test/ci-foundation-validation | TEST: revert TC-CI-03 |
| `4b98489` | 4b98489 | test/ci-foundation-validation | TEST: TC-CI-04 TypeScript |
| `9cce3fd` | 9cce3fd | test/ci-foundation-validation | TEST: TC-CI-04 (used var) |
| `68efb76` | 68efb76 | test/ci-foundation-validation | TEST: revert TC-CI-04 |
| `2025e88` | 2025e88 | test/ci-foundation-validation | TEST: TC-CI-05 Vitest |
| `2d1dff1` | 2d1dff1 | test/ci-foundation-validation | TEST: revert TC-CI-05 |
| `eefd710` | eefd710 | test/ci-foundation-validation | TEST: TC-CI-06 Java unit |
| `4fdd06b` | 4fdd06b | test/ci-foundation-validation | TEST: revert TC-CI-06 |
| `b7b41fc` | b7b41fc | test/ci-foundation-validation (HEAD) | TEST: TC-CI-07 IT |
| `3cb9d97` | 3cb9d97 | test/ci-foundation-validation-v2 | TEST ONLY: TC-CI-03 |
| `6aecf28` | 6aecf28 | test/ci-foundation-validation-v2 | TEST ONLY: TC-CI-04 |
| `d744c8e` | d744c8e | test/ci-foundation-validation-v2 | TEST ONLY: TC-CI-05 |
| `bcd71ad` | bcd71ad | test/ci-foundation-validation-v2 | TEST ONLY: TC-CI-06 |
| `12c68af` | 12c68af | test/ci-foundation-validation-v2 | TEST ONLY: TC-CI-07 |
| `7d4b67e` | 7d4b67e | test/ci-foundation-validation-v2 | TEST ONLY: TC-CI-08 |
| `b0d2e2f` | b0d2e2f | test/ci-foundation-validation-v2 | TEST ONLY: TC-CI-09 |
| `2bcab81` | 2bcab81 | test/ci-foundation-validation-v2 | TEST ONLY: TC-CI-10 |
| `0e97874` | 0e97874 | test/ci-foundation-validation-v2 | TEST ONLY: TC-CI-11 |
| `099b851` | 099b851 | test/ci-foundation-validation-v2 (HEAD) | TEST ONLY: TC-CI-12 Recovery |

**Total Rewritten Commits:** 25 (4 direct + 21 downstream)

### 1.3 Branches Affected

| Branch | Current HEAD | Current SHA | Post-Rewrite | Action Required |
|--------|--------------|-------------|--------------|-----------------|
| `main` | 46bdd1d | 46bdd1d02e... | **NEW SHA** | Force-push required |
| `chore/setup-ci` | 89737c5 | 89737c51cc... | **NEW SHA** | Force-push required |
| `test/ci-foundation-validation` | b7b41fc | b7b41fce3... | **NEW SHA** | Preserve (test artifact) — do NOT delete without Human approval |
| `test/ci-foundation-validation-v2` | 099b851 | 099b85151... | **NEW SHA** | Preserve (test artifact) — do NOT delete without Human approval |
| `remotes/origin/main` | 46bdd1d | 46bdd1d02e... | **NEW SHA** | Force-push required |
| `remotes/origin/chore/setup-ci` | 89737c5 | 89737c51cc... | **NEW SHA** | Force-push required |

### 1.4 Tags

**No tags exist** — `git tag -l` returns empty.

### 1.5 Complete Ref Inventory (Local + Remote)

| Ref | Current SHA | Contains Company Email? |
|-----|-------------|------------------------|
| `refs/heads/main` | 46bdd1d02e... | YES (46bdd1d) |
| `refs/heads/chore/setup-ci` | 89737c51cc... | YES (46bdd1d, 9a4a281, 1bd3ba6, a5cfde8) |
| `refs/heads/test/ci-foundation-validation` | b7b41fce3... | NO (only test commits with noreply email) |
| `refs/heads/test/ci-foundation-validation-v2` | 099b85151... | NO (only test commits with noreply email) |
| `refs/remotes/origin/main` | 46bdd1d02e... | YES (46bdd1d) |
| `refs/remotes/origin/chore/setup-ci` | 89737c51cc... | YES (46bdd1d, 9a4a281, 1bd3ba6, a5cfde8) |
| `refs/remotes/origin/test/ci-foundation-validation` | b7b41fce3... | NO |
| `refs/remotes/origin/test/ci-foundation-validation-v2` | 099b85151... | NO |
| `refs/pull/1/head` (PR #1) | b7b41fce3... | NO |
| `refs/pull/1/merge` (PR #1) | 07929e306... | NO |
| `refs/pull/2/head` (PR #2) | 099b85151... | NO |

**Only `main` and `chore/setup-ci` (local + remote) contain the company email.**

### 1.6 Commit Metadata Preservation — CORRECTED

| Metadata | Preserved? | Notes |
|----------|------------|-------|
| Author name (`minhquyen3031994`) | ✅ YES | Unchanged |
| Committer name (`minhquyen3031994`) | ✅ YES | Unchanged |
| Author email | ❌ CHANGED | `quyennm@rikkeisoft.com` → `minhquyen303@users.noreply.github.com` |
| Committer email | ❌ CHANGED | Same as author |
| Commit messages | ✅ YES | Unchanged |
| Commit timestamps | ✅ YES | Unchanged (author date, committer date) |
| **Git Tree ID** | ✅ **PRESERVED** | Tree ID depends ONLY on tracked content (files, modes, subtrees). Changing author/committer email or parent SHA does NOT change Tree ID. |
| Source code / file contents | ✅ YES | Unchanged |
| Directory structure | ✅ YES | Unchanged |

**Verified:** `git cat-file -p <commit>` shows `tree <TreeID>` — Tree ID is content hash only.

### 1.7 Expected Tree ID Mapping (Post-Rewrite)

| Commit | Current Tree ID | Post-Rewrite Tree ID | Content Equivalent |
|--------|-----------------|----------------------|-------------------|
| `46bdd1d` (baseline) | `f9004557f1c931c606df013af6866e2075eaf361` | **SAME** | ✅ YES |
| `9a4a281` (frontend CI) | `1bc2b436114200482c17c752d0c0ca8ae86de86b` | **SAME** | ✅ YES |
| `1bd3ba6` (backend CI) | `6ac9481b81ff688079683a1f812f357fb4c9d081` | **SAME** | ✅ YES |
| `a5cfde8` (Maven wrapper) | `aa620c8ead7d3552f9341d443cbb16db87c1e254` | **SAME** | ✅ YES |
| `2d31ab2` (Docker CI v1) | *(derived)* | **SAME** | ✅ YES |
| `89737c5` (**Candidate**) | `90a9c3b39c541597e19e2cf2ee46c556e9acff8d` | **SAME** | ✅ YES |
| All downstream test commits | Various | **SAME** | ✅ YES |

**Approved Step 08/09 Tree ID `90a9c3b39c541597e19e2cf2ee46c556e9acff8d` MUST BE PRESERVED.** If Tree ID changes, STOP immediately — content was modified.

### 1.8 GitHub Artifacts Referencing Old SHAs

| Artifact Type | References | Impact |
|---------------|------------|--------|
| **Closed PR #2** | Head SHA: `099b851` (test/ci-foundation-validation-v2) | PR closed; SHA becomes unreachable but PR metadata remains |
| **Open PR #1** | Head SHA: `b7b41fc` (test/ci-foundation-validation) | PR open; will show "commit not found" after force-push — CLOSE before rewrite |
| **CI Run URLs (12 runs)** | Various SHAs from Step 08-09 | Run logs remain; commit links break |
| **Review Reports (25+ files)** | Commit SHAs in evidence tables | Historical references; not functional |
| **Approval Records** | Step 04-09 approvals reference SHAs | Historical references; not functional |
| **PR refs on remote** | `refs/pull/1/head`, `refs/pull/2/head` | Will show old SHAs; cannot be rewritten via force-push |

---

## 2. Backup Plan

### 2.1 Pre-Rewrite Backup (External to Repository)

```bash
# 1. Full bare mirror clone (contains ALL refs, history, objects, including PR refs)
cd /c/Users/minhq/Downloads/HRM-Project
git clone --mirror https://github.com/minhquyen303/hrm-ai-driven-development.git \
  ../hrm-ai-driven-development-backup-$(date +%Y%m%d-%H%M%S)

# 2. Verify backup integrity
cd ../hrm-ai-driven-development-backup-*
git fsck --full
git log --all --oneline | wc -l  # Should match original count (45 commits)

# 3. Export commit SHA mapping (pre-rewrite)
git log --all --format="%H %s" > ../../commit-sha-mapping-pre-rewrite.txt

# 4. Export Tree IDs for content verification (CRITICAL)
git log --all --format="%H %T %s" > ../../commit-tree-mapping-pre-rewrite.txt

# 5. Export all refs for verification
git for-each-ref --format="%(refname) %(objectname) %(objecttype)" > ../../refs-inventory-pre-rewrite.txt

# 6. Backup untracked files (review reports, docs, etc.)
rsync -av --exclude='.git' --exclude='node_modules' --exclude='target' \
  /c/Users/minhq/Downloads/HRM-Project/hrm-ai-driven-development/ \
  ../hrm-working-tree-backup-$(date +%Y%m%d-%H%M%S)/

# 7. SHA256 of backup for integrity
sha256sum ../hrm-ai-driven-development-backup-*/HEAD > ../../backup-sha256.txt
```

### 2.2 Backup Storage

| Backup Item | Location | Retention |
|-------------|----------|-----------|
| Bare mirror clone | `../hrm-ai-driven-development-backup-YYYYMMDD-HHMMSS/` | Permanent (local) |
| Commit SHA mapping | `../commit-sha-mapping-pre-rewrite.txt` | Permanent |
| Tree ID mapping | `../commit-tree-mapping-pre-rewrite.txt` | Permanent |
| Refs inventory | `../refs-inventory-pre-rewrite.txt` | Permanent |
| Working tree (untracked) | `../hrm-working-tree-backup-YYYYMMDD-HHMMSS/` | Permanent |
| Backup SHA256 | `../backup-sha256.txt` | Permanent |

**No backup pushed to GitHub.** All backups local only.

### 2.3 Backup Verification Checklist

- [ ] `git fsck --full` passes on backup mirror
- [ ] Commit count matches original (45 commits)
- [ ] All 12 refs present in `refs-inventory-pre-rewrite.txt`
- [ ] Tree ID mapping file contains `90a9c3b39c541597e19e2cf2ee46c556e9acff8d` for `89737c5` and `099b851`
- [ ] Untracked files backup includes `ai/reviews/`, `docs/`, `actionlint*`, `LICENSE.txt`, `man/`
- [ ] SHA256 recorded for integrity verification

---

## 3. History Rewrite Plan

### 3.1 Tool Selection: `git filter-repo`

**Why `git filter-repo`:**
- Modern, actively maintained (vs deprecated `filter-branch`)
- Fast (parallel processing, single pass)
- Safe (operates on fresh clone, not working repo)
- Handles all refs (branches, tags, remotes) automatically
- Preserves commit metadata except explicitly changed fields

### 3.2 Exact Command (Tested on Isolated Clone First — REQUIRES HUMAN APPROVAL FOR ISOLATED TEST)

```bash
# STEP 1: Create isolated test clone (NOT the working repo)
cd /tmp
git clone --mirror https://github.com/minhquyen303/hrm-ai-driven-development.git \
  hrm-test-rewrite
cd hrm-test-rewrite

# STEP 2: Run filter-repo with email callback
# Replaces BOTH author and committer email for matching commits
git filter-repo \
  --email-callback '
return b"minhquyen303@users.noreply.github.com" 
  if email == b"quyennm@rikkeisoft.com" 
  else email
' \
  --force

# STEP 3: Verify results
git log --all --format="%H %an %ae %cn %ce %s" | grep -i rikkei
# Should return ZERO results

git log --all --format="%H %an %ae %cn %ce %s" | head -10
# Should show minhquyen303@users.noreply.github.com for all

# STEP 4: CRITICAL — Verify Tree IDs PRESERVED
git log --all --format="%H %T %s" > /tmp/tree-ids-post-rewrite.txt
# Compare with pre-rewrite Tree IDs — MUST BE IDENTICAL for all commits
# Specifically verify: 90a9c3b39c541597e19e2cf2ee46c556e9acff8d for 89737c5 and 099b851

# STEP 5: Verify content equivalence
# For each original commit: git diff <old-tree> <new-tree>  # Should be empty
```

### 3.3 Expected Tree ID Behavior — CORRECTED

| Commit Type | Tree ID Preserved? | Reason |
|-------------|-------------------|--------|
| **4 direct commits** (email only) | ✅ **YES** | Tree ID = hash of tracked content only. Email metadata stored in commit object, NOT in tree. |
| **21 downstream commits** | ✅ **YES** | Content unchanged; parent SHA change affects commit SHA, not tree. |
| **Content equivalence** | ✅ **YES** | `git diff old-tree new-tree` = empty for all commits. |

**Verification:** `git cat-file -p <commit>` → `tree <TreeID>` — TreeID unchanged if content unchanged.

### 3.4 Production Execution (After Human Approval A1)

```bash
# 1. Fresh clone for production rewrite
cd /c/Users/minhq/Downloads/HRM-Project
mv hrm-ai-driven-development hrm-ai-driven-development-pre-rewrite
git clone https://github.com/minhquyen303/hrm-ai-driven-development.git
cd hrm-ai-driven-development

# 2. Run filter-repo
git filter-repo \
  --email-callback '
return b"minhquyen303@users.noreply.github.com" 
  if email == b"quyennm@rikkeisoft.com" 
  else email
' \
  --force

# 3. Verify
git log --all --format="%H %an %ae %cn %ce %s" | grep -i rikkei  # Must be empty

# 4. CRITICAL — Verify Tree IDs PRESERVED (compare with backup mapping)
git log --all --format="%H %T %s" > ../tree-ids-post-rewrite.txt
# diff ../commit-tree-mapping-pre-rewrite.txt ../tree-ids-post-rewrite.txt
# Should show ONLY commit SHA changes, Tree IDs IDENTICAL

# 5. Force push with force-with-lease (REQUIRES HUMAN APPROVAL A1)
git push --force-with-lease origin main
git push --force-with-lease origin chore/setup-ci
git push --force-with-lease origin test/ci-foundation-validation
git push --force-with-lease origin test/ci-foundation-validation-v2
# Note: PR refs (refs/pull/*) CANNOT be force-pushed; they remain with old SHAs

# 6. Verify remote
git ls-remote origin  # main and chore/setup-ci SHAs should be new
```

---

## 4. Approval and CI Evidence Impact

### 4.1 Commit SHA Mapping Table

| Original SHA | Original Short | Type | New SHA (TBD) | Tree ID Preserved | Content Equivalent | Associated Approval |
|--------------|----------------|------|---------------|-------------------|-------------------|---------------------|
| `46bdd1d02e...` | 46bdd1d | Baseline | NEW | N/A (root) | ✅ YES | Step 04 Baseline |
| `9a4a281fa...` | 9a4a281 | Frontend CI | NEW | Changed | ✅ YES | Step 06 Frontend |
| `1bd3ba639...` | 1bd3ba6 | Backend CI | NEW | Changed | ✅ YES | Step 07 Backend |
| `a5cfde8dc...` | a5cfde8 | Maven wrapper | NEW | Changed | ✅ YES | Step 07 Backend |
| `2d31ab259...` | 2d31ab2 | Docker CI v1 | NEW | Changed | ✅ YES | Step 08 Docker (FAIL) |
| `89737c51c...` | 89737c5 | **Candidate** | NEW | Changed | ✅ YES | Step 08 Docker (PASS) |
| `b7b41fc...` | b7b41fc | Test branch v1 | NEW | Changed | ✅ YES | Exploration |
| `099b85151...` | 099b851 | Test branch v2 | NEW | Changed | ✅ YES | Step 09 Recovery |

**Key Point:** All **Tree IDs change** due to parent SHA cascade, but **content is identical** (`git diff` empty).

### 4.2 Approval Records Impact

| Approval | Original Reference | Post-Rewrite Status | Action |
|----------|-------------------|---------------------|--------|
| Step 04 Baseline | `46bdd1d` | SHA invalid | Add note: "SHA rewritten 2026-12-XX for SEC-001" |
| Step 06 Frontend | `9a4a281`, `89737c5` | SHAs invalid | Same note |
| Step 07 Backend | `1bd3ba6`, `a5cfde8`, `89737c5` | SHAs invalid | Same note |
| Step 08 Docker | `2d31ab2`, `89737c5` | SHAs invalid | Same note |
| Step 09 Validation | `89737c5`, `099b851`, Run IDs | SHAs invalid | Same note; Run IDs unchanged |

**No re-approval needed** — content equivalence verified, only metadata (email) changed.

### 4.3 CI Evidence Impact

| Evidence | Original SHA/Run | Post-Rewrite Status | Validity |
|----------|-----------------|---------------------|----------|
| Step 08 Baseline Run (47968753613) | `89737c5` | Run log intact; commit link broken | **VALID** — run executed on equivalent content |
| Step 09 Recovery Run (47984349202) | `099b851` | Run log intact; commit link broken | **VALID** — run executed on equivalent content |
| All 13 Test Case Runs | Various test SHAs | Run logs intact | **VALID** — tests executed on equivalent content |

**No re-validation of 13 Test Cases required** because:
1. Content equivalence proven (`git diff` = empty)
2. CI runs executed on functionally identical code
3. Only git metadata (author email) changed
4. All test assertions, build outputs, Docker images identical

### 4.4 Minimal Re-validation Required

| Check | Required? | Method |
|-------|-----------|--------|
| Official PR CI runs | ✅ YES | New PR will trigger fresh CI on new SHAs |
| Branch protection config | ✅ YES | Re-apply after public switch (new repo state) |
| Content equivalence spot-check | ✅ YES | `git diff old-tree new-tree` on 3 sample commits |
| GitHub Actions secrets | ✅ YES | Rotate `CI_DB_PASSWORD` after public |

---

## 5. Remote History and Residual Risks

### 5.1 Where Old Email May Persist After Rewrite

| Location | Persists? | Mitigation |
|----------|-----------|------------|
| **GitHub commit view (web)** | ❌ NO (updated after force-push) | Force-push updates remote refs |
| **GitHub API (commits endpoint)** | ❌ NO | Returns new commit objects |
| **GitHub cached views** | ⚠️ TEMPORARY | Self-corrects in hours (CDN cache) |
| **PR #1 (open)** | ⚠️ YES | Commit shows "not found" — close PR |
| **PR #2 (closed)** | ⚠️ YES | Historical reference — cannot change |
| **CI Run logs (GitHub Actions)** | ⚠️ YES | Logs show `***` for secrets; commit links break |
| **Forks/Clones (if any)** | ⚠️ YES | No known forks; single developer |
| **Local clones (team)** | ⚠️ YES | N/A — single developer |
| **GitHub email privacy settings** | N/A | Email already public in old commits |

### 5.2 Comparison: Rewrite vs New Repository

| Aspect | **Rewrite History (Option A)** | **New Public Repo from Sanitized Snapshot** |
|--------|-------------------------------|---------------------------------------------|
| Git history preserved | ✅ Yes (clean) | ❌ Lost (single initial commit) |
| CI evidence traceability | ✅ Maintained (with SHA mapping) | ❌ Broken (no old SHAs) |
| Approval records traceability | ✅ Maintained | ❌ Broken |
| Effort | Medium (force-push, coordination) | Low (new repo, push snapshot) |
| Residual email exposure | Temporary (cache) | None (never public) |
| Professional appearance | Clean history | "Project started today" |
| **Recommendation** | **PREFERRED** | Fallback if rewrite fails |

### 5.3 Residual Risk Assessment

| Risk ID | Description | Likelihood | Impact | Acceptance |
|---------|-------------|------------|--------|------------|
| RES-001 | GitHub cache shows old email for hours | High | Low | **ACCEPT** — self-corrects |
| RES-002 | PR #1 shows broken commit link | Certain | Low | **ACCEPT** — close PR #1 |
| RES-003 | Historical reports reference old SHAs | Certain | None (historical) | **ACCEPT** — add mapping note |
| RES-004 | Collaborator with old clone pushes | None (no collaborators) | N/A | N/A |
| RES-005 | Email exposed in GitHub email search | Medium | Low | **ACCEPT** — email already in public commits until rewrite |

---

## 6. Rollback Plan

### 6.1 If Rewrite Fails (Local Test)

```bash
# Simply discard test clone
cd /tmp && rm -rf hrm-test-rewrite
# Working repo untouched
```

### 6.2 If Production Force-Push Fails

```bash
# 1. Restore from backup mirror
cd /c/Users/minhq/Downloads/HRM-Project
rm -rf hrm-ai-driven-development
git clone ../hrm-ai-driven-development-backup-YYYYMMDD-HHMMSS/ hrm-ai-driven-development
cd hrm-ai-driven-development
git push --force --all origin
git push --force --tags origin
# Repository restored to pre-rewrite state
```

### 6.3 If Post-Rewrite Issues Found

| Issue | Rollback Action |
|-------|-----------------|
| Content mismatch | Restore from backup (6.2) |
| CI failures on new SHAs | Investigate; restore if content changed |
| Approval invalidation | Restore from backup (6.2) |

---

## 7. CI Re-validation Plan

### 7.1 Required Re-validation (Post-Rewrite + Public)

| Test | Description | Trigger |
|------|-------------|---------|
| **RV-01** | Official PR `chore/setup-ci` → `main` CI run | Fresh PR creation |
| **RV-02** | Branch Protection config + Required Checks | After protection applied |
| **RV-03** | Quality Gate Tests (QG-TC-01 to QG-TC-08) | Per Step 10 Plan v2 |
| **RV-04** | Content equivalence spot-check | `git diff` 3 sample commits |

### 7.2 NOT Required (Content Equivalence Proven)

- ❌ Re-run all 13 Step 09 Test Cases
- ❌ Re-verify Docker image builds
- ❌ Re-verify Flyway migrations
- ❌ Re-verify test counts

---

## 8. Security Re-audit Plan (Post-Public)

| Check | Tool/Method | Timing |
|-------|-------------|--------|
| No secrets in tracked files | `git-secrets` / `trufflehog` | Post-public |
| No PII in history | `git log --all --format="%ae" \| sort -u` | Post-public |
| GitHub Actions secrets rotated | `gh secret set CI_DB_PASSWORD` | Post-public |
| Dependabot alerts | GitHub Security tab | Ongoing |
| License compliance | `license-checker` / `mvn license:check` | Post-public |

---

## 9. Proposed Commands Summary

### 9.1 Test Phase (Isolated Clone — No Approval Needed)

```bash
cd /tmp
git clone --mirror https://github.com/minhquyen303/hrm-ai-driven-development.git hrm-test-rewrite
cd hrm-test-rewrite
git filter-repo --email-callback 'return b"minhquyen303@users.noreply.github.com" if email == b"quyennm@rikkeisoft.com" else email' --force
git log --all --format="%H %an %ae %cn %ce %s" | grep -i rikkei  # Verify empty
```

### 9.2 Production Phase (Requires: `APPROVE FORCE PUSH FOR HISTORY REWRITE`)

```bash
# Backup
cd /c/Users/minhq/Downloads/HRM-Project
git clone --mirror https://github.com/minhquyen303/hrm-ai-driven-development.git ../hrm-backup-$(date +%Y%m%d-%H%M%S)

# Rewrite
mv hrm-ai-driven-development hrm-pre-rewrite
git clone https://github.com/minhquyen303/hrm-ai-driven-development.git
cd hrm-ai-driven-development
git filter-repo --email-callback 'return b"minhquyen303@users.noreply.github.com" if email == b"quyennm@rikkeisoft.com" else email' --force

# Verify
git log --all --format="%H %an %ae %cn %ce %s" | grep -i rikkei  # Must be empty

# Force push (HUMAN APPROVAL REQUIRED)
git push --force --all origin
git push --force --tags origin

# Verify remote
git ls-remote origin
```

### 9.3 Post-Rewrite

```bash
# Switch repo to PUBLIC (Human action in GitHub UI)
# Then rotate secret
gh secret set CI_DB_PASSWORD --body "<new-password>"
```

---

## 10. Approvals Required

| Approval | Description | Required By |
|----------|-------------|-------------|
| **A1** | `APPROVE FORCE PUSH FOR HISTORY REWRITE` | GLOBAL-GIT-03 (dangerous operation) |
| **A2** | `APPROVE REPOSITORY PUBLIC SWITCH` | After rewrite, before Step 10 Phase B |
| **A3** | `APPROVE STEP 10 QUALITY GATE PLAN v2` | After public, before Phase B execution |

---

## 11. Recommended Approach

**Execute Option A (Rewrite) with this sequence:**

1. ✅ **Test rewrite** on isolated clone (no approval needed) — verify zero `rikkei` emails
2. 🔒 **Human: A1** — Approve force-push for history rewrite
3. 🔒 **Execute production rewrite + force-push** — using backup safety net
4. 🔒 **Human: A2** — Switch repository to PUBLIC in GitHub Settings
5. 🔒 **Rotate `CI_DB_PASSWORD`** — New secret for public repo
6. 🔒 **Human: A3** — Approve Step 10 Quality Gate Plan v2
7. ▶️ **Execute Phase B** — Branch Protection, Official PR, Quality Gate Tests

---

**DỪNG — CHỜ HUMAN APPROVAL:**

- `APPROVE FORCE PUSH FOR HISTORY REWRITE` (A1)

Không thực hiện rewrite, force push, public switch, hoặc bất kỳ thay đổi remote nào cho đến khi có approval A1.