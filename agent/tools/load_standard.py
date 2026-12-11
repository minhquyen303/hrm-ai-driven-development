"""load_standard tool - Load MVP/Shared standard document by ID."""
from pathlib import Path
from typing import Optional
from .base import BaseTool, ToolResult, SecurityError
from routing.standard_loader import StandardLoader, create_standard_loader


class LoadStandardTool(BaseTool):
    """Load MVP/Shared standard document by ID."""

    name = "load_standard"
    description = "Load MVP/Shared standard document by standard ID"
    parameters = {
        "type": "object",
        "properties": {
            "standard_id": {
                "type": "string",
                "description": "Standard identifier (e.g., 'MVP-CONTEXT', 'RD-STD', 'SHARED-TECH')"
            },
            "section": {
                "type": "string",
                "description": "Optional section reference (e.g., '4-6', '5') to extract"
            },
            "use_cache": {
                "type": "boolean",
                "description": "Use cached content if available (default: true)",
                "default": True
            }
        },
        "required": ["standard_id"]
    }

    def __init__(self, workspace_root: Path, allowed_dirs: list[Path]):
        super().__init__(workspace_root, allowed_dirs)
        self.loader = create_standard_loader(workspace_root)
        self._cache: dict[str, str] = {}

    async def execute_load_standard(
        self,
        standard_id: str,
        section: Optional[str] = None,
        use_cache: bool = True
    ) -> ToolResult:
        try:
            cache_key = f"{standard_id}:{section or 'full'}"

            if use_cache and cache_key in self._cache:
                return ToolResult(True, {
                    "standard_id": standard_id,
                    "section": section,
                    "content": self._cache[cache_key],
                    "cached": True
                })

            content = self.loader.load(standard_id)

            if section:
                content = self.loader.extract_section(content, section)

            self._cache[cache_key] = content

            return ToolResult(True, {
                "standard_id": standard_id,
                "section": section,
                "content": content,
                "cached": False
            })

        except FileNotFoundError as e:
            return ToolResult(False, error=str(e))
        except Exception as e:
            return ToolResult(False, error=f"Load standard failed: {e}")


def create_load_standard_tool(workspace_root: Path, allowed_dirs: list[Path]):
    """Factory to create LoadStandardTool instance."""
    tool = LoadStandardTool(workspace_root, allowed_dirs)
    return tool