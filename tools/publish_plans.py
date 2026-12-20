#!/usr/bin/env python3
"""Render a repo's roadmap and open plans into one read-only HTML page (the plans page).

Copied into a repo as tools/publish_plans.py by the roadmap-setup skill; settings live in
tools/plans_page.json beside it. The script only writes HTML. A Claude session publishes it
as a new version of the same artifact every time (ROADMAP C10):

    python3 tools/publish_plans.py                      # writes out/plans/index.html
    python3 tools/publish_plans.py --prs prs.tsv        # also lists open pull requests
    # prs.tsv: lines of "<number>\t<title>\t<url>", e.g. from
    #   gh pr list --state open --json number,title,url --jq '.[] | [.number,.title,.url] | @tsv'
    # (the session runs gh itself, after its GitHub account check; this script never does)

Reads .claude/plans/ROADMAP.md and every plan file its Plans table links. Works with the
card-v1 layout (checkpointed-planning: open rows above the Reference line, finished rows in
a folded Done block) and with the older layout (one Progress table). Standard library only.

Parsing rules (each one fixed a real bug in Age of Agents):
  * only the FIRST table of a section is read (a review-notes table further down is not steps);
  * a field is read in either spelling, `- **Status:** x` or `- **Status**: x`, first match wins;
  * whether a plan is open comes from its Status and its step rows, never from a hand-kept Now line;
  * Now / Next / Left are computed from the step table, and the page Now / Next from Sequence states.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

STATUS_WORDS = ("done", "todo", "in progress", "waiting", "dropped", "failed", "inconclusive",
                "proposed", "answered", "approved", "parked", "paused")
FINISHED = ("done", "dropped")   # as plan_layout.py counts them; a failed row stays open
OFF_ROAD = ("dropped", "failed", "parked")
REFERENCE = "## Reference"
DEFAULTS = {"title": "Roadmap and open plans", "artifact_slug": "", "artifact_url": "",
            "repo_url": "", "main_branch": "origin/main", "timezone": "", "road_ahead": 5,
            "full_files": True}


# ---------- small helpers ----------

def git(repo: Path, *args: str) -> str:
    try:
        r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, timeout=20)
    except (OSError, subprocess.SubprocessError):
        return ""
    return r.stdout.strip() if r.returncode == 0 else ""


def slugify(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", re.sub(r"<[^>]+>", "", text).lower()).strip("-")
    return s or "section"


def split_row(line: str) -> list[str]:
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    cells, cur, in_code, i = [], "", False, 0
    while i < len(s):
        c = s[i]
        if c == "\\" and i + 1 < len(s) and s[i + 1] == "|":
            cur += "|"
            i += 2
            continue
        if c == "`":
            in_code = not in_code
        if c == "|" and not in_code:
            cells.append(cur.strip())
            cur = ""
        else:
            cur += c
        i += 1
    cells.append(cur.strip())
    return cells


def is_sep(line: str) -> bool:
    return bool(re.match(r"^\s*\|?\s*:?-{3,}", line))


def first_table(md: str) -> tuple[list[str], list[list[str]]]:
    """The first table in md only: header and body rows. Later tables are ignored."""
    lines = md.splitlines()
    for i in range(len(lines) - 1):
        if lines[i].lstrip().startswith("|") and is_sep(lines[i + 1]):
            head, rows, j = split_row(lines[i]), [], i + 2
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                rows.append(split_row(lines[j]))
                j += 1
            return head, rows
    return [], []


def section(md: str, name: str) -> str:
    """Body of the first `## <name>...` section, up to the next `## ` heading."""
    m = re.search(rf"^## {re.escape(name)}[^\n]*$(.*?)(?=^## |\Z)", md, re.M | re.S)
    return m.group(1) if m else ""


def field(md: str, label: str) -> str:
    """`- **Label:** v` or `- **Label**: v`, whichever comes first in the file."""
    m = re.search(rf"^\s*- \*\*{re.escape(label)}(?::\*\*|\*\*:)\s*(.*)$", md, re.M)
    return m.group(1).strip() if m else ""


def status_class(raw: str) -> str | None:
    low = raw.strip().lower().strip("*` ")
    for w in STATUS_WORDS:
        if low == w or re.match(rf"^{re.escape(w)}\b", low):
            return w.replace(" ", "-")
    return None


def row_state(raw: str) -> str:
    sc = status_class(raw) or "todo"
    return {"paused": "parked", "approved": "todo", "answered": "done"}.get(sc, sc)


def col(head: list[str], name: str, default: int) -> int:
    for k, h in enumerate(head):
        if h.strip().lower() == name.lower():
            return k
    return default


def cell(row: list[str], k: int) -> str:
    return row[k] if 0 <= k < len(row) else ""


def minutes(raw: str) -> int:
    m = re.match(r"\s*(\d+(?:\.\d+)?)\s*(h|min)?", raw or "")
    if not m:
        return 0
    v = float(m.group(1))
    return int(v * 60) if m.group(2) == "h" else int(v)


def fmt_minutes(n: int) -> str:
    if n < 60:
        return f"{n} min"
    h = n / 60
    return f"{h:.1f} h".replace(".0 h", " h")


# ---------- markdown subset ----------

def inline(text: str, links: dict[str, str], src_base: str) -> str:
    codes: list[str] = []

    def keep(m: re.Match) -> str:
        codes.append(f"<code>{html.escape(m.group(1))}</code>")
        return f"\x00{len(codes) - 1}\x00"

    t = re.sub(r"`([^`]+)`", keep, text)
    t = html.escape(t, quote=False)

    def link(m: re.Match) -> str:
        label, href = m.group(1), html.unescape(m.group(2))
        name = href.split("/")[-1]
        if name in links:
            href = "#" + links[name]
        elif not re.match(r"^(https?:|#|mailto:)", href):
            href = f"{src_base}/{href}" if src_base else "#"
        if not re.match(r"^(https?:|#|mailto:)", href):
            href = "#"
        return f'<a href="{html.escape(href)}">{label}</a>'

    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"~~(.+?)~~", r"<s>\1</s>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", t)
    t = re.sub(r"(?<![\w>\"])(https?://[^\s<)\"]+)", r'<a href="\1">\1</a>', t)
    return re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], t)


def render(md: str, prefix: str, il) -> str:
    """Headings, paragraphs, lists, quotes, tables and fenced code; details/summary tags dropped."""
    lines = [l for l in md.splitlines() if not re.match(r"^\s*</?(details|summary)\b.*$", l)]
    out: list[str] = []
    used: set[str] = set()
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip() or re.match(r"^\s*<!--.*-->\s*$", line):
            i += 1
            continue
        if line.startswith("```"):
            buf, i = [], i + 1
            while i < len(lines) and not lines[i].startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1
            out.append(f"<pre>{html.escape(chr(10).join(buf))}</pre>")
            continue
        m = re.match(r"^(#{1,6})\s+(.*)$", line)
        if m:
            level, text = len(m.group(1)), m.group(2).strip()
            hid, n = f"{prefix}-{slugify(text)}", 2
            while hid in used:
                hid, n = f"{prefix}-{slugify(text)}-{n}", n + 1
            used.add(hid)
            lv = min(level + 2, 6)
            out.append(f'<h{lv} id="{hid}">{il(text)}</h{lv}>')
            i += 1
            continue
        if line.lstrip().startswith("|") and i + 1 < len(lines) and is_sep(lines[i + 1]):
            head, i, rows = split_row(line), i + 2, []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                rows.append(split_row(lines[i]))
                i += 1
            out.append(table_html(head, rows, list(range(len(head))), il, "none yet"))
            continue
        if line.startswith(">"):
            buf = []
            while i < len(lines) and lines[i].startswith(">"):
                buf.append(lines[i][1:].strip())
                i += 1
            out.append(f"<blockquote>{il(' '.join(buf))}</blockquote>")
            continue
        if re.match(r"^\s*([-*]|\d+\.)\s+", line):
            items = []
            while i < len(lines):
                lm = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", lines[i])
                if lm:
                    items.append(il(lm.group(3)))
                    i += 1
                elif lines[i].strip() and lines[i].startswith("  ") and items:
                    items[-1] += " " + il(lines[i].strip())
                    i += 1
                else:
                    break
            out.append("<ul>" + "".join(f"<li>{t}</li>" for t in items) + "</ul>")
            continue
        buf = []
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\s*\||>|```|\s*([-*]|\d+\.)\s)", lines[i]):
            buf.append(lines[i].strip())
            i += 1
        if not buf:
            buf.append(lines[i].strip())
            i += 1
        out.append(f"<p>{il(' '.join(buf))}</p>")
    return "\n".join(out)


def table_html(head: list[str], rows: list[list[str]], idx: list[int], il, empty: str) -> str:
    if not rows:
        return f'<p class="none">{html.escape(empty)}</p>'
    out = ['<div class="tbl"><table><thead><tr>'
           + "".join(f"<th>{il(head[k])}</th>" for k in idx if k < len(head)) + "</tr></thead><tbody>"]
    for r in rows:
        tds = []
        for k in idx:
            c = cell(r, k)
            sc = status_class(c) if k < len(head) and head[k].strip().lower() in ("status", "state") else None
            body = il(c)
            tds.append(f'<td><span class="pill {sc}">{body}</span></td>' if sc else f"<td>{body}</td>")
        out.append("<tr>" + "".join(tds) + "</tr>")
    out.append("</tbody></table></div>")
    return "".join(out)


def pick(head: list[str], names: list[str]) -> list[int]:
    return [col(head, n, -1) for n in names if col(head, n, -1) >= 0]


# ---------- reading plans ----------

class Plan:
    def __init__(self, path: Path, md: str):
        self.path, self.md = path, md
        first = md.splitlines()[0] if md else path.name
        self.title = re.sub(r"^#\s*", "", first)
        self.title = re.sub(r"^Plan( P\d+)?:\s*", "", self.title).strip() or path.name
        self.status = field(md, "Status")
        self.goal = field(md, "Goal") or section(md, "Goal").strip().split("\n\n")[0].strip()
        self.done_when = field(md, "Done when")
        # Open rows: the first table of the Progress section (card v1 keeps it above the
        # Reference line). Finished rows: the first table of the folded Done block, if any.
        self.head, rows = first_table(section(md, "Progress (resume here)"))
        ref = md.split("\n" + REFERENCE, 1)
        done_rows: list[list[str]] = []
        self.in_history = 0
        if len(ref) == 2:
            dm = re.search(r"<details>(.*?)</details>", ref[1], re.S)
            if dm:
                dh, done_rows = first_table(dm.group(1))
                if not self.head:
                    self.head = dh
                hm = re.search(r"(\d+) in history", dm.group(1))
                self.in_history = int(hm.group(1)) if hm else 0
        self.si = col(self.head, "Status", 1)
        all_rows = rows + done_rows
        self.open = [r for r in all_rows if row_state(cell(r, self.si)) not in FINISHED]
        self.finished = [r for r in all_rows if row_state(cell(r, self.si)) in FINISHED]

    def kind(self) -> str:
        """active, waiting (draft: needs the owner), finished or parked. From Status and rows only."""
        s = self.status.lower()
        if s.startswith(("parked", "paused")):
            return "parked"
        if s.startswith(("draft", "proposed")):
            return "waiting"
        if s.startswith(("done", "closed", "complete", "dropped")):
            return "finished"
        if not self.open:
            return "finished" if (self.finished or self.in_history) else "active"   # no table: stays visible
        return "active"

    def running(self) -> bool:
        return any(row_state(cell(r, self.si)) == "in-progress" for r in self.open)

    def now_next_left(self) -> tuple[str, str, str]:
        name = lambda r: cell(r, 0)
        now = [name(r) for r in self.open if row_state(cell(r, self.si)) == "in-progress"]
        todo = [name(r) for r in self.open if row_state(cell(r, self.si)) in ("todo", "waiting", "proposed")]
        bi = col(self.head, "Base", -1)
        total = sum(minutes(cell(r, bi)) for r in self.open) if bi >= 0 else 0
        if not self.head:
            return ("unknown", "unknown", "no step table this script can read: see the plan's full file")
        left = f"{len(self.open)} open step{'s' if len(self.open) != 1 else ''}"
        if total:
            left += f", about {fmt_minutes(total)} (Base)"
        return (", ".join(now) or "nothing running", todo[0] if todo else "nothing to do", left)


def ordered_open(plan: Plan) -> list[list[str]]:
    rank = {"in-progress": 0, "waiting": 1, "todo": 2, "proposed": 3}
    return sorted(plan.open, key=lambda r: rank.get(row_state(cell(r, plan.si)), 2))


# ---------- the page ----------

CSS = """
:root{color-scheme:light dark;--bg:light-dark(#fff,#12161c);--ink:light-dark(#1b2430,#e3e8ee);--mut:light-dark(#5b6675,#9aa6b4);
--line:light-dark(#dfe4ea,#2a323d);--soft:light-dark(#f4f6f8,#1a2029);--road:light-dark(#2f3b4a,#c9d2dc);
--done:light-dark(#2e7d4f,#5fc08a);--donebg:light-dark(#e3f3e9,#173326);--run:light-dark(#8a5f00,#f0b84a);--runbg:light-dark(#fbf0d6,#3a2d10);
--todo:light-dark(#5b6675,#9aa6b4);--todobg:light-dark(#eef1f4,#232a34);--drop:light-dark(#8a4b4b,#d79a9a);--dropbg:light-dark(#f6e7e7,#3a2222);--acc:light-dark(#2357b8,#7fa8f0)}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 system-ui,-apple-system,"Segoe UI",sans-serif;overflow-x:clip}
a{color:var(--acc)}code,pre{font:13.5px ui-monospace,SFMono-Regular,Menlo,monospace}code{background:var(--soft);padding:1px 4px;border-radius:4px;overflow-wrap:anywhere}
pre{background:var(--soft);padding:10px 14px;border-radius:8px;overflow-x:auto;white-space:pre-wrap}
.wrap{max-width:1100px;margin:0 auto;padding:0 max(4vw,16px)}
header{padding:32px 0 8px}h1{font-size:clamp(26px,4vw,38px);line-height:1.1;margin:0 0 10px;text-wrap:balance}
.sync{display:flex;flex-wrap:wrap;gap:6px 18px;color:var(--mut);font-size:14px}.sync b{color:var(--ink)}
.road{margin:24px 0 8px;position:relative;display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:10px}
.road:before{content:"";position:absolute;left:0;right:calc((7 - var(--n)) / 7 * 100%);top:19px;height:6px;border-radius:3px;background:var(--road);opacity:.18}
.st{position:relative;text-align:center;font-size:13px;line-height:1.35}
.dot{width:44px;height:44px;margin:0 auto 8px;border-radius:50%;display:grid;place-items:center;font:600 14px ui-monospace,monospace;border:3px solid var(--bg);box-shadow:0 0 0 2px currentColor}
.st.done .dot{background:var(--donebg);color:var(--done)}.st.in-progress .dot{background:var(--runbg);color:var(--run)}
.st.todo .dot,.st.proposed .dot,.st.waiting .dot{background:var(--todobg);color:var(--todo)}
.st.more .dot{background:var(--bg);color:var(--mut);box-shadow:0 0 0 2px var(--line)}.st .nm{font-weight:600}.st .sv{color:var(--mut)}
.now{display:grid;gap:12px;margin:18px 0 4px;grid-template-columns:repeat(auto-fit,minmax(220px,1fr))}
.now div{background:var(--soft);border-radius:10px;padding:12px 16px;font-size:15px}.now span{display:block;color:var(--mut);font-size:13px}
p.warn{background:var(--runbg);color:var(--run);border-radius:8px;padding:8px 14px;font-size:14px}
section{padding:8px 0 28px;border-bottom:1px solid var(--line)}
h2{font-size:28px;line-height:1.15;margin:28px 0 6px}h2 .kicker{display:block;font:600 13px system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:var(--mut);margin-bottom:4px}
h3{font-size:20px;margin:26px 0 8px}h4,h5,h6{font-size:16px;margin:18px 0 4px}
p,li{max-width:75ch}blockquote{margin:10px 0;padding:10px 16px;border-left:3px solid var(--line);background:var(--soft);max-width:85ch}
.tbl{margin:10px 0 16px;border:1px solid var(--line);border-radius:10px;overflow-x:auto}
table{border-collapse:collapse;width:100%;font-size:14px}th,td{text-align:left;vertical-align:top;padding:7px 10px;border-bottom:1px solid var(--line)}
th{background:var(--soft);font-weight:600;white-space:nowrap}tbody tr:last-child td{border-bottom:0}
.pill{display:inline-block;padding:1px 8px;border-radius:99px;font-size:12.5px;font-weight:600;background:var(--todobg);color:var(--todo)}
.pill.done,.pill.approved,.pill.answered{background:var(--donebg);color:var(--done)}.pill.in-progress{background:var(--runbg);color:var(--run)}
.pill.dropped,.pill.failed,.pill.inconclusive{background:var(--dropbg);color:var(--drop)}.pill code{background:none;padding:0}
p.none{color:var(--mut)}p.goal{font-size:17px}
details{margin:8px 0}details>summary{cursor:pointer;color:var(--acc);font-weight:600;min-height:32px;padding:4px 0}
details.doc{border:1px solid var(--line);border-radius:10px;padding:6px 16px;margin:12px 0}
details.doc summary .file{display:block;font:13px ui-monospace,monospace;color:var(--mut);font-weight:400}
footer{color:var(--mut);font-size:13px;padding:24px 0 48px}
@media(max-width:600px){.road{gap:4px}.st{font-size:12px}.st .sv{display:none}.dot{width:36px;height:36px}.road:before{top:15px}h2{font-size:24px}}
"""


def read_config(repo: Path, path: Path | None) -> dict:
    cfg = dict(DEFAULTS)
    p = path or repo / "tools" / "plans_page.json"
    if p.is_file():
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
        except (OSError, ValueError) as e:
            raise SystemExit(f"cannot read {p}: {e}")
        if not isinstance(data, dict):
            raise SystemExit(f"{p} must hold a JSON object")
        cfg.update(data)
    try:
        cfg["road_ahead"] = max(1, min(6, int(cfg.get("road_ahead", 5))))
    except (TypeError, ValueError):
        raise SystemExit(f"road_ahead in {p} must be a number from 1 to 6")
    return cfg


def read_prs(path: Path | None) -> list[tuple[str, str, str]]:
    if not path or not path.is_file():
        return []
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        parts = line.split("\t", 2)
        if len(parts) == 3 and parts[2].startswith("https://"):
            out.append((parts[0], parts[1], parts[2]))
    return out


def build(repo: Path, out: Path, cfg: dict, prs: list[tuple[str, str, str]]) -> tuple[Path, list[str]]:
    warnings: list[str] = []
    plans_dir = repo / ".claude" / "plans"
    rm_path = plans_dir / "ROADMAP.md"
    rm_md = rm_path.read_text(encoding="utf-8")

    commit_full = git(repo, "rev-parse", "HEAD")
    commit = git(repo, "rev-parse", "--short", "HEAD") or "no commit"
    tz = None
    if cfg.get("timezone"):
        try:
            from zoneinfo import ZoneInfo
            tz = ZoneInfo(cfg["timezone"])
        except Exception:
            warnings.append(f"unknown timezone {cfg['timezone']!r}; using the machine's")
    built = datetime.now(tz).astimezone(tz).strftime("%d %b %Y, %H:%M %Z").strip()
    when_raw = git(repo, "log", "-1", "--format=%cI")
    when = datetime.fromisoformat(when_raw).astimezone(tz).strftime("%d %b %Y, %H:%M %Z").strip() if when_raw else "never"
    dirty = git(repo, "status", "--porcelain", "--", ".claude/plans")
    lag_raw = git(repo, "rev-list", "--count", f"HEAD..{cfg['main_branch']}") if commit_full else ""
    lag = int(lag_raw) if lag_raw.isdigit() else 0

    repo_url = cfg.get("repo_url", "").rstrip("/")
    src_base = f"{repo_url}/blob/{commit_full}/.claude/plans" if repo_url and commit_full else ""

    # Plans: every .md the Plans table links (first table of the section only).
    ph, prow = first_table(section(rm_md, "Plans"))
    seq_col, waits_col = col(ph, "Sequence rows", -1), col(ph, "Owner waits", -1)
    plans: list[tuple[str, Plan, list[str]]] = []
    for r in prow:
        target = next((m.group(1) for c in r for m in [re.search(r"\]\(([^)\s]+\.md)\)", c)] if m), None)
        if not target:
            continue
        p = (plans_dir / target).resolve()
        if not p.is_relative_to(plans_dir.resolve()):
            warnings.append(f"Plans table links {target}, outside .claude/plans/: skipped")
            continue
        if not p.is_file():
            warnings.append(f"Plans table links {target}, which does not exist")
            continue
        plans.append((f"p{len(plans) + 1}", Plan(p, p.read_text(encoding="utf-8")), r))

    links = {"ROADMAP.md": "rm-top"} | {pl.path.name: f"{pre}-top" for pre, pl, _ in plans}
    il = lambda t: inline(t, links, src_base)

    # Sequence: first table under ## Sequence; State located by its header.
    sh, rows = first_table(section(rm_md, "Sequence"))
    ref = rm_md.split("\n" + REFERENCE, 1)
    if len(ref) == 2:
        dm = re.search(r"<details>(.*?)</details>", ref[1], re.S)
        if dm:
            dh, drows = first_table(dm.group(1))
            if dh and sh and col(dh, "#", -1) == col(sh, "#", 0):
                rows = drows + rows   # finished rows the tidy moved, oldest first
    st = col(sh, "State", len(sh) - 1)
    num, label = col(sh, "#", 0), col(sh, "Plan and stage", 1)
    state = lambda r: row_state(cell(r, st))
    rname = lambda r: f"#{html.escape(cell(r, num))} ({il(cell(r, label))})"
    running = [r for r in rows if state(r) == "in-progress"]
    # A Needs id counts as done unless it names a row that is still open (rows moved to
    # history are done by definition).
    open_ids = {cell(r, num) for r in rows if state(r) not in ("done", "dropped")}

    def unmet(r: list[str]) -> list[str]:
        return [n for n in re.findall(r"#(\w+)", cell(r, col(sh, "Needs", 3))) if n in open_ids]

    is_round = lambda r: bool(re.match(r"^R\d", cell(r, num)))
    approved = field(rm_md, "Status").lower().startswith("approved")
    now_s = ", ".join(rname(r) for r in running) or "no roadmap row running"
    # C1: the next row is the first open build row not running; it runs only when the roadmap
    # is approved, nothing else runs, and its Needs are done.
    queue = [r for r in rows if state(r) in ("todo", "proposed", "waiting", "failed") and not is_round(r)]
    if not queue:
        next_s = "no row left to run"
    else:
        r, why = queue[0], []
        if not approved:
            why.append("the roadmap's approval")
        if state(r) == "proposed":
            why.append("its plan's approval")
        if running:
            why.append("the running row")
        why += [f"#{html.escape(n)}" for n in unmet(r) if not running or n not in {cell(x, num) for x in running}]
        next_s = rname(r) + (f" (waits for {', '.join(why)})" if why else " (ready to run)")

    # Road: the last finished row, the next few rows, then "...".
    done_rows = [r for r in rows if state(r) == "done"]
    ahead = [r for r in rows if state(r) not in OFF_ROAD + ("done",)]
    k = cfg["road_ahead"]
    stations = []
    for r in done_rows[-1:] + ahead[:k]:
        sc = state(r)
        stations.append(f'<div class="st {sc}" title="{html.escape(re.sub(r"[*`]", "", cell(r, st)))}">'
                        f'<div class="dot">{html.escape(cell(r, num))}</div>'
                        f'<div class="nm">{il(cell(r, label))}</div><div class="sv">{sc.replace("-", " ")}</div></div>')
    if len(ahead) > k:
        stations.append(f'<div class="st more"><div class="dot">&hellip;</div><div class="sv">{len(ahead) - k} more</div></div>')

    # One section per open plan, running plans first.
    active = [(pre, pl, r) for pre, pl, r in plans if pl.kind() == "active"]
    active.sort(key=lambda a: 0 if a[1].running() else 1)
    plan_html = []
    for pre, pl, _ in active:
        now_p, next_p, left_p = pl.now_next_left()
        plan_html.append(
            f'<section id="{pre}-plan"><h2><span class="kicker">Plan{" · running" if pl.running() else ""}</span>{il(pl.title)}</h2>'
            f'<div class="now"><div><span>Now</span>{il(now_p)}</div><div><span>Next</span>{il(next_p)}</div>'
            f'<div><span>Left</span>{html.escape(left_p)}</div></div>'
            f'<h3>Goal</h3><p class="goal">{il(pl.goal) or "<em>no goal line</em>"}</p>'
            + (f"<p><strong>Done when:</strong> {il(pl.done_when)}</p>" if pl.done_when else "")
            + "<h3>In progress, then to do</h3>"
            + table_html(pl.head, ordered_open(pl), pick(pl.head, ["Step", "Status", "Needs", "Route", "Base", "Est.", "Started", "Note"]), il, "Nothing left to run.")
            + f'<p class="none">{len(pl.finished)} finished step{"s" if len(pl.finished) != 1 else ""}'
            + (f" (and {pl.in_history} in history)" if pl.in_history else "")
            + ': see <a href="#done-dropped">Done or dropped</a>.</p></section>')

    seq_of = lambda r: il(cell(r, seq_col)) if seq_col >= 0 else ""
    waiting = [[f'<a href="#{pre}-top">{il(pl.title)}</a>', seq_of(r), il(cell(r, waits_col)) if waits_col >= 0 else ""]
               for pre, pl, r in plans if pl.kind() == "waiting"]
    closed = [[f'<a href="#{pre}-top">{il(pl.title)}</a>', html.escape(pl.kind()), seq_of(r)]
              for pre, pl, r in plans if pl.kind() in ("finished", "parked")]

    def simple(cols: list[str], body: list[list[str]], empty: str) -> str:
        if not body:
            return f'<p class="none">{empty}</p>'
        return ('<div class="tbl"><table><thead><tr>' + "".join(f"<th>{c}</th>" for c in cols) + "</tr></thead><tbody>"
                + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in body) + "</tbody></table></div>")

    open_rows = [r for r in rows if state(r) not in ("done", "dropped", "failed")]
    fin_rows = [r for r in rows if state(r) in ("done", "dropped", "failed")]
    fh, fplans = first_table(section(rm_md, "Finished plans"))

    done_html = []
    for pre, pl, _ in plans:
        if pl.kind() == "active" and pl.finished:
            done_html.append(f"<h3>{il(pl.title)}</h3>" + table_html(
                pl.head, pl.finished, pick(pl.head, ["Step", "Status", "Finished", "Result", "Commit", "Note"]), il, ""))

    full = []
    for pre, path in [] if not cfg.get("full_files", True) else [("rm", rm_path)] + [(pre, pl.path) for pre, pl, _ in plans]:
        md = path.read_text(encoding="utf-8")
        lines = md.splitlines()
        h1 = re.sub(r"^#\s*", "", lines[0]) if lines and lines[0].startswith("# ") else path.name
        body = render("\n".join(lines[1:]) if lines and lines[0].startswith("# ") else md, pre, il)
        rel = path.relative_to(repo) if path.is_relative_to(repo) else path.name
        full.append(f'<details class="doc" id="{pre}-top"><summary>{il(h1)}<span class="file">{html.escape(str(rel))}</span></summary>{body}</details>')

    title = html.escape(cfg["title"])
    commit_link = f'<a href="{html.escape(repo_url)}/commit/{commit_full}">{commit}</a>' if repo_url and commit_full else commit
    stale = (f'<p class="warn">Built from a commit {lag} commit{"s" if lag != 1 else ""} behind {html.escape(cfg["main_branch"])} '
             f'(as of the last fetch): newer work may not show yet.</p>') if lag else ""
    dirty_s = "<span>Includes uncommitted edits to the plan files.</span>" if dirty else ""
    prs_s = ('<div class="now"><div><span>Open pull requests</span>'
             + "; ".join(f'<a href="{html.escape(u)}">#{html.escape(n)}</a> {html.escape(t)}' for n, t, u in prs)
             + "</div></div>") if prs else ""
    warn_s = "".join(f'<p class="warn">{html.escape(w)}</p>' for w in warnings)

    page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><style>{CSS}</style></head><body>
<header class="wrap"><h1>{title}</h1>
<div class="sync"><span>Built from commit <b>{commit_link}</b>, committed {html.escape(when)}</span><span>Page built {html.escape(built)}</span>{dirty_s}</div>
<div class="road" style="--n:{max(len(stations), 1)}" aria-label="Build order">{''.join(stations)}</div>
<div class="now"><div><span>Now</span>{now_s}</div><div><span>Next</span>{next_s}</div></div>
{stale}{prs_s}{warn_s}
</header>
<main class="wrap">
{''.join(plan_html) or '<section><p class="none">No approved plan has steps left to run.</p></section>'}
<section id="plans-waiting"><h2>Plans waiting for your approval</h2>
{simple(["Plan", "Roadmap rows", "Waits on you for"], waiting, "None.")}</section>
<section id="plans-closed"><h2>Finished and parked plans</h2>
{simple(["Plan", "State", "Roadmap rows"], closed, "None yet.")}</section>
<section id="roadmap"><h2>Roadmap</h2>
<h3>Stages still to run</h3>
{table_html(sh, open_rows, pick(sh, ["#", "Plan and stage", "Needs", "Model · effort", "State"]), il, "No roadmap rows left to run.")}
<h3>Finished stages</h3>
{table_html(sh, fin_rows, pick(sh, ["#", "Plan and stage", "State"]), il, "No stage finished yet.")}
<h3>Finished plans</h3>
{table_html(fh, fplans, list(range(len(fh))), il, "No plan finished yet.")}
</section>
<section id="done-dropped"><h2>Done or dropped</h2>
{''.join(done_html) or '<p class="none">No open plan has finished steps yet.</p>'}
</section>
<section id="full-files"><h2>Full files, for agents</h2>
<p class="none">{"The roadmap and every linked plan, word for word." if cfg.get("full_files", True) else "Left out (full_files is off in tools/plans_page.json): read the files in the repository."}</p>
{''.join(full)}</section>
</main>
<footer class="wrap">Read-only copy generated by <code>tools/publish_plans.py</code>. The files in the repository are the source of truth: edit them, not this page.</footer>
</body></html>
"""
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")
    return out, warnings


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Render the plans page from .claude/plans/ROADMAP.md.")
    ap.add_argument("--repo", type=Path, default=Path(__file__).resolve().parent.parent,
                    help="repo root (default: the folder above tools/)")
    ap.add_argument("--out", type=Path, help="default: <repo>/out/plans/index.html")
    ap.add_argument("--config", type=Path, help="default: <repo>/tools/plans_page.json")
    ap.add_argument("--prs", type=Path, help="TSV of open pull requests: number, title, url")
    a = ap.parse_args(argv)
    repo = a.repo.resolve()
    if not (repo / ".claude" / "plans" / "ROADMAP.md").is_file():
        print(f"no .claude/plans/ROADMAP.md under {repo}", file=sys.stderr)
        return 2
    cfg = read_config(repo, a.config)
    path, warnings = build(repo, (a.out or repo / "out" / "plans" / "index.html").resolve(), cfg, read_prs(a.prs))
    for w in warnings:
        print(f"warning: {w}")
    print(f"wrote {path}")
    if cfg.get("artifact_slug"):
        print(f"publish as a new version of artifact {cfg['artifact_slug']} {cfg.get('artifact_url', '')}".rstrip())
    else:
        print("no artifact yet: publish once as a new artifact, then put its slug in tools/plans_page.json and ROADMAP C10")
    return 0


if __name__ == "__main__":
    sys.exit(main())
