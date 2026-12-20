# CLI — `--help`

## ❌ Bad
```
   _____ _            _
  / ____| |          | |       🚀 STASH v2.3.1 🚀
 | (___ | |_ __ _ ___| |__     The Ultimate Clipboard Powerhouse!
  \___ \| __/ _` / __| '_ \
Usage: stash [options] [command]
Options:
  -V, --version   output the version number
  -a              all
  -f              force
  -x              experimental
  -h, --help      display help for command
Commands:
  sync|s [opts]
  ls
  rm
```
**Problems:** a banner wastes the screen, flags are unexplained, there are no examples, commands have no descriptions, and nothing says where to learn more.

## ✅ Good
```
stash — search and sync your clipboard history from the terminal

Usage
  stash <command> [flags]

Examples
  stash search invoice            Find items containing "invoice"
  stash search -n 5 --json url    Last 5 URLs as JSON (pipe to jq)
  stash copy 42                   Put item 42 back on the clipboard
  stash sync --dry-run            Show what would sync, change nothing

Commands
  search     Search history (default command)
  copy       Copy an item back to the clipboard
  delete     Move items to the trash (restore with `stash restore`)
  sync       Sync with your other Macs
  init       Create a config interactively

Flags
  -n, --limit <n>    Max results (default 20)
      --json         Machine-readable output
      --no-color     Disable color (also respects NO_COLOR)
  -v, --verbose      Show debug details
  -h, --help         Show help for a command: stash <command> --help
      --version      Print version

Docs: https://stash.app/docs/cli · Report a bug: stash bug-report
```
**Why it's better:** examples first, every command and flag described, long flags for everything, machine output discoverable, and next places to go. It fits one screen.
