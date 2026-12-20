# macOS — deleting a row (SwiftUI)

## ❌ Bad
```swift
ForEach(store.items) { item in
    HStack {
        Text(item.name)
        Spacer()
        Button { Task { try? await store.api.delete(item.id); await store.reload() } } label: {
            Image(systemName: "trash")
        }
    }
}
```
**What the user experiences:** clicks the trash icon → nothing happens for 1–2 s → the whole list reloads and jumps → if the request failed, nothing tells them. Clicking twice sends two deletes. No ⌘Z, no keyboard path, no VoiceOver label, an iOS-style inline trash button on every row.

## ✅ Good
```swift
List(selection: $selection) {
    ForEach(store.items) { item in
        ItemRow(item: item)
            .contextMenu {
                Button("Delete", role: .destructive) { store.delete([item.id], undoManager: undoManager) }
            }
    }
}
.onDeleteCommand { store.delete(selection, undoManager: undoManager) }   // ⌫ and Edit ▸ Delete
.overlay(alignment: .bottom) { if let error = store.lastError { ErrorBanner(error) { store.retry() } } }
```
```swift
@MainActor func delete(_ ids: Set<Item.ID>, undoManager: UndoManager?) {
    let removed = items.enumerated().filter { ids.contains($0.element.id) && !pending.contains($0.element.id) }
    guard !removed.isEmpty else { return }
    pending.formUnion(ids)
    withAnimation(.snappy) { items.removeAll { ids.contains($0.id) } }
    selection = nextSelection(after: removed.map(\.offset))
    undoManager?.registerUndo(withTarget: self) { $0.restore(removed, undoManager: undoManager) }
    undoManager?.setActionName(removed.count == 1 ? "Delete “\(removed[0].element.name)”" : "Delete \(removed.count) Items")
    Task {
        defer { pending.subtract(ids) }
        do { try await api.delete(ids) }
        catch { restore(removed, undoManager: nil); lastError = .init("Couldn't delete. \(error.localizedDescription)") }
    }
}
```
**Why it's better:** the row collapses instantly, the next row is selected, Edit ▸ Undo (⌘Z) and the menu item name say exactly what will be undone, ⌫ works, repeat clicks are ignored, and a failure restores the row with a specific error and Retry. No per-row trash icons cluttering a Mac list.
