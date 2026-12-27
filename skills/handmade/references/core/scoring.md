# Scoring a review

A score is for comparing the same product before and after. It is not a grade to publish on its own, and two products with different surfaces can't be compared by it.

## How it is worked out

1. Pick the checklist sections for the detected surfaces (`review-checklist.md`). Drop checks that can't apply, and list them.
2. Mark each check **pass** (1), **partial** (0.5) or **fail** (0), with the evidence. Partial means it holds in some places and not in others.
3. Weigh by severity: P0 counts 4, P1 counts 3, P2 counts 2, P3 counts 1.
4. Score = points earned ÷ points possible × 100, rounded.

State beside the score: the version of Handmade, how many checks, how many of each result, what was read, what was run, and who reviewed it. A code-only review says so. **Only compare scores taken with the same checklist version and the same checks.**

A failed P0 is listed above the score. No score makes up for lost data.

## Two more lenses, when asked

**Can people use it?** Walk one real task and mark each of the ten usability heuristics (Nielsen) from 0, absent, to 4, nothing to add: status is visible, speaks the user's language, control and undo, consistent, prevents errors, recognition over recall, quick for experts, nothing unneeded, helps recovery, help where needed.. Give the screen or line that earned each low mark.

**How heavy is it?** At each decision point, count what the person must hold in mind. Up to four is comfortable. Beyond that, look for a default, a grouping, or a step that can wait. Watch for information needed on one screen and shown on another.

## Walk it as someone

Do the main task once as each of these who apply, and note where they stop:

- **First-timer:** arrives with no context, reads only headings and buttons
- **Expert:** does this forty times a day, never touches the mouse
- **Interrupted:** leaves halfway, comes back tomorrow on a phone
- **Keyboard and screen reader user:** needs order, names and announcements
- **Worst day:** slow network, small old phone, one hand, something already went wrong

Say what they were trying to do, where they stopped, and what they'd have needed to see.

## After the score

Name the three fixes that would raise it most, and what each is worth. If the score fell, say so first.
