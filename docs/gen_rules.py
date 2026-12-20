#!/usr/bin/env python3
"""Regenerate docs/scanner-rules.md from the scanner's rule table."""
import importlib.util
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("ux_scan", os.path.join(ROOT, "skills", "handmade", "scripts", "ux_scan.py"))
m = importlib.util.module_from_spec(spec)
sys.modules["ux_scan"] = m
spec.loader.exec_module(m)

NAMES = {"swift": "Swift / SwiftUI", "i18n": "Localization", "web": "Web", "electron": "Electron", "email": "Email",
         "slop": "Anti-slop (copy & visuals)", "cli": "CLI", "tui": "TUI"}
ORDER = list(NAMES)

rows, seen = [], set()
for r in m.RULES:
    if (r.id, r.message) in seen:
        continue
    seen.add((r.id, r.message))
    rows.append((r.id, r.severity, r.surface, r.message, r.fix))
for rid, sev, surf, msg, fix, *_ in m.REPO_CHECKS:
    rows.append((rid, sev, surf, msg + " *(repo-level)*", fix))
rows.sort(key=lambda r: (ORDER.index(r[2]) if r[2] in ORDER else 99, m.SEV_ORDER[r[1]], r[0]))

out = ["# Scanner rules", "",
       f"Rules in `ux_scan.py` v{m.VERSION}, generated from the script. Every finding is a **lead**: confirm it by reading the code. "
       "IDs match `skills/handmade/references/review-checklist.md`.", "",
       "Regenerate after changing rules: `python3 docs/gen_rules.py > docs/scanner-rules.md`"]
cur = None
for rid, sev, surf, msg, fix in rows:
    if surf != cur:
        cur = surf
        out += ["", f"## {NAMES.get(surf, surf)}", "", "| ID | Severity | Finding | Suggested fix |", "|---|---|---|---|"]
    out.append(f"| `{rid}` | {sev} | {msg} | {fix.replace('|', '/')} |")
out += ["", f"**{len(rows)} rules.** To suppress a confirmed false positive, add a `handmade-ignore: <ID>` comment on the same line or the line above. "
        "To turn a rule off, list it under `disable` in `.handmaderc.json`.", ""]
print("\n".join(out))
