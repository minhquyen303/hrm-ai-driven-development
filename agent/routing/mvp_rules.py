"""MVP Rules enforcer for SDLC Agent MVP."""
from enum import Enum
from dataclasses import dataclass
from typing import Optional
from pathlib import Path


class GateStatus(Enum):
    PENDING = "pending"
    IN_REVIEW = "in_review"
    PASS = "pass"
    FAIL = "fail"
    NEED_HUMAN = "need_human"
    BLOCKED = "blocked"


class ApprovalStatus(Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REQUEST_CHANGES = "request_changes"
    REJECTED = "rejected"


@dataclass
class GateCheck:
    """Result of a gate check."""
    gate: str
    status: GateStatus
    message: str
    evidence: Optional[str] = None


class MVPRulesEnforcer:
    """Enforces MVP Standard rules during agent execution."""

    # MVP Rules from mvp-standard/rules.md
    RULES = {
        1: "Execute within scope - verify repository/branch/worktree before writing",
        2: "No guessing - source all requirements; missing decisions go to Q&A",
        3: "Approval gates - Human Requirement Approval before BD/DD; Design Review before Code",
        4: "Change control - every change needs impact analysis and approval",
        5: "Git safety - no commit/push/merge/deploy without explicit authorization",
        6: "Security - no hardcoded secrets, synthetic data only, backend validation",
        7: "Architecture - preserve approved stack/domain boundaries",
        8: "Verification - derive expected results from approved AC/design, never code",
        9: "Execution control - bounded retries, quota tracking, state preservation",
        10: "CI/CD - local compose first, manual approvals before staging/prod",
    }

    # Phase gates per MVP Workflow
    PHASE_GATES = [
        "Analysis/RD -> Requirement Approval",
        "Requirement Approval -> BD/DD",
        "BD/DD -> Design Review/Approval",
        "Design Review/Approval -> Code/Test",
        "Code/Test -> Code/Test Review/Approval",
        "Code/Test Review/Approval -> CI/CD",
    ]

    def __init__(self, repo_root: Path):
        self.repo_root = repo_root.resolve()

    def check_scope(self, target_path: Path) -> GateCheck:
        """Verify target path is within assigned scope."""
        try:
            target_path.resolve().relative_to(self.repo_root)
            return GateCheck("scope", GateStatus.PASS, "Path within repository")
        except ValueError:
            return GateCheck("scope", GateStatus.FAIL, "Path outside repository")

    def check_no_guessing(self, content: str) -> GateCheck:
        """Check for guessing patterns in content."""
        guess_patterns = [
            r'\bI assume\b',
            r'\bI think\b',
            r'\bprobably\b',
            r'\blikely\b',
            r'\bshould be\b',
            r'\bmust be\b',
            r'\bobviously\b',
        ]

        import re
        for pattern in guess_patterns:
            if re.search(pattern, content, re.IGNORECASE):
                return GateCheck(
                    "no_guessing",
                    GateStatus.NEED_HUMAN,
                    f"Potential guessing detected: pattern '{pattern}'",
                    evidence=content[:200]
                )

        return GateCheck("no_guessing", GateStatus.PASS, "No guessing patterns detected")

    def check_approval_gate(self, phase: str, has_human_approval: bool) -> GateCheck:
        """Check if phase has required human approval."""
        if has_human_approval:
            return GateCheck(f"approval_{phase}", GateStatus.PASS, f"{phase} has Human Approval")

        return GateCheck(
            f"approval_{phase}",
            GateStatus.BLOCKED,
            f"{phase} requires Human Approval before proceeding",
            evidence=f"MVP Rules Item 3: {phase} gate"
        )

    def check_git_safety(self, action: str, authorized: bool) -> GateCheck:
        """Check if Git action is authorized."""
        restricted_actions = ['commit', 'push', 'merge', 'deploy', 'reset', 'branch_delete', 'stash_mutate']

        if action in restricted_actions and not authorized:
            return GateCheck(
                "git_safety",
                GateStatus.BLOCKED,
                f"Git action '{action}' requires explicit authorization",
                evidence="MVP Rules Item 5"
            )

        return GateCheck("git_safety", GateStatus.PASS, f"Git action '{action}' authorized or not restricted")

    def check_security(self, content: str) -> GateCheck:
        """Check for security violations."""
        import re

        # Check for potential secrets
        secret_patterns = [
            (r'(?i)(api[_-]?key|secret|token|password)\s*[:=]\s*["\']?[A-Za-z0-9_\-]{20,}', 'Potential hardcoded secret'),
            (r'(?i)sk-[A-Za-z0-9]{32,}', 'Potential OpenAI-style API key'),
            (r'(?i)gh[pousr]_[A-Za-z0-9]{36,}', 'Potential GitHub token'),
            (r'-----BEGIN (RSA |EC |DSA |OPENSSH )?PRIVATE KEY-----', 'Private key detected'),
        ]

        for pattern, msg in secret_patterns:
            if re.search(pattern, content):
                return GateCheck(
                    "security",
                    GateStatus.FAIL,
                    msg,
                    evidence="MVP Rules Item 6: no hardcoded secrets"
                )

        return GateCheck("security", GateStatus.PASS, "No security violations detected")

    def check_verification_source(self, claim: str, source: Optional[str]) -> GateCheck:
        """Verify claim derives from approved source, not code."""
        if source and ('approved' in source.lower() or 'requirement' in source.lower() or 'design' in source.lower()):
            return GateCheck("verification", GateStatus.PASS, f"Claim sourced from: {source}")

        return GateCheck(
            "verification",
            GateStatus.NEED_HUMAN,
            "Claim must derive from approved AC/design, not code",
            evidence=f"MVP Rules Item 8: {claim[:100]}"
        )

    def get_rule(self, rule_num: int) -> str:
        """Get rule text by number."""
        return self.RULES.get(rule_num, f"Rule {rule_num} not found")

    def get_all_rules(self) -> dict[int, str]:
        """Get all MVP rules."""
        return self.RULES.copy()

    def get_phase_gates(self) -> list[str]:
        """Get phase gates."""
        return self.PHASE_GATES.copy()