# Plan P07: Age of Agents as one page, with the town you can play in it
<!-- plan-layout: card v1 -->

- **Goal:** `/AgeOfAgents/` is one page: the playable CV town sits at the top, opens in place, and the text below explains it. No "Demo" section, no jump to a page that looks like another site.
- **Status:** draft, waiting for Michael's choices B1-B3 and his approval
- **Now:** not started
- **Next:** `1.1` Town frame, in a new chat once approved
- **Left:** 6 of 6 steps and a review, about 45 min of work plus Michael's look (manual estimate)
- **Updated:** 23 Dec, 05:12, drafted and audited
- **Roadmap:** #10 (One-page Age of Agents Stage 1), proposed; placement on the approval card

## Progress (resume here)

| Step | Status | Route | Needs | Kind | Base | Est. | Started | Finished | Active | Cost | Result | Commit | Verify | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| wait: owner answers B1-B3 and approves row #10 | waiting | | | | | | | | | | | | | cards, one at a time |
| 1.1 Town frame: open in place, full window, links | todo | T2 opus·high | approval | code | 10 min | | | | | | | | | riskiest first; probed 23 Dec |
| 1.2 Page rewrite around the town | todo | T2 opus·high | 1.1 | doc | 10 min | | | | | | | | | wording is Michael's (1.5) |
| 1.3 Ways in: homepage and Projects links | todo | T2 opus·high | 1.2 | doc | 5 min | | | | | | | | | |
| 1.4 Browser check of the town frame | todo | T2 opus·high | 1.1-1.3 | check | 5 min | | | | | | | | | |
| 1.5 Owner's look and wording yes | todo | T2 opus·high | 1.4 | check/real | 5 min | | | | | | | | | merge waits for his yes (C12) |
| 1.6 Documentation | todo | T2 opus·high | 1.5 | doc | 5 min | | | | | | | | | |
| gate: Stage 1 review | todo | independent reviewer (fable·high), stage mode | 1.6 | gate | 5 min | | | | | | | | | |

### Next launch

**#10 (P07 One-page Age of Agents Stage 1)**
New chat, `/model opus`, `/effort high`
> Model: opus · Effort: high · New thread
>
> Read CLAUDE.md, AGENTS.md and .claude/plans/ROADMAP.md first; stop if ROADMAP C1 says row #10 is not runnable. Resume plan P07 at .claude/plans/2026-12-23_P07_one-page-town.md, Stage 1 only (1.1-1.6 and its review). Merge only after Michael's yes at 1.5.

## Choices for the owner (cards, one at a time)

Mockups: project files, `age-of-agents-preview/one-page-plan/`.

- **B1 How the town opens.** **Answer (23 Dec, 05:07): (a), opens in the page when pressed.** (a, recommended) A picture of the town sits at the top with one button; pressing it makes the town playable in that same spot, with a full-window button. On a phone it opens over the whole screen, with a clear way back. Pro: one page, and nobody downloads 9 MB unless they want it. Con: one click before you can play. (b) The town is live as soon as the page opens. Pro: no click. Con: every visitor downloads 9 MB, over the 5 MB page limit Michael set in P02, and phones feel it most. (c) The button always opens the town over the whole window. Pro: the most room to explore. Con: the text disappears while you play, so it still feels a little apart.
- **B2 What happens to the concept art.** (a, recommended) The slideshow goes and its pictures sit beside the ideas they show. Pro: every picture explains something, and nothing competes with the town. Con: the page is longer on a phone and one picture (the town hall) is dropped. (b) The slideshow stays, lower down. Pro: all five pictures stay. Con: two big town pictures on one page, and most visitors see only the first slide. (c) No concept art. Pro: shortest page. Con: the page loses its best drawings of the full game.
- **B3 Approve and place it.** (a, recommended) Approve; build before row #5, which waits on the bee photos. (b) Approve; build after #5. (c) Change something first.
- **Wording** is drafted in step 1.2 and shown to Michael at 1.5.
- **Not cards (follow from his ask, 23 Dec: "I don't think the description and the demo should be separate parts of the website"):** the "Demo" heading goes; homepage and Projects links lead to the one page; `/AgeOfAgents/demo/` keeps working for anyone holding the address, but no page sends people there.

## Reference (below this line: agents read only the section of the step they are on)

<details>
<summary>Done: 1 here, 0 in history (click to open)</summary>

| Step | Status | Route | Needs | Kind | Base | Est. | Started | Finished | Active | Cost | Result | Commit | Verify | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gate: plan audit (aesthetics) | done | independent auditor (fable·high) | | gate | 5 min | | 23 Dec 04:59 | 23 Dec 05:04 | | | 2 blockers, 7 should-fix, 6 nits; all answered | | | asked for by Michael |

</details>

## Plan facts

- **Created**: 2026-12-23
- **Source**: Michael, 23 Dec: "I don't think the description and the demo should be separate parts of the website. can you build a plan with opus to refactor the page to be more seemless and run a fable audit on it for aesthetics"
- **Done when**: `python3 tools/town_check.py` prints `TOWN CHECK: n/n` on a build with the demo copied in, build check 0/0, a11y check 0, page weight within 5 MB before the button is pressed, and Michael has said yes to look and wording
- **Baseline commit**: `7cdb0d0` on `master`
- **Whole-suite verification**: `tools/build_check.py`, `tools/a11y_check.py`, `tools/redirect_check.py`, `tools/page_weight.py`
- **Estimates**: manual, no ledger (from what P06's steps actually took, 2-4 min each)
- **Writes**: `AgeOfAgents/index.rst`, `_static/js/town-frame.js` (new), `_static/css/custom.css` (`.aoa-*` only), `conf.py` (one script line), `tools/town_check.py` (new), `Media/images/AgeOfAgents__town.webp` (new), `unused-media/` (town hall art), `index.rst` (Latest line), `Projects/projects.rst` (Age of Agents entry), `AGENTS.md`

## What was found (23 Dec, tested in a browser on the built site with the live demo)

- **The demo fits in the page.** It is one self-contained file on the same address, so a frame at the page's own width (790 px on a laptop) shows the whole town and its popups.
- **Links would nest the site inside the frame.** "Back to michaelsieler.com" and each building's "Open on the site" have no target, so in a frame they load the site inside the town's box. A click handler set by the page sends them to the whole window; tested.
- **The mouse wheel gets trapped.** The map takes the wheel, so the page stops scrolling when the pointer is over it. Fix tested: plain wheel scrolls the page, pinch or Ctrl/Command + wheel zooms the map; in the full window the wheel zooms as it does today.
- **A phone cannot scroll past it.** A swipe over the map moves the map, never the page. So on touch screens the town opens over the whole screen, not inline.
- **Full window needs no second copy.** The same frame can grow to fill the window without reloading or losing your place, but the map does not re-center; pressing the demo's own "whole map" button (`#btn-city`) fixes that.
- **Duplicate chrome.** Inside the page the demo's title and back button repeat the site's, and the back button is cut off at this width; its mini-map covers a quarter of the frame. The page can hide them, by id, without touching the game.
- **The picture and the live town differ** (the demo's own screenshot has a toolbar and mini-map and is wider), so the map would jump on opening. A still shot from the demo at the frame's own size, set below the toolbar's 71 px strip, lines up exactly; tested in the mockups.
- **The town is a CV, the text is about projects.** Said nowhere today, so the two halves read as different things even on one page (audit finding 1).

## Aesthetic audit (Fable, 23 Dec) and what changed

Verdict: "Right direction, not ready to build"; it agreed with B1 (a) and B2 (a). All findings are now in the steps below, and mockups 1-6 were redrawn.

| # | Finding | Answer |
| --- | --- | --- |
| 1 blocker | The text explained a different town from the one above it | Heading "How the game works", opening line that ties the CV town to the full game (1.2) |
| 2 blocker | No designed way back from the full window | The demo's own back button becomes "Back to page" and closes it (1.1, 1.4) |
| 3 | Open frame too short for popups | 790 x 527 (3:2), capped to the window (1.1) |
| 4 | Jump and blank wait between picture and live town | Matching still, "Loading the town…", 200 ms fade (1.1) |
| 5 | Three full-screen controls, stale caption | One centered caption with a closed and an open text; "Fill the window" only when open (1.1) |
| 6 | Button style not specified | Specified in 1.1 |
| 7 | Button below the fold on small laptops; long lead | Two-sentence lead, centered button; visible at 1366 x 768 in the mockup (y 514-561) |
| 8 | Picture crops cut the agents' cards; captions did not point | Two crops, captions that point (1.2) |
| 9 | Two links to one page in a sentence | One link each (1.3) |
| nits | Closing rule, corners, empty toolbar, phone still, odd copy | Taken. "demo" in the phone title is the game's own text: noted for its project |

Two changes to the audit's advice: its decay caption said fog marks stale work, which nothing in the game's text supports, so Michael's own sentence stays, plus the cracked wall. And on phones the town keeps its own opening view (close on the town hall), because the whole town is too small to read there.

## Documents to update in the final step

- `AGENTS.md`: Age of Agents page notes (town frame, `.aoa-grid` as a layout for this page only, remaking the still, which demo ids it relies on, no page links to `demo/`), and `tools/town_check.py` under Build and check.

## Risks and notes

- **The game can rename its buttons.** The page hides parts of the demo by id. If an id changes, the extra button shows again; nothing breaks. `town_check.py` reports it.
- **If the demo is missing at a deploy** the button must not open an empty box: the script checks the frame loaded the town and otherwise puts the picture back with a short note.
- **Without JavaScript** the button is a plain link to `demo/`.
- **Conflicts with row #5:** `index.rst`, `Projects/projects.rst`, `conf.py`, `AGENTS.md`. Order keeps them safe; each edits its own lines.
- **Later, in the game's own project (not needed here):** an "embedded" mode in the demo would replace the hiding by id.

## Steps

### Step 1.1 — Town frame: open in place, full window, links

- **Change**: `_static/js/town-frame.js`, loaded from `conf.py`, does nothing on pages without `.aoa-town`. It turns the `demo/` link into a button that puts the demo in the frame; hides the demo's game title, back button and mini-map while inline (its subtitle stays); sends its links to the whole window; leaves the plain wheel to the page; grows the same frame to the full window and back, re-centering the map with `#btn-city`; on touch screens goes straight to the full window, in the demo's own opening view; puts the picture back if the town does not load. Focus moves into the frame on open and returns to the button on close; the frame has a title. `.aoa-*` styles in `custom.css`, existing colors only.
  - *Frame*: full text width, height `min(527px, 100vh - 7rem)` closed and open, 4 px corners; 4:3 on phones. On open, the frame scrolls to just under the page header.
  - *Still*: `Media/images/AgeOfAgents__town.webp`, shot from the demo at the frame's size at 2x with no toolbar or mini-map, sitting under an empty 71 px strip of the map's green. `tools/town_check.py --shoot` remakes it when the CV town changes. Projects keeps the demo's own screenshot.
  - *Opening*: the button reads "Loading the town…" over the still until the map is ready, then a 200 ms fade (none with reduced motion).
  - *Button*: "Walk through the town", centered, `#346BE0` with white text, weight 600, 2 px white border, 4 px corners, at least 44 px tall, no shadow or play symbol; hover and focus `#b34e02` with a visible ring.
  - *Way back*: in the full window the demo's own back button reads "← Back to page" ("← Page" on phones) and closes it; Escape and browser Back do the same, back to the same spot. No second button over the map.
  - *Caption*: one centered line. Closed: "Opens here in the page (about 9 MB)." (phones: "Opens full screen (about 9 MB)."). Open: "Drag to move. Pinch, or hold Ctrl and scroll, to zoom." and a "Fill the window" button in the `.media-demo-toggle` style.
- **Verify**: `tools/town_check.py` (step 1.4) written first, run red against the current page, then green.
- **Commit**: `feat(step 1.1): open the Age of Agents town inside its page`

### Step 1.2 — Page rewrite around the town

- **Change**: `AgeOfAgents/index.rst`, in this order (draft wording, Michael's to edit at 1.5):
  1. Title, then: "Age of Agents is a game I am building that draws research work as a living town. The town below is my CV: each street is a section, and each building is a job, degree, paper or project."
  2. The town frame and its caption.
  3. `How the game works`: "The town above is built from my CV. The full game builds one from each research project's real files, commits and dates. The pictures are concept art; click one to enlarge it."
  4. The four ideas with their pictures (B2 (a)), two columns (`.aoa-grid`), one below 720 px. Top row 01 and 02 at 3:2; bottom row 04 and 03 at 1600:893 from the top, which shows two whole rows of the agents' cards. Captions: "**Plans are districts**, and each step of a plan is a building going up." "**Files are buildings and goods**: data arrives by ship at the dock, and results and pipelines have their own kinds of building." "**AI agents are the townspeople**: each kind has a home, and you can watch who is building what." "**Decay is the only opponent**: stale outputs and unanswered questions wear the town down, like the cracked wall here."
  5. "I use it to keep track of..." with the pre-release sentence, "Tools used:", "Return to top" and the closing rule, as today.

  The "Demo" section and, under B2 (a), the slideshow markup go; `05-town-hall` moves to `unused-media/`. Every picture keeps its alt text and click to enlarge.
- **Verify**: `python3 tools/build_check.py` 0/0; `python3 tools/a11y_check.py` 0; `page_weight.py` under 5 MB; screenshots at 1440, 820 and 390 px.
- **Commit**: `content(step 1.2): make Age of Agents one page around the playable town`

### Step 1.3 — Ways in

- **Change**: the homepage Latest line and the Projects entry link to `/AgeOfAgents/` only; the Projects picture opens the page, not `demo/`. One link per sentence: "Open the demo" becomes plain text, "where you can walk through my CV as a town".
- **Verify**: `grep -rn "demo/" index.rst Projects/projects.rst` finds nothing; build check 0/0.
- **Commit**: `content(step 1.3): point every Age of Agents link at the one page`

### Step 1.4 — Browser check of the town frame

- **Change**: `tools/town_check.py` (Playwright, run by hand like `page_weight.py`), on a build with the demo copied in: nothing from `demo/` loads before the press; the town opens in place; plain wheel scrolls the page; a site link leaves the frame; the frame's size does not change on opening; a popup's first paragraph is readable at 1440 x 900 and 1366 x 768; the button is visible without scrolling at 1366 x 768; full window keeps state and closes by the back button, Escape and browser Back; phone opens full window and closes back to the same spot; a missing demo restores the picture.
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

- 23 Dec, 05:12: Fable audit answered, mockups redrawn.
- 23 Dec, 05:00: drafted; mockups and browser probes made, nothing on the site changed.
