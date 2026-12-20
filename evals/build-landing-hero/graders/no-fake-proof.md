---
type: regex
target: { source: file, path: index.html }
pattern: "(?:trusted by|loved by|used by|join)\\s+[\\d.,]+\\s*(?:k|m)?\\+?\\s*(?:teams|users|developers|companies|people)|★★★★★|⭐"
flags: i
match: not_contains
---
