# The Hidden Ratepayer Tax — DMV Data Center Capacity Map

A Census-tract choropleth estimating the monthly household cost increase
attributable to PJM capacity-market spikes driven by Northern Virginia data-center load.

## Two frames

**Frame 1 — Monthly cost increase per household**  
Color by utility territory (Pepco / BGE / Dominion), shade by income tier.  
- Pepco (DC + Montgomery/PG County MD): ~$21/mo (+$10 traceable to PJM capacity)  
- BGE (Baltimore area): ~$18/mo  
- Dominion + Other PJM (VA): ~$16/mo  
Income opacity overlay: brightest = lowest income = highest relative burden.

**Frame 2 — Simulated uncapped PJM capacity price (2026/27 BRA)**  
- DOM LDA (Virginia): **$542.83/MW-day** (simulated uncapped, Table 3)  
- RTO-wide (DC/MD): **$529.80/MW-day**  
Demonstrates how the DOM load pocket, dominated by NoVA data centers,
would have separated at a higher price without the FERC cap.

## Key stats
| Metric | Value | Source |
|--------|-------|--------|
| Excess PJM ratepayer cost | $9.3B/yr | IEEFA May 2025 |
| 2026/27 BRA clearing (capped) | $329.17/MW-day | PJM Jul 2025 |
| 2027/28 BRA clearing | $333.44/MW-day | PJM Dec 2025 |
| 2027/28 RTO shortfall | 6,623 MW (5,100 MW data centers) | PJM Dec 2025 |
| VA SCC large-load rate class | Effective Jan 2027 | VA SCC Nov 2025 |

## Sources
- IEEFA, *Excess Costs in PJM Capacity Markets* (May 2025)
- PJM, BRA 2026/27 and 2027/28 results reports
- VA SCC Case No. PUR-2024 (Dominion large-load tariff)
- Census ACS 5-yr 2023 (B19013 median HH income)
- Census TIGER/Line 2023 tract boundaries
- JLARC, *Virginia Data Center Study* (December 2024)

## Files
```
ratepayer_map/
├── ratepayer_map.qgz          # QGIS 4 project
├── data/
│   ├── tracts_11/             # DC tract shapefile
│   ├── tracts_24/             # MD tract shapefile
│   ├── tracts_51/             # VA tract shapefile
│   ├── acs_income.json        # ACS B19013 by tract
│   ├── counties_us/           # National county boundaries
│   └── utility_map.json       # County→utility territory mapping
├── outputs/
│   └── ratepayer_map_FINAL_300dpi.png
└── scripts/
    └── build_map.py           # Reproducible build script
```
