# Privacy

Handmade collects no data. It has no telemetry, no analytics, no accounts, and no network calls of its own. The page check opens the pages you name, so your pages may load things from the network.

## What the plugin contains
- **Skills and agents:** Markdown instructions that Claude reads. They run inside your Claude Code (or Cowork / claude.ai) session under your normal permissions and settings.
- **`ux_scan.py`:** a local Python script that reads files in the directory you point it at and prints results to your terminal. It uses only the Python standard library. In `--diff` mode it runs read-only `git` commands (`git diff`, `git ls-files`). It writes nothing and sends nothing anywhere.
- **`render_check.py`:** a local Python script that opens your pages in the Chrome, Edge, Chromium or Brave already on your computer, with a temporary profile that it deletes afterwards. A folder is served to 127.0.0.1 only while it runs. It loads whatever your pages load, and it saves screenshots only where you say with `--out`.
- **`studio.py` and `blind.py`:** the first renders pictures in the Blender you have, from a scene the agent writes. The second copies screenshots you name into a folder in random order. Neither uses the network.
- **No hooks and no MCP servers** ship with the plugin, so nothing runs automatically. `docs/optional-hooks.md` shows hooks you can add yourself.

## What the agents may do (only in your session, with your permissions)
- `ux-auditor` reads your code and may run the scanner and read-only commands such as `git diff`. It is configured without Write and Edit tools.
- `ux-critic` opens only the screenshots it is given. It is configured without Write and Edit tools.
- `ux-verifier` may build and run your project, take screenshots, and run tools already installed in your project (Playwright, Lighthouse, axe, `xcodebuild`). It is instructed to ask before installing anything or changing system settings. It writes temporary evidence only under `./.handmade/verify/`.

Any data your session sends to Anthropic is governed by your Claude plan and Anthropic's privacy policy, not by this plugin.

Questions: open an issue in this repository.
