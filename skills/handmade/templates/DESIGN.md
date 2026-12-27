# DESIGN.md — <Product name>

> The single source of truth for how this product looks, sounds and behaves. Agents: read this before building any UI, page, copy or CLI output. Specific beats generic. If a section is empty, ask the user. Don't invent.

## 1. Product
- **What it is (one sentence, no adjectives):**
- **Who uses it, and in what moment:** (e.g. "developers mid-task, in the menu bar, for 5–10 seconds at a time")
- **The job it does better than anything else:**
- **Surfaces:** (macOS menu bar app / full-window app / iOS / website / CLI / TUI / email …)
- **Platforms & minimums:** (macOS 14+, iOS 17+, Windows 10+, evergreen browsers, Python 3.10+ …)

## 2. Personality
- **Is:** 3 adjectives (e.g. calm, precise, quick)
- **Is not:** 3 anti-adjectives (e.g. playful, salesy, loud)
- **If it were a physical object:** (e.g. "a good mechanical pencil")

## 3. References — steal from these
| Product | What to take | What NOT to take |
|---|---|---|
| e.g. Raycast | keyboard-first command palette, instant open | marketing gradients |
| | | |
| | | |

## 4. Platform stance
- Native conventions we follow strictly:
- Where we deliberately deviate, and why:

## 5. Visual tokens
- **Type:** UI font (system / named family) · display font for web (if any) · scale (e.g. 12/13/15/20/28) · weights used
- **Color:** background, surface, text primary/secondary, accent (one), success/warning/danger. Light + dark values. Contrast checked.
- **Spacing scale:** (4-pt: 4, 8, 12, 16, 24, 32, 48)
- **Radius:** (e.g. 6 controls / 10 cards / 0 tables)
- **Elevation:** (when shadows are allowed, if ever)
- **Iconography:** (SF Symbols weight / Lucide 1.5 px / custom), never emoji as icons
- **Motion:** durations (fast 150 ms / base 220 ms), easing, what animates and what never does; reduced-motion behavior
- **Density:** (compact desktop rows 24–28 pt / comfortable)

## 6. Signature detail
One memorable, specific thing that makes this product recognisable (e.g. "the menu bar icon fills like a clipboard as items accumulate"). Only one.

## 7. Voice & copy
- Tone in UI vs website vs CLI:
- Capitalization: (macOS Title Case menus/buttons; sentence case elsewhere)
- Words we use / words we never use:
- Error message pattern: "Couldn't {action}. {Reason}. {Next step}."
- Numbers, dates, units format:

## 8. Glossary (one word per concept, everywhere)
| Concept | Our word | Never call it |
|---|---|---|
| | | |

## 9. Interaction commitments
- Undo for: (delete, move, rename …) · Confirm only for: (…)
- Keyboard shortcuts owned by the product:
- Things that must feel instant (< 100 ms):
- Offline / permission behavior:

## 10. Do / Don't (product-specific)
- Do:
- Don't:

## Kept on purpose
Looks a reviewer might question, and why they stay (IDs from `ai-tells.md`):
- 

## Learned
Corrections, dated, in the owner's words. Added by `/handmade:ux-learn`.
- 

## Direction log
What was chosen before and what was rejected, so the next direction isn't the same one.
- 

## 11. Accessibility commitments
Contrast ≥ 4.5:1 · full keyboard · VoiceOver/screen reader labels · reduced motion · Dynamic Type/zoom 200%.

_Last reviewed: YYYY-MM-DD_
