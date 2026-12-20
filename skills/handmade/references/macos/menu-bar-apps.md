# Menu Bar Apps (MenuBarExtra / NSStatusItem)

Menu bar utilities live in a glance-and-go context: users open them for seconds, dozens of times a day. Speed and calm matter most.

## Presence & lifecycle
- Decide Dock icon policy deliberately: pure utility → `LSUIElement = YES` (no Dock icon); if it also has a main window, show Dock icon only while that window is open (`NSApp.setActivationPolicy(.regular/.accessory)`).
- Always provide **Quit** (⌘Q) inside the menu/popover, plus Settings… (⌘,) and About. Users without a Dock icon have no other way out.
- Launch at login: offer on first run as an explicit choice; implement with `SMAppService.mainApp`; reflect real state (user can change it in System Settings).
- First launch: briefly point at where the icon lives ("Stash is in your menu bar ↗"); the icon can hide behind the notch on crowded bars — consider a "Open main window" fallback or global hotkey.

## Icon
- Template image (monochrome, `isTemplate = true`) so it adapts to light/dark/tinted menu bars; ~16–18 pt glyph in 22 pt height. Use SF Symbol or custom template asset.
- Icon state communicates status (syncing, error, paused) via subtle glyph change — not color spam, not constant animation. Animation only during active work, stop when idle.
- Optional short text (e.g. a number) with `.monospacedDigit()` so width doesn't jitter.

## Menu vs window style
- `.menuBarExtraStyle(.menu)` — for a list of commands/toggles; native menu behavior and keyboard nav for free. Prefer this when possible.
- `.menuBarExtraStyle(.window)` — for rich UI (search, lists, charts). Then:
  - Size to content, fixed width ~300–400 pt, max height with scrolling; never larger than the screen.
  - Opens instantly (< 100 ms) with last state ready — preload data; no spinner on open if cached data exists.
  - Focus the search/primary field on open; type-to-filter.
  - Esc closes; clicking outside closes; Return performs the primary action on the selected row; ↑↓ navigate.
  - Don't open sheets/alerts from the popover (they detach weirdly) — inline confirmation or a real window instead.
  - Footer row: Settings (gear), Quit; optional status text ("Last synced 2 min ago").
- For heavy workflows open a proper window from the extra ("Open Dashboard…") rather than cramming.

## Global hotkey
- If offered, make it user-configurable (e.g. KeyboardShortcuts package by sindresorhus), show it in the menu, avoid conflicts, and don't enable a default that collides with common apps.

## Behaviour rules
- Never steal focus unprompted (no popover popping open by itself, no window activation on background events).
- Notifications only for things the user asked to be told about.
- Low resource use: event-driven (NSPasteboard changeCount polling at a modest interval is acceptable only where no event exists; coalesce work); idle CPU ≈ 0%; memory small.
- Respect multiple displays and the active space (popover appears on the screen where the icon was clicked).
- Long actions from the menu: close the menu, show progress in icon state or a small window; notify on finish if > 10 s.
- Clipboard/screen/accessibility permissions: explain before requesting, deep-link to System Settings, re-check on `NSApplication.didBecomeActiveNotification`.

## Electron/Tauri menu bar apps
- Use `Tray` with template image (`*Template.png` naming for Electron), position the window under the tray icon on the correct display, hide on blur, no Dock icon (`app.dock.hide()`), `skipTaskbar`, frameless + vibrancy only if it looks native, fast show (pre-create hidden window).
