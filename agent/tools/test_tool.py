"""test_tool - Run tests and return structured results.

M4: Test Tool for executing tests (Maven, npm/vitest/playwright)
and returning structured results for the FIX loop.
"""
import asyncio
import subprocess
import json
import re
from pathlib import Path
from typing import Optional, List, Dict, Any
from dataclasses import dataclass, asdict
from .base import BaseTool, ToolResult, SecurityError


@dataclass
class TestCaseResult:
    """Individual test case result."""
    class_name: str
    method_name: str
    status: str  # PASS, FAIL, ERROR, SKIPPED
    duration_ms: int
    error_message: str = ""


@dataclass
class TestRunResult:
    """Aggregated test run result."""
    success: bool
    summary: str
    details: List[TestCaseResult]
    build_output: str
    exit_code: int


class TestTool(BaseTool):
    """Run tests and return structured results.

    M4: Test Tool for executing backend (Maven) and frontend (npm/vitest/playwright) tests.
    """

    name = "test_tool"
    description = "Run tests (Maven for backend, npm/vitest/playwright for frontend) and return structured results"
    parameters = {
        "type": "object",
        "properties": {
            "project": {
                "type": "string",
                "enum": ["backend", "frontend", "all"],
                "description": "Project to test: backend, frontend, or all"
            },
            "target": {
                "type": "string",
                "description": "Specific test target (e.g., AccountServiceTest for Maven, or test file path for npm)",
                "default": ""
            },
            "profile": {
                "type": "string",
                "description": "Maven profile to activate (e.g., integration for Testcontainers)",
                "default": ""
            },
            "timeout_seconds": {
                "type": "integer",
                "description": "Timeout in seconds (default: 120)",
                "default": 120
            }
        },
        "required": ["project"]
    }

    def __init__(self, workspace_root: Path, allowed_dirs: list[Path]):
        super().__init__(workspace_root, allowed_dirs)
        self.repo_root = workspace_root.parent.parent  # Go up to repo root

    async def execute_test_tool(
        self,
        project: str,
        target: str = "",
        profile: str = "",
        timeout_seconds: int = 120
    ) -> ToolResult:
        try:
            if project == "backend":
                return await self._run_backend_tests(target, profile, timeout_seconds)
            elif project == "frontend":
                return await self._run_frontend_tests(target, timeout_seconds)
            elif project == "all":
                backend_result = await self._run_backend_tests(target, profile, timeout_seconds)
                frontend_result = await self._run_frontend_tests(target, timeout_seconds)
                combined_success = backend_result.success and frontend_result.success
                combined_summary = f"Backend: {backend_result.content.get('summary', 'N/A')}; Frontend: {frontend_result.content.get('summary', 'N/A')}"
                return ToolResult(combined_success, {
                    "summary": combined_summary,
                    "backend": backend_result.content,
                    "frontend": frontend_result.content,
                    "exit_code": 0 if combined_success else 1
                })
            else:
                return ToolResult(False, error=f"Unknown project: {project}. Use 'backend', 'frontend', or 'all'")

        except SecurityError as e:
            return ToolResult(False, error=str(e))
        except asyncio.TimeoutError:
            return ToolResult(False, error=f"Test execution timed out after {timeout_seconds}s")
        except Exception as e:
            return ToolResult(False, error=f"Test tool failed: {e}")

    async def _run_backend_tests(
        self,
        target: str,
        profile: str,
        timeout_seconds: int
    ) -> ToolResult:
        """Run Maven tests for backend."""
        backend_dir = self.repo_root / "backend"
        if not backend_dir.is_dir():
            return ToolResult(False, error="Backend directory not found")

        mvnw = backend_dir / "mvnw"
        if not mvnw.is_file():
            return ToolResult(False, error="Maven wrapper (mvnw) not found in backend/")

        # Build command
        cmd = ["./mvnw", "test"]
        if profile:
            cmd.extend(["-P", profile])
        if target:
            cmd.extend(["-Dtest", target])
        cmd.extend(["-q"])  # Quiet output

        try:
            proc = await asyncio.create_subprocess_exec(
                *cmd,
                cwd=backend_dir,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
            )
            stdout, stderr = await asyncio.wait_for(proc.communicate(), timeout=timeout_seconds)

            output = stdout.decode('utf-8', errors='replace') + stderr.decode('utf-8', errors='replace')

            # Parse Maven test output
            result = self._parse_maven_output(output, proc.returncode)
            return ToolResult(result.success, asdict(result))

        except FileNotFoundError:
            return ToolResult(False, error="Maven wrapper not executable or not found")
        except asyncio.TimeoutError:
            raise
        except Exception as e:
            return ToolResult(False, error=f"Maven test execution failed: {e}")

    async def _run_frontend_tests(
        self,
        target: str,
        timeout_seconds: int
    ) -> ToolResult:
        """Run npm/vitest/playwright tests for frontend."""
        frontend_dir = self.repo_root / "frontend"
        if not frontend_dir.is_dir():
            return ToolResult(False, error="Frontend directory not found")

        package_json = frontend_dir / "package.json"
        if not package_json.is_file():
            return ToolResult(False, error="package.json not found in frontend/")

        # Determine test command
        if target:
            # Run specific test file
            cmd = ["npm", "test", "--", target]
        else:
            # Run all tests
            cmd = ["npm", "test"]

        try:
            proc = await asyncio.create_subprocess_exec(
                *cmd,
                cwd=frontend_dir,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
            )
            stdout, stderr = await asyncio.wait_for(proc.communicate(), timeout=timeout_seconds)

            output = stdout.decode('utf-8', errors='replace') + stderr.decode('utf-8', errors='replace')

            # Parse Vitest/Jest output
            result = self._parse_vitest_output(output, proc.returncode)
            return ToolResult(result.success, asdict(result))

        except FileNotFoundError:
            return ToolResult(False, error="npm not found in PATH")
        except asyncio.TimeoutError:
            raise
        except Exception as e:
            return ToolResult(False, error=f"Frontend test execution failed: {e}")

    def _parse_maven_output(self, output: str, exit_code: int) -> TestRunResult:
        """Parse Maven test output to extract test results."""
        details = []

        # Pattern for Maven Surefire test output
        # Tests run: 12, Failures: 0, Errors: 0, Skipped: 0
        summary_match = re.search(r'Tests run:\s*(\d+),\s*Failures:\s*(\d+),\s*Errors:\s*(\d+),\s*Skipped:\s*(\d+)', output)
        if summary_match:
            total = int(summary_match.group(1))
            failures = int(summary_match.group(2))
            errors = int(summary_match.group(3))
            skipped = int(summary_match.group(4))
            summary = f"Tests run: {total}, Failures: {failures}, Errors: {errors}, Skipped: {skipped}"
        else:
            summary = "No test summary found in output"
            total = failures = errors = skipped = 0

        # Try to extract individual test results from Surefire reports
        # Look for test class/method patterns
        test_pattern = re.compile(
            r'(?:Running|T E S T S).*?(?=\n\n|\Z)',
            re.DOTALL
        )

        # Simple extraction: look for test class names in output
        class_pattern = re.compile(r'Running\s+([\w.]+)')
        for match in class_pattern.finditer(output):
            class_name = match.group(1)
            # We can't easily get individual method results from console output
            # without parsing XML reports, so create a placeholder
            details.append(TestCaseResult(
                class_name=class_name,
                method_name="*",
                status="PASS" if exit_code == 0 else "FAIL",
                duration_ms=0
            ))

        success = (exit_code == 0 and failures == 0 and errors == 0)

        return TestRunResult(
            success=success,
            summary=summary,
            details=details,
            build_output=output[-5000:],  # Last 5000 chars
            exit_code=exit_code
        )

    def _parse_vitest_output(self, output: str, exit_code: int) -> TestRunResult:
        """Parse Vitest/Jest test output."""
        details = []

        # Vitest summary pattern: Test Files  1 passed (1)
        # Tests  3 passed (3)
        test_files_match = re.search(r'Test Files\s+(\d+)\s+passed\s+(?:\(\d+\))?', output)
        tests_match = re.search(r'Tests\s+(\d+)\s+passed\s+(?:\(\d+\))?', output)

        if test_files_match and tests_match:
            test_files = int(test_files_match.group(1))
            tests = int(tests_match.group(1))
            summary = f"Test Files: {test_files} passed, Tests: {tests} passed"
        else:
            # Try Jest pattern
            jest_match = re.search(r'Tests:\s+(\d+)\s+passed,\s+(\d+)\s+failed,\s+(\d+)\s+skipped', output)
            if jest_match:
                passed = int(jest_match.group(1))
                failed = int(jest_match.group(2))
                skipped = int(jest_match.group(3))
                summary = f"Tests: {passed} passed, {failed} failed, {skipped} skipped"
            else:
                summary = "No test summary found in output"

        # Extract individual test results (simplified)
        # Vitest outputs: ✓ test/AccountService.test.ts (3 tests) 12ms
        test_file_pattern = re.compile(r'[✓✕]\s+(.+?)\s+\((\d+)\s+tests?\)\s+(\d+)ms')
        for match in test_file_pattern.finditer(output):
            file_path = match.group(1)
            test_count = int(match.group(2))
            duration = int(match.group(3))
            details.append(TestCaseResult(
                class_name=file_path,
                method_name=f"{test_count} tests",
                status="PASS" if "✓" in match.group(0) else "FAIL",
                duration_ms=duration
            ))

        success = (exit_code == 0)

        return TestRunResult(
            success=success,
            summary=summary,
            details=details,
            build_output=output[-5000:],
            exit_code=exit_code
        )


def create_test_tool(workspace_root: Path, allowed_dirs: list[Path]):
    """Factory to create TestTool instance."""
    tool = TestTool(workspace_root, allowed_dirs)
    return tool