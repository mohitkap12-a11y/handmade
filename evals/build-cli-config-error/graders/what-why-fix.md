---
type: llm
---
PASS if the proposed error output (1) states what happened, including the config path; (2) gives the exact next step, such as running an init command or passing a --config flag; (3) goes to stderr; (4) exits non-zero; and (5) contains no emoji or "Oops".
FAIL if any of these is missing.
