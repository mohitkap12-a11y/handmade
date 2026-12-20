# macOS — menu bar popover

## ❌ Bad
```swift
MenuBarExtra("Stash", systemImage: "sparkles") {
    VStack(spacing: 20) {
        Text("✨ Welcome to Stash! ✨").font(.largeTitle).foregroundStyle(LinearGradient(colors: [.purple, .pink], startPoint: .leading, endPoint: .trailing))
        if store.isLoading { ProgressView("Loading…") }
        ForEach(store.items) { item in Text(item.text).onTapGesture { copy(item) } }
    }
    .padding(30)
    .frame(width: 500, height: 700)
}
.menuBarExtraStyle(.window)
```
**Problems:** a decorative gradient welcome and emoji in a utility you open 50×/day. A spinner on every open. Tap gestures (no keyboard, no pressed state). No search. A fixed 500×700 window. No Quit or Settings (with no Dock icon, users can't quit). A non-template colored "sparkles" icon that isn't the product's glyph.

## ✅ Good
```swift
MenuBarExtra {
    StashPopover()          // see below
} label: {
    Image("StashTemplate")  // monochrome template asset; state variants: idle / paused
}
.menuBarExtraStyle(.window)

struct StashPopover: View {
    @State private var query = ""
    @FocusState private var searchFocused: Bool
    @State private var selection: Item.ID?
    var body: some View {
        VStack(spacing: 0) {
            TextField("Search clipboard history", text: $query)
                .textFieldStyle(.plain).padding(10).focused($searchFocused)
            Divider()
            List(store.filtered(query), selection: $selection) { item in
                ItemRow(item: item)                                    // shows cached data instantly
            }
            .overlay { if store.filtered(query).isEmpty { ContentUnavailableView.search(text: query) } }
            .onKeyPress(.return) { copySelectedAndClose(); return .handled }
            Divider()
            HStack {
                Text(store.statusLine).font(.caption).foregroundStyle(.secondary)   // "312 items · Paused"
                Spacer()
                SettingsLink { Image(systemName: "gearshape") }.help("Settings (⌘,)")
                Button("Quit") { NSApp.terminate(nil) }.keyboardShortcut("q")
            }
            .padding(8)
        }
        .frame(width: 360).frame(minHeight: 200, maxHeight: 480)
        .onAppear { searchFocused = true }
    }
}
```
**Why it's better:** opens instantly from cache and focuses search. ↑↓ + Return copies, Esc closes (system). It has a template icon, an honest status line, and Settings and Quit always reachable. Sized to content within limits, and no decoration competing with the job.
