# Changelog

## 2.0.0
Handmade now covers the whole job, from choosing a direction to checking the finished page. We read ten public design skills first and closed the gaps ([docs/coverage.md](docs/coverage.md)).

**A page has to be made, not only cleaned up.** Four pages built with an earlier draft of this version passed every rule and still looked generated. The skill now asks for references that are open in front of you, one idea from the subject, one made picture that carries the page (`design/making.md`), a first screen that isn't the default skeleton, and a verdict from `ux-critic`, a reviewer who sees only screenshots mixed with real sites. `studio.py` is a small photo studio for Blender, `blind.py` shuffles the screenshots.

**New commands:** `ux-page`, `ux-direct`, `ux-prototype`, `ux-redesign`, `ux-tune`, `ux-motion`, `ux-stress`, `ux-copy`, `ux-system`, `ux-learn`. `ux-audit` takes `--score`.

**New guides:** the second wave of AI look with when each one is fine, motion, worst-case data, copywriting, scoring, finding a direction, making the picture, page shapes, type, colour and layout, pictures and brand pieces, design systems, research, websites on phones, dashboards, interfaces for AI features, Android. Five new examples.

**Scanner**
- 35 new rules: twenty-one tells of the AI look and one for three or more on a page, plus motion, phones, AI features, Android and headings.
- `--sarif` and `--github` output, `--unused-ignores`, reasons on ignore comments, `keep` for a look you chose, `words` for ones you never use.
- A media query such as `(min-width: 1000px)` is no longer reported as a fixed width.

**`render_check.py`** opens the finished page in the browser you already have and measures it at four widths, in light and dark.

**Changed advice:** things now ease out when they leave as well as when they arrive, and leave a little faster. Version 1 said ease in, which delays the answer to a press. Android's own exit curve is the exception.

**Website:** redesigned, with docs pages built from the plugin's own files so they can't disagree with it.

**If you update:** rule IDs from version 1 keep their meaning. If CI uses `--fail-on P2` or `P3`, new rules may report existing pages. Scores from version 1 and 2 use different checklists, so don't compare them.

## 1.0.1 (website only)
Website fixes from a Handmade review of the site itself:
- Install command now sits in the first screen on 1280×720 laptops (smaller desktop h1, even hero columns, 18 px lede).
- Button outlines meet 3:1 (new `--edge` token); Copy buttons have distinct names and announce the result; 44 px targets on touch screens.
- Demo keeps keyboard focus when the Undo toast closes or the last item is deleted; the toast waits while focused or hovered and no longer covers a row.
- Fraunces subset and trimmed to the weights and axes in use (271 KB → 88 KB); 64 px and 180 px icons instead of the 1024 px PNG.
- Version and release date in the hero, `sitemap.xml`, OS-aware copy fallback, labelled terminal samples, a header on the 404 page.

## 1.0.0 — 2026-12-21
First public release.
- `handmade` master skill: core principles, the async action and destructive-action contracts, states and copy, accessibility, and anti-slop rules.
- Surface guides: macOS (conventions, SwiftUI, menu bar, Electron/Tauri), iOS/iPadOS, Windows, Linux, web apps, product sites, docs sites, email, charts, CLI, TUI, onboarding, paywalls and pricing, i18n and RTL, and taste references.
- 9 bad → good examples; DESIGN.md, UX spec and report templates.
- Commands: `ux-init`, `ux-spec`, `ux-audit`, `slop-check`, `ux-polish`.
- Agents: `ux-auditor` (read-only, fresh context) and `ux-verifier` (runs and inspects the product).
- `ux_scan.py` v1.0.0: about 45 rules, JSON output, git diff mode, ignore comments, `.handmaderc.json`, test files skipped by default.
- Scanner benchmark (55 seeds) and a 10-case `claude plugin eval` suite.
- Website in `site/`, built with Handmade's own process (`DESIGN.md` → spec → build → scan → verify), deployed to GitHub Pages by `.github/workflows/pages.yml`.
