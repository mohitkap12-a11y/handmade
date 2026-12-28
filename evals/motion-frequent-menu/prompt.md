---
description: Judge an animation by how often it is seen
tags: [audit, web, motion]
max_turns: 10
allowed_tools: [Read, Skill]
---

My command palette opens with Cmd+K and people use it all day. It feels off. What should I change?

```css
.palette { transform: scale(0); opacity: 0; transition: all 450ms ease-in; }
.palette.open { transform: scale(1); opacity: 1; }
```
