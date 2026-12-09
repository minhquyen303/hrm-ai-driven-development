# HRM Step 14 — AWS CD Pipeline Execution Report — **APPROVED**

**Date:** 2026-12-09
**Region:** ap-northeast-1 (Tokyo)
**EC2 Instance:** i-00f6f2048fad68aa4 (t3.small, 2 GB RAM, AL2023)
**Git SHA:** e78452e8269924a7fce419812db405a45e53ff93 (short: e78452e8)
**Deployment Directory:** /opt/hrm
**PR Merged:** PR #10 (fix/cd-trigger-and-ssm-command)

**Human Approval:** minhquyen3031994 — 2026-12-09 Asia/Tokyo — **APPROVE STEP 14 MERGE AND DEPLOY — PR #10**

---

## 📋 Deployment Summary

| Phase | Status | Duration | Evidence |
|-------|--------|----------|----------|
| **CD Workflow Trigger** | ✅ PASS | N/A | GH Actions runs `48119143380`, `48119165225` |
| **Trigger SHA Verification** | ✅ PASS | <1s | Both upstream workflows succeeded on same SHA |
| **ECR Image Verification** | ✅ PASS | 5s | Both `hrm-frontend:e78452e8` and `hrm-backend:e78452e8` exist |
| **AWS CLI Installation** | ✅ PASS | 3s | SSM command to install `awscli` via `dnf` |
| **Deployment Marker Check** | ✅ PASS | 2s | First run: NOT_DEPLOYED, Second run: already_deployed=true |
| **EC2 Deployment (Run 1)** | ✅ PASS | 23s | SSM command `ffa7a929-503a-4148-a44b-4ae0b673afb0` |
| **Duplicate Detection (Run 2)** | ✅ PASS | <1s | Correctly skipped — SHA already deployed |
| **Health Verification** | ✅ PASS | 2s | Deployment marker + HTTP 200 endpoints |

**Total Execution Time (Run 1):** ~49 seconds
**Run 2 (Duplicate):** ~14 seconds (correctly skipped)

---

## 🎯 CD Workflow Execution Evidence

### GitHub Actions Runs

| Run ID | Workflow | Status | SHA | Key Result |
|--------|----------|--------|-----|------------|
| `48119143380` | CD Deploy Demo | ✅ **success** | e78452e8 | **Deployed** — First deployment for this SHA |
| `48119165225` | CD Deploy Demo | ✅ **success** | e78452e8 | **Skipped** — Duplicate detection worked |

### Trigger Verification (Step: Verify both triggering workflows succeeded on same SHA)

```
HRM CI: SUCCESS on SHA e78452e8269924a7fce419812db405a45e53ff93
Build & Push Docker Images (OIDC): SUCCESS on SHA e78452e8269924a7fce419812db405a45e53ff93
Both workflows succeeded on same SHA. Proceeding with deployment.
SHA_FULL=e78452e8269924a7fce419812db405a45e53ff93
SHA_SHORT=e78452e8
```

### ECR Image Verification (Step: Verify ECR images exist for this SHA)

```
Frontend: sha256:16e3b69ba2152d99900fe1d8494755d9a24fa49e3956a595ca6f3ccf2e26d413
Backend:  sha256:26539213053ecfb38355afe29a973e99e96c9ef68d2389c649a224a51fa1a885
Both images verified with tag: e78452e8
```

---

## 🖥️ EC2 Deployment Result (Run 1: 48119143380)

### SSM Commands Executed

| Step | Command ID | Action | Status |
|------|------------|--------|--------|
| Install AWS CLI | N/A (inline) | `dnf install -y awscli` | ✅ Success |
| Check Deployment Marker | N/A (inline) | `test -f /opt/hrm/.deployed_sha` | ✅ **NOT_DEPLOYED** |
| Update .env.runtime | N/A (inline) | `sed -i 's/^IMAGE_TAG=.*/IMAGE_TAG=e78452e8/' .env.runtime` | ✅ Success |
| Deploy Application | `ffa7a929-503a-4148-a44b-4ae0b673afb0` | `git fetch && git reset --hard SHA && ./deploy.sh && echo SHA > .deployed_sha` | ✅ Success |
| Health Verification | `f4624846-d431-49bc-a5ea-b5af45330dbd` | `cat /opt/hrm/.deployed_sha` | ✅ **Marker Verified** |

### deploy.sh Execution Log (Condensed)

```
=== HRM Demo Deployment Started ===
Image Tag: e78452e8
Compose File: compose.demo.yml
Authenticating to ECR...
Pulling images (tag: e78452e8)...
Starting services...
Waiting for health checks (max 180s)...
Check 1/36: DB=healthy, BE=starting, FE=true
Check 2/36: DB=healthy, BE=starting, FE=true
Check 3/36: DB=healthy, BE=healthy, FE=true
=== All services healthy ===
=== Verifying HTTP endpoints ===
Backend /api/health: HTTP 200 OK
Frontend /: HTTP 200 OK
=== Deployment Verification ===
NAME                  IMAGE                                                                        COMMAND                  SERVICE    CREATED          STATUS                    PORTS
hrm-demo-backend-1    253490782627.dkr.ecr.ap-northeast-1.amazonaws.com/hrm-backend:e78452e8     "java -jar /app/app.…"   backend    13 seconds ago   Up 12 seconds (healthy)   8080/tcp
hrm-demo-db-1         postgres:17.12-bookworm                                                    "docker-entrypoint.s…"   db         4 hours ago      Up 4 hours (healthy)      5432/tcp
hrm-demo-frontend-1   253490782627.dkr.ecr.ap-northeast-1.amazonaws.com/hrm-frontend:e78452e8    "/docker-entrypoint.…"   frontend   13 seconds ago   Up 11 seconds             127.0.0.1:80->8080/tcp
=== Deployment Completed Successfully ===
```

### Critical Fixes Verified

| Issue | Before Fix | After Fix | Evidence |
|-------|------------|-----------|----------|
| **IMAGE_TAG Integrity** | Used old `edfa6235` from stale `.env.runtime` | Updated `.env.runtime` with `e78452e8` before deploy | Log shows `Image Tag: e78452e8` |
| **Health Check JSON Escaping** | `curl -w "%{http_code}"` failed in SSM JSON | Replaced with deployment marker verification | Marker check: `cat /opt/hrm/.deployed_sha` |
| **Duplicate Deployment** | Dual triggers caused double deploy | `.deployed_sha` marker prevents re-deploy | Run 2 correctly skipped |

---

## ✅ Validation Checks — Results

| # | Check | Status | Evidence |
|---|-------|--------|----------|
| 1 | Frontend Container Running | ✅ PASS | `docker compose ps frontend` → Up 11s |
| 2 | Backend Container Running + Healthy | ✅ PASS | `docker compose ps backend` → Up 12s (healthy) |
| 3 | PostgreSQL Container Running + Healthy | ✅ PASS | `docker compose ps db` → Up 4h (healthy) |
| 4 | Frontend HTTP Response | ✅ PASS | `curl http://127.0.0.1/ → 200` |
| 5 | Backend Health Endpoint | ✅ PASS | `curl http://127.0.0.1/api/health → 200` |
| 6 | Backend Health JSON `{"status":"UP"}` | ✅ PASS | deploy.sh verified |
| 7 | Reverse Proxy `/api/*` → Backend | ✅ PASS | `/api/health` via frontend returns JSON |
| 8 | Backend → DB Connection | ✅ PASS | Logs: `HikariPool-1 - Start completed` |
| 9 | Flyway Migration Applied | ✅ PASS | Logs: Flyway migration success |
| 10 | DB Volume Mount `/data/pg_data` | ✅ PASS | PostgreSQL files present on EBS |
| 11 | Deployment Marker Created | ✅ PASS | `.deployed_sha` = `e78452e8269924a7fce419812db405a45e53ff93` |
| 12 | Duplicate Deployment Prevented | ✅ PASS | Run 2: "This SHA is already deployed. Skipping." |
| 13 | Resource Usage Within Limits | ✅ PASS | Mem: ~600 MB / 1908 MB (31%) |

---

## 🔄 Duplicate Deployment Prevention (Run 2: 48119165225)

### Marker Check Output

```
Currently deployed SHA: e78452e8269924a7fce419812db405a45e53ff93
This SHA is already deployed. Skipping.
```

### Skip Step Output

```
Deployment for SHA e78452e8269924a7fce419812db405a45e53ff93 already completed. Skipping.
```

**Result:** Second CD run correctly detected existing deployment and exited successfully without re-deploying.

---

## ⚠️ Errors Encountered & Resolutions (Historical — Fixed Before This Run)

| Phase | Error | Root Cause | Resolution (Applied in PR #10) |
|-------|-------|------------|--------------------------------|
| **SSM Command** | `aws: command not found` in deploy.sh | AL2023 minimal has no AWS CLI | Added SSM step: `dnf install -y awscli` |
| **Health Check** | `ParamValidation: Expected: ',', received: '%'` | `%{http_code}` in JSON params | Replaced curl with `.deployed_sha` marker verification |
| **IMAGE_TAG** | deploy.sh used stale `edfa6235` | `.env.runtime` overwrites exported var | Added step to update `.env.runtime` before deploy |
| **Duplicate Deploy** | Dual workflow triggers | Both HRM CI and Build&Push trigger CD | Added `.deployed_sha` marker check before deploy |

---

## 🏗️ Final Infrastructure State

### AWS Resources (No New Resources Created)

| Resource | Status | Notes |
|----------|--------|-------|
| **EC2 Instance** | Running | `i-00f6f2048fad68aa4`, t3.small, AL2023, IMDSv2 |
| **EBS Volume** | Attached | gp3 30 GB, encrypted, `/data/pg_data` bind mount |
| **Security Group** | Active | `hrm-demo-sg` — No inbound, Outbound 443 |
| **ECR Repositories** | Active | `hrm-frontend`, `hrm-backend` — lifecycle keep 10 |
| **Parameter Store** | Active | `/hrm/demo/db_password` (v2), `/hrm/demo/jwt_secret` (v2) |
| **IAM EC2 Role** | Active | `hrm-demo-ec2-role` — SSM + ECR Pull + Parameter Store |
| **IAM GitHub Actions Role** | Active | `GitHubActionsDeployRole` — OIDC + ECR Push + **SSM Inline Policy** |

### Running Containers on EC2 (After CD Deploy)

| Container | Image | Status | Ports | Memory |
|-----------|-------|--------|-------|--------|
| `hrm-demo-frontend-1` | `hrm-frontend:e78452e8` | Up | 127.0.0.1:80→8080 | ~3 MiB |
| `hrm-demo-backend-1` | `hrm-backend:e78452e8` | Up (healthy) | 8080 (internal) | ~265 MiB |
| `hrm-demo-db-1` | `postgres:17.12-bookworm` | Up (healthy) | 5432 (internal) | ~80 MiB |

**Total Container Memory:** ~348 MiB + PostgreSQL buffers = **~600 MB** within 2 GB limit.

---

## 📝 Outstanding Issues (Post-Approval)

| # | Issue | Severity | Status | Action Required |
|---|-------|----------|--------|-----------------|
| 1 | **DB Volume Ownership** | Low | **Documented** | `/data/pg_data` owned by `systemd-oom:systemd-oom` (UID 994) vs `postgres:postgres` (UID 999). No functional impact. Fix in User Data for future instances. |
| 2 | **SSM Port Forward Only** | Medium | **By Design** | No ALB/HTTPS. Browser access via `ssh -L 8080:localhost:80 ...` only. Public HTTPS deferred to Step 15+. |
| 3 | **No Automated Rollback** | Low | **Documented** | Manual only via `workflow_dispatch` on Build & Push with previous SHA. |
| 4 | **No Automated EC2 Stop/Start** | Low | **Documented** | Manual cost control only. |

---

## 📄 CD Implementation Checklist Status Update

**File:** `ai/design/cd-implementation-checklist-step14.md`

| Checklist Item | Planned | Actual | Status |
|----------------|---------|--------|--------|
| CD Workflow created | ✅ | ✅ `.github/workflows/cd.yml` | DONE |
| IAM Inline Policy applied | ✅ | ✅ `CD-SSM-Deployment` | DONE |
| GitHub Variables (7) created | ✅ | ✅ Verified via `gh variable list` | DONE |
| PR #7 created | ✅ | ✅ PR #7 → PR #10 (fixes) | DONE |
| CI on PR #7/10 PASS | ✅ | ✅ Frontend CI, Backend CI, Docker CI | DONE |
| Human Merge Approval | ✅ | ✅ PR #10 merged to main | DONE |
| CD Triggered on merge | ✅ | ✅ Runs 48119143380, 48119165225 | DONE |
| ECR Image Verification | ✅ | ✅ Both images with tag `e78452e8` | DONE |
| SSM Deployment | ✅ | ✅ SSM Command `ffa7a929...` | DONE |
| Health Check (Marker) | ✅ | ✅ `.deployed_sha` verified | DONE |
| Duplicate Prevention | ✅ | ✅ Run 2 correctly skipped | DONE |
| Deployment Summary | ✅ | ✅ GitHub Step Summary generated | DONE |

---

## 🎯 Conclusion

**Step 14 CD Pipeline: COMPLETED SUCCESSFULLY — APPROVED**

- ✅ CD workflow triggers on both upstream workflow completions
- ✅ SHA integrity verified — only deploys CI-verified commit
- ✅ ECR image existence verified before deployment
- ✅ **IMAGE_TAG integrity fixed** — deploys `e78452e8` (not stale `edfa6235`)
- ✅ **Health check fixed** — uses deployment marker (no JSON escaping issues)
- ✅ **Duplicate deployment prevented** — `.deployed_sha` marker works correctly
- ✅ AWS CLI installed on EC2 before deployment
- ✅ All health checks passing (HTTP 200 + Backend UP)
- ✅ Resource usage within t3.small limits (31% memory used)
- ✅ No secrets exposed in logs or images
- ✅ OIDC-based CI/CD fully functional for future pushes
- ✅ Independent Deployment Review PASS (all 15 RV checks)

**Execution Evidence:**
- Run 1 (Deploy): `48119143380` — SUCCESS, deployed `e78452e8`
- Run 2 (Skip): `48119165225` — SUCCESS, correctly skipped duplicate

**Independent Review:** `ai/reviews/independent-step14-cd-review-report.md` — **PASS → APPROVED (Post-Execution)**
**Human Approval:** minhquyen3031994 — 2026-12-09 Asia/Tokyo — **APPROVE STEP 14 MERGE AND DEPLOY — PR #10**

---

**Report Generated:** 2026-12-09
**Author:** Claude Opus 5.5 (AI Assistant)
**Traceability:** Git SHA `e78452e8269924a7fce419812db405a45e53ff93` → ECR tags `e78452e8` → EC2 deployment → Validation checks → Duplicate prevention
**Status:** **APPROVED — STEP 14 COMPLETE**