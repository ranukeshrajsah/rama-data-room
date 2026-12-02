---
title: Corpus Statistics Dashboard
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/00_MASTER_INDEX/CORPUS_STATISTICS_DASHBOARD.md
document_type: document
last_reviewed: 2026-11-30
method: "`find . -name \"*.md\" | wc -l` for file counts; `wc -w` summed over all files for words; per-division aggregation by directory. Generated at last audit pass; regenerate with the commands in §5 after each batch."
---
# Corpus Statistics Dashboard

**RQFI Corpus — Master Index Supplement**
**Method:** `find . -name "*.md" | wc -l` for file counts; `wc -w` summed over all files for words; per-division aggregation by directory. Generated at last audit pass; regenerate with the commands in §5 after each batch.

---

## 1. Headline Metrics

| Metric | Value |
|---|---|
| Total `.md` files | ~735 (incl. scaffolds excluded: ~532 canonical + infra) |
| Total words | ~906,000 |
| Knowledge divisions (canonical) | 29 populated (`02`–`30`) |
| Infrastructure divisions | 13 (`00`,`01`,`32`–`43`) |
| Empty scaffold directories | 26 (`NN+1` duplicates + `22_INTERNATIONAL_FX`) |
| Largest division | 05_DERIVATIVES_PRICING — 22 files, ~77,400 words |
| Most files | 12_QUANTITATIVE_TRADING — 63 files, ~28,700 words (inflated by duplicates) |
| Deepest division | 02_MATHEMATICAL_FOUNDATIONS — 25 files, ~47,600 words |
| Thinnest division | 18_DATA_ENGINEERING — 19 files, ~13,800 words |
| Infrastructure share | ~9% of total words |

## 2. Words per Division (Descending)

| Rank | Division | Files | Words | Words/file |
|---|---|---|---|---|
| 1 | 05 Derivatives Pricing | 22 | 77,396 | 3,518 |
| 2 | 02 Mathematical Foundations | 25 | 47,620 | 1,905 |
| 3 | 04 Financial Instruments | 18 | 40,005 | 2,222 |
| 4 | 13 Market Microstructure | 28 | 37,860 | 1,352 |
| 5 | 04 Financial Economics | 17 | 33,669 | 1,981 |
| 6 | 14 Time Series & Econometrics | 38 | 35,456 | 933 |
| 7 | 12 Quantitative Trading | 63 | 28,743 | 456 ⚠ |
| 8 | 06 Volatility Modeling | 15 | 26,193 | 1,746 |
| 9 | 15 ML in Finance | 19 | 26,697 | 1,405 |
| 10 | 16 Statistical Research | 24 | 29,056 | 1,211 |
| 11 | 10 Risk Management | 30 | 25,562 | 852 |
| 12 | 28 Advanced Research | 31 | 25,792 | 832 |
| 13 | 09 Counterparty Risk & XVA | 17 | 25,093 | 1,476 |
| 14 | 19 Software Engineering | 18 | 24,654 | 1,370 |
| 15 | 30 Integrated Applications | 25 | 24,273 | 971 |
| 16 | 21 International Finance | 18 | 23,478 | 1,304 |
| 17 | 23 Digital Assets & DeFi | 19 | 23,756 | 1,251 |
| 18 | 27 Macro-Finance | 21 | 23,209 | 1,105 |
| 19 | 11 Portfolio Theory | 39 | 22,917 | 588 ⚠ |
| 20 | 03 Stochastic Finance | 22 | 22,610 | 1,028 |
| 21 | 22 Commodities & Energy | 19 | 19,875 | 1,046 |
| 22 | 24 Structured Finance | 16 | 19,222 | 1,201 |
| 23 | 07 Fixed Income | 11 | 18,674 | 1,698 |
| 24 | 08 Credit Risk | 13 | 17,861 | 1,374 |
| 25 | 25 Regulation & Governance | 15 | 15,931 | 1,062 |
| 26 | 26 Financial Institutions | 14 | 15,026 | 1,073 |
| 27 | 29 Professional Practice | 17 | 14,053 | 827 |
| 28 | 18 Data Engineering | 19 | 13,757 | 724 |

⚠ = words/file depressed by near-duplicate files inflating the count.

## 3. Infrastructure Division Stats

| Division | Files | Words |
|---|---|---|
| 32 Equations & Models Registry | 9 | 12,238 |
| 33 Financial Datasets | 5 | 7,453 |
| 34 Knowledge Graph | 2 | 5,812 |
| 35 Worked Examples | 7 | 7,638 |
| 36 Case Studies | 10 | 6,593 |
| 37 Academic Literature | 5 | 10,023 |
| 38 Regulatory Documents | 4 | 5,502 |
| 39 Implementation Code | 2 | 3,702 |
| 40 Comparative Analysis | 2 | 3,011 |
| 41 Quality Audits | 2 | 4,182 |
| 42 Progress Registry | 1→7 | ~2,100 + new files |
| 43 Version History | 1 | 1,014 |
| 00/01 Architecture | 2→9 | ~4,500 + new files |

## 4. Derived Ratios

- **Knowledge : infrastructure word ratio:** ≈ 92 : 8. Target band per blueprint: 85–90 : 10–15 — infrastructure is slightly underweight; Division 39 (code) and 40 (comparative analysis) are the thinnest stores.
- **Mean file length (knowledge):** ~1,530 words.
- **Median division size:** ~21,000 words.
- **Coefficient of dispersion** (stdev/mean of division words): high — driven by Divisions 5 (77k) vs 18 (14k); skew is structural, not accidental, since derivatives pricing legitimately needs more depth.
- **Duplicate-file exposure:** Divisions 11, 12, and 3 (Stochastic Finance) carry an estimated 10–15% redundant word mass pending the Batch-A consolidation.

## 5. Regeneration Commands

```bash
cd .../quantitative_finance
# corpus totals
find . -name "*.md" -exec cat {} + | wc -w
find . -name "*.md" | wc -l
# per-division table
for d in */; do
  n=$(find "$d" -name "*.md" | wc -l | tr -d ' ')
  w=$(find "$d" -name "*.md" -exec cat {} + | wc -w | tr -d ' ')
  echo "$d|$n|$w"
done
# depth audit: files under 800 words (stub candidates)
find . -name "*.md" -exec wc -w {} + | awk '$1 < 800 && $2 != "total"'
```

## 6. Trend Notes

- The corpus crossed ~600k words during the Division 5 derivatives expansion; ~880k at last full audit; current target trajectory is First Edition ~600k *canonical* words after deduplication removes an estimated ~40–60k of redundant mass.
- File-count growth has outpaced word growth since the `12_QUANTITATIVE_TRADING` second wave (`50`–`74`) — the dashboard's words/file column is the early-warning metric for this failure mode.
