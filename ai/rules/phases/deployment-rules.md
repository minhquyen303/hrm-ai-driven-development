# Deployment Rules — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | PHASE-DEPLOY |
| Version | 1.0 |
| Status | **Approved — In AI Review** |
| Related Documents | `ai/rules/README.md`, `ai/rules/phases/testing-rules.md`, `ai/rules/phases/coding-rules.md`, `ai/rules/global/security-rules.md`, `ai/rules/global/git-rules.md`, `ai/rules/global/change-management-rules.md`, `ai/templates/deployment-design-template.md`, `ai/quality-gates.md#deployment-design`, `ai/quality-gates.md#deployment`, `ai/context/architecture.md §8` |

---

## Mục đích

Định nghĩa quy tắc cho phase **Deployment**: Human approval requirement, environment verification, migration/backup/rollback, smoke test, monitoring, AWS resource control, CI/CD gates.

---

## Rules

| Rule ID | Rule | Level | Reason | Verification Method |
|---|---|---|---|---|
| PHASE-DEPLOY-01 | **Human Approval Required**: Chỉ triển khai khi có **Human Approval rõ ràng** cho: build artifact version, deployment design version, runbook version, environment, scope. Deployment Design template review PASS **không cấp quyền** deploy. CI/CD pipeline **không bypass** approval gate. | MUST | Deployment-rules.md (old) §1; git-rules.md; quality-gates.md#deployment | Deployment record: approver, timestamp, scope, artifact versions, design version |
| PHASE-DEPLOY-02 | **Environment & Config Verification**: Trước deploy, kiểm tra: Môi trường (local/staging/prod), Config (application.yml, env var, secret), Secret (DB password, JWT key, TLS cert — từ Secrets Manager/.env), Build version (image tag, JAR hash, frontend hash), Database migration status (Flyway baseline/current). | MUST | Deployment-design-template.md; security-rules.md | Pre-deploy checklist: all 5 items verified with evidence |
| PHASE-DEPLOY-03 | **Migration & Backup Plan**: Có kế hoạch Flyway migration: Order (per-domain folder order), Baseline version, Rollback script (down migration hoặc PITR), Backup trước migration (PG dump / RDS snapshot), Migration window, Owner, Communication plan. Test migration trên env isolation trước prod. | MUST | Deployment-design-template.md; database-rules.md; change-management-rules.md | Migration plan doc: all 7 elements; test evidence on staging |
| PHASE-DEPLOY-04 | **Smoke Test Post-Deploy**: Sau deploy, chạy smoke test: Health endpoint (`GET /api/health` → 200), Auth endpoint (`POST /api/auth/login` → 200 + JWT), Critical business endpoint (sample), Frontend load (static asset → 200), DB connectivity (Flyway validate), Log/Metric xuất hiện ở CloudWatch/stdout. Fail → rollback. | MUST | Deployment-rules.md (old) §4; quality-gates.md#deployment | Smoke test record: command, result, timestamp; fail → rollback triggered |
| PHASE-DEPLOY-05 | **Monitoring & Logging Verification**: Kiểm tra: Structured JSON log xuất hiện, Log level phù hợp (no DEBUG in prod), Key metrics (latency, error rate, throughput) hiển thị, Alert rule active (error rate > threshold → SNS), Dashboard accessible, Trace ID propagation (nếu X-Ray/OpenTelemetry). | MUST | Deployment-design-template.md; architecture-rules.md; security-rules.md | Monitoring check: log format, metrics, alert, dashboard all green |
| PHASE-DEPLOY-06 | **No Auto AWS Resource Creation**: Không tự ý tạo AWS resource (ECS service, RDS instance, ALB, S3 bucket, CloudFront distribution, Secrets Manager secret, IAM role, CloudWatch log group) — chỉ tạo qua **CloudFormation template đã Human Approve**. IaC change → CR + Impact Analysis → Human Approve → apply. | MUST | Deployment-rules.md (old) §6; architecture-rules.md; git-rules.md | CloudFormation stack: all resources managed; no manual console creation |
| PHASE-DEPLOY-07 | **No Phase 0 AWS Architecture Decision**: Kiến trúc AWS (service selection, sizing, networking, security group, IAM policy, backup strategy, DR strategy) phải được thiết kế qua `create-deployment-design` skill + Human Approve **trước** khi provision. Phase 0 (current) chỉ design, không tạo resource. | MUST | Architecture.md §8.2; deployment-rules.md (old) §7 | Deployment design artifact approved before any AWS resource creation |
| PHASE-DEPLOY-08 | **Local Docker Compose First**: Mọi thay đổi phải verify trên local Docker Compose trước: `docker compose up --build`, health check pass, smoke test pass, migration pass, volume persist. Chỉ sau local PASS mới考虑 CI/CD → staging → prod. | MUST | Architecture.md §8.1; deployment-design-template.md | Local verify record: compose up, health, smoke, migration all pass |
| PHASE-DEPLOY-09 | **CI/CD Pipeline Gates**: GitHub Actions workflow: Build → Lint → Unit Test → Integration Test → Security Scan → Build Image → **Manual Approval Gate** → Deploy Staging → Smoke Test → **Manual Approval Gate** → Deploy Prod. Secrets: OIDC + Secrets Manager, không plain text. Permissions: least privilege. | MUST | Git-rules.md GLOBAL-GIT-07; security-rules.md GLOBAL-SEC-12 | Workflow YAML: gates present; secrets via OIDC; permissions minimal |
| PHASE-DEPLOY-10 | **Release Record**: Mỗi deployment ghi: Release ID, Version (build artifact), Environment, Timestamp/Timezone, Approver, Deployment Design version, Migration applied (Flyway version), Smoke test result, Monitoring verification, Rollback plan (nếu fail), Post-deploy issues. | MUST | Deployment-rules.md (old) §5; git-rules.md GLOBAL-GIT-10 | Release record file at `docs/deployment/releases/` |
| PHASE-DEPLOY-11 | **Rollback Capability**: Phải có rollback tested: Image rollback (previous image tag), DB rollback (Flyway down hoặc PITR), Config rollback (previous env/secret), DNS/ALB rollback (previous target group). RTO/RPO documented. Rollback drill định kỳ. | MUST | Deployment-design-template.md; change-management-rules.md | Rollback plan: all 4 layers; drill record |
| PHASE-DEPLOY-12 | **Cost Control**: Không tự ý phát sinh chi phí AWS: No resource created without approved design, Right-sizing (Fargate CPU/memory, RDS instance class), Auto-scaling min/max set, S3 lifecycle, CloudWatch log retention, Stop non-prod env after hours. Cost estimate trong deployment design. | MUST | Deployment-design-template.md; architecture-rules.md | AWS Cost Explorer: within estimated budget; no orphan resource |

---

## Exceptions

| Exception ID | Rule ID | Lý do | Phạm vi | Thời hạn | Approver / Ngày | Status |
|---|---|---|---|---|---|---|
| (none) | — | — | — | — | — | — |

---

## Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-PHASE-DEPLOY v1.0 / Draft 2026-12-06 | **APPROVE RULES FOR REVIEW** | minhquyen3031994 | 2026-12-06 14:30 UTC+7 | Approved for AI Review with 15 other rule files |

> **Versioning per** `change-management-rules.md` GLOBAL-CM-10: Version chỉ tăng khi có Human Approve. AI Review PASS ≠ version bump.