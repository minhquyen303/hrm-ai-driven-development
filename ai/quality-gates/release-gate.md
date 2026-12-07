# Release Acceptance Gate (QG-10)

| Metadata | Value |
| --- | --- |
| Document ID | HRM-QG-10-RELEASE |
| Version | 1.0 |
| Status | Draft — Pending Human Approval |
| Gate ID | QG-10 |
| Phase | Phase 10: Deployment Execution → Phase 11: Production Release / Operations |
| Related Documents | [Common Gate Policy](common-gate-policy.md), [Deployment Review Checklist](ai/checklists/deployment-review-checklist.md), [Change Management Rules](ai/rules/global/change-management-rules.md), [Security Rules](ai/rules/global/security-rules.md) |

---

## 1. Objective

Confirm that deployment has been executed successfully: correct artifact/version deployed, migrations applied, health/smoke checks passing, monitoring/logging operational, no critical issues, deployment evidence recorded — and Human confirms Release acceptance.

---

## 2. Scope

Applies to each production deployment execution. Must PASS to consider release complete and transition to operations.

---

## 3. Entry Conditions

| ID | Condition | Verification |
|---|---|---|
| EC-10-01 | QG-09 Deployment Readiness Gate = PASS | Check QG-09 record |
| EC-10-02 | Deployment execution instruction issued | Explicit scoped instruction with environment |
| EC-10-03 | Deployment executor authorized | CI/CD role + Human Go decision |
| EC-10-04 | Rollback plan confirmed ready | QG-09 MC-09-09 verified |

---

## 4. Required Inputs

| ID | Artifact | Status Required | Location |
|---|---|---|---|
| IN-10-01 | Deployment Execution Record | Generated during execution | `docs/deployment/execution/EXEC-*.md` |
| IN-10-02 | Health/Smoke Check Results | Generated | `docs/deployment/execution/health-*.md` |
| IN-10-03 | Migration Execution Logs | Generated | Flyway output + DB verification |
| IN-10-04 | Monitoring/Logging Verification | Generated | CloudWatch/X-Ray dashboards |
| IN-10-05 | Approved Deployment Design | Approved (QG-09 PASS) | `docs/deployment/design.md` |
| IN-10-06 | Approved Runbook | Current | `docs/deployment/runbook.md` |
| IN-10-07 | Deployment Review Checklist | Approved for AI Review | `ai/checklists/deployment-review-checklist.md` |
| IN-10-08 | Change Management Rules | Approved — In AI Review | `ai/rules/global/change-management-rules.md` |
| IN-10-09 | Security Rules | Approved — In AI Review | `ai/rules/global/security-rules.md` |

---

## 5. Mandatory Criteria

| ID | Criterion | Checklist Ref | Evidence | Severity |
|---|---|---|---|---|
| MC-10-01 | **Correct Artifact Deployed**: Version/digest matches QG-09 approved manifest | REL-01 | Deployment record + artifact verification | Critical |
| MC-10-02 | **Migration Success**: Flyway migrations applied without error; schema verified | REL-02 | Flyway logs + `flyway info` + schema diff | Critical |
| MC-10-03 | **Health Checks PASS**: All liveness/readiness/startup probes green | REL-03 | Health check logs + monitoring | Critical |
| MC-10-04 | **Smoke Tests PASS**: Post-deploy smoke suite executed and all PASS | REL-04 | Smoke test results | Critical |
| MC-10-05 | **Monitoring Operational**: CloudWatch logs, metrics, alarms, dashboards receiving data | REL-05 | Monitoring dashboards + alarm test | Critical |
| MC-10-06 | **Logging Operational**: Structured logs flowing, searchable, retention configured | REL-06 | Log group inspection + query test | Critical |
| MC-10-07 | **No Critical Issues**: Zero Critical severity incidents during/after deployment | REL-07 | Incident tracker: Critical = 0 | Critical |
| MC-10-08 | **Deployment Evidence Complete**: Commands, timestamps, outputs, verifications recorded | REL-08 | Execution record per runbook | Major |
| MC-10-09 | **Rollback Not Needed**: Or if rolled back, rollback evidence complete and verified | REL-09 | Rollback record (if applicable) | Major |
| MC-10-10 | **Performance Baseline**: Response times, error rates within expected range | REL-10 | APM / CloudWatch metrics | Major |
| MC-10-11 | **Security Posture**: WAF, TLS, headers, secrets rotation verified post-deploy | REL-11 | Security scan + config audit | Major |
| MC-10-12 | **Stakeholder Notification**: Release notes sent, status page updated, comms plan executed | REL-12 | Communication log | Minor |
| MC-10-13 | **Post-Deploy Review**: AI Review using deployment-review-checklist.md (execution section) | REL-13 | AI Review report | Critical |
| MC-10-14 | **Version Control**: Execution records, logs, evidence versioned, hashed | REL-14 | Git commit + hashes | Minor |

---

## 6. Evidence Requirements

| Evidence | Format | Source |
|---|---|---|
| Deployment Execution Record | Markdown per runbook: steps, commands, outputs, timestamps | `docs/deployment/execution/EXEC-*.md` |
| Health/Smoke Check Results | Tool output + summary | `docs/deployment/execution/health-*.md` |
| Flyway Migration Logs | `flyway migrate` output + `flyway info` | CI/CD logs |
| Monitoring Verification | Dashboard screenshots, alarm test results | `docs/deployment/execution/monitoring.md` |
| Logging Verification | Log Insights queries, sample logs | `docs/deployment/execution/logging.md` |
| Incident Tracker | Jira/GitHub Issues: Critical=0 | Issue tracker |
| Performance Metrics | CloudWatch/APM: p50/p95/p99 latency, error rate | `docs/deployment/execution/performance.md` |
| Security Verification | SSL Labs, security headers, WAF rules, secret audit | `docs/deployment/execution/security.md` |
| Communication Log | Slack/Email/StatusPage timestamps | `docs/deployment/execution/comms.md` |
| AI Review Report | Per review-report-template.md | `ai/reviews/review-release-*.md` |
| Checklist Evaluation | Each REL-XX criterion: PASS/FAIL/N/A + evidence | Deployment Review Checklist (execution items) |
| Rollback Record (if applicable) | Steps, timing, verification | `docs/deployment/execution/rollback-*.md` |

---

## 7. Blocking Conditions

| Condition | Decision |
|---|---|
| Artifact version mismatch (MC-10-01 FAIL) | FAIL |
| Migration failed (MC-10-02 FAIL) | FAIL |
| Health checks FAIL (MC-10-03 FAIL) | FAIL |
| Smoke tests FAIL (MC-10-04 FAIL) | FAIL |
| Monitoring not operational (MC-10-05 FAIL) | FAIL |
| Logging not operational (MC-10-06 FAIL) | FAIL |
| Critical incident open (MC-10-07 FAIL) | FAIL |
| Upstream QG-09 not PASS | BLOCKED |
| Deployment not executed per instruction | BLOCKED |
| AI Review not completed or not PASS | FAIL |
| Human Approval not obtained | FAIL |

---

## 8. Decision Rules

| Decision | Conditions |
|---|---|
| **PASS** | All Critical criteria PASS + All Major criteria PASS or accepted Minor + AI Review PASS + Human Approval |
| **FAIL** | Any Critical FAIL OR Any Major FAIL (not accepted) OR AI Review FAIL |
| **BLOCKED** | Upstream not PASS OR Deployment not executed |

---

## 9. Exception Handling

| Exception | Handling |
|---|---|
| Minor performance deviation | Document baseline; track in ops; gate PASS if not degrading |
| Non-critical alarm firing | Triage; if known/expected, document; gate PASS |
| Rollback executed | Gate FAIL for this deployment; new deployment cycle required |
| Smoke test flaky | Re-run; if consistently PASS, gate PASS; if not, FAIL |

---

## 10. Human Approval

| Requirement | Detail |
|---|---|
| Approver | Release Manager + Product Owner + Architecture Lead |
| Scope | Specific deployment execution (environment + build version + timestamp) |
| Record | Approver, timestamp, build version, execution record link, decision, accepted Minors |
| Without Approval | Gate = FAIL, Release not accepted |

> **Note**: This Human Approval is the **Release Acceptance** — distinct from Deployment Readiness Approval (QG-09).

---

## 11. Exit Conditions

| ID | Condition |
|---|---|
| EX-10-01 | Gate Decision = PASS recorded |
| EX-10-02 | Human Release Acceptance recorded |
| EX-10-03 | AI Review Report archived |
| EX-10-04 | Operations handoff complete (runbook, contacts, monitoring) |
| EX-10-05 | Release notes published |
| EX-10-06 | Traceability: Deployment Execution linked to Build, Test, Design |

---

## 12. Next Phase Authorization

**QG-10 PASS → Authorizes Phase 11: Production Release / Operations**  
Transition to: Incident Management, Change Management (normal), Capacity Planning, Continuous Monitoring

---

## 13. Traceability

| Maps To | IDs |
|---|---|
| Rules | GLOBAL-CHANGE-01 to GLOBAL-CHANGE-10, GLOBAL-SEC-01 to GLOBAL-SEC-15 |
| Skills | (execution - not a skill; create-deployment-design for design only) |
| Prompts | deployment-execution-prompt (if defined), post-deploy-review-prompt |
| Checklists | deployment-review-checklist.md (execution items DEP-01 to DEP-55) |
| Templates | deployment-design-template.md, runbook template |
| Quality Gates | QG-09 (upstream), QG-11 (change requests post-release) |
| Context | deployment-rules.md, change-management-rules.md |

---

## 14. Review Record

| Field | Value |
|---|---|
| Gate ID | QG-10 |
| Deployment Execution ID | |
| Build Version | |
| Migration Version | |
| Execution Timestamp | |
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
| Product Owner | | Pending | |
| Architecture Lead | | Pending | |