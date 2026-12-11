GROUP = {
    "number": 3,
    "slug": "group-3-nes",
    "label": "NES 3",
    "domain": "NES",
    "domain_class": "nes",
    "domain_long": "Natural Sciences & Engineering",
    "scope": (
        "Statistics, GIS, scientific graphics, programming, AI assistants and — crucially — "
        "lab instrument control and data acquisition."
    ),
    "summary": (
        "NES tools for statistics, GIS, scientific graphics, programming, AI and lab "
        "instruments. The group went beyond desktop swaps to discuss ecosystem lock-in: "
        "vendor acquisition software, abandoned projects and unclear code ownership. It also "
        "listed open-weight model families as alternatives to closed AI assistants."
    ),
    "headline": [
        "SPSS → JASP",
        "ArcGIS → QGIS",
        "Origin → LabPlot",
        "IDL → GDL",
        "Closed LLMs → open-weight models",
    ],
    "proprietary": [
        {"tool": "SPSS", "task": "Statistical analysis", "what": "GUI-based, with syntax", "compat": "", "repro": "—", "source": ""},
        {"tool": "Canoco 5", "task": "Multivariate statistical analysis", "what": "Analytical and graphing capabilities, GUI", "compat": "Windows, Excel files", "repro": "Steps and parameter settings", "source": "https://www.canoco5.com/"},
        {"tool": "Origin (OriginLab)", "task": "Data analysis for chemistry data", "what": "Analysis and graphing", "compat": "", "repro": "—", "source": "https://www.originlab.com/"},
        {"tool": "IDL", "task": "Data analysis / general programming", "what": "Programming language and IDE", "compat": "", "repro": "Run script", "source": "https://www.nv5geospatialsoftware.com/Products/IDL"},
        {"tool": "ArcGIS", "task": "Geoprocessing, data management, analysis and collaboration", "what": "Mapping and spatial analysis", "compat": "Windows, shapefiles", "repro": "Steps", "source": "https://www.esri.com/en-us/arcgis/products/arcgis-pro/overview"},
        {"tool": "MATLAB", "task": "Data analysis / signal processing", "what": "Functions", "compat": "", "repro": "—", "source": ""},
        {"tool": "ChatGPT", "task": "Closed-weight LLM", "what": "Writing, coding, agents", "compat": "", "repro": "—", "source": ""},
        {"tool": "Claude", "task": "Closed-weight LLM", "what": "Writing, coding, agents", "compat": "", "repro": "—", "source": ""},
        {"tool": "Copilot", "task": "Closed-weight LLM", "what": "Writing, coding, agents; depends on organisation permissions", "compat": "", "repro": "—", "source": ""},
        {"tool": "COMSOL Multiphysics", "task": "Simulation", "what": "Multiphysics modelling", "compat": "Windows, macOS, Linux", "repro": "—", "source": ""},
        {"tool": "Simulink", "task": "Simulation / model-based design", "what": "", "compat": "", "repro": "—", "source": ""},
        {"tool": "Adobe suites", "task": "Design / publishing", "what": "", "compat": "", "repro": "—", "source": ""},
        {"tool": "LabView", "task": "Lab instrument control", "what": "Graphical programming for acquisition and control", "compat": "Vendor hardware", "repro": "—", "source": ""},
        {"tool": "Thermo Fisher acquisition software (Xcalibur, AcquireX, Chromeleon CDS, dataTaker Live, CryoTomo)", "task": "Instrument acquisition and control", "what": "Vendor-provided acquisition software", "compat": "Vendor instruments", "repro": "—", "source": ""},
        {"tool": "BIOPAC AcqKnowledge", "task": "Physiology data acquisition", "what": "Vendor-provided acquisition software", "compat": "BIOPAC hardware", "repro": "—", "source": ""},
        {"tool": "Measurement computers", "task": "Instrument control", "what": "Vendor-provided lab control", "compat": "", "repro": "—", "source": ""},
        {"tool": "NASA code (X-ray analysis)", "task": "X-ray analysis", "what": "", "compat": "", "repro": "Ownership/licence unclear", "source": ""},
    ],
    "alternatives": [
        {"proprietary": "SPSS", "alternative": "JASP", "tradeoffs": "Point-and-click; fewer specialised procedures and automation options.", "interop": "SPSS, SAS, Stata, Excel, CSV", "repro": "Save .jasp project, settings and R syntax", "source": "https://jasp-stats.org/"},
        {"proprietary": "ArcGIS", "alternative": "QGIS", "tradeoffs": "Comparable desktop GIS; different ecosystem, extensions and enterprise integrations.", "interop": "Shapefiles, GeoJSON, GeoPackage, GeoTIFF, PostGIS, WMS/WFS", "repro": "Save .qgz project, layers and processing models or Python scripts", "source": "https://www.qgis.org/"},
        {"proprietary": "MATLAB", "alternative": "GNU Octave", "tradeoffs": "Runs many MATLAB scripts; toolbox coverage and performance differ.", "interop": "MATLAB scripts", "repro": "", "source": "https://octave.org/"},
        {"proprietary": "Canoco 5", "alternative": "R 'vegan' package", "tradeoffs": "Requires R programming; no point-and-click GUI.", "interop": "", "repro": "R scripts", "source": "https://cran.r-project.org/package=vegan"},
        {"proprietary": "MATLAB", "alternative": "Python", "tradeoffs": "Requires translating MATLAB code; strong ecosystem.", "interop": "", "repro": "Scripts and notebooks", "source": "https://www.python.org/"},
        {"proprietary": "IDL", "alternative": "GDL / Python", "tradeoffs": "Only some functions; works on all platforms.", "interop": "Some IDL routines", "repro": "Scripts", "source": "https://gnudatalanguage.github.io/"},
        {"proprietary": "Origin (OriginLab)", "alternative": "LabPlot", "tradeoffs": "Scientific plotting and analysis; not a full Origin replacement.", "interop": "CSV, ASCII, HDF5, FITS, SQLite", "repro": "Save .lml project and input data; command-line automation", "source": "https://labplot.org/"},
        {"proprietary": "ChatGPT / Claude", "alternative": "Open-weight model families (Kimi K3/K3.1 Pro, DeepSeek V4/V4.1 Flash, GLM-5.2/5.3, Qwen3/Qwen3.8, Gemma, Llama 4 variants, Mistral, Devstral)", "tradeoffs": "Model families, not turnkey assistants; capabilities depend on model and hosting; licences vary.", "interop": "OpenAI-compatible APIs, Ollama, llama.cpp, Hugging Face", "repro": "Preserve model weights, prompts, parameters and inference environment; outputs may vary", "source": ""},
        {"proprietary": "NASA code (X-ray analysis)", "alternative": "Astropy", "tradeoffs": "X-ray-specific functions; Python-based; not guaranteed to cover the original pipeline.", "interop": "Python", "repro": "Scripts", "source": "https://www.astropy.org/"},
        {"proprietary": "Microsoft Excel", "alternative": "Orange Data Mining", "tradeoffs": "Visual data analysis and machine learning; fewer spreadsheet and traditional statistics features.", "interop": "CSV, Excel, SQL, Python Script widget", "repro": "Save and rerun .ows workflow with input data", "source": "https://orangedatamining.com/"},
    ],
    "notes": [
        {"heading": "Round 1 notes", "body": "Compatibility: Linux and open-source software is not a panacea. Decisions made by communities or companies can lock us into a particular ecosystem. Some software gets abandoned, and researchers sometimes use software whose ownership is unclear — for example NASA code that was not labelled under a licence, or an ESA release that had to be pulled because contractors had contributed code."},
        {"heading": "Lab equipment", "body": "Measurement computers and vendor-provided acquisition software (LabView, Thermo Fisher's Xcalibur/AcquireX/Chromeleon CDS/dataTaker Live/CryoTomo, BIOPAC AcqKnowledge, and others) are a hard constraint. LabView can also be used for lab control."},
        {"heading": "Round 2 notes", "body": "Beyond the table: Unreal Engine → Godot; Blender for 3D modelling; Confluence → XWiki (with a comparison page); and a reminder to see whether you can contribute to the open-source projects you rely on."},
        {"heading": "Our findings", "body": "The findings prompts were not filled in the published PDF."},
    ],
    "coverage": (
        "COMSOL, Simulink, the Adobe suites, LabView and the vendor acquisition software were "
        "not mapped to alternatives. The group explicitly warned that open source is not a "
        "panacea and that licence/ownership clarity is part of the evaluation. The source also "
        "lists Speckle (speckle.systems) at the end of Round 1, but Speckle is open source and "
        "is not treated as a proprietary tool here."
    ),
    "source_pdf": "sources/group-3-nes.pdf",
    "source_filename": "Group 3 - Open Source Alternatives To Proprietary Software_Anon.pdf",
    "source_url": "https://zenodo.org/records/25015871/files/Group%203%20-%20Open%20Source%20Alternatives%20To%20Proprietary%20Software_Anon.pdf?download=1",
    "extras": [
        {"proprietary": "Unreal Engine", "alternative": "Godot", "note": "Game engine."},
        {"proprietary": "3D modelling (unspecified)", "alternative": "Blender", "note": "Mentioned in Round 2 notes."},
        {"proprietary": "Confluence", "alternative": "XWiki", "note": "Group linked an XWiki-vs-Confluence comparison."},
    ],
}
