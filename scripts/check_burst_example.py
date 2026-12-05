#!/usr/bin/env python3
"""Reject the pre-29ec7f6 description of burst collapse in the example config.

29ec7f6 changed collapse so the first threshold-1 items play their own sound and
the rest become one play of the threshold item's sound. config.example.jsonc
kept the old comment ("more than this many items ... one extra default sound").
"""

from __future__ import annotations

import sys
from pathlib import Path

FORBIDDEN = ("one extra default sound", "more than this many")
REQUIRED = ("own sound", "that item's sound")

MESSAGE = """\
config.example.jsonc still describes the pre-29ec7f6 burst collapse.
Fix the comment above burst_threshold: the first threshold-1 items each play their own sound, and from the threshold-th item the rest collapse into one play of that item's sound (the default sound only when that item already fell through to default). See PlaybackQueue._summary_commands.
"""


def burst_comment(text: str) -> str:
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if '"burst_threshold"' not in line:
            continue
        cursor = index - 1
        while cursor >= 0 and lines[cursor].strip() == "":
            cursor -= 1
        comments: list[str] = []
        while cursor >= 0 and lines[cursor].strip().startswith("//"):
            comments.append(lines[cursor].strip().lstrip("/").strip())
            cursor -= 1
        return " ".join(reversed(comments))
    return ""


def problems(text: str) -> list[str]:
    comment = burst_comment(text)
    found: list[str] = []
    if not comment:
        found.append("no comment directly above burst_threshold")
    for phrase in FORBIDDEN:
        if phrase in comment:
            found.append(f"comment still says {phrase!r}")
    for phrase in REQUIRED:
        if phrase not in comment:
            found.append(f"comment does not say {phrase!r}")
    return found


def main(argv: list[str]) -> int:
    path = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parents[1] / "config.example.jsonc"
    text = path.read_text(encoding="utf-8")
    found = problems(text)
    if not found:
        return 0
    print(MESSAGE, file=sys.stderr)
    print(f"{path}:", file=sys.stderr)
    for item in found:
        print(f"  {item}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
