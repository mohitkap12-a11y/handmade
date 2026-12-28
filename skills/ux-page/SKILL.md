---
name: ux-page
description: Make one page to a finished standard, from a subject to screenshots worth showing - real references, one idea, one made picture, a composed first screen, then a blind review by a critic who only sees pictures. Use for a home page, landing page, launch page, portfolio, shop front, or when earlier versions "look like AI".
argument-hint: "<what the page is for> [facts, folder or link]"
disable-model-invocation: true
---

# /ux-page: one page, finished

Page: $ARGUMENTS

Work in this order. Each step leaves something in `.handmade/page/` (working notes, not shipped) that the next one needs. The decisions go into the project's `DESIGN.md` at the end. Don't start a step before the one above it is really done, and never report a step you skipped.

Guides are in `${CLAUDE_SKILL_DIR}/../handmade/references/`. Load `design/direction.md`, `design/making.md`, `design/page-shapes.md`, `core/ai-tells.md` and `core/copywriting.md` now, and `design/type-color-layout.md` when you reach step 5.

1. **Facts** → `facts.md`. What it is, for whom, what is true and can be claimed, the exact commands, prices and links, the real pictures that exist. Nothing here is invented. If the page replaces another, list what must survive, then close the old one and don't open it again.
2. **World and references** → `references.md` and `refs/*.png`. Twenty nouns from the subject's world. Eight admired pages or objects opened now, a screenshot of each, and what somebody made and decided there.
3. **Idea** → `idea.md`. The default page in one line, so you can avoid it. Three candidates with idea, made thing and first screen. The five tests on each. One chosen, with its reason. If the owner has turned an earlier page down, show three draft pictures with the headline on them and wait for the pick (`design/direction.md` step 5). Then a list of the page's sections, what is made for each, and where the real product is shown.
4. **The made thing** → the picture itself, with its source. Follow `design/making.md`. Expect about ten looks, fixing the three worst things each time, and check a full-size crop of every main material. If it isn't good enough to stand alone, stop and go back to step 3. You can lay out the page with a preview while the last render runs.
5. **The page.** Set the first screen around the made thing at 1280 × 800 and 390 × 844. Then the rest, at the same finish, changing scale and shape as it goes. Look at 900 px wide too. Plain words. Two or three small made details.
6. **Checks.** `python3 "${CLAUDE_SKILL_DIR}/../handmade/scripts/ux_scan.py" <dir>` and `render_check.py <dir> --out .handmade/page/shots --stress` from the same folder. Fix what they find. They measure whether it works, not whether it's good.
7. **Blind review.** Shuffle your first screens with the reference screenshots: `python3 "${CLAUDE_SKILL_DIR}/../handmade/scripts/blind.py" yours.png refs/*.png --out .handmade/page/round-1`. Give that folder to a new `ux-critic` agent and tell it nothing else. Give a second new one the full-page pictures at both widths. Save what they say.
8. **Rework** until neither picks yours as made by a machine, or as the weakest by a distance, and the full page holds up to its last screen. Group the findings by shared cause and fix the causes. When a critic calls an object fake, replace it: a new texture on the same object gets the same answer. Recomposing and cutting sections count as fixes. Afterwards look again at every width and run step 6 again. After two rounds without movement, go back to step 3 with a different idea. Use a new critic each round.
9. **Show it:** the pictures at both widths, the idea in one sentence, the references you studied, how many rounds it took, and what is still weak. Then write the idea, the made things, the tokens, the references and the log line into `DESIGN.md`. If you couldn't open references or run a critic, say that first.
