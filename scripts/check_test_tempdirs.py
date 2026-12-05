#!/usr/bin/env python3
"""Reject test temp directories that do not reap detached workers.

58fafe7 papered over a drain worker that still had the temp directory open by
passing ignore_cleanup_errors. 02ace6b copied that across the suite. Tests must
use tests.sandbox.TemporaryDirectory, which reaps recorded workers first.
"""

from __future__ import annotations

import sys
from pathlib import Path

FORBIDDEN = (
    "tempfile",
    "ignore_cleanup_errors",
    "ignore_errors",
)

MESSAGE = """\
Tests must use tests.sandbox.TemporaryDirectory, which reaps detached --notify and --drain-notify workers before the directory is removed.
Do not use tempfile, ignore_cleanup_errors, or ignore_errors in a test. The drain worker outlived the temp dir in 58fafe7; ignore_cleanup_errors was copied across the suite in 02ace6b.
"""


def problems(root: Path) -> list[str]:
    tests = root / "tests"
    found: list[str] = []
    if not tests.is_dir():
        return [f"{tests} is missing"]
    for path in sorted(tests.glob("*.py")):
        if path.name == "sandbox.py":
            continue
        text = path.read_text(encoding="utf-8")
        for needle in FORBIDDEN:
            if needle in text:
                found.append(f"{path.relative_to(root)} contains {needle!r}")
    return found


def main(argv: list[str]) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parents[1]
    found = problems(root)
    if not found:
        return 0
    print(MESSAGE, file=sys.stderr)
    print(f"{root}:", file=sys.stderr)
    for item in found:
        print(f"  {item}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
