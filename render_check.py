#!/usr/bin/env python3
"""handmade render_check: measure the finished page, not the source.

Opens pages in the Chrome, Edge or Chromium already on this computer, at phone and
desktop widths, in light and dark, and measures what a visitor gets: sideways
scrolling, contrast, tap targets, clipped text, layout shift, focus rings, content
that never appears, and a few looks from core/ai-tells.md. Findings are leads.

Usage:
  python3 render_check.py TARGET [--paths a.html,b.html] [--widths 320,390,768,1280]
                          [--theme light|dark|both] [--stress] [--out DIR]
                          [--base /sub/path/] [--json] [--fail-on P0|P1|P2|P3]
                          [--chrome PATH]

TARGET is a folder of HTML, one HTML file, or an http(s) address such as a local
dev server. Nothing is installed and nothing is uploaded: a folder is served on
127.0.0.1 only while the check runs. --out saves full-page screenshots and report.json.

A deliberate exception goes in the page: data-handmade-ignore="why" on an element
skips what is inside it. The report counts them.

Exit codes: 0 ran fine, 1 a finding at or above --fail-on, 2 bad arguments or no browser.
Standard library only. Python 3.8+.
"""
from __future__ import annotations

import argparse
import base64
import functools
import http.server
import json
import os
import re
import secrets
import shutil
import socket
import struct
import subprocess
import sys
import tempfile
import threading
import time
import urllib.parse
from typing import Any, Dict, List, Optional, Tuple

VERSION = "2.0.0"
SEV = {"P0": 0, "P1": 1, "P2": 2, "P3": 3}

OBSERVE = r"""
(() => {
  const s = window.__hm = { cls: 0, moved: [], lcp: 0, errors: [] };
  addEventListener('error', e => s.errors.push(String(e.message || (e.target && e.target.src) || 'load error')), true);
  addEventListener('unhandledrejection', e => s.errors.push(String(e.reason)));
  try {
    new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) {
      s.cls += e.value;
      for (const x of e.sources || []) if (x.node && x.node.nodeType === 1 && s.moved.length < 5) s.moved.push(x.node.tagName.toLowerCase() + (x.node.className && x.node.className.split ? '.' + x.node.className.split(' ')[0] : ''));
    } }).observe({ type: 'layout-shift', buffered: true });
    new PerformanceObserver(l => { for (const e of l.getEntries()) s.lcp = Math.max(s.lcp, e.startTime); }).observe({ type: 'largest-contentful-paint', buffered: true });
  } catch (e) {}
})();
"""

STRESS = r"""
(() => {
  const long = 'Donaudampfschifffahrtsgesellschaft';
  let n = 0;
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const list = [];
  while (w.nextNode()) list.push(w.currentNode);
  for (const t of list) {
    const p = t.parentElement, v = t.data.trim();
    if (!v || v.length > 60 || !p || p.closest('script,style,noscript,pre,code,kbd,svg,textarea,select,[aria-hidden=true],[data-handmade-ignore]')) continue;
    if (!/^(H[1-6]|TD|TH|LI|A|BUTTON|SPAN|LABEL|DT|DD|B|STRONG|SMALL|FIGCAPTION|P)$/.test(p.tagName)) continue;
    t.data = v + ' ' + v + ' ' + long; n++;
  }
  return n;
})()
"""

AUDIT = r"""
(mode => {
  const W = document.documentElement.clientWidth, H = innerHeight, issues = [], phone = W <= 480;
  const add = (id, sev, msg, el, detail) => issues.push({ id, sev, msg, el: el ? name(el) : '', detail: detail || '' });
  const name = el => { let s = el.tagName.toLowerCase(); if (el.id) return s + '#' + el.id;
    const c = typeof el.className === 'string' ? el.className.trim().split(/\s+/)[0] : ''; if (c) s += '.' + c;
    const t = (el.innerText || el.getAttribute('aria-label') || '').trim().replace(/\s+/g, ' ').slice(0, 36); return t ? s + ' "' + t + '"' : s; };
  const cv = document.createElement('canvas'); cv.width = cv.height = 1;
  const cx = cv.getContext('2d', { willReadFrequently: true }), memo = {};
  const rgb = c => { if (memo[c]) return memo[c]; cx.clearRect(0, 0, 1, 1); cx.fillStyle = '#000'; cx.fillStyle = c; cx.fillRect(0, 0, 1, 1);
    const d = cx.getImageData(0, 0, 1, 1).data; return memo[c] = [d[0], d[1], d[2], d[3] / 255]; };
  const over = (f, b) => [0, 1, 2].map(i => f[i] * f[3] + b[i] * (1 - f[3])).concat(1);
  const lum = c => { const f = v => { v /= 255; return v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }; return .2126 * f(c[0]) + .7152 * f(c[1]) + .0722 * f(c[2]); };
  const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); };
  const all = [...document.body.querySelectorAll('*')].filter(e => !e.closest('script,style,noscript,template') && !(e.closest('svg') && e.tagName !== 'svg') && !e.closest('[data-handmade-ignore]'));
  const css = new Map(); const st = e => { let v = css.get(e); if (!v) css.set(e, v = getComputedStyle(e)); return v; };
  const box = e => e.getBoundingClientRect();
  const off = e => { const b = box(e); return b.width <= 1 || b.height <= 1 || b.right < 0 || b.bottom + scrollY < 0; };
  const gone = e => { for (let x = e; x; x = x.parentElement) { const s = st(x); if (s.display === 'none' || s.visibility === 'hidden' || (s.clip === 'rect(0px, 0px, 0px, 0px)')) return true; } return off(e); };
  const faded = e => { let o = 1; for (let x = e; x; x = x.parentElement) o *= +st(x).opacity; return o; };
  const scroller = e => { for (let x = e.parentElement; x && x !== document.body; x = x.parentElement) if (/auto|scroll|hidden|clip/.test(st(x).overflowX)) return x; return null; };
  const own = e => [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.data).join(' ').trim();

  // sideways scrolling
  const sw = document.documentElement.scrollWidth;
  if (sw > W + 1) { const c = all.filter(e => box(e).right + scrollX > W + 1 && !scroller(e) && !gone(e)).pop();
    add('W1', mode === 'stress' ? 'P2' : 'P1', mode === 'stress' ? 'Long text makes the page scroll sideways' : 'The page scrolls sideways', c, `${sw}px wide at ${W}`); }

  // text: contrast, size, clipping, invisible content
  let words = 0, hidden = 0, unmeasured = 0; const sizes = {}, faces = {}, inks = {}, grounds = {}, low = [], tiny = [], cut = [];
  for (const e of all) {
    const t = own(e); if (!t || !/[\p{L}\p{N}]/u.test(t)) continue;
    const n = t.split(/\s+/).length;
    if (gone(e)) continue;
    const s = st(e), px = parseFloat(s.fontSize), o = faded(e);
    if (o < .05) { hidden += n; continue; }
    words += n;
    if (e.closest('[aria-hidden=true]')) continue;
    sizes[Math.round(px * 10) / 10] = (sizes[Math.round(px * 10) / 10] || 0) + n;
    const f = s.fontFamily.split(',')[0].replace(/["']/g, ''); faces[f] = (faces[f] || 0) + n; inks[s.color] = 1;
    if (px < 11.5) tiny.push([e, px]);
    let bg = [255, 255, 255, 1], stack = [], ok = true;
    if (rgb(getComputedStyle(document.documentElement).backgroundColor)[3] === 0 && matchMedia('(prefers-color-scheme: dark)').matches && /dark/.test(getComputedStyle(document.documentElement).colorScheme)) bg = [18, 18, 18, 1];
    for (let x = e; x; x = x.parentElement) { const g = st(x); if (g.backgroundImage !== 'none' && x !== document.body && x !== document.documentElement) { ok = false; break; }
      const c = rgb(g.backgroundColor); if (c[3] > 0) { stack.push(c); if (c[3] === 1) break; } }
    if (!ok) { unmeasured++; } else {
      for (const c of stack.reverse()) bg = over(c, bg);
      const ink = rgb(s.color), r = ratio(over([ink[0], ink[1], ink[2], ink[3] * o], bg), bg);
      const big = px >= 24 || (px >= 18.66 && +s.fontWeight >= 700), min = big ? 3 : 4.5;
      if (r < min - .02 && !e.closest(':disabled,[aria-disabled=true]')) low.push([e, r]);
    }
    if (/hidden|clip/.test(s.overflowX) && s.textOverflow !== 'ellipsis' && e.scrollWidth > e.clientWidth + 2 && s.display !== 'inline') cut.push(e);
  }
  for (const e of all) { const c = st(e).backgroundColor; if (rgb(c)[3] > 0 && !gone(e)) grounds[c] = 1; }
  if (low.length) { low.sort((a, b) => a[1] - b[1]); add('C12', 'P1', `${low.length} text${low.length > 1 ? 's' : ''} below the contrast minimum`, low[0][0], `lowest ${low[0][1].toFixed(2)}:1`); }
  if (tiny.length) add('V2', 'P3', `${tiny.length} text${tiny.length > 1 ? 's' : ''} under 12 px`, tiny[0][0], tiny[0][1] + 'px');
  if (cut.length) add(mode === 'stress' ? 'C18' : 'C17', 'P2', `${cut.length} text${cut.length > 1 ? 's' : ''} cut off with no ellipsis`, cut[0]);
  const share = hidden / Math.max(1, hidden + words);
  if (share > .15) add('A17', share > .5 ? 'P1' : 'P2', `${Math.round(share * 100)}% of the text is invisible until something happens`, null, 'opacity 0 at rest');

  if (mode === 'stress') {
    const act = all.filter(e => e.matches('a[href],button') && !gone(e) && !scroller(e) && (box(e).right > W + 1 || box(e).left < -1));
    if (act.length) add('C18', 'P2', `${act.length} control${act.length > 1 ? 's' : ''} pushed off screen by long text`, act[0]);
    return JSON.stringify({ issues, metrics: { width: W, words } });
  }

  // controls
  const live = all.filter(e => e.matches('a[href],button,input:not([type=hidden]),select,textarea,summary,[role=button],[tabindex="0"]') && !gone(e) && !e.disabled);
  const label = e => (e.getAttribute('aria-label') || (e.getAttribute('aria-labelledby') || '').split(' ').map(i => (document.getElementById(i) || {}).textContent || '').join(' ') || (e.labels && [...e.labels].map(l => l.textContent).join(' ')) || e.innerText || e.value || e.title || [...e.querySelectorAll('img[alt],svg title')].map(i => i.alt || i.textContent).join(' ') || '').trim();
  const inline = e => { const p = e.parentElement; return e.tagName === 'A' && st(e).display === 'inline' && p && own(p).length > 0; };
  const bare = live.filter(e => !e.matches('[tabindex="0"]:not(a,button,input)') && !label(e));
  if (bare.length) add('C12', 'P1', `${bare.length} control${bare.length > 1 ? 's' : ''} with no name`, bare[0]);
  let small = [];
  if (phone) {
    small = live.filter(e => e.matches('a[href],button,select,summary,input') && !inline(e)).filter(e => { const b = (e.type === 'checkbox' || e.type === 'radio') && e.labels && e.labels[0] ? box(e.labels[0]) : box(e); return b.height < 24 || b.width < 24; });
    if (small.length) add('MW4', 'P1', `${small.length} tap target${small.length > 1 ? 's' : ''} under 24 px`, small[0], `${Math.round(box(small[0]).width)}×${Math.round(box(small[0]).height)}`);
    const f = live.filter(e => e.matches('input:not([type=checkbox]):not([type=radio]):not([type=range]):not([type=button]):not([type=submit]),select,textarea') && parseFloat(st(e).fontSize) < 16);
    if (f.length) add('MW2', 'P1', `${f.length} field${f.length > 1 ? 's' : ''} under 16 px: iOS zooms on focus`, f[0]);
  }

  // structure
  const heads = all.filter(e => /^H[1-6]$/.test(e.tagName) && !gone(e)), h1 = heads.filter(e => e.tagName === 'H1');
  if (h1.length !== 1) add('W4', 'P2', h1.length ? `${h1.length} h1 headings` : 'No h1 heading', h1[1]);
  heads.some((h, i) => { if (i && +h.tagName[1] > +heads[i - 1].tagName[1] + 1) { add('W4', 'P2', 'Heading level skipped', h, `${heads[i - 1].tagName} then ${h.tagName}`); return true; } });
  if (!document.documentElement.lang) add('W4', 'P2', 'No language on <html>');
  if (!document.title.trim()) add('W8', 'P2', 'No page title');
  if (!document.querySelector('main,[role=main]')) add('W4', 'P2', 'No main landmark');
  const pics = [...document.images], noalt = pics.filter(i => !i.hasAttribute('alt')), broken = pics.filter(i => i.complete && !i.naturalWidth && i.getAttribute('src'));
  if (noalt.length) add('W4', 'P1', `${noalt.length} image${noalt.length > 1 ? 's' : ''} with no alt`, noalt[0]);
  if (broken.length) add('V6', 'P1', `${broken.length} broken image${broken.length > 1 ? 's' : ''}`, broken[0], broken[0].getAttribute('src'));
  const seen1 = e => { const b = box(e); return b.top + scrollY < H - 20 && b.bottom + scrollY > 0; };
  if (h1[0] && !seen1(h1[0])) add('V5', 'P2', 'The h1 is below the first screen', h1[0]);
  // the site header and footer don't count; a docs side menu does, because moving on is the action there
  const firstAct = [...document.querySelectorAll('a[href],button,input')].some(e => !e.closest('body > header, body > footer, [role=banner]') && !gone(e) && seen1(e) && box(e).top + scrollY >= 0 && !e.matches('[href="#main"],[href="#content"]'));
  if (!firstAct) add('V5', 'P2', 'Nothing to act on in the first screen');

  // measure
  const wide = all.filter(e => e.matches('p,li,dd') && own(e).length > 160 && !gone(e)).map(e => { cx.font = `${st(e).fontWeight} ${st(e).fontSize} ${st(e).fontFamily}`; const t = own(e).slice(0, 200); return [e, box(e).width / (cx.measureText(t).width / t.length)]; }).filter(x => x[1] > 92).sort((a, b) => b[1] - a[1]);
  if (wide.length) add('V2', 'P3', `${wide.length} paragraph${wide.length > 1 ? 's' : ''} with very long lines`, wide[0][0], `about ${Math.round(wide[0][1])} characters`);

  // looks, once rendered
  const label3 = heads.filter(h => /^H[123]$/.test(h.tagName)).map(h => { const p = h.previousElementSibling; if (!p || gone(p) || /^(H\d|NAV|TIME|FIGURE|IMG)$/.test(p.tagName)) return 0; const t = (p.innerText || '').trim(); if (!t || t.length > 60 || p.querySelector('time,h1,h2,h3,button,input')) return 0; const s = st(p.children.length === 1 && !own(p) ? p.children[0] : p); return (s.textTransform === 'uppercase' || parseFloat(s.letterSpacing) >= parseFloat(s.fontSize) * .04) && parseFloat(s.fontSize) <= 16 && parseFloat(s.fontSize) < parseFloat(st(h).fontSize) * .75 ? p : 0; }).filter(Boolean);
  if (label3.length) add('A3', 'P3', `${label3.length} small label${label3.length > 1 ? 's' : ''} above a heading`, label3[0]);
  const isCard = e => { const b = box(e), s = st(e); if (b.width < 140 || b.height < 70 || parseFloat(s.borderTopLeftRadius) < 6 || /^(A|BUTTON|IMG|PRE|CODE|INPUT|TEXTAREA|TABLE|VIDEO|FIGURE)$/.test(e.tagName)) return false; const edge = ['Top', 'Right', 'Bottom', 'Left'].filter(d => parseFloat(s[`border${d}Width`]) > 0 && rgb(s[`border${d}Color`])[3] > .04).length === 4; return edge || s.boxShadow !== 'none'; };
  const cards = all.filter(e => isCard(e) && !gone(e)), nest = cards.filter(c => cards.some(p => p !== c && p.contains(c)));
  if (nest.length) add('A6', 'P3', `${nest.length} card${nest.length > 1 ? 's' : ''} inside another card`, nest[0]);

  // how much of the first screen is something to look at: pictures, video, canvas, large drawings, background pictures
  const G = 32, cols = Math.ceil(W / G), rows = Math.ceil(Math.min(H, 844) / G), cell = new Uint8Array(cols * rows);
  for (const e of all) { const bgp = /url\(/.test(st(e).backgroundImage); if (!bgp && !e.matches('img,video,canvas,svg,picture,iframe')) continue; if (gone(e) || faded(e) < .1) continue;
    const b = box(e), t = b.top + scrollY; if (b.width < 110 || b.height < 90) continue;
    for (let y = Math.max(0, Math.floor(t / G)); y < Math.min(rows, Math.ceil((t + b.height) / G)); y++) for (let x = Math.max(0, Math.floor(b.left / G)); x < Math.min(cols, Math.ceil(b.right / G)); x++) cell[y * cols + x] = 1; }
  const picture = Math.round(cell.reduce((a, v) => a + v, 0) / cell.length * 100);
  const docs = document.querySelector('aside,nav nav,[class*=toc],[class*=side]'), h1px = h1[0] ? parseFloat(st(h1[0]).fontSize) : 0;
  if (!phone && W >= 1000 && picture < 6 && h1px >= 36 && heads.filter(h => h.tagName === 'H2').length >= 3 && !docs && words < 1500 && firstAct) add('A21', 'P3', 'The first screen is only text and boxes', h1[0], `${picture}% of it is a picture`);

  const s = window.__hm || { cls: 0, moved: [], lcp: 0, errors: [] };
  if (s.cls > .1) add('MW6', 'P1', 'The page moves while it loads', null, `CLS ${s.cls.toFixed(3)}, moved: ${s.moved.join(', ')}`);
  if (s.errors.length) add('C3', 'P1', `${s.errors.length} script error${s.errors.length > 1 ? 's' : ''}`, null, s.errors[0].slice(0, 120));
  const res = performance.getEntriesByType('resource'), nav = performance.getEntriesByType('navigation')[0] || {};
  const spaces = {}; for (const e of all) for (const k of ['marginTop', 'paddingTop', 'rowGap']) { const v = parseFloat(st(e)[k]); if (v > 0 && !gone(e)) spaces[Math.round(v)] = 1; }
  const radii = {}, shadows = {}; for (const e of all) { if (gone(e)) continue; const r = st(e).borderTopLeftRadius, h = st(e).boxShadow; if (r !== '0px') radii[r] = 1; if (h !== 'none') shadows[h] = 1; }
  const kept = [...document.querySelectorAll('[data-handmade-ignore]')].map(e => e.dataset.handmadeIgnore || 'no reason given');
  return JSON.stringify({ issues, metrics: { width: W, picture, kept, height: document.documentElement.scrollHeight, words, unmeasured, cls: +s.cls.toFixed(4), lcp: Math.round(s.lcp), load: Math.round(nav.loadEventEnd || 0),
    requests: res.length + 1, bytes: Math.round(res.reduce((a, r) => a + (r.encodedBodySize || 0), nav.encodedBodySize || 0)), scripts: Math.round(res.filter(r => r.initiatorType === 'script').reduce((a, r) => a + (r.encodedBodySize || 0), 0)),
    font_sizes: Object.keys(sizes).length, faces: Object.keys(faces), text_colours: Object.keys(inks).length, grounds: Object.keys(grounds).length, spacing_values: Object.keys(spaces).length, radii: Object.keys(radii).length, shadows: Object.keys(shadows).length, controls: live.length, headings: heads.length } });
})
"""

FOCUS = r"""
(() => { const e = document.activeElement; if (!e || e === document.body) return 'null';
  const s = getComputedStyle(e), key = [s.outlineStyle, s.outlineWidth, s.outlineColor, s.boxShadow, s.borderColor, s.backgroundColor, s.textDecorationLine, s.color].join('|');
  const ring = s.outlineStyle !== 'none' && parseFloat(s.outlineWidth) >= 1;
  e.blur(); const r = getComputedStyle(e), rest = [r.outlineStyle, r.outlineWidth, r.outlineColor, r.boxShadow, r.borderColor, r.backgroundColor, r.textDecorationLine, r.color].join('|');
  e.focus({ preventScroll: true });
  return JSON.stringify({ n: e.tagName.toLowerCase() + ' "' + (e.innerText || e.getAttribute('aria-label') || '').trim().replace(/\s+/g, ' ').slice(0, 40) + '"', ok: ring || key !== rest }); })()
"""

MOTION = r"""
JSON.stringify(document.getAnimations().filter(a => a.playState === 'running' && a.effect && a.effect.getKeyframes().some(k => 'transform' in k || 'translate' in k || 'scale' in k || 'rotate' in k || 'left' in k || 'top' in k) && a.effect.getComputedTiming().duration > 100).map(a => a.effect.target ? a.effect.target.tagName.toLowerCase() + '.' + String(a.effect.target.className).split(' ')[0] : '?').slice(0, 5))
"""


class Socket:
    """The small part of a WebSocket client that the DevTools protocol needs."""

    def __init__(self, url: str) -> None:
        u = urllib.parse.urlparse(url)
        self.s = socket.create_connection((u.hostname or "127.0.0.1", u.port or 80), timeout=60)
        key = base64.b64encode(secrets.token_bytes(16)).decode()
        self.s.sendall((f"GET {u.path} HTTP/1.1\r\nHost: {u.hostname}:{u.port}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n"
                        f"Sec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n").encode())
        head = b""
        while b"\r\n\r\n" not in head:
            chunk = self.s.recv(1)
            if not chunk:
                raise ConnectionError("the browser closed the connection")
            head += chunk
        if b" 101 " not in head.split(b"\r\n", 1)[0]:
            raise ConnectionError("the browser refused the connection")

    def _read(self, n: int) -> bytes:
        out = bytearray()
        while len(out) < n:
            chunk = self.s.recv(min(n - len(out), 1 << 20))
            if not chunk:
                raise ConnectionError("the browser closed the connection")
            out += chunk
        return bytes(out)

    def _frame(self, op: int, data: bytes) -> None:
        mask, n = secrets.token_bytes(4), len(data)
        head = bytes([0x80 | op]) + (bytes([0x80 | n]) if n < 126 else bytes([0xFE]) + struct.pack(">H", n) if n < 65536 else bytes([0xFF]) + struct.pack(">Q", n))
        full = (mask * (n // 4 + 1))[:n]
        self.s.sendall(head + mask + (int.from_bytes(data, "big") ^ int.from_bytes(full, "big")).to_bytes(n, "big") if n else head + mask)

    def send(self, text: str) -> None:
        self._frame(1, text.encode())

    def recv(self) -> str:
        out = b""
        while True:
            a, b = self._read(2)
            n = b & 0x7F
            if n == 126:
                n = struct.unpack(">H", self._read(2))[0]
            elif n == 127:
                n = struct.unpack(">Q", self._read(8))[0]
            data = self._read(n)
            op = a & 0x0F
            if op == 8:
                raise ConnectionError("the browser closed the connection")
            if op == 9:
                self._frame(10, data)
                continue
            if op == 10:
                continue
            out += data
            if a & 0x80:
                return out.decode("utf-8", "replace")

    def close(self) -> None:
        self.s.close()


def find_browser(given: Optional[str]) -> Optional[str]:
    if given:
        return given if os.path.isfile(given) or shutil.which(given) else None
    env = os.environ.get("CHROME_PATH")
    if env and os.path.isfile(env):
        return env
    for n in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge", "chrome", "msedge", "brave-browser"):
        p = shutil.which(n)
        if p:
            return p
    pf = [os.environ.get(k, "") for k in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA")]
    places = [f"{h}/Applications/{a}.app/Contents/MacOS/{a}" for h in ("", os.path.expanduser("~"))
              for a in ("Google Chrome", "Chromium", "Microsoft Edge", "Brave Browser")]
    places += [os.path.join(d, *t) for d in pf if d for t in (("Google", "Chrome", "Application", "chrome.exe"), ("Microsoft", "Edge", "Application", "msedge.exe"))]
    return next((p for p in places if os.path.isfile(p)), None)


class Browser:
    def __init__(self, exe: str, extra: List[str]) -> None:
        self.dir = tempfile.mkdtemp(prefix="handmade-")
        self.p = subprocess.Popen([exe, "--headless=new", "--remote-debugging-port=0", f"--user-data-dir={self.dir}", "--no-first-run",
                                   "--no-default-browser-check", "--disable-extensions", "--disable-background-networking", "--disable-sync",
                                   "--mute-audio", "--hide-scrollbars", *extra, "about:blank"],
                                  stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        port_file, end = os.path.join(self.dir, "DevToolsActivePort"), time.time() + 30
        while time.time() < end:
            if self.p.poll() is not None:
                break
            try:
                with open(port_file, encoding="utf-8") as f:
                    lines = f.read().split("\n")
                if len(lines) >= 2 and lines[1]:
                    self.ws = Socket(f"ws://127.0.0.1:{lines[0]}{lines[1]}")
                    self.n, self.events = 0, []  # type: ignore[var-annotated]
                    return
            except (OSError, ConnectionError):
                pass
            time.sleep(0.1)
        self.close()
        raise RuntimeError("the browser didn't start (in a container it may need --chrome-flag=--no-sandbox)")

    def call(self, method: str, params: Optional[dict] = None, session: Optional[str] = None) -> dict:
        self.n += 1
        msg: Dict[str, Any] = {"id": self.n, "method": method, "params": params or {}}
        if session:
            msg["sessionId"] = session
        self.ws.send(json.dumps(msg))
        while True:
            r = json.loads(self.ws.recv())
            if r.get("id") == self.n:
                if "error" in r:
                    raise RuntimeError(f"{method}: {r['error'].get('message')}")
                return r.get("result", {})
            if "method" in r:
                self.events.append(r)

    def wait(self, method: str, session: str, seconds: float) -> bool:
        end = time.time() + seconds
        while time.time() < end:
            for e in self.events:
                if e["method"] == method and e.get("sessionId") == session:
                    self.events.remove(e)
                    return True
            self.call("Runtime.evaluate", {"expression": "0"}, session)
            time.sleep(0.05)
        return False

    def close(self) -> None:
        try:
            if hasattr(self, "ws"):
                self.call("Browser.close")
        except Exception:
            pass
        try:
            self.p.wait(5)
        except subprocess.TimeoutExpired:
            self.p.kill()
        shutil.rmtree(self.dir, ignore_errors=True)


def look(b: Browser, url: str, width: int, theme: str, stress: bool, shot: Optional[str], first: bool) -> Dict[str, Any]:
    ctx = b.call("Target.createTarget", {"url": "about:blank"})["targetId"]
    s = b.call("Target.attachToTarget", {"targetId": ctx, "flatten": True})["sessionId"]

    def ev(js: str) -> Any:
        r = b.call("Runtime.evaluate", {"expression": js, "returnByValue": True, "awaitPromise": True}, s)
        if "exceptionDetails" in r:
            raise RuntimeError(r["exceptionDetails"].get("exception", {}).get("description", "script failed")[:300])
        return r["result"].get("value")
    try:
        phone = width <= 480
        height = 844 if phone else 1024 if width <= 820 else 800
        for m in ("Page.enable", "Runtime.enable"):
            b.call(m, {}, s)
        b.call("Emulation.setDeviceMetricsOverride", {"width": width, "height": height, "deviceScaleFactor": 2 if phone else 1, "mobile": phone}, s)
        if phone:
            b.call("Emulation.setTouchEmulationEnabled", {"enabled": True}, s)
        b.call("Emulation.setEmulatedMedia", {"features": [{"name": "prefers-color-scheme", "value": theme}]}, s)
        b.call("Page.addScriptToEvaluateOnNewDocument", {"source": OBSERVE}, s)
        r = b.call("Page.navigate", {"url": url}, s)
        if r.get("errorText"):
            raise RuntimeError(f"{url}: {r['errorText']}")
        if not b.wait("Page.loadEventFired", s, 20):
            print(f"warning: {url} was still loading after 20 s; measured as it was", file=sys.stderr)
        ev("document.fonts.ready.then(() => new Promise(r => setTimeout(r, 400)))")
        if stress:
            ev(STRESS)
            ev("new Promise(r => setTimeout(r, 100))")
            out = json.loads(ev(f"{AUDIT}('stress')"))
        else:
            out = json.loads(ev(f"{AUDIT}('')"))
        if shot:
            size = b.call("Page.getLayoutMetrics", {}, s)["cssContentSize"]
            # walk the page once so lazy images load, then return to the top
            ev("(async () => { for (let y = 0; y < document.documentElement.scrollHeight; y += innerHeight) { scrollTo(0, y); await new Promise(r => setTimeout(r, 60)); } scrollTo(0, 0); await new Promise(r => setTimeout(r, 150)); })()")
            png = b.call("Page.captureScreenshot", {"format": "png", "captureBeyondViewport": True,
                                                    "clip": {"x": 0, "y": 0, "width": width, "height": min(size["height"], 16000), "scale": 1}}, s)["data"]
            with open(shot, "wb") as f:
                f.write(base64.b64decode(png))
        if first and not stress:
            missing, seen = [], set()
            for _ in range(25):
                for t in ("rawKeyDown", "keyUp"):
                    b.call("Input.dispatchKeyEvent", {"type": t, "key": "Tab", "code": "Tab", "windowsVirtualKeyCode": 9}, s)
                f = json.loads(ev(FOCUS))
                if not f:
                    break
                if f["n"] in seen:
                    continue
                seen.add(f["n"])
                if not f["ok"]:
                    missing.append(f["n"])
            if missing:
                out["issues"].append({"id": "C11", "sev": "P1", "msg": f"{len(missing)} control{'s' if len(missing) > 1 else ''} with no visible focus", "el": missing[0], "detail": ""})
            b.call("Emulation.setEmulatedMedia", {"features": [{"name": "prefers-color-scheme", "value": theme}, {"name": "prefers-reduced-motion", "value": "reduce"}]}, s)
            b.call("Page.reload", {}, s)
            b.wait("Page.loadEventFired", s, 20)
            ev("new Promise(r => setTimeout(r, 300))")
            moving = json.loads(ev(MOTION))
            if moving:
                out["issues"].append({"id": "MO5", "sev": "P1", "msg": "Still moving with reduced motion on", "el": moving[0], "detail": ""})
        return out
    finally:
        try:
            b.call("Target.closeTarget", {"targetId": ctx})
        except Exception:
            pass


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a: Any) -> None:
        pass


class Based(Quiet):
    """Serves the folder under a sub-path, the way a project site is hosted."""
    base = "/"

    def translate_path(self, path: str) -> str:
        return super().translate_path("/" + path[len(self.base):] if path.startswith(self.base) else "/__outside__" + path)


def pages_for(target: str, paths: Optional[str], base_path: str = "/") -> Tuple[List[Tuple[str, str]], Optional[http.server.ThreadingHTTPServer]]:
    if re.match(r"https?://", target):
        base = target if target.endswith("/") or "." in target.rsplit("/", 1)[-1] else target + "/"
        return ([(p, urllib.parse.urljoin(base, p)) for p in paths.split(",")] if paths else [("/", target)]), None
    if os.path.isfile(target):
        folder, names = os.path.dirname(os.path.abspath(target)), [os.path.basename(target)]
    elif os.path.isdir(target):
        folder = os.path.abspath(target)
        names = paths.split(",") if paths else sorted(
            os.path.relpath(os.path.join(d, f), folder).replace(os.sep, "/") for d, ds, fs in os.walk(folder)
            for f in fs if f.endswith(".html") and "node_modules" not in d)
        if len(names) > 30:
            print(f"note: checking the first 30 of {len(names)} pages; choose with --paths", file=sys.stderr)
            names = names[:30]
    else:
        raise SystemExit(f"error: {target} is not a folder, an HTML file or an http address")
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(type("Handler", (Based,), {"base": base_path}), directory=folder))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return [(n, f"http://127.0.0.1:{srv.server_address[1]}{base_path}{urllib.parse.quote(n)}") for n in names], srv


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(prog="render_check", description="Measure a finished page in the browser you already have")
    ap.add_argument("target", help="folder of HTML, an HTML file, or an http(s) address")
    ap.add_argument("--paths", help="comma-separated pages, relative to TARGET")
    ap.add_argument("--base", default="/", metavar="/PATH/", help="serve the folder under this path, for sites hosted in a sub-folder")
    ap.add_argument("--widths", default="320,390,768,1280", help="comma-separated widths in px (default %(default)s)")
    ap.add_argument("--theme", choices=("light", "dark", "both"), default="both")
    ap.add_argument("--stress", action="store_true", help="also fill short texts with long ones and see what breaks")
    ap.add_argument("--out", metavar="DIR", help="save screenshots and report.json here")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--fail-on", choices=list(SEV), help="exit 1 if any finding at or above this severity")
    ap.add_argument("--chrome", metavar="PATH", help="browser to use (default: Chrome, Chromium, Edge or Brave, or CHROME_PATH)")
    ap.add_argument("--chrome-flag", action="append", default=[], metavar="FLAG", help="extra browser flag, for example --chrome-flag=--no-sandbox")
    ap.add_argument("--version", action="version", version=f"render_check {VERSION}")
    a = ap.parse_args(argv)
    try:
        widths = [int(w) for w in a.widths.split(",")]
        if not widths or min(widths) < 200 or max(widths) > 4000:
            raise ValueError
    except ValueError:
        print("error: --widths takes numbers from 200 to 4000, for example 390,1280", file=sys.stderr)
        return 2
    exe = find_browser(a.chrome)
    if not exe:
        print("error: no Chrome, Chromium, Edge or Brave found\n  Nothing was installed or checked.\n  fix: install one, or pass --chrome PATH", file=sys.stderr)
        return 2
    pages, srv = pages_for(a.target, a.paths, "/" + a.base.strip("/") + "/" if a.base.strip("/") else "/")
    if a.out:
        os.makedirs(a.out, exist_ok=True)
    themes = ["light", "dark"] if a.theme == "both" else [a.theme]
    found: Dict[Tuple[str, str, str], Dict[str, Any]] = {}
    metrics: Dict[str, Dict[str, Any]] = {}
    try:
        b = Browser(exe, a.chrome_flag)
    except RuntimeError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    try:
        for name, url in pages:
            for theme in themes:
                for w in widths:
                    if theme == "dark" and w not in (min(widths), max(widths)):
                        continue
                    slug = re.sub(r"[^\w.-]+", "_", name.strip("/") or "index").replace(".html", "")
                    shot = os.path.join(a.out, f"{slug}-{w}-{theme}.png") if a.out else None
                    runs = [(False, shot)] + ([(True, None)] if a.stress and theme == themes[0] else [])
                    for stress, sh in runs:
                        r = look(b, url, w, theme, stress, sh, first=(w == max(widths) and theme == themes[0]))
                        if not stress and theme == themes[0]:
                            metrics.setdefault(name, {})[str(w)] = r["metrics"]
                        for i in r["issues"]:
                            key = (name, i["id"], re.sub(r"\d+", "#", i["msg"]))
                            hit = found.setdefault(key, {"page": name, "rule": i["id"], "severity": i["sev"], "message": i["msg"],
                                                         "element": i["el"], "detail": i["detail"], "widths": [], "themes": [], "stress": stress})
                            if SEV[i["sev"]] < SEV[hit["severity"]]:
                                hit["severity"] = i["sev"]
                            if w not in hit["widths"]:
                                hit["widths"].append(w)
                            if theme not in hit["themes"]:
                                hit["themes"].append(theme)
    except (RuntimeError, ConnectionError, OSError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    finally:
        b.close()
        if srv:
            srv.shutdown()
    items = sorted(found.values(), key=lambda f: (SEV[f["severity"]], f["page"], f["rule"]))
    report = {"version": VERSION, "target": a.target, "widths": widths, "themes": themes, "pages": len(pages), "findings": items, "metrics": metrics}
    if a.out:
        with open(os.path.join(a.out, "report.json"), "w", encoding="utf-8") as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
    if a.json:
        json.dump(report, sys.stdout, indent=2, ensure_ascii=False)
        sys.stdout.write("\n")
    else:
        n = len(pages)
        print(f"handmade render_check {VERSION}: {n} page{'' if n == 1 else 's'} at {', '.join(map(str, widths))} px, {' and '.join(themes)}")
        for f in items:
            where = f"{', '.join(map(str, f['widths']))} px" + ("" if len(f["themes"]) == len(themes) else f", {f['themes'][0]} only") + (", long text" if f["stress"] else "")
            print(f"[{f['severity']} {f['rule']}] {f['page']}: {f['message']}{' (' + f['detail'] + ')' if f['detail'] else ''}\n      {f['element'] or 'whole page'}, at {where}")
        if not items:
            print("Nothing found by these checks. Look at the page yourself too: they can't judge whether it is any good.")
        for name, per in metrics.items():
            m = per[str(max(widths))]
            print(f"\n{name}: {m['words']} words, {m['bytes'] / 1024:.0f} KB in {m['requests']} requests, {m['scripts'] / 1024:.1f} KB of script, CLS {m['cls']}, "
                  f"{m['picture']}% of the first screen is a picture, {m['font_sizes']} text sizes, {len(m['faces'])} face{'' if len(m['faces']) == 1 else 's'}, {m['text_colours']} text colours, {m['spacing_values']} spacing values, {m['radii']} radii, {m['shadows']} shadows")
            for why in m.get("kept", []):
                print(f"  skipped on purpose: {why}")
        if a.out:
            print(f"\nScreenshots and report.json are in {a.out}")
    if a.fail_on and any(SEV[f["severity"]] <= SEV[a.fail_on] for f in items):
        return 1
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        sys.exit(130)
