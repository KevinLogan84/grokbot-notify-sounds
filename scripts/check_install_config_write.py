#!/usr/bin/env python3
"""Reject a truncating rewrite of the installed config.

07a4851 made CLI config edits atomic (temp file, fsync, os.replace).
4845a9a taught install.sh to store mode by opening config.json with mode "w",
which truncates the live file before the new bytes land.
"""

from __future__ import annotations

import sys
from pathlib import Path

MESSAGE = """\
install.sh rewrites config.json with open(path, "w"), which truncates the live file before the new bytes are written.
Fix: load the document and call grokbot_notify_sounds.write_config_atomic (temp file in the same directory, fsync, os.replace), the same path the CLI has used since 07a4851. This installer hole was added in 4845a9a.
"""


def problems(text: str) -> list[str]:
    found: list[str] = []
    if 'open(path, "w"' in text or "open(path, 'w'" in text:
        found.append('opens config.json with open(path, "w")')
    if "write_config_atomic" not in text:
        found.append("does not call write_config_atomic")
    return found


def main(argv: list[str]) -> int:
    path = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parents[1] / "install.sh"
    found = problems(path.read_text(encoding="utf-8"))
    if not found:
        return 0
    print(MESSAGE, file=sys.stderr)
    print(f"{path}:", file=sys.stderr)
    for item in found:
        print(f"  {item}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
