# Architecture — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | CTX-ARCHITECTURE |
| Version | 1.0 |
| Status | **Approved** |
| Source | Human-approved project charter (task §3.5); Skeleton baseline (SKEL-BASE-01 v1.0); BD-D01-AUTH v0.2 (Pending Review); Implementation plan approval |
| Related Documents | project-overview.md, business-context.md, tech-stack.md, decision-log.md, domains/d01-auth-context.md, docs/architecture/ (future ADRs) |

---

## 1. Architectural Style

| Aspect | Decision |
|---|---|
| **Overall Style** | Modular Monolith (single deployable JAR + SPA frontend) |
| **Repository** | Monorepo (frontend/, backend/, docs/, ai/, infra/, tests/, .github/) |
| **Domain Boundaries** | Backend modules aligned with business domains (D01–D05) |
| **Communication** | Frontend ↔ Backend: REST API (OpenAPI 3.0) |
| **Database** | Single PostgreSQL instance, shared across domains |
| **Migration** | Flyway (versioned, per-domain migration files) |
| **Authentication** | Spring Security + JWT (stateless, HS256) |
| **Authorization** | RBAC + Data Scope (backend enforcement) |
| **Local Runtime** | Docker Compose (PostgreSQL + Backend + Frontend nginx) |
| **Target Cloud** | AWS (ECS Fargate, RDS, ALB, CloudFront, S3, CloudWatch, ECR) |
| **IaC** | CloudFormation |

---

## 2. System Context Diagram

```mermaid
flowchart LR
  User[HRM User] --> FE[Frontend: React + TS + Vite]
  FE -->|HTTPS /api/*| BE[Backend: Spring Boot Modular Monolith]
  BE -->|JDBC| DB[(PostgreSQL)]
  BE -->|Logs/Metrics| CW[CloudWatch]
  FE -->|Static Assets| CF[CloudFront + S3]
  subgraph Local [Local Development]
    FE -.->|Vite Proxy /api| BE
    BE -.->|JDBC| DB
  end
  subgraph AWS [Target AWS Deployment]
    FE -->|HTTPS| CF
    CF -->|/api| ALB[ALB]
    ALB -->|HTTP| BE
    BE -->|JDBC| RDS[(RDS PostgreSQL)]
    BE -->|Logs| CW
    ECR[ECR] -.->|Image| BE
  end
```

---

## 3. Backend Module Structure

```
backend/
├── src/main/java/com/hrm/
│   ├── config/                 # Cross-cutting configuration (Security, OpenAPI, etc.)
│   ├── platform/               # Shared platform code (health, error handling, audit)
│   ├── authentication/         # D01 - Authentication & Authorization
│   ├── employee/               # D02 - Employee Management
│   ├── organization/           # D03 - Organization Management
│   ├── leave/                  # D04 - Leave Management
│   └── workflow/               # D05 - Workflow Management
├── src/main/resources/
│   ├── db/migration/           # Flyway migrations (V1__, V2__, ...)
│   │   ├── d01/
│   │   ├── d02/
│   │   ├── d03/
│   │   ├── d04/
│   │   └── d05/
│   └── application.yml         # Base config (env vars for secrets)
└── pom.xml                     # Single Maven project (not multi-module yet)
```

> **Current State**: `backend/modules/d01-auth` through `d05-workflow` exist as placeholder directories (`.gitkeep` only). Java packages `com.hrm.authentication` through `com.hrm.workflow` exist as `package-info.java`. No business entities, repositories, services, or controllers implemented yet.

### 3.1 Module Responsibilities

| Module | Domain | Responsibility | Owns Data |
|---|---|---|---|
| `authentication` | D01 | Account CRUD, login/logout, JWT issue/validate, permission evaluation, audit log, brute-force, token version | `accounts`, `auth_audit_log` (app log) |
| `employee` | D02 | Employee profile CRUD, lifecycle, account_id link, org unit membership | `employees`, `employee_history` |
| `organization` | D03 | Department hierarchy CRUD, position master, manager_employee_id assignment | `departments`, `positions` |
| `leave` | D04 | Leave type/master, balance, request CRUD + state transitions, calendar/holiday | `leave_types`, `leave_balances`, `leave_requests` |
| `workflow` | D05 | Workflow definition (steps, approver rules), execution engine, delegation | `workflow_definitions`, `workflow_instances`, `approval_tasks` |

### 3.2 Module Interaction Rules (Approved Principles)

| Rule | Description | Source |
|---|---|---|
| **Domain Ownership** | Each domain owns its business logic and data. Other modules access via published interfaces only. | BD-D01-AUTH v0.2 §9.1, architecture.md |
| **No Direct Repository Access** | Modules must not call another domain's repository or write to another domain's tables directly. | BD-D01-AUTH v0.2 §5 |
| **D01 as AuthZ Hub** | D01 provides permission evaluation; resource domains (D02–D05) supply scope data (e.g., "managed employees") via interface. | BD-D01-AUTH v0.2 §8, PERM-D01-AUTH §12 |
| **Cross-Domain Queries** | Interface/contract for cross-domain data (e.g., Manager scope) is a DD/ADR decision — not yet selected. | BD-D01-AUTH v0.2 §11, QA-D01-21/22 |
| **Shared Kernel** | Only technical utilities (error handling, logging, health) in `platform/`. No shared business models. | architecture.md §5 |

---

## 4. Frontend Structure

```
frontend/
├── src/
│   ├── app/                    # App shell, routing, providers
│   ├── pages/                  # Page components (route-level)
│   ├── modules/                # Domain-aligned feature modules
│   │   ├── authentication/     # Login, auth context, token management
│   │   ├── employee/           # Employee list, detail, form
│   │   ├── organization/       # Department tree, position list
│   │   ├── leave/              # Leave request, balance, calendar
│   │   └── workflow/           # Approval inbox, workflow admin
│   ├── shared/                 # Cross-cutting UI/components
│   │   ├── api/                # API client (axios/fetch), types, health
│   │   ├── components/         # Reusable MUI wrappers, layout
│   │   ├── hooks/              # Shared React hooks
│   │   └── utils/              # Formatters, validators
│   ├── styles.css              # Global styles, theme
│   └── main.tsx                # Entry point
├── nginx.conf                  # SPA fallback, /api proxy to backend
├── Dockerfile                  # Multi-stage: build → nginx static serve
└── package.json                # React 19.3.1, TS, Vite 8.4.1, Vitest, Playwright
```

> **Current State**: Module directories exist with `.gitkeep`. `HomePage.tsx`, `router.tsx`, `api/client.ts`, `api/health.ts` implemented. No domain feature code yet.

---

## 5. Communication Patterns

| Pattern | Usage | Detail |
|---|---|---|
| **REST API** | Frontend ↔ Backend | Resource-oriented, JSON, OpenAPI 3.0 spec at `docs/api/` |
| **Bearer Token** | AuthN/AuthZ | JWT in `Authorization: Bearer <token>` header |
| **Public Endpoints** | Unauthenticated | `POST /api/auth/login`, `GET /api/health` only |
| **Error Format** | All APIs | Standard problem detail (RFC 7807) — DD to define |
| **Pagination** | List endpoints | Cursor or offset/limit — DD to define |
| **Versioning** | API evolution | URL path versioning (`/api/v1/...`) — DD to define |
| **WebSocket / SSE** | Not in MVP | Real-time notifications — Phase 2+ |

---

## 6. Authentication & Authorization Overview

### 6.1 Authentication Flow

```mermaid
sequenceDiagram
  participant U as User
  participant FE as Frontend
  participant BE as Backend (D01)
  participant DB as PostgreSQL
  
  U->>FE: Enter email/password
  FE->>BE: POST /api/auth/login {email, password}
  BE->>DB: Find account by email (CI)
  DB-->>BE: Account (hash, role, status, lockout, token_version)
  BE->>BE: Verify BCrypt(cost=12)
  alt Success
    BE->>BE: Generate JWT (HS256, sub=accountId, role, token_version, exp=30min)
    BE->>DB: Update last_login_at, reset failed_login_count
    BE->>DB: Insert audit LOGIN_SUCCESS
    BE-->>FE: 200 {access_token, token_type: Bearer, expires_in: 1800}
    FE->>FE: Store token in memory (no localStorage/cookie)
  else Failure
    BE->>DB: Increment failed_login_count, check lockout
    BE->>DB: Insert audit LOGIN_FAILED
    BE-->>FE: 401/423
  end
```

### 6.2 Authorization Enforcement (Per Request)

```mermaid
flowchart TD
  A[Incoming Request] --> B{Public endpoint?}
  B -->|Yes: login/health| C[Allow]
  B -->|No| D[Extract JWT from Bearer header]
  D --> E{Valid signature + not expired?}
  E -->|No| F[401 Unauthorized]
  E -->|Yes| G[Extract accountId, role, token_version]
  G --> H{Account exists + ACTIVE + token_version matches?}
  H -->|No| F
  H -->|Yes| I[Check Permission Matrix: role × resource × action]
  I -->|Deny| J[403 Forbidden]
  I -->|Allow| K{Data Scope Check Required?}
  K -->|Yes| L[Query Resource Domain for Scope Data]
  L --> M{Request Target within Scope?}
  M -->|No| J
  M -->|Yes| N[Proceed to Controller]
  K -->|No| N
```

### 6.3 Key AuthZ Decisions (Approved)

| Decision | Value | Source |
|---|---|---|
| **RBAC Roles** | ADMIN, MANAGER, EMPLOYEE (single per account) | QA-D01-09, REQ-D01-17 |
| **Permission Matrix** | Resource × Action × Role (ALLOW/DENY/SCOPED) | PERM-D01-AUTH v0.1 |
| **Data Scope** | Admin=All, Manager=Managed, Employee=Self | QA-D01-16, REQ-D01-24 |
| **Enforcement Layer** | Backend (Service layer filters) | PERM-D01-AUTH §11 |
| **Token Revocation** | Client clear + token_version increment on disable; no blacklist | QA-D01-06, REQ-D01-14 |
| **Audit Events** | LOGIN_SUCCESS, LOGIN_FAILED, LOGOUT (app log, 30d) | QA-D01-05, REQ-D01-13 |

---

## 7. Database Design Principles

| Principle | Detail |
|---|---|
| **Single PostgreSQL** | All domains share one database instance |
| **Flyway Migrations** | Versioned, per-domain folders (`db/migration/d01/`, `d02/`, ...) |
| **Naming Convention** | `snake_case` tables/columns; `V{version}__{description}.sql` |
| **DDL Control** | `hibernate.ddl-auto=validate` (no auto-create/update) |
| **Domain-Owned Tables** | Each domain owns its tables; FK references allowed, cross-domain writes forbidden |
| **Soft Deletes** | Preferred for business entities (status column) — DD to confirm |
| **Audit** | Application logging (not DB tables) for auth events; business audit — DD to define |
| **Indexes** | Defined in DD; FK columns indexed by default |

### 7.1 Approved Logical Entities (D01)

| Entity | Owner | Key Attributes |
|---|---|---|
| `accounts` | D01 | id, email (CI unique), password_hash, role, status (ACTIVE/INACTIVE), created_at, updated_at, last_login_at, failed_login_count, failed_login_window_start, locked_until, token_version |
| `employees` | D02 | id, account_id (FK UNIQUE nullable), ... (D02 to define) |
| `departments` | D03 | id, parent_id (FK nullable), manager_employee_id (FK → employees), ... (D03 to define) |

> **No physical schema in Context** — DD will define tables, columns, types, constraints, indexes.

---

## 8. Deployment Architecture

### 8.1 Local (Docker Compose) — Implemented

| Service | Image | Ports | Healthcheck |
|---|---|---|---|
| `db` | `postgres:17.12-bookworm` | 127.0.0.1:5432 | `pg_isready` |
| `backend` | Multi-stage: `eclipse-temurin:21-jdk` → `eclipse-temurin:21-jre` | 127.0.0.1:8080 | Spring Boot Actuator `/actuator/health` (internal) |
| `frontend` | Multi-stage: `node:20` build → `nginx:alpine` | 127.0.0.1:5173 | nginx health |

- **Network**: Loopback only (127.0.0.1), no external exposure
- **Volumes**: Named volume `postgres_data` for DB persistence
- **Secrets**: `.env` file (gitignored), loaded by Compose; `Initialize-LocalEnvironment.ps1` generates cryptographically random DB password

### 8.2 AWS Target Architecture (Proposed — Pending Design Approval)

```mermaid
flowchart TB
  subgraph AWS [AWS Account / Region]
    CF[CloudFront] -->|Static Assets| S3[S3 Bucket]
    CF -->|/api/*| ALB[ALB]
    ALB -->|HTTP| ECS[ECS Fargate Service]
    ECS -->|JDBC| RDS[(RDS PostgreSQL Multi-AZ)]
    ECS -->|Logs/Metrics| CW[CloudWatch Logs/Metrics]
    ECR[ECR Repository] -.->|Image| ECS
    SM[Secrets Manager] -.->|DB Password, JWT Key| ECS
    CFN[CloudFormation Stack] -->|Manages| ALB & ECS & RDS & S3 & CW & SM & ECR
  end
  User[End User] -->|HTTPS| CF
```

| Component | Purpose | Key Decisions Pending |
|---|---|---|
| **CloudFront + S3** | Frontend static hosting (SPA) | Cache behavior, custom domain, WAF |
| **ALB** | Load balancing, TLS termination | Listener rules, target group healthcheck |
| **ECS Fargate** | Backend containers | Task definition, auto-scaling, capacity provider |
| **RDS PostgreSQL** | Managed database | Instance class, Multi-AZ, backup window, retention, parameter group |
| **CloudWatch** | Logs, metrics, alarms | Log groups, metric filters, dashboard, SNS alerts |
| **Secrets Manager** | JWT signing key, DB credentials | Rotation policy, cross-account access |
| **ECR** | Container image registry | Lifecycle policy, scan on push |
| **CloudFormation** | IaC | Stack structure, parameters, drift detection |

> **No AWS resources created yet**. Detailed design in `infra/cloudformation/` (currently `.gitkeep` only). Requires `create-deployment-design` skill and Human Approval before provisioning.

---

## 9. Security Architecture Summary

| Layer | Control |
|---|---|
| **Transport** | HTTPS enforced in production (ALB/CloudFront TLS); local HTTP allowed |
| **Authentication** | JWT HS256, 30min TTL, Bearer header, signing key ≥256-bit from env/Secrets Manager |
| **Authorization** | Backend RBAC + Data Scope (default deny), Spring Security filter chain |
| **Input Validation** | Bean Validation (JSR-380) on DTOs; DD to define rules |
| **CSRF** | Enabled (Spring Security default); stateless JWT makes it less relevant but kept |
| **CORS** | Configured allowlist (no wildcard); Vite proxy in dev, same-origin via CloudFront/ALB in prod |
| **CSP** | Restrictive policy (script-src 'self', style-src 'self', etc.) |
| **Headers** | Security headers via Spring Security / nginx (HSTS, X-Frame-Options, etc.) |
| **Secrets** | Never in Git, never in images; `.env` local, Secrets Manager AWS |
| **Audit** | Auth events to application log (30d); business audit — DD to define |

---

## 10. Observability

| Aspect | Local | AWS Target |
|---|---|---|
| **Logs** | Docker stdout/stderr | CloudWatch Logs (structured JSON) |
| **Metrics** | Actuator `/actuator/metrics` (internal) | CloudWatch Metrics + custom namespace |
| **Health** | `GET /api/health` (public, UP/DOWN) | ALB healthcheck + `/api/health` |
| **Tracing** | Not implemented | X-Ray or OpenTelemetry — Phase 2+ |
| **Alerting** | Manual | CloudWatch Alarms → SNS → Slack/Email |

---

## 11. Related Documents

- [Project Overview](project-overview.md) — Mục tiêu, phạm vi
- [Business Context](business-context.md) — Domain, business rule
- [Technology Stack](tech-stack.md) — Công nghệ áp dụng, version
- [Decision Log](decision-log.md) — Lịch sử quyết định kiến trúc
- [D01 Auth Context](domains/d01-auth-context.md) — Chi tiết AuthN/AuthZ
- [BD-D01-AUTH v0.2](../bd/d01-auth-bd.md) — D01 thiết kế chi tiết (Pending Review)
- [Skeleton Baseline](../requirements/skeleton-baseline.md) — Bản ghi triển khai baseline kỹ thuật