---
name: code-checker
description: Inspects source files for security vulnerabilities and recommends hardening improvements.
---

# Code Checker

## Workflow Mapping
- `collect_*`: `scripts/collect_repo_files.py`
- `inspect_*`: `scripts/inspect_security_patterns.py`
- `analyze_*`: `scripts/analyze_cwe_exposure.py`
- `lookup_*`: `N/A`
- `trace_*`: `N/A`
- `enrich_*`: `N/A`
- `validate_*`: `scripts/validate_hardened_patch.py`
- `build_*`: `scripts/build_remediation_report.py`
- `run_*`: `scripts/run_code_checker.py`
