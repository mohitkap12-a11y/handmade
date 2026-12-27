#!/usr/bin/env python3
"""Checks for the parts of ux_scan.py that the seeded benchmark can't cover. Standard library only.

Usage: python3 benchmarks/test_scanner.py
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

SCANNER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "skills", "handmade", "scripts", "ux_scan.py")
PAGE = """<!doctype html>
<html lang="en"><head><title>T</title><link rel="stylesheet" href="s.css"></head><body>
<p class="eyebrow">About us now</p>
<h1>We fix <em>bikes</em></h1>
</body></html>
"""
CSS = """:root { --paper: #F5F1E8; --accent: #C4643B; }
body { background: var(--paper); }
.eyebrow { text-transform: uppercase; }
"""


class Scan(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.write("index.html", PAGE)
        self.write("s.css", CSS)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, name, text):
        with open(os.path.join(self.tmp.name, name), "w", encoding="utf-8") as f:
            f.write(text)

    def run_scan(self, *args):
        return subprocess.run([sys.executable, SCANNER, self.tmp.name, *args], capture_output=True, text=True)

    def found(self, *args):
        return json.loads(self.run_scan("--json", *args).stdout)

    def ids(self):
        return {f["rule"] for f in self.found()["findings"]}

    def test_three_tells_make_a_cluster(self):
        self.assertTrue({"A0", "A1", "A3", "A4"} <= self.ids())

    def test_two_tells_do_not(self):
        self.write("s.css", ".eyebrow { text-transform: uppercase; }")
        self.assertNotIn("A0", self.ids())

    def test_a_picture_answers_the_skeleton_tell(self):
        page = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures", "ai-look", "skeleton.html"), encoding="utf-8").read()
        self.write("p.html", page)
        self.assertIn("A21", self.ids())
        self.write("p.html", page.replace('<div class="demo">', '<img src="levers.webp" alt="A row of signal levers" width="1280" height="800"><div class="demo">'))
        self.assertNotIn("A21", self.ids())

    def test_keep_accepts_a_tell_with_its_reason(self):
        self.write(".handmaderc.json", json.dumps({"keep": {"A1": "our paper since 1974"}}))
        d = self.found()
        self.assertFalse({"A0", "A1"} & {f["rule"] for f in d["findings"]})
        self.assertEqual(d["kept"]["A1"], {"reason": "our paper since 1974", "found": True})
        self.assertIn("our paper since 1974", self.run_scan().stdout)

    def test_project_words(self):
        self.write(".handmaderc.json", json.dumps({"words": ["bikes"]}))
        self.assertTrue(any("doesn't use" in f["message"] for f in self.found()["findings"]))

    def test_ignore_with_reason_and_unused_ignores(self):
        self.write("index.html", PAGE.replace('<p class="eyebrow">', '<p class="eyebrow"><!-- handmade-ignore: A3 -- issue name -->'))
        self.assertNotIn("A3", self.ids())
        self.assertIn("0 unused", self.run_scan("--unused-ignores").stdout)
        self.write("index.html", PAGE.replace("</body>", "<p>Fine</p><!-- handmade-ignore: C15 --></body>"))
        r = self.run_scan("--unused-ignores", "--fail-on", "P3")
        self.assertIn("1 unused", r.stdout)
        self.assertEqual(r.returncode, 1)

    def test_reduced_motion_is_checked_across_the_project(self):
        self.write("m.css", "@keyframes a { to { transform: translateX(9px); } }")
        self.assertIn("MO5", self.ids())
        self.write("n.css", "@media (prefers-reduced-motion: reduce) { * { animation: none; } }")
        self.assertNotIn("MO5", self.ids())

    def test_sarif(self):
        d = json.loads(self.run_scan("--sarif").stdout)
        self.assertEqual(d["version"], "2.1.0")
        r = d["runs"][0]["results"][0]
        self.assertGreaterEqual(r["locations"][0]["physicalLocation"]["region"]["startLine"], 1)
        self.assertIn(r["level"], ("error", "warning", "note"))

    def test_github_annotations(self):
        lines = self.run_scan("--github").stdout.splitlines()
        self.assertTrue(lines and all(x.startswith(("::warning file=", "::notice file=", "::error file=")) for x in lines))

    def test_fail_on(self):
        self.assertEqual(self.run_scan("--fail-on", "P2").returncode, 1)
        self.assertEqual(self.run_scan("--fail-on", "P1").returncode, 0)
        self.assertEqual(self.run_scan("--json", "--sarif").returncode, 2)


if __name__ == "__main__":
    unittest.main()
