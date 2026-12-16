"""Shared helper: validate that a JSON dict contains required keys."""

from typing import Any


def validate_required_keys(payload: dict[str, Any], required_keys: list[str]) -> list[str]:
    return [key for key in required_keys if key not in payload]
