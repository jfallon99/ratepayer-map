#!/usr/bin/env python3
"""
ratepayer_map — build script
==============================
Reproduces the full DMV ratepayer-cost choropleth from scratch.
Run inside QGIS Python console or via qgis --code.

Data sources:
  - Census TIGER/Line 2023 tract boundaries
  - ACS 5-yr 2023 B19013 (median HH income)
  - Utility territory mapping: Pepco, BGE, Dominion (county-based)
  - PJM BRA 2026/27 Table 3 simulated uncapped prices
  - IEEFA May 2025 capacity cost estimates

Author: Jack Fallon  |  Generated: 2026-04-17
"""

import urllib.request, zipfile, json, os
from qgis.core import *
from qgis.PyQt.QtGui import QColor, QFont
from qgis.PyQt.QtCore import QVariant

PROJECT_DIR = r"C:\Users\jackf\Documents\ratepayer_map"
DATA_DIR    = os.path.join(PROJECT_DIR, "data")
OUT_DIR     = os.path.join(PROJECT_DIR, "outputs")
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(OUT_DIR, exist_ok=True)

# --- 1. Download TIGER tracts ---
for fips in ["11","24","51"]:
    url  = f"https://www2.census.gov/geo/tiger/TIGER2023/TRACT/tl_2023_{fips}_tract.zip"
    dest = os.path.join(DATA_DIR, f"tracts_{fips}.zip")
    if not os.path.exists(dest):
        urllib.request.urlretrieve(url, dest)
        with zipfile.ZipFile(dest) as z:
            z.extractall(os.path.join(DATA_DIR, f"tracts_{fips}"))

# --- 2. ACS income ---
def fetch_acs(state_fips):
    url = (f"https://api.census.gov/data/2023/acs/acs5"
           f"?get=NAME,B19013_001E&for=tract:*&in=state:{state_fips}")
    with urllib.request.urlopen(url, timeout=30) as r:
        data = json.loads(r.read())
    header = data[0]
    return [dict(zip(header, row)) for row in data[1:]]

all_acs = []
for fips in ["11","24","51"]:
    all_acs.extend(fetch_acs(fips))
income_lookup = {r["state"]+r["county"]+r["tract"]:
                 (int(r["B19013_001E"]) if int(r["B19013_001E"]) > 0 else None)
                 for r in all_acs}

# --- 3. Utility territory mapping (county-level) ---
# Pepco=$21/mo, BGE=$18/mo, Dominion=$16/mo (IEEFA May 2025)
UTILITY_MAP = {
    "11001":{"utility":"Pepco","monthly_cost":21.0,"pjm_share":10.0},
    "24031":{"utility":"Pepco","monthly_cost":21.0,"pjm_share":10.0},
    "24033":{"utility":"Pepco","monthly_cost":21.0,"pjm_share":10.0},
    "24017":{"utility":"Pepco","monthly_cost":21.0,"pjm_share":10.0},
    "24009":{"utility":"Pepco","monthly_cost":21.0,"pjm_share":10.0},
    "24005":{"utility":"BGE","monthly_cost":18.0,"pjm_share":8.0},
    "24510":{"utility":"BGE","monthly_cost":18.0,"pjm_share":8.0},
    "24003":{"utility":"BGE","monthly_cost":18.0,"pjm_share":8.0},
    "24013":{"utility":"BGE","monthly_cost":18.0,"pjm_share":8.0},
    "24025":{"utility":"BGE","monthly_cost":18.0,"pjm_share":8.0},
    "24027":{"utility":"BGE","monthly_cost":18.0,"pjm_share":8.0},
    "24035":{"utility":"BGE","monthly_cost":18.0,"pjm_share":8.0},
}
# VA default = Dominion $16/mo; other MD = Other PJM $16/mo

# --- 4. Build merged tract layer with attributes ---
# (see build_layers() in qgis_build_full.py)

print("Script template written. See qgis_build_full.py for complete layer-building code.")
