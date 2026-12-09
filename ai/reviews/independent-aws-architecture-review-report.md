# INDEPENDENT AWS ARCHITECTURE REVIEW REPORT

**Project:** HRM — AI-Driven Development  
**Review Date:** 2026-12-08  
**Reviewer:** Independent AWS Solution Architect Reviewer (AI)  
**Status:** FINAL — Awaiting Human Approval

---

## Review Scope

Independent review of **AWS Foundation Architecture Design — HRM v1.0** (`ai/design/aws-foundation-architecture-design.md`) against the 14-item checklist in Step 11 review instructions.

**Inputs Reviewed:**
- AGENTS.md (project instructions)
- Project Rules: architecture-rules.md, security-rules.md, database-rules.md, git-rules.md, project-rules.md
- Final CI Foundation Verification Report (`ai/reviews/final-ci-foundation-verification-report.md`)
- AWS Foundation Architecture Design v1.0
- Repository actual state: docker-compose.yml, Dockerfiles, nginx.conf, application.yml, CI workflow

---

## Review Results

| Review ID | Review Item | Result | Evidence | Finding |
|---|---|---|---|---|
| **RV-01** | Project Standards Compliance | ✅ PASS | Architecture references DEC-011, DEC-020, DEC-025, DEC-027, DEC-028, DEC-030, DEC-208 (all Approved). Aligns with GLOBAL-ARCH-01 (Modular Monolith), GLOBAL-ARCH-07 (Single PostgreSQL), DEC-030 (Docker Compose local). | No finding |
| **RV-02** | Architecture Simplicity | ✅ PASS | Single EC2 t3.medium, 3 containers, no ALB/RDS/ECS. Minimum viable for Demo. Deferred items (ALB, RDS, ECS Fargate) explicitly listed in §10. | No finding |
| **RV-03** | EC2 Resource Sizing | ⚠️ SHOULD FIX | t3.medium = 2 vCPU, 4 GiB RAM. Containers: Spring Boot (~1.5–2 GB), PostgreSQL 17 (~512 MB–1 GB), nginx (~50 MB), OS/Docker overhead (~500 MB). **Total ~3–3.5 GB** — < 10% headroom. Risk of OOM under load or GC spikes. | **SHOULD FIX**: Upgrade to t3.large (2 vCPU, 8 GiB) for ~$15/mo more, or document memory pressure mitigation (JVM -Xmx, PostgreSQL shared_buffers tuning). |
| **RV-04** | Docker Deployment Compatibility | ❌ MUST FIX | **Backend Dockerfile**: Missing `HEALTHCHECK` (required for `depends_on: condition: service_healthy` in compose.demo.yml). **Frontend nginx.conf**: Listens on 8080; AWS compose maps 80→8080 but nginx must listen on 80 inside container. **compose.demo.yml**: Bind mount `/data/pg_data` requires directory to exist on EC2 with postgres UID 999 ownership. | **MUST FIX**: 1) Add `HEALTHCHECK CMD curl -f http://localhost:8080/api/health` to backend Dockerfile. 2) Update frontend nginx.conf to `listen 80;` for AWS (or maintain separate nginx.conf.aws). 3) Ensure EC2 user data creates `/data/pg_data` with `chown 999:999`. |
| **RV-05** | Frontend/Backend Connection | ✅ PASS | Local: nginx proxies `/api/*` → `http://backend:8080`. AWS: Same pattern, frontend on port 80, backend internal 8080. `API_PROXY_TARGET=http://backend:8080` in compose.demo.yml. Docker network isolates BE/DB. | No finding |
| **RV-06** | PostgreSQL Persistence | ⚠️ SHOULD FIX | Bind mount `/data/pg_data:/var/lib/postgresql/data` on EBS — survives container recreate. **Gap**: `/data/pg_data` must exist with correct ownership (postgres UID 999) before container starts. Not documented in user data / deploy.sh. | **SHOULD FIX**: Add `mkdir -p /data/pg_data && chown 999:999 /data/pg_data` to EC2 user data and/or deploy.sh pre-flight. |
| **RV-07** | Network and Security Group | ⚠️ SHOULD FIX | Inbound: 80/443 (HTTP/HTTPS), 443 (SSM). Outbound: 443 (ECR, SSM, Parameter Store). No 22, no 5432 — correct. **Gap**: Inbound 443 for SSM should use AWS managed prefix lists (`com.amazonaws.ap-northeast-1.ssm`, `com.amazonaws.ap-northeast-1.ec2messages`) instead of raw 0.0.0.0/0 on 443. | **SHOULD FIX**: Replace SG inbound 443/0.0.0.0 with SSM/EC2Messages prefix lists. Reduces attack surface. |
| **RV-08** | IAM and Secrets Management | ⚠️ SHOULD FIX | EC2 Role: `ecr:GetDownloadUrlForLayer`, `ecr:BatchGetImage`, `ecr:BatchCheckLayerAvailability`, `ssm:StartSession`, `ssm:SendCommand`, `ssm:GetParameters` (specific ARNs). Parameter Store SecureString for DB_PASSWORD, JWT_SECRET. Secret injection via deploy.sh — not in images/logs. **Gap**: IAM policy should restrict `ssm:GetParameters` to exact parameter ARNs (not `*`). | **SHOULD FIX**: Ensure IAM policy uses explicit Parameter Store ARNs (`arn:aws:ssm:ap-northeast-1:*:parameter/hrm/demo/*`). |
| **RV-09** | ECR Configuration | ✅ PASS | 2 Private repos (hrm-frontend, hrm-backend). Lifecycle: keep last 10 images. Tags: Git commit SHA (8 chars) — immutable, traceable. | No finding. **LATER**: Enable ECR basic scan on push for vulnerability detection. |
| **RV-10** | GitHub OIDC and CD Feasibility | ⚠️ SHOULD FIX | OIDC trust: `repo:minhquyen303/hrm-ai-driven-development:ref:refs/heads/main`. Permissions: `id-token: write`, `contents: read`. CD: push to ECR → SSM RunCommand → deploy.sh. **Gap**: No environment protection (e.g., `environment: production` in workflow) to require manual approval before deploy. | **SHOULD FIX**: Add `environment: production` to CD job with required reviewers in GitHub Environment settings. |
| **RV-11** | Health Check and Rollback | ❌ MUST FIX | Health check: `curl /api/health` (backend exposes via Spring Boot Actuator). Rollback: previous tags in `/opt/hrm/previous_tags.txt`. Pre-deploy `pg_dump` if Flyway checksum changes. **Critical Gap**: Flyway runs **on Backend startup** (before health check). If migration fails → container crashes → health check never runs → deploy.sh sees container down but cannot distinguish migration failure from app failure. No separate migration step. | **MUST FIX**: 1) Run Flyway migration as separate step (init container or pre-deploy script) BEFORE `compose up`. 2) Capture migration exit code; on failure, abort deploy, alert, do not start app container. 3) Health check only validates app, not migration. |
| **RV-12** | Cost Estimation | ⚠️ SHOULD FIX | Continuous: ~$38/mo. Practice (8h/day × 20 days): ~$15/mo. Budget alert at $50. **Gap**: No automated EC2 stop/start. Elastic IP ($3.65/mo) charged even when stopped. | **SHOULD FIX**: Add EventBridge cron (stop 23:00 JST, start 07:00 JST, weekends off) + script to release/re-associate Elastic IP. Saves ~60% (~$23/mo continuous). |
| **RV-13** | Demo Scope Compliance | ✅ PASS | Single EC2, no HA/Multi-AZ, no ALB/HTTPS, no RDS — all explicitly deferred to Post-Demo (§10). Synthetic data only (DEC-010). HTTP on port 80 acceptable for demo. | No finding |
| **RV-14** | Step 12 Readiness | ✅ PASS | 9 tasks defined (IAM Role, EC2 launch, SG, ECR, Parameter Store, SSM verify, manual deploy test, Budget alert, runbook). All prerequisites identified. Actionable for implementation. | No finding |

---

## Findings Summary

### MUST FIX (Block Step 12)
| ID | Finding | Remediation |
|---|---|---|
| RV-04 | Backend Dockerfile missing HEALTHCHECK; Frontend nginx.conf listens on 8080 not 80; `/data/pg_data` directory/permissions not ensured | 1) Add `HEALTHCHECK` to backend Dockerfile. 2) Create `frontend/nginx.aws.conf` with `listen 80;` or make port configurable. 3) Add directory creation to EC2 user data. |
| RV-11 | Flyway migration runs on app startup — failure invisible to health check; no separate migration step | Run Flyway as pre-deploy step (separate container or script) with explicit success/failure handling before `compose up`. |

### SHOULD FIX (Low Effort, High Value)
| ID | Finding | Remediation |
|---|---|---|
| RV-03 | t3.medium memory tight (4 GB) for 3 containers | Upgrade to t3.large (8 GB) or document JVM/PostgreSQL memory limits. |
| RV-06 | `/data/pg_data` ownership not automated | Add `mkdir -p /data/pg_data && chown 999:999 /data/pg_data` to user data. |
| RV-07 | SG inbound 443 uses 0.0.0.0/0 instead of SSM prefix lists | Use `com.amazonaws.ap-northeast-1.ssm` and `com.amazonaws.ap-northeast-1.ec2messages`. |
| RV-08 | IAM policy may allow `ssm:GetParameters` on `*` | Restrict to exact Parameter Store ARNs. |
| RV-10 | CD workflow lacks environment protection | Add `environment: production` with required reviewers. |
| RV-12 | No automated EC2 stop/start; Elastic IP charged when stopped | Add EventBridge schedule + IP release/associate script. |

### LATER (Post-Demo)
| ID | Finding | Remediation |
|---|---|---|
| RV-09 | ECR basic image scanning not enabled | Enable scan on push in ECR repo config. |

### SKIP (Not Needed for Demo)
| ID | Finding |
|---|---|
| — | ALB/HTTPS, RDS Multi-AZ, ECS Fargate, Terraform, Blue/Green, WAF, Private Subnets — all correctly deferred to §10. |

---

## Final Conclusion

| Dimension | Verdict |
|---|---|
| **Architecture Feasibility** | **PASS** — Architecture is viable for Demo. Single EC2 + Docker Compose matches approved decisions (DEC-011, DEC-020, DEC-025, DEC-030). |
| **Security Readiness** | **PASS** — Least privilege IAM, no SSH/DB exposure, secrets in Parameter Store, SSM-only access. Minor SG/IAM tightening recommended (SHOULD FIX). |
| **Cost Suitability** | **PASS** — ~$15/mo practice mode with optimizations. Budget alert at $50. Automated stop/start would improve further (SHOULD FIX). |
| **Demo Scope** | **PASS** — No over-engineering. All production-grade items explicitly deferred. |

### Mandatory Corrections (Before Step 12)
1. **Backend Dockerfile**: Add `HEALTHCHECK CMD curl -f http://localhost:8080/api/health || exit 1`
2. **Frontend nginx**: Provide AWS variant listening on port 80 (or make configurable via env)
3. **EC2 User Data**: Create `/data/pg_data` with `chown 999:999`
4. **Deployment Flow**: Separate Flyway migration step before `compose up` with explicit error handling

### Deferred Improvements (Post-Demo)
- t3.large upgrade (if memory pressure observed)
- SSM prefix lists in SG
- IAM parameter ARN restriction
- GitHub Environment protection for CD
- EventBridge EC2 stop/start + Elastic IP release
- ECR image scanning
- ALB + ACM HTTPS, RDS, ECS Fargate, Terraform, etc. (per §10)

### Ready for Step 12: **YES** (after MUST FIX items addressed)

### Overall Verdict: **PASS WITH CONDITIONS**

> **Conditions**: The 4 MUST FIX items must be resolved before Step 12 implementation begins. SHOULD FIX items can be addressed in parallel with Step 12 or immediately after.

---

## Traceability

| Artifact | Location |
|---|---|
| AWS Foundation Architecture Design v1.0 | `ai/design/aws-foundation-architecture-design.md` |
| Final CI Foundation Verification Report | `ai/reviews/final-ci-foundation-verification-report.md` |
| Architecture Rules | `ai/rules/global/architecture-rules.md` |
| Security Rules | `ai/rules/global/security-rules.md` |
| Database Rules | `ai/rules/global/database-rules.md` |
| Decision Log | `ai/context/decision-log.md` |
| Repository Docker Config | `docker-compose.yml`, `backend/Dockerfile`, `frontend/Dockerfile`, `frontend/nginx.conf` |

---

## Compliance with Constraints

- ✅ Only inspection, reading, and reporting — no modifications
- ✅ No source code, document, or infrastructure changes
- ✅ No AWS resources created
- ✅ No costs incurred
- ✅ No self-approval

---

**Report Location:** `ai/reviews/independent-aws-architecture-review-report.md`  
**Date:** 2026-12-08  
**Reviewer:** Independent AWS Solution Architect Reviewer (AI)  
**Status:** **COMPLETE — Awaiting Human Approval: APPROVE STEP 11 — AWS ARCHITECTURE**