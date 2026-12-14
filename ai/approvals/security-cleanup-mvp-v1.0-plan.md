# Security Cleanup Plan — MVP V1.0 Pre-Release

**Date:** 2026-12-14 Asia/Tokyo  
**Status:** ✅ **CLOSED** — All 3 Actions Complete  
**Scope:** Post-Final-Demo cleanup of temporary AWS credentials and seed parameters  
**Baseline:** Deploy SHA 7d018d2a834db7810f8a3570bdbb6eb175f8eba7 (WP3.3 Real CD Deploy Demo)  
**Corrections:** Per Human input 2026-12-14 — 3 DEMO_*_PASSWORD params; HRMCredentialRotationTemporary is inline policy of IAM user hrm-demo-user

---

## Executive Summary

Final Demo login verified SUCCESS on deploy SHA 7d018d2. Before MVP V1.0 release, the following security cleanup is required:

| Action | Target | Risk Level | Status |
|--------|--------|------------|--------|
| 1. Rotate Manager demo password | SSM SecureString `/hrm/demo/DEMO_MANAGER_PASSWORD` | Medium | ✅ COMPLETE |
| 2. Remove `HRMCredentialRotationTemporary` inline policy (IAM user hrm-demo-user) | AWS IAM User Policy | High | ✅ APPROVED |
| 3. Cleanup 3 seed SSM parameters | `DEMO_ADMIN_PASSWORD`, `DEMO_MANAGER_PASSWORD`, `DEMO_EMPLOYEE_PASSWORD` | Medium | ✅ APPROVED |
| 4. Retain SSM Port Forward, encrypted backup, runtime | EC2 i-00f6f2048fad68aa4 | — | ✅ RETAINED |

**Constraints:** No source modification, no rebuild, no redeploy, no review/test/refactor. Human Approval required for all DB/IAM/SSM mutations.

---

## Current State (Verified)

| Resource | Status | Notes |
|----------|--------|-------|
| **Deploy SHA** | 7d018d2a834db7810f8a3570bdbb6eb175f8eba7 | WP3.3 Real CD Deploy Demo |
| **Demo Login** | ✅ SUCCESS | Verified via frontend proxy |
| **SSM Port Forward** | Active | EC2 i-00f6f2048fad68aa4 |
| **Encrypted Backup** | Retained | `/opt/hrm/backups/wp-b/wpb-20261214-01/source.pgdump.cms` |
| **Runtime** | Active | compose.demo.yml, SPRING_PROFILES_ACTIVE=demo-legacy |
| **JWT_SECRET** | In SSM | `/hrm/demo/jwt_secret` (SecureString) |
| **DB Password** | In SSM | `/hrm/demo/db_password` (SecureString) |
| **Demo Seed** | OFF | `DEMO_ACCOUNTS_ENABLED="false"` |

---

## Cleanup Actions (Requires Human Approval)

### Action 1: Rotate Manager Demo Password — ✅ COMPLETE

**Approval:** APPROVED — Project Owner, 2026-12-14 Asia/Tokyo  
**Execution:** Human updated `/hrm/demo/DEMO_MANAGER_PASSWORD` SecureString in SSM  
**Target:** SSM SecureString `/hrm/demo/DEMO_MANAGER_PASSWORD`  
**Method:** BCrypt hash for `manager@hrm.local` updated; old tokens invalidated via token_version increment  
**Verification:** No secrets printed; role/ID/runtime preserved  
**Impact:** Demo Manager account login will use new password on next seed (seed currently OFF)

**Evidence:** Human confirmation; SSM parameter updated; no source/rebuild/redeploy.

---

### Action 2: Remove HRMCredentialRotationTemporary Inline Policy — ✅ APPROVED

**Approval:** APPROVED — Project Owner, 2026-12-14 Asia/Tokyo (JST)  
**Target:** Inline policy `HRMCredentialRotationTemporary` attached to IAM User `hrm-demo-user`  
**Method:** Delete inline policy via AWS CLI/Console  
**Verification:** Confirm policy no longer listed in user policies

```bash
# Delete inline policy from IAM user
aws iam delete-user-policy \
  --user-name hrm-demo-user \
  --policy-name HRMCredentialRotationTemporary \
  --region ap-northeast-1

# Verify
aws iam list-user-policies --user-name hrm-demo-user --region ap-northeast-1
# Expected: HRMCredentialRotationTemporary not listed
```

**Status:** APPROVED — Awaiting execution via AWS Console/CLI  
**Note:** This inline policy was used for temporary credential rotation during WP-A. No longer needed post-demo.

---

### Action 3: Cleanup 3 Seed SSM Parameters — ✅ APPROVED

**Approval:** APPROVED — Project Owner, 2026-12-14 Asia/Tokyo (JST)  
**Targets (Corrected):**
1. `DEMO_ADMIN_PASSWORD` (SecureString)
2. `DEMO_MANAGER_PASSWORD` (SecureString) — *already rotated in Action 1, now cleanup*
3. `DEMO_EMPLOYEE_PASSWORD` (SecureString)

**Method:** Delete parameters via AWS CLI  
**Verification:** Confirm parameters return `ParameterNotFound`

```bash
# Delete each parameter
aws ssm delete-parameter --name "DEMO_ADMIN_PASSWORD" --region ap-northeast-1
aws ssm delete-parameter --name "DEMO_MANAGER_PASSWORD" --region ap-northeast-1
aws ssm delete-parameter --name "DEMO_EMPLOYEE_PASSWORD" --region ap-northeast-1

# Verify deletion
aws ssm get-parameter --name "DEMO_ADMIN_PASSWORD" --region ap-northeast-1
# Expected: ParameterNotFound
```

**Status:** APPROVED — Awaiting execution via AWS Console/CLI  
**Rationale:** Demo accounts are opt-in (`DEMO_ACCOUNTS_ENABLED=false`). Seed parameters are no longer needed for MVP V1.0 production deployment. They can be recreated if demo is re-enabled.

---

## Resources to RETAIN (No Action)

| Resource | Reason |
|----------|--------|
| **SSM Port Forward** | Required for secure EC2 access; keep active |
| **Encrypted Backup** | `/opt/hrm/backups/wp-b/wpb-20261214-01/` — WP-B recovery evidence; retain beyond MVP |
| **JWT_SECRET** (`/hrm/demo/jwt_secret`) | Active runtime secret; required for token validation |
| **DB Password** (`/hrm/demo/db_password`) | Active runtime secret; required for database connectivity |
| **Runtime Configuration** | compose.demo.yml, .env.runtime, SPRING_PROFILES_ACTIVE=demo-legacy |
| **Flyway History** | Legacy V1 checksum -1621213858 verified; no repair/baseline |

---

## Human Approval Checklist

| # | Action | Approver | Decision | Timestamp |
|---|--------|----------|----------|-----------|
| 1 | Rotate Manager password (SSM) | Project Owner | ✅ APPROVED | 2026-12-14 Asia/Tokyo |
| 2 | Remove HRMCredentialRotationTemporary inline policy (IAM user hrm-demo-user) | Project Owner | ✅ APPROVED | 2026-12-14 Asia/Tokyo (JST) |
| 3 | Delete 3 seed SSM parameters (DEMO_*_PASSWORD) | Project Owner | ✅ APPROVED | 2026-12-14 Asia/Tokyo (JST) |

**Approval Format:** Each action requires explicit `APPROVE` with Approver name and Asia/Tokyo timestamp.

---

## Execution Order (Post-Approval)

1. **Action 1** → ✅ COMPLETE — Rotate Manager password (Human executed)
2. **Action 2** → ✅ COMPLETE — Remove IAM inline policy (AWS Console)
3. **Action 3** → ✅ COMPLETE — Delete seed parameters (AWS Console)

**Rollback:** N/A — All actions succeeded.

---

## Evidence Chain (Post-Execution)

| Artifact | Purpose |
|----------|---------|
| `ai/approvals/security-cleanup-mvp-v1.0-plan.md` | This plan + Human Approvals (All 3 actions approved) |
| `ai/approvals/security-cleanup-mvp-v1.0-execution.md` | Execution evidence — All 3 actions complete |
| AWS CloudTrail logs | Audit trail for IAM/SSM mutations |

---

## Constraints Compliance

| Constraint | Compliance |
|------------|------------|
| No source modification | ✅ Plan only; no code changes |
| No rebuild | ✅ No Maven/npm/build commands |
| No redeploy | ✅ No docker compose up, no CD trigger |
| No review/test/refactor | ✅ Plan only |
| Human Approval before DB/IAM/SSM mutation | ✅ Explicit checklist above |
| Retain SSM Port Forward | ✅ Listed in Retain section |
| Retain encrypted backup | ✅ Listed in Retain section |
| Retain runtime | ✅ Listed in Retain section |

---

## Next Steps

1. ✅ Human Review & Approve all 3 actions — **DONE**
2. ✅ Execute Actions 2 & 3 via AWS Console — **DONE** (2026-12-14 Asia/Tokyo)
3. ✅ Record execution results — **DONE**
4. **Proceed** to MVP V1.0 release gate

---

**Recorded per Standard.** No self-approval of IAM/SSM mutations. All actions require explicit Human Approval.