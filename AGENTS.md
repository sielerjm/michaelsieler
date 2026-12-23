# Agent instructions — michaelsieler.com

Sphinx Book Theme personal site (`.rst` sources, published by GitHub Pages at `www.michaelsieler.com`). Match existing page patterns; do not invent a parallel layout.

Do not edit `Archive/`, `_build/`, or `.venv`. `Archive/` is kept in git but left out of the build (`exclude_patterns` in `conf.py`).

## Git

Every merge to `master` goes live, so work reaches `master` only through a pull request:

- **Roadmap rows** (`.claude/plans/ROADMAP.md`): a branch and a pull request per stage, merged with a merge commit by the row's own thread once the build check and the stage review pass (ROADMAP C12). A stage that waits for Michael's look or hands merges only after he answers.
- **Small jobs** (a typo, a link, a one-page tweak): a branch, `python3 tools/build_check.py`, a pull request; no plan and no roadmap row.
- Short, sentence-case, why-focused commit messages. Plan steps use the plan's own `type(step n): ...` messages, and fixes asked for by a stage review start with `audit:`, so the reviews' yield can be counted.
- Do not commit `_build/`, `.venv`, `.env`, Office lockfiles, or secrets
- Do not force-push

## Build and check

- Build locally: `pip install -r requirements.txt`, then `make html` (output in `_build/html`).
- Before every commit that changes a page, run `python3 tools/build_check.py`. It builds from scratch and must print `BUILD CHECK: 0 errors, 0 warnings (budget 0)`; it exits 1 on any error or on more warnings than the budget. Fix the warning rather than raising `BUDGET`.
- The **Build check** workflow runs the same check on every pull request and push to `master`, plus a link check that only reports dead outside links. **Link report** runs every second Monday and keeps one "Broken outside links" issue current.
- `python3 tools/a11y_check.py` (after the build) must print `A11Y CHECK: 0 images without alt, 0 contrast failures`; the Build check workflow runs it too.
- **Link previews and sitemap:** `sphinxext-opengraph` gives every page `og:` tags at `https://www.michaelsieler.com/` with the logo card `_static/social/preview-card.png` (1200 x 630); `sphinx-sitemap` writes `sitemap.xml`, named in `_extra/robots.txt`. Preview descriptions skip images and captions (`conf.py`). `conf.py` also drops the Font Awesome files `sphinxcontrib.icon` links by their build-machine path (the theme ships Font Awesome).
- **Deploy to GitHub Pages** builds every pull request and publishes every push to `master` (the weekly OpenAlex update calls it too, since the bot's push starts no workflows). After the build it runs `tools/make_redirects.py`, which writes a forwarding page at every old `/en/latest/<page>.html`; `python3 tools/redirect_check.py` must print `REDIRECTS: n/n pages` (`--live` checks the real site). The site's address is set in the repository's Settings > Pages (custom domain); `_extra/CNAME` repeats it.
- **Age of Agents demo:** after the redirects, the deploy runs `tools/fetch_demo.py --repo $DEMO_REPO` (set at the top of `deploy.yml`), which copies the game's public demo repo into `_build/html/AgeOfAgents/demo/` and writes the `/ageofagents/` forward. A missing or broken demo prints `DEMO: skipped (...)` and the site still publishes. The game refreshes the demo by running this workflow on `master`. Never commit demo files here.
- **Town check:** after a change to the Age of Agents page, its script or styles, or when the demo changes, run `python3 tools/fetch_demo.py --repo sielerjm/AgeOfAgents-demo` on a fresh build, then `python3 tools/town_check.py` (needs Playwright, about a minute); it must print `TOWN CHECK: 24/24`. Run by hand, like `tools/page_weight.py`. Where cdn.jsdelivr.net is blocked, `npm pack swiper@14`, unpack it and pass `--swiper <folder>/package`.
- Swiper is pinned to a major version (`swiper@14`) in `conf.py`; change it on purpose, and check the carousels after.

## Page template

Every content page except the homepage:

```rst
.. _<page>-top:


Page Title
==========

...content...

------

Return to `top <<page>-top_>`_.

.. raw:: html

   <hr class="docutils" />
```

`<page>` is the file name in lowercase with `_` as `-` (`experience-top`, `opha-poster2024-top`). Each label must be unique across the site. The closing rule is raw HTML because a `------` at the very end of a page is a build warning. Pages that are deliberately not in the menu (Career, Services, poster pages) start with `:orphan:` above the label.

Heading marks (underline length must be ≥ title length):

- Homepage only (`index.rst`): `#` with overline + underline
- Page title: `=`
- Sections: `-`
- Subsections: `"`

## Visual system

Palette (ColorBrewer only; do not add colors, fonts, or themes):

- Green `#1b9e77` — accents; external link text uses the darker `#137a5c`
- Orange `#d95f02` — announcement banner; current/hover/active link text uses the darker `#b34e02`
- Purple `#7570b3`
- Pink `#e7298a`
- Lime `#66a61e`
- Internal links `#346BE0`

Link text must reach WCAG AA (4.5:1 on white): use the darker link shades above, never the base hues, for any text `color:` in `custom.css`.

Theme: `sphinx_book_theme`, light mode, logo-only header. Shared styles live in `_static/css/custom.css`.

## Images and media

Always include `:alt:`.

| Context | Directive | Size | Notes |
|---|---|---|---|
| Portraits / section photos | `.. image::` or `.. figure::` | `:align: center`, `:width: 30%` | |
| Schematic figures | `.. figure::` | `:align: center`, `:width: 50%` | |
| Poster detail pages | `.. image::` | `:align: center`, `:width: 90%` | `:target:` the image itself (not a hardcoded michaelsieler.com URL). A print file over about 3 MB gets a 2400 px web copy (`<name>__2400.jpg`, as OPHA has) shown and enlarged instead; ARCS (5 MB) and IUSSI (3 MB) still show their PNGs, within budget. Caption: `Click on poster to enlarge.` plus `:download:` when a PDF exists |
| Project demos (screen recordings) | `.. raw:: html` | `.media-demo` class (300 px tall, fits a phone) | No GIFs: a WebM + MP4 pair in `_static/videos/` (about 960 px wide), `autoplay muted loop playsinline`, `poster=` a JPEG still, WebM `<source>` first. `_static/js/media-demo.js` adds a Pause / Play button under each clip and holds it still for reduced-motion visitors |
| YouTube | `.. raw:: html` | `.video-container` wrapper | |
| Local `<video>` (posters, long clips) | `.. raw:: html` | `.media-block` class | No inline `style=`. `controls preload="none"` with a `poster=` still, no autoplay, so nothing downloads until play is pressed; WebM + MP4 `<source>`s, a few MB each |

Web sizes (P02, page budget 5 MB for text pages and 15 MB for Projects and poster pages; `python3 tools/page_weight.py` checks it):

- Photos: a 1600 px display copy and a 2400 px click-to-enlarge copy in `_static/photos/`, converted to sRGB, metadata stripped. Carousel art: WebP within 1600 x 800.
- Camera and print originals are not published: they stay in git history, or in `unused-media/`, which Sphinx never copies. A file no page uses goes there (`git mv`, same path below it), not under `_static/`, which is published whole. Exception: a file under `_static/` that may be linked from outside (for example `_static/pdfs/`) stays, since moving it breaks that address.

Swiper carousels: put only slide markup in RST, and give every slide `<img>` a short `alt` that says what the picture shows. CSS/JS are global (`custom.css`, `_static/js/swiper-init.js`). Do not copy-paste Swiper `<style>`, `<link>`, or `<script>` into pages.

## Lists, tables, names

- Body bullets: `-` (not `*`)
- CV / dated entries: `.. list-table::` with `:widths: 80 20`
- Publications: `.. list-table::` with `:widths: 90 10`
- Career/Services skills: ASCII grid tables with hyphen bullets
- Own name in citation/CV rows: `**Michael J. Sieler Jr.**`

## Links and downloads

- Internal site links: relative paths (`Publications/publications.html`, `../Experience/experience.html`), not full `https://www.michaelsieler.com/...` addresses
- Email: the homepage and About Me show `mailto:hello@michaelsieler.com` (forwarded at Namecheap); the Experience CV header keeps `Michael.SielerJr@UniGe.ch`. Never put Michael's personal address on the site, in commits or in notes
- `:download:` for PDFs — CSS already adds the download icon; do not also prefix `:icon:`fa-solid fa-download``
- `:icon:`fa-solid fa-download`` only on HTML poster-page links in `Publications/publications.rst`
- Resume section heading: `Download Resume & CV`

## Page-type notes

- **Experience:** list-tables, dated right column, resume downloads at the bottom
- **Publications:** citation list-tables; Swiper at top; poster rows link to `Publications/Presentations/` pages. Peer-reviewed and preprint rows are filled by `scripts/sync_openalex_publications.py` between `OPENALEX` markers; in-prep, talks, and Other stay manual. Do not hand-edit the marked blocks.
- **OpenAlex stub:** `Publications/openalex.rst` is an orphan redirect to the live Publications page; do not add it to the homepage toctree.
- **Projects:** `:height: 300px` images, `.media-demo` demo clips; Swiper for multi-image sets; "Tools used:" hyphen lists
- **Presentations:** poster template above (90% image, click-to-enlarge, optional PDF)
- **Age of Agents:** `AgeOfAgents/index.rst` (label `ageofagents-top`), in the menu through the hidden toctree in `Projects/projects.rst`. One page: a carousel of four places in the CV town (`.aoa-town`), and pressing one opens the playable town in the same spot (over the whole screen on touch screens and narrow windows). `_static/js/town-frame.js` does this and holds each place's street and framing; its header lists the parts of the demo it relies on. `AgeOfAgents/demo/` is copied in at deploy and never built or edited here; the carousel's buttons are the only links to it (for visitors without JavaScript), so link to `AgeOfAgents/index.html` everywhere else. The four pictures, `_static/ageofagents/<place>.webp` and `<place>-phone.webp`, are taken from the demo: when the CV town changes, run `python3 tools/town_check.py --shoot`, look at them, and check the alt texts still fit. The Projects page shows the demo's own screenshot, committed at web size as `Media/images/AgeOfAgents__demo.png`; the deploy swaps in the demo's newer copy. Do not link the game's own repository (private).
- **Homepage:** unique `#` title ("Welcome!"), 30% photo, hidden toctrees; its browser tab alone reads "Michael Sieler: microbiome scientist" (`htmltitle` block in `_templates/layout.html`), other tabs stay `<page> — Michael Sieler` — do not add Career/Services to the nav unless asked
