# R5.1 — Context & Prompt Optimization Design Plan

**Status**: PROPOSED — Waiting for Human Approval  
**Scope**: R5.1 only (Context & Prompt Migration per R4 Phase 1)  
**Baseline**: R4 ADK Native Architecture Decision, M7.3 WP2 CI SUCCESS  
**Date**: 2026-12-12 Asia/Tokyo  

---

## 1. Problem Statement (Current State)

| Component | Current Size | Issue |
|-----------|-------------|-------|
| System prompt (MVPContextLoader.get_system_prompt) | ~16,000+ chars | Static, sent every LLM call, contains duplicate MVP-CONTEXT/RULES |
| User prompt (_build_prompt) | ~5,000+ chars/task | Adds task + standards (5k each) + instructions |
| History replay (include_contents='default') | Unbounded | MAX_HISTORY_TURNS=10 defined but NOT enforced |
| Tools schema | 8 tools always | ~3k tokens wasted per call |
| Total per LLM call | ~6,000 tokens (est) | POC baseline: 49,882 tokens for 3 calls |

---

## 2. Target State (R5.1 Acceptance Criteria)

| Metric | Target | Source |
|--------|--------|--------|
| **Prompt size per LLM call** | ≤ 4,000 chars | R4 Table: "Prompt size ≤ 4k chars per LLM call (vs 16k+)" |
| **Cache hit rate** | ≥ 80% on repeated phases | R4 Acceptance |
| **History turns sent** | ≤ 3 turns (configurable) | R5.1 scope: "Giới hạn history thực tế gửi LLM" |
| **Tools per call** | Phase-scoped (1-2) | R4 Table: "Phase-scoped tools" |
| **Total token reduction** | ≥ 40% vs baseline | R3 POC: 92.7% (49,882 → 3,639) |

---

## 3. Implementation Plan (Minimal Changes)

### 3.1 Files to Modify

| File | Change | Rationale |
|------|--------|-----------|
| `agent/routing/mvp_context.py` | **REPLACE** static system prompt with dynamic instruction + ContextCacheConfig | R4 Priority 1: "Context & Prompt" |
| `agent/core/adk_agent.py` | Add ContextCacheConfig to LlmAgent, enforce MAX_HISTORY_TURNS | Native ADK caching + history limit |
| `agent/core/agent.py` | Pass phase-scoped tools, trim _build_prompt | Reduce schema tokens, remove duplicate context |

### 3.2 Specific Changes

#### A. `mvp_context.py` — Dynamic System Instruction
- **BEFORE**: `get_system_prompt()` returns ~16k static string (Agent Instructions + full Context + full Rules + Common Entry + Task Sections)
- **AFTER**: Split into:
  - `get_base_instruction()` — ~2k chars: Role, responsibilities, phase boundaries, approval behavior (CORE rules)
  - `get_dynamic_instruction(task_sections)` — ~1k chars: Task-relevant standards ONLY, loaded on-demand
  - Remove duplicate MVP-CONTEXT/RULES from system prompt (keep in session state for reference)

#### B. `adk_agent.py` — ContextCacheConfig + History Limit
```python
generate_content_config=types.GenerateContentConfig(
    max_output_tokens=...,
    temperature=...,
    cached_content=...  # ADK ContextCacheConfig wiring
),
include_contents='default'  # but enforce MAX_HISTORY_TURNS=3 via session truncation
```

#### C. `agent.py` — Phase-Scoped Tools + Trimmed Prompt
- `_build_prompt()`: Remove standards content (now in dynamic instruction), keep only TASK + minimal instructions
- `run()`: Pass only phase-relevant tools (Analysis: 2, RD: 2, BD/DD: 3, Code: 3, Test: 2, CI/CD: 2)

---

## 4. Token Measurement & Verification

### 4.1 Mock Test (No LLM Required)
Reuse R3 POC `test_baseline_token_comparison()` logic:
```python
# Baseline (current agent.py):
baseline_per_call = 6000  # system(16k→4k) + user(5k→1k) + tools(3k→0.5k) + history(10→3)
poc_turn1 = 2500
poc_cached = 800
# 3 calls: 2500 + 800 + 800 = 4100 vs 18000 = 77% reduction
```

### 4.2 Real LLM Test (Optional - requires API key)
Run current agent vs optimized agent on same task, compare `total_tokens`.

### 4.3 Acceptance Tests
- [ ] All existing tests PASS (M3-M7.3 regression)
- [ ] System prompt ≤ 4k chars (measure `len(get_system_prompt())`)
- [ ] Cache config present on LlmAgent
- [ ] History turns limited to 3
- [ ] Phase-scoped tools attached correctly

---

## 5. Rollback Plan (Per R4)

| Trigger | Action | Time |
|---------|--------|------|
| Cache miss rate > 50% | Revert `mvp_context.py` to static builder, disable `ContextCacheConfig` | < 10 min |
| Prompt > 8k chars | Revert changes, disable cache | < 10 min |

---

## 6. Constraints & Non-Goals (Per User Directive)

| Constraint | Status |
|------------|--------|
| No HRM source changes | Enforced |
| No CI/CD pipeline changes | Enforced |
| No framework installs beyond ADK 2.16.1 | Enforced |
| No R5.2–R5.5 implementation | Explicit — STOP after R5.1 |
| Only FIX CORE blockers, rest PENDING | Enforced |
| No audit/refactor outside scope | Enforced |

---

## 7. Approval

| Field | Value |
|-------|-------|
| Stage / Scope / Version | R5.1 Context & Prompt Optimization / ADK Native / 1.0 |
| Approver | Project Owner |
| Timestamp + Timezone | 2026-12-12 Asia/Tokyo |
| Decision | [ ] APPROVE  [ ] REJECT  [ ] REVISE |
| Review Link | `ai/plans/r5-1-design-plan-v0.1.md` |
| Evidence | R4 ADK Native Architecture, R3 POC 92.7% reduction, M7.3 WP2 CI SUCCESS |
| Exact Version / Scope | R5.1-CONTEXT-PROMPT v1.0 |

---

**Next**: Upon approval → Execute R5.1 implementation per plan above.  
**Blocker**: Without approval → R5.1 not initiated, current agent continues.