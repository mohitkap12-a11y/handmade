# Motion

Good motion is mostly the decision not to animate. Read this before adding a transition, and when something "feels off".

## The gate

Ask in this order. Stop at the first no.

1. **How often will one person see it?**

| Seen | Verdict |
|---|---|
| Over 100 times a day, or started from the keyboard (palettes, shortcuts, tab switching) | No animation |
| Tens of times a day (hover, list navigation, toggles) | Colour or opacity only, 100 ms or less |
| Now and then (dialogs, drawers, toasts) | Standard motion, values below |
| Once or rarely (first run, a finished milestone) | Room for something authored |

2. **What is it for?** It must be one of these: it answers a press, it shows where something came from or went, it makes a state change readable, it stops content from jumping, or it explains how a thing works. "It looks nice" is not on the list.
3. **Is it in budget?** If it only works slowly, it doesn't belong in an interface.
4. **Does it help here?** People reading figures don't want the figures to move.

## Values

| Element | Enter | Exit |
|---|---|---|
| Press feedback | 100 to 160 ms, scale 0.97 | same |
| Tooltip | 125 to 200 ms, none when moving between neighbours | 75 to 100 ms |
| Menu, popover, select | 150 to 250 ms | 100 to 150 ms |
| Dialog, drawer, sheet | 200 to 400 ms | 150 to 250 ms |
| Row added or removed | 150 to 250 ms | 150 to 200 ms |

- **Ease out, both ways.** Entering and leaving both start fast: `cubic-bezier(0.23, 1, 0.32, 1)`. Leaving is about a quarter shorter. Ease-in delays the first frames, which is exactly when the eye is checking whether the press worked.
- **Ease in-out** only for something that travels from one on-screen place to another: `cubic-bezier(0.77, 0, 0.175, 1)`.
- **Android is the exception.** Material's own accelerate curve for things leaving the screen is the platform's convention. Use the platform's motion tokens there, and the system's own transitions on macOS and iOS.
- **Never from nothing.** Start at 0.95 with opacity 0, not at `scale(0)`. Nothing real appears from a point.
- **From where it was opened.** A popover grows from its trigger: set `transform-origin`. A dialog has no trigger position, so it stays centred.
- **One entrance per container.** Either the panel moves or its rows do. Stagger 30 to 60 ms, for six items at most.

## Interruptible

People change their mind halfway. Every open must reverse from where it is.

- Use transitions between two states for anything that can be toggled. Keyframes always restart from frame one, so keep them for spinners and one-time entrances.
- State changes on the press, not when the animation ends. Never lock a button with an `isAnimating` flag.
- When an overlay starts to close, give it `pointer-events: none`, so the click behind it goes through.
- Cancel old timers on each change, and check the current state before removing an element.
- Test it: open and close five times in a second. It must end in the state of the last press, with focus in the right place.

## Gestures

- The object follows the finger one to one, from the point where it was grabbed.
- On release, continue at the finger's speed. A fixed duration that starts from zero feels like a stop.
- Dismiss on distance or on speed, whichever comes first. A quick flick counts.
- Past a limit, resist more and more. Don't stop dead.
- Handle `pointercancel`, use pointer capture, and always offer the same result without the gesture.

## Smooth

- Animate `transform` and `opacity`. Animating `width`, `height`, `top` or `margin` makes the browser lay out the page again on every frame. A collapsing row is the usual exception: keep it short and test it with a long list.
- Name the properties. `transition: all` animates whatever changes next, including things nobody meant to.
- Keep an animated blur under 20 px. Safari pays the most for it.
- Judge it on a mid-range phone. A budget of 8 ms a frame at 120 Hz is half what a laptop at 60 Hz suggests.
- `will-change` comes last, on an element you have seen stutter.

## Reduced motion

Reduced means gentler, not broken. Keep opacity and colour, drop movement, zoom and parallax. Turn off autoplay. Gate hover movement with `@media (hover: hover) and (pointer: fine)` so it doesn't stick on touch.

```css
@media (prefers-reduced-motion: reduce) {
  .sheet { transition: opacity 150ms ease-out; transform: none; }
}
```

## Taking motion out

Before you delete a transition, check what depends on it: an `onTransitionEnd` that unmounts the element, a delay in JavaScript that matches the duration, a test that waits for it. Remove both halves.

## Words for it

Naming an effect gets you the right one: **fade**, **slide**, **scale in**, **pop** (small overshoot), **reveal** (uncovered by a mask), **crossfade**, **morph** (one shape becomes another), **shared element** (the thumbnail becomes the header), **stagger** (one after another), **spring** (settles by physics), **rubber band** (resists past the end), **scrub** (tied to scroll position), **parallax**, **origin-aware** (grows from its trigger).
