#!/usr/bin/env python3
"""ROADMAP C11(b): may this stage's row be set done?

    python3 -I tools/check_stage_done.py <plan file> <stage number>

Prints `STAGE <k> DONE (<n> rows)` and exits 0 only when the plan holds at least one step row of
stage <k> (ids `<k>.<n>`, `<k>.<n>a`), its `gate: Stage <k> review` row exists, and every one of
those rows, plus any `wait:` row that names stage <k>, is `done` or `dropped`. Otherwise prints
each open row and exits 1. Run it before `plan_layout.py history` moves the stage out.
Reads every table in the file (open rows and the folded Done block). Standard library only.
"""
import re
import sys
from pathlib import Path


def cells(line: str) -> list[str]:
    s = line.strip().strip("|")
    return [c.strip() for c in re.split(r"(?<!\\)\|", s)]


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__.strip().splitlines()[2].strip())
        return 2
    path, k = Path(argv[0]), argv[1].strip()
    step = re.compile(rf"^{re.escape(k)}\.\d+[a-z]?\b", re.I)
    gate = re.compile(rf"^gate:\s*stage\s+{re.escape(k)}\s+review\b", re.I)
    wait = re.compile(rf"^wait:.*\bstage\s+{re.escape(k)}\b", re.I)
    rows, gates, bad = [], [], []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.lstrip().startswith("|"):
            continue
        c = cells(line)
        if len(c) < 2 or not (step.match(c[0]) or gate.match(c[0]) or wait.match(c[0])):
            continue
        rows.append(c[0])
        if gate.match(c[0]):
            gates.append(c[0])
        if c[1].lower().strip("*` ") not in ("done", "dropped"):
            bad.append(f"{c[0]}: {c[1] or '(empty)'}")
    if not any(step.match(r) for r in rows):
        print(f"STAGE {k} NOT FOUND: no step row of stage {k} in {path}")
        return 1
    if not gates:
        print(f"STAGE {k} OPEN: no 'gate: Stage {k} review' row")
        return 1
    if bad:
        print(f"STAGE {k} OPEN: " + "; ".join(bad))
        return 1
    print(f"STAGE {k} DONE ({len(rows)} rows)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
