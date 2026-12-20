# bio-plotting

English | [中文说明](README.zh-CN.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Academic Homepage](https://img.shields.io/badge/Homepage-sunxiangrong.github.io-17324D)](https://sunxiangrong.github.io)

Publication figure catalog, statistical QA checklist, and plotting workflow index accumulated across multi-tissue regulatory genomics (**SheepGTEx**, **SheepEpimap**), single-cell trait mapping (**SheepCA**), and cross-species post-GWAS studies.

Authorship context: SheepGTEx — **X. Sun\*** (co-first author); SheepEpimap — **X. Sun\*†** (co-first author and co-corresponding author); SheepCA — X. Zhang\*, **X. Sun\*** (second co-first author).

*\* Equal contribution (co-first authors) · † Corresponding author (co-corresponding author where marked).*

## Scope & Architecture

This repository covers **figure design, statistical QA guardrails, and retrieval** after upstream data processing:

- **`catalog.tsv`** — structured catalog of 28 publication figure types across population genetics (`POP-*`), regulatory/interaction QTL & colocalisation (`QTL-*`), single-cell & cross-species trait mapping (`SC-*`), machine-learning validation (`ML-*`), and pipeline reporting (`OPS-*`), paired with mandatory pre-publication QA checks (denominator verification, multiple-testing scope, coordinate-system alignment, and non-overclaiming boundaries).
- **`find_figure.py`** — lightweight zero-dependency CLI search helper to query the figure catalog by statistical method, chart type, or figure ID.
- **`GUIDE.md`** — usage notes and scope boundary with upstream analysis repositories.

Interactive, one-click runnable plotting templates (`DEMO_MODE=True` on Google Colab) and upstream HPC pipelines are maintained in **[`BioMultiOmics-Toolkit`](https://github.com/sunxiangrong/BioMultiOmics-Toolkit)** (`02_interactive_notebooks/01_shared_plotting_templates/`).

## Quick Start

```bash
# Search figure workflows and mandatory QA checks by keyword
python3 find_figure.py coloc
python3 find_figure.py single-cell
python3 find_figure.py upset
```

## Related Public Repositories

- **[`BioMultiOmics-Toolkit`](https://github.com/sunxiangrong/BioMultiOmics-Toolkit)** — HPC data-processing pipelines, 12 multi-omics/post-GWAS method modules, and 12 Colab-ready plotting & analysis notebooks.
- **[`SheepCellAtlas`](https://github.com/sunxiangrong/SheepCellAtlas)** — Public genetics and figure-generation codebase for the Sheep Cell Atlas (`SheepCA`).
- **Academic Homepage** — [https://sunxiangrong.github.io](https://sunxiangrong.github.io)

**Contact:** [xiangrong.sun@ucdconnect.ie](mailto:xiangrong.sun@ucdconnect.ie) · **GitHub:** [github.com/sunxiangrong](https://github.com/sunxiangrong)

— Xiangrong
