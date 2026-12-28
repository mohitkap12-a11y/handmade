# Pictures, icons, brand pieces and slides

The big picture a page is built around has its own guide: `design/making.md`. This file is for everything else, and for the rules all pictures follow.

## What to show, in order of preference

1. **The real thing.** A capture of the product, a photo of the place or the object. Ask the owner for it early.
2. **The real thing, captured by you:** run the app, use sample data that reads like life, take it at 2×, in the same theme as the page. Say it's sample data.
3. **A working piece of it,** rebuilt small in the page.
4. **A diagram** that explains something words can't.
5. **A licensed photo** of the actual subject. Credit it as the licence asks.
6. **A rendered object or a drawing with a system,** made with care (`design/making.md`).
7. **Type, set well,** on work screens, docs and reports. A page that has to win somebody over needs something made.

Never: an invented screen shown as the product, a stock photo of a laptop, a drawing built from circles and rectangles, a person who isn't a customer beside a quote. **Test:** take the picture away. If the page lost no fact, it was decoration.

## Screenshots

- Crop to the part you are talking about. A whole window at a third of its size is texture.
- Fill it with believable data (`core/stress-data.md`, the typical set). No real people's details.
- Reserve its size with `width` and `height`. Use AVIF or WebP with a fallback. Only the first image loads eagerly.
- Alt text says what the picture shows, not "screenshot".
- Update it when the product changes. An old screenshot is a wrong claim.

## Icons

- One set, one stroke weight, one size grid. Draw missing ones to match.
- An icon needs a word beside it unless it is universal (search, close, play). An icon-only button has a name and a tooltip.
- Never emoji or typed symbols as icons. They change shape on every system.
- App icons: one idea, readable at 16 px, no words, checked on light and dark. Export every size the platform asks for.

## Logos and brand

A logo is the owner's decision. You can explore directions, clean up a file, draw a wordmark and test it. Say plainly that it hasn't been checked against existing trademarks.

- Start in one colour. Test at 16 px, on a photo, reversed, and next to its rivals.
- Record in `DESIGN.md`: clear space, smallest size, allowed colours, what never happens to it.
- Voice, colours, faces and logo files live in one place, and everything links to it.

## Social cards, banners and store images

| Piece | Size (px) | Remember |
|---|---|---|
| Link preview (Open Graph) | 1200 × 630 | Readable at a third of the size. Name and one line |
| Square post | 1080 × 1080 | One idea |
| Portrait post | 1080 × 1350 | |
| Story or short video cover | 1080 × 1920 | Keep text out of the top and bottom sixth |
| X header | 1500 × 500 | The avatar covers the lower left |
| LinkedIn personal banner | 1584 × 396 | |
| YouTube channel art | 2560 × 1440 | Text inside the central 1546 × 423 |
| GitHub social preview | 1280 × 640 | |
| Display ad, medium rectangle | 300 × 250 | Legible border, one action |

Platforms change these. Check the current help page before a big export. Build the piece in HTML at the exact size and capture it, so the type and colours come from the same tokens as the product. Keep text inside the middle 80%. For print, ask the printer for bleed and colour profile first.

## Slides

- Write the headline of every slide first, as full sentences. Read alone, they should tell the story.
- One point a slide. The headline claims it, the picture or number proves it.
- Text at 24 px or larger on a 1920 × 1080 slide, and much larger for anything on a stage.
- Charts follow `web/charts-dataviz.md`, with the one series that matters in colour.
- Two or three layouts, repeated. A different one marks a turn in the story.
- Hand over a file people can edit, plus a PDF.

## Generated images

Only when the owner asks and has a tool for it. Say which pictures are generated. Never generate a customer, a team, a place that is claimed to be real, or a product feature that doesn't exist.
