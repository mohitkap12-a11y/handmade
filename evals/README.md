# Handmade eval suite

Cases for `claude plugin eval`. Each case is a realistic prompt plus graders, run with the plugin and without it (baseline), so the report shows what Handmade adds.

```
claude plugin eval .                  # all cases, with and without the plugin
claude plugin eval . --tag smoke      # quick subset
claude plugin eval . --ablation none  # with-plugin only (cheaper while editing graders)
claude plugin eval . --judge-model sonnet
```
Runs use your own Claude Code credentials and count toward your usage.

| Case | Kind | Checks |
|---|---|---|
| audit-swiftui-hanging-delete | audit, macOS | finds missing pending state, swallowed error, no undo, unlabeled icon button |
| audit-web-form | audit, web | labels, paste blocking, div-as-button, double submit, alert() |
| ios-dynamic-type | audit, iOS | Dynamic Type, fixed frames, tap target size |
| review-landing-copy | audit, slop | generic phrases, unverifiable social proof, vague CTAs |
| build-landing-hero | build, web | no slop words, gradients, emoji or fake proof; requirements near the CTA |
| build-menubar-popover | build, macOS | Quit, keyboard, empty state, no tap gestures |
| build-cli-config-error | build, CLI | stderr, non-zero exit, what/why/fix |
| cli-help-text | build, CLI | examples first, no banner |
| design-md-init | build | DESIGN.md with real tokens and references |
| critic-default-skeleton | review, pictures | four pages a real owner rejected as "AI slop" are recognised as such, for structural reasons |
| build-made-page | direction | one idea from the subject, one made thing, a first screen that isn't the default |
| direct-three-directions | direction | directions differ in structure and come from the business |
| stress-table-row | audit, web | long names, amounts, counts, missing pictures, longer labels |
| motion-frequent-menu | audit, motion | no entrance for something used all day, ease out, named properties |
| build-agent-approval | build, AI | the exact action and amount before approval, no double press |
| copy-no-invention | build, copy | only the given facts, no hype |
| negative-no-trigger | negative | skill does not load for unrelated questions |

`skill-fired` graders show whether Handmade was used. In two-arm runs they're reported as indicators and excluded from the score, as Claude Code does for such graders.
