#!/usr/bin/env python3
"""Build the site from scratch and fail if it is not clean enough to publish.

Runs `sphinx-build -b html -E . _build/html`, counts the ERROR and WARNING
messages it prints, lists them, and ends with one line:

    BUILD CHECK: <e> errors, <w> warnings (budget <b>)

Exit status is 1 when the build itself fails, when there is any error, or when
the warnings go over the budget; otherwise 0.  The budget is BUDGET below; raise
it only on purpose, in the same commit that explains why.

Usage: python3 tools/build_check.py [--budget N] [--log PATH]
"""
import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUDGET = 0

ERROR_RE = re.compile(r"\b(ERROR|CRITICAL|SEVERE)\b:")
WARNING_RE = re.compile(r"\bWARNING\b:")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--budget", type=int, default=BUDGET,
                    help=f"warnings allowed (default {BUDGET})")
    ap.add_argument("--log", help="also write the full build output here")
    args = ap.parse_args()

    # Start from an empty output folder so pages removed from the build
    # (such as Archive/) do not linger in _build/html.
    shutil.rmtree(ROOT / "_build" / "html", ignore_errors=True)
    cmd = [sys.executable, "-m", "sphinx", "-b", "html", "-E",
           str(ROOT), str(ROOT / "_build" / "html")]
    proc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    output = proc.stdout + proc.stderr
    if args.log:
        Path(args.log).write_text(output)

    errors, warnings = [], []
    for line in output.splitlines():
        line = line.replace(str(ROOT) + "/", "")
        if ERROR_RE.search(line):
            errors.append(line)
        elif WARNING_RE.search(line):
            warnings.append(line)

    for line in errors + warnings:
        print(line)
    if proc.returncode != 0:
        print(output[-2000:])
        print(f"sphinx-build exited with {proc.returncode}")

    print(f"BUILD CHECK: {len(errors)} errors, {len(warnings)} warnings "
          f"(budget {args.budget})")
    failed = proc.returncode != 0 or errors or len(warnings) > args.budget
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
