# Roadmap: michaelsieler.com plans in one build order
<!-- plan-layout: card v1 -->

- **Goal:** Decides the order of plan stages (Sequence) and the shared rules every plan follows (Conventions C1-C12), starting from the 20 Dec 2026 site survey.
- **Status:** approved 20 Dec, 08:43 by the owner ("Approve as drafted", card)
- **Now:** nothing building; P07 one-page Age of Agents approved 23 Dec
- **Next:** #10 (One-page Age of Agents), then #5 (needs the two bee photos)
- **Owner waits:** two bee photos (P04, row #5); test mail to hello@michaelsieler.com
- **Updated:** 23 Dec, 19:36, #10 approved, before #5

## Sequence

| # | Plan and stage | Steps | Needs | Model · effort | Writes | State |
| --- | --- | --- | --- | --- | --- | --- |
| 6 | P05 GitHub Pages Stage 1: deploy workflow, Pages files and short addresses, old-address forwarding, weekly redeploy | 1.1-1.5, Stage 1 review | #1, P05 approved | opus · high | `.github/workflows/`, `conf.py`, `_extra/`, `tools/make_redirects.py`, `tools/redirect_check.py`, `README.md`, `AGENTS.md` | done (43269b2) |
| 7 | P05 GitHub Pages Stage 2: owner switches Pages and DNS, live check, Read the Docs removed after the owner's cancel | waits, 2.1-2.3, Stage 2 review | #6 merged | opus · high (owner's clicks) | `.readthedocs.yaml`, `README.md`, `AGENTS.md`, `conf.py`, `.github/workflows/build.yml` | done (1729b9a) |
| 8 | P06 Age of Agents Stage 1: overview page, demo copied in at deploy, ways in from home, menu and Projects | 1.1-1.5, Stage 1 review | #7, P06 approved | opus · high | `tools/fetch_demo.py`, `tools/make_redirects.py`, `.github/workflows/deploy.yml`, `AgeOfAgents/`, `index.rst`, `Projects/projects.rst`, `AGENTS.md`, `README.md` | done (fd7b349) |
| 2 | P02 Page weight Stage 1: page-weight check, web-size photos and carousel images | 1.1-1.4, Stage 1 review | #6, P02 approved | opus · high | `tools/page_weight.py`, `Media/images/`, `_static/schematics/`, `_static/gutmichaelbiome/`, `_static/pubs/`, `AboutMe.rst`, `index.rst`, `Projects/projects.rst`, `Publications/publications.rst` (Swiper only) | done (532d63d) |
| 3 | P02 Page weight Stage 2: GIFs to video, poster video, unused media out of the site | 2.1-2.4, Stage 2 review | #2 | opus · high | `Media/gifs/`, `_static/videos/`, `Projects/projects.rst`, `Publications/Presentations/IUSSI_Poster2026.rst`, `Media/presentations/`, `Publications/Presentations/OPHA_Poster2024.rst`, `_static/css/custom.css` (`.media-demo` only), `conf.py`, unused media (W3), `AGENTS.md` | done (3ef93af) |
| 9 | P04 Content refresh Stage 2: homepage intro, tab title and About Me answers from Michael's 20 Dec draft | 2.1-2.5, Stage 2 review | #3 | opus · high | `index.rst`, `AboutMe.rst`, `_templates/layout.html` or `conf.py` (title only), `Projects/projects.rst` (one entry, if D3 (a)), `AGENTS.md` | done (1de1289) |
| 4 | P03 Access and sharing Stage 1: alt text, AA link colors, link previews, sitemap | 1.1-1.6, Stage 1 review | #3, P03 approved | opus · high | `Projects/projects.rst`, `Publications/publications.rst` (Swiper only), `_static/css/custom.css`, `conf.py`, `requirements.txt`, `_templates/layout.html`, `_extra/robots.txt`, `_static/js/`, `.github/workflows/`, `tools/a11y_check.py`, `AGENTS.md` | done (071790f) |
| 10 | P07 One-page Age of Agents Stage 1: a carousel of four real CV-town places that opens the playable town in the page, links to one page | 1.1-1.6, Stage 1 review | P07 approved (done 23 Dec) | opus · high | `AgeOfAgents/index.rst`, `_static/js/town-frame.js`, `_static/css/custom.css` (`.aoa-*` only), `conf.py` (one script line), `tools/town_check.py`, `Media/images/AgeOfAgents__<place>.webp`, `unused-media/`, `index.rst` (Latest line), `Projects/projects.rst` (Age of Agents entry), `AGENTS.md` | todo |
| 5 | P04 Content refresh Stage 1: Services and Career, resume and CV, bee photos, Latest | 1.1-1.7, Stage 1 review | #4, P04 approved, owner's photos | opus · high | `Services/`, `Career/`, `Archive/`, `ResumeCV/`, `Media/images/`, `AboutMe.rst`, `Projects/projects.rst`, `index.rst`, `conf.py`, `AGENTS.md` | todo |

## Progress (resume here)

| Step | Status | Route | Needs | Kind | Base | Est. | Started | Finished | Active | Cost | Result | Commit | Verify | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| wait: owner approves the roadmap and each plan's cards | waiting | | R.1 | | | | 20 Dec 08:30 | | | | | | | |

## Reference (below this line: agents read only the section of the step they are on)

<details>
<summary>Done: 2 here, 0 in history (click to open)</summary>

| Step | Status | Route | Needs | Kind | Base | Est. | Started | Finished | Active | Cost | Result | Commit | Verify | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R.1 Survey the site and bootstrap this roadmap | done | T2 opus·high | | doc/plan | 60 min | | 20 Dec 07:30 | 20 Dec 08:30 | | | clean | | build log, page-weight pass, 4 plans drafted | survey in 2026-12-20_site-survey.md |

| # | Plan and stage | Steps | Needs | Model · effort | Writes | State |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | P01 Site health Stage 1: clean build, Experience fixes, Swiper pin, PR build check | 1.1-1.7, Stage 1 review | roadmap and P01 approved | opus · high | `Makefile`, `make.bat`, `conf.py`, `requirements.txt`, `Experience/experience.rst`, `scripts/sync_openalex_publications.py`, `Publications/publications.rst`, every page's top label and closing rule, `.github/workflows/`, `tools/build_check.py`, `.gitignore`, `AGENTS.md`, `README.md` | done (deea2c4) |

</details>

## Plan facts

- **Created**: 20 Dec 2026 (with the first plans, snapshot `a37b8d1`)
- **Status**: approved 20 Dec, 08:43 by the owner ("Approve as drafted", card)
- **What it decides**: the order of plan stages (Sequence) and the shared rules every plan follows (Conventions C1-C12, which override plan-specific concurrency text).
- **What it does not decide**: the steps, checks and owner questions inside each plan. Those stay in the plan files.
- **Ids**: Convention ids are C1-C12, cited as "ROADMAP C3". Plan-local ids (1.1, H1, W2) are different things.
- **Evidence**: `2026-12-20_site-survey.md`; a clean Sphinx build of `a37b8d1`; a headless page-weight pass at phone size.
- **Rules**: `checkpointed-planning` skill and the "How to build a checkpointed roadmap" guide Michael supplied on 20 Dec 2026.

## Progress log

- **Now:** #6 done (43269b2, PR #5); #1 done (deea2c4).
- **Next:** #7 when Michael can do the DNS switch; #2 after #6.
- **Updated:** 20 Dec, 09:52

## Sequence notes

One row is one chat (one stage per session, C6). Build rows run in order (C1). The owner changes the order, not a session (Maintenance).

**Why this order**
- #10 before #5 (Michael, 23 Dec, 19:35): nothing blocks it, while #5 waits on the bee photos.
- #9 right after #3 (Michael, 20 Dec, 11:35): the new homepage and About text needs no photos, and #4's link previews then quote the new title and intro.
- #8 right after #7 (Michael, 20 Dec, 10:20): the Age of Agents page goes up soonest, and #2-#4 then cover its screenshot and links.
- #6-#7 right after #1 (Michael, 20 Dec): moving to GitHub Pages stops the Read the Docs fee soonest and fixes the final address that #4's link previews use.
- #1 first: it fixes the one visible break (the Peer Review table), and its pull-request build check then guards every later row.
- #2-#3 before #4: both rewrite the carousel markup in `Projects/projects.rst` and `Publications/publications.rst`; alt text lands once, on the final files.
- #5 last: it waits on files and wording only Michael can supply. It shares no build-critical file with #2-#4 except `Projects/projects.rst`, `AboutMe.rst` and `index.rst` (see Conflict map).

**If the owner chooses differently**
- #5 can run right after #1 if the content matters more than speed; then #2 resizes the new bee photos too.
- #4 can run before #2; #2 must then keep every `alt` it finds when it rewrites `<img>` tags.

## Plans

| P | Plan | State | Left | Owner waits | Sequence rows |
| --- | --- | --- | --- | --- | --- |
| P01 | [2026-12-20_P01_site-health.md](2026-12-20_P01_site-health.md) | approved | 1 stage | nothing (H1-H3 answered) | #1 |
| P02 | [2026-12-20_P02_page-weight.md](2026-12-20_P02_page-weight.md) | approved | none (both stages done) | nothing (W1-W4 answered) | #2, #3 |
| P03 | [2026-12-20_P03_access-and-sharing.md](2026-12-20_P03_access-and-sharing.md) | approved | none (Stage 1 done) | nothing (A1-A3 answered) | #4 |
| P04 | [2026-12-20_P04_content-refresh.md](2026-12-20_P04_content-refresh.md) | approved | 2 stages | Stage 2: hello@ test at his look; Stage 1: two bee photos | #9, #5 |
| P05 | [2026-12-20_P05_github-pages.md](2026-12-20_P05_github-pages.md) | done | 0 stages | nothing | #6, #7 |
| P06 | [2026-12-20_P06_age-of-agents.md](2026-12-20_P06_age-of-agents.md) | approved | 1 stage | nothing (A1-A4 answered); its wording at the owner's look | #8 |
| P07 | [2026-12-23_P07_one-page-town.md](2026-12-23_P07_one-page-town.md) | approved | 1 stage | nothing (B1-B3 answered); its look and wording at step 1.5 | #10 |

## Conventions (shared by every plan; they override plan-specific concurrency text)

- **C1 When a row may run.** A row is runnable when (1) the roadmap and its plan are approved, (2) every row in its Needs is `done`, (3) no other chat is building in this repo, and (4) every earlier build row is `done`, `parked` or `dropped`. Every launch prompt opens with "stop if ROADMAP C1 says this row is not runnable".
- **C2 Preflight.** The first step of every stage: `git status --short` is clean, `python3 tools/build_check.py` passes (before row #1 lands: `sphinx-build -b html -E . _build/html` succeeds; record the error and warning counts), and HEAD is recorded as the stage's baseline.
- **C3 Commits by path, and the State commit.** Stage files by name only (`git add -- <paths>`); never `git add -A`, `git add .`, `git commit -a` or `git stash`. At the stage stop, after the review, the chat sets its own row's State to `done (<stop commit>)` in a separate commit that holds only `.claude/plans/ROADMAP.md`.
- **C4 Single-use resources.** The local preview server port, the headless browser runs, and any connection to Michael's computer are used by one chat at a time. A chat stops any server it started.
- **C5 Owner edits.** Michael may fill in any plan's choices at any time. The owning chat commits them first, after preflight.
- **C6 Routing and launches.** One stage per chat. Every launch block names the model and effort. Every subagent is launched with its model named.
- **C7 No cross-plan edits.** A finding about a file another plan owns is passed to that plan, which handles it in its own next planning step.
- **C8 Plan layout and names.** (a) The roadmap and every plan carry `<!-- plan-layout: card v1 -->` on line 2 (a plan filed before the switch keeps its old layout until its own session converts it with `plan_layout.py convert`) and read, from the top: the Card (one bullet per field, each line at most 400 bytes; a plan: Goal, Status, Now, Next, Left, Updated, Roadmap; the roadmap: Goal, Status, Now, Next, Owner waits, Updated), a plan's `## Goal` section if it has one, the open rows, the next launch block (plans only), then the line `## Reference (below this line: agents read only the section of the step they are on)`, then the folded Done block (same table header as the open rows), then everything else. The part above the Reference line is at most 16,000 bytes. (b) A session reads that part, the Conventions it needs and the one Reference section its step cites, never a whole plan. (c) After each `plan_timing.py --close`, `plan_layout.py tidy <file>` moves finished rows to the Done block (it reports a stale Card instead of failing), the session updates the Card, and `plan_layout.py check <file>` must pass before the commit; in the roadmap a finished row not yet tidied is only reported (`pending tidy`). (d) At a stage stop, after the review's close and the harvest, `plan_layout.py history` moves finished stages (the finished rows above the last done review gate, a `gate:` row whose Route says `stage mode`; their `### Step <id>` sections; launch blocks and other sections named with `--move-lines`) verbatim to `.claude/history/<stem>__history.md`; the roadmap keeps its last 5 finished Sequence rows. A row moved to history can no longer take a `--set-result`, so a review sets Results before the move. Above 80,000 bytes the roadmap's stop message says so and proposes what to move, with the owner's yes; the row does not stop. (e) A new plan is named `.claude/plans/<yyyy-mm-dd>_P<NN>_<slug>.md`, NN the next number in the Plans table, and named in chats by its number and name ("P03 api-migration"), a row by its number and label; `.claude/plans/renames.csv` maps old file names to current ones. (f) `.claude/plans/OVERVIEW.md`, the owner's page, is generated by `plan_layout.py overview` and never edited by hand; every stage stop regenerates it and commits it with the roadmap. `plan_layout.py` is `~/.claude/skills/checkpointed-planning/scripts/plan_layout/plan_layout.py`, run as `python3 -I`.
- **C9 Protected data: none (checked 20 Dec).** The repo is a public website, so GitHub is fine. The site's own rules stay: never hand-edit between the `OPENALEX:START` and `OPENALEX:END` markers in `Publications/publications.rst` (the weekly bot owns it; change `scripts/sync_openalex_publications.py` instead). Never edit `Archive/` or `_build/` except where a plan's approved choice moves a page into `Archive/`. Never commit `_build/`, `.venv`, `.env`, `private/` or secrets. `AGENTS.md`'s palette, fonts and theme change only on an owner's card.
- **C10 Plans page.** Michael reads the roadmap and open plans as the artifact "michaelsieler.com: roadmap and open plans" (https://claude.ai/artifact/ArXs5E2KpLUveDhXXbNkNJ, slug `4fccb67e-9f00-4281-b925-fd32ee150d87`, also in `tools/plans_page.json` and project memory). `python3 tools/publish_plans.py` writes `out/plans/index.html` (ignored); the session publishes it as a new version of that same artifact, never a second one (roadmap-setup skill, `references/plans-page.md`, "Republish"). Republish at every stage start (after the C11 marker), every stage stop (after the State commit) and after a plan's approval. Publishing failed: say so in the message; the repo files stay the source of truth. `OVERVIEW.md` (C8f) is regenerated at every stop either way.
- **C11 The running marker and the done row.**
  - (a) A chat's first action on a row, before preflight: set the row's State to `in progress`, set the roadmap Card's Now to cite it (`#N (label)`) and its Updated line, run `plan_layout.py check` on the roadmap (it fails a running row the Card does not cite), and commit `.claude/plans/ROADMAP.md` alone as the first commit of the stage's branch (no separate pull request). Then republish the page (C10) from that branch.
  - (b) A row is set `done` only when `python3 -I tools/check_stage_done.py PLAN K` (the plan file, the stage number) prints `STAGE K DONE`: every step row of the stage, its `gate: Stage K review` row and any `wait:` row naming the stage is `done` or `dropped`. Run it after the review's close and before `plan_layout.py history`.
- **C12 Merge policy.** (a) Merge commits, so each step commit reaches `master` and `git bisect` works there. Since 20 Dec 09:38 (Michael: "yeah go for it"), a row's thread merges its own pull request once the build check and the stage review pass, and the coordinator launches the next runnable row on its own. A stage that waits for Michael's look or his hands (design calls, photos, DNS) merges only after he answers. Every merge to `master` goes live at once. Build rows work on a branch and a pull request; this overrides `AGENTS.md`'s old "push to master" for roadmap rows.

## Conflict map

| File or resource | Rows that write it | Kept safe by |
| --- | --- | --- |
| `conf.py` | #1, #3, #4, #5 | order; each row edits a different setting (#1 Swiper pin and excludes, #3 excludes, #4 extensions, #5 banner) |
| `Projects/projects.rst` | #2, #3, #4, #5 | order; #4 adds alt to the final markup |
| `Publications/publications.rst` | #1 (regenerated block), #2 and #4 (Swiper markup only) | C8; the OpenAlex block is only ever changed by the script |
| `AGENTS.md` | #1, #3, #4, #5 | each row edits only its own section |
| `Media/images/`, `AboutMe.rst`, `index.rst` | #2, #9, #5 | order; #5 follows #2's web-size rules; #9 rewrites only the intro and three About answers, #5 only Latest and photos |
| `.github/workflows/deploy.yml`, `index.rst`, `Projects/projects.rst` | #6 and #8; #2-#5 and #8 | order; #8 runs right after #7, and #2-#5 write on top of its lines |
| `index.rst`, `Projects/projects.rst`, `conf.py`, `AGENTS.md` | #5 and #10 | order; #10 edits only the Age of Agents lines and adds one script line |

## Owner decisions, by round

**Round 1 (with the approval)**

| Plan | Item | Recommended |
| --- | --- | --- |
| roadmap | **Approve** this roadmap and its order #1-#5 | — |
| P01 | H1 Archive pages, H2 check strictness, H3 link check | H1 (a), H2 (a), H3 (a) |
| P02 | W1 budget, W2 enlarge originals, W3 unused media, W4 poster video | all (a) |
| P03 | A1 link colors, A2 preview image, A3 sitemap | all (a) |
| P04 | C1 Services, C2 Career, C3 resume and CV, C4 Latest, C5 address | C1 (c), C2 (a), C3 (a), C4 (a), C5 (b) |

## Outside the program

- Read the Docs settings (pull-request previews, single-version URL, redirects for retired pages) are changed by Michael in the Read the Docs dashboard; plans note where they help.
- Ideas not yet planned, for Michael to promote to a plan or drop: a short "Research" overview page for the bee work; a talks list fed from a data file; a dark-mode check of the custom CSS.

## Finished plans

| P | Plan in `archive/` | Closed | Evidence |
| --- | --- | --- | --- |

## Maintenance

1. A session edits only its own plan file, the files its step names, and its own Sequence row's State cell, through the C3 State commit.
2. Moving, adding or dropping rows is Michael's decision, recorded as one dated Changelog line.
3. Closing a plan: Status `closed <date>`; grep for inbound links; `git mv` the file into `archive/`; move its line from Plans to Finished plans.

## Changelog

- 23 Dec, 19:35: P07 approved by Michael (card "Approve, build it next"): row #10 runs before #5. B1 opens in the page when pressed, B2 a carousel of four real places in the CV town (his words, 19:20), B3 this order.
- 23 Dec, 05:12: P07 one-page Age of Agents (Michael, 23 Dec: "I don't think the description and the demo should be separate parts of the website") drafted and audited; proposed as row #10, listed last until Michael places it. Recommended before #5, which waits on photos. Planning only.
- 20 Dec, 12:40: row #7 done. Michael cancelled Read the Docs the same day instead of a week later (G3 changed on his call, 12:23).
- 20 Dec, 11:35: fourth exception to C1 on Michael's word ("can we move forward with the other plans/tasks", 10:40, relayed after #3 merged): row #4 runs (before #9, which waits on Michael's Flappy Poop address and email forward) while #7 stays open only for the Read the Docs cancellation. #4 edits only its own lines; its Writes now include `Projects/projects.rst` demo-clip pause control (handed over by #3) and `.github/workflows/` (runs the new check); it also fixes the icon script path every page loads (pre-existing bug).
- 20 Dec, 11:35: P04 Stage 2 approved by Michael (card "Approve, right after videos"): row #9 runs right after #3, before #4. D1 homepage tab only ("Michael Sieler: microbiome scientist"), D2 keep Welcome!, D3 link Flappy Poop and add it to Projects, D4 hello@ address on his domain (his personal email never on the site).
- 20 Dec, 11:30: P04 Stage 2 (homepage intro, tab title, About Me answers, from Michael's 20 Dec draft) drafted as proposed row #9, listed after #3 until Michael places it on the approval card. Folded into P04 rather than a new plan: same goal and pages. Planning only.
- 20 Dec, 11:10: third exception to C1 on Michael's word ("can we move forward with the other plans/tasks", 10:40, relayed after #2 merged): row #3 runs while #7 stays open only for Michael's last look at the live site and the Read the Docs cancellation. #3 edits only its own lines; its Writes now include `Media/presentations/` and `Publications/Presentations/OPHA_Poster2024.rst` (P02 step 2.2 covers the OPHA poster page), and `_static/css/custom.css` for one new class (`.media-demo`, the demo clips).
- 20 Dec, 10:57: second exception to C1 on Michael's word ("can we move forward with the other plans/tasks", 10:40, relayed after #8 merged): row #2 runs while #7 stays open only for GitHub's HTTPS certificate and the Read the Docs cancellation. #2 edits only its own lines.
- 20 Dec, 10:42: one-time exception to C1 on Michael's word ("can we move forward with the other plans/tasks", 10:40): row #8 runs while #7 stays open only for GitHub's HTTPS certificate and the Read the Docs cancellation. #7's thread may still edit its own row and P05; #8 edits only its own lines.
- 20 Dec, 10:20: P06 approved by Michael (card "Approve, right after the GitHub switch"): row #8 runs right after #7 and before #2. A1 Latest line, A2 Software section at the top of Projects, A3 under Projects in the menu, A4 build now with demo coming soon.
- 20 Dec, 10:10: P06 Age of Agents (from Michael's heads-up about his game's demo) drafted as proposed row #8, needing #7; listed last until Michael places it on the approval card. Planning only.
- 20 Dec, 09:51: conventions aligned with the 20 Dec checkpointed-planning and roadmap-setup skills on Michael's yes ("yes all"): C8 plan layout added, protected content moved to C9 (none to protect), C9 split into C10 plans page and C12 merge policy (merge commits, threads merge), C11 running marker and done-row check added (`tools/check_stage_done.py`), old C10 (side-by-side steps, fewer checks per step) dropped; launch blocks for #2, #4, #5, #7 rewritten.
- 20 Dec, 09:38: C9 changed on Michael's word ("yeah go for it"): threads merge their own PRs after checks and review; rows auto-launch.
- 20 Dec, 09:36: P05 (GitHub Pages, from Michael's 09:23 ask to stop paying for Read the Docs) approved by Michael (card "Approve, right after #1"): G1 www.michaelsieler.com main, G2 forward every old address, G3 cancel a week after the switch. Rows #6-#7 added after #1; #2 now needs #6. P04 step 1.7 dropped (P05 does it).
- 20 Dec, 09:23: P03 approved (A1 (a), A2 (b) logo only, A3 (a)) and P04 approved (C1 (c), C2 (a), C3 (b) keep PDFs, C4 (a), C5 shorten) by Michael (cards).
- 20 Dec, 08:59: P02 approved by Michael (card): W1 (b) 5 MB / 15 MB, W2 (a), W3 (a), W4 (a).
- 20 Dec, 08:53: P01 approved by Michael (card), H1 (a), H2 (a), H3 link check on every change (report only) and every two weeks; row #1 runnable.
- 20 Dec, 08:43: roadmap and order #1-#5 approved by Michael (card "Approve as drafted"); rows now `todo`, each still needs its plan approved (C1).
- 20 Dec, 08:30: created as a draft from the site survey, with plans P01-P04 and rows #1-#5 proposed.
