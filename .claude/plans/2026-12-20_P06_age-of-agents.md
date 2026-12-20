# Plan P06: An Age of Agents page, with the game's demo served from the site
<!-- plan-layout: card v1 -->

- **Goal:** `www.michaelsieler.com/AgeOfAgents/` is a normal site page that says what Age of Agents is, shows a screenshot and opens the read-only demo at `/AgeOfAgents/demo/`; the demo is copied in from the game's public demo repo at every deploy (a failed copy never stops the site from publishing), the game can start a redeploy, and the homepage, menu and Projects page all lead to it.
- **Status:** approved 20 Dec, 10:20 (Michael, card "Approve, right after the GitHub switch")
- **Now:** Stage 1 done (PR #9); Michael said yes to the wording 20 Dec 10:47
- **Next:** follow-up light-mode job once the game publishes its demo repo: swap "coming soon" for the "Open the demo" link and a web-size screenshot (`Media/images/AgeOfAgents__demo.png`)
- **Left:** nothing in the plan; the follow-up light-mode job above
- **Updated:** 20 Dec, 11:06, Stage 1 done
- **Roadmap:** #8 (Age of Agents Stage 1), right after #7 (P05 Stage 2), before #2

## Progress (resume here)

| Step | Status | Route | Needs | Kind | Base | Est. | Started | Finished | Active | Cost | Result | Commit | Verify | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1.1 Demo copy tool | done | T2 opus·high | #7 done | code | 45 min | | 20 Dec 10:42 | 20 Dec 10:44 | | | clean | ad7a6b0 | real repo: skipped (absent), exit 0, site unchanged; --strict exit 1; `../` tarball refused; links left out; sample demo lands | D1: no demo repo yet (only the private game repo exists) |
| 1.2 Deploy copies the demo in; lowercase address forwards | done | T2 opus·high | 1.1 | code | 30 min | | 20 Dec 10:44 | 20 Dec 10:45 | | | deviation | 9e678d0 | YAML parses; REDIRECTS 17/17 before and after the copy step | forward written by fetch_demo.py after the build, not `_extra/ageofagents/` (a Mac's disk ignores case and would overwrite the page); make_redirects.py skips demo and forward (67032bb) |
| 1.3 Overview page with screenshot (draft wording) | done | T2 opus·high | 1.2 | doc | 40 min | | 20 Dec 10:45 | 20 Dec 10:48 | | | clean | f9dd796 | build check 0/0 | A4 (b): coming soon, no screenshot; wording from the game's README and website-demo plan; game repo is private, not linked |
| 1.4 Ways in: homepage Latest, menu, Projects | done | T1 sonnet·medium | 1.3 | doc | 25 min | | 20 Dec 10:48 | 20 Dec 10:52 | | | fixed | 67032bb, cbb638f | build check 0/0; links open /AgeOfAgents/ in the built site; screenshots | subheading underline lost in the first commit, fixed after the preview shots |
| wait: owner's look and wording yes | done | | 1.4 | | | | 20 Dec 10:45 | 20 Dec 10:47 | | | yes | | card "Yes, publish as shown" and "looks good" | preview shots in project files age-of-agents-preview/ |
| 1.5 Documentation | done | T1 doc-sync (sonnet·medium) | 1.4 | doc | 15 min | | 20 Dec 10:53 | 20 Dec 10:55 | | | clean | a33280c | notes match deploy.yml and the page | done before the owner's look; independent of wording |
| gate: Stage 1 review | done | independent reviewer (fable·high), stage mode | 1.5 | gate | 15 min | | 20 Dec 10:56 | 20 Dec 11:05 | | | PASS, 4 should-fix | 5fce0aa | build check 0/0; 24 crafted tarballs, nothing written outside the demo folder | fixed: crash paths now skip, step fallback line, 5-min limit, pax sha, screenshot cap; follow-up below; Tools list placement left as approved |

### Next launch

**#8 (P06 Age of Agents Stage 1)**
New chat, `/model opus`, `/effort high`
> Read CLAUDE.md, AGENTS.md and .claude/plans/ROADMAP.md first; stop if ROADMAP C1 says row #8 is not runnable. First mark row #8 running as ROADMAP C11(a) says and republish the plans page (C10). Resume plan P06 age-of-agents at .claude/plans/2026-12-20_P06_age-of-agents.md, Stage 1 only. Read the plan's top block, then only the Reference section of the step you are on. Check whether the demo repo named in D1 exists and has a built demo; per A4 (b), if it does not, go on: test 1.1 with a local sample tarball and write the page with "demo coming soon" and no screenshot. Run preflight (C2), follow the Routes and the ROADMAP Conventions, and keep the Card and the Progress table current. Close each step with plan_timing.py --close where it exists (else the skill's fallback), then plan_layout.py tidy and check, and commit by path. Show Michael the page on the pull request's built preview and get his yes on the wording before merging (C12). Run the stage review and close its gate: row the same way; python3 -I tools/check_stage_done.py .claude/plans/2026-12-20_P06_age-of-agents.md 1 must print STAGE 1 DONE (C11(b)). Move the finished stage with plan_layout.py history, make the State commit for row #8 (C3), merge as C12 says and republish the plans page. Stop with `BUILD CHECK: 0 errors, 0 warnings (budget 0)` and a live `curl -sI https://www.michaelsieler.com/AgeOfAgents/` returning 200 (and `/AgeOfAgents/demo/` too if the demo exists), opening the stop message with its plain Done / Needs you / Next lines and ending with the next row's launch block.

## Choices for the owner (cards, one at a time)

- **A1 How the homepage shows it.** **Answer (20 Dec, 10:15): (a), one line in Latest like the others.** (a, recommended) One more line in the Latest list, written like the others ("Dec 2026 — Project. 🎮 Age of Agents: ..."), linking to the page. Pro: matches the list as it is. Con: it scrolls away as newer items are added. (b) A small boxed card with the screenshot under Latest. Pro: it stands out. Con: a new look on the homepage, and it needs new styling.
- **A2 Where it goes on the Projects page.** **Answer (20 Dec, 10:16, Michael in words): a new "Software" section at the very top of the page, above Research-related.** (a, recommended) A new entry at the top of "Creative", in the same shape as GutMichaelBiome and Virtual Fish (screenshot, two or three lines, "Tools used:" list, link). Pro: same pattern as the other entries. Con: a reader looking for research tools may miss it. (b) A new section "Software" above "Creative". Pro: easy to spot. Con: one entry under its own heading looks thin.
- **A3 Where it sits in the side menu.** **Answer (20 Dec, 10:16): (b), a sub-item under Projects** (a hidden toctree in `Projects/projects.rst` naming `../AgeOfAgents/index`). (a, recommended) Last in the main menu, after Projects. Pro: the four main pages keep their place. Con: least prominent. (b) Right after Projects as a sub-item of it. Con: Projects has no sub-pages today, so the menu gains a new pattern.
- **A4 If the game's demo is not ready when this row comes up.** **Answer (20 Dec, 10:16): (b), build the page now with "demo coming soon".** The copy tool and deploy step still go in; they warn until the demo repo exists, then the next deploy copies the demo in. A small follow-up job (light mode) then swaps the note for the link and the screenshot. (a, recommended) The row waits until the demo repo has its first build. Pro: the page never shows a dead "Open the demo" link. Con: the site work waits on the game. (b) Build the page now with "demo coming soon" and add the link later. Con: a second small job later, and a page with nothing to open.
- **Placement (approval card).** **Answer (20 Dec, 10:20): (a), right after #7, before #2.** With A4 (b) the row no longer waits on the game, so nothing blocks it. (a, recommended) Right after #7, before #2: the page goes up soonest, and the speed and access rows that follow (#2-#4) then cover its screenshot and links too. Con: #2 starts about an hour later. (b) After #4, before #5. (c) Last, after #5: under ROADMAP C1 it would then also wait for #5's bee photos.
- **Not cards (already decided in Michael's heads-up, 20 Dec):** the page address `/AgeOfAgents/`, the demo at `/AgeOfAgents/demo/`, the game never commits to this repo, a failed copy only warns, Michael writes or approves the wording (step 1.3 drafts it; the merge waits for his yes), and the lowercase `/ageofagents/` forward (item 4, cheap, planned as yes).

## Reference (below this line: agents read only the section of the step they are on)

<details>
<summary>Done: 2 here, 0 in history (click to open)</summary>

| Step | Status | Route | Needs | Kind | Base | Est. | Started | Finished | Active | Cost | Result | Commit | Verify | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| wait: owner answers A1-A4 and approves row #8 | done | | | | | | 20 Dec 10:10 | 20 Dec 10:20 | | | A1 (a), A2 Software at top, A3 (b), A4 (b), right after #7 | | cards | |
| wait: the game publishes its demo repo (name confirmed, first build in it) | dropped | | row #8 approved | | | | | | | | | | | A4 (b): not waited for; the row checks D1 and goes on either way |

</details>

## Plan facts

- **Created**: 2026-12-20
- **Source**: Michael, 20 Dec 2026, a heads-up from his Age of Agents game project: "Please plan the site's part as a row that runs after P05 Stage 2 (GitHub Pages live at www.michaelsieler.com)". Items 1-4 of that note are this plan's scope.
- **Done when**: (1) `https://www.michaelsieler.com/AgeOfAgents/` returns 200 and follows the AGENTS.md page template, with a screenshot (with `:alt:`) and an "Open the demo" link; (2) once the demo repo exists, `https://www.michaelsieler.com/AgeOfAgents/demo/` returns 200 and opens the demo (A4 (b): until then the page says coming soon); (3) a deploy where the demo repo can't be reached still publishes the site, with a warning in the run summary; (4) a manual "Run workflow" of **Deploy to GitHub Pages** on `master` refreshes the demo; (5) the homepage, the side menu and the Projects page link to `/AgeOfAgents/`; (6) `/ageofagents/` forwards to `/AgeOfAgents/`; (7) Michael has said yes to the wording and the look.
- **Baseline commit**: the commit that closes the row before #8
- **Whole-suite verification**: `python3 tools/build_check.py` and `python3 tools/redirect_check.py` (from P01 and P05)
- **Estimates**: manual, no ledger
- **Writes**: `tools/fetch_demo.py` (new, also writes the `/ageofagents/` forward), `.github/workflows/deploy.yml`, `tools/make_redirects.py` (skips the demo), `AgeOfAgents/index.rst` (new), `Media/images/AgeOfAgents__demo.png` (later, by the follow-up job), `index.rst` (Latest line), `Projects/projects.rst` (Software section, menu toctree), `AGENTS.md`, `README.md`
- **Open item D1, the demo repo's name** (to confirm, not a design call): the heads-up says "likely `sielerjm/AgeOfAgents-demo`". It is set in one place (`DEMO_REPO` in `deploy.yml`), so a different name is a one-line change. The row's first step checks it exists, is public and holds a built demo (`index.html` at its root, plus the screenshot file the game names).

## Audit (20 Dec, of master `0de3606`)

- **The redeploy trigger already exists.** `deploy.yml` (P05 step 1.1) has `workflow_dispatch`, and the deploy job runs for any non-pull-request run on `master`. Nothing to add for item 2a on this side. The game needs a token that may start workflows in this repo (a fine-grained token with Actions: read and write on `sielerjm/michaelsieler`, kept as a secret in the game repo); that is set up in the game project, not here.
- **Order inside the deploy matters.** `tools/make_redirects.py` writes an `/en/latest/` stub for every `*.html` it finds, and `redirect_check.py` counts them. The demo copy must run after both, or every demo file gets a stub and the counts change. The copy goes after "Forward every old /en/latest/ address" and before "Upload".
- **Pages serves the copied files as they are.** `_extra/.nojekyll` is in place, so demo files whose names start with `_` are served. Paths are case-sensitive, hence item 4's `/ageofagents/` forward as a static page in `_extra/`.
- **Size.** The built site is about 212 MB of Pages' 1 GB (P05 facts); P02 shrinks it. The copy tool caps the demo (100 MB proposed) and warns instead of copying above it.
- **The screenshot must exist at build time.** Sphinx needs the image when it builds the page, but the demo repo refreshes it on every demo build. So a web-size copy is committed once as `Media/images/AgeOfAgents__demo.png`, and the copy tool overwrites the built copy in `_build/html/_images/` with the demo repo's current one when it can. If the copy fails, the committed one shows.
- **The "Open the demo" link** points at `demo/` relative to the page, which Sphinx does not build. Sphinx's link check treats it as a local link; step 1.3 checks the build and the link report stay clean and, if not, uses `:ref:`-free raw HTML or adds a `linkcheck_ignore` line.
- **Template.** `AgeOfAgents/index.rst` needs a site-unique label; the AGENTS.md rule would give `index-top`, which is too generic, so it uses `ageofagents-top`.
- **Menu.** The side menu is the hidden toctree in `index.rst` (AboutMe, Experience, Publications, Projects). Adding `AgeOfAgents/index` there puts it in the menu (A3).
- **No `sphinx-design`** in `requirements.txt`, so a boxed homepage card (A1 (b)) would be a few lines of CSS in `custom.css`, in the existing palette.
- **What the demo reads from this site** (the heads-up): public `.rst` pages and `.claude/plans/ROADMAP.md`, row titles and states only. Nothing here changes for that; keeping the Sequence table's columns as they are keeps the demo's reader working.

## Documents to update in the final step

- `AGENTS.md`: Age of Agents page notes (the demo folder comes from the game at deploy time and is never edited here; the screenshot rule), and the deploy order. `README.md`: one line on the demo copy and how the game starts a redeploy.

## Risks and notes

- **Row #7 must be done first** (C1 order); this plan edits `deploy.yml` only in step 1.2.
- **Conflict map additions:** `index.rst` (#2, #5, #8), `Projects/projects.rst` (#2-#5, #8), `.github/workflows/deploy.yml` (#6, #8), `AGENTS.md` (#1, #3-#5, #8). Order keeps them safe; #8 runs before #2-#5, so they write on top of its Latest line, Software section and screenshot.
- **A bad demo build goes live with the next deploy.** The site cannot check the game's output beyond "it unpacks, has `index.html`, is under the size cap"; the game owns its demo's quality.
- **Untrusted archive.** The copy tool unpacks only regular files, refuses links and any path that leaves `AgeOfAgents/demo/`, and never runs anything from the demo.
- **Weekly OpenAlex redeploys** also copy the latest demo, which is wanted.

## Steps

### Step 1.1 — Demo copy tool

- **Change**: `tools/fetch_demo.py --repo OWNER/NAME [--site _build/html] [--strict]`, standard library only: download the repo's default-branch tarball from `codeload.github.com` (public, no token), unpack regular files only into `_build/html/AgeOfAgents/demo/` (no `.git*`, no links, no path outside the folder, total under the cap), require `index.html` at the demo root, and overwrite `_build/html/_images/AgeOfAgents__demo.png` with the repo's screenshot when present. Any failure prints `DEMO: skipped (<reason>)` and exits 0; `--strict` exits 1 (for local tests). Success prints `DEMO: n files, x MB from OWNER/NAME@<sha>`.
- **Verify**: against the real repo, files land and `index.html` opens in a local server; with a made-up repo name, it prints `DEMO: skipped`, exits 0, and the rest of `_build/html` is unchanged; a crafted tarball with a `../` path and a link is refused.
- **Commit**: `tools(step 1.1): copy the Age of Agents demo into the built site`

### Step 1.2 — Deploy copies the demo in; lowercase forward

- **Change**: in `deploy.yml`, an env `DEMO_REPO` (D1) and a step "Copy in the Age of Agents demo" after the redirect step, `continue-on-error: true`, whose output goes into the run summary. `_extra/ageofagents/index.html`: a forwarding page to `/AgeOfAgents/` in the same shape as `make_redirects.py`'s stubs.
- **Verify**: YAML parses; on the pull request the build job runs the copy and its summary shows the `DEMO:` line; `redirect_check.py` count is unchanged by the demo.
- **Commit**: `ci(step 1.2): copy the demo in at deploy and forward /ageofagents/`

### Step 1.3 — Overview page

- **Change**: `AgeOfAgents/index.rst` in the AGENTS.md template (label `ageofagents-top`): what the game is (a game that shows agent work as a town), what the demo shows (this site's pages and its roadmap, read-only), the screenshot, and an "Open the demo" link to `demo/`. Wording drafted from the heads-up for Michael to edit or approve. Screenshot committed at web size (P02's limits) if the demo exists; otherwise (A4 (b)) the page says the demo is coming soon, with no link to `demo/` and no screenshot.
- **Verify**: `python3 tools/build_check.py` prints 0 errors, 0 warnings; the link report shows no new broken link.
- **Commit**: `content(step 1.3): add the Age of Agents page`

### Step 1.4 — Ways in

- **Change**: A1, one dated line in the homepage Latest list; A2, a new `Software` section (`-` underline) at the top of `Projects/projects.rst` with an Age of Agents entry (screenshot if the demo exists, two or three lines, "Tools used:" list, link); A3, a hidden toctree in `Projects/projects.rst` with `../AgeOfAgents/index`, so the menu shows it under Projects. Each links to the page.
- **Verify**: build check 0/0; the three links open `/AgeOfAgents/` in the built site.
- **Commit**: `content(step 1.4): link the Age of Agents page from home, menu and Projects`

### Step 1.5 — Documentation

- **Change**: `AGENTS.md` and `README.md` as listed above.
- **Verify**: the notes match the workflow and the page.
- **Commit**: `docs(step 1.5): note the Age of Agents page and demo copy`

## Launch prompts

(see Next launch above)

## Completion summary

Stage 1 done 20 Dec (PR #9). The page, homepage line, Projects entry and menu item are live; the demo copy step skips with a warning until `sielerjm/AgeOfAgents-demo` exists. **Follow-up (light mode, no row):** when the demo repo has its first build, link `demo/` from the page and Projects, add the screenshot, and check `/AgeOfAgents/demo/` returns 200.

## Progress log

- 20 Dec, 11:06: Michael said yes (card); stage review PASS, should-fix items fixed (5fce0aa); Stage 1 done.
- 20 Dec, 10:55: 1.1-1.5 built (PR #9), preview sent; row started 10:42 under a one-time C1 exception (Michael, 10:40).
- 20 Dec, 10:20: approved, placed right after #7.
- 20 Dec, 10:17: A1 (a) Latest line, A2 Software section at the top of Projects (in words), A3 (b) under Projects in the menu, A4 (b) build now with demo coming soon.
- 20 Dec, 10:10: drafted (planning only, nothing built), from Michael's heads-up; proposed as row #8.
