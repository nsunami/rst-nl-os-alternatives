"""Event-level content for the RST-NL meet-up summary site.

All facts here come from the published Zenodo record (DOI 10.5281/zenodo.25015871)
and its six files: a 16-slide deck, the overall collaborative-document PDF and
four group-output PDFs. Editorial one-line explanations are marked in the
comments where they go beyond the source wording.
"""

EVENT = {
    "title": "Open Source Alternatives to Proprietary Software",
    "kicker": "RST-NL Meet-Up · 19 November 2026",
    "lede": (
        "A community co-working session at the Netherlands eScience Center where four "
        "groups mapped the proprietary tools researchers use every day to open-source "
        "alternatives — and documented where the swaps work, where they don't, and what "
        "to check before switching."
    ),
    "date": "19 November 2026",
    "date_iso": "2026-11-19",
    "venue": "Netherlands eScience Center · Matrix ONE",
    "host": "Research Software Training Netherlands (RST-NL)",
    "organisers": [
        {"name": "Milou Huijsmans", "affiliation": "Hogeschool Utrecht"},
        {"name": "Eva Lekkerkerker", "affiliation": "Netherlands eScience Center"},
    ],
    "doi": "10.5281/zenodo.25015871",
    "doi_url": "https://doi.org/10.5281/zenodo.25015871",
    "record_url": "https://zenodo.org/records/25015871",
    "community_url": "https://zenodo.org/communities/rst-nl",
    "rstnl_url": "https://researchsoftwaretraining.nl/",
    "repo_url": "https://github.com/nsunami/rst-nl-os-alternatives",
    "contact": "rstnl@esciencecenter.nl",
    "license": "CC BY 4.0",
    "license_url": "https://creativecommons.org/licenses/by/4.0/",
    "citation": (
        "Huijsmans, M., & Lekkerkerker, E. (2026). 2026-11-19 RST-NL Meet-Up: "
        "Open Source Alternatives To Proprietary Software (Version v1). "
        "Zenodo. https://doi.org/10.5281/zenodo.25015871"
    ),
    "definitions": [
        {
            "term": "Research software vs. software in research",
            "text": (
                "FAIR4RS (2021) distinguishes research software — source code, algorithms, "
                "scripts, workflows and executables created during or for research — from "
                "software used in research but not created with a clear research intent "
                "(operating systems, libraries, dependencies, packages, scripts)."
            ),
            "source_label": "FAIR4RS (2021)",
            "source_url": "https://zenodo.org/records/5504016",
        },
        {
            "term": "Open source software",
            "text": (
                "The Open Source Initiative's ten criteria cover open code, free "
                "redistribution, derived works, no discrimination and limited licensing "
                "restrictions."
            ),
            "source_label": "Open Source Initiative (2024)",
            "source_url": "https://opensource.org/osd",
        },
        {
            "term": "UNESCO's definition",
            "text": (
                "Software whose source code is publicly available in a timely, user-friendly, "
                "human- and machine-readable and modifiable format, under an open licence that "
                "grants others the right to use, access, modify, expand, study, create derivative "
                "works and share the software and its source code."
            ),
            "source_label": "UNESCO Recommendation on Open Science (2021)",
            "source_url": "https://unesdoc.unesco.org/ark:/48223/pf0000379949",
        },
        {
            "term": "Free software vs. open source",
            "text": (
                "The FSF notes that 'free software' and 'open source' describe almost the same "
                "range of programs but stand for different values: freedom for users versus "
                "practical advantage. FLOSS/FOSS are neutral umbrella terms. 'Free' means libre, "
                "not free beer."
            ),
            "source_label": "GNU Project (2024)",
            "source_url": "https://www.gnu.org/philosophy/open-source-misses-the-point.html",
        },
        {
            "term": "Public domain / Unlicense",
            "text": (
                "A work can be dedicated to the public domain, for example with the Unlicense, "
                "allowing copying, modification, distribution and commercial use without asking "
                "permission."
            ),
            "source_label": "Unlicense",
            "source_url": "https://unlicense.org/",
        },
    ],
    "policy": [
        {
            "title": "UNESCO Recommendation on Open Science (2021)",
            "quote": (
                "Member states are encouraged to ensure … that the scientific knowledge from "
                "publicly funded research, including scientific publications, open research data, "
                "open software, source code and open hardware, is openly licensed or dedicated to "
                "the public domain."
            ),
            "source_label": "UNESCO (2021)",
            "source_url": "https://unesdoc.unesco.org/ark:/48223/pf0000379949",
        },
        {
            "title": "NPOS 2030 ambition",
            "quote": (
                "In 2030, all researchers are optimally equipped to use, develop, share, and "
                "benefit from open research software."
            ),
            "source_label": "Nationaal Programma Open Science 2030 (2022)",
            "source_url": (
                "https://www.rijksoverheid.nl/documenten/2022/12/07/"
                "bijlage-npos-2030-ambitiedocument-en-rolling-agenda"
            ),
        },
    ],
    "resources": [
        {
            "name": "SURFspot",
            "url": "https://www.surfspot.nl/",
            "text": "Dutch education and research software catalogue — a starting point for what your institution already licenses.",
        },
        {
            "name": "Research Software Directory",
            "url": "https://research-software-directory.org/",
            "text": "Discover research software, its impact and how to cite it.",
        },
        {
            "name": "Free Software Directory",
            "url": "https://directory.fsf.org/wiki/Main_Page",
            "text": "FSF-curated directory of free software packages.",
        },
        {
            "name": "AlternativeTo",
            "url": "https://alternativeto.net/",
            "text": "Crowd-sourced alternatives by platform, licence and category.",
        },
        {
            "name": "European Alternatives",
            "url": "https://european-alternatives.eu/",
            "text": "A mix of open-source and European proprietary alternatives, suggested by Group 4.",
        },
        {
            "name": "UQ LaTeX / Overleaf guide",
            "url": "https://uqlibrary.github.io/technology-training/LaTeX/overleaf_latex.html",
            "text": "University of Queensland training material on LaTeX and Overleaf.",
        },
        {
            "name": "VU Bytes & Bites tools",
            "url": "https://ubvu.github.io/bytes-and-bites/learning_files/tools.html",
            "text": "A running list of research tools compiled by the VU University Library.",
        },
        {
            "name": "RST-NL",
            "url": "https://researchsoftwaretraining.nl/",
            "text": "The Research Software Training Netherlands network — events, community and contact.",
        },
    ],
    "next_steps": [
        "Elaborate and expand the tool lists produced in this session.",
        "Draft a position statement for knowledge institutions and/or SURF.",
        "Create open educational resources on switching from proprietary to open-source software.",
        "Organise a follow-up session in 2027, for example at DCC Spring Training Days or National Research Software Day.",
        "Get involved: contact RST-NL if you want to help take the output further.",
    ],
    "lessons": [
        {
            "title": "Collaboration is the biggest gap",
            "text": (
                "Desktop LibreOffice/Calc/Impress can replace much of Microsoft 365, but the "
                "real-time co-editing that researchers rely on is the missing piece. Nextcloud "
                "Office narrows the gap, at the cost of hosting and administration."
            ),
        },
        {
            "title": "Open source is not the same as free or drop-in",
            "text": (
                "Licences, migration, training, hosting and support all take effort. The groups "
                "also flagged products that look open but are not: Group 2 explicitly marked "
                "Obsidian as 'not open source'."
            ),
        },
        {
            "title": "Specialised features are where swaps hurt",
            "text": (
                "Qualitative analysis, advanced statistics, enterprise GIS and professional "
                "print/design workflows lose depth in their open alternatives. The trade-off is "
                "usually visible only after a real project."
            ),
        },
        {
            "title": "Reproducibility improves when work is scriptable",
            "text": (
                "Syntax files, scripts and project files (SPSS syntax, R, Python, .qgz, .knwf, "
                ".jasp) make reruns possible. GUI-only tools, screenshots and vendor instrument "
                "software are much harder to reproduce."
            ),
        },
        {
            "title": "Lock-in is infrastructural",
            "text": (
                "Lab acquisition and instrument-control software, cloud hosting and OS-specific "
                "tools are stickier than desktop apps. The NES group described vendor-provided "
                "acquisition software as a hard constraint, not a preference."
            ),
        },
        {
            "title": "Open-weight AI is a component, not a product",
            "text": (
                "Llama, Qwen, Mistral, Gemma, DeepSeek, GLM and Kimi are model families, not "
                "turnkey assistants. Capabilities depend on the model and hosting; licences vary; "
                "outputs are non-deterministic. Groups 3 and 4 treated them as building blocks."
            ),
        },
        {
            "title": "Ownership and maintenance are part of the evaluation",
            "text": (
                "Group 3 raised abandoned projects and unclear ownership — NASA code that was not "
                "labelled under a licence, and an ESA release that had to be pulled because "
                "contractors had contributed code. Licence clarity matters as much as features."
            ),
        },
        {
            "title": "This is a starting point, not a verdict",
            "text": (
                "Several tools were left unmapped, the 'Our findings' sections were largely "
                "unfilled and the Group 5–6 collaborative documents were not deposited. The "
                "output is a map of what to investigate, not a procurement decision."
            ),
        },
    ],
    # The disclaimer is site-editorial text, not content from the Zenodo record.
    "notice_title": "Unofficial community summary",
    "notice": (
        "This is an independent, community-made summary of the 2026 RST-NL Meet-Up. "
        "It is not affiliated with, endorsed by, or reviewed by Research Software Training "
        "Netherlands (RST-NL) or the Netherlands eScience Center."
    ),
    "notice_short": (
        "Unofficial community summary — not affiliated with, endorsed by, or reviewed by "
        "RST-NL or the Netherlands eScience Center."
    ),
    "provenance": (
        "This summary was compiled from the four published group PDFs and the 16-slide "
        "introductory deck. Tables were normalised for the web; placeholder text such as "
        "'Lorem Ipsum' and '[Team name]' is marked rather than filled in. No participant "
        "names are included beyond the two organisers named in the record."
    ),
}
