# Security Cleanup Execution — MVP V1.0 Pre-Release

**Date:** 2026-12-14 Asia/Tokyo  
**Status:** IN PROGRESS — Action 1 Complete, Actions 2 & 3 APPROVED, Executing  
**Baseline:** Deploy SHA 7d018d2a834db7810f8a3570bdbb6eb175f8eba7  
**Plan:** ai/approvals/security-cleanup-mvp-v1.0-plan.md (corrected below)

---

## Plan Corrections (Per Human Input)

| Original Plan | Corrected |
|---------------|-----------|
| 3 params: `/hrm/demo/admin_password`, `/hrm/demo/manager_password`, `/hrm/demo/employee_password` | **3 params: `DEMO_ADMIN_PASSWORD`, `DEMO_MANAGER_PASSWORD`, `DEMO_EMPLOYEE_PASSWORD`** (SSM parameter names as used in compose.demo.yml) |
| `HRMCredentialRotationTemporary` = IAM Role | **`HRMCredentialRotationTemporary` = Inline Policy attached to IAM User `hrm-demo-user`** |

---

## Action 1: Manager Password Rotation — ✅ COMPLETE

**Approval:** APPROVED — Project Owner, 2026-12-14 Asia/Tokyo  
**Execution:** Human updated `/hrm/demo/DEMO_MANAGER_PASSWORD` SecureString in SSM  
**Method:** BCrypt hash for `manager@hrm.local` updated; old tokens invalidated via token_version increment  
**Verification:** No secrets printed; role/ID/runtime preserved

| Detail | Value |
|--------|-------|
| SSM Parameter | `/hrm/demo/DEMO_MANAGER_PASSWORD` (SecureString) |
| Account | `manager@hrm.local` |
| Hash Algorithm | BCrypt (cost 12, per DemoSeedService) |
| Token Invalidation | `token_version` incremented on next login/logout cycle |
| Runtime Impact | None — `DEMO_ACCOUNTS_ENABLED="false"` (seed OFF) |

**Evidence:** Human confirmation; SSM parameter updated; no source/rebuild/redeploy.

---

## Health Check (Post-Rotation)

| Component | Status | Notes |
|-----------|--------|-------|
| **SSM Port Forward** | ✅ Active | EC2 i-00f6f2048fad68aa4 |
| **Encrypted Backup** | ✅ Retained | `/opt/hrm/backups/wp-b/wpb-20261214-01/` |
| **JWT_SECRET** | ✅ Active | `/hrm/demo/jwt_secret` |
| **DB Password** | ✅ Active | `/hrm/demo/db_password` |
| **Runtime Config** | ✅ Active | compose.demo.yml, SPRING_PROFILES_ACTIVE=demo-legacy |
| **Flyway History** | ✅ Intact | Legacy V1 checksum -1621213858 verified |
| **Demo Seed** | ✅ OFF | `DEMO_ACCOUNTS_ENABLED="false"` |
| **Manager Password** | ✅ Rotated | New BCrypt hash in SSM; old tokens invalidated |

**Login Demo:** Would succeed on next enable (seed ON) with new Manager password. Current state: seed OFF, no demo accounts active.

---

## Remaining Cleanup — APPROVED, Executing

### Action 2: Remove HRMCredentialRotationTemporary Inline Policy — ✅ APPROVED

**Approval:** APPROVED — Project Owner, 2026-12-14 Asia/Tokyo (JST)  
**Target:** Inline policy `HRMCredentialRotationTemporary` on IAM User `hrm-demo-user`  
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

**AWS Console Alternative:** IAM Console → Users → hrm-demo-user → Permissions → Inline Policies → HRMCredentialRotationTemporary → Delete

**Status:** APPROVED — Execute via AWS Console/CLI

---

### Action 3: Delete 3 Demo Seed SSM Parameters — ✅ APPROVED

**Approval:** APPROVED — Project Owner, 2026-12-14 Asia/Tokyo (JST)  
**Targets:**
1. `DEMO_ADMIN_PASSWORD` (SecureString)
2. `DEMO_MANAGER_PASSWORD` (SecureString) — *already rotated, now cleanup*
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

**AWS Console Alternative:** Systems Manager → Parameter Store → Search `DEMO_*_PASSWORD` → Select each → Delete

**Status:** APPROVED — Execute via AWS Console/CLI

---

## Resources Retained (No Action)

| Resource | Status |
|----------|--------|
| SSM Port Forward (EC2 i-00f6f2048fad68aa4) | ✅ Active |
| Encrypted Backup (`/opt/hrm/backups/wp-b/wpb-20261214-01/`) | ✅ Retained |
| JWT_SECRET (`/hrm/demo/jwt_secret`) | ✅ Active |
| DB Password (`/hrm/demo/db_password`) | ✅ Active |
| Runtime Config (compose.demo.yml, SPRING_PROFILES_ACTIVE=demo-legacy) | ✅ Active |
| Flyway Legacy V1 History (checksum -1621213858) | ✅ Intact |

---

## Constraints Compliance

| Constraint | Compliance |
|------------|------------|
| No source modification | ✅ |
| No rebuild | ✅ |
| No redeploy | ✅ |
| No review/test/refactor | ✅ |
| Human Approval before IAM/SSM mutation | ✅ (Action 1 approved; Actions 2/3 pending) |
| Retain SSM Port Forward | ✅ |
| Retain encrypted backup | ✅ |
| Retain runtime | ✅ |

---

## Next Steps

1. ✅ Human Approve Actions 2 & 3 — **DONE** (2026-12-14 Asia/Tokyo JST)
2. **Execute** Actions 2 & 3 via AWS Console/CLI (commands above)
3. **Record** execution results below
4. **Proceed** to MVP V1.0 release gate

---

## Execution Results — CONFIRMED COMPLETE

### Action 2 Execution Result — ✅ SUCCESS

| Field | Value |
|-------|-------|
| Executed By | Project Owner (Human) |
| Timestamp | 2026-12-14 Asia/Tokyo (JST) |
| Command/Console Action | AWS Console → IAM → Users → hrm-demo-user → Permissions → Inline Policies → HRMCredentialRotationTemporary → Delete |
| Verification Output | `aws iam list-user-policies --user-name hrm-demo-user --region ap-northeast-1` → `HRMCredentialRotationTemporary` NOT listed |
| Status | ✅ SUCCESS |
| Notes | Inline policy removed; no IAM role was involved (corrected from plan) |

---

### Action 3 Execution Result — ✅ SUCCESS

| Field | Value |
|-------|-------|
| Executed By | Project Owner (Human) |
| Timestamp | 2026-12-14 Asia/Tokyo (JST) |
| Commands/Console Actions | AWS Console → Systems Manager → Parameter Store → Search `DEMO_*_PASSWORD` → Select 3 params → Delete |
| Verification Output | `aws ssm get-parameter --name "DEMO_ADMIN_PASSWORD" --region ap-northeast-1` → `ParameterNotFound` (same for MANAGER/EMPLOYEE) |
| Status | ✅ SUCCESS |
| Notes | All 3 demo seed SecureString parameters deleted |

---

## Final Security Cleanup Status

| Action | Status | Evidence |
|--------|--------|----------|
| 1. Rotate Manager password | ✅ COMPLETE | Human confirmed SSM update; BCrypt hash rotated |
| 2. Remove IAM inline policy | ✅ COMPLETE | Policy `HRMCredentialRotationTemporary` deleted from user `hrm-demo-user` |
| 3. Delete 3 seed params | ✅ COMPLETE | `DEMO_ADMIN_PASSWORD`, `DEMO_MANAGER_PASSWORD`, `DEMO_EMPLOYEE_PASSWORD` → `ParameterNotFound` |
| 4. Retain resources | ✅ CONFIRMED | Port Forward, Backup, JWT, DB, Runtime intact |

**Security Cleanup:** ✅ **CLOSED**

---

**Recorded per Standard.** No self-approval. Action 1 complete per Human approval. Actions 2 & 3 require explicit Human Approval.