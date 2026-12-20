#!/usr/bin/env python3
"""Score the handmade scanner against seeded fixtures.

Seeds are marked in fixture files with `seed: ID[,ID]` comments (scanner-detectable)
or `seed-agent: ID ...` (issues only a reviewing agent can find — counted separately).

Usage: python3 benchmarks/score.py [--json]
"""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FIX = os.path.join(HERE, "fixtures")
SCANNER = os.path.join(HERE, "..", "skills", "handmade", "scripts", "ux_scan.py")
SEED = re.compile(r"seed:\s*([A-Z0-9]+(?:\s*,\s*[A-Z0-9]+)*)")
AGENT = re.compile(r"seed-agent:\s*([A-Z0-9]+)")


def seeds():
    key, agent_only = set(), []
    for dp, _, fns in os.walk(FIX):
        for fn in fns:
            p = os.path.join(dp, fn)
            rel = os.path.relpath(p, FIX)
            with open(p, encoding="utf-8") as f:
                for i, line in enumerate(f, 1):
                    for m in SEED.finditer(line):
                        if line[max(0, m.start() - 6):m.start()].endswith("agent:"):
                            continue
                        for rid in m.group(1).split(","):
                            key.add((rel, i, rid.strip()))
                    for m in AGENT.finditer(line):
                        agent_only.append((rel, i, m.group(1)))
    return key, agent_only


def main():
    key, agent_only = seeds()
    out = subprocess.run([sys.executable, SCANNER, FIX, "--json", "--max-per-rule", "1000"],
                         capture_output=True, text=True, check=True).stdout
    findings = json.loads(out)["findings"]
    found = {(f["file"], f["line"], f["rule"]) for f in findings}

    def hit(k):
        rel, line, rid = k
        return any((rel, line + d, rid) in found for d in (-1, 0, 1))

    tp = {k for k in key if hit(k)}
    missed = sorted(key - tp)

    def matched(f):
        return any((f[0], f[1] + d, f[2]) in key for d in (-1, 0, 1))
    fps = sorted(f for f in found if not matched(f))
    recall = len(tp) / len(key) if key else 0
    precision = (len(found) - len(fps)) / len(found) if found else 0
    res = {"seeded": len(key), "detected": len(tp), "recall": round(recall, 3),
           "findings": len(found), "false_positives": len(fps), "precision": round(precision, 3),
           "agent_only_seeds": len(agent_only), "missed": missed, "false_positive_list": fps}
    if "--json" in sys.argv:
        print(json.dumps(res, indent=2))
    else:
        print(f"Scanner benchmark — {len(key)} scanner-detectable seeds, {len(agent_only)} agent-only seeds")
        print(f"  recall    {res['recall']:.1%}  ({len(tp)}/{len(key)})")
        print(f"  precision {res['precision']:.1%}  ({len(found) - len(fps)}/{len(found)} findings match a seed)")
        for m in missed:
            print(f"  MISSED  {m[0]}:{m[1]} {m[2]}")
        for f in fps:
            print(f"  FP      {f[0]}:{f[1]} {f[2]}")
        print("Agent-only seeds are graded by the plugin eval suite (evals/), not by this script.")
    return 0 if recall >= 0.9 and precision >= 0.9 else 1


if __name__ == "__main__":
    sys.exit(main())
