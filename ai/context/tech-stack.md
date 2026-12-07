# Technology Stack — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | CTX-TECH-STACK |
| Version | 1.0 |
| Status | **Approved** |
| Source | Human-approved project charter (task §3.5); Implemented skeleton (pom.xml, package.json, docker-compose.yml, Dockerfiles); Maven wrapper properties |
| Related Documents | project-overview.md, architecture.md, decision-log.md, backend/pom.xml, frontend/package.json, docker-compose.yml |

---

## 1. Confirmed Technology Stack

| Layer | Technology | Version (Actual/Confirmed) | Purpose | Status |
|---|---|---|---|---|
| **Frontend Framework** | React | 19.3.1 | SPA UI framework | **Implemented** |
| **Frontend Language** | TypeScript | 5.9.3 | Type-safe frontend development | **Implemented** |
| **Build Tool** | Vite | 8.4.1 | Fast dev server, optimized build | **Implemented** |
| **Routing** | React Router DOM | 7.18.7 | Client-side routing | **Implemented** |
| **UI Library** | Material UI (MUI) | (Approved, not yet added) | Component library, theming | **Approved — Pending Install** |
| **HTTP Client** | (To be selected) | — | API calls from frontend | **Pending Decision** |
| **State Management** | (To be selected) | — | Global/client state | **Pending Decision** |
| **Frontend Testing** | Vitest | 4.1.12 | Unit/component testing | **Implemented** |
| **Frontend E2E** | Playwright | 1.65.2 | Browser automation testing | **Implemented** |
| **Frontend Linting** | ESLint | 10.16.0 | Code quality | **Implemented** |
| **Frontend Types** | @types/react, @types/node | 19.3.3, 20.19.43 | Type definitions | **Implemented** |
| **Backend Language** | Java | 21 (LTS) | Backend development | **Implemented** |
| **Backend Framework** | Spring Boot | 3.5.16 | REST API, DI, auto-configuration | **Implemented** |
| **Build Tool** | Maven | 3.9.12 (Wrapper) | Dependency management, build | **Implemented** |
| **Web Layer** | Spring Web (spring-boot-starter-web) | 3.5.16 | REST controllers, JSON | **Implemented** |
| **Data Access** | Spring Data JPA (spring-boot-starter-data-jpa) | 3.5.16 | Repository abstraction, ORM | **Implemented** |
| **Security** | Spring Security (spring-boot-starter-security) | 3.5.16 | Authentication, authorization | **Implemented** |
| **Validation** | Spring Validation (spring-boot-starter-validation) | 3.5.16 | Bean Validation (JSR-380) | **Implemented** |
| **Actuator** | Spring Boot Actuator | 3.5.16 | Health, metrics, monitoring | **Implemented** |
| **Database Driver** | PostgreSQL JDBC | (Runtime, managed by Boot) | PostgreSQL connectivity | **Implemented** |
| **Migration** | Flyway Core + Flyway Database PostgreSQL | (Managed by Boot) | Versioned DB migrations | **Implemented** |
| **Backend Testing** | JUnit Jupiter + Mockito | (via spring-boot-starter-test) | Unit/integration testing | **Implemented** |
| **Database** | PostgreSQL | 17.12 (bookworm) | Persistent relational storage | **Implemented (Compose)** |
| **Container Runtime** | Docker / Docker Compose | (Latest stable) | Local container orchestration | **Implemented** |
| **Backend Base Image** | eclipse-temurin:21-jdk-jammy / 21-jre-jammy | 21 | Build & runtime images | **Implemented** |
| **Frontend Base Image** | node:20 (build) → nginx:alpine (serve) | 20 / latest | Build & static serve | **Implemented** |
| **Reverse Proxy** | nginx | (Alpine) | SPA fallback, /api proxy | **Implemented** |
| **Version Control** | Git + GitHub | — | Source control, collaboration | **Active** |
| **CI/CD** | GitHub Actions | — | Automated build, test, deploy | **Approved — Pending Workflow** |
| **Cloud Provider** | AWS | — | Production hosting | **Approved — Pending Design** |
| **IaC** | CloudFormation | — | Infrastructure as Code | **Approved — Pending Templates** |
| **AWS Services** | S3, CloudFront, ECR, ECS Fargate, RDS PostgreSQL, ALB, CloudWatch, Secrets Manager | — | Target deployment stack | **Approved — Pending Design** |
| **API Specification** | OpenAPI 3.0 | 3.0.3 | REST API contract | **Approved — Health API only** |
| **Local Env Scripts** | PowerShell | 5.1+ | .env init, load, verify | **Implemented** |

---

## 2. Version Details (From Repository)

### 2.1 Backend (pom.xml)

```xml
<parent>
  <groupId>org.springframework.boot</groupId>
  <artifactId>spring-boot-starter-parent</artifactId>
  <version>3.5.16</version>
</parent>
<properties>
  <java.version>21</java.version>
</properties>
<dependencies>
  <!-- Spring Boot Starters -->
  <dependency><groupId>org.springframework.boot</groupId><artifactId>spring-boot-starter-web</artifactId></dependency>
  <dependency><groupId>org.springframework.boot</groupId><artifactId>spring-boot-starter-data-jpa</artifactId></dependency>
  <dependency><groupId>org.springframework.boot</groupId><artifactId>spring-boot-starter-security</artifactId></dependency>
  <dependency><groupId>org.springframework.boot</groupId><artifactId>spring-boot-starter-validation</artifactId></dependency>
  <dependency><groupId>org.springframework.boot</groupId><artifactId>spring-boot-starter-actuator</artifactId></dependency>
  <!-- Database & Migration -->
  <dependency><groupId>org.postgresql</groupId><artifactId>postgresql</artifactId><scope>runtime</scope></dependency>
  <dependency><groupId>org.flywaydb</groupId><artifactId>flyway-core</artifactId></dependency>
  <dependency><groupId>org.flywaydb</groupId><artifactId>flyway-database-postgresql</artifactId></dependency>
  <!-- Test -->
  <dependency><groupId>org.springframework.boot</groupId><artifactId>spring-boot-starter-test</artifactId><scope>test</scope></dependency>
  <dependency><groupId>org.springframework.security</groupId><artifactId>spring-security-test</artifactId><scope>test</scope></dependency>
</dependencies>
```

**Maven Wrapper**: `apache-maven-3.9.12` (SHA-256 verified in `.mvn/wrapper/maven-wrapper.properties`)

### 2.2 Frontend (package.json)

```json
{
  "engines": { "node": "^20.19.0 || >=22.12.0" },
  "dependencies": {
    "react": "19.3.1",
    "react-dom": "19.3.1",
    "react-router-dom": "7.18.7"
  },
  "devDependencies": {
    "@vitejs/plugin-react": "6.3.1",
    "typescript": "5.9.3",
    "vite": "8.4.1",
    "vitest": "4.1.12",
    "@playwright/test": "1.65.2",
    "@testing-library/react": "16.3.3",
    "@testing-library/jest-dom": "6.9.1",
    "eslint": "10.16.0",
    "typescript-eslint": "8.74.0"
  }
}
```

### 2.3 Infrastructure

- **Docker Compose**: PostgreSQL 17.12-bookworm, backend (multi-stage), frontend (nginx)
- **Local Scripts**: PowerShell (`Initialize-LocalEnvironment.ps1`, `Load-LocalEnvironment.ps1`, `Verify-Compose.ps1`)
- **Health API**: OpenAPI 3.0.3 at `docs/api/health.openapi.yaml`

---

## 3. Implemented vs Approved vs Pending

| Category | Items |
|---|---|
| **Implemented (Code Exists)** | Spring Boot 3.5.16, Java 21, Maven Wrapper 3.9.12, React 19.3.1, TypeScript 5.9.3, Vite 8.4.1, React Router 7.18.7, Vitest 4.1.12, Playwright 1.65.2, PostgreSQL 17.12, Flyway, Spring Security (denyAll + health), Docker Compose, nginx, PowerShell env scripts |
| **Approved (Decision Made, Not Yet Coded)** | MUI (UI library), OpenAPI for business APIs, GitHub Actions CI/CD, CloudFormation IaC, AWS target services |
| **Pending Decision (Need Human Confirmation)** | HTTP client library (axios vs fetch vs ky), State management (Zustand vs Redux Toolkit vs Context), MUI version, Integration test framework details, Quality gate thresholds (coverage %), Exact PostgreSQL minor version pin for production, JWT signing key rotation strategy (AWS Secrets Manager auto-rotation?), CSP policy details, CORS allowlist values |

---

## 4. Undecided / To Be Confirmed

| Item | Context | Decision Needed By |
|---|---|---|
| **MUI Version** | @mui/material, @emotion/react, @emotion/styled | Before BD/DD for D02–D05 UI |
| **HTTP Client** | Frontend API layer (`src/shared/api/client.ts` currently minimal) | Before DD for D01 login integration |
| **State Management** | Auth token, user profile, UI state | Before DD for D01 frontend |
| **Integration Test Strategy** | Testcontainers? Separate test DB? | Before Test phase |
| **Code Coverage Thresholds** | Unit, integration, E2E | Before CI/CD pipeline design |
| **Production PostgreSQL Version** | Exact minor (e.g., 17.12 vs 17.latest) | Before AWS RDS design |
| **JWT Key Rotation** | Manual vs AWS Secrets Manager auto-rotation | Before DD for D01 / Deployment design |
| **CSP Policy** | Exact directives for frontend | Before DD for security config |
| **CORS Allowlist** | Exact origins (local, staging, prod) | Before DD for security config |
| **API Versioning Strategy** | URL path (/api/v1/) vs header vs media type | Before DD for OpenAPI |
| **Pagination Standard** | Cursor vs offset/limit; default page size | Before DD for list endpoints |
| **Error Response Format** | RFC 7807 Problem Details fields | Before DD for OpenAPI |
| **Date/Time Format** | ISO 8601 UTC? Timezone handling? | Before DD for APIs |
| **File Upload** | Multipart? S3 presigned? Max size? | When D02/D04 need attachments |

---

## 5. Dependency Management Principles

| Principle | Application |
|---|---|
| **Pin Versions** | All dependencies pinned in `pom.xml` / `package.json` + lockfiles (`package-lock.json`) |
| **Wrapper for Maven** | `mvnw`/`mvnw.cmd` with verified SHA-256; no global Maven required |
| **Node Version** | Declared in `package.json#engines`; enforced via `.nvmrc` or CI |
| **Compatibility Check** | Before adding/upgrading: verify Spring Boot ↔ library compatibility matrix |
| **No Transitive Surprises** | Prefer explicit dependencies; avoid unnecessary transitive pulls |
| **Security Scanning** | `mvnw dependency-check:check` / `npm audit` in CI (to be configured) |
| **License Compliance** | Check licenses of new dependencies (Apache-2.0, MIT, BSD preferred; GPL avoided) |

---

## 6. Related Documents

- [Project Overview](project-overview.md) — Mục tiêu, phạm vi
- [Architecture](architecture.md) — Cấu trúc kỹ thuật
- [Decision Log](decision-log.md) — Lịch sử quyết định áp dụng công nghệ
- [Project Status](project-status.md) — Trạng thái đã implement/chưa implement
- [Backend pom.xml](../backend/pom.xml) — Phụ thuộc chính xác
- [Frontend package.json](../frontend/package.json) — Phụ thuộc chính xác
- [Docker Compose](../docker-compose.yml) — Cấu hình local