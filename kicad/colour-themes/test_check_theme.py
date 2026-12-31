#!/usr/bin/env python3
"""Checks check_theme.py (CRAFT-103): the committed theme passes, and each rule fails on a theme that breaks it.

Run: python3 colour-themes/test_check_theme.py (from kicad/)
"""
import copy
import json
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import check_theme  # noqa: E402

THEME = os.path.join(HERE, "opendap.json")


def theme():
    with open(THEME, encoding="utf-8") as fh:
        return json.load(fh)


def errors_with(**keys):
    t = copy.deepcopy(theme())
    t["schematic"].update(keys)
    return check_theme.check(t)[0]


class CheckTheme(unittest.TestCase):
    def test_the_committed_theme_passes(self):
        errors, rows, pairs = check_theme.check(theme())
        self.assertEqual(errors, [])
        self.assertEqual(len(rows), len(check_theme.ROLES) - 1)   # every key but the background
        self.assertTrue(all(d >= check_theme.MIN_DELTA_E for _, _, d in pairs))

    def test_text_below_4_5_to_1_fails(self):
        self.assertTrue(any(e.startswith("reference:") and "text needs 4.5:1" in e
                            for e in errors_with(reference="rgb(200, 200, 200)")))

    def test_a_line_below_3_to_1_fails(self):
        self.assertTrue(any(e.startswith("wire:") and "line needs 3.0:1" in e
                            for e in errors_with(wire="rgb(220, 220, 220)", junction="rgb(220, 220, 220)")))

    def test_a_dark_fill_fails(self):
        self.assertTrue(any(e.startswith("component_body:") and "1.2:1" in e
                            for e in errors_with(component_body="rgb(120, 120, 120)")))

    def test_two_groups_too_close_fail(self):
        ink = theme()["schematic"]["reference"]
        self.assertTrue(any("too close" in e or "already uses" in e
                            for e in errors_with(label_global=ink)))

    def test_a_missing_key_and_overridden_item_colours_fail(self):
        t = copy.deepcopy(theme())
        del t["schematic"]["wire"]
        t["schematic"]["override_item_colors"] = True
        errors = check_theme.check(t)[0]
        self.assertTrue(any("missing from the theme" in e and "wire" in e for e in errors))
        self.assertIn("override_item_colors must be false", errors)

    def test_the_command_line_exit_codes(self):
        run = lambda *a: subprocess.run([sys.executable, os.path.join(HERE, "check_theme.py"), *a],
                                        capture_output=True, text=True)
        self.assertEqual(run().returncode, 0)
        self.assertEqual(run("--bogus").returncode, 2)
        self.assertEqual(run(os.path.join(HERE, "nope.json")).returncode, 2)


if __name__ == "__main__":
    unittest.main()
