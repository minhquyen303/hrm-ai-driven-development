"""Minimal context/session management for SDLC Agent MVP."""
from dataclasses import dataclass, field
from typing import Optional
from datetime import datetime


@dataclass
class Message:
    role: str  # "user", "assistant", "system"
    content: str
    timestamp: datetime = field(default_factory=datetime.now)


class SessionManager:
    """Minimal in-memory session management for MVP.

    No persistence, no vector storage. Trims by turn count and token budget.
    """

    def __init__(self, max_turns: int = 20, max_tokens: int = 8000):
        self.history: list[Message] = []
        self.loaded_standards: dict[str, str] = {}
        self.max_turns = max_turns
        self.max_tokens = max_tokens

    def add_turn(self, role: str, content: str) -> None:
        """Add a message to history and trim if needed."""
        self.history.append(Message(role, content))
        self._trim_if_needed()

    def add_system_message(self, content: str) -> None:
        """Add a system message (not counted in turn limit)."""
        self.history.insert(0, Message("system", content))

    def get_context(self) -> str:
        """Get full conversation context as string."""
        return "\n".join(f"{m.role}: {m.content}" for m in self.history)

    def get_recent_context(self, turns: int) -> str:
        """Get recent N turns of context."""
        recent = self.history[-turns:] if turns > 0 else self.history
        return "\n".join(f"{m.role}: {m.content}" for m in recent)

    def mark_standard_loaded(self, standard_id: str, content: str) -> None:
        """Cache a loaded standard document."""
        self.loaded_standards[standard_id] = content

    def get_standard(self, standard_id: str) -> Optional[str]:
        """Get cached standard content."""
        return self.loaded_standards.get(standard_id)

    def _trim_if_needed(self) -> None:
        """Trim history by turn count and approximate token budget."""
        # Trim by turn count (keep system messages)
        system_msgs = [m for m in self.history if m.role == "system"]
        other_msgs = [m for m in self.history if m.role != "system"]

        if len(other_msgs) > self.max_turns:
            other_msgs = other_msgs[-self.max_turns:]

        # Reconstruct: system messages first, then recent history
        self.history = system_msgs + other_msgs

        # Rough token estimate: ~4 chars per token
        self._trim_by_tokens()

    def _trim_by_tokens(self) -> None:
        """Trim by approximate token budget."""
        system_msgs = [m for m in self.history if m.role == "system"]
        other_msgs = [m for m in self.history if m.role != "system"]

        total_chars = sum(len(m.content) for m in self.history)
        estimated_tokens = total_chars // 4

        if estimated_tokens > self.max_tokens:
            # Remove oldest non-system messages until under budget
            while other_msgs and estimated_tokens > self.max_tokens:
                removed = other_msgs.pop(0)
                estimated_tokens -= len(removed.content) // 4

            self.history = system_msgs + other_msgs

    def clear(self) -> None:
        """Clear session (keep system messages)."""
        system_msgs = [m for m in self.history if m.role == "system"]
        self.history = system_msgs
        self.loaded_standards.clear()