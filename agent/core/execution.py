"""Bounded LLM execution with retry and quota handling for SDLC Agent MVP."""
import asyncio
import time
from dataclasses import dataclass, field
from typing import Optional
from enum import Enum


class ExecutionError(Exception):
    """Base execution error."""
    pass


class QuotaExceededError(ExecutionError):
    """Free tier quota exceeded."""
    pass


class MaxRetriesExceededError(ExecutionError):
    """Maximum retries exceeded."""
    pass


class RateLimitError(ExecutionError):
    """Rate limit hit."""
    pass


class ExecutionResult(Enum):
    SUCCESS = "success"
    QUOTA_EXCEEDED = "quota_exceeded"
    MAX_RETRIES = "max_retries"
    ERROR = "error"


@dataclass
class LLMUsage:
    """Token usage tracking."""
    prompt_tokens: int = 0
    completion_tokens: int = 0
    total_tokens: int = 0

    def __add__(self, other: 'LLMUsage') -> 'LLMUsage':
        return LLMUsage(
            prompt_tokens=self.prompt_tokens + other.prompt_tokens,
            completion_tokens=self.completion_tokens + other.completion_tokens,
            total_tokens=self.total_tokens + other.total_tokens,
        )


@dataclass
class AgentResult:
    """Result of agent execution."""
    success: bool
    content: str
    usage: LLMUsage = field(default_factory=LLMUsage)
    error: Optional[str] = None
    execution_result: ExecutionResult = ExecutionResult.SUCCESS
    retries: int = 0


class QuotaTracker:
    """Tracks API quota usage for Free Tier limits."""

    def __init__(self, rpm_limit: int = 15, tpm_limit: int = 250000):
        self.rpm_limit = rpm_limit
        self.tpm_limit = tpm_limit
        self.request_timestamps: list[float] = []
        self.token_usage_minute: list[tuple[float, int]] = []  # (timestamp, tokens)
        self.token_usage_hour: list[tuple[float, int]] = []

    def _clean_old(self, now: float) -> None:
        """Remove entries older than 1 hour."""
        cutoff = now - 3600
        self.request_timestamps = [t for t in self.request_timestamps if t > cutoff]
        self.token_usage_minute = [(t, tok) for t, tok in self.token_usage_minute if t > now - 60]
        self.token_usage_hour = [(t, tok) for t, tok in self.token_usage_hour if t > cutoff]

    def can_call(self) -> bool:
        """Check if we can make a request within quota."""
        now = time.time()
        self._clean_old(now)

        # Check RPM
        recent_requests = sum(1 for t in self.request_timestamps if t > now - 60)
        if recent_requests >= self.rpm_limit:
            return False

        # Check TPM
        recent_tokens = sum(tok for t, tok in self.token_usage_minute)
        if recent_tokens >= self.tpm_limit:
            return False

        return True

    def record_call(self, usage: LLMUsage, *, count_request: bool = True) -> None:
        """Record a completed API call."""
        now = time.time()
        if count_request:
            self.request_timestamps.append(now)
        self.token_usage_minute.append((now, usage.total_tokens))
        self.token_usage_hour.append((now, usage.total_tokens))

    def get_remaining_rpm(self) -> int:
        """Get remaining requests per minute."""
        now = time.time()
        self._clean_old(now)
        recent = sum(1 for t in self.request_timestamps if t > now - 60)
        return max(0, self.rpm_limit - recent)

    def get_remaining_tpm(self) -> int:
        """Get remaining tokens per minute."""
        now = time.time()
        self._clean_old(now)
        recent = sum(tok for t, tok in self.token_usage_minute)
        return max(0, self.tpm_limit - recent)


class BoundedExecutor:
    """Compatibility entrypoint; all execution delegates to the ADK runtime."""

    def __new__(cls, *args, **kwargs):
        from core.adk_agent import ADKBoundedExecutor
        return ADKBoundedExecutor(*args, **kwargs)
