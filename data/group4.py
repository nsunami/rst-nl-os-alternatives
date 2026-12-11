GROUP = {
    "number": 4,
    "slug": "group-4-mixed",
    "label": "Jacks of all Trades?",
    "domain": "LSH / SSH / NES",
    "domain_class": "mixed",
    "domain_long": "Mixed disciplines",
    "scope": (
        "A cross-domain toolbox: statistics, qualitative coding, spreadsheets, GIS, BI, ETL, "
        "LLMs, operating systems, references, meetings and analytics."
    ),
    "summary": (
        "The mixed 'Jacks of all Trades?' group produced the richest trade-off analysis: "
        "statistics, qualitative coding, spreadsheets, GIS, BI, ETL, LLMs, operating systems, "
        "references, meetings and analytics. Each alternative is documented with what is "
        "missing, how it interoperates and how work can be reproduced."
    ),
    "headline": [
        "Excel → DuckDB / OpenRefine",
        "Power BI → Superset / Metabase",
        "Alteryx → KNIME",
        "ChatGPT → Llama / Qwen",
        "Windows → Linux",
    ],
    "proprietary": [
        {"tool": "Overleaf", "task": "Collaborative LaTeX writing", "what": "Collaborative LaTeX editing, compilation and version history", "compat": "Web browsers; LaTeX, BibTeX, PDF, Git", "repro": "Share source and dependencies", "source": "https://www.overleaf.com/"},
        {"tool": "CoCalc", "task": "Collaborative LaTeX / notebooks", "what": "Co-writing in LaTeX, Jupyter notebooks, Python, R, SageMath", "compat": "Web browsers; LaTeX, Jupyter, Python, R, SageMath", "repro": "Share project files, environment and revision history", "source": "https://cocalc.ai/"},
        {"tool": "MATLAB", "task": "Software development / programming", "what": "Programming language and IDE", "compat": "Windows, macOS, Linux; .m, .p, .mex*, .mat, .fig, .mlx, .mlapp, .mltbx, .mlappinstall, .mlpkginstall", "repro": "With MATLAB or GNU Octave", "source": "https://www.mathworks.com/products/matlab.html"},
        {"tool": "NVivo / Atlas.ti / MAXQDA", "task": "Qualitative data analysis", "what": "Thematic analysis, transcription, annotation and visualisation", "compat": "Windows, macOS; text, PDF, images, audio, video", "repro": "Save source materials, coding scheme and analysis reports", "source": "https://lumivero.com/products/nvivo/"},
        {"tool": "SPSS / SAS / Stata / MPlus / Minitab", "task": "Statistics", "what": "Statistical tests, regression, modelling, data management and visualisation", "compat": "Windows, macOS, Linux depending on product; CSV, Excel, statistical datasets", "repro": "Save scripts, input datasets, software versions and random seeds", "source": "https://www.ibm.com/products/spss"},
        {"tool": "Microsoft Excel", "task": "Data cleaning / reading data", "what": "Data cleaning, formulas, pivot tables, charts and Power Query", "compat": "Windows, macOS, web; .xlsx, .xls, .csv, .tsv, .xlsm", "repro": "Share workbook, source datasets, formulas, queries and macros", "source": "https://www.microsoft.com/en-us/microsoft-365/excel"},
        {"tool": "ArcGIS", "task": "GIS / geospatial analysis", "what": "Mapping, spatial analysis, geocoding, geoprocessing and visualisation", "compat": "Windows (ArcGIS Pro), web (ArcGIS Online); shapefiles, GeoJSON, GeoTIFF, geodatabases", "repro": "Save project, input layers, coordinate systems and geoprocessing scripts", "source": "https://www.esri.com/en-us/arcgis/about-arcgis/overview"},
        {"tool": "Tableau / Power BI", "task": "Dashboards", "what": "Interactive dashboards, reporting, data visualisation and data modelling", "compat": "Windows, macOS (Tableau), web; CSV, Excel, SQL databases", "repro": "Share workbook/report, datasets, transformations and refresh configuration", "source": "https://www.tableau.com/"},
        {"tool": "Papeeria", "task": "Collaborative LaTeX writing", "what": "Collaborative LaTeX writing", "compat": "Web browsers; LaTeX, BibTeX, PDF, Git", "repro": "Export LaTeX source, bibliography and project files", "source": "https://papeeria.com/"},
        {"tool": "Cloudflare / Vercel / Netlify", "task": "Web hosting / infrastructure", "what": "DNS, CDN, security, serverless functions, hosting and analytics", "compat": "HTTP(S), DNS, JavaScript, TypeScript, Git, APIs, Workers, Pages", "repro": "Version-control source, configuration and infrastructure definitions", "source": "https://www.cloudflare.com/"},
        {"tool": "EndNote / RefWorks", "task": "Reference management", "what": "Collect, organise, annotate, deduplicate and cite references", "compat": "Word, BibTeX, RIS, DOI, PDF; browser integrations", "repro": "Export reference library, citation style and linked references", "source": "https://endnote.com/"},
        {"tool": "Zoom", "task": "Video conferencing / interviews", "what": "Video meetings, screen sharing, recording, transcription and webinars", "compat": "Windows, macOS, Linux, iOS, Android, web; MP4, M4A, VTT", "repro": "Save recordings, transcripts, meeting details and consent records", "source": "https://www.zoom.com/"},
        {"tool": "Slack", "task": "Team communication", "what": "Messaging, channels, file sharing, search, integrations and automation", "compat": "Windows, macOS, Linux via browser, iOS, Android; APIs, webhooks, JSON exports", "repro": "Export permitted messages/files and document workflow configuration", "source": "https://slack.com/"},
        {"tool": "ChatGPT / Claude", "task": "AI-assisted research / writing / coding", "what": "Text generation, summarization, analysis, coding and document processing", "compat": "Web, desktop/mobile apps, APIs; text, images, PDFs, code", "repro": "Save prompts, inputs, model versions, settings and outputs; not deterministic", "source": "https://chatgpt.com/"},
        {"tool": "Windows / macOS", "task": "Operating system", "what": "Runs applications and manages files, terminals and system APIs", "compat": "Compatible applications, file systems, terminals, system APIs", "repro": "Document OS version, installed software, dependencies and configuration", "source": "https://www.microsoft.com/en-us/windows/"},
        {"tool": "Alteryx", "task": "Connecting and moving data / ETL", "what": "Visual workflows, data cleaning, blending, transformations and automation", "compat": "Windows (Designer); CSV, Excel, SQL databases, APIs; .yxmd, .yxzp, .yxmc", "repro": "Save workflows, inputs, dependencies and software versions", "source": "https://www.alteryx.com/"},
        {"tool": "Google Analytics", "task": "Web / app analytics", "what": "Event tracking, traffic analysis, conversions and reporting", "compat": "Web, mobile apps, JavaScript, Google Tag Manager, BigQuery, APIs", "repro": "Preserve measurement configuration, event definitions, filters and reports", "source": "https://analytics.google.com/"},
        {"tool": "Mailchimp", "task": "Email marketing / automation", "what": "Email campaigns, segmentation, automations, analytics and A/B testing", "compat": "Web browsers, APIs, CSV, HTML, e-commerce integrations", "repro": "Export audiences, templates and reports; document campaign settings", "source": "https://mailchimp.com/"},
    ],
    "alternatives": [
        {"proprietary": "SPSS / SAS / Stata / MPlus / Minitab", "alternative": "JASP", "tradeoffs": "Focus on accessible statistical analysis; fewer specialised procedures and automation options than SPSS.", "interop": "Imports SPSS, SAS, Stata, Excel and CSV; exposes R syntax", "repro": "Save .jasp project, input data, analysis settings and R syntax", "source": "https://jasp-stats.org/"},
        {"proprietary": "Alteryx", "alternative": "KNIME", "tradeoffs": "Visual ETL and analytics workflows; different node ecosystem and enterprise features; no direct Alteryx workflow compatibility.", "interop": "CSV, Excel, SQL databases, Python, R, REST APIs; .knwf, .knar", "repro": "Export and rerun .knwf workflow with input data and dependencies", "source": "https://www.knime.com/"},
        {"proprietary": "Microsoft Excel", "alternative": "DuckDB (Python / R)", "tradeoffs": "Loads over a million rows locally; SQL-based analysis rather than interactive spreadsheet editing.", "interop": "CSV, Parquet, JSON, Excel via extension, Python, R, SQL", "repro": "Save SQL queries or Python/R scripts and source datasets", "source": "https://duckdb.org/"},
        {"proprietary": "Microsoft Excel", "alternative": "Open Data Editor", "tradeoffs": "Typical spreadsheet work; focuses on data validation and cleaning rather than formulas, charts or complex models.", "interop": "CSV, Excel and tabular data; data validation and metadata", "repro": "Export cleaned datasets and document validation rules and corrections", "source": "https://okfn.org/en/projects/open-data-editor/"},
        {"proprietary": "ArcGIS", "alternative": "QGIS", "tradeoffs": "Comparable desktop GIS; different ecosystem, proprietary extensions and enterprise integrations.", "interop": "Shapefiles, GeoJSON, GeoPackage, GeoTIFF, PostGIS, WMS/WFS", "repro": "Save .qgz project, source layers and processing models or Python scripts", "source": "https://www.qgis.org/"},
        {"proprietary": "Power BI / Tableau", "alternative": "Apache Superset / Metabase", "tradeoffs": "Browser-based BI; fewer desktop authoring and proprietary data-modelling features; Metabase emphasises simplicity.", "interop": "SQL databases, APIs, CSV exports; embedding and dashboard sharing", "repro": "Save dashboard definitions, SQL queries, database schema and configuration", "source": "https://superset.apache.org/"},
        {"proprietary": "ChatGPT / Claude", "alternative": "Llama / Qwen", "tradeoffs": "Open-weight model families rather than complete assistant products; local deployment possible; capabilities depend on model and hosting; licences vary.", "interop": "Ollama, llama.cpp, Hugging Face, OpenAI-compatible APIs", "repro": "Preserve model weights/version, prompts, parameters, inference software and environment; outputs may vary", "source": "https://www.llama.com/"},
        {"proprietary": "Atlas.ti / NVivo / MAXQDA", "alternative": "QualCoder", "tradeoffs": "Qualitative coding with fewer advanced analysis, visualisation and collaboration features.", "interop": "REFI-QDA import/export with limitations; imports Taguette projects; SQLite, CSV", "repro": "Save project database, source materials, codebook and exported REFI-QDA project", "source": "https://qualcoder.org/"},
        {"proprietary": "Atlas.ti / NVivo / MAXQDA", "alternative": "Taguette", "tradeoffs": "Primarily text highlighting and coding; lacks advanced mixed-media analysis and visualisation.", "interop": "PDF, DOCX, TXT, HTML, EPUB, ODT; CSV, XLSX, SQLite project export; REFI-QDA codebook", "repro": "Export complete SQLite project with documents, tags and highlights", "source": "https://www.taguette.org/"},
        {"proprietary": "Microsoft Excel", "alternative": "OpenRefine", "tradeoffs": "Specialised data cleaning and transformation; not a general spreadsheet.", "interop": "CSV, TSV, JSON, XML, Excel, RDF; API", "repro": "JSON operation history; replay transformations on source data", "source": "https://openrefine.org/"},
        {"proprietary": "SPSS", "alternative": "PSPP", "tradeoffs": "Limited options; fewer statistical procedures, visualisation and GUI features.", "interop": "SPSS syntax and .sav files; CSV and other tabular formats; partial SPSS compatibility", "repro": "Save and rerun SPSS-compatible syntax with source data", "source": "https://www.gnu.org/software/pspp/"},
        {"proprietary": "Google Analytics", "alternative": "PostHog / Matomo", "tradeoffs": "Different tracking and reporting models; PostHog emphasises product analytics, Matomo web analytics and privacy; migration requires changes to tracking.", "interop": "JavaScript SDKs, APIs, data exports; integrations with data warehouses", "repro": "Preserve tracking code, event definitions, configuration, queries and exported data", "source": "https://matomo.org/"},
        {"proprietary": "Windows / macOS", "alternative": "Linux", "tradeoffs": "Some software may only be available for Windows or macOS, but it is fine for the majority of scientific software; compatibility layers cover some applications.", "interop": "POSIX tools, common open formats, containers", "repro": "Record distribution, kernel, package versions and configuration; use containers or environment files", "source": "https://www.debian.org/"},
        {"proprietary": "Microsoft Excel / SPSS (visualisation)", "alternative": "LabPlot", "tradeoffs": "Focus on scientific plotting and data analysis; not a full spreadsheet or statistical-analysis replacement.", "interop": "CSV, ASCII, HDF5, FITS, SQLite; export PDF, SVG, PNG and other image formats", "repro": "Save .lml project and input data; export figures; command-line automation", "source": "https://labplot.org/"},
        {"proprietary": "Zoom", "alternative": "Big Blue Button", "tradeoffs": "Designed for virtual classrooms; whiteboards, breakout rooms and polls; more complex self-hosting and administration.", "interop": "Web browsers, LMS integrations, Moodle, APIs; recording playback and export options", "repro": "Save meeting recordings, slides and shared materials; preserve server configuration", "source": "https://bigbluebutton.org/"},
        {"proprietary": "EndNote / RefWorks", "alternative": "Zotero", "tradeoffs": "Comparable reference management; different collaboration, citation and institutional integration features.", "interop": "BibTeX, RIS, CSL, Word, LibreOffice, Google Docs; browser connector", "repro": "Export library with references and attachments; preserve citation style and document", "source": "https://www.zotero.org/"},
        {"proprietary": "Microsoft Excel / SPSS", "alternative": "Orange Data Mining", "tradeoffs": "Visual data analysis and machine learning; fewer general spreadsheet and traditional statistical features.", "interop": "CSV, Excel, SQL, Python Script widget; .ows workflow files; no full Python script export", "repro": "Save and rerun .ows workflow with input datasets; use Python Script widget for custom code", "source": "https://orangedatamining.com/"},
    ],
    "notes": [
        {"heading": "Round 1 notes — definitions", "body": "The group discussed features, terminology and definitions: proprietary vs. non-proprietary, open-source vs. closed-source, free vs. paid, and digital autonomy and sovereignty. The question of how to define and rank these priorities was left open."},
        {"heading": "Round 2 notes — further resources", "body": "The group also shared: a University of Queensland guide to LaTeX/Overleaf, european-alternatives.eu for EU alternatives (a mix of open-source and proprietary), and the VU University Library's Bytes & Bites tool list."},
        {"heading": "Our findings", "body": "The findings prompts were not filled in the published PDF; the trade-off column carries most of the group's analysis."},
    ],
    "coverage": (
        "Overleaf, CoCalc, NVivo/MAXQDA (only partially covered by QualCoder/Taguette), "
        "Papeeria, Cloudflare/Vercel/Netlify, Slack and Mailchimp were not matched to a "
        "specific open-source replacement; SAS, Stata, MPlus and Minitab are only partially "
        "covered by JASP/PSPP. Several mappings are partial rather than drop-in."
    ),
    "source_pdf": "sources/group-4-mixed.pdf",
    "source_filename": "Group 4 - Open Source Alternatives To Proprietary Software_Anon.pdf",
    "source_url": "https://zenodo.org/records/25015871/files/Group%204%20-%20Open%20Source%20Alternatives%20To%20Proprietary%20Software_Anon.pdf?download=1",
    "extras": [],
}
