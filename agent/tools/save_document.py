"""save_document tool - Save document content to authorized paths only."""
from pathlib import Path
from typing import Optional
from .base import BaseTool, ToolResult, SecurityError


class SaveDocumentTool(BaseTool):
    """Save document content to authorized paths only.

    M3: Document Tool for saving Analysis, RD, BD, DD documents
    within authorized workspace boundaries.
    """

    name = "save_document"
    description = "Save document content to authorized path (docs/analysis/, docs/rd/, docs/bd/, docs/design/)"
    parameters = {
        "type": "object",
        "properties": {
            "path": {
                "type": "string",
                "description": "Relative path from workspace root (e.g., docs/rd/REQ-D01-AUTH-LOGIN.md)"
            },
            "content": {
                "type": "string",
                "description": "Document content to save"
            },
            "overwrite": {
                "type": "boolean",
                "description": "Allow overwrite if file exists (default: false)",
                "default": False
            }
        },
        "required": ["path", "content"]
    }

    # Authorized document directories per phase
    AUTHORIZED_DIRS = [
        "docs/analysis",
        "docs/rd",
        "docs/bd",
        "docs/design",
        "docs/qa",
    ]

    async def execute_save_document(
        self,
        path: str,
        content: str,
        overwrite: bool = False
    ) -> ToolResult:
        try:
            target_path = self._validate_path(self.workspace_root / path)

            # Check if path is in authorized document directories
            rel_path = target_path.relative_to(self.workspace_root)
            rel_str = rel_path.as_posix()

            authorized = any(
                rel_str.startswith(allowed_dir.rstrip('/') + '/')
                for allowed_dir in self.AUTHORIZED_DIRS
            )

            if not authorized:
                return ToolResult(False, error=f"Path not in authorized document directories: {path}. Allowed: {self.AUTHORIZED_DIRS}")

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
            return ToolResult(False, error=f"Save document failed: {e}")


def create_save_document_tool(workspace_root: Path, allowed_dirs: list[Path]):
    """Factory to create SaveDocumentTool instance."""
    tool = SaveDocumentTool(workspace_root, allowed_dirs)
    return tool