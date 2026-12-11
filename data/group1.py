GROUP = {
    "number": 1,
    "slug": "group-1-ssh",
    "label": "SSH-1",
    "domain": "SSH",
    "domain_class": "ssh",
    "domain_long": "Social Sciences & Humanities",
    "scope": (
        "Data cleaning, analysis, visualisation and structuring — with a strong "
        "qualitative-research, survey and office/documentation angle."
    ),
    "summary": (
        "A broad SSH sweep: qualitative coding (Atlas.ti, NVivo), statistics (SPSS, Stata, "
        "MATLAB), surveys (Qualtrics), transcription (Amberscript), the Microsoft 365 stack "
        "and Adobe's design apps. Most tools got at least one alternative, but the group noted "
        "that desktop alternatives lack real-time collaboration and that specialised "
        "qualitative features are thinner."
    ),
    "headline": [
        "Atlas.ti → Taguette",
        "SPSS → JASP / PSPP",
        "MATLAB → Octave",
        "Microsoft 365 → LibreOffice",
        "Adobe → GIMP / Inkscape / Shotcut",
    ],
    "proprietary": [
        {"tool": "Atlas.ti", "task": "Qualitative data analysis", "what": "Coding and analysis of qualitative material", "compat": "REFI-QDA, CSV, codebook", "repro": "—", "source": ""},
        {"tool": "SPSS", "task": "Statistical analysis", "what": "Statistical tests and data management", "compat": "Windows, macOS, Linux; .por, .sav, .sps, .dat", "repro": "Using syntax", "source": ""},
        {"tool": "Stata", "task": "Statistical analysis", "what": "", "compat": ".dat, .do", "repro": "—", "source": ""},
        {"tool": "Qualtrics", "task": "Survey data collection", "what": "Survey design and collection", "compat": "Web; .sav, .csv, .tsv, .xlsx, .xml, .json, .ndjson", "repro": "Downloadable JSON includes questions and survey structure", "source": "https://www.qualtrics.com/support/"},
        {"tool": "Amberscript", "task": "Interview audio transcription", "what": "Transcription of audio and video", "compat": "Audio files, video files", "repro": "—", "source": ""},
        {"tool": "Whisper", "task": "Transcription", "what": "Speech-to-text", "compat": "Audio files", "repro": "Difficult to reproduce", "source": "", "flag": "Listed in the source's proprietary-software table, but Whisper is itself open source. Preserved as recorded."},
        {"tool": "MATLAB", "task": "Statistical analysis", "what": "", "compat": "MATLAB, .m, .mat", "repro": "Scripts/data can be shared", "source": ""},
        {"tool": "GraphPad Prism", "task": "Data visualisation", "what": "", "compat": ".prism, .csv for data files", "repro": "—", "source": ""},
        {"tool": "NVivo", "task": "Qualitative data analysis", "what": "", "compat": "REFI-QDA", "repro": "—", "source": ""},
        {"tool": "CASTOR", "task": "Longitudinal data collection", "what": "", "compat": "", "repro": "—", "source": ""},
        {"tool": "Microsoft Excel", "task": "Quantitative data analysis", "what": "", "compat": ".CSV, .xlsx", "repro": "Formulas visible per cell", "source": ""},
        {"tool": "Microsoft PowerPoint", "task": "Publishing / presenting", "what": "", "compat": ".pdf, .pptx", "repro": "—", "source": ""},
        {"tool": "Microsoft Forms", "task": "Data collection", "what": "", "compat": ".xlsx", "repro": "—", "source": ""},
        {"tool": "Microsoft Word", "task": "Data documentation", "what": "", "compat": ".doc, .docx", "repro": "—", "source": ""},
        {"tool": "Microsoft Outlook", "task": "Data collection / communication", "what": "", "compat": ".pst, .msg", "repro": "—", "source": ""},
        {"tool": "Adobe Photoshop", "task": "Raster image editing", "what": "", "compat": "Image files, .psd", "repro": "—", "source": ""},
        {"tool": "Adobe Illustrator", "task": "Vector drawing", "what": "", "compat": ".svg, .pdf", "repro": "—", "source": ""},
        {"tool": "Adobe InDesign", "task": "Publishing", "what": "", "compat": ".svg, .pdf", "repro": "—", "source": ""},
        {"tool": "Adobe Premiere Pro", "task": "Video editing", "what": "", "compat": "Video files, XML project data", "repro": "—", "source": ""},
    ],
    "alternatives": [
        {"proprietary": "Atlas.ti", "alternative": "Taguette", "tradeoffs": "Text tagging only; no advanced analysis.", "interop": "", "repro": "", "source": "https://www.taguette.org/"},
        {"proprietary": "Atlas.ti", "alternative": "ELAN", "tradeoffs": "Video annotation only.", "interop": "", "repro": "", "source": ""},
        {"proprietary": "Atlas.ti", "alternative": "INCEpTION", "tradeoffs": "Text annotation.", "interop": "", "repro": "", "source": "https://eclipse-inception.github.io/"},
        {"proprietary": "Qualtrics", "alternative": "LimeSurvey", "tradeoffs": "Self-hosted survey platform; verify question types and institutional templates.", "interop": "", "repro": "", "source": "https://www.limesurvey.org/"},
        {"proprietary": "Amberscript", "alternative": "aTrain", "tradeoffs": "Different transcription workflow; verify language support.", "interop": "", "repro": "", "source": "https://business-analytics.uni-graz.at/en/research/atrain/"},
        {"proprietary": "Whisper", "alternative": "aTrain", "tradeoffs": "As recorded; Whisper is itself open source.", "interop": "", "repro": "", "source": "https://business-analytics.uni-graz.at/en/research/atrain/", "flag": "Preserved from the source table; verify whether Whisper was meant to be in the proprietary column."},
        {"proprietary": "MATLAB", "alternative": "GNU Octave", "tradeoffs": "Runs many MATLAB scripts; toolbox coverage and performance differ.", "interop": "MATLAB scripts", "repro": "", "source": "https://octave.org/"},
        {"proprietary": "MATLAB", "alternative": "Python", "tradeoffs": "Requires translating MATLAB code; strong ecosystem.", "interop": "", "repro": "", "source": "https://www.python.org/"},
        {"proprietary": "MATLAB", "alternative": "R", "tradeoffs": "Requires translating MATLAB code.", "interop": "", "repro": "", "source": "https://www.r-project.org/"},
        {"proprietary": "Microsoft Excel", "alternative": "LibreOffice Calc", "tradeoffs": "Desktop app; no real-time co-editing.", "interop": "Excel formats", "repro": "", "source": "https://www.libreoffice.org/"},
        {"proprietary": "Microsoft PowerPoint", "alternative": "LibreOffice Impress", "tradeoffs": "Desktop app; no real-time co-editing.", "interop": "PowerPoint formats", "repro": "", "source": "https://www.libreoffice.org/"},
        {"proprietary": "Microsoft Word", "alternative": "LibreOffice Writer", "tradeoffs": "Desktop app; no real-time co-editing.", "interop": "Word formats", "repro": "", "source": "https://www.libreoffice.org/"},
        {"proprietary": "Microsoft Outlook", "alternative": "Thunderbird", "tradeoffs": "Email client; calendar and Exchange integration differ.", "interop": "", "repro": "", "source": "https://www.thunderbird.net/"},
        {"proprietary": "Adobe Photoshop", "alternative": "GIMP", "tradeoffs": "Different UI; CMYK and print workflows need checking.", "interop": "", "repro": "", "source": "https://www.gimp.org/"},
        {"proprietary": "Adobe Illustrator", "alternative": "Inkscape", "tradeoffs": "Different UI; some file formats and features differ.", "interop": "", "repro": "", "source": "https://inkscape.org/"},
        {"proprietary": "Adobe Premiere Pro", "alternative": "Shotcut", "tradeoffs": "Not as many plugins.", "interop": "", "repro": "", "source": "https://shotcut.org/"},
        {"proprietary": "SPSS", "alternative": "PSPP", "tradeoffs": "Fewer procedures, visualisation and GUI features; partial SPSS compatibility.", "interop": "SPSS syntax and .sav", "repro": "Rerun syntax with source data", "source": "https://www.gnu.org/software/pspp/"},
        {"proprietary": "SPSS", "alternative": "R", "tradeoffs": "Script-based; steeper learning curve.", "interop": "", "repro": "Scripts", "source": "https://www.r-project.org/"},
        {"proprietary": "SPSS", "alternative": "JASP", "tradeoffs": "Point-and-click; fewer specialised procedures and automation options.", "interop": "SPSS, SAS, Stata, Excel, CSV", "repro": "Save .jasp project, settings and R syntax", "source": "https://jasp-stats.org/"},
        {"proprietary": "SPSS", "alternative": "Jamovi", "tradeoffs": "Point-and-click; narrower method library.", "interop": "", "repro": "", "source": "https://www.jamovi.org/"},
        {"proprietary": "Stata", "alternative": "R", "tradeoffs": "Script-based.", "interop": "", "repro": "Scripts", "source": "https://www.r-project.org/"},
        {"proprietary": "Stata", "alternative": "JASP", "tradeoffs": "Point-and-click; fewer specialised procedures.", "interop": "", "repro": "", "source": "https://jasp-stats.org/"},
        {"proprietary": "Stata", "alternative": "Jamovi", "tradeoffs": "Point-and-click; narrower method library.", "interop": "", "repro": "", "source": "https://www.jamovi.org/"},
        {"proprietary": "Microsoft Excel", "alternative": "OpenOffice Calc", "tradeoffs": "Desktop; no real-time co-editing.", "interop": "Excel formats", "repro": "", "source": "https://www.openoffice.org/"},
        {"proprietary": "Microsoft PowerPoint", "alternative": "OpenOffice Impress", "tradeoffs": "Desktop; no real-time co-editing.", "interop": "PowerPoint formats", "repro": "", "source": "https://www.openoffice.org/"},
        {"proprietary": "Microsoft Word", "alternative": "OpenOffice Writer", "tradeoffs": "Desktop; no real-time co-editing.", "interop": "Word formats", "repro": "", "source": "https://www.openoffice.org/"},
        {"proprietary": "Microsoft Excel", "alternative": "Nextcloud Office", "tradeoffs": "Collaboration via Nextcloud; hosting and administration required.", "interop": "Office formats", "repro": "", "source": "https://nextcloud.com/"},
        {"proprietary": "Microsoft PowerPoint", "alternative": "Nextcloud Office", "tradeoffs": "Collaboration via Nextcloud; hosting and administration required.", "interop": "Office formats", "repro": "", "source": "https://nextcloud.com/"},
        {"proprietary": "Microsoft Word", "alternative": "Nextcloud Office", "tradeoffs": "Collaboration via Nextcloud; hosting and administration required.", "interop": "Office formats", "repro": "", "source": "https://nextcloud.com/"},
    ],
    "notes": [
        {"heading": "Round 1 notes", "body": "The published PDF leaves this section as “Lorem Ipsum”."},
        {"heading": "Round 2 notes", "body": "The published PDF leaves this section as “Lorem Ipsum”."},
        {"heading": "Our findings", "body": "The prompts — most promising alternative, main trade-offs, what someone should know before switching — were not filled in the published PDF."},
        {"heading": "Source quirks", "body": "The source PDF's table is misaligned in places. Microsoft Outlook and GraphPad Prism appear as proprietary rows without an alternative; they are recorded as gaps here. An ambiguous “Audio / Black Box” line also appears between Amberscript and Whisper — it is not clear whether it is a tool or a note, so it is not listed as a row. Whisper is listed in the proprietary table even though it is open source; it is preserved with a note."},
    ],
    "coverage": (
        "No alternative was recorded for NVivo, CASTOR, Microsoft Forms, Adobe InDesign, "
        "Microsoft Outlook or GraphPad Prism. Several mappings are partial; verify before adopting."
    ),
    "source_pdf": "sources/group-1-ssh.pdf",
    "source_filename": "Group 1 - Open Source Alternatives To Proprietary Software_Anon.pdf",
    "source_url": "https://zenodo.org/records/25015871/files/Group%201%20-%20Open%20Source%20Alternatives%20To%20Proprietary%20Software_Anon.pdf?download=1",
    "extras": [],
}
