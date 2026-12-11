"""list_files tool - List files in workspace matching pattern."""
from pathlib import Path
from typing import Optional
from .base import BaseTool, ToolResult, SecurityError


class ListFilesTool(BaseTool):
    """List files in workspace."""

    name = "list_files"
    description = "List files in workspace matching optional pattern"
    parameters = {
        "type": "object",
        "properties": {
            "path": {
                "type": "string",
                "description": "Relative path from workspace root (default: '.')"
            },
            "pattern": {
                "type": "string",
                "description": "Glob pattern to filter files (e.g., '*.py', '**/*.md')"
            },
            "max_results": {
                "type": "integer",
                "description": "Maximum number of results to return (default: 100)",
                "default": 100
            }
        },
        "required": []
    }

    async def execute_list_files(
        self,
        path: str = ".",
        pattern: Optional[str] = None,
        max_results: int = 100
    ) -> ToolResult:
        try:
            target_path = self._validate_path(self.workspace_root / path)

            if not target_path.exists():
                return ToolResult(False, error=f"Path not found: {path}")
            if not target_path.is_dir():
                return ToolResult(False, error=f"Path is not a directory: {path}")

            if pattern:
                files = list(target_path.rglob(pattern))
            else:
                files = list(target_path.rglob("*"))

            # Filter to files only, sort by modification time (newest first)
            files = [f for f in files if f.is_file()]
            files.sort(key=lambda f: f.stat().st_mtime, reverse=True)

            results = []
            for f in files[:max_results]:
                rel_path = f.relative_to(self.workspace_root)
                stat = f.stat()
                results.append({
                    "path": str(rel_path),
                    "size_bytes": stat.st_size,
                    "modified": stat.st_mtime,
                    "is_dir": False
                })

            return ToolResult(True, {
                "count": len(results),
                "total_matched": len(files),
                "files": results
            })

        except SecurityError as e:
            return ToolResult(False, error=str(e))
        except Exception as e:
            return ToolResult(False, error=f"List files failed: {e}")


def create_list_files_tool(workspace_root: Path, allowed_dirs: list[Path]):
    """Factory to create ListFilesTool instance."""
    tool = ListFilesTool(workspace_root, allowed_dirs)
    return tool