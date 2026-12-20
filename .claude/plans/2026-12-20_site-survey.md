# Site survey: michaelsieler.com, 20 Dec 2026

Snapshot: `a37b8d1` on `master` (last content commit 28 Oct 2026; OpenAlex bot commits weekly since).
How it was surveyed: a clean `sphinx-build -b html . out` with the pinned requirements, a headless
Chromium pass over the built pages at phone size (390 x 844), and reads of every page source,
`conf.py`, `AGENTS.md`, the workflow and the media folders. The live site itself was not reachable
from the survey machine, so findings are from the build, which Read the Docs runs the same way.

## What the site is

- Sphinx with `sphinx_book_theme` 1.3.0, reStructuredText pages, built and hosted by Read the Docs
  (`.readthedocs.yaml`, Python 3.12). Visible nav: Home, About Me, Experience, Publications, Projects,
  plus Scholar, GitHub and LinkedIn links.
- Built but kept out of the nav: Career (postdoc, internship), Services (services, consulting,
  tutoring, tutoring form), poster pages under `Publications/Presentations/`, the OpenAlex stub and
  `Archive/`.
- Automation: `.github/workflows/sync-openalex.yml` rewrites the marked blocks of
  `Publications/publications.rst` from OpenAlex every Monday 06:00 UTC (last change 30 Nov 2026).
  It works: it already replaced the 2024 Research Square preprint by its published Sci. Reports paper.
- `AGENTS.md` sets the house rules: page template, ColorBrewer palette, image sizes, no edits to
  `Archive/` or `_build/`.

## What works well

- Clear, consistent page template; content is current (Geneva postdoc, IUSSI 2026 poster, 2026 preprint).
- Publications stay current without hand edits.
- AI-crawler opt-out is in place (`_extra/robots.txt` and the layout meta tag).
- No horizontal overflow on a phone on any main page.

## Problems found, by size of impact

| # | Finding | Evidence | Plan |
| --- | --- | --- | --- |
| F1 | **The Peer Review table does not render.** Its one row has one cell but the table declares two widths, so docutils drops the whole table. | `Experience/experience.rst:176` ERROR "list-table widths do not match" | P01 |
| F2 | **The PNNL internship entry is malformed.** A nested list under "Tools used" breaks indentation, and a stray `2023–2025` line follows. | `Experience/experience.rst:129` ERROR "Unexpected indentation" | P01 |
| F3 | **`make html` does not work.** The Makefile points at `source/` and `build/`, but the sources sit at the repo root. | `Makefile` lines 8-9 | P01 |
| F4 | **21 build warnings, and nothing checks them.** Duplicate `top` labels on every page, "transition at end of document" on every page, two blank-line warnings in the OpenAlex block (written by the sync script), and broken images and toctree links in `Archive/index__05302024.rst`. No workflow builds the site before a change goes live. | `sphinx-build` log | P01 |
| F5 | **Swiper is loaded from an unpinned CDN URL** (`cdn.jsdelivr.net/npm/swiper/...`), so a new Swiper major version can change or break every carousel without any commit here. | `conf.py` `html_css_files`, `html_js_files` | P01 |
| F6 | **Projects page weighs about 55 MB on a phone.** Two GIFs (9.7 MB and 9.0 MB) and a 15 MB PNG in the carousel. | headless page-weight pass | P02 |
| F7 | **About Me weighs about 14 MB.** Full-size camera JPGs (LibertiLab.JPG 4.7 MB, MichaelGutSimulator.jpg 3.3 MB, BumblebeeQRIce.JPG 1.5 MB) shown at 30% width. | same | P02 |
| F8 | **IUSSI poster page autoplays a 58 MB video.** | `_static/videos/IUSSI_Poster2026_Heatmaps.mp4`, `autoplay` in the page | P02 |
| F9 | **About 55 MB of media is not used by any page** (e.g. the 18 MB COS showcase PNG, 12 MB Beneficial Microbes PDF, 3 PSD logo sources, a 3.4 MB redirect PDF). The repo's `.git` is 226 MB and each Read the Docs build output is about 212 MB. | reference scan of every `.rst`, template, CSS and JS | P02 |
| F10 | **13 carousel images have no alt text** (raw `<img>` tags in the Projects and Publications Swipers), and one commented figure lacks `:alt:`. | `Projects/projects.rst`, `Publications/publications.rst` | P03 |
| F11 | **Link colors are below WCAG AA contrast for text.** Green `#1b9e77` (external links) is 3.4:1 and lime `#66a61e` 3.0:1 on white; body-size text needs 4.5:1. Orange `#d95f02` is 3.8:1. | computed from the palette in `AGENTS.md` | P03 (owner decision: the palette is a house rule) |
| F12 | **No link previews and no sitemap.** No OpenGraph tags (LinkedIn and Slack show a bare link), no `sitemap.xml` for search engines. | `conf.py` extensions | P03 |
| F13 | **Some pages may be stale.** Services (tutoring, consulting) and Career pages still describe Oregon-era offerings; the one-page resume was last updated 1 Jun 2026; the commented-out "Seeking postdoctoral" banner is still in `conf.py`. Two bee photos in the local folder (`MichaelInBeeSuit.JPG`, `GregAndMichaelCatchingBumblebee.JPG`) are not in git. | page sources, `git log -- ResumeCV/` | P04 (owner content) |
| F14 | Housekeeping: `.DS_Store` files are committed; `_static/css/certificate_section.R` sits among the CSS. | tree | P01 |

## Not checked here

- The live site's response times, DNS and HTTPS (host not reachable from the survey machine).
- External link health (`sphinx-build -b linkcheck` needs open network; P01 adds it to CI, where it can run).
- How the pages look on a real phone; P02 and P03 end with screenshots for the owner's look.
