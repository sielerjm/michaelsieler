#!/usr/bin/env python3
"""Check the built site for images without alt text and faint link colors.

Reads the built pages in _build/html (run tools/build_check.py first) and the
site's own style sheet, _static/css/custom.css, and ends with one line:

    A11Y CHECK: <n> images without alt, <m> contrast failures

- An image fails when its <img> tag has no alt attribute at all. alt="" is
  allowed: it marks a purely decorative image.
- A color fails when a `color:` rule in custom.css gives text less than 4.5:1
  contrast on a white page (WCAG 2.1 AA for normal text). Background colors
  are not text and are not checked.

The Age of Agents demo (AgeOfAgents/demo/) is copied in at deploy and is not
this site's markup, so it is skipped.

Exit status is 1 when either count is above zero.

Usage: python3 tools/a11y_check.py [--site _build/html] [--css _static/css/custom.css]
"""
import argparse
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MIN_RATIO = 4.5
SKIP_DIRS = ("AgeOfAgents/demo/",)


class ImgFinder(HTMLParser):
    def __init__(self):
        super().__init__()
        self.missing = []

    def handle_starttag(self, tag, attrs):
        if tag == "img" and "alt" not in dict(attrs):
            self.missing.append(dict(attrs).get("src", "?"))

    handle_startendtag = handle_starttag


def luminance(hex_color):
    h = hex_color.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    channels = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast_on_white(hex_color):
    return 1.05 / (luminance(hex_color) + 0.05)


def css_text_colors(css):
    """Yield (selector, value) for every `color:` declaration in a rule
    that sets no background of its own (text on the white page)."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    for selector, body in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
        if re.search(r"(?<![-\w])background(-color)?\s*:", body, re.I) and not re.search(
                r"(?<![-\w])background(-color)?\s*:\s*(#fff(fff)?|white)\b", body, re.I):
            continue
        for value in re.findall(r"(?<![-\w])color\s*:\s*([^;]+)", body, re.I):
            yield " ".join(selector.split()), value.strip()


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--site", default=str(ROOT / "_build" / "html"))
    ap.add_argument("--css", default=str(ROOT / "_static" / "css" / "custom.css"))
    args = ap.parse_args()

    site = Path(args.site)
    pages = sorted(site.rglob("*.html"))
    if not pages:
        print(f"no built pages in {site}; run python3 tools/build_check.py first")
        return 1

    images = 0
    for page in pages:
        rel = page.relative_to(site).as_posix()
        if rel.startswith(SKIP_DIRS) or rel.startswith("_"):
            continue
        finder = ImgFinder()
        finder.feed(page.read_text(encoding="utf-8", errors="replace"))
        for src in finder.missing:
            print(f"no alt: {rel}: {src}")
            images += 1

    failures = 0
    for selector, value in css_text_colors(Path(args.css).read_text(encoding="utf-8")):
        m = re.fullmatch(r"(#(?:[0-9a-fA-F]{3}){1,2})(?:[0-9a-fA-F]{2})?\s*(!important)?", value)
        if not m:
            if value.lower() not in ("inherit", "currentcolor", "initial", "unset"):
                print(f"cannot check: {selector} color: {value} (use a #hex color)")
                failures += 1
            continue
        color = m.group(1)
        ratio = contrast_on_white(color)
        if ratio < MIN_RATIO:
            print(f"low contrast: {selector} {color} {ratio:.2f}:1 (needs {MIN_RATIO}:1)")
            failures += 1

    print(f"A11Y CHECK: {images} images without alt, {failures} contrast failures")
    return 1 if images or failures else 0


if __name__ == "__main__":
    sys.exit(main())
