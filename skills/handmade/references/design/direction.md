# Finding a direction

Generic output starts before the first line of code, when nobody decided anything. This is how to decide. Use it for a new product, a new site, a redesign, or when a page works and says nothing.

Avoiding the tells in `core/ai-tells.md` is not a direction. A page can pass every rule and still look generated, because nothing in it was found, made or meant.

## 1. Know the subject

Answer from the repo, the owner's own words and the product itself. Ask only for what you can't find, in one batch of at most four questions.

- What does it do, as one verb and one noun?
- Who opens it, where are they, and what just happened to them?
- What does it do that the nearest rival can't say?
- What must stay: a logo, a colour, a face, a promise?
- What real material exists: photographs, screenshots, before and after, letters, data, the owner's face and story? List the files. Ask for what's missing.

Then place it on two scales. They settle most later arguments.

| Kind of surface | Design serves | Expression |
|---|---|---|
| **Work** (dashboards, editors, admin, CLIs) | speed and certainty | Quiet. Character shows in precision and wording |
| **Read** (docs, articles, reports) | the next sentence | Quiet to moderate. Type does the work |
| **Decide** (home page, pricing, store page) | understanding, then an action | Moderate to strong |
| **Experience** (launch, portfolio, event, game) | being there | Strong, if it stays usable |

## 2. Fill a page with the subject's world

Before any design site, read about the thing itself: its history, tools, workshops, documents, mistakes, the people known for it, words only they use. Write **twenty** nouns you could photograph or draw. "Craft" isn't one. "The brass gauge a bookbinder sets the margin with" is.

The first five are what everybody thinks of. Cross them out. The idea is usually between eight and twenty.

## 3. Look at real things, open in front of you

Open **eight** pages or objects people admire, now, at full size. Mix them: one direct rival (to know what the category always does), two in another field with the same problem, three that have the feeling, two that aren't software (a poster, a manual, a shop, a record sleeve). Without the last two every page you make will look like software. Take a screenshot of each at 1280 wide and keep it: the review in step 7 needs them.

What you remember about a site isn't a reference. If you can't open pages, say so, ask the owner for three, and don't claim to have looked.

For each, answer in a line:

- What did somebody **make** for this page? How much of the first screen does it fill?
- What did they decide that a template wouldn't have?
- How big is the headline, really? How many words before the picture does its work?
- One small thing you only see on the second look.

Take one principle from each. If two of your references would explain the whole page, you are copying.

## 4. Name the page you'd make without trying

Write it in one line. Today it is nearly always this, whatever the colours:

> Name and links across the top. A heavy headline on the left. A grey paragraph and a button or install line. A bordered panel with a small invented example, beside it or under it. Then sections that each have a heading and rows or cards.

That is the **default skeleton** (A21 in `core/ai-tells.md`). Your page may not have it. Its mirror image, its centred version and its dark version are the same page.

## 5. One idea, one made thing

Write three candidates. Each is three lines:

- **Idea:** one thought from the subject that the whole page grows from. It fits in a sentence a friend would repeat.
- **Made thing:** what you'll make or show that carries it, and how (`design/making.md`).
- **First screen:** what is where, how much of it the made thing fills, what it overlaps or runs off, where the words sit (`design/page-shapes.md`).

Test each one:

- **Swap:** with the rival's name on it, does it still work? Then it isn't an idea yet.
- **Cover the words:** does the picture alone say what kind of thing this is? For software nobody can see, words that belong on the object may count.
- **Ornament:** if the made thing was taken away, would the page lose its reason, or only its decoration?
- **Ten screens later:** can it carry the settings page and the error state?
- **Can it be made well,** here, with what you have? An ordinary photograph beats an ambitious drawing done badly.

Pick one, with a reason. **Then finish that one.** Three quick versions are three sketches, and people judge sketches as finished pages. Show several only when the owner asks to choose, and then bring each to the same finish.

**When the owner has already turned one down, agree the idea first.** Make the main picture of three different ideas as quick real renders, at the real size, with the real headline and action on them. Rough detail is fine if light, composition and charm are settled. Say they are drafts, name your pick, and finish only the one that is chosen.

**Sell what it does, not what it prevents.** A picture of a mistake or a warning can be funny and still leave people unsure what they'd get. If the product does a whole job, the picture shows the whole job.

## 6. Make the thing first

Build the made thing before the page. If it doesn't hold up by itself at full size, the page won't either: change it or change the idea now, while it's cheap. Then set the page around it, taking colours, light and mood from it.

Spend the boldness there. Everything else is quiet and exact so it can be seen: a modest headline, two or three text sizes, generous or deliberately tight space. Then add two or three small made details.

## 7. Let someone else look

You can't judge your own page: you see what you meant. Before the owner sees it, run the picture review.

1. Capture it at 1280 and 390, first screen and full page. Give the critic the full page as well, in a second folder: quality drops below the first screen more often than on it.
2. Mix the first screens with your reference screenshots using `scripts/blind.py`.
3. Hand the folder, and nothing else, to the `ux-critic` agent. Not the brief, not your reasons, not which is yours.
4. If it picks yours as made by a machine, or as the weakest by a distance, it isn't ready. Fix the reason it gives, not the symptom. If two rounds don't move it, the idea or the made thing is wrong: go back to step 5.
5. Count the rounds and say how many it took when you show the page.

Without a second agent, wait, open your page and the best reference side by side, and write three ways theirs is better before anything else.

## 8. Write it down

Put the result in `DESIGN.md`: the idea in a sentence, the made thing and how it was made, the tokens, the references and what each taught, what was rejected and why. Keep a short log so the next project doesn't get the same answer:

```md
## Direction log
- 2026-12: the binder's margin gauge, rendered. Rejected: paper texture and serif (used on the last site), dark console (category default).
```

Before a new direction, read the log. If the last two were both light, serif and centred, that is a habit, not a choice.

## Redesigns

Agree the depth before touching anything.

| Depth | Changes | Stays |
|---|---|---|
| **Polish** | spacing, states, contrast, alignment | layout, look, words |
| **Restyle** | type, colour, surfaces, pictures, motion | structure, content, routes |
| **Rebuild** | structure and look, from an empty file | facts, routes, names people search for, anything the owner listed |

First take an inventory of what exists: every page, every link and its target, every claim, form, analytics hook, meta tag and image. Mark each **keep**, **change** or **ask**. After the build, check the list again. A redesign that drops a working link or a legal line is a regression, however good it looks.

For a rebuild, turn the inventory into a plain list of facts and close the old page. Whoever designs the new one shouldn't look at it. If the owner has rejected a look, a new coat of paint on the same skeleton will be rejected too.

Judge before and after with the same content, the same width and the same theme.
