# DESIGN.md: Handmade

> How Handmade's own surfaces look, sound and behave: website, README, scanner output, reports. Written with `/handmade:ux-init` and `/handmade:ux-direct`. It is also a real example of the template.

## 1. Product
- **What it is:** a design plugin for coding agents. Skills, three reviewer agents, a source scanner and a page check.
- **Who uses it, and in what moment:** developers who ship apps, sites and command-line tools with an agent. They meet the website once, on a phone or between two terminal windows, while deciding whether to install. Later they come back to the docs for one command.
- **The job it does better than anything else:** takes an interface from a first direction to a checked result, and hands the check to someone who didn't build it.
- **Kind of page:** the home page sells, the docs are for reading, the reports are a tool.
- **Platforms and minimums:** evergreen browsers. Everything reads without JavaScript. Python 3.8 or later for the scripts, Blender for the picture script.

## 2. Personality
- **Is:** practical, warm, exact
- **Is not:** loud, precious, clever
- **If it were a place:** a small workshop with the lights still on, where you can see every room at once.

## 3. The idea
**A house cut open.** The plugin does five kinds of work, and each one has a room: decide in the drawing room under the roof, write in the red room, build on the workshop floor, check in the bright room, and keep the commands in a cabinet of drawers. Interface parts are things somebody is making there: a switch the size of a table, a painted Save sign, a pointer sawn from plywood. The home page walks through the rooms and ends at the front door, where you install it.

| Looked at | What to take | What not to take |
|---|---|---|
| Section models and doll's houses | One object that explains the whole, rooms you recognise by light | Toy faces, cuteness |
| Playdate, Teenage Engineering, Things | One made object carries the page, the headline stays plain | Their colours and layouts |
| Painted shop signs and card cabinets | Words on real surfaces, brass, enamel, slab letters | Fake age, stains, torn paper |

## 4. Platform stance
- Semantic HTML, no framework, no build step in the browser, no third-party request.
- The home page has one look, a house at dusk. The other pages follow the reader's light or dark setting.
- Follows the reduced motion setting. Works from 320 pixels and at 200% zoom.

## 5. Visual tokens
- **Type:** Solway for everything, 400 and 700. Spline Sans Mono 500 for commands and code. Both self-hosted, SIL Open Font License. Docs body 17 px on a line height of 1.55. Lines stop at about 75 characters.
- **Colour, on every page but the home page:**
  | Token | Light | Dark | Use |
  |---|---|---|---|
  | `--ground` | `#F3F7F8` | `#0F2233` | page: the pale wall of the testing room, or the night outside |
  | `--sheet` | `#E0E9EC` | `#1A3247` | a surface that groups things |
  | `--ink` | `#1A2A35` | `#F7EEDC` | text |
  | `--quiet` | `#485965` | `#BCC8D0` | secondary text |
  | `--line` | `#C3D0D5` | `#2D475C` | separators, never the only sign of a control |
  | `--edge` | `#6B7D88` | `#8299A9` | outlines of controls, 3:1 or more |
  | `--night` | `#0C2238` | `#0A1A2A` | header, lead and footer |
  | `--board` | `#101F2C` | `#08131D` | the dark face of a sign that holds a command |
  | `--lamp` | `#FFD08A` | `#FFD08A` | what you can press on a sign, and the row you jumped to |
  | `--mark` | `#A8281E` | `#FF9D8A` | a problem, and nothing else |
  | `--done` | `#1D6041` | `#8FD2AA` | a problem that is fixed, and nothing else |
  Every text pair is 4.5:1 or better on the surface it sits on. Text on a picture is measured on the picture's own pixels. Red and green always come with a word or a number.
- **Spacing:** 4, 8, 12, 16, 24, 32, 48, 72 px.
- **Corners:** 4 px on controls, square on everything else.
- **Edges:** sawn plywood, where the page passes from one floor to the next, under the header, and around a command.
- **Icons:** none beyond the logo. Words instead.
- **Motion:** a drawer comes out in 160 ms when you choose it. Nothing moves by itself, and nothing on scroll. Reduced motion means instant.

## 6. Pictures
- Modelled and rendered in Blender with the plugin's own `studio.py`, one house with many cameras, so every room belongs to the same building.
- Words that matter are page text laid on a blank sign, label or card, never part of the picture.
- A scene is a model and looks like one. It never stands in for a photograph or a real screen.
- Real screenshots stay sharp and unretouched, and say when their data is a sample.

## 7. Signature detail
**The commands live in drawers.** Choose one and it slides out, and its card stands on top of the cabinet with the command to copy. On a phone, five wide drawers hold the same cards.

## 8. Voice
- Say the thing, then stop. Name the problem with a real example before the rule.
- "I" when it is Mohit's own experience, on the case study only. "Handmade" everywhere else, and "you" for the reader.
- Sentence case. Commands in code. British spelling on the site and in the docs.
- Never: unlock, supercharge, seamless, effortless, elevate, empower, revolutionise, next-gen, "simply", "just".
- Every number says what was measured. No testimonials, user counts or stars.
- Scanner errors: `error: <what>`, `<why>`, `fix: <command>`.

## 9. Glossary
| Concept | Our word | Never call it |
|---|---|---|
| a scanner hit | lead | violation, error |
| P0 to P3 | level | priority |
| `/handmade:*` | command | slash prompt, macro |
| `ux-auditor`, `ux-verifier`, `ux-critic` | reviewer, agent | bot, assistant |
| the generic result | the AI look | slop, on the site. "Slop" stays in command names |

## 10. Interaction commitments
- Every command has a copy button. "Copied" shows on the button, and the text stays selectable.
- The drawers and the case study's demo work by keyboard and tell a screen reader what changed.
- Without JavaScript, all the commands stand in a plain list.

## 11. Do and don't
- Do put the install command in the first screen, and again at the end.
- Do give each section its own room, light and place for the words.
- Don't add a section because other product pages have one.
- Don't explain the house on the page. People can see it.

## 12. Accessibility commitments
Text 4.5:1, control edges 3:1, visible focus everywhere, a skip link, landmarks, full keyboard use, targets of at least 24 px (44 for main controls), nothing lost at 320 px or 200% zoom.

## Kept on purpose
- **The case study's grid of 40 small squares:** each one is a check from the first review, and the underlined ones link to the story. It is data, not decoration.
- **Low contrast in the case study's colour samples:** they show the app's real before and after colours. The numbers beside them are normal text.

## Learned
- 2026-12-27: keep MacPeek Remote's new score off the case study until its release is out. ("Wait for the release")
- 2026-12-27: pages that pass every rule can still look generated. Start from one idea and one made thing. ("The websites are still looking like ai slops")

## Direction log
- **2026-12-21, first site:** cream paper, a soft serif, a terracotta accent, dashed stitches from the logo. Replaced. By the end of the year it was the look agents reach for when told to avoid purple gradients, and Handmade's own scanner now flags it.
- **2026-12-27, rejected:** a yellow tape measure, a before and after page, a review room, a wall of prints, and a lift panel.
- **2026-12-28, chosen:** the house cut open, from three drafts. The other two were a pop-up book and a sunlit loft.

_Last reviewed: 2026-12-28_
