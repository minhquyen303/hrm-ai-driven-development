"""ci_cd_tool - CI/CD pipeline operations for GitHub Actions.

M6: CI/CD Agent MVP - trigger, status check, and result analysis
for GitHub Actions workflows. Mock mode by default for offline testing.
"""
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
    Real GitHub API integration deferred.
    """

    name = "ci_cd_tool"
    description = "CI/CD operations: trigger CI workflow, check status, analyze results (mock mode in M6)"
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

    async def execute_ci_cd_tool(
        self,
        action: str,
        branch: str = "main",
        run_id: str = "",
        workflow_id: str = "ci.yml",
        mock_result: str = "success"
    ) -> ToolResult:
        """Execute CI/CD operations.

        Args:
            action: "trigger", "status", or "analyze"
            branch: Branch to trigger on (for trigger action)
            run_id: Run ID (for status/analyze actions)
            workflow_id: Workflow file (for trigger action)
            mock_result: Mock scenario (success/failure/failure_backend/failure_frontend)
        """
        try:
            if action == "trigger":
                return self._trigger_ci(branch, workflow_id, mock_result)
            elif action == "status":
                return self._check_status(run_id)
            elif action == "analyze":
                return self._analyze_result(run_id)
            else:
                return ToolResult(False, error=f"Unknown action: {action}. Use 'trigger', 'status', or 'analyze'")
        except Exception as e:
            return ToolResult(False, error=f"CI/CD tool failed: {e}")

    def _trigger_ci(self, branch: str, workflow_id: str, mock_result: str) -> ToolResult:
        """Trigger a CI run (mock)."""
        if workflow_id not in self.KNOWN_WORKFLOWS:
            return ToolResult(False, error=f"Unknown workflow: {workflow_id}. Known: {list(self.KNOWN_WORKFLOWS.keys())}")

        self._run_counter += 1
        run_id = f"mock-run-{self._run_counter}"
        workflow_name = self.KNOWN_WORKFLOWS[workflow_id]

        # Determine job conclusions based on mock_result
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

        # Overall conclusion
        if any(j.conclusion == "failure" for j in jobs):
            overall_conclusion = "failure"
        else:
            overall_conclusion = "success"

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

    def _check_status(self, run_id: str) -> ToolResult:
        """Check CI run status (mock with progressive polling)."""
        if not run_id:
            return ToolResult(False, error="run_id is required for status action")
        if run_id not in self._mock_runs:
            return ToolResult(False, error=f"Unknown run_id: {run_id}")

        run = self._mock_runs[run_id]
        run["poll_count"] += 1

        # Simulate progression: queued -> in_progress -> completed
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

    def _analyze_result(self, run_id: str) -> ToolResult:
        """Analyze CI run result with per-job details (mock)."""
        if not run_id:
            return ToolResult(False, error="run_id is required for analyze action")
        if run_id not in self._mock_runs:
            return ToolResult(False, error=f"Unknown run_id: {run_id}")

        run = self._mock_runs[run_id]

        # If not yet completed, report current state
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


def create_ci_cd_tool(workspace_root: Path, allowed_dirs: list[Path]):
    """Factory to create CICDTool instance."""
    tool = CICDTool(workspace_root, allowed_dirs)
    return tool
