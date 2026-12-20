# macOS Conventions (all Mac apps, native or web-shell)

Mac users have deep muscle memory. Breaking these feels "not a real Mac app".

## Menu bar (the app's main menu, top of screen)
Required structure for any app with a Dock icon / window:
- **App menu**: About {App}, Settings… (⌘,), Check for Updates… (if self-distributed, e.g. Sparkle), Services, Hide {App} (⌘H), Hide Others (⌥⌘H), Show All, Quit {App} (⌘Q).
- **File**: New (⌘N), Open… (⌘O), Close Window (⌘W), Save (⌘S) if document-based, Export…, Print… (⌘P) if relevant.
- **Edit**: Undo (⌘Z), Redo (⇧⌘Z), Cut/Copy/Paste (⌘X/C/V), Delete, Select All (⌘A), Find (⌘F, ⌘G, ⇧⌘G).
- **View**: Show/Hide Sidebar (⌃⌘S), Show/Hide Toolbar, Enter Full Screen (⌃⌘F / fn F), zoom (⌘+ ⌘- ⌘0) for content-heavy apps.
- **Window**: Minimize (⌘M), Zoom, Bring All to Front, window list.
- **Help**: {App} Help, link to website/docs, "Send Feedback…".
Rules: every command in the app is discoverable in a menu (menus are the searchable index of your app via Help ▸ Search); menu items disable (not hide) when unavailable; Title Case; "…" only if more input is needed.

## Standard shortcuts — never reassign these
⌘Q quit · ⌘W close window/tab · ⌘, settings · ⌘N new · ⌘O open · ⌘S save · ⌘Z/⇧⌘Z undo/redo · ⌘F find · ⌘A select all · ⌘C/V/X · ⌘M minimize · ⌘H hide · ⌘` cycle windows · ⌘R refresh/reload · ⌘T new tab (tabbed apps) · ⌘1…9 switch tab/section · Space Quick Look (file lists) · ⌫/⌘⌫ delete selection · Return rename/open · Esc cancel/close popover/sheet/exit full screen.
New shortcuts: use ⌘ + letter mnemonic; ⇧⌘ / ⌥⌘ for variants; avoid ⌃ combos (system/Emacs keys in text fields); check conflicts with system (⌘Space, ⌃⌘Q, ⇧⌘3/4/5).

## Windows
- Resizable with a sensible **min size**; remember size, position, and split widths across launches (state restoration).
- ⌘W closes window; closing the last window of a non-document utility usually keeps the app running (menu bar apps) — decide deliberately. Document apps stay running with no windows.
- Don't open new windows unexpectedly; reuse existing window if the user re-triggers "Open Main Window".
- Full-screen support for content apps (green button); toolbar auto-hides correctly; nothing important lives only in the title bar.
- Multiple displays and Spaces: windows reopen on a visible screen (handle unplugged monitor).
- Sheets for modal tasks attached to a window; alerts only for important/irreversible; never app-modal for window-scoped tasks.
- Title bar shows meaningful title (document name / current context), not "MyApp - Main Window".

## Full-window app layout
- Standard 2- or 3-column `NavigationSplitView` / source-list sidebar for navigation-heavy apps; sidebar collapsible; selection persists.
- Toolbar: primary actions only (5–7 max), icons are SF Symbols with labels available (right-click ▸ Icon and Text), customizable for pro apps. Tooltips (`.help()`) on every toolbar button.
- Content density: Mac apps are denser than iOS — regular controls, 13 pt body text, row height ~24–28 pt for lists, generous use of Table with sortable, resizable columns for data.
- Inspector on the right for properties (⌥⌘I toggles in many apps).
- Search field in toolbar (⌘F focuses it).

## Full-screen / immersive apps
- Esc and ⌃⌘F exit; menu bar reveals on hover; toolbar remains accessible.
- No content under the notch / camera housing (use safe area); test on notched MacBook.
- Respect multiple monitors (full-screen on one, others usable).
- For kiosk/presentation-like modes provide a visible way out and keyboard hint once.

## Settings window
- Opened via App menu ▸ Settings… (⌘,). Use SwiftUI `Settings` scene / `TabView` with toolbar-style tabs (General, Appearance, Shortcuts, Advanced…).
- Changes apply **immediately** — no Save/Apply/OK buttons.
- Not resizable unless content needs it; window title = current tab name.
- No license/About/update UI inside settings (put in App menu); keep it about settings.
- Sensible defaults; "Launch at login" via `SMAppService` (opt-in, never auto-enabled silently).

## Context menus & selection
- Right-click (and ⌃-click) on any item offers relevant actions: Open, Copy, Rename, Duplicate, Reveal in Finder, Share, Delete — same names as menu bar.
- Multi-select with ⌘-click / ⇧-click in lists; bulk actions operate on selection.
- Drag and drop: drag items out (to Finder, other apps) and in (files onto window/Dock icon) wherever it's natural.

## System integration expectations
- Dark Mode, accent color, and highlight color followed automatically.
- Services, Share menu, Quick Look, Spotlight (for content apps), Shortcuts/App Intents for automatable actions (nice-to-have).
- Notifications: request permission in context (when the user enables a feature that needs it), never on first launch.
- Permissions (Accessibility, Screen Recording, Full Disk Access): explain *why* in a pre-prompt pane with a button that opens the exact System Settings pane; detect grant on app reactivation; never nag on every launch.
- Updates: Sparkle (non-App Store) with quiet background checks, clear release notes, "Install on Quit".
- First launch: minimal onboarding (≤ 3 steps), skippable, then straight into a useful state. Never a wall of permission requests.
- About window: icon, version (build), copyright, website link. Version string copyable.

## Performance feel
- Launch to usable < 1 s; restore last state.
- Idle CPU ~0%; no timers polling at high frequency; coalesce updates.
- Scrolling lists at 120 Hz on ProMotion — no heavy work in row bodies.
