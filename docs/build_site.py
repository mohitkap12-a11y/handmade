#!/usr/bin/env python3
"""Build the generated parts of the website from the plugin itself, so they can't disagree.

Writes site/docs/*.html from docs/site/*.html, the shared header and footer of every page but
the home page, the counts marked <!--n:name-->…<!--/n-->, sitemap.xml and docs/scanner-rules.md.

Usage:
  python3 docs/build_site.py          write
  python3 docs/build_site.py --check  exit 1 if anything is out of date, or a claim is wrong
"""
import glob
import html
import importlib.util
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = "https://github.com/mohitkap12-a11y/handmade"
LIVE = "https://mohitkap12-a11y.github.io/handmade/"
REF = "skills/handmade/references/"


def path(*p):
    return os.path.join(ROOT, *p)


def read(*p):
    with open(path(*p), encoding="utf-8") as f:
        return f.read()


def load(name, *p):
    spec = importlib.util.spec_from_file_location(name, path(*p))
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m


scan = load("ux_scan", "skills", "handmade", "scripts", "ux_scan.py")
RULES = scan.rule_table()
PLUGIN = json.loads(read(".claude-plugin", "plugin.json"))


def front(text):
    head = text.split("---", 2)[1]
    return {m.group(1): m.group(2).strip().strip('"') for m in re.finditer(r"^([\w-]+):\s*(.*)$", head, re.M)}


SKILLS = {f.split(os.sep)[-2]: front(open(f, encoding="utf-8").read()) for f in sorted(glob.glob(path("skills", "*", "SKILL.md")))}
GUIDES = sorted(os.path.relpath(f, path(REF)).replace(os.sep, "/") for f in glob.glob(path(REF, "*", "*.md")))
bench = json.loads(subprocess.run([sys.executable, path("benchmarks", "score.py"), "--json"], capture_output=True, text=True, check=True).stdout)
N = {
    "rules": len(RULES), "tells": len(scan.TELLS) - 1, "commands": len(SKILLS) - 1, "skills": len(SKILLS),
    "agents": len(glob.glob(path("agents", "*.md"))), "guides": len(GUIDES),
    "examples": len(glob.glob(path("skills", "handmade", "examples", "*.md"))) - 1,
    "checks": len(re.findall(r"^- [A-Z]+\d+ \[P", read(REF, "review-checklist.md"), re.M)) + len(re.findall(r" · [A]\d+ \[P", read(REF, "review-checklist.md"))),
    "seeds": bench["seeded"], "found": bench["detected"], "false": bench["false_positives"],
    "evals": len(glob.glob(path("evals", "*", "prompt.md"))), "version": PLUGIN["version"],
}

# ---------- shared parts ----------
NAV = [("real-fixes.html", "Real fixes"), ("docs/", "Docs"), (REPO, "GitHub")]
MARK = ('<svg viewBox="0 0 40 40" aria-hidden="true"><rect x="3" y="3" width="34" height="34" rx="9" fill="none" stroke="currentColor" stroke-width="2.2" stroke-dasharray="4.6 3.1" stroke-linecap="round"/>'
        '<path d="M14.5 11v18M14.5 21.5c0-3.4 2.3-5.4 5.4-5.4s5.3 2 5.3 5.4V29" fill="none" stroke="currentColor" stroke-width="3.8" stroke-linecap="round"/></svg>')


def header(up, here):
    items = "".join(f'<li><a href="{h if h.startswith("http") else up + h}"{" aria-current=" + chr(34) + "page" + chr(34) if h == here else ""}>{t}</a></li>' for h, t in NAV)
    return (f'<header class="site-header"><div class="wrap header-row"><a class="brand" href="{up or "./"}">{MARK}'
            f'Handmade</a><nav aria-label="Main"><ul>{items}</ul></nav></div></header>')


def footer(up):
    return (f'<footer class="site-footer"><div class="wrap footer-row"><p>Handmade {N["version"]}, made by Mohit Kapoor in Bengaluru. The code is MIT and the guidance is CC&nbsp;BY&nbsp;4.0. '
            f'This site has no analytics and sets no cookies.</p><ul><li><a href="{up}real-fixes.html">Real fixes</a></li><li><a href="{up}docs/">Docs</a></li><li><a href="{REPO}">GitHub</a></li>'
            f'<li><a href="{REPO}/blob/main/CHANGELOG.md">Changelog</a></li><li><a href="{REPO}/issues">Issues</a></li><li><a href="{REPO}/blob/main/PRIVACY.md">Privacy</a></li></ul></div></footer>')


def part(text, name, new):
    rx = re.compile(rf"(<!-- {name} -->).*?(<!-- /{name} -->)", re.S)
    if not rx.search(text):
        raise SystemExit(f"error: no <!-- {name} --> marker")
    return rx.sub(lambda m: m.group(1) + new + m.group(2), text)


def counts(text):
    return re.sub(r"<!--n:(\w+)-->.*?<!--/n-->", lambda m: f"<!--n:{m.group(1)}-->{N[m.group(1)]}<!--/n-->", text)


# ---------- docs pages ----------
def md(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    return re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)


SAY = {
    "handmade": ("anything about a screen, page, message or command", "Loads the rules, guides and examples for what you're working on", "Your code, as you asked"),
    "ux-init": ("set up the design direction", "Reads what you have, asks up to six questions, writes the direction down", "Writes DESIGN.md"),
    "ux-direct": ("what should this look like?", "Opens real references, finds ideas in the subject, and recommends one with the thing to make for it", "Updates DESIGN.md after you pick"),
    "ux-page": ("make me a home page that doesn't look like AI", "Studies real pages, finds one idea, makes one picture that carries the page, then a reviewer who sees only screenshots judges it", "A finished page, and DESIGN.md"),
    "ux-prototype": ("show me a few options", "Builds two or three working versions behind a switcher", "Temporary files, removed after you choose"),
    "ux-spec": ("plan this feature", "Lists every action, state, failure and the real words before any code", "Nothing, unless you ask for a file"),
    "ux-copy": ("write or fix the words", "Writes from checked facts, in your product's voice", "The text you named"),
    "ux-system": ("sort out our tokens", "Audits, extracts, exports or adopts a design system, or writes a handoff", "Only after you agree the names"),
    "slop-check": ("check what I just changed", "Reads only the lines you changed", "Nothing until you say so"),
    "ux-audit": ("review the whole thing", "A fresh reviewer returns a ranked report, with a score if you ask", "Nothing"),
    "ux-stress": ("what if the name is really long?", "Fills the screen with worst-case data and reports what breaks", "Fixes only with --fix or a yes"),
    "ux-motion": ("this animation feels off", "Reviews, adds, fixes, removes or names motion", "Only in add, fix and remove"),
    "ux-polish": ("fix C5 and W4", "Fixes the issues you pick, smallest change first, and checks each", "The issues you picked"),
    "ux-tune": ("make it pop, make it calmer", "Turns one quality up or down and leaves the rest alone", "The place you named"),
    "ux-redesign": ("redesign this page", "Takes an inventory first, then proves every link and claim survived", "The pages in scope"),
    "ux-learn": ("never do that again", "Turns a correction into a dated rule", "Adds a line to DESIGN.md after a yes"),
}
MOMENTS = [("Decide", ["ux-init", "ux-direct", "ux-page", "ux-prototype"]), ("Plan and write", ["ux-spec", "ux-copy", "ux-system"]), ("Build", ["handmade"]),
           ("Check", ["slop-check", "ux-audit", "ux-stress", "ux-motion"]), ("Improve", ["ux-polish", "ux-tune", "ux-redesign"]), ("Remember", ["ux-learn"])]
assert set(SAY) == set(SKILLS) == {c for _, cs in MOMENTS for c in cs}, "a skill is missing from the docs tables"


def nob(t):
    return re.sub(r"(--[a-z-]+)", r'<span class="nob">\1</span>', t)


def commands():
    waits = [f'<code class="name">{n}</code>' for _, names in MOMENTS for n in names if "disable-model-invocation" in SKILLS[n]]
    out = [f"<p>{' and '.join([', '.join(waits[:-1]), waits[-1]])} start only when you type the command. Claude can start the others when your request fits.</p>"]
    for moment, names in MOMENTS:
        rows = ""
        for n in names:
            say, does, changes = SAY[n]
            hint = SKILLS[n].get("argument-hint", "")
            call = "Loads by itself" if n == "handmade" else f"<code>/handmade:{n}</code>" + (f"<br><span class=\"args\">{nob(html.escape(hint))}</span>" if hint else "")
            rows += f'<tr id="{n}"><th scope="row">{call}</th><td data-l="Say:">“{html.escape(say, quote=False)}”</td><td data-l="Does:">{does}.</td><td data-l="Changes:">{nob(changes)}</td></tr>'
        out.append(f'<h2>{moment}</h2><table class="stack cmds"><thead><tr><th scope="col">Command</th><th scope="col">Or say</th><th scope="col">What it does</th><th scope="col">What it changes</th></tr></thead><tbody>{rows}</tbody></table>')
    return "".join(out)


GROUPS = [("slop", "The AI look and generic copy"), ("web", "Web, phones and motion"), ("electron", "Electron"), ("swift", "Swift and SwiftUI"), ("android", "Android"),
          ("cli", "Command line"), ("tui", "Terminal apps"), ("email", "Email"), ("i18n", "Localization")]


def rules():
    out = ""
    for key, title in GROUPS:
        mine = sorted((r for r in RULES if r[2] == key), key=lambda r: (scan.SEV_ORDER[r[1]], re.sub(r"\d", "", r[0]), int(re.sub(r"\D", "", r[0]))))
        rows = "".join(f'<tr><th scope="row"><code>{i}</code></th><td>{s}</td><td data-l="Finds:">{html.escape(m, quote=False)}{" (whole project)" if repo else ""}</td><td data-l="Try:">{html.escape(f, quote=False)}</td></tr>'
                       for i, s, _, m, f, repo in mine)
        out += (f'<h2 id="{key}">{title}</h2><table class="stack rules"><thead><tr><th scope="col">ID</th><th scope="col">Level</th><th scope="col">What it finds</th>'
                f'<th scope="col">What to do</th></tr></thead><tbody>{rows}</tbody></table>')
    assert {r[2] for r in RULES} == {g for g, _ in GROUPS}
    return out


def tells():
    src, out = read(REF, "core", "ai-tells.md"), ""
    for sec in ("Surface", "Structure", "Copy"):
        body = src.split(f"## {sec}\n", 1)[1].split("\n## ", 1)[0]
        rows = [[c.strip() for c in ln.strip("|").split("|")] for ln in body.splitlines() if ln.startswith("| A")]
        heads = [c.strip() for c in next(ln for ln in body.splitlines() if ln.startswith("| ID")).strip("|").split("|")]
        out += f'<h2>{sec}</h2><table class="stack tells"><thead><tr>' + "".join(f'<th scope="col">{h}</th>' for h in heads) + "</tr></thead><tbody>"
        for r in rows:
            out += f'<tr id="{r[0]}"><td><code>{r[0]}</code></td><th scope="row">{md(r[1])}</th>' + "".join(f'<td data-l="{h}:">{md(c)}</td>' for h, c in zip(heads[2:], r[2:])) + "</tr>"
        out += "</tbody></table>"
    return out


AREAS = {"core": "Every surface", "design": "Direction, craft and systems", "web": "Web, email, charts and AI features", "macos": "macOS", "ios": "iPhone and iPad", "android": "Android",
         "desktop": "Windows and Linux", "terminal": "Terminal", "flows": "Onboarding, pricing and languages", "taste": "References"}


def guides():
    out = '<dl class="moments">'
    for area, title in AREAS.items():
        links = []
        for g in GUIDES:
            if g.startswith(area + "/"):
                h1 = re.search(r"^# (.+)$", read(REF, *g.split("/")), re.M).group(1)
                h1 = re.sub(r"\s*[:(—–].*$", "", h1).strip()
                links.append(f'<a href="{REPO}/blob/main/{REF}{g}">{html.escape(h1, quote=False)}</a>')
        out += f"<div><dt>{title}</dt><dd>{', '.join(links)}</dd></div>"
    assert {g.split("/")[0] for g in GUIDES} == set(AREAS)
    return out + "</dl>"


DOCS = [("index.html", "Quick start"), ("commands.html", "Commands"), ("checks.html", "Checks and CI"), ("rules.html", "Scan rules"), ("ai-look.html", "The AI look"), ("guides.html", "Guides")]


def docs_page(name, title):
    src = read("docs", "site", name)
    desc = re.search(r"<!-- description: (.+?) -->", src).group(1)
    body = src.split("-->", 1)[1].strip()
    for k, fn in (("{{commands}}", commands), ("{{rules}}", rules), ("{{tells}}", tells), ("{{guides}}", guides)):
        if k in body:
            body = body.replace(k, fn())
    body = counts(re.sub(r"\{\{n:(\w+)\}\}", lambda m: str(N[m.group(1)]), body)).replace("{{repo}}", REPO)
    i = [d[0] for d in DOCS].index(name)
    nxt = f'<p class="docs-next">Next: <a href="{DOCS[i + 1][0]}">{DOCS[i + 1][1]}</a></p>' if i + 1 < len(DOCS) else f'<p class="docs-next">Something wrong or missing? <a href="{REPO}/issues">Open an issue</a>.</p>'
    nav = "".join(f'<li><a href="{"./" if n == "index.html" else n}"{" aria-current=" + chr(34) + "page" + chr(34) if n == name else ""}>{t}</a></li>' for n, t in DOCS)
    url = LIVE + "docs/" + ("" if name == "index.html" else name)
    return f"""<!doctype html>
<!-- Generated by docs/build_site.py from docs/site/{name}. Edit that file, then run the script. -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Handmade docs</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#0a1f33">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:title" content="{title} · Handmade docs">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{LIVE}img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="64x64" href="../assets/icon-64.png">
<link rel="apple-touch-icon" href="../assets/icon-180.png">
<link rel="preload" href="../fonts/solway-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="../fonts/solway-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="../assets/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{header("../", "docs/")}
<div class="wrap docs">
<nav class="docs-nav" aria-label="Docs"><ul>{nav}</ul></nav>
<main id="main" class="docs-body prose">
<h1>{title}</h1>
{body}
{nxt}
</main>
</div>
{footer("../")}
<p class="sr-only" aria-live="polite" data-copy-status></p>
<script src="../assets/site.js" defer></script>
</body>
</html>
"""


def rules_md():
    names = dict(GROUPS)
    out = ["# Scanner rules", "", f"The {N['rules']} rules in `ux_scan.py` {scan.VERSION}, written by `python3 docs/build_site.py`. Every finding is a **lead**: open the code before you believe it. "
           "IDs match `skills/handmade/references/review-checklist.md`.", ""]
    for key, _ in GROUPS:
        out += [f"## {names[key]}", "", "| ID | Severity | Finding | Suggested fix |", "|---|---|---|---|"]
        for i, s, _, m, f, repo in sorted((r for r in RULES if r[2] == key), key=lambda r: (scan.SEV_ORDER[r[1]], r[0])):
            out.append(f"| `{i}` | {s} | {m}{' *(whole project)*' if repo else ''} | {f.replace('|', '/')} |")
        out.append("")
    return "\n".join(out + ["To hide a confirmed false positive, put `handmade-ignore: <ID> -- why` in a comment on the same line or the line above. To turn a rule off, list it under `disable` in `.handmaderc.json`. "
                            "To keep an AI-look tell on purpose, list it under `keep` with a reason.", ""])


def build():
    out = {}
    for name, title in DOCS:
        out[f"site/docs/{name}"] = docs_page(name, title)
    out["site/index.html"] = counts(read("site", "index.html"))
    for name, up, here in (("real-fixes.html", "", "real-fixes.html"), ("404.html", "/handmade/", "")):
        out[f"site/{name}"] = counts(part(part(read("site", name), "header", header(up, here)), "footer", footer(up)))
    pages = [("", None), ("real-fixes.html", None)] + [("docs/" + ("" if n == "index.html" else n), None) for n, _ in DOCS]
    out["site/sitemap.xml"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                               + "".join(f"  <url><loc>{LIVE}{p}</loc></url>\n" for p, _ in pages) + "</urlset>\n")
    out["docs/scanner-rules.md"] = rules_md()
    out["README.md"] = counts(read("README.md"))
    return out


def claims():
    """Things people copy or rely on: commands, links and versions."""
    bad = []
    texts = {f: read(*f.split("/")) for f in ["README.md", "AGENTS.md", "CHANGELOG.md", "site/index.html", "site/real-fixes.html"] + [f"site/docs/{n}" for n, _ in DOCS]}
    for f, t in texts.items():
        for m in re.finditer(r"/handmade:([\w-]+)", t):
            if m.group(1) not in SKILLS:
                bad.append(f"{f}: /handmade:{m.group(1)} doesn't exist")
        for m in re.finditer(r"agent-handmade:([\w-]+)", t):
            if not os.path.isfile(path("agents", m.group(1) + ".md")):
                bad.append(f"{f}: agent {m.group(1)} doesn't exist")
        for m in re.finditer(re.escape(REPO) + r"/(?:blob|tree)/main/([^\"'#)\s]+)", t):
            if not os.path.exists(path(m.group(1))):
                bad.append(f"{f}: links to missing {m.group(1)}")
        for opt in re.findall(r"(?:ux_scan|render_check)\.py[^\n<`]*?(--[a-z-]+)", t):
            if opt not in read("skills/handmade/scripts/ux_scan.py") + read("skills/handmade/scripts/render_check.py"):
                bad.append(f"{f}: option {opt} doesn't exist")
        if f.startswith("site/"):
            ids = set(re.findall(r'\bid="([^"]+)"', t))
            for h in re.findall(r'(?:href|src)="([^"]+)"', t):
                if h.startswith(("http", "mailto:", "/handmade/")):
                    continue
                p, _, frag = h.partition("#")
                tgt = os.path.normpath(path(os.path.dirname(f), p)) if p else path(f)
                tgt = os.path.join(tgt, "index.html") if os.path.isdir(tgt) else tgt
                if not os.path.isfile(tgt):
                    bad.append(f"{f}: broken link {h}")
                elif frag and frag not in (ids if not p else set(re.findall(r'\bid="([^"]+)"', open(tgt, encoding="utf-8").read()))):
                    bad.append(f"{f}: no such place {h}")
    for m in re.finditer(r"\]\((?!https?:|#|mailto:)([^)#\s]+)", texts["README.md"]):
        if not os.path.exists(path(m.group(1))):
            bad.append(f"README.md: broken link {m.group(1)}")
    drawers = set(re.findall(r'<b class="cname" id="c-([\w-]+)"', texts["site/index.html"]))
    if drawers != set(SKILLS) - {"handmade"}:
        bad.append(f"site/index.html: commands differ from the plugin: {sorted(drawers ^ (set(SKILLS) - {'handmade'}))}")
    render = load("render_check", "skills", "handmade", "scripts", "render_check.py")
    if not (PLUGIN["version"] == scan.VERSION == render.VERSION):
        bad.append(f"versions differ: plugin {PLUGIN['version']}, scanner {scan.VERSION}, page check {render.VERSION}")
    if f"## {PLUGIN['version']}" not in texts["CHANGELOG.md"]:
        bad.append(f"CHANGELOG.md has no entry for {PLUGIN['version']}")
    for g in GUIDES:
        if os.path.basename(g) not in read("skills/handmade/SKILL.md"):
            bad.append(f"SKILL.md never routes to {g}")
    return bad


def main():
    out, stale = build(), []
    check = "--check" in sys.argv
    for rel, text in out.items():
        p = path(*rel.split("/"))
        if not os.path.isfile(p) or open(p, encoding="utf-8").read() != text:
            stale.append(rel)
            if not check:
                os.makedirs(os.path.dirname(p), exist_ok=True)
                with open(p, "w", encoding="utf-8") as f:
                    f.write(text)
    bad = claims()
    for b in bad:
        print("wrong:", b)
    print(f"{'out of date' if check else 'written'}: {', '.join(stale) or 'nothing'}")
    print(" ".join(f"{k}={v}" for k, v in N.items()))
    return 1 if bad or (check and stale) else 0


if __name__ == "__main__":
    sys.exit(main())
