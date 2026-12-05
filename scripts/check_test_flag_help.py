#!/usr/bin/env python3
"""Reject --test help that still claims the respect flags turn honoring on.

45d45b7 made quiet hours and cooldown the default for --test. --ignore-quiet-hours
and --ignore-cooldown are the opt-outs. --respect-quiet-hours, --respect-cooldown,
and --as-live stayed in argparse with help text from when they were the switch
that turned honoring on, and the README bullet omitted --respect-cooldown.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

FLAGS = ("--respect-cooldown", "--respect-quiet-hours", "--as-live")
ALIAS = "Alias of the --test default"

MESSAGE = """\
--test already honors quiet hours and cooldown (45d45b7). --respect-quiet-hours, --respect-cooldown, and --as-live do not turn that on; they are aliases of the default. --ignore-quiet-hours and --ignore-cooldown are the opt-outs.
Fix the argparse help so each of those three flags says "Alias of the --test default", and name all three as aliases in the README --test bullet.
"""

HELP_RE = re.compile(
    r'add_argument\(\s*"(--(?:respect-cooldown|respect-quiet-hours|as-live))"\s*,\s*action="store_true"\s*,\s*help="([^"]*)"'
)


def problems(source: str, readme: str) -> list[str]:
    found: list[str] = []
    helps = dict(HELP_RE.findall(source))
    for flag in FLAGS:
        text = helps.get(flag)
        if text is None:
            found.append(f"{flag} help string was not found")
            continue
        if ALIAS not in text:
            found.append(f"{flag} help does not say {ALIAS!r} (it says {text!r})")
    bullet = ""
    for line in readme.splitlines():
        if line.startswith("- `--test TEXT`"):
            bullet = line
            break
    if not bullet:
        found.append("README has no --test TEXT bullet")
    else:
        if "aliases" not in bullet:
            found.append("README --test bullet does not call the flags aliases")
        for flag in FLAGS:
            if flag not in bullet:
                found.append(f"README --test bullet does not name {flag}")
    return found


def main(argv: list[str]) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parents[1]
    source = (root / "grokbot_notify_sounds.py").read_text(encoding="utf-8")
    readme = (root / "README.md").read_text(encoding="utf-8")
    found = problems(source, readme)
    if not found:
        return 0
    print(MESSAGE, file=sys.stderr)
    print(f"{root}:", file=sys.stderr)
    for item in found:
        print(f"  {item}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
