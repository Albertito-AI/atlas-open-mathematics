"""Exact deterministic test vectors and negative controls."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

import receipt

HERE = Path(__file__).resolve().parent
TRUSTED = "b2fb0013c4788da635c0e018e1ec7f04f878e53e7b45c7c0ae50b20a500143c0"


class Receipts(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.items = []
        for key, value in zip("abc", [b"abc", b"", bytes([0, 255])]):
            path = self.folder / key
            path.write_bytes(value)
            self.items.append(f"{key}={path}")
        self.manifest = self.folder / "receipt.json"
        self.data = receipt.encode(receipt.build(self.items))
        self.manifest.write_bytes(self.data)

    def test_vectors(self):
        for n, expected in enumerate((
            "efae858884bba55f06371ed85d750abdecca88bd5fbda5a5a5cf1a596891d40c",
            "3758a0c83b12da8e3b1dae8dc8211245690e8f1dc800f160a4893b54778ab309",
            TRUSTED
        ), 1):
            self.assertEqual(receipt.build(self.items[:n])["root"], expected)
        self.assertEqual(receipt.verify(self.manifest, TRUSTED, self.items[::-1]), TRUSTED)
        self.assertNotIn(str(self.folder).encode(), self.data)

    def test_external_anchor_and_rewritten_history(self):
        (self.folder / "a").write_bytes(b"abd")
        with self.assertRaises(ValueError):
            receipt.verify(self.manifest, TRUSTED, self.items)
        forged = receipt.build(self.items)
        self.manifest.write_bytes(receipt.encode(forged))
        with self.assertRaises(ValueError):
            receipt.verify(self.manifest, TRUSTED, self.items)
        self.assertEqual(receipt.verify(self.manifest, forged["root"], self.items), forged["root"])

    def test_membership_and_label_changes(self):
        for change in [self.items[:2], self.items + ["d=" + str(self.folder / "a")],
                       ["z=" + str(self.folder / "a")] + self.items[1:]]:
            with self.assertRaises(ValueError):
                receipt.verify(self.manifest, TRUSTED, change)

    def test_previous(self):
        prev = "00"*32
        obj = receipt.build(self.items, prev)
        self.assertEqual(obj["root"], "e6be80dfce3592bf70f634a064e28ef229ac653ff366285fe0d5c07b8b1ebb8e")
        self.manifest.write_bytes(receipt.encode(obj))
        self.assertEqual(receipt.verify(self.manifest, obj["root"], self.items, prev), obj["root"])
        for wrong in [None, TRUSTED]:
            with self.assertRaises(ValueError):
                receipt.verify(self.manifest, obj["root"], self.items, wrong)

    def test_noncanonical_and_hostile_manifests(self):
        for data in (self.data + b" ", b'{"path":"../../x"}', self.data.replace(
                b'{"files"', b'{"root":"untrusted","files"'), b"a" * 65537):
            self.manifest.write_bytes(data)
            with self.assertRaises(ValueError):
                receipt.verify(self.manifest, TRUSTED, self.items)

    def test_invalid_inputs(self):
        for items in [[], self.items * 2, ["no_equals"], ["x="], ["x=" + str(self.folder)],
                      ["../" + self.items[0]], ["A=" + str(self.folder / "a")],
                      ["x" * 64 + self.items[0]], self.items * 43]:
            with self.assertRaises(ValueError):
                receipt.build(items)
        for value in ["", "0" * 63, TRUSTED.upper(), TRUSTED + "\n"]:
            with self.assertRaises(ValueError):
                receipt.build(self.items, value)
        with self.assertRaises(ValueError):
            receipt.read_local(self.folder / "a", 2)

    def test_cli(self):
        command = [sys.executable, "-B", str(HERE / "receipt.py")]
        raw = subprocess.check_output(command + ["build"] + self.items)
        self.assertEqual(raw, self.data)
        got = subprocess.check_output(command + ["verify", str(self.manifest), "--root",
                                                 TRUSTED] + self.items)
        self.assertEqual(got.decode().strip(), TRUSTED)

    @unittest.skipUnless(shutil.which("node"), "Node not installed")
    def test_independent_node_verifier(self):
        command = [shutil.which("node"), str(HERE / "verify.mjs"), str(self.manifest), "--root"]
        for n in (1, 2, 3, 5, 9, 128):
            items = [f"sample{i}={self.folder / 'c'}" for i in range(n)]
            prev = TRUSTED if n % 2 else None
            rec = receipt.build(items, prev)
            self.manifest.write_bytes(receipt.encode(rec))
            args = command + [rec["root"]] + (["--previous", prev] if prev else []) + items[::-1]
            self.assertEqual(subprocess.check_output(args).decode().strip(), rec["root"])
        for wrong in [command + ["1" * 64] + items, args + [items[0]], args[:-1]]:
            self.assertNotEqual(subprocess.run(wrong, capture_output=True).returncode, 0)
        self.manifest.write_bytes(self.manifest.read_bytes() + b" ")
        self.assertNotEqual(subprocess.run(args, capture_output=True).returncode, 0)


if __name__ == "__main__":
    unittest.main()
