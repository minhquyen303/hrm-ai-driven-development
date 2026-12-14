# M7.3 WP3.2 — Real Build & Push ECR Execution Plan

**Status**: ✅ COMPLETE — PASS  
**Date**: 2026-12-13 Asia/Tokyo  
**Prerequisite**: WP3.1 CORE blockers fixed (B-02→B-05 ✅)

---

## 1. Verification: WP3.1 Fixes Still Intact

| Check | Expected |
|---|---|
| `cd.yml` uses `workflow_dispatch` only | Manual trigger, no auto CD |
| SHA validation: `^[a-f0-9]{40}$` | Before any shell use |
| Self-referencing check | `deploy_sha != github.sha` |
| Security review bound to SHA | `grep "SHA: $DEPLOY_SHA"` |
| Human approval input | `security_approval: APPROVE` (fail-closed) |
| Rate limit uses `request.getRemoteAddr()` | Trusted proxy via Tomcat valve |
| nginx sets `X-Forwarded-For`/`X-Real-IP`/`X-Forwarded-Proto` | Headers for backend |

---

## 2. Execution Steps

### Step 1: Confirm Auto CD Disabled on GitHub
- Check GitHub Actions UI: `CD Deploy Demo` only shows "Run workflow" (manual)
- No `workflow_run` trigger present

### Step 2: Get Target SHA
- Find latest commit on `main` where both **HRM CI** AND **Build & Push** succeeded
- Use GitHub API or Actions UI

### Step 3: Run Real CI + Build & Push (Same SHA)
- Trigger CI workflow on target SHA
- Wait for both CI and Build & Push to complete SUCCESS

### Step 4: Verify ECR Images
- Check ECR for frontend/backend images with correct SHA tag
- Verify image digests match

### Step 5: Update project-status.md
- Record: Commit SHA, CI result, Build result, ECR images, WP3.2 PASS/BLOCKED

---

## 3. Constraints

- ✅ No fake approvals
- ✅ No audit/full regression/additional reviews
- ✅ No AWS resource creation
- ✅ No EC2 deploy / WP3.3
- ✅ Non-blocking → PENDING
- ✅ Human Approval mandatory for any push/merge
- ✅ Maximum token savings
- ✅ Output: Commit SHA, CI result, Build result, ECR images, WP3.2 PASS/BLOCKED

---

## 4. Deliverable

**Final Output Format**:
```
Commit SHA: <sha>
CI Result: PASS/FAIL
Build & Push Result: PASS/FAIL
ECR Frontend: <image-uri>:<sha>
ECR Backend: <image-uri>:<sha>
WP3.2: PASS/BLOCKED
```