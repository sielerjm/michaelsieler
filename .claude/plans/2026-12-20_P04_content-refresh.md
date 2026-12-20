# Plan P04: Content refresh for the Geneva years
<!-- plan-layout: card v1 -->

- **Goal:** Every page reads as current for a Geneva postdoc: Services and Career pages kept, rewritten or retired by Michael's choice, an up-to-date resume and CV, the new bee photos in place, and the homepage Latest list showing the newest work.
- **Status:** draft
- **Now:** not started
- **Next:** `wait:` Michael answers C1-C5
- **Left:** 6 of 6 steps, about 3 h of work plus Michael's writing (manual estimate)
- **Updated:** 20 Dec, 08:30
- **Roadmap:** #5 (Content refresh Stage 1)

## Progress (resume here)

| Step | Status | Route | Needs | Kind | Base | Est. | Started | Finished | Active | Cost | Result | Commit | Verify | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| wait: owner answers C1-C5 and approves row #5 | waiting | | | | | | | | | | | | | |
| wait: owner supplies the new resume and CV PDFs and the two bee photos | waiting | | | | | | | | | | | | | files the repo does not have |
| 1.1 Services and Career pages per C1-C2 | todo | T2 opus·high | approval | doc | 45 min | | | | | | | | | owner reviews wording |
| 1.2 Resume and CV swap | todo | T1 sonnet·medium | approval, files | doc | 15 min | | | | | | | | | |
| 1.3 Bee photos on About Me and Projects | todo | T2 opus·high | files | doc | 30 min | | | | | | | | | P02 web-size rules apply |
| 1.4 Homepage Latest and banner | todo | T1 sonnet·medium | 1.1 | doc | 20 min | | | | | | | | | C4, C5 |
| 1.5 Owner's look | todo | T1 sonnet·medium | 1.1-1.4 | check/real | 15 min | | | | | | | | | |
| 1.6 Documentation | todo | T1 doc-sync (sonnet·medium) | 1.5 | doc | 15 min | | | | | | | | | |
| gate: Stage 1 review | todo | independent reviewer (fable·high), stage mode | 1.6 | gate | 15 min | | | | | | | | | |

### Next launch

**#5 (Content refresh Stage 1)**
New chat, `/model opus`, `/effort high`
> Read AGENTS.md and .claude/plans/ROADMAP.md first; stop if ROADMAP C1 says row #5 is not runnable. First mark row #5 in progress (small PR) and republish the plans page (C9). Resume plan P04 at .claude/plans/2026-12-20_P04_content-refresh.md, Stage 1 only (1.1-1.6, Stage 1 review). Read the plan's top block, then only the Reference section of the step you are on. Follow the Routes and the ROADMAP Conventions, verify and commit each step, run the stage review, make the State commit for row #5, republish the plans page, and stop with a clean build check and the owner's verdict on each changed page.

## Choices for the owner (cards, one at a time)

- **C1 Services pages (services, consulting, tutoring, tutoring form).** (a) Keep them, rewritten for Geneva (rates, languages, availability). (b) Keep only "Services" as a short portfolio of figure design and analysis, drop tutoring and consulting. (c, recommended) Retire them to `Archive/` for now: they are not in the nav, and a postdoc contract may limit paid side work, which only you can check.
- **C2 Career pages (postdoc, internship).** (a, recommended) Retire both: they were job-search pages and the Experience page now covers the same ground. (b) Rewrite "postdoc" as a research statement page in the nav. (c) Leave as they are.
- **C3 Resume and CV.** (a, recommended) You drop the newest PDFs into the project folder and the session swaps them in under the same file names, so every download link keeps working. (b) Keep the current ones.
- **C4 Homepage Latest.** (a, recommended) Keep the four newest items, with the bumblebee fecal-proxy paper added when it appears. (b) Generate Latest from the OpenAlex sync plus a small hand list.
- **C5 Site address.** Pages live under `michaelsieler.com/en/latest/`. (a) Switch Read the Docs to a single-version site so pages sit at `michaelsieler.com/...` (old links redirect; this is a Read the Docs setting only you can change). (b, recommended) Leave it; it works and links already point there.
- **Placement** (approval card): (a, recommended) last, because it waits on your files and writing; it shares no build-critical file with #1-#4 and could run beside them if you prefer.

## Reference (below this line: agents read only the section of the step they are on)

<details>
<summary>Done: 0 here, 0 in history (click to open)</summary>

| Step | Status | Route | Needs | Kind | Base | Est. | Started | Finished | Active | Cost | Result | Commit | Verify | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

</details>

## Plan facts

- **Created**: 2026-12-20, from the site survey (finding F13)
- **Source**: Michael, 20 Dec 2026: "do a survey of the website, and build a roadmap for the project's future plans"
- **Done when**: (1) `python3 tools/build_check.py` passes; (2) no built page that stays in the site mentions "Oregon State" in a present-tense offering (grep check written in 1.1); (3) the resume and CV download links resolve to the new PDFs; (4) Michael has read each changed page and said yes.
- **Baseline commit**: the commit that closes row #4
- **Estimates**: manual, no ledger
- **Writes**: `Services/`, `Career/`, `Archive/` (only if C1 or C2 retires pages), `ResumeCV/`, `Media/images/`, `AboutMe.rst`, `Projects/projects.rst`, `index.rst`, `conf.py` (banner only), `AGENTS.md`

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

### Step 1.6 — Documentation

- **Change**: `AGENTS.md` page-type notes for any retired page type.
- **Verify**: no note describes a page that no longer exists.
- **Commit**: `docs(step 1.6): update page-type notes`

## Launch prompts

The next one sits under "Next launch" at the top.

## Completion summary

## Progress log
