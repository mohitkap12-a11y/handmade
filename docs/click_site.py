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

    def key(self, key, code, vk, mods=0):
        for t in ("rawKeyDown", "keyUp"):
            self.b.call("Input.dispatchKeyEvent", {"type": t, "key": key, "code": code, "windowsVirtualKeyCode": vk, "modifiers": mods}, self.s)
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


def text(p, sel):
    return p.js(f"(document.querySelector({json.dumps(sel)}) || {{}}).textContent || ''").strip()


exe = rc.find_browser(None)
if not exe:
    sys.exit("error: no Chrome, Chromium, Edge or Brave found\n  Nothing was checked.\n  fix: install one, or set CHROME_PATH")
pages, srv = rc.pages_for(os.path.join(ROOT, "site"), None, "/handmade/")
base = pages[0][1].split("/handmade/")[0] + "/handmade/"
b = rc.Browser(exe, [])
try:
    for w in (1280, 390):
        p = Page(b, base + "index.html", w)
        tall = p.js("document.documentElement.scrollHeight")
        check(f"{w}: five problems to start with", text(p, "[data-fix-status]") == "Problems left: 5")
        p.click('[data-fix="2"] button')
        check(f"{w}: fixing one leaves four", text(p, "[data-fix-status]") == "Problems left: 4" and text(p, '[data-fix="2"] button') == "Undo")
        p.click("[data-fix-all]")
        check(f"{w}: Fix the rest fixes them all", text(p, "[data-fix-status]").startswith("All fixed") and p.js("[...document.querySelectorAll('#marked .was')].every(e => getComputedStyle(e).display === 'none' || getComputedStyle(e).visibility === 'hidden')"))
        p.js("document.querySelector('#marked').scrollIntoView()"); p.sleep(200)
        p.shot(f"fixed-{w}")
        check(f"{w}: the page keeps its height while fixing", p.js("document.documentElement.scrollHeight") == tall)
        p.click("[data-fix-all]")
        check(f"{w}: and they can be put back", text(p, "[data-fix-status]") == "Problems left: 5")

        after = '.pane[data-variant="after"]'
        p.click(after + " .row:nth-child(2) button", 600)
        check(f"{w}: Delete removes the row and offers Undo", p.js(f"document.querySelectorAll('{after} .row').length") == 3 and "Undo" in text(p, after + " [data-toast]"))
        check(f"{w}: focus moves to the next row", p.js(f"document.querySelector('{after}').contains(document.activeElement)"))
        p.shot(f"deleted-{w}")
        check(f"{w}: the page keeps its height with the message showing", abs(p.js("document.documentElement.scrollHeight") - tall) <= 66)
        p.click(after + " [data-toast] button")
        check(f"{w}: Undo puts it back in place", text(p, after + " .row:nth-child(2) .row-text").startswith("git rebase"))
        p.click(after + " .row:nth-child(1) button", 600)
        p.key("z", "KeyZ", 90, 2)
        p.key("z", "KeyZ", 90, 4)
        check(f"{w}: the keyboard undoes it too", p.js(f"document.querySelectorAll('{after} .row').length") == 4)
        before = '.pane[data-variant="before"]'
        p.click(before + " .row button", 300)
        check(f"{w}: the bad list says nothing at first", p.js(f"document.querySelectorAll('{before} .row:not(.is-gone)').length") == 4)
        p.sleep(1600)
        check(f"{w}: then the row vanishes without a word", p.js(f"document.querySelectorAll('{before} .row:not(.is-gone)').length") == 3)
        p.click("[data-reset]")
        check(f"{w}: Reset brings both back", p.js("document.querySelectorAll('.pane .row:not(.is-gone)').length") == 8)
        p.click(".lead .copy", 150)
        check(f"{w}: Copy answers on the button", text(p, ".lead .copy") != "Copy")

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
