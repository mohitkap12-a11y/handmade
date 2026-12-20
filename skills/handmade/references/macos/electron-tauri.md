# Electron / Tauri on macOS — make it feel native

Web-shell apps fail when they behave like a website in a frame. Fix the "web-isms".

## Window & chrome
- Avoid white flash on open: create window hidden, set `backgroundColor` matching theme, show on `ready-to-show` (Electron) / after first paint (Tauri).
- Title bar: either standard, or `titleBarStyle: 'hiddenInset'` (Electron) / overlay title bar (Tauri) with traffic lights correctly inset; draggable region `-webkit-app-region: drag` on the toolbar area, `no-drag` on its controls. Double-click title area zooms (respect user's system setting).
- Persist window bounds/maximized/full-screen state; restore on a visible display (e.g. `electron-window-state`, `tauri-plugin-window-state`).
- On macOS, closing the last window does not quit (handle `window-all-closed` / `activate` to reopen) unless it's a single-window utility where quit-on-close is expected — decide and be consistent.
- Vibrancy (`vibrancy: 'sidebar'`) only on sidebar-like surfaces; provide opaque fallback for Reduce Transparency.

## Menus & shortcuts
- Build a real application menu (`Menu.setApplicationMenu`) using **roles** (`about`, `undo`, `redo`, `cut`, `copy`, `paste`, `selectAll`, `quit`, `hide`, `togglefullscreen`, `window`…). Without an Edit menu, ⌘C/⌘V break in inputs.
- Use `CmdOrCtrl` accelerators; ⌘, opens settings; ⌘W closes window (not the app); ⌘Q quits.
- Native context menus (`Menu.popup`) rather than HTML-drawn ones.

## Web-isms to remove
- `cursor: pointer` on buttons — Mac apps use the arrow cursor for controls (keep pointer for actual links).
- Text selection on UI chrome: `user-select: none` on buttons, labels, toolbars, sidebars; keep selectable for content.
- Image/link dragging out of the UI chrome (`-webkit-user-drag: none`) unless intentional.
- Hover underline links as navigation in app chrome; scroll bounce of the whole page; pull-to-refresh.
- Browser-style focus rings in Chrome blue — use `:focus-visible` with system accent (`-apple-system-control-accent` / `AccentColor` via CSS `accent-color` or `nativeTheme`).
- Web fonts for UI — use `font: -apple-system-body` / `system-ui` so it renders SF; respect user's text size where possible.
- `alert()` / `confirm()` — use native `dialog.showMessageBox` (with sheet attached to window) or in-app inline confirmation.
- Spinners for local operations that should be instant; full-page reloads.
- Scrollbars always visible / custom-styled — let the OS decide (overlay scrollbars).

## Theme & system
- Follow `nativeTheme.shouldUseDarkColors` / `prefers-color-scheme`, live-updating; `prefers-reduced-motion`, `prefers-contrast`.
- Native notifications, native file dialogs (`dialog.showOpenDialog` as sheet), native share where possible.
- Drag files onto window/dock icon (`open-file` event) for file-oriented apps.
- Code signing + notarization + auto-update (electron-updater / Tauri updater) with release notes; no "update available" modal on launch — subtle indicator + install on quit.

## Performance feel
- Startup < 1–2 s to interactive; lazy-load heavy modules; avoid giant bundles.
- Keep main process free of sync I/O (`fs.*Sync` in handlers = beachball).
- IPC: never block renderer waiting on main; show pending state per §2 of interaction-feedback.
- Idle CPU near 0; throttle background timers; pause animations when window hidden (`document.hidden`).
- Memory: one renderer per window; avoid leaking listeners.

## Tauri specifics
- Use Rust commands as async (`async fn`), return typed errors mapped to user-facing messages.
- Set `macOSPrivateApi` only if needed for transparency; minimum system version in config; app menu via Tauri menu API with predefined items (same roles concept).
