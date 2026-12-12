"""code_tool - Create or edit source code files within authorized workspace boundaries.

M4: Code Tool for implementing approved designs (DD → Code phase).
Writes to backend/, frontend/, docs/ directories with security enforcement.
"""
from pathlib import Path
from typing import Optional
from .base import BaseTool, ToolResult, SecurityError


class CodeTool(BaseTool):
    """Create or edit source code files within authorized workspace boundaries.

    M4: Code Tool for implementing approved designs
    within authorized workspace boundaries (backend/, frontend/, docs/).
    """

    name = "code_tool"
    description = "Create or edit source code file (backend/, frontend/, docs/)"
    parameters = {
        "type": "object",
        "properties": {
            "path": {
                "type": "string",
                "description": "Relative path from workspace root (e.g., backend/src/main/java/com/hrm/auth/Account.java)"
            },
            "content": {
                "type": "string",
                "description": "Source code content to write"
            },
            "overwrite": {
                "type": "boolean",
                "description": "Allow overwrite if file exists (default: false)",
                "default": False
            }
        },
        "required": ["path", "content"]
    }

    # Authorized code directories per project structure
    AUTHORIZED_DIRS = [
        "backend",
        "frontend",
        "docs",
    ]

    # Allowed file extensions for code files
    ALLOWED_EXTENSIONS = {
        # Backend
        ".java", ".kt", ".groovy", ".xml", ".yml", ".yaml", ".properties",
        ".sql", ".gradle", ".gradle.kts", ".toml",
        # Frontend
        ".ts", ".tsx", ".js", ".jsx", ".json", ".css", ".scss", ".html",
        ".vue", ".svelte",
        # Docs
        ".md", ".mdx", ".txt", ".adoc",
        # Config
        ".env.example", ".gitignore", ".editorconfig",
    }

    async def execute_code_tool(
        self,
        path: str,
        content: str,
        overwrite: bool = False
    ) -> ToolResult:
        try:
            target_path = self._validate_path(self.workspace_root / path)

            # Check if path is in authorized directories
            rel_path = target_path.relative_to(self.workspace_root)
            rel_str = rel_path.as_posix()

            authorized = any(
                rel_str.startswith(allowed_dir.rstrip('/') + '/')
                for allowed_dir in self.AUTHORIZED_DIRS
            )

            if not authorized:
                return ToolResult(False, error=f"Path not in authorized code directories: {path}. Allowed: {self.AUTHORIZED_DIRS}")

            # Check file extension
            suffix = target_path.suffix.lower()
            if suffix and suffix not in self.ALLOWED_EXTENSIONS:
                # Allow files without extension (e.g., Dockerfile, Makefile, Jenkinsfile)
                if suffix:
                    return ToolResult(False, error=f"File extension not allowed: {suffix}. Allowed: {sorted(self.ALLOWED_EXTENSIONS)}")

            # Check if file exists and overwrite not allowed
            if target_path.exists() and not overwrite:
                return ToolResult(False, error=f"File already exists: {path}. Use overwrite=true to replace.")

            # Create parent directories if needed
            target_path.parent.mkdir(parents=True, exist_ok=True)

            # Write content
            target_path.write_text(content, encoding='utf-8')

            return ToolResult(True, {
                "path": path,
                "size_bytes": len(content.encode('utf-8')),
                "lines": len(content.splitlines()),
                "overwritten": overwrite
            })

        except SecurityError as e:
            return ToolResult(False, error=str(e))
        except Exception as e:
            return ToolResult(False, error=f"Code tool failed: {e}")


def create_code_tool(workspace_root: Path, allowed_dirs: list[Path]):
    """Factory to create CodeTool instance."""
    tool = CodeTool(workspace_root, allowed_dirs)
    return tool