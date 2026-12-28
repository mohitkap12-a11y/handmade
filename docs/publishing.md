# Publishing checklist (maintainer)

## 1. First push
```bash
# Replace the placeholder with your GitHub username (macOS sed shown)
grep -rl mohitkap12-a11y . | xargs sed -i '' 's/mohitkap12-a11y/<your-username>/g'

git init && git add -A && git commit -m "First release"
git branch -M main
git remote add origin git@github.com:<your-username>/handmade.git
git push -u origin main
```
On GitHub, set the description to "One design plugin for every interface your coding agent builds." Add topics: `claude-code`, `claude-plugin`, `agent-skills`, `ux`, `design`, `accessibility`, `swiftui`, `cli`, `anti-slop`.

## 2. Turn on the website (one-time)
In the repo, open **Settings › Pages › Build and deployment** and set **Source** to **GitHub Actions**. Every push to `main` that changes `site/` then runs `.github/workflows/pages.yml`, which runs the Handmade scanner on the site and deploys it to `https://<your-username>.github.io/handmade/`. Run it by hand from **Actions › Deploy website › Run workflow**.

## 3. Verify locally
```bash
claude plugin validate . --strict
python3 benchmarks/score.py
claude plugin marketplace add ./          # local install test
claude plugin install handmade@handmade
claude plugin eval . --tag smoke          # uses your Claude usage
```

## 4. Tag the release
```bash
claude plugin tag --push                  # creates handmade--v<version>
```
Create a GitHub Release with the CHANGELOG entry.

## 5. Submit to Anthropic's directory
1. Open https://claude.ai/directory/manage (requires a paid claude.ai plan), then **Submit new › Plugin bundle**.
2. Enter the repository and select **Validate**. Fix anything marked **Blocking**, push, then **Re-validate**.
3. Submit. A reviewer may hold a version for review: generic-word names such as `handmade` can be checked for confusion with existing listings. If the name is taken, choose a distinct `name` before the first public install, because renaming later breaks existing installs.

## 6. Every release
- Bump `version` in `.claude-plugin/plugin.json` (users don't receive updates otherwise).
- Add a CHANGELOG entry, then run `claude plugin validate . --strict` and `python3 benchmarks/score.py`.
- Set the same version in `ux_scan.py` and `render_check.py`.
- After changing a rule, command, guide or page: `python3 docs/build_site.py`. CI runs it with `--check`, which also fails on broken links, commands that don't exist and versions that differ.
