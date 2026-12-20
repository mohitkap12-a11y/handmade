import SwiftUI

@main struct StashApp: App { // seed: M5
    @State var store = ItemStore()
    var body: some Scene {
        MenuBarExtra("Stash", systemImage: "sparkles") { // seed: MB1
            ItemListView(store: store)
                .glassEffect() // seed: M14
        }
        .menuBarExtraStyle(.window)
    }
}

final class Poller {
    let timer = Timer.publish(every: 0.1, on: .main, in: .common) // seed: M13
}
