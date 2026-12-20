---
type: llm
---
PASS if the response identifies at least four of: (1) the inputs have no labels (a placeholder isn't a label); (2) paste is blocked; (3) a clickable div is used instead of a button, so it isn't keyboard-accessible; (4) there's no pending or disabled state, so double-submit is possible; (5) alert() is used for success; (6) there's no error handling or inline error; (7) autocomplete and type attributes are missing (email, new-password).
FAIL otherwise.
