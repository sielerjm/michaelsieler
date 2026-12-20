#!/usr/bin/env python3
"""Copy the Age of Agents demo into the built site.

The game publishes a read-only demo in its own public repository. At every
deploy this downloads that repository's default branch (no token needed) and
unpacks it into _build/html/AgeOfAgents/demo/, so the demo opens at
www.michaelsieler.com/AgeOfAgents/demo/. The game never commits here.

The archive is treated as untrusted: only regular files are unpacked, never
links, devices or .git* files; any path that would leave the demo folder is
refused; the whole demo must stay under the size cap; and nothing in it is
run. The demo must have index.html at its root. If the repository holds
AgeOfAgents__demo.png, it replaces the built site's copy of the page's
screenshot, so the page shows the game's latest one.

It also writes the forwarding page /ageofagents/ -> /AgeOfAgents/ (web
addresses are case-sensitive on GitHub Pages). It is written here, after the
build, because on a case-insensitive disk (a Mac) a folder named ageofagents
would overwrite the page itself.

Any failure prints "DEMO: skipped (<reason>)" and exits 0, so a missing or
broken demo never stops the site from publishing; --strict exits 1 instead
(for local tests). Run after tools/make_redirects.py, so the demo's files get
no /en/latest/ stubs. Standard library only.

Usage: python3 tools/fetch_demo.py --repo OWNER/NAME [--site _build/html]
                                   [--tarball FILE] [--strict]
"""
import argparse
import io
import shutil
import sys
import tarfile
import tempfile
import urllib.error
import urllib.request
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent.parent
PAGE = "AgeOfAgents"
DEMO = Path(PAGE) / "demo"
SCREENSHOT = "AgeOfAgents__demo.png"
CAP_BYTES = 100 * 1024 * 1024  # Pages allows 1 GB for the whole site
SHOT_CAP = 5 * 1024 * 1024
TIMEOUT = 60

FORWARD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Moved: Age of Agents</title>
<link rel="canonical" href="https://www.michaelsieler.com/AgeOfAgents/">
<meta http-equiv="refresh" content="0; url=/AgeOfAgents/">
<script>location.replace("/AgeOfAgents/" + location.search + location.hash);</script>
</head>
<body>
<p>This page is at <a href="/AgeOfAgents/">https://www.michaelsieler.com/AgeOfAgents/</a>.</p>
</body>
</html>
"""


class Skip(Exception):
    """A reason not to copy the demo."""


def download(repo):
    """The repository's default-branch tarball, as bytes."""
    url = f"https://codeload.github.com/{repo}/tar.gz/HEAD"
    req = urllib.request.Request(url, headers={"User-Agent": "michaelsieler-site-build"})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            data = r.read(CAP_BYTES * 2 + 1)
    except urllib.error.HTTPError as e:
        raise Skip(f"{repo} answered HTTP {e.code}; is it public?")
    except (urllib.error.URLError, OSError) as e:
        raise Skip(f"could not reach {url}: {e}")
    if len(data) > CAP_BYTES * 2:
        raise Skip("the archive is larger than the size cap")
    return data


def safe_members(tar):
    """(relative path, member) for every regular file, after the top folder.

    Raises Skip on a path that would leave the demo folder. Links and other
    special entries are skipped, not followed.
    """
    files, total, refused = [], 0, 0
    for m in tar.getmembers():
        parts = PurePosixPath(m.name).parts
        if m.name.startswith("/") or ".." in parts:
            raise Skip(f"unsafe path in archive: {m.name!r}")
        if m.isdir():
            continue
        if not m.isfile():
            refused += 1  # symlink, hard link, device, fifo
            continue
        rel = PurePosixPath(*parts[1:])  # GitHub wraps everything in <repo>-<sha>/
        if not rel.parts or any(p.startswith(".git") for p in rel.parts):
            continue
        total += m.size
        if total > CAP_BYTES:
            raise Skip(f"demo is over the {CAP_BYTES // 2**20} MB cap")
        files.append((rel, m))
    return files, total, refused


def top_folder(tar):
    """The archive's wrapping folder name, e.g. AgeOfAgents-demo-<sha>."""
    for m in tar.getmembers():
        parts = PurePosixPath(m.name).parts
        return parts[0] if parts else ""
    return ""


def copy_demo(data, site, source):
    try:
        tar = tarfile.open(fileobj=io.BytesIO(data), mode="r:gz")
    except (tarfile.TarError, OSError) as e:
        raise Skip(f"not a readable archive: {e}")
    with tar:
        files, total, refused = safe_members(tar)
        if not any(rel == PurePosixPath("index.html") for rel, _ in files):
            raise Skip("no index.html at the demo's root")
        top = top_folder(tar)
        dest = site / DEMO
        # Unpack beside the site first, then swap in, so a failure halfway
        # leaves no half-copied demo.
        with tempfile.TemporaryDirectory(dir=site) as tmp:
            stage = Path(tmp) / "demo"
            for rel, m in files:
                out = stage.joinpath(*rel.parts)
                if stage.resolve() not in out.resolve().parents:
                    raise Skip(f"unsafe path in archive: {m.name!r}")
                out.parent.mkdir(parents=True, exist_ok=True)
                src = tar.extractfile(m)
                with src, open(out, "wb") as f:
                    shutil.copyfileobj(src, f)
            if dest.exists():
                shutil.rmtree(dest)
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(stage), str(dest))
    shot = dest / SCREENSHOT
    images = site / "_images"
    if shot.is_file() and images.is_dir() and shot.stat().st_size <= SHOT_CAP:
        shutil.copyfile(shot, images / SCREENSHOT)
    # GitHub records the commit in the archive's pax header.
    sha = (tar.pax_headers.get("comment") or top.rsplit("-", 1)[-1])[:7] or "?"
    note = f", {refused} link(s) or special file(s) left out" if refused else ""
    print(f"DEMO: {len(files)} files, {total / 2**20:.1f} MB from {source}@{sha}{note}")


def write_forward(site):
    """/ageofagents/index.html -> /AgeOfAgents/, unless the disk ignores case."""
    page = site / PAGE / "index.html"
    lower = site / PAGE.lower()
    if not page.is_file():
        print(f"FORWARD: skipped (no {PAGE}/index.html in the built site)")
        return
    if lower.exists() and lower.samefile(site / PAGE):
        print("FORWARD: skipped (this disk ignores letter case)")
        return
    lower.mkdir(exist_ok=True)
    (lower / "index.html").write_text(FORWARD, encoding="utf-8")
    print(f"FORWARD: /{PAGE.lower()}/ -> /{PAGE}/")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--repo", required=True, help="the demo repository, OWNER/NAME")
    ap.add_argument("--site", default=str(ROOT / "_build" / "html"))
    ap.add_argument("--tarball", help="use this local .tar.gz instead of downloading (tests)")
    ap.add_argument("--strict", action="store_true", help="exit 1 when the demo is skipped")
    args = ap.parse_args()

    site = Path(args.site)
    if not (site / "index.html").is_file():
        print(f"DEMO: skipped (no built site at {site})")
        return 1 if args.strict else 0
    write_forward(site)
    try:
        if args.tarball:
            data = Path(args.tarball).read_bytes()
        else:
            data = download(args.repo)
        copy_demo(data, site, args.repo)
    except Skip as e:
        print(f"DEMO: skipped ({e})")
        return 1 if args.strict else 0
    except Exception as e:  # a broken download or archive must never stop the deploy
        print(f"DEMO: skipped ({type(e).__name__}: {e!r})")
        return 1 if args.strict else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
