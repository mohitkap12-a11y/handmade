# TUI Guidelines (full-screen terminal apps: Bubble Tea, Ratatui, Textual, Ink, etc.)

Benchmarks: lazygit, htop/btop, k9s, helix, fzf. They are fast, keyboard-first, discoverable, and leave the terminal clean.

## Lifecycle hygiene
- Use alternate screen buffer; restore original screen, cursor visibility, raw/cooked mode, and mouse mode on **every** exit path (quit, Ctrl-C, panic/exception, SIGTERM). A broken terminal after crash = P0.
- Handle resize (SIGWINCH / resize events) and reflow immediately; define a minimum size and show "Terminal too small (need 80×24)" instead of garbled layout.
- Not a TTY → refuse gracefully with a hint, or fall back to plain CLI output.
- Exit with meaningful status codes; optionally print a one-line summary to the normal screen after exit.

## Keyboard model
- Always visible help: footer key hints for the current context (`↑↓ move · enter open · / filter · ? help · q quit`) and a full `?` help overlay.
- Consistent keys: arrows + vim keys (`hjkl`, `g/G`, `ctrl-d/u`), `/` filter, `esc` back/close, `enter` select, `tab`/`shift-tab` focus cycle, `q` quit (with confirm only if unsaved work), `ctrl-c` always exits.
- Never require function keys or Alt/Meta combos as the only path (unreliable on macOS Terminal and Windows).
- Modal states (filter, edit, confirm) are visually obvious; `esc` leaves them.
- Mouse support optional and additive (click, scroll); keyboard parity required. Let users select/copy text (provide a "copy" key or mouse-off toggle).

## Layout & rendering
- Design for 80×24 minimum, scale up gracefully; panes with clear borders/titles; focused pane highlighted.
- Highlight the selection with reverse video or accent background — works in any palette.
- Use the terminal's 16 ANSI colors by default (adapts to user theme); truecolor only when `COLORTERM=truecolor`; test on light and dark themes; never assume black background.
- Status line: current context, counts, last action result, errors (transient, auto-clear after a few seconds but logged).
- Long content: scrolling with position indicator; truncate with `…`; horizontal scroll or wrap toggle for logs.
- Render efficiently: diff-based redraws, no full-screen flicker, cap frame rate (~30–60 fps) and render on change only; idle CPU ≈ 0.
- Unicode width correctness (CJK, emoji) for alignment; ASCII fallback for box drawing on limited terminals/Windows legacy console.

## Async & feedback
- Same async contract as GUIs: never freeze the event loop on I/O; spinner/status for pending; cancel with `esc`/`ctrl-c` without exiting the app; errors shown in status/inline with retry key.
- Live data (logs, metrics): pause/follow toggle; don't jump the view while user is scrolled up.
- Destructive actions: inline confirm prompt (`Delete pod api-7f9? y/N`), default No.

## Cross-platform
- Test in macOS Terminal + iTerm2/Ghostty/WezTerm, Linux (GNOME Terminal, kitty, tmux/screen), Windows Terminal + PowerShell, VS Code integrated terminal, SSH sessions.
- tmux: respect `TERM=screen-256color`/`tmux-256color`; avoid escape sequences tmux eats; handle focus events optionally.
- Keybindings conflicting with terminal/tmux/OS (⌘ keys never reach the app on macOS; Ctrl-S/Ctrl-Q flow control) — avoid or document.

## Config & persistence
- Config file (TOML/YAML) for keybindings and theme; `--config` flag; print config path in help.
- Remember last view/filter where it helps; never surprise.
