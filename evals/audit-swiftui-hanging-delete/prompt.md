---
description: Audit a SwiftUI list row whose delete hangs, swallows errors and has no undo
tags: [audit, macos, swiftui, smoke]
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
---

Can you review the UX of this row view from my macOS menu bar app? Users say deleting feels broken.

```swift
struct SnippetRow: View {
    let snippet: Snippet
    var store: SnippetStore
    var body: some View {
        HStack {
            Text(snippet.text).lineLimit(1)
            Spacer()
            Button { Task { try? await store.api.delete(snippet.id); await store.reload() } } label: {
                Image(systemName: "trash")
            }
        }
        .frame(width: 420, height: 44)
    }
}
```
