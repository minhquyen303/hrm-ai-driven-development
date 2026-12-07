# AI Code Review — Skeleton v1

| Metadata | Value |
| --- | --- |
| Document ID | SKEL-CODE-REVIEW-01 |
| Version | 1.0 |
| Status | Review complete; overall acceptance FAIL due blocked Docker verification |
| Related Documents | ../../docs/requirements/skeleton-baseline.md; skeleton-v1-impact.md; ../../docs/api/health.openapi.yaml; ../../tests/integration/skeleton-cases.md; ../../tests/integration/skeleton-verification.md |

Reviewer: Codex self-review, 2026-12-06 Asia/Tokyo. Applied review-code and review-test-case checks to the authorized technical skeleton. This is not independent review or Human Approval. Target source/config hashes are recorded below. Upstream: user-provided skeleton requirements and implementation plan v1, explicitly approved with “tôi đồng ý”; separate business RD/BD/DD artifacts do not exist and were not invented.

## Checklist

| Affected ID | Check / evidence | Result |
| --- | --- | --- |
| SKEL-REQ-01 | Frontend Router/domain directories/fetch timeout; literal status validation; 10 tests, lint and production build | PASS |
| SKEL-REQ-02 | Java21/Boot3.5.16/dependencies; single Maven app, domain packages, official Wrapper with checksum; unit/integration build | PASS |
| SKEL-REQ-03 | PostgreSQL17.12 real JDBC, Flyway V1 SELECT1, validate/no business tables; Docker Compose named volume declared | Application checks PASS; Docker runtime/persistence BLOCKED |
| SKEL-REQ-04 | OpenAPI200/503, health aggregate reports DB state; actual frontend proxy/browser Connected and real DB outage503/Unavailable/recovery | PASS on native runtime |
| SKEL-REQ-05 | Exact GET health permitAll, other requests denyAll; form/basic login disabled but Security/CSRF active; actuator403; env secrets not in bundle/Git | PASS |
| SKEL-REQ-06 | Dockerfiles/multi-stage/non-root runtime, Compose valid, .dockerignore/.gitignore, README/helpers; actual images cannot be built without Engine | Static checks PASS; runtime BLOCKED |
| SKEL-TC-* | Expected results trace to user plan; setup/dedicated synthetic environment, no employee data; actual failures retained and corrected, no skip/change oracle | PASS for case design and executed local cases; required Docker cases unresolved |

## Findings / re-review

| Finding ID | Severity | Affected ID | Evidence / actual versus expected | Proposed action / status |
| --- | --- | --- | --- | --- |
| SKEL-F01 | Major | SKEL-TC-DB/API | Initial app context lacked HealthEndpoint because all web exposure was excluded; expected working health | Resolved: include health mapping, keep actuator URL denied; final6 backend tests PASS and actual HTTP403 actuator |
| SKEL-F02 | Major | SKEL-REQ-06 | Local env loader failed with Split overload on Windows PowerShell5.1 | Resolved: -split text parsing; used successfully for native tests/app |
| SKEL-F03 | Major | SKEL-TC-FE | Initial dependency peers incompatible | Resolved: compatible pins, no peer-check bypass; final lint/Vitest/build PASS |
| SKEL-F04 | Major verification blocker, not a known source defect | SKEL-TC-DOCKER/VOLUME | Docker runtime unavailable; Windows feature enabled with exit3010; no actual image/container/named-volume verification | Open: user reboot + Docker start; run infra/local/Verify-Compose.ps1 and browser tests, then re-review results |

No open Critical or known application-source Major after corrections. The open Major verification blocker still prevents a full PASS; it is not waived or relabeled as a successful Docker test.

## Decision

AI Review Result: FAIL for full skeleton acceptance until required Docker image/runtime/named-volume evidence exists. Executed native application checks PASS as recorded in verification report. No release readiness or Human Approval is claimed.

Human Approval for generated Code/Test output: Pending. No commit/push/merge/deploy. A reboot and successful outstanding verification, followed by review/approval, are needed to close the acceptance gate.

## Target SHA256 snapshot

| Artifact | SHA256 |
| --- | --- |
| .gitignore | 2BBFF51163FDE1B448FBB3BD65895E0CEA36E0742BE330D07115A41EB50317E7 |
| .gitattributes | 5D767CD0A5AA6473C56B24C24C33147C86061A335A62161D956EAF2F03CD8FEE |
| .env.example | B020456D539D73D193383CA46E6425C8B8F2ED48FA2A46435CF3AD25BFFE8FD9 |
| docker-compose.yml | 60BE21AB1E17F6735FC6C4FF49CC43116AF81579482BC2F3206E2519DAB817C5 |
| README.md | 84F7FD80102B028666E2F6C1B6152193D3F64B58B9940DDD2170C30A96A47128 |
| backend/pom.xml | 587C3B9654DAC75D2F5B563487473C89F1CA651780F4903D1FB3F10D1811D212 |
| backend/mvnw | CAE96CEF89EBEA3531221F4AE17C23CF8EDF67D00EAE8306D4186AE1BBED4D02 |
| backend/mvnw.cmd | 46EEDB8419BD14FE70D5BB2916D7B6F51806E51B39D5B76A42610384CA929C1C |
| backend/.mvn/wrapper/maven-wrapper.properties | C736D2ECA5CB41965652BA11F0B7B18B5BAA60B5DE8FDE5B5683CAC6A76B72D3 |
| backend/Dockerfile | 09937AE6EB08822DFDF9612402AAB939E141E1B06CA7F36850167857B1769CCF |
| backend/.dockerignore | 81802060350C72F8282A05D207AA158FD009B7D6CCCB16AFE47E4E5EFB8BDB74 |
| frontend/Dockerfile | 8D191FFFE0E1D8539A9C98DD010299582D24CED2E8B78BF43AAEEFC7821DA141 |
| frontend/.dockerignore | E401B8CE269E7A41B14A76BC16C974EA5A3CA4D57BFC791046FC24AD6ED8B32A |
| frontend/nginx.conf | 07D32B42C8DCE533CBE4B911CE380683EA5E8758F6186D3EDF20DE8D19AEBB83 |
| frontend/package.json | 3C500953826312DE50468C0D2E5B3F86BC0030FCE585FFE0518954032FF4C229 |
| frontend/package-lock.json | 959FBCD5C8A4E3514F5B943E79D364DFEE7C50EB8A2376DCFDF0F0B990FA5808 |
| frontend/vite.config.ts | 5B584D7F3CBE3CF33B0ADEA56E195CFDAAE803977FD69A1E93AFBBE8A8DECCAB |
| frontend/playwright.config.ts | 27D65D0A8E6EE613C82DB84657506B995E464F4540CD56C7DCDA56B5F6095DC2 |
| frontend/eslint.config.js | C995E7830C9A8AB79F609854FE6C968C73EA68BE2BB51743E7189E70563238E6 |
| frontend/tsconfig.json | E8D6F7B50828DB3953E21C7E92584F9206B3CD2551B4012507372AFBB7FE9CE3 |
| frontend/tsconfig.app.json | 86B8EBB9AD90B3DC729C77DDA64729FB6F6C159E5877DAFB2ECC7F4DF43FB9EA |
| frontend/tsconfig.node.json | C885DA59D6994E290F31AC8838ED3F22D7E6947070878DE662DCBA7F728A5CB8 |
| frontend/index.html | 719C93563BFEC26C499E5F92343652B65A5ED99422FA2703A6E55238A2449C70 |
| docs/api/health.openapi.yaml | B9F225D819E0EF3C305AB24624BD13A70930CB2454D615A97792E43D17C45CA9 |
| backend/src/main/java/com/hrm/HrmApplication.java | 7CFEFA2048CA207047F862CA2F409ACE69332F834887222DCD1370CAD6C40B39 |
| backend/src/main/java/com/hrm/authentication/package-info.java | 1EF928B3D81841C5F5B3239A5844AC2FC954972E6EA473D7FEF5E254C1697130 |
| backend/src/main/java/com/hrm/config/SecurityConfiguration.java | F8B92608324A787F010CBCFE64CC39E2880123B2526C9DAFF8AA2F1038A7ED07 |
| backend/src/main/java/com/hrm/employee/package-info.java | 000986320CF6C848D4356F4E34275121C1B9E8D86A213A51CEBE908CF44ABC24 |
| backend/src/main/java/com/hrm/leave/package-info.java | EC84B8D49BFB60FE191612DD3876C4DAAF022362B13513E929DECD98060048DB |
| backend/src/main/java/com/hrm/organization/package-info.java | 1E7FC3ED2CBC6755A1B253E029A83452097D5F00F45673EA8A5D8B888DD548EF |
| backend/src/main/java/com/hrm/platform/health/HealthController.java | AA33F2D74D06787A0ED0728B256D531A0CABBF5E478DA9A1AF01D19C0B36697E |
| backend/src/main/java/com/hrm/workflow/package-info.java | 0DFDD0FEAF3EE2D24ADB70E0CBBCB5061D7B2DB511A331B2FB81C9445D7E2C4A |
| backend/src/main/resources/application.yml | 6AE9875BCB2CD45B991F29CDE6F73180C677830B8379FFB4498774CD0C60B2C8 |
| backend/src/main/resources/db/migration/V1__verify_migration_pipeline.sql | 6E343FD7D29397B0E462EF2D0004C82113E0573E2BA94C7DD72B6AC924A99575 |
| backend/src/test/java/com/hrm/platform/health/HealthControllerTest.java | B9E372AF0DF6BCACBADB0A1AA38C0CCF2C626651C00D73AC2D54212732F7A045 |
| backend/src/test/java/com/hrm/platform/health/PostgresHealthIT.java | CD81C9EAC6EB50734ED51970252A1E0097DE06BBC7E3C548C1D356783FD5B7BA |
| frontend/src/main.tsx | 4267A0BB3CE74E8E87E42111AD2447C3BCAC724965801207BA0BF9A244DAD28F |
| frontend/src/styles.css | 133ACC65A8C384065BD2AD7B959B305C56F8B5E45E1AE371B506EFBF2295B0B2 |
| frontend/src/app/router.tsx | D9721FED4EFFF2007DD577DF1B866B5DD9F1D7B36C19A963F12E0CFA849A841E |
| frontend/src/pages/HomePage.test.tsx | 94E091B9C6E5120E7100361467EA5249B1F40D3B28E96C2756FBCA62585C98DD |
| frontend/src/pages/HomePage.tsx | 67997A50BF2D8232E8B604171E042E19580CC3212A555ACDCEFCB297E26A5B11 |
| frontend/src/shared/api/client.ts | 1711991FCC9AFFD7FBE766F9DCDA525284F377BB8D5AA97918664E3730064C7B |
| frontend/src/shared/api/health.test.ts | BB7E44EA743F8B6D5D6B163DE612A93C1B5F582D81D8B12B3E00D4D3B6D12FF9 |
| frontend/src/shared/api/health.ts | 19705881137257332ACF46EBE5AC5606AC0D18E24AF333BCC08733B174061F2B |
| frontend/src/test/setup.ts | E20F6C79CE7842F29F0DD93957E8230A5CBB3B5F6EE691FEF96D4F393B964CB3 |
| infra/local/Initialize-LocalEnvironment.ps1 | D75576AF7628D631171FD12809AE2787CAB6146FADFE563D0EEACE7F357C0186 |
| infra/local/Load-LocalEnvironment.ps1 | 378B3CF1AA917FDC9A716937BB9463A931250FEBAEDC1D7A1086015C22E75597 |
| infra/local/Verify-Compose.ps1 | 5ACEFFDFFBAE4D19044E8CC0A6181AB610A7396AED992E9C9891ACDFBA5EAB77 |
| tests/e2e/health.spec.ts | A7DCC3F94201AD74A52B6364DA3E8D0808B1D1D4E53B546783E5435C927E058D |
