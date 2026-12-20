#!/usr/bin/env python3
"""
sync_openalex_publications.py

Fetch works for ORCID 0000-0002-8332-3408 from the OpenAlex API and splice
peer-reviewed and preprint list-tables into the live Publications page
(Publications/publications.rst), between OPENALEX:START / OPENALEX:END markers.

Input:  OpenAlex works endpoint; scripts/openalex_pdf_map.json (DOI to PDF path)
Output: the marked blocks in Publications/publications.rst (in-prep, talks, and
        Other are left unchanged)

Created by Michael Sieler
Last updated: 2026-08-13
"""

from __future__ import annotations

import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path


ORCID = "0000-0002-8332-3408"
MAILTO = "Michael.SielerJr@UniGe.ch"
OWN_NAME = "**Michael J. Sieler Jr.**"
USER_AGENT = f"michaelsieler.com OpenAlex publications sync (mailto:{MAILTO})"
PER_PAGE = 200
SKIP_TYPES = {"paratext"}
ARTICLE_TYPES = {"article", "review", "letter"}
PREPRINT_TYPES = {"preprint"}
SKIP_DOI_PREFIXES = ("10.6084/",)  # Figshare supplementary objects
SKIP_TITLE_PREFIXES = ("additional file", "supplementary")
MARKER_START = ".. OPENALEX:START"
MARKER_END = ".. OPENALEX:END"
SYNC_MARKER_START = ".. OPENALEX-SYNC:START"
SYNC_MARKER_END = ".. OPENALEX-SYNC:END"

REPO_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_RST = REPO_ROOT / "Publications" / "publications.rst"
PDF_MAP_PATH = Path(__file__).resolve().parent / "openalex_pdf_map.json"


def fetch_works() -> list[dict]:
    """Return all OpenAlex works for ORCID, following cursor pagination."""
    works: list[dict] = []
    cursor = "*"
    while cursor:
        query = urllib.parse.urlencode(
            {
                "filter": f"author.orcid:{ORCID}",
                "per-page": PER_PAGE,
                "cursor": cursor,
                "mailto": MAILTO,
            }
        )
        url = f"https://api.openalex.org/works?{query}"
        request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                payload = json.loads(response.read().decode("utf-8"))
        except urllib.error.URLError as exc:
            raise SystemExit(f"OpenAlex request failed: {exc}") from exc

        works.extend(payload.get("results") or [])
        cursor = (payload.get("meta") or {}).get("next_cursor")

    return works


def load_pdf_map() -> dict[str, str]:
    """DOI (normalized) to Sphinx :download: path relative to Publications/."""
    if not PDF_MAP_PATH.exists():
        return {}
    raw = json.loads(PDF_MAP_PATH.read_text(encoding="utf-8"))
    return {normalize_doi(doi): path for doi, path in raw.items()}


def normalize_doi(doi: str | None) -> str:
    if not doi:
        return ""
    value = doi.strip().lower()
    value = re.sub(r"^https?://(dx\.)?doi\.org/", "", value)
    return value


def normalize_title(title: str) -> str:
    lowered = title.lower()
    stripped = re.sub(r"[^a-z0-9]+", " ", lowered)
    return stripped.strip()


def work_doi(work: dict) -> str:
    ids = work.get("ids") or {}
    return normalize_doi(ids.get("doi") or "")


def work_url(work: dict) -> str:
    doi = work_doi(work)
    if doi:
        return f"https://doi.org/{doi}"
    location = work.get("primary_location") or {}
    return (location.get("landing_page_url") or "").strip()


def work_venue(work: dict) -> str:
    location = work.get("primary_location") or {}
    source = location.get("source") or {}
    return (source.get("display_name") or "").strip()


def work_year(work: dict) -> str:
    year = work.get("publication_year")
    return str(year) if year else ""


def is_own_author(name: str) -> bool:
    lowered = name.lower()
    return "michael" in lowered and "sieler" in lowered


def format_authors(work: dict) -> str:
    names: list[str] = []
    for authorship in work.get("authorships") or []:
        author = authorship.get("author") or {}
        raw = (author.get("display_name") or authorship.get("raw_author_name") or "").strip()
        if not raw:
            continue
        names.append(OWN_NAME if is_own_author(raw) else raw)
    return ", ".join(names)


def work_type(work: dict) -> str:
    return (work.get("type") or "").strip().lower()


def is_supplement(work: dict) -> bool:
    """Drop Figshare/supplementary objects that OpenAlex sometimes types as articles."""
    if work.get("is_paratext"):
        return True
    title = (work.get("display_name") or "").strip().lower()
    if any(title.startswith(prefix) for prefix in SKIP_TITLE_PREFIXES):
        return True
    doi = work_doi(work)
    return any(doi.startswith(prefix) for prefix in SKIP_DOI_PREFIXES)


def type_rank(work: dict) -> int:
    """Lower is better when choosing among duplicates (article over preprint)."""
    kind = work_type(work)
    if kind in ARTICLE_TYPES:
        return 0
    if kind in PREPRINT_TYPES:
        return 1
    return 2


def deduplicate(works: list[dict]) -> list[dict]:
    """Keep one record per DOI; if a preprint and article share a title, keep the article."""
    by_doi: dict[str, dict] = {}
    no_doi: list[dict] = []

    for work in works:
        kind = work_type(work)
        if kind in SKIP_TYPES or is_supplement(work):
            continue
        if kind not in ARTICLE_TYPES | PREPRINT_TYPES:
            continue

        doi = work_doi(work)
        if not doi:
            no_doi.append(work)
            continue
        current = by_doi.get(doi)
        if current is None or type_rank(work) < type_rank(current):
            by_doi[doi] = work

    chosen = list(by_doi.values()) + no_doi
    by_title: dict[str, dict] = {}
    for work in chosen:
        title_key = normalize_title(work.get("display_name") or "")
        if not title_key:
            continue
        current = by_title.get(title_key)
        if current is None or type_rank(work) < type_rank(current):
            by_title[title_key] = work

    return list(by_title.values())


def escape_rst_title(title: str) -> str:
    """Make a title safe inside an RST quoted hyperlink."""
    cleaned = title.replace("`", "'").replace('"', "'")
    return " ".join(cleaned.split())


def escape_rst_italic(text: str) -> str:
    return text.replace("*", r"\*")


def rst_entry(work: dict, pdf_map: dict[str, str]) -> str:
    title = escape_rst_title(work.get("display_name") or "Untitled")
    url = work_url(work)
    venue = escape_rst_italic(work_venue(work))
    authors = format_authors(work) or "*authors unavailable*"
    year = work_year(work) or "n.d."
    pdf = pdf_map.get(work_doi(work), "")

    if url:
        title_part = f'`"{title}" <{url}>`_'
    else:
        title_part = f'"{title}"'

    venue_part = f" *{venue}*" if venue else ""
    pdf_part = f" :download:`PDF <{pdf}>`" if pdf else ""
    return (
        f"   * - {title_part}{venue_part}{pdf_part}\n"
        f"\n"
        f"       - {authors}\n"
        f"     - {year}\n"
    )


def list_table(works: list[dict], pdf_map: dict[str, str]) -> str:
    rows = [rst_entry(work, pdf_map) for work in works]
    return (
        ".. list-table::\n"
        "   :widths: 90 10\n"
        "\n"
        + "".join(rows)
    )


def split_sections(works: list[dict]) -> tuple[list[dict], list[dict]]:
    articles: list[dict] = []
    preprints: list[dict] = []
    for work in works:
        if work_type(work) in PREPRINT_TYPES:
            preprints.append(work)
        else:
            articles.append(work)

    def sort_key(work: dict) -> tuple[int, str]:
        year = work.get("publication_year") or 0
        title = (work.get("display_name") or "").lower()
        return (-int(year), title)

    articles.sort(key=sort_key)
    preprints.sort(key=sort_key)
    return articles, preprints


def render_openalex_block(
    articles: list[dict],
    preprints: list[dict],
    pdf_map: dict[str, str],
) -> str:
    article_block = (
        list_table(articles, pdf_map)
        if articles
        else "No peer-reviewed works were returned by OpenAlex.\n"
    )
    preprint_block = (
        list_table(preprints, pdf_map)
        if preprints
        else "No preprints were returned by OpenAlex.\n"
    )

    section = "Peer-Reviewed Publications"
    preprint_heading = "Preprints"

    return (
        f"{section}\n"
        f"{'-' * len(section)}\n"
        "\n"
        f"{article_block}"
        "\n"
        f"{preprint_heading}\n"
        f"{'-' * len(preprint_heading)}\n"
        "\n"
        f"{preprint_block}"
    )


def render_sync_footer(synced_at: str) -> str:
    return (
        "*Peer-reviewed papers and preprints are synced automatically from* "
        "`OpenAlex <https://openalex.org/>`_ *once a week* "
        f"(`ORCID <https://orcid.org/{ORCID}>`_). "
        f"*Last synced: {synced_at} UTC.*"
    )


def extract_marked_block(page: str, start_marker: str, end_marker: str) -> str:
    start = page.find(start_marker)
    end = page.find(end_marker)
    if start == -1 or end == -1 or end <= start:
        raise SystemExit(
            f"{OUTPUT_RST} is missing {start_marker} / {end_marker} markers."
        )
    inner_start = start + len(start_marker)
    return page[inner_start:end]


def splice_marked_block(
    page: str, start_marker: str, end_marker: str, block: str
) -> str:
    start = page.find(start_marker)
    end = page.find(end_marker)
    if start == -1 or end == -1 or end <= start:
        raise SystemExit(
            f"{OUTPUT_RST} is missing {start_marker} / {end_marker} markers."
        )
    inner_start = start + len(start_marker)
    # Blank lines after the start marker and before the end marker: an RST
    # comment must end with a blank line, or docutils warns.
    return page[:inner_start] + "\n\n" + block.strip() + "\n\n" + page[end:]


def main() -> int:
    if not OUTPUT_RST.exists():
        raise SystemExit(f"Missing publications page: {OUTPUT_RST}")

    works = fetch_works()
    unique_works = deduplicate(works)
    articles, preprints = split_sections(unique_works)
    pdf_map = load_pdf_map()
    synced_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")
    block = render_openalex_block(articles, preprints, pdf_map)
    footer = render_sync_footer(synced_at)

    page = OUTPUT_RST.read_text(encoding="utf-8")
    existing_block = extract_marked_block(page, MARKER_START, MARKER_END)
    if existing_block.strip() == block.strip():
        print(
            f"No publication changes "
            f"({len(articles)} articles, {len(preprints)} preprints)."
        )
        return 0

    page = splice_marked_block(page, MARKER_START, MARKER_END, block)
    page = splice_marked_block(page, SYNC_MARKER_START, SYNC_MARKER_END, footer)
    OUTPUT_RST.write_text(page, encoding="utf-8")
    print(
        f"Updated {OUTPUT_RST.relative_to(REPO_ROOT)} "
        f"({len(articles)} articles, {len(preprints)} preprints)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
