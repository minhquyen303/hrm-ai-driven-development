---
title: HRM CD Pipeline Execution Plan — Step 14
version: 1.0
status: DRAFT
author: Claude Opus 5.5
date: 2026-12-09
approval: WAITING FOR HUMAN APPROVAL
---

# HRM CD Pipeline Execution Plan — Step 14

**Prerequisite:** Step 13 Manual Deployment — **APPROVED & EXECUTED**  
**Reused Infrastructure:** EC2 `i-00f6f2048fad68aa4`, ECR `hrm-frontend`/`hrm-backend`, OIDC `GitHubActionsDeployRole`, `infra/aws/deploy.sh`, `infra/aws/compose.demo.yml`  
**Scope:** Minimum Acceptable CD Foundation — Demo only. No Blue/Green, no Multi-env, no Auto Rollback.

---

## 1. IAM Permission Addition (Only Change to AWS)

### 1.1 Current GitHubActionsDeployRole Permissions

| Action | Resource | Status |
|--------|----------|--------|
| `ecr:BatchCheckLayerAvailability` | `arn:aws:ecr:ap-northeast-1:253490782627:repository/hrm-frontend` | ✅ Existing |
| `ecr:CompleteLayerUpload` | `arn:aws:ecr:ap-northeast-1:253490782627:repository/hrm-frontend` | ✅ Existing |
| `ecr:InitiateLayerUpload` | `arn:aws:ecr:ap-northeast-1:253490782627:repository/hrm-frontend` | ✅ Existing |
| `ecr:PutImage` | `arn:aws:ecr:ap-northeast-1:253490782627:repository/hrm-frontend` | ✅ Existing |
| `ecr:UploadLayerPart` | `arn:aws:ecr:ap-northeast-1:253490782627:repository/hrm-frontend` | ✅ Existing |
| `ecr:GetAuthorizationToken` | `*` | ✅ Existing |
| *(same 6 actions for `hrm-backend`)* | | ✅ Existing |

### 1.2 Additional Permissions Required for CD

| Action | Resource | Purpose |
|--------|----------|---------|
| `ssm:SendCommand` | `arn:aws:ec2:ap-northeast-1:253490782627:instance/i-00f6f2048fad68aa4` | Trigger deployment on EC2 |
| `ssm:GetCommandInvocation` | `arn:aws:ssm:ap-northeast-1:253490782627:command/*` | Poll command status & output |
| `ssm:ListCommandInvocations` | `arn:aws:ssm:ap-northeast-1:253490782627:*` | List invocations for the instance |

> **No new IAM Role.** Inline policy update to existing `GitHubActionsDeployRole`.  
> **No EC2 Role changes.** Reuse `hrm-demo-ec2-role` (already has SSM + ECR Pull + Parameter Store).

---

## 2. GitHub Actions Variables (No Secrets)

| Variable | Value |
|----------|-------|
| `AWS_REGION` | `ap-northeast-1` |
| `AWS_ROLE_ARN` | `arn:aws:iam::253490782627:role/GitHubActionsDeployRole` |
| `EC2_INSTANCE_ID` | `i-00f6f2048fad68aa4` |
| `ECR_FRONTEND_REPOSITORY` | `hrm-frontend` |
| `ECR_BACKEND_REPOSITORY` | `hrm-backend` |
| `DEPLOYMENT_DIR` | `/opt/hrm` |
| `COMPOSE_FILE` | `compose.demo.yml` |

> All values non-sensitive. No AWS Access Keys in GitHub.

---

## 3. CD Workflow — `.github/workflows/cd.yml`

### 3.1 Trigger: `workflow_run` (after CI + Build & Push succeed)

```yaml
on:
  workflow_run:
    workflows: ["HRM CI", "Build & Push Docker Images (OIDC)"]
    types: [completed]
    branches: [main]
```

### 3.2 Concurrency

```yaml
concurrency:
  group: cd-deploy-demo
  cancel-in-progress: false  # Never cancel active EC2 deployment
```

### 3.3 Permissions

```yaml
permissions:
  id-token: write   # For OIDC assume role
  contents: read    # Checkout CI-tested SHA
```

### 3.4 Job Flow

| Step | Action | Validation |
|------|--------|------------|
| 1 | Verify triggering workflows: both `HRM CI` AND `Build & Push` completed `success` on same SHA | Fail if either missing/failed |
| 2 | Checkout exact CI-tested commit SHA (`github.event.workflow_run.head_sha`) | `persist-credentials: false` |
| 3 | Configure AWS Credentials via OIDC (`GitHubActionsDeployRole`) | Assume role, 1h session |
| 4 | Verify ECR images exist for this SHA tag (short + full) | `aws ecr describe-images` |
| 5 | Send SSM Command to EC2: deploy.sh with IMAGE_TAG | `aws ssm send-command --document-name AWS-RunShellScript` |
| 6 | Poll SSM command until terminal state (Success/Failed/TimedOut) | Max 300s, interval 10s |
| 7 | Parse command output → verify exit code 0 | Non-zero = deployment FAIL |
| 8 | Health Check: `curl http://<EC2-private-ip>/api/health` via SSM | Must return 200 + `{"status":"UP"}` |
| 9 | Report result: PASS / FAIL with evidence | Job summary + exit code |

### 3.5 SSM Command Payload (deploy.sh wrapper)

```bash
# Runs on EC2 as root via SSM
cd /opt/hrm
git fetch origin main
git checkout ${{ github.event.workflow_run.head_sha }}
export IMAGE_TAG=${{ github.event.workflow_run.head_sha_short }}
./deploy.sh
```

> `deploy.sh` already: pulls ECR images via EC2 IAM role, runs compose, validates HTTP endpoints, exits non-zero on failure.

---

## 4. Deployment Script — Reuse Existing `infra/aws/deploy.sh`

**No changes needed.** Current script already:
- Loads `IMAGE_TAG` from `.env.runtime` (created by SSM command)
- Authenticates ECR via EC2 IAM role
- Pulls images, starts compose
- Waits 180s for container health
- **Verifies HTTP endpoints** (`/api/health` → 200 + JSON, `/` → 200)
- Exits non-zero if any check fails

> `.env.runtime` creation is part of SSM command (step 5), using Parameter Store via EC2 IAM role — same as Step 13.

---

## 5. Health Check & Failure Handling

| Scenario | Detection | Action |
|----------|-----------|--------|
| CI / Build & Push failed | `workflow_run` conclusion ≠ `success` | CD not triggered |
| ECR image missing for SHA | `describe-images` returns empty | CD job FAIL, no SSM sent |
| SSM command timeout (300s) | Polling reaches max attempts | CD job FAIL, report command ID |
| SSM command exit code ≠ 0 | `GetCommandInvocation` output | CD job FAIL, include logs |
| Health endpoint check fails | `curl` non-200 or JSON mismatch | CD job FAIL |
| EC2 not running / SSM offline | `SendCommand` returns InvalidInstanceId | CD job FAIL, human intervention |

**Rollback (Manual Only):** Re-run previous successful SHA via `workflow_dispatch` or manual SSM.  
**No auto-rollback.** Step 15 covers failure/rollback testing.

---

## 6. End-to-End Pipeline Validation Plan

| Phase | Trigger | Expected Result | Evidence |
|-------|---------|-----------------|----------|
| 1. CI on main | Push to main | All 3 jobs PASS | GH Actions run URL |
| 2. Build & Push | CI success (workflow_run) | Images in ECR with SHA tags | ECR describe-images |
| 3. CD Deploy | Both 1 & 2 success | SSM command Success, Health PASS | SSM Command ID, curl output |
| 4. Browser Verify | Human via SSM Port Forward | Frontend loads, `/api/health` → UP | Screenshot / confirmation |

---

## 7. Files to Create / Modify

| File | Action | Description |
|------|--------|-------------|
| `.github/workflows/cd.yml` | **Create** | CD workflow (workflow_run trigger) |
| IAM Policy (inline) | **Update** | Add 3 SSM permissions to `GitHubActionsDeployRole` |
| GitHub Variables | **Create** | 7 variables (non-sensitive) |

> **No changes to:** `deploy.sh`, `compose.demo.yml`, Dockerfiles, application code, EC2 IAM Role, Security Groups.

---

## 8. Cost Impact

| Item | Impact |
|------|--------|
| GitHub Actions minutes | ~2-3 min per deployment (Linux runner) |
| ECR storage | Existing (lifecycle keep 10) |
| EC2 runtime | Only during deployment (~1 min) + testing |
| SSM / CloudWatch Logs | Negligible (free tier) |
| **Total Additional** | **<$1/month** |

---

## 9. Execution Plan Summary Table

| Action | Target | Proposed Change | Risk | Validation |
|--------|--------|-----------------|------|------------|
| Add SSM permissions | `GitHubActionsDeployRole` (IAM) | Inline policy: `ssm:SendCommand`, `ssm:GetCommandInvocation`, `ssm:ListCommandInvocations` on specific EC2/command ARNs | Low | IAM Policy Simulator + test deployment |
| Create CD workflow | `.github/workflows/cd.yml` | New file: workflow_run trigger, OIDC, SSM deploy, health check | Low | Syntax check + dry-run on test branch |
| Create GitHub Variables | Repository Settings | 7 non-sensitive variables | None | Workflow reads correctly |
| Test deployment | EC2 `i-00f6f2048fad68aa4` | Full pipeline: push → CI → Build&Push → CD → Health | Medium | All 4 validation phases PASS |

---

## 10. Approval Gate

**DỪNG TẠI ĐÂY — CHỜ HUMAN APPROVAL**

```
APPROVE STEP 14 EXECUTION PLAN
```

Sau khi approve → Phase B (Implementation): tạo branch, cập nhật IAM, tạo workflow, tạo variables, validate, commit, PR.

---
**Status:** `WAITING FOR HUMAN APPROVAL`  
**Next:** Human review → `APPROVE STEP 14 EXECUTION PLAN` → Implementation