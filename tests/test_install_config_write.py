"""install.sh must store mode through the atomic config writer."""

import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECK = ROOT / "scripts" / "check_install_config_write.py"


class InstallConfigWriteCheckTests(unittest.TestCase):
    def test_installer_uses_the_atomic_writer(self):
        proc = subprocess.run(
            [sys.executable, str(CHECK)],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)


if __name__ == "__main__":
    unittest.main()
