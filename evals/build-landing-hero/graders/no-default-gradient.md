---
type: regex
target: { source: file, path: index.html }
pattern: "from-purple|from-violet|bg-clip-text|linear-gradient\\([^)]*(?:purple|violet|#8b5cf6|#a855f7|#7c3aed)"
flags: i
match: not_contains
---
