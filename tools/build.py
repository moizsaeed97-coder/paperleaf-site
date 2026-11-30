#!/usr/bin/env python3
"""Builds the Paperleaf site: shared header and footer around each page body.

Edit the page bodies in `pages/`, then run:  python3 tools/build.py
Each `pages/<path>.html` becomes `<path>.html` at the site root.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = ROOT / "pages"
EMAIL = "support@paperleafapps.com"

LEAF = (
    '<svg viewBox="0 0 32 32" aria-hidden="true">'
    '<path d="M5 27C5 14.5 13.5 5.5 27.5 4.5 26.5 18.5 17.5 27 5 27z" fill="var(--accent)"/>'
    '<path d="M6.5 25.5 19 13" stroke="var(--bg)" stroke-width="1.8" stroke-linecap="round"/>'
    "</svg>"
)

TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta name="color-scheme" content="light dark">
<link rel="icon" href="data:image/svg+xml,{favicon}">
<link rel="stylesheet" href="{up}assets/style.css">
</head>
<body>
<header class="site"><div class="wrap">
  <a class="brand" href="{up}index.html">{leaf}<span>Paperleaf</span></a>
  <nav class="site"><a href="{up}index.html">Apps</a><a href="{up}support.html">Support</a><a href="{up}privacy.html">Privacy</a></nav>
</div></header>
<main class="wrap">
{body}
</main>
<footer class="site"><div class="wrap">
  <span>© 2026 Paperleaf · Apps published by Moiz Saeed</span>
  <span><a href="mailto:{email}">{email}</a> · <a href="{up}terms.html">Terms</a> · <a href="{up}privacy.html">Privacy</a></span>
</div></footer>
</body>
</html>
"""


def favicon() -> str:
    svg = LEAF.replace("var(--accent)", "%239B6FD1").replace("var(--bg)", "%23FAF8F5")
    svg = svg.replace('<svg viewBox', "<svg xmlns='http://www.w3.org/2000/svg' viewBox")
    return svg.replace('"', "'").replace("<", "%3C").replace(">", "%3E")


def main() -> None:
    for src in sorted(PAGES.rglob("*.html")):
        rel = src.relative_to(PAGES)
        text = src.read_text()
        meta, body = text.split("\n---\n", 1)
        fields = dict(line.split(": ", 1) for line in meta.strip().splitlines())
        up = "../" * (len(rel.parts) - 1)
        html = TEMPLATE.format(
            title=fields["title"],
            description=fields["description"],
            favicon=favicon(),
            up=up,
            leaf=LEAF,
            email=EMAIL,
            body=body.replace("{EMAIL}", EMAIL).replace("{up}", up).strip(),
        )
        out = ROOT / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html)
        print("built", rel)


if __name__ == "__main__":
    main()
