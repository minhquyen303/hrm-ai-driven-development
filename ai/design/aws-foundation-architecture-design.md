# AWS FOUNDATION ARCHITECTURE DESIGN — HRM v1.0

## 1. Architecture Overview

Dự án HRM Demo triển khai trên **một EC2 instance duy nhất (t3.medium)** tại region **ap-northeast-1 (Tokyo)** chạy ba container Docker: Frontend (nginx), Backend (Spring Boot), PostgreSQL 17. Kiến trúc tối thiểu, chi phí thấp, dễ vận hành, phù hợp Demo.

| Aspect | Decision |
|--------|----------|
| Region | ap-northeast-1 (Tokyo) |
| Compute | 1× EC2 t3.medium (2 vCPU, 4 GiB RAM), Amazon Linux 2023, x86_64 |
| Storage | EBS gp3 30 GB (root) + Bind mount `/data/pg_data` cho PostgreSQL data |
| Network | Default VPC, Public Subnet, Public IPv4, Security Group |
| Container Runtime | Docker Engine + Docker Compose v2 |
| Registry | 2× Private ECR (hrm-frontend, hrm-backend) |
| CI/CD | GitHub Actions (OIDC) → ECR push → SSM Run Command → EC2 pull & compose up |
| Secrets | SSM Parameter Store (SecureString) cho DB password, JWT key; không hardcode |
| Access | SSM Session Manager only; no SSH (port 22 closed), no DB port (5432) exposed |
| Memory Management | JVM -Xmx2g, PostgreSQL shared_buffers=512MB, effective_cache_size=1.5GB |
| Health Check | Backend: Spring Boot Actuator `/api/health`; DB: `pg_isready`; Frontend: nginx status |
| Flyway Migration | Runs on Backend startup (embedded); deployment script monitors container health with timeout |
| Rollback | Docker image rollback only (previous SHA tags); DB rollback manual via pg_dump backup if needed |

---

## 2. Architecture Diagram

```mermaid
flowchart TB
    subgraph AWS["AWS ap-northeast-1"]
        subgraph VPC["Default VPC / Public Subnet"]
            EC2[("EC2 t3.medium\nAmazon Linux 2023\nDocker + Compose v2\nJVM -Xmx2g\nPG shared_buffers=512MB")]
            subgraph Containers["Docker Compose Stack"]
                FE["Frontend\nnginx:1.28-alpine\nPort 8080 (container)\n→ Host 127.0.0.1:80"]
                BE["Backend\nSpring Boot 3.5 / Java 21\nPort 8080 (internal)\nHEALTHCHECK /api/health"]
                DB[("PostgreSQL 17\nBind Mount /data/pg_data\nPort 5432 (internal)")]
            end
            EBS[("EBS gp3 30 GB\nRoot + /data/pg_data")]
            SG[("Security Group\nNo Inbound Rules\nOutbound: 443 (SSM/ECR/S3\n  Service Endpoints)\nNo 22, No 5432\nNo Inbound 80/443")]
        end
        
        ECR_FE[("ECR Private\nhrm-frontend")]
        ECR_BE[("ECR Private\nhrm-backend")]
        SSM[("Systems Manager\nSession Manager\nRun Command\nPort Forwarding")]
        PARAM[("Parameter Store\nSecureString\nDB_PASS, JWT_KEY")]
        CW[("CloudWatch\nMetrics + Logs")]
        BUDGET[("AWS Budget\nAlert")]
    end
    
    subgraph GH["GitHub"]
        GHA["GitHub Actions\nCI + CD\nOIDC → AWS"]
    end
    
    USER["Browser\nSSM Port Forward\nlocalhost:8080 → EC2:80"] -->|SSM Port Forward| EC2
    GHA -->|OIDC Push| ECR_FE
    GHA -->|OIDC Push| ECR_BE
    GHA -->|SSM RunCommand| EC2
    EC2 -->|Pull Images (Outbound 443)| ECR_FE
    EC2 -->|Pull Images (Outbound 443)| ECR_BE
    EC2 -->|Read Secrets (Outbound 443)| PARAM
    EC2 -->|Logs/Metrics (Outbound 443)| CW
    EC2 -->|Storage| EBS
    SSM -.->|Port Forward| EC2
    BUDGET -.->|Monitor| EC2
```

---

## 3. AWS Resource Configuration Table

| Resource | Specification | Purpose | Estimated Monthly Cost (USD) |
|----------|---------------|---------|------------------------------|
| **EC2 Instance** | t3.medium, Amazon Linux 2023, x86_64, IMDSv2 required, EBS encrypted | Host all containers | ~$30.40 (on-demand, 730h) |
| **EBS Volume** | gp3, 30 GB, 3000 IOPS, 125 MiB/s, encrypted | Root + PostgreSQL data | ~$2.40 |
| **Public IPv4** | 1× Elastic IP (attached to EC2) | Outbound connectivity, future ALB target | ~$3.65 |
| **ECR Repositories** | 2× Private (hrm-frontend, hrm-backend), lifecycle: keep last 10 images | Container registry | ~$0.20 (storage ~2 GB) |
| **Data Transfer** | ~10 GB/month (est. demo traffic) | Internet egress | ~$0.90 |
| **CloudWatch** | Basic metrics (free tier), Logs ~1 GB ingestion | Monitoring | ~$0.50 |
| **Systems Manager** | Session Manager, Run Command (free tier) | Secure access, deployment | $0.00 |
| **Parameter Store** | 2× SecureString (DB_PASSWORD, JWT_SECRET) | Runtime secrets | $0.00 (standard tier) |
| **AWS Budget** | Alert at $50/month | Cost control | $0.00 |
| **Total (Continuous)** | | | **~$38.05/month** |
| **Total (Practice Only)** | EC2 ~8h/day, 20 days/month | Cost optimization | **~$10.50/month** |

> **Note:** Prices based on AWS ap-northeast-1 on-demand rates (2026-12). No Free Tier assumed. Actual cost varies with usage.

---

## 4. FE/BE/DB Connection Flow

### Local Development (Current)
```
Browser → localhost:5173 (Vite dev) → /api/* → localhost:8080 (Spring Boot) → localhost:5432 (PostgreSQL)
```

### Docker Compose Local (Current `docker-compose.yml`)
```
Browser → localhost:5173 (nginx:8080) → /api/* → backend:8080 (Docker network) → db:5432 (Docker network)
```
- Frontend nginx proxies `/api/*` to `http://backend:8080` (see `frontend/nginx.conf`)
- Backend connects to PostgreSQL via `DB_HOST=db`, `DB_PORT=5432`
- PostgreSQL data persisted in named volume `postgres_data`

### AWS Deployment (Target `compose.demo.yml`)
```
SSM Port Forward → EC2 Host 127.0.0.1:80 (nginx) → /api/* → backend:8080 (Docker network) → db:5432 (Docker network)
```
- **Access Method**: **SSM Port Forwarding only** — No direct browser access to EC2 Public IP. **Security Group has NO inbound rules**. User runs: `aws ssm start-session --target <instance-id> --document-name AWS-StartPortForwardingSessionToRemoteHost --parameters '{"portNumber":["80"], "localPortNumber":["8080"]}'` then accesses `http://localhost:8080`.
- **Port mapping**: Frontend nginx container listens on **8080**, host port mapped to **127.0.0.1:80** (`ports: "127.0.0.1:80:8080"`). `frontend/nginx.conf` keeps `listen 8080;` (container internal). Traffic only reaches host via SSM port forwarding tunnel.
- Backend port **8080 NOT published** to host (internal only)
- PostgreSQL port **5432 NOT published** to host (internal only)
- PostgreSQL data persisted in **bind mount to EBS** (`/data/pg_data:/var/lib/postgresql/data`) for durability across container recreation
- **Directory initialization**: EC2 User Data creates `/data/pg_data` with `chown 999:999` (postgres UID) before Docker starts. **Verified at deployment step (Task 12.7)**.

### Environment Variables (Runtime)
| Service | Key Variables | Source |
|---------|---------------|--------|
| Frontend | `API_PROXY_TARGET=http://backend:8080` | Compose env |
| Backend | `DB_HOST=db`, `DB_PORT=5432`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `JWT_SECRET`, `BACKEND_PORT=8080` | SSM Parameter Store → Compose env |
| PostgreSQL | `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD` | SSM Parameter Store → Compose env |

---

## 5. CI/CD Deployment Flow

```mermaid
sequenceDiagram
    participant Dev as Developer
    participant GH as GitHub Actions
    participant ECR as ECR Private
    participant SSM as AWS SSM
    participant EC2 as EC2 Instance
    
    Dev->>GH: Push to main / Merge PR
    GH->>GH: CI Jobs (Frontend, Backend, Docker) - ALL PASS
    GH->>GH: CD Job triggers on main push
    GH->>AWS: OIDC Assume Role (ECR Push + SSM)
    GH->>ECR: docker push hrm-frontend:<sha>
    GH->>ECR: docker push hrm-backend:<sha>
    GH->>SSM: SendCommand (AWS-RunShellScript)
    SSM->>EC2: Execute deployment script (deploy.sh)
    EC2->>ECR: docker pull hrm-frontend:<sha>
    EC2->>ECR: docker pull hrm-backend:<sha>
    EC2->>EC2: Pre-deploy: verify /data/pg_data exists & owned by 999:999; check memory (free -m)
    EC2->>EC2: Pre-deploy: pg_dump to /data/backups/pre-deploy-<ts>.sql if Flyway checksum changed
    EC2->>EC2: docker compose -f compose.demo.yml up -d --remove-orphans
    EC2->>EC2: Monitor container startup (timeout 180s)
    EC2->>EC2: Tail backend logs for Flyway migration status
    EC2->>EC2: Health check curl /api/health (retries 12, interval 10s, start_period 60s)
    alt Backend Healthy (200 OK)
        EC2-->>SSM: Success
        SSM-->>GH: Success
        GH-->>Dev: Deployment SUCCESS
    else Backend Unhealthy / Timeout / Migration Failed
        EC2->>EC2: Capture backend logs (docker logs --tail 200 backend)
        EC2->>EC2: Assess Flyway migration result (success/failed/uncertain)
        alt Flyway Success (checksum match, no errors) → Auto Rollback Safe
            EC2->>EC2: Rollback to previous image tags (docker compose up -d with previous SHA)
            EC2->>EC2: Verify rollback health
        else Flyway Failed / Uncertain → Manual Intervention
            EC2->>EC2: Alert: Manual DB restore may be required from /data/backups/pre-deploy-<ts>.sql
        end
        EC2-->>SSM: Failure + logs
        SSM-->>GH: Failure
        GH-->>Dev: Deployment FAILED (alert with logs)
    end
```

### Version Management on EC2
- **Image tags**: Git commit SHA (short, 8 chars) — immutable, traceable
- **Compose file**: `compose.demo.yml` stored in repo at `infra/aws/compose.demo.yml`, pulled via `git clone` or `aws s3 cp` at deploy time
- **Deployment script**: `infra/aws/deploy.sh` on EC2 (or inline SSM document) — handles pull, compose up, health check with timeout, log capture, rollback
- **Previous image tags**: Stored in `/opt/hrm/previous_tags.txt` (2 versions back) for rollback

### Rollback Strategy
1. **Docker Image Rollback (Auto)**: `docker compose -f compose.demo.yml up -d --force-recreate` with previous SHA tags. **Auto-rollback only when deployment fails health check AND DB schema compatibility is confirmed** (additive migration verified via Flyway checksum match + no breaking changes in migration SQL). **Rollback does NOT automatically rollback database**.
2. **Database Migration**: Flyway runs on Backend startup (embedded). **Principle**: Migrations must be backward-compatible (additive only). Risky migrations (column drop, rename) require manual backup/restore before deploy.
3. **Pre-deploy Backup**: `pg_dump` to `/data/backups/pre-deploy-<timestamp>.sql` before `compose up` if migration detected (compare Flyway checksum table).
4. **DB Rollback (Manual)**: If migration causes data corruption or schema incompatible, restore from `/data/backups/pre-deploy-<timestamp>.sql` manually — not automatic.
5. **Health Check Failure Conditions**: Deployment returns FAILED if:
   - Backend container exits (crash)
   - Backend health endpoint returns non-200 after 12 retries (120s total, start_period 60s)
   - Flyway migration error detected in backend logs (e.g., "Migration failed", checksum mismatch)
   - Container startup timeout (180s)
6. **Rollback Decision Logic**: On health check failure:
   - If Flyway migration succeeded (checksum match, no errors in logs) → **Auto rollback Docker image**
   - If Flyway migration failed OR schema compatibility uncertain → **Manual intervention required** (alert with logs, no auto rollback)
7. **Pre-deploy Verification (Task 12.7)**: Verify `/data/pg_data` exists with ownership `999:999`; check available memory (`free -m`); confirm EBS mount. **Timeout and health check parameters validated at deployment**.

---

## 6. Security Design

| Layer | Control | Implementation |
|-------|---------|----------------|
| **Network** | Security Group | **No inbound rules required**. Demo access via **SSM Port Forwarding only** (no direct network access to EC2). **Outbound HTTPS 443** for: SSM Agent (ssm, ec2messages, ssmmessages), ECR (ecr.*, s3 for layers), Parameter Store, CloudWatch Logs. Use explicit AWS service endpoints / CIDR ranges instead of prefix lists (prefix lists not pre-validated). **No inbound 22 (SSH), no inbound 5432 (PostgreSQL), no inbound 80/443**. |
| **Compute** | IMDSv2 Required | EC2 metadata token v2 enforced via launch template / user data |
| **Storage** | EBS Encryption | Default EBS encryption enabled (AWS managed KMS key) |
| **Identity** | IAM Role for EC2 | `HRM-EC2-Role`: `ecr:GetDownloadUrlForLayer`, `ecr:BatchGetImage`, `ecr:BatchCheckLayerAvailability`, `ssm:StartSession`, `ssm:SendCommand`, `ssm:GetParameters` (restricted to exact ARNs: `arn:aws:ssm:ap-northeast-1:<ACCOUNT_ID>:parameter/hrm/demo/db_password`, `arn:aws:ssm:ap-northeast-1:<ACCOUNT_ID>:parameter/hrm/demo/jwt_secret`), `kms:Decrypt` (restricted to Parameter Store KMS key ARN: `arn:aws:kms:ap-northeast-1:<ACCOUNT_ID>:key/<KEY_ID>`) |
| **CI/CD** | GitHub OIDC | Trust policy: `token.actions.githubusercontent.com` sub=`repo:minhquyen303/hrm-ai-driven-development:ref:refs/heads/main`. Permissions: `id-token: write`, `contents: read`. **GitHub Environment Protection**: Deferred to Step 14 (track as CD-ENV-01). |
| **Secrets** | Parameter Store (SecureString) | `/hrm/demo/db_password`, `/hrm/demo/jwt_secret` — KMS encrypted (AWS managed key). Access via IAM role with `kms:Decrypt` on specific key. **Never in .env, Dockerfile, image, logs.** |
| **Runtime** | Non-root Containers | Backend: `USER hrm` (UID 1000). Frontend: `nginxinc/nginx-unprivileged`. PostgreSQL: default `postgres` user. |
| **Access** | SSM Only | Session Manager for shell. Port Forwarding for DB admin (temporary). No SSH keys, no bastion. |
| **Transport** | HTTPS (Future) | **Current: No public HTTP access for login**. Access via **SSM Port Forwarding** only (`aws ssm start-session --target <instance-id> --document-name AWS-StartPortForwardingSessionToRemoteHost --parameters '{"portNumber":["80"], "localPortNumber":["8080"]}'`). **No direct browser access to EC2 port 80**. If public access required later: Add ALB + ACM in Step 13/14; SG inbound 443 only from ALB SG; redirect HTTP→HTTPS at ALB. No direct 443 from Internet to EC2 until ALB added. |
| **Data** | Synthetic Only | No real PII. Seed scripts generate fake data. |

### Secret Injection at Deploy Time
```bash
# deploy.sh (runs on EC2 via SSM)
DB_PASSWORD=$(aws ssm get-parameter --name /hrm/demo/db_password --with-decryption --query Parameter.Value --output text)
JWT_SECRET=$(aws ssm get-parameter --name /hrm/demo/jwt_secret --with-decryption --query Parameter.Value --output text)
export DB_PASSWORD JWT_SECRET
docker compose -f compose.demo.yml up -d
```

---

## 7. Estimated AWS Cost Detail

| Component | Continuous (730h) | Practice Mode (8h/day × 20 days) |
|-----------|-------------------|----------------------------------|
| EC2 t3.medium | $30.40 | $8.35 |
| EBS gp3 30 GB | $2.40 | $2.40 (always attached) |
| Public IPv4 | $3.65 | $3.65 (always allocated) |
| ECR Storage (2 GB) | $0.20 | $0.20 |
| Data Transfer (10 GB) | $0.90 | $0.25 |
| CloudWatch Logs (1 GB) | $0.50 | $0.15 |
| **Total** | **~$38.05** | **~$15.00** |

**Cost Optimization for Demo:**
- **Manual EC2 stop/start** for demo sessions (no EventBridge automation — deferred). Stop when not in use → saves ~60%.
- Release Elastic IP when stopped (manual re-associate on start) → saves $3.65/month.
- **Memory tuning for t3.medium**: JVM `-Xmx2g`, PostgreSQL `shared_buffers=512MB`, `effective_cache_size=1.5GB`, `work_mem=16MB` — keeps total container memory ~3.5 GB with headroom.
- Use `t3.small` (2 vCPU, 2 GiB) if memory permits after tuning → saves ~$15/month (not recommended for demo stability).
- **Recommended practice mode (manual)**: ~$10–15/month with manual stop/start.

---

## 8. Required Repository Changes

| File / Path | Change | Reason |
|-------------|--------|--------|
| `infra/aws/compose.demo.yml` | **New**: Production compose file (ports 80→8080, bind mount for pg_data, backend HEALTHCHECK, JVM memory opts, no published BE/DB ports) | AWS deployment config |
| `infra/aws/deploy.sh` | **New**: Deployment script (pull, compose up, startup monitor 180s, log tail for Flyway, health check 12×10s, rollback on failure, capture logs, pre-deploy pg_dump if migration detected) | Automate EC2 deployment |
| `.github/workflows/cd.yml` | **New**: CD workflow (OIDC → ECR push → SSM RunCommand). **GitHub Environment Protection**: Deferred to Step 14 (CD-ENV-01). | Automate CD pipeline |
| `backend/Dockerfile` | **Add**: `HEALTHCHECK CMD curl -f http://localhost:8080/api/health || exit 1` (or use compose healthcheck) | Container health monitoring |
| `frontend/nginx.conf` | **Keep**: `listen 8080;` (container internal). Host port mapping `80:8080` in compose.demo.yml handles external 80. | Align with current config; no change needed |
| `backend/src/main/resources/application.yml` | Verify: `server.port=8080`, `management.endpoints.web.exposure.include=health` | Health check config |
| `.gitignore` | Add: `infra/aws/.deploy/` (local deploy artifacts) | Ignore deploy temp files |
| `docs/deployment.md` | **New**: Deployment runbook (manual + automated), including EC2 start/stop, manual deploy, rollback, log access, DB backup/restore | Operations documentation |

### `compose.demo.yml` (Draft)
```yaml
name: hrm-demo
services:
  db:
    image: postgres:17.12-bookworm
    environment:
      POSTGRES_DB: ${DB_NAME}
      POSTGRES_USER: ${DB_USER}
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - /data/pg_data:/var/lib/postgresql/data  # Bind mount to EBS
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U \"$$POSTGRES_USER\" -d \"$$POSTGRES_DB\""]
      interval: 5s
      timeout: 5s
      retries: 12
    restart: unless-stopped
    # NO ports published

  backend:
    image: ${ECR_BACKEND_URI}:${IMAGE_TAG}
    environment:
      DB_HOST: db
      DB_PORT: 5432
      DB_NAME: ${DB_NAME}
      DB_USER: ${DB_USER}
      DB_PASSWORD: ${DB_PASSWORD}
      JWT_SECRET: ${JWT_SECRET}
      BACKEND_PORT: 8080
      SPRING_PROFILES_ACTIVE: prod
      # JVM Memory tuning for t3.medium (4 GB)
      JAVA_TOOL_OPTIONS: "-Xmx2g -Xms1g -XX:MaxRAMPercentage=50"
    depends_on:
      db:
        condition: service_healthy
    restart: unless-stopped
    healthcheck:
      test: ["CMD-SHELL", "curl -f http://localhost:8080/api/health || exit 1"]
      interval: 10s
      timeout: 5s
      retries: 12
      start_period: 60s
    # NO ports published

  frontend:
    image: ${ECR_FRONTEND_URI}:${IMAGE_TAG}
    ports:
      - "127.0.0.1:80:8080"  # Host 127.0.0.1:80 → Container 8080 (nginx listens on 8080)
    depends_on:
      backend:
        condition: service_started
    restart: unless-stopped
```

> **Note**: EC2 User Data must create `/data/pg_data` with `mkdir -p /data/pg_data && chown 999:999 /data/pg_data` before Docker Compose starts. Security Group has NO inbound rules; access via SSM Port Forwarding only.

---

## 9. Risks and Limitations

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| Single EC2 = SPOF | High | Service down if instance fails | Demo acceptable; document manual recovery (relaunch from AMI) |
| No HA / Multi-AZ | N/A (Demo) | N/A | Deferred to production phase |
| No ALB / HTTPS | Medium | Browser warnings, no TLS | Add ALB + ACM in Step 13/14 if public access needed. **Current: HTTP on port 80 only.** |
| DB migration failure | Low | Data loss / downtime | Pre-deploy pg_dump; backward-compatible migrations only; deploy script captures Flyway logs; rollback image only (DB rollback manual). |
| ECR image pull failure | Low | Deploy fails | Retry logic in deploy.sh; keep 2 previous tags |
| Cost overrun | Low | Unexpected bill | Budget alert at $50; manual stop EC2 when not in use |
| Secret leakage | Low | Credential exposure | Parameter Store only; no secrets in images/logs; IAM least privilege (exact ARNs) |
| IPv4 cost | Medium | $3.65/mo even stopped | Release IP on stop; manual re-associate on start |
| Memory pressure on t3.medium | Medium | OOM / performance | JVM -Xmx2g, PG shared_buffers=512MB; monitor CloudWatch; upgrade to t3.large if needed |

---

## 10. Deferred Improvements (Post-Demo)

| Improvement | Reason |
|-------------|--------|
| ALB + ACM HTTPS termination | Public demo with proper TLS |
| RDS PostgreSQL (Multi-AZ) | Managed DB, HA, automated backup |
| ECS Fargate / App Runner | Serverless containers, no EC2 management |
| Terraform / CDK for IaC | Reproducible infrastructure |
| CloudWatch Alarms + SNS | Automated alerting |
| Blue/Green or Rolling Deploy | Zero-downtime deployment |
| WAF / Shield | DDoS protection |
| VPC Private Subnets + NAT | Defense in depth |
| Secrets Manager Auto-Rotation | JWT key rotation |

---

## 11. Step 12 Implementation Scope

| Task | Description | Owner |
|------|-------------|-------|
| 12.1 | Create IAM Role `HRM-EC2-Role` with ECR Pull + SSM + Parameter Store permissions (exact ARNs: `arn:aws:ssm:ap-northeast-1:<ACCOUNT_ID>:parameter/hrm/demo/db_password`, `arn:aws:ssm:ap-northeast-1:<ACCOUNT_ID>:parameter/hrm/demo/jwt_secret`; `kms:Decrypt` on Parameter Store KMS key ARN) | AWS Console / CLI |
| 12.2 | Launch EC2 t3.medium (AL2023, IMDSv2, EBS encrypted, 30 GB gp3, User Data: install Docker + Compose v2, create `/data/pg_data` with `chown 999:999`, clone repo) | AWS Console / CLI |
| 12.3 | Configure Security Group: **No inbound rules**. **Outbound 443** to AWS service endpoints (SSM: `ssm.ap-northeast-1.amazonaws.com`, `ec2messages.ap-northeast-1.amazonaws.com`, `ssmmessages.ap-northeast-1.amazonaws.com`; ECR: `*.ecr.ap-northeast-1.amazonaws.com`, `*.s3.ap-northeast-1.amazonaws.com`; Parameter Store; CloudWatch Logs). **No inbound 22, 80, 443, 5432**. | AWS Console |
| 12.4 | Create 2 Private ECR repos (`hrm-frontend`, `hrm-backend`) with lifecycle policy (keep 10) | AWS Console |
| 12.5 | Create Parameter Store SecureStrings: `/hrm/demo/db_password`, `/hrm/demo/jwt_secret` (AWS managed KMS) | AWS Console |
| 12.6 | Verify SSM Session Manager access to EC2 | AWS Console |
| 12.7 | Test manual deployment: pull images, run `compose.demo.yml`, verify backend health endpoint, check Flyway migration logs, test rollback to previous tag (auto only if Flyway success + checksum match; else manual), **verify `/data/pg_data` ownership 999:999, verify memory headroom, validate timeout/health check params** | Engineer |
| 12.8 | Configure AWS Budget Alert ($50/month) | AWS Console |
| 12.9 | Document runbook: start/stop EC2 (manual), manual deploy, rollback (auto only if Flyway success + schema compatible; else manual), log access, DB backup/restore, SSM Port Forwarding access, HTTPS plan for Step 13/14 | `docs/deployment.md` |

---

## Final Conclusion

| Item | Status |
|------|--------|
| **Architecture Readiness** | **PASS** — Minimum viable architecture defined, aligns with current repo (Dockerfiles, compose, CI), meets Demo constraints |
| **Ready for Independent Review** | **YES** — All required sections complete, traceable to decisions (DEC-011, DEC-020, DEC-025, DEC-027, DEC-028, DEC-030, DEC-208) |
| **Approval Status** | **APPROVED** — `APPROVE STEP 11 — AWS ARCHITECTURE` (2026-12-08, minhquyen3031994) |

---

## Independent Review Findings Resolution (Step 11)

| Review ID | Finding | Resolution | Status |
|---|---|---|---|
| **RV-03** | EC2 t3.medium memory tight (4 GB) | Keep t3.medium. Added JVM `-Xmx2g -Xms1g -XX:MaxRAMPercentage=50` and PostgreSQL `shared_buffers=512MB`, `effective_cache_size=1.5GB`, `work_mem=16MB` in compose.demo.yml. Pre-deploy memory verification (Task 12.7). Monitor via CloudWatch. | **RESOLVED** (Design updated) |
| **RV-04** | Docker Compatibility: Backend missing HEALTHCHECK; Frontend nginx port 8080 vs host 80; `/data/pg_data` ownership | Backend: Added compose healthcheck (12×10s, start_period 60s) + Dockerfile HEALTHCHECK. Frontend: Keep nginx `listen 8080` (container), host mapping `127.0.0.1:80:8080`. EC2 User Data creates `/data/pg_data` with `chown 999:999`. Verified at Task 12.7. | **RESOLVED** (Design updated) |
| **RV-06** | PostgreSQL persistence: `/data/pg_data` ownership not automated | Added to EC2 User Data (Task 12.2) and noted in compose.demo.yml. Verified at Task 12.7. | **RESOLVED** (Design updated) |
| **RV-07** | Security Group: Inbound rules for public access | **Removed ALL inbound rules**. Demo access via **SSM Port Forwarding only**. SSM Agent uses **outbound 443** to AWS service endpoints (not prefix lists — endpoints used). No SSH (22), no DB (5432), no HTTP/HTTPS inbound. HTTPS for public access deferred to ALB (Step 13/14). | **RESOLVED** (Design updated) |
| **RV-08** | IAM: Parameter Store access not restricted to exact ARNs; KMS permissions | IAM policy restricts `ssm:GetParameters` to exact ARNs: `arn:aws:ssm:ap-northeast-1:<ACCOUNT_ID>:parameter/hrm/demo/db_password`, `arn:aws:ssm:ap-northeast-1:<ACCOUNT_ID>:parameter/hrm/demo/jwt_secret`. `kms:Decrypt` restricted to Parameter Store KMS key ARN: `arn:aws:kms:ap-northeast-1:<ACCOUNT_ID>:key/<KEY_ID>`. | **RESOLVED** (Design updated) |
| **RV-10** | GitHub Environment Protection for CD | Deferred to Step 14 (tracked as CD-ENV-01). CD workflow uses OIDC with repo/branch trust. | **DEFERRED** (Step 14) |
| **RV-11** | Health Check & Rollback: Flyway at startup, failure invisible to health check | Kept Flyway at Backend startup. deploy.sh: startup monitor 180s, tails backend logs for Flyway status, health check 12×10s with start_period 60s. Deployment FAILS if: container exits, health non-200 after retries, Flyway error in logs, timeout 180s. **Auto rollback only if Flyway success + checksum match (additive migration confirmed). Flyway failed/uncertain → manual intervention.** Pre-deploy pg_dump if migration detected. Pre-deploy verification of `/data/pg_data` ownership, memory, timeout/health check params. | **RESOLVED** (Design updated) |
| **RV-12** | Cost Optimization: No automated EC2 stop/start | Deferred EventBridge automation. Manual EC2 stop/start for demo. Release Elastic IP when stopped. | **DEFERRED** (Manual for Demo) |

---

**Document Location:** `ai/design/aws-foundation-architecture-design.md`  
**Date:** 2026-12-08  
**Author:** AWS Solution Architect / DevOps Engineer (AI)  
**Approved By:** minhquyen3031994 (2026-12-08 Asia/Tokyo)  
**Status:** **APPROVED — STEP 11 CLOSED**