#!/usr/bin/env python3
"""Measure how many bytes each main page downloads on a phone.

Serves the built site (`_build/html`, from `make html` or
`python3 tools/build_check.py`) on a local port, opens each page in headless
Chromium at a 390 x 844 phone viewport with an empty cache, waits for the page
to load plus 3 seconds, and adds up every byte the browser received (pages,
styles, scripts, fonts, images, and whatever part of a video it fetched in
that time).  Prints one line per page and ends with:

    PAGE WEIGHT: <k>/<n> pages under budget

Budgets (Michael's choice W1 (b), 20 Dec 2026): 15 MB for Projects and the
poster pages, 5 MB for every other page.  Exit status is 1 when any page is
over its budget, missing, or cannot be opened; otherwise 0.

The local server does not compress files the way GitHub Pages does, so the
theme's scripts and styles count at full size here (about 2.5 MB a page): the
figures are a little higher than a real phone would download.

Needs Playwright for Python (`pip install playwright`, then
`playwright install chromium`).  To use a Chromium that is already installed,
pass --chromium PATH or set PAGE_WEIGHT_CHROMIUM.

Usage: python3 tools/page_weight.py [--site DIR] [--wait SECONDS] [--chromium PATH]
"""
import argparse
import functools
import http.server
import os
import sys
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MB = 1_000_000
TEXT_BUDGET = 5 * MB
MEDIA_BUDGET = 15 * MB

# (label, path in the built site, budget).  Poster pages are added from
# Publications/Presentations/ so a new poster is measured without an edit here.
PAGES = [
    ("Home", "index.html", TEXT_BUDGET),
    ("About Me", "AboutMe.html", TEXT_BUDGET),
    ("Experience", "Experience/experience.html", TEXT_BUDGET),
    ("Publications", "Publications/publications.html", TEXT_BUDGET),
    ("Projects", "Projects/projects.html", MEDIA_BUDGET),
    ("Age of Agents", "AgeOfAgents/index.html", TEXT_BUDGET),
]
POSTER_DIR = "Publications/Presentations"


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def handle(self):
        # The browser drops connections it no longer needs (a video it stops
        # reading, a page it leaves); that is not an error worth printing.
        try:
            super().handle()
        except (BrokenPipeError, ConnectionResetError):
            pass


def page_list(site):
    pages = list(PAGES)
    for poster in sorted((site / POSTER_DIR).glob("*.html")):
        rel = poster.relative_to(site).as_posix()
        pages.append((f"Poster {poster.stem}", rel, MEDIA_BUDGET))
    return pages


def measure(browser, url, wait_ms):
    """Bytes received (as sent over the wire) while loading url."""
    context = browser.new_context(viewport={"width": 390, "height": 844},
                                  device_scale_factor=2, is_mobile=True,
                                  has_touch=True)
    page = context.new_page()
    cdp = context.new_cdp_session(page)
    cdp.send("Network.enable")
    cdp.send("Network.setCacheDisabled", {"cacheDisabled": True})
    streamed = {}
    finished = {}

    def on_data(ev):
        rid = ev["requestId"]
        streamed[rid] = streamed.get(rid, 0) + ev.get("encodedDataLength", 0)

    def on_done(ev):
        finished[ev["requestId"]] = ev.get("encodedDataLength", 0)

    cdp.on("Network.dataReceived", on_data)
    cdp.on("Network.loadingFinished", on_done)
    response = page.goto(url, wait_until="load", timeout=120_000)
    if response is None or response.status >= 400:
        context.close()
        raise RuntimeError(f"HTTP {response.status if response else 'no response'}")
    page.wait_for_timeout(wait_ms)
    total = sum(max(streamed.get(r, 0), finished.get(r, 0))
                for r in set(streamed) | set(finished))
    context.close()
    return total


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--site", default=str(ROOT / "_build" / "html"),
                    help="built site folder (default _build/html)")
    ap.add_argument("--wait", type=float, default=3.0,
                    help="seconds to keep counting after the load event")
    ap.add_argument("--chromium", default=os.environ.get("PAGE_WEIGHT_CHROMIUM"),
                    help="path to a Chromium binary (default: Playwright's own)")
    args = ap.parse_args()

    site = Path(args.site).resolve()
    if not (site / "index.html").exists():
        sys.exit(f"No built site at {site}; run python3 tools/build_check.py first.")
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        sys.exit("Needs Playwright: pip install playwright && playwright install chromium")

    handler = functools.partial(QuietHandler, directory=str(site))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    server.daemon_threads = True
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_address[1]}/"

    pages = page_list(site)
    under = 0
    try:
        with sync_playwright() as pw:
            launch = {"executable_path": args.chromium} if args.chromium else {}
            browser = pw.chromium.launch(**launch)
            for label, rel, budget in pages:
                try:
                    size = measure(browser, base + rel, int(args.wait * 1000))
                except Exception as exc:  # report the page, keep measuring
                    print(f"FAIL  {label:<28} could not load: {exc}")
                    continue
                ok = size <= budget
                under += ok
                print(f"{'ok  ' if ok else 'OVER'}  {label:<28} "
                      f"{size / MB:6.1f} MB  (budget {budget // MB} MB)  {rel}")
            browser.close()
    finally:
        server.shutdown()
        server.server_close()

    print(f"PAGE WEIGHT: {under}/{len(pages)} pages under budget")
    return 0 if under == len(pages) else 1


if __name__ == "__main__":
    sys.exit(main())
