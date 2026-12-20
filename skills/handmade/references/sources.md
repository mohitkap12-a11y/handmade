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
