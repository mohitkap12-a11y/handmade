# Design systems, tokens and handoff

## Is there one already?

Look before inventing: CSS variables, a Tailwind theme, `tokens.json`, an asset catalog, a `components/ui` folder, Storybook, Figma links in the README.

| What you find | What you do |
|---|---|
| **None:** raw values everywhere | Find the values used most, name them, change one screen, then propose the rest |
| **Partial:** some variables, many exceptions | Use what exists. List the exceptions. Never start a second system beside it |
| **Real:** tokens, components, usage notes | Follow it exactly. Need something new? Build it from its tokens and flag it |
| **Third party:** shadcn/ui, Material, Fluent, Radix, Base UI | Theme it through its own tokens. Don't override its insides from outside |

A coherent system you'd have designed differently still wins. Restyling somebody's product unasked is a defect.

## Tokens in layers

```css
/* 1. values */           --blue-600: oklch(0.52 0.17 255);
/* 2. what it's for */    --action: var(--blue-600);
/* 3. where, if needed */ --button-bg: var(--action);
```

Screens use layer 2. Themes change layer 2. Layer 3 exists only where a component really needs its own knob. Name by job (`--text-quiet`), never by look (`--grey-3`) or by place (`--homepage-blue`).

Keep one source and export the rest. The Design Tokens Community Group format (`$value`, `$type`) is the one most tools read:

```json
{ "color": { "action": { "$type": "color", "$value": "#1F5FBF" } } }
```

From it: CSS variables, a Tailwind `@theme` block, a Swift `Color` extension or asset catalog, Kotlin `Color` values. If the project has no build step for this, a short script is enough. Don't add a dependency for ten values.

## Extracting

- Extract something used three times **for the same reason**. Two buttons that look alike and do different jobs stay separate.
- A component's props are decisions ("tone", "size"), not styles ("marginTop").
- Build every state once: rest, hover, focus, pressed, disabled, busy, selected, invalid, empty.
- Replace the old uses in the same change, or write down which are left. Delete the old one last.

## Drift check

Count, before and after: distinct colours, font sizes, spacing values, radii and shadows in the code, and how many come from tokens. `scripts/render_check.py` prints the same counts for the finished page. Report the outliers with file and line. Some are right: ask before flattening them.

## Choosing a component library

Take what the project already has. With nothing there, choose by what you'd have to rebuild otherwise. Focus, keyboard and screen reader behaviour for menus, dialogs, comboboxes, date pickers and tables are the expensive part. Unstyled primitives (Radix, Base UI, React Aria, Headless UI, Ark) give you that and leave the look to you. A styled kit is faster and looks like the kit. Check that it is maintained, its licence, its size, and whether it works with the framework's server rendering. The platform's own `<dialog>`, `popover`, `<details>` and `<select>` often do the job alone.

## Handoff

For someone who will build it without you:

- **Frame:** screens in order, at the smallest and largest size
- **Values:** as token names, not measured pixels
- **States:** every one, with its words
- **Behaviour:** what happens on press, on failure, on resize, on long content. Motion as from, to, duration and curve
- **Accessibility:** heading order, names, focus order, announcements
- **Not decided:** listed, with who decides
- **Done when:** checks a stranger could run

From Figma, read variables and components rather than guessing from the picture. If a design and the code disagree, ask which is right.
