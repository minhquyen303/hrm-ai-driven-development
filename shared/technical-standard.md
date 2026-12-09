# HRM — Shared Technical Standard

| Metadata | Giá trị |
| --- | --- |
| Document ID | HRM-SHARED-TECH |
| Version | 1.0 |
| Status | **Approved — Baseline** |
| Source | `ai/rules/global/architecture-rules.md`, `ai/rules/global/security-rules.md`, `ai/rules/global/git-rules.md`, `ai/rules/global/database-rules.md`, `ai/rules/phases/coding-rules.md`, `ai/rules/phases/testing-rules.md`, `ai/rules/phases/deployment-rules.md`, `ai/context/tech-stack.md`, `AGENTS.md`, `.agents/skills/`, `CI-CD-FOUNDATION-REPORT.md` |
| Related Documents | [Global Rules](global-rules.md), [Project Context](project-context.md), [Document Standard](document-standard.md), [Review Standard](review-standard.md) |

---

## 1. Mục đích

File này là **entry point CORE** cho Technical Standard dùng chung. Tổng hợp 8 nhóm kỹ thuật từ các rule/source files Phase 0. **Chỉ liệt kê tham chiếu**, không duplicate nội dung chi tiết.

---

## 2. Kiến trúc hệ thống (Architecture)

| Nguồn | Rule/Section | Nội dung chính |
| --- | --- | --- |
| `../ai/rules/global/architecture-rules.md` | GLOBAL-ARCH-* | Modular Monolith (single deployable JAR + SPA), Monorepo, REST API, OpenAPI 3.0, PostgreSQL + Flyway, Spring Security + JWT + RBAC + Data Scope, Docker Compose local → AWS |
| `../ai/context/architecture.md` | Global Context | Module structure, communication patterns, authZ overview, deployment direction |

**Key decisions**: Modular Monolith, REST/JSON, OpenAPI 3.0 contract-first, PostgreSQL + Flyway migrations, JWT + RBAC + Data Scope authZ.

---

## 3. Frontend / Backend Stack (FE/BE Stack)

| Nguồn | Nội dung chính |
| --- | --- |
| `../ai/context/tech-stack.md §1` | **Confirmed Technology Stack** (see below for detailed table with versions & status) |
| `../ai/rules/global/architecture-rules.md` | GLOBAL-ARCH: single deployable JAR + SPA, Monorepo structure |

**Monorepo layout**: `backend/` (Spring Boot), `frontend/` (React+Vite), `shared/` (generated types), `infra/` (Docker, AWS), `docs/`, `ai/` (governance).

### 3.1 Confirmed Technology Stack (per `../ai/context/tech-stack.md v1.0 Approved`)

| Layer | Technology | Version | Status | Source Evidence |
|---|---|---|---|---|
| **Frontend Framework** | React | 19.3.1 | **Implemented** | `package.json`, `tech-stack.md §1, §2.2` |
| **Frontend Language** | TypeScript | 5.9.3 | **Implemented** | `package.json`, `tech-stack.md §1, §2.2` |
| **Build Tool (FE)** | Vite | 8.4.1 | **Implemented** | `package.json`, `tech-stack.md §1, §2.2` |
| **Routing** | React Router DOM | 7.18.7 | **Implemented** | `package.json`, `tech-stack.md §1, §2.2` |
| **UI Library** | Material UI (MUI) | (Approved, not yet added) | **Approved — Pending Install** | `tech-stack.md §1, §3` |
| **HTTP Client** | (To be selected) | — | **Pending Decision** | `tech-stack.md §1, §3, §4` |
| **State Management** | (To be selected) | — | **Pending Decision** | `tech-stack.md §1, §3, §4` |
| **Frontend Testing** | Vitest | 4.1.12 | **Implemented** | `package.json`, `tech-stack.md §1, §2.2` |
| **Frontend E2E** | Playwright | 1.65.2 | **Implemented** | `package.json`, `tech-stack.md §1, §2.2` |
| **Frontend Linting** | ESLint | 10.16.0 | **Implemented** | `package.json`, `tech-stack.md §1, §2.2` |
| **Frontend Types** | @types/react, @types/node | 19.3.3, 20.19.43 | **Implemented** | `package.json`, `tech-stack.md §1, §2.2` |
| **Backend Language** | Java | 21 (LTS) | **Implemented** | `pom.xml`, `tech-stack.md §1, §2.1` |
| **Backend Framework** | Spring Boot | 3.5.16 | **Implemented** | `pom.xml`, `tech-stack.md §1, §2.1` |
| **Build Tool (BE)** | Maven | 3.9.12 (Wrapper) | **Implemented** | `.mvn/wrapper/`, `tech-stack.md §1, §2.1` |
| **Web Layer** | Spring Web (spring-boot-starter-web) | 3.5.16 | **Implemented** | `pom.xml`, `tech-stack.md §1, §2.1` |
| **Data Access** | Spring Data JPA (spring-boot-starter-data-jpa) | 3.5.16 | **Implemented** | `pom.xml`, `tech-stack.md §1, §2.1` |
| **Security** | Spring Security (spring-boot-starter-security) | 3.5.16 | **Implemented** | `pom.xml`, `tech-stack.md §1, §2.1` |
| **Validation** | Spring Validation (spring-boot-starter-validation) | 3.5.16 | **Implemented** | `pom.xml`, `tech-stack.md §1, §2.1` |
| **Actuator** | Spring Boot Actuator | 3.5.16 | **Implemented** | `pom.xml`, `tech-stack.md §1, §2.1` |
| **Database Driver** | PostgreSQL JDBC | (Runtime, managed by Boot) | **Implemented** | `pom.xml`, `tech-stack.md §1, §2.1` |
| **Migration** | Flyway Core + Flyway Database PostgreSQL | (Managed by Boot) | **Implemented** | `pom.xml`, `tech-stack.md §1, §2.1` |
| **Backend Testing** | JUnit Jupiter + Mockito | (via spring-boot-starter-test) | **Implemented** | `pom.xml`, `tech-stack.md §1, §2.1` |
| **Database** | PostgreSQL | 17.12 (bookworm) | **Implemented (Compose)** | `docker-compose.yml`, `tech-stack.md §1, §2.3` |
| **Container Runtime** | Docker / Docker Compose | (Latest stable) | **Implemented** | `docker-compose.yml`, `tech-stack.md §1, §2.3` |
| **Backend Base Image** | eclipse-temurin:21-jdk-jammy / 21-jre-jammy | 21 | **Implemented** | `Dockerfile`, `tech-stack.md §1, §2.3` |
| **Frontend Base Image** | node:20 (build) → nginx:alpine (serve) | 20 / latest | **Implemented** | `Dockerfile`, `tech-stack.md §1, §2.3` |
| **Reverse Proxy** | nginx | (Alpine) | **Implemented** | `nginx.conf`, `tech-stack.md §1, §2.3` |
| **Version Control** | Git + GitHub | — | **Active** | `tech-stack.md §1` |
| **CI/CD** | GitHub Actions | — | **Approved — Pending Workflow** | `tech-stack.md §1, §3` |
| **Cloud Provider** | AWS | — | **Approved — Pending Design** | `tech-stack.md §1, §3` |
| **IaC** | CloudFormation | — | **Approved — Pending Templates** | `tech-stack.md §1, §3` |
| **AWS Services** | S3, CloudFront, ECR, ECS Fargate, RDS PostgreSQL, ALB, CloudWatch, Secrets Manager | — | **Approved — Pending Design** | `tech-stack.md §1, §3` |
| **API Specification** | OpenAPI 3.0 | 3.0.3 | **Approved — Health API only** | `docs/api/health.openapi.yaml`, `tech-stack.md §1, §2.3` |
| **Local Env Scripts** | PowerShell | 5.1+ | **Implemented** | `*.ps1`, `tech-stack.md §1, §2.3` |

> **Key Corrections from Independent Review**:
> - Spring Boot: **3.5.16** (not 3.2)
> - PostgreSQL: **17.12** (not 16)
> - React: **19.3.1** (not 18)
> - TypeScript: **5.9.3** (not 5)
> - Vite: **8.4.1** (version added)
> - React Router: **7.18.7** (version added)
> - Vitest: **4.1.12** (version added)
> - Playwright: **1.65.2** (version added)
> - Flyway: **Spring Boot-managed** (not standalone version)
> - MUI: **Approved — Pending Install** (not in Confirmed Stack as Implemented)
> - **Removed from Confirmed Stack**: TanStack Query, Tailwind CSS, Zod, MapStruct, Lombok, Testcontainers — no evidence in `tech-stack.md` Approved v1.0
> - HTTP Client, State Management, MUI Version: **Pending Decision** — not Approved/Implemented

---

## 4. Database (Database)

| Nguồn | Rule/Section | Nội dung chính |
| --- | --- | --- |
| `../ai/rules/global/database-rules.md` | GLOBAL-DB-* | Flyway migrations (versioned, repeatable, callback), naming convention (snake_case tables/columns, PK: `id`, FK: `{table}_id`), seeding synthetic data only, constraints (PK, FK, UK, NOT NULL, CHECK), indexes per query pattern, no business logic in DB |
| `../ai/context/tech-stack.md` | Database section | PostgreSQL 17.12 (bookworm), Flyway (Spring Boot-managed), HikariCP pool |

**Migration policy**: Versioned (`V{version}__{description}.sql`), repeatable (`R__{description}.sql`), baseline at project start. No manual schema changes.

---

## 5. API (API)

| Nguồn | Nội dung chính |
| --- | --- |
| `../ai/rules/global/architecture-rules.md` | REST API, OpenAPI 3.0 contract-first, JSON request/response |
| `../ai/rules/phases/dd-rules.md` | PHASE-DD-*: contract, validation, authZ, error, state, transaction, concurrency, schema precise & implementable |
| `../ai/templates/openapi-template.md` | OpenAPI template structure |
| `../ai/context/tech-stack.md` | OpenAPI Generator for Type/Java client |

**Conventions**: Resource-oriented URLs, plural nouns, HTTP verbs, standard status codes (200, 201, 400, 401, 403, 404, 409, 422, 500), RFC 7807 error format, pagination (cursor-based), idempotency keys for mutations.

---

## 6. Security (Security)

| Nguồn | Rule/Section | Nội dung chính |
| --- | --- | --- |
| `../ai/rules/global/security-rules.md` | GLOBAL-SEC-* | Secrets management (no hardcode, externalize to env/Secrets Manager), PII protection (synthetic data only, no real employee data), encryption (TLS 1.3 in transit, AES-256 at rest for sensitive fields), authZ (JWT + RBAC + Data Scope, Default Deny, enforcement at backend service), audit logging (auth events, data access, admin actions) |
| `../ai/rules/global/ai-governance-rules.md` | GLOBAL-AI-11 | No code/config/secret/data sent to external services without Human Approval |
| `../ai/rules/global/project-rules.md` | GLOBAL-PROJ-04 | Synthetic data only for all envs |

**Key rules**: No secrets in code/artifact. Externalize config. Default Deny authZ. Data Scope per function. Audit trail required.

---

## 7. Coding Convention (Coding Convention)

| Nguồn | Rule/Section | Nội dung chính |
| --- | --- | --- |
| `../ai/rules/phases/coding-rules.md` | PHASE-CODE-* | Matches DD/domain/stack/policy, Flyway valid, no secrets/real data, relevant checks have actual evidence |
| `../ai/rules/global/documentation-rules.md` | GLOBAL-DOC-* | Template usage, metadata, status labels, traceability, glossary compliance |
| `../ai/context/glossary.md` | Terminology | Business & technical terms for naming |
| `AGENTS.md` | Skill mapping | `implement-code`, `review-code` skills |

**Key conventions**: Spec-driven (code matches DD), package by feature, DTO for API, Entity for JPA, Service for business logic, Controller for HTTP, MapStruct for mapping, constructor injection, `@Valid` on DTOs, synthetic test data, no `System.out`, structured logging (SLF4J).

---

## 8. CI/CD (CI/CD)

| Nguồn | Nội dung chính |
| --- | --- |
| `CI-CD-FOUNDATION-REPORT.md` | Phase 0.5A: GitHub Actions workflows (ci.yml, build-push.yml, cd.yml), Docker build, Maven test, frontend lint/test, security scan (Trivy, OWASP), deploy to **AWS EC2 t3.small via SSM**, Docker Compose on EC2, ECR for images, Parameter Store for secrets |
| `../ai/rules/global/git-rules.md` | GLOBAL-GIT-*: branch strategy (main, feature/*, hotfix/*), PR required, conventional commits, merge via PR, CI gate before merge |
| `../ai/context/development-workflow.md` | SDLC gates: each phase requires AI Review + Human Approval |

**Pipeline**: Push feature branch → CI (build, test, lint, security scan) → PR → Code Review → Human Approval → Merge to main → Build & Push (OIDC to ECR, SHA-tagged) → CD Deploy (SSM to EC2, Docker Compose, marker deduplication) → Human Approval for production (deferred to Step 16+).

---

## 9. Testing (Testing)

| Nguồn | Rule/Section | Nội dung chính |
| --- | --- | --- |
| `../ai/rules/phases/testing-rules.md` | PHASE-TEST-* | Test cases from approved requirements/design, coverage targets, execution evidence, synthetic data |
| `../ai/rules/phases/coding-rules.md` | PHASE-CODE-* | Unit tests allowed in Code phase |
| `../ai/quality-gates.md` | test-case, test gates | Test Case gate → Test Execution gate |
| `../ai/checklists/test-case-review-checklist.md` | Test Case checklist | Expected results from upstream, setup/cleanup, synthetic data, normal/negative/boundary/authZ |
| `../ai/checklists/test-result-review-checklist.md` | Test Result checklist | Actual command/env/revision/exit code, never change expected results |

**Strategy**: Unit tests in Code phase (developer). Integration/E2E tests in Test phase (QA). Test Cases trace to RD AC. Coverage target per gate. Evidence-based PASS/FAIL.

---

## 10. Mapping: Technical Area → Source Files

| Technical Area | Primary Source | Secondary Sources |
| --- | --- | --- |
| Architecture | `../ai/rules/global/architecture-rules.md` | `../ai/context/architecture.md` |
| FE/BE Stack | `../ai/context/tech-stack.md` | `../ai/rules/global/architecture-rules.md` |
| Database | `../ai/rules/global/database-rules.md` | `../ai/context/tech-stack.md` |
| API | `../ai/rules/global/architecture-rules.md` | `../ai/rules/phases/dd-rules.md`, `../ai/templates/openapi-template.md` |
| Security | `../ai/rules/global/security-rules.md` | `../ai/rules/global/ai-governance-rules.md`, `../ai/rules/global/project-rules.md` |
| Coding Convention | `../ai/rules/phases/coding-rules.md` | `../ai/rules/global/documentation-rules.md`, `../ai/context/glossary.md` |
| CI/CD | `CI-CD-FOUNDATION-REPORT.md` | `../ai/rules/global/git-rules.md`, `../ai/context/development-workflow.md` |
| Testing | `../ai/rules/phases/testing-rules.md` | `../ai/quality-gates.md`, `../ai/checklists/*` |

---

## 11. Trạng thái nguồn tham chiếu

| Nguồn | Version | Status |
| --- | --- | --- |
| architecture-rules.md | 1.1 | **Approved — In AI Review** |
| security-rules.md | 1.1 | **Approved — In AI Review** |
| git-rules.md | 1.1 | **Approved — In AI Review** |
| database-rules.md | 1.0 | **Approved — In AI Review** |
| coding-rules.md | 1.0 | **Approved — In AI Review** |
| testing-rules.md | 1.0 | **Approved — In AI Review** |
| deployment-rules.md | 1.0 | **Approved — In AI Review** |
| review-rules.md | 1.3 | **Approved — In AI Review** |
| tech-stack.md | 1.0 | **Approved** |
| AGENTS.md | V1.0 | **Active** |
| CI-CD-FOUNDATION-REPORT.md | V1.0 | **Completed** |
| .agents/skills/* | (15 SKILL.md files) | **EXISTS — Pending Human Approval** |

### 11.1 Skills Inventory (Verified 2026-12-10)

| Skill Path | Name | Version in Frontmatter | Status |
|---|---|---|---|
| `.agents/skills/analyze-requirement/SKILL.md` | analyze-requirement | (none) | **EXISTS — Pending Human Approval** |
| `.agents/skills/create-rd/SKILL.md` | create-rd | (none) | **EXISTS — Pending Human Approval** |
| `.agents/skills/review-rd/SKILL.md` | review-rd | (none) | **EXISTS — Pending Human Approval** |
| `.agents/skills/create-bd/SKILL.md` | create-bd | (none) | **EXISTS — Pending Human Approval** |
| `.agents/skills/review-bd/SKILL.md` | review-bd | (none) | **EXISTS — Pending Human Approval** |
| `.agents/skills/create-dd/SKILL.md` | create-dd | (none) | **EXISTS — Pending Human Approval** |
| `.agents/skills/review-dd/SKILL.md` | review-dd | (none) | **EXISTS — Pending Human Approval** |
| `.agents/skills/create-test-case/SKILL.md` | create-test-case | (none) | **EXISTS — Pending Human Approval** |
| `.agents/skills/review-test-case/SKILL.md` | review-test-case | (none) | **EXISTS — Pending Human Approval** |
| `.agents/skills/execute-test/SKILL.md` | execute-test | (none) | **EXISTS — Pending Human Approval** |
| `.agents/skills/implement-code/SKILL.md` | implement-code | (none) | **EXISTS — Pending Human Approval** |
| `.agents/skills/review-code/SKILL.md` | review-code | (none) | **EXISTS — Pending Human Approval** |
| `.agents/skills/create-deployment-design/SKILL.md` | create-deployment-design | (none) | **EXISTS — Pending Human Approval** |
| `.agents/skills/review-deployment-design/SKILL.md` | review-deployment-design | (none) | **EXISTS — Pending Human Approval** |
| `.agents/skills/analyze-change-request/SKILL.md` | analyze-change-request | (none) | **EXISTS — Pending Human Approval** |

> **Verification Notes**:
> - **15 SKILL.md files confirmed** in `.agents/skills/` directory (direct children, no nested subdirectories)
> - Each file has YAML frontmatter with `name` and `description` fields
> - No `version` field in frontmatter; no explicit approval metadata
> - **Operational status UNVERIFIED**: file existence ≠ skill built/tested/approved
> - Per `tech-stack.md` classification: skills are not in Implemented/Approved/Pending Decision categories
> - Accurate status: **EXISTS — Pending Human Approval** (file exists, content present, but no Human Approval evidence for operational use)
> - Previous status "NOT IMPLEMENTED — DEFERRED" was incorrect — files exist and have content

---

## 12. Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
| --- | --- | --- | --- | --- |
| REVIEW-S2.4-TECH-STD-MF01-MF02 / 0.1 | **APPROVE S2.4** | Project Owner | 2026-12-10 Asia/Tokyo | Independent Re-review PASS — MF-01 & MF-02 fully resolved; Technology Stack matches tech-stack.md v1.0; Skills Inventory accurate (15 SKILL.md files verified) |