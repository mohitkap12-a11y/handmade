#!/usr/bin/env python3
"""handmade ux_scan — heuristic UX & anti-slop lead finder.

Findings are LEADS, not verdicts: an agent or human must open each one and confirm.

Usage:
  python3 ux_scan.py [ROOT] [--json | --sarif | --github] [--diff [BASE]]
                     [--fail-on P0|P1|P2|P3] [--max-per-rule N] [--unused-ignores]
                     [--list-rules] [--config PATH]

Suppress a finding: put `handmade-ignore` (all rules) or `handmade-ignore: C5,W4 -- why`
in a comment on the same line or the line above.

Config (optional) `.handmaderc.json` at ROOT:
  {"disable": ["C11"], "exclude": ["Generated/", "legacy/"], "severity": {"M8": "P3"},
   "keep": {"A1": "brand colours since 1974"}, "words": ["leverage"]}
`keep` accepts an AI-look tell on purpose; the scan reports it with its reason.

Standard library only. Python 3.8+.
"""
from __future__ import annotations

import argparse
import colorsys
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field, asdict
from html.parser import HTMLParser
from typing import Callable, Dict, Iterable, List, Optional, Set, Tuple

VERSION = "2.0.0"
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


# ---------- the AI look (core/ai-tells.md) ----------
# One tell is a question, so each is P3. Three or more on one page is A0, a P2 finding.

TELLS: Dict[str, Tuple[str, str, str]] = {
    "A0": ("P2", "Several AI-look tells on one page", "Decide a direction first (design/direction.md), then fix the deepest tell, not the colour."),
    "A1": ("P3", "Cream ground with a serif display face or a clay accent", "Fine if the brand owns it. Otherwise take the ground from the product's own world."),
    "A2": ("P3", "Coloured glow or radial halo", "Fine for real light. Otherwise build depth from surfaces and drop the glow."),
    "A3": ("P3", "Small label above a heading", "Fine if readers navigate by it. Otherwise delete it, or put what it says in the heading."),
    "A4": ("P3", "One word of a headline set apart", "Fine for a title or a foreign word. Otherwise reword the line so the stress falls there."),
    "A5": ("P3", "Coloured stripe down one side of a rounded box", "Fine for quotes and diffs. Otherwise use a tint, a full border, or an icon with a word."),
    "A6": ("P3", "Card inside a card", "Fine in an editor or preview. Otherwise group with space, a heading or one divider."),
    "A7": ("P3", "Three or more equal cards, each icon, heading, line", "Fine for things that really are equal. Otherwise give the strongest one the space."),
    "A8": ("P3", "Numbered markers (01, 02, 03) as decoration", "Fine for steps done in order. Otherwise drop the numbers."),
    "A9": ("P3", "Facts strung together with middle dots, or arrows glued to links", "Write a sentence or a list. Links name where they go."),
    "A10": ("P3", "Pulsing or pinging dot", "Fine when the state is live and has a word beside it. Otherwise use text."),
    "A11": ("P3", "Monospace used as a costume", "Keep mono for code, commands and measured columns."),
    "A12": ("P3", "Hairline border plus a wide soft shadow on one card", "Fine for one floating layer. Otherwise choose a border or a shadow."),
    "A13": ("P3", "Strip of big figures with tiny labels", "Fine when readers compare them. Otherwise put each number in the sentence it proves."),
    "A14": ("P3", "A typeface most generated pages use", "Fine if it was chosen for a reason. Write the reason in DESIGN.md, or look further."),
    "A15": ("P3", "Grid lines, stripes, dots, grain or blurred blobs behind content", "Fine on a real canvas, map or blueprint. Otherwise leave the ground plain."),
    "A16": ("P3", "Marquee, ticker or typing cursor", "Fine for a real ticker or terminal. Otherwise show the items still."),
    "A17": ("P2", "Content hidden until a script reveals it on scroll", "Visible by default. Animate one thing, and only when scripting and motion are allowed."),
    "A18": ("P2", "Drawn window buttons around something that may not be a real screen", "Show a real capture, or say plainly that it is an illustration."),
    "A19": ("P3", "Hard offset shadow", "Fine in a system that is brutalist all the way. Otherwise drop it."),
    "A20": ("P3", "Generated copy cadence", "State the positive fact once, at the length it needs (core/copywriting.md)."),
    "A21": ("P3", "Default page skeleton, with nothing made on it", "Fine for docs, plain documents and work screens. Otherwise make one thing that carries the first screen (design/making.md)."),
}
CLUSTER_AT = 3

DEFAULT_FACES = {"inter", "geist", "geist sans", "space grotesk", "fraunces", "instrument serif", "playfair display",
                 "plus jakarta sans", "poppins", "dm sans", "manrope", "outfit", "sora", "newsreader"}
SERIF_FACES = {"fraunces", "instrument serif", "playfair display", "newsreader", "cormorant garamond", "cormorant",
               "lora", "georgia", "ui-serif", "tiempos", "recoleta", "dm serif display", "eb garamond", "libre baskerville",
               "source serif 4", "source serif pro", "merriweather", "times new roman"}
FLOATING = re.compile(r"menu|popover|dialog|modal|dropdown|tooltip|toast|sheet|drawer|snackbar|floating|overlay|palette", re.I)
CODE_SEL = re.compile(r"code|pre\b|kbd|samp|term|cmd|command|console|mono|num|data|tabular|editor|diff|hash|log|shell|prompt|snippet|"
                      r"highlight|hljs|token|output|:root|^html|figure|time|version", re.I)


@dataclass
class CssRule:
    selector: str
    body: str
    offset: int
    props: Dict[str, str]


@dataclass
class Node:
    tag: str
    attrs: Dict[str, str]
    offset: int
    parent: Optional["Node"] = None
    kids: List["Node"] = field(default_factory=list)
    text: str = ""          # direct text
    end: int = 0

    @property
    def cls(self) -> str:
        return self.attrs.get("class") or self.attrs.get("classname") or ""

    def full_text(self) -> str:
        return " ".join(([self.text] if self.text.strip() else []) + [k.full_text() for k in self.kids]).strip()


CSS_COMMENT = re.compile(r"/\*.*?\*/", re.S)
CSS_RULE = re.compile(r"([^{};]+)\{([^{}]*)\}")
DECL = re.compile(r"([\w-]+)\s*:\s*((?:[^;()\"']|\([^()]*(?:\([^()]*\)[^()]*)*\)|\"[^\"]*\"|'[^']*')+)")


def parse_css(css: str, base: int = 0) -> List[CssRule]:
    css = CSS_COMMENT.sub(lambda m: " " * len(m.group(0)), css)
    out = []
    for m in CSS_RULE.finditer(css):
        lead = len(m.group(1)) - len(m.group(1).lstrip())
        sel = " ".join(m.group(1).split())
        out.append(CssRule(sel, m.group(2), base + m.start(1) + lead,
                           {d.group(1).lower(): d.group(2).strip() for d in DECL.finditer(m.group(2))}))
    return out


VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
INLINE_ONLY = {"script", "style", "template", "noscript", "code", "pre", "svg", "textarea"}


class _Tree(HTMLParser):
    def __init__(self, src: str) -> None:
        super().__init__(convert_charrefs=True)
        self.root = Node("#root", {}, 0)
        self.cur = self.root
        self.starts = [0]
        for i, c in enumerate(src):
            if c == "\n":
                self.starts.append(i + 1)

    def _off(self) -> int:
        ln, col = self.getpos()
        return self.starts[ln - 1] + col

    def handle_starttag(self, tag: str, attrs: list) -> None:
        n = Node(tag, {k.lower(): (v or "") for k, v in attrs}, self._off(), self.cur)
        self.cur.kids.append(n)
        if tag not in VOID:
            self.cur = n

    def handle_startendtag(self, tag: str, attrs: list) -> None:
        self.cur.kids.append(Node(tag, {k.lower(): (v or "") for k, v in attrs}, self._off(), self.cur))

    def handle_endtag(self, tag: str) -> None:
        n: Optional[Node] = self.cur
        while n and n.tag != tag:
            n = n.parent
        if n and n.parent:
            n.end = self._off()
            self.cur = n.parent

    def handle_data(self, data: str) -> None:
        self.cur.text += data


def parse_html(src: str) -> Node:
    t = _Tree(src)
    try:
        t.feed(src)
        t.close()
    except Exception:  # malformed or templated markup: use what was read so far
        pass
    return t.root


def nodes(n: Node) -> Iterable[Node]:
    for k in n.kids:
        yield k
        if k.tag not in INLINE_ONLY:
            yield from nodes(k)


def _rgb(v: str, seen: Dict[str, str], depth: int = 0) -> Optional[Tuple[float, float, float, float]]:
    """Resolve a CSS colour to r, g, b, a in 0..1. Follows var() through the page's own properties."""
    v = v.strip().lower()
    m = re.match(r"var\(\s*(--[\w-]+)\s*(?:,\s*(.+))?\)$", v)
    if m and depth < 5:
        return _rgb(seen.get(m.group(1), m.group(2) or ""), seen, depth + 1)
    m = re.match(r"#([0-9a-f]{3,8})$", v)
    if m:
        h = m.group(1)
        if len(h) in (3, 4):
            h = "".join(c * 2 for c in h)
        if len(h) not in (6, 8):
            return None
        p = [int(h[i:i + 2], 16) / 255 for i in range(0, len(h), 2)]
        return p[0], p[1], p[2], p[3] if len(p) == 4 else 1.0
    m = re.match(r"(rgb|hsl|oklch)a?\((.+)\)$", v)
    if m:
        raw = re.split(r"[\s,/]+", m.group(2).replace("deg", "").strip())
        try:
            n = [float(x.rstrip("%")) / (100 if x.endswith("%") else 1) for x in raw[:4]]
        except ValueError:
            return None
        if len(n) < 3:
            return None
        a = n[3] if len(n) > 3 else 1.0
        if m.group(1) == "rgb":
            r, g, b = (x if raw[i].endswith("%") else x / 255 for i, x in enumerate(n[:3]))
            return r, g, b, a
        if m.group(1) == "hsl":
            r, g, b = colorsys.hls_to_rgb((n[0] % 360) / 360, min(n[2], 1), min(n[1], 1))
            return r, g, b, a
        import math
        L, C, H = n[0], n[1], math.radians(n[2])
        A, B = C * math.cos(H), C * math.sin(H)
        l3, m3, s3 = (L + .3963 * A + .2158 * B) ** 3, (L - .1056 * A - .0639 * B) ** 3, (L - .0895 * A - 1.2915 * B) ** 3
        lin = (4.0767 * l3 - 3.3077 * m3 + .2310 * s3, -1.2685 * l3 + 2.6098 * m3 - .3413 * s3, -.0042 * l3 - .7034 * m3 + 1.7076 * s3)
        r, g, b = (min(1, max(0, 12.92 * c if c <= .0031 else 1.055 * max(c, 0) ** (1 / 2.4) - .055)) for c in lin)
        return r, g, b, a
    return None


def _chromatic(c: Optional[Tuple[float, float, float, float]]) -> bool:
    return bool(c) and max(c[:3]) - min(c[:3]) > 0.18 and c[3] > 0.05  # type: ignore[index]


def _cream(c: Optional[Tuple[float, float, float, float]]) -> bool:
    if not c or c[3] < 1:
        return False
    r, g, b = c[:3]
    return r >= g > b and 0.03 <= r - b <= 0.17 and g - b >= 0.012 and min(r, g) > 0.87


def _clay(c: Optional[Tuple[float, float, float, float]]) -> bool:
    if not c:
        return False
    h, l, s = colorsys.rgb_to_hls(*c[:3])
    return 8 <= h * 360 <= 32 and 0.28 <= l <= 0.66 and s >= 0.35


COLOR_TOKEN = re.compile(r"#[0-9a-fA-F]{3,8}\b|(?:rgb|hsl|oklch)a?\([^()]*\)|var\(--[\w-]+\)")


def _px(v: str) -> Optional[float]:
    m = re.match(r"(-?[\d.]+)(px|rem|em)?$", v.strip())
    if not m:
        return None
    n = float(m.group(1))
    return n * 16 if m.group(2) in ("rem", "em") else n


def _families(v: str, seen: Dict[str, str]) -> List[str]:
    m = re.search(r"var\(\s*(--[\w-]+)", v)
    if m:
        v = seen.get(m.group(1), v)
    return [f.strip().strip("\"'").lower() for f in v.split(",") if f.strip()]


def _shadows(v: str) -> List[Tuple[List[float], str, bool]]:
    out = []
    for part in re.split(r",(?![^()]*\))", v):
        col = COLOR_TOKEN.search(part)
        nums = [_px(t) for t in re.sub(COLOR_TOKEN, "", part).split()]
        out.append(([n for n in nums if n is not None], col.group(0) if col else "", "inset" in part))
    return out


GROUND_VAR = re.compile(r"^--(?:[\w-]*-)?(?:bg|background|paper|ground|canvas|page|base|cream|surface)(?:-\w+)?$")
ACCENT_VAR = re.compile(r"accent|primary|brand|action|clay|terra|rust|thread|link", re.I)


def css_tells(rules: List[CssRule], seen: Dict[str, str]) -> List[Tuple[str, int, str]]:
    out: List[Tuple[str, int, str]] = []
    cream: Optional[Tuple[int, str]] = None
    serif = clay = False
    mono: List[Tuple[int, str]] = []
    faces: Set[str] = set()
    merged: Dict[str, Dict[str, str]] = {}
    for r in rules:
        merged.setdefault(r.selector, {}).update(r.props)
    anim_names = {m.group(1) for r in rules for m in [re.search(r"@keyframes\s+([\w-]+)", r.selector)] if m}

    for r in rules:
        s, p, low = r.selector, r.props, r.body.lower()
        last = s.split(",")[0]
        # A1 parts
        if re.search(r"(?:^|[\s,}])(?:html|body|:root|main)\b", s) or s.startswith(":root"):
            cand = [p.get("background", ""), p.get("background-color", "")] + [v for k, v in p.items() if GROUND_VAR.match(k)]
            for v in cand:
                tok = COLOR_TOKEN.search(v)
                if tok and not cream and _cream(_rgb(tok.group(0), seen)):
                    cream = (r.offset, v)
            if any(ACCENT_VAR.search(k) and _clay(_rgb(v, seen)) for k, v in p.items() if k.startswith("--")):
                clay = True
        fam = _families(p.get("font-family") or (p.get("font", "").split("/")[-1] if "font" in p else ""), seen)
        fam = [re.sub(r"^.*?[\d.]+(?:px|rem|em)?\s+", "", f) if i == 0 else f for i, f in enumerate(fam)]
        heading = re.search(r"\bh[12]\b|display|headline|title|hero", s)
        if fam and not s.startswith("@font-face"):
            if heading and (fam[0] in SERIF_FACES or ("serif" in fam and "sans-serif" not in fam)):
                serif = True
            if (heading or re.search(r"\bbody\b|\bhtml\b|:root", s)) and fam[0] in DEFAULT_FACES and fam[0] not in faces:
                faces.add(fam[0])
                out.append(("A14", r.offset, fam[0]))
            if re.search(r"mono", " ".join(fam[:2])) and not CODE_SEL.search(s):
                mono.append((r.offset, last))
        # A2 glow and halo
        for prop in ("box-shadow", "text-shadow"):
            for nums, col, inset in _shadows(p.get(prop, "")):
                if len(nums) >= 3 and not inset and nums[0] == 0 and nums[1] == 0 and nums[2] >= 12 and _chromatic(_rgb(col, seen)) \
                        and not re.search(r"focus", s):
                    out.append(("A2", r.offset, f"{prop}: {p[prop][:60]}"))
        for g in re.finditer(r"radial-gradient\(((?:[^()]|\([^()]*\))*)\)", low):
            cols = COLOR_TOKEN.findall(g.group(1))
            if "transparent" in g.group(1) and cols and _chromatic(_rgb(cols[0], seen)) and not re.search(r"[\s(]\d(?:\.\d+)?px", g.group(1)):
                out.append(("A2", r.offset, g.group(0)[:60]))
                break
        # A5 side stripe
        allp = merged.get(s, p)
        rad = re.search(r"[1-9]", allp.get("border-radius", ""))
        for k in ("border-left", "border-inline-start", "border-right", "border-inline-end"):
            m = re.match(r"([\d.]+)px\s+solid\s+(.+)", p.get(k, ""))
            if m and 2 <= float(m.group(1)) <= 8 and rad and not re.search(r"quote|diff|event|calendar|aside\b.*toc|current|active|selected", s) \
                    and _chromatic(_rgb(m.group(2), seen)):
                out.append(("A5", r.offset, f"{k}: {p[k]}"))
        for nums, col, inset in _shadows(p.get("box-shadow", "")):
            if inset and len(nums) >= 2 and 2 <= abs(nums[0]) <= 8 and nums[1] == 0 and not any(nums[2:]) and rad and _chromatic(_rgb(col, seen)):
                out.append(("A5", r.offset, f"box-shadow: {p['box-shadow'][:50]}"))
        if re.search(r"::?(?:before|after)", s) and p.get("position") == "absolute":
            w = _px(p.get("width", ""))
            tall = p.get("height") == "100%" or ("top" in p and "bottom" in p) or p.get("inset-block") or re.match(r"0(?:px)?\s+auto\s+0(?:px)?\s+0", p.get("inset", ""))
            bg = COLOR_TOKEN.search(p.get("background", "") + " " + p.get("background-color", ""))
            if w and 2 <= w <= 8 and tall and bg and _chromatic(_rgb(bg.group(0), seen)):
                out.append(("A5", r.offset, f"{last} {p.get('width')} bar"))
        # A8 counters
        if "decimal-leading-zero" in low:
            out.append(("A8", r.offset, "counter(…, decimal-leading-zero)"))
        # A10 pulsing dot
        small = _px(p.get("width", "")) or 99
        if ("animation" in p or "animation-name" in p) and small <= 14 and re.search(r"50%|999|100px", p.get("border-radius", "")):
            out.append(("A10", r.offset, f"{last} animation: {(p.get('animation') or p.get('animation-name', ''))[:40]}"))
        # A12 hairline and wide shadow
        if re.match(r"1px\s+solid", p.get("border", "")) and not FLOATING.search(s):
            if any(len(n) >= 3 and n[2] >= 24 and not i for n, _, i in _shadows(p.get("box-shadow", ""))):
                out.append(("A12", r.offset, f"border {p['border'][:24]}; box-shadow {p['box-shadow'][:40]}"))
        # A15 texture
        if re.search(r"repeating-(?:linear|radial|conic)-gradient\(", low):
            out.append(("A15", r.offset, "repeating gradient"))
        elif "background-size" in p and re.search(r"(?:linear|radial)-gradient\([^;]*?\b[1-2](?:\.\d+)?px\s*,\s*transparent", low):
            out.append(("A15", r.offset, "grid or dot pattern"))
        bl = re.search(r"(?<!backdrop-)filter\s*:[^;]*blur\(\s*(\d+)px", low)
        if bl and int(bl.group(1)) >= 40:
            out.append(("A15", r.offset, f"blur({bl.group(1)}px) blob"))
        # A16 marquee / cursor
        an = p.get("animation", "") + " " + p.get("animation-name", "")
        if re.search(r"marquee|ticker|scroll-?(?:x|left|logos)", an, re.I):
            out.append(("A16", r.offset, f"animation: {an.strip()[:40]}"))
        elif re.search(r"blink|caret|cursor|typing", an, re.I) and re.search(r"cursor|caret|type|typing|hero|after|before", s, re.I):
            out.append(("A16", r.offset, f"{last} animation: {an.strip()[:40]}"))
        # A19 hard offset shadow
        for nums, col, inset in _shadows(p.get("box-shadow", "")):
            if not inset and len(nums) >= 2 and nums[0] >= 3 and nums[1] >= 3 and not any(nums[2:]) and (col or "currentcolor" in low or "black" in low):
                out.append(("A19", r.offset, f"box-shadow: {p['box-shadow'][:40]}"))
                break
    if cream and (serif or clay):
        out.append(("A1", cream[0], f"{cream[1][:30]} with {'serif display' if serif else 'clay accent'}{' and clay accent' if serif and clay else ''}"))
    if len(mono) >= 2:
        out.append(("A11", mono[0][0], "mono on " + ", ".join(sel for _, sel in mono[:3])))
    return out


EYEBROW = re.compile(r"\b(?:eyebrow|kicker|overline|pre-?title|sup(?:er|ra)-?title|section-(?:label|tag)|hero-(?:badge|tag|chip|pill|label))\b", re.I)
TW_ICON_TILE = re.compile(r"\b(?:h|w|size)-(?:8|9|10|11|12|14|16)\b[^\"]*\brounded|rounded[^\"]*\b(?:h|w|size)-(?:8|9|10|11|12|14|16)\b")
NUM_ONLY = re.compile(r"^(?!0\d$)(?:[$€£₹~<>]\s?)?\d[\d.,]*\s?(?:%|\+|x|×|k|m|b|ms|s|h|/\d+|hrs?|min)?\+?$", re.I)


def markup_tells(text: str, ext: str, rules: List[CssRule]) -> List[Tuple[str, int, str]]:
    out: List[Tuple[str, int, str]] = []
    root = parse_html(text)
    all_nodes = list(nodes(root))
    upper: Set[str] = set()
    cardish: Set[str] = {"card", "panel-card", "feature-card"}
    for r in rules:
        for c in re.findall(r"\.([\w-]+)\s*(?=,|$)", r.selector):
            tr = r.props.get("letter-spacing", "")
            if r.props.get("text-transform") == "uppercase" or (re.match(r"0?\.(?:0[5-9]|[1-9])\d*em", tr)):
                upper.add(c)
            if re.search(r"[1-9]", r.props.get("border-radius", "")) and "padding" in r.props and \
                    (("border" in r.props and not re.match(r"0|none", r.props["border"])) or r.props.get("box-shadow", "none") != "none"):
                cardish.add(c)
    cardish -= {c for c in cardish if re.search(r"btn|button|tag|chip|badge|pill|input|field|kbd|code|cmd|toast|menu|nav|tab|select|alert", c, re.I)}

    def is_card(n: Node) -> bool:
        toks = n.cls.split()
        if n.tag in {"a", "button", "input", "span", "kbd", "code", "pre", "img", "label", "textarea", "select", "figure", "blockquote", "table"}:
            return False
        if any(t in cardish for t in toks) or n.tag == "card":
            return True
        c = n.cls
        return bool(re.search(r"\brounded-(?:lg|xl|2xl|3xl)\b", c) and re.search(r"\bp[xy]?-\d", c) and re.search(r"\bborder\b|\bshadow(?:-\w+)?\b", c)
                    and not re.search(r"\babsolute\b|\bfixed\b", c))

    heads = []
    nums: List[Tuple[int, int]] = []
    arrows = dots = 0
    first_dot = first_arrow = None
    seen_a7: Set[int] = set()
    for n in all_nodes:
        kids = [k for k in n.kids if k.tag not in ("script", "style", "br")]
        # A3 label above heading
        for a, b in zip(kids, kids[1:]):
            if b.tag in ("h1", "h2", "h3") and a.tag in ("p", "span", "div", "small", "strong", "a"):
                t = a.full_text()
                if not (1 < len(t) <= 60) or any(k.tag in ("time", "img", "h1", "h2", "h3") for k in nodes(a)):
                    continue
                c = a.cls + " " + " ".join(k.cls for k in a.kids)
                st = a.attrs.get("style", "")
                if EYEBROW.search(c) or any(x in upper for x in c.split()) or re.search(r"\buppercase\b|\btracking-wide", c) or \
                        re.search(r"text-transform\s*:\s*uppercase", st) or (t.isupper() and len(t) > 3 and " " in t):
                    out.append(("A3", a.offset, t[:50]))
        # A4 accented word
        if n.tag in ("h1", "h2"):
            heads.append(n)
            whole = n.full_text()
            for k in nodes(n):
                kt = k.full_text()
                if k.tag in ("em", "i", "mark") and kt and len(kt) < len(whole) - 2 or \
                        (k.tag == "span" and kt and len(kt) < len(whole) - 2 and
                         re.search(r"accent|highlight|gradient|italic|\btext-(?!white|black|gray|slate|zinc|neutral|stone|left|right|center|balance|xs|sm|base|lg|xl|\d)[a-z]+-\d{3}|text-(?:primary|accent)", k.cls)):
                    out.append(("A4", k.offset, whole[:60]))
                    break
        # A6 nested cards
        if is_card(n):
            up = n.parent
            while up:
                if is_card(up):
                    out.append(("A6", n.offset, f"{n.tag}.{n.cls[:40]}"))
                    break
                up = up.parent
        # A7 three equal icon cards; A13 stat strip
        if len(kids) >= 3 and n.offset not in seen_a7:
            def icon_first(k: Node) -> bool:
                if len(k.kids) == 1 and k.kids[0].tag in ("div", "article", "a"):
                    k = k.kids[0]
                ks = [x for x in k.kids if x.tag != "br"]
                if len(ks) == 1:
                    ks = ks[0].kids
                if len(ks) < 2:
                    return False
                f, rest = ks[0], ks[1:3]
                icon = f.tag in ("svg", "i") or re.search(r"icon|tile|emoji", f.cls, re.I) or (len(f.full_text()) <= 2 and f.tag in ("div", "span")) \
                    or any(x.tag == "svg" for x in f.kids)
                return bool(icon and any(x.tag in ("h2", "h3", "h4", "strong") or any(y.tag in ("h3", "h4") for y in x.kids) for x in rest))
            if n.tag not in ("nav", "footer", "header") and sum(icon_first(k) for k in kids) >= 3:
                out.append(("A7", n.offset, f"{len(kids)} cards"))

            def stat(k: Node) -> bool:
                if k.tag in ("dl", "dt", "dd"):  # a definition list of figures is data
                    return False
                leaf = [x for x in ([k] + list(nodes(k))) if x.text.strip()]
                if k.tag == "li" and leaf and not NUM_ONLY.match(" ".join(leaf[0].text.split())):  # a price list, name first
                    return False
                return 2 <= len(leaf) <= 3 and any(NUM_ONLY.match(" ".join(x.text.split())) for x in leaf[:2]) and \
                    all(len(x.text.split()) <= 5 for x in leaf)
            if n.tag not in ("table", "tbody", "tr", "thead", "nav", "ol", "select", "dl") and not all(k.tag in ("dl", "dt", "dd") for k in kids) and 3 <= len(kids) <= 6 and sum(stat(k) for k in kids) >= 3:
                out.append(("A13", n.offset, n.full_text()[:50]))
        t = " ".join(n.text.split())
        if re.match(r"^0\d\s?[.)/:—–-]?$", t) and n.tag not in ("td", "th", "time", "text", "option"):
            nums.append((int(t[:2]), n.offset))
        if n.tag not in ("td", "option", "title") and len(re.findall(r"\s[·•|/]\s", t)) >= 2 and "·" in t or t.count(" · ") >= 2:
            dots += 1
            first_dot = first_dot or (n.offset, t[:50])
        if n.tag in ("a", "button") and re.search(r"[→↗➜➔]$", n.full_text()):
            arrows += 1
            first_arrow = first_arrow or (n.offset, n.full_text()[:50])
        # A10, A16, A2 Tailwind
        if re.search(r"\banimate-(?:ping|pulse)\b", n.cls) and re.search(r"\brounded-full\b", n.cls) and re.search(r"\b(?:h|w|size)-(?:1|1\.5|2|2\.5|3)\b", n.cls):
            out.append(("A10", n.offset, n.cls[:60]))
        if n.tag == "marquee" or re.search(r"\banimate-(?:marquee|scroll|ticker)", n.cls):
            out.append(("A16", n.offset, (n.cls or n.tag)[:60]))
        if re.search(r"\bblur-(?:2xl|3xl|\[\d{2,3}px\])", n.cls) and re.search(r"\babsolute\b|\bfixed\b", n.cls):
            out.append(("A15", n.offset, n.cls[:60]))
        if re.search(r"\bborder-l-(?:2|4|8|\[\d+px\])", n.cls) and re.search(r"\brounded(?!-none)(?!-l-none)", n.cls) and n.tag != "blockquote" and \
                re.search(r"\bborder-(?:l-)?(?:red|blue|green|amber|yellow|orange|purple|violet|indigo|teal|cyan|emerald|pink|rose|sky|lime|fuchsia|primary|accent)", n.cls):
            out.append(("A5", n.offset, n.cls[:60]))
        if re.search(r"\bfont-mono\b", n.cls) and re.search(r"\buppercase\b|\btracking-w", n.cls):
            out.append(("A11", n.offset, n.cls[:60]))
        if re.search(r"\bshadow-\[\d+px_\d+px_0", n.cls):
            out.append(("A19", n.offset, n.cls[:60]))
    seq = [a for a, b in zip(nums, nums[1:]) if b[0] == a[0] + 1]
    if len(seq) >= 2 or (len(seq) == 1 and len(nums) == 2):
        out.append(("A8", nums[0][1], " ".join(f"{x:02d}" for x, _ in nums[:5])))
    if dots >= 2:
        out.append(("A9", first_dot[0], first_dot[1]))  # type: ignore[index]
    elif arrows >= 2:
        out.append(("A9", first_arrow[0], first_arrow[1]))  # type: ignore[index]
    # A17
    wv = [m.start() for m in re.finditer(r"\bwhileInView\b|data-aos\s*=", text)]
    if len(wv) >= 3:
        out.append(("A17", wv[0], f"{len(wv)} scroll reveals"))
    # A18 window buttons
    m = re.search(r"#ff5f5[67]", text, re.I)
    trio = re.search(r"(?:<(?:span|i|div)\b[^>]*(?:dot|circle|red|traffic|light)[^>]*>\s*</(?:span|i|div)>\s*){3}", text, re.I)
    if m or trio:
        hit = trio or m
        out.append(("A18", hit.start(), " ".join(hit.group(0).split())[:60]))  # type: ignore[union-attr]
    # A21: a whole pitch page (h1, a call to act right after it, several sections) without one picture
    h1s, h2s = [n for n in all_nodes if n.tag == "h1"], [n for n in all_nodes if n.tag == "h2"]
    if ext in (".html", ".htm") and "<body" in text.lower() and len(h1s) == 1 and len(h2s) >= 3 and h1s[0].offset < h2s[0].offset:
        start, end = h1s[0].offset, h2s[0].offset
        act = any(n.tag in ("button", "pre") or (n.tag == "a" and re.search(r"btn|button|cta", n.cls, re.I)) or (n.tag == "code" and len(n.full_text()) > 12)
                  for n in all_nodes if start < n.offset < end)
        big_svg = any(len(m.group(0)) > 2500 for m in re.finditer(r"<svg\b.*?</svg>", text, re.S | re.I))
        made = big_svg or re.search(r"<(?:picture|video|canvas|iframe|model-viewer|object)\b|background(?:-image)?\s*:[^;}]*url\((?!['\"]?data:image/svg)", text, re.I) \
            or any(n.tag == "img" and not re.search(r"icon|logo|avatar|badge|shields\.io|favicon", text[n.offset:n.offset + 400].split(">")[0], re.I) for n in all_nodes) \
            or any(re.search(r"background[^:]*$", k) and "url(" in v and "data:image/svg" not in v for r in rules for k, v in r.props.items())
        docs = any(n.tag == "aside" or (n.tag == "nav" and re.search(r"side|toc|contents", n.cls, re.I)) for n in all_nodes) or sum(len(n.text.split()) for n in all_nodes) > 1500
        if act and not made and not docs:
            out.append(("A21", h1s[0].offset, f"no picture on a page of {len(h2s)} sections"))
    # A14 from font links
    for m in re.finditer(r"fonts\.googleapis\.com/css2?\?([^\"'>]+)", text):
        fams = [f.replace("+", " ").lower() for f in re.findall(r"family=([^:&|]+)", m.group(1))]
        hit14 = [f for f in fams if f in DEFAULT_FACES]
        if hit14:
            out.append(("A14", m.start(), ", ".join(hit14)))
            break
    # A20 cadence: needs two different kinds, or one kind three times
    kinds: Dict[str, List[Tuple[int, str]]] = {}
    for n in all_nodes:
        if n.tag in ("h1", "h2", "h3") and re.match(r"^[A-Z][^.?!]{1,34}\.\s+[A-Z][^.?!]{1,40}\.?$", n.full_text()):
            kinds.setdefault("two-fragment heading", []).append((n.offset, n.full_text()[:60]))
        if n.tag in ("p", "li", "h1", "h2", "h3", "span", "div", "figcaption", "blockquote"):
            t = " ".join(n.text.split())
            if re.search(r"\b(?:Not|It'?s not|It’s not|isn'?t|isn’t) (?:just |only )?an? [^.]{2,40}[.,;—–] ?(?:It'?s|It’s|A|An|Just)\b", t):
                kinds.setdefault("not X, but Y", []).append((n.offset, t[:60]))
            if re.search(r"\bNo [\w -]{2,24}[.,] [Nn]o [\w -]{2,24}[.,]", t):
                kinds.setdefault("no X, no Y", []).append((n.offset, t[:60]))
            if re.search(r"\bThe (?:result|catch|best part|payoff)\?", t):
                kinds.setdefault("question answered at once", []).append((n.offset, t[:60]))
    body_words = sum(len(n.text.split()) for n in all_nodes if n.tag in ("p", "li"))
    em = sum(n.text.count("—") for n in all_nodes if n.tag in ("p", "li"))
    if em >= 8 and body_words and body_words / em < 60:
        kinds.setdefault("em dashes", []).append((next(n.offset for n in all_nodes if "—" in n.text), f"{em} in {body_words} words"))
    hits = [x for v in kinds.values() for x in v]
    if len(kinds) >= 2 or len(hits) >= 3 or "em dashes" in kinds:
        hits.sort()
        out.append(("A20", hits[0][0], f"{', '.join(kinds)}: {hits[0][1]}"))
    return out


HIDE_SEL = re.compile(r"reveal|fade|slide|appear|in-?view|on-?scroll|animate|aos|\[data-(?:animate|reveal|scroll)", re.I)


def hidden_at_rest(rules: List[CssRule], script: str) -> List[Tuple[str, int, str]]:
    """A17: a class starts at opacity 0 and an observer adds the class that shows it."""
    if "IntersectionObserver" not in script:
        return []
    for r in rules:
        if re.match(r"0(?:\.0+)?$", r.props.get("opacity", "")) and HIDE_SEL.search(r.selector) and \
                not re.match(r"(?:\.js|\.has-js|html\.js|\[data-js|\.js-)", r.selector) and not re.search(r"@keyframes|from|to|\d%", r.selector):
            return [("A17", r.offset, r.selector[:60])]
    return []


# ---------- structural checks that need a parsed file ----------

def check_heading_order(text: str, path: str) -> List[Tuple[int, str]]:
    prev, out = 0, []
    for n in nodes(parse_html(text)):
        if re.match(r"h[1-6]$", n.tag):
            lv = int(n.tag[1])
            if prev and lv > prev + 1:
                out.append((n.offset, f"h{prev} then h{lv}: {n.full_text()[:40]}"))
            prev = lv
    return out


def _css_of(text: str, path: str) -> List[CssRule]:
    if path.endswith((".css", ".scss", ".sass", ".less")):
        return parse_css(text)
    return [r for m in re.finditer(r"<style[^>]*>(.*?)</style>", text, re.S | re.I) for r in parse_css(m.group(1), m.start(1))]


def inline_rules(text: str, path: str) -> List[CssRule]:
    """style="…" attributes, read as rules whose selector is the tag and its class."""
    if path.endswith((".css", ".scss", ".sass", ".less")):
        return []
    out = []
    for m in re.finditer(r"<(\w+)\b([^>]*?)\bstyle\s*=\s*\"([^\"]*)\"", text):
        c = re.search(r"class\s*=\s*\"([^\"]*)", m.group(2))
        sel = m.group(1) + ("." + c.group(1).split()[0] if c and c.group(1).split() else "")
        out.append(CssRule(sel, m.group(3), m.start(), {d.group(1).lower(): d.group(2).strip() for d in DECL.finditer(m.group(3))}))
    return out


def check_ease_in(text: str, path: str) -> List[Tuple[int, str]]:
    return [(r.offset, f"{r.selector[:30]} {k}: {v[:50]}") for r in _css_of(text, path) for k, v in r.props.items()
            if k in ("transition", "transition-timing-function", "animation", "animation-timing-function") and re.search(r"\bease-in\b(?!-out)", v)]


def check_transition_all(text: str, path: str) -> List[Tuple[int, str]]:
    out = [(r.offset, f"{r.selector[:30]} transition: {r.props['transition'][:40]}") for r in _css_of(text, path)
           if re.match(r"all\b|[\d.]+m?s\b", r.props.get("transition", "")) or r.props.get("transition-property") == "all"]
    if not path.endswith((".css", ".scss", ".sass", ".less")):
        out += [(m.start(), m.group(0)) for m in re.finditer(r"(?<![\w-])transition-all\b", text)]
    return out


def check_scale_zero(text: str, path: str) -> List[Tuple[int, str]]:
    out = [(r.offset, f"{r.selector[:30]} transform: {r.props['transform'][:30]}") for r in _css_of(text, path)
           if re.search(r"\bscale(?:3d)?\(\s*0\s*[,)]", r.props.get("transform", ""))]
    return out + [(m.start(), m.group(0)[:50]) for m in re.finditer(r"initial=\{\{[^}]*\bscale:\s*0\s*[,}]", text)]


def check_vh(text: str, path: str) -> List[Tuple[int, str]]:
    out = [(r.offset, f"{r.selector[:30]} height: 100vh") for r in _css_of(text, path)
           if r.props.get("height") == "100vh" and not re.search(r"backdrop|overlay|scrim", r.selector) and not re.search(r"100[ds]vh", r.body)]
    if not path.endswith((".css", ".scss", ".sass", ".less")):
        out += [(m.start(), "h-screen") for m in re.finditer(r"(?<![\w:-])h-screen\b", text)]
    return out


def check_small_field(text: str, path: str) -> List[Tuple[int, str]]:
    out = []
    for r in _css_of(text, path):
        fs = _px(r.props.get("font-size", ""))
        if fs and fs < 16 and re.search(r"(?:^|[\s,>])(?:input|textarea|select)(?![\w-])", r.selector) and \
                not re.search(r"type=.?(?:checkbox|radio|submit|button|range|file)", r.selector):
            out.append((r.offset, f"{r.selector[:40]} font-size: {r.props['font-size']}"))
    for m in re.finditer(r"<(?:input|textarea|select)\b[^>]*\bclass(?:Name)?\s*=\s*[\"'][^\"']*(?<![:\w-])text-(?:xs|sm)\b", text, re.I):
        out.append((m.start(), "field with text-sm"))
    return out


def check_tiny_text(text: str, path: str) -> List[Tuple[int, str]]:
    out = []
    for r in _css_of(text, path):
        fs = re.match(r"([\d.]+)px$", r.props.get("font-size", ""))
        if fs and 0 < float(fs.group(1)) < 11.5 and not re.search(r"sup|sub\b|icon|::?(?:before|after)|print", r.selector):
            out.append((r.offset, f"{r.selector[:40]} font-size: {r.props['font-size']}"))
    return out + [(m.start(), m.group(0)) for m in re.finditer(r"\btext-\[(?:[0-9]|10|11)px\]", text)]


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
    Rule("C5", "P1", "swift", SWIFT, "Button starts a Task: verify pending state, disabled re-entry and error UI",
         "Disable while pending, inline ProgressView at the button, guard re-entry, surface errors.",
         pattern=r"Button\b[^{\n]*\{[ \t]*(?://[^\n]*)?\n?\s*Task\s*\{", unless_in_file=r"\.disabled\("),
    Rule("C1", "P0", "swift", SWIFT, "Destructive action with no undo or confirmation in this file",
         "Register with UndoManager (⌘Z) or use confirmationDialog for irreversible actions.",
         check=first_match(r"role:\s*\.destructive|\.onDelete\b|\.onDeleteCommand|\.swipeActions"),
         only_if_file=r"some\s+View",
         unless_in_file=r"registerUndo|undoManager|confirmationDialog"),
    Rule("C11", "P1", "swift", SWIFT, "onTapGesture used: should this be a Button (keyboard, a11y, pressed state)?",
         "Use Button with a plain style, or add accessibility traits + keyboard handling.",
         pattern=r"\.onTapGesture\b"),
    Rule("C12", "P1", "swift", SWIFT, "Icon-only button without accessibilityLabel or .help()",
         "Use Label(\"Delete\", systemImage:) or add .accessibilityLabel and .help().",
         check=check_swift_icon_buttons),
    Rule("M8", "P2", "swift", SWIFT, "Hard-coded color or font size",
         "Use semantic colors (Color.primary/.secondary, asset colors) and text styles (.body, .headline).",
         pattern=r"Color\.(?:white|black)\b|Color\(red:|\.font\(\.system\(size:"),
    Rule("M4", "P1", "swift", SWIFT, "Fixed width+height frame: clipping at other sizes/fonts",
         "Use min/ideal/max frames, windowResizability(.contentMinSize), or let content size itself.",
         pattern=r"\.frame\(width:\s*\d{3,}(?:\.\d+)?\s*,\s*height:\s*\d{3,}(?:\.\d+)?\s*\)"),
    Rule("M13", "P3", "swift", SWIFT, "High-frequency timer: idle CPU/battery cost",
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
    Rule("W4", "P1", "web", MARKUP, "Clickable div/span: not keyboard or screen-reader accessible",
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
    Rule("W1", "P2", "web", CSS_LIKE, "Large fixed width: horizontal scroll on mobile",
         "Use max-width with fluid width; test at 320 px.",
         pattern=r"(?<![-\w(])(?:min-)?width\s*:\s*[1-9]\d{3}px"),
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

    Rule("W4", "P2", "web", {".html", ".htm"}, "Heading level skipped",
         "Go down one level at a time so the outline makes sense to a screen reader.", check=check_heading_order),
    Rule("V2", "P3", "web", CSS_LIKE, "Text under 12 px",
         "Use 12 px or more for anything people need to read.", check=check_tiny_text),
    Rule("MW1", "P2", "web", CSS_LIKE, "height: 100vh hides the bottom of the screen behind a phone's browser bar",
         "Use 100svh for things that must fit, 100dvh for panels that follow the bar.", check=check_vh),
    Rule("MW2", "P2", "web", CSS_LIKE, "Field text under 16 px makes iOS Safari zoom on focus",
         "Set 16 px on phones.", check=check_small_field),

    # ---------------- Motion ----------------
    Rule("MO2", "P2", "web", CSS_LIKE, "ease-in on an interface transition feels slow to answer",
         "Ease out in both directions: cubic-bezier(0.23, 1, 0.32, 1), exits a little shorter.", check=check_ease_in),
    Rule("MO2", "P3", "web", CSS_LIKE, "Animates from scale(0)",
         "Start at about 0.95 with opacity 0. Nothing real appears from a point.", check=check_scale_zero),
    Rule("MO4", "P3", "web", CSS_LIKE, "transition: all animates whatever changes next",
         "Name the properties: transition: transform 180ms, opacity 180ms.", check=check_transition_all),

    # ---------------- AI features ----------------
    Rule("AG1", "P2", "web", WEB_CODE, "Rotating made-up status phrases while an AI works",
         "Show what is really happening, from real events, or one quiet indicator.",
         pattern=r"\[\s*(?:[\"'`][^\"'`\n]{0,20}(?:Thinking|Pondering|Reasoning|Analy[sz]ing|Working magic|Brewing|Conjuring)[^\"'`\n]{0,20}[\"'`]\s*,\s*)"
                 r"(?:[\"'`][A-Z][^\"'`\n]{2,40}[\"'`]\s*,?\s*){1,}"),
    Rule("C15", "P3", "slop", WEB_CODE | MARKUP, "Sparkle icon standing for AI",
         "Name the feature by what it does. A sparkle says nothing.",
         check=first_match(r"<(?:Sparkles?|WandSparkles|Sparkles?Icon|StarsIcon)\b")),

    # ---------------- Android ----------------
    Rule("AN4", "P1", "android", {".kt"}, "Bare clickable Icon: small target and often no name",
         "Use IconButton (48 dp) with a contentDescription.",
         pattern=r"\bIcon\([^)\n]*(?:\([^)\n]*\)[^)\n]*)*\.clickable"),
    Rule("AN5", "P1", "android", {".kt"}, "Icon button with contentDescription = null",
         "Give it a name from string resources. Null is only for decoration.",
         pattern=r"IconButton\s*\((?:[^{}()]|\{[^{}]*\}|\([^()]*\))*\)\s*\{\s*Icon\([^}]*contentDescription\s*=\s*null"),
    Rule("V3", "P2", "android", {".kt"}, "Hard-coded colour in a composable",
         "Use MaterialTheme.colorScheme roles so dark theme and dynamic colour work.",
         pattern=r"(?:color|tint|containerColor|background)\s*(?:=\s*|\(\s*)Color(?:\(0x[0-9A-Fa-f]{6,8}\)|\.(?:Black|White|Gray|Red|Blue))",
         only_if_file=r"@Composable"),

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
    Rule("W10", "P0", "slop", COPY_FILES | WEB_CODE, "Social-proof number: verify it is real and current",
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
    Rule("T9", "P2", "cli", CLI_CODE, "Raw ANSI escape codes: gate on TTY + NO_COLOR",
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
    ("MO5", "P2", "web", "Movement on the page and no reduced-motion rule anywhere",
     "Add @media (prefers-reduced-motion: reduce) that drops movement and keeps opacity.",
     r"@keyframes\b[^{]*\{[^@]*?(?:translate|scale|rotate)|whileInView|gsap\.(?:to|from)|<motion\.", CSS_LIKE | WEB_CODE,
     r"prefers-reduced-motion|useReducedMotion|motion-(?:reduce|safe):|reducedMotion"),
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
    "android": ({".kt"}, r"androidx\.|@Composable"),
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
    kept: Dict[str, str] = field(default_factory=dict)
    kept_seen: Set[str] = field(default_factory=set)
    used_ignores: Set[Tuple[str, int]] = field(default_factory=set)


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


def ignored(lines: List[str], ln: int, rule_id: str, used: Optional[Set[int]] = None) -> bool:
    for idx in (ln - 1, ln - 2):
        if 0 <= idx < len(lines):
            m = IGNORE_RE.search(lines[idx])
            if m:
                ids = m.group(1)
                if not ids or rule_id in {i.strip() for i in ids.split(",")}:
                    if used is not None:
                        used.add(idx + 1)
                    return True
    return False


def linked_css(path: str, text: str, texts: Dict[str, str]) -> List[str]:
    """Stylesheets a page uses: linked ones for HTML, global ones for component files."""
    if path.endswith((".html", ".htm")):
        out = []
        for m in re.finditer(r"<link\b[^>]*\bhref\s*=\s*[\"']([^\"':?#]+\.css)", text, re.I):
            p = os.path.normpath(os.path.join(os.path.dirname(path), m.group(1).lstrip("/")))
            if p in texts:
                out.append(p)
        return out
    return [p for p in texts if re.search(r"(?:^|/)(?:globals?|app|index|main|styles?|theme|tokens|root)\.(?:css|scss)$", p)]


def tells_for_repo(files: List[str], texts: Dict[str, str]) -> Tuple[Dict[str, List[Tuple[str, int, str]]], Dict[str, Set[str]]]:
    """AI-look tells per file, and the set of tells each page shows once its stylesheets are counted."""
    parsed = {p: _css_of(texts[p], p) + inline_rules(texts[p], p) for p in files
              if os.path.splitext(p)[1].lower() in CSS_LIKE and texts[p]}

    def props(rules: Iterable[CssRule]) -> Dict[str, str]:
        seen: Dict[str, str] = {}
        for r in rules:
            for k, v in r.props.items():
                if k.startswith("--"):
                    seen.setdefault(k, v)
        return seen

    everything = props(r for rs in parsed.values() for r in rs)
    per_file: Dict[str, List[Tuple[str, int, str]]] = {}
    for p, rules in parsed.items():
        per_file[p] = css_tells(rules, {**everything, **props(rules)})
    pages: Dict[str, Set[str]] = {}
    for p in files:
        ext = os.path.splitext(p)[1].lower()
        if ext not in MARKUP or not texts[p] or (ext in (".tsx", ".jsx") and "<" not in texts[p]):
            continue
        css = linked_css(p, texts[p], texts)
        rules = parsed.get(p, []) + [r for c in css for r in parsed.get(c, [])]
        scripts = texts[p] + "".join(texts.get(os.path.normpath(os.path.join(os.path.dirname(p), m.group(1).lstrip("/"))), "")
                                     for m in re.finditer(r"<script\b[^>]*\bsrc\s*=\s*[\"']([^\"':?#]+)", texts[p]))
        found = markup_tells(texts[p], ext, rules)
        a17 = hidden_at_rest(rules, scripts)
        if a17:
            own = hidden_at_rest(parsed.get(p, []), scripts)
            found.append(own[0] if own else ("A17", 0, a17[0][2]))
        per_file[p] = per_file.get(p, []) + found
        pages[p] = {t[0] for t in per_file[p]} | {t[0] for c in css for t in per_file.get(c, [])}
    return per_file, pages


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

    keep = {k: str(v) for k, v in cfg.get("keep", {}).items()}
    ctx.kept = keep
    words = [w for w in cfg.get("words", []) if isinstance(w, str) and w.strip()]
    rules = list(RULES)
    if words:
        rules.append(Rule("C15", "P2", "slop", COPY_FILES | SWIFT, "Word this project doesn't use",
                          "Listed under `words` in .handmaderc.json. Use the product's own word.",
                          pattern=r"\b(?:" + "|".join(re.escape(w) for w in words) + r")\b", flags=re.I))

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
        used: Set[int] = set()
        for r in rules:
            if r.id in disabled or ext not in r.exts:
                continue
            if r.surface not in surfaces or (r.id + r.message) in repo_skip:
                continue
            for off, snip in r.run(text, p):
                ln = line_of(text, off)
                if changed is not None and ln not in changed[rel]:
                    continue
                if ignored(lines, ln, r.id, used):
                    continue
                add(Finding(r.id, sev_override.get(r.id, r.severity), r.surface, rel, ln, r.message, r.fix,
                            " ".join(snip.split())[:100]))

        ctx.used_ignores |= {(rel, n) for n in used}

    # The AI look: one tell is a question, a cluster is a finding
    if not {"A"} & disabled:
        per_file, pages = tells_for_repo(files, texts)
        for p, tells in per_file.items():
            rel = os.path.relpath(p, root)
            if changed is not None and rel not in changed:
                continue
            lines, used = texts[p].splitlines(), set()
            for tid, off, snip in sorted(set(tells), key=lambda t: t[1]):
                ln = line_of(texts[p], off)
                if tid in disabled or (changed is not None and ln not in changed[rel]) or ignored(lines, ln, tid, used):
                    continue
                if tid in keep:
                    ctx.kept_seen.add(tid)
                    continue
                sev, msg, fix = TELLS[tid]
                add(Finding(tid, sev_override.get(tid, sev), "slop", rel, ln, msg, fix, " ".join(snip.split())[:100]))
            ctx.used_ignores |= {(rel, n) for n in used}
        for p, ids in pages.items():
            rel = os.path.relpath(p, root)
            ids = {i for i in ids if i not in keep and i not in disabled}
            if len(ids) < CLUSTER_AT or "A0" in disabled or "A0" in keep or (changed is not None and rel not in changed):
                continue
            if any(IGNORE_RE.search(x) and "A0" in x for x in texts[p].splitlines()[:5]):
                continue
            sev, msg, fix = TELLS["A0"]
            order = sorted(ids, key=lambda i: int(i[1:]))
            add(Finding("A0", sev_override.get("A0", sev), "slop", rel, 1, f"{msg}: {', '.join(order)}", fix,
                        "; ".join(TELLS[i][1] for i in order)[:300]))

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
    for k in sorted(ctx.kept):
        out.write(f"Kept on purpose: {k} ({ctx.kept[k]}){'' if k in ctx.kept_seen else ', but not found any more'}\n")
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


def rule_table() -> List[Tuple[str, str, str, str, str, bool]]:
    """Every rule once: id, severity, surface, message, fix, repo-level."""
    seen, out = set(), []
    for r in RULES:
        if (r.id, r.message) not in seen:
            seen.add((r.id, r.message))
            out.append((r.id, r.severity, r.surface, r.message, r.fix, False))
    out += [(tid, sev, "slop", msg, fix, False) for tid, (sev, msg, fix) in TELLS.items()]
    out += [(rid, sev, surface, msg, fix, True) for rid, sev, surface, msg, fix, *_ in REPO_CHECKS]
    return out


def to_sarif(findings: List[Finding]) -> dict:
    level = {"P0": "error", "P1": "error", "P2": "warning", "P3": "note"}
    ids = sorted({f.rule for f in findings})
    return {"$schema": "https://json.schemastore.org/sarif-2.1.0.json", "version": "2.1.0", "runs": [{
        "tool": {"driver": {"name": "handmade", "version": VERSION,
                            "informationUri": "https://github.com/mohitkap12-a11y/handmade",
                            "rules": [{"id": i, "helpUri": "https://github.com/mohitkap12-a11y/handmade/blob/main/docs/scanner-rules.md"} for i in ids]}},
        "results": [{"ruleId": f.rule, "level": level.get(f.severity, "note"),
                     "message": {"text": f"[{f.severity}] {f.message}. {f.fix}"},
                     "locations": [{"physicalLocation": {"artifactLocation": {"uri": f.file.replace(os.sep, "/")},
                                                         "region": {"startLine": f.line}}}]} for f in findings]}]}


def print_github(findings: List[Finding]) -> None:
    def esc(v: str) -> str:
        return v.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")

    def prop(v: str) -> str:
        return esc(v).replace(":", "%3A").replace(",", "%2C")
    kind = {"P0": "error", "P1": "error", "P2": "warning", "P3": "notice"}
    for f in findings:
        print(f"::{kind.get(f.severity, 'notice')} file={prop(f.file)},line={f.line},title={prop(f'handmade {f.rule} {f.severity}')}::{esc(f.message + '. ' + f.fix)}")


def unused_ignores(ctx: Ctx) -> List[Tuple[str, int, str]]:
    out = []
    for p in ctx.files:
        rel = os.path.relpath(p, ctx.root)
        if not rel.endswith(tuple(ALL_CODE)):
            continue
        for i, line in enumerate(ctx.texts[p].splitlines(), 1):
            if IGNORE_RE.search(line) and (rel, i) not in ctx.used_ignores and "A0" not in line:
                out.append((rel, i, line.strip()[:100]))
    return out


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(prog="ux_scan", description="handmade UX & anti-slop lead finder")
    ap.add_argument("root", nargs="?", default=".")
    fmt = ap.add_mutually_exclusive_group()
    fmt.add_argument("--json", action="store_true", help="machine-readable output")
    fmt.add_argument("--sarif", action="store_true", help="SARIF 2.1.0, for GitHub code scanning and editors")
    fmt.add_argument("--github", action="store_true", help="GitHub Actions annotations on the changed lines")
    ap.add_argument("--unused-ignores", action="store_true", help="list handmade-ignore comments that no longer hide anything")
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
        for rid, sev, surface, msg, _, repo in rule_table():
            print(f"{rid:5} {sev}  {surface:9} {msg}{' (repo-level)' if repo else ''}")
        return 0

    root = os.path.abspath(a.root)
    if not os.path.isdir(root):
        print(f"error: {a.root} is not a directory", file=sys.stderr)
        return 2
    cfg = load_config(root, a.config)
    use_diff = a.diff is not None
    base = None if a.diff in (None, "__WORKTREE__") else a.diff
    findings, ctx = scan(root, cfg, base, use_diff, a.max_per_rule, a.include_tests)

    if a.unused_ignores:
        stale = unused_ignores(ctx)
        for rel, ln, line in stale:
            print(f"{rel}:{ln} unused: {line}")
        print(f"{len(stale)} unused ignore comment{'' if len(stale) == 1 else 's'}")
        return 1 if stale and a.fail_on else 0

    if a.sarif:
        json.dump(to_sarif(findings), sys.stdout, indent=2, ensure_ascii=False)
        sys.stdout.write("\n")
    elif a.github:
        print_github(findings)
    elif a.json:
        json.dump({"version": VERSION, "root": root, "surfaces": sorted(ctx.surfaces),
                   "files_scanned": len(ctx.files), "diff": use_diff,
                   "kept": {k: {"reason": v, "found": k in ctx.kept_seen} for k, v in ctx.kept.items()},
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
