#!/usr/bin/env python3
"""Write a forwarding page at every old Read the Docs address.

The site used to live at michaelsieler.com/en/latest/<page>.html. On GitHub
Pages it lives at www.michaelsieler.com/<page>.html. Pages cannot send real
server redirects, so for every built page this writes
_build/html/en/latest/<page>.html: a tiny page that opens the new address at
once (keeping any #section), with a canonical link for search engines and a
plain link for anyone whose browser blocks the refresh.

Run after the build (the deploy workflow does).  Standard library only.
Usage: python3 tools/make_redirects.py [--site _build/html]
"""
import argparse
import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE_URL = "https://www.michaelsieler.com/"
OLD = Path("en") / "latest"
# Written after the build by tools/fetch_demo.py; never on the old site.
NOT_PAGES = (("AgeOfAgents", "demo"), ("ageofagents",))

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Moved: {title}</title>
<link rel="canonical" href="{canonical}">
<meta http-equiv="refresh" content="0; url={target}">
<script>location.replace({target_js} + location.search + location.hash);</script>
</head>
<body>
<p>This page has moved to <a href="{target}">{canonical}</a>.</p>
</body>
</html>
"""


NOT_FOUND = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Page not found</title>
<script>
var m = location.pathname.match(/^\/en\/[^\/]+\/(.*)$/);
if (m) location.replace("/" + m[1] + location.search + location.hash);
</script>
</head>
<body>
<p>Page not found. Go to the <a href="/">home page</a>.</p>
</body>
</html>
"""


def site_pages(site):
    """Every built page, as a path relative to the site root, old stubs excluded."""
    pages = []
    for p in sorted(site.rglob("*.html")):
        rel = p.relative_to(site)
        if rel.parts[0].startswith("_") or rel.parts[0] == OLD.parts[0] or rel.as_posix() == "404.html":
            continue
        if rel.parts[:2] == NOT_PAGES[0] or rel.parts[:1] == NOT_PAGES[1]:
            continue  # the game's demo and the lowercase forward (tools/fetch_demo.py)
        pages.append(rel)
    return pages


def stub_for(rel):
    """Return (stub path, relative target, canonical URL) for one page."""
    stub = OLD / rel
    up = "../" * (len(stub.parts) - 1)
    target = up + rel.as_posix()
    if rel.name == "index.html":
        target = up + (rel.parent.as_posix() + "/" if rel.parent.parts else "")
        target = target or "./"
        canonical = BASE_URL + (rel.parent.as_posix() + "/" if rel.parent.parts else "")
    else:
        canonical = BASE_URL + rel.as_posix()
    return stub, target, canonical


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--site", default=str(ROOT / "_build" / "html"))
    args = ap.parse_args()
    site = Path(args.site)
    if not (site / "index.html").is_file():
        print(f"no built site at {site}; build it first", file=sys.stderr)
        return 1
    pages = site_pages(site)
    for rel in pages:
        stub, target, canonical = stub_for(rel)
        out = site / stub
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(TEMPLATE.format(
            title=html.escape(rel.as_posix()),
            canonical=html.escape(canonical),
            target=html.escape(target),
            target_js='"' + target.replace("\\", "\\\\").replace('"', '\\"') + '"',
        ))
    # The bare /en/ used to forward to /en/latest/; send it home too.
    (site / "en" / "index.html").write_text(TEMPLATE.format(
        title="en/", canonical=BASE_URL, target="../", target_js='"../"'))
    # Anything else under an old /en/<version>/ address (PDFs, images, pages
    # added later) lands on the site's "not found" page, which forwards it.
    if not (site / "404.html").exists():
        (site / "404.html").write_text(NOT_FOUND)
    print(f"wrote {len(pages)} forwarding pages under {site / OLD}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
