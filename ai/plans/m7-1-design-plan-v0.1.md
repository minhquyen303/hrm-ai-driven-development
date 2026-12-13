# M7.1 Minimum Design Plan — Real LLM Integration

| Metadata | Giá trị |
|---|---|
| Document ID | PLAN-M7-1-REAL-LLM |
| Version | 0.1 |
| Status | Draft |
| Scope | Replace mock executor with real ADK + Gemini Free Tier calls; verify 1 request + 1 tool call |
| Constraints | CORE blocker only; no audit/refactor M0-M6; no CI/CD/HRM changes |

---

## 1. Current State

- Tests mock `BoundedExecutor` → returns `MagicMock()` → no real LLM call
- `agent/config/.env` has `GEMINI_API_KEY` (Free Tier)
- ADK runtime (`adk_agent.py`) already implements:
  - `Gemini` model with `vertexai=False`
  - `InMemorySessionService` for multi-turn
  - Quota tracker (RPM/TPM)
  - Secret redaction in callbacks
  - Tool registry with 7 custom tools

## 2. Blocker: Test Mocks

All M3-M6 tests use `patch('core.agent.BoundedExecutor')` → mocks `execute()`.
**Only CORE change needed:** Remove mock in demo/verification flow; keep mocks for unit tests.

## 3. Plan

| Step | Action | File |
|---|---|---|
| 1 | Verify ADK executor works with real API key (manual) | — |
| 2 | Add `real_llm` flag to `SDLCBaseAgent` to opt-in real calls | `agent/core/agent.py` |
| 3 | Create demo script: 1 LLM request + 1 tool call (`list_files`) | `agent/scripts/demo_real_llm.py` |
| 4 | Run demo, capture evidence | — |
| 5 | Update project-status.md with M7.1 completion | `ai/context/project-status.md` |

## 4. No Changes To

- Unit tests (M3-M6) — keep mocks for isolation
- HRM code, CI/CD, deployment
- M7.2 (multi-agent, etc.)

## 5. Acceptance

- Demo script runs: real LLM response + tool call visible
- API key redacted in output
- Quota respected (RPM/TPM)
- project-status.md updated