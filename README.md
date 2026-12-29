# LTL Mixed Pallet Item 640 Audit CLI

**Batch Item 640 Sec. 3(b) checks for mixed pallets: commodity weight shares, pallet-tare class, generic versus itemized rating, weight discrepancies and documentation gaps.**

Keywords: NMFC Item 640, mixed pallet freight class, pallet tare class, itemized BOL audit, weight discrepancy adjustment, LTL documentation.

This standalone Python 3.10+ project extends the interactive [LTLToolkit mixed pallet freight class calculator](https://ltltoolkit.com/tools/mixed-pallet-freight-class-calculator/) into an offline PC batch workflow. It uses only the Python standard library, keeps calculations inspectable, and produces CSV/JSON or document outputs that can be reviewed before a shipment is tendered. Project home: [LTLToolkit](https://ltltoolkit.com/).

![LTL Mixed Pallet Item 640 Audit CLI workflow](assets/workflow.svg)

## What this project adds

- Audit many pallets and commodities from one JSON manifest
- Calculate commodity shares and the 5% qualifying-class test for pallet tare
- Compare generic-BOL highest-class exposure with itemized results
- Allocate a positive terminal weight discrepancy to the highest-classed article for review
- Report missing packaging, BOL, packing-slip and pallet-weight-line evidence

The browser tools remain the fastest option for one interactive shipment. This repository is intended for repeatable desktop processing, larger manifests, rule-version audits and files that need to move through TMS/WMS/ERP workflows.

## Quickstart

No third-party runtime packages are required.

```bash
git clone https://github.com/anleeylee/ltl-mixed-pallet-audit-cli.git
cd ltl-mixed-pallet-audit-cli
python -m unittest discover -s tests -v
PYTHONPATH=src python -m ltl_mixed_pallet_audit.cli examples/pallets.json --json output/results.json --csv output/results.csv
```

On Windows PowerShell, set the module path for the current session before running:

```powershell
$env:PYTHONPATH = "src"
python -m ltl_mixed_pallet_audit.cli --help
```

## Calculation and rule basis

Commodity share = commodity weight ÷ (commodity weights + pallet tare). Generic BOL class = highest commodity class; qualifying tare class = lowest class among commodities at or above 5%.

1. Preserve full-precision source inputs and derived values during calculation.
2. Round only serialized display fields; never round density before class lookup.
3. Keep observed reference values, formula-derived outputs and synthetic scenarios distinct.
4. Treat outputs as planning evidence, not a carrier acceptance, legal or pricing decision.

## Public data asset

The companion Kaggle dataset is **[NMFC Item 640 Mixed Pallet Audit Scenarios](https://www.kaggle.com/datasets/leeanleey/ltl-item640-mixed-pallet-scenarios)**, released under **CC BY 4.0**. The GitHub `data/` directory mirrors the same tables so the complete workflow can be reproduced offline.

| Table | Rows | Provenance |
|---|---:|---|
| `item640_requirements.csv` | 7 | observed_secondary_rule |
| `mixed_pallet_scenarios.csv` | 30 | derived_from_synthetic_inputs |
| `weight_discrepancy_cases.csv` | 12 | derived_from_synthetic_inputs |
| `data_dictionary.csv` | 31 | Column names, types, definitions and provenance notes |

Reproduce every table without network access:

```bash
python scripts/reproduce_data.py --output output/reproduced-data
```

The reproduction script writes deterministic CSV snapshots. The unit tests independently exercise the calculation engine, boundary behavior and failure conditions. `data/SOURCES.md` records source URLs and the observed/derived/synthetic distinction.

## Input and output

Start from `examples/pallets.json`. Replace the synthetic identifiers and values with your own validated data. Outputs include explicit review flags where a commodity, NMFC item, service or carrier rule cannot be inferred safely.

```text
ltl-mixed-pallet-audit-cli/
├── README.md                 # Method, quickstart, sources and limitations
├── index.html                # GitHub Pages documentation site
├── sitemap.xml / robots.txt  # Independent indexing metadata
├── assets/workflow.svg       # Auditable workflow diagram
├── src/ltl_mixed_pallet_audit/       # Standalone Python implementation
│   ├── core.py               # Deterministic calculation engine
│   └── cli.py                # CSV/JSON command-line workflow
├── examples/pallets.json
├── tests/test_core.py        # Unit and boundary tests
├── data/                     # Mirror of the public CSV data asset
├── scripts/reproduce_data.py # Deterministic CSV reproduction
├── CITATION.cff              # Citation metadata
├── CONTRIBUTING.md / CHANGELOG.md
└── LICENSE / DATA_LICENSE    # MIT code / CC BY 4.0 data
```

## Limitations

- A documentation checklist is not a carrier acceptance decision
- No automatic commodity or NMFC item classification
- Weight-discrepancy allocation is a review model based on the cited rule, not a replacement for carrier documents

## Sources

- [LTLToolkit methodology](https://ltltoolkit.com/methodology/)
- [NMFTA National Motor Freight Classification](https://nmfta.org/nmfc/)
- [NMFTA mixed-freight / Item 110 guidance](https://help.nmfta.org/hc/en-us/articles/38932020695195-How-to-classify-a-mixed-freight-package-skid-or-crate)
- [NMFTA Disposition Bulletin 1375](https://nmfta.org/wp-content/media/2026/12/Disposition-Bulletin-1375.pdf)
- [Relevant LTLToolkit tool or guide](https://ltltoolkit.com/tools/mixed-pallet-freight-class-calculator/)

LTLToolkit is an independent planning reference and is not affiliated with or endorsed by NMFTA. NMFC and NMFTA are trademarks of their respective owner. Verify current NMFC items, NMFTA bulletins and carrier rules tariffs before booking.

## GitHub Pages

This repository includes a standalone `index.html`, `sitemap.xml`, `robots.txt` and an SVG workflow diagram. Enable **Settings → Pages → Deploy from a branch → main → /(root)** to publish the documentation at `https://anleeylee.github.io/ltl-mixed-pallet-audit-cli/`. The included release automation enables and verifies Pages after pushing.

## Contributing and license

See [CONTRIBUTING.md](CONTRIBUTING.md) and [CHANGELOG.md](CHANGELOG.md). Code is [MIT licensed](LICENSE); CSV data and reference documentation are [CC BY 4.0](DATA_LICENSE). When citing the dataset, use [CITATION.cff](CITATION.cff) and retain the relevant source and rule-version notes.
