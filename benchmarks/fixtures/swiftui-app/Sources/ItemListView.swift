import SwiftUI

// seed-agent: C7 no empty state when items is empty
struct ItemListView: View {
    @State var store: ItemStore
    @State private var showSaved = false

    var body: some View {
        VStack {
            Text("\(store.items.count) " + (store.items.count == 1 ? "item" : "items")) // seed: F5
                .font(.system(size: 22)) // seed: M8
                .foregroundStyle(Color.white) // seed: M8
            List(store.items) { item in
                HStack {
                    Text(item.name)
                        .onTapGesture { store.open(item) } // seed: C11
                    Spacer()
                    Button(role: .destructive) { // seed: C1,C5
                        Task { try? await store.api.delete(item.id) } // seed: C3
                    } label: { Image(systemName: "trash") } // seed: C12
                }
            }
            Button("Sync") { // seed: C5
                Task { await store.sync() }
            }
        }
        .frame(width: 480, height: 640) // seed: M4
        .alert("Saved successfully", isPresented: $showSaved) { } // seed: C14
        .alert("Success", isPresented: $showSaved) { } // seed: C14
        .onAppear {
            let data = try? Data(contentsOf: store.cacheURL) // seed: C2
            store.load(data)
        }
    }
}
