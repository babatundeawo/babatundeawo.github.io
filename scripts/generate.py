#!/usr/bin/env python3
"""Writes the site's HTML pages from shared parts, so the header, footer and
search-engine details stay identical everywhere.

    python3 scripts/generate.py

Edit the words here (or the files in scripts/content/ and data/), run the
command, then commit the changed pages. The deploy workflow does not run this.
"""
import json
import re
from html import escape
from pathlib import Path

from pages import PAGES, ROOT_PAGES  # noqa: E402  (scripts/pages.py)
import shell

ROOT = Path(__file__).resolve().parent.parent


def main():
    for name, build in PAGES.items():
        (ROOT / name).write_text(shell.page(name, **build()), encoding="utf-8")
    for name, build in ROOT_PAGES.items():
        (ROOT / name).write_text(shell.page(name, root=True, **build()), encoding="utf-8")
    urls = "".join(
        f"  <url><loc>{shell.url(n)}</loc></url>\n" for n in PAGES if n != "thanks.html"
    )
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n",
        encoding="utf-8",
    )
    print(f"Wrote {len(PAGES) + len(ROOT_PAGES)} pages")


if __name__ == "__main__":
    main()
