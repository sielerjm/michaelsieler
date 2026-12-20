#!/usr/bin/env python3
"""Turn Sphinx's linkcheck output into a short Markdown report.

Reads _build/linkcheck/output.json (one JSON object per line), prints a
Markdown list of broken or timed-out http(s) links to stdout, and exits 0 always: a dead outside
link is reported, never a reason to block a change.  With --count it prints
only the number of broken links.

Usage: python3 tools/link_report.py [--count] [PATH]
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    args = [a for a in sys.argv[1:] if a != "--count"]
    path = Path(args[0]) if args else ROOT / "_build" / "linkcheck" / "output.json"
    broken = []
    if path.exists():
        for line in path.read_text().splitlines():
            if not line.strip():
                continue
            item = json.loads(line)
            # Only outside (http/https) links: linkcheck also flags the site's
            # own hand-written .html links, which exist only after the build.
            if not item.get("uri", "").startswith(("http://", "https://")):
                continue
            if item.get("status") in ("broken", "timeout"):
                broken.append(item)
    if "--count" in sys.argv:
        # -1 means the link check did not run, so nothing can be concluded.
        print(len(broken) if path.exists() else -1)
        return 0
    if not path.exists():
        print("Link check produced no output.")
        return 0
    if not broken:
        print("No broken outside links found.")
        return 0
    print(f"**{len(broken)} broken or unreachable outside link(s):**\n")
    for b in sorted(broken, key=lambda b: (b["filename"], b["lineno"])):
        info = (b.get("info") or "").replace("\n", " ")[:160]
        print(f"- `{b['filename']}:{b['lineno']}` {b['uri']} ({info})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
