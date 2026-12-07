# Skeleton verification cases

| Metadata | Value |
| --- | --- |
| Document ID | SKEL-TC-01 |
| Version | 1.0 |
| Status | Verification scope approved with skeleton plan v1; execution/results pending |
| Related Documents | ../../docs/requirements/skeleton-baseline.md; ../../docs/api/health.openapi.yaml; ../../ai/reviews/skeleton-v1-impact.md |

Expected results come from the user-approved implementation/verification plan, not observed code behavior. No employee data. Each case uses isolated local runtime; do not remove named volumes or change expected results to make tests pass.

| Case ID | Requirement / design | Preconditions | Steps | Expected result / cleanup |
| --- | --- | --- | --- | --- |
| SKEL-TC-FE | REQ-01 / DES-FE | Node compatible, npm dependencies | npm run lint; npm test; npm run build | All exit 0; React home and module boundaries exist |
| SKEL-TC-API | REQ-04 / DES-API | JUnit dependencies, mocked health provider | Run HealthControllerTest | GET health returns exactly UP/200 or DOWN/503; no internal details |
| SKEL-TC-SEC | REQ-05 / DES-SEC | MockMvc plus real filter chain | GET other paths, POST/HEAD/OPTIONS health | All denied 403; health GET allowed; CSRF kept enabled |
| SKEL-TC-BE | REQ-02 / DES-BE | Java21 and wrapper | mvnw verify | JUnit pass and executable jar packaged |
| SKEL-TC-DB | REQ-03 / DES-DB | PostgreSQL Compose healthy, local env loaded | mvnw -Pintegration verify | SELECT 1 succeeds; Flyway validation succeeds, version 1 exactly once |
| SKEL-TC-SCHEMA | REQ-03 / DES-DB | Same isolated skeleton database | Query public tables in PostgresHealthIT | Only flyway_schema_history, no HRM tables |
| SKEL-TC-E2E | REQ-04 / DES-API + DES-FE | Real backend/database, Vite or Compose frontend running | Playwright real /api/health then home | HTTP200 UP through frontend proxy; browser Backend Connected |
| SKEL-TC-UNAVAILABLE | REQ-04 / DES-FE | Browser loaded; synthetic network failure only | Abort health request; assert UI; Vitest retry | Backend Unavailable; retry can recover; no code/expected-result changes |
| SKEL-TC-VOLUME | REQ-03/06 / DES-DB + DES-LOCAL | Compose database initialized, record volume identity/history | Recreate only db service, query history; restart backend | Same named volume and one V1 entry; no down -v |
| SKEL-TC-DOCKER | REQ-06 / DES-LOCAL | Docker Engine ready, local .env set | docker compose config --quiet; build; up | All images build and real frontend proxy reaches backend |

REQ/DES abbreviations refer to SKEL-REQ-* / SKEL-DES-* in baseline. Commands, timestamps, results and blockers are recorded separately in skeleton verification report. Code/Test output Human Approval remains Pending; plan approval authorizes the requested local verification, not release.
