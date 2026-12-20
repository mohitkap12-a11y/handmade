# Windows desktop (WinUI 3, WPF, WinForms, Electron/Tauri on Windows)

Reference: Microsoft Fluent Design and Windows app design guidelines.

## Window & chrome
- Standard caption buttons (minimize, maximize/restore, close) top-right; support Snap Layouts (hover maximize) — custom title bars must keep the snap flyout working (WinUI `AppWindow.TitleBar`, Electron `titleBarOverlay`).
- Remember size, position, maximized state, monitor; restore on a visible monitor; handle per-monitor DPI (100–300%) with crisp text/icons.
- Close (✕) closes the window; if the app keeps running in the tray, say so once and offer a setting ("Keep running in the notification area when closed").
- Mica/Acrylic backdrops only for window background/sidebars; disable with "Transparency effects" off.

## Commands & keyboard
- No global menu bar: use a command bar/toolbar plus an app menu or traditional menu bar (File/Edit/View/Help) for document-heavy apps; context menus on right-click and Shift+F10 / Menu key.
- Standard shortcuts: Ctrl+N/O/S/W/Z/Y/F/A/C/V/X/P, Ctrl+Shift+Z (redo alt), F1 help, F2 rename, F5 refresh, Del delete, Alt+F4 close, Ctrl+, settings (common), Ctrl+Tab switch tabs, Esc cancel.
- Access keys: Alt shows underlined mnemonics in menus/dialogs (`&File`); keyboard focus visuals (focus rectangle) always visible when using keyboard.
- Tab order logical; Enter = default button, Esc = cancel in dialogs.

## Dialogs & feedback
- `ContentDialog`/TaskDialog with verb buttons ("Delete", "Cancel"); primary on the left in Windows convention for WinUI (follow platform control defaults — don't hand-order).
- InfoBar for inline status/errors; Toast notifications via Windows App SDK for background completion; Progress ring/bar with the async contract.
- Undo via Ctrl+Z for edits/deletes; Recycle Bin for files (`FileSystem.DeleteFile(..., RecycleOption.SendToRecycleBin)`), not permanent delete.

## Visual
- Segoe UI Variable (system font), Fluent type ramp; system accent color; light/dark/high-contrast themes (Windows High Contrast is a must — use theme resources, never hard-coded colors).
- Fluent icons (Segoe Fluent Icons) at consistent sizes.
- 4-px grid; WinUI default control sizes; don't port macOS traffic lights or iOS styling.

## Integration
- Installer: MSIX or signed installer (avoid SmartScreen warnings with code signing); winget manifest; clean uninstall.
- Settings stored in `%APPDATA%`/`%LOCALAPPDATA%`, not next to the exe.
- File associations, Jump Lists, "Open with", drag & drop from Explorer.
- Start on login only by opt-in (Startup task), visible in Task Manager > Startup apps.
- Long paths, OneDrive-synced folders (files may be cloud-only placeholders), spaces and Unicode in paths.

## Windows slop to flag
- Mac-style traffic lights or centered titles; global menu bar imitation.
- Missing High Contrast support; tiny blurry text at 150% scaling.
- Tray icon that can't be quit; modal dialogs for everything; installers that open a browser ad.
