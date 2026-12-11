"""Workspace restriction and secret protection for SDLC Agent MVP."""
import re
from pathlib import Path
from typing import Optional


class SecurityError(Exception):
    """Security violation error."""
    pass


class SecurityEnforcer:
    """Enforces workspace boundaries and secret protection."""

    # Patterns for secret detection/redaction (order matters - more specific first)
    SECRET_PATTERNS = [
        # Private keys (most specific)
        (re.compile(r'-----BEGIN (RSA |EC |DSA |OPENSSH )?PRIVATE KEY-----.*?-----END (RSA |EC |DSA |OPENSSH )?PRIVATE KEY-----', re.DOTALL), '[PRIVATE_KEY_REDACTED]'),
        # JWT tokens (three base64url parts separated by dots)
        (re.compile(r'eyJ[A-Za-z0-9_\-]+\.[A-Za-z0-9_\-]+\.[A-Za-z0-9_\-]+'), '[JWT_REDACTED]'),
        # Bearer tokens
        (re.compile(r'(?i)bearer\s+[A-Za-z0-9\-_=]{20,}'), 'Bearer [REDACTED]'),
        # API keys, tokens, secrets (skip values already redacted above)
        (re.compile(r'(?i)(api[_-]?key|secret|token|password|passwd|auth[_-]?key)\s*[:=]\s*(?!\[\w+_REDACTED\])\S+'), '[REDACTED]'),
        # Generic long alphanumeric strings (potential keys) - but not JWTs
        (re.compile(r'\b(?![A-Za-z0-9_\-]*\.)[A-Za-z0-9_\-]{32,}\b'), '[REDACTED]'),
    ]

    def __init__(self, workspace_root: Path, allowed_dirs: list[Path]):
        self.workspace_root = workspace_root.resolve()
        self.allowed_dirs = [d.resolve() for d in allowed_dirs]

    def validate_path(self, path: Path) -> Path:
        """Validate path is within workspace and allowed directories.

        Args:
            path: Path to validate

        Returns:
            Resolved path if valid

        Raises:
            SecurityError: If path is outside workspace or not in allowed dirs
        """
        try:
            resolved = path.resolve()
        except Exception as e:
            raise SecurityError(f"Invalid path: {path}") from e

        # Must be within workspace root
        try:
            resolved.relative_to(self.workspace_root)
        except ValueError:
            raise SecurityError(f"Path outside workspace: {path}")

        # Must be within allowed directories (if specified)
        if self.allowed_dirs:
            allowed = any(
                self._is_subpath(resolved, allowed_dir)
                for allowed_dir in self.allowed_dirs
            )
            if not allowed:
                raise SecurityError(f"Path not in allowed directories: {path}")

        # Check blocked patterns
        path_str = str(resolved)
        for pattern in [
            r'\.env$', r'secrets\.yaml$', r'\.git', r'node_modules',
            r'__pycache__', r'\.pyc$', r'\.venv', r'venv'
        ]:
            if re.search(pattern, path_str):
                raise SecurityError(f"Access to blocked path pattern: {path}")

        return resolved

    def _is_subpath(self, path: Path, parent: Path) -> bool:
        """Check if path is under parent directory."""
        try:
            path.relative_to(parent)
            return True
        except ValueError:
            return False

    def sanitize_output(self, content: str) -> str:
        """Redact potential secrets from output before LLM transmission.

        Args:
            content: Raw content to sanitize

        Returns:
            Sanitized content with secrets redacted
        """
        sanitized = content
        for pattern, replacement in self.SECRET_PATTERNS:
            sanitized = pattern.sub(replacement, sanitized)
        return sanitized

    def validate_file_size(self, path: Path, max_size_kb: int = 100) -> None:
        """Validate file size is within limits.

        Args:
            path: File path
            max_size_kb: Maximum size in KB

        Raises:
            SecurityError: If file exceeds size limit
        """
        size_kb = path.stat().st_size / 1024
        if size_kb > max_size_kb:
            raise SecurityError(f"File too large: {size_kb:.1f}KB > {max_size_kb}KB")