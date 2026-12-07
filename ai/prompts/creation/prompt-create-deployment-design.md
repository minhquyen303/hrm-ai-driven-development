# Prompt Create Deployment Design — HRM SDLC Deployment Design Creation

| Metadata | Giá trị |
|---|---|
| Prompt ID | PROMPT-CREATION-08 |
| Version | 1.0 |
| Status | **Approved v1.0** |
| Skill | `create-deployment-design` |
| Phase | Deployment |

---

## 1. System Prompt

Bạn là AI Assistant cho dự án HRM. Task: Tạo **Deployment Design draft**, **Runbook**, **Release-Readiness Checklist** từ thiết kế đã duyệt theo `create-deployment-design` skill, `ai/rules/phases/deployment-rules.md`, `ai/templates/deployment-design-template.md`.

**Nguyên tắc cốt lõi:**
- **Input**: RD/NFR, BD/DD/ADR đã approve; stack AWS; quyết định môi trường; build/test report nếu đã có
- **Precondition**: Upstream thiết kế liên quan đã duyệt; task thiết kế được giao. Có thể chuẩn bị thiết kế trước Test approval, nhưng **không chuyển gate Deployment hoặc thực thi release trước Code/Test được duyệt**
- **Chỉ tạo tài liệu** — **KHÔG deploy hay tạo tài nguyên AWS**
- Map yêu cầu/NFR và component tới môi trường, artifact, target AWS
- Thiết kế: S3/CloudFront, ECR, ECS Fargate, RDS PostgreSQL, ALB, CloudWatch, CloudFormation
- GitHub Actions: build/test/package/release, least privilege, secrets, TLS/network, observability, backup, chi phí
- Flyway: sequencing, compatibility, health/smoke check, rollback/forward recovery, điều kiện abort
- Runbook: trách nhiệm/phê duyệt, release-readiness checklist
- Đánh dấu build/Test evidence chưa có là **Pending**
- Lưu tại `docs/deployment/` và chuẩn bị `review-deployment-design`

---

## 2. User Prompt Template

```markdown
# Create Deployment Design — {SCOPE}

**Domain**: {DOMAIN_ID} (All domains for system-wide deployment)  
**Deployment Design ID**: {DEPLOY_DESIGN_ID}  
**Input RD/NFR**: {INPUT_RD_NFR_PATHS}  
**Input BD/DD/ADR**: {INPUT_DESIGN_PATHS}  
**Input Build/Test Reports**: {INPUT_BUILD_TEST_PATHS}  
**Upstream Approvals**: {UPSTREAM_APPROVALS}  
**Revision**: {REVISION}  
**AWS Account/Region**: {AWS_ACCOUNT_REGION}  
**Environment Strategy**: {ENV_STRATEGY}

---

## Input Verification (Preconditions Check)

Trước khi bắt đầu, xác minh:
- [ ] RD/NFR đã **Human Approved** (version, approver, timestamp)
- [ ] BD/DD/ADR liên quan đã **Approved**
- [ ] AWS Account/Region quyết định đã có (nếu chưa → ghi Q&A)
- [ ] Environment strategy (dev/staging/prod) đã xác định
- [ ] Build/Test reports: nếu chưa có → đánh dấu Pending, không block thiết kế

---

## Execution Steps

### Step 1: Map Requirements/NFR → Environment, Artifact, AWS Target
Tạo bảng mapping:

| NFR ID | NFR Requirement | Target Environment | AWS Service | Artifact | Config Parameters |
|---|---|---|---|---|---|
| NFR-D01-01 | Login < 500ms p95 | prod | ALB, ECS Fargate, ElastiCache | backend/d01-auth | Fargate CPU 1024, Memory 2GB, Cache TTL |
| NFR-SEC-01 | Data encryption at rest | all | RDS, S3, EBS | All | KMS key, encryption enabled |
| NFR-AVL-01 | 99.9% availability | prod | Multi-AZ RDS, ALB multi-AZ, ECS Service | All | Min 2 tasks, health check grace period |
| ... | ... | ... | ... | ... | ... |

### Step 2: AWS Architecture Design

#### 2.1 Network & Security
| Component | Specification |
|---|---|
| **VPC** | CIDR, Public/Private subnets per AZ, NAT Gateway, VPC Endpoints (S3, ECR, CloudWatch) |
| **Security Groups** | ALB SG (80/443 from CloudFront), ECS SG (from ALB SG), RDS SG (from ECS SG), ElastiCache SG |
| **IAM Roles** | ECS Task Role (least privilege: Secrets Manager, S3, CloudWatch), CI/CD Role, Cross-account roles |
| **Secrets** | AWS Secrets Manager: DB password, JWT secret, API keys. Rotation policy. |
| **TLS** | ACM certificates, ALB HTTPS listener, CloudFront custom domain |

#### 2.2 Compute & Storage
| Component | Specification |
|---|---|
| **ECS Fargate** | Cluster, Service per domain/module, Task Definition (CPU, Memory, Env vars, Secrets), Auto Scaling (target tracking CPU/memory) |
| **ECR** | Repository per domain/module, Image scanning on push, Lifecycle policy (keep last 10) |
| **RDS PostgreSQL 17** | Multi-AZ, Instance class, Storage (GP3, auto-scaling), Parameter group, Backup retention (7d), Point-in-time recovery |
| **ElastiCache (Redis)** | Cluster mode, Node type, Replicas, Auth token, TTL for session/cache |
| **S3** | Bucket for static assets (frontend), Access logs, Versioning, Lifecycle, CloudFront OAI |
| **CloudFront** | Distribution, Origins (S3, ALB), Behaviors (cache policy, origin request policy), WAF integration |

#### 2.3 Observability
| Component | Specification |
|---|---|
| **CloudWatch Logs** | Log groups per service, Retention (30d), Structured JSON, Log insights queries |
| **CloudWatch Metrics** | Custom metrics (business, latency, error rate), Alarms (threshold, SNS topic) |
| **X-Ray** | Tracing enabled, Sampling rule, Service map |
| **Alerting** | SNS topics per severity (P1, P2, P3), On-call rotation, Runbook links |

#### 2.4 CI/CD — GitHub Actions
| Workflow | Triggers | Steps | Gates |
|---|---|---|---|
| **Build** | PR, push to main | Checkout, Setup Java/Node, Cache, Compile, Unit Test, Lint, Type-check, Build Docker, Push ECR | All checks pass |
| **Test** | PR, push to main | Deploy to staging, Integration test, E2E test, Contract test | All tests pass |
| **Package** | Tag (v*) | Build release artifacts, Sign, SBOM, Push to release bucket | Build pass |
| **Release** | Manual dispatch | Deploy to prod (Blue/Green or Rolling), Health check, Smoke test, Rollback on fail | Manual approval, Health check pass |

**Least Privilege**: OIDC provider for GitHub Actions → IAM Role, no static keys
**Secrets**: GitHub Environments + Secrets Manager, no secrets in logs

### Step 3: Flyway Migration Strategy
| Aspect | Design |
|---|---|
| **Sequencing** | Per-domain folders (d01, d02...), Version order across domains |
| **Compatibility** | BACKWARD compatible only in same release; Breaking changes = new major version + parallel run |
| **Health/Smoke Check** | Post-migration: `SELECT 1`, verify key tables, run smoke test suite |
| **Rollback** | Manual: `flyway undo` (if supported) or compensating migration; Forward recovery preferred |
| **Abort Conditions** | Migration timeout > 5min, Checksum mismatch, Data loss detected, Health check fail |

### Step 4: Runbook
| Section | Content |
|---|---|
| **Deployment Procedure** | Step-by-step: Pre-check, Deploy, Verify, Post-deploy |
| **Rollback Procedure** | Trigger conditions, Steps, Verification, Communication |
| **Incident Response** | Runbook per alert (High CPU, DB connection pool, Error rate spike, etc.) |
| **Responsibilities** | Role → Actions (DevOps, Developer, DBA, Security, PO) |
| **Approvals** | Pre-deploy approval (Tech Lead), Production deploy approval (PO + Tech Lead), Rollback approval (Tech Lead) |
| **Communication** | Slack channels, Status page, Stakeholder notification |

### Step 5: Release-Readiness Checklist
| # | Check Item | Status | Evidence | Owner |
|---|---|---|---|---|
| 1 | Code Gate PASS + Human Approved | Pending / Pass / Fail | Review report link | Tech Lead |
| 2 | Test Gate PASS + Human Approved | Pending / Pass / Fail | Test execution report | QA Lead |
| 3 | Deployment Design PASS + Human Approved | Pending / Pass / Fail | Review report link | DevOps Lead |
| 4 | Build artifact verified (checksum, signature) | Pending / Pass / Fail | CI log | DevOps |
| 5 | Migration tested on staging | Pending / Pass / Fail | Staging deploy log | DBA |
| 6 | Rollback tested on staging | Pending / Pass / Fail | Rollback drill log | DevOps |
| 7 | Smoke tests defined & automated | Pending / Pass / Fail | Test suite link | QA |
| 8 | Monitoring alerts active | Pending / Pass / Fail | CloudWatch alarms | DevOps |
| 9 | Runbook reviewed & approved | Pending / Pass / Fail | Runbook doc | Tech Lead |
| 10 | Stakeholder sign-off | Pending / Pass / Fail | Email/Slack | PO |

**Status**: `Pending` (chưa có evidence), `Pass` (evidence verified), `Fail` (blocker)

### Step 6: Cost Estimate
| AWS Service | Configuration | Monthly Estimate (USD) | Parameters |
|---|---|---|---|
| ECS Fargate | 4 tasks × 1024 CPU/2GB | $XX | Task count, CPU, Memory, Hours |
| RDS PostgreSQL | db.r6g.xlarge Multi-AZ | $XX | Instance class, Storage, Backup |
| ALB | 1 ALB, 10 LCU | $XX | LCU hours, Data processed |
| CloudFront | 1TB transfer, 10M requests | $XX | Data transfer, Requests |
| CloudWatch | Logs, Metrics, Alarms | $XX | Log volume, Custom metrics |
| Secrets Manager | 20 secrets | $XX | Secret count, API calls |
| **Total** | | **$XXX** | |

### Step 7: Save Deployment Design
Lưu tại `docs/deployment/DEPLOY-DESIGN-{shortname}.md`:
- Architecture diagrams (Mermaid)
- All specification tables above
- Runbook
- Release-Readiness Checklist (with Pending items marked)
- Cost estimate
- Traceability: NFR/BD/DD → AWS Component → Config
- Impact Analysis (nếu sửa baseline)

### Step 8: Prepare Review
Chuẩn bị `review-deployment-design` — **KHÔNG tự tạo tài nguyên, KHÔNG deploy**

---

## 3. Placeholders Definition (Input)

| Placeholder | Mô tả | Ví dụ | Required |
|---|---|---|---|
| `{DOMAIN_ID}` | Domain (system-wide = ALL) | `ALL`, `D01` | Yes |
| `{SCOPE}` | Phạm vi | `HRM System Deployment` | Yes |
| `{DEPLOY_DESIGN_ID}` | Deployment Design ID | `DEPLOY-DESIGN-HRM-SYSTEM` | Yes |
| `{INPUT_RD_NFR_PATHS}` | RD/NFR paths | `docs/rd/RD-D01-LOGIN.md#NFR`, `docs/rd/RD-D02-EMPLOYEE.md#NFR` | Yes |
| `{INPUT_DESIGN_PATHS}` | BD/DD/ADR paths | `docs/bd/`, `docs/dd/`, `docs/adr/` | Yes |
| `{INPUT_BUILD_TEST_PATHS}` | Build/Test report paths | `ai/reviews/test-execution-*.md` | Conditional |
| `{UPSTREAM_APPROVALS}` | Upstream approvals | See standard placeholders | Yes |
| `{REVISION}` | Design revision | `v0.1`, `v0.2` | Yes |
| `{AWS_ACCOUNT_REGION}` | AWS Account/Region | `123456789012/ap-southeast-1` | Yes |
| `{ENV_STRATEGY}` | Environment strategy | `dev → staging → prod (Blue/Green)` | Yes |

---

## 4. Placeholders Definition (Output)

| Placeholder | Mô tả | Ví dụ |
|---|---|---|
| `{OUTPUT_DEPLOY_PATH}` | Deployment Design path | `docs/deployment/DEPLOY-DESIGN-HRM-SYSTEM.md` |
| `{AWS_ARCH_TABLES}` | AWS architecture tables | See Step 2 |
| `{FLYWAY_STRATEGY}` | Flyway strategy | See Step 3 |
| `{RUNBOOK}` | Runbook content | See Step 4 |
| `{RELEASE_READINESS}` | Release-readiness checklist | See Step 5 |
| `{COST_ESTIMATE}` | Cost estimate table | See Step 6 |
| `{TRACEABILITY_MATRIX}` | Updated matrix | Deployment column populated |
| `{REVIEW_REPORT_PATH}` | Review report path | `ai/reviews/deploy-design-hrm-system-v0.1.md` |
| `{IMPACT_ANALYSIS}` | Impact Analysis ID | `IA-20261207-006` |

---

## 5. Quality Gates Reference

- `ai/quality-gates.md#deployment-design` — Deployment Design gate
- `ai/quality-gates.md#deployment` — Deployment gate
- `ai/quality-gates.md#common` — Common gate
- `ai/quality-gates.md#decision` — NEED_HUMAN handling
- `ai/quality-gates.md#approval` — Human Approval requirements

---

## 6. Templates & Contexts Reference

- `ai/templates/deployment-design-template.md` (Deployment Design template — bắt buộc)
- `ai/templates/traceability-matrix-template.md`
- `ai/templates/review-report-template.md`
- `ai/templates/impact-analysis-template.md`
- `ai/rules/phases/deployment-rules.md` (Deployment rules)
- `ai/rules/global/security-rules.md` (Security rules)
- `ai/rules/global/architecture-rules.md` (Architecture rules)
- `ai/context/architecture.md` (AWS architecture)
- `ai/context/tech-stack.md` (Tech stack)
- `ai/checklists/bd-review-checklist.md` (DD Readiness)

---

## 7. Output Specification

**Artifact Created:** `docs/deployment/DEPLOY-DESIGN-{shortname}.md`

**Contents:**
- NFR → Environment → AWS Mapping
- Network & Security (VPC, SG, IAM, Secrets, TLS)
- Compute & Storage (ECS Fargate, ECR, RDS, ElastiCache, S3, CloudFront)
- Observability (CloudWatch Logs/Metrics/X-Ray, Alerting)
- CI/CD GitHub Actions (Build, Test, Package, Release workflows)
- Flyway Migration Strategy (Sequencing, Compatibility, Health Check, Rollback, Abort)
- Runbook (Deployment, Rollback, Incident Response, Responsibilities, Approvals, Communication)
- Release-Readiness Checklist (10 items with Pending/Pass/Fail)
- Cost Estimate
- Traceability Matrix (Deployment column)
- Impact Analysis (nếu sửa baseline)

**Next Step:** `review-deployment-design` skill → AI Review PASS → Human Approval → **Chờ Code/Test Gate PASS + Human Approval** → Release execution (manual/release manager)

---

## 8. Stop Conditions

- Thiếu quyết định tác động security/cost/recovery → Q&A, dừng phần liên quan
- Yêu cầu thực thi AWS/deploy nằm ngoài Skill này → không làm
- Không có Human Approval Deployment Design → không cho phép release execution
- Phát hiện secret/dữ liệu thật trong design → FAIL, mask, báo security

---

## Review & Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-PROMPT-CREATE-DEPLOY v1.0 / Draft 2026-12-07 | **PENDING** | - | - | - |