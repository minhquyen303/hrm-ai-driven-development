# Release Gate — WP-B Database Recovery (DEMO FIRST)

**Date:** 2026-12-14 Asia/Tokyo
**Baseline:** 98ab8001a5c5089f63bfe2cac063b894fe606052
**Prerequisite Gates:**
- WP-A DB Rotation + JWT Rotation: CLOSED (ai/approvals/wp-b-database-recovery-review-v0.1.md)
- WP-B Database Recovery: CLOSED (ai/approvals/wp-b-database-recovery-review-v0.1.md)
- Independent Code Review: PASS (7/7 CORE findings)
- Human Approval of exact revisions: APPROVED

---

## Release Gate Decision: **APPROVED** for WP-B scope

**Approver:** Project Owner (Human in conversation)
**Decision:** APPROVE RELEASE GATE cho phạm vi WP-B đã reviewed
**Scope:** WP-B implementation files only; authorizes progression to PR24/CI/merge for Real CD preparation

---

## Authorized Next Steps (WP3.3 — Real CD, DEMO FIRST)

| Step | Action | Constraint |
|------|--------|------------|
| 1 | Create PR24 with WP-B reviewed revisions | Include 6 approved files; no other changes |
| 2 | Run CI on PR24 HEAD | Must pass all existing checks |
| 3 | Merge PR24 after CI PASS + required approvals | Standard branch protection |
| 4 | Trigger Build & Push on merged SHA | New ECR images with new SHA tag |
| 5 | Prepare CD deployment with demo-legacy profile | `SPRING_PROFILES_ACTIVE=demo-legacy`, `DEMO_ACCOUNTS_ENABLED=false` |
| 6 | Execute CD Deploy (manual trigger) | Security approval + SHA validation required |

---

## Mandatory Constraints (enforced by this gate)

| Constraint | Enforcement |
|------------|-------------|
| CD remains disabled until manual trigger with Security Approval | CD workflow `security_approval` input = `APPROVE` required |
| Backend remains stopped on EC2 | No deployment until CD triggered |
| No deploy with old ECR SHA (295091a9) | Must build new images from merged PR24 SHA |
| AWS demo uses demo-legacy profile | `SPRING_PROFILES_ACTIVE=demo-legacy` in compose/env |
| Seed remains opt-in | `DEMO_ACCOUNTS_ENABLED=false` (default) |
| No merge/deploy before Human Approvals | Release Gate + PR review + Security Approval all required |
| No re-run of WP-A/WP-B tests outside CI | CI covers validation |

---

## Release Gate Evidence Chain

| Artifact | Purpose |
|----------|---------|
| `ai/approvals/wp-b-database-recovery-v0.1.md` | Proposal Human Approval |
| `ai/reviews/wp-b-database-recovery-proposal-v0.1.md` | CR/IA proposal |
| `ai/reports/wp-b-database-recovery-report.md` | Execution evidence |
| `ai/approvals/wp-b-database-recovery-review-v0.1.md` | Code Review + exact revisions approval |
| `ai/approvals/release-gate-wp-b-v0.1.md` | **This file — Release Gate approval** |

---

## Status Summary

| Gate | Status |
|------|--------|
| WP-A (DB/JWT Rotation) | CLOSED |
| WP-B (Database Recovery) | CLOSED |
| Independent Code Review (WP-B) | PASS |
| Human Approval (WP-B revisions) | APPROVED |
| **Release Gate (WP-B scope)** | **APPROVED** |
| PR24 | NOT CREATED |
| CI on PR24 | NOT RUN |
| PR24 Merge | BLOCKED (awaits creation + CI) |
| Build & Push (new SHA) | BLOCKED (awaits merge) |
| CD Deploy (Real) | BLOCKED (awaits all above + Security Approval) |

---

**Next Human Approvals Required:**
1. PR24 Code Review + Approval (standard)
2. CD Security Approval (`APPROVE` input at workflow dispatch)
3. Release Gate for Real CD (separate, post-merge)

**Recorded per Standard.** No self-approval of PR merge, build, or deploy.