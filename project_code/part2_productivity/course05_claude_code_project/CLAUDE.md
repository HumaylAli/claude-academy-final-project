# CLAUDE.md — AtlasStudyHub Project Memory (Course 5: Claude Code 101)

## Project Overview
AtlasStudyHub is a lightweight Python academic assistant suite developed for the
Claude Academy 14-Course Capstone Project (Istanbul Atlas University).

## Architecture Rules
- Follow the Explore -> Plan -> Code -> Verify workflow before modifying files.
- Keep modules pure Python 3.12 with zero mandatory external API keys for tests.
- Never log raw student PII (emails, ID numbers, API keys) to stdout or log files.

## Verification Commands
- Run full 14-course test and benchmark suite:
  `python3 project_code/run_all_benchmarks.py`
- Verify all unit checks pass before committing any change.

## Safety & Approval Policy
- Read-only commands and unit tests may run automatically.
- File deletion, external network calls, or grade submissions require explicit human approval.
