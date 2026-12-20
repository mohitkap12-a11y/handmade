# UX spec — <feature>

**Who & job:** <who, what they're finishing, how often>
**Surface(s):** <macOS window / menu bar / web page / CLI subcommand …>

## Actions
| Action | Trigger(s) incl. shortcut | Latency class | Pending feedback | Success signal | Failure handling | Reversible? |
|---|---|---|---|---|---|---|
| Delete item | ⌫, context menu, toolbar | short (network) | row collapses (optimistic) | row gone, next selected | row restored + inline error + Retry | Undo ⌘Z |

## States
- Loading (first):
- Refreshing:
- Empty, first run: "<real copy>"
- Empty, filtered: "<real copy>"
- Partial:
- Error: "<real copy>"
- Offline / permission:
- Overflow (long text, 10k rows):

## Keyboard & focus
- Focus on open:
- Return / Esc:
- Focus after create / delete / close:

## Platform fit
- Closest best-in-class example and what we copy:
- Conventions honoured (menus, shortcuts, flags, URL state …):

## Copy (final words, not placeholders)
- Labels:
- Help text / tooltip:
- Errors:
- Confirmations:

## Accessibility
- Labels for icon-only controls:
- Reduced motion / contrast notes:

## Out of scope / needs decision
-
