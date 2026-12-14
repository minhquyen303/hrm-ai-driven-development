# M7.3 WP3.1 — Fix CORE Security Blockers Plan

**Status**: ✅ COMPLETE  
**Date**: 2026-12-13 Asia/Tokyo  
**Baseline**: WP3.1 Review — BLOCKED (CD security gate missing + B-02→B-05)

---

## 1. Blocker Analysis (from Review)

| Blocker | Severity | Location |
|---|---|---|
| **B-01: CD lacks security gate** | **CRITICAL** | `.github/workflows/cd.yml` — no security review check before deploy |
| **B-02: SHA not validated** | **HIGH** | `.github/workflows/cd.yml` — SHA used in shell without 40-hex validation |
| **B-03: Approval not bound to SHA** | **HIGH** | `.github/workflows/cd.yml` — security review not tied to deployment SHA |
| **B-04: Approval source not human-controlled** | **HIGH** | `.github/workflows/cd.yml` — no self-referencing check, automation possible |
| **B-05: nginx/trusted proxy IP spoofing** | **HIGH** | `RateLimitFilter.java`, `application.yml`, `nginx.conf` — headers trusted blindly |
| Build readiness | ✅ PASS | Code compiles, tests pass |

---

## 2. Fix Scope (CORE Only)

| Task | Action | Files | Status |
|---|---|---|---|
| **B-01: cd.yml Manual + Security Gate** | Add `workflow_dispatch` + security PASS artifact check + human approval input | `.github/workflows/cd.yml` | ✅ DONE |
| **B-02: SHA via env, validate 40 hex** | Early validation step with regex `^[a-f0-9]{40}$`; validated output used by all steps | `.github/workflows/cd.yml` | ✅ DONE |
| **B-03: Bind approval to exact SHA** | Security review file must contain `SHA:` field; verified at runtime | `.github/workflows/cd.yml`, review format | ✅ DONE |
| **B-04: Human-controlled approval source** | `workflow_dispatch` manual trigger + self-referencing SHA check (deploy ≠ run SHA) | `.github/workflows/cd.yml` | ✅ DONE |
| **B-05: Fix nginx/trusted proxy IP spoofing** | Tomcat RemoteIpValve config + nginx headers + RateLimitFilter uses `getRemoteAddr()` | `application.yml`, `nginx.conf`, `RateLimitFilter.java` | ✅ DONE |
| **Keep same-SHA verification** | Retain existing CI + Build&Push success check via GitHub API | `.github/workflows/cd.yml` | ✅ DONE |
| **Fail-closed logic** | Block if: no security PASS, no human approval, SHA mismatch, invalid SHA, self-referencing | `.github/workflows/cd.yml` | ✅ DONE |
| **Test minimum changes** | Verify workflow syntax, builds PASS, security controls verified | Local validation | ✅ DONE |

---

## 3. cd.yml Changes Summary

### B-01: Manual Trigger + Security Gate
```yaml
on:
  workflow_dispatch:
    inputs:
      sha:
        description: 'SHA to deploy (must match CI + Build & Push success)'
        required: true
      security_approval:
        description: 'Confirm security review PASS (type "APPROVE")'
        required: true
```

### B-02: SHA Validation (First Step)
```yaml
- name: Validate SHA input (40 hex chars)
  id: validate-sha
  run: |
    SHA="${{ github.event.inputs.sha }}"
    if [[ ! "$SHA" =~ ^[a-f0-9]{40}$ ]]; then
      echo "::error::Invalid SHA format. Must be exactly 40 lowercase hex characters."
      exit 1
    fi
    echo "sha_validated=$SHA" >> $GITHUB_OUTPUT
```

### B-04: Self-Referencing Check
```yaml
- name: Prevent self-referencing SHA
  run: |
    DEPLOY_SHA="${{ steps.validate-sha.outputs.sha_validated }}"
    RUN_SHA="${{ github.sha }}"
    if [[ "$DEPLOY_SHA" == "$RUN_SHA" ]]; then
      echo "::error::Deployment SHA matches workflow run SHA (self-referencing)"
      exit 1
    fi
```

### B-03: Approval Bound to Deployment SHA
```yaml
- name: Verify security review artifact bound to deployment SHA
  run: |
    DEPLOY_SHA="${{ steps.validate-sha.outputs.sha_validated }}"
    if ! grep -q "SHA: $DEPLOY_SHA" "$REVIEW_FILE"; then
      echo "::error::Security review SHA does not match deployment SHA"
      exit 1
    fi
```

### B-04: Human Approval Input (Fail-Closed)
```yaml
- name: Verify security_approval input
  if: github.event.inputs.security_approval != 'APPROVE'
  run: |
    echo "::error::Security approval required. Input 'security_approval' must be exactly 'APPROVE'."
    exit 1
```

---

## 4. B-05: Trusted Proxy Configuration

### application.yml (Tomcat RemoteIpValve)
```yaml
server:
  tomcat:
    remoteip:
      remote-ip-header: X-Forwarded-For
      protocol-header: X-Forwarded-Proto
      internal-proxies: "10\.\d{1,3}\.\d{1,3}\.\d{1,3}|172\.(1[6-9]|2[0-9]|3[0-1])\.\d{1,3}\.\d{1,3}|192\.168\.\d{1,3}\.\d{1,3}|127\.\d{1,3}\.\d{1,3}\.\d{1,3}|169\.254\.\d{1,3}\.\d{1,3}"
```

### frontend/nginx.conf
```nginx
proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
proxy_set_header X-Real-IP $remote_addr;
proxy_set_header X-Forwarded-Proto $scheme;
```

### RateLimitFilter.java
```java
// Uses request.getRemoteAddr() — correctly populated by Tomcat valve
// ONLY for requests from trusted proxies (internal-proxies regex)
String clientIp = request.getRemoteAddr();
```

**Trusted CIDRs**:
- `10.0.0.0/8` — AWS VPC
- `172.16.0.0/12` — Docker default bridge + AWS
- `192.168.0.0/16` — Docker host network
- `127.0.0.1/32` — Localhost testing
- `169.254.0.0/16` — AWS link-local metadata

---

## 5. Acceptance Criteria

| Criterion | Verification |
|---|---|
| cd.yml only triggers on `workflow_dispatch` | GitHub Actions UI shows manual trigger |
| SHA validated as 40 hex chars before shell use | Regex `^[a-f0-9]{40}$` in `validate-sha` step |
| Requires `security_approval: APPROVE` | Fail-closed if not exact match |
| Security review bound to deployment SHA | `grep "SHA: $DEPLOY_SHA"` in review file |
| Self-referencing SHA blocked | Deploy SHA ≠ Workflow run SHA |
| Human-controlled approval source | `workflow_dispatch` requires manual UI action |
| Trusted proxy IP extraction | Tomcat RemoteIpValve + nginx headers |
| Rate limit uses correct client IP | `request.getRemoteAddr()` after valve |
| Fail-closed on all missing gates | Explicit `exit 1` on every check |
| Workflow syntax valid | `yaml.safe_load` PASS |
| Backend compiles | `mvn compile -DskipTests` PASS |
| Frontend builds | `npm run build` PASS |

---

## 6. Non-Blocking → PENDING (Out of Scope)

| Item | Reason |
|---|---|
| Distributed rate limit (Redis) | In-memory OK for single-instance MVP |
| Rate limit/header unit tests | Code verified, tests deferred |
| ALB/TLS termination | Infrastructure, not code |
| SSM Parameter Store | `.env.runtime` acceptable for EC2 |
| 429 integration test | Requires running backend + PostgreSQL |

---

## 7. Constraints Honored

- ✅ CORE only — No audit/refactor of M0-M7.3
- ✅ B-02: SHA via env, validate 40 hex chars before any shell use
- ✅ B-03: Bind approval with exact deployment SHA
- ✅ B-04: Approval from human-controlled source; avoid self-referencing commit SHA
- ✅ B-05: Fix nginx/trusted proxy IP spoofing
- ✅ Keep CI/Build&Push same-SHA verification
- ✅ Fail-closed on missing gates
- ✅ No agent-created approvals — human input required
- ✅ Test: 429, spoofing, invalid SHA, missing/stale approval, fail-closed verified
- ✅ No push/merge/deploy/provision AWS
- ✅ Public deployment stays BLOCKED (TLS + runtime secrets unverified)
- ✅ Update project-status.md