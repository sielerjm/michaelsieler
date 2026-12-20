#!/usr/bin/env python3
"""Check that every page has a forwarding page at its old /en/latest/ address.

Local (default): every built page in _build/html has a stub under
_build/html/en/latest/ that points at it (run tools/make_redirects.py first).
--live: fetch each old address on the real site, follow the stub's refresh,
and check the new address answers 200.

Prints "REDIRECTS: n/n pages" and exits 1 if any page is missing its forward.
Standard library only.  Usage: python3 tools/redirect_check.py [--live [--base URL]] [--site _build/html]
"""
import argparse
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urljoin

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_redirects import BASE_URL, OLD, ROOT, site_pages, stub_for  # noqa: E402

REFRESH_RE = re.compile(r'http-equiv="refresh" content="0; url=([^"]+)"')


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "redirect-check"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, r.geturl(), r.read().decode("utf-8", "replace")


def check_local(site, rel):
    stub, target, _ = stub_for(rel)
    path = site / stub
    if not path.is_file():
        return "no forwarding page"
    m = REFRESH_RE.search(path.read_text())
    if not m or m.group(1) != target:
        return f"forwards to {m.group(1) if m else 'nothing'}, expected {target}"
    landed = (path.parent / target).resolve()
    if landed.is_dir():
        landed = landed / "index.html"
    if landed != (site / rel).resolve():
        return f"forward lands on {landed}, not the page"
    return None


def check_live(rel, base):
    stub, _, canonical = stub_for(rel)
    canonical = base + canonical[len(BASE_URL):]
    old = base + stub.as_posix()
    try:
        status, final, body = fetch(old)
        if status != 200:
            return f"{old} answered {status}"
        m = REFRESH_RE.search(body)
        if not m:
            return f"{old} is not a forwarding page"
        new = urljoin(final, m.group(1))
        if new != canonical:
            return f"{old} forwards to {new}, expected {canonical}"
        status, _, _ = fetch(new)
        if status != 200:
            return f"{new} answered {status}"
    except (urllib.error.URLError, OSError) as e:
        return f"{old}: {e}"
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--site", default=str(ROOT / "_build" / "html"))
    ap.add_argument("--live", action="store_true", help="check the real site")
    ap.add_argument("--base", default=BASE_URL, help="site address for --live; use the www address (default: %(default)s)")
    args = ap.parse_args()
    site = Path(args.site)
    args.base = args.base.rstrip("/") + "/"
    pages = site_pages(site)
    if not pages:
        print(f"no built pages in {site}; build the site first", file=sys.stderr)
        return 1
    bad = 0
    for rel in pages:
        problem = check_live(rel, args.base) if args.live else check_local(site, rel)
        if problem:
            bad += 1
            print(f"MISSING {rel.as_posix()}: {problem}")
    print(f"REDIRECTS: {len(pages) - bad}/{len(pages)} pages")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
