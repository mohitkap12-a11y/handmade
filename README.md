<p align="center">
  <img src=".claude-plugin/icon.png" alt="Handmade logo: a lowercase h inside a stitched border" width="96">
</p>

# Handmade

**One design plugin for every interface your coding agent builds.**

Handmade helps a coding agent choose a direction, write the words, build every state, and get its work reviewed by an agent that didn't write it. It covers websites, web apps, dashboards, AI features, email, Mac, iPhone, iPad, Android, Windows and Linux apps, command-line tools and terminal apps.

It is a free Claude Code plugin: <!--n:skills-->16<!--/n--> skills, <!--n:agents-->3<!--/n--> reviewer agents, <!--n:guides-->39<!--/n--> guides, a source scanner with <!--n:rules-->83<!--/n--> rules, and a check that measures the finished page in your browser. The parts that aren't commands also work in Codex, Cursor, Gemini CLI and other agents that read skills.

[Website](https://mohitkap12-a11y.github.io/handmade/) · [Docs](https://mohitkap12-a11y.github.io/handmade/docs/) · [Changelog](CHANGELOG.md)

## Why

Interfaces written by agents fail in three ways:

- **Nobody chose them.** First it was purple gradients and emoji. Now it is cream paper, a serif headline with one italic word, a small label above every heading and three equal cards. Both are what you get when no one decided anything.
- **They break when you use them.** Delete hangs with no answer. Errors disappear. A long name pushes the button off the screen.
- **They ignore where they are.** A Mac app that behaves like a phone, a command that fails and exits 0.

Handmade gives the agent rules, examples and a written direction for your product. Then it separates building from reviewing.

## Install

In a Claude Code session:
```text
/plugin marketplace add mohitkap12-a11y/handmade
/plugin install handmade@handmade
```
From your shell:
```bash
claude plugin marketplace add mohitkap12-a11y/handmade
claude plugin install handmade@handmade
```
In Codex, Cursor, Gemini CLI and others:
```bash
npx skills add https://github.com/mohitkap12-a11y/handmade
```
Agents that read `AGENTS.md` can start from the one in this repository.

You need Python 3.8 or later for the two scripts, which use only the standard library. The page check also needs Chrome, Edge, Chromium or Brave. Everything else is Markdown.

## Quick start

```text
/handmade:ux-init                          writes DESIGN.md, your product's direction
"Add a delete action to the snippet list"  build as usual, the guides load by themselves
/handmade:slop-check                       checks what you just changed
/handmade:ux-audit                         full review by an agent with fresh eyes
/handmade:ux-polish C5 W4                  fixes the issues you pick
```

## Commands

You can also just say it. The agent follows the same steps.

| Command | Or say | What it does | What it changes |
|---|---|---|---|
| **Decide** | | | |
| `/handmade:ux-init` | "set up the design direction" | Asks up to six questions and writes the direction down | Writes `DESIGN.md` |
| `/handmade:ux-direct` | "what should this look like?" | Opens real references, finds ideas in the subject, recommends one with the thing to make for it | `DESIGN.md`, after you pick |
| `/handmade:ux-page` | "make me a home page that doesn't look like AI" | One idea, one made picture, one finished page, judged by a reviewer who sees only the screenshots | The page and `DESIGN.md` |
| `/handmade:ux-prototype` | "show me a few options" | Two or three working versions behind a switcher | Temporary files |
| **Plan and write** | | | |
| `/handmade:ux-spec` | "plan this feature" | Every action, state, failure and the real words, before code | Nothing |
| `/handmade:ux-copy` | "write or fix the words" | Copy from checked facts, in your product's voice | The text you named |
| `/handmade:ux-system` | "sort out our tokens" | Audit, extract, export or adopt a design system, or write a handoff | After you agree the names |
| **Build** | | | |
| `handmade` | anything people see or type | Loads the guides and examples for the platform | What you asked for |
| **Check** | | | |
| `/handmade:slop-check` | "check what I just changed" | Reads only the changed lines | Nothing until you say so |
| `/handmade:ux-audit` | "review the whole thing" | Ranked report. `--verify` runs the product, `--score` gives a number | Nothing |
| `/handmade:ux-stress` | "what if the name is really long?" | Worst-case data, and what breaks | With `--fix` or a yes |
| `/handmade:ux-motion` | "this animation feels off" | Review, add, fix, remove or name motion | In add, fix and remove |
| **Improve** | | | |
| `/handmade:ux-polish` | "fix C5 and W4" | The issues you pick, smallest change first | Those issues |
| `/handmade:ux-tune` | "make it pop", "make it calmer" | One quality up or down | The place you named |
| `/handmade:ux-redesign` | "redesign this page" | Inventory first, then proof that nothing went missing | The pages in scope |
| **Remember** | | | |
| `/handmade:ux-learn` | "never do that again" | Turns a correction into a dated rule | A line in `DESIGN.md`, after a yes |

## The reviewers

| Agent | What it does | Can it change files? |
|---|---|---|
| `@agent-handmade:ux-critic` | Sees only screenshots, mixed with real sites, and says which look machine-made and why | No |
| `@agent-handmade:ux-auditor` | Reads your code with fresh eyes and reports, P0 to P3, with the file, the line and the fix | No |
| `@agent-handmade:ux-verifier` | Runs the product: pages at several widths, keyboard, terminal output, app windows | Only its own evidence, in `./.handmade/verify/` |

The verifier asks before installing anything. What it couldn't run is marked skipped.

| Level | Meaning | For example |
|---|---|---|
| P0 | Breaks trust | Lost data, a delete with no way back, a silent failure, invented testimonials |
| P1 | Feels broken | No answer to a press, a missing error state, text too faint to read |
| P2 | Generic, or wrong for the platform | Three or more tells of an AI-made page, web habits in a Mac app |
| P3 | Polish | Spacing, motion curves, a tell on its own |

The [checklist](skills/handmade/references/review-checklist.md) has <!--n:checks-->167<!--/n--> checks. Reviews use the sections that fit.

## The two scripts

**The scanner** reads source files and lists leads. It is often right and sometimes wrong, so open the code first.
```bash
python3 skills/handmade/scripts/ux_scan.py .                 # everything
python3 skills/handmade/scripts/ux_scan.py . --diff main     # only changed lines
python3 skills/handmade/scripts/ux_scan.py . --fail-on P1    # exit 1 for CI
python3 skills/handmade/scripts/ux_scan.py . --sarif         # or --json, or --github
```

**The page check** opens the finished page at 320, 390, 768 and 1280 pixels, in light and dark, and measures it: sideways scrolling, contrast, tap targets, cut-off text, content that never appears, jumping layout, focus rings, reduced motion.
```bash
python3 skills/handmade/scripts/render_check.py site/
python3 skills/handmade/scripts/render_check.py http://localhost:3000 --stress --out shots/
```

Options, settings and a GitHub Actions example are in [Checks and CI](https://mohitkap12-a11y.github.io/handmade/docs/checks.html). All rules are in [docs/scanner-rules.md](docs/scanner-rules.md).

To hide one finding, write `handmade-ignore: C5 -- why` in a comment on that line or the one above. To keep a look on purpose, say so once in `.handmaderc.json`:
```json
{ "keep": { "A1": "cream and oxblood since 1974" }, "disable": ["C11"], "exclude": ["legacy/"], "words": ["leverage"] }
```

## What it knows

| Area | Guides |
|---|---|
| Every surface | principles, async and undo, states and wording, accessibility, both waves of AI look, motion, worst-case data, copywriting, scoring |
| Design | finding a direction, page shapes, type, colour and layout, pictures, icons, brand pieces and slides, design systems, research |
| Web | web apps, phones, dashboards, AI features, product sites, docs, charts, email |
| Apps | macOS (conventions, SwiftUI, menu bar, Electron and Tauri), iPhone and iPad, Android, Windows, Linux |
| Terminal | command-line tools, full-screen terminal apps |
| Flows | onboarding, pricing and paywalls, languages and right to left |

There are also <!--n:examples-->14<!--/n--> [worked examples](skills/handmade/examples/), each a bad version, what a person would run into, and a good one.

**What it leaves out on purpose:** theme catalogues, a component library, framework recipes, image generation, live editing in the browser. [Why, and what was compared](docs/coverage.md).

## What it runs

Nothing by itself. There are no hooks, no servers and no telemetry. The scanner reads files and, with `--diff`, asks git what changed. The page check starts your browser with a temporary profile, serves the folder to your own computer while it runs, and closes both. See [PRIVACY.md](PRIVACY.md). If you want a check after every turn, [add a hook yourself](docs/optional-hooks.md).

## Measured

| Test | Version 1 | Version 2 |
|---|---|---|
| Planted problems found, no false alarms | 55 of 55 | <!--n:found-->90<!--/n--> of <!--n:seeds-->90<!--/n--> |
| AI-look samples from other projects, kept aside while writing the rules | 5 of 33 | 24 of 33 |
| Pages people made before mid-2022, wrongly called AI-made | not tested for | 0 of 85 |

The first line only shows that nothing broke, because the problems were planted along with the rules. [How each test was run, and its limits](benchmarks/RESULTS.md).

There are <!--n:evals-->17<!--/n--> cases for `claude plugin eval .`, which compares the agent with and without the plugin. They use your own Claude usage, and no results are published yet.

## Common questions

**Will it change my app's look?** Not unless you ask. It follows your `DESIGN.md` and existing style. Brand, pricing and product questions come back to you.

**Does it slow down normal work?** The main skill loads only for work people see or type into, and opens only the guides that fit.

**It flagged something I like.** Good. Keep it, and write down why, so nobody asks again.

## Contributing

The most useful things to send are pages the scanner gets wrong, new examples, and eval cases. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits and licence

The guides are written fresh. They draw on the platform guidelines of Apple, Google, Microsoft, GNOME and KDE, WCAG, clig.dev, Vercel's interface guidelines, Nielsen Norman Group, and ten public design skills, all credited in [sources.md](skills/handmade/references/sources.md).

Code is [MIT](LICENSE). Guidance is [CC BY 4.0](LICENSE-DOCS). The website's typefaces, Solway and Spline Sans Mono, are under the [SIL Open Font License](site/fonts/OFL.txt).

© 2026 Mohit Kapoor
