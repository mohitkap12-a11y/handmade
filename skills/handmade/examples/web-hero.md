# Website — product hero

## ❌ Bad (classic AI slop)
```html
<section class="bg-gradient-to-br from-purple-600 via-pink-500 to-orange-400 text-center py-32">
  <span class="rounded-full bg-white/20 px-3 py-1">✨ Introducing Stash 2.0 🚀</span>
  <h1 class="text-7xl font-extrabold bg-clip-text text-transparent bg-gradient-to-r from-white to-purple-200">
    Supercharge Your Productivity
  </h1>
  <p>Unlock the power of seamless clipboard management with our cutting-edge, AI-powered solution.</p>
  <button>Get Started</button> <button>Learn More</button>
  <p>⭐⭐⭐⭐⭐ Trusted by 50,000+ teams worldwide</p>
</section>
```
**Problems:** the headline could describe any product. Gradient on gradient, emoji badges, vague verbs, "AI-powered" with no meaning, a fabricated social-proof number, two CTAs that don't say what happens, and no product visible.

## ✅ Good
```html
<section class="hero">
  <div class="hero-copy">
    <h1>Everything you copy, searchable in one keystroke.</h1>
    <p>Stash lives in your Mac's menu bar and keeps your clipboard history private and on-device.
       Press <kbd>⌥</kbd><kbd>Space</kbd>, type two letters, paste.</p>
    <a class="btn-primary" href="/download/mac" data-os-aware>Download for macOS</a>
    <span class="meta">Free for macOS 14 and later. 6 MB, Apple silicon and Intel.</span>
    <a class="secondary" href="https://github.com/…/stash">View source on GitHub</a>
  </div>
  <video class="hero-shot" src="/media/stash-search.mp4" poster="/media/stash-search.avif"
         autoplay muted loop playsinline width="1280" height="800"
         aria-label="Typing 'inv' in Stash finds an invoice number copied last week"></video>
</section>
```
**Why it's better:** a specific job in the headline, a concrete interaction in the subhead, and one real action that matches the visitor's OS. The facts people check (price, requirements, size, source) sit next to the button, and the product itself is the visual. No invented numbers. Distinctiveness comes from the real UI and the restrained typography set in DESIGN.md.
