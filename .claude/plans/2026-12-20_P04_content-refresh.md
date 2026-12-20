# Plan P04: Content refresh for the Geneva years
<!-- plan-layout: card v1 -->

- **Goal:** Every page reads as current for a Geneva postdoc: Services and Career pages kept, rewritten or retired by Michael's choice, an up-to-date resume and CV, the new bee photos in place, the homepage Latest list showing the newest work, and (Stage 2) the homepage intro, tab title and About Me answers rewritten from Michael's 20 Dec draft: researcher first, side projects clearly visible.
- **Status:** Stage 1 approved 20 Dec, 09:23 (Michael, card); Stage 2 approved 20 Dec, 11:35 (Michael, card "Approve, right after videos"), D1-D4 answered
- **Now:** Stage 2 (row #9): 2.1-2.3 and 2.5 done; 2.4 Michael's look (and the hello@ forward test) open
- **Next:** Stage 2 (row #9, homepage and About text) right after #3; runnable now (Michael 11:48: test the hello@ forward later, at step 2.4); Stage 1 (row #5) after #4, needs the two bee photos
- **Left:** Stage 1: 6 of 6 steps, about 3 h plus Michael's writing; Stage 2: 5 steps and its review, about 1 h 50 min plus Michael's look (manual estimates)
- **Updated:** 20 Dec, 11:36, Stage 2 approved (row #9 after #3)
- **Roadmap:** #5 (Content refresh Stage 1); #9 (Content refresh Stage 2: homepage and About text, right after #3); step 1.7 dropped 20 Dec 09:36 because P05 (GitHub Pages) shortens the addresses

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
| wait: owner confirms hello@michaelsieler.com forwards (test mail arrived) | dropped | | | | | | 20 Dec 11:34 | 20 Dec 11:48 | | | | | | Michael 11:48: "we'll test later, keep moving"; the test moves to step 2.4 (owner's look) |
| 2.1 Tab title | done | T1 sonnet·medium | approval | code | 20 min | 8ec708a | 20 Dec 11:50 | 20 Dec 11:53 | | | clean | 3324afb | index tab "Michael Sieler: microbiome scientist", About Me "About Me — Michael Sieler" | D1 |
| 2.2 Homepage intro | done | T2 opus·high | 2.1 | doc | 30 min | | 20 Dec 11:51 | 20 Dec 11:54 | | | clean | aa04112 | build check 0/0, a11y 0/0; draft wording verbatim | D2, D3, D4; Flappy Poop Projects entry (wording drafted, shown at 2.4) |
| 2.3 About Me answers | done | T1 sonnet·medium | 2.2 | doc | 20 min | | 20 Dec 11:53 | 20 Dec 11:54 | | | clean | 7f8d338 | only hello@ address on homepage and About Me | D4 |
| 2.4 Owner's look | in progress | T1 sonnet·medium | 2.1-2.3 | check/real | 15 min | | 20 Dec 11:56 | | | | | | screenshots in project files `homepage-about-preview/`; also the hello@ forward test | merge waits for his yes (C12) |
| 2.5 Documentation | done | T1 doc-sync (sonnet·medium) | 2.4 | doc | 10 min | | 20 Dec 11:55 | 20 Dec 11:55 | | | clean | e6a1414 | AGENTS.md Email and Homepage notes match the build | done before the look; redone if wording changes |
| gate: Stage 2 review | done | independent reviewer (fable·high), stage mode | 2.5 | gate | 15 min | | 20 Dec 11:58 | 20 Dec 12:01 | | | PASS, 1 should-fix fixed, 4 nits | 71a413a | text word for word, titles, address, links, AGENTS.md rules | homepage og:title now the D1 line; Flappy Poop wording and forward test wait on 2.4 |

### Next launch

**#9 (P04 Content refresh Stage 2: homepage and About text)**
New chat, `/model opus`, `/effort high`
> Read CLAUDE.md, AGENTS.md and .claude/plans/ROADMAP.md first; stop if ROADMAP C1 says row #9 is not runnable. First mark row #9 running as ROADMAP C11(a) says and republish the plans page (C10). Resume plan P04 content-refresh at .claude/plans/2026-12-20_P04_content-refresh.md, Stage 2 only (2.1-2.5, gate: Stage 2 review). Read the plan's top block, then only the Reference section of the step you are on. Michael's draft text is in Step 2.2 and 2.3; use his words as written. The contact address is D4's answer; Michael's personal email never goes on the site. Flappy Poop: https://sielerjm.github.io/flappy-poop/ (D3). Run preflight (C2), follow the Routes and the ROADMAP Conventions, keep the Card and the Progress table current, and commit by path. Run the stage review; python3 -I tools/check_stage_done.py .claude/plans/2026-12-20_P04_content-refresh.md 2 must print STAGE 2 DONE (C11(b)). Merge only after Michael's yes on the look (C12), make the State commit for row #9 (C3) and republish the plans page. Stop with the plain Done / Needs you / Next lines and the next row's launch block.

**#5 (P04 Content refresh Stage 1)**
New chat, `/model opus`, `/effort high`
> Read CLAUDE.md, AGENTS.md and .claude/plans/ROADMAP.md first; stop if ROADMAP C1 says row #5 is not runnable. First mark row #5 running as ROADMAP C11(a) says and republish the plans page (C10). Resume plan P04 content-refresh at .claude/plans/2026-12-20_P04_content-refresh.md, Stage 1 only (1.1-1.7, gate: Stage 1 review). Read the plan's top block, then only the Reference section of the step you are on. Run preflight (C2), follow the Routes and the ROADMAP Conventions, and keep the Card and the Progress table current. Close each step with plan_timing.py --close where it exists (else the skill's fallback), then plan_layout.py tidy and check, and commit by path. Run the stage review and close its gate: row the same way; python3 -I tools/check_stage_done.py .claude/plans/2026-12-20_P04_content-refresh.md 1 must print STAGE 1 DONE (C11(b)). Move the finished stage with plan_layout.py history, make the State commit for row #5 (C3), merge as C12 says and republish the plans page. Stop with a clean build check and Michael's verdict on each changed page, opening the stop message with its plain Done / Needs you / Next lines and ending with the next row's launch block.

## Choices for the owner (cards, one at a time)

- **C1 Services pages (services, consulting, tutoring, tutoring form).** **Answer (20 Dec, 09:16): (c), retire them to `Archive/` (offline, since P01 H1 keeps Archive out of the build).** (a) Keep them, rewritten for Geneva (rates, languages, availability). (b) Keep only "Services" as a short portfolio of figure design and analysis, drop tutoring and consulting. (c, recommended) Retire them to `Archive/` for now: they are not in the nav, and a postdoc contract may limit paid side work, which only you can check.
- **C2 Career pages (postdoc, internship).** **Answer (20 Dec, 09:18): (a), retire both to `Archive/`.** (a, recommended) Retire both: they were job-search pages and the Experience page now covers the same ground. (b) Rewrite "postdoc" as a research statement page in the nav. (c) Leave as they are.
- **C3 Resume and CV.** **Answer (20 Dec, 09:20): (b), keep the current ones; step 1.2 dropped.** (a, recommended) You drop the newest PDFs into the project folder and the session swaps them in under the same file names, so every download link keeps working. (b) Keep the current ones.
- **C4 Homepage Latest.** **Answer (20 Dec, 09:21): (a), by hand, four newest items.** (a, recommended) Keep the four newest items, with the bumblebee fecal-proxy paper added when it appears. (b) Generate Latest from the OpenAlex sync plus a small hand list.
- **C5 Site address.** **Answer (20 Dec, 09:22): (a), shorten to `michaelsieler.com/...`.** Pages live under `michaelsieler.com/en/latest/`. (a) Switch Read the Docs to a single-version site so pages sit at `michaelsieler.com/...` (old links redirect; this is a Read the Docs setting only you can change). (b, recommended) Leave it; it works and links already point there.
- **D1 Browser tab title.** **Wording (20 Dec 11:25, Michael): "Michael Sieler: microbiome scientist"** (he dropped "science game builder" from his draft). Scope: **Answer (20 Dec, 11:26): (a), homepage tab only.** (a, recommended) Only the homepage's tab shows the full line; other tabs stay "About Me — Michael Sieler". Pro: search results and the home tab carry the new tagline, other tabs stay short. Con: needs a small change to the page template. (b) Every tab ends in the full line. Pro: one setting. Con: long, cut-off tabs ("Publications — Michael Sieler: microbiome scientist").
- **D2 Homepage heading.** The big heading now says "Welcome!". **Answer (20 Dec, 11:30): (b), keep "Welcome!".** (a, recommended) Change it to "Michael Sieler", so the intro's "Hi, I'm Michael Sieler…" follows the name. Pro: visitors and search engines see the name first. Con: the name then shows twice near the top. (b) Keep "Welcome!". (c) "Hi, I'm Michael" as the heading, and the intro starts at "I'm a microbiome scientist…".
- **D3 Flappy Poop.** No page or link for it exists on the site yet. **Answer (20 Dec, 11:30): (a), link it and add a Projects entry; Address (20 Dec, 11:41): https://sielerjm.github.io/flappy-poop/** (a, recommended) Michael gives its web address; the intro links it, and the session adds a short Projects entry (name, one line, link). (b) Mention it without a link. (c) Leave it out of the intro until it has a page.
- **D4 Contact address.** Michael, 20 Dec 11:33: his personal email does not go on the site. **Answer (20 Dec, 11:34): (a), an address on his own domain, forwarded by Namecheap (`hello@michaelsieler.com` unless he picks another alias at setup).** Which address the homepage and About Me show instead: (a, recommended) an address on his own domain (for example hello@michaelsieler.com) that Namecheap forwards to an inbox he picks; one-time setup by Michael at Namecheap. Pro: private inbox stays hidden, survives job changes. Con: his setup step. (b) Keep `Michael.SielerJr@UniGe.ch`. Pro: nothing to set up. Con: work mail, changes if he leaves Geneva. (c) A contact form through an outside service. Pro: no address shown. Con: another account, spam. Experience keeps the university address in its CV header either way.
- **Placement** (Stage 2 approval card): **Answer (20 Dec, 11:35): (a), row #9 right after #3.** (a, recommended) row #9 right after #3, before #4: it needs nothing from Michael but the Flappy Poop address (and, for D4 (a), the forward set up), and #4's link previews then quote the new title and intro. (b) With Stage 1 at #5, which waits on the bee photos.
- **Placement** (approval card, Stage 1): (a, recommended) last, because it waits on your files and writing; it shares no build-critical file with #1-#4 and could run beside them if you prefer.

## Reference (below this line: agents read only the section of the step they are on)

<details>
<summary>Done: 4 here, 0 in history (click to open)</summary>

| Step | Status | Route | Needs | Kind | Base | Est. | Started | Finished | Active | Cost | Result | Commit | Verify | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| wait: owner answers D1-D4 and approves Stage 2 | done | | | | | | 20 Dec 11:30 | 20 Dec 11:35 | | | D1 (a) homepage tab only, title "Michael Sieler: microbiome scientist"; D2 (b) keep Welcome!; D3 (a) link + Projects entry; D4 (a) own-domain address; row #9 right after #3 | | cards | |
| 1.2 Resume and CV swap | dropped | T1 sonnet·medium | approval, files | doc | 15 min | | | | | | | | | C3 (b): keep current PDFs |
| wait: owner answers C1-C5 and approves row #5 | done | | | | | | 20 Dec 09:16 | 20 Dec 09:23 | | | C1 (c), C2 (a), C3 (b), C4 (a), C5 shorten | | cards | |
| wait: owner switches Read the Docs to single version and adds the redirect | dropped | | 1.4 | | | | | | | | | | | session gives exact clicks; see Step 1.7. Dropped if P05 (GitHub Pages) is approved: P05 step 1.2 shortens the addresses and Read the Docs goes away |
| 1.7 Shorter addresses: update links and check redirects | dropped | T2 opus·high | wait: Read the Docs switch | code | 30 min | | | | | | | | | dropped if P05 is approved (P05 1.2-1.3 do this on GitHub Pages) |

</details>

## Plan facts

- **Created**: 2026-12-20, from the site survey (finding F13)
- **Source**: Michael, 20 Dec 2026: "do a survey of the website, and build a roadmap for the project's future plans"
- **Done when (Stage 2)**: (1) `python3 tools/build_check.py` passes; (2) the homepage and About Me text match Michael's draft word for word, with [personal email] replaced by the D4 address and no brackets left; (3) the homepage tab shows "Michael Sieler: microbiome scientist" (tested 20 Dec: a `htmltitle` block override in `_templates/layout.html` gives exactly that title on the homepage and leaves About Me as "About Me — Michael Sieler"); (4) Michael has seen both pages and said yes.
- **Done when (Stage 1)**: (1) `python3 tools/build_check.py` passes; (2) no built page that stays in the site mentions "Oregon State" in a present-tense offering (grep check written in 1.1); (3) the resume and CV download links resolve to the new PDFs; (4) Michael has read each changed page and said yes.
- **Baseline commit**: the commit that closes row #4
- **Estimates**: manual, no ledger
- **Writes**: Stage 2: `index.rst`, `AboutMe.rst`, `conf.py` (title only, if D1 (b)), `_templates/layout.html` (title block, if D1 (a)), `Projects/projects.rst` (Flappy Poop entry, if D3 (a)), `AGENTS.md`. Stage 1: `README.md`, `Services/`, `Career/`, `Archive/` (only if C1 or C2 retires pages), `ResumeCV/`, `Media/images/`, `AboutMe.rst`, `Projects/projects.rst`, `index.rst`, `conf.py` (banner only), `AGENTS.md`

## Risks and notes

- Moving pages to `Archive/` breaks any outside link to them; Read the Docs redirects (owner setting) or a stub page can keep old URLs alive.
- This plan's wording is Michael's to approve; sessions draft, he decides.
- Stage 2 runs before Stage 1 (it needs no photos). Both write `index.rst` and `AboutMe.rst`: Stage 1 later touches only Latest and the photos, so it writes on top of Stage 2's text.
- Michael's personal email never goes on the site, in a plan, in memory or in a commit (Michael, 20 Dec 11:33). With D4 (a), check the forward delivers (Michael sends a test) before the stage merges.
- For P03 (row #4, C7): its `og:description` and site description should come from the new intro's first sentence, and `og:title` from D1. Passed to P03's thread at its next planning step.

## Steps

### Step 2.1 — Tab title

- **Change**: per D1. (a): in `_templates/layout.html`, override the `htmltitle` block so the master document's `<title>` is exactly "Michael Sieler: microbiome scientist"; every other page keeps `<page> — Michael Sieler`. (b): `html_title` in `conf.py` becomes the full line.
- **Verify**: build check passes; `grep -o "<title>[^<]*</title>"` on `_build/html/index.html` and `AboutMe.html` shows the D1 result.
- **Commit**: `content(step 2.1): homepage tab title`

### Step 2.2 — Homepage intro

- **Change**: in `index.rst`, keep the "Welcome!" heading (D2 (b)), then replace the four intro paragraphs (from "My name is Michael Sieler" to "…collaborate on a project!") with Michael's draft, as written:
  - "Hi, I'm Michael Sieler, a microbiome scientist who studies how gut microbes shape animal behavior."
  - "I'm a postdoctoral researcher in the Liberti Lab at the University of Geneva, where I study the gut microbiota-brain axis of honeybees and bumblebees, including how gut microbes influence when young nurse bees mature into foragers. I earned my PhD in Microbiology at Oregon State University (Sharpton Lab, 2025), modeling how the zebrafish gut microbiome responds to heat, antibiotics and parasites."
  - "Alongside research, I build things that make science playful: science games like Flappy Poop and Age of Agents, hands-on workshops in microbiome data analysis, and microbiome-themed art."
  - Bullets (`-`): "**Research:** microbiome data science, multi-omics and longitudinal statistics in R and Python. See Publications." / "**Teaching:** microbiome data workshops for the NMDC and Columbia's SHARP boot camp, and co-instructor of Microbiome Analysis at the University of Geneva. See Experience." / "**Side projects:** games and creative work where science meets play. See Projects."
  - "Want to talk about microbiomes, teaching or science games? Email me at [personal email]." ([personal email] = the D4 address.)
  - Links: Liberti Lab and Sharpton Lab (existing URLs), Age of Agents → `AgeOfAgents/index.html`, Flappy Poop per D3, "Publications" / "Experience" / "Projects" → their pages (relative), the address as a `mailto:` link per D4. Keep the photo, the Latest list, the PhD video and both toctrees.
- **Verify**: build check passes; the built homepage text matches the draft word for word (diff the rendered text against this step); every new link resolves in the built site.
- **Commit**: `content(step 2.2): new homepage intro`

### Step 2.3 — About Me answers

- **Change**: in `AboutMe.rst`, replace the bodies of three sections with Michael's draft, as written; headings, photos and the other answers stay:
  - What do you want to do next? "I want to keep doing rigorous microbiome science and to keep making that science easier and more fun to learn. I'm most excited by work that joins the two: interactive tools, games and training that help people understand and use microbiome data."
  - What is this site for? "It's a home for my research, my teaching, and the side projects where my creativity meets science." ("research", "teaching", "side projects" link to Publications, Experience, Projects.)
  - How can I contact you? "Email is best: [D4 address]. I'm always happy to talk about microbiome research, teaching, or building science games." Keep the "You can also find me here" list.
- **Verify**: build check passes; About Me and the homepage show only the D4 address.
- **Commit**: `content(step 2.3): new About Me answers`

### Step 2.4 — Owner's look

- **Change**: none; desktop and phone screenshots of the homepage and About Me, plus the tab title, into project files.
- **Verify**: Michael's yes, and his word that a test mail to hello@michaelsieler.com arrived (deferred here from the wait row, 11:48). Wording changes he asks for are made here, then he looks again.

### Step 2.5 — Documentation

- **Change**: `AGENTS.md`: the Email line says which address goes where (D4); the Homepage note names the heading (D2) and the tab title (D1).
- **Verify**: notes match the built pages.
- **Commit**: `docs(step 2.5): email and homepage notes`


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
