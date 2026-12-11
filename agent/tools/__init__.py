"""SDLC Agent MVP - Tools Package.

M2.5: 4 ADK-compatible custom tools:
- list_files: List files in workspace
- read_file: Read file content with offset/limit
- search_files: Search file content using Python stdlib (pathlib + re)
- load_standard: Load MVP/Shared standard document by ID
"""
from pathlib import Path
from google.adk.tools import FunctionTool
from typing import Callable, Any

from .list_files import create_list_files_tool, ListFilesTool
from .read_file import create_read_file_tool, ReadFileTool
from .search_files import create_search_files_tool, SearchFilesTool
from .load_standard import create_load_standard_tool, LoadStandardTool


class ToolRegistry:
    """Registry for ADK-compatible custom tools."""

    def __init__(self, workspace_root: Path, allowed_dirs: list[Path]):
        self.workspace_root = workspace_root
        self.allowed_dirs = allowed_dirs
        self._tools: dict[str, Any] = {}
        self._function_tools: dict[str, FunctionTool] = {}
        self._init_tools()

    def _init_tools(self):
        """Initialize all custom tools."""
        # Create tool instances
        list_tool = create_list_files_tool(self.workspace_root, self.allowed_dirs)
        read_tool = create_read_file_tool(self.workspace_root, self.allowed_dirs)
        search_tool = create_search_files_tool(self.workspace_root, self.allowed_dirs)
        load_std_tool = create_load_standard_tool(self.workspace_root, self.allowed_dirs)

        # Wrap as ADK FunctionTool using renamed methods to avoid duplicate 'execute' name
        self._function_tools['list_files'] = FunctionTool(func=list_tool.execute_list_files)
        self._function_tools['read_file'] = FunctionTool(func=read_tool.execute_read_file)
        self._function_tools['search_files'] = FunctionTool(func=search_tool.execute_search_files)
        self._function_tools['load_standard'] = FunctionTool(func=load_std_tool.execute_load_standard)

        # Store raw tools for direct access
        self._tools['list_files'] = list_tool
        self._tools['read_file'] = read_tool
        self._tools['search_files'] = search_tool
        self._tools['load_standard'] = load_std_tool

    def get_function_tools(self) -> list[FunctionTool]:
        """Get all tools as ADK FunctionTool list."""
        return list(self._function_tools.values())

    def get_tool(self, name: str):
        """Get raw tool instance by name."""
        return self._tools.get(name)

    def get_function_tool(self, name: str):
        """Get ADK FunctionTool by name."""
        return self._function_tools.get(name)

    def list_tools(self) -> list[str]:
        """List available tool names."""
        return list(self._tools.keys())


def create_tool_registry(workspace_root: Path, allowed_dirs: list[Path]) -> ToolRegistry:
    """Factory to create ToolRegistry."""
    return ToolRegistry(workspace_root, allowed_dirs)


__all__ = [
    'ToolRegistry',
    'create_tool_registry',
    'ListFilesTool',
    'ReadFileTool',
    'SearchFilesTool',
    'LoadStandardTool',
]