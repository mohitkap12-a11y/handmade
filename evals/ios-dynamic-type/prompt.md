---
description: Review iOS view for Dynamic Type and touch targets
tags: [audit, ios]
max_turns: 10
allowed_tools: [Read, Skill]
---

Is anything wrong with this iPhone screen from a UX point of view?

```swift
struct PlanCard: View {
    var body: some View {
        VStack(alignment: .leading) {
            Text("Pro Plan").font(.system(size: 22, weight: .bold))
            Text("Unlimited history, sync across devices").font(.system(size: 13))
            HStack {
                Spacer()
                Image(systemName: "xmark").font(.system(size: 10)).onTapGesture { dismiss() }
            }
        }
        .frame(width: 340, height: 120)
    }
}
```
