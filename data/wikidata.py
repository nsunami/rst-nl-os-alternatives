"""Wikidata identifiers for tools named in the group tables and swap list.

Keys use the same normalisation as `data/icons.py`: the tool name lower-cased
with every non-alphanumeric character removed. `build.py` derives the key
with `normalise_name(base_name(token))`, so parenthetical detail such as
"SPSS (visualisation)" resolves to `spss`.

Values are Wikidata item IDs. Wikidata does not have an item for every
product named in the source, so a few entries point at the vendor or
platform item instead; those choices carry an inline comment. Names that
are categories rather than identifiable tools, or that have no confident
match, are listed in `WIKIDATA_GAPS` with the reason. `validate_data()`
requires every tool name in the data to appear in one of the two maps.
"""

WIKIDATA_IDS = {
    "adobeillustrator": "Q215016",
    "adobeindesign": "Q218924",
    "adobephotoshop": "Q129793",
    "adobepremierepro": "Q360424",
    # suite family: Adobe Creative Cloud
    "adobesuites": "Q14636918",
    # company item; Alteryx Designer has no dedicated item
    "alteryx": "Q73883753",
    # company/service item
    "amberscript": "Q111601609",
    "apachesuperset": "Q68705831",
    "arcgis": "Q513297",
    "astropy": "Q16971196",
    "atlasti": "Q3628244",
    "atrain": "Q123185993",
    # platform/subdivision item
    "aws": "Q456157",
    # platform item
    "azure": "Q725967",
    "bigbluebutton": "Q4904858",
    # vendor item (BIOPAC Systems)
    "biopacacqknowledge": "Q140698800",
    "blender": "Q173136",
    "canoco5": "Q1033504",
    "chatgpt": "Q115564437",
    "claude": "Q118876059",
    # company item
    "cloudflare": "Q4778915",
    "cocalc": "Q17079032",
    "codeberg": "Q106102182",
    # same item as COMSOL Multiphysics
    "comsol": "Q1024008",
    # same item as COMSOL
    "comsolmultiphysics": "Q1024008",
    "confluence": "Q1125400",
    # Microsoft Copilot; GitHub Copilot is Q107435063
    "copilot": "Q116793893",
    "deepseek": "Q132324293",
    "dswizard": "Q123311024",
    "duckdb": "Q111343643",
    "elan": "Q105076382",
    # Matrix client
    "element": "Q47004029",
    # same item as Element
    "elementx": "Q47004029",
    "endnote": "Q1340244",
    "evernote": "Q430526",
    # same item as Microsoft Excel
    "excel": "Q11272",
    "fiji": "Q5425748",
    "gdl": "Q929932",
    "gemma": "Q124629757",
    "gimp": "Q8038",
    "git": "Q186055",
    "githubenterprise": "Q117793325",
    # Zhipu/Z.ai GLM family
    "glm": "Q140356408",
    "gnuoctave": "Q223679",
    "godot": "Q16972633",
    "googleanalytics": "Q220577",
    "graphpadprism": "Q1355082",
    "idl": "Q1665857",
    "imagej": "Q1659584",
    "inception": "Q105824503",
    "inkscape": "Q8041",
    "jamovi": "Q29364618",
    "jasp": "Q26229866",
    "jira": "Q1359246",
    "jitsimeet": "Q87849488",
    "keynote": "Q412510",
    "kimi": "Q131993396",
    "knime": "Q639194",
    "labplot": "Q379908",
    "labview": "Q746261",
    "libreoffice": "Q10135",
    "libreofficecalc": "Q3774510",
    "libreofficeimpress": "Q11931856",
    "libreofficewriter": "Q1139644",
    "limesurvey": "Q1514978",
    "linux": "Q388",
    "llama": "Q116894231",
    "macos": "Q14116",
    "mailchimp": "Q6735673",
    # environment, not the language item (Q37805571)
    "matlab": "Q169478",
    "matomo": "Q34162",
    # Matrix protocol; Element has its own entry
    "matrixelement": "Q22906785",
    "mattermost": "Q55478510",
    "maxqda": "Q1258962",
    "metabase": "Q56556624",
    # same item as Microsoft Office 365
    "microsoft365": "Q775811",
    # same item as Excel
    "microsoftexcel": "Q11272",
    "microsoftforms": "Q27536891",
    # same item as Microsoft 365
    "microsoftoffice365": "Q775811",
    "microsoftoutlook": "Q80911",
    "microsoftpowerpoint": "Q11266",
    "microsoftproject": "Q80336",
    # same item as Teams
    "microsoftteams": "Q28406404",
    "microsoftword": "Q11261",
    "minitab": "Q1471909",
    "mistral": "Q119718658",
    # company item
    "netlify": "Q56102498",
    "nextcloud": "Q25874683",
    # component of Nextcloud
    "nextcloudoffice": "Q25874683",
    # component of Nextcloud
    "nextcloudtalk": "Q25874683",
    "nvivo": "Q6955723",
    "obsidian": "Q103994532",
    # same item as Microsoft 365
    "office365": "Q775811",
    "onenote": "Q706480",
    "openofficecalc": "Q932178",
    "openofficeimpress": "Q1452265",
    "openofficewriter": "Q718390",
    "openrefine": "Q5583871",
    "orangedatamining": "Q3355041",
    # OriginLab Origin
    "origin": "Q1307239",
    "overleaf": "Q27991271",
    "pages": "Q756852",
    "powerbi": "Q23542287",
    "pspp": "Q1848165",
    "python": "Q28865",
    "qgis": "Q1329181",
    "qualcoder": "Q105861743",
    # company item
    "qualtrics": "Q7268803",
    "qwen": "Q130234299",
    "r": "Q206904",
    "refworks": "Q7307076",
    # statistical software, not SAS Institute (Q1473820)
    "sas": "Q2003932",
    "shotcut": "Q21977736",
    "simulink": "Q606550",
    "slack": "Q17130715",
    # no sitelinks; description matches DNA sequence viewer
    "snapgene": "Q141222842",
    "spss": "Q181596",
    "stata": "Q1204300",
    # company/product item
    "tableau": "Q7673435",
    "taguette": "Q58041970",
    # same item as Microsoft Teams
    "teams": "Q28406404",
    # vendor item; the row names a software family
    "thermofisheracquisitionsoftware": "Q643674",
    "thunderbird": "Q483604",
    "unrealengine": "Q608276",
    # no sitelinks; the source already flags the name as uncertain
    "vectorcraft": "Q141647662",
    # company item
    "vercel": "Q56069184",
    # OpenAI Whisper
    "whisper": "Q120759195",
    "windows": "Q1406",
    "wolframmathematica": "Q81294",
    "xwiki": "Q526699",
    "zoom": "Q94979732",
    "zotero": "Q226915",
    "zulip": "Q23680052",
}

WIKIDATA_GAPS = {
    "3dmodelling": "\"3D modelling\" is a task, not a named tool; Blender (the alternative) has its own ID.",
    "castor": "No Wikidata item for Castor EDC, the clinical data-capture system.",
    "closedllms": "Category covering ChatGPT, Claude and Copilot, which are identified individually.",
    "cloudproviders": "Category; AWS, Azure, Cloudflare, Vercel and Netlify are identified individually.",
    "dmponline": "No Wikidata item; the only match is a 2014 article about DMPonline 4.0.",
    "labacquisitioncontrolsoftware": "Category; LabVIEW, BIOPAC and the Thermo Fisher software are identified separately.",
    "measurementcomputers": "Descriptive category for vendor-supplied lab computers; no named product.",
    "mplus": "No Wikidata item; the search hit Q10851603 is \"Macauplus\", a website.",
    "nasacode": "Unnamed NASA X-ray analysis code; the source records its ownership and licence as unclear.",
    "opendataeditor": "No Wikidata item for the Open Knowledge Foundation's Open Data Editor.",
    "openweightmodelfamilies": "Category; Kimi, DeepSeek, GLM, Qwen, Gemma, Llama and Mistral are identified individually.",
    "papeeria": "No Wikidata item.",
    "posthog": "No item for the PostHog platform; Q120634790 is only the posthog Python client.",
    "proprietaryimageanalysissoftware": "Category; the source does not name the proprietary tool.",
    "proprietaryoperatingsystem": "Category; Windows and macOS are identified individually.",
    "pure": "No Wikidata item for Elsevier Pure, the research information system.",
    "rveganpackage": "No Wikidata item for the vegan R package.",
    "snellius": "No Wikidata item for the SURF Snellius supercomputer.",
}
