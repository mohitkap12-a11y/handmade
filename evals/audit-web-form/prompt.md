---
description: Audit an inaccessible web signup form
tags: [audit, web, a11y]
max_turns: 12
allowed_tools: [Read, Skill]
---

Quick review of this signup component before I ship it?

```tsx
export function Signup() {
  return (
    <div className="card">
      <input placeholder="Email" onPaste={e => e.preventDefault()} />
      <input type="password" placeholder="Password" />
      <div className="btn" onClick={async () => { await signup(); alert("Success!"); }}>Sign up</div>
    </div>
  );
}
```
