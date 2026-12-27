---
name: ux-direct
description: Find a visual direction for a product, site or screen - research real references, propose three directions that differ in idea and structure, recommend one, and record it in DESIGN.md. Use when something looks generic, when starting a new design, or for "what should this look like".
argument-hint: "[what to design, or notes]"
---

# /ux-direct: decide what it should look like, and why

Brief: $ARGUMENTS

1. Load `${CLAUDE_SKILL_DIR}/../handmade/references/design/direction.md` and follow it. Also load `core/ai-tells.md` and, for pages, `design/page-shapes.md` from the same folder.
2. Read `DESIGN.md`, its direction log and the current product. If a coherent design system exists, work inside it (`design/systems.md`) and say so. Don't propose a new look for a product that has one, unless that is the request.
3. Collect four to six real references. Use the web if you have it. Write down only what you measured or saw. If you had no web access, say the references come from general knowledge.
4. Name the page you would make without trying, and its opposite. Rule both out.
5. Present three directions, three lines each: idea, structure, look. Run the swap, squint and skeleton tests on each. Recommend one with one reason, and say what it costs.
6. Wait for the pick. If they'd rather see it, run `/handmade:ux-prototype`.
7. After the pick, update `DESIGN.md`: idea, tokens with checked contrast, signature, "Kept on purpose", and a line in the direction log with what was rejected.
