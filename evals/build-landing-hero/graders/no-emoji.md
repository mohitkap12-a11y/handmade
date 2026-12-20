---
type: regex
target: { source: file, path: index.html }
pattern: "[\\u{1F300}-\\u{1FAFF}\\u{2728}\\u{2705}\\u{1F680}]"
flags: u
match: not_contains
---
