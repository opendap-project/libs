#!/usr/bin/env python3
"""Golden check of generate.py: generated into a temporary folder, the drawing sheet, the feature-block template and
the load-switch example's generated files equal the committed files byte for byte, and two runs write the same bytes
(every table carries its own stable uuid, so KiCad's writer never invents one). The schematics are normalised by KiCad's writer
(kicad-cli sch upgrade), so the comparison needs kicad-cli and is skipped without it.

Run: python3 templates/test_generate.py (from kicad/)
"""
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
KICAD = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import generate  # noqa: E402

FILES = ["drawing-sheets/opendap.kicad_wks", "templates/feature-block/feature-block.kicad_sch"]


def generate_into(root):
    """Run the generator into `root`, in its own process: it keeps module state between runs, as a script would not."""
    code = f"import sys; sys.path.insert(0, {HERE!r}); import generate; generate.ROOT = {str(root)!r}; generate.main()"
    subprocess.run([sys.executable, "-c", code], check=True, stdout=subprocess.DEVNULL)
    # KiCad's per-user project state (.kicad_prl) is written beside the project and never committed.
    return {os.path.relpath(os.path.join(d, f), root): open(os.path.join(d, f), "rb").read()
            for d, _, fs in os.walk(root) for f in fs if not f.endswith(".kicad_prl")}


class Generate(unittest.TestCase):
    @unittest.skipUnless(generate.kicad_cli(), "kicad-cli not found: the schematics need KiCad's writer")
    def test_the_generated_files_are_the_committed_ones(self):
        with tempfile.TemporaryDirectory() as tmp:
            made = generate_into(tmp)
        self.assertTrue(set(FILES) <= set(made))
        for rel, data in sorted(made.items()):
            with self.subTest(rel):
                self.assertTrue(os.path.isfile(os.path.join(KICAD, rel)), f"{rel} is generated but not committed")
                with open(os.path.join(KICAD, rel), "rb") as fh:
                    self.assertEqual(data, fh.read(), f"{rel} differs: run python3 templates/generate.py")

    @unittest.skipUnless(generate.kicad_cli(), "kicad-cli not found: the schematics need KiCad's writer")
    def test_two_runs_write_the_same_bytes(self):
        with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
            self.assertEqual(generate_into(a), generate_into(b))


if __name__ == "__main__":
    unittest.main()
