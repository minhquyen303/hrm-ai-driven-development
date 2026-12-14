# WP-B recovery proposal v0.1 — Human Approval

- Approver: Project Owner (Human in this conversation).
- Date/timezone: 2026-12-14 Asia/Tokyo; exact time not supplied.
- Decision: APPROVE.
- Evidence: "APPROVE WP-B database recovery proposal v0.1 — DEMO FIRST."
- Target: ai/reviews/wp-b-database-recovery-proposal-v0.1.md; baseline 98ab8001a5c5089f63bfe2cac063b894fe606052.
- Scope: encrypted backup with separately retained DPAPI-protected operator key; isolated restore; legacy V1–V4 migration location/profile preserving original history/data; opt-in service seed; real backend/Flyway validation and fresh-path smoke.
- Restrictions: source database read-only; no repair/baseline/checksum edits; preserve backup beyond Real CD; no credentials/IAM changes, merge or deploy; original backend stopped/CD disabled.
- This approves the scoped recovery implementation/isolated verification, not Code Review PASS, release approval, PR24 merge or Real CD. Existing approval gates remain mandatory.
