# Accessibility (all surfaces)

Accessibility = quality for everyone (keyboard users, low vision, bright sunlight, tired eyes). Treat failures as P1 unless noted.

## Universal
- **Keyboard**: every action reachable and operable without a pointer; logical focus order; visible focus indicator; no keyboard traps; Esc closes transient UI.
- **Contrast**: text ≥ 4.5:1 (≥ 3:1 for large text and UI component boundaries/icons). Check both light and dark themes. Never rely on placeholder-gray for meaningful text.
- **Color is never the only signal**: pair red/green with icon/text/shape (also for terminal output).
- **Text scales**: respect system font size / browser zoom to 200% without clipping or horizontal scroll (web: reflow at 320 px).
- **Motion**: honour Reduce Motion / `prefers-reduced-motion`; nothing flashes > 3×/s; no auto-play motion without pause.
- **Targets**: pointer targets ≥ 24×24 px (web, WCAG 2.2), comfortable ≥ 28 pt in macOS toolbars; spacing between adjacent destructive and safe actions.
- **Timing**: no time limits on reading/typing unless essential; toasts with actions stay while focused/hovered.
- **Names**: every icon-only control has an accessible name that says the action ("Delete snippet", not "trash icon").
- **Errors** announced to assistive tech, associated with their field.

## macOS (SwiftUI)
- `accessibilityLabel` on every icon-only `Button`/`Image`; `.accessibilityHidden(true)` on decorative images.
- Group related content: `.accessibilityElement(children: .combine)` for list rows so VoiceOver reads one sensible sentence.
- `accessibilityValue`, `accessibilityHint` sparingly; `accessibilityAddTraits(.isSelected)` for custom selection.
- Custom controls: `accessibilityRepresentation { Toggle(...) }` or proper `accessibilityAction`s.
- Use semantic colors (`Color.primary`, `.secondary`, `Color(nsColor: .labelColor)`) and system fonts (`.font(.body)`) so Increase Contrast, Dark Mode, and accent color just work.
- Check `@Environment(\.accessibilityReduceMotion)`, `\.colorSchemeContrast`, `\.accessibilityReduceTransparency` (important for materials / Liquid Glass — provide opaque fallback).
- Full Keyboard Access: custom views need `.focusable()` and handle `onKeyPress` (macOS 14+).
- Test with VoiceOver (⌘F5) and Accessibility Inspector.

## Web
- Semantic HTML first: `<button>` for actions, `<a href>` for navigation, `<label for>` on inputs, landmarks (`header`, `nav`, `main`, `footer`), one `h1`, ordered headings.
- No `div onClick`. If unavoidable: `role`, `tabindex="0"`, Enter/Space handlers.
- `:focus-visible` styles; never `outline: none` without replacement.
- `alt` on meaningful images, `alt=""` on decorative; SVG icons `aria-hidden="true"` when labelled by text.
- `aria-live="polite"` for toasts/async status; `aria-busy` on loading regions; `aria-invalid` + `aria-describedby` for field errors.
- Dialogs: focus trap, return focus on close, `aria-modal`, Esc to close (prefer native `<dialog>`).
- `lang` attribute; skip link on content sites.
- Test: keyboard-only, axe/Lighthouse, VoiceOver + Safari, 200% zoom.

## Terminal
- Never rely on color alone; use symbols/words (✓/✗, "error:", "warning:").
- Respect `NO_COLOR`, `--no-color`, `TERM=dumb`; offer `--plain`/`--json` for screen readers and scripts.
- Avoid spinners/animations when not a TTY or when `CI` is set; avoid excessive redraw (screen readers re-read).
- Don't encode meaning only in box-drawing layout; ensure linear reading order makes sense.
- Unicode symbols: provide ASCII fallback when the terminal/locale can't render them (Windows legacy console, `LANG=C`).
