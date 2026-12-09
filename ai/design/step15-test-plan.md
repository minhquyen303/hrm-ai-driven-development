# STEP 15 — CI/CD END-TO-END VALIDATION TEST PLAN

**Project:** HRM — AI-Driven Development  
**Date:** 2026-12-09  
**Status:** **APPROVED — Baseline**  
**Phase:** Phase A — Create Test Plan (Phase B execution pending approval)  
**Human Approval:** minhquyen3031994 — 2026-12-09 Asia/Tokyo — **APPROVE STEP 15 — CI/CD VALIDATED**

---

## 1. Current System Baseline (from Step 13 & 14 Evidence)

| Item | Value | Source |
|------|-------|--------|
| **Current Deployed SHA** | `e78452e8269924a7fce419812db405a45e53ff93` (short: `e78452e8`) | Step 14 Report, CD Run `48119143380` |
| **Previous Working SHA** | `edfa6235a8bd41be9ee29d71c9945b1ce093a7d8` (short: `edfa6235`) | Step 13 Report, Manual Deploy |
| **ECR Frontend Images** | `e78452e8`, `edfa6235` (both short + full SHA tags) | Step 14 ECR Verification |
| **ECR Backend Images** | `e78452e8`, `edfa6235` (both short + full SHA tags) | Step 14 ECR Verification |
| **EC2 Instance** | `i-00f6f2048fad68aa4` (t3.small, AL2023, SSM Online) | Step 12/13/14 Infrastructure |
| **Deployment Dir** | `/opt/hrm` | GitHub Variable `DEPLOYMENT_DIR` |
| **Compose File** | `compose.demo.yml` | GitHub Variable `COMPOSE_FILE` |
| **DB Volume** | `/data/pg_data` (bind mount on EBS gp3 30GB) | Step 13 Validation Check #10 |
| **SSM Access** | Verified via CD Runs `48119143380`, `48119165225` | Step 14 Execution Report |

**Health Status (Current):**  
- Frontend: HTTP 200 on `http://127.0.0.1/` (via SSM port forward)
- Backend: HTTP 200 on `http://127.0.0.1/api/health` with `{"status":"UP"}`
- PostgreSQL: Healthy, Flyway migration applied
- Memory: ~600 MB / 1908 MB (31%)

---

## 2. Test Cases

| Test ID | Scenario | Execution Method | Expected Result | Risk | Recovery |
|---------|----------|------------------|-----------------|------|----------|
| **TC-CD-01** | End-to-End Deployment Validation | **Reuse Step 14 evidence** — CD Run `48119143380` deployed SHA `e78452e8` successfully. Verify: SHA integrity, ECR images exist, SSM command succeeded, health checks PASS, deployment marker created. | All Step 14 validation checks PASS (13/13). No new deployment needed. | LOW | N/A — evidence already exists |
| **TC-CD-02** | CI Failure Protection | **Reuse historical evidence** — CI workflow has fail-fast (no `continue-on-error`, no `|| true`). Any failed job blocks CD trigger (CD condition: `conclusion == 'success'` AND both upstream workflows PASS on same SHA). No deployment occurs for failed CI. | CI FAIL → CD not triggered / CD exits early. Current EC2 version unchanged. | LOW | N/A — configuration verified |
| **TC-CD-03** | Deployment Failure Detection | **Safe test via deploy.sh** — Use `workflow_dispatch` on Build & Push with **non-existent SHA tag** (e.g., `invalid-sha`) to verify CD fails at ECR verification step. CD step `verify-ecr` calls `aws ecr describe-images` — fails fast if tag not found. deploy.sh not executed. | CD FAIL at ECR verification. SSM command not sent. EC2 version unchanged. | LOW | No EC2 change; CD workflow fails fast |
| **TC-CD-04** | Manual Rollback to Previous Version | **SSM command** — Send `AWS-RunShellScript` to EC2: `cd /opt/hrm && git fetch origin main && git reset --hard <PREV_SHA_FULL> && sed -i 's/^IMAGE_TAG=.*/IMAGE_TAG=<PREV_SHA_SHORT>/' .env.runtime && ./deploy.sh && echo <PREV_SHA_FULL> > .deployed_sha`. Verify health checks PASS. | Rollback to `edfa6235` successful. Frontend 200, Backend 200 + `{"status":"UP"}`, DB healthy. Marker updated. | MEDIUM | If rollback fails: re-run with current SHA `e78452e8` (known good) |
| **TC-CD-05** | Restore to Latest Version | **SSM command** — Same as TC-CD-04 but target SHA `e78452e8`. Verify health checks PASS. | Restore to `e78452e8` successful. All endpoints healthy. Marker updated. | MEDIUM | If restore fails: re-run rollback to `edfa6235` |
| **TC-CD-06** | Data Persistence | **Pre/post DB check** — Before TC-CD-04: `docker exec hrm-demo-db-1 psql -U hrm_user -d hrm_demo -c "SELECT COUNT(*) FROM test_marker;"`. Insert test row if table exists. After each rollback/restore: verify row count unchanged. | Data persisted across deployments. Volume `/data/pg_data` not recreated. | LOW | No `docker compose down -v` used; bind mount preserved |
| **TC-CD-07** | Health Check & Logging | **Verify evidence** — Step 14 deploy.sh logs show: container health, HTTP 200 endpoints, reverse proxy, DB connectivity. SSM command logs captured. GitHub Actions step summaries generated. | All health layers verified: container, HTTP, reverse proxy, DB. Logs available in GH Actions + SSM. | LOW | N/A — evidence already captured |

---

## 3. Test Execution Plan

### Phase A: Test Plan Creation (Current)
- [x] Define baseline from Step 13/14 evidence
- [x] Define 7 test cases with execution methods
- [x] Identify risks and recovery procedures
- [x] **APPROVED — Human Decision: APPROVE STEP 15 TEST PLAN** (2026-12-09 Asia/Tokyo, minhquyen3031994)

### Phase B: Execution — **NOT REQUIRED** (Per Independent Review)

Independent Review `independent-step15-cicd-validation-review-report.md` determined **existing evidence from Step 13 and Step 14 is sufficient** for all 14 validation checks. No live test execution needed.

| Test Case | Validation Method | Evidence Source | Execution Required |
|-----------|-------------------|-----------------|-------------------|
| TC-CD-01 | Evidence Reuse | Step 14 Run `48119143380` | **NO** |
| TC-CD-02 | Configuration Review | CI/CD workflow code review | **NO** |
| TC-CD-03 | Configuration Review | CD workflow `verify-ecr` step logic | **NO** |
| TC-CD-04 | Procedure Documented | Test Plan rollback procedure | **NO** (deferred) |
| TC-CD-05 | Procedure Documented | Test Plan restore procedure | **NO** (deferred) |
| TC-CD-06 | Evidence Reuse | Step 13 RV-12 DB volume check | **NO** |
| TC-CD-07 | Evidence Reuse | Step 13/14 deploy.sh logs, GH Actions summaries | **NO** |

> **Human Decision**: Approve test plan with evidence-reuse approach. Phase B live execution (TC-CD-03, 04, 05, 06) **deferred** — not required for validation. Rollback/restore procedures documented for future use.

---

## 4. Required Human Approvals — **COMPLETED**

| Approval Point | Description | Required | Status |
|----------------|-------------|----------|--------|
| **APPROVE STEP 15 TEST PLAN** | Approve this test plan with evidence-reuse approach | **YES** | ✅ **APPROVED** (2026-12-09, minhquyen3031994) |
| **TC-CD-03 Execution** | Trigger Build & Push with invalid SHA | **NO** | **DEFERRED** — Config review sufficient |
| **TC-CD-04 Rollback** | Manual rollback to `edfa6235` via SSM | **NO** | **DEFERRED** — Procedure documented |
| **TC-CD-05 Restore** | Restore to `e78452e8` via SSM | **NO** | **DEFERRED** — Procedure documented |
| **TC-CD-06 DB Access** | Query PostgreSQL for data persistence | **NO** | **DEFERRED** — Step 13 evidence sufficient |

---

## 5. Cost & Downtime Estimate

| Item | Estimate |
|------|----------|
| GitHub Actions minutes | ~5 min (TC-CD-03 only; others reuse evidence) |
| AWS SSM commands | ~6 commands × 30s = negligible |
| EC2 downtime | ~2-3 min per rollback/restore (deploy.sh ~23s + health wait) |
| Data risk | LOW — bind mount preserved, no `down -v`, no schema changes |
| Total estimated cost | <$0.01 |

---

## 6. Cleanup & Recovery Plan — **No Live Execution Performed**

| Scenario | Recovery Action |
|----------|-----------------|
| N/A — No live test execution | System remains on SHA `e78452e8` (validated healthy) |
| Future rollback needed | Use documented procedure: SSM `git reset --hard <SHA>`, update `.env.runtime` IMAGE_TAG, run `deploy.sh` |
| Future restore needed | Same procedure targeting `e78452e8` |
| DB verification needed | `docker exec hrm-demo-db-1 psql -U hrm_user -d hrm_demo -c "SELECT COUNT(*) FROM test_marker;"` |
| Health check needed | `curl http://127.0.0.1/api/health` and `curl http://127.0.0.1/` via SSM Port Forward |

---

## 7. Final System State — **ACTUAL (Post Step 14, Validated by Independent Review)**

| Component | Actual State |
|-----------|--------------|
| **Deployed Version** | `e78452e8` (Human-confirmed via Independent Review) |
| **Frontend** | HTTP 200 on port 80 (verified Step 13/14) |
| **Backend** | HTTP 200 on `/api/health` with `{"status":"UP"}` (verified Step 13/14) |
| **PostgreSQL** | Healthy, Flyway applied, data persisted (verified Step 13 RV-12) |
| **Deployment Marker** | `.deployed_sha` = `e78452e8269924a7fce419812db405a45e53ff93` (verified Step 14 Run 48119143380) |
| **ECR Images** | Both `e78452e8` and `edfa6235` retained (lifecycle: keep 10, verified Step 14) |
| **Cleanup** | No test artifacts created; no test marker table/row (no live execution) |
| **Memory** | ~600 MB / 1908 MB (31%) — within t3.small limits |

---

## 8. Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| Independent Review `independent-step15-cicd-validation-review-report.md` / v1.0 | **APPROVE STEP 15 — CI/CD VALIDATED** | minhquyen3031994 | 2026-12-09 Asia/Tokyo | All 14 RV checks PASS; CI/CD End-to-End validated; System healthy on SHA `e78452e8`; Ready for Step 16 |

> **Test Plan Status: APPROVED** — No live execution required (evidence reuse from Step 13/14 sufficient per Independent Review). Phase B execution deferred; no CI/CD workflow, IAM, or AWS infrastructure changes.