---
name: ux-copy
description: Write or edit the words - landing and pricing pages, headlines, buttons, errors, empty states, onboarding, release notes, store listings, launch posts, emails - from checked facts, in the product's own voice. Use for "write copy", "better headline", "sounds like AI", "rewrite this page".
argument-hint: "<what to write or which file to edit>"
---

# /ux-copy

Ask: $ARGUMENTS

1. Load `${CLAUDE_SKILL_DIR}/../handmade/references/core/copywriting.md` for pages, `core/states-and-copy.md` for interface text, and `core/ai-tells.md` ("Copy"). Read the voice and glossary in `DESIGN.md`.
2. Make the fact sheet from the repo: what it does, needs, costs and can't do. Check each claim in the code or docs. Mark anything you couldn't check and ask for it. Never invent a number, a customer or a quote.
3. **Writing:** five headlines of different kinds, then your pick with a reason. For the rest, one good version.
4. **Editing:** keep the author's voice and facts. Change what hides the point. Show what you cut.
5. Count the generated patterns in the table and bring them within limits.
6. Check it in place: at 320 px, at 40% longer, read aloud, and with a screen reader's order in mind.
7. Hand over final text, not options with brackets. List open facts separately.
