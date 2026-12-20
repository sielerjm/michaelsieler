#!/usr/bin/env python3
"""Build the plans page from .claude/plans/ROADMAP.md and the plan files it links.

Writes one self-contained HTML file to out/plans/index.html (git-ignored), to be
published as a new version of the same artifact each time (ROADMAP C9).
Standard library only.  Usage: python3 tools/publish_plans.py [--out PATH]
"""
import argparse
import html
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
PLANS = ROOT / ".claude" / "plans"
TZ = ZoneInfo("Europe/Zurich")
REPO_URL = "https://github.com/sielerjm/michaelsieler"
OPEN = {"todo", "in progress", "waiting", "failed", "inconclusive", "proposed"}


# ---------- small markdown helpers ----------

def inline(text):
    """Escape, then render `code`, **bold**, *italic* and [links](url)."""
    parts = re.split(r"(`[^`]+`)", text)
    out = []
    for p in parts:
        if p.startswith("`") and p.endswith("`") and len(p) > 1:
            out.append("<code>" + html.escape(p[1:-1]) + "</code>")
            continue
        s = html.escape(p, quote=False)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)

        def link(m):
            url = m.group(2)
            if not re.match(r"https?://", url):
                url = "#file-" + slug(Path(url).name)
            return f'<a href="{html.escape(url)}">{m.group(1)}</a>'
        s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, s)
        out.append(s)
    return "".join(out)


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def section(text, heading):
    """Body of the first '## heading' section (up to the next '## ')."""
    m = re.search(r"^## " + re.escape(heading) + r"[^\n]*\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    return m.group(1) if m else ""


def first_table(block):
    """Rows (list of dicts) of the FIRST markdown table in block only."""
    lines = block.splitlines()
    rows, header, started = [], None, False
    for ln in lines:
        if ln.startswith("|"):
            cells = [c.strip() for c in re.split(r"(?<!\\)\|", ln.strip())[1:-1]]
            if header is None:
                header, started = cells, True
            elif set("".join(cells)) <= set("-: "):
                continue
            else:
                rows.append(dict(zip(header, cells)))
        elif started:
            break
    return header or [], rows


def field(text, name):
    """Card field, accepting '- **Name:** x' and '- **Name**: x'; first match wins."""
    m = re.search(r"^- \*\*" + re.escape(name) + r"(?::\*\*|\*\*:)\s*(.*)$", text, re.M)
    return m.group(1).strip() if m else ""


def bullets(block):
    return [m.group(1) for m in re.finditer(r"^- (.+)$", block, re.M)]


def minutes(base):
    m = re.match(r"(\d+)", base or "")
    return int(m.group(1)) if m else 0


def git(*args):
    try:
        return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
    except Exception:
        return ""


# ---------- model ----------

def load_plan(path):
    text = path.read_text()
    title = re.search(r"^# (.+)$", text, re.M).group(1)
    top, done = text, ""
    if "## Reference" in text:
        top = text.split("## Reference", 1)[0]
        done = text.split("## Reference", 1)[1]
    _, open_rows = first_table(section(top, "Progress (resume here)"))
    dm = re.search(r"<details>.*?</details>", done, re.S)
    _, done_rows = first_table(dm.group(0) if dm else "")
    all_rows = open_rows + done_rows
    status = field(text, "Status")
    is_open = not re.match(r"(done|closed|complete|parked)", status) or any(
        r.get("Status") in OPEN for r in open_rows)
    return {
        "path": path, "text": text, "title": title, "status": status,
        "goal": field(text, "Goal"), "roadmap": field(text, "Roadmap"),
        "done_when": field(section(text, "Plan facts"), "Done when"),
        "facts": bullets(section(text, "Plan facts")),
        "choices": bullets(section(text, "Choices for the owner (cards, one at a time)")),
        "rows": all_rows, "open": is_open,
    }


def plan_now_next_left(plan):
    rows = plan["rows"]
    running = [r for r in rows if r.get("Status") == "in progress"]
    todo = [r for r in rows if r.get("Status") in ("todo", "waiting")]
    left = [r for r in rows if r.get("Status") in OPEN]
    now = ", ".join(r["Step"] for r in running) or "no step running"
    nxt = todo[0]["Step"] if todo else "nothing left"
    mins = sum(minutes(r.get("Base")) for r in left)
    steps = len([r for r in left if not r["Step"].startswith("wait:")])
    return now, nxt, f"{steps} steps, about {mins / 60:.1f} h estimated"


# ---------- rendering ----------

def pill(status):
    s = status.split(" (")[0].strip() or "todo"
    return f'<span class="pill s-{slug(s)}">{html.escape(s)}</span>'


def cards(items):
    return '<div class="cards">' + "".join(
        f'<div class="card"><div class="lbl">{html.escape(k)}</div><div class="val">{inline(v)}</div></div>'
        for k, v in items) + "</div>"


def table(header, rows, cols):
    head = "".join(f"<th>{html.escape(c)}</th>" for c in cols)
    body = ""
    for r in rows:
        tds = ""
        for c in cols:
            v = r.get(c, "")
            tds += f"<td>{pill(v) if c in ('Status', 'State') else inline(v)}</td>"
        body += f"<tr>{tds}</tr>"
    return f'<div class="tw"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'


def road(seq):
    done = [r for r in seq if r["State"].startswith("done")]
    rest = [r for r in seq if not r["State"].startswith(("done", "dropped", "parked"))]
    shown = done[-1:] + rest[:6]
    more = len(rest) - 6
    out = '<div class="road"><div class="line"></div>'
    for r in shown:
        st = r["State"].split(" (")[0]
        label = r["Plan and stage"].split(":")[0]
        out += (f'<div class="stop"><div class="dot d-{slug(st)}">{html.escape(r["#"])}</div>'
                f'<div class="sl">{inline(label)}</div><div class="ss">{html.escape(st)}</div></div>')
    if more > 0:
        out += f'<div class="stop"><div class="dot">…</div><div class="ss">{more} more</div></div>'
    return out + "</div>"


def md_block(text):
    """Very small markdown-to-HTML for the survey: headings, tables, bullets, paragraphs."""
    out, para, lines, i = [], [], text.splitlines(), 0

    def flush():
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para.clear()
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("|"):
            flush()
            j = i
            while j < len(lines) and lines[j].startswith("|"):
                j += 1
            hdr, rows = first_table("\n".join(lines[i:j]))
            out.append(table(hdr, rows, hdr))
            i = j
            continue
        if ln.startswith("## "):
            flush(); out.append(f"<h3>{inline(ln[3:])}</h3>")
        elif ln.startswith("# "):
            flush()
        elif ln.startswith("- "):
            flush()
            items = []
            while i < len(lines) and (lines[i].startswith("- ") or lines[i].startswith("  ")):
                if lines[i].startswith("- "):
                    items.append(lines[i][2:])
                else:
                    items[-1] += " " + lines[i].strip()
                i += 1
            out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ul>")
            continue
        elif not ln.strip():
            flush()
        else:
            para.append(ln.strip())
        i += 1
    flush()
    return "\n".join(out)


CSS = """
:root{color-scheme:dark;--bg:#14161b;--panel:#1d2027;--line:#2c313b;--tx:#e6e8ec;--mu:#9aa1ad;--ac:#8ab4ff;
--done:#4caf7a;--run:#e0b341;--wait:#c78bd8}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--tx);
font:17px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Inter,Roboto,sans-serif}
main{max-width:1180px;margin:0 auto;padding:40px 28px 80px}
h1{font-size:44px;line-height:1.15;margin:0 0 10px}h2{font-size:34px;margin:6px 0 18px}
h3{font-size:23px;margin:34px 0 12px}a{color:var(--ac)}
.meta{color:var(--mu);font-size:15px;display:flex;gap:28px;flex-wrap:wrap}
.warn{background:#3a2a12;color:#f3c77a;padding:10px 14px;border-radius:10px;margin-top:12px}
code{font:14px/1.4 ui-monospace,SFMono-Regular,Menlo,monospace;background:#262a33;padding:2px 6px;border-radius:5px}
.road{position:relative;display:flex;justify-content:space-between;margin:34px 0 26px;gap:8px}
.road .line{position:absolute;left:0;right:0;top:34px;height:6px;background:var(--line);border-radius:3px}
.stop{position:relative;flex:1;text-align:center;min-width:0}
.dot{width:68px;height:68px;margin:0 auto 10px;border-radius:50%;border:3px solid #4a515e;background:var(--panel);
display:flex;align-items:center;justify-content:center;font-weight:700;font-size:22px;color:var(--mu)}
.d-done{border-color:var(--done);color:var(--done)}.d-in-progress{border-color:var(--run);color:var(--run)}
.d-waiting{border-color:var(--wait);color:var(--wait)}.d-proposed{border-style:dashed}
.sl{font-weight:650;font-size:15px;line-height:1.35;padding:0 4px}.ss{color:var(--mu);font-size:14px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;margin:16px 0}
.card{background:var(--panel);border-radius:14px;padding:16px 20px}.lbl{color:var(--mu);font-size:14px}
.val{font-size:17px;margin-top:4px}
.kick{letter-spacing:.12em;font-weight:700;color:var(--mu);font-size:14px;margin-top:48px}
.plan{border-top:1px solid var(--line);padding-top:8px;margin-top:40px}
.goal{max-width:880px}
.tw{overflow-x:auto;border:1px solid var(--line);border-radius:12px;margin:10px 0}
table{border-collapse:collapse;width:100%;font-size:15px}th{text-align:left;background:#20242c;padding:12px 14px;white-space:nowrap}
td{padding:12px 14px;border-top:1px solid var(--line);vertical-align:top}
.pill{display:inline-block;padding:2px 10px;border-radius:999px;background:#2b303a;font-size:13px;font-weight:650;white-space:nowrap}
.s-done{background:#1f3b2c;color:#8fdcb0}.s-in-progress{background:#3d3215;color:#f0cd6c}
.s-waiting{background:#35243b;color:#dcb0ea}.s-draft,.s-proposed{background:#23304a;color:#a9c4ff}
details{margin:12px 0}summary{cursor:pointer;color:var(--ac);font-weight:650}
pre.file{white-space:pre-wrap;background:#101216;border:1px solid var(--line);border-radius:10px;padding:16px;font-size:13px;overflow-x:auto}
ul{padding-left:22px}li{margin:4px 0}.muted{color:var(--mu)}
@media (max-width:700px){h1{font-size:32px}.road{overflow-x:auto;justify-content:flex-start}.stop{min-width:110px}}
"""


def build():
    roadmap_text = (PLANS / "ROADMAP.md").read_text()
    rtitle = re.search(r"^# Roadmap: (.+?) plans", roadmap_text, re.M).group(1)
    _, seq = first_table(section(roadmap_text, "Sequence"))
    _, plan_index = first_table(section(roadmap_text, "Plans"))
    plan_files = [PLANS / re.search(r"\]\(([^)]+)\)", r["Plan"]).group(1) for r in plan_index]
    plans = [load_plan(p) for p in plan_files if p.exists()]
    surveys = sorted(PLANS.glob("*_site-survey.md"))

    commit = git("rev-parse", "--short", "HEAD")
    ctime = git("log", "-1", "--format=%cI")
    behind = git("rev-list", "--count", "HEAD..origin/master")
    built = datetime.now(timezone.utc).astimezone(TZ)
    when = (datetime.fromisoformat(ctime).astimezone(TZ).strftime("%-d %b %Y, %H:%M") if ctime else "?")

    running = [r for r in seq if r["State"].startswith("in progress")]
    upcoming = [r for r in seq if r["State"] in ("todo", "proposed", "waiting")]
    now = ", ".join(f'row #{r["#"]} ({r["Plan and stage"].split(":")[0]})' for r in running) or "no row running"
    nxt = (f'row #{upcoming[0]["#"]} ({upcoming[0]["Plan and stage"].split(":")[0]})'
           if upcoming else "nothing queued")
    rstatus = field(roadmap_text, "Status")

    h = [f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'>"
         f"<meta name='viewport' content='width=device-width,initial-scale=1'>"
         f"<title>{html.escape(rtitle)}: roadmap and open plans</title>"
         f"<meta name='claude:search' content='A dark status page for a website project: a road of numbered build "
         f"stages, what is running now and next, each plan with its goal, choices and step table, and a site "
         f"survey. Also called a roadmap, build order or project plan tracker.'>"
         f"<style>{CSS}</style></head><body><main>"]
    h.append(f"<h1>{html.escape(rtitle)}: roadmap and open plans</h1>")
    h.append(f"<div class='meta'><span>Last synced from commit <a href='{REPO_URL}/commit/{commit}'>{commit}</a>, "
             f"committed {when} Zurich time</span><span>Page built {built:%-d %b %Y, %H:%M} Zurich time</span></div>")
    if behind and behind != "0":
        h.append(f"<div class='warn'>This commit is {behind} commits behind master.</div>")
    if rstatus.startswith("draft"):
        h.append("<div class='warn'>Draft: nothing here is approved yet, and nothing will be built until you "
                 "approve the roadmap and each plan's choices.</div>")
    h.append(road(seq))
    h.append(cards([("Now", now), ("Next", nxt), ("Waiting on you", field(roadmap_text, "Owner waits"))]))

    if surveys:
        st = surveys[-1].read_text()
        h.append("<div class='kick'>SURVEY</div><h2>" + inline(re.search(r"^# (.+)$", st, re.M).group(1)) + "</h2>")
        h.append(f"<details open><summary>Findings</summary>{md_block(st)}</details>")

    open_plans = [p for p in plans if p["open"]]
    open_plans.sort(key=lambda p: (not any(r.get("Status") == "in progress" for r in p["rows"])))
    cols = ["Step", "Status", "Needs", "Route", "Base", "Note"]
    for p in open_plans:
        num = re.match(r"Plan (P\d+)", p["title"])
        name = re.sub(r"^Plan P\d+:\s*", "", p["title"])
        stat = p["status"].split(" ")[0].upper()
        h.append(f"<section class='plan' id='plan-{slug(name)}'><div class='kick'>PLAN "
                 f"{num.group(1) if num else ''} · {html.escape(stat)}</div><h2>{inline(name)}</h2>")
        h.append(cards(list(zip(("Now", "Next", "Left"), plan_now_next_left(p)))))
        h.append(f"<h3>Goal</h3><div class='goal'><p>{inline(p['goal'])}</p>")
        if p["done_when"]:
            h.append(f"<p><strong>Done when:</strong> {inline(p['done_when'])}</p>")
        h.append("<details><summary>More on the goal and its checks</summary><ul>"
                 + "".join(f"<li>{inline(b)}</li>" for b in p["facts"]) + "</ul></details></div>")
        if p["choices"]:
            h.append("<h3>Choices for you</h3><ul>" + "".join(f"<li>{inline(c)}</li>" for c in p["choices"]) + "</ul>")
        live = [r for r in p["rows"] if r.get("Status") in OPEN]
        live.sort(key=lambda r: r.get("Status") != "in progress")
        h.append("<h3>In progress, then to do</h3>" + table(None, live, cols))
        nd = len([r for r in p["rows"] if r.get("Status") not in OPEN])
        h.append(f"<p class='muted'>{nd} finished step{'s' if nd != 1 else ''}: see "
                 f"<a href='#done'>Done or dropped</a> at the end.</p></section>")

    closed = [p for p in plans if not p["open"]]
    if closed:
        h.append("<div class='kick'>FINISHED AND PARKED</div><h2>Finished and parked plans</h2>")
        h.append(table(None, [{"Plan": p["title"], "Status": p["status"]} for p in closed], ["Plan", "Status"]))

    h.append("<div class='kick'>ROADMAP</div><h2>Build order</h2>")
    todo_rows = [r for r in seq if not r["State"].startswith(("done", "dropped"))]
    h.append("<h3>Stages still to run</h3>" + table(None, todo_rows, ["#", "Plan and stage", "Needs", "Model · effort", "State"]))
    fin = [r for r in seq if r["State"].startswith("done")]
    h.append("<h3>Finished stages</h3>" + (table(None, fin, ["#", "Plan and stage", "State"]) if fin
                                           else "<p class='muted'>None yet.</p>"))
    _, fp = first_table(section(roadmap_text, "Finished plans"))
    h.append("<h3>Finished plans</h3>" + (table(None, fp, list(fp[0].keys())) if fp else "<p class='muted'>None yet.</p>"))

    h.append("<div class='kick' id='done'>DONE OR DROPPED</div><h2>Done or dropped</h2>")
    any_done = False
    for p in open_plans:
        d = [r for r in p["rows"] if r.get("Status") not in OPEN]
        if d:
            any_done = True
            h.append(f"<h3>{inline(p['title'])}</h3>" + table(None, d, ["Step", "Status", "Finished", "Result", "Commit", "Note"]))
    if not any_done:
        h.append("<p class='muted'>No plan steps finished yet.</p>")

    h.append("<div class='kick'>FILES</div><h2>Full files, for agents</h2>")
    for f in [PLANS / "ROADMAP.md", *plan_files, *surveys]:
        if f.exists():
            h.append(f"<details id='file-{slug(f.name)}'><summary>{html.escape(f.name)}</summary>"
                     f"<pre class='file'>{html.escape(f.read_text())}</pre></details>")
    h.append("</main></body></html>")
    return "\n".join(h)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "out" / "plans" / "index.html"))
    a = ap.parse_args()
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build())
    print(f"wrote {out} ({out.stat().st_size} bytes)")
