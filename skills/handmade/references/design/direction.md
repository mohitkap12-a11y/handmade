# Finding a direction

Generic output starts before the first line of code, when nobody decided anything. This is how to decide. Use it for a new product, a new site, a redesign, or when a page works and says nothing.

## 1. Know the subject

Answer from the repo, the owner's own words and the product itself. Ask only for what you can't find, in one batch of at most four questions.

- What does it do, as one verb and one noun?
- Who opens it, where are they, and what just happened to them?
- What does it do that the nearest rival can't say?
- What does its world look like: its materials, tools, documents, places, old signage, the notation people in it use?
- What must stay: a logo, a colour, a face, a promise?
- One thing people should remember tomorrow.

Then place it on two scales. They settle most later arguments.

| Kind of surface | Design serves | Expression |
|---|---|---|
| **Work** (dashboards, editors, admin, CLIs) | speed and certainty | Quiet. Character shows in precision and wording |
| **Read** (docs, articles, reports) | the next sentence | Quiet to moderate. Type does the work |
| **Decide** (home page, pricing, store page) | understanding, then an action | Moderate to strong |
| **Experience** (launch, portfolio, event, game) | being there | Strong, if it stays usable |

## 2. Look at real things

Collect four to six references before drawing. Mix the kinds: one direct rival (to know what the category always does), one product with the same problem in another field, one that has the feeling you want, one that isn't software at all.

For each, write what you **measured**, not what you remember: type sizes and their ratio, the width of a text line, spacing between sections, the number of colours, how the action is shown. Take one principle from each. If two of your references would explain the whole page, you are copying.

Read reviews and support questions for the product and its rivals. The words people use for the problem are better than yours.

## 3. Name the page you'd make without trying

Write it down in one line: "split hero, headline left, screenshot right, three cards, dark footer." Then write its obvious opposite. Neither ships. This is the cheapest way to avoid `core/ai-tells.md`.

## 4. Make three directions, far apart

Three lines each: the **idea** (one thought the whole page grows from), the **structure** (what the page is built like), the **look** (ground, type, colour, one signature). Vary the structure, not only the colours. Three palettes on one layout is one direction.

Test each:

- **Swap:** with the rival's name on it, does it still work? Then it isn't an idea yet.
- **Squint:** blur it. Is there one obvious first thing?
- **Skeleton:** take the words out. Does the structure still say what kind of thing this is?
- **Ten screens later:** can it carry the settings page and the error state?

Recommend one and say why. If the owner has asked to be shown, build small real versions with `/handmade:ux-prototype` instead of describing them.

## 5. Spend the boldness once

One strong move, done completely: a type size, a colour that owns half the page, a layout nobody expects, the product working in the hero. Everything around it stays quiet so the move can be read. Three medium moves cancel each other out.

## 6. Write it down

Put the result in `DESIGN.md`: the idea in a sentence, the tokens, the signature, what was rejected and why. Keep a short log so the next project doesn't get the same answer:

```md
## Direction log
- 2026-12: measured drawing. Rejected: paper and serif (used on the last site), dark console (category default).
```

Before a new direction, read the log. If the last two were both light, serif and centred, that is a habit, not a choice.

## Redesigns

Agree the depth before touching anything.

| Depth | Changes | Stays |
|---|---|---|
| **Polish** | spacing, states, contrast, alignment | layout, look, words |
| **Restyle** | type, colour, surfaces, motion | structure, content, routes |
| **Rebuild** | structure and look | facts, routes, names people search for, anything the owner listed |

First take an inventory of what exists: every page, every link and its target, every claim, form, analytics hook, meta tag and image. Mark each **keep**, **change** or **ask**. After the build, check the list again. A redesign that drops a working link or a legal line is a regression, however good it looks.

Judge before and after with the same content, the same width and the same theme.
