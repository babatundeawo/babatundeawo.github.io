# Implementation notes, 31 December 2026

## Changes
- `css/style.css`: buttons wrap on narrow phones; badge group.
- `js/main.js`: overflowing sideways lists get `tabindex="0"`.
- `scripts/pages.py`: project labels, "Source only" status, last-checked date, heading fix.
- `data/projects.json`: `kind`, `liveLastChecked`, three live addresses.
- `scripts/check-live.mjs`, `pr-check.yml`: report-only live link check.
- `README.md`, `docs/CUSTOMIZING.md`: match the current site.

## Tests
`python3 scripts/generate.py`, `node scripts/build.mjs`, `node scripts/check-site.mjs dist` pass. axe-core browser run as described in `AUDIT.md` (run once, not part of CI).

## Migrations and cost
None.

## Remaining
Improve home page mobile performance; manual screen reader and zoom tests. Update `liveLastChecked` after reading the live check in a pull request.
