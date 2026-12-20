# Web App & Interactive UI Rules (also applies to Electron/Tauri renderers)

Aligned with Vercel's Web Interface Guidelines, WCAG 2.2 AA and Core Web Vitals. For an exhaustive line-by-line pass, also fetch the latest Vercel guidelines if network is available: https://raw.githubusercontent.com/vercel-labs/web-interface-guidelines/main/command.md

## Interactions
- Use `<button>` for actions, `<a href>` for navigation (so ⌘/Ctrl-click, middle-click, copy link work). Never `div onClick`.
- Hit targets ≥ 24 px (44 px on touch); expand with padding/pseudo-elements, not by enlarging visuals.
- Hover states on pointer devices only (`@media (hover: hover)`); always a pressed/active state.
- Async actions follow core/interaction-feedback.md §2: disable + inline spinner on the trigger, keep label width stable, idempotent requests.
- Optimistic UI with rollback for reversible mutations; undo toast for deletes.
- Keyboard: Enter submits, Esc closes overlays, arrow keys inside menus/listboxes/tabs, ⌘/Ctrl+K command palette for apps with many actions.
- Don't hijack browser shortcuts (⌘F, ⌘L, ⌘R) or scrolling. Back button must work (URL reflects state: filters, tabs, pagination, selected item).
- Deep-linkable state; refresh preserves where the user is.
- Prevent accidental navigation with unsaved changes (`beforeunload` only when truly dirty).

## Forms
- Visible `<label>` for every input; correct `type`, `inputmode`, `autocomplete` (`email`, `one-time-code`, `current-password`, `new-password`).
- Allow paste everywhere; no `maxlength` that silently truncates; trim whitespace server-side.
- Errors inline, specific, linked via `aria-describedby`; focus first error on submit; keep input values.
- Submit stays enabled; show spinner on submit; disable only while submitting.
- Long forms: autosave or warn on leave; group with fieldsets; mark optional (not required) fields.
- Inputs ≥ 16 px font on mobile to prevent iOS zoom.

## Layout & visual
- Responsive from 320 px to ultrawide; content max-width; no horizontal scroll; test with long strings and localization (+30% length).
- Use a spacing scale and type scale (CSS variables / tokens); align to a grid; optical alignment for icons.
- Layout shift = bug: reserve space for images, ads, embeds, async content; skeletons match final layout.
- `tabular-nums` for numbers that change or align in tables.
- Truncation with `text-overflow: ellipsis` + full text via `title`/tooltip; `min-width: 0` on flex children.
- Dark mode via tokens; `color-scheme: light dark` so form controls & scrollbars match; set `<meta name="theme-color">`.
- Sticky headers shouldn't eat > ~15% of viewport; `scroll-margin-top` for anchored headings.
- Safe areas: `env(safe-area-inset-*)` for full-bleed on notched devices.

## Feedback & states
- Toasts: `aria-live="polite"`, pause on hover/focus, dismissible, don't stack infinitely, never the only record of an error.
- Loading: skeleton for known layout, spinner inside the control for actions, progress bar for uploads with %/size/Cancel.
- Empty / error / offline states designed (see core/states-and-copy.md). Detect offline (`navigator.onLine` + failed fetch) and queue or explain.
- Confirm destructive irreversible actions with explicit verb buttons; prefer undo.

## Motion
- 150–250 ms for UI transitions; animate `transform`/`opacity` only (GPU-friendly); no layout-thrashing animations.
- `prefers-reduced-motion: reduce` → disable non-essential motion.
- Interruptible: user input cancels running animations; no animation blocks interaction.

## Performance
- Core Web Vitals budget: LCP < 2.5 s, INP < 200 ms, CLS < 0.1.
- Code-split by route; lazy-load heavy widgets; avoid re-render storms (memoize, virtualize lists > ~200 rows).
- Debounce search inputs (~200–300 ms) and cancel stale requests (`AbortController`).
- Cache: SWR/stale-while-revalidate; show cached data instantly, refresh in background.
- Preconnect to critical origins; avoid request waterfalls.
- Measure on mid-range Android + throttled network, not just a MacBook Pro.

## Content & copy
- Real copy, sentence case, verbs on buttons, specific errors (core/states-and-copy.md).
- Dates/numbers/currency formatted with `Intl.*` in the user's locale; relative times with absolute on hover.
- Curly quotes and proper `…`; non-breaking spaces between number and unit (`10&nbsp;MB`).

## Security-as-UX
- Never put secrets/tokens in URLs. Mask secrets in UI with reveal + copy buttons.
- Clear session-expiry handling: preserve work, re-auth inline, resume action.
