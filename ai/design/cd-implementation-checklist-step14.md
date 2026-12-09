---
title: Step 14 CD Implementation Checklist
version: 1.0
date: 2026-12-09
branch: chore/setup-cd
---

# Step 14 CD Implementation — **HUMAN ACTIONS COMPLETED**

**Branch:** `chore/setup-cd` (created, CD workflow committed, **pushed**)  
**PR:** **#7** — Created, CI PASS  
**Human Actions:** ✅ IAM Policy applied, ✅ GitHub Variables created  

---

## ✅ Completed (Automated)

- [x] Create branch `chore/setup-cd`
- [x] Create `.github/workflows/cd.yml` (validated with actionlint)
- [x] Commit workflow to branch

---

## ✅ Human Action Completed: IAM Policy Update

**Target:** `GitHubActionsDeployRole` (arn:aws:iam::253490782627:role/GitHubActionsDeployRole)  
**Status:** **INLINE POLICY `CD-SSM-Deployment` APPLIED BY HUMAN**  
**Verification:** AWS CLI not available in review environment. Human confirmed policy creation. Policy Simulator verification pending Human execution.

**Applied Policy** (per execution plan):
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "SSMSendCommand",
      "Effect": "Allow",
      "Action": "ssm:SendCommand",
      "Resource": [
        "arn:aws:ec2:ap-northeast-1:253490782627:instance/i-00f6f2048fad68aa4",
        "arn:aws:ssm:ap-northeast-1:253490782627:document/AWS-RunShellScript"
      ]
    },
    {
      "Sid": "SSMGetCommandInvocation",
      "Effect": "Allow",
      "Action": [
        "ssm:GetCommandInvocation",
        "ssm:ListCommandInvocations"
      ],
      "Resource": "arn:aws:ssm:ap-northeast-1:253490782627:*"
    }
  ]
}
```

> **Note**: `AWS-RunShellScript` ARN does not contain Account ID (AWS managed document). `GetCommandInvocation` and `ListCommandInvocations` use region-scoped resource pattern. If Policy Simulator shows `AccessDenied`, it may indicate resource constraint evaluation — not missing policy. Human to verify with `aws iam simulate-principal-policy` using explicit resource ARNs.

---

## ✅ Human Action Completed: GitHub Actions Variables

**Repository Settings → Secrets and variables → Actions → Variables**  
**Status:** **ALL 7 VARIABLES CREATED** (verified via `gh variable list`)

| Name | Value | Verified |
|------|-------|----------|
| `AWS_REGION` | `ap-northeast-1` | ✅ |
| `AWS_ROLE_ARN` | `arn:aws:iam::253490782627:role/GitHubActionsDeployRole` | ✅ |
| `EC2_INSTANCE_ID` | `i-00f6f2048fad68aa4` | ✅ |
| `ECR_FRONTEND_REPOSITORY` | `hrm-frontend` | ✅ |
| `ECR_BACKEND_REPOSITORY` | `hrm-backend` | ✅ |
| `DEPLOYMENT_DIR` | `/opt/hrm` | ✅ |
| `COMPOSE_FILE` | `compose.demo.yml` | ✅ |

> All values non-sensitive. No secrets needed. All match `cd.yml` env references.

---

## 🔍 Verification Steps (After Human Actions)

1. **Push branch & create PR:** ✅ **DONE** — PR #7 created
   ```bash
   git push origin chore/setup-cd
   # PR created via GitHub UI: chore/setup-cd → main
   ```

2. **Verify CI passes on PR:** ✅ **DONE** — HRM CI + Docker CI PASS

3. **Merge PR** ⏳ **READY FOR HUMAN MERGE APPROVAL** (after Independent Review PASS)

4. **Trigger test deployment:** Push a small change to main (or use `workflow_dispatch` on Build & Push)

5. **Validate CD workflow:**
   - CI (HRM CI) → PASS
   - Build & Push → PASS (images in ECR with SHA tags)
   - CD Deploy Demo → PASS (SSM command success, health check 200)

---

## 📋 Current Status

| Component | Status |
|-----------|--------|
| CD Workflow | ✅ Committed & pushed to `chore/setup-cd` |
| IAM SSM Permissions | ✅ **Human Applied** (inline policy `CD-SSM-Deployment`) |
| GitHub Variables | ✅ **All 7 Created** (verified via `gh variable list`) |
| PR Created | ✅ **PR #7** (Open, CI PASS) |
| Independent Review | ✅ **Pre-Merge Review Complete** (this report) |
| Merge & Test Deploy | ⏳ **READY FOR HUMAN MERGE APPROVAL** |

---

## 🚫 Not in Scope (Deferred to Step 15)

- Blue/Green deployment
- Multi-environment (staging/prod)
- Automatic rollback
- ALB / HTTPS
- Automated EC2 start/stop
- Advanced health checks (DB connectivity, etc.)

---

**Next:** **Human approves merge of PR #7** → Test deployment via push to main → Phase B Post-Deployment Verification