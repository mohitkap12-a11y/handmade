#!/usr/bin/env python3
"""handmade ux_scan — heuristic UX & anti-slop lead finder.

Findings are LEADS, not verdicts: an agent or human must open each one and confirm.

Usage:
  python3 ux_scan.py [ROOT] [--json] [--diff [BASE]] [--fail-on P0|P1|P2|P3]
                     [--max-per-rule N] [--list-rules] [--config PATH]

Suppress a finding: put `handmade-ignore` (all rules) or `handmade-ignore: C5,W4`
in a comment on the same line or the line above.

Config (optional) `.handmaderc.json` at ROOT:
  {"disable": ["C11"], "exclude": ["Generated/", "legacy/"], "severity": {"M8": "P3"}}

Standard library only. Python 3.8+.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field, asdict
from typing import Callable, Dict, Iterable, List, Optional, Set, Tuple

VERSION = "1.0.0"
SEV_ORDER = {"P0": 0, "P1": 1, "P2": 2, "P3": 3}

EXCLUDE_DIRS = {
    "node_modules", ".git", ".build", "build", "dist", "out", "DerivedData", "Pods",
    "Carthage", "target", "vendor", ".next", ".nuxt", ".svelte-kit", ".astro", "coverage",
    "__pycache__", ".venv", "venv", ".tox", ".mypy_cache", ".gradle", "bin", "obj",
    ".handmade", ".turbo", ".cache", "SourcePackages",
}
MAX_FILE_BYTES = 600_000

SWIFT = {".swift"}
WEB_CODE = {".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".vue", ".svelte", ".astro"}
MARKUP = {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".astro", ".mdx"}
CSS = {".css", ".scss", ".sass", ".less"}
CSS_LIKE = CSS | {".vue", ".svelte", ".astro", ".html", ".htm", ".tsx", ".jsx"}
CLI_CODE = {".go", ".rs", ".py", ".ts", ".js", ".mjs", ".cjs"}
COPY_FILES = MARKUP | {".md"}
ALL_CODE = SWIFT | WEB_CODE | MARKUP | CSS | CLI_CODE | {".mjml", ".xaml", ".cs", ".kt"}


@dataclass
class Finding:
    rule: str
    severity: str
    surface: str
    file: str
    line: int
    message: str
    fix: str
    snippet: str = ""


@dataclass
class Rule:
    id: str
    severity: str
    surface: str
    exts: Set[str]
    message: str
    fix: str
    pattern: Optional[str] = None
    flags: int = 0
    # optional: file-level guard — only report if this regex is ABSENT in the file
    unless_in_file: Optional[str] = None
    # optional: only run when file text matches this
    only_if_file: Optional[str] = None
    # optional: skip the rule entirely if this regex appears anywhere in the repo's scanned files
    unless_in_repo: Optional[str] = None
    # optional: custom checker (text, path) -> list[(offset, snippet)]
    check: Optional[Callable[[str, str], List[Tuple[int, str]]]] = None
    compiled: Optional[re.Pattern] = field(default=None, repr=False)

    def run(self, text: str, path: str) -> List[Tuple[int, str]]:
        if self.only_if_file and not re.search(self.only_if_file, text):
            return []
        if self.unless_in_file and re.search(self.unless_in_file, text):
            return []
        if self.check:
            return self.check(text, path)
        if self.compiled is None:
            self.compiled = re.compile(self.pattern, self.flags)  # type: ignore[arg-type]
        return [(m.start(), m.group(0)) for m in self.compiled.finditer(text)]


# ---------- custom checks ----------

def _hex_to_rgb(h: str) -> Optional[Tuple[float, float, float]]:
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6:
        return None
    try:
        return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))  # type: ignore[return-value]
    except ValueError:
        return None


def _lum(rgb: Tuple[float, float, float]) -> float:
    def ch(c: float) -> float:
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(a: str, b: str) -> Optional[float]:
    ra, rb = _hex_to_rgb(a), _hex_to_rgb(b)
    if not ra or not rb:
        return None
    la, lb = _lum(ra), _lum(rb)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


BLOCK_RE = re.compile(r"\{([^{}]{0,2000})\}")
COLOR_RE = re.compile(r"(?<![-\w])color\s*:\s*(#[0-9a-fA-F]{3,6})\b")
BG_RE = re.compile(r"background(?:-color)?\s*:\s*(#[0-9a-fA-F]{3,6})\b")


def check_css_contrast(text: str, path: str) -> List[Tuple[int, str]]:
    out = []
    for m in BLOCK_RE.finditer(text):
        body = m.group(1)
        c, b = COLOR_RE.search(body), BG_RE.search(body)
        if c and b:
            r = contrast_ratio(c.group(1), b.group(1))
            if r is not None and r < 4.5:
                out.append((m.start(1) + c.start(), f"{c.group(1)} on {b.group(1)} = {r:.2f}:1"))
    return out


IMG_RE = re.compile(r"<img\b[^>]*>", re.S | re.I)


def check_img_alt(text: str, path: str) -> List[Tuple[int, str]]:
    return [(m.start(), m.group(0)[:80]) for m in IMG_RE.finditer(text) if not re.search(r"\balt\s*=", m.group(0))]


def check_img_dims(text: str, path: str) -> List[Tuple[int, str]]:
    out = []
    for m in IMG_RE.finditer(text):
        tag = m.group(0)
        if "{..." in tag.replace(" ", ""):
            continue
        if not (re.search(r"\bwidth\s*=", tag) and re.search(r"\bheight\s*=", tag)):
            out.append((m.start(), tag[:80]))
    return out


INPUT_RE = re.compile(r"<input\b[^>]*>", re.S)


def check_input_label(text: str, path: str) -> List[Tuple[int, str]]:
    out = []
    for m in INPUT_RE.finditer(text):
        tag = m.group(0)
        if re.search(r"type\s*=\s*[\"'](hidden|submit|button|reset|image)", tag, re.I):
            continue
        if re.search(r"aria-label(ledby)?\s*=|\bid\s*=|\{\s*\.\.\.", tag):
            continue
        # wrapped in <label> within 200 chars before?
        if re.search(r"<label\b(?:(?!</label>).){0,200}$", text[max(0, m.start() - 200):m.start()], re.S | re.I):
            continue
        out.append((m.start(), tag[:80]))
    return out


ICON_BTN_RE = re.compile(
    r"(label:\s*\{\s*Image\(systemName:[^)]*\)\s*\}|Button\s*\([^)\n]*\)\s*\{\s*Image\(systemName:[^)]*\)\s*\})")


def check_swift_icon_buttons(text: str, path: str) -> List[Tuple[int, str]]:
    out = []
    for m in ICON_BTN_RE.finditer(text):
        tail = text[m.end():m.end() + 300]
        if re.search(r"accessibilityLabel|\.help\(", tail):
            continue
        out.append((m.start(), m.group(0)[:80]))
    return out


def first_match(pattern: str, flags: int = 0) -> Callable[[str, str], List[Tuple[int, str]]]:
    rx = re.compile(pattern, flags)

    def _c(text: str, path: str) -> List[Tuple[int, str]]:
        m = rx.search(text)
        return [(m.start(), m.group(0)[:80])] if m else []
    return _c


SLOP_WORDS = (r"unlock(?:s|ing)? (?:the|your)|supercharge|unleash|seamless(?:ly)?|effortless(?:ly)?|"
              r"revolutioni[sz]e|elevate your|empower(?:s|ing)? (?:you|teams)|cutting[- ]edge|next[- ]gen(?:eration)?|"
              r"game[- ]changer|\bdelve\b|blazing[- ]fast|to the next level|in today'?s fast[- ]paced|"
              r"look no further|say goodbye to|world[- ]class|best[- ]in[- ]class|ai[- ]powered")
EMOJI = r"[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF]"

RULES: List[Rule] = [
    # ---------------- Swift / SwiftUI ----------------
    Rule("C3", "P0", "swift", SWIFT, "Error swallowed on a (likely) user action",
         "Catch the error, roll back optimistic state, show specific inline error with Retry.",
         pattern=r"try\?\s*await\s+(?!Task\.sleep)|catch\s*\{\s*\}"),
    Rule("C2", "P0", "swift", SWIFT, "Possible blocking I/O or wait on the main thread",
         "Move to async Task / background; update UI on @MainActor.",
         pattern=r"Data\(contentsOf:|String\(contentsOf:|DispatchQueue\.main\.sync|\.waitUntilExit\(\)|Thread\.sleep\(|\busleep\(",
         only_if_file=r":\s*View\b|some\s+View|@MainActor|ViewController\b"),
    Rule("C5", "P1", "swift", SWIFT, "Button starts a Task — verify pending state, disabled re-entry and error UI",
         "Disable while pending, inline ProgressView at the button, guard re-entry, surface errors.",
         pattern=r"Button\b[^{\n]*\{[ \t]*(?://[^\n]*)?\n?\s*Task\s*\{", unless_in_file=r"\.disabled\("),
    Rule("C1", "P0", "swift", SWIFT, "Destructive action with no undo or confirmation in this file",
         "Register with UndoManager (⌘Z) or use confirmationDialog for irreversible actions.",
         check=first_match(r"role:\s*\.destructive|\.onDelete\b|\.onDeleteCommand|\.swipeActions"),
         only_if_file=r"some\s+View",
         unless_in_file=r"registerUndo|undoManager|confirmationDialog"),
    Rule("C11", "P1", "swift", SWIFT, "onTapGesture used — should this be a Button (keyboard, a11y, pressed state)?",
         "Use Button with a plain style, or add accessibility traits + keyboard handling.",
         pattern=r"\.onTapGesture\b"),
    Rule("C12", "P1", "swift", SWIFT, "Icon-only button without accessibilityLabel or .help()",
         "Use Label(\"Delete\", systemImage:) or add .accessibilityLabel and .help().",
         check=check_swift_icon_buttons),
    Rule("M8", "P2", "swift", SWIFT, "Hard-coded color or font size",
         "Use semantic colors (Color.primary/.secondary, asset colors) and text styles (.body, .headline).",
         pattern=r"Color\.(?:white|black)\b|Color\(red:|\.font\(\.system\(size:"),
    Rule("M4", "P1", "swift", SWIFT, "Fixed width+height frame — clipping at other sizes/fonts",
         "Use min/ideal/max frames, windowResizability(.contentMinSize), or let content size itself.",
         pattern=r"\.frame\(width:\s*\d{3,}(?:\.\d+)?\s*,\s*height:\s*\d{3,}(?:\.\d+)?\s*\)"),
    Rule("M13", "P3", "swift", SWIFT, "High-frequency timer — idle CPU/battery cost",
         "Prefer event-driven updates; if polling, use ≥ 0.5–1 s with tolerance and pause when hidden.",
         pattern=r"Timer\.(?:publish\(every:|scheduledTimer\(withTimeInterval:)\s*0?\.\d+"),
    Rule("M14", "P1", "swift", SWIFT, "macOS/iOS 26 API used without an availability check in this file",
         "Wrap in `if #available(macOS 26, *)` / iOS 26 with a system-material fallback.",
         check=first_match(r"\.glassEffect|GlassEffectContainer|\.buttonStyle\(\.glass"),
         unless_in_file=r"available\((?:macOS|iOS)\s*26"),
    Rule("C14", "P2", "swift", SWIFT, "Alert used for a success message",
         "Show success inline or let the visible result be the confirmation; keep alerts for blocking issues.",
         pattern=r"\.alert\(\s*\"(?:Success|Saved|Done|Copied|Deleted)[^\"]*\""),
    Rule("F5", "P2", "i18n", SWIFT | WEB_CODE | MARKUP, "Hand-rolled plural / concatenated sentence",
         "Use String Catalog plurals / ICU MessageFormat / Intl.PluralRules.",
         pattern=r"(?:==|===)\s*1\s*\?\s*[\"'][^\"'\n]{0,30}[\"']\s*:\s*[\"'][^\"'\n]{0,30}s[\"']"),
    Rule("F5", "P2", "i18n", SWIFT | WEB_CODE, "Hard-coded date format / locale",
         "Use Date.FormatStyle / .formatted() / Intl.DateTimeFormat with the user's locale.",
         pattern=r"dateFormat\s*=\s*\"(?:MM/dd|dd/MM|yyyy-MM-dd HH)|toLocale(?:Date)?String\(\s*['\"]en-US['\"]"),

    # ---------------- Web / Electron / Tauri ----------------
    Rule("C3", "P0", "web", WEB_CODE | MARKUP, "Swallowed promise rejection / empty catch",
         "Surface the error to the user near the action; log details; roll back optimistic UI.",
         pattern=r"\.catch\(\s*\(\s*\w*\s*\)\s*=>\s*(?:\{\s*\}|null|undefined)\s*\)|catch\s*(?:\(\s*\w*\s*\))?\s*\{\s*\}"),
    Rule("W4", "P1", "web", MARKUP, "Clickable div/span — not keyboard or screen-reader accessible",
         "Use <button> for actions or <a href> for navigation.",
         pattern=r"<(?:div|span|li|td)\b[^>]*\bon[Cc]lick\s*="),
    Rule("W4", "P1", "web", MARKUP, "<img> without alt",
         "Add meaningful alt text, or alt=\"\" for decorative images.", check=check_img_alt),
    Rule("W3", "P2", "web", MARKUP, "<img> without width and height (layout shift)",
         "Set width/height (or aspect-ratio) to reserve space; use modern formats and lazy-loading below the fold.",
         check=check_img_dims),
    Rule("W5", "P1", "web", MARKUP, "<input> without an associated label",
         "Add a visible <label for> (or aria-label if a visible label is truly impossible).",
         check=check_input_label),
    Rule("W5", "P0", "web", WEB_CODE | MARKUP, "Paste blocked in an input",
         "Never block paste (passwords, OTP codes, emails).",
         pattern=r"onPaste\s*=\s*\{[^}]{0,80}preventDefault|onpaste\s*=\s*[\"']return false"),
    Rule("C4", "P0", "web", WEB_CODE | MARKUP, "Async click handler in a file with no disabled/pending state",
         "Disable the trigger while pending, show inline spinner, make the request idempotent.",
         pattern=r"onClick\s*=\s*\{\s*async\b", unless_in_file=r"\bdisabled\b|aria-busy|isPending|isSubmitting|pending"),
    Rule("C1", "P1", "web", WEB_CODE | MARKUP, "Browser alert()/confirm() used",
         "Use an in-app confirmation (verb buttons) or, better, perform + Undo toast. Native dialog in Electron.",
         pattern=r"(?<![\w.$])(?:window\.)?(?:alert|confirm)\(\s*[`'\"]"),
    Rule("C12", "P1", "web", CSS_LIKE, "Focus outline removed with no :focus-visible replacement in file",
         "Provide a visible :focus-visible style (2px ring with ≥3:1 contrast).",
         pattern=r"outline\s*:\s*(?:none|0)\b|\boutline-none\b",
         unless_in_file=r"focus-visible|focus(?:-within)?:(?:ring|shadow|border|outline-|bg-|text-)|data-\[highlighted\]|:focus[^{]*\{[^}]*(?:box-shadow|border)"),
    Rule("C12", "P1", "web", CSS_LIKE, "Text/background contrast below 4.5:1",
         "Darken/lighten text or background until ≥ 4.5:1 (3:1 for large text).", check=check_css_contrast),
    Rule("W1", "P1", "web", {".html", ".htm", ".tsx", ".jsx", ".astro", ".vue", ".svelte"},
         "Zoom disabled in viewport meta", "Remove user-scalable=no / maximum-scale=1.",
         pattern=r"user-scalable\s*=\s*no|maximum-scale\s*=\s*1(?:\.0)?\b"),
    Rule("W6", "P2", "web", MARKUP, "Link used as a button (href=\"#\" / javascript:)",
         "Use <button> for actions; <a href> only for navigation.",
         pattern=r"<a\b[^>]*href\s*=\s*[\"'](?:#|javascript:[^\"']*)[\"']"),
    Rule("W1", "P2", "web", CSS_LIKE, "Large fixed width — horizontal scroll on mobile",
         "Use max-width with fluid width; test at 320 px.",
         pattern=r"(?<![-\w])(?:min-)?width\s*:\s*[1-9]\d{3}px"),
    Rule("E2", "P2", "electron", WEB_CODE, "BrowserWindow without show:false (white flash on open)",
         "Create with show:false + backgroundColor, show on 'ready-to-show'.",
         check=first_match(r"new\s+BrowserWindow\s*\("), unless_in_file=r"show\s*:\s*false"),
    Rule("E5", "P1", "electron", WEB_CODE, "Synchronous fs/child_process call in Electron main process",
         "Use async APIs; never block the main process (beachball).",
         pattern=r"\b(?:fs\.\w+Sync|execSync|spawnSync)\(", only_if_file=r"ipcMain|BrowserWindow|app\.whenReady"),
    Rule("E1", "P1", "electron", WEB_CODE, "Electron app with no application menu (⌘C/⌘V/⌘Q break)",
         "Build a Menu with roles (appMenu, editMenu, viewMenu, windowMenu) and setApplicationMenu.",
         check=first_match(r"app\.whenReady|app\.on\(\s*['\"]ready"), only_if_file=r"BrowserWindow",
         unless_in_file=r"setApplicationMenu|Menu\.buildFromTemplate"),
    Rule("EM4", "P1", "email", MARKUP | {".mjml", ".ts", ".js", ".py", ".go", ".rb"}, "no-reply sender address",
         "Use a monitored reply-to so people can answer.", pattern=r"no-?reply@[\w.-]+", flags=re.I),

    # ---------------- Anti-slop (copy & visuals) ----------------
    Rule("C15", "P2", "slop", COPY_FILES | SWIFT, "Generic AI-slop phrase",
         "Replace with a specific capability + concrete detail (see core/anti-slop.md).",
         pattern=SLOP_WORDS, flags=re.I),
    Rule("C15", "P2", "slop", MARKUP | {".vue"}, "Emoji used in UI text / as an icon",
         "Use a proper icon (SF Symbol / icon set) or plain text; no decorative emoji in UI.",
         pattern=r">[^<\n{]*" + EMOJI),
    Rule("C15", "P2", "slop", SWIFT, "Emoji used in UI text / as an icon",
         "Use an SF Symbol (Label/Image(systemName:)) or plain text; no decorative emoji in UI.",
         pattern=r"(?:Text|Label|Button|navigationTitle)\(\s*\"[^\"\n]*" + EMOJI),
    Rule("C15", "P2", "slop", CSS_LIKE | WEB_CODE, "Default purple/pink gradient or gradient text",
         "Pick the palette from DESIGN.md; one accent; avoid gradient text.",
         pattern=r"from-(?:purple|violet|fuchsia|pink|indigo)-\d{3}|bg-clip-text\s+text-transparent|"
                 r"linear-gradient\([^)]*(?:purple|violet|#8b5cf6|#a855f7|#7c3aed|#ec4899|#6366f1)"),
    Rule("W10", "P0", "slop", COPY_FILES | WEB_CODE, "Social-proof number — verify it is real and current",
         "Remove unless verifiable; never fabricate users, teams, ratings or logos.",
         pattern=r"(?:trusted by|loved by|used by|join(?:ed)?(?: over)?)\s+[\d.,]+\s*(?:k|m|,000)?\+?\s*"
                 r"(?:teams|users|developers|companies|customers|people|creators)", flags=re.I),
    Rule("C15", "P2", "slop", COPY_FILES | SWIFT | WEB_CODE, "Placeholder content (lorem/John Doe/Acme)",
         "Use realistic, product-specific sample content.",
         pattern=r"lorem ipsum|\bJohn Doe\b|\bJane Doe\b|\bAcme (?:Inc|Corp|Co)\b|example@example\.com", flags=re.I),

    # ---------------- CLI / TUI ----------------
    Rule("T1", "P0", "cli", {".go"}, "Exit 0 on an error path", "Exit non-zero (1, or 2 for usage errors).",
         pattern=r"err\s*!=\s*nil\s*\{[^}]{0,200}os\.Exit\(0\)"),
    Rule("T1", "P0", "cli", {".py"}, "Exit 0 inside an except block", "Exit non-zero on failure.",
         pattern=r"except[^\n]*:[^\n]*\n(?:[^\n]*\n){0,4}?[^\n]*sys\.exit\(0\)"),
    Rule("T1", "P0", "cli", {".js", ".ts", ".mjs", ".cjs"}, "process.exit(0) inside a catch",
         "Exit non-zero on failure (process.exitCode = 1).",
         pattern=r"catch\s*(?:\([^)]*\))?\s*\{[^}]{0,200}process\.exit\(0\)"),
    Rule("T4", "P1", "cli", CLI_CODE, "Error message printed to stdout",
         "Print errors to stderr (fmt.Fprintln(os.Stderr…), eprintln!, console.error, print(file=sys.stderr)).",
         pattern=r"(?:fmt\.Print(?:ln|f)?|println!|console\.log|print)\(\s*f?[\"'`](?:error|Error|ERROR|failed|Failed|FAILED)\b(?![^\n]*(?:stderr|Stderr|STDERR))"),
    Rule("T2", "P0", "cli", CLI_CODE, "Secret accepted as a command-line flag",
         "Read secrets from stdin, env var, keychain/credential store, or --password-file.",
         pattern=r"[\"']--?(?:password|passwd|token|secret|api[-_]?key)[\"']|flag\.String\(\s*\"(?:password|token|secret|api-?key)\""),
    Rule("T9", "P2", "cli", CLI_CODE, "Raw ANSI escape codes — gate on TTY + NO_COLOR",
         "Use a color library that honours NO_COLOR, or check isatty + NO_COLOR before emitting.",
         pattern=r"\\x1b\[|\\033\[|\\u001b\[|\\e\[", unless_in_file=r"NO_COLOR|isatty|IsTerminal|is_terminal|isTTY",
         unless_in_repo=r"NO_COLOR|isatty\(|IsTerminal\(|is_terminal\(|isTTY"),
    Rule("T11", "P2", "cli", {".go", ".py", ".js", ".ts", ".rs"}, "Path built by string concatenation",
         "Use filepath.Join / pathlib / path.join / PathBuf for Windows-safe paths.",
         pattern=r"(?i)\b\w*(?:home|dir|path|folder|cfg|config)\w*\s*\+\s*[\"'][/\\\\]"),
    Rule("TU1", "P0", "tui", {".rs"}, "Raw mode enabled but never disabled in this file",
         "Restore terminal on every exit path (disable_raw_mode, LeaveAlternateScreen, panic hook / ratatui::restore).",
         check=first_match(r"enable_raw_mode\(\)"), unless_in_file=r"disable_raw_mode|ratatui::restore|ratatui::init"),
    Rule("TU1", "P0", "tui", {".py"}, "curses used without curses.wrapper",
         "Use curses.wrapper(main) so the terminal is restored on exceptions.",
         check=first_match(r"curses\.initscr\(\)"), unless_in_file=r"curses\.wrapper"),
    Rule("TU1", "P1", "tui", {".go"}, "Bubble Tea program error ignored",
         "Check the error from p.Run(), print to stderr, exit non-zero.",
         pattern=r"^\s*(?:_\s*,\s*_\s*=\s*)?\w+\.Run\(\)\s*$", flags=re.M, only_if_file=r"tea\.NewProgram"),
]

# Repo-level checks: (id, sev, surface, message, fix, trigger_regex, exts, absent_regex)
REPO_CHECKS = [
    ("MB1", "P0", "swift", "MenuBarExtra app with no Quit action anywhere",
     "Add a Quit button (⌘Q → NSApp.terminate(nil)) inside the menu/popover.",
     r"MenuBarExtra", SWIFT, r"terminate\(|Button\(\s*\"Quit"),
    ("M5", "P1", "swift", "macOS app with no Settings scene",
     "Add a `Settings { … }` scene so ⌘, works (skip if the app truly has no preferences).",
     r"@main\s+struct\s+\w+\s*:\s*App\b", SWIFT, r"\bSettings\s*\{|SettingsLink|openSettings|SettingsWindow|SettingsPane|PreferencesWindow|showSettings"),
    ("T5", "P2", "cli", "CLI shows progress/spinners but never checks for a TTY",
     "Disable spinners/progress and color when stdout/stderr is not a TTY or CI is set.",
     r"\b(?:ora|indicatif|tqdm|yaspin|cli-progress|progressbar|spinner|rich\.progress)\b", CLI_CODE,
     r"isatty|IsTerminal|is_terminal|isTTY|stdout\.isatty|term\.IsTerminal|IsInteractive"),
]

SURFACE_SIGNALS = {
    "swift": (SWIFT, r"import\s+(?:SwiftUI|AppKit|UIKit)"),
    "web": (WEB_CODE | MARKUP | CSS, r"."),
    "electron": (WEB_CODE | {".json"}, r"[\"']electron[\"']|from\s+[\"']electron[\"']|require\([\"']electron[\"']\)"),
    "cli": (CLI_CODE | {".toml", ".mod", ".json"},
            r"spf13/cobra|urfave/cli|alecthomas/kong|\bclap\b|import\s+click|import\s+typer|argparse|"
            r"[\"']commander[\"']|\byargs\b|@oclif|bubbletea|ratatui|crossterm|from\s+textual|[\"']ink[\"']|fire\.Fire"),
}


@dataclass
class Ctx:
    root: str
    files: List[str]
    texts: Dict[str, str]
    surfaces: Set[str]


def load_config(root: str, path: Optional[str]) -> dict:
    cfg_path = path or os.path.join(root, ".handmaderc.json")
    if os.path.isfile(cfg_path):
        try:
            with open(cfg_path, encoding="utf-8") as f:
                return json.load(f)
        except (OSError, json.JSONDecodeError) as e:
            print(f"warning: ignoring invalid config {cfg_path}: {e}", file=sys.stderr)
    return {}


TEST_DIR_RE = re.compile(r"^(?:tests?|__tests__|testdata|spec|specs|e2e|cypress|playwright|fixtures?)$|Tests$|UITests$", re.I)
TEST_FILE_RE = re.compile(r"_test\.go$|\.(?:test|spec|stories)\.[cm]?[jt]sx?$|Tests?\.swift$|^test_.*\.py$|_test\.py$")


def walk(root: str, extra_excludes: Iterable[str], include_tests: bool = False) -> List[str]:
    extra = [e.strip("/") for e in extra_excludes]
    out = []
    for dirpath, dirnames, filenames in os.walk(root):
        rel_dir = os.path.relpath(dirpath, root)
        dirnames[:] = [d for d in dirnames if d not in EXCLUDE_DIRS and not d.startswith(".")
                       and (include_tests or not TEST_DIR_RE.search(d))]
        if any(rel_dir == e or rel_dir.startswith(e + os.sep) for e in extra):
            dirnames[:] = []
            continue
        for fn in filenames:
            ext = os.path.splitext(fn)[1].lower()
            if ext in ALL_CODE or fn in ("package.json", "go.mod", "Cargo.toml", "pyproject.toml"):
                p = os.path.join(dirpath, fn)
                rel = os.path.relpath(p, root)
                if any(rel.startswith(e + os.sep) or rel == e for e in extra):
                    continue
                if fn.endswith((".min.js", ".min.css")) or ".generated." in fn:
                    continue
                if not include_tests and TEST_FILE_RE.search(fn):
                    continue
                out.append(p)
    return out


def read(p: str) -> str:
    try:
        if os.path.getsize(p) > MAX_FILE_BYTES:
            return ""
        with open(p, encoding="utf-8", errors="replace") as f:
            return f.read()
    except OSError:
        return ""


def detect_surfaces(files: List[str], texts: Dict[str, str]) -> Set[str]:
    found: Set[str] = set()
    for name, (exts, rx) in SURFACE_SIGNALS.items():
        r = re.compile(rx)
        for p in files:
            if os.path.splitext(p)[1].lower() in exts or os.path.basename(p) in ("package.json", "go.mod", "Cargo.toml", "pyproject.toml"):
                if r.search(texts[p]):
                    found.add(name)
                    break
    found |= {"slop", "i18n", "email"}
    if "swift" in found:
        found.add("i18n")
    if "cli" in found:
        found.add("tui")
    return found


def line_of(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


IGNORE_RE = re.compile(r"handmade-ignore(?::\s*([A-Z0-9_,\s]+))?")


def ignored(lines: List[str], ln: int, rule_id: str) -> bool:
    for idx in (ln - 1, ln - 2):
        if 0 <= idx < len(lines):
            m = IGNORE_RE.search(lines[idx])
            if m:
                ids = m.group(1)
                if not ids:
                    return True
                if rule_id in {i.strip() for i in ids.split(",")}:
                    return True
    return False


def git_changed_lines(root: str, base: Optional[str]) -> Dict[str, Set[int]]:
    """Map relpath -> changed line numbers (new side). Includes unstaged, staged and untracked."""
    changed: Dict[str, Set[int]] = {}

    def run(args: List[str]) -> str:
        try:
            return subprocess.run(["git", "-C", root] + args, capture_output=True, text=True, check=True).stdout
        except (OSError, subprocess.CalledProcessError) as e:
            raise SystemExit(f"error: git failed ({' '.join(args)}): {getattr(e, 'stderr', e)}".strip())

    def parse(diff: str) -> None:
        cur = None
        for line in diff.splitlines():
            if line.startswith("+++ "):
                path = line[4:]
                cur = None if path == "/dev/null" else path[2:] if path.startswith("b/") else path
                if cur:
                    changed.setdefault(cur, set())
            elif line.startswith("@@") and cur:
                m = re.search(r"\+(\d+)(?:,(\d+))?", line)
                if m:
                    start, count = int(m.group(1)), int(m.group(2) or 1)
                    changed[cur].update(range(start, start + count))

    if base:
        parse(run(["diff", "-U0", "--no-color", base]))
    parse(run(["diff", "-U0", "--no-color"]))
    parse(run(["diff", "-U0", "--no-color", "--cached"]))
    for path in run(["ls-files", "--others", "--exclude-standard"]).splitlines():
        full = os.path.join(root, path)
        n = read(full).count("\n") + 1 if os.path.isfile(full) else 0
        changed[path] = set(range(1, n + 1))
    return changed


def scan(root: str, cfg: dict, diff_base: Optional[str], use_diff: bool, max_per_rule: int,
         include_tests: bool = False) -> Tuple[List[Finding], Ctx]:
    files = walk(root, cfg.get("exclude", []), include_tests)
    texts = {p: read(p) for p in files}
    surfaces = detect_surfaces(files, texts)
    ctx = Ctx(root, files, texts, surfaces)
    disabled = set(cfg.get("disable", []))
    sev_override = cfg.get("severity", {})
    changed = git_changed_lines(root, diff_base) if use_diff else None

    findings: List[Finding] = []
    per_rule: Dict[Tuple[str, str], int] = {}

    seen: Set[Tuple[str, str, int, str]] = set()

    def add(f: Finding) -> None:
        dedupe = (f.rule, f.file, f.line, f.message)
        if dedupe in seen:
            return
        seen.add(dedupe)
        key = (f.rule, f.message)
        if per_rule.get(key, 0) >= max_per_rule:
            return
        per_rule[key] = per_rule.get(key, 0) + 1
        findings.append(f)

    repo_blob = "\n".join(texts.values())
    repo_skip = {r.id + r.message for r in RULES if r.unless_in_repo and re.search(r.unless_in_repo, repo_blob)}

    for p in files:
        text = texts[p]
        if not text:
            continue
        rel = os.path.relpath(p, root)
        ext = os.path.splitext(p)[1].lower()
        if changed is not None and rel not in changed:
            continue
        lines = text.splitlines()
        for r in RULES:
            if r.id in disabled or ext not in r.exts:
                continue
            if r.surface not in surfaces or (r.id + r.message) in repo_skip:
                continue
            for off, snip in r.run(text, p):
                ln = line_of(text, off)
                if changed is not None and ln not in changed[rel]:
                    continue
                if ignored(lines, ln, r.id):
                    continue
                add(Finding(r.id, sev_override.get(r.id, r.severity), r.surface, rel, ln, r.message, r.fix,
                            " ".join(snip.split())[:100]))

    for rid, sev, surface, msg, fix, trig, exts, absent in REPO_CHECKS:
        if rid in disabled or surface not in surfaces:
            continue
        rel_files = [p for p in files if os.path.splitext(p)[1].lower() in exts]
        if any(re.search(absent, texts[p]) for p in rel_files):
            continue
        for p in rel_files:
            m = re.search(trig, texts[p])
            if m:
                rel = os.path.relpath(p, root)
                if changed is not None and rel not in changed:
                    break
                ln = line_of(texts[p], m.start())
                if not ignored(texts[p].splitlines(), ln, rid):
                    add(Finding(rid, sev_override.get(rid, sev), surface, rel, ln, msg, fix, m.group(0)[:100]))
                break

    findings.sort(key=lambda f: (SEV_ORDER.get(f.severity, 9), f.file, f.line))
    return findings, ctx


def print_text(findings: List[Finding], ctx: Ctx, max_per_rule: int) -> None:
    out = sys.stdout
    out.write(f"handmade ux_scan {VERSION} — {ctx.root}\n")
    out.write(f"Surfaces: {', '.join(sorted(s for s in ctx.surfaces if s not in ('slop', 'i18n', 'email')) or 'none detected')}"
              f" · files scanned: {len(ctx.files)}\n")
    if not findings:
        out.write("\nNo leads found. Still walk references/review-checklist.md — most UX issues aren't grep-able.\n")
        return
    counts: Dict[str, int] = {}
    for f in findings:
        counts[f.severity] = counts.get(f.severity, 0) + 1
    out.write("Leads: " + " · ".join(f"{k} {counts[k]}" for k in sorted(counts, key=lambda s: SEV_ORDER[s])) + "\n")
    cur = None
    for f in findings:
        if f.severity != cur:
            cur = f.severity
            out.write(f"\n== {cur} ==\n")
        out.write(f"[{f.rule}] {f.file}:{f.line} — {f.message}\n      fix: {f.fix}\n")
        if f.snippet:
            out.write(f"      code: {f.snippet}\n")
    out.write(f"\nLeads only (max {max_per_rule} per rule). Confirm each, then walk references/review-checklist.md.\n"
              "Suppress a confirmed false positive with a `handmade-ignore: <ID>` comment.\n")


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(prog="ux_scan", description="handmade UX & anti-slop lead finder")
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--diff", nargs="?", const="__WORKTREE__", default=None, metavar="BASE",
                    help="only changed lines (vs BASE if given, plus uncommitted & untracked)")
    ap.add_argument("--fail-on", choices=list(SEV_ORDER), help="exit 1 if any finding at or above this severity")
    ap.add_argument("--max-per-rule", type=int, default=25)
    ap.add_argument("--config", help="path to .handmaderc.json")
    ap.add_argument("--include-tests", action="store_true", help="also scan test files/directories")
    ap.add_argument("--list-rules", action="store_true")
    ap.add_argument("--version", action="version", version=f"ux_scan {VERSION}")
    a = ap.parse_args(argv)

    if a.list_rules:
        seen = set()
        for r in RULES:
            k = (r.id, r.message)
            if k not in seen:
                seen.add(k)
                print(f"{r.id:5} {r.severity}  {r.surface:9} {r.message}")
        for rid, sev, surface, msg, *_ in REPO_CHECKS:
            print(f"{rid:5} {sev}  {surface:9} {msg} (repo-level)")
        return 0

    root = os.path.abspath(a.root)
    if not os.path.isdir(root):
        print(f"error: {a.root} is not a directory", file=sys.stderr)
        return 2
    cfg = load_config(root, a.config)
    use_diff = a.diff is not None
    base = None if a.diff in (None, "__WORKTREE__") else a.diff
    findings, ctx = scan(root, cfg, base, use_diff, a.max_per_rule, a.include_tests)

    if a.json:
        json.dump({"version": VERSION, "root": root, "surfaces": sorted(ctx.surfaces),
                   "files_scanned": len(ctx.files), "diff": use_diff,
                   "findings": [asdict(f) for f in findings]}, sys.stdout, indent=2, ensure_ascii=False)
        sys.stdout.write("\n")
    else:
        print_text(findings, ctx, a.max_per_rule)

    if a.fail_on:
        limit = SEV_ORDER[a.fail_on]
        if any(SEV_ORDER.get(f.severity, 9) <= limit for f in findings):
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
