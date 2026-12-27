# Scanner rules

The 83 rules in `ux_scan.py` 2.0.0, written by `python3 docs/build_site.py`. Every finding is a **lead**: open the code before you believe it. IDs match `skills/handmade/references/review-checklist.md`.

## The AI look and generic copy

| ID | Severity | Finding | Suggested fix |
|---|---|---|---|
| `W10` | P0 | Social-proof number: verify it is real and current | Remove unless verifiable; never fabricate users, teams, ratings or logos. |
| `A0` | P2 | Several AI-look tells on one page | Decide a direction first (design/direction.md), then fix the deepest tell, not the colour. |
| `A17` | P2 | Content hidden until a script reveals it on scroll | Visible by default. Animate one thing, and only when scripting and motion are allowed. |
| `A18` | P2 | Drawn window buttons around something that may not be a real screen | Show a real capture, or say plainly that it is an illustration. |
| `C15` | P2 | Generic AI-slop phrase | Replace with a specific capability + concrete detail (see core/anti-slop.md). |
| `C15` | P2 | Emoji used in UI text / as an icon | Use a proper icon (SF Symbol / icon set) or plain text; no decorative emoji in UI. |
| `C15` | P2 | Default purple/pink gradient or gradient text | Pick the palette from DESIGN.md; one accent; avoid gradient text. |
| `C15` | P2 | Placeholder content (lorem/John Doe/Acme) | Use realistic, product-specific sample content. |
| `A1` | P3 | Cream ground with a serif display face or a clay accent | Fine if the brand owns it. Otherwise take the ground from the product's own world. |
| `A10` | P3 | Pulsing or pinging dot | Fine when the state is live and has a word beside it. Otherwise use text. |
| `A11` | P3 | Monospace used as a costume | Keep mono for code, commands and measured columns. |
| `A12` | P3 | Hairline border plus a wide soft shadow on one card | Fine for one floating layer. Otherwise choose a border or a shadow. |
| `A13` | P3 | Strip of big figures with tiny labels | Fine when readers compare them. Otherwise put each number in the sentence it proves. |
| `A14` | P3 | A typeface most generated pages use | Fine if it was chosen for a reason. Write the reason in DESIGN.md, or look further. |
| `A15` | P3 | Grid lines, stripes, dots, grain or blurred blobs behind content | Fine on a real canvas, map or blueprint. Otherwise leave the ground plain. |
| `A16` | P3 | Marquee, ticker or typing cursor | Fine for a real ticker or terminal. Otherwise show the items still. |
| `A19` | P3 | Hard offset shadow | Fine in a system that is brutalist all the way. Otherwise drop it. |
| `A2` | P3 | Coloured glow or radial halo | Fine for real light. Otherwise build depth from surfaces and drop the glow. |
| `A20` | P3 | Generated copy cadence | State the positive fact once, at the length it needs (core/copywriting.md). |
| `A21` | P3 | Default page skeleton, with nothing made on it | Fine for docs, plain documents and work screens. Otherwise make one thing that carries the first screen (design/making.md). |
| `A3` | P3 | Small label above a heading | Fine if readers navigate by it. Otherwise delete it, or put what it says in the heading. |
| `A4` | P3 | One word of a headline set apart | Fine for a title or a foreign word. Otherwise reword the line so the stress falls there. |
| `A5` | P3 | Coloured stripe down one side of a rounded box | Fine for quotes and diffs. Otherwise use a tint, a full border, or an icon with a word. |
| `A6` | P3 | Card inside a card | Fine in an editor or preview. Otherwise group with space, a heading or one divider. |
| `A7` | P3 | Three or more equal cards, each icon, heading, line | Fine for things that really are equal. Otherwise give the strongest one the space. |
| `A8` | P3 | Numbered markers (01, 02, 03) as decoration | Fine for steps done in order. Otherwise drop the numbers. |
| `A9` | P3 | Facts strung together with middle dots, or arrows glued to links | Write a sentence or a list. Links name where they go. |
| `C15` | P3 | Sparkle icon standing for AI | Name the feature by what it does. A sparkle says nothing. |

## Web, phones and motion

| ID | Severity | Finding | Suggested fix |
|---|---|---|---|
| `C3` | P0 | Swallowed promise rejection / empty catch | Surface the error to the user near the action; log details; roll back optimistic UI. |
| `C4` | P0 | Async click handler in a file with no disabled/pending state | Disable the trigger while pending, show inline spinner, make the request idempotent. |
| `W5` | P0 | Paste blocked in an input | Never block paste (passwords, OTP codes, emails). |
| `C1` | P1 | Browser alert()/confirm() used | Use an in-app confirmation (verb buttons) or, better, perform + Undo toast. Native dialog in Electron. |
| `C12` | P1 | Focus outline removed with no :focus-visible replacement in file | Provide a visible :focus-visible style (2px ring with ≥3:1 contrast). |
| `C12` | P1 | Text/background contrast below 4.5:1 | Darken/lighten text or background until ≥ 4.5:1 (3:1 for large text). |
| `W1` | P1 | Zoom disabled in viewport meta | Remove user-scalable=no / maximum-scale=1. |
| `W4` | P1 | Clickable div/span: not keyboard or screen-reader accessible | Use <button> for actions or <a href> for navigation. |
| `W4` | P1 | <img> without alt | Add meaningful alt text, or alt="" for decorative images. |
| `W5` | P1 | <input> without an associated label | Add a visible <label for> (or aria-label if a visible label is truly impossible). |
| `AG1` | P2 | Rotating made-up status phrases while an AI works | Show what is really happening, from real events, or one quiet indicator. |
| `MO2` | P2 | ease-in on an interface transition feels slow to answer | Ease out in both directions: cubic-bezier(0.23, 1, 0.32, 1), exits a little shorter. |
| `MO5` | P2 | Movement on the page and no reduced-motion rule anywhere *(whole project)* | Add @media (prefers-reduced-motion: reduce) that drops movement and keeps opacity. |
| `MW1` | P2 | height: 100vh hides the bottom of the screen behind a phone's browser bar | Use 100svh for things that must fit, 100dvh for panels that follow the bar. |
| `MW2` | P2 | Field text under 16 px makes iOS Safari zoom on focus | Set 16 px on phones. |
| `W1` | P2 | Large fixed width: horizontal scroll on mobile | Use max-width with fluid width; test at 320 px. |
| `W3` | P2 | <img> without width and height (layout shift) | Set width/height (or aspect-ratio) to reserve space; use modern formats and lazy-loading below the fold. |
| `W4` | P2 | Heading level skipped | Go down one level at a time so the outline makes sense to a screen reader. |
| `W6` | P2 | Link used as a button (href="#" / javascript:) | Use <button> for actions; <a href> only for navigation. |
| `MO2` | P3 | Animates from scale(0) | Start at about 0.95 with opacity 0. Nothing real appears from a point. |
| `MO4` | P3 | transition: all animates whatever changes next | Name the properties: transition: transform 180ms, opacity 180ms. |
| `V2` | P3 | Text under 12 px | Use 12 px or more for anything people need to read. |

## Electron

| ID | Severity | Finding | Suggested fix |
|---|---|---|---|
| `E1` | P1 | Electron app with no application menu (⌘C/⌘V/⌘Q break) | Build a Menu with roles (appMenu, editMenu, viewMenu, windowMenu) and setApplicationMenu. |
| `E5` | P1 | Synchronous fs/child_process call in Electron main process | Use async APIs; never block the main process (beachball). |
| `E2` | P2 | BrowserWindow without show:false (white flash on open) | Create with show:false + backgroundColor, show on 'ready-to-show'. |

## Swift and SwiftUI

| ID | Severity | Finding | Suggested fix |
|---|---|---|---|
| `C1` | P0 | Destructive action with no undo or confirmation in this file | Register with UndoManager (⌘Z) or use confirmationDialog for irreversible actions. |
| `C2` | P0 | Possible blocking I/O or wait on the main thread | Move to async Task / background; update UI on @MainActor. |
| `C3` | P0 | Error swallowed on a (likely) user action | Catch the error, roll back optimistic state, show specific inline error with Retry. |
| `MB1` | P0 | MenuBarExtra app with no Quit action anywhere *(whole project)* | Add a Quit button (⌘Q → NSApp.terminate(nil)) inside the menu/popover. |
| `C11` | P1 | onTapGesture used: should this be a Button (keyboard, a11y, pressed state)? | Use Button with a plain style, or add accessibility traits + keyboard handling. |
| `C12` | P1 | Icon-only button without accessibilityLabel or .help() | Use Label("Delete", systemImage:) or add .accessibilityLabel and .help(). |
| `C5` | P1 | Button starts a Task: verify pending state, disabled re-entry and error UI | Disable while pending, inline ProgressView at the button, guard re-entry, surface errors. |
| `M14` | P1 | macOS/iOS 26 API used without an availability check in this file | Wrap in `if #available(macOS 26, *)` / iOS 26 with a system-material fallback. |
| `M4` | P1 | Fixed width+height frame: clipping at other sizes/fonts | Use min/ideal/max frames, windowResizability(.contentMinSize), or let content size itself. |
| `M5` | P1 | macOS app with no Settings scene *(whole project)* | Add a `Settings { … }` scene so ⌘, works (skip if the app truly has no preferences). |
| `C14` | P2 | Alert used for a success message | Show success inline or let the visible result be the confirmation; keep alerts for blocking issues. |
| `M8` | P2 | Hard-coded color or font size | Use semantic colors (Color.primary/.secondary, asset colors) and text styles (.body, .headline). |
| `M13` | P3 | High-frequency timer: idle CPU/battery cost | Prefer event-driven updates; if polling, use ≥ 0.5–1 s with tolerance and pause when hidden. |

## Android

| ID | Severity | Finding | Suggested fix |
|---|---|---|---|
| `AN4` | P1 | Bare clickable Icon: small target and often no name | Use IconButton (48 dp) with a contentDescription. |
| `AN5` | P1 | Icon button with contentDescription = null | Give it a name from string resources. Null is only for decoration. |
| `V3` | P2 | Hard-coded colour in a composable | Use MaterialTheme.colorScheme roles so dark theme and dynamic colour work. |

## Command line

| ID | Severity | Finding | Suggested fix |
|---|---|---|---|
| `T1` | P0 | Exit 0 on an error path | Exit non-zero (1, or 2 for usage errors). |
| `T1` | P0 | Exit 0 inside an except block | Exit non-zero on failure. |
| `T1` | P0 | process.exit(0) inside a catch | Exit non-zero on failure (process.exitCode = 1). |
| `T2` | P0 | Secret accepted as a command-line flag | Read secrets from stdin, env var, keychain/credential store, or --password-file. |
| `T4` | P1 | Error message printed to stdout | Print errors to stderr (fmt.Fprintln(os.Stderr…), eprintln!, console.error, print(file=sys.stderr)). |
| `T11` | P2 | Path built by string concatenation | Use filepath.Join / pathlib / path.join / PathBuf for Windows-safe paths. |
| `T5` | P2 | CLI shows progress/spinners but never checks for a TTY *(whole project)* | Disable spinners/progress and color when stdout/stderr is not a TTY or CI is set. |
| `T9` | P2 | Raw ANSI escape codes: gate on TTY + NO_COLOR | Use a color library that honours NO_COLOR, or check isatty + NO_COLOR before emitting. |

## Terminal apps

| ID | Severity | Finding | Suggested fix |
|---|---|---|---|
| `TU1` | P0 | Raw mode enabled but never disabled in this file | Restore terminal on every exit path (disable_raw_mode, LeaveAlternateScreen, panic hook / ratatui::restore). |
| `TU1` | P0 | curses used without curses.wrapper | Use curses.wrapper(main) so the terminal is restored on exceptions. |
| `TU1` | P1 | Bubble Tea program error ignored | Check the error from p.Run(), print to stderr, exit non-zero. |

## Email

| ID | Severity | Finding | Suggested fix |
|---|---|---|---|
| `EM4` | P1 | no-reply sender address | Use a monitored reply-to so people can answer. |

## Localization

| ID | Severity | Finding | Suggested fix |
|---|---|---|---|
| `F5` | P2 | Hand-rolled plural / concatenated sentence | Use String Catalog plurals / ICU MessageFormat / Intl.PluralRules. |
| `F5` | P2 | Hard-coded date format / locale | Use Date.FormatStyle / .formatted() / Intl.DateTimeFormat with the user's locale. |

To hide a confirmed false positive, put `handmade-ignore: <ID> -- why` in a comment on the same line or the line above. To turn a rule off, list it under `disable` in `.handmaderc.json`. To keep an AI-look tell on purpose, list it under `keep` with a reason.
