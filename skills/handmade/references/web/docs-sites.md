# Documentation sites

Docs are part of the product. Most users meet your docs when they're stuck. Help them in under a minute.

## Structure (Diátaxis)
Separate four kinds of page. Don't blend them:
- **Tutorials:** learning by doing, for beginners. "Build your first X in 5 minutes."
- **How-to guides:** goal-oriented recipes. "Sync snippets across Macs."
- **Reference:** exhaustive and accurate (CLI flags, config keys, API, shortcuts). Generate it from source where possible so it never drifts.
- **Explanation:** concepts and why ("How Stash stores your data").

## Must-haves
- **Quickstart that works**: install → first success in ≤ 2 minutes, with copy-pasteable commands tested in CI.
- **Search** (⌘K / Ctrl+K), typo-tolerant, with results grouped by section. Use Pagefind, Algolia DocSearch or similar.
- Left nav (stable, collapsible), on-page TOC, prev/next links, breadcrumbs.
- Code blocks: syntax highlighting, a copy button (copy excludes `$` prompts and output), language and OS tabs (macOS / Windows / Linux, npm / pnpm / bun) that remember the choice.
- Callouts used sparingly: Note, Warning (data loss or security), Tip. Not 5 per page.
- Versioned docs if users run old versions, with a visible version switcher and a banner on outdated pages.
- "Edit this page" link, last-updated date, feedback ("Was this helpful?" plus a link to an issue).
- Deep-linkable headings (anchor on hover). Stable URLs with redirects when pages move.
- Changelog page and RSS. Troubleshooting page built from real support questions.
- `llms.txt` / markdown versions of pages so agents can read your docs.

## Writing
- Second person, present tense, active voice. Task first, then explanation.
- One idea per paragraph. Short sentences. Show the command or code before describing it.
- Real examples with realistic values (not `foo`/`bar` when it hurts understanding). Show expected output.
- Name UI elements exactly as they appear (bold), shortcuts as `⌘K` with Windows/Linux equivalents.
- No "simply", "just", "easy", "obviously" (anti-slop and unkind to stuck users).

## Visual
- Readable measure (65–80 characters), body 16–17 px, generous line-height, a distinct but calm accent.
- Light and dark mode. Screenshots match the current UI version, and have crisp light and dark variants or neutral framing.
- Fast: static generation (Astro Starlight, Docusaurus, VitePress, Mintlify, Nextra). No layout shift.

## Flag in review
- Quickstart commands that fail; outdated screenshots; reference pages written by hand that disagree with `--help`.
- Pages that mix tutorial and reference; walls of callouts; no search; broken anchors; filler intros ("In this comprehensive guide, we will delve…").
