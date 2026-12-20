# Charts & data visualization (web, Swift Charts, terminals)

A chart answers one question. If you can't say the question in a sentence, don't draw the chart.

## Choose the form
| Question | Use | Avoid |
|---|---|---|
| Change over time | line (bars for few discrete periods) | pie, area stacks with many series |
| Compare categories | horizontal bar, sorted | 3D bars, radar |
| Part of whole (2–4 parts) | stacked bar / single 100% bar | pie with > 4 slices, donut as decoration |
| Distribution | histogram, box, dot/strip | average alone |
| Relationship | scatter | dual-axis line charts |
| One number | big number + delta + sparkline | gauge |

## Make it readable
- Title states the takeaway ("Sync time dropped 40% after v2.3"), and the subtitle states the metric and units.
- Label directly at line ends or on bars instead of a legend when ≤ 5 series. Units on axes. Format numbers (`1.2k`, locale-aware).
- Bar charts start at zero. Line charts may not, but make that obvious.
- Sort categorical bars by value unless the order carries meaning.
- ≤ 5–7 colors. Use one highlight color for the series that matters and grey for context. Colorblind-safe palettes (avoid red/green as the only distinction). Add patterns or labels for print and colorblind users.
- Gridlines light or absent. No chart junk: no shadows, gradients, 3D, or decorative icons.
- Dark mode palette tuned separately, not inverted.
- Small multiples beat a spaghetti chart with 10 lines.

## Interaction
- Tooltips show exact values and the date with units, and are reachable by keyboard (focusable points or a crosshair moved with the arrow keys).
- Hover never hides data. Touch: tap to show values.
- Provide the underlying table (toggle or "View data" link) and CSV export for dashboards.
- Loading: a skeleton shaped like the chart, not a spinner in a blank box. Empty: "No data for this range" with a range control. Partial data is marked.
- Time ranges: sensible presets (24h, 7d, 30d, 1y) plus custom, with the range and time zone shown.

## Accessibility
- `role="img"` with `aria-label` summarizing the takeaway, plus a data table for screen readers. Swift Charts: `.accessibilityLabel`/`.accessibilityValue` per mark, or an audio graph via `AXChartDescriptor`.
- Contrast of lines and bars ≥ 3:1 against the background.

## Terminal charts
- Sparklines (`▁▂▃▅▇`) and horizontal bars with numbers beside them. Always print the numeric values too. Use an ASCII fallback.

## Dashboards
- Top row: 3–5 key numbers with deltas and comparison periods. Below: trends. Then breakdowns. Most important at top-left.
- Every number links to its detail. Show the last-updated time and data freshness.
