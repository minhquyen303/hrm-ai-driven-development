"""ci_cd_tool - CI/CD pipeline operations for GitHub Actions.

M6: CI/CD Agent MVP - trigger, status check, and result analysis
for GitHub Actions workflows. Mock mode by default for offline testing.
M7.3: Real GitHub API integration for CI execution.
"""
import os
import subprocess
import json
import time
from pathlib import Path
from typing import Optional, List, Dict, Any
from dataclasses import dataclass, asdict
from .base import BaseTool, ToolResult, SecurityError


@dataclass
class CIJobResult:
    """Individual CI job result."""
    name: str
    status: str  # pending, in_progress, completed
    conclusion: str  # success, failure, skipped, cancelled
    duration_seconds: int = 0


@dataclass
class CIRunResult:
    """Aggregated CI run result."""
    run_id: str
    workflow_name: str
    branch: str
    status: str  # queued, in_progress, completed
    conclusion: str  # success, failure, skipped
    jobs: List[CIJobResult]
    workflow_url: str = ""
    artifact_present: bool = False


class CICDTool(BaseTool):
    """CI/CD pipeline operations (trigger, status, analyze).

    M6: Mock-based CI/CD tool for offline testing.
    M7.3: Real GitHub API integration via gh CLI or REST API.
    """

    name = "ci_cd_tool"
    description = "CI/CD operations: trigger CI workflow, check status, analyze results (mock or real mode)"
    parameters = {
        "type": "object",
        "properties": {
            "action": {
                "type": "string",
                "enum": ["trigger", "status", "analyze"],
                "description": "Action to perform: trigger (start CI), status (check run status), analyze (get detailed results)"
            },
            "branch": {
                "type": "string",
                "description": "Branch to trigger CI on (required for trigger action)",
                "default": "main"
            },
            "run_id": {
                "type": "string",
                "description": "CI run ID (required for status and analyze actions)",
                "default": ""
            },
            "workflow_id": {
                "type": "string",
                "description": "Workflow ID to trigger (e.g., 'ci.yml', 'build-push.yml'). Default: 'ci.yml'",
                "default": "ci.yml"
            },
            "mock_result": {
                "type": "string",
                "enum": ["success", "failure", "failure_backend", "failure_frontend"],
                "description": "Mock result scenario for testing (default: success)",
                "default": "success"
            },
            "mode": {
                "type": "string",
                "enum": ["mock", "real"],
                "description": "Execution mode: mock (default) or real GitHub API",
                "default": "mock"
            }
        },
        "required": ["action"]
    }

    # Known workflows in this repo
    KNOWN_WORKFLOWS = {
        "ci.yml": "HRM CI",
        "build-push.yml": "Build & Push Docker Images (OIDC)",
        "cd.yml": "CD Deploy Demo",
    }

    # Jobs per workflow (from .github/workflows/)
    WORKFLOW_JOBS = {
        "ci.yml": ["Frontend CI", "Backend CI", "Docker CI"],
        "build-push.yml": ["Build & Push (linux/amd64)"],
        "cd.yml": ["Validate & Deploy to EC2"],
    }

    def __init__(self, workspace_root: Path, allowed_dirs: list[Path]):
        super().__init__(workspace_root, allowed_dirs)
        # In-memory mock state
        self._mock_runs: Dict[str, Dict[str, Any]] = {}
        self._run_counter = 0
        # Repo info
        self._repo_owner = "minhquyen303"
        self._repo_name = "hrm-ai-driven-development"

    async def execute_ci_cd_tool(
        self,
        action: str,
        branch: str = "main",
        run_id: str = "",
        workflow_id: str = "ci.yml",
        mock_result: str = "success",
        mode: str = "mock"
    ) -> ToolResult:
        """Execute CI/CD operations.

        Args:
            action: "trigger", "status", or "analyze"
            branch: Branch to trigger on (for trigger action)
            run_id: Run ID (for status/analyze actions)
            workflow_id: Workflow file (for trigger action)
            mock_result: Mock scenario (success/failure/failure_backend/failure_frontend)
            mode: "mock" (default) or "real" GitHub API
        """
        try:
            if mode == "real":
                return await self._execute_real(action, branch, run_id, workflow_id)
            else:
                return self._execute_mock(action, branch, run_id, workflow_id, mock_result)
        except Exception as e:
            return ToolResult(False, error=f"CI/CD tool failed: {e}")

    def _execute_mock(self, action: str, branch: str, run_id: str, workflow_id: str, mock_result: str) -> ToolResult:
        """Execute mock operations (M6 behavior)."""
        if action == "trigger":
            return self._trigger_ci_mock(branch, workflow_id, mock_result)
        elif action == "status":
            return self._check_status_mock(run_id)
        elif action == "analyze":
            return self._analyze_result_mock(run_id)
        else:
            return ToolResult(False, error=f"Unknown action: {action}. Use 'trigger', 'status', or 'analyze'")

    async def _execute_real(self, action: str, branch: str, run_id: str, workflow_id: str) -> ToolResult:
        """Execute real GitHub API operations via gh CLI."""
        if workflow_id not in self.KNOWN_WORKFLOWS:
            return ToolResult(False, error=f"Unknown workflow: {workflow_id}. Known: {list(self.KNOWN_WORKFLOWS.keys())}")

        if action == "trigger":
            return await self._trigger_ci_real(branch, workflow_id)
        elif action == "status":
            return await self._check_status_real(run_id)
        elif action == "analyze":
            return await self._analyze_result_real(run_id)
        else:
            return ToolResult(False, error=f"Unknown action: {action}. Use 'trigger', 'status', or 'analyze'")

    def _trigger_ci_mock(self, branch: str, workflow_id: str, mock_result: str) -> ToolResult:
        """Trigger a CI run (mock)."""
        self._run_counter += 1
        run_id = f"mock-run-{self._run_counter}"
        workflow_name = self.KNOWN_WORKFLOWS[workflow_id]

        job_names = self.WORKFLOW_JOBS.get(workflow_id, [])
        jobs = []
        for job_name in job_names:
            conclusion = "success"
            if mock_result == "failure":
                conclusion = "failure"
            elif mock_result == "failure_backend" and "Backend" in job_name:
                conclusion = "failure"
            elif mock_result == "failure_frontend" and "Frontend" in job_name:
                conclusion = "failure"

            jobs.append(CIJobResult(
                name=job_name,
                status="pending",
                conclusion=conclusion,
                duration_seconds=0
            ))

        overall_conclusion = "failure" if any(j.conclusion == "failure" for j in jobs) else "success"

        run_data = {
            "run_id": run_id,
            "workflow_id": workflow_id,
            "workflow_name": workflow_name,
            "branch": branch,
            "status": "queued",
            "conclusion": overall_conclusion,
            "jobs": jobs,
            "poll_count": 0,
            "workflow_url": f"https://github.com/mock/actions/runs/{run_id}",
            "artifact_present": overall_conclusion == "success",
        }
        self._mock_runs[run_id] = run_data

        return ToolResult(True, {
            "run_id": run_id,
            "workflow_name": workflow_name,
            "branch": branch,
            "status": "queued",
            "workflow_url": run_data["workflow_url"],
            "message": f"CI triggered (mock): {workflow_name} on {branch}"
        })

    def _check_status_mock(self, run_id: str) -> ToolResult:
        """Check CI run status (mock with progressive polling)."""
        if not run_id:
            return ToolResult(False, error="run_id is required for status action")
        if run_id not in self._mock_runs:
            return ToolResult(False, error=f"Unknown run_id: {run_id}")

        run = self._mock_runs[run_id]
        run["poll_count"] += 1

        if run["poll_count"] == 1:
            run["status"] = "in_progress"
            for job in run["jobs"]:
                job.status = "in_progress"
        elif run["poll_count"] >= 2:
            run["status"] = "completed"
            for job in run["jobs"]:
                job.status = "completed"
                job.duration_seconds = 60

        return ToolResult(True, {
            "run_id": run_id,
            "status": run["status"],
            "conclusion": run["conclusion"] if run["status"] == "completed" else "",
            "workflow_name": run["workflow_name"],
            "branch": run["branch"],
        })

    def _analyze_result_mock(self, run_id: str) -> ToolResult:
        """Analyze CI run result with per-job details (mock)."""
        if not run_id:
            return ToolResult(False, error="run_id is required for analyze action")
        if run_id not in self._mock_runs:
            return ToolResult(False, error=f"Unknown run_id: {run_id}")

        run = self._mock_runs[run_id]

        if run["status"] != "completed":
            return ToolResult(True, {
                "run_id": run_id,
                "status": run["status"],
                "message": "Run not yet completed. Poll status first.",
                "jobs": [asdict(j) for j in run["jobs"]],
            })

        result = CIRunResult(
            run_id=run_id,
            workflow_name=run["workflow_name"],
            branch=run["branch"],
            status=run["status"],
            conclusion=run["conclusion"],
            jobs=run["jobs"],
            workflow_url=run["workflow_url"],
            artifact_present=run["artifact_present"],
        )

        failed_jobs = [j.name for j in run["jobs"] if j.conclusion == "failure"]
        success = run["conclusion"] == "success"

        return ToolResult(success, {
            "run_id": result.run_id,
            "workflow_name": result.workflow_name,
            "branch": result.branch,
            "status": result.status,
            "conclusion": result.conclusion,
            "success": success,
            "failed_jobs": failed_jobs,
            "jobs": [asdict(j) for j in result.jobs],
            "workflow_url": result.workflow_url,
            "artifact_present": result.artifact_present,
        })

    # ===== REAL GITHUB API OPERATIONS =====

    def _run_gh(self, args: list[str]) -> tuple[bool, str, str]:
        """Run gh CLI command and return (success, stdout, stderr)."""
        try:
            result = subprocess.run(
                ["gh"] + args,
                capture_output=True,
                text=True,
                timeout=120,
                cwd=self.workspace_root
            )
            return result.returncode == 0, result.stdout, result.stderr
        except subprocess.TimeoutExpired:
            return False, "", "gh command timed out"
        except FileNotFoundError:
            return False, "", "gh CLI not found. Install GitHub CLI."
        except Exception as e:
            return False, "", str(e)

    async def _trigger_ci_real(self, branch: str, workflow_id: str) -> ToolResult:
        """Trigger a real CI run via gh workflow run."""
        workflow_name = self.KNOWN_WORKFLOWS[workflow_id]

        # Use gh workflow run to trigger workflow_dispatch
        # Note: workflow_dispatch must be defined in the workflow
        # For ci.yml which only has push/pr triggers, we may need to use workflow_dispatch if available
        # or push a commit to trigger (not desired). Let's check if workflow_dispatch exists.

        # First, check if workflow has workflow_dispatch
        success, stdout, stderr = self._run_gh([
            "api", f"repos/{self._repo_owner}/{self._repo_name}/actions/workflows/{workflow_id}",
            "--jq", ".workflow_id, .name, .path"
        ])
        if not success:
            return ToolResult(False, error=f"Failed to get workflow info: {stderr}")

        # Try to trigger via workflow_dispatch
        success, stdout, stderr = self._run_gh([
            "api", "--method", "POST",
            f"repos/{self._repo_owner}/{self._repo_name}/actions/workflows/{workflow_id}/dispatches",
            "-f", f"ref={branch}"
        ])

        if not success:
            # Check if workflow_dispatch is not available
            if "workflow_dispatch" in stderr or "not found" in stderr or "404" in stderr:
                return ToolResult(False, error=f"Workflow {workflow_id} does not support workflow_dispatch. Triggers: push/PR only. Use push to trigger or add workflow_dispatch to workflow.")
            return ToolResult(False, error=f"Failed to trigger workflow: {stderr}")

        # Trigger succeeded, now find the run ID
        # Wait a moment and query for the run
        time.sleep(2)

        success, stdout, stderr = self._run_gh([
            "api", f"repos/{self._repo_owner}/{self._repo_name}/actions/runs",
            "--jq", ".workflow_runs[] | select(.head_branch==\"{branch}\" and .workflow_id=={workflow_id}) | .id, .html_url, .status, .conclusion".format(branch=branch, workflow_id=workflow_id)
        ])

        if not success or not stdout.strip():
            # Try broader query
            success, stdout, stderr = self._run_gh([
                "api", f"repos/{self._repo_owner}/{self._repo_name}/actions/runs",
                "--jq", ".workflow_runs[0] | .id, .html_url, .status, .conclusion, .head_branch"
            ])

        if not success or not stdout.strip():
            return ToolResult(False, error=f"Triggered but couldn't find run ID: {stderr}")

        lines = stdout.strip().split('\n')
        run_id_str = lines[0] if lines else "unknown"
        workflow_url = lines[1] if len(lines) > 1 else f"https://github.com/{self._repo_owner}/{self._repo_name}/actions/runs/{run_id_str}"

        return ToolResult(True, {
            "run_id": run_id_str,
            "workflow_name": workflow_name,
            "branch": branch,
            "status": "queued",
            "workflow_url": workflow_url,
            "message": f"CI triggered (real): {workflow_name} on {branch}"
        })

    async def _check_status_real(self, run_id: str) -> ToolResult:
        """Check real CI run status via gh API."""
        if not run_id:
            return ToolResult(False, error="run_id is required for status action")

        success, stdout, stderr = self._run_gh([
            "api", f"repos/{self._repo_owner}/{self._repo_name}/actions/runs/{run_id}",
            "--jq", ".status, .conclusion, .head_branch, .workflow_id"
        ])

        if not success:
            return ToolResult(False, error=f"Failed to get run status: {stderr}")

        lines = stdout.strip().split('\n')
        status = lines[0] if lines else "unknown"
        conclusion = lines[1] if len(lines) > 1 else ""
        branch = lines[2] if len(lines) > 2 else ""
        workflow_id = lines[3] if len(lines) > 3 else ""

        workflow_name = self.KNOWN_WORKFLOWS.get(workflow_id, workflow_id)

        return ToolResult(True, {
            "run_id": run_id,
            "status": status,
            "conclusion": conclusion if status == "completed" else "",
            "workflow_name": workflow_name,
            "branch": branch,
        })

    async def _analyze_result_real(self, run_id: str) -> ToolResult:
        """Analyze real CI run result with per-job details via gh API."""
        if not run_id:
            return ToolResult(False, error="run_id is required for analyze action")

        success, stdout, stderr = self._run_gh([
            "api", f"repos/{self._repo_owner}/{self._repo_name}/actions/runs/{run_id}/jobs",
            "--jq", ".jobs[] | .name, .status, .conclusion, .started_at, .completed_at, .html_url"
        ])

        if not success:
            return ToolResult(False, error=f"Failed to get job details: {stderr}")

        # Parse job results
        lines = stdout.strip().split('\n')
        jobs = []
        for i in range(0, len(lines), 6):
            if i + 5 < len(lines):
                name = lines[i]
                status = lines[i+1]
                conclusion = lines[i+2] if lines[i+2] else "pending"
                started = lines[i+3]
                completed = lines[i+4]
                job_url = lines[i+5]

                # Calculate duration if both timestamps present
                duration = 0
                if started and completed:
                    try:
                        from datetime import datetime
                        s = datetime.fromisoformat(started.replace('Z', '+00:00'))
                        e = datetime.fromisoformat(completed.replace('Z', '+00:00'))
                        duration = int((e - s).total_seconds())
                    except:
                        pass

                jobs.append(CIJobResult(
                    name=name,
                    status=status,
                    conclusion=conclusion,
                    duration_seconds=duration
                ))

        # Get run summary
        success2, stdout2, stderr2 = self._run_gh([
            "api", f"repos/{self._repo_owner}/{self._repo_name}/actions/runs/{run_id}",
            "--jq", ".status, .conclusion, .head_branch, .workflow_id, .html_url"
        ])

        if not success2:
            return ToolResult(False, error=f"Failed to get run summary: {stderr2}")

        lines2 = stdout2.strip().split('\n')
        run_status = lines2[0] if lines2 else "unknown"
        run_conclusion = lines2[1] if len(lines2) > 1 else ""
        branch = lines2[2] if len(lines2) > 2 else ""
        workflow_id = lines2[3] if len(lines2) > 3 else ""
        workflow_url = lines2[4] if len(lines2) > 4 else f"https://github.com/{self._repo_owner}/{self._repo_name}/actions/runs/{run_id}"

        workflow_name = self.KNOWN_WORKFLOWS.get(workflow_id, workflow_id)

        failed_jobs = [j.name for j in jobs if j.conclusion == "failure"]
        overall_success = run_conclusion == "success" and len(failed_jobs) == 0

        return ToolResult(overall_success, {
            "run_id": run_id,
            "workflow_name": workflow_name,
            "branch": branch,
            "status": run_status,
            "conclusion": run_conclusion,
            "success": overall_success,
            "failed_jobs": failed_jobs,
            "jobs": [asdict(j) for j in jobs],
            "workflow_url": workflow_url,
            "artifact_present": run_conclusion == "success",
        })


def create_ci_cd_tool(workspace_root: Path, allowed_dirs: list[Path]):
    """Factory to create CICDTool instance."""
    tool = CICDTool(workspace_root, allowed_dirs)
    return tool
