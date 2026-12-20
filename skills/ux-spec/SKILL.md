---
name: ux-spec
description: Plan the UX of a new feature, screen, page, flow or command before writing code - actions, feedback, undo, states, keyboard, platform conventions and the real copy.
argument-hint: "<feature to plan>"
disable-model-invocation: true
---

# /ux-spec — plan before building

Feature: $ARGUMENTS

1. Load the `handmade` skill. Do Step 0 (DESIGN.md) and Step 1 (surfaces and references) for this feature only.
2. Look at the existing code around where this feature will live, so the spec fits the current architecture and visual language.
3. Pick 1–2 taste references for this specific feature (`references/taste/references.md`) and state what you're borrowing.
4. Fill `${CLAUDE_SKILL_DIR}/../handmade/templates/ux-spec.md` completely, **with final copy, not placeholders**. Every destructive action needs undo or confirm. Every async action needs pending, success and failure behavior.
5. List open questions under "Needs decision", and ask the user any that block building.
6. Present the spec. Ask: build it now, or adjust? If the user wants it saved, write it to `docs/ux/<feature>.md`.
