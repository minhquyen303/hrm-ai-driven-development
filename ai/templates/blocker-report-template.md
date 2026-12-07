# Blocker Report Template — HRM

| Metadata | Giá trị |
|---|---|
| Template ID | BLOCKER-REPORT-TEMPLATE |
| Version | 1.0 |
| Status | **Approved — Baseline** |
| Related Rules | `ai/rules/global/ai-governance-rules.md` GLOBAL-AI-16 to GLOBAL-AI-25 |
| Storage Path | `ai/blockers/BLOCKER-YYYYMMDD-NNN.md` |

---

## Blocker Report

### 1. Identification

| Field | Value |
|---|---|
| **Blocker ID** | BLOCKER-YYYYMMDD-NNN |
| **Task / Phase / Step** | [Task name / Phase / Step number] |
| **Status** | OPEN / INVESTIGATING / WAITING_HUMAN / RESOLVED / DEFERRED |
| **Created Date** | YYYY-MM-DD HH:MM UTC±X |
| **Elapsed Time** | [HH:MM:SS or N/A if not measurable] |

### 2. Error Information

| Field | Value |
|---|---|
| **Error Summary** | [Short description of the error, one line] |
| **Actual Error Message** | [Exact error message from tool/command/log] |
| **Error Location** | Component: [component name]<br>File Path: [absolute or repo-relative path]<br>Line Number: [line number or range] |
| **Failed Command / Tool** | [Exact command or tool call that failed] |

### 3. Root Cause Analysis

| Field | Value |
|---|---|
| **Verified Root Cause** | [Root cause confirmed by evidence — or "UNKNOWN" if not yet verified] |
| **Suspected Root Cause** | [Suspected cause with reasoning/evidence — clearly distinguished from verified] |
| **Evidence for Verified Cause** | [Link to logs, test output, file diff, or other evidence] |
| **Evidence for Suspected Cause** | [Reasoning, observations, partial evidence] |

### 4. Attempted Solutions

| # | Solution Attempted | Result | Evidence / Notes |
|---|---|---|---|
| 1 | [Description] | SUCCESS / PARTIAL / FAILED | [Evidence] |
| 2 | [Description] | SUCCESS / PARTIAL / FAILED | [Evidence] |
| 3 | [Description] | SUCCESS / PARTIAL / FAILED | [Evidence] |

> Add rows as needed. Do not exceed 3 failed attempts without Early Loop Detection trigger.

### 5. Progress Tracking

| Field | Value |
|---|---|
| **Last Meaningful Progress** | [Description of last meaningful progress per GLOBAL-AI-17 definition — or "NONE" if no progress] |
| **Timestamp of Last Progress** | [YYYY-MM-DD HH:MM UTC±X or N/A] |
| **Loop Detection Triggered** | YES / NO — [If YES: which trigger: 2x fail / 3x reasoning / tool not executing / no file change / dependency block] |

### 6. System State

| Field | Value |
|---|---|
| **Modified Files** | [List of files modified during this task — absolute or repo-relative paths] |
| **Current System State** | [Running processes, services, database state, environment status] |
| **Checkpoint Saved** | YES / NO — [Path if saved] |

### 7. Impact Assessment

| Field | Value |
|---|---|
| **Impact on Current Task** | [Blocked scope: which steps cannot proceed] |
| **Impact on Downstream Tasks** | [Dependent tasks/phases affected] |
| **Impact on Deliverables** | [Artifacts, deadlines, gates affected] |

### 8. Proposed Solutions

| # | Proposed Solution | Rationale | Estimated Effort | Risk |
|---|---|---|---|---|
| 1 | [Description] | [Why this might work] | [Time/complexity] | [Risk level] |
| 2 | [Description] | [Why this might work] | [Time/complexity] | [Risk level] |
| 3 | [Description] | [Why this might work] | [Time/complexity] | [Risk level] |

### 9. Recommendation & Human Decision

| Field | Value |
|---|---|
| **Recommended Action** | [AI's recommended solution with reasoning] |
| **Human Decision Required** | [Specific decision needed from Human: APPROVE solution / PROVIDE direction / ESCALATE / DEFER / CANCEL] |
| **Human Decision** | [To be filled by Human: APPROVED / REJECTED / MODIFIED / DEFERRED — with reason] |
| **Decision Date** | [YYYY-MM-DD HH:MM UTC±X] |
| **Decision Maker** | [Name/Role] |

### 10. Resolution History

| Date | Status Change | Actor | Description | Evidence |
|---|---|---|---|---|
| YYYY-MM-DD | OPEN → INVESTIGATING | AI | Started investigation | [Link/notes] |
| YYYY-MM-DD | INVESTIGATING → WAITING_HUMAN | AI | Timebox exceeded / Loop detected / Blocker created | This report |
| YYYY-MM-DD | WAITING_HUMAN → RESOLVED | Human | [Solution applied] | [Verification evidence] |
| YYYY-MM-DD | RESOLVED → [closed] | AI | Verified fix, updated blocker | [Test run, log, diff] |

> **IMPORTANT**: When resolved, update THIS file with root cause, solution, and verification evidence. DO NOT DELETE this blocker report.

---

## Usage Instructions

1. **When to create**: When task exceeds 180 seconds without meaningful progress (GLOBAL-AI-16), or Early Loop Detection triggers (GLOBAL-AI-18).
2. **Naming**: `BLOCKER-YYYYMMDD-NNN.md` where NNN is sequential number for that day (001, 002, ...).
3. **Storage**: Save to `ai/blockers/`.
4. **Status flow**: OPEN → INVESTIGATING → WAITING_HUMAN → RESOLVED / DEFERRED.
5. **Resolution**: Update this same file with resolution details. Never delete blocker history.
6. **If file write fails**: Output entire report content directly in conversation per GLOBAL-AI-24.