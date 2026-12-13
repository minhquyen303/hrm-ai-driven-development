# M2 Architecture Plan — SDLC Agent MVP

| Metadata | Value |
| --- | --- |
| Document ID | PLAN-M2-ARCHITECTURE |
| Version / Status | 0.1 / Draft |
| Source | User M2.1 approval request, 2026-12-11 Asia/Tokyo; MVP Standard Active (post M1.4B merge) |
| Related Documents | `mvp-standard/context.md`, `mvp-standard/rules.md`, `mvp-standard/templates.md`, `mvp-standard/workflow.md`, `mvp-standard/review.md`, `shared/technical-standard.md`, `ai/context/tech-stack.md`, `ai/reviews/mvp-standard-m1.4b-post-merge-verification-v0.1.md` |
| Domain / Owner | D01 SDLC Agent Foundation / Project Owner; creator: Codex |

---

## 1. Architecture Overview

### 1.1 Business Objective
Build a **Single Agent** SDLC Agent MVP using **Python + Google ADK + Gemini API Free Tier** that supports Login MVP end-to-end through the MVP Standard governance. The agent operates locally via ADK CLI/Web, provides read-only workspace tools, and enforces MVP Standard routing/context/session/execution controls.

### 1.2 Scope (MVP)

| In Scope | Out of Scope / Deferred | Source / Decision |
| --- | --- | --- |
| Python ADK Agent with Gemini Free Tier | Multi-Agent, RAG, custom UI | M2 Plan approval |
| Local execution (ADK CLI/Web) | Cloud deployment, paid services | M2 Plan approval |
| Read-only tools: list_files, read_file, search_files, load_standard | Write/execute tools, code generation | M2 Plan approval |
| Context/Session Management (minimal) | Persistent long-term memory, vector DB | M2 Plan approval |
| Workspace restriction, secret protection | Real employee data, secret transmission to LLM | Security rules |
| Bounded LLM calls, retry, quota handling | Unbounded calls, auto-scaling | M2 Plan approval |
| Mock LLM tests + minimal live smoke test | Full integration test suite | M2 Plan approval |
| MVP Standard routing integration | SDLC workflow detail (M3/M4) | M2 Plan approval |

### 1.3 Constraints & Assumptions

| ID | Statement | Type | Status |
| --- | --- | --- | --- |
| CON-M2-01 | Gemini API Free Tier quota limits apply (RPM/TPM) | Constraint | Confirmed |
| CON-M2-02 | No paid services or real data; synthetic only | Constraint | Confirmed (GLOBAL-PROJ-04) |
| CON-M2-03 | No secrets/code/config sent to external LLM without Human Approval | Constraint | Confirmed (GLOBAL-AI-11) |
| CON-M2-04 | MVP Standard governance active post-M1.4B merge | Constraint | Verified |
| CON-M2-05 | Implementation branch: `feature/agent-foundation` (create after Plan Approval) | Constraint | M2 Plan scope |
| ASM-M2-01 | Google ADK Python SDK version compatible with Gemini Free Tier | Assumption | Pending verification |
| ASM-M2-02 | ADK CLI/Web provides sufficient local agent runtime | Assumption | Pending verification |

---

## 2. Technology Stack

### 2.1 Core Technologies

| Layer | Technology | Version | Purpose | Status |
| --- | --- | --- | --- | --- |
| **Agent Framework** | Google ADK (Agent Development Kit) | Latest stable | Agent runtime, loop, session, tool calling | Pending verification |
| **LLM Provider** | Gemini API (Free Tier) | `gemini-3.5-flash-lite` (default, via `GEMINI_MODEL` env var) | LLM inference | Verified stable Free Tier model per Google AI Studio 2026-12-11 |
| **Language** | Python | 3.11+ | Agent implementation | Confirmed |
| **CLI/Web Interface** | ADK built-in | — | Local agent interaction | Confirmed |
| **Configuration** | YAML/JSON + env vars | — | Agent config, secrets | Confirmed |
| **Testing** | pytest + pytest-mock | — | Mock LLM tests, smoke test | Confirmed |
| **Version Control** | Git + GitHub | — | Source control | Active |

### 2.2 ADK & Gemini Version Verification (Required Before M2.2)

| Check | Target | Evidence Required |
| --- | --- | --- |
| ADK Python package | `google-adk` on PyPI | `pip show google-adk` |
| ADK supports Gemini | ADK docs / source | Model configuration example |
| Gemini Free Tier models | `gemini-3.5-flash-lite` (primary), `gemini-3.8-flash`, `gemini-3.6-flash` | API docs / pricing page |
| ADK session/loop/tool APIs | ADK reference | Code samples for custom tools |

---

## 3. Folder Structure

```
hrm-ai-driven-development/
├── agent/                          # SDLC Agent MVP (new)
│   ├── __init__.py
│   ├── main.py                     # Entry point (ADK CLI/Web)
│   ├── config/
│   │   ├── agent.yaml              # Agent configuration
│   │   ├── tools.yaml              # Tool definitions
│   │   └── secrets.yaml.example    # Template (not committed)
│   ├── core/
│   │   ├── __init__.py
│   │   ├── agent.py                # Agent class with MVP Standard routing
│   │   ├── session.py              # Minimal context/session management
│   │   ├── execution.py            # Bounded LLM calls, retry, quota
│   │   └── security.py             # Workspace restriction, secret protection
│   ├── tools/
│   │   ├── __init__.py
│   │   ├── base.py                 # Base tool class
│   │   ├── list_files.py           # list_files tool
│   │   ├── read_file.py            # read_file tool
│   │   ├── search_files.py         # search_files tool
│   │   └── load_standard.py        # load_standard tool
│   ├── routing/
│   │   ├── __init__.py
│   │   ├── mvp_context.py          # MVP Context loader
│   │   ├── mvp_rules.py            # MVP Rules enforcer
│   │   └── standard_loader.py      # Standard document loader
│   └── tests/
│       ├── __init__.py
│       ├── conftest.py
│       ├── test_mock_llm.py        # Mock LLM tests
│       ├── test_tools.py           # Tool unit tests
│       └── test_smoke_live.py      # Minimal live smoke test
├── mvp-standard/                   # M1 deliverables (existing)
│   ├── context.md
│   ├── rules.md
│   ├── templates.md
│   ├── workflow.md
│   └── review.md
├── ai/                             # Governance (existing)
│   ├── approvals/
│   ├── reviews/
│   ├── templates/
│   └── context/
├── shared/                         # Shared standards (existing)
│   ├── technical-standard.md
│   └── ...
├── backend/                        # HRM Backend (existing)
├── frontend/                       # HRM Frontend (existing)
└── docs/                           # Documentation (existing)
```

---

## 4. Dependencies

### 4.1 Python Dependencies (agent/requirements.txt)

```text
# Core
google-adk==2.16.1                # ADK runtime (verified PyPI, Python >=3.11)
google-generativeai>=0.3.0        # Gemini API client
pyyaml>=6.0                       # Config parsing
python-dotenv>=1.0                # Env var loading

# Testing
pytest>=8.0
pytest-mock>=3.12
pytest-asyncio>=0.23

# Utilities
rich>=13.0                        # CLI output (optional)
```

### 4.2 Configuration Files

| File | Purpose | Managed By |
| --- | --- | --- |
| `agent/config/agent.yaml` | Agent name, model, instructions, tool list | M2.3 |
| `agent/config/tools.yaml` | Tool schemas, permissions, workspace root | M2.5 |
| `agent/config/secrets.yaml` | API keys (gitignored, from .example) | M2.2 |
| `.env` | Environment variables (gitignored) | M2.2 |

---

## 5. Component Design

### 5.1 Agent Core (`agent/core/agent.py`)

```python
class SDLCBaseAgent:
    """Single Agent with MVP Standard routing and execution control."""
    
    def __init__(self, config: AgentConfig):
        self.config = config
        self.session = SessionManager()
        self.executor = BoundedExecutor(config.llm)
        self.tools = ToolRegistry(config.tools)
        self.routing = MVPRouting(config.mvp_standard_path)
    
    async def run(self, task: str) -> AgentResult:
        # 1. Load MVP Context + Rules (Common Entry)
        await self.routing.load_common_entry()
        
        # 2. Determine task-relevant sections
        relevant = self.routing.resolve_task_scope(task)
        
        # 3. Execute with bounded LLM calls
        return await self.executor.execute_with_retry(
            task, relevant, self.tools, self.session
        )
```

**Key responsibilities:**
- Initialize ADK agent with Gemini model
- Enforce MVP Standard common entry (Context → Rules → Task sections)
- Delegate to bounded executor for LLM calls
- Manage session context (minimal: task, history, loaded standards)

### 5.2 Session Management (`agent/core/session.py`)

```python
class SessionManager:
    """Minimal context/session management for MVP."""
    
    def __init__(self, max_turns: int = 20, max_tokens: int = 8000):
        self.history: list[Message] = []
        self.loaded_standards: dict[str, str] = {}
        self.max_turns = max_turns
        self.max_tokens = max_tokens
    
    def add_turn(self, role: str, content: str) -> None:
        self.history.append(Message(role, content))
        self._trim_if_needed()
    
    def get_context(self) -> str:
        return "\n".join(f"{m.role}: {m.content}" for m in self.history)
    
    def mark_standard_loaded(self, standard_id: str, content: str) -> None:
        self.loaded_standards[standard_id] = content
```

**Minimal scope:** In-memory only, no persistence, no vector storage. Trim by turn count and token budget.

### 5.3 Execution Control (`agent/core/execution.py`)

```python
class BoundedExecutor:
    """Bounded LLM calls with retry and quota handling."""
    
    def __init__(self, llm_config: LLMConfig):
        self.llm = self._create_model(llm_config)
        self.max_retries = 3
        self.base_delay = 2.0  # seconds
        self.max_tokens_per_call = 4000
        self.quota_tracker = QuotaTracker(llm_config.free_tier_limits)
    
    async def execute_with_retry(
        self, task: str, context: str, tools: ToolRegistry, session: SessionManager
    ) -> AgentResult:
        # Check quota before call
        if not self.quota_tracker.can_call():
            raise QuotaExceededError("Free tier quota exceeded")
        
        for attempt in range(self.max_retries):
            try:
                result = await self._call_llm_with_tools(task, context, tools)
                self.quota_tracker.record_call(result.usage)
                return result
            except (RateLimitError, TimeoutError) as e:
                if attempt == self.max_retries - 1:
                    raise
                await asyncio.sleep(self.base_delay * (2 ** attempt))
        raise MaxRetriesExceededError()
```

**Key controls:**
- Max 3 retries with exponential backoff
- Quota tracking per Free Tier limits (RPM/TPM)
- Token budget per call
- No auto-rollback; preserve state, report BLOCKED on quota

### 5.4 Security (`agent/core/security.py`)

```python
class SecurityEnforcer:
    """Workspace restriction and secret protection."""
    
    def __init__(self, workspace_root: Path, allowed_paths: list[Path]):
        self.workspace_root = workspace_root.resolve()
        self.allowed_paths = [p.resolve() for p in allowed_paths]
    
    def validate_path(self, path: Path) -> Path:
        resolved = path.resolve()
        # Must be within workspace_root
        if not resolved.is_relative_to(self.workspace_root):
            raise SecurityError(f"Path outside workspace: {path}")
        # Must be within allowed_paths (if specified)
        if self.allowed_paths and not any(resolved.is_relative_to(p) for p in self.allowed_paths):
            raise SecurityError(f"Path not in allowed directories: {path}")
        return resolved
    
    def sanitize_output(self, content: str) -> str:
        # Redact potential secrets (API keys, tokens, passwords)
        patterns = [
            r'(?i)(api[_-]?key|secret|token|password)\s*[:=]\s*\S+',
            r'[A-Za-z0-9_-]{20,}',  # Potential tokens
        ]
        for pattern in patterns:
            content = re.sub(pattern, '[REDACTED]', content)
        return content
```

**Rules:**
- All file operations restricted to workspace root
- No access to `.env`, `secrets.yaml`, `.git`, `node_modules`, `__pycache__`
- Output sanitization before any LLM transmission
- No secrets sent to LLM (GLOBAL-AI-11)

### 5.5 Custom Tools (`agent/tools/`)

| Tool | Purpose | Parameters | Security |
| --- | --- | --- | --- |
| `list_files` | List files in workspace | `path: str`, `pattern: str?` | Validate path, no symlinks |
| `read_file` | Read file content | `path: str`, `offset: int?`, `limit: int?` | Validate path, size limit (100KB) |
| `search_files` | Search content (Python stdlib: `pathlib` + `re`) | `pattern: str`, `path: str?`, `glob: str?` | Validate path, timeout 10s, no external dependency |
| `load_standard` | Load MVP/Shared standard doc | `standard_id: str` | Cache in session, validate ID |

**Tool Interface (ADK-compatible):**
```python
class BaseTool:
    name: str
    description: str
    parameters: dict  # JSON Schema
    
    async def execute(self, **kwargs) -> ToolResult:
        # Validate, execute, return structured result
        pass
```

---

## 6. MVP Standard Integration

### 6.1 Routing (`agent/routing/`)

| Component | Responsibility |
| --- | --- |
| `mvp_context.py` | Load `mvp-standard/context.md`, parse routing table |
| `mvp_rules.py` | Enforce MVP Rules (scope, no-guessing, approval gates, etc.) |
| `standard_loader.py` | Load referenced standards (Analysis, RD, Shared) on demand |

### 6.2 Common Entry Enforcement

Per `mvp-standard/context.md` lines 24–29, every task must:
1. Read `shared/README.md` §4–6 (Global vs Phase scope, Mandatory reading order, Conflict resolution)
2. Read `shared/global-rules.md` §5 (10 common reads before phase rules)
3. Read `mvp-standard/context.md` and `mvp-standard/rules.md`

**Implementation:** `MVPRouting.load_common_entry()` loads and caches these; `resolve_task_scope(task)` returns only task-relevant additional sections.

---

## 7. Acceptance Criteria

| AC ID | Requirement | Verification |
| --- | --- | --- |
| AC-M2-01 | Agent starts via `adk run` or `adk web` | Manual smoke test |
| AC-M2-02 | MVP Standard common entry loads correctly | Unit test: verify 3 required reads |
| AC-M2-03 | Task routing resolves to correct sections | Unit test: sample tasks → expected sections |
| AC-M2-04 | `list_files` returns files within workspace | Unit test + integration test |
| AC-M2-05 | `read_file` reads content with offset/limit | Unit test + integration test |
| AC-M2-06 | `search_files` finds patterns with ripgrep | Unit test + integration test |
| AC-M2-07 | `load_standard` loads and caches standard docs | Unit test |
| AC-M2-08 | Workspace restriction blocks outside paths | Security test: attempt `/etc/passwd` |
| AC-M2-09 | Secret redaction works on output | Security test: inject fake key in output |
| AC-M2-10 | Bounded executor retries on rate limit | Mock test: simulate 429 → retry → success |
| AC-M2-11 | Quota tracker blocks when limit exceeded | Mock test: exceed RPM → QuotaExceededError |
| AC-M2-12 | Session trims history by turns/tokens | Unit test: 25 turns → trimmed to 20 |
| AC-M2-13 | Mock LLM tests pass without API calls | `pytest agent/tests/test_mock_llm.py` |
| AC-M2-14 | Live smoke test completes one task | `pytest agent/tests/test_smoke_live.py` (manual gate) |

---

## 8. Roadmap (M2.2–M2.8)

| Phase | Scope | Deliverable | Gate |
| --- | --- | --- | --- |
| **M2.2** | Setup + Gemini Integration | `agent/` scaffold, `requirements.txt`, config, ADK+Gemini verified | Environment ready, `adk --version` works |
| **M2.3** | Instructions | `agent/core/agent.py` with MVP routing, `agent.yaml` with instructions | Common entry loads; routing resolves |
| **M2.4** | Context/Session | `agent/core/session.py` with trim, cache | Session persists across turns; trim works |
| **M2.5** | Custom Tools | 4 tools in `agent/tools/` + registry | All 4 tools pass unit + security tests |
| **M2.6** | Execution Control | `agent/core/execution.py` + `security.py` | Retry/quota/redaction verified |
| **M2.7** | Integration Testing | Mock tests + live smoke test | All AC-M2-xx PASS |
| **M2.8** | Review/Git Integration | Code review, PR to main, merge | Independent Review PASS + Human Approval |

---

## 9. Git Strategy

| Aspect | Decision |
| --- | --- |
| **Branch** | `feature/agent-foundation` (create after M2 Plan Approval) |
| **Base** | `main` (currently at `9ac6143`) |
| **Commits** | Conventional commits per `GLOBAL-GIT-*` |
| **PR** | Single PR for M2.2–M2.7 deliverables |
| **CI** | Existing HRM CI (Frontend/Backend/Docker) — agent tests added as new job |
| **Review** | Independent Code Review PASS + Human Approval before merge |
| **Stash S5** | Preserved throughout (no pop/drop) |

---

## 10. Configuration

### 10.1 `agent/config/agent.yaml` (Draft)

```yaml
agent:
  name: "sdlc-agent-mvp"
  version: "0.1.0"
  description: "Single Agent SDLC Agent MVP for Login MVP support"

model:
  provider: "gemini"
  name: "${GEMINI_MODEL:-gemini-3.5-flash-lite}"  # Free Tier; configurable via GEMINI_MODEL env var
  temperature: 0.1
  max_output_tokens: 4000

mvp_standard:
  path: "../mvp-standard"
  common_entry:
    - "shared/README.md#4-6"
    - "shared/global-rules.md#5"
    - "mvp-standard/context.md"
    - "mvp-standard/rules.md"

execution:
  max_retries: 3
  base_delay_seconds: 2
  max_tokens_per_call: 4000
  quota_rpm: 15      # Free Tier estimate
  quota_tpm: 250000  # Free Tier estimate

security:
  workspace_root: ".."
  allowed_dirs:
    - "mvp-standard"
    - "shared"
    - "ai"
    - "docs"
  blocked_patterns:
    - ".env"
    - "secrets.yaml"
    - ".git"
    - "node_modules"
    - "__pycache__"
    - "*.pyc"
    - ".venv"
    - "venv"
```

### 10.2 `agent/config/tools.yaml` (Draft)

```yaml
tools:
  - name: "list_files"
    description: "List files in workspace matching pattern"
    enabled: true
    max_results: 100
  
  - name: "read_file"
    description: "Read file content with optional offset/limit"
    enabled: true
    max_size_kb: 100
  
  - name: "search_files"
    description: "Search file content using Python stdlib (pathlib + re)"
    enabled: true
    timeout_seconds: 10
    max_results: 50
  
  - name: "load_standard"
    description: "Load MVP/Shared standard document by ID"
    enabled: true
    cache_ttl_seconds: 3600
```

---

## 11. Traceability Matrix (10 Columns)

| Requirement | Q&A | RD / AC | BD | DD / API | Code / Migration | Test Case | Execution Result | Review / Approval Evidence | Coverage / Gap |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M2-Plan (this doc) | Pending | Pending | M2.3 | M2.4 | M2.5–M2.6 | M2.7 | NOT RUN | Plan Review Pending | Full M2 scope |
| AC-M2-01 to AC-M2-14 | — | M2.7 | — | — | M2.5–M2.6 | M2.7 | NOT RUN | Test Review Pending | All ACs |

---

## 12. Review & Human Approval Record

### 12.1 AI Review

| Review ID / Target Version | Result | Findings | Independent Reviewer / Date |
| --- | --- | --- | --- |
| Pending | Pending | Pending | Pending |

### 12.2 Human Approval

| Decision | Approver | Timestamp + Timezone | Exact Version / Scope | Evidence |
| --- | --- | --- | --- | --- |
| Pending | Project Owner | Pending | PLAN-M2-ARCHITECTURE 0.1 | Pending |

---

## 13. Blockers & Pending Items

| ID | Item | Type | Impact | Resolution |
| --- | --- | --- | --- | --- |
| PND-M2-01 | Exact Gemini Free Tier RPM/TPM limits | Pending | Quota tracker config (`agent.yaml` uses estimates) | Check Google AI Studio pricing page at M2.2 |
| PND-M2-02 | ADK CLI/Web local auth mechanism | Pending | `adk web` may need OAuth | Check ADK docs at M2.2 |
| PND-M2-03 | Python version compatibility (3.11 vs 3.12) | Pending | `agent/` runtime | Verify with ADK requirements at M2.2 |
| PND-M2-04 | ADK custom tool API: `BaseTool` vs `FunctionTool` vs `@tool` decorator | Pending | Tool implementation in M2.5 | Verify via ADK samples/source at M2.2 |
| PND-M2-05 | Model string format for ADK registry (direct string vs Vertex endpoint) | Pending | `agent.yaml` model specification | Verify via ADK models doc at M2.2 |
| PND-M2-06 | Live smoke test gate (manual vs auto) | Pending | CI integration for `test_smoke_live.py` | Define manual gate criteria at M2.7 |

> **Resolved Blockers (this revision):**
> - ~~BLK-M2-01~~: ADK `google-adk==2.16.1` pinned; Gemini `gemini-3.5-flash-lite` verified stable Free Tier (Google AI Studio 2026-12-11)
> - ~~BLK-M2-02~~: `search_files` uses Python stdlib (`pathlib` + `re`); no external `ripgrep` dependency

---

## 14. Report

| Field | Value |
| --- | --- |
| **Plan Path** | `ai/plans/m2-architecture-plan-v0.1.md` |
| **Architecture** | Python + Google ADK + Gemini Free Tier, Single Agent, Local, Read-only tools |
| **Steps** | M2.2 Setup → M2.3 Instructions → M2.4 Session → M2.5 Tools → M2.6 Execution → M2.7 Testing → M2.8 Review |
| **Acceptance** | 14 ACs (AC-M2-01 to AC-M2-14) covering routing, tools, security, execution, tests |
| **Blockers** | 0 (resolved: ADK/Gemini versions pinned, ripgrep removed) |
| **Pending** | 6 (Free Tier limits, ADK auth, Python version, tool API, model string, smoke test gate) |

---

**STOP — Waiting for Independent Plan Review.**