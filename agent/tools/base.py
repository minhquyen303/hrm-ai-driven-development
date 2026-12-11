"""Base tool class for SDLC Agent MVP custom tools."""
from typing import Any
from dataclasses import dataclass
from pathlib import Path


@dataclass
class ToolResult:
    """Result of a tool execution."""
    success: bool
    content: Any = None
    error: str | None = None


class BaseTool:
    """Base class for all custom tools."""

    name: str
    description: str
    parameters: dict  # JSON Schema

    def __init__(self, workspace_root: Path, allowed_dirs: list[Path]):
        self.workspace_root = workspace_root.resolve()
        self.allowed_dirs = [d.resolve() for d in allowed_dirs]

    def _validate_path(self, path: Path) -> Path:
        """Validate path is within workspace and allowed directories."""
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
        import re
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


class SecurityError(Exception):
    """Security violation error."""
    pass