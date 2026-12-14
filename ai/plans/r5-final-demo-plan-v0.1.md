# R5 Final Demo Verification Plan

## Objective
Verify R5.1–R5.5 CORE integration works end-to-end before Human Review. Single demo run using ADK Workflow with Real LLM + SQLite persistence.

---

## Acceptance Criteria

| # | Criterion | Verification |
|---|---|---|
| 1 | Entrypoint starts | `adk run` or `adk web` launches agent |
| 2 | Main flow uses ADK Workflow | `agent.core.agent:run_workflow()` delegates to `sdlc_workflow.py` |
| 3 | Analysis → Approval → RD runs | Small input passes Analysis gate, pauses at Approval, resumes to RD |
| 4 | Real LLM call works | At least 1 LLM request + 1 tool call completes |
| 5 | Real tool executes | `list_files` or `read_file` returns actual FS data |
| 6 | SQLite restart/resume | Process restart with same `session_id` continues from `check_approval` |
| 7 | Approval gate enforced | Missing approval → BLOCKED (fail-closed) |
| 8 | Shared retry/quota works | Mock verification: `max_total_retries` budget consumed correctly |
| 9 | Token/call count recorded | Actual usage logged (not re-benchmarked) |
| 10 | No new blockers | Only fix items directly breaking demo flow |

---

## Demo Script

```python
# agent/scripts/demo_r5_final.py
# 1. Create temp workspace with minimal approval (Analysis only)
# 2. Run workflow: Analysis → (pause at Approval) → RD
# 3. Verify Real LLM + tool call
# 4. Kill process, restart with same session_id
# 5. Verify resume from check_approval (no re-run Analysis)
# 6. Verify shared retry budget on mock executor
```

---

## Constraints

- ✅ Short plan only
- ✅ No HRM/CI/CD changes
- ✅ No audit/retest full suite
- ✅ No R5.6 or M7.3 WP3
- ✅ Free Tier token limits respected
- ✅ 2 entrypoint failures = PENDING (if main flow works)
- ✅ Fix only demo-blocking issues
- ✅ Update project-status.md with final report

---

## Output

| Section | Content |
|---|---|
| Architecture | ADK Workflow + HITL + SQLite + Shared Retry |
| Optimization Results | R5.1 86% token reduction, R5.2 Workflow, R5.3 Persistence, R5.4 43% tool reduction, R5.5 Shared Retry |
| Demo Evidence | Actual tokens/calls, resume verification, gate enforcement |
| PASS/FAIL/PENDING | All criteria above |
| Status | Ready for Human Review |