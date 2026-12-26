# Scripts

Run automatically by the GitHub Actions workflows. Nothing here needs to be run by hand.

- `build.mjs`: copies the site into `dist/`, switches web addresses to the real public address (so a custom domain just works) and stamps the service worker with a version that changes whenever any saved file changes.
- `check-site.mjs`: fails the build when something would ship broken: a missing file or page section, a manifest or icon problem, an unsaved offline page, a Content-Security-Policy mismatch, an inline style or event handler, or leftover debug code.

## Editing pages

The HTML pages are written by `python3 scripts/generate.py` from `scripts/pages.py`
(words and layout), `scripts/shell.py` (header, footer, search details),
`scripts/content/` and `data/projects.json`. Edit those, run the command, then commit.
A new page also needs adding to the `PAGES` list in `scripts/build.mjs`.
