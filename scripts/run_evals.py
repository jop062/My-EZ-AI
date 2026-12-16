#!/usr/bin/env python3
"""Validate and summarize eval suites across all skills in MY-EZ-AI."""

import json
import sys
from pathlib import Path


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    skills_dir = repo_root / "skills"
    if not skills_dir.exists():
        print("No skills/ directory found.", file=sys.stderr)
        return 1

    eval_files = sorted(skills_dir.glob("*/evals/evals.json"))
    if not eval_files:
        print("No evals/evals.json files found.", file=sys.stderr)
        return 1

    total_cases = 0
    errors = []

    for eval_path in eval_files:
        skill_name = eval_path.parent.parent.name
        try:
            data = json.loads(eval_path.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"{skill_name}: invalid JSON ({exc})")
            continue

        cases = data.get("cases")
        if not isinstance(cases, list) or not cases:
            errors.append(f"{skill_name}: missing or empty 'cases' list")
            continue

        for idx, case in enumerate(cases):
            case_id = case.get("id")
            assertions = case.get("expected_assertions")
            if not case_id or "input" not in case:
                errors.append(f"{skill_name}[{idx}]: missing 'id' or 'input'")
            if not isinstance(assertions, list) or not assertions:
                errors.append(f"{skill_name}:{case_id}: missing 'expected_assertions'")
            total_cases += 1

        print(f"[OK] {skill_name}: {len(cases)} eval case(s)")

    print(f"\nValidated {len(eval_files)} eval suites with {total_cases} total cases.")
    if errors:
        print("\nErrors found:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
