# `C-02` — Dynamic Anaerobic Digestion (ADM1-Lite to Full BSM2) Simulator for Food-Waste Co-Digestion

![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Version](https://img.shields.io/badge/version-1.0.0-teal.svg)
![Cost](https://img.shields.io/badge/execution-₹0_open_source-brightgreen.svg)

> **Domain:** Biochemical & Bioprocess | **Tier:** Advanced | **Priority Score:** 8.10/10 (Rank #35)  
> **Contribution Class:** `Integration + Souring Resilience` | **Data Provenance:** `deterministic_bioprocess_ode`

## Engineering Problem
Municipal food-waste / canteen digesters frequently sour (VFA accumulation & pH crash) due to C/N imbalance, lipid overload, or ammonia inhibition during co-digestion.

## Scope & Implementation Summary
Dynamic Anaerobic Digestion (ADM1-lite 4-state: Carbohydrates/Proteins, VFA, Acidogens, Methanogens) simulator predicting biogas CH4 yield and VFA acidification souring under organic-loading shocks.

## Mathematical Model & Governing Equations
- Acidogenesis: $S_{org} \xrightarrow{\mu_1} VFA + X_1$
- Methanogenesis (VFA-inhibited Haldane): $\mu_2 = \mu_{2,max}\frac{VFA}{K_{s2} + VFA + VFA^2/K_{i2}}$

## Verification Plot
![Verification Plot](results/overview.png)



## Quickstart (₹0 Local Reproduction)
```bash
git clone https://github.com/25ch004-Anbu/adm1-codigestion-simulator.git
cd adm1-codigestion-simulator
python -m pip install -e ".[dev]"
ruff check src tests
pytest -v
python -m adm1_lite.cli --out-dir results
```

## Repository Layout
```text
adm1-codigestion-simulator/
├── src/adm1_lite/          # Pure typed engineering model & CLI
├── tests/                   # Unit tests, conservation & benchmark checks
├── docs/LIMITATIONS.md      # Honest scope, bounds & upgrade path
├── results/                 # Reproducible summary JSON, report & PNG figure
├── .github/workflows/ci.yml # Automated ruff + pytest CI
├── CITATION.cff
├── LICENSE
└── pyproject.toml
```

## Known Limitations & Honest Scope
See [docs/LIMITATIONS.md](docs/LIMITATIONS.md). All computational results are strictly separated from unperformed physical lab measurements; zero experimental/CFD/GPU data is fabricated.

## References
- Batstone, D. J., et al. (2002). IWA Anaerobic Digestion Model No. 1 (ADM1). *Water Sci. Technol.*, 45(10), 65-73.

## Citation
Cite using [`CITATION.cff`](CITATION.cff) — `https://github.com/25ch004-Anbu/adm1-codigestion-simulator`.
