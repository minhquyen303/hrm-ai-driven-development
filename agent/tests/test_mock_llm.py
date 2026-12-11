"""Mock LLM tests for SDLC Agent MVP - no API calls required.

Run with:
    pytest agent/tests/test_mock_llm.py -v
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import pytest
from unittest.mock import MagicMock, AsyncMock, patch


class TestConfigLoading:
    """Test configuration loading."""

    def test_load_config_from_yaml(self, tmp_path, monkeypatch):
        """Test loading agent config from YAML."""
        # Create minimal config
        config_dir = tmp_path / "config"
        config_dir.mkdir()

        config_file = config_dir / "agent.yaml"
        config_file.write_text("""
agent:
  name: "test-agent"
  version: "0.1.0"
  description: "Test"
model:
  provider: "gemini"
  name: "gemini-3.5-flash-lite"
  temperature: 0.1
  max_output_tokens: 4000
mvp_standard:
  path: "../mvp-standard"
  common_entry: []
execution:
  max_retries: 3
  base_delay_seconds: 2
  max_tokens_per_call: 4000
  quota_rpm: 15
  quota_tpm: 250000
security:
  workspace_root: ".."
  allowed_dirs: ["mvp-standard"]
  blocked_patterns: [".env"]
session:
  max_turns: 20
  max_tokens: 8000
""")

        # Mock the config path
        import core.config as config_module
        original_load = config_module.load_config

        def mock_load(path=None):
            return original_load(config_file)

        monkeypatch.setattr(config_module, 'load_config', mock_load)

        from core.config import load_config
        cfg = load_config()

        assert cfg.name == "test-agent"
        assert cfg.model.name == "gemini-3.5-flash-lite"
        assert cfg.execution.max_retries == 3

    def test_env_var_model_override(self, tmp_path, monkeypatch):
        """Test GEMINI_MODEL env var overrides config."""
        config_dir = tmp_path / "config"
        config_dir.mkdir()

        config_file = config_dir / "agent.yaml"
        config_file.write_text("""
agent:
  name: "test-agent"
  version: "0.1.0"
  description: "Test"
model:
  provider: "gemini"
  name: "${GEMINI_MODEL:-gemini-3.5-flash-lite}"
  temperature: 0.1
  max_output_tokens: 4000
mvp_standard:
  path: "../mvp-standard"
  common_entry: []
execution:
  max_retries: 3
  base_delay_seconds: 2
  max_tokens_per_call: 4000
  quota_rpm: 15
  quota_tpm: 250000
security:
  workspace_root: ".."
  allowed_dirs: ["mvp-standard"]
  blocked_patterns: [".env"]
session:
  max_turns: 20
  max_tokens: 8000
""")

        import core.config as config_module
        original_load = config_module.load_config

        def mock_load(path=None):
            return original_load(config_file)

        monkeypatch.setattr(config_module, 'load_config', mock_load)
        monkeypatch.setenv('GEMINI_MODEL', 'gemini-3.8-flash')

        from core.config import load_config
        cfg = load_config()

        assert cfg.model.name == "gemini-3.8-flash"


class TestSessionManagement:
    """Test session management."""

    def test_add_turns(self):
        """Test adding turns to session."""
        from core.session import SessionManager

        session = SessionManager(max_turns=5, max_tokens=1000)

        session.add_turn("user", "Hello")
        session.add_turn("assistant", "Hi there")
        session.add_turn("user", "How are you?")

        assert len([m for m in session.history if m.role != "system"]) == 3

    def test_turn_trimming(self):
        """Test turn count trimming."""
        from core.session import SessionManager

        session = SessionManager(max_turns=3, max_tokens=10000)

        for i in range(5):
            session.add_turn("user", f"Message {i}")
            session.add_turn("assistant", f"Response {i}")

        # Should keep only last 3 turns (6 messages)
        non_system = [m for m in session.history if m.role != "system"]
        assert len(non_system) <= 6  # 3 turns = 6 messages max

    def test_standard_caching(self):
        """Test standard document caching."""
        from core.session import SessionManager

        session = SessionManager()

        session.mark_standard_loaded("MVP-CONTEXT", "Context content")
        session.mark_standard_loaded("MVP-RULES", "Rules content")

        assert session.get_standard("MVP-CONTEXT") == "Context content"
        assert session.get_standard("MVP-RULES") == "Rules content"
        assert session.get_standard("UNKNOWN") is None


class TestSecurityEnforcer:
    """Test security enforcement."""

    def test_validate_path_within_workspace(self, tmp_path):
        """Test path validation allows workspace paths."""
        from core.security import SecurityEnforcer

        workspace = tmp_path / "workspace"
        workspace.mkdir()
        allowed = [workspace / "allowed"]
        allowed[0].mkdir()

        enforcer = SecurityEnforcer(workspace, allowed)

        # Valid path
        valid = workspace / "allowed" / "file.txt"
        valid.write_text("test")

        result = enforcer.validate_path(valid)
        assert result == valid.resolve()

    def test_validate_path_outside_workspace(self, tmp_path):
        """Test path validation rejects outside paths."""
        from core.security import SecurityEnforcer, SecurityError

        workspace = tmp_path / "workspace"
        workspace.mkdir()
        outside = tmp_path / "outside"
        outside.mkdir()

        enforcer = SecurityEnforcer(workspace, [])

        with pytest.raises(SecurityError):
            enforcer.validate_path(outside / "file.txt")

    def test_sanitize_api_key(self):
        """Test API key redaction."""
        from core.security import SecurityEnforcer

        enforcer = SecurityEnforcer(Path("."), [])

        content = "My API key is sk-abcdefghijklmnopqrstuvwxyz123456"
        sanitized = enforcer.sanitize_output(content)

        assert "sk-abcdefghijklmnopqrstuvwxyz123456" not in sanitized
        assert "[REDACTED]" in sanitized

    def test_sanitize_jwt(self):
        """Test JWT redaction."""
        from core.security import SecurityEnforcer

        enforcer = SecurityEnforcer(Path("."), [])

        jwt = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiaWF0IjoxNTE2MjM5MDIyfQ.SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c"
        content = f"Token: {jwt}"
        sanitized = enforcer.sanitize_output(content)

        assert jwt not in sanitized
        assert "[JWT_REDACTED]" in sanitized

    def test_blocked_patterns(self, tmp_path):
        """Test blocked file patterns are rejected."""
        from core.security import SecurityEnforcer, SecurityError

        workspace = tmp_path / "workspace"
        workspace.mkdir()
        (workspace / ".env").write_text("SECRET=123")
        (workspace / "secrets.yaml").write_text("key: value")
        (workspace / "normal.txt").write_text("ok")

        enforcer = SecurityEnforcer(workspace, [workspace])

        # Blocked files should fail
        with pytest.raises(SecurityError):
            enforcer.validate_path(workspace / ".env")
        with pytest.raises(SecurityError):
            enforcer.validate_path(workspace / "secrets.yaml")

        # Normal file should work
        result = enforcer.validate_path(workspace / "normal.txt")
        assert result.name == "normal.txt"


class TestQuotaTracker:
    """Test quota tracking."""

    def test_quota_allows_within_limits(self):
        """Test quota allows calls within limits."""
        from core.execution import QuotaTracker

        tracker = QuotaTracker(rpm_limit=10, tpm_limit=1000)

        assert tracker.can_call() is True
        tracker.record_call(type('Usage', (), {'total_tokens': 100})())
        assert tracker.can_call() is True

    def test_quota_blocks_rpm(self):
        """Test quota blocks when RPM exceeded."""
        from core.execution import QuotaTracker

        tracker = QuotaTracker(rpm_limit=2, tpm_limit=1000)

        tracker.record_call(type('Usage', (), {'total_tokens': 100})())
        tracker.record_call(type('Usage', (), {'total_tokens': 100})())

        assert tracker.can_call() is False

    def test_quota_blocks_tpm(self):
        """Test quota blocks when TPM exceeded."""
        from core.execution import QuotaTracker

        tracker = QuotaTracker(rpm_limit=100, tpm_limit=150)

        tracker.record_call(type('Usage', (), {'total_tokens': 100})())
        tracker.record_call(type('Usage', (), {'total_tokens': 100})())

        assert tracker.can_call() is False

    def test_quota_remaining(self):
        """Test quota remaining calculations."""
        from core.execution import QuotaTracker

        tracker = QuotaTracker(rpm_limit=10, tpm_limit=1000)

        assert tracker.get_remaining_rpm() == 10
        assert tracker.get_remaining_tpm() == 1000

        tracker.record_call(type('Usage', (), {'total_tokens': 100})())

        assert tracker.get_remaining_rpm() == 9
        assert tracker.get_remaining_tpm() == 900


class TestStandardLoader:
    """Test standard document loading."""

    def test_load_standard(self, temp_repo_root):
        """Test loading standard by ID."""
        from routing.standard_loader import StandardLoader

        loader = StandardLoader(temp_repo_root)

        content = loader.load('MVP-CONTEXT')
        assert "MVP Context" in content

    def test_load_unknown_standard(self, temp_repo_root):
        """Test loading unknown standard raises error."""
        from routing.standard_loader import StandardLoader

        loader = StandardLoader(temp_repo_root)

        with pytest.raises(FileNotFoundError):
            loader.load('UNKNOWN-STANDARD')

    def test_common_entry(self, temp_repo_root):
        """Test common entry loading."""
        from routing.standard_loader import StandardLoader

        loader = StandardLoader(temp_repo_root)

        common = loader.load_common_entry()

        assert 'MVP-CONTEXT' in common
        assert 'MVP-RULES' in common
        assert 'SHARED-README' in common
        assert 'SHARED-GLOBAL-RULES' in common


class TestAgentCore:
    """Test agent core functionality (mocked)."""

    @pytest.mark.asyncio
    async def test_agent_initialization(self, agent_config, temp_repo_root):
        """Test agent initializes correctly."""
        # Patch where it's used (core.agent imported it by value); patching
        # core.execution while core.agent is first imported would bind the
        # MagicMock into core.agent.BoundedExecutor permanently.
        with patch('core.agent.BoundedExecutor') as mock_executor:
            mock_executor.return_value = MagicMock()

            from core.agent import SDLCBaseAgent

            agent = SDLCBaseAgent(config=agent_config, repo_root=temp_repo_root)

            assert agent.config == agent_config
            assert agent.repo_root == temp_repo_root
            assert agent.mvp_context is not None
            assert agent.mvp_rules is not None

    @pytest.mark.asyncio
    async def test_agent_run_success(self, agent_config, temp_repo_root, mock_genai, mock_gemini_response):
        """Test successful agent run with mocked LLM."""
        from core.agent import SDLCBaseAgent

        agent = SDLCBaseAgent(config=agent_config, repo_root=temp_repo_root)

        result = await agent.run("Test task")

        assert result.success is True
        assert result.content == "Mock response from Gemini"
        assert result.usage.total_tokens == 150

    @pytest.mark.asyncio
    async def test_agent_run_quota_exceeded(self, agent_config, temp_repo_root):
        """Test agent handles quota exceeded."""
        from core.agent import SDLCBaseAgent
        from core.execution import QuotaTracker

        agent = SDLCBaseAgent(config=agent_config, repo_root=temp_repo_root)

        # Exhaust quota
        agent.executor.quota_tracker = QuotaTracker(rpm_limit=0, tpm_limit=0)

        result = await agent.run("Test task")

        assert result.success is False
        assert result.execution_result.value == "quota_exceeded"
        assert "quota" in result.error.lower()


class TestMVPRules:
    """Test MVP Rules enforcement."""

    def test_check_scope_pass(self, temp_repo_root):
        """Test scope check passes for valid path."""
        from routing.mvp_rules import MVPRulesEnforcer

        enforcer = MVPRulesEnforcer(temp_repo_root)

        result = enforcer.check_scope(temp_repo_root / "mvp-standard" / "context.md")

        assert result.status.value == "pass"

    def test_check_scope_fail(self, temp_repo_root):
        """Test scope check fails for outside path."""
        from routing.mvp_rules import MVPRulesEnforcer

        enforcer = MVPRulesEnforcer(temp_repo_root)
        outside = temp_repo_root.parent / "outside"

        result = enforcer.check_scope(outside)

        assert result.status.value == "fail"

    def test_check_no_guessing(self, temp_repo_root):
        """Test guessing detection."""
        from routing.mvp_rules import MVPRulesEnforcer

        enforcer = MVPRulesEnforcer(temp_repo_root)

        # Clean content
        result = enforcer.check_no_guessing("This is a fact from the standard.")
        assert result.status.value == "pass"

        # Guessing content
        result = enforcer.check_no_guessing("I think this might work.")
        assert result.status.value == "need_human"

    def test_check_approval_gate(self, temp_repo_root):
        """Test approval gate checking."""
        from routing.mvp_rules import MVPRulesEnforcer

        enforcer = MVPRulesEnforcer(temp_repo_root)

        # With approval
        result = enforcer.check_approval_gate("BD/DD", True)
        assert result.status.value == "pass"

        # Without approval
        result = enforcer.check_approval_gate("BD/DD", False)
        assert result.status.value == "blocked"

    def test_check_security(self, temp_repo_root):
        """Test security violation detection."""
        from routing.mvp_rules import MVPRulesEnforcer

        enforcer = MVPRulesEnforcer(temp_repo_root)

        # Clean
        result = enforcer.check_security("Normal content here.")
        assert result.status.value == "pass"

        # With secret
        result = enforcer.check_security("API key: sk-1234567890abcdef1234567890abcdef")
        assert result.status.value == "fail"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])