# Website: the tasteful default

## ❌ Bad (nothing is wrong with any single part)
```html
<body style="background:#F5F1E8; font-family:Inter">
  <p class="eyebrow">CLIPBOARD, REIMAGINED</p>
  <h1 style="font-family:Fraunces">Your clipboard, <em style="color:#C4643B">remembered.</em></h1>
  <p>Quietly keeps what you copy. No clutter. No noise. Just calm.</p>
  <a>Get started →</a>
  <div class="stats"><b>12k</b> clips <b>0.3s</b> search <b>100%</b> private</div>
  <p class="eyebrow">HOW IT WORKS</p>
  <div class="cards">
    <article><i class="tile">◎</i><h3>01 Capture</h3><p>Everything you copy, kept.</p></article>
    <article><i class="tile">◎</i><h3>02 Find</h3><p>Search that keeps up.</p></article>
    <article><i class="tile">◎</i><h3>03 Paste</h3><p>Back where you need it.</p></article>
  </div>
</body>
```
**Problems:** cream, serif and clay (A1), a label above each heading (A3), one accented word (A4), a stat strip with numbers nobody can check (A13), three equal cards with icon tiles (A7) numbered as if they were steps (A8), a negation run that praises itself (A20). Swap the name for a notes app and nothing needs to change.

## ✅ Good (the same product, built from what it does)
```html
<main class="stash">
  <h1>Stash finds what you copied last Tuesday</h1>
  <p>It keeps the last 90 days of your Mac's clipboard, on your Mac only.</p>
  <form role="search">
    <label for="q">Try it on a sample week</label>
    <input id="q" type="search" autocomplete="off">
  </form>
  <ol class="days">
    <li><h2>Tuesday</h2>
      <ul><li><time datetime="10:14">10:14</time> Invoice 4471, from Mail</li> …</ul></li>
    …
  </ol>
  <a class="action" href="/download/mac">Download for Mac, free</a>
</main>
```
**Why it's better:** the page has the shape of the thing, a week of copied items you can search, so the first screen is also the demo. The headline names a real moment. The limits (90 days, this Mac only) are the proof. Type and colour come from `DESIGN.md`, not from habit.
