# Motion: a menu from a button

## ❌ Bad
```css
.menu { animation: open 400ms ease-in; }
.menu.closing { animation: close 400ms ease-in; }
@keyframes open { from { transform: scale(0); } to { transform: scale(1); } }
.menu-item { transition: all 0.3s; }
```
```js
if (isAnimating) return;           // presses are ignored while it moves
```
**Problems:** it starts slowly at the moment the eye checks for an answer, grows out of a point, comes from its own centre instead of the button, restarts when closed halfway, ignores presses, and animates whatever happens to change.

## ✅ Good
```css
.menu {
  transform-origin: var(--trigger-x) top;
  transition: transform 180ms var(--ease-out), opacity 180ms var(--ease-out);
}
.menu[data-state="closed"] {
  transform: scale(0.96); opacity: 0; pointer-events: none;
  transition-duration: 130ms;
}
:root { --ease-out: cubic-bezier(0.23, 1, 0.32, 1); }
@media (prefers-reduced-motion: reduce) { .menu[data-state="closed"] { transform: none; } }
```
```js
menu.dataset.state = open ? "open" : "closed";   // state changes on the press; motion only shows it
```
**Why it's better:** a transition turns around from wherever it is, the exit is shorter, it grows from the button, and the click behind a closing menu goes through. Opened from the keyboard forty times an hour, it should have no motion at all: add `data-instant` for that path.
