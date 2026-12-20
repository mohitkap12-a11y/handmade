# States & Copy

## Every view has these states — design all of them
| State | Must show |
|---|---|
| **Loading (first)** | skeleton/placeholder matching final layout (prevents layout shift); or spinner only if layout unknown. No "Loading…" text alone for > 1 s. |
| **Refreshing** | keep existing content visible; subtle indicator; never blank the screen to reload. |
| **Empty — first run** | what this place is for + the one primary action to fill it ("No snippets yet. Copy something and it appears here." / "Add server…"). Optional simple illustration in brand style — not a generic stock blob. |
| **Empty — filtered** | "No results for ‘query’" + Clear filter. Different from first-run empty. |
| **Partial** | show what loaded; mark what failed inline with retry. |
| **Error** | what happened + what to do. Retry if transient. Contact/report path if not. |
| **Offline / no permission** | explain the requirement plainly + button that opens the right settings (e.g. System Settings ▸ Privacy ▸ Accessibility). Re-check automatically when the app regains focus. |
| **Overflow** | long names truncate with ellipsis in the middle for file paths, end for titles; full text on hover/tooltip. Lists virtualize at 1k+ rows. Numbers format with locale. |
| **Success after long task** | brief, factual: "Exported 312 items to Downloads" with "Show in Finder". |

## Copy rules
- **Specific over generic.** "Couldn't connect to 192.168.1.20:22 — connection refused" beats "Something went wrong".
- **Actionable.** Every error ends with a next step: Retry, Open Settings, Check your network, Run `tool login`.
- **User's words, not the code's.** No raw exception names, HTTP codes, or stack traces in primary UI (put them behind "Details" / `--verbose`).
- **Verbs on buttons.** "Delete Snippet", "Export", "Connect" — not "OK", "Yes", "Submit", "Proceed".
- **Sentence case** for web and CLI. **Title Case for macOS menu items and buttons** (HIG), sentence case for labels/descriptions.
- **Short.** Labels 1–3 words. Tooltips one line. Help text one sentence, then a link.
- **Consistent nouns.** Pick one word per concept (Snippet vs Clip vs Item) and use it everywhere: UI, menus, docs, CLI, website.
- **No blame, no drama, no cuteness in errors.** Not "Oops! 🙈", not "Invalid input!" — say what's needed: "Port must be a number between 1 and 65535."
- **Ellipsis rule (macOS & desktop):** a command ends with "…" only if it needs more input before acting (e.g. "Export…", "Rename…"). Use the real `…` character.
- **Numbers & time:** relative for recent ("2 min ago"), absolute on hover; locale-aware formatting; units always shown.
- **Placeholder text is an example, not a label.** Labels stay visible.
- **No filler words:** "simply", "just", "easily", "seamlessly", "powerful", "robust" — cut them (also see anti-slop.md).

## Microcopy templates
- Empty: "No {things} yet. {How they get here / primary action}."
- Error: "Couldn't {action} {object}. {Reason if known}. {Next step}."
- Confirm: title "Delete {n} {things}?" body "This can't be undone." buttons [Cancel] [Delete].
- Permission: "{App} needs {permission} to {benefit}. [Open System Settings]"
- Progress: "{Verb}ing {object}… {n} of {total}"
