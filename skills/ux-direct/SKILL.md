---
name: ux-direct
description: Find a visual direction for a product, site or screen - study real references, find an idea in the subject, decide the one thing to make and how the first screen is composed, recommend one, and record it in DESIGN.md. Use when something looks generic, when starting a new design, or for "what should this look like".
argument-hint: "[what to design, or notes]"
---

# /ux-direct: decide what it should look like, and why

Brief: $ARGUMENTS

1. Load `${CLAUDE_SKILL_DIR}/../handmade/references/design/direction.md` and follow steps 1 to 5. Also load `core/ai-tells.md`, `design/making.md` and, for pages, `design/page-shapes.md` from the same folder.
2. Read `DESIGN.md`, its direction log and the current product. If a coherent design system exists, work inside it (`design/systems.md`) and say so. Don't propose a new look for a product that has one, unless that is the request.
3. List twenty nouns from the subject's world and the real material that exists.
4. Open eight real references and keep a screenshot of each. Write what somebody made and decided there. If you couldn't open pages, say so plainly.
5. Name the page you would make without trying. Rule it out, with its mirror image and its dark version.
6. Present three candidates, three lines each: idea, made thing, first screen. Run the five tests on each. Recommend one with one reason, and say what it costs to make.
7. Wait for the pick, unless you were asked to go ahead. To build it, follow `/handmade:ux-page` from step 4.
8. After the pick, update `DESIGN.md`: idea, made thing, tokens with checked contrast, "Kept on purpose", and a line in the direction log with what was rejected.
