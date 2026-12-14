#!/usr/bin/env python3
"""Build the static RST-NL meet-up summary site.

Usage:
    python3 build.py

The script uses only the Python standard library. It reads EVENT, GROUPS and
SWAP_GROUPS from the ``data`` package, renders ``index.html`` and one page per
group under ``groups/``, then checks every internal link.
"""

from __future__ import annotations

import html
import re
import sys
from pathlib import Path

from data import EVENT, GROUPS, SWAP_GROUPS
from data.icons import (
    ALTERNATIVE_ICONS,
    BRAND_ICONS,
    CATEGORY_ICONS,
    PROPRIETARY_ICONS,
    PROPRIETARY_MONOGRAMS,
)
from data.links import LINK_GAPS, TOOL_URLS
from data.wikidata import WIKIDATA_GAPS, WIKIDATA_IDS

ROOT = Path(__file__).resolve().parent

# ---------------------------------------------------------------------------
# Small helpers
# ---------------------------------------------------------------------------


def esc(value: object) -> str:
    return html.escape(str(value if value is not None else ""), quote=True)


def is_blank(value: object) -> bool:
    return str(value or "").strip() in {"", "—", "-"}


def external_attrs(url: str) -> str:
    """Return target/rel attributes for external http(s) links.

    Internal links, local PDFs and mailto: links stay in the current tab.
    """
    if str(url or "").strip().startswith(("http://", "https://")):
        return ' target="_blank" rel="noopener"'
    return ""


def cell(value: object) -> str:
    if is_blank(value):
        return '<span class="dash">—</span>'
    return esc(value)


def source_link(url: str) -> str:
    url = (url or "").strip()
    if not url:
        return '<span class="dash">—</span>'
    if url.startswith("mailto:"):
        label = url[7:]
    elif url.startswith("http"):
        label = re.sub(r"^https?://", "", url).split("/")[0].removeprefix("www.")
    else:
        label = url
    return (
        f'<a class="src" href="{esc(url)}"{external_attrs(url)} title="{esc(url)}">'
        f'{esc(label)}<span aria-hidden="true"> ↗</span></a>'
    )


def flag(text: str) -> str:
    if not text:
        return ""
    return (
        f'<span class="flag" tabindex="0" role="note" '
        f'aria-label="Source note: {esc(text)}" title="{esc(text)}">note</span>'
    )


def badge(domain_class: str, text: str) -> str:
    return f'<span class="badge {esc(domain_class)}">{esc(text)}</span>'


def group_refs(numbers: list[int], base: str = "") -> str:
    links = []
    for number in numbers:
        group = GROUPS[number - 1]
        links.append(
            f'<a class="group-ref {group["domain_class"]}" href="{base}groups/{group["slug"]}.html" '
            f'title="Group {number}: {esc(group["label"])}">G{number}</a>'
        )
    return f'<span class="group-refs">{"".join(links)}</span>'


def normalise_name(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", value.lower())


def split_alternatives(text: str) -> list[str]:
    """Split 'JASP, PSPP, R' / 'Apache Superset / Metabase' safely.

    Commas and ' / ' inside parentheses are kept, so 'Python (Jupyter,
    Markdown, Marimo)' stays a single item.
    """
    text = (text or "").strip()
    if not text:
        return []
    parts: list[str] = []
    buffer: list[str] = []
    depth = 0
    i = 0
    while i < len(text):
        char = text[i]
        if char == "(":
            depth += 1
        elif char == ")":
            depth = max(0, depth - 1)
        if depth == 0 and text.startswith(" / ", i):
            part = "".join(buffer).strip()
            if part:
                parts.append(part)
            buffer = []
            i += 3
            continue
        if depth == 0 and char == ",":
            part = "".join(buffer).strip()
            if part:
                parts.append(part)
            buffer = []
            i += 1
            continue
        buffer.append(char)
        i += 1
    part = "".join(buffer).strip()
    if part:
        parts.append(part)
    return parts


def base_name(part: str) -> str:
    return re.split(r"\s*\(", part, maxsplit=1)[0].strip()


def tool_url(part: str) -> str:
    """Return the registered official website for a tool label, if any."""
    return TOOL_URLS.get(normalise_name(base_name(part)), "")


def icon_for(part: str, kind: str = "alt") -> str:
    base = base_name(part)
    key = normalise_name(base)
    mapping = PROPRIETARY_ICONS if kind == "prop" else ALTERNATIVE_ICONS
    slug = mapping.get(key)
    if slug and slug in BRAND_ICONS:
        modifier = "prop-icon" if kind == "prop" else "alt-icon"
        return (
            f'<svg class="icon brand-icon {modifier}" aria-hidden="true" focusable="false">'
            f'<use href="#i-{slug}"></use></svg>'
        )
    if kind == "prop":
        letter = esc(PROPRIETARY_MONOGRAMS.get(key, base[:1].upper() if base else "–"))
        return f'<span class="icon monogram prop-mono" aria-hidden="true">{letter}</span>'
    letter = esc(base[:1].upper()) if base else "–"
    return f'<span class="icon monogram alt-mono" aria-hidden="true">{letter}</span>'


def render_tool_items(text: str, kind: str = "alt") -> str:
    parts = split_alternatives(text)
    if not parts:
        if kind == "alt":
            return (
                '<span class="alt-list"><span class="alt-item">'
                '<span class="icon monogram alt-mono" aria-hidden="true">–</span>'
                '<span class="alt-text gap-label">None identified</span></span></span>'
            )
        return ""
    items = []
    for part in parts:
        base = base_name(part)
        url = tool_url(part)
        if url:
            label = (
                f'<a class="tool-link" href="{esc(url)}"{external_attrs(url)}>'
                f'{esc(base)}</a>{esc(part[len(base):])}'
            )
        else:
            label = esc(part)
        items.append(
            f'<span class="{kind}-item">{icon_for(part, kind)}'
            f'<span class="{kind}-text">{label}</span></span>'
        )
    return f'<span class="{kind}-list">' + '<span class="tool-sep">, </span>'.join(items) + "</span>"


def render_alt_items(text: str) -> str:
    return render_tool_items(text, "alt")


def category_icon(category_id: str) -> str:
    key = category_id if category_id in CATEGORY_ICONS else "statistics"
    return (
        f'<svg class="icon cat-icon" aria-hidden="true" focusable="false">'
        f'<use href="#i-cat-{key}"></use></svg>'
    )


def render_sprite() -> str:
    symbols = []
    for key, markup in BRAND_ICONS.items():
        symbols.append(f'<symbol id="i-{key}" viewBox="0 0 24 24">{markup}</symbol>')
    for key, markup in CATEGORY_ICONS.items():
        symbols.append(f'<symbol id="i-cat-{key}" viewBox="0 0 24 24">{markup}</symbol>')
    return (
        '<svg class="icon-sprite" aria-hidden="true" focusable="false">'
        + "".join(symbols)
        + "</svg>"
    )


def section_head(eyebrow: str, title: str, intro: str = "") -> str:
    intro_html = f'<p class="section-intro">{esc(intro)}</p>' if intro else ""
    return (
        f'<div class="section-head">'
        f'<p class="eyebrow">{esc(eyebrow)}</p>'
        f"<h2>{esc(title)}</h2>{intro_html}</div>"
    )


def nav(base: str = "") -> str:
    return f"""<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="{base}index.html">
      <span class="brand-name">Open Source Alternatives</span>
      <span class="brand-sub">Meet-Up 2026</span>
    </a>
    <nav aria-label="Primary">
      <ul class="nav-list">
        <li><a href="{base}index.html">Summary</a></li>
        <li><a href="{base}index.html#group-pages">Groups</a></li>
        <li><a href="{base}index.html#swaps">Swap list</a></li>
        <li><a href="{base}index.html#cite">Sources</a></li>
      </ul>
    </nav>
  </div>
</header>"""


def footer() -> str:
    return f"""<footer class="site-footer" id="footer">
  <div class="wrap footer-grid">
    <div>
      <p class="footer-brand">Open Source Alternatives · Meet-Up 2026</p>
      <p>19 November 2026 · Netherlands eScience Center</p>
      <p class="footer-notice">{esc(EVENT["notice_short"])}</p>
      <p class="small">Summary compiled from the published materials. Source content is licensed CC BY 4.0; the build script, stylesheet and JavaScript are MIT.</p>
      <p class="small">Design language: RST-NL · fonts Work Sans / Open Sans (SIL OFL).</p>
    </div>
    <div>
      <p class="footer-heading">Cite the source</p>
      <p class="small">{esc(EVENT["citation"])}</p>
      <p class="small"><a href="{esc(EVENT["doi_url"])}"{external_attrs(EVENT["doi_url"])}>doi.org/10.5281/zenodo.25015871 ↗</a></p>
    </div>
    <div>
      <p class="footer-heading">Links</p>
      <ul class="footer-links">
        <li><a href="{esc(EVENT["record_url"])}"{external_attrs(EVENT["record_url"])}>Zenodo record ↗</a></li>
        <li><a href="{esc(EVENT["repo_url"])}"{external_attrs(EVENT["repo_url"])}>GitHub repository ↗</a></li>
        <li><a href="{esc(EVENT["rstnl_url"])}"{external_attrs(EVENT["rstnl_url"])}>RST-NL ↗</a></li>
        <li><a href="{esc(EVENT["community_url"])}"{external_attrs(EVENT["community_url"])}>RST-NL community ↗</a></li>
        <li><a href="mailto:{esc(EVENT["contact"])}">{esc(EVENT["contact"])}</a></li>
      </ul>
      <p class="small">External links open in a new tab.</p>
    </div>
  </div>
</footer>"""


def page(title: str, description: str, body: str, base: str = "") -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <meta name="color-scheme" content="light dark">
  <meta name="theme-color" content="#254154">
  <meta property="og:type" content="article">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <link rel="icon" href="{base}assets/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{base}assets/style.css">
</head>
<body>
{render_sprite()}
<a class="skip" href="#main">Skip to content</a>
{nav(base)}
<main id="main">
{body}
</main>
{footer()}
<script src="{base}assets/app.js" defer></script>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# Index page
# ---------------------------------------------------------------------------


def render_index() -> str:
    swap_rows = sum(len(category["rows"]) for category in SWAP_GROUPS)
    organisers = " · ".join(
        f'{person["name"]} ({person["affiliation"]})' for person in EVENT["organisers"]
    )
    group_links = "".join(
        f'<a href="groups/{group["slug"]}.html">Group {group["number"]} — {esc(group["domain"])}</a>'
        for group in GROUPS
    )

    hero = f"""<section class="hero">
  <div class="wrap">
    <div class="hero-copy">
      <p class="eyebrow light">{esc(EVENT["kicker"])}</p>
      <h1>Open Source Alternatives<br><em>to Proprietary Software</em></h1>
      <p class="lede">{esc(EVENT["lede"])}</p>
      <div class="hero-meta">
        <span><strong>When</strong> {esc(EVENT["date"])}</span>
        <span><strong>Where</strong> {esc(EVENT["venue"])}</span>
        <span><strong>Host</strong> {esc(EVENT["host"])}</span>
        <span><strong>Organisers</strong> {esc(organisers)}</span>
      </div>
      <div class="hero-actions">
        <a class="btn" href="#swaps">Jump to the swap list</a>
        <a class="btn ghost" href="{esc(EVENT["record_url"])}"{external_attrs(EVENT["record_url"])}>Source record <span aria-hidden="true">↗</span></a>
      </div>
    </div>
  </div>
</section>

<section class="section" id="disclaimer">
  <div class="wrap">
    <aside class="callout notice">
      <h2>{esc(EVENT["notice_title"])}</h2>
      <p>{esc(EVENT["notice"])} <a href="{esc(EVENT["record_url"])}"{external_attrs(EVENT["record_url"])}>Read the original Zenodo record <span aria-hidden="true">↗</span></a></p>
    </aside>
  </div>
</section>

<section class="section section-alt" id="swaps">
  <div class="wrap">
    {section_head(
        "The swap list",
        "What the groups would use instead",
        "A curated, de-duplicated view of the four group tables, grouped by what the software is for. Brand marks appear where available; tools without a clean mark use their initials. Proprietary tools are grey, open-source alternatives teal. “None identified” means the published tables did not record an alternative — not that none exists.",
    )}
    <nav class="group-index" id="group-pages" aria-label="Group pages">
      <span class="group-index-label">Full group tables</span>
      {group_links}
    </nav>
    <div class="swap-toolbar">
      <div class="filter-wrap">
        <label for="swap-filter">Filter the list</label>
        <input type="search" id="swap-filter" placeholder="Try “SPSS”, “QGIS”, “video”…" autocomplete="off">
      </div>
    </div>
    <p class="swap-count" id="swap-count" aria-live="polite">Showing all {swap_rows} swaps</p>
    <div class="swap-catalog">
      {render_swap_cards()}
    </div>
  </div>
</section>

<section class="section" id="lessons">
  <div class="wrap">
    {section_head(
        "What we learned",
        "The pattern behind the swaps",
        "Across four very different groups, the same trade-offs kept appearing.",
    )}
    <ol class="lesson-grid">
      {''.join(
          f'<li class="lesson"><span class="lesson-num">{i:02d}</span><div><h3>{esc(lesson["title"])}</h3><p>{esc(lesson["text"])}</p></div></li>'
          for i, lesson in enumerate(EVENT["lessons"], 1)
      )}
    </ol>
  </div>
</section>

<section class="section section-alt" id="context">
  <div class="wrap">
    {section_head(
        "Context",
        "What “open source” meant in the room",
        "The introductory deck spent time on definitions and policy, because “free”, “open” and “proprietary” are often used loosely.",
    )}
    <div class="context-grid">
      <div>
        <h3 class="subhead">Definitions used in the session</h3>
        <div class="defs">
          {''.join(
              f'<details class="def"><summary>{esc(item["term"])}</summary><p>{esc(item["text"])}</p><p class="source-line"><a href="{esc(item["source_url"])}"{external_attrs(item["source_url"])}>{esc(item["source_label"])} <span aria-hidden="true">↗</span></a></p></details>'
              for item in EVENT["definitions"]
          )}
        </div>
      </div>
      <div>
        <h3 class="subhead">Policy context</h3>
        <div class="quotes">
          {''.join(
              f'<figure class="quote"><blockquote>{esc(item["quote"])}</blockquote><figcaption>{esc(item["title"])} · <a href="{esc(item["source_url"])}"{external_attrs(item["source_url"])}>source <span aria-hidden="true">↗</span></a></figcaption></figure>'
              for item in EVENT["policy"]
          )}
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section" id="next">
  <div class="wrap">
    {section_head(
        "Keep going",
        "Resources and next steps",
        "The session ended with an open question: what happens to the list next?",
    )}
    <div class="resource-grid">
      {''.join(
          f'<a class="resource" href="{esc(item["url"])}"{external_attrs(item["url"])}><span class="resource-name">{esc(item["name"])}</span><span class="resource-text">{esc(item["text"])}</span></a>'
          for item in EVENT["resources"]
      )}
    </div>
    <div class="next-box">
      <div>
        <h3>Possible next steps</h3>
        <ol class="next-list">
          {''.join(f"<li>{esc(step)}</li>" for step in EVENT["next_steps"])}
        </ol>
      </div>
      <div class="next-contact">
        <p class="eyebrow">Get involved</p>
        <p>Want to expand the list, draft a position statement or help build open educational resources?</p>
        <p><a class="btn email" href="mailto:{esc(EVENT["contact"])}">{esc(EVENT["contact"])}</a></p>
        <p class="small muted">Or find RST-NL at <a href="{esc(EVENT["rstnl_url"])}"{external_attrs(EVENT["rstnl_url"])}>researchsoftwaretraining.nl</a>.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section-alt" id="cite">
  <div class="wrap">
    {section_head(
        "Sources",
        "Cite, reuse and check the original",
        "Everything on this site is a summary. The original group tables are in the Zenodo record and are linked below.",
    )}
    <div class="cite-grid">
      <div class="cite-box">
        <h3>Cite the record</h3>
        <p class="citation">{esc(EVENT["citation"])}</p>
        <p class="cite-actions">
          <button class="btn small" type="button" data-copy="{esc(EVENT["citation"])}">Copy citation</button>
          <a class="btn small ghost" href="{esc(EVENT["doi_url"])}"{external_attrs(EVENT["doi_url"])}>Open DOI <span aria-hidden="true">↗</span></a>
        </p>
        <p class="small muted">Published 9 December 2026 · Version v1 · Licence {esc(EVENT["license"])}.</p>
      </div>
      <div>
        <h3>Source files</h3>
        <ul class="file-list">
          <li><a href="sources/session-overview.pdf">Session overview, agenda and code of conduct</a><span>PDF</span></li>
          <li><a href="sources/group-1-ssh.pdf">Group 1 — SSH</a><span>PDF</span></li>
          <li><a href="sources/group-2-lsh-nes.pdf">Group 2 — LSH / NES</a><span>PDF</span></li>
          <li><a href="sources/group-3-nes.pdf">Group 3 — NES</a><span>PDF</span></li>
          <li><a href="sources/group-4-mixed.pdf">Group 4 — mixed</a><span>PDF</span></li>
          <li><a href="{esc(EVENT["record_url"])}"{external_attrs(EVENT["record_url"])}>All files, including the introductory deck <span aria-hidden="true">↗</span></a><span>Zenodo</span></li>
        </ul>
        <p class="small muted">The session's collaborative document listed six groups, but only Groups 1–4 deposited an output PDF. Groups 5–6 are not represented here.</p>
        <p class="small muted">Tool icons: Simple Icons (CC0 collection); individual marks may carry their own licences and remain trademarks of their respective owners, used only to identify the projects. Category icons are original MIT-licensed line icons.</p>
        <p class="small muted">Design language adapted from researchsoftwaretraining.nl. Fonts: Work Sans and Open Sans (SIL OFL).</p>
        <p class="small muted">{esc(EVENT["provenance"])}</p>
      </div>
    </div>
  </div>
</section>"""

    return page(
        "RST-NL Meet-Up 2026 — Open Source Alternatives to Proprietary Software",
        "A summary of the 19 November 2026 RST-NL co-working session on open-source alternatives to proprietary research software, with per-group tables and trade-offs.",
        hero,
    )


def render_swap_cards() -> str:
    blocks = []
    for category in SWAP_GROUPS:
        cards = []
        for row in category["rows"]:
            is_gap = row.get("gap", False)
            cards.append(
                f"""<li class="swap-card{' is-gap' if is_gap else ''}">
  <div class="swap-pair">
    {render_tool_items(row["proprietary"], "prop")}
    <span class="sr-only"> can be replaced by </span>
    <span class="swap-arrow" aria-hidden="true">→</span>
    {render_alt_items(row["alternatives"])}
  </div>
  <p class="swap-note">{esc(row["caveat"])}</p>
  <div class="swap-card-foot">{group_refs(row["groups"])}</div>
</li>"""
            )
        blocks.append(
            f"""<section class="swap-category" id="swap-{esc(category["id"])}">
  <div class="swap-category-head">
    <span class="cat-icon-wrap">{category_icon(category["id"])}</span>
    <h3>{esc(category["title"])}</h3>
    <span class="cat-count">{len(category["rows"])} {('swap' if len(category["rows"]) == 1 else 'swaps')}</span>
  </div>
  <p class="cat-blurb">{esc(category["blurb"])}</p>
  <ul class="swap-grid">{''.join(cards)}</ul>
</section>"""
        )
    return "\n".join(blocks)


# ---------------------------------------------------------------------------
# Group pages
# ---------------------------------------------------------------------------


def rows_table(rows: list[dict], columns: list[tuple[str, str]], table_class: str, caption: str) -> str:
    present = []
    for key, label in columns:
        if key in {"tool", "proprietary", "alternative", "task", "tradeoffs"}:
            present.append((key, label))
        else:
            filled = sum(1 for row in rows if not is_blank(row.get(key)))
            # Hide a column when it is almost entirely dashes. Keep it when at
            # least two rows have data and at least 10% of the table is filled.
            if filled >= max(2, len(rows) * 0.10):
                present.append((key, label))

    head = "".join(f'<th scope="col">{esc(label)}</th>' for _, label in present)
    body = []
    for row in rows:
        tds = []
        for key, label in present:
            if key == "source":
                content = source_link(row.get("source", ""))
            elif key == "tool":
                content = f'<span class="name-wrap"><span class="tool-name">{render_tool_items(row.get("tool", ""), "prop")}</span>{flag(row.get("flag", ""))}</span>'
            elif key == "proprietary":
                content = f'<span class="name-wrap"><span class="tool-name">{render_tool_items(row.get("proprietary", ""), "prop")}</span></span>'
            elif key == "alternative":
                content = f'<span class="name-wrap"><span class="alt-name">{render_alt_items(row.get("alternative", ""))}</span>{flag(row.get("flag", ""))}</span>'
            else:
                content = cell(row.get(key, ""))
            tds.append(f'<td data-label="{esc(label)}">{content}</td>')
        body.append(f"<tr>{''.join(tds)}</tr>")

    return f"""<div class="table-wrap">
  <table class="data {esc(table_class)}">
    <caption class="sr-only">{esc(caption)}</caption>
    <thead><tr>{head}</tr></thead>
    <tbody>{''.join(body)}</tbody>
  </table>
</div>"""


def render_group(group: dict, previous: dict | None, following: dict | None) -> str:
    number = group["number"]
    base = "../"

    hero = f"""<section class="page-hero {esc(group["domain_class"])}">
  <div class="wrap">
    <nav class="breadcrumb" aria-label="Breadcrumb">
      <a href="{base}index.html">Summary</a><span aria-hidden="true">/</span><span>Group {number}</span>
    </nav>
    <div class="page-hero-grid">
      <div>
        <div class="badges">
          {badge(group["domain_class"], group["domain"])}
          {f'<span class="badge subtle">{esc(group["label"])}</span>' if group["label"] != group["domain"] else ""}
        </div>
        <h1>Group {number} — {esc(group["label"])}</h1>
        <p class="lede">{esc(group["summary"])}</p>
      </div>
      <aside class="page-hero-aside">
        <p class="eyebrow">Focus</p>
        <p>{esc(group["scope"])}</p>
        <p class="small muted">Participants anonymised · {len(group["proprietary"])} tools · {len(group["alternatives"])} mappings</p>
      </aside>
    </div>
  </div>
</section>"""

    proprietary_table = rows_table(
        group["proprietary"],
        [
            ("tool", "Tool"),
            ("task", "Task / stage"),
            ("what", "What it does"),
            ("compat", "Compatibility"),
            ("repro", "Reproducibility"),
            ("source", "Source"),
        ],
        "proprietary-table",
        f"Proprietary tools logged by Group {number}",
    )

    alternatives_table = rows_table(
        group["alternatives"],
        [
            ("proprietary", "Proprietary"),
            ("alternative", "Open-source alternative"),
            ("tradeoffs", "Trade-offs / gaps"),
            ("interop", "Interoperability"),
            ("repro", "Reproducibility"),
            ("source", "Source"),
        ],
        "alternatives-table",
        f"Open-source alternatives mapped by Group {number}",
    )

    extras = ""
    if group.get("extras"):
        items = "".join(
            f'<li><strong>{esc(item["proprietary"])}</strong> <span aria-hidden="true">→</span> {esc(item["alternative"])} <span class="muted">— {esc(item["note"])}</span></li>'
            for item in group["extras"]
        )
        extras = f"""<section class="section">
  <div class="wrap">
    <h2>Also mentioned</h2>
    <ul class="extras">{items}</ul>
  </div>
</section>"""

    notes = []
    for note in group["notes"]:
        muted = any(
            marker in note["body"].lower()
            for marker in ("not filled", "lorem ipsum", "left as", "did not complete")
        )
        notes.append(
            f'<article class="note-card{" is-muted" if muted else ""}"><h3>{esc(note["heading"])}</h3><p>{esc(note["body"])}</p></article>'
        )

    previous_link = (
        f'<a class="prevnext-link" href="{previous["slug"]}.html"><span class="small muted">Previous group</span><strong><span aria-hidden="true">←</span> Group {previous["number"]} — {esc(previous["domain"])}</strong></a>'
        if previous
        else '<span></span>'
    )
    following_link = (
        f'<a class="prevnext-link next" href="{following["slug"]}.html"><span class="small muted">Next group</span><strong>Group {following["number"]} — {esc(following["domain"])} <span aria-hidden="true">→</span></strong></a>'
        if following
        else '<span></span>'
    )

    body = f"""{hero}

<div class="wrap group-body">
  <section class="section group-section" id="proprietary">
    {section_head(
        "Round 1",
        "Proprietary tools the group logged",
        "The starting list. “Reproducibility” records how the group thought the work could be rerun, not a guarantee.",
    )}
    {proprietary_table}
  </section>

  <section class="section group-section" id="alternatives">
    {section_head(
        "Round 2",
        "Open-source alternatives",
        "One row per alternative. Where the group recorded a caveat, interoperability note or reproducibility route, it is shown here.",
    )}
    {alternatives_table}
  </section>

  {extras}

  <section class="section group-section" id="notes">
    <h2>Notes from the group</h2>
    <div class="notes-grid">
      {''.join(notes)}
    </div>
  </section>

  <aside class="callout warn" id="caveats">
    <h2>Coverage &amp; caveats</h2>
    <p>{esc(group["coverage"])}</p>
  </aside>

  <section class="source-box" id="source">
    <div>
      <p class="eyebrow">Original material</p>
      <h2>Read the source</h2>
      <p class="small muted">{esc(group["source_filename"])}</p>
    </div>
    <div class="source-actions">
      <a class="btn" href="{base}{esc(group["source_pdf"])}" download>Download the PDF</a>
      <a class="btn ghost" href="{esc(EVENT["record_url"])}"{external_attrs(EVENT["record_url"])}>Zenodo record <span aria-hidden="true">↗</span></a>
    </div>
  </section>

  <nav class="prevnext" aria-label="Group navigation">
    {previous_link}
    {following_link}
  </nav>

  <p class="back-link"><a href="{base}index.html"><span aria-hidden="true">←</span> Back to the summary</a></p>
</div>"""

    return page(
        f"Group {number} — {group['label']} | RST-NL Meet-Up 2026",
        group["summary"],
        body,
        base,
    )


# ---------------------------------------------------------------------------
# Build and validation
# ---------------------------------------------------------------------------


def tool_names() -> set[str]:
    """Collect every tool name from the structured group and swap fields."""
    names: set[str] = set()
    for group in GROUPS:
        for row in group["proprietary"]:
            names.update(split_alternatives(row.get("tool", "")))
        for row in group["alternatives"]:
            names.update(split_alternatives(row.get("proprietary", "")))
            names.update(split_alternatives(row.get("alternative", "")))
        for row in group["extras"]:
            names.update(split_alternatives(row.get("proprietary", "")))
            names.update(split_alternatives(row.get("alternative", "")))
    for category in SWAP_GROUPS:
        for row in category["rows"]:
            names.update(split_alternatives(row.get("proprietary", "")))
            names.update(split_alternatives(row.get("alternatives", "")))
    return names


def validate_data() -> list[str]:
    errors = []
    slugs = set()
    for group in GROUPS:
        required = ("number", "slug", "label", "domain", "domain_class", "summary", "source_pdf")
        for key in required:
            if not group.get(key):
                errors.append(f"Group {group.get('number', '?')} is missing '{key}'")
        if group["slug"] in slugs:
            errors.append(f"Duplicate slug: {group['slug']}")
        slugs.add(group["slug"])
        if not (ROOT / group["source_pdf"]).exists():
            errors.append(f"Missing source PDF: {group['source_pdf']}")
    for category in SWAP_GROUPS:
        if not category.get("rows"):
            errors.append(f"Swap category '{category.get('id')}' has no rows")
        for row in category["rows"]:
            if not row.get("proprietary") or not row.get("caveat"):
                errors.append(f"Swap row missing proprietary/caveat in '{category.get('id')}'")
    for name in sorted(tool_names()):
        key = normalise_name(base_name(name))
        if key not in WIKIDATA_IDS and key not in WIKIDATA_GAPS:
            errors.append(f"No Wikidata ID or documented gap for '{name}' (data/wikidata.py)")
        if key not in TOOL_URLS and key not in LINK_GAPS:
            errors.append(f"No tool URL or documented gap for '{name}' (data/links.py)")
    for key, qid in WIKIDATA_IDS.items():
        if not re.fullmatch(r"Q\d+", qid):
            errors.append(f"Invalid Wikidata ID for '{key}': {qid!r}")
        if key in WIKIDATA_GAPS:
            errors.append(f"'{key}' is both mapped and listed as a Wikidata gap")
    for key, url in TOOL_URLS.items():
        if not re.fullmatch(r"https?://\S+", url):
            errors.append(f"Invalid tool URL for '{key}': {url!r}")
        if key in LINK_GAPS:
            errors.append(f"'{key}' is both linked and listed as a link gap")
    return errors


def check_internal_links(files: list[Path]) -> list[str]:
    errors = []
    ids = {
        file.resolve(): set(re.findall(r'id="([^"]+)"', file.read_text(encoding="utf-8")))
        for file in files
    }
    for file in files:
        text = file.read_text(encoding="utf-8")
        references = re.findall(r'(?:href|src)="([^"]+)"', text)
        for href in references:
            href = html.unescape(href)
            if href.startswith(("http://", "https://", "mailto:", "#")):
                if href.startswith("#") and href[1:] not in ids.get(file.resolve(), set()):
                    errors.append(f"{file.relative_to(ROOT)} → {href} (missing anchor)")
                continue
            target = (file.parent / href.split("#", 1)[0]).resolve()
            if not target.exists():
                errors.append(f"{file.relative_to(ROOT)} → {href}")
                continue
            fragment = href.split("#", 1)[1] if "#" in href else ""
            if fragment and target in ids and fragment not in ids[target]:
                errors.append(f"{file.relative_to(ROOT)} → {href} (missing anchor)")
    return errors


def main() -> int:
    errors = validate_data()
    if errors:
        print("Data errors:", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1

    (ROOT / "groups").mkdir(exist_ok=True)

    index_html = render_index()
    (ROOT / "index.html").write_text(index_html, encoding="utf-8")

    written = [ROOT / "index.html"]
    for position, group in enumerate(GROUPS):
        previous = GROUPS[position - 1] if position > 0 else None
        following = GROUPS[position + 1] if position < len(GROUPS) - 1 else None
        output = ROOT / "groups" / f"{group['slug']}.html"
        output.write_text(render_group(group, previous, following), encoding="utf-8")
        written.append(output)

    link_errors = check_internal_links(written)
    if link_errors:
        print("Broken internal links:", file=sys.stderr)
        for error in link_errors:
            print(f"  - {error}", file=sys.stderr)
        return 1

    tool_entries = sum(len(group["proprietary"]) for group in GROUPS)
    mapping_rows = sum(len(group["alternatives"]) for group in GROUPS)
    print(f"Built {len(written)} pages.")
    print(f"  {len(GROUPS)} groups · {tool_entries} tool entries · {mapping_rows} mapping rows")
    print(f"  {sum(len(c['rows']) for c in SWAP_GROUPS)} curated swap rows in {len(SWAP_GROUPS)} categories")
    print("  Internal links OK.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
