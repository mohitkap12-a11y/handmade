import SwiftUI

struct GoodRow: View {
    let item: Item
    @Environment(\.undoManager) private var undoManager
    var store: ItemStore

    var body: some View {
        HStack {
            Label(item.name, systemImage: "doc.on.clipboard")
            Spacer()
            Button { store.copy(item) } label: { Image(systemName: "doc.on.doc") }
                .accessibilityLabel("Copy \(item.name)")
                .help("Copy to clipboard")
        }
        .contextMenu {
            Button("Delete", role: .destructive) { store.delete([item.id], undoManager: undoManager) }
        }
        .font(.body)
        .foregroundStyle(.primary)
    }
}
