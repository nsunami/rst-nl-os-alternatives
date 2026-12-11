GROUP = {
    "number": 2,
    "slug": "group-2-lsh-nes",
    "label": "LSH / NES",
    "domain": "LSH / NES",
    "domain_class": "lsh",
    "domain_long": "Life Sciences & Health / Natural Sciences & Engineering",
    "scope": (
        "The day-to-day research stack: meetings, chat, office documents, reference "
        "management, modelling and image analysis."
    ),
    "summary": (
        "This group mapped the everyday collaboration and data-work stack rather than "
        "individual specialised packages: meetings, chat, office documents, reference "
        "management, modelling and image analysis. The output is a quick mapping rather "
        "than a detailed trade-off analysis; several tools were left unmapped, and Obsidian "
        "was explicitly flagged as not open source."
    ),
    "headline": [
        "Zoom / Teams → Jitsi / Nextcloud Talk",
        "Slack → Mattermost / Zulip",
        "EndNote → Zotero",
        "MATLAB → Python / Jupyter",
        "Image analysis → Fiji",
    ],
    "proprietary": [
        {"tool": "Zoom", "task": "Online meetings", "what": "Video meetings and webinars", "compat": "", "repro": "—", "source": ""},
        {"tool": "MATLAB", "task": "Research data analysis", "what": "Numerical computing", "compat": "", "repro": "—", "source": ""},
        {"tool": "Slack", "task": "Collaborative discussion", "what": "Team chat and file sharing", "compat": "", "repro": "—", "source": ""},
        {"tool": "Microsoft Teams", "task": "Communication, meetings", "what": "Chat, meetings and calls", "compat": "", "repro": "—", "source": ""},
        {"tool": "SnapGene", "task": "Research viewer & editor for genetic maps/vectors", "what": "Molecular biology sequence editing", "compat": "", "repro": "—", "source": ""},
        {"tool": "Microsoft Office 365", "task": "Office suite", "what": "Documents, spreadsheets, presentations", "compat": "", "repro": "—", "source": ""},
        {"tool": "COMSOL", "task": "Research simulations", "what": "Multiphysics modelling", "compat": "", "repro": "—", "source": ""},
        {"tool": "Wolfram Mathematica", "task": "Research modelling / simulations", "what": "Symbolic and numerical computation", "compat": "", "repro": "—", "source": ""},
        {"tool": "Jira", "task": "Project management", "what": "Issue and project tracking", "compat": "", "repro": "—", "source": ""},
        {"tool": "Microsoft Project", "task": "Project planning", "what": "Scheduling and resource planning", "compat": "", "repro": "—", "source": ""},
        {"tool": "DMPonline", "task": "Data management plans", "what": "Creating and storing Data Management Plans", "compat": "", "repro": "—", "source": "", "flag": "Listed in the source's proprietary table, but DMPonline is itself open source (MIT-licensed DMPRoadmap). Preserved as recorded."},
        {"tool": "Closed LLMs (Claude, Copilot, ChatGPT)", "task": "AI assistance", "what": "Writing, coding and analysis", "compat": "", "repro": "—", "source": ""},
        {"tool": "Pure", "task": "Reporting / research outputs", "what": "Collects research outputs", "compat": "Windows / macOS; AWS / Azure", "repro": "—", "source": ""},
        {"tool": "GitHub Enterprise", "task": "Version control and hosting", "what": "Code hosting and collaboration", "compat": "", "repro": "—", "source": ""},
        {"tool": "EndNote", "task": "Reference management", "what": "Literature reference manager", "compat": "", "repro": "—", "source": ""},
        {"tool": "Adobe Illustrator", "task": "Image editing / illustrations", "what": "Vector illustration", "compat": "", "repro": "—", "source": ""},
        {"tool": "Adobe Photoshop", "task": "Image editing / illustrations", "what": "Raster image editing", "compat": "", "repro": "—", "source": ""},
    ],
    "alternatives": [
        {"proprietary": "MATLAB (maybe Mathematica, COMSOL)", "alternative": "Python (Jupyter Notebook, Markdown, Marimo)", "tradeoffs": "Different ecosystem; notebooks and scripts require Python knowledge.", "interop": "", "repro": "Notebooks and scripts", "source": "https://jupyter.org/"},
        {"proprietary": "EndNote", "alternative": "Zotero", "tradeoffs": "Different collaboration and citation-style workflows.", "interop": "BibTeX, RIS, CSL, Word, LibreOffice", "repro": "Export library and attachments", "source": "https://www.zotero.org/"},
        {"proprietary": "GitHub Enterprise", "alternative": "Git, Codeberg", "tradeoffs": "Git is the tool; Codeberg is a hosting service. Enterprise features differ.", "interop": "Git", "repro": "Version history", "source": "https://codeberg.org/"},
        {"proprietary": "OneNote, Evernote", "alternative": "Obsidian (not open source)", "tradeoffs": "Explicitly flagged in the source as not open source, so this is not a true FLOSS swap.", "interop": "", "repro": "", "source": "https://obsidian.md/", "flag": "The group marked Obsidian as not open source."},
        {"proprietary": "Proprietary image analysis software", "alternative": "ImageJ / Fiji", "tradeoffs": "Different plugin ecosystem; strong for scientific image analysis.", "interop": "", "repro": "Macros and scripts", "source": "https://imagej.net/software/fiji/"},
        {"proprietary": "Proprietary operating system", "alternative": "Linux", "tradeoffs": "Some commercial software is OS-specific; check compatibility first.", "interop": "", "repro": "", "source": ""},
        {"proprietary": "Office 365 / Pages / Keynote", "alternative": "Nextcloud, LibreOffice", "tradeoffs": "LibreOffice is desktop-first; Nextcloud adds collaboration but needs hosting.", "interop": "Office formats", "repro": "", "source": "https://nextcloud.com/"},
        {"proprietary": "Slack, Teams", "alternative": "Mattermost, Zulip", "tradeoffs": "Different integrations and admin tooling; plan migration of history.", "interop": "", "repro": "", "source": "https://mattermost.com/"},
        {"proprietary": "Slack, Teams", "alternative": "Nextcloud Talk, Matrix/Element", "tradeoffs": "Self-hosted options; feature set and federation vary.", "interop": "", "repro": "", "source": "https://element.io/"},
        {"proprietary": "Cloud providers", "alternative": "Snellius (?)", "tradeoffs": "National HPC service, not an open-source replacement; recorded with a question mark.", "interop": "", "repro": "", "source": "https://www.surf.nl/en/dutch-national-supercomputer-snellius", "flag": "Tentative source entry; not an open-source alternative to cloud hosting."},
        {"proprietary": "DMPonline", "alternative": "DSWizard", "tradeoffs": "Institutional templates and workflows may need rebuilding.", "interop": "", "repro": "", "source": "https://ds-wizard.org/", "flag": "The source lists DMPonline as proprietary, but its code is open source (MIT-licensed DMPRoadmap); the DCC-hosted service is free to researchers. Preserved as recorded."},
        {"proprietary": "Zoom, Teams", "alternative": "Jitsi Meet, Nextcloud Talk, Element X", "tradeoffs": "Self-hosting and recording/transcription features differ from Zoom.", "interop": "", "repro": "", "source": "https://jitsi.org/"},
        {"proprietary": "Adobe Illustrator", "alternative": "Inkscape, VectorCraft", "tradeoffs": "Different UI; 'VectorCraft' is recorded as written — verify the intended tool.", "interop": "", "repro": "", "source": "https://inkscape.org/", "flag": "The tool name 'VectorCraft' is recorded as written and should be verified."},
    ],
    "notes": [
        {"heading": "Round 1 notes", "body": "Not filled in the published PDF."},
        {"heading": "Round 2 notes", "body": "Not filled in the published PDF."},
        {"heading": "Our findings", "body": "The group did not complete the findings prompts in the published PDF."},
        {"heading": "Team name", "body": "The team-name field was left as “[Team name]” in the published PDF."},
        {"heading": "Source quirks", "body": "DMPonline is listed in the source's proprietary table and mapped to DSWizard, but DMPonline is itself open source (MIT-licensed DMPRoadmap); it is preserved with a note. “VectorCraft” is recorded as written and should be verified. The cloud-hosting row points to Snellius with a question mark, which is not an open-source replacement."},
    ],
    "coverage": (
        "Jira, SnapGene, Pure, Microsoft Project and Adobe Photoshop were not mapped. "
        "COMSOL and Mathematica only appear in a parenthetical “maybe”; the closed LLMs "
        "were not mapped at all. The cloud-hosting row points to Snellius with a question "
        "mark, which is not an open-source replacement."
    ),
    "source_pdf": "sources/group-2-lsh-nes.pdf",
    "source_filename": "Group 2 - Open Source Alternatives To Proprietary Software_Anon.pdf",
    "source_url": "https://zenodo.org/records/25015871/files/Group%202%20-%20Open%20Source%20Alternatives%20To%20Proprietary%20Software_Anon.pdf?download=1",
    "extras": [],
}
