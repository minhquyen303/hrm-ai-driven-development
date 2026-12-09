# Step 08 — Docker CI Execution Plan

**Project**: HRM — AI-Driven Development  
**Branch**: `chore/setup-ci`  
**Current HEAD**: `a5cfde8dc2e99589e3f2c868bb9155daa0dcc24f`  
**Date**: 2026-12-07  
**Status**: Phase A — Execution Plan (Awaiting Human Approval)

---

## 1. Docker Configuration Analysis

### 1.1 Existing Docker Files (Verified)

| File | Type | Status |
|------|------|--------|
| `frontend/Dockerfile` | Multi-stage (build + nginx) | ✅ EXISTS |
| `backend/Dockerfile` | Multi-stage (Maven build + JRE runtime) | ✅ EXISTS |
| `docker-compose.yml` | 3 services (db, backend, frontend) | ✅ EXISTS |
| `frontend/.dockerignore` | Excludes node_modules, dist, coverage, .env, logs | ✅ EXISTS |
| `backend/.dockerignore` | Excludes target, .env, .git, logs | ✅ EXISTS |

### 1.2 Frontend Dockerfile Analysis

```dockerfile
FROM node:22.22.0-alpine AS build          # Build stage
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci
COPY . .
RUN npm run build                          # Includes tsc -b + vite build

FROM nginxinc/nginx-unprivileged:1.28.0-alpine  # Runtime stage (non-root)
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /app/dist/ /usr/share/nginx/html/
EXPOSE 8080
```

- **Node.js**: 22.22.0 (LTS, different from CI Node 24 — acceptable for build)
- **Runtime**: nginx unprivileged (non-root user) — security compliant
- **Build**: `npm ci` → `npm run build` (includes TypeScript check)
- **Port**: 8080 (nginx listens on 8080)
- **Proxy**: `/api/` → `http://backend:8080` (via nginx.conf)

### 1.3 Backend Dockerfile Analysis

```dockerfile
FROM eclipse-temurin:21-jdk-jammy AS build   # Build stage
RUN apt-get update && apt-get install -y --no-install-recommends unzip && rm -rf /var/lib/apt/lists/*
WORKDIR /workspace
COPY .mvn/ .mvn/
COPY mvnw pom.xml ./
RUN chmod +x mvnw
COPY src/ src/
RUN ./mvnw -B -ntp verify                    # Full verify (no -Pintegration)

FROM eclipse-temurin:21-jre-jammy            # Runtime stage
WORKDIR /app
RUN groupadd --system hrm && useradd --system --gid hrm hrm
COPY --from=build --chown=hrm:hrm /workspace/target/hrm-backend-0.0.1-SNAPSHOT.jar app.jar
USER hrm
EXPOSE 8080
ENTRYPOINT ["java", "-jar", "/app/app.jar"]
```

- **Java**: 21 (Temurin) — matches CI
- **Build**: `./mvnw -B -ntp verify` (runs Surefire but NOT Failsafe integration tests — different from CI)
- **Runtime**: Non-root user `hrm` — security compliant
- **JAR**: Spring Boot fat JAR with all dependencies
- **Port**: 8080

### 1.4 Docker Compose Analysis

```yaml
name: hrm-local
services:
  db:
    image: postgres:17.12-bookworm
    environment:
      POSTGRES_DB: ${DB_NAME}
      POSTGRES_USER: ${DB_USER}
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    ports: ["127.0.0.1:${DB_PORT:-5432}:5432"]
    volumes: [postgres_data:/var/lib/postgresql/data]
    healthcheck: pg_isready (5s/5s/12)
  
  backend:
    build: {context: ./backend}
    environment:
      DB_HOST: db
      DB_PORT: 5432
      DB_NAME/USER/PASSWORD: ${...}
      BACKEND_PORT: 8080
    ports: ["127.0.0.1:${BACKEND_PORT:-8080}:8080"]
    depends_on: {db: {condition: service_healthy}}
  
  frontend:
    build: {context: ./frontend}
    ports: ["127.0.0.1:${FRONTEND_PORT:-5173}:8080"]
    depends_on: {backend: {condition: service_started}}
```

- **Network**: Default bridge (services communicate by name)
- **Volumes**: Named volume `postgres_data` for persistence
- **Ports**: Bound to 127.0.0.1 (not 0.0.0.0) — secure
- **Healthchecks**: PostgreSQL + implicit backend/frontend via depends_on

### 1.5 Local Verification Script

`infra/local/Verify-Compose.ps1` performs:
- `docker compose config --quiet` (syntax validation)
- `docker compose up --build -d` (build + start)
- Health check via frontend `/api/health` proxy
- Security test: `/api/employees` returns 403
- Flyway verification: exactly 1 migration (V1), no business tables
- Persistence test: DB recreation preserves volume and migration history
- All checks PASS per Step 02 baseline

---

## 2. Docker Build Strategy Selection

**Selected: Option A — Docker Compose Build**

**Rationale:**
- Docker Compose already defines exact build contexts and Dockerfiles for both services
- Local verification script (`Verify-Compose.ps1`) uses `docker compose up --build` and validates end-to-end
- Single command validates both images + integration
- No duplicate build logic needed
- Consistent with local development workflow

**Why NOT Option B (Individual Docker Build):**
- Would duplicate compose build logic
- No added value since compose already isolates build contexts

**Why NOT Option C (Docker Buildx):**
- No multi-platform requirement for Foundation
- No caching strategy approved yet
- Over-engineering for CI Foundation scope

---

## 3. Proposed Docker CI Job Design

### 3.1 Job Configuration

| Property | Value |
|----------|-------|
| Job ID | `docker` |
| Job Name | `Docker CI` |
| Runner | `ubuntu-latest` |
| Timeout | 20 minutes |
| Permissions | Inherit workflow `contents: read` |
| Working Directory | Repository root (for compose) |

### 3.2 Docker Job Steps

```yaml
docker:
  name: Docker CI
  runs-on: ubuntu-latest
  timeout-minutes: 20
  steps:
    - name: Checkout repository
      uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
      with:
        persist-credentials: false

    - name: Validate Docker Compose configuration
      run: docker compose config --quiet

    - name: Build Docker images (frontend + backend)
      run: docker compose build --no-cache

    - name: Verify built images
      run: |
        docker images hrm-local-frontend hrm-local-backend --format "table {{.Repository}}\t{{.Tag}}\t{{.ID}}\t{{.Size}}"
```

**Note**: `docker compose build --no-cache` ensures clean build from scratch (like clean checkout). No `--pull` to avoid unnecessary base image pulls.

### 3.3 Image Tags for Testing

- Frontend: `hrm-local-frontend:ci-test`
- Backend: `hrm-local-backend:ci-test`
- These are **test tags only** — not production tags

---

## 4. Smoke Test Strategy (Deferred for Foundation)

**Decision**: Smoke Test is **DEFERRED** for Docker CI Foundation.

**Rationale:**
- Step 07 Verification Report (FIND-006) explicitly defers Docker build validation to Step 08
- Current Docker Compose runs full integration locally via `Verify-Compose.ps1`
- Smoke test in CI would require:
  - Starting 3 containers (db, backend, frontend)
  - Waiting for health checks
  - Running HTTP checks
  - Cleanup
- This adds significant complexity and runtime for Foundation
- Full Smoke Test belongs in **Step 09 (Docker Compose CI)** or **Deployment Design**

**Deferred Item Record:**
| Finding ID | Severity | Issue | Target Step |
|------------|----------|-------|-------------|
| FIND-006 | MEDIUM | Backend CI: Docker build not validated | Step 08 (PARTIAL — Build only) |
| NEW-DOCKER-001 | MEDIUM | Docker Compose Smoke Test in CI | Step 09 / Deployment Design |

**Human Approval Required**: Confirm deferral of Smoke Test to future step.

---

## 5. Security Assessment

| Check | Status | Evidence |
|-------|--------|----------|
| Base images from trusted sources | ✅ PASS | node:alpine, nginxinc/nginx-unprivileged, eclipse-temurin, postgres — all official |
| Base image versions pinned | ✅ PASS | Specific tags: 22.22.0, 1.28.0, 21-jdk-jammy, 21-jre-jammy, 17.12-bookworm |
| .dockerignore excludes secrets | ✅ PASS | Both exclude `.env`, `.env.*`, `*.log`, `.git` |
| No COPY of credentials | ✅ PASS | Dockerfiles only copy source, config, build artifacts |
| No secrets in ARG/ENV | ✅ PASS | Dockerfiles use no ARG/ENV for secrets; compose uses `${VAR}` from .env |
| Non-root runtime users | ✅ PASS | nginx-unprivileged + backend `hrm` user |
| No privileged containers | ✅ PASS | Compose doesn't use `privileged: true` |
| No image push to registry | ✅ PASS | Build only, no `docker push` |
| No AWS credentials | ✅ PASS | Not used in workflow |

---

## 6. Action Table

| Action ID | Target File | Proposed Change | Reason | Risk | Validation |
|-----------|-------------|-----------------|--------|------|------------|
| A01 | `.github/workflows/ci.yml` | Add `docker` job after `backend` job | Implement Docker CI Foundation | LOW | YAML lint, actionlint, GitHub Actions run |
| A02 | (none) | No Dockerfile changes | Existing Dockerfiles validated locally | N/A | Local Verify-Compose.ps1 PASS |
| A03 | (none) | No .dockerignore changes | Current exclusions adequate | N/A | Local Verify-Compose.ps1 PASS |
| A04 | (none) | No docker-compose.yml changes | Current config validated locally | N/A | Local Verify-Compose.ps1 PASS |

---

## 7. Files to Stage (Exact)

| File | Change Type |
|------|-------------|
| `.github/workflows/ci.yml` | MODIFY (add docker job) |

**No other files modified.**

---

## 8. Mandatory Checks (Self-Check Phase)

| Check | Command / Method |
|-------|------------------|
| YAML syntax valid | `actionlint .github/workflows/ci.yml` (or online) |
| Workflow triggers unchanged | `git diff HEAD .github/workflows/ci.yml` |
| Frontend job unchanged | `git diff HEAD .github/workflows/ci.yml | grep -A 50 "frontend:"` |
| Backend job unchanged | `git diff HEAD .github/workflows/ci.yml | grep -A 50 "backend:"` |
| Docker job syntax | Manual review + GitHub Actions dry-run |
| Docker compose config valid | `docker compose config --quiet` (local) |
| Docker images build | `docker compose build` (local) |
| No secrets in workflow | Grep for `password`, `token`, `secret` in diff |
| Minimal permissions | Workflow-level `permissions: contents: read` inherited |

---

## 9. Local Validation Commands

```bash
# 1. Validate compose syntax
docker compose config --quiet

# 2. Build images (clean, no cache)
docker compose build --no-cache

# 3. Verify images exist
docker images hrm-local-frontend hrm-local-backend

# 4. Run full local verification (optional, comprehensive)
pwsh ./infra/local/Verify-Compose.ps1
```

---

## 10. GitHub Actions Validation Strategy

1. **Commit & Push** staged files to `chore/setup-ci`
2. **Trigger Workflow** via push (existing triggers: push to chore/setup-ci)
3. **Monitor** GitHub Actions run for:
   - `frontend` job: PASS (regression check)
   - `backend` job: PASS (regression check)
   - `docker` job: PASS (new)
4. **Verify** all three jobs complete successfully
5. **No merge to main** — stays on `chore/setup-ci` for Independent Review

---

## 11. Rollback Plan

| Scenario | Action |
|----------|--------|
| Docker job fails | Fix workflow YAML, re-push to same branch |
| Frontend/Backend regression | Revert `.github/workflows/ci.yml` to `a5cfde8` |
| Syntax error | Fix YAML, re-push |
| Local validation fails | Debug Dockerfiles/compose, fix, then update workflow |

**Rollback Command**: `git checkout a5cfde8 -- .github/workflows/ci.yml`

---

## 12. Blockers

| Blocker | Status | Resolution |
|---------|--------|------------|
| Step 07 not approved | ⚠️ PENDING | Requires Human Approval of Step 07 Final Verification |
| Smoke Test scope | 📋 DEFERRED | Requires Human confirmation to defer to Step 09 |

---

## 13. Proposed Commit Message

```
ci: add Docker CI job for image build validation

- Add docker job using docker compose build --no-cache
- Validate frontend and backend images build from clean checkout
- Reuse existing Dockerfiles and docker-compose.yml (no changes)
- Defer container smoke test to future step
- Maintains minimal permissions (contents: read)
```

---

## 14. Approval Request

**Requesting**: **APPROVE STEP 08 EXECUTION PLAN**

**Scope Confirmed**:
- ✅ Docker Build validation only (no Smoke Test in this step)
- ✅ Reuse existing Dockerfiles, .dockerignore, docker-compose.yml
- ✅ Option A: Docker Compose Build strategy
- ✅ Test image tags only (no registry push)
- ✅ No changes to Frontend/Backend CI jobs
- ✅ No production resources, no AWS, no CD

**Human Decision Required**: Approve / Request Changes / Block