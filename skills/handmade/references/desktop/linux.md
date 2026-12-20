# Linux desktop (GTK4/libadwaita, Qt/KDE, Electron/Tauri on Linux)

Linux users span GNOME, KDE Plasma, tiling WMs. Follow the toolkit's own guidelines: GNOME Human Interface Guidelines (libadwaita) or KDE Human Interface Guidelines.

## Window & chrome
- GNOME/libadwaita: header bars (client-side decorations) with primary action left, menu (☰ "main menu" is acceptable *here*, it's the platform convention) right; adaptive layouts down to 360 px wide (`AdwBreakpoint`, `AdwNavigationSplitView`).
- KDE/Qt: traditional menu bar + toolbar; respect user's global theme, icon theme, font, and button order settings.
- Electron/Tauri: use native frame by default (server-side decorations differ by DE); if custom, support Wayland (no assumptions about global window positions; `--ozone-platform-hint=auto`), dragging, double-click maximize, and the user's button layout.
- Remember window size; don't force positions (Wayland disallows it anyway).

## Keyboard
- Ctrl-based shortcuts like Windows; Ctrl+Q quit (GNOME), Ctrl+W close, Ctrl+, preferences (GNOME uses Ctrl+, too), F10 opens main menu, Ctrl+? shortcuts window (GNOME `GtkShortcutsWindow`), Super key belongs to the desktop — never bind it.
- Full keyboard navigation; visible focus.

## Visual & theming
- Use toolkit-provided styles and the system accent color (libadwaita accent, KDE color schemes); light/dark via portal (`org.freedesktop.appearance color-scheme`) and `prefers-color-scheme` for web views.
- Icons: follow freedesktop icon naming so the user's icon theme applies; symbolic icons for UI.
- Fonts: system UI font (Adwaita Sans in GNOME 48+, Cantarell before that; Noto Sans in KDE) — don't bundle a different UI font.
- Fractional scaling: test at 125/150/200%.

## Integration & packaging
- Flatpak (Flathub) as primary for GUI apps; also .deb/.rpm or AppImage; Snap optional. Provide a `.desktop` file, AppStream metainfo (screenshots, description, release notes) for software centers.
- XDG directories for config/cache/data; portals for file chooser, notifications, background, and screenshots (required under Flatpak sandbox).
- Notifications via freedesktop spec / portal. Tray icons are inconsistent across DEs (GNOME hides them) — never make the tray the only way to reach the app.
- Autostart via `~/.config/autostart` (or Background portal) only by opt-in.

## Linux slop to flag
- Hard-coded colors that break with dark themes; ignoring the accent color.
- Assuming X11 (global hotkeys, window positioning, screen capture) without Wayland fallback and an explanation.
- Tray-only apps on GNOME; Mac-style UI copied wholesale.
