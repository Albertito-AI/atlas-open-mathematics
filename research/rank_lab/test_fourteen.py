"""Replay the proposed R06-S14 enumeration without importing a research module."""
import pathlib
import subprocess
import unittest


class SliceCertificate(unittest.TestCase):
    def test_classification_and_unit_pivots(self):
        root = pathlib.Path(__file__).resolve().parent
        result = subprocess.run(
            ["node", str(root / "fourteen.mjs")],
            check=True, capture_output=True, text=True, timeout=60
        )
        self.assertEqual(result.stdout, (root / "fourteen.txt").read_text(encoding="utf-8"))
        self.assertEqual(result.stderr, "")
