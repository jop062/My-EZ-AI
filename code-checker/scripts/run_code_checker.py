"""End-to-end runner for code-checker."""

import argparse
import json
from pathlib import Path

RISKY_PATTERNS = ("eval(", "exec(", "pickle.loads(", "shell=True")


def collect_repo_files(target: Path) -> list[Path]:
    if target.is_file():
        return [target]
    return [p for p in sorted(target.rglob("*.py")) if p.is_file()]


def inspect_security_patterns(files: list[Path]) -> list[dict[str, str | int]]:
    findings: list[dict[str, str | int]] = []
    for file_path in files:
        for line_no, line in enumerate(file_path.read_text(encoding="utf-8").splitlines(), start=1):
            for pattern in RISKY_PATTERNS:
                if pattern in line:
                    findings.append({
                        "file": str(file_path),
                        "line": line_no,
                        "pattern": pattern,
                        "hardening_tip": f"Avoid {pattern} on untrusted input and use safer alternatives.",
                    })
    return findings


def build_remediation_report(findings: list[dict[str, str | int]], out_path: Path) -> Path:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps({"findings": findings}, indent=2), encoding="utf-8")
    return out_path


def run_code_checker(target: Path, out_path: Path) -> Path:
    files = collect_repo_files(target)
    findings = inspect_security_patterns(files)
    return build_remediation_report(findings, out_path)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run code-checker skill.")
    parser.add_argument("--target", type=Path, required=True)
    parser.add_argument("--out", type=Path, default=Path("build/code_checker_report.json"))
    args = parser.parse_args()
    report = run_code_checker(args.target, args.out)
    print(f"Saved report to {report}")
