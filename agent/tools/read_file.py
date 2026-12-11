"""read_file tool - Read file content with optional offset/limit."""
from pathlib import Path
from typing import Optional
from .base import BaseTool, ToolResult, SecurityError


class ReadFileTool(BaseTool):
    """Read file content with optional offset/limit."""

    name = "read_file"
    description = "Read file content with optional offset and limit"
    parameters = {
        "type": "object",
        "properties": {
            "path": {
                "type": "string",
                "description": "Relative path from workspace root"
            },
            "offset": {
                "type": "integer",
                "description": "Line offset to start reading from (0-based, default: 0)",
                "default": 0
            },
            "limit": {
                "type": "integer",
                "description": "Maximum number of lines to read (default: all remaining)",
                "default": 0
            },
            "max_size_kb": {
                "type": "integer",
                "description": "Maximum file size in KB (default: 100)",
                "default": 100
            }
        },
        "required": ["path"]
    }

    async def execute_read_file(
        self,
        path: str,
        offset: int = 0,
        limit: int = 0,
        max_size_kb: int = 100
    ) -> ToolResult:
        try:
            target_path = self._validate_path(self.workspace_root / path)

            if not target_path.exists():
                return ToolResult(False, error=f"File not found: {path}")
            if not target_path.is_file():
                return ToolResult(False, error=f"Path is not a file: {path}")

            # Validate file size
            size_kb = target_path.stat().st_size / 1024
            if size_kb > max_size_kb:
                return ToolResult(False, error=f"File too large: {size_kb:.1f}KB > {max_size_kb}KB")

            content = target_path.read_text(encoding='utf-8')
            lines = content.splitlines()

            # Apply offset and limit
            if offset < 0:
                offset = 0
            if offset >= len(lines):
                return ToolResult(True, {
                    "path": path,
                    "total_lines": len(lines),
                    "content": "",
                    "offset": offset,
                    "lines_read": 0
                })

            end = offset + limit if limit > 0 else len(lines)
            selected_lines = lines[offset:end]

            return ToolResult(True, {
                "path": path,
                "total_lines": len(lines),
                "content": "\n".join(selected_lines),
                "offset": offset,
                "lines_read": len(selected_lines)
            })

        except SecurityError as e:
            return ToolResult(False, error=str(e))
        except UnicodeDecodeError:
            return ToolResult(False, error=f"File is not valid UTF-8: {path}")
        except Exception as e:
            return ToolResult(False, error=f"Read file failed: {e}")


def create_read_file_tool(workspace_root: Path, allowed_dirs: list[Path]):
    """Factory to create ReadFileTool instance."""
    tool = ReadFileTool(workspace_root, allowed_dirs)
    return tool