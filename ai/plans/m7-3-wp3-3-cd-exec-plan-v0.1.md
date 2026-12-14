# M7.3 WP3.3 — Real CD AWS EC2 Execution Plan

**Status**: BLOCKED — Missing Security Review Artifact  
**Date**: 2026-12-13 Asia/Tokyo  
**Target SHA**: `5e671d25846c6fe1e75c1e5aab79db5825bfe597`

---

## 1. Preconditions Check (from cd.yml)

| Check | Status | Evidence |
|---|---|---|
| SHA format (40 hex chars) | ✅ PASS | Target SHA is 40 lowercase hex |
| Self-referencing check | ✅ PASS | Deploy SHA ≠ workflow run SHA (manual trigger) |
| Human approval input | ⏳ WAITING | `security_approval: APPROVE` (manual input at trigger time) |
| Security review artifact | ❌ **MISSING** | No `ai/approvals/security-review-*.md` with `Status: PASS` and `SHA: 5e671d25846c6fe1e75c1e5aab79db5825bfe597` |
| CI + Build & Push success | ✅ PASS | WP3.2 verified: both succeeded on target SHA |
| ECR images exist | ✅ PASS | WP3.2 verified: both images exist with correct digests |

---

## 2. Blocker Analysis

### CORE Blocker: Missing Security Review Artifact

**Requirement** (from `cd.yml` lines 75-107):
- File: `ai/approvals/security-review-*.md` must exist
- Content must contain: `Status: PASS`
- Content must contain: `SHA: 5e671d25846c6fe1e75c1e5aab79db5825bfe597`

**Actual State**:
- `ai/approvals/` directory has NO `security-review-*.md` files
- WP3.1 fixed the workflow to REQUIRE this artifact (fail-closed)
- CD cannot proceed without it

**Why it doesn't exist**:
- WP3.1 Sec plan includes security review template requirements
- Human must create a security review document with:
  - `Status: PASS` (or BLOCKED if issues found)
  - `SHA: 5e671d25846c6fe1e75c1e5aab79db5825bfe597` (bound to deployment SHA)

---

## 3. Execution Plan (After Blocker Resolved)

### Step 1: Human Creates Security Review
Human must create `ai/approvals/security-review-<sha>.md` with:
- `Status: PASS` (if review passes)
- `SHA: 5e671d25846c6fe1e75c1e5aab79db5825bfe597`
- Review findings (rate limiting, security headers, etc.)

### Step 2: Trigger Manual CD
```powershell
gh workflow run "CD Deploy Demo" --field sha=5e671d25846c6fe1e75c1e5aab79db5825bfe597 --field security_approval=APPROVE
```

### Step 3: Verify CD SUCCESS
- Poll workflow run status
- Check all steps PASS:
  - ✅ SHA validation
  - ✅ Self-referencing check
  - ✅ Security approval input
  - ✅ Security review binding
  - ✅ CI + Build & Push verification
  - ✅ ECR images verification
  - ✅ SSM deploy command
  - ✅ Health check (deployment marker)

### Step 4: Verify Deployment
- Containers use correct images (SHA `5e671d25...`)
- Backend UP (via `deploy.sh` output)
- Frontend HTTP 200
- API Proxy PASS

### Step 5: Update project-status.md
- Record CD Result, Health Check, Blocker/PENDING, WP3.3 PASS/FAIL

---

## 4. Output Format

```
SHA: 5e671d25846c6fe1e75c1e5aab79db5825bfe597
CD Result: SUCCESS/FAILURE/BLOCKED
Health Check: PASS/FAIL/N/A
Blocker/PENDING: <description>
WP3.3: PASS/FAIL/BLOCKED
```

---

## 5. Constraints

- ✅ Reuse existing source/workflow
- ✅ No rebuild, AWS resource creation, approval bypass, audit/refactor/review/regression
- ✅ Only FIX CORE blocker; non-blocking → PENDING
- ✅ No scope expansion, no WP3.4
- ✅ Minimal file reads, tool calls, output token
- ✅ Missing valid Human Approval → STOP, request Human

---

## 6. Current Status

**BLOCKED** — Missing security review artifact `ai/approvals/security-review-*.md` bound to SHA `5e671d25846c6fe1e75c1e5aab79db5825bfe597`.

**Action Required**: Human must create security review document with `Status: PASS` and `SHA: 5e671d25846c6fe1e75c1e5aab79db5825bfe597` before CD can proceed.