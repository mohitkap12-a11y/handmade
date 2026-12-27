---
name: ux-motion
description: Review, add, fix or remove animation - decide what should move at all, set durations and curves, make it interruptible and smooth, respect reduced motion. Use for transitions, gestures, springs, "feels sluggish", "janky animation", "add some motion", "what is this effect called".
argument-hint: "[review | add | fix | remove | name] [where]"
---

# /ux-motion

Ask: $ARGUMENTS (default: `review`)

Load `${CLAUDE_SKILL_DIR}/../handmade/references/core/motion.md`. Every value comes from there or from the project's own motion tokens.

- **review:** list every transition, animation and gesture in scope with file and line, how often it is seen and what it's for. Report the ones that fail the gate, the values or the interruption test. Read-only.
- **add:** find the places where content jumps, appears from nowhere or gives no answer to a press. Suggest at most five, each with its purpose, trigger, duration and curve. Reject the rest and say why. Build after a yes.
- **fix:** name the cause before changing code: wrong property, wrong curve, keyframes where a transition belongs, a guard that blocks input. Test by opening and closing it five times in a second, and with reduced motion on.
- **remove:** find what depends on the animation (end events, matching timers, tests) and take out both halves.
- **name:** give the right word for the effect described, the closest alternative, and how they differ.

Prefer removing to adding. On Apple platforms and Android, use the system's own transitions before a custom one.
