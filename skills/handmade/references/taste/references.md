# Taste references — what to steal from whom

"Make it good" is vague. "Make the popover open like Raycast's" is actionable. Before building, pick 2–3 references from this list, or from the project's DESIGN.md, and name the specific trait you're borrowing. Never copy branding, logos, illustrations or copy. Borrow *behaviour and craft*.

## macOS apps
| Reference | Steal | Don't steal |
|---|---|---|
| Things 3 | calm hierarchy, generous but precise spacing, delightful-but-fast animations, natural-language dates | the exact visual style (it's theirs) |
| Raycast | instant open, type-to-filter everything, action panel (⌘K) per item, keyboard hints visible | marketing-site gradients |
| Finder / Mail / Notes | sidebar + list + detail conventions, context menus, selection behaviour | — |
| NetNewsWire (open source) | textbook AppKit behaviour: menus, shortcuts, state restoration, accessibility | — |
| CleanShot X | menu bar utility that stays out of the way; post-capture overlay with clear next actions | feature-overload settings |
| Ice / Bartender | menu bar etiquette; permission onboarding with live status | — |
| Panic (Nova, Transmit) | personality expressed through the icon and small details, while the UI stays native | — |
| Xcode / Instruments | dense pro UI done right: inspectors, tables, toolbars | — |

## iOS / iPadOS
| Reference | Steal |
|---|---|
| Apple Weather, Fitness | data-dense yet glanceable layouts, Dynamic Type resilience |
| Halide | pro controls that stay approachable, gesture + visible control parity |
| Overcast, Ivory | thoughtful defaults, tasteful haptics, swipe actions plus menus |
| Flighty | Live Activities and notification copy that is specific and timely |

## Web apps
| Reference | Steal |
|---|---|
| Linear | keyboard-first, command palette, optimistic updates, crisp motion, density |
| Stripe Dashboard | tables, filters, empty states, error copy, test/live mode clarity |
| Vercel | deploy status feedback, logs streaming, monochrome restraint |
| GitHub | URL-addressable state, keyboard shortcuts (?), diff UX |
| Figma | multiplayer presence, contextual toolbars, undo everywhere |

## Product & marketing sites
| Reference | Steal | Don't steal |
|---|---|---|
| Linear.app | product UI as the hero, tight copy, real changelog cadence | dark-gradient glow imitation |
| Stripe.com | specific copy, real code samples, careful typography | animated gradient meshes (overused) |
| Raycast.com | OS-aware download, extensions as social proof (real) | — |
| Panic.com app pages | personality, real screenshots, playful-but-clear | — |
| Mitchell Hashimoto's Ghostty site | developer-honest copy, docs-first | — |
| Things (culturedcode.com) | calm product storytelling with real UI | — |

## Docs
| Reference | Steal |
|---|---|
| Stripe Docs | runnable code, language tabs that persist, two-pane reference |
| Tailwind CSS docs | search, examples-before-prose, copy buttons |
| Astro Starlight / Vite docs | clear nav, fast static, dark mode done right |
| clig.dev | tone: opinionated, concise, example-heavy |

## CLI & TUI
| Reference | Steal |
|---|---|
| gh (GitHub CLI) | interactive prompts with flag equivalents, `--json` + `--jq`, helpful next steps |
| ripgrep, fd | sane defaults, speed, respects .gitignore, colour only on TTY |
| uv | progress that resolves cleanly, error messages with hints, astonishing speed |
| cargo / rustc | error format: what, where (with source snippet), why, `help:` suggestion |
| lazygit | discoverable keys in footer, panes, confirmation prompts |
| btop / k9s | live data without flicker, keyboard model, theming via ANSI |
| fzf | instant fuzzy filtering, minimal chrome, composability |
| Charm (Bubble Tea/Gum) apps | polish in spacing and color restraint in terminal |

## Email
| Reference | Steal |
|---|---|
| Linear, Vercel transactional mails | minimal, specific subject, one action |
| Apple receipts | key info first, scannable |

## How to use this file
1. Pick references matching the surface and the product's personality (from DESIGN.md).
2. Write in the plan: "Borrowing X's <trait> for <our feature>."
3. After building, compare side by side: screenshot yours next to your mental model of the reference. What's missing? Usually spacing discipline, copy specificity, or speed of feedback.
