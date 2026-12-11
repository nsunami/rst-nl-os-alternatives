"""Curated cross-group swap list for the summary page.

This is an editorial distillation of the four group tables, not a verbatim copy.
Rows marked with `gap: True` record where no alternative was identified in the
published materials. The full, row-by-row tables live on the group pages.
"""

SWAP_GROUPS = [
    {
        "id": "statistics",
        "title": "Statistics & data analysis",
        "blurb": "The strongest consensus across groups: R, Python and point-and-click replacements cover a lot, but advanced procedures and automation are where they fall short.",
        "rows": [
            {"proprietary": "SPSS", "alternatives": "JASP, PSPP, R", "groups": [1, 3, 4], "caveat": "JASP is friendly but has fewer specialised procedures; PSPP covers SPSS syntax only partially; R is the deepest but script-based."},
            {"proprietary": "Stata", "alternatives": "R, JASP, Jamovi", "groups": [1], "caveat": "R is the deepest; JASP and Jamovi are GUI-first with a narrower method library."},
            {"proprietary": "MATLAB", "alternatives": "GNU Octave, Python", "groups": [1, 3], "caveat": "Octave runs many MATLAB scripts; toolbox coverage and performance differ."},
            {"proprietary": "Canoco 5", "alternatives": "R 'vegan' package", "groups": [3], "caveat": "Requires R programming; no point-and-click GUI."},
            {"proprietary": "IDL", "alternatives": "GDL, Python", "groups": [3], "caveat": "Only some functions; GDL works across platforms."},
            {"proprietary": "Origin (OriginLab)", "alternatives": "LabPlot", "groups": [3], "caveat": "Scientific plotting and analysis, not a full Origin replacement."},
            {"proprietary": "SAS, Stata, MPlus, Minitab", "alternatives": "JASP (partial), PSPP (partial)", "groups": [4], "caveat": "JASP covers many common analyses and PSPP focuses on SPSS syntax; no direct replacement was identified for MPlus or Minitab."},
        ],
    },
    {
        "id": "qualitative",
        "title": "Qualitative research",
        "blurb": "Text-first tools are usable, but advanced mixed-media analysis, visualisation and collaboration are the recurring gaps.",
        "rows": [
            {"proprietary": "Atlas.ti", "alternatives": "Taguette, QualCoder, ELAN, INCEpTION", "groups": [1, 4], "caveat": "Taguette is text-tagging only; QualCoder adds codebooks and REFI-QDA; ELAN is video annotation; INCEpTION is text annotation."},
            {"proprietary": "NVivo, MAXQDA", "alternatives": "Taguette, QualCoder", "groups": [4], "caveat": "Advanced mixed-media analysis and visualisation are thinner."},
            {"proprietary": "Amberscript", "alternatives": "aTrain", "groups": [1], "caveat": "Different transcription workflow; verify language support."},
            {"proprietary": "Whisper", "alternatives": "", "groups": [1], "caveat": "Listed in Group 1's proprietary table, but Whisper is itself open source; the row is preserved as recorded.", "gap": True},
        ],
    },
    {
        "id": "spreadsheets",
        "title": "Spreadsheets, surveys & data cleaning",
        "blurb": "You can replace the spreadsheet, but not always the collaboration. Several alternatives specialise in one job rather than replacing Excel wholesale.",
        "rows": [
            {"proprietary": "Microsoft Excel", "alternatives": "LibreOffice Calc, Nextcloud Office, DuckDB, OpenRefine, Open Data Editor", "groups": [1, 4], "caveat": "Calc lacks real-time co-editing; DuckDB is SQL-first; OpenRefine and Open Data Editor specialise in cleaning and validation."},
            {"proprietary": "Qualtrics", "alternatives": "LimeSurvey", "groups": [1], "caveat": "Self-hosted survey platform; verify question types and institutional templates."},
            {"proprietary": "DMPonline", "alternatives": "DSWizard", "groups": [2], "caveat": "Institutional templates and workflows may need rebuilding."},
            {"proprietary": "Microsoft Forms", "alternatives": "", "groups": [1], "caveat": "No replacement was recorded in the group table.", "gap": True},
        ],
    },
    {
        "id": "gis",
        "title": "GIS, plotting & visualisation",
        "blurb": "QGIS is the clearest large-scale win. BI and scientific plotting have credible open alternatives, with fewer enterprise and desktop-authoring features.",
        "rows": [
            {"proprietary": "ArcGIS", "alternatives": "QGIS", "groups": [3, 4], "caveat": "Comparable desktop GIS; different ecosystem, proprietary extensions and enterprise integrations."},
            {"proprietary": "Tableau, Power BI", "alternatives": "Apache Superset, Metabase", "groups": [4], "caveat": "Browser-based BI with fewer desktop-authoring features; Metabase emphasises simplicity."},
            {"proprietary": "Excel, SPSS (visualisation)", "alternatives": "Orange Data Mining", "groups": [3, 4], "caveat": "Visual data analysis and machine learning, not a spreadsheet or full statistics package."},
            {"proprietary": "Excel, SPSS (plotting)", "alternatives": "LabPlot", "groups": [4], "caveat": "Scientific plotting and analysis, not a full spreadsheet or statistics replacement."},
        ],
    },
    {
        "id": "office",
        "title": "Office, writing & collaboration",
        "blurb": "LibreOffice covers the file formats; Nextcloud adds collaboration but needs hosting. Real-time co-editing remains the hard part.",
        "rows": [
            {"proprietary": "Microsoft 365 (Word, Excel, PowerPoint)", "alternatives": "LibreOffice, Nextcloud Office", "groups": [1, 2], "caveat": "LibreOffice is desktop-first and lacks real-time co-editing; Nextcloud adds collaboration at the cost of hosting and administration."},
            {"proprietary": "Overleaf, Papeeria", "alternatives": "", "groups": [4], "caveat": "No dedicated replacement was recorded; CoCalc is adjacent but not a drop-in.", "gap": True},
            {"proprietary": "GitHub Enterprise", "alternatives": "Git, Codeberg", "groups": [2], "caveat": "Git is the tool; Codeberg is a hosting service. Enterprise features differ."},
            {"proprietary": "Jira, Microsoft Project", "alternatives": "", "groups": [2], "caveat": "No replacement was recorded in the group table.", "gap": True},
            {"proprietary": "Confluence", "alternatives": "XWiki", "groups": [3], "caveat": "XWiki is a wiki, not a full Jira/Project replacement; the group linked an XWiki-vs-Confluence comparison."},
            {"proprietary": "OneNote, Evernote", "alternatives": "Obsidian (not open source)", "groups": [2], "caveat": "The group explicitly flagged Obsidian as not open source, so this is not a FLOSS swap."},
        ],
    },
    {
        "id": "communication",
        "title": "Meetings, chat & outreach",
        "blurb": "Jitsi, Element and Nextcloud Talk cover meetings; Mattermost and Zulip cover chat; PostHog and Matomo cover analytics.",
        "rows": [
            {"proprietary": "Zoom, Microsoft Teams", "alternatives": "Jitsi Meet, Nextcloud Talk, Element", "groups": [2], "caveat": "Self-hosting and recording/transcription features differ from Zoom."},
            {"proprietary": "Slack, Microsoft Teams", "alternatives": "Mattermost, Zulip, Nextcloud Talk, Matrix/Element", "groups": [2], "caveat": "Different integrations and admin tooling; plan migration of message history."},
            {"proprietary": "Zoom (classroom/webinar use)", "alternatives": "Big Blue Button", "groups": [4], "caveat": "Built for virtual classrooms; more complex self-hosting and administration."},
            {"proprietary": "Google Analytics", "alternatives": "PostHog, Matomo", "groups": [4], "caveat": "Different tracking and reporting models; migration requires changes to tracking code."},
            {"proprietary": "Mailchimp", "alternatives": "", "groups": [4], "caveat": "No replacement was recorded in the group table.", "gap": True},
        ],
    },
    {
        "id": "references",
        "title": "Reference management",
        "blurb": "Zotero is the straightforward swap; collaboration and institutional citation-style integrations are where it differs.",
        "rows": [
            {"proprietary": "EndNote, RefWorks", "alternatives": "Zotero", "groups": [2, 4], "caveat": "Comparable reference management; collaboration, citation and institutional integration features differ."},
        ],
    },
    {
        "id": "ai",
        "title": "AI & LLMs",
        "blurb": "Open-weight models are building blocks, not turnkey assistants. Capability, hosting and licensing all matter.",
        "rows": [
            {"proprietary": "ChatGPT, Claude, Copilot", "alternatives": "Llama, Qwen, Mistral, Gemma, DeepSeek, GLM, Kimi", "groups": [3, 4], "caveat": "Open-weight model families, not complete products; capabilities depend on model and hosting; licences vary; outputs are non-deterministic and must be verified."},
        ],
    },
    {
        "id": "creative",
        "title": "Design, publishing & media",
        "blurb": "GIMP, Inkscape and Shotcut cover a lot of ground, but professional print, colour and plugin workflows need checking.",
        "rows": [
            {"proprietary": "Adobe Photoshop", "alternatives": "GIMP", "groups": [1], "caveat": "Different UI; CMYK and print workflows need checking."},
            {"proprietary": "Adobe Illustrator", "alternatives": "Inkscape", "groups": [1, 2], "caveat": "Different UI; some file formats and features differ."},
            {"proprietary": "Adobe InDesign", "alternatives": "", "groups": [1], "caveat": "No replacement was recorded in the group table.", "gap": True},
            {"proprietary": "Adobe Premiere Pro", "alternatives": "Shotcut", "groups": [1], "caveat": "Not as many plugins."},
        ],
    },
    {
        "id": "infra",
        "title": "Operating systems, infrastructure & labs",
        "blurb": "The stickiest layer. Linux is viable for most scientific software; lab acquisition software and cloud hosting are much harder to move.",
        "rows": [
            {"proprietary": "Windows, macOS", "alternatives": "Linux (Ubuntu, Debian, Asahi Linux Fedora)", "groups": [2, 4], "caveat": "Some commercial software is OS-specific; use containers or compatibility layers and record versions."},
            {"proprietary": "AWS, Azure, Cloudflare, Vercel, Netlify", "alternatives": "", "groups": [2, 4], "caveat": "No open-source replacement was settled on; Snellius is a national HPC service, not a hosting swap.", "gap": True},
            {"proprietary": "Lab acquisition/control software (LabView, Thermo Fisher, BIOPAC)", "alternatives": "", "groups": [3], "caveat": "The hardest lock-in: vendor-supplied acquisition software and instrument drivers.", "gap": True},
            {"proprietary": "Unreal Engine", "alternatives": "Godot", "groups": [3], "caveat": "Different engine and ecosystem; mentioned in Group 3's Round 2 notes."},
            {"proprietary": "3D modelling (unspecified)", "alternatives": "Blender", "groups": [3], "caveat": "Mentioned in Group 3's Round 2 notes, not as a direct swap from a named tool."},
        ],
    },
]
