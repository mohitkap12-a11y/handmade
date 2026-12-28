# Interfaces for AI features and agents

People can't see what a model is doing, can't predict how long it takes, and can't tell a good answer from a confident one. The interface has to carry that. IDs refer to `review-checklist.md`.

## AG1 Waiting

| Wait | Show |
|---|---|
| Under 1 s | Nothing beyond the press |
| 1 to 10 s | One quiet indicator where the answer will appear |
| Longer, or several steps | What it is doing now, in plain words, taken from real events. Time passed. A way to stop |

Labels come from what is happening. "Searching the web" in an app that doesn't search is a lie. Never fake progress, and don't rotate cute phrases.

## AG2 Streaming

- Text appears steadily and the page doesn't jump. Follow the end only while the reader is at the bottom. If they scroll up, stay there and offer "Jump to latest".
- Stop is always visible while it runs, and keeps what has arrived.
- Half-arrived tables, code and links are shown as text until they're complete.
- Don't announce every token to screen readers. Announce the start, the end and any question.

## AG3 What it did

- One line per tool call, in human words, with its result: "Read 3 files", "Ran the tests, 2 failed". Details folded underneath, real inputs and outputs inside.
- Failed steps stay visible and say what happened next.
- For long runs: the plan, the current step, and what is waiting. Cost and time where the user pays for them.
- One moving thing per area. Six spinning rows tell nobody anything.

## AG4 Asking permission

- Before anything that sends, spends, deletes, publishes or changes something outside, show the exact action: the command, the recipient, the amount, the difference.
- Buttons are verbs: "Send to 14 people", "Don't send". Deny is as easy as allow.
- Offer "always allow" only with its limits spelled out, and a place to take it back.
- The decision stays on the record after it's made.
- A request that waited overnight says what has changed since.

## AG5 Sources, doubt and mistakes

- Link a claim to where it came from, at the claim. Say when there is no source.
- Mark generated text as generated where someone could take it for a person's or a fact.
- Say what it couldn't do. An empty or partial answer is better than an invented one.
- Edit, regenerate and copy work on every answer. Regenerating keeps the earlier version.
- Collect feedback in one tap, and don't ask every time.

## AG6 Undo and history

- Every change an agent made can be listed, inspected and reversed. Say which ones can't.
- Offer a checkpoint before a large change.
- Let people steer while it runs: queue a note, or interrupt now. Show which of the two happened.
- Coming back after a while: what's done, what failed, what needs you, in that order.

## AG7 The composer

- Enter sends, Shift+Enter makes a new line, and the draft survives a reload and an error.
- Never clear the input until the message has been accepted.
- Show attachments with their state, and let one fail without losing the rest.
- The empty state offers two or three real starting points for this product, not "Ask me anything".
- Say what the model can see (this file, this page, everything) near the input.

## Look

No sparkle icons, purple glow or gradient orbs to say "AI". Name the feature by what it does: "Summarise thread". The agent's own output follows the product's type and colour.

## When not to chat

If the task has a known shape, build the form, the button or the filter. Chat is for things people can't pick from a list.
