# Template Review Plan — HRM SDLC Templates (14 files)

**Review ID:** REVIEW-TEMPLATE-v1.0  
**Version:** 1.0  
**Status:** Draft — Pending Human Approval Gate 1  
**Owner:** AI Independent Reviewer  
**Date:** 2026-12-06 UTC+7  

---

## 1. Target Templates (14 files)

| # | Template File | Purpose | Version in Template | Phase |
|---|---------------|---------|---------------------|-------|
| 1 | `ai/templates/requirement-template.md` | Requirement specification | v2 — Pending Human Approval | Requirement |
| 2 | `ai/templates/qa-template.md` | Q&A log & resolution | v2 — Pending Human Approval | Q&A |
| 3 | `ai/templates/rd-template.md` | Requirements Definition (RD) | v2 — Pending Human Approval | RD |
| 4 | `ai/templates/bd-template.md` | Basic Design (BD) | v2 — Pending Human Approval | BD |
| 5 | `ai/templates/dd-template.md` | Detailed Design (DD) | v2 — Pending Human Approval | DD |
| 6 | `ai/templates/test-case-template.md` | Test Case & Execution | v2 — Pending Human Approval | Test |
| 7 | `ai/templates/change-request-template.md` | Change Request (CR) | v2 — Pending Human Approval | Change |
| 8 | `ai/templates/impact-analysis-template.md` | Impact Analysis (IA) | v2 — Pending Human Approval | Change |
| 9 | `ai/templates/deployment-design-template.md` | Deployment Design | v2 — Pending Human Approval | Deployment |
| 10 | `ai/templates/review-report-template.md` | AI Review Report | v2 — Pending Human Approval | All Gates |
| 11 | `ai/templates/traceability-matrix-template.md` | Bidirectional Traceability | v2 — Pending Human Approval | All Phases |
| 12 | `ai/templates/openapi-template.md` | OpenAPI 3.0.3 Spec | v1 — Pending Human Approval | DD |
| 13 | `ai/templates/migration-template.md` | Flyway Migration SQL | v1 — Pending Human Approval | DD |
| 14 | `ai/templates/coding-standard-template.md` | Coding Standards (Backend/Frontend/DB/API) | v1 — Pending Human Approval | Code |

**Total:** 14 templates across 8 SDLC phases

---

## 2. Reference Sources for Review

| Source | Version/Status | Location | Role in Review |
|--------|----------------|----------|----------------|
| **HRM Project Context (14 files)** | v1.0 **Approved** | `ai/context/` | Baseline for business rules, architecture, tech stack, domain scope, glossary, decisions, status |
| **Template Review Creation Prompt** | Current task | User message (Message 5 in conversation) | Defines 75 criteria, 9 groups, pilot login validation, evidence requirements |
| **Approved D01 Artifacts** | Approved | `docs/requirements/d01-auth-requirement.md`, `docs/qa/d01-auth-qa.md`, `docs/rd/d01-auth-rd.md`, `docs/design/permission-matrix-d01.md` | Pilot login validation source; traceability anchor |
| **SDLC Rules** | v1.0 (implied) | `ai/rules/sdlc-rules.md` | Gate definitions, artifact lifecycle, approval rules |
| **Project Rules** | v1.0 (implied) | `ai/rules/project-rules.md` | Core rules: no guessing, traceability, impact analysis, no auto-approve |
| **Requirement Rules** | v1.0 (implied) | `ai/rules/requirement-rules.md` | Requirement/QA/RD gate criteria |
| **Documentation Rules** | v1.0 (implied) | `ai/rules/documentation-rules.md` | Template structure, metadata, approval record standards |
| **Quality Gates** | v1.0 (implied) | `ai/quality-gates.md` | Gate definitions for Requirement, QA, RD, BD, DD, Code, Test, Deployment |
| **Requirement Review Checklist** | v1.0 (implied) | `ai/checklists/requirement-review-checklist.md` | Detailed criteria for Requirement/QA/RD |
| **BD Review Checklist** | v1.0 (implied) | `ai/checklists/bd-review-checklist.md` | Detailed criteria for BD |
| **Coding Rules** | v1.0 (implied) | `ai/rules/coding-rules.md` | Code standards referenced by coding-standard-template |
| **Security Rules** | v1.0 (implied) | `ai/rules/security-rules.md` | Auth, RBAC, data scope, secrets, crypto standards |
| **Database Rules** | v1.0 (implied) | `ai/rules/database-rules.md` | Flyway, schema, migration, compatibility rules |
| **Testing Rules** | v1.0 (implied) | `ai/rules/testing-rules.md` | Test pyramid, coverage, data rules |
| **Git Rules** | v1.0 (implied) | `ai/rules/git-rules.md` | Commit, branch, CI/CD rules |
| **Design Principles** | v1.0 (implied) | `ai/context/design-principles.md` | Architecture, DDD, modular monolith principles |
| **Basic Design Rules** | v1.0 (implied) | `ai/rules/basic-design-rules.md` | Function-driven BD rules (pending Human Approval per AGENTS.md) |

> **Note:** Rules marked "implied" are referenced by templates but not yet read in this review. They will be read during STEP 2 execution as needed per template.

---

## 3. Review Checklist Mapping (75 Criteria → 9 Groups)

The creation prompt defines 75 criteria across 9 groups. Mapping to templates:

| Group | Criteria Count | Applicable Templates | Key Focus |
|-------|----------------|---------------------|-----------|
| **G1: Structure & Metadata** | 8 | All 14 | Frontmatter completeness, version, status, related docs, owner, approval record table, template disclaimer, placeholder convention |
| **G2: SDLC Gate Alignment** | 9 | All 14 | Quality Gates references, gate-specific checklists, approval record format, AI Review vs Human Approval distinction, no auto-approve language |
| **G3: Traceability & Linkage** | 10 | All 14 | Traceability matrix sections, upstream/downstream IDs, bidirectional links, placeholder for Pending/Not created, N/A rationale |
| **G4: Business Rules & Constraints** | 8 | Requirement, QA, RD, BD, DD, Test Case | No guessing business rules, Q&A blocking, Confirmed/Proposal/Pending status, source references, constraint/assumption tracking |
| **G5: Technical Standards Compliance** | 10 | DD, OpenAPI, Migration, Coding Standard, Deployment Design | Tech stack alignment, naming conventions, security practices, database patterns, API contracts, error handling, observability |
| **G6: Quality Gate Checklists** | 8 | Requirement, QA, RD, BD, DD, Test Case, Deployment Design, Review Report | Embedded checklist references, severity definitions, coverage matrix, verification methods |
| **G7: Change & Impact Management** | 8 | Change Request, Impact Analysis, Traceability Matrix | 6-dimension impact matrix, option comparison, compatibility matrix, re-approval gates, rollback strategy |
| **G8: Deployment & Operations** | 7 | Deployment Design, Migration, Coding Standard (observability) | Environment specs, CI/CD pipeline, migration strategy, backup/recovery, health checks, readiness gates |
| **G9: Practical Usability (Pilot Login)** | 7 | Requirement, QA, RD, BD, DD, Test Case, OpenAPI | **Pilot validation** using D01 Login: can templates produce artifacts that satisfy D01 Login REQ/AC? |

**Total:** 75 criteria

---

## 4. Pilot Login Validation Method

**Source:** Approved D01 Login artifacts:
- `docs/requirements/d01-auth-requirement.md` — REQ-D01-01 (Login), REQ-D01-02 (Logout), REQ-D01-03 (Token Refresh - Out of Scope), AC-D01-01 to AC-D01-07
- `docs/qa/d01-auth-qa.md` — QA-D01-01 to QA-D01-23 (23 decisions including JWT HS256 30min, BCrypt cost=12, RBAC+Data Scope, brute-force, token_version invalidation)
- `docs/rd/d01-auth-rd.md` — UC-D01-01 (Login), UC-D01-02 (Logout), AC-D01-01 to AC-D01-07, NFR-D01-01 to NFR-D01-05
- `docs/design/permission-matrix-d01.md` — PERM-D01-AUTH §6 (Request Approve/Reject: Admin; Manager=Managed; Employee=Deny)

**Validation Approach (per template):**

| Template | Pilot Test | Success Criteria |
|----------|------------|------------------|
| **Requirement** | Can it capture REQ-D01-01/02, AC-D01-01..07, NFR-D01-01..05, actors (Admin/Manager/Employee), business rules (JWT, BCrypt, RBAC), Q&A refs? | All D01 Login requirement elements fit without distortion; placeholders for Pending/Q&A work |
| **QA** | Can it log QA-D01-01..23 with stable IDs, context, affected IDs, resolver, status, decision, evidence, impact on downstream? | All 23 Q&As fit; Open/Answered/Deferred tracking works; impact matrix covers RD/BD/DD/Test |
| **RD** | Can it express UC-D01-01/02, AC in Gherkin, NFR with metrics, logical data dict (Account, Session), API contracts (POST /api/auth/login), business rules (BR-D01-01..), dependencies? | All RD elements fit; Q&A blocking gate explicit; traceability matrix to Requirement/QA/BD works |
| **BD** | Can it design FN-D01-01 (Login), FN-D01-02 (Logout), screens (Login, Forgot Password), authz intent (PERM-D01-AUTH), API interactions, NFR response, logical ERD (Account, Session)? | Function-driven design works; screen/wireframe placeholders work; authorization intent references PERM/Q&A; no guessing permissions |
| **DD** | Can it detail DD-D01-01 (Login API), DD-D01-02 (Token validation), sequence diagram, state transitions (Account: ACTIVE/LOCKED), concurrency (brute-force counter), Flyway tables (accounts, sessions), security config (JWT, BCrypt, rate limit), test seams? | All DD elements fit; OpenAPI link placeholder works; traceability to BD/Code/Test works |
| **Test Case** | Can it write TC-D01-01 (valid login), TC-D01-02 (invalid password), TC-D01-03 (brute-force lock), TC-D01-04 (token expiry), TC-D01-05 (logout), TC-D01-06 (RBAC data scope), with synthetic data, negative/edge coverage, traceability to AC/DD? | All test types fit; coverage matrix maps AC→TC; synthetic data rules enforced; execution record structure works |
| **OpenAPI** | Can it specify POST /api/v1/auth/login, POST /api/v1/auth/logout, schemas (LoginRequest, LoginResponse, ProblemDetails), security (BearerAuth JWT), x-traceability to BD/DD/AC/NFR, synthetic examples? | Full OpenAPI 3.0.3 spec for Login fits; RFC 7807 errors; pagination N/A rationale; validation checklist passes |

**Pilot Execution:** During STEP 2, for each template, I will attempt to instantiate a minimal D01 Login artifact using the template and verify:
1. All required sections accept the D01 content without forcing invalid assumptions
2. Placeholders for Pending/Q&A/N/A work correctly
3. Traceability IDs can link to actual D01 approved artifact IDs
4. No template forces "guessing" of business rules (per project-rules.md)
5. Approval record table captures version/hash/scope/evidence correctly

---

## 5. Missing Evidence Report

| Evidence | Status | Action |
|----------|--------|--------|
| `ai/rules/sdlc-rules.md` | Not yet read | Will read in STEP 2 when reviewing gate alignment |
| `ai/rules/project-rules.md` | Not yet read | Will read in STEP 2 (core rules) |
| `ai/rules/requirement-rules.md` | Not yet read | Will read for Requirement/QA/RD templates |
| `ai/rules/documentation-rules.md` | Not yet read | Will read for all templates (metadata, structure) |
| `ai/quality-gates.md` | Not yet read | Will read for gate references in all templates |
| `ai/checklists/requirement-review-checklist.md` | Not yet read | Will read for Requirement/QA/RD/BD templates |
| `ai/checklists/bd-review-checklist.md` | Not yet read | Will read for BD template |
| `ai/rules/coding-rules.md` | Not yet read | Will read for Coding Standard template |
| `ai/rules/security-rules.md` | Not yet read | Will read for DD, OpenAPI, Migration, Deployment, Coding Standard |
| `ai/rules/database-rules.md` | Not yet read | Will read for Migration, DD, Coding Standard |
| `ai/rules/testing-rules.md` | Not yet read | Will read for Test Case, Coding Standard |
| `ai/rules/git-rules.md` | Not yet read | Will read for Deployment Design, Coding Standard |
| `ai/context/design-principles.md` | Not yet read | Will read for BD, DD, Coding Standard |
| `ai/rules/basic-design-rules.md` | Not yet read | Will read for BD template (noted as pending Human Approval) |
| `ai/rules/deployment-design-rules.md` | Not yet read | Will read for Deployment Design template |
| Approved D01 artifacts (4 files) | **Read & Available** | Will use for pilot validation in STEP 2 |

**Risk:** None — all references exist in repository. Reading is deferred to STEP 2 execution to maintain review independence (not pre-loading assumptions).

---

## 6. STEP 2 Execution Plan

| Phase | Activity | Output |
|-------|----------|--------|
| 2.1 | Read all reference rules/checklists listed in Section 5 | Loaded context |
| 2.2 | For each of 14 templates: evaluate against 75 criteria (9 groups) | Per-template findings |
| 2.3 | Execute Pilot Login validation for 7 key templates | Pilot results per template |
| 2.4 | Consolidate findings, assign severity (Critical/Major/Minor) per Quality Gates | Findings register |
| 2.5 | Produce Review Report (using review-report-template.md structure) | `docs/reviews/template-review-report.md` |

**Estimated STEP 2 Duration:** Single session (all templates read, criteria mapped, pilot executed)

---

## 7. Quality Gate for This Review

| Gate | Criteria |
|------|----------|
| **Template Review Gate** | All 75 criteria evaluated; Pilot Login validation completed for 7 templates; Findings documented with severity; No Critical findings unresolved; Human Approval on Review Report |

---

## 8. Human Approval Request — Gate 1

**Request:** APPROVE TEMPLATE REVIEW PLAN

**Scope:** This plan authorizes STEP 2 execution (independent review of 14 templates against 75 criteria + pilot login validation).

**What this approval does NOT grant:**
- Permission to modify templates (changes require separate CR + analyze-change-request skill)
- Permission to commit/push/merge any files
- Approval of any template content (templates remain "Pending Human Approval" per their frontmatter)

**Approval Record (to be filled on approval):**

| Decision | Approver | Timestamp + Timezone | Evidence / Scope |
|----------|----------|----------------------|------------------|
| Pending | — | Pending | — |

---

**Next Step:** Upon Human Approval ("APPROVE TEMPLATE REVIEW PLAN"), I will execute STEP 2 and produce the Review Report for Gate 2 (Human Approval on Review Report).