# Deployment Review Checklist — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | DEPLOYMENT-REVIEW-CHECKLIST |
| Version | 1.0 |
| Status | **Approved for AI Review** |
| Related Documents | `ai/rules/phases/deployment-rules.md`, `ai/rules/phases/review-rules.md`, `ai/quality-gates.md#deployment`, `ai/quality-gates.md#deployment-design`, `ai/templates/deployment-design-template.md`, `ai/templates/review-report-template.md`, `ai/checklists/common-review-checklist.md` |

---

## Mục đích

Checklist cho **Deployment Review Gate**. Dùng cho review Deployment Design (`review-deployment-design` skill) và review Deployment Execution (`deployment` gate). Kiểm tra thiết kế AWS/CI/CD/runbook và readiness trước release.

Reviewer đánh giá từng item: **PASS / FAIL / NEED_HUMAN / N/A**.

**Lưu ý**: Phân biệt **Design-Ready** (thiết kế hoàn chỉnh) vs **Release-Ready** (sẵn sàng deploy thực tế). Design PASS không cấp quyền deploy.

---

## 12 Review Criteria

### 1. Deployment Design & Target Environment
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| DEP-01 | Design | Deployment Design artifact tồn tại, revision/hash ghi rõ | Deployment Design | `deployment-rules.md`, `deployment-design-template.md` | Kiểm tra artifact | Design doc present | CRITICAL |
| DEP-02 | Design | Target Environment: AWS Region, Account, VPC ID định nghĩa | Deployment Design | `deployment-design-template.md` §2 | Kiểm tra Environment section | Env defined | MAJOR |
| DEP-03 | Design | Upstream RD/NFR, BD, DD, ADR đã Human Approved đúng phạm vi | Deployment Design | `quality-gates.md#deployment-design` | Kiểm tra upstream approvals | All upstream approved | CRITICAL |
| DEP-04 | Design | Build/Test evidence: Code gate PASS, Test gate PASS (hoặc Pending với ghi rõ) | Deployment Design | `quality-gates.md#deployment-design` | Kiểm tra Build/Test Evidence section | Evidence status recorded | MAJOR |

### 2. Infrastructure & Configuration (AWS Mapping)
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| DEP-05 | Infra | NFR → Environment → AWS Mapping complete: mọi NFR có mapping đến AWS Service | Deployment Design | `deployment-design-template.md` §3, `quality-gates.md#deployment-design` | Kiểm tra Mapping Table | All NFRs mapped | CRITICAL |
| DEP-06 | Infra | Compute: ECS Fargate services, Task Definitions, Auto Scaling policies | Deployment Design | `deployment-design-template.md` §3, `architecture.md` | Kiểm tra Compute section | Fargate config complete | MAJOR |
| DEP-07 | Infra | Storage: RDS (PostgreSQL), ElastiCache (Redis), S3 buckets, CloudFront distributions | Deployment Design | `deployment-design-template.md` §3 | Kiểm tra Storage section | Storage services defined | MAJOR |
| DEP-08 | Infra | Network: VPC, Subnets (public/private), Security Groups, NAT Gateway, ALB | Deployment Design | `deployment-design-template.md` §3, `architecture.md` | Kiểm tra Network section | Network complete | CRITICAL |
| DEP-09 | Infra | IAM: Roles, Policies, Least Privilege, OIDC for GitHub Actions | Deployment Design | `deployment-design-template.md` §4, `security-rules.md` | Kiểm tra IAM section | Least privilege | CRITICAL |
| DEP-10 | Infra | Secrets: Secrets Manager, Parameter Store — no hardcoded secrets | Deployment Design | `deployment-design-template.md` §4, `security-rules.md` | Kiểm tra Secrets section | Secrets externalized | CRITICAL |
| DEP-11 | Infra | TLS/ACM: Certificates, HTTPS enforcement, Security Headers | Deployment Design | `deployment-design-template.md` §4, `security-rules.md` | Kiểm tra TLS section | TLS configured | CRITICAL |
| DEP-12 | Infra | CloudFormation: Stack structure, Parameters, Outputs, Drift Detection | Deployment Design | `deployment-design-template.md` §5 | Kiểm tra CFN section | IaC plan complete | MAJOR |

### 3. CI/CD GitHub Actions Gates
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| DEP-13 | CI/CD | Build Workflow: compile, lint, type-check, unit test, package | Deployment Design | `deployment-design-template.md` §6, `coding-rules.md` | Kiểm tra Build workflow | Build pipeline complete | MAJOR |
| DEP-14 | CI/CD | Test Workflow: integration, contract, e2e, performance, security | Deployment Design | `deployment-design-template.md` §6, `testing-rules.md` | Kiểm tra Test workflow | Test pipeline complete | MAJOR |
| DEP-15 | CI/CD | Package Workflow: Docker image build, push to ECR, sign/scan | Deployment Design | `deployment-design-template.md` §6 | Kiểm tra Package workflow | Package pipeline complete | MAJOR |
| DEP-16 | CI/CD | Release Workflow: Deploy to staging/prod, gates, approval, rollback | Deployment Design | `deployment-design-template.md` §6, `deployment-rules.md` | Kiểm tra Release workflow | Release pipeline complete | CRITICAL |
| DEP-17 | CI/CD | Gates: Quality gates enforced in pipeline (no bypass) | Deployment Design | `deployment-design-template.md` §6, `quality-gates.md` | Kiểm tra gate enforcement | Gates in pipeline | CRITICAL |
| DEP-18 | CI/CD | Least Privilege: OIDC, no static keys, Secrets Manager for CI/CD secrets | Deployment Design | `deployment-design-template.md` §6, `security-rules.md` | Kiểm tra CI/CD permissions | Least privilege | CRITICAL |

### 4. Flyway Migration Strategy
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| DEP-19 | Migration | Sequencing per-domain: d01 → d02 → d03 → d04 → d05 | Deployment Design | `deployment-design-template.md` §7, `database-rules.md` | Kiểm tra Sequencing table | Domain order defined | MAJOR |
| DEP-20 | Migration | Compatibility: BACKWARD compatible only (ADD COLUMN, CREATE INDEX CONCURRENTLY) | Deployment Design | `database-rules.md`, `deployment-design-template.md` §7 | Kiểm tra Compatibility column | BACKWARD only | CRITICAL |
| DEP-21 | Migration | Health/Smoke check post-migration: query validation, app health endpoint | Deployment Design | `deployment-design-template.md` §7 | Kiểm tra Health Check section | Health checks defined | MAJOR |
| DEP-22 | Migration | Rollback/Forward recovery procedure documented & tested | Deployment Design | `deployment-design-template.md` §7, `deployment-rules.md` | Kiểm tra Rollback section | Rollback tested | CRITICAL |
| DEP-23 | Migration | Abort conditions defined (timeout, failure threshold, manual intervention) | Deployment Design | `deployment-design-template.md` §7 | Kiểm tra Abort Conditions | Abort conditions defined | MAJOR |

### 5. Observability
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| DEP-24 | Observability | Logs: CloudWatch Log Groups, retention, structured JSON, traceId | Deployment Design | `deployment-design-template.md` §8, `dd-template.md` §11 | Kiểm tra Logs section | Log config complete | MAJOR |
| DEP-25 | Observability | Metrics: CloudWatch Metrics, custom metrics, dashboards | Deployment Design | `deployment-design-template.md` §8 | Kiểm tra Metrics section | Metrics defined | MAJOR |
| DEP-26 | Observability | Traces: X-Ray integration, traceId propagation | Deployment Design | `deployment-design-template.md` §8, `dd-template.md` §11 | Kiểm tra Traces section | Tracing configured | MINOR |
| DEP-27 | Observability | Alerts: CloudWatch Alarms, SNS topics, on-call rotation | Deployment Design | `deployment-design-template.md` §8 | Kiểm tra Alerts section | Alerts + on-call | MAJOR |

### 6. Recovery, Abort & Rollback
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| DEP-28 | Recovery | Rollback procedure: step-by-step, tested, RTO target | Deployment Design | `deployment-design-template.md` §9, `deployment-rules.md` | Kiểm tra Rollback Procedure | Procedure tested | CRITICAL |
| DEP-29 | Recovery | Forward recovery: hotfix deployment path, data migration forward | Deployment Design | `deployment-design-template.md` §9 | Kiểm tra Forward Recovery | Forward path defined | MAJOR |
| DEP-30 | Recovery | Abort conditions: when to stop, who decides, communication | Deployment Design | `deployment-design-template.md` §9 | Kiểm tra Abort Conditions | Abort defined | MAJOR |
| DEP-31 | Recovery | Backup strategy: RDS snapshots, point-in-time recovery, cross-region | Deployment Design | `deployment-design-template.md` §9, `deployment-rules.md` | Kiểm tra Backup Strategy | Backup configured | CRITICAL |

### 7. Release-Readiness Checklist (10 Items)
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| DEP-32 | Readiness | 1. Code Gate PASS + Human Approved | Deployment Design | `deployment-design-template.md` §10 | Kiểm tra Item 1 | Code approved | CRITICAL |
| DEP-33 | Readiness | 2. Test Gate PASS + Human Approved | Deployment Design | `deployment-design-template.md` §10 | Kiểm tra Item 2 | Test approved | CRITICAL |
| DEP-34 | Readiness | 3. Deployment Design PASS + Human Approved | Deployment Design | `deployment-design-template.md` §10 | Kiểm tra Item 3 | Deploy design approved | CRITICAL |
| DEP-35 | Readiness | 4. Build artifact produced, versioned, stored in ECR/S3 | Deployment Design | `deployment-design-template.md` §10 | Kiểm tra Item 4 | Artifact ready | MAJOR |
| DEP-36 | Readiness | 5. Migration tested in staging (up + down + data compat) | Deployment Design | `deployment-design-template.md` §10 | Kiểm tra Item 5 | Migration tested | MAJOR |
| DEP-37 | Readiness | 6. Rollback tested in staging | Deployment Design | `deployment-design-template.md` §10 | Kiểm tra Item 6 | Rollback tested | MAJOR |
| DEP-38 | Readiness | 7. Smoke tests defined for post-deploy validation | Deployment Design | `deployment-design-template.md` §10 | Kiểm tra Item 7 | Smoke tests defined | MAJOR |
| DEP-39 | Readiness | 8. Monitoring & Alerting active in target env | Deployment Design | `deployment-design-template.md` §10 | Kiểm tra Item 8 | Monitoring active | MAJOR |
| DEP-40 | Readiness | 9. Runbook reviewed, stakeholders notified | Deployment Design | `deployment-design-template.md` §10 | Kiểm tra Item 9 | Runbook reviewed | MAJOR |
| DEP-41 | Readiness | 10. Stakeholder sign-off (PO, Security, Infra, On-call) | Deployment Design | `deployment-design-template.md` §10 | Kiểm tra Item 10 | Sign-offs recorded | MAJOR |

### 8. Cost Estimate
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| DEP-42 | Cost | Cost Estimate: parameters documented (instance types, storage, data transfer, requests) | Deployment Design | `deployment-design-template.md` §11 | Kiểm tra Cost Estimate table | Parameters documented | MAJOR |
| DEP-43 | Cost | Monthly estimate with assumptions (traffic, data volume, retention) | Deployment Design | `deployment-design-template.md` §11 | Kiểm tra Monthly Estimate | Estimate + assumptions | MAJOR |

### 9. Traceability
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| DEP-44 | Traceability | NFR/BD/DD → AWS Component → Config traceability matrix | Deployment Design | `deployment-design-template.md` §12, `traceability-matrix-template.md` | Kiểm tra Traceability Matrix | Matrix complete | MAJOR |

### 10. Design Boundary
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| DEP-45 | Boundary | **Không** Terraform/CFN template code (chỉ design, không implementation) | Deployment Design | `deployment-design-template.md`, `deployment-rules.md` | Scan content for IaC code | No template code | MAJOR |
| DEP-46 | Boundary | **Không** tạo tài nguyên AWS thực tế (chỉ design) | Deployment Design | `deployment-rules.md` | Kiểm tra không có deploy evidence | Design only | CRITICAL |

### 11. Runbook Completeness
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| DEP-47 | Runbook | Deployment Runbook: pre-check, steps, validation, rollback trigger | Deployment Design | `deployment-design-template.md` §13 | Kiểm tra Deployment Runbook | Runbook complete | MAJOR |
| DEP-48 | Runbook | Rollback Runbook: decision criteria, steps, validation, communication | Deployment Design | `deployment-design-template.md` §13 | Kiểm tra Rollback Runbook | Runbook complete | CRITICAL |
| DEP-49 | Runbook | Incident Runbook: common scenarios, diagnostics, escalation | Deployment Design | `deployment-design-template.md` §13 | Kiểm tra Incident Runbook | Runbook complete | MAJOR |
| DEP-50 | Runbook | Responsibilities: RACI matrix (Deployer, Approver, On-call, PO) | Deployment Design | `deployment-design-template.md` §13 | Kiểm tra RACI | RACI defined | MAJOR |
| DEP-51 | Runbook | Approvals: Gate approvals, manual approvals in pipeline | Deployment Design | `deployment-design-template.md` §13 | Kiểm tra Approvals | Approvals defined | CRITICAL |
| DEP-52 | Runbook | Communication: channels, templates, stakeholders | Deployment Design | `deployment-design-template.md` §13 | Kiểm tra Communication | Comm plan defined | MINOR |

### 12. Design-Ready vs Release-Ready Assessment
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| DEP-53 | Assessment | **Design-Ready**: All checklist items Pass hoặc Pending (with evidence path), no Critical/Major findings | Deployment Design | `quality-gates.md#deployment-design` | Kiểm tra overall assessment | Design-Ready stated | MAJOR |
| DEP-54 | Assessment | **Release-Ready**: Design-Ready + All Release-Readiness items Pass (no Pending) + Build/Test Gates PASS + Human Approved | Deployment Design | `quality-gates.md#deployment-design`, `quality-gates.md#deployment` | Kiểm tra Release-Ready assessment | Release-Ready stated | CRITICAL |
| DEP-55 | Assessment | Thiếu Build/Test approval → ghi Pending, không block review thiết kế nhưng chặn release execution | Deployment Design | `quality-gates.md#deployment-design` | Kiểm tra Build/Test Evidence | Pending recorded | MAJOR |

---

## Scoring & Gate Decision

### Deployment Design Gate
| Criteria | Result |
|---|---|
| All DEP-01 to DEP-55 PASS (Design-Ready) | **PASS** → Human Approval Deployment Design |
| Any Critical/Major/NEED_HUMAN finding | **FAIL** → Fix task (`create-deployment-design` with CR) → Re-review |
| Thiếu upstream approval/evidence | **FAIL** |
| Có unknown chặn release preparation | **FAIL** |

### Deployment Execution Gate
| Criteria | Result |
|---|---|
| Release-Ready + Human Approval + Explicit instruction | **Proceed to Deploy** |
| Không Release-Ready | **BLOCK** |

**Minor remain**: Allowed với impact documented.

---

## Review Record

| Review ID | Gate | Target | Reviewer | Date | Result |
|---|---|---|---|---|---|
| REVIEW-DEP-DESIGN-{SCOPE}-{REV} | Deployment Design | Deploy-Design-{shortname}-v{version} | {Name} | {Date} | PASS/FAIL/NEED_HUMAN |
| REVIEW-DEP-EXEC-{SCOPE}-{REV} | Deployment Execution | Deploy-Execution-{timestamp} | {Name} | {Date} | PASS/FAIL/NEED_HUMAN |

---

## Review & Human Approval Record (Checklist)

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-DEPLOYMENT-REVIEW-CHECKLIST v1.0 / Draft 2026-12-07 | **PENDING** | - | - | - |