#!/bin/bash
# /opt/hrm/deploy.sh
set -euo pipefail

# === Config ===
COMPOSE_FILE="${COMPOSE_FILE:-compose.demo.yml}"
ENV_FILE="${ENV_FILE:-.env.runtime}"

# Verify .env.runtime exists and has IMAGE_TAG
if [[ ! -f "${ENV_FILE}" ]]; then
  echo "ERROR: ${ENV_FILE} not found. Create it first with secrets from Parameter Store."
  exit 1
fi

# Load IMAGE_TAG from .env.runtime (validated in secret creation)
source "${ENV_FILE}"
if [[ -z "${IMAGE_TAG:-}" ]]; then
  echo "ERROR: IMAGE_TAG not set in ${ENV_FILE}"
  exit 1
fi

echo "=== HRM Demo Deployment Started ==="
echo "Image Tag: ${IMAGE_TAG}"
echo "Compose File: ${COMPOSE_FILE}"

# === Authenticate to ECR (via EC2 IAM Role) ===
echo "Authenticating to ECR..."
aws ecr get-login-password --region ap-northeast-1 | \
  docker login --username AWS --password-stdin "${ECR_BACKEND_URI%/*}" >/dev/null 2>&1

# === Pull images ===
echo "Pulling images (tag: ${IMAGE_TAG})..."
docker compose --env-file "${ENV_FILE}" -f "${COMPOSE_FILE}" pull

# === Start DB first and wait for healthy ===
echo "Starting database..."
docker compose --env-file "${ENV_FILE}" -f "${COMPOSE_FILE}" up -d db

echo "Waiting for database to be healthy (max 60s)..."
for i in {1..12}; do
  DB_CID=$(docker compose --env-file "${ENV_FILE}" -f "${COMPOSE_FILE}" ps -q db 2>/dev/null || true)
  DB_STATUS=$(docker inspect -f '{{.State.Health.Status}}' "${DB_CID}" 2>/dev/null || echo "starting")
  echo "DB check $i/12: ${DB_STATUS}"
  if [[ "${DB_STATUS}" == "healthy" ]]; then
    echo "Database is healthy"
    break
  fi
  sleep 5
done

# Never rewrite migration history. Legacy V1 requires the approved demo-legacy path.
if [[ "${DB_STATUS}" != "healthy" ]]; then
  echo "ERROR: Database did not become healthy; deployment stopped."
  exit 1
fi
LEGACY_V1=$(docker exec "${DB_CID}" psql -U "${DB_USER}" -d "${DB_NAME}" -At -v ON_ERROR_STOP=1 \
  -c "SELECT count(*) FROM flyway_schema_history WHERE version = '1' AND script = 'V1__verify_migration_pipeline.sql';")
if [[ "${LEGACY_V1}" != "0" ]]; then
  # Resolve the actual backend profile; fail closed for incompatible migration paths.
  if ! docker compose --env-file "${ENV_FILE}" -f "${COMPOSE_FILE}" config --format json | \
    jq -e '.services.backend.environment.SPRING_PROFILES_ACTIVE == "demo-legacy"' >/dev/null; then
    echo "ERROR: Legacy Flyway V1 requires the approved demo-legacy backend profile."
    exit 1
  fi
  VALID_LEGACY_V1=$(docker exec "${DB_CID}" psql -U "${DB_USER}" -d "${DB_NAME}" -At -v ON_ERROR_STOP=1 \
    -c "SELECT count(*) FROM flyway_schema_history WHERE version = '1' AND script = 'V1__verify_migration_pipeline.sql' AND checksum = -1621213858 AND success = true;")
  if [[ "${LEGACY_V1}" != "1" || "${VALID_LEGACY_V1}" != "1" ]]; then
    echo "ERROR: Legacy Flyway V1 checksum/status mismatch; no repair performed."
    exit 1
  fi
  echo "Approved legacy V1 verified; demo-legacy Flyway validation remains required."
fi

# === Start backend and frontend ===
echo "Starting backend and frontend..."
docker compose --env-file "${ENV_FILE}" -f "${COMPOSE_FILE}" up -d backend frontend

# === Wait for health checks (dynamic container IDs) ===
echo "Waiting for health checks (max 180s)..."
HEALTHY=false
for i in {1..36}; do
  # Get container IDs dynamically
  DB_CID=$(docker compose --env-file "${ENV_FILE}" -f "${COMPOSE_FILE}" ps -q db 2>/dev/null || true)
  BE_CID=$(docker compose --env-file "${ENV_FILE}" -f "${COMPOSE_FILE}" ps -q backend 2>/dev/null || true)
  FE_CID=$(docker compose --env-file "${ENV_FILE}" -f "${COMPOSE_FILE}" ps -q frontend 2>/dev/null || true)

  DB_STATUS=$(docker inspect -f '{{.State.Health.Status}}' "${DB_CID}" 2>/dev/null || echo "starting")
  BE_STATUS=$(docker inspect -f '{{.State.Health.Status}}' "${BE_CID}" 2>/dev/null || echo "starting")
  FE_RUNNING=$(docker inspect -f '{{.State.Running}}' "${FE_CID}" 2>/dev/null || echo "false")

  echo "Check $i/36: DB=${DB_STATUS}, BE=${BE_STATUS}, FE=${FE_RUNNING}"

  if [[ "${DB_STATUS}" == "healthy" && "${BE_STATUS}" == "healthy" && "${FE_RUNNING}" == "true" ]]; then
    HEALTHY=true
    echo "=== All services healthy ==="
    break
  fi
  sleep 5
done

if [[ "${HEALTHY}" != "true" ]]; then
  echo "=== TIMEOUT: Services not healthy after 180s ==="
  echo "--- Container Status ---"
  docker compose --env-file "${ENV_FILE}" -f "${COMPOSE_FILE}" ps
  echo "Application logs withheld; inspect securely on host."
  exit 1
fi

# === Verify Health Endpoints Actually Work (not just container health) ===
echo "=== Verifying HTTP endpoints ==="

# Backend health endpoint must return 200 with JSON
BE_HEALTH=$(curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1/api/health || echo "000")
if [[ "${BE_HEALTH}" != "200" ]]; then
  echo "ERROR: Backend health endpoint returned ${BE_HEALTH}, expected 200"
  echo "Application logs withheld; inspect securely on host."
  exit 1
fi
echo "Backend /api/health: HTTP 200 OK"

# Frontend must return 200
FE_HTTP=$(curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1/ || echo "000")
if [[ "${FE_HTTP}" != "200" ]]; then
  echo "ERROR: Frontend returned ${FE_HTTP}, expected 200"
  exit 1
fi
echo "Frontend /: HTTP 200 OK"

# Verify reverse proxy works (backend accessible via frontend)
PROXY_TEST=$(curl -s http://127.0.0.1/api/health | grep -c '"status":"UP"' || echo "0")
if [[ "${PROXY_TEST}" != "1" ]]; then
  echo "WARNING: Reverse proxy test inconclusive (response: $(curl -s http://127.0.0.1/api/health))"
fi

# === Final verification ===
echo "=== Deployment Verification ==="
docker compose --env-file "${ENV_FILE}" -f "${COMPOSE_FILE}" ps

echo "=== Deployment Completed Successfully ==="