"""Configuration loader for SDLC Agent MVP."""
import os
from pathlib import Path
from dataclasses import dataclass
from typing import Optional
import yaml
from dotenv import load_dotenv


@dataclass
class ModelConfig:
    provider: str
    name: str
    temperature: float
    max_output_tokens: int


@dataclass
class MVPStandardConfig:
    path: str
    common_entry: list[str]


@dataclass
class ExecutionConfig:
    max_retries: int
    base_delay_seconds: float
    max_tokens_per_call: int
    quota_rpm: int
    quota_tpm: int
    max_fix_loops: int = 3


@dataclass
class SecurityConfig:
    workspace_root: str
    allowed_dirs: list[str]
    blocked_patterns: list[str]


@dataclass
class SessionConfig:
    max_turns: int
    max_tokens: int


@dataclass
class AgentConfig:
    name: str
    version: str
    description: str
    model: ModelConfig
    mvp_standard: MVPStandardConfig
    execution: ExecutionConfig
    security: SecurityConfig
    session: SessionConfig


def load_config(config_path: Optional[Path] = None) -> AgentConfig:
    """Load agent configuration from YAML and environment."""
    if config_path is None:
        config_path = Path(__file__).parent.parent / "config" / "agent.yaml"

    # Load .env from agent root
    env_path = Path(__file__).parent.parent / "config" / ".env"
    if env_path.exists():
        load_dotenv(env_path)

    with open(config_path, 'r', encoding='utf-8') as f:
        raw = yaml.safe_load(f)

    # Resolve environment variables in model name
    model_name = raw['model']['name']
    if model_name.startswith('${') and model_name.endswith('}'):
        var_expr = model_name[2:-1]
        if ':-' in var_expr:
            var_name, default = var_expr.split(':-', 1)
            model_name = os.getenv(var_name, default)
        else:
            model_name = os.getenv(var_expr, model_name)

    return AgentConfig(
        name=raw['agent']['name'],
        version=raw['agent']['version'],
        description=raw['agent']['description'],
        model=ModelConfig(
            provider=raw['model']['provider'],
            name=model_name,
            temperature=raw['model']['temperature'],
            max_output_tokens=raw['model']['max_output_tokens'],
        ),
        mvp_standard=MVPStandardConfig(
            path=raw['mvp_standard']['path'],
            common_entry=raw['mvp_standard']['common_entry'],
        ),
        execution=ExecutionConfig(
            max_retries=raw['execution']['max_retries'],
            base_delay_seconds=raw['execution']['base_delay_seconds'],
            max_tokens_per_call=raw['execution']['max_tokens_per_call'],
            quota_rpm=raw['execution']['quota_rpm'],
            quota_tpm=raw['execution']['quota_tpm'],
            max_fix_loops=raw['execution'].get('max_fix_loops', 3),
        ),
        security=SecurityConfig(
            workspace_root=raw['security']['workspace_root'],
            allowed_dirs=raw['security']['allowed_dirs'],
            blocked_patterns=raw['security']['blocked_patterns'],
        ),
        session=SessionConfig(
            max_turns=raw['session']['max_turns'],
            max_tokens=raw['session']['max_tokens'],
        ),
    )


def get_gemini_api_key() -> Optional[str]:
    """Get Gemini API key from environment."""
    return os.getenv('GEMINI_API_KEY')