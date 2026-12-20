# Plan P05: Move the site from Read the Docs to GitHub Pages
<!-- plan-layout: card v1 -->

- **Goal:** michaelsieler.com is served free from GitHub Pages over HTTPS at short addresses (`www.michaelsieler.com/AboutMe.html`), every old `/en/latest/...` link still lands on the right page, the weekly publications update still goes live on its own, and Michael can cancel the $5/month Read the Docs plan.
- **Status:** approved 20 Dec, 09:36 (Michael, card)
- **Now:** done: Stage 2 (row #7) finished 20 Dec; live on GitHub Pages over HTTPS, old links forward, Read the Docs cancelled and its config removed
- **Next:** close the plan (move to archive/) when the owner next tidies plans
- **Left:** nothing; plan done
- **Updated:** 20 Dec, 12:40, Stage 2 review passed, row #7 done
- **Roadmap:** #6 (GitHub Pages Stage 1), #7 (GitHub Pages Stage 2), after #1 and before #2

## Progress (resume here)

| Step | Status | Route | Needs | Kind | Base | Est. | Started | Finished | Active | Cost | Result | Commit | Verify | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

### Next launch

**#7 (P05 GitHub Pages Stage 2)**
New chat, `/model opus`, `/effort high`
> Read CLAUDE.md, AGENTS.md and .claude/plans/ROADMAP.md first; stop if ROADMAP C1 says row #7 is not runnable. First mark row #7 running as ROADMAP C11(a) says and republish the plans page (C10). Resume plan P05 github-pages at .claude/plans/2026-12-20_P05_github-pages.md, Stage 2 only (its wait rows, 2.1-2.3, gate: Stage 2 review). Read the plan's top block, then only the Reference section of the step you are on. Give Michael the Pages and DNS steps first as exact clicks, one per line in plain words, checked against GitHub's current docs, and wait for him. Then run the cutover check, get his look, and wait for his Read the Docs cancellation per G3 before removing the config. Run preflight (C2), follow the Routes and the ROADMAP Conventions, and keep the Card and the Progress table current. Close each step with plan_timing.py --close where it exists (else the skill's fallback), then plan_layout.py tidy and check, and commit by path. Run the stage review and close its gate: row the same way; python3 -I tools/check_stage_done.py .claude/plans/2026-12-20_P05_github-pages.md 2 must print STAGE 2 DONE (C11(b)). Move the finished stage with plan_layout.py history, make the State commit for row #7 (C3), merge as C12 says and republish the plans page. Stop with `REDIRECTS: n/n pages` from the live site, opening the stop message with its plain Done / Needs you / Next lines and ending with the next row's launch block.

## Choices for the owner (cards, one at a time)

- **G1 Which address is the main one.** **Answer (20 Dec, 09:29): (b), `www.michaelsieler.com` is the main address; the bare domain forwards to it.** So: `_extra/CNAME` holds `www.michaelsieler.com`, `html_baseurl` and short links use `https://www.michaelsieler.com/`, and DNS needs both the www CNAME and the apex A/AAAA records (GitHub then forwards the apex to www). (a, recommended) `michaelsieler.com` (no www); `www.michaelsieler.com` forwards to it. (b) `www.michaelsieler.com`, with the bare domain forwarding.
- **G2 Old `/en/latest/...` links** **Answer (20 Dec, 09:29): (a), forward every old address to the same page.** (shared on LinkedIn, in papers, in search results). (a, recommended) A small forwarding page for every old address, so each old link opens the same page at its new address. (b) Only the homepage forwards; other old links show "page not found".
- **G3 When to cancel Read the Docs.** **Answer (20 Dec, 09:31): (a), a week after the switch.** (a, recommended) A week after the switch, once every page and old link is checked live; Read the Docs keeps serving as a fallback until then. (b) Right after the switch.
- **Placement** (approval card): (a, recommended) right after #1, before the faster-pages rows: it saves the fee soonest, and it settles the final addresses that P03's link previews and P04's address step depend on. (b) Last, after #5.
- **Not a choice, a fact to weigh:** if the $5/month is Read the Docs' ad-free option, you could also stop paying and stay on its free plan, which shows a small ad on every page. GitHub Pages is free with no ads.

## Reference (below this line: agents read only the section of the step they are on)

<details>
<summary>Done: 13 here, 0 in history (click to open)</summary>

| Step | Status | Route | Needs | Kind | Base | Est. | Started | Finished | Active | Cost | Result | Commit | Verify | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| wait: owner answers G1-G3 and approves rows #6-#7 | done | | | | | | 20 Dec 09:30 | 20 Dec 09:36 | | | G1 (b) www, G2 (a), G3 (a), placed after #1 | | cards | |
| 1.1 Deploy workflow: build and publish to GitHub Pages | done | T2 opus·high | approval | code | 60 min |  | 20 Dec 09:41 | 20 Dec 09:50 |  |  | clean | 546ea19 | YAML parses; CI on the stage PR | deploy skipped (not failed) until Pages is on with GitHub Actions as source |
| 1.2 Site files for Pages: CNAME, .nojekyll, base URL, short links | done | T2 opus·high | 1.1 | code | 40 min |  | 20 Dec 09:50 | 20 Dec 10:00 |  |  | clean | 556f133 | build check 0/0; CNAME and .nojekyll built; en/latest grep clean | README logo now a repo path; html_baseurl keeps Read the Docs' own address while it still builds |
| 1.3 Old-address redirects for every page | done | T2 opus·high | 1.2 | code | 60 min |  | 20 Dec 10:00 | 20 Dec 10:15 |  |  | clean | 08965d0 | REDIRECTS: 17/17 pages; 16/17 and exit 1 with one stub removed; --live against a local server 17/17; browser keeps #section | also /en/ forwards home; PDFs and images at old addresses are not forwarded |
| 1.4 Weekly publications update also redeploys | done | T2 opus·high | 1.1 | code | 30 min |  | 20 Dec 10:15 | 20 Dec 09:45 |  |  | clean | bfda5fc | manual sync run on the branch (run 50603196562): bot pushed c3981c9, deploy built c3981c9, 0/0, deploy skipped (Pages off) | a manual run always redeploys; deploy takes the pushed commit as ref |
| 1.5 Documentation | done | T1 doc-sync (sonnet·medium) | 1.3, 1.4 | doc | 20 min |  | 20 Dec 09:46 | 20 Dec 09:50 |  |  | clean |  | Read the Docs grep shows only the transition notes |  |
| gate: Stage 1 review | done | independent reviewer (fable·high), stage mode | 1.5 | gate | 15 min |  | 20 Dec 09:50 | 20 Dec 10:05 |  |  | pass with fixes |  | fable·high reviewer: 0 blockers; fixed branch-tip deploy ref, master-only deploy, no PR artifact upload, 404 forwarding for PDFs/images/en/stable, query kept, --base normalised; custom-domain click noted for Stage 2 |  |
| wait: owner turns on Pages and changes DNS (exact clicks given) | done | | Stage 1 merged | | | | 20 Dec 09:52 | 20 Dec 10:01 | | | Pages source GitHub Actions; custom domain www.michaelsieler.com; Namecheap: 4 A + 4 AAAA for @, CNAME www to sielerjm.github.io | | first Pages deploy run 50604190823 ok; deployment 8701877341 reports http://www.michaelsieler.com/ | |
| 2.1 Cutover check: HTTPS, every page, every redirect | done | T2 opus·high | wait: DNS | check/real | 45 min | | 20 Dec 10:05 | 20 Dec 11:08 | | | clean | | https://www.michaelsieler.com/ 200 server GitHub.com, cert Let's Encrypt YR2 for www.michaelsieler.com (to 20 Mar 2027); https://michaelsieler.com/ 301 to www; `redirect_check.py --live` REDIRECTS: 17/17 pages; 17/17 pages 200; browser: old page link keeps #anchor, old PDF link forwards to the PDF (200) | DNS records were first saved on mjsieler.com by mistake (moved 10:34); GitHub's checker needed Remove + re-add of the custom domain. Done-when (3) rests on Stage 1's sync run; Monday's weekly run is the first live one (a manual run from here was blocked) |
| 2.2 Owner's look on the live site | done | T1 sonnet·medium | 2.1 | check/real | 15 min | | 20 Dec 11:08 | 20 Dec 11:23 | | | clean | | Michael, 11:23: "site looks good" | he asked to drop the Experience page's Peer Review section (a separate small job, not this plan) |
| wait: owner cancels the Read the Docs plan (after G3's waiting period) | done | | 2.2 | | | | 20 Dec 11:23 | 20 Dec 12:23 | | | cancelled the same day, not after a week (Michael's call): Gold $5/mo shows Canceled, ends 20 Dec 2026, no charges scheduled | | his screenshot | G3 had said a week; he chose to cancel once the live site checked out |
| 2.3 Remove Read the Docs config and wording | done | T1 sonnet·medium | 2.2 | code | 20 min | | 20 Dec 12:25 | 20 Dec 12:35 | | | clean | 1178429 | build check 0/0; canonical link https://www.michaelsieler.com/AboutMe.html; REDIRECTS: 18/18 pages (local) | also dropped the READTHEDOCS_CANONICAL_URL fallback in conf.py; remaining mentions describe old addresses (make_redirects.py) or commented-out theme lines |
| gate: Stage 2 review | done | independent reviewer (fable·high), stage mode | 2.3 | gate | 15 min | | 20 Dec 12:36 | 20 Dec 12:40 | | | pass with fixes | | fable·high reviewer: 0 blockers; build check 0/0, REDIRECTS: 18/18 pages live, no READTHEDOCS use left; 4 minor bookkeeping fixes applied (roadmap Card, row #7 label and Writes, plan Left, 2.3 commit id) |  |

</details>

## Plan facts

- **Created**: 2026-12-20
- **Source**: Michael, 20 Dec 2026: "i also wonder if I need to host my site on read the docs. I pay $5 a month, and I'd prefer not to if I can"
- **Done when**: (1) `curl -sI https://www.michaelsieler.com/` returns 200, `https://michaelsieler.com/` forwards to it, with a valid certificate and is served by GitHub (`server: GitHub.com`); (2) `python3 tools/redirect_check.py --live` prints `REDIRECTS: n/n pages`, every old `/en/latest/<page>.html` reaching `/<page>.html`; (3) a manual run of the OpenAlex workflow ends with a Pages deploy; (4) Michael has looked at the live site and said yes, and has cancelled the Read the Docs plan.
- **Baseline commit**: the commit that closes the row before #6
- **Whole-suite verification**: `python3 tools/build_check.py` (from P01)
- **Facts checked 20 Dec 2026**: the repo is public, so Pages is free; Pages for a custom apex domain uses A records `185.199.108.153`, `.109.153`, `.110.153`, `.111.153` (and the matching AAAA records), or a CNAME to `sielerjm.github.io` for `www`; HTTPS comes from a free certificate GitHub requests once DNS points at it ("Enforce HTTPS" box). The built site is about 212 MB, under the 1 GB Pages limit (smaller after #2-#3). Re-check GitHub's docs before giving Michael the DNS steps.
- **Estimates**: manual, no ledger
- **Writes**: `.github/workflows/` (new deploy workflow; `sync-openalex.yml`), `conf.py` (`html_baseurl`, `html_extra_path` contents), `_extra/CNAME`, `_extra/.nojekyll`, `tools/make_redirects.py`, `tools/redirect_check.py`, `README.md`, `AGENTS.md`, `.readthedocs.yaml` (removed in 2.3)

## Documents to update in the final step

- `README.md` (site address, how it deploys), `AGENTS.md` (Read the Docs mentions; internal-link rule stays relative)

## Risks and notes

- **Pushes by the OpenAlex bot don't start other workflows** (GitHub does not trigger workflows from pushes made with the built-in token). Step 1.4 makes the sync workflow call the deploy itself, or the weekly update would never go live.
- During the DNS switch the site can be unreachable or show a certificate warning for up to a day; Read the Docs keeps serving until DNS moves, so pick a quiet day.
- GitHub Pages cannot send real server redirects; old addresses get small HTML pages with an instant refresh and a canonical link, which search engines follow.
- Step 1.2's short links overlap P04 step 1.7: if this plan is approved, P04 step 1.7 and its Read the Docs wait row are dropped (recorded in P04).
- The domain registrar (where `michaelsieler.com` is registered) is separate; its yearly fee is unchanged.
- **Stage 2 owner clicks must include the custom domain** (Stage 1 review, 20 Dec): with "GitHub Actions" as the Pages source, `_extra/CNAME` does not set the domain; Michael types `www.michaelsieler.com` in Settings > Pages > Custom domain, then ticks "Enforce HTTPS" once the certificate is ready.
- Old links to PDFs, images and `/en/stable/` have no stub of their own: the site's `404.html` (written by `make_redirects.py`) strips `/en/<version>/` and forwards them. Row #7's live check should try one old PDF link.
- The Stage 1 PR also carries one weekly OpenAlex update (`c3981c9`, from 1.4's manual test run); it is the script's own output, the same change Monday's run would make (C8).

## Steps

### Step 1.1 — Deploy workflow

- **Change**: `.github/workflows/deploy.yml` on push to `master` and `workflow_dispatch` (plus `workflow_call` for 1.4): Python 3.12, `pip install -r requirements.txt`, `python3 tools/build_check.py`, `actions/upload-pages-artifact` of `_build/html`, `actions/deploy-pages`, with `pages: write` and `id-token: write` permissions. On pull requests it builds only.
- **Verify**: the workflow runs green on the stage PR (build job only); the artifact holds `index.html`.
- **Commit**: `ci(step 1.1): build and deploy the site to GitHub Pages`

### Step 1.2 — Site files for Pages

- **Change**: `_extra/CNAME` with the G1 address, `_extra/.nojekyll`, `html_baseurl` in `conf.py`; replace every `michaelsieler.com/en/latest/` in the repo with the short form (README logo, `conf.py`, `AGENTS.md`, pages; not `Archive/`).
- **Verify**: `_build/html/CNAME` and `_build/html/.nojekyll` exist; `grep -rn "en/latest" --include=*.rst --include=*.py --include=*.md --include=*.html . | grep -v "^./.claude\|^./Archive\|_build"` finds nothing.
- **Commit**: `build(step 1.2): add Pages files and short site addresses`

### Step 1.3 — Old-address redirects

- **Change**: `tools/make_redirects.py`, run by the deploy workflow after the build, writes `_build/html/en/latest/<page>.html` for every built page (and `/en/latest/` itself) with `<meta http-equiv="refresh" content="0; url=/<page>.html">`, a canonical link and a plain link; `tools/redirect_check.py` checks every built page has one (`--live` checks the real site).
- **Verify**: `python3 tools/redirect_check.py` prints `REDIRECTS: n/n pages`; it fails (exit 1) when one stub is deleted.
- **Commit**: `feat(step 1.3): forward every old /en/latest/ address`

### Step 1.4 — Weekly update redeploys

- **Change**: after its commit step, `sync-openalex.yml` calls the deploy workflow (`uses: ./.github/workflows/deploy.yml`) when publications changed.
- **Verify**: on the stage branch, a dry run with the commit step stubbed shows the deploy job queued; after merge, a manual run deploys.
- **Commit**: `ci(step 1.4): redeploy after the weekly publications update`

### Step 1.5 — Documentation

- **Change**: `README.md` and `AGENTS.md` per the list above.
- **Verify**: `grep -n "Read the Docs\|readthedocs" README.md AGENTS.md` shows only the transition note.
- **Commit**: `docs(step 1.5): document GitHub Pages hosting`

### Step 2.1 — Cutover check

- **Change**: none; after Michael's DNS change and "Enforce HTTPS", run `redirect_check.py --live` and fetch every page.
- **Verify**: all Done-when checks (1)-(3) pass; quote the certificate issuer and the redirect line.

### Step 2.2 — Owner's look

- **Change**: none; Michael opens the live site and two old links.
- **Verify**: his verdict.

### Step 2.3 — Remove Read the Docs config

- **Change**: delete `.readthedocs.yaml`; remove the transition note.
- **Verify**: build check passes; no file mentions Read the Docs except `.claude/` history.
- **Commit**: `chore(step 2.3): drop the Read the Docs configuration`

## Launch prompts

**#7 (P05 GitHub Pages Stage 2)**
New chat, `/model opus`, `/effort high`
> Read CLAUDE.md, AGENTS.md and .claude/plans/ROADMAP.md first; stop if ROADMAP C1 says row #7 is not runnable. First mark row #7 running as ROADMAP C11(a) says and republish the plans page (C10). Resume plan P05 github-pages at .claude/plans/2026-12-20_P05_github-pages.md, Stage 2 only (its wait rows, 2.1-2.3, gate: Stage 2 review). Read the plan's top block, then only the Reference section of the step you are on. Give Michael the Pages and DNS steps first as exact clicks, one per line in plain words, checked against GitHub's current docs, and wait for him. Then run the cutover check, get his look, and wait for his Read the Docs cancellation per G3 before removing the config. Run preflight (C2), follow the Routes and the ROADMAP Conventions, and keep the Card and the Progress table current. Close each step with plan_timing.py --close where it exists (else the skill's fallback), then plan_layout.py tidy and check, and commit by path. Run the stage review and close its gate: row the same way; python3 -I tools/check_stage_done.py .claude/plans/2026-12-20_P05_github-pages.md 2 must print STAGE 2 DONE (C11(b)). Move the finished stage with plan_layout.py history, make the State commit for row #7 (C3), merge as C12 says and republish the plans page. Stop with `REDIRECTS: n/n pages` from the live site, opening the stop message with its plain Done / Needs you / Next lines and ending with the next row's launch block.

## Completion summary

## Progress log
