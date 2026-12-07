# Quality Gates — Index & Status

| Metadata | Value |
| --- | --- |
| Document ID | HRM-QUALITY-GATES-README |
| Version | 1.0 |
| Status | **Approved — Human Approved 2026-12-07** |
| Last Updated | 2026-12-07 |
| Related Documents | [Common Gate Policy](common-gate-policy.md), [Integration Mapping](integration-mapping.md) |
| Human Approval | minhquyen3031994 at 2026-12-07 UTC+7 (per Independent Review REVIEW-QUALITY-GATES-INDEPENDENT-2026-12-07) |

---

## 1. Document Structure Overview

| Category | Count | Files |
|---|---|---|
| **Common Policy** | 1 | `common-gate-policy.md` |
| **Phase Gates** | 12 | QG-00 through QG-11 (see table below) |
| **Index & Mapping** | 2 | `README.md`, `integration-mapping.md` |
| **Validation & Reports** | 2 | `scenario-validation-report.md`, `creation-report.md` |
| **Total** | **17** | All files in `ai/quality-gates/` |

---

## 2. Phase Gates (12 Gates: QG-00 through QG-11)

| Gate ID | Name | Phase Transition | Status | Document |
|---|---|---|---|---|
| QG-00 | Project Readiness | Phase 0 → Phase 1 | Draft | [project-readiness-gate.md](project-readiness-gate.md) |
| QG-01 | Requirement | Phase 1 → Phase 2 | Draft | [requirement-gate.md](requirement-gate.md) |
| QG-02 | Q&A | Phase 2 → Phase 3 | Draft | [qa-gate.md](qa-gate.md) |
| QG-03 | RD Approval | Phase 3 → Phase 4 | Draft | [rd-gate.md](rd-gate.md) |
| QG-04 | BD Approval | Phase 4 → Phase 5 | Draft | [bd-gate.md](bd-gate.md) |
| QG-05 | DD Approval | Phase 5 → Phase 6 | Draft | [dd-gate.md](dd-gate.md) |
| QG-06 | Code Approval | Phase 6 → Phase 7/8 | Draft | [code-gate.md](code-gate.md) |
| QG-07 | Test Case | Phase 7 → Phase 8 | Draft | [test-case-gate.md](test-case-gate.md) |
| QG-08 | Test Result | Phase 8 → Phase 9 | Draft | [test-result-gate.md](test-result-gate.md) |
| QG-09 | Deployment Readiness | Phase 9 → Phase 10 | Draft | [deployment-readiness-gate.md](deployment-readiness-gate.md) |
| QG-10 | Release Acceptance | Phase 10 → Phase 11 | Draft | [release-gate.md](release-gate.md) |
| QG-11 | Change Request | Cross-cutting (Gate A + Gate B) | Draft | [change-request-gate.md](change-request-gate.md) |

> **Note**: QG-11 comprises two sub-gates: **Gate A** (Before Change — authorizes change execution) and **Gate B** (After Change — authorizes new baseline acceptance). Both must PASS.

---

## 3. Common Policy

All gates inherit from **[Common Gate Policy](common-gate-policy.md)** which defines:
- Decision framework (PASS/FAIL/BLOCKED/N/A/NEED_HUMAN)
- Entry/Exit conditions common to all gates
- Evidence standards
- Human Approval requirements
- Exception handling
- Traceability requirements

---

## 3. Gate Dependency Graph

```
QG-00 (Project Readiness)
    │
    ▼
QG-01 (Requirement) ──► QG-02 (Q&A)
    │                       │
    ▼                       ▼
QG-03 (RD) ◄──────────────┘
    │
    ▼
QG-04 (BD)
    │
    ▼
QG-05 (DD)
    │
    ▼
QG-06 (Code) ◄──────────────────┐
    │                           │
    ├──► QG-07 (Test Case)      │
    │       │                   │
    │       ▼                   │
    │   QG-08 (Test Result) ────┘ (parallel: Code + Test Cases ready)
    │       │
    ▼       ▼
QG-09 (Deployment Readiness)
    │
    ▼
QG-10 (Release Acceptance)

QG-11 (Change Request) ──► Affects any gate above
    ├── Gate A: Before Change
    └── Gate B: After Change
```

---

## 4. Status Tracking

| Gate | Version | AI Review | Human Approval | Gate Decision | Last Updated |
|---|---|---|---|---|---|
| QG-00 | 1.0 | Pending | Pending | Pending | 2026-12-07 |
| QG-01 | 1.0 | Pending | Pending | Pending | 2026-12-07 |
| QG-02 | 1.0 | Pending | Pending | Pending | 2026-12-07 |
| QG-03 | 1.0 | Pending | Pending | Pending | 2026-12-07 |
| QG-04 | 1.0 | Pending | Pending | Pending | 2026-12-07 |
| QG-05 | 1.0 | Pending | Pending | Pending | 2026-12-07 |
| QG-06 | 1.0 | Pending | Pending | Pending | 2026-12-07 |
| QG-07 | 1.0 | Pending | Pending | Pending | 2026-12-07 |
| QG-08 | 1.0 | Pending | Pending | Pending | 2026-12-07 |
| QG-09 | 1.0 | Pending | Pending | Pending | 2026-12-07 |
| QG-10 | 1.0 | Pending | Pending | Pending | 2026-12-07 |
| QG-11 | 1.0 | Pending | Pending | Pending | 2026-12-07 |
| Common Policy | 1.0 | Pending | Pending | Pending | 2026-12-07 |

**Status Values**: Draft → In AI Review → AI Review PASS → Human Approval Pending → Human Approved → Gate PASS (when all conditions met)

---

## 5. Approval Authorities

| Gate | Required Approvers |
|---|---|
| QG-00 | Project Owner + Architecture Lead |
| QG-01 | Product Owner + Business Analyst Lead |
| QG-02 | Product Owner + Business Analyst Lead |
| QG-03 | Architecture Lead + Business Analyst Lead |
| QG-04 | Architecture Lead + Business Analyst Lead + Product Owner |
| QG-05 | Architecture Lead + Tech Lead (Backend) + Tech Lead (Frontend) |
| QG-06 | Tech Lead (Backend) + Tech Lead (Frontend) + Architecture Lead |
| QG-07 | QA Lead + Business Analyst Lead |
| QG-08 | QA Lead + Product Owner |
| QG-09 | Release Manager + Architecture Lead + Security Lead + Ops Lead |
| QG-10 | Release Manager + Product Owner + Architecture Lead |
| QG-11A | Architecture Lead + Product Owner + Security Lead + Tech Lead |
| QG-11B | Architecture Lead + Product Owner + Security Lead + Tech Lead + QA Lead |

---

## 6. Key Principles

1. **No Gate Skipping**: Each gate must PASS before downstream phase begins
2. **AI Review + Human Approval**: Both required for Gate PASS
3. **Evidence-Based**: Actual artifacts, logs, reports — not assertions
4. **Traceability**: Bidirectional links Requirement ↔ Design ↔ Code ↔ Test ↔ Deployment
5. **Change Control**: Any baseline change requires QG-11 (Gate A + Gate B)
6. **No Auto-Approval**: CI green, silence, templates ≠ Human Approval
7. **Blocking = Dependency**: BLOCKED means wait for upstream, not quality failure

---

## 7. Related Artifacts

| Category | Count | Location |
|---|---|---|
| Rules | 17 | `ai/rules/global/*.md`, `ai/rules/phases/*.md` |
| Templates | 14 | `ai/templates/*.md` |
| Prompts | 22 | `ai/prompts/*.md` |
| Checklists | 11 | `ai/checklists/*.md` |
| Context | 14 | `ai/context/*.md` |
| Skills | 15 | `.agents/skills/*/SKILL.md` |
| AI Reviews | 11+ | `ai/reviews/*.md` |

---

## 8. Version History

| Version | Date | Author | Changes |
|---|---|---|---|
| 1.0 | 2026-12-07 | AI Assistant | Initial creation per approved Quality Gate Creation Plan |

---

## 9. Approval

| Role | Name | Decision | Date |
|---|---|---|---|
| Project Owner | | Pending | |
| Architecture Lead | | Pending | |
| Quality Lead | | Pending | |