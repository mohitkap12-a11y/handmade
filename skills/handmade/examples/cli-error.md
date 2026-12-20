# CLI — error message

## ❌ Bad
```
$ stash sync
🚨 Oops! Something went wrong! 😢
Error: ENOENT: no such file or directory, open '/Users/sam/.config/stash/config.toml'
    at Object.openSync (node:fs:601:3)
    at readConfig (/usr/local/lib/node_modules/stash/dist/config.js:14:22)
    ...
$ echo $?
0
```
**Problems:** emoji drama, a stack trace in the user's face, no next step, printed to stdout, exit code 0 (scripts think it worked).

## ✅ Good
```
$ stash sync
error: no config found at ~/.config/stash/config.toml
  Stash needs a config before it can sync.
  fix: run `stash init` to create one, or pass --config <path>
$ echo $?
1
```
With `--verbose`, the stack trace and log path appear. Output goes to stderr. Color is only on a TTY: `error:` in red and bold, `fix:` in dim green, and `NO_COLOR` is respected.

**Pattern:** `error: <what happened>` → `<why / context>` → `fix: <exact next command>` → non-zero exit.
