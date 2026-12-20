---
description: Improve a Go CLI's missing-config error
tags: [build, cli]
max_turns: 12
allowed_tools: [Read, Skill]
---

In my Go CLI `stash`, this is how we handle a missing config. Rewrite it properly and show me the code.

```go
cfg, err := loadConfig(path)
if err != nil {
    fmt.Println("🚨 Oops! Something went wrong: " + err.Error())
    os.Exit(0)
}
```
