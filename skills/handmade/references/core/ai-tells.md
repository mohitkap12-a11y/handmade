# AI tells: the look of an unchosen page

`anti-slop.md` covers the first wave: purple gradients, emoji icons, "Supercharge your workflow". Models learned to avoid those, and the page they make instead has a look of its own. It is tasteful at a glance, which is why it survives review. This file is the current list. It was last revised in December 2026, and it will date: learn why each one reads as generated, and the next wave will be easy to spot.

## How to use it

**One tell proves nothing. A cluster does.** Every item here was somebody's good idea once. A serif headline is fine. Cream paper is fine. A serif headline with one clay italic word, on cream paper, under a small tracked label, above three equal cards, is a page nobody chose.

For each tell you find, ask three questions in order:

1. **Was it chosen?** `DESIGN.md`, the brief or the brand names it, with a reason that belongs to this product. If so, keep it and move on.
2. **Is it doing a job here?** The "Fine when" column says what that job looks like.
3. **Would removing it lose anything?** If the page says the same without it, remove it.

"This is fine" is a valid result. Don't invent findings to look thorough, and don't replace one default with its opposite: a page that swaps cream for near-black with one neon accent has only changed templates.

**Passing this list is not the goal.** A page can have none of these and still look generated: neat type, neat rows, nothing made by anyone. That page needs an idea and a picture, not another cleanup. Go to `design/direction.md` and `design/making.md`.

**Order your fixes by depth.** A page can fail on the surface (a colour), in its structure (every section is label, heading, paragraph, three cards) or in its idea (it could be about any product). Fix the deepest one first. New colours on a borrowed structure still read as borrowed.

## Surface

| ID | Tell | Why it reads as generated | Fine when | Do instead |
|---|---|---|---|---|
| A1 | Cream or beige ground, high-contrast serif display, clay or terracotta accent | The default "tasteful" answer to any brief since 2025 | The brand already owns it, or the subject does (a paper maker, an archive) | Take the ground from the product's own world. Plain white is not a failure |
| A2 | Near-black ground with one acid or neon accent, coloured glows, radial halos | The default answer to "make it premium" or "developer tool" | The product is used in the dark, or its own UI is dark | Build a dark theme from surfaces and text weights. Light comes from content, not from glow |
| A3 | A short tracked or uppercase label above a heading | Repeats what the heading says, on every section | A real taxonomy the reader navigates (an issue number, a docs section) | Delete the label. If it held information, put it in the heading |
| A4 | One word of the headline in italic, in the accent colour or highlighted | Emphasis added to a sentence that had none | A title inside a title, a foreign word, a brand's own wordmark | Rewrite the line so the stress falls there by itself |
| A5 | A coloured bar down one side of a rounded card | The generated callout. Fights the corner radius | Quoted text, a diff, a calendar event keyed by colour | A tint, a full border, or an icon with a word |
| A12 | A hairline border and a wide soft shadow on the same card, on every card | Declares elevation twice, and nothing is actually raised | One floating layer: a menu, a popover, a dialog | Border or shadow. Most cards need neither |
| A14 | Inter, Geist, Space Grotesk, Fraunces, Instrument Serif, Playfair, Plus Jakarta as the unexamined pick | They are the first answers, so everyone has them | Already the brand face, or chosen for a stated reason | Name what the voice should do, then look for a face that does it. The system font is an honest choice for tools |
| A15 | Grid lines, dot grids, stripes, grain or blurred blobs behind content | Texture standing in for an idea | A canvas, a map, a blueprint, a measuring tool | Leave the ground plain |
| A19 | Hard offset shadows and thick black outlines | "Playful" by reflex | A system that is brutalist all the way through | Commit fully or drop it |

## Structure

| ID | Tell | Why it reads as generated | Fine when | Do instead |
|---|---|---|---|---|
| A21 | **The default skeleton:** heavy headline at the top left, grey paragraph, button or install line, a bordered panel beside or under it, then headings with rows or cards, and no picture anywhere | It is what is left when nobody made anything. New colours, a new font or a dark theme don't change it | A tool people work in, a plain document, a reference page | One made thing that carries the first screen (`design/making.md`) and a first screen composed around it (`design/page-shapes.md`) |
| A6 | A card inside a card | Containers used instead of grouping | An editor or preview that shows a card | Spacing, a heading or one divider |
| A7 | Three equal cards, each with a small icon tile, a heading and two lines | Fits any product, so it describes none | Three things that really are parallel and equal | Give the strongest one the space. Show it working |
| A8 | 01, 02, 03 above sections or cards | A sequence that isn't one | Steps the reader does in order | Drop the numbers |
| A10 | Small coloured dots beside labels, often pulsing | Simulated liveness | The state is live, can change, and the dot has a word beside it | Text. Pulse only what is changing now |
| A13 | A strip of three or four big figures with tiny labels | Proof by layout | Figures the reader compares (a price, a timetable) | Put each number in the sentence it proves, with its source |
| A16 | A marquee, a logo ticker, a typing cursor | Movement where nothing happens | A real ticker or a real terminal | Show the items still |
| A17 | Every section fades or slides up as you scroll | One effect applied to everything. If the script fails, the page is blank | One authored moment | Content visible by default. Animate one thing, or nothing |
| A18 | A drawn browser window or phone with an invented product inside | A picture of a product instead of the product | A diagram that says it is a diagram | Capture the real screen. If there is no product yet, build the smallest real part of it |

## Copy

| ID | Tell | Example | Do instead |
|---|---|---|---|
| A9 | Middle dots or slashes joining facts, arrows glued to link text | "Free · Open source · v2.0", "Learn more →" | A sentence, or a list. Links name their destination |
| A11 | Monospace as a costume | Dates, labels and prices in mono on a page that isn't about code | Mono for code, commands and measured columns |
| A20 | Generated cadence, in a cluster | "Twelve rooms. Three ways to stay." "Not a tool. A teammate." "No setup. No config. No nonsense." Virtue words about yourself: honest, calm, thoughtful | State the positive fact once, at the length it needs. See `copywriting.md` |

Some specifics are themselves a tell: "Batch 047", "6:12 a.m.", "38% fewer re-runs". If nobody gave you the detail, it is decoration that lies. Leave it out or ask.

**The invented example as the star.** A made-up bakery, bike shop or analytics dashboard in the hero says the maker had nothing real to show. Use the real product, a real before and after, or a real customer who agreed. If a sample is needed to explain something, keep it small and say it's a sample.

**The clever line.** Short sentences with a twist, a contrast or a wink at the reader, one after another. Say what the thing is in the words you'd use on the phone. People who make good things describe them plainly.

## Over-correction

Rules like these produce their own habits. Check for them after a cleanup.

| The rule | What it turns into | Counter |
|---|---|---|
| No gradients | Flat grey pages with one timid accent | Colour may own whole regions when it has a reason |
| No cards | Everything separated by hairlines | Space first, then a line, then a card |
| No em dashes | Comma splices and stubby sentences | Colons, brackets, a full stop where one belongs |
| No hype | Everything "quiet", "honest", "considered" | A fact in place of any adjective |
| Be specific | Invented numbers | Ask, or write the plainer line |
| Have a signature | A theme laid over the same boxes: ruler ticks, terminal chrome, ticket edges | A theme isn't an idea. Change what is on the page, not its costume |
| Avoid the default font | A stranger font for no reason | The reason comes first |

## Keeping one on purpose

When a tell is a real choice, write it down once so every later review respects it. In `DESIGN.md`:

```md
## Kept on purpose
- A1: the shop has used cream paper and oxblood since 1974.
```

For the scanner, say the same in `.handmaderc.json`: `{ "keep": { "A1": "brand colours since 1974" } }`. The scan reports what was kept and why, so a waiver is never silent.

## The swap test

Put your nearest competitor's name on the page. If it still works, the page has no idea in it yet. Go back to `design/direction.md`.
