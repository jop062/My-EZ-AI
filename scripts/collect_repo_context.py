"""Shared helper: collect file metadata from a target directory."""

from pathlib import Path


def collect_repo_context(target_dir: Path) -> list[dict[str, str | int]]:
    items: list[dict[str, str | int]] = []
    for path in sorted(target_dir.rglob("*")):
        if path.is_file():
            items.append({
                "path": str(path.relative_to(target_dir)),
                "size_bytes": path.stat().st_size,
            })
    return items
