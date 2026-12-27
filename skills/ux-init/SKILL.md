---
name: ux-init
description: Create or update the project's DESIGN.md - the product's direction, references, tokens, voice and glossary - so every future UI, page and CLI output is specific instead of generic. Run once per project.
argument-hint: "[optional notes about the product]"
disable-model-invocation: true
---

# /ux-init — write the project's DESIGN.md

Goal: a short, specific DESIGN.md that makes generic output impossible. Template: `${CLAUDE_SKILL_DIR}/../handmade/templates/DESIGN.md`. How to find a direction: `${CLAUDE_SKILL_DIR}/../handmade/references/design/direction.md`. Taste references: `${CLAUDE_SKILL_DIR}/../handmade/references/taste/references.md`.

User notes: $ARGUMENTS

## Steps
1. **Read what exists first.** README, website copy, app icon and asset catalog colors, CSS variables, Tailwind config, `Assets.xcassets/AccentColor`, existing screens, CLI help output, any brand files. Extract the real tokens and voice the product already has. Don't overwrite deliberate choices.
2. **Detect surfaces and platforms** (handmade skill, Step 1).
3. **Ask the user only what you can't infer**, in one batch of at most 6 short questions. Use your question tool when you have one. Good questions:
   - Who uses this, and in what moment?
   - 3 words it **is**, 3 words it **is not**
   - 2–3 products whose feel you admire, and the specific thing you like about each (offer suggestions from the taste references matching the surface)
   - Any existing brand color or font you must keep?
   - Words or terms you always or never use
   - One signature detail you'd like people to remember (offer 2–3 concrete ideas)
4. **Draft DESIGN.md** at the repo root (or update the existing one; keep the user's edits). Fill every section with specifics: real hex values with light and dark variants and checked contrast ratios, a type scale, a spacing scale, motion durations, a glossary, and do/don'ts that fit this product. Leave a section as `TBD — ask owner` rather than inventing.
5. **Validate** the colors: compute the contrast of text against its backgrounds and adjust or flag anything below 4.5:1 (3:1 for large text and UI). You can compute contrast with a short Python snippet.
6. **Show a summary** (personality, references, palette, signature detail) and ask the user to confirm or tweak. Save after confirmation.
7. Suggest adding a line to the project's CLAUDE.md or AGENTS.md: `Before building UI, read DESIGN.md and use the handmade skill.`
