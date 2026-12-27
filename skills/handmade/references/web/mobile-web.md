# Websites and web apps on a phone

A layout that fits isn't the same as one that feels right. These are what separate the two. IDs refer to `review-checklist.md`.

## Screen and keyboard

- **MW1 Height:** `100vh` is taller than the visible screen while the browser bar shows, so a bottom button hides behind it. Use `100svh` for things that must fit, `100dvh` for panels that follow the bar.
- **MW2 Input size:** fields under 16 px make iOS Safari zoom in on focus and stay there. Set 16 px on phones.
- **MW3 Edges:** with `viewport-fit=cover`, pad fixed bars with `env(safe-area-inset-bottom)`.
- The keyboard covers half the screen. The focused field and its submit button stay visible. Set `inputmode`, `enterkeyhint` and `autocomplete`.
- Never block zoom.

## Touch

- **MW4 Targets:** at least 44 px in both directions, or 24 px with clear space around. Grow the hit area with padding, not the icon.
- **MW5 Hover:** put hover styles inside `@media (hover: hover) and (pointer: fine)`. On touch they stick after a tap. Nothing may exist only on hover.
- Show a press at once with `:active`. Set `touch-action: manipulation`, and replace the grey tap flash rather than only removing it.
- `overscroll-behavior: contain` on drawers and dialogs, so the page behind stays still.
- Swipes always have a visible alternative, and leave the edges to the browser's back gesture.
- Put main actions within reach of a thumb. Destructive ones apart from them.

## Nothing jumps

**MW6.** Content that moves after it appears causes wrong taps. Find it before you fix it:

1. Record with a slow connection, an empty cache, at 390 and 1440 px.
2. Read the browser's layout-shift entries. They name the element that **moved**, not the one that pushed it. Look above it.
3. Sort by harm: a tap lands on the wrong thing, then the reader loses their line, then a small jitter.

| Cause | Fix |
|---|---|
| Image, video, ad or embed without a size | `width` and `height`, or `aspect-ratio` |
| Web font swapping | Preload it and match the fallback with `size-adjust` |
| Skeleton of the wrong height | Same box as the final content, same number of lines |
| Banner inserted at the top | Reserve its place, or overlay it |
| Border or bold text on hover | Reserve the border. Use `outline` or `box-shadow` |
| Scrollbar appearing | `scrollbar-gutter: stable` |
| Count or spinner that changes a button's width | Fixed width, tabular numbers |

## Speed on real phones

- Test on a mid-range Android phone, or a 4× slowed CPU, on a slow connection.
- Ship less JavaScript before the first tap. Images at the size they're shown.
- Give `theme-color` a value for light and dark.
- An installable web app needs icons, a name, a start page, and something useful when offline.

## Check on a device

A resized desktop window has no keyboard, no notch, no thumb and no slow radio. If you couldn't use a real phone, say so.
