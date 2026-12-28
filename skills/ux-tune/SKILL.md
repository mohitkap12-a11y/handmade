---
name: ux-tune
description: Turn one quality of an existing design up or down without redesigning it - bolder, quieter, simpler, denser, airier, warmer, more delightful, or better type, colour or layout. Use for "make it pop", "too busy", "too bland", "too loud", "more premium".
argument-hint: "<bolder | quieter | simpler | denser | airier | warmer | delight | type | colour | layout> [where]"
---

# /ux-tune

Ask: $ARGUMENTS

1. Turn a vague ask into one dial. "Make it pop" usually means the first thing isn't first. "More premium" usually means fewer things, better spacing and truer words. Say which dial you chose.
2. Load `${CLAUDE_SKILL_DIR}/../handmade/references/design/type-color-layout.md` ("Turning it up or down"), plus `core/motion.md` for motion and `design/visuals.md` for pictures.
3. Look at the target and its neighbours. Name what makes it read the way it does now, in one line, with evidence.
4. Change only the named place, using what the system already owns. A new colour, face or primitive needs the user's yes.
5. Keep facts, wording, links and behaviour. For **simpler**, list what you'd remove or hide and let the user confirm anything people might miss.
6. Show before and after at the same width. Check contrast and focus again, because colour and size changes break them.
7. If the dial can't fix it because the idea is missing, say so and offer `/handmade:ux-direct`.
