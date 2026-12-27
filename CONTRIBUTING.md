# Contributing to Handmade

Thanks for helping make agent-built software feel cared for.

## High-value contributions
1. **Bad → good examples** (`skills/handmade/examples/`). One pattern per file: a ❌ Bad code or copy block, a list of what the user experiences, a ✅ Good block, and a "Why it's better" line. Use the fictional product "Stash" or your own invented one. Never use real brands' copy.
2. **Scanner fixtures** (`benchmarks/fixtures/`). Add a file with a real-world pattern the scanner misses (mark the line `seed: <RULE>`), or a clean file the scanner wrongly flags. Then improve the rule in `skills/handmade/scripts/ux_scan.py`. A rule about looks says when the look is fine, and has a near miss in `fixtures/chosen-look/`. `python3 benchmarks/score.py` must stay at ≥ 90% recall and precision.
3. **Eval cases** (`evals/<case>/prompt.md` + `graders/`). Prefer cheap deterministic graders (`regex`, `file_exists`, `tool_used`). Use `llm` rubrics with concrete PASS/FAIL conditions. See the Claude Code plugin evals docs.
4. **Surface guides.** Corrections or additions to `references/` with a source link in `references/sources.md`.

## Rules for guidance text
- Be specific and actionable. Write "Hit targets ≥ 44 pt", not "make buttons big enough".
- Paraphrase sources. Don't paste upstream text. Add the source to `sources.md`.
- Practise what we preach: no slop words, no emoji decoration, no invented stats.
- Keep `SKILL.md` under ~300 lines. Detail belongs in `references/`.

## Before opening a PR
```
python3 benchmarks/score.py
python3 benchmarks/test_scanner.py
python3 docs/build_site.py          # rebuilds the docs, checks counts and links
python3 skills/handmade/scripts/ux_scan.py . --list-rules
claude plugin validate .          # if you have Claude Code
claude plugin eval . --tag smoke  # optional; uses your Claude usage
```
