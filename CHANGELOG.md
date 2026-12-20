# Changelog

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
