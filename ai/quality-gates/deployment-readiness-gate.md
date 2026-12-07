# Deployment Readiness Gate (QG-09)

| Metadata | Value |
| --- | --- |
| Document ID | HRM-QG-09-DEPLOYMENT-READINESS |
| Version | 1.0 |
| Status | Draft — Pending Human Approval |
| Gate ID | QG-09 |
| Phase | Phase 9: Deployment Readiness → Phase 10: Deployment Execution |
| Related Documents | [Common Gate Policy](common-gate-policy.md), [Deployment Design Template](ai/templates/deployment-design-template.md), [Deployment Review Checklist](ai/checklists/deployment-review-checklist.md), [Security Rules](ai/rules/global/security-rules.md), [Database Rules](ai/rules/global/database-rules.md), [Change Management Rules](ai/rules/global/change-management-rules.md) |

---

## 1. Objective

Confirm that all prerequisites for deployment execution are satisfied: approved build/test, confirmed deployment design/runbook, infrastructure/config/secrets/IAM ready, migration/backup/rollback prepared, monitoring/smoke tests ready, cost/permissions confirmed — and Deployment Design Review PASS with Human Approval.

---

## 2. Scope

Applies to each deployment target environment (staging, production). Must PASS before Deployment Execution (Release Gate QG-10).

---

## 3. Entry Conditions

| ID | Condition | Verification |
|---|---|---|
| EC-09-01 | QG-06 Code Gate = PASS | Check QG-06 record |
| EC-09-02 | QG-08 Test Result Gate = PASS | Check QG-08 record |
| EC-09-03 | Deployment Design Document approved | Deployment Design Review PASS |
| EC-09-04 | Target environment provisioned | IaC applied, resources healthy |
| EC-09-05 | Deployment Runbook current | Runbook version matches design |

---

## 4. Required Inputs

| ID | Artifact | Status Required | Location |
|---|---|---|---|
| IN-09-01 | Approved Build Artifacts | Approved (QG-06 PASS) | Docker images, npm packages, version tags |
| IN-09-02 | Approved Test Results | Approved (QG-08 PASS) | Test Summary Report |
| IN-09-03 | Deployment Design Document | Approved (Design Review PASS) | `docs/deployment/design.md` |
| IN-09-04 | Deployment Runbook | Current | `docs/deployment/runbook.md` |
| IN-09-05 | Recovery/Abort Plan | Documented | `docs/deployment/recovery.md` |
| IN-09-06 | Deployment Review Checklist | Approved for AI Review | `ai/checklists/deployment-review-checklist.md` |
| IN-09-07 | Security Rules | Approved — In AI Review | `ai/rules/global/security-rules.md` |
| IN-09-08 | Database Rules | Approved — In AI Review | `ai/rules/global/database-rules.md` |
| IN-09-09 | Change Management Rules | Approved — In AI Review | `ai/rules/global/change-management-rules.md` |
| IN-09-10 | Infrastructure State | Current | Terraform/CloudFormation state |
| IN-09-11 | Secrets/Config Validation | Validated | AWS Secrets Manager / Parameter Store |

---

## 5. Mandatory Criteria

| ID | Criterion | Checklist Ref | Evidence | Severity |
|---|---|---|---|---|
| MC-09-01 | **Build Artifacts Correct**: Exact versions, digests, signatures match QG-06 approved build | DEP-01 | Artifact manifest + checksums | Critical |
| MC-09-02 | **Test Results Approved**: QG-08 PASS for this build version | DEP-02 | QG-08 record + Test Summary | Critical |
| MC-09-03 | **Deployment Design Approved**: Design Review PASS + Human Approval | DEP-03 | Design Review record | Critical |
| MC-09-04 | **Infrastructure Ready**: Target env (ECS Fargate, RDS, ALB, CloudFront, S3) provisioned, healthy | DEP-04 | IaC plan/apply output + health checks | Critical |
| MC-09-05 | **Network/IAM Configured**: VPC, subnets, SG, IAM roles, policies per design | DEP-05 | IaC output + AWS console verification | Critical |
| MC-09-06 | **Secrets Management**: All secrets in AWS Secrets Manager; no plaintext in config | DEP-06 | Secrets audit + rotation policy | Critical |
| MC-09-07 | **Flyway Migration Ready**: Migrations versioned, ordered, tested on copy, rollback scripts | DEP-07 | Migration validation report | Critical |
| MC-09-08 | **Backup/Recovery Prepared**: RDS snapshot, point-in-time recovery tested, RPO/RTO documented | DEP-08 | Backup test report + RPO/RTO doc | Critical |
| MC-09-09 | **Abort/Rollback Plan**: Automated rollback, manual steps, decision criteria, owner | DEP-09 | Runbook §Rollback + drill report | Critical |
| MC-09-10 | **Health Checks Defined**: Liveness, readiness, startup probes per service | DEP-10 | Probe configs + test results | Critical |
| MC-09-11 | **Observability Ready**: CloudWatch logs, metrics, alarms, dashboards, X-Ray tracing | DEP-11 | Observability stack deployed + tested | Critical |
| MC-09-12 | **Smoke Tests Ready**: Post-deploy smoke suite defined, automated, fast (<5 min) | DEP-12 | Smoke test scripts + dry run | Critical |
| MC-09-13 | **Cost Estimation Confirmed**: Monthly cost estimate reviewed, budget approved | DEP-13 | Cost report + finance approval | Major |
| MC-09-14 | **Permissions Confirmed**: Deployment executor has least-privilege CI/CD role | DEP-14 | IAM policy simulation | Major |
| MC-09-15 | **DNS/CDN Ready**: Route53, CloudFront, ACM certs configured, validated | DEP-15 | DNS/CDN validation | Major |
| MC-09-16 | **Data Migration Plan**: If schema/data migration, plan + validation + rollback | DEP-16 | Migration plan + test report | Major |
| MC-09-17 | **Compliance/Regulatory**: Data residency, encryption, audit logging per requirements | DEP-17 | Compliance checklist | Major |
| MC-09-18 | **Runbook Current**: Step-by-step execution, verification, troubleshooting, contacts | DEP-18 | Runbook review + tabletop exercise | Major |
| MC-09-19 | **Stakeholder Communication**: Release notes, schedule, impact, rollback comms plan | DEP-19 | Communication plan doc | Minor |
| MC-09-20 | **Review Complete**: AI Review using deployment-review-checklist.md with findings resolved | DEP-20 | AI Review report | Critical |
| MC-09-21 | **Version Control**: All deployment artifacts versioned, hashed | DEP-21 | Git commit + hashes | Minor |

---

## 6. Evidence Requirements

| Evidence | Format | Source |
|---|---|---|
| Artifact Manifest | JSON/YAML with versions, digests, signatures | `docs/deployment/manifest.yaml` |
| IaC Plan/Apply Output | Terraform/CloudFormation logs | CI/CD logs |
| Infrastructure Health Checks | AWS CLI / Console screenshots | `docs/deployment/health-checks.md` |
| Secrets Audit Report | Automated scan + manual review | `docs/deployment/secrets-audit.md` |
| Flyway Migration Validation | `flyway validate` + test DB migrate/rollback | CI logs |
| Backup/Recovery Test Report | RDS snapshot restore test + timing | `docs/deployment/backup-test.md` |
| Rollback Drill Report | Tabletop or automated drill results | `docs/deployment/rollback-drill.md` |
| Observability Stack Validation | CloudWatch alarm test, dashboard screenshots | `docs/deployment/observability.md` |
| Smoke Test Dry Run | Execution logs + results | `docs/deployment/smoke-dry-run.md` |
| Cost Report | AWS Pricing Calculator + finance sign-off | `docs/deployment/cost-report.md` |
| IAM Policy Simulation | `aws iam simulate-principal-policy` output | `docs/deployment/iam-sim.md` |
| DNS/CDN Validation | `dig`, SSL Labs, CloudFront distribution status | `docs/deployment/dns-cdn.md` |
| AI Review Report | Per review-report-template.md | `ai/reviews/review-deployment-*.md` |
| Checklist Evaluation | Each DEP-XX criterion: PASS/FAIL/N/A + evidence | Deployment Review Checklist |
| Runbook | Markdown with all sections | `docs/deployment/runbook.md` |

---

## 7. Blocking Conditions

| Condition | Decision |
|---|---|
| Build artifacts mismatch (MC-09-01 FAIL) | FAIL |
| Test Results not approved (MC-09-02 FAIL) | FAIL |
| Deployment Design not approved (MC-09-03 FAIL) | FAIL |
| Infrastructure not ready (MC-09-04 FAIL) | FAIL |
| Secrets in plaintext (MC-09-06 FAIL) | FAIL |
| Migration not validated (MC-09-07 FAIL) | FAIL |
| No rollback plan (MC-09-09 FAIL) | FAIL |
| No health checks (MC-09-10 FAIL) | FAIL |
| Observability not ready (MC-09-11 FAIL) | FAIL |
| Smoke tests not ready (MC-09-12 FAIL) | FAIL |
| Upstream QG-06 or QG-08 not PASS | BLOCKED |
| Deployment Design Review not PASS | BLOCKED |
| AI Review not completed or not PASS | FAIL |
| Human Approval not obtained | FAIL |

---

## 8. Decision Rules

| Decision | Conditions |
|---|---|
| **PASS** | All Critical criteria PASS + All Major criteria PASS or accepted Minor + AI Review PASS + Human Approval |
| **FAIL** | Any Critical FAIL OR Any Major FAIL (not accepted) OR AI Review FAIL |
| **BLOCKED** | Upstream not PASS OR Required inputs missing |

> **Important**: Deployment Design Approval ≠ Deployment Execution Authorization. Design PASS only enables readiness assessment. Actual deployment requires QG-10 Release Gate.

---

## 9. Exception Handling

| Exception | Handling |
|---|---|
| Non-critical infra component degraded | Document, assess risk; gate PASS if mitigation in runbook |
| Cost slightly over estimate | Finance re-approval; gate PASS if approved |
| Minor runbook gap | Update runbook; gate PASS if execution not blocked |
| Compliance exception | Document with legal/security sign-off; gate PASS if accepted |

---

## 10. Human Approval

| Requirement | Detail |
|---|---|
| Approver | Release Manager + Architecture Lead + Security Lead + Ops Lead |
| Scope | Specific deployment (environment + build version + migration version) |
| Record | Approver, timestamp, build version, migration version, review link, decision, accepted Minors |
| Without Approval | Gate = FAIL, Deployment Execution cannot start |

---

## 11. Exit Conditions

| ID | Condition |
|---|---|
| EX-09-01 | Gate Decision = PASS recorded |
| EX-09-02 | Human Approval recorded |
| EX-09-03 | AI Review Report archived |
| EX-09-04 | Release Gate (QG-10) Entry Conditions satisfiable |
| EX-09-05 | Deployment Go/No-Go decision point ready |

---

## 12. Next Phase Authorization

**QG-09 PASS → Authorizes Phase 10: Deployment Execution** (Release Gate QG-10)

---

## 13. Traceability

| Maps To | IDs |
|---|---|
| Rules | GLOBAL-SEC-01 to GLOBAL-SEC-15, GLOBAL-DB-01 to GLOBAL-DB-12, GLOBAL-CHANGE-01 to GLOBAL-CHANGE-10 |
| Skills | create-deployment-design, review-deployment-design |
| Prompts | deployment-design-prompt, deployment-review-prompt |
| Checklists | deployment-review-checklist.md (DEP-01 to DEP-55) |
| Templates | deployment-design-template.md |
| Quality Gates | QG-06, QG-08 (upstream), QG-10 (downstream) |
| Context | deployment-rules.md (if exists), security-rules.md, database-rules.md |

---

## 14. Review Record

| Field | Value |
|---|---|
| Gate ID | QG-09 |
| Deployment Target | |
| Build Version | |
| Migration Version | |
| Review Date | |
| AI Reviewer | |
| AI Review Decision | PASS / FAIL |
| Human Approver | |
| Human Decision | Approve / Request Changes / Reject |
| Human Decision Date | |
| Gate Decision | PASS / FAIL / BLOCKED |
| Accepted Minors | |

---

## 15. Version History

| Version | Date | Author | Changes |
|---|---|---|---|
| 1.0 | 2026-12-07 | AI Assistant | Initial creation per approved Quality Gate Creation Plan |

---

## 16. Approval

| Role | Name | Decision | Date |
|---|---|---|---|
| Release Manager | | Pending | |
| Architecture Lead | | Pending | |
| Security Lead | | Pending | |
| Ops Lead | | Pending | |