# Interaction Feedback — the highest-value rules

Read fully for every audit and every new feature. Most "feels janky" complaints live here.

## §1 Inventory every action
For each user action record: trigger (button, shortcut, menu, drag, command), what it mutates, where it does I/O (disk, network, subprocess, device), expected latency, failure modes, and whether it's reversible.

## §2 The async action contract
Any action that can take > 100 ms MUST implement all of:

1. **Immediate acknowledgement** (< 100 ms): pressed state, row highlight, or optimistic result.
2. **Re-entry guard**: the trigger is disabled or ignores repeats while pending. No double-submit, no double-delete, no duplicate network calls.
3. **Pending indicator** placed **at the point of action** (inside/next to the button or row), not a global blocking overlay. Delay showing it ~300 ms so fast operations don't flicker; once shown, keep it ≥ ~400 ms so it doesn't strobe.
4. **Rest of UI stays usable.** Never block the main/UI thread. Never a modal spinner for something the user didn't wait on intentionally.
5. **Completion signal** proportional to importance: the result appearing *is* the signal for most actions; add a subtle confirmation only when the result isn't visible (e.g. "Copied", "Saved to ~/Downloads").
6. **Failure handling**: roll back optimistic changes, show specific inline error near where the action happened, offer Retry. Never swallow errors (`catch {}`, `try?` with no fallback, `.catch(() => {})`).
7. **Cancellation** for anything > ~3 s or user-abandonable: Cancel button / Esc / Ctrl-C; cancel when the view disappears or the window closes; no orphan work updating dead UI.
8. **Stale-response safety**: if user triggers again or navigates away, late responses must not overwrite newer state (track request IDs / cancel previous task).

### Optimistic vs pessimistic
- **Optimistic** (update UI first, reconcile later) for: delete, toggle, rename, reorder, like/star, move — anything that usually succeeds and is reversible.
- **Pessimistic** (wait for confirmation) for: payments, sending messages/emails, publishing, irreversible external effects, anything where showing success then failing would mislead.

## §3 Motion that explains, not decorates
- Animate **state changes** so the eye can follow: rows inserting/removing, panels expanding, items moving. 150–250 ms, ease-out both ways, with the exit about a quarter shorter. Android's own exit curve is the exception. Values, gates and interruption rules: `motion.md`.
- Removal: collapse the row's height smoothly — never a hard jump that shifts everything under the pointer.
- Respect Reduce Motion / `prefers-reduced-motion`: replace movement with cross-fades or instant changes.
- Never animate for its own sake on things the user does 100×/day. No bounce on every click.

## §4 Destructive actions
Choose in this order:
1. **Undo** (best): perform immediately + make it reversible.
   - **macOS native**: register with `UndoManager` so **Edit ▸ Undo (⌘Z)** works — this is the platform convention. Optionally add a brief inline "Deleted ‘X’ · Undo" banner for discoverability in apps where ⌘Z isn't obvious (menu bar popovers).
   - **Web / Electron**: toast or inline banner "Deleted ‘X’ — Undo" for ~5–8 s, keyboard reachable, plus ⌘/Ctrl+Z where it makes sense. Delay the real server delete until the toast expires or use soft-delete.
   - **CLI**: move to trash / keep backup, print how to restore; or require `--force` for permanent.
2. **Confirmation** only when undo is impossible (external side effects, permanent purge, bulk > N items). Dialog must:
   - name the thing ("Delete 14 snippets?" not "Are you sure?"),
   - state consequence ("This can't be undone."),
   - use a verb on the destructive button ("Delete", not "OK"/"Yes"), styled destructive,
   - default focus on the **safe** button; Esc cancels.
3. **Typed confirmation** (type the name) only for catastrophic, rare actions (delete account/project).

Never: silent destructive action, confirmation for routine reversible actions (confirmation fatigue), destructive button as default.

## §5 Input & forms
- Never lose user input: on error, keep fields filled; on accidental close, warn or autosave drafts.
- Validate on blur / on submit, not on every keystroke while still typing; clear an error as soon as the field becomes valid.
- Error message next to the field, plus summary at top for long forms; focus first invalid field.
- Submit button stays enabled (disabled submit hides *why*); validate on press and explain.
- Correct input types / keyboards / autocomplete attributes; paste must always work (never block paste in password/OTP fields).
- Return submits single-line forms; Esc cancels sheets/dialogs/popovers.

## §6 Selection, focus, and continuity
- After deleting a selected item, select the next (or previous if last) — never leave nothing selected in a list the user is working through.
- After creating an item, select it and focus its name field if naming is expected.
- After closing a sheet/dialog, return focus to the control that opened it.
- Preserve scroll position, selection, expanded state, window size/position, and last-used tab across navigation and relaunch.
- Search/filter: keep the query visible; show "No results for ‘xyz’" with a clear-filter action.

## §7 Background work & notifications
- Long jobs continue in background with visible status (menu bar icon state, dock badge, progress row, terminal progress line).
- Notify on completion only if the user likely left (> ~10 s) and only once. Never notification spam.
- Background refresh must not steal focus, move content under the pointer, or reset scroll.

## §8 Copy-to-clipboard & quick actions
- Show transient confirmation ("Copied") at the point of action for ~1.5 s; swap icon to a check.
- Copy exactly what the user expects (no trailing newline, no ANSI codes, no hidden characters).

## Worked example — the hanging delete button
Bad: `Button("Delete") { Task { try await store.delete(item) } }` → no disabled state, row stays until server responds, then jumps out; errors vanish.

Good (shape, any stack):
1. On press: remove row from visible list with collapse animation; select next row.
2. Register undo (⌘Z / toast) that reinserts at same index.
3. Perform deletion in background; guard against repeat.
4. On failure: reinsert row at original index, show inline error with Retry.
5. On view dismissal mid-flight: the operation still completes or is safely cancelled — no crash, no ghost UI.
