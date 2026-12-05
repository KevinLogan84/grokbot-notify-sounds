"""--test help must describe the respect flags as aliases of the default."""

import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECK = ROOT / "scripts" / "check_test_flag_help.py"


class TestFlagHelpCheckTests(unittest.TestCase):
    def test_respect_flags_are_described_as_aliases(self):
        proc = subprocess.run(
            [sys.executable, str(CHECK)],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)


if __name__ == "__main__":
    unittest.main()
