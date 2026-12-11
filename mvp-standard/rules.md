# MVP Rules

| Metadata | Value |
| --- | --- |
| Document ID | MVP-RULES |
| Version / Status | 0.1 / Proposed — inactive |
| Source | User M1.1 approval / M1.2, 2026-12-11 Asia/Tokyo |
| Domain / Owner | Login MVP support / Project Owner; creator: Codex |
| Related Documents | [Context and activation](context.md), [Workflow](workflow.md), [Review](review.md), [Global rules](../shared/global-rules.md) |

Inactive until Context activation; existing governance continues. Retain source safeguards; no new business decisions.

1. **Execute within scope.** Verify repository/branch/worktree, input revisions/approvals before writing. Execute authorized work with tools; preserve user changes. Repeat checks only for new impact; report actual evidence.
2. **No guessing.** Source all requirements/BR/AC. Missing or contradictory decisions go to Q&A with affected IDs and blocked scope. Stop dependent work; continue only independently authorized work. Proposed/Answered is not Confirmed. RD contains requirements only: no endpoint/schema/SQL/class/component/transaction or detailed security design.
3. **Approval.** Follow [Workflow](workflow.md). Human Requirement Approval is mandatory before any BD/DD. Design Review PASS + Human Approval is mandatory before Code. Code/Test review and Human Approval precede CI/CD handoff. Keep underlying Requirement, Q&A, RD, BD, DD, Code and Test subgates; grouping work does not waive them. AI PASS/self-check/CI green never grants Human Approval.
4. **Change control.** Every change needs proportional impact (business/API/data/security/test/infra/docs/dependencies), compatibility/risk/recovery and Trace. Approved baseline changes require scoped CR + IA + Human Approval before apply, then affected-content review/reapproval. Preserve history/record decisions under existing governance; never edit upstream to justify implementation.
5. **Git safety.** Check status/diff before and after work; operate only in assigned branch/files. No commit, push, merge, deploy, destructive reset, branch deletion, stash mutation or infrastructure action without explicit action/scope authorization. Artifact approval grants none of these permissions. Preserve unrelated source, old standards and CI/CD configuration.
6. **Security.** Reuse [security rules](../ai/rules/global/security-rules.md): no hardcoded/logged secrets, tokens, password hashes, sensitive PII; synthetic data only; inject secrets via approved providers. Backend validation, parameter binding, default-deny RBAC + Data Scope; UI not authorization. Preserve approved auth/password/lockout/audit policies; unresolved → Q&A. HTTPS in prod, CORS allowlist, security headers, least privilege. No unapproved external code/data transmission/integration.
7. **Architecture/data.** Preserve approved stack/domain boundaries. New dependency or architecture decision requires approval. All schema changes via Flyway, immutable applied migrations, `ddl-auto=validate`; no cross-domain writes. Migration design, backup/recovery and isolated verification precede deployment.
8. **Verification.** Derive expected results from approved AC/design, never code. Run relevant build/lint/unit/integration/E2E/security checks; normal, negative, boundary and authorization coverage as applicable. Record command, environment, revision, exit/result and artifact evidence. Skipped/unrun/unavailable is UNVERIFIED/NOT RUN/BLOCKED, never PASS. No lowering severity, changing expected results or hiding failures to pass.
9. **Execution control.** Preserve frozen CLAUDE.md CC-01–CC-08 and GLOBAL-AI-16–25 in [AI governance](../ai/rules/global/ai-governance-rules.md):
- CC-01/02/03/06/07/08: scope, context, verification, safety, reporting — items 1,2,3,8,5,3.
- **CC-04**: 180s no progress → stop. Same failure 2× no new evidence → method change with evidence or stop; timer not reset. Preserve state, no auto rollback; write Blocker Report to `ai/blockers/`; report BLOCKED — WAITING FOR HUMAN DECISION.
- **CC-05**: Correct shell/OS/tool syntax; check script syntax before run. Prefer verified commands; re-check target/params. File-based JSON for complex quoting; no unnecessary scripts. Missing checker → UNVERIFIED + report limit.
- GLOBAL-AI-16–25: Long tasks progressing exempt. Preserve state on stop.
10. **CI/CD.** Preserve [deployment rules](../ai/rules/phases/deployment-rules.md). Local Compose/health/migration/smoke first; build/lint/unit/integration/security scans/image checks before release. Critical/High security findings block. OIDC/secret provider, least privilege; manual approvals before staging/prod. Require approved Code/Test, immutable build, deployment design/runbook, env, migration/backup/tested rollback, explicit deploy auth. Record smoke/monitoring/release evidence, post-run review; never auto-provision AWS.

## Review and Human Approval
| Target | AI Review | Human Decision | Approver / Timestamp | Evidence / Scope |
| --- | --- | --- | --- | --- |
| MVP-RULES 0.1 | Pending Independent Review | Pending | Pending | M1 seven-file review; inactive |
