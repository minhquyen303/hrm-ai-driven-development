# WP3.3 security fix impact

Source: Project Owner task, 2026-12-13 Asia/Tokyo; PR #18 base HEAD 7e8d2ca.
Scope authorized: remove JWT fixed fallback; seed OFF by default, env passwords, preserve existing accounts; related tests/config; commit/push only FIX files.
Trace: DD-D01-AUTH-SEC / GLOBAL-SEC-01 -> application.yml, Dockerfile, CI/Compose; BD-D01-FN-07 / DD-D01-AUTH-MIG -> DemoSeedService and tests.
Impact: no API/schema change. Existing JWT_SECRET env/SSM runtime path retained. Missing/blank/weak key fails startup. CI generates ephemeral keys; image builds do not receive runtime secrets. Seed enabled explicitly, requires env password for each missing account, preserves existing account state; only exact V3 placeholder hashes on the three canonical demo emails can be initialized once, explicitly authorized by Owner follow-up.
Compatibility: existing valid demo accounts remain usable; enabling seed on empty accounts requires env passwords. Owner authorized one-time placeholder initialization; real hashes survive restart. No deletion or migration change.
Verification: local `mvnw.cmd -f backend/pom.xml -B -ntp -Dtest=DemoSeedServiceTest,JwtServiceTest test` PASS (7 tests, 0 failures/errors/skips); focused unit tests for secret rejection/token round-trip and seed OFF/missing-password/create/preserve-existing; PR CI required checks on pushed HEAD.
Recovery: revert this scoped fix by a separately authorized commit; no worktree reset, merge, deployment or AWS changes.
Creator impact self-check: scope/security/data/config/test considered; no approval asserted. Human review/approval of resulting revision remains pending.
