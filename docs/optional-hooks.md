# Optional: automatic slop check

Handmade ships **without** hooks, so it never runs anything you didn't ask for. If you want an automatic reminder, add one of these to your own `.claude/settings.json` (project) or `~/.claude/settings.json` (user).

## Scan changed lines when Claude finishes a turn
**Non-blocking (recommended):** shows scanner leads for your uncommitted changes in the transcript. Adjust the path to where the plugin or skill is installed.

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 \"$HOME/.claude/skills/handmade/scripts/ux_scan.py\" \"$CLAUDE_PROJECT_DIR\" --diff --max-per-rule 5 || true"
          }
        ]
      }
    ]
  }
}
```

**Blocking:** feeds P0/P1 leads back to Claude so it keeps working until they're fixed. It includes a loop guard, because a Stop hook that always blocks would never let Claude stop:

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "jq -e '.stop_hook_active == true' >/dev/null && exit 0; python3 \"$HOME/.claude/skills/handmade/scripts/ux_scan.py\" \"$CLAUDE_PROJECT_DIR\" --diff --fail-on P1 --max-per-rule 5 >&2 || exit 2"
          }
        ]
      }
    ]
  }
}
```
Exit code 2 from a Stop hook shows stderr to Claude and asks it to continue. `stop_hook_active` is true on the follow-up turn, so the hook blocks at most once per stop. Requires `jq`.

## CI gate (GitHub Actions)
```yaml
- name: Handmade UX scan
  run: python3 path/to/handmade/skills/handmade/scripts/ux_scan.py . --diff origin/${{ github.base_ref }} --fail-on P0
```
Gate on P0 only. P1–P3 leads need human or agent judgement.
