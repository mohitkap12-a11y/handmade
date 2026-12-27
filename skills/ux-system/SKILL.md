---
name: ux-system
description: Work with design systems - extract tokens and components from existing code, adopt an existing system, find drift, export tokens (CSS, Tailwind, DTCG JSON, Swift, Kotlin), choose a component library, or write a developer handoff. Use for "design tokens", "design system", "inconsistent styles", "handoff".
argument-hint: "[audit | extract | export <format> | adopt | handoff] [where]"
---

# /ux-system

Ask: $ARGUMENTS (default: `audit`)

Load `${CLAUDE_SKILL_DIR}/../handmade/references/design/systems.md`.

- **audit:** say which of the four levels the project is at. Count distinct colours, sizes, spacing values, radii and shadows, and how many come from tokens. List outliers with file and line. Read-only.
- **extract:** propose names and layers first. After a yes, move one screen or component over completely, then list what is left.
- **export:** from the single source to the format asked for. Check a few values in the result against the source.
- **adopt:** read the system's own docs and components, map the project's needs to them, and list the gaps. Theme through its tokens.
- **handoff:** write the handoff described in the guide, with every state and its real words.

Ask before flattening an outlier: some are right. Don't add a dependency or a build step without a reason the user agrees with.
