---
name: ux-polish
description: Fix chosen UX issues (by ID from a handmade report, or described in words) in the product's own style, with the smallest diffs, and verify each fix.
argument-hint: "<issue IDs or description>"
disable-model-invocation: true
---

# /ux-polish

Fix: $ARGUMENTS

1. Load the `handmade` skill and DESIGN.md. Re-read the relevant reference for each issue (e.g. `core/interaction-feedback.md` for C5).
2. For each issue, in severity order:
   - Restate in one line what the user experiences now and what they'll experience after.
   - Make the smallest change that fixes it, in the codebase's existing patterns. Use the matching `examples/*.md` good pattern where one fits.
   - Verify with the skill's Verification section (slow path, failure path, keyboard, appearance, terminal modes) as applicable. Build or test.
3. Don't restyle or refactor unrelated code. If a fix needs a product decision, stop and ask.
4. Finish with a short table: Issue · What changed (file:line) · How verified. Offer to run the `ux-verifier` agent for visual confirmation.
