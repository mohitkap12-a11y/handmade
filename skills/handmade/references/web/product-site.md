# Product Websites (landing pages, download pages, docs for your tools)

Purpose of a tool's website: in ~5 seconds a visitor knows **what it is, who it's for, why it's better, and how to get it** — then can verify with real proof.

## Page structure that works for a tool (adapt, don't template-copy)
Other jobs need other shapes: see `../design/page-shapes.md`. Decide the direction first with `../design/direction.md`.
1. **Hero**: product name + one concrete sentence of what it does ("Search everything you've copied, instantly, from the menu bar."). Primary CTA = the real action (Download for macOS / `brew install x` / Open app). Secondary = docs or demo. Real product screenshot or short muted looping video at actual UI scale.
2. **Proof of the core job**: 2–4 sections, each = one capability shown with a real screenshot/GIF + a specific sentence. Show, don't adjective.
3. **Details power users check**: keyboard shortcuts, privacy (what data leaves the machine), system requirements (macOS 14+, Apple silicon/Intel, Windows/Linux builds), file size, open source link, changelog.
4. **Pricing** (if any): plain table, what's free, what's paid, license terms, refund policy. No dark patterns, no fake "limited time".
5. **FAQ** answering real objections (permissions, uninstall, data storage, updates).
6. **Footer**: changelog, docs, GitHub, contact/support email, privacy policy, terms, press kit.

## Download/install UX
- Detect OS and architecture; make the matching download the primary button; list all others underneath (macOS Universal/Apple silicon, Windows x64/ARM, Linux .deb/.rpm/AppImage, Homebrew/winget/scoop/apt commands).
- Show version, release date, size, min OS. Link to release notes.
- Install commands in copyable code blocks (copy button, no `$` prompt in copied text).
- After click: a "thanks / next steps" state (how to open, drag to Applications, first-run permissions) instead of nothing.
- Signed & notarized builds; never instruct users to disable Gatekeeper.

## Visual design (also read core/anti-slop.md)
- Distinct but restrained: one accent color, one or two typefaces chosen on purpose, consistent spacing scale, real grid.
- Product UI is the hero visual. Crisp @2x screenshots in a realistic window frame or none; same light/dark as site theme; no fake 3D tilted mockups by default.
- Typography: body 16–18 px, line-height 1.5–1.7, measure 60–75 characters; clear heading scale (≤ 4 sizes).
- Dark mode support via `prefers-color-scheme` if the product audience lives in dark mode (dev tools) — tested, not inverted.
- Motion minimal: one authored moment at most, content visible without it (`../core/motion.md`); no scroll-jacking; respect `prefers-reduced-motion`.

## Performance (budget)
- LCP < 2.5 s, INP < 200 ms, CLS < 0.1 on mobile 4G. Aim for static/SSG pages.
- Images: AVIF/WebP, explicit `width`/`height`, `loading="lazy"` below the fold, `fetchpriority="high"` on hero image, responsive `srcset`.
- Videos: compressed MP4/WebM, `muted playsinline loop`, poster image, don't autoplay large files on mobile/data-saver.
- Fonts: ≤ 2 families, subset, `font-display: swap`, preload the one used above the fold; fallback metrics matched to avoid CLS.
- Minimal JS on marketing pages; no heavyweight trackers; third-party scripts deferred.

## SEO & sharing basics
- Unique `<title>` (Product — what it does) and meta description per page; canonical URL.
- Open Graph + Twitter card image (1200×630, real product shot, readable text).
- Semantic headings; structured data (`SoftwareApplication`) for apps; sitemap.xml, robots.txt.
- Fast, accessible pages rank better — the UX work is the SEO work.
- Clean URLs; 404 page that helps (search, links home/docs).

## Trust
- Real testimonials only (named, with permission) or none. Real download counts/GitHub stars only if true and current.
- Privacy statement in plain words ("Everything stays on your Mac. No analytics." — only if true).
- Clear contact/support path; changelog shows the product is alive.

## Docs pages
- Left nav, on-page TOC, search (⌘K), copy buttons on code, last-updated date.
- Start with a quickstart that works in < 2 minutes.
- Every page answers one task; examples before reference.
