# Sources & companion skills

Handmade distills the following (paraphrased, with credit; no text copied). Agents may fetch primary sources for deeper detail when network is available.

## Primary guidelines
- Apple Human Interface Guidelines — macOS: https://developer.apple.com/design/human-interface-guidelines/designing-for-macos
- Human Interface Guidelines Extras (sindresorhus) — community additions on details Apple leaves vague (settings windows, menu bar apps…): https://github.com/sindresorhus/human-interface-guidelines-extras
- Mario Guzmán — Design Guidelines for Mac (toolbars, sidebars, Macintosh Checklist): https://marioaguzman.github.io/design
- Vercel Web Interface Guidelines: https://github.com/vercel-labs/web-interface-guidelines (raw rules: https://raw.githubusercontent.com/vercel-labs/web-interface-guidelines/main/command.md)
- Command Line Interface Guidelines (clig.dev): https://clig.dev — repo https://github.com/cli-guidelines/cli-guidelines
- GitHub CLI design (Primer): https://primer.style/cli
- WCAG 2.2 quick reference: https://www.w3.org/WAI/WCAG22/quickref/
- web.dev Core Web Vitals: https://web.dev/vitals/
- NO_COLOR convention: https://no-color.org
- Apple HIG — iOS / iPadOS: https://developer.apple.com/design/human-interface-guidelines/designing-for-ios
- Microsoft Fluent / Windows app design: https://learn.microsoft.com/windows/apps/design/
- GNOME Human Interface Guidelines: https://developer.gnome.org/hig/
- KDE Human Interface Guidelines: https://develop.kde.org/hig/
- Diátaxis documentation framework: https://diataxis.fr
- Nielsen Norman Group — response time limits & usability heuristics: https://www.nngroup.com/articles/ten-usability-heuristics/
- Deceptive design patterns catalogue: https://www.deceptive.design

- Material Design 3 and Android quality guidelines: https://m3.material.io and https://developer.android.com/design
- Design Tokens Community Group format: https://www.designtokens.org
- Nielsen Norman Group on five-user tests: https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/

## Skills we read before writing version 2
In December 2026 we read ten public design skills end to end to find what Handmade was missing. The guides here were then written fresh: no text, code, data or images were copied from any of them. The ideas that shaped a guide are credited below.

| Project | Licence | What it taught us |
|---|---|---|
| [emilkowalski/skills](https://github.com/emilkowalski/skills) (Emil Kowalski) | MIT | The frequency gate for motion, ease-out in both directions, interruption tests, worst-case data as a routine, learning from corrections |
| [anthropics/skills, frontend-design](https://github.com/anthropics/skills) | Apache-2.0 | Naming today's clusters of default looks; plan, then review the plan against the generic |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) (Paul Bakaus) | Apache-2.0 | Checking the rendered page and not only the source; CI output formats; words for turning a design up or down |
| [prathameshagrawal/design-anti-slop](https://github.com/prathameshagrawal/design-anti-slop) | no licence file, ideas only | Saying when a pattern is fine; fixing the deepest layer first |
| [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | MIT | Building a page around the visitor's job; waivers on the record; an inventory before a redesign |
| [agshinrajabov/no-slop-design](https://github.com/agshinrajabov/no-slop-design) | MIT | Research before drawing; levels of an existing design system; checking for your own habits |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | MIT | Copy tells of the newer kind, and how rules over-correct |
| [LeoStehlik/no-slop-ui](https://github.com/LeoStehlik/no-slop-ui) | MIT | Looking at the neighbouring screen first; restraint in operational tools |
| [flohoeller/affectui](https://github.com/flohoeller/affectui) | MIT | What people need to see while an agent works |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | MIT | How wide "design work" is: brand pieces, slides, icons, many stacks |

What Handmade leaves to them on purpose is listed in [docs/coverage.md](../../../docs/coverage.md).

## Companion agent skills (install alongside if desired)
| Skill | Why | Install |
|---|---|---|
| AvdLee SwiftUI Expert | SwiftUI correctness, state, performance | `npx skills add https://github.com/avdlee/swiftui-agent-skill --skill swiftui-expert-skill` |
| twostraws SwiftUI Pro (Paul Hudson) | modern SwiftUI API usage review | `/plugin marketplace add twostraws/SwiftUI-Agent-Skill` then `/plugin install swiftui-pro@swiftui-agent-skill` |
| ehmo platform-design-skills (macOS) | broad HIG checks, anti-patterns | `npx skills add https://github.com/ehmo/platform-design-skills --skill macos-design-guidelines` |
| rshankras ui-review-tahoe | macOS 26 / Liquid Glass review | `npx skills add rshankras/claude-code-apple-skills --skill macos` |
| Vercel web-design-guidelines | line-by-line web UI audit | `npx skills add https://github.com/vercel-labs/agent-skills --skill web-design-guidelines` |
| Anthropic frontend-design | distinctive, non-generic web visuals | `/plugin marketplace add anthropics/skills` |
| twostraws Swift-Agent-Skills | curated directory of Swift skills | https://github.com/twostraws/Swift-Agent-Skills |

## Exemplar apps to study (open source)
- NetNewsWire (Mac, AppKit) — model native Mac behaviour.
- lazygit, btop, k9s, fzf — TUI keyboard models.
- gh, ripgrep, fd, uv — CLI help, errors, speed.
