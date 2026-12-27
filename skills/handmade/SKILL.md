---
name: handmade
description: UX that feels handmade, not generated. Use whenever building, changing or reviewing anything a user sees or types into - app screens, menu bar apps, settings, lists, forms, delete/save/sync flows, onboarding, paywalls, websites, landing and docs pages, emails, charts, dashboards, AI chat and agent interfaces, CLI commands, flags, help text, errors and TUIs - on macOS, iOS/iPadOS, Android, Windows, Linux or the web. Also use for "review UX", "polish", "redesign", "make it bolder", "feels janky/generic/AI-made", "button hangs", "add undo", "loading/empty/error state", "native feel", "HIG", "accessibility", "design tokens".
when_to_use: Building or reviewing any user-facing UI, page, copy, command or output; fixing UX bugs; removing generic AI-looking design or copy.
license: MIT (code) / CC-BY-4.0 (docs)
---

# Handmade

**Mission:** everything you ship feels instant, honest, forgiving, native to its platform, and clearly made by someone with taste. Never generic "AI slop".

Paths below are relative to this skill's directory (`${CLAUDE_SKILL_DIR}`).

## Step 0 — Read the project's direction
1. Look for `DESIGN.md` (repo root, `docs/`, or `.handmade/`). If it exists, **it overrides generic taste defaults** in this skill (never overrides accessibility or interaction-safety rules). Follow its tokens, voice, references and glossary exactly. Its "Kept on purpose" and "Learned" sections are decisions already made: don't raise them again.
2. If it doesn't exist and you are building visible UI or copy: write a short provisional direction in your plan using `templates/DESIGN.md` headings, and suggest running `/handmade:ux-init` to make it permanent. Don't invent a brand silently.

## Step 1 — Detect surfaces, load only what applies

| Signal in repo | Surface | Load |
|---|---|---|
| `*.swift` + `import SwiftUI/AppKit`, `MenuBarExtra`, `.xcodeproj`, `Package.swift` (macOS platform) | macOS native | `references/macos/conventions.md`, `swiftui-patterns.md`, `menu-bar-apps.md` (if menu bar) |
| `import UIKit`, iOS deployment target, `TabView` + `NavigationStack` on iPhone | iOS / iPadOS | `references/ios/ios-ipados.md` |
| `electron`, `@tauri-apps`, `src-tauri/` | desktop web-shell | `references/macos/electron-tauri.md`, `references/web/web-app.md`, + OS convention files |
| `*.xaml`, WinUI/WPF/WinForms, `.csproj` with `UseWPF`/WinUI | Windows desktop | `references/desktop/windows.md` |
| `AndroidManifest.xml`, Jetpack Compose, `res/layout`, React Native or Flutter with an `android/` folder | Android | `references/android/android.md` |
| GTK/libadwaita, Qt/QML, `.desktop` files, Flatpak manifest | Linux desktop | `references/desktop/linux.md` |
| `next`, `astro`, `vite`, `remix`, `nuxt`, `sveltekit`, `index.html`, Tailwind | web | `references/web/web-app.md`; phones and touch → `mobile-web.md`; tables, admin, analytics → `dashboards.md`; marketing pages → `product-site.md`; docs → `docs-sites.md` |
| `ai`, `@ai-sdk`, `openai`, `@anthropic-ai/sdk`, streaming answers, tool calls, approvals | AI features | `references/web/ai-interfaces.md` |
| `.mjml`, `react-email`, `emails/`, transactional templates | email | `references/web/email.md` |
| charts: `recharts`, `d3`, `chart.js`, `Swift Charts`, `plotly`, `matplotlib` | data viz | `references/web/charts-dataviz.md` |
| `cobra`, `clap`, `click`, `typer`, `argparse`, `commander`, `yargs`, `oclif`, `urfave/cli` | CLI | `references/terminal/cli.md` |
| `bubbletea`, `ratatui`, `textual`, `ink`, `crossterm`, `tview`, `blessed` | TUI | `references/terminal/tui.md` |
| onboarding, first run, paywall, pricing, upgrade, trial, IAP, StoreKit, Stripe checkout | flows | `references/flows/onboarding.md`, `paywall-pricing.md` |
| `Localizable`, `.xcstrings`, `i18n`, `locales/`, `gettext`, RTL | localization | `references/flows/i18n.md` |

**Always load:** `references/core/principles.md`, `core/interaction-feedback.md`, `core/states-and-copy.md`, `core/accessibility.md`, `core/anti-slop.md`.

**Then only what the task needs:**

| The task involves | Load |
|---|---|
| anything visual, new or changed | `core/ai-tells.md`, `design/type-color-layout.md`, `taste/references.md`, matching `examples/` |
| "what should it look like", a new page or a redesign | `design/direction.md`, `design/making.md`, `design/page-shapes.md` |
| motion, gestures, transitions | `core/motion.md` |
| lists, tables, cards, forms, profiles | `core/stress-data.md` |
| page copy, headlines, launch text | `core/copywriting.md` |
| a hero picture, a render, an illustration | `design/making.md` |
| screenshots, icons, logos, social cards, slides | `design/visuals.md` |
| tokens, components, an existing design system, handoff | `design/systems.md` |
| user research, reviews, usability tests | `design/research.md` |
| a score or a comparison | `core/scoring.md` |

Examples beat rules: imitate the *good* halves.

## Step 2 — Pick the mode

### BUILD (new feature, screen, page, command, email…)
Write a **UX spec** first (format: `templates/ux-spec.md`; keep it in the plan unless asked for a file). It must cover: who and what job · every action with its latency class · pending/success/failure/cancel feedback · undo or confirm for every destructive action · loading/empty/partial/error/offline/permission/overflow states · keyboard path and focus · platform conventions · **the real copy**. Then build it. Then run AUDIT on only what you changed and fix findings before saying done.

### AUDIT (existing code)
1. Map screens/pages/commands, entry points, and every action that mutates data or waits on I/O.
2. Scanner for leads: `python3 scripts/ux_scan.py <repo> --json` (whole repo) or `--diff [base]` (changed lines only). Leads, not verdicts — open each one.
3. Walk `references/review-checklist.md` for the detected surfaces; apply `core/interaction-feedback.md` §2/§4 to every action.
4. Report with `templates/report.md`, P0 first. Fix in severity order unless the user asked for review only.
5. For high-stakes reviews, or when you wrote the code yourself, delegate to the `ux-auditor` agent (fresh context, so you aren't grading your own work) and `ux-verifier` (runs and looks at the real thing).

### DESIGN (what should it be?)
Decide before drawing: `design/direction.md`. Say in one line which kind of surface this is (work, read, decide, experience) and what must stay. Study real references that are open in front of you, find one idea in the subject, decide the one thing to make (`design/making.md`), then finish that one. A page that has to win somebody over follows `../ux-page/SKILL.md`, and the `ux-critic` agent judges its screenshots before the owner does.

### POLISH (user picks issues)
Fix only the chosen items, smallest diff, in the product's own style; re-verify each.

### Plain requests and the command behind them
The commands are for people. If someone asks in their own words, follow the same file yourself.

| They say | Follow |
|---|---|
| "make it pop", "too busy", "more premium" | `../ux-tune/SKILL.md` |
| "make me a landing page", "it looks like AI" | `../ux-page/SKILL.md` |
| "redesign this" | `../ux-redesign/SKILL.md` |
| "show me options" | `../ux-prototype/SKILL.md` |
| "what if the name is really long" | `../ux-stress/SKILL.md` |
| "this animation feels off" | `../ux-motion/SKILL.md` |
| "always / never do that" | `../ux-learn/SKILL.md` |

## Severity
- **P0 Broken trust** — data loss; destructive action with no undo/confirm; frozen UI; silent failure; double-submit; secrets exposed; CLI exits 0 on failure; terminal left broken; page unusable on mobile; fabricated testimonials/stats.
- **P1 Feels broken** — async action without feedback; stale UI after mutation; missing loading/empty/error state; clipped layout; standard shortcut missing; focus lost; settings lost; no `--help`; layout shift; inaccessible control.
- **P2 Generic or non-native** — web-isms in desktop apps; wrong platform idioms; ignores dark mode/accent/system font; AI-slop visuals or copy; no context menu; no state restoration; ignores `NO_COLOR`/non-TTY.
- **P3 Polish** — motion curves, spacing rhythm, copy tone, tooltips, alignment.

## Non-negotiables while fixing or building
- Fit the product's existing language and `DESIGN.md`; don't restyle unrelated screens.
- Prefer platform components over custom ones.
- Never block the UI thread / event loop with I/O.
- Every async action follows `core/interaction-feedback.md` §2; every destructive action follows §4.
- One AI tell is a question, a cluster is a finding (`core/ai-tells.md`). Never swap one default look for its opposite.
- Write real, specific copy. No placeholder text, no emoji decoration, no marketing fluff inside tools. Never invent testimonials, metrics, logos or user counts.
- Minimal diffs; no drive-by refactors; no new dependency without saying why.
- Product decisions (removing features, pricing, brand changes) go under **Needs decision**. Don't guess.

## Verification (do it, don't claim it)
- Build and tests pass.
- **Slow path:** inject a DEBUG delay of 2–3 s; pending UI shows, no double-fire, the app stays responsive.
- **Failure path:** inject a DEBUG error; the message is specific and actionable, and state rolls back.
- **Keyboard only** through the changed flow.
- **Appearance:** light, dark, increased contrast, reduced motion, smallest and largest window/viewport (web 320 px), largest Dynamic Type (iOS).
- **Terminal:** pipe through `| cat`, `NO_COLOR=1`, a 60-column window, and PowerShell if cross-platform.
- **Web:** `python3 scripts/render_check.py <dir or url>` measures the finished page in the Chrome you already have, at phone and desktop widths. Then Lighthouse or equivalent, and a throttled network.
- **Worst-case data** in every list, table, card and form you touched.
- **Look at it:** screenshot and inspect it like a picky designer. Ask "Could this be any product?" and "What did somebody make here?" If the answers are yes and nothing, it isn't done.
- **Let someone else look:** for any page, hand the screenshots to a new `ux-critic` agent without saying what you meant. You can't see your own page.

## Files in this skill
- `references/core/*` — principles, async/undo contract, states & copy, accessibility, anti-slop, AI tells, motion, worst-case data, copywriting, scoring
- `references/design/*` — direction, making the picture, page shapes, type/colour/layout, visuals, systems, research
- `references/{macos,ios,android,desktop,web,terminal,flows}/*` — surface-specific rules
- `references/taste/references.md` — real products to study and what to take from each
- `references/review-checklist.md` — ID'd checklist (C, A, MO, V, M, MB, E, I, AN, D, W, MW, WK, AG, EM, DV, DS, F, T, TU)
- `examples/*.md` — bad → good pairs per surface
- `templates/` — `DESIGN.md`, `ux-spec.md`, `report.md`
- `scripts/ux_scan.py` — lead finder over source files (`--json`, `--sarif`, `--github`, `--diff`, `handmade-ignore:` comments, `.handmaderc.json`)
- `scripts/render_check.py` — measures the rendered page in an installed Chrome, Edge or Chromium
- `references/sources.md` — upstream guidelines and companion skills
