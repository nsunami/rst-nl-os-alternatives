# AGENTS.md

## What this is

Static summary site for the 2026-11-19 RST-NL meet-up. A stdlib-only Python generator renders `index.html` and four `groups/*.html` pages from Python data modules. There is no framework, package manager, bundler, test suite or CI.

## Commands

- `python3 build.py` — regenerate all HTML, validate content and check internal links/anchors. Run after every content, template, CSS or asset change.
- `python3 -m http.server 8000` — preview at <http://localhost:8000/>.
- Python **3.12+** is required (`build.py` uses nested-quote f-strings). Do not add pip/npm dependencies; stdlib-only is deliberate.

## Source vs generated files

- **Never hand-edit** `index.html` or `groups/*.html`; they are generated and overwritten by `build.py`.
- Content lives in `data/event.py`, `data/group1.py`–`group4.py`, `data/groups.py`, `data/swaps.py`.
- Presentation is `assets/style.css`; progressive JS is `assets/app.js`; templates/renderers are in `build.py`.
- `sources/*.pdf` are the authoritative published outputs (CC BY 4.0). Read `README.md` before changing content or visuals; it documents provenance, accuracy rules, design and licences.
- Generated pages are part of the deliverable and should be committed; `.nojekyll` is required for GitHub Pages serving from the repo root.

## Data model

- Four groups are aggregated in `data/groups.py`. Every group needs `number`, `slug`, `label`, `domain`, `domain_class`, `summary` and `source_pdf`; `validate_data()` also enforces unique slugs, existing PDFs and non-empty swap rows.
- `data/swaps.py` is the curated summary table. `groups` are 1-based group numbers; `gap: True` means no alternative was identified. Keys: `proprietary`, `alternatives`, `groups`, `caveat`.
- Group-table rows use `tool/task/what/compat/repro/source` for proprietary tools and `proprietary/alternative/tradeoffs/interop/repro/source` for alternatives. Optional `flag` records source quirks.
- `data/wikidata.py` maps every tool name (normalised like the icon keys) to a Wikidata QID, with `WIKIDATA_GAPS` for category-style names that have no confident item. `validate_data()` fails when a tool is in neither map, so add an ID or a documented gap whenever you add a tool.
- `data/links.py` maps the same keys to official tool/vendor websites in `TOOL_URLS`, with `LINK_GAPS` for categories, unnamed items and families such as Linux. `validate_data()` fails when a tool is in neither map or a URL is not `http(s)`. `render_tool_items()` links the base name and leaves parenthetical detail as plain text, so `Python (Jupyter, Markdown, Marimo)` links only Python.
- `external_attrs()` adds `target="_blank" rel="noopener"` to every external `http(s)` link. Internal links, `mailto:` links and local PDF downloads stay in the current tab; use the helper instead of hard-coding the attributes.
- `split_alternatives()` splits combined names on commas and `" / "` outside parentheses; parentheses keep values such as `Python (Jupyter, Markdown, Marimo)` or `Open-weight model families (...)` as one item. Use that convention when adding combined values.
- Do not invent missing replacements. Preserve or flag ambiguous source entries and mark unfilled placeholders. `flag` and `gap` are the intended mechanisms; see the accuracy rules in `README.md`.

## Icons

- `data/icons.py` holds brand SVG paths, category icons, `ALTERNATIVE_ICONS`, `PROPRIETARY_ICONS` and `PROPRIETARY_MONOGRAMS`.
- Icons are emitted as one inline SVG sprite per page by `render_sprite()`. `check_internal_links()` also checks `<use href="#i-...">`; a reference without a matching symbol fails the build.
- Lookup normalises tool names (lowercase, punctuation removed). Unmatched names fall back to a monogram; add a slug to the relevant map and its path to `BRAND_ICONS` for a logo.
- The visual system is intentionally aligned with researchsoftwaretraining.nl (Work Sans/Open Sans, coral/teal/slate/ice, local fonts). Do not hotlink assets or revert to the old serif/navy theme.
- `assets/app.js` depends on `#swap-filter`, `#swap-count`, `.swap-card`, `.swap-category` and `.cat-count`. Update it whenever that markup/classes change; the build does not test JS.

## Git

- Use **Conventional Commits**: `<type>(<scope>): <summary>`; e.g. `feat(swaps): add infrastructure category`, `fix(icons): baseline-align tool labels`, `docs(agents): document conventions`.
- Useful scopes: `data`, `groups`, `swaps`, `icons`, `design`, `build`, `sources`, `docs`. Keep the summary imperative and lower-case.
- Commit regenerated `index.html` / `groups/*.html` together with the source data, template or CSS change that produced them; do not commit only one side.

## CI and deployment

- `.github/workflows/pages.yml` publishes the site to GitHub Pages on every push to `main`, and manually via **Actions → Deploy to GitHub Pages → Run workflow**.
- The `build` job runs `python3 build.py` on Python 3.12 (the full validator and link checker), then `git diff --exit-code`. A change to `data/`, `build.py` or `assets/style.css` without the regenerated pages fails the job with "committed pages are up to date" — run `python3 build.py` and commit before pushing.
- Only the public files are staged into `_site/` (`index.html`, `groups/`, `assets/`, `sources/`, `.nojekyll`); `data/`, `build.py` and the rest of the repo are not published.
- The workflow requires **Settings → Pages → Source: GitHub Actions**. Do not switch Pages back to branch deployment: the committed HTML would then be served without the build check.
- Pages URLs are project-scoped (`https://nsunami.github.io/rst-nl-os-alternatives/`), which works because every internal link is relative. Do not introduce root-absolute paths (`/assets/...`).

## Verification

- No test, lint or typecheck suite exists. The primary gate is `python3 build.py` exiting 0 with `Internal links OK.`
- After visual/JS changes, serve the site and check desktop + mobile, the swap filter (`QGIS` → 1 card, `SPSS` → 4, cleared → 40), dark mode and print. No browser automation is committed.
- `.gitignore` only covers Python caches and OS files; generated HTML is intentionally not ignored.
