# DESIGN.md: Handmade

> How Handmade's own surfaces look, sound and behave: website, README, scanner output, reports. Written with `/handmade:ux-init` and `/handmade:ux-direct`. It is also a real example of the template.

## 1. Product
- **What it is:** a design plugin for coding agents. Skills, two reviewer agents, a source scanner and a page check.
- **Who uses it, and in what moment:** developers who ship apps, sites and command-line tools with an agent. They meet the website once, on a phone or between two terminal windows, while deciding whether to install. Later they come back to the docs for one command.
- **The job it does better than anything else:** turns "make it not look AI-made" into things you can check, and hands the check to someone who didn't write the code.
- **Kind of page:** the home page sells, the docs are for reading, the reports are a tool.
- **Platforms and minimums:** evergreen browsers. Everything reads without JavaScript. Python 3.8 or later for the scripts.

## 2. Personality
- **Is:** exact, plain, friendly
- **Is not:** loud, precious, clever
- **If it were a physical object:** a tailor's tape measure. It is yellow so you can find it, and it only says how long things are.

## 3. References
| Product | What to take | What not to take |
|---|---|---|
| Tailor's and builder's tapes | Black marks on yellow, numbers you read at a glance, red for the points that matter | Wear, metal, stitching, any texture |
| Atkinson Hyperlegible, by the Braille Institute | Letters made to be told apart, which suits a tool that checks legibility | |
| clig.dev | One long page that is worth reading, examples before rules | |
| A teacher's marks on a page | Numbered marks beside the exact spot, one plain sentence each | Handwriting, red ink splashes |

## 4. Platform stance
- Semantic HTML, no framework, no build step in the browser, no third-party request.
- Follows the reader's light or dark setting and their reduced motion setting. Works from 320 pixels and at 200% zoom.

## 5. Visual tokens
- **Type:** Atkinson Hyperlegible Next for everything, Atkinson Hyperlegible Mono for commands and code. Both self-hosted, SIL Open Font License. Weights 400, 700 to 800. Steps in px: 15, 16, 17 (body, line height 1.55), 20, 21, 28 to 40 (section), 38 to 68 (page title). Lines stop at about 75 characters.
- **Colour:**
  | Token | Light | Dark | Use |
  |---|---|---|---|
  | `--ground` | `#FFFFFF` | `#17181A` | page |
  | `--sheet` | `#F2F3F5` | `#232629` | a surface that groups things |
  | `--ink` | `#17181A` | `#F1F2F3` | text |
  | `--quiet` | `#53575C` | `#B3B8BD` | secondary text |
  | `--line` | `#D3D6DA` | `#3A3E43` | separators, never the only sign of a control |
  | `--edge` | `#7C8288` | `#868C92` | outlines of controls, 3:1 or more |
  | `--tape` | `#FFD21F` | `#FFD21F` | the tape, the lead on light, the row you jumped to |
  | `--mark` | `#C21F2B` | `#FF8583` | a problem, and nothing else |
  | `--done` | `#1C6B3F` | `#7BCB97` | a problem that is fixed, and nothing else |
  Every text pair is 4.5:1 or better on the surface it sits on. Red and green always come with a word or a number. In dark the lead turns grey, because a screen of yellow at night is unkind; the tape itself stays yellow.
- **Spacing:** 4, 8, 12, 16, 24, 32, 48, 72, 112 px.
- **Corners:** 6 px on controls and commands, square on everything else.
- **Shadows:** none.
- **Icons:** none beyond the logo. Words instead.
- **Motion:** the answer to a press, 160 ms, ease out. Nothing moves by itself, and nothing on scroll. Reduced motion means instant.

## 6. Signature detail
**The tape is a real ruler.** One mark is ten CSS pixels, counted from the left edge of the window. The red arrows sit at 320, 390, 768 and 1280, the widths the page check opens. Narrow the window and you can read how wide it is. It appears once, under the header, and is never used as decoration.

## 7. Voice
- Say the thing, then stop. Name the problem with a real example before the rule.
- "I" when it is Mohit's own experience, on the case study only. "Handmade" everywhere else, and "you" for the reader.
- Sentence case. Commands in code. British spelling on the site and in the docs.
- Never: unlock, supercharge, seamless, effortless, elevate, empower, revolutionise, next-gen, "simply", "just".
- Every number says what was measured and links to how. No testimonials, user counts or stars.
- Scanner errors: `error: <what>`, `<why>`, `fix: <command>`.

## 8. Glossary
| Concept | Our word | Never call it |
|---|---|---|
| a scanner hit | lead | violation, error |
| P0 to P3 | level | priority |
| `/handmade:*` | command | slash prompt, macro |
| `ux-auditor`, `ux-verifier` | reviewer, agent | bot, assistant |
| the generic result | the AI look | slop, on the site. "Slop" stays in command names |

## 9. Interaction commitments
- Every command has a copy button. "Copied" shows on the button, and the text stays selectable.
- Both demos work by keyboard, tell a screen reader what changed, and can be put back.
- Without JavaScript, the demos say so and link to the same content as text.

## 10. Do and don't
- Do show the real output of the plugin.
- Do put the install command in the first screen, and again at the end.
- Don't add a section because other product pages have one.
- Don't use yellow for a second meaning. It marks where to look first.

## 11. Accessibility commitments
Text 4.5:1, control edges 3:1, visible focus everywhere, a skip link, landmarks, full keyboard use, targets of at least 24 px (44 for main controls), nothing lost at 320 px or 200% zoom.

## Kept on purpose
- **A yellow and black lead (looks like a construction site or a taxi):** it is the tape. It is also the easiest pair to read there is.
- **The case study's grid of 40 small squares:** each one is a check from the first review, and the underlined ones link to the story. It is data, not decoration.
- **Low contrast in the case study's colour samples:** they show the app's real before and after colours. The numbers beside them are normal text.

## Learned
- 2026-12-27: keep MacPeek Remote's new score off the case study until its release is out. ("Wait for the release")

## Direction log
- **2026-12-21, first site:** cream paper, a soft serif (Fraunces), a terracotta accent, dashed stitches from the logo. Replaced. By the end of the year it was the look agents reach for when told to avoid purple gradients, and Handmade's own scanner now flags it.
- **2026-12-27, chosen:** the tape measure, described above.
- **2026-12-27, rejected:** a dark console page (every developer tool has one), and a printed style guide with a serif (the first site again, in black and white).

_Last reviewed: 2026-12-27_
