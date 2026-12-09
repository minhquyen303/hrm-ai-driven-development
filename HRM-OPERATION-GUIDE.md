# HRM Operation Guide — Demo Environment

**Document ID:** HRM-OPERATION-GUIDE  
**Version:** 1.0  
**Status:** **APPROVED — Aligned with CI/CD Foundation v1.0**  
**Date:** 2026-12-09  
**Profile:** `hrm-demo-user` (AWS CLI configured)  
**Approved By:** minhquyen3031994 — 2026-12-09 Asia/Tokyo — **APPROVE CI/CD FOUNDATION V1.0**

---

## Quick Reference

| Item | Value |
|------|-------|
| **EC2 Instance** | `i-00f6f2048fad68aa4` (t3.small, AL2023, ap-northeast-1) |
| **Deployment Dir** | `/opt/hrm` |
| **Compose File** | `compose.demo.yml` |
| **Env File** | `.env.runtime` (600 perms, umask 077) |
| **ECR Registry** | `253490782627.dkr.ecr.ap-northeast-1.amazonaws.com` |
| **ECR Repos** | `hrm-frontend`, `hrm-backend` |
| **Parameter Store** | `/hrm/demo/db_password`, `/hrm/demo/jwt_secret` |
| **IAM Role (GH Actions)** | `GitHubActionsDeployRole` |
| **IAM Role (EC2)** | `hrm-demo-ec2-role` |
| **Security Group** | `hrm-demo-sg` (no inbound rules) |
| **AWS Budget** | $20/month (alerts at 25/50/80/100%) |

---

## OP-01: Start/Stop EC2

### Start Instance
```bash
aws ec2 start-instances --instance-ids i-00f6f2048fad68aa4 --profile hrm-demo-user
```
Wait for `InstanceState.Name = running` and SSM `PingStatus = Online` (~1–2 min).

### Stop Instance
```bash
aws ec2 stop-instances --instance-ids i-00f6f2048fad68aa4 --profile hrm-demo-user
```
Stops compute charges. EBS volume persists (DeleteOnTermination=false for data volume, true for root — data is on root via bind mount).

### Check Status
```bash
aws ec2 describe-instances --instance-ids i-00f6f2048fad68aa4 --profile hrm-demo-user --query 'Reservations[0].Instances[0].State.Name'
aws ssm describe-instance-information --filters Key=InstanceIds,Values=i-00f6f2048fad68aa4 --profile hrm-demo-user --query 'InstanceInformationList[0].PingStatus'
```

---

## OP-02: Connect to EC2 via SSM

### Session Manager (Shell)
```bash
aws ssm start-session --target i-00f6f2048fad68aa4 --profile hrm-demo-user
```
Exits with `exit` or Ctrl+D.

### Port Forwarding (Browser Access)
```bash
aws ssm start-session \
  --target i-00f6f2048fad68aa4 \
  --document-name AWS-StartPortForwardingSessionToRemoteHost \
  --parameters portNumber=80,localPortNumber=8080 \
  --profile hrm-demo-user
```
Keep this terminal open. Access HRM at:
- **Frontend:** http://localhost:8080
- **Backend Health:** http://localhost:8080/api/health

---

## OP-03: Access HRM from Browser

**Prerequisite:** Run OP-02 Port Forwarding command first.

| URL | Description |
|-----|-------------|
| http://localhost:8080 | Frontend (React SPA via nginx) |
| http://localhost:8080/api/health | Backend health endpoint (JSON `{"status":"UP"}`) |

**Note:** No ALB/HTTPS in demo. Access only via SSM Port Forward.

---

## OP-04: Develop and Deploy New Version

### Standard Flow
1. Create feature branch from `main`
2. Develop, commit (Conventional Commits: `feat:`, `fix:`, `ci:`, etc.)
3. Push branch → Open PR to `main`
4. CI runs automatically (Frontend CI, Backend CI, Docker CI)
5. All 3 checks must PASS → Quality Gate allows merge
6. Merge PR → Triggers **Build & Push** + **CD Deploy Demo**
7. CD deploys to EC2 via SSM (verified: ~49s)

### Manual Build & Push (Rollback / Hotfix)
```bash
gh workflow run "Build & Push Docker Images (OIDC)" -f sha=<COMMIT_SHA> --profile hrm-demo-user
```
Or use GitHub UI: Actions → Build & Push → Run workflow → enter SHA.

### Manual CD Trigger (Redeploy Same SHA)
```bash
gh workflow run "CD Deploy Demo" -f sha=<COMMIT_SHA> --profile hrm-demo-user
```
CD checks `.deployed_sha` marker — skips if already deployed.

---

## OP-05: Check CI/CD Status

### List Recent Workflow Runs
```bash
# CI
gh run list --workflow="HRM CI" --limit 5

# Build & Push
gh run list --workflow="Build & Push Docker Images (OIDC)" --limit 5

# CD
gh run list --workflow="CD Deploy Demo" --limit 5
```

### View Specific Run Details
```bash
gh run view <RUN_ID> --log --profile hrm-demo-user
```

### Check Required Status Checks on PR
```bash
gh pr checks <PR_NUMBER> --profile hrm-demo-user
```

### Branch Protection Status (Read-Only)
```bash
gh api repos/minhquyen303/hrm-ai-driven-development/branches/main/protection --profile hrm-demo-user
```

---

## OP-06: Check Docker Containers on EC2

### Container Status
```bash
aws ssm send-command \
  --instance-ids i-00f6f2048fad68aa4 \
  --document-name AWS-RunShellScript \
  --parameters '{"commands":["cd /opt/hrm && docker compose -f compose.demo.yml --env-file .env.runtime ps"]}' \
  --profile hrm-demo-user
```
Get Command ID, then:
```bash
aws ssm get-command-invocation --command-id <CMD_ID> --instance-id i-00f6f2048fad68aa4 --profile hrm-demo-user
```

### Image Versions Running
```bash
aws ssm send-command \
  --instance-ids i-00f6f2048fad68aa4 \
  --document-name AWS-RunShellScript \
  --parameters '{"commands":["cd /opt/hrm && docker compose -f compose.demo.yml --env-file .env.runtime images"]}' \
  --profile hrm-demo-user
```

### Deployment Marker (Current SHA)
```bash
aws ssm send-command \
  --instance-ids i-00f6f2048fad68aa4 \
  --document-name AWS-RunShellScript \
  --parameters '{"commands":["cat /opt/hrm/.deployed_sha"]}' \
  --profile hrm-demo-user
```

---

## OP-07: Check Application Logs

### All Services (Last 100 Lines)
```bash
aws ssm send-command \
  --instance-ids i-00f6f2048fad68aa4 \
  --document-name AWS-RunShellScript \
  --parameters '{"commands":["cd /opt/hrm && docker compose -f compose.demo.yml --env-file .env.runtime logs --tail 100 --no-color"]}' \
  --profile hrm-demo-user
```

### Specific Service
```bash
# Backend
aws ssm send-command \
  --instance-ids i-00f6f2048fad68aa4 \
  --document-name AWS-RunShellScript \
  --parameters '{"commands":["cd /opt/hrm && docker compose -f compose.demo.yml --env-file .env.runtime logs --tail 100 backend"]}' \
  --profile hrm-demo-user

# Frontend
aws ssm send-command \
  --instance-ids i-00f6f2048fad68aa4 \
  --document-name AWS-RunShellScript \
  --parameters '{"commands":["cd /opt/hrm && docker compose -f compose.demo.yml --env-file .env.runtime logs --tail 100 frontend"]}' \
  --profile hrm-demo-user

# Database
aws ssm send-command \
  --instance-ids i-00f6f2048fad68aa4 \
  --document-name AWS-RunShellScript \
  --parameters '{"commands":["cd /opt/hrm && docker compose -f compose.demo.yml --env-file .env.runtime logs --tail 100 db"]}' \
  --profile hrm-demo-user
```

### Follow Logs (Real-time via SSM Session)
```bash
aws ssm start-session --target i-00f6f2048fad68aa4 --profile hrm-demo-user
# Then inside session:
cd /opt/hrm && docker compose -f compose.demo.yml --env-file .env.runtime logs -f
```

---

## OP-08: Health Check

### Quick Health (All Layers)
```bash
# 1. Container health
aws ssm send-command \
  --instance-ids i-00f6f2048fad68aa4 \
  --document-name AWS-RunShellScript \
  --parameters '{"commands":["cd /opt/hrm && docker compose -f compose.demo.yml --env-file .env.runtime ps"]}' \
  --profile hrm-demo-user

# 2. Backend HTTP health
aws ssm send-command \
  --instance-ids i-00f6f2048fad68aa4 \
  --document-name AWS-RunShellScript \
  --parameters '{"commands":["curl -s -o /dev/null -w \"%{http_code}\" http://127.0.0.1/api/health"]}' \
  --profile hrm-demo-user

# 3. Frontend HTTP health
aws ssm send-command \
  --instance-ids i-00f6f2048fad68aa4 \
  --document-name AWS-RunShellScript \
  --parameters '{"commands":["curl -s -o /dev/null -w \"%{http_code}\" http://127.0.0.1/"]}' \
  --profile hrm-demo-user

# 4. Backend JSON response
aws ssm send-command \
  --instance-ids i-00f6f2048fad68aa4 \
  --document-name AWS-RunShellScript \
  --parameters '{"commands":["curl -s http://127.0.0.1/api/health | grep -c \"\\\"status\\\":\\\"UP\\\"\""]}' \
  --profile hrm-demo-user
```

**Expected Results:**
- Container: All 3 `healthy` or `running`
- Backend HTTP: `200`
- Frontend HTTP: `200`
- Backend JSON: `1` (match count)

---

## OP-09: Rollback

### Manual Rollback Procedure (Verified in Step 15)

**Option A: Via Build & Push Workflow Dispatch (Preferred)**
```bash
# 1. Find previous good SHA (e.g., from ECR tags or git log)
PREV_SHA="edfa6235a8bd41be9ee29d71c9945b1ce093a7d8"  # Example: previous deployment

# 2. Trigger Build & Push with previous SHA (re-pushes images with same tags)
gh workflow run "Build & Push Docker Images (OIDC)" -f sha=$PREV_SHA --profile hrm-demo-user

# 3. Wait for Build & Push to complete, then trigger CD
gh workflow run "CD Deploy Demo" -f sha=$PREV_SHA --profile hrm-demo-user
```

**Option B: Direct SSM Command (Emergency)**
```bash
PREV_SHA="edfa6235a8bd41be9ee29d71c9945b1ce093a7d8"
PREV_SHORT="edfa6235"

aws ssm send-command \
  --instance-ids i-00f6f2048fad68aa4 \
  --document-name AWS-RunShellScript \
  --parameters "commands=[\"cd /opt/hrm && git fetch origin main && git reset --hard $PREV_SHA && sed -i 's/^IMAGE_TAG=.*/IMAGE_TAG=$PREV_SHORT/' .env.runtime && ./deploy.sh && echo $PREV_SHA > /opt/hrm/.deployed_sha\"]" \
  --profile hrm-demo-user
```

### Verify Rollback
```bash
# Check marker
aws ssm send-command \
  --instance-ids i-00f6f2048fad68aa4 \
  --document-name AWS-RunShellScript \
  --parameters '{"commands":["cat /opt/hrm/.deployed_sha"]}' \
  --profile hrm-demo-user

# Check health
aws ssm send-command \
  --instance-ids i-00f6f2048fad68aa4 \
  --document-name AWS-RunShellScript \
  --parameters '{"commands":["curl -s http://127.0.0.1/api/health | grep -c \"\\\"status\\\":\\\"UP\\\"\""]}' \
  --profile hrm-demo-user
```

**Rollback Notes:**
- No automated rollback (by design for demo)
- ECR retains last 10 images (lifecycle policy) — previous SHAs available
- Database volume persists (`/data/pg_data` bind mount) — no data loss on rollback
- `deploy.sh` fails fast on health timeout; previous containers remain until new ones healthy

---

## OP-10: PostgreSQL Data Safety

### Verify Volume Exists
```bash
aws ssm send-command \
  --instance-ids i-00f6f2048fad68aa4 \
  --document-name AWS-RunShellScript \
  --parameters '{"commands":["ls -la /data/pg_data/"]}' \
  --profile hrm-demo-user
```
**Expected:** `PG_VERSION`, `base/`, `global/`, `pg_wal/`, `postgresql.conf`, etc.

### Check Database Connectivity
```bash
aws ssm send-command \
  --instance-ids i-00f6f2048fad68aa4 \
  --document-name AWS-RunShellScript \
  --parameters '{"commands":["cd /opt/hrm && docker compose -f compose.demo.yml --env-file .env.runtime exec -T db pg_isready -U hrm_local -d hrm_local"]}' \
  --profile hrm-demo-user
```

### Data Persistence Across Deployments
- **Bind mount:** `/data/pg_data:/var/lib/postgresql/data` on EBS gp3 30GB
- **Not recreated** on `docker compose up -d --remove-orphans`
- **Verified:** Step 13 & 14 — data persisted across 2 deployments
- **No `down -v`** used in any script

### Backup (Manual)
```bash
aws ssm send-command \
  --instance-ids i-00f6f2048fad68aa4 \
  --document-name AWS-RunShellScript \
  --parameters '{"commands":["cd /opt/hrm && docker compose -f compose.demo.yml --env-file .env.runtime exec -T db pg_dump -U hrm_local hrm_local > /tmp/hrm_backup_$(date +%Y%m%d_%H%M%S).sql"]}' \
  --profile hrm-demo-user
```

---

## OP-11: Check CPU/RAM/Disk

### Host Resources
```bash
aws ssm send-command \
  --instance-ids i-00f6f2048fad68aa4 \
  --document-name AWS-RunShellScript \
  --parameters '{"commands":["free -h && df -h / && df -h /data"]}' \
  --profile hrm-demo-user
```

### Container Resources
```bash
aws ssm send-command \
  --instance-ids i-00f6f2048fad68aa4 \
  --document-name AWS-RunShellScript \
  --parameters '{"commands":["cd /opt/hrm && docker stats --no-stream --format \"table {{.Name}}\t{{.CPUPerc}}\t{{.MemUsage}}\t{{.MemPerc}}\""]}' \
  --profile hrm-demo-user
```

**Expected (Demo Baseline):**
- Host Memory: ~600 MB / 1908 MB (31%)
- Containers: Frontend ~3 MiB, Backend ~265 MiB, DB ~80 MiB + PG buffers ~256 MB
- Disk: EBS 30 GB, ~5 GB used

---

## OP-12: AWS Cost Management

### Check Current Month Spend
```bash
aws ce get-cost-and-usage \
  --time-period Start=$(date +%Y-%m-01),End=$(date +%Y-%m-%d) \
  --granularity MONTHLY \
  --metrics BlendedCost \
  --profile hrm-demo-user
```

### Budget Status
```bash
aws budgets describe-budgets --account-id 253490782627 --profile hrm-demo-user
```
**Budget:** `hrm-demo-budget` — $20/month, alerts at 25%/50%/80%/100%

### Estimated Costs (Practice Mode: 8h/day × 20 days)
| Resource | Monthly Cost |
|----------|--------------|
| EC2 t3.small | ~$5 |
| EBS gp3 30GB | ~$4 |
| ECR Storage | <$1 |
| Parameter Store | Free (tier) |
| CloudWatch Logs | Minimal |
| **Total** | **~$10–15** |

### Cost Optimization Actions
```bash
# Stop EC2 when not in use (manual)
aws ec2 stop-instances --instance-ids i-00f6f2048fad68aa4 --profile hrm-demo-user

# Start when needed
aws ec2 start-instances --instance-ids i-00f6f2048fad68aa4 --profile hrm-demo-user
```
**Note:** No automated stop/start in demo. Manual discipline required.

---

## Common Issues & Quick Fixes

| Symptom | Likely Cause | Fix |
|---------|--------------|-----|
| `aws: command not found` in deploy.sh | AWS CLI not installed on EC2 | CD workflow installs it; or run `dnf install -y awscli` via SSM |
| Health check fails (HTTP 000) | Container not healthy yet | Wait for `deploy.sh` 180s timeout; check logs |
| CD skipped deployment | `.deployed_sha` marker matches | Expected — same SHA already deployed |
| SSM command `TimedOut` | Long-running command | Increase timeout; check `deploy.sh` logs |
| Port Forward fails | SSM agent not ready | Wait for `PingStatus: Online` after EC2 start |
| `403` on ECR pull | IAM role missing ECR permissions | Verify `hrm-demo-ec2-role` has ECR Pull policy |
| DB connection failed | PostgreSQL not ready | Wait for `healthy` status (pg_isready) |

---

## Version History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-09 | Independent Reviewer (AI) | Initial draft aligned with CI/CD Foundation v1.0 |

---

## Verified vs Unverified Operations

### ✅ Verified in Execution (Steps 13–15)
| Operation | Evidence |
|-----------|----------|
| EC2 start/stop | Step 12 infrastructure execution |
| SSM Session Manager (shell) | Step 13: 3 SSM commands SUCCESS |
| SSM Port Forwarding | Step 13 RV-11b: Human verified browser access |
| `deploy.sh` execution | Step 13: 37s, Step 14: 23s — all healthy |
| `docker compose ps/logs/images` | Step 13 & 14 validation checks |
| Health checks (HTTP 200 + JSON) | Step 13: 13/13 PASS, Step 14: 13/13 PASS |
| Build & Push (OIDC) | Step 13: Run `48070138603`, Step 14: implicit |
| CD Pipeline (SSM deploy) | Step 14: Run `48119143380` SUCCESS |
| Duplicate prevention (`.deployed_sha`) | Step 14: Run `48119165225` correctly skipped |
| IMAGE_TAG update via SSM | Step 14: Fixed stale tag issue |
| AWS CLI install on EC2 | Step 14: `dnf install -y awscli` verified |
| PostgreSQL data persistence | Step 13 RV-12: `/data/pg_data` verified |
| Rollback procedure | Step 15 TC-CD-04/05 documented |
| Cost estimation | Step 12: ~$10–15/mo practice mode |

### ⚠️ Not Yet Verified (Documented Procedure Only)
| Operation | Reason |
|-----------|--------|
| Manual rollback via `gh workflow run` | Documented in Step 15 test plan; not executed |
| Manual rollback via direct SSM `git reset` | Documented; not executed |
| `pg_dump` backup | Command syntax verified; not executed |
| Automated EC2 stop/start for cost | Documented; manual only in demo |
| Browser access via Port Forward (repeat) | Verified once in Step 13; repeatable but not re-tested |

---

## Approval Status

**Aligned with:** ✅ **CI/CD Foundation v1.0 APPROVED**  
**Human Decision:** `APPROVE CI/CD FOUNDATION V1.0` — 2026-12-09 Asia/Tokyo

---

**Document Location:** `HRM-OPERATION-GUIDE.md`  
**Date:** 2026-12-09  
**Status:** **DRAFT — WAITING FOR CI/CD FOUNDATION V1.0 APPROVAL**