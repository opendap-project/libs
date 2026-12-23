#!/usr/bin/env python3
"""Checks the flex stack-up files against the page they transcribe: each file's layers (coverlay, adhesive and
dielectric thicknesses plus base copper, as the page counts them) sum to its published total, the layer count
matches the file name, and the file is odw stackup format v2 with no impedance class (classes belong to the
project). With tools' odw stackup on PATH, also runs `odw stackup stack` on each file.

Run: python3 stackups/test_stackups.py (from kicad/)
"""
import glob
import os
import re
import shutil
import subprocess
import tomllib
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = sorted(glob.glob(os.path.join(HERE, "*-flex-*.toml")))


class Stackups(unittest.TestCase):
    def test_files_exist(self):
        self.assertGreaterEqual(len(FILES), 7)

    def test_totals_match_the_page(self):
        for path in FILES:
            with open(path, "rb") as f:
                doc = tomllib.load(f)
            name = os.path.basename(path)
            self.assertEqual(doc["version"], 2, name)
            self.assertNotIn("class", doc, name)
            total = sum(L.get("base_um", L["thickness_um"]) for L in doc["layer"])
            self.assertAlmostEqual(total, doc["library"]["published_total_um"], places=6, msg=name)
            n = int(re.search(r"-(\d)l-", name).group(1))
            self.assertEqual(sum(L["type"] == "copper" for L in doc["layer"]), n, name)
            self.assertAlmostEqual(doc["library"]["published_total_um"] / 1000,
                                   float(re.search(r"-(0\.\d+)\.toml$", name).group(1)), delta=0.0006, msg=name)

    @unittest.skipIf(shutil.which("odw") is None, "odw not on PATH")
    def test_odw_reads_them(self):
        for path in FILES:
            r = subprocess.run(["odw", "stackup", "stack", path], capture_output=True, text=True)
            if "version = 1 expected" in r.stderr:
                self.skipTest("odw stackup older than format v2")
            self.assertEqual(r.returncode, 0, path + r.stderr)


if __name__ == "__main__":
    unittest.main()
