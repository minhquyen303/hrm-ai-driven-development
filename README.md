# HRM application skeleton

React + TypeScript + Vite frontend and Java 21 / Spring Boot 3.5.16 backend in a Modular Monolith monorepo. PostgreSQL is the persistent store. There are no HRM business endpoints, entities, JWT/login flows or AWS resources yet.

## Prerequisites

- Node.js 20.19+ on the 20.x line or a supported version >=22.12; npm. Versions are pinned in frontend/package.json and package-lock.json.
- JDK 21 with JAVA_HOME set for native backend development. Maven is downloaded by backend/mvnw or mvnw.cmd; no global Maven required.
- Docker Desktop with Linux containers and a working Docker Engine/Compose. On Windows enable WSL2/virtualization; installer may require administrator permission or reboot.
- Ports 5173, 8080 and 5432 free, or change the matching .env values.

## Initialize local environment

From repository root in PowerShell:

```powershell
./infra/local/Initialize-LocalEnvironment.ps1
```

This creates an ignored .env using .env.example and a cryptographically generated local password without printing it. Existing .env is never overwritten. Alternatively copy .env.example to .env and fill DB_PASSWORD yourself. Never commit .env or credentials.

Compose reads root .env. For native Maven processes, load variables into that terminal:

```powershell
. ./infra/local/Load-LocalEnvironment.ps1
```

Only named configuration values are parsed as text; the script does not execute .env content. Vite reads root .env for dev proxy configuration; only VITE_* variables are exposed by Vite to the browser, and this skeleton defines none containing secrets.

## Option A: all services in Docker

```powershell
docker compose config --quiet
docker compose up --build -d
docker compose ps
```

Open http://127.0.0.1:5173. After backend startup choose **Check again** if initial readiness was unavailable. The UI shows **Backend Connected** only for successful health responses with status UP.

```powershell
Invoke-RestMethod http://127.0.0.1:5173/api/health
```

Compose: PostgreSQL 17.12, backend Java21 and frontend static nginx. Frontend nginx proxies /api to backend:8080. Browser sees no Docker service hostname. Backend runtime is non-root. Compose publishes ports to loopback only.

## Option B: database in Docker, apps on the host

Start only PostgreSQL at repository root:

```powershell
docker compose up -d db
. ./infra/local/Load-LocalEnvironment.ps1
cd backend
./mvnw.cmd spring-boot:run
```

Use another terminal for frontend:

```powershell
cd frontend
npm ci
npm run dev
```

Open http://127.0.0.1:5173. Vite proxies /api to API_PROXY_TARGET from root .env (default http://127.0.0.1:8080). If BACKEND_PORT changes, update API_PROXY_TARGET too. On Unix use ./mvnw and export the variables from .env using your environment tooling; the provided helpers are for PowerShell.

## Build and test

Frontend:

```powershell
cd frontend
npm ci
npm run lint
npm test
npm run build
```

Backend unit tests and executable jar, no database needed for mocked HTTP/security tests:

```powershell
cd backend
./mvnw.cmd -B -ntp verify
```

Real PostgreSQL/Flyway integration test (dedicated local skeleton database only):

```powershell
# From root, database running
. ./infra/local/Load-LocalEnvironment.ps1
cd backend
./mvnw.cmd -B -ntp -Pintegration verify
```

The integration test requires that public contains only Flyway history; do not point it at an existing business database. It validates connectivity, Flyway version/history, absence of business tables and real application health/security. Integration tests are opt-in, never silently skipped after explicit activation.

Browser tests require real frontend + backend + database running:

```powershell
cd frontend
npx playwright install chromium
npm run test:e2e
```

Tests verify Connected through the real frontend proxy and Unavailable with an aborted request. Set E2E_BASE_URL if frontend uses another port. These commands do not deploy anything.

## Database lifecycle

Flyway migration backend/src/main/resources/db/migration/V1__verify_migration_pipeline.sql executes SELECT 1. Only flyway_schema_history is created; Hibernate uses validate, not schema auto-update. Both DB connection and Flyway must succeed during startup.

DB_NAME, DB_USER, DB_PASSWORD are required. DB_HOST/DB_PORT apply to native backend; Compose sets host db and port 5432 internally. Credentials and database creation settings initialize a fresh volume only; changing .env does not change credentials inside an existing database.

```powershell
docker compose stop
docker compose start
# Removes containers/network, preserves postgres_data:
docker compose down
```

Do not use docker compose down -v unless intentionally deleting local database contents. Named volume is hrm-local_postgres_data. Recreating the db container should retain Flyway history.

## Health and security

- Exact GET /api/health: 200 with status UP, or 503 with status DOWN when dependencies are unhealthy; no internal details.
- All other backend requests are denied (403), including /actuator/health, login paths and non-GET health requests. Spring Security and CSRF remain enabled; form/basic login are not exposed.
- No wildcard CORS is needed because both development and container frontend use a same-origin proxy.

## Layout and project process

frontend/src/modules and backend/src/main/java/com/hrm contain authentication, employee, organization, leave and workflow boundaries. backend/modules remains the original logical placeholder structure; it is not an extra set of Maven modules. Unit tests live with each app; browser tests in tests/e2e; real database test class in backend with its specification at tests/integration.

Read AGENTS.md, ai/context, ai/rules and ai/quality-gates.md before changes. Technical scope and verification cases: docs/requirements/skeleton-baseline.md, skeleton-traceability.md and tests/integration/skeleton-cases.md. Approval of this skeleton does not approve future business requirements or grant commit/push/merge/deploy permission.

## Troubleshooting

- Docker cannot connect: start Docker Desktop, verify Linux containers/WSL2 and docker info; a WSL installation problem must be fixed before Compose can run.
- Backend refuses startup: confirm DB is healthy and env loaded; do not bypass Flyway or disable Security to start it.
- UI unavailable: check /api/health, backend logs and proxy target, then Check again. A browser error is not proof of database failure.
- Maven wrapper fails: check JDK21, JAVA_HOME and access to Maven Central. The wrapper distribution is pinned with SHA256 verification.
- Port conflict: change root .env, keep API_PROXY_TARGET aligned, restart affected services.

## Full Compose verification after Windows setup

If WSL/Virtual Machine Platform was just enabled and Windows reports reboot required (installer exit 3010), reboot Windows yourself, then start Docker Desktop. No reboot is performed by the project scripts.

Once Docker Engine is ready, stop native backend/frontend processes using the same ports and run from root:

```powershell
./infra/local/Verify-Compose.ps1
```

This builds and starts all services, checks the real container frontend proxy, forbidden access, Flyway history and absence of business tables, then recreates only the database container and confirms the history survives. Containers remain running and the named volume is preserved. It does not run against or delete a production database. Run Playwright afterward for browser checks.
