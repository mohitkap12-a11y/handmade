# Scanner rules

Rules in `ux_scan.py` v1.0.0, generated from the script. Every finding is a **lead**: confirm it by reading the code. IDs match `skills/handmade/references/review-checklist.md`.

Regenerate after changing rules: `python3 docs/gen_rules.py > docs/scanner-rules.md`

## Swift / SwiftUI

| ID | Severity | Finding | Suggested fix |
|---|---|---|---|
| `C1` | P0 | Destructive action with no undo or confirmation in this file | Register with UndoManager (⌘Z) or use confirmationDialog for irreversible actions. |
| `C2` | P0 | Possible blocking I/O or wait on the main thread | Move to async Task / background; update UI on @MainActor. |
| `C3` | P0 | Error swallowed on a (likely) user action | Catch the error, roll back optimistic state, show specific inline error with Retry. |
| `MB1` | P0 | MenuBarExtra app with no Quit action anywhere *(repo-level)* | Add a Quit button (⌘Q → NSApp.terminate(nil)) inside the menu/popover. |
| `C11` | P1 | onTapGesture used — should this be a Button (keyboard, a11y, pressed state)? | Use Button with a plain style, or add accessibility traits + keyboard handling. |
| `C12` | P1 | Icon-only button without accessibilityLabel or .help() | Use Label("Delete", systemImage:) or add .accessibilityLabel and .help(). |
| `C5` | P1 | Button starts a Task — verify pending state, disabled re-entry and error UI | Disable while pending, inline ProgressView at the button, guard re-entry, surface errors. |
| `M14` | P1 | macOS/iOS 26 API used without an availability check in this file | Wrap in `if #available(macOS 26, *)` / iOS 26 with a system-material fallback. |
| `M4` | P1 | Fixed width+height frame — clipping at other sizes/fonts | Use min/ideal/max frames, windowResizability(.contentMinSize), or let content size itself. |
| `M5` | P1 | macOS app with no Settings scene *(repo-level)* | Add a `Settings { … }` scene so ⌘, works (skip if the app truly has no preferences). |
| `C14` | P2 | Alert used for a success message | Show success inline or let the visible result be the confirmation; keep alerts for blocking issues. |
| `M8` | P2 | Hard-coded color or font size | Use semantic colors (Color.primary/.secondary, asset colors) and text styles (.body, .headline). |
| `M13` | P3 | High-frequency timer — idle CPU/battery cost | Prefer event-driven updates; if polling, use ≥ 0.5–1 s with tolerance and pause when hidden. |

## Localization

| ID | Severity | Finding | Suggested fix |
|---|---|---|---|
| `F5` | P2 | Hand-rolled plural / concatenated sentence | Use String Catalog plurals / ICU MessageFormat / Intl.PluralRules. |
| `F5` | P2 | Hard-coded date format / locale | Use Date.FormatStyle / .formatted() / Intl.DateTimeFormat with the user's locale. |

## Web

| ID | Severity | Finding | Suggested fix |
|---|---|---|---|
| `C3` | P0 | Swallowed promise rejection / empty catch | Surface the error to the user near the action; log details; roll back optimistic UI. |
| `C4` | P0 | Async click handler in a file with no disabled/pending state | Disable the trigger while pending, show inline spinner, make the request idempotent. |
| `W5` | P0 | Paste blocked in an input | Never block paste (passwords, OTP codes, emails). |
| `C1` | P1 | Browser alert()/confirm() used | Use an in-app confirmation (verb buttons) or, better, perform + Undo toast. Native dialog in Electron. |
| `C12` | P1 | Focus outline removed with no :focus-visible replacement in file | Provide a visible :focus-visible style (2px ring with ≥3:1 contrast). |
| `C12` | P1 | Text/background contrast below 4.5:1 | Darken/lighten text or background until ≥ 4.5:1 (3:1 for large text). |
| `W1` | P1 | Zoom disabled in viewport meta | Remove user-scalable=no / maximum-scale=1. |
| `W4` | P1 | Clickable div/span — not keyboard or screen-reader accessible | Use <button> for actions or <a href> for navigation. |
| `W4` | P1 | <img> without alt | Add meaningful alt text, or alt="" for decorative images. |
| `W5` | P1 | <input> without an associated label | Add a visible <label for> (or aria-label if a visible label is truly impossible). |
| `W1` | P2 | Large fixed width — horizontal scroll on mobile | Use max-width with fluid width; test at 320 px. |
| `W3` | P2 | <img> without width and height (layout shift) | Set width/height (or aspect-ratio) to reserve space; use modern formats and lazy-loading below the fold. |
| `W6` | P2 | Link used as a button (href="#" / javascript:) | Use <button> for actions; <a href> only for navigation. |

## Electron

| ID | Severity | Finding | Suggested fix |
|---|---|---|---|
| `E1` | P1 | Electron app with no application menu (⌘C/⌘V/⌘Q break) | Build a Menu with roles (appMenu, editMenu, viewMenu, windowMenu) and setApplicationMenu. |
| `E5` | P1 | Synchronous fs/child_process call in Electron main process | Use async APIs; never block the main process (beachball). |
| `E2` | P2 | BrowserWindow without show:false (white flash on open) | Create with show:false + backgroundColor, show on 'ready-to-show'. |

## Email

| ID | Severity | Finding | Suggested fix |
|---|---|---|---|
| `EM4` | P1 | no-reply sender address | Use a monitored reply-to so people can answer. |

## Anti-slop (copy & visuals)

| ID | Severity | Finding | Suggested fix |
|---|---|---|---|
| `W10` | P0 | Social-proof number — verify it is real and current | Remove unless verifiable; never fabricate users, teams, ratings or logos. |
| `C15` | P2 | Generic AI-slop phrase | Replace with a specific capability + concrete detail (see core/anti-slop.md). |
| `C15` | P2 | Emoji used in UI text / as an icon | Use a proper icon (SF Symbol / icon set) or plain text; no decorative emoji in UI. |
| `C15` | P2 | Default purple/pink gradient or gradient text | Pick the palette from DESIGN.md; one accent; avoid gradient text. |
| `C15` | P2 | Placeholder content (lorem/John Doe/Acme) | Use realistic, product-specific sample content. |

## CLI

| ID | Severity | Finding | Suggested fix |
|---|---|---|---|
| `T1` | P0 | Exit 0 on an error path | Exit non-zero (1, or 2 for usage errors). |
| `T1` | P0 | Exit 0 inside an except block | Exit non-zero on failure. |
| `T1` | P0 | process.exit(0) inside a catch | Exit non-zero on failure (process.exitCode = 1). |
| `T2` | P0 | Secret accepted as a command-line flag | Read secrets from stdin, env var, keychain/credential store, or --password-file. |
| `T4` | P1 | Error message printed to stdout | Print errors to stderr (fmt.Fprintln(os.Stderr…), eprintln!, console.error, print(file=sys.stderr)). |
| `T11` | P2 | Path built by string concatenation | Use filepath.Join / pathlib / path.join / PathBuf for Windows-safe paths. |
| `T5` | P2 | CLI shows progress/spinners but never checks for a TTY *(repo-level)* | Disable spinners/progress and color when stdout/stderr is not a TTY or CI is set. |
| `T9` | P2 | Raw ANSI escape codes — gate on TTY + NO_COLOR | Use a color library that honours NO_COLOR, or check isatty + NO_COLOR before emitting. |

## TUI

| ID | Severity | Finding | Suggested fix |
|---|---|---|---|
| `TU1` | P0 | Raw mode enabled but never disabled in this file | Restore terminal on every exit path (disable_raw_mode, LeaveAlternateScreen, panic hook / ratatui::restore). |
| `TU1` | P0 | curses used without curses.wrapper | Use curses.wrapper(main) so the terminal is restored on exceptions. |
| `TU1` | P1 | Bubble Tea program error ignored | Check the error from p.Run(), print to stderr, exit non-zero. |

**48 rules.** To suppress a confirmed false positive, add a `handmade-ignore: <ID>` comment on the same line or the line above. To turn a rule off, list it under `disable` in `.handmaderc.json`.

