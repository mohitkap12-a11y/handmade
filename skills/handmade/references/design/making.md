# The one made thing

Open eight sites people admire and cover the words. What is left is something somebody **made**: a rendered device, a drawn world, a photograph taken for that page, a cover, an icon worked on for a month, the real product at real size. It fills a third to two thirds of the first screen. The headline is often plain and smaller than you'd expect.

Generated pages have the opposite balance. The type shouts, and under it are rectangles: a bordered panel, a row of rows, a card. Nobody made anything, so there is nothing to look at. **No amount of better type, colour or wording fixes that.** This file is about making the thing.

## Pick what to make

Work down. Stop at the first one that is true and possible.

1. **The product itself,** captured at 2× while it does its best trick, shown big enough to read. For software people look at, this usually wins.
2. **A photograph** of the real place, object or person. The owner has some, or can take one by a window today: tell them exactly which.
3. **An open licence photograph or artwork** of the real subject: Wikimedia Commons, museum open access, public archives, NASA. Check the licence on the item's own page and credit it.
4. **A rendered object** from the subject's world, made in Blender. For things that don't photograph well or don't exist: a tool, an old machine, the product as an object, what's inside.
5. **A drawing with a system:** a map, a cutaway, a pattern, a diagram somebody would hang up. Built from real data or the subject's own notation.
6. **Lettering as the picture:** a word drawn, cut, stacked or built, big enough to be an image. Not a normal headline set larger.
7. **A generated picture,** only when the owner asked and pays for the tool. Say it is generated.

**Real places and people need a photograph.** A repair shop, a café, a clinic, a team: a visitor expects to see the actual one, and a render of it reads as a stand-in however good it is. Ask the owner for three phone photos by a window. Render what can't be photographed: an idea, a mechanism, something that doesn't exist, a scene that explains software.

If no photograph of the people exists, say their names in the section that has the best picture of the work. Don't make a section of text about them.

**Render what was manufactured.** Metal, enamel, glass, paper, wood, ceramics, machines, tools and rooms come out believable. Fruit, food, plants, snow, landscapes, cloth on a body, animals and faces turn to plastic, and everyone knows what they look like. Never render a stand-in for something whose whole point is being real: a photo app needs real photographs, a restaurant needs its real plates. With none to hand, choose another idea.

**Show the product as well.** A strong picture of an idea doesn't excuse a page for software that never shows its window or its output. If the made thing is a metaphor, the real screen or the real printed result comes in the next screen, large and readable. If the product isn't built yet, build a small working part of it in the page and label it once.

Say what it is. A render isn't a photo of stock on a shelf. An illustration of a feature isn't a screenshot. Never make a picture of a customer, a team or a feature that doesn't exist.

**The picture has to carry the idea.** Finish this sentence first: "It shows ___, so in two seconds you know ___." If any product could use the picture, choose again. A floating abstract shape, a gradient blob, a glass orb, a wireframe globe and an isometric pile of blocks are the generated versions of this step.

## Rendering: `scripts/studio.py`

A small photo studio for Blender: softboxes, a curved paper backdrop, surfaces with unevenness built in, rounded edges, lathe, cable, slab, sheet, lettering, a real screenshot on a screen. It needs `bpy` or Blender. Ask before installing either.

Work the way a photographer does:

1. **Find how the real one is built. Don't model before this.** Keep one photograph of the real thing. List its parts, true sizes, materials, how the parts meet, and where it wears. Model at true size.
2. **Block it** with plain shapes at 480 px wide, 16 samples. Settle the camera and the crop first, and leave the calm area where the words will go before you place anything else. For a thing: eye level, a lens of 60 to 100 mm, closer than feels right, something leaving the frame. For things laid out on a bench: `above()`, straight down, with low light from one side.
3. **Light it with one large light** from the side or behind, and much less from everywhere else. You want a bright side, a dark side and one soft shadow. Even light looks like clip art. `window_light()` throws the shadow of a paned window across the scene and does more for believability than any texture.
4. **Add the second level of detail.** Seams, screws, a label, a stitched edge, a cable, wear where hands go. Cheap renders stop at the first level. Aim for at least three sizes of detail: the shape, the parts, the marks.
5. **Place things like somebody left them:** in groups that make sense, a few degrees off straight, one out of line. Nothing passes through anything else. Mechanisms work: wheels mesh, handles reach, cables arrive somewhere. Somebody who uses the real one will look. No evenly spaced rows unless a tidy person made the row.
6. **Look at it, name the three worst things, fix them, look again.** Expect about ten looks. Before you call it done, render a crop of each main material at full size: wood, metal and fruit fail there, not in the small view.
7. **Render the last one** at 2× the display size (1.5× is enough for a full-width picture) with 40 to 64 samples. The denoiser does the rest. Time a 480 px preview and multiply by the pixels: about 5 to 10 minutes for 2000 × 1400 on four idle cores, three times that on a busy machine. Repair one area with `shoot(…, crop=…)` instead of starting over. Lay the page out with a preview while it runs.
8. **If the subject is a photograph, take a photograph:** give it focus that misses, a flash, a tilt, a little bloom round bright points and a trace of noise.
9. **Match the page to the picture.** Take the ground colour from the picture's own backdrop, so the image has no visible edge, or crop it hard on purpose. Set type where the picture is calm.
10. **For a long page, build one place and move the camera.** A house, a street, a shop with several rooms gives every section its own scene from the same hand. Change distance, angle, colour and time of day between them, and check each room again from each camera: lamps and props that were fine from outside cover the words from inside.

| Looks cheap because | Do |
|---|---|
| Perfectly sharp edges | `soften()` everything, a radius of 1 to 3% of the part |
| One flat colour per part | Unevenness in colour and shine. The materials here have some, add marks on top |
| Wear, stains or chips spread evenly like a stamp | Wear has a cause: edges, handles, where metal rubs, where rain runs. `worn()` works on edges |
| Grain or a pattern that runs straight through a joint or round a curve | Turn it to the way each piece was cut (`figured(along=…)`) |
| Two copies of one part | Change the turn, the marks and one feature of each |
| Polished metal looks like flat mustard | It has nothing to reflect. Add `reflector()` above it, and `handled()` metal |
| An object cut out and put on a flat ground | Render it again in its room. A changed state needs its own render |
| A magnifier, a zoom or a crop on the weakest material | Point it at the best one |
| Hard white rectangles in glossy things | Softboxes reflect. Turn off `visible_glossy` on the light and give the object a dim card to reflect |
| A picture on a screen looks washed out | Lower the shine of the glass, and keep white paper out of its reflection |
| Black patches on walls | Two surfaces in exactly the same place. Move one by a hair |
| It floats | Contact shadow, and something it stands on |
| Everything is in the middle, seen from above at 45° | Eye level, a long lens, off centre, cropped |
| Every part the same size | One big, a few medium, many small |
| Saturated toy colours | Take colours from a photo of real ones. Most real things are dull, one is bright |
| Even white light | One key light. Let part of it go dark |
| Unreadable or invented text on objects | Real words that belong there, set with care, or none |

## Words on a picture

- Plan the calm area before rendering. A dark overlay added afterwards kills the light you made.
- Set the words in units of the picture's width, or anchor both to the same edge, so they stay in the calm area. Look at 820, 900 and 1100 px wide: this is where they collide.
- Check contrast on the actual pixels behind the words. `render_check.py` can't see pictures: give the block a background colour that matches the picture there, and look.
- The phone's first screen keeps every part the idea needs. If two things explain each other, both are in the crop.
- The phone gets its own render or its own crop, with the words above or below the busy part. Never the desktop one scaled down.

## Drawing in code

SVG and canvas can hold real drawings. What gives them away is circles, rectangles and one even stroke.

- Get the shapes from somewhere true: trace the outline of the real thing, plot real coordinates, use real data, follow the subject's notation (sheet music, a knitting chart, a circuit diagram, a star map, a tide table).
- Have a system: two or three line weights with meanings, one hatching method, four or five colours, one light direction.
- Density is what looks laboured over. A map with 40 streets is an icon. With 4,000 it's a map. Let code place the many small marks and vary each a little.
- Draw the odd ones by hand: the one bent stalk, the gap, the correction.
- If it still looks like shapes after two tries, stop and render or photograph instead.

## Screens as pictures

- Capture the real product, then crop to the part that matters. Show it at a size where its words can be read.
- Give it somewhere to be: on the desk it's used on, in the hand, beside the paper it replaces, or simply very large and running off the edge.
- Content in it is real, or sample data that reads like life and is labelled.
- A dashboard you invented for the page is not a product picture.

## All the way down

The first screen gets the attention and the rest gets leftovers: this is the most common way a good page turns generic halfway. Plan the pictures for the **whole** page before rendering the first.

- Every main section has something made, at the finish of the first one. If you can't afford five, make the page three sections long.
- One light effect across every picture becomes a filter. Change the time of day or the angle.
- One asset can come back once, changed: seen from elsewhere, in another state, whole after being in pieces. Used five times it reads as the only thing you had.
- The dullest facts (requirements, hours, licence) deserve the most thought about form: a ticket, a label, a plate, a timetable. Not a list of label and value.
- Before the last look, cover the first screen and judge what's left as if it were the page.

## Small made things

People notice the big picture and trust the small ones. Pick two or three: drawn navigation icons that belong to this subject only, a stamp, a drawn arrow or underline, a cursor, an empty state, the 404, the footer. Make them from the same hand as the big one.

## Before you use it

- Look at the picture alone, full size. Would the owner hang it up, or put it on a box? If not, it isn't finished.
- Look at it at 390 px wide. Make a separate crop for the phone when the subject gets small.
- Width, height, alt text that says what it shows, AVIF or WebP, under about 300 KB for the first screen, loaded first.
- If it is a render or a drawing and could be taken for a photo, say so once on the page.
- Keep the scene file or drawing script in the repo. The next page will need the same hand.
