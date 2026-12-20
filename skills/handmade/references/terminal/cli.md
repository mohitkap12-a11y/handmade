# CLI Guidelines (macOS, Linux, Windows)

Built on clig.dev (Command Line Interface Guidelines) plus cross-platform realities. Humans first, scripts always.

## Help & discoverability
- `tool`, `tool -h`, `tool --help`, `tool help <cmd>` all work. Running with no args on a tool that needs args → short usage + most common examples + "Run `tool --help` for more", exit code 2.
- Help text: one-line description (starts with a verb), usage line, **examples first**, then flags grouped (common first), then link to docs. Fit in one screen for top-level help.
- `--version` prints `tool 1.4.2` (plus commit/build date on `--version --verbose`).
- Suggest corrections for typos ("Unknown command 'stauts'. Did you mean 'status'?").
- Shell completions for bash/zsh/fish/PowerShell (`tool completion zsh`).
- Man page or `tool help topic` for advanced topics; docs URL printed in help.

## Arguments & flags
- Prefer flags over many positional args; at most 1–2 positionals with obvious meaning (files, names).
- Every flag has a long form (`--output`); short forms (`-o`) only for the most common.
- Standard names: `-h/--help`, `-v/--verbose` (or `--version` if `-V`), `-q/--quiet`, `-f/--force`, `-n/--dry-run`, `-o/--output`, `--json`, `--no-color`, `-y/--yes`, `--config`.
- Accept `-` for stdin/stdout where file paths are accepted.
- Flags order-independent; `--flag=value` and `--flag value` both work; `--` ends flag parsing.
- Never require secrets as flags (visible in `ps`/shell history) — use stdin, env var, keychain/credential store, or `--password-file`.
- Dangerous ops: require `--force` or interactive confirmation; `--dry-run` shows what would happen.

## Output
- **stdout** = the result (data). **stderr** = logs, progress, warnings, errors, prompts. Piping stdout must give clean data.
- Detect TTY: if stdout is not a TTY → no color, no spinners, no interactive prompts, no paging; machine-friendly.
- `--json` (and/or `--format`) for structured data; stable field names; one object or JSON Lines for streams.
- Human output: concise, aligned columns for tables, most important info first; nothing printed on success when nothing is interesting (Unix quiet) — **but** state-changing commands should confirm what changed: "Created project `acme` (id 42)".
- Suggest the next command when there's an obvious one: "Run `tool deploy` to publish."
- Colors: semantic and sparse (red error, yellow warning, green success, dim secondary, bold for key values). Respect `NO_COLOR`, `FORCE_COLOR`, `--no-color`, `TERM=dumb`.
- Symbols (✓ ✗ → ●) with ASCII fallback on terminals/locales that can't render them; never emoji walls.
- Long output → page through `$PAGER` (`less -FIRX`) only when TTY and output exceeds screen.
- No ASCII-art banners, no "🎉 Success!!", no marketing in output.

## Progress & responsiveness
- Print something within ~100 ms for anything slow (spinner or "Connecting to api.example.com…").
- Known total → progress bar with count/%, rate, ETA. Unknown → spinner with current step text.
- Multi-step → step list that resolves (✓ Built · ⠋ Uploading 3/12).
- Progress goes to stderr and is cleared/replaced cleanly; final line states the result.
- In CI / non-TTY: periodic plain log lines instead of animations.
- Parallel work: show aggregate progress, not interleaved garbage.

## Errors
- Format: `error: <what happened>` + `<why/likely cause>` + `<how to fix>` (+ docs link). Example:
  `error: can't read config at ~/.config/tool/config.toml (permission denied)\n  fix: chmod 600 ~/.config/tool/config.toml`
- No stack traces by default; `--verbose`/`--debug` or `TOOL_DEBUG=1` shows them; write a log file path for bug reports.
- Group repeated errors; put the most important message last (closest to the prompt).
- Exit codes: 0 success, 1 general failure, 2 usage error; document others. **Never exit 0 on failure.**
- Unexpected crash → friendly message + where the log is + how to report (pre-filled issue URL).

## Interactivity
- Prompts only when stdin is a TTY; every prompt has a flag equivalent (`--yes`, `--name x`) so scripts never hang.
- Show defaults in prompts `[Y/n]`; Enter accepts default; Ctrl-C always aborts cleanly (restore cursor, terminal mode, temp files) with exit 130.
- Confirm destructive actions by default in TTY; `--force`/`-y` to skip.
- Password input hidden; allow paste.

## Configuration & state
- Precedence: flags > env vars > project config > user config > system config > defaults. Document it; `tool config list` shows effective values and their source.
- Locations by OS:
  - macOS/Linux: `$XDG_CONFIG_HOME/tool` (default `~/.config/tool`), cache `$XDG_CACHE_HOME`, data `$XDG_DATA_HOME`. (macOS `~/Library/Application Support` is acceptable for GUI-adjacent tools; be consistent.)
  - Windows: `%APPDATA%\tool` (config), `%LOCALAPPDATA%\tool` (cache/data).
- Env vars prefixed `TOOL_`; respect standard ones: `NO_COLOR`, `HTTP(S)_PROXY`, `NO_PROXY`, `EDITOR`/`VISUAL`, `PAGER`, `TMPDIR`, `HOME`.
- Don't write to the current directory unexpectedly; don't modify shell rc files without asking.

## Cross-platform correctness
- Paths: use the language's path APIs (`filepath`, `PathBuf`, `pathlib`, `path`); never concatenate with `/`; handle spaces, Unicode, long paths on Windows (`\\?\`), case-insensitive filesystems.
- Line endings: read both LF and CRLF; write native for user files, LF for machine formats.
- Windows terminals: enable VT processing for ANSI colors (Windows 10+ conhost / Windows Terminal); fallback to no color; UTF-8 output (`SetConsoleOutputCP(65001)` or runtime equivalent); PowerShell and cmd quoting differ — document both in examples where needed.
- Signals: handle SIGINT/SIGTERM (Unix) and Ctrl-C/Ctrl-Break (Windows); clean up child processes.
- Executable naming: `tool` / `tool.exe`; installers via Homebrew, winget/scoop, apt/rpm/AUR, or single static binary; `tool self-update` if not package-managed.
- Test on: macOS zsh, Linux bash, Windows Terminal + PowerShell, and a non-TTY pipe.

## Speed & etiquette
- Start in < 100 ms for simple commands (lazy-load heavy deps; avoid network on startup).
- Network calls: timeouts, retries with backoff, clear offline message.
- Update checks: at most daily, non-blocking, one stderr line, disable via env/config; never in non-TTY/CI.
- Telemetry: opt-in, or clearly disclosed with an easy opt-out; never collect args/paths without consent.
