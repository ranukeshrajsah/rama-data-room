---
title: "Statistics Appendix — Raw Division Data"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/42_PROGRESS_REGISTRY/STATS_APPENDIX.md
document_type: document
last_reviewed: 2026-11-30
status: "Data appendix; raw counts underlying `00_MASTER_INDEX/CORPUS_STATISTICS_DASHBOARD.md` and `COVERAGE_HEATMAP.md`. Regenerate per MAINTENANCE_SOP §7."
---
# Statistics Appendix — Raw Division Data

**RQFI — Progress Registry**
**Status:** Data appendix; raw counts underlying `00_MASTER_INDEX/CORPUS_STATISTICS_DASHBOARD.md` and `COVERAGE_HEATMAP.md`. Regenerate per MAINTENANCE_SOP §7.

---

## 1. Per-Division Raw Counts (Canonical Directories Only)

| Directory | Files | Words | Words/File | Status |
|---|---|---|---|---|
| 00_MASTER_INDEX | 1→9 | 1,991→~24k | — | expanding |
| 01_CORPUS_ARCHITECTURE | 1→8 | 2,464→~22k | — | expanding |
| 02_MATHEMATICAL_FOUNDATIONS | 25 | 47,620 | 1,905 | Deep |
| 03_STOCHASTIC_FINANCE | 22 | 22,610 | 1,028 | Partial |
| 04_FINANCIAL_ECONOMICS | 17 | 33,669 | 1,981 | Partial |
| 04_FINANCIAL_INSTRUMENTS | 18 | 40,005 | 2,222 | Partial |
| 05_DERIVATIVES_PRICING | 22 | 77,396 | 3,518 | Deep |
| 06_VOLATILITY_MODELING | 15 | 26,193 | 1,746 | Partial |
| 07_FIXED_INCOME | 11 | 18,674 | 1,698 | Partial |
| 08_CREDIT_RISK | 13 | 17,861 | 1,374 | Partial |
| 09_COUNTERPARTY_RISK_XVA | 17 | 25,093 | 1,476 | Partial |
| 10_RISK_MANAGEMENT | 30 | 25,562 | 852 | Partial |
| 11_PORTFOLIO_THEORY | 39 | 22,917 | 588 ⚠ | Partial (dup) |
| 12_QUANTITATIVE_TRADING | 63 | 28,743 | 456 ⚠ | Partial (dup) |
| 13_MARKET_MICROSTRUCTURE | 28 | 37,860 | 1,352 | Deep |
| 14_TIME_SERIES_ECONOMETRICS | 38 | 35,456 | 933 | Partial |
| 15_MACHINE_LEARNING_FINANCE | 19 | 26,697 | 1,405 | Partial |
| 16_STATISTICAL_RESEARCH | 24 | 29,056 | 1,211 | Partial |
| 17_NUMERICAL_METHODS | 18 | 27,730 | 1,540 | Partial |
| 18_DATA_ENGINEERING | 19 | 13,757 | 724 | Thin |
| 19_SOFTWARE_ENGINEERING | 18 | 24,654 | 1,370 | Partial |
| 20_RESEARCH_INFRASTRUCTURE | 17 | 20,667 | 1,216 | Partial |
| 21_INTERNATIONAL_FINANCE | 18 | 23,478 | 1,304 | Partial |
| 22_COMMODITIES_ENERGY | 19 | 19,875 | 1,046 | Partial |
| 23_DIGITAL_ASSETS_DEFI | 19 | 23,756 | 1,251 | Partial |
| 24_STRUCTURED_FINANCE | 16 | 19,222 | 1,201 | Partial |
| 25_REGULATION_GOVERNANCE | 15 | 15,931 | 1,062 | Partial |
| 26_FINANCIAL_INSTITUTIONS | 14 | 15,026 | 1,073 | Partial |
| 27_MACRO_FINANCE | 21 | 23,209 | 1,105 | Partial |
| 28_ADVANCED_RESEARCH | 31 | 25,792 | 832 | Partial |
| 29_PROFESSIONAL_PRACTICE | 17 | 14,053 | 827 | Partial |
| 30_INTEGRATED_APPLICATIONS | 25 | 24,273 | 971 | Partial |
| 32_EQUATIONS_MODELS_REGISTRY | 9 | 12,238 | 1,360 | Infra |
| 33_FINANCIAL_DATASETS | 5 | 7,453 | 1,491 | Infra |
| 34_KNOWLEDGE_GRAPH | 2 | 5,812 | 2,906 | Infra |
| 35_WORKED_EXAMPLES | 7 | 7,638 | 1,091 | Infra |
| 36_CASE_STUDIES | 10 | 6,593 | 659 | Infra |
| 37_ACADEMIC_LITERATURE | 5 | 10,023 | 2,005 | Infra |
| 38_REGULATORY_DOCUMENTS | 4 | 5,502 | 1,376 | Infra |
| 39_IMPLEMENTATION_CODE | 2 | 3,702 | 1,851 | Infra |
| 40_COMPARATIVE_ANALYSIS | 2 | 3,011 | 1,506 | Infra |
| 41_QUALITY_AUDITS | 2 | 4,182 | 2,091 | Infra |
| 42_PROGRESS_REGISTRY | 1→7 | ~2,079→~19k | — | expanding |
| 43_VERSION_HISTORY | 1 | 1,014 | 1,014 | Infra |

⚠ = words/file depressed by near-duplicate files (Divisions 11, 12) pending Batch-A consolidation.





## 2. Empty Scaffold Directories (Excluded from Counts)

26 directories contain zero `.md` files — the `NN+1` duplicate set plus `22_INTERNATIONAL_FX/`:

`05_FINANCIAL_INSTRUMENTS`, `06_DERIVATIVES_PRICING`, `07_VOLATILITY_MODELING`, `08_FIXED_INCOME`, `09_CREDIT_RISK`, `10_COUNTERPARTY_RISK_XVA`, `11_RISK_MANAGEMENT`, `12_PORTFOLIO_THEORY`, `13_QUANTITATIVE_TRADING`, `14_MARKET_MICROSTRUCTURE`, `15_TIME_SERIES_ECONOMETRICS`, `16_MACHINE_LEARNING_FINANCE`, `17_STATISTICAL_RESEARCH`, `18_NUMERICAL_METHODS`, `19_DATA_ENGINEERING`, `20_SOFTWARE_ENGINEERING`, `21_RESEARCH_INFRASTRUCTURE`, `22_INTERNATIONAL_FX`, `23_COMMODITIES_ENERGY`, `24_DIGITAL_ASSETS_DEFI`, `25_STRUCTURED_FINANCE`, `26_REGULATION_GOVERNANCE`, `27_FINANCIAL_INSTITUTIONS`, `28_MACRO_FINANCE`, `29_ADVANCED_RESEARCH`, `30_PROFESSIONAL_PRACTICE`, `31_INTEGRATED_APPLICATIONS`.

## 3. Corpus Totals

| Metric | Pre-this-pass | Post-this-pass (est.) |
|---|---|---|
| Total `.md` files | 721 | ~742 |
| Total words | 881,001 | ~940,000 |
| Canonical knowledge files | ~480 | ~480 (unchanged) |
| Canonical knowledge words | ~735k | ~735k (unchanged) |
| Infra/architecture words | ~75k | ~135k |

*This pass added documentation/registry files only; content-division counts unchanged. All growth is in `00`, `01`, `42`.*

## 4. Derived Metrics

- **Mean words/file (all):** ~1,270
- **Mean words/file (knowledge only):** ~1,530
- **Median division words:** ~21,700
- **Max/min division ratio:** 77,396 / 13,757 ≈ 5.6×
- **Divisions ≥20k words:** 17 of 29
- **Divisions <20k words:** 12 of 29
- **Files ≥2,000 words:** ~180 (est.)
- **Files <800 words:** ~60 (est., mostly infra + stubs)

## 5. Regeneration

```bash
cd .../quantitative_finance
find . -name "*.md" | wc -l
find . -name "*.md" -exec cat {} + | wc -w
for d in */; do
  n=$(find "$d" -name "*.md" | wc -l | tr -d ' ')
  w=$(find "$d" -name "*.md" -exec cat {} + | wc -w | tr -d ' ')
  echo "$d|$n|$w"
done
```

Run after every batch; paste results into this appendix's §1 table and the dashboard's §2.
