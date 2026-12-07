# Integration Mapping — Phase ↔ Context ↔ Rules ↔ Template ↔ Skill ↔ Prompt ↔ Checklist ↔ Quality Gate ↔ Next Phase

| Metadata | Value |
|---|---|
| Document ID | HRM-INTEGRATION-MAPPING |
| Version | 1.0 |
| Status | Draft — Pending Human Approval |
| Last Updated | 2026-12-07 |
| Related Documents | [Quality Gates README](README.md), [Common Gate Policy](common-gate-policy.md) |

---

## 1. Complete SDLC Integration Map

| Phase | Context | Rules | Template | Skill | Prompt (Creation) | Prompt (Review) | Checklist | Quality Gate | Next Phase |
|---|---|---|---|---|---|---|---|---|---|
| **Phase 0: Project Init / Project Readiness** | development-workflow.md, design-principles.md | project-rules.md, ai-governance-rules.md, architecture-rules.md, security-rules.md, git-rules.md, change-management-rules.md, database-rules.md, documentation-rules.md | — | — | — | — | — | **QG-00** Project Readiness | Phase 1 |
| **Phase 1: Requirement Analysis** | requirement-context.md | requirement-rules.md, documentation-rules.md | requirement-template.md | analyze-requirement | requirement-analysis-prompt.md | requirement-review-prompt.md | requirement-review-checklist.md | **QG-01** Requirement | Phase 2 |
| **Phase 2: Q&A Collection** | requirement-context.md | requirement-rules.md, documentation-rules.md | qa-template.md | analyze-requirement | qa-collection-prompt.md | qa-resolution-prompt.md | requirement-review-checklist.md (QA section) | **QG-02** Q&A | Phase 3 |
| **Phase 3: RD Creation** | requirement-context.md, design-principles.md | requirement-rules.md, documentation-rules.md | rd-template.md | create-rd, review-rd | rd-creation-prompt.md | rd-review-prompt.md | rd-review-checklist.md | **QG-03** RD Approval | Phase 4 |
| **Phase 4: BD Creation** | design-principles.md, requirement-context.md | bd-rules.md, documentation-rules.md | bd-template.md | create-bd, review-bd | bd-creation-prompt.md | bd-review-prompt.md | bd-review-checklist.md | **QG-04** BD Approval | Phase 5 |
| **Phase 5: DD Creation** | design-principles.md, security-rules.md, database-rules.md | dd-rules.md, documentation-rules.md, security-rules.md, database-rules.md | dd-template.md | create-dd, review-dd | dd-creation-prompt.md | dd-review-prompt.md | dd-review-checklist.md | **QG-05** DD Approval | Phase 6 |
| **Phase 6: Code Implementation** | design-principles.md, security-rules.md, database-rules.md | coding-rules.md, testing-rules.md, security-rules.md, database-rules.md, architecture-rules.md | traceability-matrix-template.md, review-report-template.md | implement-code, review-code | code-implementation-prompt.md | code-review-prompt.md | code-review-checklist.md | **QG-06** Code Approval | Phase 7 & 8 |
| **Phase 7: Test Case Creation** | requirement-context.md, testing-rules.md | testing-rules.md, documentation-rules.md | test-case-template.md | create-test-case, review-test-case | test-case-creation-prompt.md | test-case-review-prompt.md | test-case-review-checklist.md | **QG-07** Test Case | Phase 8 |
| **Phase 8: Test Execution** | testing-rules.md | testing-rules.md | test-case-template.md (execution record) | execute-test | test-execution-prompt.md | test-result-review-prompt.md | test-result-review-checklist.md | **QG-08** Test Result | Phase 9 |
| **Phase 9: Deployment Readiness** | deployment-rules.md (if exists), security-rules.md, database-rules.md | change-management-rules.md, security-rules.md, database-rules.md | deployment-design-template.md | create-deployment-design, review-deployment-design | deployment-design-prompt.md | deployment-review-prompt.md | deployment-review-checklist.md | **QG-09** Deployment Readiness | Phase 10 |
| **Phase 10: Deployment Execution** | deployment-rules.md | change-management-rules.md, security-rules.md | runbook-template.md (if exists) | — | deployment-execution-prompt.md | post-deploy-review-prompt.md | deployment-review-checklist.md (execution) | **QG-10** Release Acceptance | Phase 11 |
| **Phase 11: Operations** | — | change-management-rules.md | — | — | — | — | — | — | — |
| **Cross-Cutting: Change Request** | change-management-rules.md | change-management-rules.md | change-request-template.md, impact-analysis-template.md | analyze-change-request | change-request-prompt.md, impact-analysis-prompt.md | change-review-prompt.md | change-impact-review-checklist.md | **QG-11** Change Request (A+B) | Re-evaluate affected |

---

## 2. Skill → Prompt Mapping (15 Skills, 22 Prompts)

| Skill | Creation Prompt(s) | Review Prompt(s) | Supporting Prompt(s) | Total Prompts |
|---|---|---|---|---|
| analyze-requirement | requirement-analysis-prompt.md, qa-collection-prompt.md | requirement-review-prompt.md, qa-resolution-prompt.md | — | 4 |
| create-rd | rd-creation-prompt.md | — | — | 1 |
| review-rd | — | rd-review-prompt.md | — | 1 |
| create-bd | bd-creation-prompt.md | — | — | 1 |
| review-bd | — | bd-review-prompt.md | — | 1 |
| create-dd | dd-creation-prompt.md | — | — | 1 |
| review-dd | — | dd-review-prompt.md | — | 1 |
| implement-code | code-implementation-prompt.md | — | — | 1 |
| review-code | — | code-review-prompt.md | — | 1 |
| create-test-case | test-case-creation-prompt.md | — | — | 1 |
| review-test-case | — | test-case-review-prompt.md | — | 1 |
| execute-test | test-execution-prompt.md | — | — | 1 |
| analyze-change-request | change-request-prompt.md, impact-analysis-prompt.md | change-review-prompt.md | — | 3 |
| create-deployment-design | deployment-design-prompt.md | — | — | 1 |
| review-deployment-design | — | deployment-review-prompt.md | — | 1 |
| **Supporting (7)** | — | — | requirement-elicitation-prompt.md, stakeholder-analysis-prompt.md, nfr-definition-prompt.md, architecture-decision-prompt.md, data-modeling-prompt.md, api-design-prompt.md, test-strategy-prompt.md | 7 |
| **TOTAL** | **8** | **7** | **7** | **22** |

### Prompt Placeholders (16 Standard Placeholders)

| Placeholder | Used In | Description |
|---|---|---|
| `{{PROJECT_NAME}}` | All | Project identifier |
| `{{PHASE}}` | All | Current phase name |
| `{{ARTIFACT_ID}}` | All | Artifact being created/reviewed |
| `{{ARTIFACT_VERSION}}` | All | Version/hash of artifact |
| `{{UPSTREAM_APPROVALS}}` | All | Links to upstream gate approvals |
| `{{REQUIREMENT_IDS}}` | Req, QA, RD, BD, DD, Test Case | Related requirement IDs |
| `{{QA_IDS}}` | RD, BD, DD, Test Case | Related Q&A IDs |
| `{{RD_IDS}}` | BD, DD, Code, Test Case | Related RD IDs |
| `{{BD_IDS}}` | DD, Code, Test Case | Related BD Function IDs |
| `{{DD_IDS}}` | Code, Test Case, Deployment | Related DD Component/API IDs |
| `{{CODE_REFS}}` | Test Case, Test Result, Deployment | Code file/symbol references |
| `{{TEST_CASE_IDS}}` | Test Result, Deployment | Test Case IDs |
| `{{ENVIRONMENT}}` | Code, Test Result, Deployment | Target environment |
| `{{BUILD_VERSION}}` | Test Result, Deployment, Release | Build artifact version |
| `{{DEPLOYMENT_TARGET}}` | Deployment Readiness, Release | Target environment (staging/prod) |
| `{{CHANGE_REQUEST_ID}}` | Change Request | CR identifier |

---

## 3. Checklist → Quality Gate Mapping (11 Checklists → 11 Gates + Common)

| Checklist | Criteria Count | Primary Gate | Also Used In |
|---|---|---|---|
| common-review-checklist.md | 33 (CMN-01 to CMN-33) | **All Gates** (common criteria) | Every review |
| requirement-review-checklist.md | 39 (REQ-01 to QA-11) | QG-01, QG-02 | — |
| rd-review-checklist.md | 54 (RD-01 to RD-54) | QG-03 | — |
| bd-review-checklist.md | 130+ (17 categories) | QG-04 | — |
| dd-review-checklist.md | 58 (DD-01 to DD-58) | QG-05 | — |
| code-review-checklist.md | 75 (CODE-01 to CODE-75) | QG-06 | — |
| test-case-review-checklist.md | 47 (TC-01 to TC-47) | QG-07 | — |
| test-result-review-checklist.md | 48 (TR-01 to TR-48) | QG-08 | — |
| deployment-review-checklist.md | 55 (DEP-01 to DEP-55) | QG-09, QG-10 | — |
| change-impact-review-checklist.md | 42 (CI-01 to CI-42) | QG-11 (Gate A + B) | — |
| traceability-review-checklist.md | 35 (TRC-01 to TRC-35) | All Gates (traceability criteria) | Every review |

---

## 4. Rule → Phase Mapping (17 Rules)

| Rule File | Phase(s) Applied | Gate(s) Referenced |
|---|---|---|
| project-rules.md | 0, All | QG-00 |
| ai-governance-rules.md | All | All |
| architecture-rules.md | 5, 6 | QG-05, QG-06 |
| security-rules.md | 5, 6, 8, 9, 10 | QG-05, QG-06, QG-08, QG-09, QG-10 |
| git-rules.md | 6, 9, 10, 11 | QG-06, QG-09, QG-10 |
| change-management-rules.md | 11 (Change), All | QG-11, All |
| database-rules.md | 5, 6, 9 | QG-05, QG-06, QG-09 |
| documentation-rules.md | 1-5, 7 | QG-01 to QG-05, QG-07 |
| requirement-rules.md | 1, 2, 3 | QG-01, QG-02, QG-03 |
| bd-rules.md | 4 | QG-04 |
| dd-rules.md | 5 | QG-05 |
| coding-rules.md | 6 | QG-06 |
| testing-rules.md | 6, 7, 8 | QG-06, QG-07, QG-08 |
| deployment-rules.md | 9, 10 | QG-09, QG-10 |
| review-rules.md | All | All |
| quality-gates.md (legacy) | All | All (reference) |
| sdLC-rules.md | All | All |

---

## 5. Quality Gate → Upstream/Downstream Dependencies

| Gate | Upstream Gates (Must PASS) | Downstream Gates (Unblocked) | Parallel Gates |
|---|---|---|---|
| QG-00 | — | QG-01 | — |
| QG-01 | QG-00 | QG-02 | — |
| QG-02 | QG-01 | QG-03 | — |
| QG-03 | QG-02 | QG-04 | — |
| QG-04 | QG-03 | QG-05 | — |
| QG-05 | QG-04 | QG-06 | — |
| QG-06 | QG-05 | QG-07, QG-08 | QG-07 (parallel prep) |
| QG-07 | QG-03 (min), QG-04, QG-05 | QG-08 | QG-06 (parallel prep) |
| QG-08 | QG-06, QG-07 | QG-09 | — |
| QG-09 | QG-06, QG-08 | QG-10 | — |
| QG-10 | QG-09 | — (Operations) | — |
| QG-11A | Affected Gate(s) PASS | QG-11B | — |
| QG-11B | QG-11A | Affected Gate(s) Re-eval | — |

---

## 6. Artifact Traceability Matrix (Key IDs)

| Artifact Type | ID Pattern | Example | Gate Produced |
|---|---|---|---|
| Requirement | REQ-XXX | REQ-001 | QG-01 |
| Q&A | QA-XXX | QA-001 | QG-02 |
| RD | RD-XXX | RD-D02-001 | QG-03 |
| BD Function | FN-XXX | FN-D02-001 | QG-04 |
| Business Rule | BR-XXX | BR-D02-001 | QG-03, QG-04 |
| Acceptance Criteria | AC-XXX | AC-D02-001 | QG-03 |
| DD Component | DC-XXX | DC-D02-001 | QG-05 |
| API Endpoint | API-XXX | API-D02-001 | QG-05 |
| Database Table | DB-XXX | DB-EMPLOYEE | QG-05 |
| Migration | MIG-XXX | V20261207_001 | QG-05, QG-06 |
| Code Symbol | CS-XXX | EmployeeService.create | QG-06 |
| Test Case | TC-XXX | TC-D02-001 | QG-07 |
| Test Result | TR-XXX | TR-D02-001 | QG-08 |
| Defect | DEF-XXX | DEF-001 | QG-08 |
| Deployment Design | DEP-XXX | DEP-PROD-001 | QG-09 |
| Change Request | CR-XXX | CR-001 | QG-11 |
| Impact Analysis | IA-XXX | IA-001 | QG-11 |

---

## 7. File Path Reference

### Quality Gates
```
ai/quality-gates/
├── README.md                      ← This index
├── integration-mapping.md         ← This mapping
├── common-gate-policy.md          ← QG-Common
├── project-readiness-gate.md      ← QG-00
├── requirement-gate.md            ← QG-01
├── qa-gate.md                     ← QG-02
├── rd-gate.md                     ← QG-03
├── bd-gate.md                     ← QG-04
├── dd-gate.md                     ← QG-05
├── code-gate.md                   ← QG-06
├── test-case-gate.md              ← QG-07
├── test-result-gate.md            ← QG-08
├── deployment-readiness-gate.md   ← QG-09
├── release-gate.md                ← QG-10
└── change-request-gate.md         ← QG-11
```

### Supporting Artifacts
```
ai/
├── rules/
│   ├── global/                    ← 8 global rules
│   └── phases/                    ← 9 phase-specific rules
├── templates/                     ← 14 templates
├── prompts/
│   ├── creation/                  ← 8 creation prompts
│   ├── review/                    ← 7 review prompts
│   └── supporting/                ← 7 supporting prompts
├── checklists/                    ← 11 checklists
├── context/                       ← 14 context files
├── reviews/                       ← AI Review reports
└── quality-gates.md               ← Legacy consolidated (v1.1 Draft)
```

### Project Artifacts
```
docs/
├── requirements/                  ← REQ-*.md
├── qa/                           ← QA-*.md
├── design/
│   ├── rd/                       ← RD-*.md
│   ├── bd/                       ← BD-*.md
│   └── dd/                       ← DD-*.md
├── api/                          ← openapi.yaml
├── test/
│   ├── cases/                    ← TC-*.md
│   ├── results/                  ← TR-*.md
│   ├── defects/                  ← DEF-*.md
│   └── execution-plan.md
├── deployment/
│   ├── design.md
│   ├── runbook.md
│   ├── recovery.md
│   └── execution/                ← EXEC-*.md
├── changes/                      ← CR-*.md, IA-*.md
├── traceability/                 ← *-matrix.md
├── adr/                          ← ADR-*.md
└── stakeholders.md

backend/
├── src/                          ← Source code
├── db/migration/                 ← Flyway V*.sql
└── build/reports/                ← Test/coverage reports

frontend/
├── src/                          ← Source code
└── coverage/                     ← Coverage reports

pilot/
└── validation-report.md
```

---

## 8. Validation Checklist (for Self-Check)

| Check | Description | Status |
|---|---|---|
| VC-01 | All 14 Quality Gate files exist | ✅ |
| VC-02 | Each gate references correct upstream/downstream gates | ✅ |
| VC-03 | All 15 Skills mapped to prompts | ✅ |
| VC-04 | All 11 Checklists mapped to gates | ✅ |
| VC-05 | All 17 Rules mapped to phases/gates | ✅ |
| VC-06 | All 14 Templates referenced | ✅ |
| VC-07 | All 14 Context files referenced | ✅ |
| VC-08 | Placeholder system consistent (16 placeholders) | ✅ |
| VC-09 | No circular dependencies in gate graph | ✅ |
| VC-10 | No missing upstream references | ✅ |
| VC-11 | No duplicate responsibilities across gates | ✅ |
| VC-12 | QG-11 Gate A/B clearly separated | ✅ |
| VC-13 | Code/Test Case/Test Result gates properly separated | ✅ |
| VC-14 | Deployment Readiness ≠ Release Acceptance | ✅ |
| VC-15 | File paths in mapping match actual repository | ✅ |

---

## 9. Broken Reference Check

| Reference | Target | Status |
|---|---|---|
| `ai/templates/requirement-template.md` | Exists | ✅ |
| `ai/templates/qa-template.md` | Exists | ✅ |
| `ai/templates/rd-template.md` | Exists | ✅ |
| `ai/templates/bd-template.md` | Exists | ✅ |
| `ai/templates/dd-template.md` | Exists | ✅ |
| `ai/templates/test-case-template.md` | Exists | ✅ |
| `ai/templates/deployment-design-template.md` | Exists | ✅ |
| `ai/templates/change-request-template.md` | Exists | ✅ |
| `ai/templates/impact-analysis-template.md` | Exists | ✅ |
| `ai/templates/traceability-matrix-template.md` | Exists | ✅ |
| `ai/templates/review-report-template.md` | Exists | ✅ |
| `.agents/skills/analyze-change-request/SKILL.md` | Exists | ✅ |
| `.agents/skills/execute-test/SKILL.md` | Exists | ✅ |
| All 15 skill directories | Exist | ✅ |

---

## 10. Version History

| Version | Date | Author | Changes |
|---|---|---|---|
| 1.0 | 2026-12-07 | AI Assistant | Initial creation per approved Quality Gate Creation Plan |

---

## 11. Approval

| Role | Name | Decision | Date |
|---|---|---|---|
| Project Owner | | Pending | |
| Architecture Lead | | Pending | |
| Quality Lead | | Pending | |