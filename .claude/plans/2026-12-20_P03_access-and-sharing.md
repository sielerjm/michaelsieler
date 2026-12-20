# Plan P03: Readable for everyone, good link previews
<!-- plan-layout: card v1 -->

- **Goal:** Every image has alt text, link colors meet the WCAG AA contrast for text, and sharing a page on LinkedIn or Slack shows a title, a description and an image; search engines get a sitemap.
- **Status:** approved 20 Dec, 09:10 (Michael, card)
- **Now:** Stage 1 done
- **Next:** nothing; plan complete
- **Left:** none
- **Updated:** 20 Dec, 11:52, Stage 1 review passed; Michael said yes to the darker links
- **Roadmap:** #4 (Access and sharing Stage 1)

## Progress (resume here)

| Step | Status | Route | Needs | Kind | Base | Est. | Started | Finished | Active | Cost | Result | Commit | Verify | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1.1 Alt text for every carousel image | done | T2 opus·high | approval | code | 30 min | | 20 Dec 11:33 | 20 Dec 11:34 | | | clean | 3eafd8e | 12/12 img with alt | owner checks the wording |
| 1.2 Link colors that pass AA | done | T3 opus·high | approval | code/ui | 45 min | | 20 Dec 11:34 | 20 Dec 11:35 | | | clean | 16a10e0 | green 5.3:1, orange 5.2:1 | A1 (a) |
| 1.3 Link previews (OpenGraph) and a sitemap | done | T2 opus·high | approval | code | 45 min | | 20 Dec 11:35 | 20 Dec 11:38 | | | clean | df443b2 | og: tags on every page; sitemap.xml | also fixes the icon script path (coordinator ask) |
| 1.3b Pause control for the demo clips (from #3) | done | T2 opus·high | 1.3 | code | 20 min | | 20 Dec 11:38 | 20 Dec 11:40 | | | clean | 55284a9 | headless: pause, reduced motion | WCAG 2.2.2; drops dead @import |
| 1.4 Accessibility check in the build | done | T2 opus·high | 1.1, 1.2 | check | 40 min | | 20 Dec 11:40 | 20 Dec 11:42 | | | clean | 7f56e55 | baseline 12 img + 4 colors, now 0 and 0 | |
| 1.5 Owner's look (screenshots and a preview card) | done | T1 sonnet·medium | 1.3, 1.4 | check/real | 15 min | | 20 Dec 11:45 | 20 Dec 11:47 | | | yes | | card: "Yes, use the darker shades" | |
| 1.6 Documentation | done | T1 doc-sync (sonnet·medium) | 1.5 | doc | 15 min | | 20 Dec 11:44 | 20 Dec 11:45 | | | clean | 062a301 | grep og/alt in AGENTS.md | done before 1.5's verdict |
| gate: Stage 1 review | done | independent reviewer (fable·high), stage mode | 1.6 | gate | 15 min | | 20 Dec 11:47 | 20 Dec 11:52 | | | PASS, 6 should-fix fixed | d2c1469 | build 0/0, a11y 0/0, headless clip test | 4 nits left: long schematic alts, 4-digit hex, poster pages' own descriptions |

### Next launch

**#4 (P03 Access and sharing Stage 1)**
New chat, `/model opus`, `/effort high`
> Read CLAUDE.md, AGENTS.md and .claude/plans/ROADMAP.md first; stop if ROADMAP C1 says row #4 is not runnable. First mark row #4 running as ROADMAP C11(a) says and republish the plans page (C10). Resume plan P03 access-and-sharing at .claude/plans/2026-12-20_P03_access-and-sharing.md, Stage 1 only (1.1-1.6, gate: Stage 1 review). Read the plan's top block, then only the Reference section of the step you are on. Run preflight (C2), follow the Routes and the ROADMAP Conventions, and keep the Card and the Progress table current. Close each step with plan_timing.py --close where it exists (else the skill's fallback), then plan_layout.py tidy and check, and commit by path. Run the stage review and close its gate: row the same way; python3 -I tools/check_stage_done.py .claude/plans/2026-12-20_P03_access-and-sharing.md 1 must print STAGE 1 DONE (C11(b)). Move the finished stage with plan_layout.py history, make the State commit for row #4 (C3), merge as C12 says and republish the plans page. Stop with `A11Y CHECK: 0 images without alt, 0 contrast failures` and Michael's verdict on the new link colors, opening the stop message with its plain Done / Needs you / Next lines and ending with the next row's launch block.

## Choices for the owner (cards, one at a time)

- **A1 Link colors.** **Answer (20 Dec, 09:02): (a), darker shades for link text only.** The palette in `AGENTS.md` is a house rule, so this is yours. (a, recommended) Keep the ColorBrewer hues but use darker shades for link text only (e.g. green `#137a5c`, orange `#b34e02`), which pass 4.5:1; banners and accents keep today's colors. (b) Underline every link and keep the colors (underline makes color contrast less critical, but the text itself still reads faint). (c) Leave the colors.
- **A2 Preview image.** **Answer (20 Dec, 09:03): (b), the logo only, on every page.** (a, recommended) One site-wide card image (logo plus name) and the page's first image where it has one. (b) The logo only. (c) Your headshot.
- **A3 Sitemap.** **Answer (20 Dec, 09:10): (a), add a sitemap.** (a, recommended) Add `sphinx-sitemap` and list it in `robots.txt`, which keeps the AI opt-out as it is. (b) No sitemap.
- **Placement** (approval card): (a, recommended) after #3, because #2-#3 rewrite the same carousel markup and this plan's alt text lands on the final files. (b) Before #2, then #2 keeps the alt text when it resizes.

## Reference (below this line: agents read only the section of the step they are on)

<details>
<summary>Done: 1 here, 0 in history (click to open)</summary>

| Step | Status | Route | Needs | Kind | Base | Est. | Started | Finished | Active | Cost | Result | Commit | Verify | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| wait: owner answers A1-A3 and approves row #4 | done | | | | | | 20 Dec 09:02 | 20 Dec 09:10 | | | A1 (a), A2 (b), A3 (a) | | cards | |

</details>

## Plan facts

- **Created**: 2026-12-20, from the site survey (findings F10-F12)
- **Source**: Michael, 20 Dec 2026: "do a survey of the website, and build a roadmap for the project's future plans"
- **Done when**: (1) `python3 tools/a11y_check.py` on the built site prints `A11Y CHECK: 0 images without alt, 0 contrast failures`; (2) the built `index.html` has `og:title`, `og:description` and `og:image`; (3) `_build/html/sitemap.xml` exists if A3 is (a); (4) Michael has seen the new link colors and said yes.
- **Baseline commit**: the commit that closes row #3
- **Whole-suite verification**: `python3 tools/build_check.py`, `python3 tools/page_weight.py`, `python3 tools/a11y_check.py`
- **Estimates**: manual, no ledger
- **Writes**: `Projects/projects.rst`, `Publications/publications.rst` (Swiper markup only), `_static/css/custom.css`, `conf.py`, `requirements.txt`, `_templates/layout.html`, `_extra/robots.txt`, `tools/a11y_check.py`, `AGENTS.md`

## Documents to update in the final step

- `AGENTS.md` (palette with link shades, alt text rule for Swiper slides, OpenGraph and sitemap)

## Risks and notes

- Alt text describes Michael's own figures; the building session drafts it and the owner corrects wording in 1.5.
- `sphinxext-opengraph` needs `ogp_site_url`; it must be the canonical `https://michaelsieler.com/en/latest/` (or whatever H-question in P04 settles on URLs).

## Steps

### Step 1.1 — Alt text for every carousel image

- **Change**: add a short `alt` to each `<img>` in the Projects and Publications Swipers, and `:alt:` to the commented Spotify figure.
- **Verify**: `grep -c '<img [^>]*alt=' ` equals the number of `<img` tags in both files.
- **Commit**: `a11y(step 1.1): describe every carousel image`

### Step 1.2 — Link colors that pass AA

- **Change**: per A1, in `_static/css/custom.css` only.
- **Verify**: contrast of each link color on white at least 4.5:1, computed by `a11y_check.py`.
- **Commit**: `a11y(step 1.2): darken link text to pass WCAG AA`

### Step 1.3 — Link previews and a sitemap

- **Change**: add `sphinxext-opengraph` (and `sphinx-sitemap` per A3) to `requirements.txt` and `conf.py`; set the site URL, description and image per A2.
- **Verify**: the meta tags appear in the built `index.html` and one inner page.
- **Commit**: `feat(step 1.3): add link previews and a sitemap`

### Step 1.4 — Accessibility check in the build

- **Change**: `tools/a11y_check.py` scans built HTML for `<img>` without `alt` and computes link-color contrast from `custom.css`; the P01 workflow runs it.
- **Verify**: on the baseline it reports 13 images and 2 colors; after 1.1-1.2 it reports 0 and 0.
- **Commit**: `ci(step 1.4): check alt text and link contrast on every build`

### Step 1.5 — Owner's look

- **Change**: none; screenshots of a page with links, and a rendered preview card from the OpenGraph tags.
- **Verify**: the owner's verdict.

### Step 1.6 — Documentation

- **Change**: update `AGENTS.md` per the list above.
- **Verify**: `grep -n "og:\|alt" AGENTS.md` shows the new rules.
- **Commit**: `docs(step 1.6): document link shades, alt text and previews`

## Launch prompts

The next one sits under "Next launch" at the top.

## Completion summary

## Progress log
