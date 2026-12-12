"""SDLC Agent MVP - Tools Package.

M2.5: 4 ADK-compatible custom tools:
- list_files: List files in workspace
- read_file: Read file content with offset/limit
- search_files: Search file content using Python stdlib (pathlib + re)
- load_standard: Load MVP/Shared standard document by ID

M3: 1 additional tool for design workflow:
- save_document: Save document content to authorized paths only

M4: 2 additional tools for coding + testing workflow:
- code_tool: Create or edit source code files (backend/, frontend/, docs/)
- test_tool: Run tests (Maven for backend, npm/vitest/playwright for frontend)

M6: 1 additional tool for CI/CD workflow:
- ci_cd_tool: Trigger CI, check status, analyze results (mock mode)
"""
from pathlib import Path
from google.adk.tools import FunctionTool
from typing import Callable, Any

from .list_files import create_list_files_tool, ListFilesTool
from .read_file import create_read_file_tool, ReadFileTool
from .search_files import create_search_files_tool, SearchFilesTool
from .load_standard import create_load_standard_tool, LoadStandardTool
from .save_document import create_save_document_tool, SaveDocumentTool
from .code_tool import create_code_tool, CodeTool
from .test_tool import create_test_tool, TestTool
from .ci_cd_tool import create_ci_cd_tool, CICDTool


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
        save_doc_tool = create_save_document_tool(self.workspace_root, self.allowed_dirs)
        code_tool = create_code_tool(self.workspace_root, self.allowed_dirs)
        test_tool = create_test_tool(self.workspace_root, self.allowed_dirs)
        ci_cd_tool = create_ci_cd_tool(self.workspace_root, self.allowed_dirs)

        # Wrap as ADK FunctionTool using renamed methods to avoid duplicate 'execute' name
        self._function_tools['list_files'] = FunctionTool(func=list_tool.execute_list_files)
        self._function_tools['read_file'] = FunctionTool(func=read_tool.execute_read_file)
        self._function_tools['search_files'] = FunctionTool(func=search_tool.execute_search_files)
        self._function_tools['load_standard'] = FunctionTool(func=load_std_tool.execute_load_standard)
        self._function_tools['save_document'] = FunctionTool(func=save_doc_tool.execute_save_document)
        self._function_tools['code_tool'] = FunctionTool(func=code_tool.execute_code_tool)
        self._function_tools['test_tool'] = FunctionTool(func=test_tool.execute_test_tool)
        self._function_tools['ci_cd_tool'] = FunctionTool(func=ci_cd_tool.execute_ci_cd_tool)

        # Store raw tools for direct access
        self._tools['list_files'] = list_tool
        self._tools['read_file'] = read_tool
        self._tools['search_files'] = search_tool
        self._tools['load_standard'] = load_std_tool
        self._tools['save_document'] = save_doc_tool
        self._tools['code_tool'] = code_tool
        self._tools['test_tool'] = test_tool
        self._tools['ci_cd_tool'] = ci_cd_tool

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
    'SaveDocumentTool',
    'CodeTool',
    'TestTool',
    'CICDTool',
]