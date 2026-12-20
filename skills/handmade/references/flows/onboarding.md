# Onboarding & first run

Goal: the user gets the product's core value as fast as possible, then learns the rest in context.

## Principles
- **Time to first value** is the metric. Measure the steps from install or open to the moment the product does its job once. Cut steps.
- **Show, then ask.** Let people experience something before asking for accounts, permissions or payment, whenever the product allows it.
- **Learn by doing.** Use one guided first action instead of a slideshow. Show tips in context the first time a feature appears, and never again after it's dismissed.
- **Every step is skippable** except the ones the product truly can't work without. Explain why those are needed.
- **Pre-fill smart defaults**: detect the system language, theme, time zone and existing files. Ask only what can't be inferred.

## Patterns by surface
- **macOS menu bar app:** 1 small window, ≤ 3 steps: what it does (one sentence plus a real screenshot) → required permission with a deep link and live status that turns green when granted → "Launch at login?" toggle plus the global shortcut. End by pointing at the menu bar icon.
- **macOS/Windows/Linux full app:** open to a useful state. Use a sample document or project, or an empty state with one primary action. A welcome window (like Xcode's) with recent items and create/open works for document apps.
- **iOS:** no 5-screen carousel. At most one welcome screen with the value proposition, then the real UI with a contextual first action. Sign in only when needed (offer Sign in with Apple and passkeys).
- **Web app:** sign-up with the fewest fields (email, or OAuth and passkeys). Land on a populated or sample state with a checklist of 3–5 real actions that tick themselves off. Allow dismissing it.
- **CLI:** `tool init` interactive wizard **and** flags for every answer. The first run without config prints the exact next command. `tool doctor` checks the environment and explains fixes.

## Permissions during onboarding
- Ask for one permission at a time, at the step where it's needed. Explain the benefit in one sentence before the system prompt.
- If denied: the app still works in a reduced mode where possible, a visible but non-nagging affordance explains how to enable it, and the app detects the grant automatically.

## Copy
- Headline = the job ("Every snippet you copy, searchable in a keystroke"), not a welcome ("Welcome to Stash!").
- Buttons say what happens next ("Grant Access", "Start Using Stash"), not "Next" ×5.

## Anti-patterns (flag them)
- A feature tour before any value; a multi-screen carousel with stock illustrations.
- An account wall before trying a local-only tool.
- Asking for notifications, tracking, contacts and location all on first launch.
- Onboarding that reappears after updates, or that can't be reopened later (provide Help ▸ "Show Welcome").
- A checklist that never completes, or completes only by fake actions.
- A survey on day 0 ("How did you hear about us?") before value.
