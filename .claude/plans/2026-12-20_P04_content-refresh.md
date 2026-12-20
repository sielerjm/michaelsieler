# Plan P04: Content refresh for the Geneva years
<!-- plan-layout: card v1 -->

- **Goal:** Every page reads as current for a Geneva postdoc: Services and Career pages kept, rewritten or retired by Michael's choice, an up-to-date resume and CV, the new bee photos in place, and the homepage Latest list showing the newest work.
- **Status:** approved 20 Dec, 09:23 (Michael, card)
- **Now:** not started
- **Next:** row #5 after #4; needs the two bee photos from Michael
- **Left:** 6 of 6 steps, about 3 h of work plus Michael's writing (manual estimate)
- **Updated:** 20 Dec, 09:23, C1-C5 answered and plan approved (ROADMAP Plans row to update after #1's State commit)
- **Roadmap:** #5 (Content refresh Stage 1); step 1.7 dropped 20 Dec 09:36 because P05 (GitHub Pages) shortens the addresses

## Progress (resume here)

| Step | Status | Route | Needs | Kind | Base | Est. | Started | Finished | Active | Cost | Result | Commit | Verify | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| wait: owner supplies the two bee photos | waiting | | | | | | | | | | | | | files the repo does not have |
| 1.1 Services and Career pages per C1-C2 | todo | T2 opus·high | approval | doc | 45 min | | | | | | | | | owner reviews wording |
| 1.3 Bee photos on About Me and Projects | todo | T2 opus·high | files | doc | 30 min | | | | | | | | | P02 web-size rules apply |
| 1.4 Homepage Latest and banner | todo | T1 sonnet·medium | 1.1 | doc | 20 min | | | | | | | | | C4, C5 |
| 1.5 Owner's look | todo | T1 sonnet·medium | 1.1-1.4 | check/real | 15 min | | | | | | | | | |
| 1.6 Documentation | todo | T1 doc-sync (sonnet·medium) | 1.5 | doc | 15 min | | | | | | | | | |
| gate: Stage 1 review | todo | independent reviewer (fable·high), stage mode | 1.6 | gate | 15 min | | | | | | | | | |

### Next launch

**#5 (P04 Content refresh Stage 1)**
New chat, `/model opus`, `/effort high`
> Read CLAUDE.md, AGENTS.md and .claude/plans/ROADMAP.md first; stop if ROADMAP C1 says row #5 is not runnable. First mark row #5 running as ROADMAP C11(a) says and republish the plans page (C10). Resume plan P04 content-refresh at .claude/plans/2026-12-20_P04_content-refresh.md, Stage 1 only (1.1-1.7, gate: Stage 1 review). Read the plan's top block, then only the Reference section of the step you are on. Run preflight (C2), follow the Routes and the ROADMAP Conventions, and keep the Card and the Progress table current. Close each step with plan_timing.py --close where it exists (else the skill's fallback), then plan_layout.py tidy and check, and commit by path. Run the stage review and close its gate: row the same way; python3 -I tools/check_stage_done.py .claude/plans/2026-12-20_P04_content-refresh.md 1 must print STAGE 1 DONE (C11(b)). Move the finished stage with plan_layout.py history, make the State commit for row #5 (C3), merge as C12 says and republish the plans page. Stop with a clean build check and Michael's verdict on each changed page, opening the stop message with its plain Done / Needs you / Next lines and ending with the next row's launch block.

## Choices for the owner (cards, one at a time)

- **C1 Services pages (services, consulting, tutoring, tutoring form).** **Answer (20 Dec, 09:16): (c), retire them to `Archive/` (offline, since P01 H1 keeps Archive out of the build).** (a) Keep them, rewritten for Geneva (rates, languages, availability). (b) Keep only "Services" as a short portfolio of figure design and analysis, drop tutoring and consulting. (c, recommended) Retire them to `Archive/` for now: they are not in the nav, and a postdoc contract may limit paid side work, which only you can check.
- **C2 Career pages (postdoc, internship).** **Answer (20 Dec, 09:18): (a), retire both to `Archive/`.** (a, recommended) Retire both: they were job-search pages and the Experience page now covers the same ground. (b) Rewrite "postdoc" as a research statement page in the nav. (c) Leave as they are.
- **C3 Resume and CV.** **Answer (20 Dec, 09:20): (b), keep the current ones; step 1.2 dropped.** (a, recommended) You drop the newest PDFs into the project folder and the session swaps them in under the same file names, so every download link keeps working. (b) Keep the current ones.
- **C4 Homepage Latest.** **Answer (20 Dec, 09:21): (a), by hand, four newest items.** (a, recommended) Keep the four newest items, with the bumblebee fecal-proxy paper added when it appears. (b) Generate Latest from the OpenAlex sync plus a small hand list.
- **C5 Site address.** **Answer (20 Dec, 09:22): (a), shorten to `michaelsieler.com/...`.** Pages live under `michaelsieler.com/en/latest/`. (a) Switch Read the Docs to a single-version site so pages sit at `michaelsieler.com/...` (old links redirect; this is a Read the Docs setting only you can change). (b, recommended) Leave it; it works and links already point there.
- **Placement** (approval card): (a, recommended) last, because it waits on your files and writing; it shares no build-critical file with #1-#4 and could run beside them if you prefer.

## Reference (below this line: agents read only the section of the step they are on)

<details>
<summary>Done: 4 here, 0 in history (click to open)</summary>

| Step | Status | Route | Needs | Kind | Base | Est. | Started | Finished | Active | Cost | Result | Commit | Verify | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1.2 Resume and CV swap | dropped | T1 sonnet·medium | approval, files | doc | 15 min | | | | | | | | | C3 (b): keep current PDFs |
| wait: owner answers C1-C5 and approves row #5 | done | | | | | | 20 Dec 09:16 | 20 Dec 09:23 | | | C1 (c), C2 (a), C3 (b), C4 (a), C5 shorten | | cards | |
| wait: owner switches Read the Docs to single version and adds the redirect | dropped | | 1.4 | | | | | | | | | | | session gives exact clicks; see Step 1.7. Dropped if P05 (GitHub Pages) is approved: P05 step 1.2 shortens the addresses and Read the Docs goes away |
| 1.7 Shorter addresses: update links and check redirects | dropped | T2 opus·high | wait: Read the Docs switch | code | 30 min | | | | | | | | | dropped if P05 is approved (P05 1.2-1.3 do this on GitHub Pages) |

</details>

## Plan facts

- **Created**: 2026-12-20, from the site survey (finding F13)
- **Source**: Michael, 20 Dec 2026: "do a survey of the website, and build a roadmap for the project's future plans"
- **Done when**: (1) `python3 tools/build_check.py` passes; (2) no built page that stays in the site mentions "Oregon State" in a present-tense offering (grep check written in 1.1); (3) the resume and CV download links resolve to the new PDFs; (4) Michael has read each changed page and said yes.
- **Baseline commit**: the commit that closes row #4
- **Estimates**: manual, no ledger
- **Writes**: `README.md`, `Services/`, `Career/`, `Archive/` (only if C1 or C2 retires pages), `ResumeCV/`, `Media/images/`, `AboutMe.rst`, `Projects/projects.rst`, `index.rst`, `conf.py` (banner only), `AGENTS.md`

## Risks and notes

- Moving pages to `Archive/` breaks any outside link to them; Read the Docs redirects (owner setting) or a stub page can keep old URLs alive.
- This plan's wording is Michael's to approve; sessions draft, he decides.

## Steps

### Step 1.1 — Services and Career pages

- **Change**: per C1 and C2.
- **Verify**: build check passes; no remaining page links to a retired page.
- **Commit**: `content(step 1.1): update or retire Services and Career pages`

### Step 1.2 — Resume and CV swap

- **Change**: replace `ResumeCV/MichaelSieler_Resume.pdf` and `MichaelSieler_CV.pdf` with the owner's files.
- **Verify**: the PDFs' first-page text shows a 2026 Geneva entry (`pdftotext`).
- **Commit**: `content(step 1.2): update resume and CV`

### Step 1.3 — Bee photos

- **Change**: add the two photos at web size with alt text where the owner wants them.
- **Verify**: page-weight check still passes.
- **Commit**: `content(step 1.3): add bumblebee fieldwork photos`

### Step 1.4 — Homepage Latest and banner

- **Change**: per C4; remove the commented-out job-search banner from `conf.py`.
- **Verify**: build check passes.
- **Commit**: `content(step 1.4): refresh homepage Latest`

### Step 1.5 — Owner's look

- **Change**: none; phone-size screenshots of every changed page.
- **Verify**: the owner's verdict.

### Step 1.7 — Shorter addresses

- **Change**: Michael (the only one with the Read the Docs login) sets the project's URL versioning scheme to "Single version without translations" in the project's settings and adds an exact redirect from `/en/latest/$rest` to `/` (check the current Read the Docs docs for the exact menu names and redirect syntax before giving him the clicks). Then the session replaces every `michaelsieler.com/en/latest/` in the repo (README logo URL, `conf.py`, page sources, P03's OpenGraph site URL if #4 has landed) with the short form.
- **Verify**: `grep -rn "en/latest" --include=*.rst --include=*.py --include=*.md .` finds nothing outside `.claude/` and `Archive/`; `curl -sI https://michaelsieler.com/en/latest/AboutMe.html` returns a 30x to `https://michaelsieler.com/AboutMe.html`, which returns 200.
- **Rollback**: Michael sets the scheme back; old links work again.
- **Commit**: `content(step 1.7): use the shorter site addresses`

### Step 1.6 — Documentation

- **Change**: `AGENTS.md` page-type notes for any retired page type.
- **Verify**: no note describes a page that no longer exists.
- **Commit**: `docs(step 1.6): update page-type notes`

## Launch prompts

The next one sits under "Next launch" at the top.

## Completion summary

## Progress log
