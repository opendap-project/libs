#!/usr/bin/env python3
"""Checks the flex project template (templates/flex/, written by flex_template.py): the flex role layers
named as CRAFT-201, the coverlay bridge as the mask minimum web, the board thickness of its stack-up, the
fabrication notes naming the CRAFT-212 terms, process = "flex" in the craft configuration, and rule sources
that exist in this library. With KiCad's Python (pcbnew importable) it also checks the files are current.

Run: python3 templates/test_flex_template.py (from kicad/)
"""
import os
import re
import subprocess
import sys
import tomllib
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
KICAD = os.path.dirname(HERE)
FLEX = os.path.join(HERE, "flex")
KICAD_PY = "/Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/Current/bin/python3"
ROLES = {"User.11": "F.Stiffener.PI", "User.12": "B.Stiffener.PI", "User.13": "F.Stiffener.FR4",
         "User.14": "B.Stiffener.FR4", "User.15": "F.Stiffener.Steel", "User.16": "B.Stiffener.Steel",
         "User.17": "Bend.Lines", "User.18": "F.Shield", "User.19": "B.Shield"}
TERMS = ["polyimide", "adhesive", "coverlay", "stiffener", "thickness"]   # CRAFT-212


class FlexTemplate(unittest.TestCase):
    def setUp(self):
        with open(os.path.join(FLEX, "flex.kicad_pcb"), encoding="utf-8") as fh:
            self.pcb = fh.read()

    def test_role_layers_named(self):
        for lid, name in ROLES.items():
            self.assertRegex(self.pcb, r'\(\d+ "%s" user "%s"\)' % (re.escape(lid), re.escape(name)))

    def test_board_setup(self):
        self.assertIn("(solder_mask_min_width 0.2032)", self.pcb)
        self.assertIn("(thickness 0.156)", self.pcb)

    def test_notes(self):
        notes = re.search(r'\(gr_text "(Fabrication notes[^"]*)"', self.pcb).group(1).lower()
        self.assertEqual([t for t in TERMS if t not in notes], [])

    def test_craft_and_rules(self):
        with open(os.path.join(FLEX, "flex.craft.toml"), "rb") as fh:
            craft = tomllib.load(fh)
        self.assertEqual(craft["process"], "flex")
        self.assertEqual(craft["thickness_mm"], 0.156)
        self.assertNotIn("coverlay_expansion_mm", craft)   # the fab's figure, not published
        with open(os.path.join(FLEX, "flex.dru.toml"), "rb") as fh:
            dru = tomllib.load(fh)
        for src in dru["sources"]:
            rel = src.split("hardware/lib/opendap/kicad/", 1)[1]
            self.assertTrue(os.path.exists(os.path.join(KICAD, rel)), src)

    @unittest.skipUnless(os.path.exists(KICAD_PY), "KiCad's Python not found")
    def test_current(self):
        r = subprocess.run([KICAD_PY, os.path.join(HERE, "flex_template.py"), "--check"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)


if __name__ == "__main__":
    sys.exit(unittest.main())
