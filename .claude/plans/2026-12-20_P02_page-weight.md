# Plan P02: Fast pages on a phone
<!-- plan-layout: card v1 -->

- **Goal:** Every main page loads in a few megabytes on a phone instead of up to 55 MB: photos resized for the web, GIF demos turned into short videos, the poster video no longer autoplaying 58 MB, and unused media out of the published site.
- **Status:** approved 20 Dec, 08:59 (Michael, card)
- **Now:** Stage 2 (row #3): 2.1-2.4 done, review passed with fixes
- **Next:** Michael's look at the phone screenshots, then merge; row #4 (P03) after
- **Left:** nothing in this plan once row #3 merges
- **Updated:** 20 Dec, 11:58, Stage 2 review passed with fixes
- **Roadmap:** #2 (Page weight Stage 1), #3 (Page weight Stage 2)

## Progress (resume here)

| Step | Status | Route | Needs | Kind | Base | Est. | Started | Finished | Active | Cost | Result | Commit | Verify | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2.1 GIF demos to looping video | done | T2 opus·high | Stage 1 | code | 45 min | | 20 Dec 11:10 | 20 Dec 11:20 | 10 min | | clean | | Projects 23.8 -> 5.3 MB; both clips play muted and looping in headless Chromium at 390 px and 1280 px (WebM picked, MP4 fallback); build check 0/0; ffmpeg 6.1.1 | 2 GIFs (19.5 MB) to 960 px WebM + MP4 (1.9 MB all) with JPEG still; small `.media-demo` class in `custom.css` (300 px tall like the carousels, fits a phone); GIFs move out in 2.3 |
| 2.2 IUSSI poster video: smaller, no autoplay download | done | T2 opus·high | Stage 1 | code | 40 min | | 20 Dec 11:20 | 20 Dec 11:35 | 15 min | | clean | | IUSSI page 8.0 -> 6.2 MB with no video bytes until play is pressed, then the WebM plays (headless Chromium, 390 px); OPHA 15.1 -> 3.3 MB; `PAGE WEIGHT: 9/9`; build check 0/0 | W4: 58 MB video to 900 px WebM (4.4 MB) + MP4 (4.8 MB), still frame, `preload="none"`, no autoplay; WebM added because Chromium without H.264 skipped the MP4. OPHA: 2400 px sRGB JPEG (0.7 MB) shown and enlarged (W2) |
| 2.3 Unused media out of the published site | done | T2 opus·high | 2.1, 2.2 | code | 40 min | | 20 Dec 11:35 | 20 Dec 11:45 | 10 min | | clean | | reference scan before and after: no page, template, CSS or JS names a moved file; build check 0/0; built folder 178 -> 86 MB (90 MB after the review kept the redirect PDF); `REDIRECTS: 18/18`; `PAGE WEIGHT: 9/9` | W3 (a): 19 files (about 82 MB; the review later put the `_static/pdfs/` redirect PDF back) `git mv`'d to `unused-media/` (paths mirrored, README, in `exclude_patterns`); the 12.5 MB `_static/presentations/` copy of the OPHA print PNG removed (same bytes as the moved one) and the Projects poster now enlarges to the 2400 px copy. Kept on purpose: 4 images only `Archive/` uses (Archive rule) and the ARCS and OPHA poster PDFs (AGENTS.md's poster template offers PDF downloads) |
| 2.4 Documentation and final page-weight report | done | T1 doc-sync (sonnet·medium) | 2.3 | doc | 20 min | | 20 Dec 11:45 | 20 Dec 11:50 | 5 min | | clean | | build check 0/0; `PAGE WEIGHT: 9/9 pages under budget` pasted in the Completion summary | AGENTS.md image table: poster web copies, demo clips instead of GIFs, click-to-play videos, web sizes and where originals live; run in the main session |
| gate: Stage 2 review | done | independent reviewer (fable·high), stage mode | 2.4 | gate | 15 min | | 20 Dec 11:50 | 20 Dec 11:58 | 8 min | | pass with fixes: 0 must-fix, 4 should-fix, 6 nits; fixed: AGENTS.md poster rule matches ARCS and IUSSI, `_static/pdfs/` redirect PDF put back (public address may be linked from outside), demo links named on the `<a>`, plan Card; nits: AGENTS.md Projects line, `preload` dropped, comment on the OPHA enlarge target | | build check 0/0; `PAGE WEIGHT: 9/9`; built folder 90 MB | not fixed: looping demo clips have no pause (WCAG 2.2.2; the GIFs had the same) and no width/height on `<video>`: passed to P03 (row #4, accessibility); deleted `_static/presentations/OPHA_Poster2024.png` address kept deleted (only Projects linked it, since Oct 2026) |

### Next launch

**#3 (P02 Page weight Stage 2)**
New chat, `/model opus`, `/effort high`
> Read CLAUDE.md, AGENTS.md and .claude/plans/ROADMAP.md first; stop if ROADMAP C1 says row #3 is not runnable. First mark row #3 running as ROADMAP C11(a) says and republish the plans page (C10). Resume plan P02 page-weight at .claude/plans/2026-12-20_P02_page-weight.md, Stage 2 only (2.1-2.4, gate: Stage 2 review). Read the plan's top block, then only the Reference section of the step you are on. Run preflight (C2), follow the Routes and the ROADMAP Conventions, and keep the Card and the Progress table current. Close each step with plan_timing.py --close where it exists (else the skill's fallback), then plan_layout.py tidy and check, and commit by path. Run the stage review and close its gate: row the same way; python3 -I tools/check_stage_done.py .claude/plans/2026-12-20_P02_page-weight.md 2 must print STAGE 2 DONE (C11(b)). Move the finished stage with plan_layout.py history, make the State commit for row #3 (C3), merge as C12 says and republish the plans page. Stop with `PAGE WEIGHT: n/n pages under budget` and the final page-weight report, opening the stop message with its plain Done / Needs you / Next lines and ending with the next row's launch block.

## Choices for the owner (cards, one at a time)

- **W1 Page budget.** **Answer (20 Dec, 08:55): (b), 5 MB for text pages, 15 MB for Projects and poster pages.** (a, recommended) 3 MB first load for text pages, 8 MB for Projects and poster pages. (b) 5 MB and 15 MB. (c) No hard budget; just make them smaller.
- **W2 Click-to-enlarge originals.** **Answer (20 Dec, 08:56): (a), a 2400 px web copy; originals stay in git history.** (a, recommended) Show a web-size image (about 1600 px wide) and keep click-to-enlarge to a 2400 px version; full camera originals stay in git history only. (b) Keep the full originals as the enlarge target. (c) Drop click-to-enlarge on photos.
- **W3 Unused media (about 55 MB, list in the survey, F9).** **Answer (20 Dec, 08:56): (a), move to an unpublished `unused-media/` folder.** Note found after asking: Sphinx copies only referenced files from `Media/`, so the build shrinks only by the unused files under `_static/` (copied whole); the move mainly tidies the source tree. (a, recommended) Move them to an `unused-media/` folder that Sphinx never publishes, so nothing is lost and the build shrinks. (b) Delete them from the tree (still in git history). (c) Leave them.
- **W4 Poster video.** **Answer (20 Dec, 08:58): (a), about 5 MB, still frame with play button, `preload="none"`.** (a, recommended) Re-encode to about 5 MB and show a still with a play button (`preload="none"`). (b) Re-encode but keep autoplay. (c) Replace with a YouTube upload.
- **Placement** (approval card): (a, recommended) after #1, because the build check guards the many page edits. (b) First, if speed matters more than the broken Peer Review table.

## Reference (below this line: agents read only the section of the step they are on)

<details>
<summary>Done: 6 here, 0 in history (click to open)</summary>

| Step | Status | Route | Needs | Kind | Base | Est. | Started | Finished | Active | Cost | Result | Commit | Verify | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| wait: owner answers W1-W4 and approves rows #2-#3 | done | | | | | | 20 Dec 08:55 | 20 Dec 08:59 | | | W1 (b), W2 (a), W3 (a), W4 (a) | | cards | |
| 1.1 Page-weight check and baseline | done | T2 opus·high | approval | check | 45 min | | 20 Dec 10:57 | 20 Dec 10:58 | 2 min | | clean | | `page_weight.py` on the 6fe2961 build: 6/9 under budget, exit 1 (Home 2.9, About Me 12.8, Experience 3.0, Publications 3.8, Projects 52.9, Age of Agents 2.5, ARCS 7.8, IUSSI 8.6, OPHA 15.1 MB); built folder 212 MB; Playwright 1.66.1 (Python), Pillow 13.0.0 | OPHA poster page is 0.1 MB over (11.9 MB PNG): added to Step 2.2 |
| 1.2 Web-size photos on About Me and the homepage | done | T2 opus·high | 1.1 | code | 45 min | | 20 Dec 10:58 | 20 Dec 11:00 | 2 min | | clean | | About Me 12.8 -> 3.5 MB, Home 2.9 -> 2.6 MB; build check 0/0 | 3 photos at 1600 px (JPEG q82, metadata stripped), click-to-enlarge to `_static/photos/*__2400.jpg` (W2); 2 round 500 px PNGs to WebP (keeps the transparent corners) |
| 1.3 Web-size carousel images (Projects, Publications) | done | T2 opus·high | 1.1 | code | 45 min | | 20 Dec 11:00 | 20 Dec 11:01 | 1 min | | clean | | Projects 50.4 -> 23.8 MB (-26.6 MB; the rest is the two GIFs, Stage 2); built folder 212 -> 178 MB; build check 0/0 | 10 carousel PNGs to WebP within 1600 x 800 (twice the 300 px carousel height); Ceramics photo 1600 px with enlarge to `_static/photos/` (W2); `_static/pubs/` already small (61 and 110 KB), left as is |
| 1.4 Owner's look at Stage 1 (screenshots) | done | T1 sonnet·medium | 1.2, 1.3 | check/real | 15 min | | 20 Dec 11:01 | 20 Dec 11:07 | 2 min | | clean | | 6 phone screenshots (390 x 844 at 2x, carousels sliding) posted with a card | Michael: "They look fine" (card) and "looks good", 11:07 |
| gate: Stage 1 review | done | independent reviewer (fable·high), stage mode | 1.4 | gate | 15 min | | 20 Dec 11:02 | 20 Dec 11:06 | 4 min | | pass with fixes: 3 should-fix, 3 nits; fixed: colour profiles, page_weight missing/404 pages, server close, gzip note; OPHA moved into 2.2 | | build check 0/0; page_weight 7/9 | not fixed: Career/Services not measured (orphan pages; P04 rewrites them); out of scope: icon script with a local path on every page (pre-existing, passed to the coordinator as a small job) |

</details>

## Plan facts

- **Created**: 2026-12-20, from the site survey (findings F6-F9)
- **Source**: Michael, 20 Dec 2026: "do a survey of the website, and build a roadmap for the project's future plans"
- **Done when**: (1) `python3 tools/page_weight.py` (headless Chromium, 390 x 844, built site) prints `PAGE WEIGHT: n/n pages under budget` for Home, About Me, Experience, Publications, Projects and every poster page; (2) the built HTML folder is at least 100 MB smaller than the 212 MB baseline; (3) Michael has looked at the phone screenshots and said the images look fine.
- **Baseline commit**: the commit that closes row #1
- **Whole-suite verification**: `python3 tools/build_check.py` (from P01) and `python3 tools/page_weight.py`
- **Baseline page weights (20 Dec)**: Home 4.4 MB, About Me 14.4 MB, Experience 4.6 MB, Publications 5.4 MB, Projects 54.5 MB, IUSSI poster 7.5 MB before the video streams (58 MB file)
- **Estimates**: manual, no ledger
- **Writes**: `Media/images/`, `Media/gifs/`, `_static/schematics/`, `_static/gutmichaelbiome/`, `_static/pubs/`, `_static/videos/`, `AboutMe.rst`, `index.rst`, `Projects/projects.rst`, `Publications/publications.rst` (Swiper markup only, outside the OpenAlex markers), `Publications/Presentations/IUSSI_Poster2026.rst`, `tools/page_weight.py`, `conf.py` (exclude list), `AGENTS.md`; row #3 also `Media/presentations/`, `Publications/Presentations/OPHA_Poster2024.rst`, `_static/css/custom.css` (`.media-demo`), `unused-media/`

## Documents to update in the final step

- `AGENTS.md` image table (web sizes, video instead of GIF, where originals live)

## Risks and notes

- Resizing replaces files git still holds, so every original stays recoverable from history; W3 (b) is the only step that removes files from the tree, and it gets a safety check and its own `wait:` row.
- Image tools (Pillow, ffmpeg) must be installed in the building session; record versions in the step's Verify.
- Swiper markup in `Publications/publications.rst` sits outside the OpenAlex markers; never touch the marked block.

## Steps

### Step 1.1 — Page-weight check and baseline

- **Change**: `tools/page_weight.py` builds nothing; it opens each page of `_build/html` in headless Chromium at 390 x 844, sums response bytes for 3 s, and prints one line per page plus `PAGE WEIGHT: k/n pages under budget`.
- **Verify**: on the baseline build it prints Projects at about 55 MB and fails (exit 1).
- **Commit**: `test(step 1.1): measure page weight on a phone viewport`

### Step 1.2 — Web-size photos on About Me and the homepage

- **Change**: resize the photos named in F7 (and any homepage photo above 300 KB) per W2; update the `.rst` references.
- **Verify**: About Me under its budget; images still sharp at 2x in a screenshot.
- **Commit**: `perf(step 1.2): serve web-size photos on About Me`

### Step 1.3 — Web-size carousel images

- **Change**: resize the schematics and gutmichaelbiome art (the 15 MB PNG first); add `alt` only if P03 has not yet (P03 owns alt text; leave it otherwise).
- **Verify**: carousels still slide; Projects weight drops by at least 15 MB.
- **Commit**: `perf(step 1.3): serve web-size carousel images`

### Step 1.4 — Owner's look

- **Change**: none; phone-size screenshots of About Me, Projects, Publications posted to the owner.
- **Verify**: the owner's verdict.

### Step 2.1 — GIF demos to looping video

- **Change**: convert the two GIFs to MP4 (H.264) and WebM, shown with `autoplay muted loop playsinline` in a `.media-block` (built as `.media-demo`, 300 px tall), poster frame as a still.
- **Verify**: Projects under budget; videos play in Chromium headless.
- **Commit**: `perf(step 2.1): replace demo GIFs with short videos`

### Step 2.2 — IUSSI poster video

- **Change**: per W4. Also the OPHA poster page (15.1 MB, 0.1 MB over; found in 1.1): a 2400 px web copy of `Media/presentations/OPHA_Poster2024.png` as its image and enlarge target (W2), so row #3 also writes `Media/presentations/` and `Publications/Presentations/OPHA_Poster2024.rst`.
- **Verify**: poster page under budget; the video plays on click.
- **Commit**: `perf(step 2.2): stop autoplaying the 58 MB poster video`

### Step 2.3 — Unused media out of the published site

- **Change**: per W3, with a dry-run list first.
- **Safety check**: lost: nothing (git history keeps every file); backup: git history; undo: `git revert`; dry run: the reference scan lists only the F9 files; OK: its own `wait:` row if W3 is (b).
- **Verify**: build check passes; no page references a moved file; built folder size recorded.
- **Commit**: `chore(step 2.3): keep unused media out of the published site`

### Step 2.4 — Documentation and final report

- **Change**: update `AGENTS.md`'s image and media table.
- **Verify**: the final `page_weight.py` output is pasted in the plan's Completion summary.
- **Commit**: `docs(step 2.4): document web-size media rules`

## Launch prompts

(none left: #3's block is under Next launch)

## Completion summary

Final page-weight report (20 Dec, after step 2.4; headless Chromium at 390 x 844, first load):

```
ok    Home                            2.6 MB  (budget 5 MB)  index.html
ok    About Me                        3.5 MB  (budget 5 MB)  AboutMe.html
ok    Experience                      3.0 MB  (budget 5 MB)  Experience/experience.html
ok    Publications                    3.8 MB  (budget 5 MB)  Publications/publications.html
ok    Projects                        5.3 MB  (budget 15 MB)  Projects/projects.html
ok    Age of Agents                   2.5 MB  (budget 5 MB)  AgeOfAgents/index.html
ok    Poster ARCS_Poster2022          7.8 MB  (budget 15 MB)  Publications/Presentations/ARCS_Poster2022.html
ok    Poster IUSSI_Poster2026         6.2 MB  (budget 15 MB)  Publications/Presentations/IUSSI_Poster2026.html
ok    Poster OPHA_Poster2024          3.3 MB  (budget 15 MB)  Publications/Presentations/OPHA_Poster2024.html
PAGE WEIGHT: 9/9 pages under budget
```

Built HTML folder: 212 MB (baseline) -> 178 MB (Stage 1) -> 90 MB (Stage 2, after the review put one 3.5 MB PDF back), 122 MB smaller. Projects 54.5 -> 5.3 MB, About Me 14.4 -> 3.5 MB, OPHA poster 15.1 -> 3.3 MB; the IUSSI poster video (58 MB) now downloads 4.4 MB, and only when play is pressed.

## Progress log

- 20 Dec, 11:08: Stage 1 done (row #2, PR #10). `PAGE WEIGHT: 7/9 pages under budget` (Projects 23.8 MB until the GIFs go in 2.1; OPHA poster 15.1 MB, added to 2.2). Built site 212 -> 178 MB. Michael approved the phone screenshots.
