# Coverage: what other design skills do, and where Handmade stands

In December 2026 we read ten public design skills from start to finish, listed every separate thing they help with, and checked Handmade against the list. This is that list, with what version 2 added and what it leaves out on purpose.

**76 capabilities. Version 1 covered 15 fully and 19 partly. Version 2 covers 61 fully and 6 partly. 9 are left out on purpose.**

We drew up the list and judged it ourselves, by reading, so treat it as a map and not a ranking. "Yes" means there is a guide, a command or a check for it, not that Handmade does it better. Most of these projects go deeper in their own field than Handmade does.

The ten: [affectui](https://github.com/flohoeller/affectui), [design-anti-slop](https://github.com/prathameshagrawal/design-anti-slop), [impeccable](https://github.com/pbakaus/impeccable), [ui-ux-pro-max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill), [taste-skill](https://github.com/Leonxlnx/taste-skill), [no-slop-ui](https://github.com/LeoStehlik/no-slop-ui), [anthropics/skills](https://github.com/anthropics/skills) (frontend-design, theme-factory, canvas-design and others), [no-slop-design](https://github.com/agshinrajabov/no-slop-design), [hallmark](https://github.com/Nutlope/hallmark), [emilkowalski/skills](https://github.com/emilkowalski/skills). The middle column names the ones where we saw it done well, not every project that mentions it.

## Direction and research

| Capability | Seen in | Version 1 | Version 2 | Where |
|---|---|---|---|---|
| Ask about the product, write a design brief | hallmark, impeccable, no-slop-design | yes | yes | `ux-init` |
| Study real references and measure them | no-slop-design, emilkowalski, ui-ux-pro-max | partly | yes | `design/direction.md`, `ux-direct` |
| Offer several directions that really differ | frontend-design, hallmark, impeccable | no | yes | `ux-direct` |
| Name the default page first and rule it out | frontend-design, impeccable, hallmark | no | yes | `design/direction.md` |
| Different rules for tools, reading, selling and experiences | impeccable, no-slop-design | no | yes | `design/direction.md` |
| Avoid repeating your own last design | no-slop-design, hallmark | no | yes | Direction log in `DESIGN.md` |
| User research: reviews, five-second and first-click tests | no-slop-design | no | yes | `design/research.md` |
| Build the page around the visitor's job | hallmark, taste-skill, ui-ux-pro-max | partly | yes | `design/page-shapes.md` |
| Working prototypes to choose between | emilkowalski, impeccable | no | yes | `ux-prototype` |
| A catalogue of styles, themes or section templates | hallmark, ui-ux-pro-max, taste-skill, theme-factory | no | no | On purpose, see below |
| Palettes and font pairs looked up by industry | ui-ux-pro-max | no | no | On purpose, see below |

## Visual craft

| Capability | Seen in | Version 1 | Version 2 | Where |
|---|---|---|---|---|
| Type: roles, scale, measure, line breaks | impeccable, hallmark, no-slop-design | partly | yes | `design/type-color-layout.md` |
| Colour: roles, OKLCH, dark theme | impeccable, hallmark, no-slop-design | partly | yes | `design/type-color-layout.md` |
| Layout: hierarchy, grouping, rhythm | impeccable, hallmark, taste-skill | partly | yes | `design/type-color-layout.md` |
| Icons as one set | taste-skill, ui-ux-pro-max | partly | yes | `design/visuals.md` |
| Real screenshots, photos and credit | hallmark, taste-skill | partly | yes | `design/visuals.md` |
| Turn a design up or down: bolder, quieter, simpler | impeccable | no | yes | `ux-tune` |
| Recipes for shaders, 3D, illustration and scroll scenes | taste-skill, hallmark, impeccable | no | no | On purpose, see below |
| A photo library, or image generation built in | hallmark, ui-ux-pro-max, taste-skill | no | no | On purpose, see below |

## The AI look

| Capability | Seen in | Version 1 | Version 2 | Where |
|---|---|---|---|---|
| First wave: purple gradients, emoji, hype words | all but affectui and emilkowalski | yes | yes | `core/anti-slop.md` |
| Second wave: cream and serif, eyebrow labels, side stripes | frontend-design, impeccable, hallmark, taste-skill, no-slop-design | no | yes | `core/ai-tells.md`, 20 scan rules |
| Say when each look is fine | design-anti-slop | no | yes | `core/ai-tells.md` |
| Judge clusters, not single signs | taste-skill, design-anti-slop | no | yes | Scan rule A0 |
| Exceptions with a reason on record | hallmark, impeccable | partly | yes | `keep`, `handmade-ignore` |
| Watch for over-correction | no-slop-design, taste-skill | no | yes | `core/ai-tells.md` |

## Motion

| Capability | Seen in | Version 1 | Version 2 | Where |
|---|---|---|---|---|
| Decide whether to animate at all | emilkowalski, impeccable | partly | yes | `core/motion.md` |
| Durations and curves | emilkowalski, ui-ux-pro-max, hallmark | partly | yes | `core/motion.md` |
| Interrupt an animation halfway | emilkowalski | no | yes | `ux-motion` |
| Gestures and springs | emilkowalski | no | yes | `core/motion.md` |
| Why an animation stutters | emilkowalski, impeccable | no | yes | `core/motion.md` |
| Reduced motion | all that cover motion | yes | yes | Core, scan rule MO5 |
| Remove motion safely | emilkowalski | no | yes | `ux-motion remove` |
| Name an effect from a description | emilkowalski | no | yes | `ux-motion name` |

## Product interfaces

| Capability | Seen in | Version 1 | Version 2 | Where |
|---|---|---|---|---|
| Loading, empty, error and offline states | impeccable, no-slop-ui, ui-ux-pro-max | yes | yes | Core |
| Forms | ui-ux-pro-max, no-slop-ui | yes | yes | `web/web-app.md` |
| Dashboards and tables | no-slop-ui, ui-ux-pro-max | partly | yes | `web/dashboards.md` |
| Worst-case data | emilkowalski, impeccable | no | yes | `ux-stress` |
| Chat, streaming, tool calls and approvals | affectui | no | yes | `web/ai-interfaces.md` |
| Ready-made AI components | affectui | no | no | On purpose, see below |
| Onboarding | impeccable | yes | yes | `flows/onboarding.md` |
| Charts | ui-ux-pro-max, hallmark | yes | yes | `web/charts-dataviz.md` |
| Other languages and right to left | impeccable, ui-ux-pro-max | yes | yes | `flows/i18n.md` |
| Choose a component library | emilkowalski, no-slop-ui | no | yes | `design/systems.md` |

## Platforms

| Capability | Seen in | Version 1 | Version 2 | Where |
|---|---|---|---|---|
| Websites and web apps | all | yes | yes | `web/` |
| The feel of a website on a phone | emilkowalski, hallmark | partly | yes | `web/mobile-web.md` |
| Find and fix layout shift | emilkowalski | partly | yes | `web/mobile-web.md`, page check |
| iPhone and iPad | no-slop-design, emilkowalski, impeccable | yes | yes | `ios/ios-ipados.md` |
| Android | no-slop-design, impeccable | no | yes | `android/android.md` |
| React Native and Expo animation code | emilkowalski | no | partly | Platform rules apply, no code recipes |
| Code recipes per framework | ui-ux-pro-max, no-slop-ui | no | no | On purpose, see below |

## Design systems

| Capability | Seen in | Version 1 | Version 2 | Where |
|---|---|---|---|---|
| Tokens in layers | ui-ux-pro-max, no-slop-design | partly | yes | `design/systems.md` |
| Export to CSS, Tailwind, DTCG, Swift, Kotlin | no-slop-design, hallmark | no | partly | `ux-system export`: the agent writes it, there is no converter |
| Adopt an existing system | no-slop-design, impeccable | no | yes | `ux-system adopt` |
| Extract components and find drift | impeccable, no-slop-design | no | yes | `ux-system` |
| Developer handoff | no-slop-design | no | yes | `ux-system handoff` |
| Read designs from Figma | no-slop-design | no | partly | If the agent has a Figma tool |

## Words

| Capability | Seen in | Version 1 | Version 2 | Where |
|---|---|---|---|---|
| Interface text | impeccable, frontend-design | yes | yes | `core/states-and-copy.md` |
| Page copy from checked facts | taste-skill | partly | yes | `ux-copy` |
| Signs of generated copy | taste-skill, impeccable | partly | yes | `core/copywriting.md`, scan rule A20 |

## Review and proof

| Capability | Seen in | Version 1 | Version 2 | Where |
|---|---|---|---|---|
| Full review in a fresh context | hallmark, impeccable | yes | yes | `ux-audit` |
| Review only a change | no-slop-ui, impeccable | yes | yes | `slop-check` |
| A score, usability heuristics, walking it as different people | impeccable, no-slop-design | no | yes | `ux-audit --score` |
| Scan source files | impeccable, hallmark, no-slop-design, taste-skill | yes | yes | `ux_scan.py` |
| Measure the finished page in a browser | impeccable, hallmark, taste-skill, no-slop-design | partly | yes | `render_check.py` |
| Pull request notes and code scanning output | impeccable | no | yes | `--github`, `--sarif` |
| Redesign without losing anything | hallmark, taste-skill | no | yes | `ux-redesign` |
| Learn from corrections | emilkowalski | no | yes | `ux-learn` |
| Run automatically after every edit | impeccable, taste-skill | partly | partly | Opt-in hooks, never on by default |
| Edit live in the browser, or an extension | impeccable | no | no | On purpose, see below |
| Evals with and without the skill | impeccable, hallmark, no-slop-design | yes | yes | `evals/` |

## Brand and other media

| Capability | Seen in | Version 1 | Version 2 | Where |
|---|---|---|---|---|
| Brand rules and voice | ui-ux-pro-max, brand-guidelines | partly | yes | `DESIGN.md`, `design/visuals.md` |
| Logos and app icons | ui-ux-pro-max, taste-skill | no | partly | Rules and tests. It doesn't generate them |
| Social cards and banners | ui-ux-pro-max | no | yes | `design/visuals.md` |
| Slides | ui-ux-pro-max, pptx | no | partly | How they should read. Another tool makes the file |
| Posters and generative art | canvas-design, algorithmic-art | no | no | Not interface work |
| Word, PDF and spreadsheet files | anthropics/skills | no | no | Not interface work |

## Left out on purpose

- **Catalogues of themes, section templates and industry palettes.** Choosing from a list is how pages end up alike. Handmade spends the effort on finding a reason instead. If you want a starting style quickly, hallmark and ui-ux-pro-max do that well.
- **A component library.** Your project has one, or should pick one that is maintained by people who do that full time. Handmade tells you how to choose. For AI chat and agent parts in React, look at affectui.
- **Code recipes per framework.** They go stale. The agent should read the framework's current docs. Handmade says what the result has to do.
- **Shader and scroll recipes.** A few pages need them. Most are worse for them. taste-skill covers them in depth. For one made picture, Handmade has its own Blender script.
- **A photo library and image generation.** A stand-in picture says nothing true about a product. Handmade asks for the real one, captures it, or renders a model that can’t be mistaken for a photograph.
- **Live editing in the browser.** It needs an extension or a server running. Handmade starts nothing by itself. impeccable has a good one.
- **Posters, generative art and office files.** Other skills make those. They aren't interfaces.

## Where we did not find the same depth

Menu bar and window behaviour on the Mac, command-line tools and terminal apps, email, Windows and Linux desktop conventions, paywalls and pricing without tricks, and one contract for every action that waits, fails or deletes. These were in version 1, and they are still the core.
