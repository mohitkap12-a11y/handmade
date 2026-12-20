# Scanner benchmark

`fixtures/` holds small files across SwiftUI, web (HTML/CSS/TSX), Electron, Go, Python, Rust and email. Issues are marked inline:

- `seed: ID[,ID]`: the scanner should report rule ID on this line (±1 line).
- `seed-agent: ID`: a real issue that grep can't reliably find. It's covered by the agent evals in `../evals`, and not scored here.

Files without seeds (`GoodRow.swift`, `good.tsx`, `good.go`) must produce no findings.

```
python3 benchmarks/score.py          # human summary, exits 1 below 90% recall or precision
python3 benchmarks/score.py --json
```

Since these fixtures were written together with the rules, a perfect score shows the rules work as intended. It doesn't predict precision on your codebase. Please contribute real-world misses and false positives.
