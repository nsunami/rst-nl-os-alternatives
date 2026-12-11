# RST-NL Meet-Up 2026 — Open Source Alternatives

A static summary site for the **2026-11-19 RST-NL Meet-Up: Open Source Alternatives To Proprietary Software**, held at the Netherlands eScience Center.

- **Summary page:** synthesis of the session and a card-based cross-group swap overview, plus lessons and sources.
- **Group pages:** full normalized tables from the four published group outputs, with trade-offs, interoperability, reproducibility and source notes.
- **Original PDFs:** in `sources/`, with attribution.

Source record: [10.5281/zenodo.25015871](https://doi.org/10.5281/zenodo.25015871) · Licence: CC BY 4.0.

## Project layout

```
.
├── index.html                 # generated summary page
├── groups/                    # generated per-group pages
│   ├── group-1-ssh.html
│   ├── group-2-lsh-nes.html
│   ├── group-3-nes.html
│   └── group-4-mixed.html
├── assets/
│   ├── style.css
│   ├── app.js                 # progressive enhancement only
│   ├── favicon.svg
│   └── fonts/                 # Work Sans / Open Sans (SIL OFL)
├── data/
│   ├── event.py               # event details, definitions, policy, resources, next steps
│   ├── group1.py … group4.py  # normalized group content
│   ├── groups.py              # aggregates the four groups
│   ├── icons.py               # local SVG icon data (Simple Icons + custom category icons)
│   ├── links.py               # official website URLs for every named tool
│   ├── wikidata.py            # Wikidata item IDs for every named tool
│   └── swaps.py               # curated cross-group swap list
├── sources/                   # original PDFs (CC BY 4.0)
├── build.py                   # stdlib-only renderer + link checker
├── .nojekyll                  # GitHub Pages: serve the generated HTML as-is
└── README.md
```

## Build

Requires Python 3.12+ (no third-party packages).

```bash
python3 build.py
```

The script:

1. validates the content (unique slugs, required fields, source PDFs present),
2. renders `index.html` and the four group pages,
3. checks every internal `href`/`src`,
4. prints the row counts.

## Preview locally

```bash
python3 -m http.server 8000
```

Then open <http://localhost:8000/>.

## Editing content

- **Event text, definitions, policy, resources, next steps:** `data/event.py`.
- **A group's tables and notes:** the corresponding `data/groupN.py`.
- **The curated summary table:** `data/swaps.py`.
- **Wikidata identifiers:** `data/wikidata.py`. Every tool name in the tables must
  map to a QID there, or be recorded in `WIKIDATA_GAPS` with a reason; `build.py`
  fails otherwise. Keys use the same normalisation as `data/icons.py`.
- **Tool website links:** `data/links.py`. Every tool name must map to an official
  URL in `TOOL_URLS`, or be recorded in `LINK_GAPS` with a reason; `build.py`
  fails otherwise. Tool names are linked in both the group tables and the swap
  cards. A row's `source` remains its citation, not its homepage. URLs were
  reviewed from Wikidata's `P856` on 2026-12-11; update the file when a project
  moves.
- **Presentation:** `assets/style.css`.
- **External links:** `http(s)` links open in a new tab; this is applied by
  `external_attrs()` in `build.py`. Internal links, `mailto:` links and PDF
  downloads stay in the current tab.

Each alternative row supports:

```python
{
    "proprietary": "SPSS",
    "alternative": "JASP",
    "tradeoffs": "Point-and-click; fewer specialised procedures.",
    "interop": "SPSS, SAS, Stata, Excel, CSV",
    "repro": "Save .jasp project, settings and R syntax",
    "source": "https://jasp-stats.org/",
    "flag": "Optional source note, shown as a visible 'note' pill.",
}
```

Use `""` for missing values; the renderer shows a dash and hides columns that are almost entirely empty. Set `gap: True` on a summary row when no alternative was identified.

Icons are looked up automatically from each tool name (alternative or proprietary). Add new brands to `data/icons.py` (or let them fall back to a monogram).

### Accuracy rules used here

- The site is an independent, community-made summary. It is not affiliated with, endorsed by, or reviewed by RST-NL or the Netherlands eScience Center; this disclaimer is shown on the index page and in the footer of every page.
- Everything is traceable to the record's six files; the site does not invent replacements.
- Tool-name links point to official project or vendor websites recorded in `data/links.py`; categories, unnamed items and OS families stay unlinked.
- Placeholder text in the source (`Lorem Ipsum`, `[Team name]`, empty "Our findings" sections) is marked, not filled in.
- Ambiguous source entries (`Whisper` listed as proprietary, `VectorCraft`, `Snellius (?)`, the “Audio / Black Box” line) are preserved or flagged as recorded; `GraphPad Prism` and `Microsoft Outlook` are recorded as gaps because the source table has no alternative for them.
- Only the two organisers named in the record are named; participants are anonymised in the source.

## Design

The visual language is adapted from [researchsoftwaretraining.nl](https://researchsoftwaretraining.nl/):

- Work Sans for headings/navigation, Open Sans for body copy
- coral `#fc4c59` primary, teal `#82b0bf` secondary, ice `#e6f4f8`, slate `#254154`
- square cards/buttons, photo-led hero, dark slate footer
- darker coral/teal shades for small text so the palette stays AA-readable

Assets are local: Work Sans and Open Sans WOFF2 files in `assets/fonts/`. No external font or image requests.

## Icons

- **Brand glyphs** come from [Simple Icons](https://simpleicons.org/) (the collection is CC0 1.0). Individual marks may carry their own licences (for example, the R logo is CC BY-SA 4.0) and remain trademarks of their respective projects; they are used here only to identify those projects.
- **Category icons** are original MIT-licensed line icons drawn for this site.
- **Proprietary tools** use the same system in grey. Simple Icons no longer carries Microsoft, Adobe, SPSS, MATLAB, Stata, SAS, NVivo, Atlas.ti, MAXQDA, EndNote, Minitab, Alteryx, Slack, Tableau, Power BI or Windows marks, so those get short monograms (`X` Excel, `Ps` Photoshop, `SP` SPSS, `ML` MATLAB, `365` Microsoft 365, etc.).
- Tools without a usable brand mark (JASP, PSPP, Taguette, QualCoder, LabPlot, DSWizard, OpenRefine, Shotcut, XWiki, and others) get a generated monogram fallback.
- All icon paths live in `data/icons.py` and are rendered as an inline SVG sprite; there are no CDN or favicon hotlinks.

## Deploy

The generated files are plain HTML/CSS/JS. For GitHub Pages:

1. Commit the generated `index.html`, `groups/`, `assets/`, `sources/` and `.nojekyll`.
2. In the repository settings, publish from the branch root (or the folder containing `index.html`).

No Jekyll build is needed; `.nojekyll` tells Pages to serve the files as-is. If you prefer a build step, add a workflow that runs `python3 build.py` before uploading the artifact.

## Licence

- **Site content** (summaries, tables, copy): CC BY 4.0, attributed to the original record authors. See `sources/README.md`.
- **Build script, stylesheet, JavaScript and category icons**: MIT. See `LICENSE`.
- **Original PDFs** in `sources/`: CC BY 4.0, as published in the Zenodo record.
- **Work Sans and Open Sans**: SIL Open Font License 1.1.

If you reuse the summary, please cite the original record:

> Huijsmans, M., & Lekkerkerker, E. (2026). *2026-11-19 RST-NL Meet-Up: Open Source Alternatives To Proprietary Software* (Version v1). Zenodo. https://doi.org/10.5281/zenodo.25015871
