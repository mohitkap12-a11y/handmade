# SwiftUI on macOS 14+ — UX implementation patterns

Deployment target macOS 14. Anything newer goes behind `if #available(macOS 15, *)` / `if #available(macOS 26, *)` with a good fallback. Liquid Glass (`.glassEffect`, `GlassEffectContainer`) is macOS 26-only — never required for core UX; fallback to system materials.

## Async action with pending state, re-entry guard, error rollback
```swift
@MainActor @Observable final class ItemStore {
    private(set) var items: [Item] = []
    private(set) var pending: Set<Item.ID> = []
    var lastError: UserFacingError?

    func delete(_ item: Item, undoManager: UndoManager?) {
        guard !pending.contains(item.id),
              let index = items.firstIndex(where: { $0.id == item.id }) else { return }
        pending.insert(item.id)
        withAnimation(.easeOut(duration: 0.2)) { items.remove(at: index) }   // optimistic

        undoManager?.registerUndo(withTarget: self) { store in
            store.restore(item, at: index, undoManager: undoManager)
        }
        undoManager?.setActionName("Delete \(item.name)")

        Task {
            defer { pending.remove(item.id) }
            do { try await api.delete(item.id) }
            catch {
                withAnimation { items.insert(item, at: min(index, items.count)) }  // rollback
                lastError = .init("Couldn't delete “\(item.name)”.", recovery: error.localizedDescription)
            }
        }
    }
}
```
View side:
```swift
@Environment(\.undoManager) private var undoManager
List(selection: $selection) {
    ForEach(store.items) { item in
        ItemRow(item: item)
            .contextMenu { Button("Delete", role: .destructive) { store.delete(item, undoManager: undoManager) } }
    }
}
.onDeleteCommand { deleteSelection() }          // ⌫ / Edit ▸ Delete
```
Notes: `registerUndo(withTarget:)` needs a class target. Undo should also be redoable (register the inverse inside `restore`). Wire Edit menu automatically via `UndoManager` from environment.

## Buttons that wait
```swift
Button {
    Task { await model.sync() }
} label: {
    if model.isSyncing { ProgressView().controlSize(.small) } else { Label("Sync", systemImage: "arrow.triangle.2.circlepath") }
}
.disabled(model.isSyncing)
.help("Sync now (⌘R)")
.keyboardShortcut("r")
```
Keep the button's width stable when swapping to the spinner (`.frame(minWidth:)`) so the layout doesn't jump.

## Cancellation tied to view lifetime
- Prefer `.task(id: query) { await search(query) }` — auto-cancels on change/disappear; debounce with `try await Task.sleep(for: .milliseconds(250))` then `guard !Task.isCancelled`.
- Store long-running `Task` handles; cancel in `onDisappear` or when window closes. Check `Task.isCancelled` / `try Task.checkCancellation()` in loops.
- All UI state mutations on `@MainActor`. No `DispatchQueue.main.sync`. No file/network I/O in `body` or initializers.

## States
- `ContentUnavailableView` (macOS 14) for empty / no results / error:
  `ContentUnavailableView.search(text: query)` for filtered-empty;
  `ContentUnavailableView("No Snippets", systemImage: "doc.on.clipboard", description: Text("Copied text appears here."))` for first-run.
- `.redacted(reason: .placeholder)` on real row views for skeletons.
- Errors: inline banner in the content area, or `.alert(isPresented:error:actions:message:)` only for blocking failures.

## Destructive confirmation (when undo impossible)
```swift
.confirmationDialog("Delete \(count) items?", isPresented: $confirming, titleVisibility: .visible) {
    Button("Delete", role: .destructive) { deleteSelected() }
    Button("Cancel", role: .cancel) { }
} message: { Text("This can't be undone.") }
```

## Commands & keyboard
```swift
.commands {
    CommandGroup(after: .newItem) { Button("New Snippet") { … }.keyboardShortcut("n") }
    CommandMenu("Snippet") { Button("Copy to Clipboard") { … }.keyboardShortcut("c", modifiers: [.command, .shift]) }
    SidebarCommands(); ToolbarCommands(); TextEditingCommands()
}
```
- Route menu commands to the focused window/selection with `@FocusedValue` / `.focusedSceneValue`.
- `.onKeyPress` (14+) for list-level keys (Return to open, Space for preview). `.onExitCommand` for Esc.
- `.defaultFocus` / `@FocusState` to place focus on open and after actions.
- `.searchable(text:placement: .toolbar)` — ⌘F focuses automatically in many layouts; add a command if not.

## Windows & scenes
```swift
WindowGroup { ContentView() }
    .defaultSize(width: 900, height: 600)
    .windowResizability(.contentMinSize)
Settings { SettingsView() }      // ⌘, wired automatically
Window("Activity", id: "activity") { ActivityView() }   // single-instance window; open with openWindow(id:)
```
- `@SceneStorage` for per-window UI state (selection, tab, column widths); `@AppStorage` for preferences.
- `SettingsLink` / `@Environment(\.openSettings)` (14+) to open Settings from UI.
- `NavigationSplitView` with `columnVisibility` persisted; `.navigationSplitViewColumnWidth(min:ideal:max:)`.
- `Table` with `sortOrder` binding and `.contextMenu(forSelectionType:)` for data-heavy views.
- `.toolbar { ToolbarItem(placement: .primaryAction) { … } }`; `.toolbarRole(.editor)` where fitting.

## Drag, drop, copy
- `.draggable(item)` / `.dropDestination(for: URL.self)` (13+); `Transferable` conformance for your models.
- `.copyable([text])` + Edit ▸ Copy works on selection.
- Reveal in Finder: `NSWorkspace.shared.activateFileViewerSelecting([url])`.

## Appearance
- System fonts via text styles (`.font(.headline)`); `.monospacedDigit()` for changing numbers; `.monospaced()` for code.
- Semantic colors only; custom brand colors defined in asset catalog with light/dark/high-contrast variants.
- SF Symbols at matching weight to adjacent text; `.symbolRenderingMode(.hierarchical)`; `.contentTransition(.symbolEffect(.replace))` for state swaps (14+).
- Materials: `.background(.regularMaterial)` only where Apple uses them; check `accessibilityReduceTransparency`.
- Animate with `withAnimation(.snappy)` / `.smooth` (14+); guard with `accessibilityReduceMotion`.

## Common SwiftUI-on-Mac UX smells (flag them)
- `.frame(width:height:)` fixed sizes on windows/containers → clipping at other sizes/fonts.
- iOS idioms: `NavigationStack` push-everything instead of split view; big rounded full-width buttons; tab bar at bottom; swipe-only actions with no context menu/keyboard path.
- `.onTapGesture` on things that should be `Button` (loses keyboard, accessibility, pressed state).
- Hardcoded `Color.white/black`, `.font(.system(size: 17))`.
- `try?` swallowing errors on user actions.
- `.sheet` for something that should be a separate window (long-lived tools/inspectors).
- Missing `.help()` on icon buttons; missing `accessibilityLabel`.
- `Timer.publish(every: 0.1…)` polling for state that could be event-driven.
- Alerts used as success notifications.
