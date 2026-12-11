"""search_files tool - Search file content using Python stdlib (pathlib + re)."""
import re
import asyncio
from pathlib import Path
from typing import Optional
from .base import BaseTool, ToolResult, SecurityError


class SearchFilesTool(BaseTool):
    """Search file content using Python stdlib (pathlib + re)."""

    name = "search_files"
    description = "Search file content using Python stdlib (pathlib + re)"
    parameters = {
        "type": "object",
        "properties": {
            "pattern": {
                "type": "string",
                "description": "Regular expression pattern to search for"
            },
            "path": {
                "type": "string",
                "description": "Relative path from workspace root (default: '.')"
            },
            "glob": {
                "type": "string",
                "description": "Glob pattern to filter files (e.g., '*.py', '**/*.md')"
            },
            "max_results": {
                "type": "integer",
                "description": "Maximum number of matches to return (default: 50)",
                "default": 50
            },
            "context_lines": {
                "type": "integer",
                "description": "Number of context lines before/after match (default: 2)",
                "default": 2
            },
            "timeout_seconds": {
                "type": "integer",
                "description": "Search timeout in seconds (default: 10)",
                "default": 10
            }
        },
        "required": ["pattern"]
    }

    async def execute_search_files(
        self,
        pattern: str,
        path: str = ".",
        glob: Optional[str] = None,
        max_results: int = 50,
        context_lines: int = 2,
        timeout_seconds: int = 10
    ) -> ToolResult:
        try:
            target_path = self._validate_path(self.workspace_root / path)

            if not target_path.exists():
                return ToolResult(False, error=f"Path not found: {path}")

            # Compile regex
            try:
                regex = re.compile(pattern)
            except re.error as e:
                return ToolResult(False, error=f"Invalid regex pattern: {e}")

            # Find files to search
            if target_path.is_file():
                files = [target_path]
            else:
                if glob:
                    files = list(target_path.rglob(glob))
                else:
                    files = list(target_path.rglob("*"))
                files = [f for f in files if f.is_file()]

            # Filter blocked patterns
            filtered_files = []
            for f in files:
                path_str = str(f)
                blocked = False
                for bp in [r'\.env$', r'secrets\.yaml$', r'\.git', r'node_modules',
                          r'__pycache__', r'\.pyc$', r'\.venv', r'venv']:
                    if re.search(bp, path_str):
                        blocked = True
                        break
                if not blocked:
                    filtered_files.append(f)

            # Search with timeout
            matches = []

            async def search_file(file_path: Path):
                try:
                    content = file_path.read_text(encoding='utf-8')
                    lines = content.splitlines()

                    for i, line in enumerate(lines):
                        for match in regex.finditer(line):
                            start = max(0, i - context_lines)
                            end = min(len(lines), i + context_lines + 1)
                            context = lines[start:end]
                            rel_path = file_path.relative_to(self.workspace_root)
                            matches.append({
                                "file": str(rel_path),
                                "line_number": i + 1,
                                "match": match.group(),
                                "context": context
                            })
                            if len(matches) >= max_results:
                                return True
                    return False
                except UnicodeDecodeError:
                    return False
                except Exception:
                    return False

            # Process files with timeout
            try:
                for file_path in filtered_files:
                    if len(matches) >= max_results:
                        break
                    await asyncio.wait_for(search_file(file_path), timeout=timeout_seconds)
            except asyncio.TimeoutError:
                pass  # Return partial results

            return ToolResult(True, {
                "pattern": pattern,
                "count": len(matches),
                "matches": matches[:max_results]
            })

        except SecurityError as e:
            return ToolResult(False, error=str(e))
        except Exception as e:
            return ToolResult(False, error=f"Search files failed: {e}")


def create_search_files_tool(workspace_root: Path, allowed_dirs: list[Path]):
    """Factory to create SearchFilesTool instance."""
    tool = SearchFilesTool(workspace_root, allowed_dirs)
    return tool