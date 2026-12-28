# UX Review Checklist

Walk only the sections for detected surfaces. Each item: ✅ pass / ❌ issue (cite file:line) / n/a. Default severity in brackets.

Checklist version 2.0. For a score, see `core/scoring.md`, and compare only scores taken with the same version and the same checks.

## C — Core (every surface)
- C1 [P0] Every destructive action has undo or explicit confirmation (core/interaction-feedback §4).
- C2 [P0] No I/O on UI thread / event loop; UI never freezes.
- C3 [P0] No swallowed errors on user actions (`try?`, empty catch, `.catch(()=>{})`, `_ = err`).
- C4 [P0] No double-submit: triggers guarded while pending.
- C5 [P1] Every async action: immediate ack, pending indicator at point of action, success visible, failure inline with retry.
- C6 [P1] Long work (> 3 s) cancellable; stale responses can't overwrite newer state.
- C7 [P1] Loading / empty (first-run vs filtered) / error / offline / permission states exist and are specific.
- C8 [P1] After mutations, UI updates immediately (no manual refresh needed).
- C9 [P1] Focus and selection sensible after create/delete/close.
- C10 [P1] User input never lost on error or accidental close.
- C11 [P1] Full keyboard path; visible focus; Esc/Return semantics right.
- C12 [P1] Contrast, labels on icon-only controls, color not sole signal (core/accessibility).
- C13 [P2] Reduce Motion / reduced transparency / high contrast respected.
- C14 [P2] Copy: specific errors with next step, verbs on buttons, consistent nouns, no filler (core/states-and-copy).
- C15 [P2] No AI slop visuals or copy (core/anti-slop).
- C16 [P3] Motion explains state changes and nothing else (details: MO).
- C17 [P3] Spacing/type scale consistent; alignment clean; long text truncates gracefully.

- C18 [P1] Survives worst-case data: long, empty, zero, thousands, missing, other scripts (core/stress-data).

## A — The AI look (core/ai-tells)
Judge the page as a whole. One tell alone is a question for the owner, not a finding. Skip anything under "Kept on purpose" in DESIGN.md.
- A0 [P2] No cluster: fewer than three of A1–A21 on one page.
- A1 [P3] Cream ground, serif display, clay accent · A2 [P3] near-black with neon or glow · A3 [P3] label above a heading · A4 [P3] one accented headline word · A5 [P3] side stripe on a rounded card · A6 [P3] card in a card · A7 [P3] three equal icon cards · A8 [P3] numbered sections that aren't steps · A9 [P3] middle-dot strings, arrows on links · A10 [P3] decorative status dots · A11 [P3] mono as costume · A12 [P3] hairline plus wide shadow · A13 [P3] stat strip · A14 [P3] default face, unexamined · A15 [P3] grid, stripe, grain or blob texture · A16 [P3] marquee or typing cursor · A17 [P2] content hidden until scrolled to · A18 [P2] invented product screen · A19 [P3] hard offset shadow by reflex · A20 [P3] generated copy cadence · A21 [P3] default page skeleton with nothing made on it.
- A21 [P2] Swap test: with a rival's name on it, the page stops making sense.

## V — Visual craft (design/type-color-layout, page-shapes, visuals)
- V1 [P2] One clear first thing on every screen; reading order matches priority.
- V2 [P2] Type roles are distinct; measure 45–75 characters; nothing under 12 px that must be read.
- V3 [P2] Every colour has a role; the action colour isn't decoration.
- V4 [P2] Space inside groups is clearly smaller than space between them; one scale.
- V5 [P2] The page is built around the visitor's job, not hero, cards, quote, button.
- V6 [P1] Pictures show the real thing, are current, and carry a fact.
- V7 [P2] Tokens used where they exist; no second system beside the first.

## MO — Motion (core/motion)
- MO1 [P2] Nothing animates on actions seen 100+ times a day or started from the keyboard.
- MO2 [P2] Ease-out in and out, exits shorter, within the duration table; no `scale(0)`.
- MO3 [P1] Interruptible: reverses midway, never blocks input, ends in the last requested state.
- MO4 [P2] Only transform and opacity, named properties; no `transition: all`.
- MO5 [P1] Reduced motion drops movement and keeps meaning.
- MO6 [P2] Gestures follow the finger, keep its speed, and have a visible alternative.

## M — macOS (native & web-shell)
- M1 [P1] Standard menu bar structure; every command in a menu; items disable when unavailable.
- M2 [P1] Standard shortcuts present and not reassigned (⌘Q ⌘W ⌘, ⌘Z ⇧⌘Z ⌘F ⌘N ⌘A ⌘C/V/X).
- M3 [P1] Undo via UndoManager wired to Edit ▸ Undo for in-app edits/deletes.
- M4 [P1] Windows resizable with min size; frame/size/split/selection restored on relaunch.
- M5 [P1] Settings in ⌘, window; changes apply instantly; persisted.
- M6 [P1] Permissions requested in context with explanation + deep link; re-checked on reactivation.
- M7 [P2] Context menus on items; multi-select + bulk actions; drag & drop where natural.
- M8 [P2] System font, semantic colors, SF Symbols, accent color; correct in Dark Mode.
- M9 [P2] Mac density & idioms (split view, toolbar, Table), not iOS idioms.
- M10 [P2] `.help()` tooltips on toolbar/icon buttons; Title Case menus/buttons; "…" rule.
- M11 [P2] Full-screen works; content clear of notch; Esc exits.
- M12 [P2] About window with copyable version; update mechanism non-intrusive.
- M13 [P3] Idle CPU ≈ 0; launch to usable < 1 s.
- M14 [P2] macOS 26-only APIs (Liquid Glass etc.) gated with `#available` and fallback; deployment target 14 compiles.

## MB — Menu bar apps
- MB1 [P0] Quit available inside the menu/popover.
- MB2 [P1] Template icon adapts to light/dark; status shown via icon state, no constant animation.
- MB3 [P1] Opens instantly with cached state; primary field focused; Esc/outside-click closes; arrow + Return keyboard nav.
- MB4 [P1] No sheets/alerts from popover; heavy flows open a real window.
- MB5 [P2] Launch-at-login opt-in via SMAppService; Dock policy deliberate.
- MB6 [P2] Global hotkey configurable and shown in UI.
- MB7 [P2] Never steals focus; notifications only when asked.

## E — Electron / Tauri
- E1 [P1] Real application menu with roles (Edit menu present so ⌘C/⌘V work).
- E2 [P1] No white flash; window state persisted; correct close vs quit behavior.
- E3 [P2] Web-isms removed: pointer cursor on buttons, selectable chrome text, draggable images, browser focus rings, `alert()/confirm()`, web fonts for UI.
- E4 [P2] Native dialogs, notifications, context menus; follows system theme live.
- E5 [P1] No sync fs/IPC blocking in main process.
- E6 [P2] Signed, notarized, quiet auto-update.

## W — Websites
- W1 [P0] Works on 320 px mobile; no horizontal scroll; primary CTA visible.
- W2 [P1] Hero states what it is in one concrete sentence + real product visual + real primary action (OS-aware download).
- W3 [P1] Core Web Vitals within budget (LCP < 2.5 s, INP < 200 ms, CLS < 0.1); images sized, lazy, modern formats.
- W4 [P1] Semantic HTML, labels, focus-visible, landmarks, alt text, one h1.
- W5 [P1] Forms: labels, autocomplete, inline errors, values kept, paste allowed.
- W6 [P1] URL reflects state; back button works; links are `<a>`.
- W7 [P2] Requirements, version, size, changelog, privacy statement, support contact present.
- W8 [P2] Meta title/description, OG image, canonical, sitemap.
- W9 [P2] Dark mode correct (if offered); `color-scheme` set.
- W10 [P0] No fabricated testimonials, stats, or logos.

## MW — Web on phones (web/mobile-web)
- MW1 [P1] Full-height parts use `svh`/`dvh`, so nothing hides behind the browser bar.
- MW2 [P1] Fields are 16 px or larger; no zoom on focus.
- MW3 [P2] Fixed bars respect safe areas.
- MW4 [P1] Targets 44 px, or 24 px with clear space.
- MW5 [P2] Hover styles gated; nothing exists only on hover; presses show at once.
- MW6 [P1] Nothing moves after it appears (CLS < 0.1).

## WK — Work screens (web/dashboards)
- WK1 [P1] The screen answers its question first; exceptions before totals.
- WK2 [P2] Numbers have unit, comparison, range and freshness; failed data never shows as zero.
- WK3 [P1] Tables: aligned figures, fixed headers, stable order under the pointer, keyboard selection.
- WK4 [P1] Filters visible, removable, in the URL; "no results" offers to clear them.
- WK5 [P2] Matches neighbouring screens in titles, actions and density.

## AG — AI features and agents (web/ai-interfaces)
- AG1 [P1] Waiting shows what is really happening, with a way to stop. No invented steps.
- AG2 [P1] Streaming doesn't jump or steal scroll; stopping keeps what arrived.
- AG3 [P2] Tool use reads as one human line each, details folded, failures visible.
- AG4 [P0] Anything that sends, spends, deletes or publishes shows the exact action and waits for a yes.
- AG5 [P1] Sources at the claim; doubt and gaps stated.
- AG6 [P1] Agent changes can be listed and undone; the ones that can't say so.
- AG7 [P1] The draft is never lost.

## T — CLI
- T1 [P0] Non-zero exit on failure; documented exit codes; usage errors exit 2.
- T2 [P0] Secrets never required as flags or echoed in output/logs.
- T3 [P1] `-h/--help`, `--version`; help has examples first; no-arg behavior helpful.
- T4 [P1] stdout = data, stderr = logs/progress/errors; clean when piped.
- T5 [P1] Non-TTY: no color/spinners/prompts; `--json` for structured output.
- T6 [P1] Errors: what / why / fix; no stack traces unless `--verbose`/debug.
- T7 [P1] Progress shown within ~100 ms for slow ops; Ctrl-C exits cleanly (130) and cleans up.
- T8 [P1] Every prompt has a flag; destructive needs confirm or `--force`; `--dry-run` where useful.
- T9 [P2] `NO_COLOR`/`--no-color`/`TERM=dumb` respected; semantic sparse color; ASCII fallbacks.
- T10 [P2] Config precedence flags > env > config; XDG/APPDATA paths; `config` command shows sources.
- T11 [P2] Cross-platform paths, CRLF, Windows VT/UTF-8, signal handling, tested on PowerShell.
- T12 [P2] Typos suggest corrections; shell completions; next-step hints.
- T13 [P3] Startup < 100 ms for simple commands; non-blocking, opt-out-able update check.

## TU — TUI
- TU1 [P0] Terminal restored on every exit path including crash.
- TU2 [P1] Resize handled; min-size message instead of garbage.
- TU3 [P1] Footer key hints + `?` help; esc/q/ctrl-c consistent.
- TU4 [P1] Event loop never blocked; pending/error feedback in status line.
- TU5 [P2] Uses ANSI palette; readable on light and dark themes; selection via reverse video.
- TU6 [P2] Efficient diff rendering; idle CPU ≈ 0; no flicker.
- TU7 [P2] Works in tmux, SSH, Windows Terminal; no reliance on ⌘/Alt/F-keys only.

## I — iOS / iPadOS
- I1 [P1] Dynamic Type up to accessibility sizes; layouts reflow, nothing essential truncated.
- I2 [P1] Hit targets ≥ 44 pt; edge-swipe back works everywhere.
- I3 [P1] Safe areas & keyboard avoidance correct on all device sizes.
- I4 [P1] Swipe actions also available via context menu / edit mode; destructive swipe has undo or confirm.
- I5 [P1] Permissions/notifications requested in context; denied state handled with Settings link.
- I6 [P2] iPad: split view, pointer, keyboard shortcuts, multitasking sizes.
- I7 [P2] Haptics purposeful, not on every tap; state restoration via SceneStorage.
- I8 [P2] No hamburger menus, stacked modals, alerts for success.

## AN — Android (android/android)
- AN1 [P1] System Back works everywhere, with predictive preview.
- AN2 [P2] Navigation bar, rail or drawer by window size; two panes on large screens.
- AN3 [P1] Edge to edge with correct insets, including the keyboard.
- AN4 [P1] Targets 48 dp or more.
- AN5 [P1] Text in `sp`, usable at 200%; TalkBack names on controls.
- AN6 [P1] Permissions in context; denied twice links to settings.

## D — Windows & Linux desktop
- D1 [P1] Standard Ctrl shortcuts, context menus, access keys/focus visuals.
- D2 [P1] High Contrast (Windows) / theme & accent (Linux) respected; no hard-coded colors.
- D3 [P1] Per-monitor DPI / fractional scaling crisp; window state restored.
- D4 [P2] Snap Layouts work with custom title bars (Windows); Wayland-safe behaviour (Linux).
- D5 [P2] Tray never the only entry point; quit always reachable.
- D6 [P2] Signed installer/MSIX/winget; Flatpak/AppStream metadata; XDG/APPDATA paths.

## F — Flows (onboarding, paywall, i18n)
- F1 [P1] Time to first value minimal; onboarding ≤ 3 steps and skippable.
- F2 [P1] Permissions asked one at a time, in context, with live status.
- F3 [P0] No paywall dark patterns: visible close, clear price/period/trial terms, easy cancel, restore purchases.
- F4 [P1] Licensing: instant validation, specific errors, offline grace, never locks data.
- F5 [P1] No string concatenation for sentences; plurals via platform; locale formatting for dates/numbers/currency.
- F6 [P2] Layout survives +40% text and RTL; IME composition safe.

## EM — Email
- EM1 [P1] Specific subject + preheader; one primary CTA; key info first and selectable.
- EM2 [P1] Works with images off; plain-text part; alt text.
- EM3 [P2] Dark mode tested; bulletproof buttons; ≤ 600 px.
- EM4 [P1] Real reply-to; unsubscribe for non-transactional; SPF/DKIM/DMARC.

## DV — Charts & data viz
- DV1 [P1] Chart type matches the question; title states the takeaway; units shown.
- DV2 [P1] Bars start at zero; colorblind-safe; ≤ 7 colors; highlight + context grey.
- DV3 [P1] Tooltips keyboard-accessible; data table / accessible summary provided.
- DV4 [P2] Skeleton/empty/partial states; time range + time zone visible.

## DS — Docs sites
- DS1 [P1] Quickstart works copy-paste in ≤ 2 min.
- DS2 [P1] Search (⌘K), stable nav, deep-linkable headings.
- DS3 [P2] Code blocks with copy (no prompts), OS/package-manager tabs.
- DS4 [P2] Reference generated from source; versioning; last-updated; edit link.
