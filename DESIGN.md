# DESIGN.md — Handmade

> How Handmade's own surfaces (website, README, CLI output, reports) look, sound and behave. This file was written with `/handmade:ux-init`. It doubles as a real example of the template.

## 1. Product
- **What it is:** a Claude Code plugin (skills, two subagents, a scanner and evals) that makes coding agents design and review UX like a careful product designer.
- **Who uses it, and in what moment:** solo developers and small teams who ship apps, sites and CLIs with coding agents. They meet the website once while deciding to install, and the README while installing. Later they see reports and scanner output while working, in 10–30 second glances.
- **The job it does better than anything else:** turning "make it not look AI-made" into specific, checkable rules plus a reviewer that didn't write the code.
- **Surfaces:** website (GitHub Pages), README, scanner CLI output, review reports in the terminal.
- **Platforms & minimums:** evergreen browsers; the site works without JavaScript (JS only adds the demo and copy buttons); Python 3.8+ for the scanner.

## 2. Personality
- **Is:** precise, calm, crafted
- **Is not:** loud, salesy, cute
- **If it were a physical object:** a well-made canvas tool roll: stitched edges, everything in its place, a little warmth.

## 3. References — steal from these
| Product | What to take | What NOT to take |
|---|---|---|
| clig.dev | opinionated, example-first tone; long readable page | — |
| Things (culturedcode.com) | calm, warm restraint; real UI as the illustration | the brand blue, their illustrations |
| Linear changelog / docs | tight copy, generous whitespace, crisp code blocks | dark gradient glow |
| Panic app pages | personality in small details while the content stays clear | playful mascots |

## 4. Platform stance
- Website: semantic HTML, works without JS, follows `prefers-color-scheme` and `prefers-reduced-motion`, readable at 320 px.
- Deliberate deviation: one serif display face (Fraunces), self-hosted, for warmth. Body uses the system UI font so it reads natively on every OS.

## 5. Visual tokens
- **Type:** display `Fraunces` (variable, self-hosted, SOFT 50, opsz auto), used for headings only. Body is `system-ui` (SF Pro, Segoe UI, Adwaita Sans, Roboto) and code is `ui-monospace` (SF Mono, Cascadia, Menlo). Scale: 14 / 16 / 18 / 22 / 30 / 44 / 64 px. Body text is 17 px with line-height 1.6; measure 68ch max.
- **Color (light / dark):**
  | Token | Light | Dark | Use |
  |---|---|---|---|
  | `--paper` | `#F4F1EA` | `#1E1C19` | page background |
  | `--card` | `#FBF9F4` | `#272420` | raised surfaces, code |
  | `--ink` | `#1E1C19` | `#F2ECE0` | primary text (15.1:1 / 14.5:1) |
  | `--ink-2` | `#5A544B` | `#B8B0A2` | secondary text (6.6:1 / 7.9:1) |
  | `--rule` | `#D8D1C3` | `#3A3630` | hairlines |
  | `--edge` | `#8C8477` | `#807769` | control outlines: buttons (3.3:1 / 3.5:1, meets the 3:1 rule for component boundaries) |
  | `--thread` | `#A84C2B` | `#E08A63` | the one accent: links, stitches, focus (5.0:1 / 6.5:1) |
  | `--bad` | `#9B2C2C` | `#F08A80` | "before" labels |
  | `--good` | `#2F6B45` | `#7FC79A` | "after" labels |
  Contrast was checked against `--paper` and `--card`. The first accent pick, `#B4532F`, measured 4.4:1 and was darkened. Never use color alone: before/after always carry a text label.
- **Spacing scale:** 4, 8, 12, 16, 24, 32, 48, 72, 112 px.
- **Radius:** 6 px for controls and code, 12 px for cards. No pills except the small inline labels.
- **Elevation:** none. Hairlines and paper tones do the layering. No drop shadows.
- **Iconography:** none beyond the logo; text labels instead. No emoji.
- **Motion:** 160 ms ease-out for state changes and 220 ms for the demo row collapse. Nothing animates on scroll. Reduced motion means instant changes.
- **Density:** comfortable, editorial.

## 6. Signature detail
**The stitch.** The logo's dashed "stitched" border becomes the site's divider and frame. Section breaks are a dashed `--thread` line, and the live demo sits inside a stitched frame. It's used only for dividers and the demo frame, nowhere else.

## 7. Voice & copy
- Plain, specific and a little dry. Show the problem with a real example before naming the fix.
- Sentence case everywhere on the web. Commands are in `code`.
- Never use: unlock, supercharge, seamless, effortless, revolutionize, elevate, empower, cutting-edge, next-gen, AI-powered, "simply", "just".
- Numbers are real and come with their caveat (the benchmark footnote).
- Error pattern for the scanner CLI: `error: <what>` / `<why>` / `fix: <command>`.

## 8. Glossary
| Concept | Our word | Never call it |
|---|---|---|
| a scanner hit | lead | violation, error |
| P0–P3 | severity | priority |
| `/handmade:*` | command | slash prompt, macro |
| `ux-auditor`, `ux-verifier` | agent | bot, assistant |
| generic AI-made output | slop | cringe, garbage |

## 9. Interaction commitments
- Copy buttons on every command; "Copied" feedback lasts 1.5 s, at the button.
- The demo is reachable and operable by keyboard, announces state changes with `aria-live`, and works with reduced motion.
- Everything important is readable with JS off.

## 10. Do / Don't
- Do: show real output (reports, scanner, before/after) instead of describing it.
- Do: put install commands near the top and again at the bottom.
- Don't: use testimonials, star counts, "trusted by", feature-card grids, gradients, glow or glass.

## 11. Accessibility commitments
Contrast ≥ 4.5:1 for all text, visible `:focus-visible` rings in `--thread`, a skip link, landmarks, full keyboard support, reduced motion respected, and 200% zoom without horizontal scroll.

_Last reviewed: 2026-12-21_
