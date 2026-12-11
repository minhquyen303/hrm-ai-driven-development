"""Standard document loader for SDLC Agent MVP."""
from pathlib import Path
from typing import Optional
import re


class StandardLoader:
    """Loads MVP Standard and referenced Shared standards on demand."""

    # Standard ID to file mapping
    STANDARD_MAP = {
        # MVP Standards
        'MVP-CONTEXT': 'mvp-standard/context.md',
        'MVP-RULES': 'mvp-standard/rules.md',
        'MVP-TEMPLATES': 'mvp-standard/templates.md',
        'MVP-WORKFLOW': 'mvp-standard/workflow.md',
        'MVP-REVIEW': 'mvp-standard/review.md',
        # Shared Standards
        'SHARED-README': 'shared/README.md',
        'SHARED-GLOBAL-RULES': 'shared/global-rules.md',
        'SHARED-TECH': 'shared/technical-standard.md',
        'SHARED-DOC-STD': 'shared/document-standard.md',
        'SHARED-REVIEW-STD': 'shared/review-standard.md',
        'SHARED-PROJ-CTX': 'shared/project-context.md',
        # Analysis Standards
        'ANALYSIS-STD': 'standards/analysis/analysis-standard.md',
        'ANALYSIS-TEMPLATES': 'standards/analysis/templates.md',
        # RD Standards
        'RD-STD': 'standards/rd/rd-standard.md',
        'RD-TEMPLATES': 'standards/rd/templates.md',
    }

    # Section anchors for common entry (per MVP Context)
    COMMON_ENTRY_SECTIONS = {
        'shared/README.md': ['4', '5', '6'],  # §4-6
        'shared/global-rules.md': ['5'],       # §5
    }

    def __init__(self, repo_root: Path):
        self.repo_root = repo_root.resolve()
        self._cache: dict[str, str] = {}

    def load(self, standard_id: str) -> str:
        """Load a standard document by ID.

        Args:
            standard_id: Standard identifier (e.g., 'MVP-CONTEXT')

        Returns:
            Document content

        Raises:
            FileNotFoundError: If standard not found or file missing
        """
        if standard_id in self._cache:
            return self._cache[standard_id]

        if standard_id not in self.STANDARD_MAP:
            raise FileNotFoundError(f"Unknown standard ID: {standard_id}")

        file_path = self.repo_root / self.STANDARD_MAP[standard_id]
        if not file_path.exists():
            raise FileNotFoundError(f"Standard file not found: {file_path}")

        content = file_path.read_text(encoding='utf-8')
        self._cache[standard_id] = content
        return content

    def load_common_entry(self) -> dict[str, str]:
        """Load all common entry documents per MVP Context.

        Returns:
            Dict of standard_id -> content for common entry
        """
        common = {}
        for std_id, path in self.STANDARD_MAP.items():
            if path in ['shared/README.md', 'shared/global-rules.md']:
                full_content = self.load(std_id)
                # Extract only the required sections
                if path in self.COMMON_ENTRY_SECTIONS:
                    section_refs = self.COMMON_ENTRY_SECTIONS[path]
                    extracted = []
                    for section_ref in section_refs:
                        extracted.append(self.extract_section(full_content, section_ref))
                    common[std_id] = '\n\n'.join(extracted)
                else:
                    common[std_id] = full_content
        # Always include MVP context and rules (full content)
        common['MVP-CONTEXT'] = self.load('MVP-CONTEXT')
        common['MVP-RULES'] = self.load('MVP-RULES')
        return common

    def extract_section(self, content: str, section_ref: str) -> str:
        """Extract a section from markdown content.

        Args:
            content: Full markdown content
            section_ref: Section reference like '4-6' or '5'

        Returns:
            Extracted section content
        """
        # Parse section range
        if '-' in section_ref:
            start, end = section_ref.split('-', 1)
            start_num = int(start)
            end_num = int(end)
        else:
            start_num = int(section_ref)
            end_num = start_num

        lines = content.split('\n')
        result = []
        current_section = None
        in_target_range = False

        for line in lines:
            # Check for heading with section number pattern (e.g., "## 4", "## 5", etc.)
            heading_match = re.match(r'^(#{1,6})\s+(\d+)(\.?\s+.*)?$', line)
            if heading_match:
                section_num = int(heading_match.group(2))
                # Check if this section is in our target range
                if start_num <= section_num <= end_num:
                    in_target_range = True
                    current_section = section_num
                else:
                    # If we were in target range and hit a new section outside range, stop
                    if in_target_range and current_section is not None:
                        break
                    in_target_range = False

            if in_target_range:
                result.append(line)

        return '\n'.join(result) if result else content[:5000]  # Fallback

    def get_task_sections(self, task: str) -> list[str]:
        """Determine relevant standard sections for a task.

        Per MVP Context routing table.

        Args:
            task: Task description

        Returns:
            List of standard IDs to load
        """
        task_lower = task.lower()
        # Normalize common variations
        task_lower = task_lower.replace('&', '').replace('’', "'")
        sections = []

        # Always include common entry (handled separately)
        # Task-specific routing per MVP Context table
        if any(kw in task_lower for kw in ['analysis', 'analyze', 'requirement', 'qa', 'q&a', 'q a', 'question']):
            sections.extend(['ANALYSIS-STD', 'ANALYSIS-TEMPLATES'])

        if any(kw in task_lower for kw in ['rd', 'requirement definition', 'use case']):
            sections.extend(['RD-STD', 'RD-TEMPLATES'])

        if any(kw in task_lower for kw in ['bd', 'basic design', 'business design']):
            sections.append('SHARED-TECH')  # References BD templates

        if any(kw in task_lower for kw in ['dd', 'detailed design', 'openapi', 'schema']):
            sections.append('SHARED-TECH')

        if any(kw in task_lower for kw in ['code', 'implement', 'develop', 'test', 'testing', 'unit test']):
            sections.append('SHARED-TECH')

        if any(kw in task_lower for kw in ['review', 'ci', 'cd', 'deploy', 'pipeline', 'release']):
            sections.extend(['MVP-REVIEW', 'SHARED-REVIEW-STD'])

        return list(set(sections))  # Deduplicate


def create_standard_loader(repo_root: Optional[Path] = None) -> StandardLoader:
    """Factory to create StandardLoader with repo root detection."""
    if repo_root is None:
        # Try to find repo root from current file
        current = Path(__file__).resolve()
        for parent in current.parents:
            if (parent / 'mvp-standard').exists() and (parent / 'shared').exists():
                repo_root = parent
                break
        else:
            repo_root = Path.cwd()
    return StandardLoader(repo_root)