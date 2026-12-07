# Deployment Design Template — {{Title}}

| Metadata | Giá trị |
| --- | --- |
| Document ID | {{Document ID}} |
| Version | {{Version}} |
| Status | Draft |
| Related Documents | {{ID, link, version và approval evidence của nguồn Design/Test}} |
| Domain / Scope | {{Phạm vi}} |
| Owner / Updated | {{Người phụ trách / thời điểm + múi giờ}} |

> Template v2 — Pending Human Approval. Sao chép sang `docs/deployment/`; thay metadata/placeholder; không ghi đè template. ID là placeholder, không áp chuẩn ID toàn dự án. N/A cần lý do; thiếu thông tin ghi Pending/Q&A. Không dữ liệu thật hoặc secret. Template này **không** phê duyệt tài liệu sinh ra.

Áp dụng [Quality Gates](../quality-gates.md), [Project Rules](../rules/global/project-rules.md §GLOBAL-PROJ-06,08,09,10), [Review Rules](../rules/phases/review-rules.md §PHASE-REVIEW-05,07,08,10), [AI Governance Rules](../rules/global/ai-governance-rules.md §GLOBAL-AI-06,07), [Security Rules](../rules/security-rules.md), [Database Rules](../rules/database-rules.md), [Create Deployment Design Skill](../skills/create-deployment-design/SKILL.md) và [Traceability Matrix](traceability-matrix-template.md).

## 1. Phạm vi, NFR & Môi trường

| Environment | Account / Region | NFR / RD / BD / DD ID | Thông số đã chốt / Q&A |
| --- | --- | --- | --- |
| {{Local / Dev / Staging / Prod}} | {{AWS Account ID / Region hoặc Local Docker Compose}} | {{Reference}} | {{Tải/SLO/Backup/Cost/HA/RPO/RTO hoặc Pending}} |

### 1.1 Local Development (Docker Compose)
| Service | Image / Build | Ports | Volumes | Depends On | Healthcheck |
| --- | --- | --- | --- | --- | --- |
| {{frontend}} | {{Dockerfile / Image}} | {{Port}} | {{Volume}} | {{Services}} | {{Command}} |
| {{backend}} | {{Dockerfile / Image}} | {{Port}} | {{Volume}} | {{Services}} | {{Command}} |
| {{postgres}} | {{postgres:17.12}} | {{5432}} | {{pgdata}} | - | {{pg_isready}} |
| {{other}} | {{...}} | {{...}} | {{...}} | {{...}} | {{...}} |

> Local env chỉ để dev/test. Không chứa secret thật; dùng .env.example.

## 2. Kiến trúc Triển khai (Target AWS)

{{Sơ đồ vai trò dịch vụ mục tiêu, không phải tài nguyên đã tạo hoặc network design đã approve; chỉnh theo thiết kế được phép.}}

```mermaid
flowchart LR
  Client[Client Browser] --> CF[CloudFront + WAF]
  CF --> S3[S3 Static Hosting<br/>Frontend Assets]
  Client --> ALB[ALB<br/>HTTPS Only]
  ALB --> ECS[ECS Fargate Service<br/>Backend API]
  ECR[ECR Repository] -. Artifact .-> ECS
  ECS --> RDS[RDS PostgreSQL 17<br/>Multi-AZ]
  ECS --> SM[Secrets Manager<br/>JWT Key, DB Password]
  ECS -. Logs/Metrics .-> CW[CloudWatch<br/>Logs, Metrics, Alarms]
  ECS -. Traces .-> XR[X-Ray]
  ALB -. Access Logs .-> S3L[S3 Access Logs]
```

| Component / ID | Service / CloudFormation Boundary | Network / TLS / IAM / Secrets | Upstream |
| --- | --- | --- | --- |
| {{Frontend}} | {{S3 + CloudFront Distribution}} | {{TLS 1.2+, CloudFront cert, OAC, CSP, Security Headers}} | {{DD / OpenAPI}} |
| {{Backend API}} | {{ECS Fargate Service + Task Definition}} | {{VPC Private Subnets, SG, ALB Target Group, IAM Task Role, Secrets Manager}} | {{DD / OpenAPI}} |
| {{Database}} | {{RDS PostgreSQL 17 Multi-AZ}} | {{Private Subnets, SG, Parameter Group, Encryption, Backup, IAM Auth}} | {{DD / Migration}} |
| {{Secrets}} | {{Secrets Manager}} | {{Rotation, KMS, IAM Policy}} | {{Security Rules}} |
| {{Observability}} | {{CloudWatch, X-Ray, S3}} | {{Log Groups, Metric Filters, Alarms, Dashboards, Retention}} | {{NFR / DD}} |
| {{Network}} | {{VPC, Subnets, NAT, ALB, VPC Endpoints}} | {{TLS 1.2+, SG least privilege, Flow Logs}} | {{Security Rules}} |

## 3. CI/CD & Runbook

| Bước | Input / Artifact Revision | Hành động dự kiến | Gate / Người thực hiện | Evidence / Abort Condition |
| --- | --- | --- | --- | --- |
| **Build** | {{Source commit / Tag}} | {{Compile, Unit test, Static analysis, Docker build}} | {{Auto / CI}} | {{Exit code 0, Coverage ≥ threshold}} |
| **Image Scan** | {{Docker Image}} | {{Vulnerability scan (Trivy/Grype), Base image check}} | {{Auto / CI}} | {{No CRITICAL/HIGH unfixed}} |
| **Push Image** | {{Scanned Image}} | {{Push to ECR with tag (semver + git-sha)}} | {{Auto / CI}} | {{Image digest recorded}} |
| **Deploy Staging** | {{Image Digest, Config}} | {{ECS Deploy (Blue/Green or Rolling), Run migration}} | {{Manual Approval / Deployer}} | {{Health check PASS, Smoke test PASS}} |
| **Integration Test** | {{Staging Endpoint}} | {{Contract test, E2E test, Performance baseline}} | {{Auto / CI}} | {{All tests PASS}} |
| **Deploy Production** | {{Image Digest, Config}} | {{ECS Deploy (Blue/Green), Run migration, Verify}} | {{Manual Approval / Release Manager}} | {{Health check PASS, Canary metrics OK}} |
| **Post-Deploy Verify** | {{Prod Endpoint}} | {{Smoke test, Synthetic monitoring, Log check}} | {{Auto / On-call}} | {{All checks PASS}} |
| **Rollback** | {{Previous Image Digest}} | {{ECS Rollback, DB rollback (nếu migration reversible)}} | {{Manual / On-call}} | {{Rollback complete, Health PASS}} |

### 3.1 Pipeline Configuration (Reference)
```yaml
# .github/workflows/ci-cd.yml (reference only)
# Stages: Build -> Scan -> Test -> Staging Deploy -> Integration Test -> Prod Deploy (Approval) -> Verify
# Gates: Code Review, Security Scan, Test Coverage, Manual Approval for Prod
```

## 4. Database Migration & Recovery

{{Flyway sequencing, code/schema compatibility, lock/downtime, backup, rollback/forward recovery, AI quyết định abort. Không giả định rollback schema tự động.}}

### 4.1 Migration Strategy
| Aspect | Decision |
| --- | --- |
| Tool | Flyway (versioned + repeatable) |
| Execution | CI/CD pipeline step before app deploy |
| Ordering | Version number (V1, V2...), repeatable (R__) for views/functions |
| Locking | `flyway.lock` table; max 1 concurrent migration |
| Timeout | {{Minutes}} per migration |
| Baseline | `baselineVersion` = 0 cho new DB; `baselineOnMigrate` = true |

### 4.2 Compatibility & Rollback
| Migration Type | Backward Compatible | Forward Compatible | Rollback Strategy |
| --- | --- | --- | --- |
| {{Add table/column (nullable)}} | Yes | Yes | `DROP` (data loss accepted) |
| {{Add column (not null + default)}} | Yes | Yes | `DROP COLUMN` |
| {{Rename column}} | No (dual-write phase) | No | Rename back + data copy |
| {{Change type}} | No (expand/contract) | No | Reverse migration + data transform |
| {{Drop column/table}} | No (deprecate first) | No | Restore from backup |
| {{Data migration}} | Depends | Depends | Reverse data transform or Point-in-Time Recovery |

### 4.3 Backup & Recovery
| Aspect | Target / Configuration |
| --- | --- |
| Automated Backup | Daily, retention {{30}} days, point-in-time recovery {{7}} days |
| Snapshot Before Deploy | Manual snapshot before each Prod migration |
| RPO | {{< 5 min (PITR) / < 24h (Snapshot)}} |
| RTO | {{< 30 min (PITR) / < 4h (Snapshot Restore)}} |
| Cross-Region Replica | {{Yes/No}} for DR |
| Recovery Test | {{Quarterly}} restore test to staging |

## 5. Vận hành & Readiness

| Nội dung | Tiêu chí / Nguồn | Evidence / Trạng thái |
| --- | --- | --- |
| **Health / Smoke Check** | {{/api/health returns 200, DB connectivity, Dependency checks}} | {{Pending}} |
| **Logs / Metrics / Alerts** | {{Structured JSON logs, Key metrics (latency, error rate, saturation), Alarm thresholds per NFR}} | {{Pending}} |
| **Backup / Restore / Recovery** | {{Mục tiêu đã duyệt: RPO, RTO, Test schedule}} | {{Pending}} |
| **Security** | {{Secrets rotation, TLS cert renewal, SG audit, IAM least privilege, WAF rules}} | {{Pending}} |
| **Design-Ready** | {{Review design và Human Approval}} | {{Pending}} |
| **Release-Ready** | {{Build/Test approve, Migration/Recovery plan, Chỉ thị deploy riêng}} | {{Pending}} |

## 6. Traceability & Câu hỏi Mở

{{Link matrix NFR/RD → Component/Gate/Test; Q&A môi trường/cost chưa chốt. Design approval không cấp quyền tạo AWS resource/deploy.}}

| NFR / RD ID | Deployment Component | Gate / Test | Status |
| --- | --- | --- | --- |
| {{NFR-PERF-01}} | {{ECS Fargate CPU/Memory, ALB}} | {{Load test, Auto-scaling policy}} | {{Pending}} |
| {{NFR-SEC-01}} | {{Secrets Manager, TLS, WAF}} | {{Pen test, Cert expiry monitor}} | {{Pending}} |
| {{NFR-AVAIL-01}} | {{Multi-AZ RDS, ECS Multi-AZ}} | {{Chaos test, Failover drill}} | {{Pending}} |

### Open Q&A
| Q&A ID | Question | Affected Component | Owner / Due Date |
| --- | --- | --- | --- |
| {{ID}} | {{Câu hỏi}} | {{Component}} | {{Assigned / YYYY-MM-DD}} |

## 7. Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
| --- | --- | --- | --- | --- |
| {{Link hoặc Pending}} | Pending | {{Cần chỉ định}} | {{Pending}} | {{Pending}} |

> Chỉ ghi Approve / Request changes / Reject khi có quyết định thực tế đúng phiên bản. Template hoặc AI Review PASS **không** phê duyệt tài liệu sinh ra. **Design approval ≠ quyền tạo AWS resource/deploy**. Cần chỉ thị deploy riêng.