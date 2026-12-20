# Changelog

## Unreleased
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
