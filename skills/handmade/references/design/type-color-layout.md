# Type, colour and layout

The craft floor. It holds for any direction. On Apple platforms, Windows and Android, the platform's own scale and semantic colours come first.

## Type

- **Roles, not sizes.** Name what each size is for: title, section, item, body, label, data. Most screens need four to six. If two roles are hard to tell apart, change one by at least a fifth or merge them.
- **Scale.** Work screens use a tight ratio (about 1.15 to 1.2) and few steps. Pages meant to persuade can jump much further.
- **Body** is 16 to 18 px on the web with a line-height of 1.5 to 1.65. Nothing people need to read is under 12 px.
- **Measure** is 45 to 75 characters. Set it in `ch` on the text, not on the section.
- **Large type** needs less line-height (1.0 to 1.15) and slightly tighter tracking, never beyond -0.04 em. Light text on dark needs a touch more line-height and weight.
- **Two families at most.** A third is only for code or figures. Load only the weights you use, preload the one above the fold, and match the fallback's metrics so nothing jumps.
- **Numbers that line up** use `font-variant-numeric: tabular-nums` and align right.
- **Line breaks:** `text-wrap: balance` for headings, `pretty` for paragraphs. Keep a number with its unit. Break by hand only between phrases, and check it at 320 px.
- **Languages:** test the real ones. A face without the needed script falls back in the middle of a word.

## Colour

- **Give every colour a role:** ground, raised surface, text, quiet text, line, action, focus, and the four states. A colour without a role goes.
- **Build in OKLCH** so steps look even. Lower the chroma near black and near white.
- **One action colour.** If it also decorates, the action disappears.
- **Dosage is a decision.** One accent at 5% of the page and one colour across half of it are both valid. An accident isn't.
- **Contrast:** 4.5:1 for text, 3:1 for large text, icons, field borders and focus rings. Check hover, disabled, selected, placeholder and text on images.
- **Quiet text on a coloured ground** is a tint of that ground, not grey.
- **Meaning needs a second sign:** a word, an icon or a shape beside the colour.
- **Dark theme** is its own composition. Raised surfaces get lighter, shadows mostly stop working, saturated colours need toning down. Ground around 12 to 20% lightness, text a little below white. Don't invert.
- **Light or dark** follows the place it's used and the user's setting, not the category.

## Layout

- **Say what leads.** Before moving boxes, write the reading order: first, second, then the groups.
- **Group with space.** Space inside a group is clearly smaller than space between groups, by half or more. A heading sits closer to what it introduces than to what came before.
- **One spacing scale** (4, 8, 12, 16, 24, 32, 48, 72, 112) and no values outside it.
- **Vary the rhythm on purpose.** The same gap everywhere reads as a list. One big pause marks what matters.
- **Cards** are for things that can be moved, opened or compared as objects. Text doesn't need one.
- **Radius:** pick a small set. An inner corner is the outer one minus the gap between them.
- **Align optically** after aligning by number. Play triangles, quotes and icons beside text usually need a nudge.
- **Container queries** when a component lives in places of different widths. Media queries for the page.
- **Order in the code** matches the order on screen, so Tab goes where the eye goes.
- **Full width isn't a goal.** At 1920 px, most pages need a limit and some need a second column.

## Turning it up or down

| Asked for | Do | Don't |
|---|---|---|
| **Bolder** | Take the strongest move the page already has and use it at full strength in one place | Add effects, colours or a second display face |
| **Quieter** | Fewer weights, fewer colours, shorter motion, more even spacing | Turn everything grey and small |
| **Simpler** | Remove steps, options and repeats. Choose defaults | Hide things people need, or drop labels |
| **Denser** | Tighter rows, smaller gaps, more columns, same type size | Shrink the text |
| **Airier** | Fewer things per screen | Only add padding |
| **Warmer** | Words first, then a colour or a face | Rounded corners and emoji |
| **More delightful** | One moment that belongs to this product, placed where effort ends | Confetti for a save |

Change one dial at a time, only where asked, and show before and after.
