# Skeleton verification — actual results

| Metadata | Value |
| --- | --- |
| Document ID | SKEL-VERIFY-01 |
| Version | 1.0 |
| Status | Local application checks PASS; Docker runtime verification BLOCKED |
| Related Documents | skeleton-cases.md; ../../docs/requirements/skeleton-baseline.md; ../../docs/requirements/skeleton-traceability.md; ../../ai/reviews/skeleton-v1-code-review.md |

Executed 2026-12-06, Asia/Tokyo by Codex after user approved skeleton implementation plan v1. The approval explicitly authorized implementing, building, testing and fixing the skeleton. It does not approve the resulting Code/Test artifacts, business requirements or deployment; output Human Approval remains Pending.

## Environment and scope

- Windows; Node 20.20.2/npm10.8.2; JDK Temurin21.0.13.1; Maven Wrapper3.3.4 downloading Maven3.9.12 with SHA256 verification; Spring Boot3.5.16.
- Frontend React19.3.1, Vite8.4.1, TypeScript5.9.3, React Router7.18.7, Vitest4.1.12, ESLint10.16.0; exact dependency versions and lockfile stored in frontend.
- PostgreSQL17.12 portable from EDB linked by PostgreSQL's official Windows download page. Vendor SHA256 verified: a2cd8a774389347b70be7748ac4a37ef43cb6ee539c5fc3e85ae264b15e4a04c.
- PostgreSQL local test runtime bound to 127.0.0.1:55432. This is real PostgreSQL, NOT Docker/Compose and NOT proof of Docker volume persistence. Default project .env/Compose database port remains5432; backend test process overrides DB_PORT=55432.
- JDK/Maven/PostgreSQL tools and temporary database are outside Git under LOCALAPPDATA/hrm-skeleton-tools. Credentials generated into ignored root .env, supplied by environment, never printed in these records. No Windows PostgreSQL service installed.

## Case execution

| Case | Actual command / procedure | Result | Evidence |
| --- | --- | --- | --- |
| SKEL-TC-FE | npm run lint; npm test; npm run build (frontend) | PASS | ESLint exit0; 10 Vitest tests in2 files; tsc/Vite production build exit0 |
| SKEL-TC-BE | ./mvnw.cmd -B -ntp verify | PASS | Executable jar built; 3 JUnit unit tests, 0 failures/errors/skipped |
| SKEL-TC-API/SEC | HealthControllerTest; real HTTP requests after startup | PASS | Exact health GET200/503 with no detail; GET /actuator/health, /login and POST/HEAD health403; OPTIONS/other paths covered in unit test |
| SKEL-TC-DB/SCHEMA | Load local env; override DB_PORT55432; ./mvnw.cmd -B -ntp -Pintegration verify | PASS on native PostgreSQL | 3 unit +3 integration tests, 0 failures/errors/skipped; Flyway validate and SELECT1; only public.flyway_schema_history |
| SKEL-TC-E2E/UNAVAILABLE | npm run test:e2e; real backend/database, Vite5173 | PASS | 2 Playwright Chromium tests: real frontend proxy Connected and aborted request Unavailable; no skipped tests |
| Additional real outage/recovery | pg_ctl stop; real GET/proxy/browser; pg_ctl start in finally | PASS | HTTP503 DOWN and browser Unavailable while PostgreSQL stopped; browser Connected after recovery; history V1 count remains1 |
| Additional responsive check | Browser viewport1280x900 and390x844 | PASS | No horizontal overflow; desktop/mobile screenshots inspected |
| Static config | docker compose config --quiet; OpenAPI/YAML/lockfile assertions; PowerShell parser | PASS | Config parses, required env + loopback ports + named volume configured; no auto schema update; wrapper checksum pinned |
| Secrets/ignore | git check-ignore; git ls-files .env; scan built assets against generated DB password | PASS | .env/node_modules/target/dist ignored; .env untracked; generated credential absent from frontend bundle |
| SKEL-TC-DOCKER | Engine startup attempted after Desktop/WSL setup | BLOCKED | Docker Engine cannot start until Windows reboot following VirtualMachinePlatform enablement |
| SKEL-TC-VOLUME | Actual Compose recreate and history check | BLOCKED / NOT RUN | Cannot execute container runtime without Engine; native PostgreSQL restart persistence does not substitute for this case |

Total automated test outcomes: 10 Vitest +3 JUnit unit +3 JUnit integration +2 Playwright =18 PASS. Additional static/live outage checks are listed separately and not counted as extra automated test cases.

Generated local evidence (ignored build artifacts): backend/target/surefire-reports, backend/target/failsafe-reports, frontend/test-results/hrm-connected.png, hrm-unavailable.png and hrm-mobile.png. The summary above remains in Git even when build outputs are cleaned.

## Failures discovered and corrections

| Finding | Correction | Reverification |
| --- | --- | --- |
| jest-dom8 requires Vitest5/Node newer than the current Node20 toolchain | Pin jest-dom6.9.1 with supported peers; pin Vitest4.1.12; no force/legacy-peer-deps | npm install succeeded; audit0 vulnerabilities; Vitest10 PASS |
| ESLint9 installer marked the release unsupported | Pin ESLint10.16.0 and @eslint/js10.0.1 after plugin peer checks | ESLint and build/test PASS; audit0 vulnerabilities |
| Maven wrapper argument parsed incorrectly by PowerShell | Quote -Dmaven=3.9.12; regenerate official wrapper and pin distribution hash | Wrapper generation/build PASS |
| PowerShell5.1 Split overload in .env loader | Use -split '=',2, never evaluate dotenv content | Actual loader used for database/native app/tests successfully |
| WebMvc test slice created default Spring user | Exclude UserDetailsServiceAutoConfiguration in the slice as in application | Rerun unit tests PASS; no default account generated in final runs |
| Integration initially failed: excluding all Actuator exposure removed HealthEndpoint bean | Include health actuator mapping internally; security still denyAll for /actuator/** | Maven integration6 tests PASS; real HTTP actuator403 |

No expected results were weakened and no tests were skipped to turn failures into passes. Technical health contract/security baseline stayed unchanged.

## Docker setup and remaining work

User explicitly permitted installing Docker Desktop. Installed Docker Desktop4.101.0 (CLI29.10.1); repaired WSL to3.0.5 with administrator permission. Enabled VirtualMachinePlatform via DISM /NoRestart; exit3010 means reboot required. Docker diagnostics: WslVirtualMachinePlatformNotEnabled / no virtualization before reboot. No automatic reboot was performed.

After user restarts Windows and opens Docker Desktop:

```powershell
# Repository root; native processes will have exited on reboot.
./infra/local/Verify-Compose.ps1
# With Compose running, frontend browser verification:
cd frontend
npm run test:e2e
```

Verify-Compose.ps1 is syntax-checked only, not runtime-verified yet. It builds/starts services, checks proxy health, forbidden access, Flyway/no business tables and history survival after db container recreation. It never uses down -v. Frontend/backend image builds, nginx proxy in the container and named-volume durability remain unverified until this completes.

## Handoff runtime

At verification handoff, native Vite5173 and backend8080 (bound127.0.0.1) are running against portable PostgreSQL55432 for review. Root .env is unchanged at default Compose ports. Open http://127.0.0.1:5173. These processes do not auto-start after reboot. Run Compose after reboot rather than assuming temporary native test runtime is the project architecture.

Full verification gate is NOT complete because required Docker cases remain blocked. Human Approval of implementation/results: Pending. No business logic, JWT login, AWS, commit, push or merge performed.
