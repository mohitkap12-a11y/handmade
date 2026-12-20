<p align="center">
  <img src=".claude-plugin/icon.png" alt="Handmade logo: a lowercase h inside a stitched border" width="96">
</p>

# Handmade

**UX that feels handmade, not generated.**

[![License: MIT](https://img.shields.io/badge/code-MIT-black.svg)](LICENSE)
[![License: CC BY 4.0](https://img.shields.io/badge/docs-CC%20BY%204.0-black.svg)](LICENSE-DOCS)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-D96B43.svg)](#install)
![Version](https://img.shields.io/badge/version-1.0.0-black.svg)

Handmade is a Claude Code plugin that makes coding agents design and review user experience like a careful senior product designer. It covers macOS, iOS, Windows and Linux desktop apps, websites, web apps, email, and command-line tools. It adds skills, two subagents, a local scanner, and an eval suite, so agent-built software stops looking and behaving the same.

**Website:** https://mohitkap12-a11y.github.io/handmade/

[Install](#install) · [Quick start](#quick-start) · [Commands](#commands) · [Agents](#agents) · [Scanner](#scanner) · [How it works](#how-it-works) · [FAQ](#faq)

---

## Why

Agent-written interfaces tend to fail in the same ways:

- **They look generic:** purple gradients, emoji bullets, three identical feature cards, "Supercharge your workflow".
- **They feel broken:** a Delete button that hangs for two seconds with no feedback, errors swallowed silently, no undo, no empty or error states.
- **They ignore the platform:** iOS idioms in Mac apps, web habits in Electron, CLIs that print stack traces to stdout and exit 0.

Handmade gives the agent specific rules, real examples, and a project-level design direction. It also separates building from reviewing, so the agent that wrote the code doesn't grade it.

## Install

### Claude Code
From inside a session:
```text
/plugin marketplace add mohitkap12-a11y/handmade
/plugin install handmade@handmade
```
Or from your shell:
```bash
claude plugin marketplace add mohitkap12-a11y/handmade
claude plugin install handmade@handmade
```
Update later with `claude plugin update handmade@handmade`.

### Claude (claude.ai, desktop app, Cowork)
Once the plugin is listed in Anthropic's directory, add it from **Customize › Plugins › Discover**, or run `/plugin directory` in Claude Code. A directory install also syncs to Claude Code.

### Other coding agents (Codex, Cursor, Gemini CLI, OpenCode, Amp)
```bash
npx skills add https://github.com/mohitkap12-a11y/handmade
```
Or copy `skills/handmade/` into your agent's skills folder. Agents that read `AGENTS.md` can use the root [`AGENTS.md`](AGENTS.md).

**Requirements:** Python 3.8+ for the scanner (standard library only). Everything else is Markdown.

## Quick start

```text
/handmade:ux-init                 # 1. Write DESIGN.md: your product's direction, tokens, voice
"Add a delete action to the snippet list"   # 2. Build as usual; the handmade skill loads automatically
/handmade:slop-check              # 3. Check what you just changed
/handmade:ux-audit                # 4. Full review by a fresh-eyes agent
/handmade:ux-polish C5 W4         # 5. Fix the issues you pick
```

## What's included

| Component | Type | How to use it | What it does |
|---|---|---|---|
| `handmade` | Skill (auto) | Loads by itself when you build or review UI. Manual: `/handmade:handmade` | Core rules, surface guides, examples, templates |
| `ux-init` | Command | `/handmade:ux-init [notes]` | Creates or updates the project's `DESIGN.md` |
| `ux-spec` | Command | `/handmade:ux-spec <feature>` | Plans a feature's UX before any code |
| `ux-audit` | Command | `/handmade:ux-audit [paths \| diff [base]] [--verify]` | Full review via `ux-auditor`, optionally `ux-verifier` |
| `slop-check` | Command (also auto) | `/handmade:slop-check [base]` | Fast check of the current git diff only |
| `ux-polish` | Command | `/handmade:ux-polish <IDs or description>` | Fixes chosen issues with minimal diffs, then verifies |
| `ux-auditor` | Subagent | `@agent-handmade:ux-auditor`, or via `/handmade:ux-audit` | Read-only reviewer with fresh context |
| `ux-verifier` | Subagent | `@agent-handmade:ux-verifier`, or `/handmade:ux-audit --verify` | Runs the product and checks the real result |
| `ux_scan.py` | Script | `python3 skills/handmade/scripts/ux_scan.py .` | Local lead finder: 48 rules, JSON, diff mode |

## Commands

### `/handmade:ux-init` — set the design direction
Reads your README, CSS, Tailwind config, asset catalog colors and current UI. Asks up to six short questions, then writes `DESIGN.md` at the repo root. It records:
- product, audience and surfaces
- personality: three words it is, three it isn't
- references: which products to borrow from, and what to take from each
- light and dark color tokens with checked contrast; type, spacing and motion scales
- voice and copy rules, a glossary (one word per concept), and a signature detail
- undo and confirm commitments, plus do/don't rules

The `handmade` skill reads `DESIGN.md` before every UI task. This is the main defence against generic output.

### `/handmade:ux-spec <feature>`
Writes a UX spec before coding, using `templates/ux-spec.md`. It covers every action with its latency class, the pending, success, failure and cancel behavior, undo or confirm, every state (loading, empty, error, offline, permission, overflow), the keyboard path, platform conventions, and **the final copy**. You approve it, then the agent builds it.

### `/handmade:ux-audit [scope] [--verify]`
1. Runs the scanner for leads.
2. Delegates the review to `ux-auditor`, which runs in a fresh context.
3. With `--verify`, also delegates to `ux-verifier` to run the product.
4. Returns a report sorted from P0 to P3 and asks which issues to fix.

Scope can be the whole repo (the default), specific paths, or `diff [base]`.

### `/handmade:slop-check [base]`
Checks only changed lines: generic copy and visuals, missing feedback or undo, missing states, accessibility misses, CLI etiquette. Claude may also run it on its own after building UI. The output is a compact list, `[P1] file:line — problem → fix`.

### `/handmade:ux-polish <issues>`
Fixes issues by ID (`C5 W4`) or by description, in your codebase's existing style. It verifies each fix (slow path, failure path, keyboard, appearance) and ends with a table of what changed and how it was checked.

### Example finding
```text
### [P1] Delete button hangs with no feedback  `C5`
- Where: Sources/Items/ItemRow.swift:142 (`delete()`)
- User experiences: clicks Delete → nothing for ~1.5 s → row vanishes abruptly; failures are silent.
- Rule: core/interaction-feedback.md §2, §4
- Fix: optimistic removal with animation, register undo (⌘Z), restore + inline error on failure, block re-entry.
- Effort: S
```

## Agents

| Agent | Invoke | Tools | Changes files? | Use it when |
|---|---|---|---|---|
| `ux-auditor` | `@agent-handmade:ux-auditor review src/settings` | Read, Glob, Grep, Bash (read-only use) | No. Write and Edit are disabled | You want an unbiased review, especially of code this session wrote |
| `ux-verifier` | `@agent-handmade:ux-verifier check the signup page` | Read, Glob, Grep, Bash | Only temporary evidence in `./.handmade/verify/` | You want proof: screenshots, axe, Lighthouse, TTY and non-TTY runs, simulator captures |

**What `ux-verifier` checks**

| Surface | Checks |
|---|---|
| Web and Electron | screenshots at 320/768/1280/1920 px in light and dark; reduced motion; keyboard focus; axe; Lighthouse; throttled network |
| CLI | `--help`, typos, exit codes, stdout vs stderr, `\| cat` (non-TTY), `NO_COLOR=1`, `--json` validity, Ctrl-C cleanup |
| TUI | 80×24 and 60×12 runs in tmux, terminal restored after kill |
| macOS and iOS | builds, window and simulator screenshots, largest Dynamic Type |

The verifier uses tools already installed in your project and **asks before installing anything** or changing system settings. If it can't run a check, it marks the check skipped. It never reports a pass without evidence.

## The `handmade` skill

Claude loads it automatically for any task that touches something users see or type into. It works in three steps:

1. **Direction:** read `DESIGN.md`. If there isn't one, propose a provisional direction and suggest `/handmade:ux-init`.
2. **Detect and load:** find the surfaces in the repo and load only the guides they need.
3. **Mode:** **Build** writes the UX spec, builds, then self-audits the changes. **Audit** scans, reviews against the checklist, and reports. **Polish** fixes the chosen issues.

### Coverage

| Area | Guides |
|---|---|
| Core (always loaded) | principles and latency budget, async-action contract, destructive actions and undo, states and copy, accessibility, anti-slop |
| macOS | menus and shortcuts, windows, full-screen, Settings, SwiftUI patterns for macOS 14+ (Liquid Glass gated to 26), menu bar apps, Electron/Tauri |
| iOS / iPadOS | navigation, Dynamic Type, touch targets, haptics, permissions, iPad multitasking |
| Windows / Linux | Fluent, High Contrast, Snap Layouts, DPI, installers; GNOME/KDE HIGs, Wayland, Flatpak |
| Web | web apps and forms, product and landing sites, docs sites (Diátaxis), email, charts and dashboards |
| Terminal | CLI (help, flags, output, errors, config, cross-platform) and TUI (keys, rendering, restore) |
| Flows | onboarding, paywalls and pricing (dark patterns are P0), i18n and RTL |
| Taste | real products to study per surface, and what to borrow from each |

### Examples
`skills/handmade/examples/` holds bad → good pairs that the agent imitates: Mac row delete with ⌘Z, menu bar popover, iOS onboarding, landing hero, pricing table, empty and error states, CLI error, CLI help, TUI footer and safe exit.

## How it works

```mermaid
flowchart LR
  A["/handmade:ux-init"] --> D[(DESIGN.md)]
  D --> B["Build with the handmade skill"]
  S["/handmade:ux-spec"] --> B
  B --> C["/handmade:slop-check<br/>(diff)"]
  C --> E["/handmade:ux-audit"]
  E --> F["ux-auditor<br/>fresh context, read-only"]
  E --> G["ux-verifier<br/>runs the product"]
  F --> R[Report P0–P3]
  G --> R
  R --> P["/handmade:ux-polish"]
  P --> C
```

**Severity**

| Level | Meaning | Examples |
|---|---|---|
| P0 | Breaks trust | data loss, destructive action with no undo or confirm, frozen UI, silent failure, double-submit, CLI exits 0 on error, fabricated testimonials or stats |
| P1 | Feels broken | no feedback on async actions, missing states, clipped layout, missing standard shortcut, inaccessible control, no `--help` |
| P2 | Generic or non-native | web habits in a desktop app, slop visuals or copy, ignores dark mode or `NO_COLOR` |
| P3 | Polish | motion, spacing rhythm, tooltips, copy tone |

**Rule ID prefixes** (full list in [`review-checklist.md`](skills/handmade/references/review-checklist.md)): `C` core · `M` macOS · `MB` menu bar · `E` Electron/Tauri · `I` iOS · `D` Windows/Linux · `W` web · `F` flows · `EM` email · `DV` charts · `DS` docs · `T` CLI · `TU` TUI

## Scanner

`ux_scan.py` finds leads: likely issues worth a look. It is not a linter, so the agent or you confirm each one. Most UX problems can't be found with grep, which is why the agents exist.

```bash
python3 skills/handmade/scripts/ux_scan.py .                   # whole repo, human-readable
python3 skills/handmade/scripts/ux_scan.py . --diff main       # only lines changed vs main (+ uncommitted)
python3 skills/handmade/scripts/ux_scan.py . --json            # machine-readable
python3 skills/handmade/scripts/ux_scan.py . --fail-on P1      # exit 1 if any P0/P1 lead (CI)
python3 skills/handmade/scripts/ux_scan.py --list-rules
```

| Option | Description |
|---|---|
| `ROOT` | Directory to scan (default `.`) |
| `--json` | JSON output: `rule`, `severity`, `surface`, `file`, `line`, `message`, `fix`, `snippet` |
| `--diff [BASE]` | Only changed lines: vs `BASE` if given, plus staged, unstaged and untracked |
| `--fail-on P0\|P1\|P2\|P3` | Exit 1 when a finding at or above that severity exists |
| `--max-per-rule N` | Cap findings per rule (default 25) |
| `--include-tests` | Also scan test files and folders (skipped by default) |
| `--config PATH` | Config file (default `.handmaderc.json` in ROOT) |

**Configuration** (`.handmaderc.json`):
```json
{ "disable": ["C11"], "exclude": ["Generated/", "legacy/"], "severity": { "M8": "P3" } }
```
**Suppress** a confirmed false positive with a `handmade-ignore: C5` comment, or a bare `handmade-ignore`, on the same line or the line above.

**Exit codes:** `0` ran fine · `1` a finding at or above `--fail-on` · `2` bad arguments or path.

All 48 rules are listed in [`docs/scanner-rules.md`](docs/scanner-rules.md).

## Recipes

| Goal | Do |
|---|---|
| Start a new product | `/handmade:ux-init`, then add `Before building UI, read DESIGN.md and use the handmade skill.` to your `CLAUDE.md` |
| Build a feature well | `/handmade:ux-spec "export history as CSV"` → approve → build |
| Check before committing | `/handmade:slop-check` |
| Review an existing app | `/handmade:ux-audit --verify` |
| Review a PR | `/handmade:ux-audit diff origin/main` |
| Gate CI on serious issues | `python3 skills/handmade/scripts/ux_scan.py . --diff origin/main --fail-on P0` |
| Automatic check after each turn | Add a Stop hook from [`docs/optional-hooks.md`](docs/optional-hooks.md) |

## Where it runs

| Component | Claude Code | Cowork | claude.ai chat |
|---|---|---|---|
| `handmade` skill | ✓ | ✓ | ✓ (applied when relevant) |
| Commands (`/handmade:…`) | ✓ | ✓ | — |
| Subagents (`ux-auditor`, `ux-verifier`) | ✓ | ✓ | — |
| Scanner and verification | ✓ | ✓ (local sessions) | — |

## What it runs

Handmade ships **no hooks and no MCP servers**, so nothing runs unless you or Claude invoke it.

- `ux_scan.py` reads files locally, and runs read-only `git diff` and `git ls-files` in diff mode. It makes no network calls and writes nothing.
- `ux-auditor` only reads. Write and Edit are disabled.
- `ux-verifier` may build and run your project and use tools already installed in it. It asks before installing anything.

There's no telemetry. See [PRIVACY.md](PRIVACY.md).

## Benchmarks and evals

| What | How | Result |
|---|---|---|
| Scanner, seeded fixtures | `python3 benchmarks/score.py` | 55/55 seeded issues found, 0 false positives* |
| Scanner, real repos (Dec 2026, tests excluded) | `ux_scan.py <repo>` | GitHub CLI: 9 leads / 671 files · Maccy: 17 / 120 · taxonomy (Next.js): 16 / 150 |
| Agent behavior, with vs without the plugin | `claude plugin eval .` | 10 cases. Run it with your own usage and share results in an issue |

\* The fixtures were written alongside the rules, so this is a regression test, not a claim about precision on your code.

The eval cases cover audits (hanging delete, inaccessible form, iOS Dynamic Type, slop copy), builds (landing hero, menu bar popover, CLI error, CLI help, DESIGN.md), and one negative case: the skill must not load for unrelated questions. See [`evals/README.md`](evals/README.md).

## Repository layout

```text
.claude-plugin/        plugin.json, marketplace.json, icon
skills/
  handmade/            master skill
    SKILL.md
    references/        core/ macos/ ios/ desktop/ web/ terminal/ flows/ taste/ + review-checklist.md, sources.md
    examples/          bad → good pairs
    templates/         DESIGN.md, ux-spec.md, report.md
    scripts/ux_scan.py
  ux-init/ ux-spec/ ux-audit/ slop-check/ ux-polish/
agents/                ux-auditor.md, ux-verifier.md
evals/                 claude plugin eval cases
benchmarks/            scanner fixtures + score.py
docs/                  scanner rules, optional hooks, publishing
site/                  the GitHub Pages website (built with Handmade; see DESIGN.md)
DESIGN.md              design direction for Handmade's own site and outputs
AGENTS.md              entry point for non-Claude agents
```

## FAQ

**Will it change my app's look?** No. It follows your `DESIGN.md` and existing style, and it doesn't restyle unrelated screens. Product, brand and pricing questions go under **Needs decision** instead of being changed.

**Does it slow down normal coding?** The main skill loads only for UI, copy and CLI-output work. Reference files load per surface, not all at once.

**Does it work without Claude Code?** The skills follow the open Agent Skills format and work in any agent that supports skills. Subagents and slash commands need Claude Code or Cowork.

**Is the scanner required?** No. It's a fast first pass. The guidance and agents work without it.

**Can I add my own rules?** Yes. Add product rules to `DESIGN.md` (Do / Don't), and add scanner rules to `ux_scan.py` with a fixture in `benchmarks/`.

## Contributing

The most useful contributions are new bad → good examples, fixtures the scanner misses or wrongly flags, and eval cases. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits

Handmade paraphrases and builds on the Apple Human Interface Guidelines, Sindre Sorhus's HIG Extras, Mario Guzmán's Mac design guidelines, Vercel's Web Interface Guidelines, clig.dev, WCAG 2.2, Microsoft Fluent, the GNOME and KDE HIGs, Diátaxis, and Nielsen Norman Group research. Sources are listed in [`references/sources.md`](skills/handmade/references/sources.md). No text is copied.

## License

Code (scanner, benchmarks, eval graders) is under the [MIT](LICENSE) license. Guidance (skills, references, examples, templates, agents, docs) is under [CC BY 4.0](LICENSE-DOCS).

© 2026 Mohit Kapoor
