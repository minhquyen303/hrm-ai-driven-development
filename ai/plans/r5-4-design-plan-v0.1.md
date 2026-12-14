# R5.4 — Tool Optimization Design Plan

**Status**: PROPOSED — Waiting for Human Approval  
**Scope**: R5.4 only (Tool Optimization per R4 Phase 4)  
**Baseline**: R5.3 PASS (170/170 core tests), R4 ADK Native Architecture, R5.1 tool mapping  
**Date**: 2026-12-12 Asia/Tokyo  

---

## 1. Problem Statement (Current State)

| Component | Current (R5.3) | Issue |
|-----------|----------------|-------|
| Total tools | 8 tools (list, read, search, load_std, save_doc, code, test, ci_cd) | All registered, some phases over-provisioned |
| Tool schema | Full JSON schema for each FunctionTool | Redundant schema sent to LLM even when not needed |
| Workflow tool calls | LLM calls tools via FunctionTool wrapper | Some phases (load_context) don't need LLM tool calling |
| Phase mapping | `_get_phase_tools()` returns 5-6 tools/phase | Could be tighter (3-4 tools for analysis/RD) |
| Security | Per-tool workspace/allowed_dirs checks | Good - keep |

---

## 2. Target State (R5.4 Acceptance Criteria)

| Metric | Target | Source |
|--------|--------|--------|
| **Tool count per phase** | Analysis: 4, RD: 4, BD/DD: 5, Code: 5, Test: 5, CI/CD: 4 | R4 Priority 4 |
| **Schema reduction** | Only attach tools actually needed per workflow node | ADK native optimization |
| **Direct tool calls** | Workflow nodes call tools directly (no LLM) where possible | R5.4 scope |
| **Security preserved** | File boundaries, approval gates, quota tracking unchanged | MVP Rules |
| **All tests PASS** | 170+ existing + new tool optimization tests | R5.3 baseline |

---

## 3. Implementation Plan (Minimal Changes)

### 3.1 Files to Create/Modify

| File | Change | Rationale |
|------|--------|-----------|
| `agent/tools/__init__.py` | **MODIFY** `ToolRegistry` - add phase-aware `get_phase_tools()` method | Centralize tool selection logic |
| `agent/core/agent.py` | **MODIFY** `_get_phase_tools()` - delegate to `ToolRegistry` | Single source of truth |
| `agent/workflow/sdlc_workflow.py` | **MODIFY** `fn_load_context` - use tools directly, not via LLM | Reduce schema, direct calls |
| `agent/tests/test_r5_4_tools.py` | **CREATE** Mock tests: tool selection per phase, required tools present, unauthorized blocked | Acceptance criteria |

### 3.2 Tool Subset Optimization

| Phase | Current Tools (6) | Optimized Tools (4) | Removed |
|-------|-------------------|---------------------|---------|
| **Analysis** | list, read, search, load_std, save_doc | list, read, load_std, save_doc | search |
| **RD** | list, read, search, load_std, save_doc | list, read, load_std, save_doc | search |
| **BD/DD** | list, read, search, load_std, save_doc, code | list, read, load_std, save_doc, code | search |
| **Code** | list, read, search, code, test, load_std | list, read, code, test, load_std | search |
| **Test** | list, read, search, test, code, load_std | list, read, test, code, load_std | search |
| **CI/CD** | list, read, search, ci_cd, test | list, read, ci_cd, test | search |

**Rationale**: `search_files` is rarely needed in focused phase work; `list_files` + `read_file` cover most needs. Keep `search_files` as optional via explicit request.

### 3.3 Direct Tool Calls in Workflow

```python
# fn_load_context - currently uses MVPContextLoader (file reads)
# OPTIMIZATION: Use load_standard tool directly for standard loading
# No LLM tool calling overhead

# fn_check_approval - currently uses MVPRulesEnforcer (file reads)
# OPTIMIZATION: Could use tool if standardized, but current approach is fine
```

---

## 4. Mock Test Strategy (No LLM Required)

### 4.1 Test Cases

```python
# 1. Tool selection per phase
def test_analysis_phase_tools():
    tools = registry.get_phase_tools("analysis")
    assert set(tools) == {'list_files', 'read_file', 'load_standard', 'save_document'}

def test_code_phase_tools():
    tools = registry.get_phase_tools("code")
    assert set(tools) == {'list_files', 'read_file', 'code_tool', 'test_tool', 'load_standard'}

# 2. Required tools present
def test_required_tools_per_phase():
    # Analysis must have load_standard, save_document
    # Code must have code_tool, test_tool
    # CI/CD must have ci_cd_tool

# 3. Unauthorized tool execution blocked
def test_unauthorized_tool_blocked():
    # Tool registry rejects unknown tool names
    # Security checks in each tool (workspace boundaries)

# 4. Tool schema reduction
def test_tool_schema_size():
    # Verify FunctionTool schema only includes needed params
    # No redundant fields
```

### 4.2 Acceptance Tests

- [ ] All existing 170 tests PASS (M2.2-M7.3 + R5.2 + R5.3 regression)
- [ ] Tool count per phase matches optimized mapping
- [ ] Required tools present for each phase
- [ ] Unknown tool name rejected by executor
- [ ] Tool execution outside allowed_dirs blocked
- [ ] Direct tool calls work in workflow nodes
- [ ] No Real LLM/CI/CD calls

---

## 5. Rollback Plan (Per R4)

| Trigger | Action | Time |
|---------|--------|------|
| Tool selection breaks phase | Revert `_get_phase_tools()` to R5.3 logic | < 5 min |
| Workflow direct calls fail | Revert to MVPContextLoader/MVPRulesEnforcer | < 10 min |

---

## 6. Constraints & Non-Goals (Per User Directive)

| Constraint | Status |
|------------|--------|
| No bash unrestricted for tools | Enforced |
| No HRM/CI/CD, session, retry changes | Enforced |
| No Real LLM/CI/CD calls | Enforced |
| No R5.5 implementation | Explicit — STOP after R5.4 |
| Only FIX CORE blockers | Enforced |
| No audit/refactor outside scope | Enforced |
| Max token savings | Enforced |

---

## 7. Entrypoint Failure Assessment

**R5.3 Entry Point Failures**: 2 tests (`test_adk_run_entrypoint`, `test_adk_web_entrypoint`)  
**Root Cause**: Pre-existing ADK CLI/Web startup issues (not related to tool optimization)  
**Impact on Demo**: **NO BLOCK** - Core agent functionality (170 tests) works; entrypoints are CLI/Web UI only  
**Action**: Mark as PENDING (pre-existing), not a CORE blocker for R5.4

---

## 8. Approval

| Field | Value |
|-------|-------|
| Stage / Scope / Version | R5.4 Tool Optimization / ADK Native / 1.0 |
| Approver | Project Owner |
| Timestamp + Timezone | 2026-12-12 Asia/Tokyo |
| Decision | [ ] APPROVE  [ ] REJECT  [ ] REVISE |
| Review Link | `ai/plans/r5-4-design-plan-v0.1.md` |
| Evidence | R4 ADK Native Architecture Phase 4, R5.1 tool mapping, R5.3 PASS (170/170) |
| Exact Version / Scope | R5.4-TOOL-OPT v1.0 |

---

**Next**: Upon approval → Execute R5.4 implementation per plan above.  
**Blocker**: Without approval → R5.4 not initiated, R5.3 baseline continues.