# Plan P07: Age of Agents as one page, with the town you can play in it
<!-- plan-layout: card v1 -->

- **Goal:** `/AgeOfAgents/` is one page: a carousel of four real places in the CV town sits at the top; clicking one opens the playable town right there, at that place, and the text below explains it. No "Demo" section, no jump to a page that looks like another site.
- **Status:** done 23 Dec, 20:48 (Michael, card "Yes, publish as shown")
- **Now:** nothing, Stage 1 done
- **Next:** nothing left in this plan
- **Left:** 0 of 6 steps
- **Updated:** 23 Dec, 20:48, done
- **Roadmap:** #10 (One-page Age of Agents Stage 1), before #5

## Progress (resume here)

| Step | Status | Route | Needs | Kind | Base | Est. | Started | Finished | Active | Cost | Result | Commit | Verify | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

### Next launch

**#10 (P07 One-page Age of Agents Stage 1)**
New chat, `/model opus`, `/effort high`
> Model: opus · Effort: high · New thread
>
> Read CLAUDE.md, AGENTS.md and .claude/plans/ROADMAP.md first; stop if ROADMAP C1 says row #10 is not runnable. Resume plan P07 at .claude/plans/2026-12-23_P07_one-page-town.md, Stage 1 only (1.1-1.6 and its review). Merge only after Michael's yes at 1.5.

## Choices for the owner (cards, one at a time)

Mockups: project files, `age-of-agents-preview/one-page-plan/` (the `v2-` files are current).

- **B1 How the town opens.** **Answer (23 Dec, 05:07): (a), opens in the page when pressed.** (a, recommended) A picture of the town sits at the top with one button; pressing it makes the town playable in that same spot, with a full-window button. On a phone it opens over the whole screen, with a clear way back. Pro: one page, and nobody downloads 9 MB unless they want it. Con: one click before you can play. (b) The town is live as soon as the page opens. Pro: no click. Con: every visitor downloads 9 MB, over the 5 MB page limit Michael set in P02, and phones feel it most. (c) The button always opens the town over the whole window. Pro: the most room to explore. Con: the text disappears while you play, so it still feels a little apart.
- **B2 What happens to the concept art.** **Answer (23 Dec, 19:20, Michael in words): "update the photos carousel with actual photos of the CV city, but these should be four key places of the CV and clicking on it would bring someone to the demo city. We get ride of the demo screen shot below."** Read together with B1: the carousel is the town frame before it opens, and a click opens the live town in that same frame, at the place shown. The concept art and the demo screenshot both leave the page.
- **The four places** (approved with B3): Town hall, Research appointments, Publications, Creative Quarter. Education shows in the corner of the Publications picture.
- **B3 Approve and place it.** **Answer (23 Dec, 19:35): (a), with the four places Town hall, Research appointments, Publications and Creative Quarter; build before #5.** (a, recommended) Approve; build before row #5, which waits on the bee photos. (b) Approve; build after #5. (c) Change something first.
- **Wording** is drafted in step 1.2 and shown to Michael at 1.5.
- **Not cards (follow from his ask, 23 Dec: "I don't think the description and the demo should be separate parts of the website"):** the "Demo" heading goes; homepage and Projects links lead to the one page; `/AgeOfAgents/demo/` keeps working for anyone holding the address, but no page sends people there.

## Reference (below this line: agents read only the section of the step they are on)

<details>
<summary>Done: 9 here, 0 in history (click to open)</summary>

| Step | Status | Route | Needs | Kind | Base | Est. | Started | Finished | Active | Cost | Result | Commit | Verify | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gate: plan audit (aesthetics) | done | independent auditor (fable·high) | | gate | 5 min | | 23 Dec 04:59 | 23 Dec 05:04 | | | 2 blockers, 7 should-fix, 6 nits; all answered | | | asked for by Michael |
| wait: owner answers B1-B3 and approves row #10 | done | | | | | | 23 Dec 05:06 | 23 Dec 19:35 | | | B1 (a), B2 in words (four real places), B3 approve, before #5 | | cards | |
| 1.1 Town frame: open in place, full window, links | done | T2 opus·high | approval | code | 10 min |  | 23 Dec 19:41 | 23 Dec 19:51 |  |  | clean | 63752a7 | `TOWN CHECK: 20/20`; 4/20 with the script removed | deviated: the check (1.4) and the page's carousel were built together with it; scrolls on opening only if part of the town is out of view |
| 1.2 Page rewrite around the town | done | T2 opus·high | 1.1 | doc | 10 min |  | 23 Dec 19:46 | 23 Dec 19:51 |  |  | clean | da5f519 | `BUILD CHECK: 0 errors, 0 warnings (budget 0)`; `A11Y CHECK: 0 images without alt, 0 contrast failures`; Age of Agents 2.8 MB of 5 | deviated: pictures in `_static/ageofagents/` (Sphinx does not publish `Media/` for raw HTML), 1280 px wide so the names stay legible; phone ones are closer cuts |
| 1.3 Ways in: homepage and Projects links | done | T2 opus·high | 1.2 | doc | 5 min |  | 23 Dec 19:50 | 23 Dec 19:51 |  |  | clean | 1918a95 | no link to `demo/` in `index.rst` or `Projects/projects.rst`; build check 0/0 | sentence reads "On its page you can walk through a town built from my CV." |
| 1.4 Browser check of the town frame | done | T2 opus·high | 1.1-1.3 | check | 5 min |  | 23 Dec 19:43 | 23 Dec 19:52 |  |  | clean | 63752a7 | `TOWN CHECK: 20/20` | written before 1.1, so committed with it |
| 1.6 Documentation | done | T2 opus·high | 1.5 | doc | 5 min |  | 23 Dec 19:52 | 23 Dec 19:53 |  |  | clean | 1ed3e7d | notes match the page, script and check | done before the look; independent of wording |
| gate: Stage 1 review | done | independent reviewer (fable·high), stage mode | 1.6 | gate | 5 min |  | 23 Dec 19:55 | 23 Dec 20:02 |  |  | PASS with fixes: 2 should-fix, 8 nits | ab9fd65 | `TOWN CHECK: 24/24`, build check 0/0 | all fixed; Safari's pinch is only imitated in the check, not tried on a Mac |
| 1.5 Owner's look and wording yes | done | T2 opus·high | 1.4 | check/real | 5 min |  | 23 Dec 19:54 | 23 Dec 20:48 |  |  | clean |  | card "Yes, publish as shown" | no edits asked for; pictures in project files `age-of-agents-preview/one-page-built/` |

</details>

## Plan facts

- **Created**: 2026-12-23
- **Source**: Michael, 23 Dec: "I don't think the description and the demo should be separate parts of the website. can you build a plan with opus to refactor the page to be more seemless and run a fable audit on it for aesthetics"
- **Done when**: `python3 tools/town_check.py` prints `TOWN CHECK: n/n` on a build with the demo copied in, build check 0/0, a11y check 0, page weight within 5 MB before the button is pressed, and Michael has said yes to look and wording
- **Baseline commit**: `7cdb0d0` on `master`
- **Whole-suite verification**: `tools/build_check.py`, `tools/a11y_check.py`, `tools/redirect_check.py`, `tools/page_weight.py`
- **Estimates**: manual, no ledger (from what P06's steps actually took, 2-4 min each)
- **Writes**: `AgeOfAgents/index.rst`, `_static/js/town-frame.js` (new), `_static/css/custom.css` (`.aoa-*` only), `conf.py` (one script line), `tools/town_check.py` (new), `Media/images/AgeOfAgents__<place>.webp` (new, four places, desktop and phone), `unused-media/` (concept art), `index.rst` (Latest line), `Projects/projects.rst` (Age of Agents entry), `AGENTS.md`

## What was found (23 Dec, tested in a browser on the built site with the live demo)

- **The demo fits in the page.** It is one self-contained file on the same address, so a frame at the page's own width (790 px on a laptop) shows the whole town and its popups.
- **Links would nest the site inside the frame.** "Back to michaelsieler.com" and each building's "Open on the site" have no target, so in a frame they load the site inside the town's box. A click handler set by the page sends them to the whole window; tested.
- **The mouse wheel gets trapped.** The map takes the wheel, so the page stops scrolling when the pointer is over it. Fix tested: plain wheel scrolls the page, pinch or Ctrl/Command + wheel zooms the map; in the full window the wheel zooms as it does today.
- **A phone cannot scroll past it.** A swipe over the map moves the map, never the page. So on touch screens the town opens over the whole screen, not inline.
- **Full window needs no second copy.** The same frame can grow to fill the window without reloading or losing your place, but the map does not re-center; pressing the demo's own "whole map" button (`#btn-city`) fixes that.
- **Duplicate chrome.** Inside the page the demo's title and back button repeat the site's, and the back button is cut off at this width; its mini-map covers a quarter of the frame. The page can hide them, by id, without touching the game.
- **The town can open at a place.** Every building carries its street's name (`street:publications`), and the demo's own `aoa.goTo({bounds})` moves the view to any rectangle. The page works out the rectangle from a street's buildings, so it follows the CV as it grows. Tested for six places. If the demo drops this, the town opens on its usual view.
- **The town is a CV, the text is about projects.** Said nowhere today, so the two halves read as different things even on one page (audit finding 1).

## Second audit (Fable, 23 Dec, of the four-place carousel) and what changed

Verdict: "Better than v1 and it reads as one thing, but not ready." All seven should-fix points are in step 1.1 and the `v2-` mockups: a real "Walk in here" button on every slide; sharper pictures; each shot reframed so its subject and street name are whole; a solid caption strip; the site's own arrows; separate 4:3 phone shots, where only a tap opens the town and a swipe never does; and the town opening at the same place and size as the picture. It picked the same four places.

## First audit (Fable, 23 Dec, of the first draft) and what changed

Findings 1-3, 5, 6 and 9 still apply. 4, 7 and 8 were about a single still and the concept art, which B2 replaced.

Verdict: "Right direction, not ready to build"; it agreed with B1 (a) and B2 (a). 

| # | Finding | Answer |
| --- | --- | --- |
| 1 blocker | The text explained a different town from the one above it | Heading "How the game works", opening line that ties the CV town to the full game (1.2) |
| 2 blocker | No designed way back from the full window | The demo's own back button becomes "Back to page" and closes it (1.1, 1.4) |
| 3 | Open frame too short for popups | 790 x 527 (3:2), shorter on small laptops so the button stays in view; "Fill the window" gives popups more room there (1.1) |
| 4 | Jump and blank wait between picture and live town | Matching still, "Loading the town…", 200 ms fade (1.1) |
| 5 | Three full-screen controls, stale caption | One centered caption with a closed and an open text; "Fill the window" only when open (1.1) |
| 6 | Button style not specified | Specified in 1.1 |
| 7 | Button below the fold on small laptops; long lead | Two-sentence lead, centered button; visible at 1366 x 768 in the mockup (y 514-561) |
| 8 | Picture crops cut the agents' cards; captions did not point | Two crops, captions that point (1.2) |
| 9 | Two links to one page in a sentence | One link each (1.3) |
| nits | Closing rule, corners, empty toolbar, phone still, odd copy | Taken. "demo" in the phone title is the game's own text: noted for its project |

Two changes to the audit's advice: its decay caption said fog marks stale work, which nothing in the game's text supports, so Michael's own sentence stays, plus the cracked wall. And on phones the town keeps its own opening view (close on the town hall), because the whole town is too small to read there.

## Documents to update in the final step

- `AGENTS.md`: Age of Agents page notes (town frame, remaking the four pictures, which demo ids it relies on, no page links to `demo/`), and `tools/town_check.py` under Build and check.

## Risks and notes

- **The game can rename its buttons.** The page hides parts of the demo by id. If an id changes, the extra button shows again; nothing breaks. `town_check.py` reports it.
- **If the demo is missing at a deploy** the button must not open an empty box: the script checks the frame loaded the town and otherwise brings the carousel back with a short note.
- **Without JavaScript** each slide's button is a plain link to `demo/`.
- **Conflicts with row #5:** `index.rst`, `Projects/projects.rst`, `conf.py`, `AGENTS.md`. Order keeps them safe; each edits its own lines.
- **Later, in the game's own project (not needed here):** an "embedded" mode in the demo would replace the hiding by id.

## Steps

### Step 1.1 — Town frame: open in place, full window, links

- **Change**: `_static/js/town-frame.js`, loaded from `conf.py`, does nothing on pages without `.aoa-town`. A press on a slide's picture or button replaces the carousel with the live demo in the same box, moved to that slide's street. While inline it hides the demo's game title, back button and mini-map (the subtitle stays, without its leading dot); sends the demo's site links to the whole window; and leaves the plain wheel to the page. The same frame grows to the full window and back; touch screens go straight to the full window. If the town does not load, the carousel comes back with a short note. Focus moves into the frame on open and returns to the slide on close; the frame has a title. `.aoa-*` styles in `custom.css`, existing colors only.
  - *Frame*: full text width, height `min(527px, 100vh - 20rem)` and at least 400 px, the same closed and open, so the button shows without scrolling at 1366 x 768, 4 px corners. On open, it scrolls to just under the page header.
  - *Slides*: picture, then a solid white strip at least 58 px tall with the place in bold and one clause on the left, and a "Walk in here" button on the right (`#346BE0`, white text, weight 600, 4 px corners, at least 44 px tall; hover and focus `#b34e02` with a visible ring). The site's own chevron arrows with a white outline; dots under the frame. On phones no arrows, just swipe; strips are equally tall.
  - *Pictures*: `Media/images/AgeOfAgents__<place>.webp` and `__<place>-phone.webp` (4:3), taken from the live demo by `tools/town_check.py --shoot`, about 1600 px wide, each framed with its building or street name whole and nothing important in the outer 60 px. Remade by the same command when the CV town changes; the live town is always current.
  - *Opening*: the pressed button reads "Loading the town…" until the map is ready, then a 200 ms fade (none with reduced motion).
  - *Way back*: in the full window the demo's own back button reads "← Back to page" ("← Page" on phones) and closes it; Escape and browser Back do the same, back to the same spot. No second button over the map.
  - *Caption*: one centered line. Closed: "Opens here in the page (about 9 MB)." (phones: "Opens over the whole screen (about 9 MB)."). Open: "Drag to move. Pinch, or hold Ctrl and scroll, to zoom." and a "Fill the window" button in the `.media-demo-toggle` style.
- **Verify**: `tools/town_check.py` (step 1.4) written first, run red against the current page, then green.
- **Commit**: `feat(step 1.1): open the Age of Agents town inside its page`

### Step 1.2 — Page rewrite around the town

- **Change**: `AgeOfAgents/index.rst`, in this order (draft wording, Michael's to edit at 1.5):
  1. Title, then: "Age of Agents is a game I am building that draws research work as a living town. The town below is my CV: each street is a section, and each building is a job, degree, paper or project."
  2. The town frame with four slides: "**Town hall**: who I am and what I study"; "**Research appointments**: where I have worked, from undergrad to the Liberti Lab"; "**Publications**: a monument for each paper, a fenced plot for each one in preparation"; "**Creative Quarter**: games, apps, ceramics and stickers". Each picture has alt text.
  3. `How the game works`: "The town above is built from my CV. The full game builds one from each research project's real files, commits and dates:", then today's four bullets, word for word.
  4. "I use it to keep track of..." with the pre-release sentence, "Tools used:", "Return to top" and the closing rule, as today.

  The "Demo" section, its screenshot and the concept-art slides go; the art in `_static/ageofagents/` moves to `unused-media/`. `Media/images/AgeOfAgents__demo.png` stays for the Projects page.
- **Verify**: `python3 tools/build_check.py` 0/0; `python3 tools/a11y_check.py` 0; `page_weight.py` under 5 MB; screenshots at 1440, 820 and 390 px.
- **Commit**: `content(step 1.2): make Age of Agents one page around the playable town`

### Step 1.3 — Ways in

- **Change**: the homepage Latest line and the Projects entry link to `/AgeOfAgents/` only; the Projects picture opens the page, not `demo/`. One link per sentence: "Open the demo" becomes plain text, "where you can walk through my CV as a town".
- **Verify**: `grep -rn "demo/" index.rst Projects/projects.rst` finds nothing; build check 0/0.
- **Commit**: `content(step 1.3): point every Age of Agents link at the one page`

### Step 1.4 — Browser check of the town frame

- **Change**: `tools/town_check.py` (Playwright, run by hand like `page_weight.py`), on a build with the demo copied in: nothing from `demo/` loads before the press; each of the four slides opens the town at its own place; a swipe or an arrow never opens it; plain wheel scrolls the page; a site link leaves the frame; the frame's size does not change on opening; a popup's first paragraph is readable at 1440 x 900; the slide's button is visible without scrolling at 1366 x 768; full window keeps state and closes by the back button, Escape and browser Back; phone opens full window and closes back to the same spot; a missing demo brings the carousel back.
- **Verify**: prints `TOWN CHECK: n/n`; fails when the script is removed.
- **Commit**: `test(step 1.4): check the town frame in a browser`

### Step 1.5 — Owner's look

- **Change**: screenshots (desktop closed, open, popup, full window; phone closed and open) and the wording to Michael on one card; apply his edits.
- **Verify**: his yes, quoted in the Note.
- **Commit**: `content(step 1.5): apply Michael's edits`

### Step 1.6 — Documentation

- **Change**: `AGENTS.md` as listed above.
- **Verify**: the notes match the page, the script and the check.
- **Commit**: `docs(step 1.6): note the one-page Age of Agents and its town check`

## Launch prompts

(see Next launch above)

## Progress log

- 23 Dec, 20:48: Michael said yes to look and wording; Stage 1 done, merged with PR 26.
- 23 Dec, 19:35: approved by Michael, before #5.
- 23 Dec, 19:24: B2 answered in Michael's words; plan, mockups and audit redone for the four-place carousel.
- 23 Dec, 05:07: B1 (a).
- 23 Dec, 05:12: Fable audit answered, mockups redrawn.
- 23 Dec, 05:00: drafted; mockups and browser probes made, nothing on the site changed.
