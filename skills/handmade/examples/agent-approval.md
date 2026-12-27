# AI features: asking before acting

## ❌ Bad
```text
✨ I've drafted something amazing! Shall I proceed?
[ Yes ]  [ No ]
```
**Problems:** it doesn't say what will happen, to whom, or whether it can be taken back. "Yes" is one key away from sending. After the press, no trace of the decision is left.

## ✅ Good
```text
Send this email?
To       priya@harborlabs.example, and 13 others   [Show all]
Subject  Maintenance on Saturday, 06:00 to 08:00
         "The API will be read-only for two hours…"  [Read all]
It can't be unsent.

[ Send to 14 people ]   [ Edit ]   [ Don't send ]
```
Afterwards, the same card stays in the thread:
```text
Sent to 14 people at 14:32, approved by you.   [Open in Sent]
```
**Why it's better:** the card shows the action itself, not a description of it. The button carries the number. Refusing costs the same as agreeing. The record stays. Two rules behind it: approve the exact thing shown, and ask again if anything in it changes.
