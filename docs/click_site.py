#!/usr/bin/env python3
"""Press the buttons on Handmade's own site in a real browser and check what happens.

    python3 docs/click_site.py [--out DIR]     needs Chrome, Edge, Chromium or Brave
"""
import base64
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "skills", "handmade", "scripts"))
sys.dont_write_bytecode = True
import render_check as rc  # noqa: E402

OUT = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else None
bad = 0


class Page:
    def __init__(self, b, url, width):
        self.b, phone = b, width <= 480
        self.target = b.call("Target.createTarget", {"url": "about:blank"})["targetId"]
        self.s = b.call("Target.attachToTarget", {"targetId": self.target, "flatten": True})["sessionId"]
        b.call("Page.enable", {}, self.s)
        b.call("Emulation.setDeviceMetricsOverride", {"width": width, "height": 844 if phone else 800, "deviceScaleFactor": 1, "mobile": phone}, self.s)
        b.call("Page.navigate", {"url": url}, self.s)
        b.wait("Page.loadEventFired", self.s, 20)
        self.js("document.fonts.ready.then(() => 1)")

    def js(self, code):
        r = self.b.call("Runtime.evaluate", {"expression": code, "returnByValue": True, "awaitPromise": True, "userGesture": True}, self.s)
        if "exceptionDetails" in r:
            raise RuntimeError(r["exceptionDetails"].get("exception", {}).get("description", "script failed")[:300])
        return r["result"].get("value")

    def click(self, sel, pause=350):
        x, y = json.loads(self.js(f"(() => {{ const e = document.querySelector({json.dumps(sel)}); e.scrollIntoView({{block: 'center'}}); const b = e.getBoundingClientRect(); return JSON.stringify([b.x + b.width / 2, b.y + b.height / 2]); }})()"))
        for t in ("mouseMoved", "mousePressed", "mouseReleased"):
            self.b.call("Input.dispatchMouseEvent", {"type": t, "x": x, "y": y, "button": "none" if t == "mouseMoved" else "left", "clickCount": 1}, self.s)
        self.sleep(pause)

    def key(self, key, code, vk, mods=0, text=""):
        for t in ("keyDown" if text else "rawKeyDown", "keyUp"):
            self.b.call("Input.dispatchKeyEvent", {"type": t, "key": key, "code": code, "windowsVirtualKeyCode": vk, "modifiers": mods, **({"text": text} if text and t == "keyDown" else {})}, self.s)
        self.sleep(150)

    def sleep(self, ms):
        self.js(f"new Promise(r => setTimeout(r, {ms}))")

    def shot(self, name):
        if OUT:
            os.makedirs(OUT, exist_ok=True)
            with open(os.path.join(OUT, name + ".png"), "wb") as f:
                f.write(base64.b64decode(self.b.call("Page.captureScreenshot", {"format": "png"}, self.s)["data"]))


def check(what, ok):
    global bad
    bad += not ok
    print(("ok    " if ok else "WRONG ") + what)


SHELL = "claude plugin marketplace add mohitkap12-a11y/handmade\nclaude plugin install handmade@handmade"
SESSION = "/plugin marketplace add mohitkap12-a11y/handmade\n/plugin install handmade@handmade"
OTHERS = "npx skills add https://github.com/mohitkap12-a11y/handmade"


def text(p, sel):
    return p.js(f"(document.querySelector({json.dumps(sel)}) || {{}}).textContent || ''").strip()


exe = rc.find_browser(None)
if not exe:
    sys.exit("error: no Chrome, Chromium, Edge or Brave found\n  Nothing was checked.\n  fix: install one, or set CHROME_PATH")
pages, srv = rc.pages_for(os.path.join(ROOT, "site"), None, "/handmade/")
base = pages[0][1].split("/handmade/")[0] + "/handmade/"
b = rc.Browser(exe, [])
try:
    b.call("Browser.grantPermissions", {"origin": base.split("/handmade/")[0], "permissions": ["clipboardReadWrite", "clipboardSanitizedWrite"]})
    for w in (1280, 390):
        p = Page(b, base + "index.html", w)
        copied = lambda: p.js("navigator.clipboard.readText().catch(e => 'no clipboard: ' + e)").replace("\r", "")  # noqa: E731
        p.click(".sign button", 200)
        check(f"{w}: Copy on the roof sign says so", text(p, ".sign button") == "Copied" and text(p, ".said") != "")
        check(f"{w}: and copies both lines", copied() == SHELL)
        for n, want in ((1, SESSION), (2, SHELL), (3, OTHERS)):
            p.click(f".porch .block:nth-child({n}) button", 200)
            check(f"{w}: the sign by the door, number {n}, copies its command", copied() == want)
        if w == 1280:
            check("1280: the first card is out", text(p, ".card h3") == "/handmade:ux-init")
            for n in range(1, 16):
                name = text(p, f".drawer:nth-child({n}) button")
                p.click(f".drawer:nth-child({n}) button", 700)
                p.click(".card .copy", 150)
                check(f"1280: the {name} drawer opens, shows its card and copies it", text(p, ".card h3") == "/handmade:" + name and copied() == "/handmade:" + name
                      and p.js(f"document.querySelector('.drawer:nth-child({n})').classList.contains('out') && document.querySelectorAll('.drawer.out').length === 1"))
            p.shot("drawers-1280")
            p.js("document.querySelector('.drawer:nth-child(7) button').focus()")
            p.key("Enter", "Enter", 13, text="\r")
            p.sleep(600)
            check("1280: Enter opens a drawer too", text(p, ".card h3") == "/handmade:ux-system")
        else:
            seen = 0
            for n in range(1, 6):
                p.click(f".gdrawers li:nth-child({n}) button", 700)
                seen += p.js("[...document.querySelectorAll('.group.open .cname')].filter(e => e.offsetHeight).length")
                check(f"390: drawer {n} is the only one open", p.js("document.querySelectorAll('.group.open').length === 1 && document.querySelectorAll('.gdrawers .out').length === 1"))
            check("390: all 15 commands can be reached", seen == 15)
            p.click(".group.open .copy", 150)
            check("390: and copied", copied() == "/handmade:ux-learn")
            p.shot("drawers-390")
        for a in ("how", "write", "build", "check", "commands", "install"):
            p.click(f'.rooms a[href="#{a}"]', 900)
            check(f"{w}: {a} in the bar goes there", p.js(f"Math.abs(document.getElementById('{a}').getBoundingClientRect().top) < 70"))

        p = Page(b, base + "docs/", w)
        p.click(".cmd .copy", 200)
        check(f"{w}: Copy works in the docs", copied() == SESSION and text(p, ".cmd .copy") == "Copied")

        after = '.pane[data-variant="after"]'
        p = Page(b, base + "real-fixes.html", w)
        p.click("[data-run]", 1300)
        check(f"{w}: the moving list starts", text(p, "[data-run]") == "Stop")
        p.click(after + " .row button", 1200)
        check(f"{w}: opening a Mac says which one", text(p, after + " [data-status]").startswith("You opened"))
        p.shot(f"list-{w}")
        p.click("[data-run]", 100)
        check(f"{w}: and stops", text(p, "[data-run]") == "Start")
finally:
    b.close()
    srv.shutdown()
print("Everything answered as it should" if not bad else f"{bad} wrong")
sys.exit(bool(bad))
