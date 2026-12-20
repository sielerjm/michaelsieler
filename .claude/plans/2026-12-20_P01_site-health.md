# Plan P01: A clean, checked build
<!-- plan-layout: card v1 -->

- **Goal:** The site builds with no errors and a known, small set of warnings; the broken Peer Review table and PNNL entry render again; `make html` works; every pull request gets an automatic build check before it can go live.
- **Status:** approved 20 Dec, 08:53 (Michael, card)
- **Now:** `1.1` Makefile and build baseline (row #1 started 20 Dec, 08:55)
- **Next:** `1.2` and `1.3`
- **Left:** 8 of 8 steps, about 4 h of work (manual estimate)
- **Updated:** 20 Dec, 08:53, H1-H3 answered and plan approved
- **Roadmap:** #1 (Site health Stage 1)

## Progress (resume here)

| Step | Status | Route | Needs | Kind | Base | Est. | Started | Finished | Active | Cost | Result | Commit | Verify | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1.1 Makefile and build baseline | done | T1 sonnet·medium | approval | code | 20 min | 20 Dec 08:55 |  | 20 Dec 09:00 |  |  | clean |  | make html exit 0; check --budget 99 prints 2 errors, 56 warnings, exit 1 | baseline is 56 warnings, not 21: Sphinx 9.2 / docutils 0.23 report more (duplicate top labels, Archive, sphinx-icon aliases) |
| 1.2 Fix Experience: Peer Review table and PNNL entry | done | T2 opus·high | 1.1 | code | 30 min |  | 20 Dec 09:00 | 20 Dec 09:10 |  |  | clean |  | 0 ERROR lines; built page has both Done-when texts | PNNL dates 2023–2024 match the CV (no stray line left); also gave 6 other nested lists their blank line so they render as lists |
| 1.3 Sync script writes warning-free RST | in progress | T2 opus·high | 1.1 | code | 40 min |  | 20 Dec 09:10 |  |  |  |  |  |  | runs beside 1.2 (no shared file) |
| 1.4 Clear template warnings (duplicate top labels, end transitions) | todo | T1 sonnet·medium | 1.2, 1.3 | code | 40 min | | | | | | | | | touches every page; H1 decides Archive |
| 1.5 Pin Swiper and tidy stray files | todo | T1 sonnet·medium | 1.4 | code | 20 min | | | | | | | | | |
| 1.6 Build check on every pull request | todo | T2 opus·high | 1.5 | code | 45 min | | | | | | | | | H2 decides strictness |
| 1.7 Documentation | todo | T1 doc-sync (sonnet·medium) | 1.6 | doc | 20 min | | | | | | | | | |
| gate: Stage 1 review | todo | independent reviewer (fable·high), stage mode | 1.7 | gate | 15 min | | | | | | | | | |

### Next launch

**#1 (Site health Stage 1)**
New chat, `/model opus`, `/effort high`
> Read AGENTS.md and .claude/plans/ROADMAP.md first; stop if ROADMAP C1 says row #1 is not runnable. First mark row #1 in progress (small PR) and republish the plans page (C9). Resume plan P01 at .claude/plans/2026-12-20_P01_site-health.md, Stage 1 only (1.1-1.7, Stage 1 review). Read the plan's top block, then only the Reference section of the step you are on. Follow the Routes and the ROADMAP Conventions, verify and commit each step, run the stage review, make the State commit for row #1, republish the plans page, and stop with `BUILD CHECK: 0 errors, <n> warnings (budget <n>)` from a clean build and the pull request's green build check.

## Choices for the owner (cards, one at a time)

- **H1 Archive pages.** **Answer (20 Dec, 08:44): (a), leave them out of the build.** (a, recommended) Keep `Archive/` out of the build (`exclude_patterns`), since its links and images are already broken and nothing in the nav points to it; the files stay in git. (b) Keep building it and let the check ignore its warnings. (c) Delete the folder.
- **H2 How strict is the build check.** **Answer (20 Dec, 08:47): (a), fail above a warning budget.** (a, recommended) Fail on any error and on any warning above the recorded budget (aim: 0). (b) Fail on errors only; report warnings. (c) Report only, never fail.
- **H3 External link check.** **Answer (20 Dec, 08:51, in words): "every two weeks" ... "or every change, whichever come sooner". Read as: link check on every change (pull request and push to master) as a report that never blocks, plus a scheduled run every two weeks that opens or updates one issue listing dead links.** (a, recommended) Run `linkcheck` weekly with the OpenAlex job and open an issue on broken links, so a dead outside link never blocks your edits. (b) Run it on every pull request. (c) Skip it.
- **Placement** (approval card): (a, recommended) first in the order, because every later plan uses its build check.

## Reference (below this line: agents read only the section of the step they are on)

<details>
<summary>Done: 1 here, 0 in history (click to open)</summary>

| Step | Status | Route | Needs | Kind | Base | Est. | Started | Finished | Active | Cost | Result | Commit | Verify | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| wait: owner answers H1-H3 and approves row #1 | done | | | | | | 20 Dec 08:43 | 20 Dec 08:53 | | | H1 (a), H2 (a), H3 every change (report only) or every two weeks | | cards | |

</details>

## Plan facts

- **Created**: 2026-12-20, from the site survey (`2026-12-20_site-survey.md`, findings F1-F5, F14)
- **Source**: Michael, 20 Dec 2026: "do a survey of the website, and build a roadmap for the project's future plans"
- **Done when**: (1) `python3 tools/build_check.py` prints `BUILD CHECK: 0 errors, N warnings (budget N)` with N at or under the budget chosen in H2; (2) the built `Experience/experience.html` contains the text "Microbial signaling coordinates group oviposition" and "Batch effect correction"; (3) `make html` exits 0; (4) the pull-request workflow runs and passes on this stage's PR.
- **Baseline commit**: `a37b8d1` on `master`
- **Whole-suite verification**: `sphinx-build -b html . _build/html` (baseline: build succeeded, 2 errors, 21 warnings)
- **Estimates**: manual, no ledger
- **Writes**: `Makefile`, `make.bat`, `conf.py`, `requirements.txt`, `Experience/experience.rst`, `scripts/sync_openalex_publications.py`, `Publications/publications.rst` (regenerated block only), every page's `.. _Top:` line and closing rule, `.github/workflows/`, `tools/build_check.py`, `.gitignore`, `AGENTS.md`, `README.md`

## Documents to update in the final step

- `AGENTS.md` (build command, the check, the label convention if 1.4 changes it)
- `README.md` (how to build locally)

## Risks and notes

- Step 1.4 touches every page. If it changes the `Top` label convention, `AGENTS.md`'s page template must change in the same plan, and the "Return to top" links must still work (check one rendered page).
- Step 1.3 changes the bot's output. Its next weekly run must produce no diff beyond the warning fix.
- The workflow cannot see Read the Docs' own build. The check copies RTD's Python version and requirements so the two agree.

## Steps

### Step 1.1 — Makefile and build baseline

- **Change**: set `SOURCEDIR = .` and `BUILDDIR = _build` in `Makefile` (and the same in `make.bat`); add `tools/build_check.py`, which runs `sphinx-build -b html -E . _build/html`, counts `ERROR` and `WARNING` lines and prints `BUILD CHECK: <e> errors, <w> warnings (budget <b>)`, exit 1 when errors > 0 or warnings > budget.
- **Verify**: `make html` exits 0; `python3 tools/build_check.py --budget 99` prints `2 errors, 21 warnings` and exits 1 (proves it can fail).
- **Commit**: `build(step 1.1): point make at the repo root and add a build check`

### Step 1.2 — Fix Experience: Peer Review table and PNNL entry

- **Change**: add the year cell to the Peer Review row; fix the indentation of the PNNL "Projects / Tools used" lists and remove the stray `2023–2025` line (confirm with the owner's CV which dates belong to which entry).
- **Verify**: no ERROR lines for `experience.rst`; the built page contains both texts named in Done when.
- **Commit**: `fix(step 1.2): render the Peer Review table and the PNNL entry again`

### Step 1.3 — Sync script writes warning-free RST

- **Change**: in `scripts/sync_openalex_publications.py`, emit a blank line after the explicit-markup comment and before the closing marker; regenerate the block.
- **Verify**: running the script twice gives no diff the second time; no warnings at `publications.rst:24` or `:296`.
- **Commit**: `fix(step 1.3): keep the OpenAlex block free of RST warnings`

### Step 1.4 — Clear template warnings

- **Change**: per H1, exclude `Archive/`; give each page's top label a unique name (e.g. `.. _experience-top:`) or drop the label and keep the `top`_ link to the page title; remove the trailing transition that docutils warns about, keeping the visual rule via CSS if wanted.
- **Verify**: `tools/build_check.py` warnings at or under the H2 budget; one rendered page's "Return to top" link jumps to the top.
- **Commit**: `fix(step 1.4): clear duplicate-label and end-transition warnings`

### Step 1.5 — Pin Swiper and tidy stray files

- **Change**: pin Swiper to the major version in use today (e.g. `swiper@11`) in `conf.py`; untrack `.DS_Store` files and add them to `.gitignore`; move `_static/css/certificate_section.R` out of the static folder (ask if unsure what it is).
- **Verify**: Projects and Publications carousels still slide in a headless check; `git ls-files | grep DS_Store` is empty.
- **Commit**: `chore(step 1.5): pin Swiper and untrack macOS files`

### Step 1.6 — Build check on every pull request

- **Change**: `.github/workflows/build.yml` on `pull_request` and `push` to `master`: Python 3.12, `pip install -r requirements.txt`, `python3 tools/build_check.py`. Per H3: a `linkcheck` job on every pull request and push to `master` that reports dead links in the job summary but never fails (`continue-on-error`), plus a scheduled run every two weeks (weekly cron that skips odd ISO weeks) that opens or updates one GitHub issue listing dead links.
- **Verify**: the workflow runs on this stage's PR and passes; a deliberate broken list-table on a scratch branch makes it fail.
- **Commit**: `ci(step 1.6): build the site on every pull request`

### Step 1.7 — Documentation

- **Change**: update `AGENTS.md` and `README.md` per "Documents to update".
- **Verify**: `grep -n "make html\|build_check" AGENTS.md README.md` finds the new instructions; nothing mentions `source/`.
- **Commit**: `docs(step 1.7): document the build and its check`

## Launch prompts

The next one sits under "Next launch" at the top.

## Completion summary

## Progress log
