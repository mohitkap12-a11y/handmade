# Core UX Principles (all surfaces)

These are the lens for every decision. When a rule elsewhere seems to conflict, these win.

1. **Respond instantly, finish honestly.** Acknowledge every input within ~100 ms (pressed state, cursor change, keystroke echo, spinner). Then tell the truth about progress — never fake completion.
2. **Forgive.** Users will click the wrong thing. Undo beats confirmation; confirmation beats nothing. Never lose typed input, never lose data silently.
3. **Keep the user in control.** No surprise modals, no stolen focus, no auto-playing anything, no actions they didn't ask for. Cancel is always possible for long work.
4. **Be native to the platform.** A Mac app behaves like a Mac app, a website like the web, a CLI like a good Unix citizen (and a polite Windows one). Users bring muscle memory; honour it.
5. **Show state; don't make people remember it.** What's selected, what's loading, what changed, what's saved, what's next — visible at a glance.
6. **Progressive disclosure.** The common path is obvious and fast; power is reachable (menus, shortcuts, flags, settings) but not in the way.
7. **Consistency over cleverness.** Same action → same name, same place, same shortcut, everywhere in the product (app, site, CLI, docs).
8. **Content first, chrome last.** Every pixel/line of decoration must earn its place. Remove before adding.
9. **Errors are UX.** Every error answers: what happened, why (if known), what to do now. In the user's language, not the stack's.
10. **Speed is a feature.** Perceived performance (skeletons, optimistic updates, streaming output, instant launch) matters as much as real performance.
11. **Respect the machine and the person.** Low CPU when idle, small memory, no battery drain, no tracking beyond what's disclosed, sensible defaults that work offline.
12. **Taste is specific.** Generic choices (default gradients, stock icons sprinkled everywhere, "Unlock your potential" copy) signal nobody cared. Make deliberate, specific choices — see `anti-slop.md`.

## Latency budget (use everywhere)

| Duration | User perception | Required feedback |
|---|---|---|
| < 100 ms | instant | none beyond pressed/hover state |
| 100 ms – 1 s | noticeable | disable control + subtle inline indicator (show only if > ~300 ms to avoid flicker) |
| 1 – 10 s | waiting | inline progress near the trigger; determinate if measurable; keep rest of UI usable |
| > 10 s | leaving | determinate progress + ETA/step text + Cancel; run in background; notify on completion |

## Decision hierarchy when unsure
1. What does the platform's own best app do? (Finder, Mail, Xcode, Safari / Linear, Stripe docs / git, gh, ripgrep)
2. What does the platform guideline say? (Apple HIG, WCAG/Vercel guidelines, clig.dev)
3. What is least surprising for a first-time user?
4. What is fastest for a daily user? — If 3 and 4 conflict, default to 3 and add a shortcut/flag for 4.
