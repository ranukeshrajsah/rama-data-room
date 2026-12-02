---
title: Coverage Heatmap by Subtopic
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/42_PROGRESS_REGISTRY/COVERAGE_HEATMAP.md
document_type: document
last_reviewed: 2026-11-30
status: "Visual coverage map; complements `DIVISION_COMPLETION_CHECKLISTS.md` (topic-level ✅/◐/○) with a density view."
---
# Coverage Heatmap by Subtopic

**RQFI — Progress Registry**
**Status:** Visual coverage map; complements `DIVISION_COMPLETION_CHECKLISTS.md` (topic-level ✅/◐/○) with a density view.

---

## 1. Reading the Heatmap

Coverage density per division, scored 0–4:

| Score | Meaning |
|---|---|
| 4 | Deep — flagship topics have multi-file, multi-layer coverage |
| 3 | Strong — most topics covered, good depth |
| 2 | Partial — topics covered but uneven depth or notable holes |
| 1 | Thin — overview-level only, or severe duplication masking gaps |
| 0 | Empty/missing |

Scores integrate: topic coverage %, mean depth (words/file), layer completeness (L1–L5), and integrity (dedup status). A division can score 3 on topics but drop to 2 on integrity (Divisions 11, 12).

## 2. Division Heatmap

```
Division                          Score  Coverage  Depth  Layers  Integrity
─────────────────────────────────────────────────────────────────────────────
01 Math Foundations                ████  100%     Deep   L1-L3   Clean
02 Stochastic Finance              ███░   89%     Good   L1-L3   ◐ dup 09_*
03 Financial Economics             ██░░   74%     Good   L1-L3   Clean
04 Financial Instruments           ███░   94%     Good   L1-L2   ◐ conv gap
05 Derivatives Pricing             ████  100%     Deep   L1-L4   Clean
06 Volatility Modeling             ████  100%     Good   L1-L3   Clean
07 Fixed Income                    ███░   91%     Good   L1-L3   ◐ infl gap
08 Credit Risk                     ████  100%     Good   L1-L3   Clean
09 Counterparty/XVA                ███░   94%     Good   L1-L3   ◐ SIMM gap
10 Risk Management                 ███░   93%     Uneven L1-L3   ◐ lattice gap
11 Portfolio Theory                ██░░   ~80%    Thin   L1-L3   ✗ TRIPLE DUP
12 Quantitative Trading            ██░░   ~84%    Thin   L1-L3   ✗ HEAVY DUP
13 Market Microstructure           ████  100%     Deep   L1-L4   Clean
14 Time Series & Econometrics      ███░   ~97%    Good   L1-L3   ◐ HF gap
15 ML in Finance                   ████  100%     Good   L1-L3   Clean
16 Statistical Research            ███░   ~96%    Good   L1-L3   ◐ causal gap
17 Numerical Methods               ████  100%     Good   L1-L4   Clean
18 Data Engineering                ██░░   86%     Thin   L1-L2   ◐ finance gap
19 Software Engineering            ████  100%     Good   L1-L3   Clean
20 Research Infrastructure         ███░  100%     Good   L1-L2   Clean
21 International Finance           ███░   94%     Good   L1-L3   ◐ EM debt gap
22 Commodities & Energy            ███░   94%     Good   L1-L3   ◐ power gap
23 Digital Assets & DeFi           ███░   90%     Good   L1-L3   ◐ time-sensitive
24 Structured Finance              ████  100%     Good   L1-L3   Clean
25 Regulation & Governance         ███░  100%     Good   L1-L2   ◐ Basel IV evolving
26 Financial Institutions          ███░   92%     Good   L1-L2   ◐ insurance gap
27 Macro-Finance                   ███░   ~95%    Good   L1-L3   ◐ term premium
28 Advanced Research               ███░   ~90%    Good   L1-L3   ◐ maturity labels
29 Professional Practice           ███░  100%     Adeq   L1      Clean (H by design)
30 Integrated Applications         ███░   ~92%    Good   L5      ◐ prereq gaps
─────────────────────────────────────────────────────────────────────────────
Infrastructure 32 Equations/Models ███░   —        Good   L2      Clean
Infrastructure 33 Datasets         ██░░   —        Adeq   L1      ◐ PIT thin
Infrastructure 34 Knowledge Graph  ██░░   —        Thin   —       ◐ only 2 files
Infrastructure 35 Worked Examples  ██░░   —        Thin   L4      ◐ 7 files only
Infrastructure 36 Case Studies     ██░░   —        Adeq   L5      ◐ crisis-only
Infrastructure 37 Academic Lit     ███░   —        Good   L1      Clean
Infrastructure 38 Regulatory Docs  ██░░   —        Adeq   L1      ◐ Basel IV evolving
Infrastructure 39 Implementation   █░░░   —        Thin   L4      ◐ 2 files only
Infrastructure 40 Comparative      █░░░   —        Thin   —       ◐ 2 files only
Infrastructure 41 Quality Audits   ██░░   —        Adeq   —       ◐ framework only
```

## 3. Subtopic-Level Hotspots

Within divisions, specific subtopic clusters show coverage asymmetry:

### Hot (deep coverage)
- Option pricing exotics (05 §07–08, 17) — barrier/asian/lookback/digital/cliquet/autocallable/Bermudan all dedicated files.
- Volatility surface construction (06 §04, §13) — SVI/SSVI dedicated.
- Microstructure empirics (13 §14–16, §23–24) — tick cleaning, quality metrics, fragmentation, lead-lag all covered.
- XVA mechanics (09 §01–16) — most complete counterparty coverage in corpus.
- GARCH/econometrics core (14 §01–13) — univariate through forecast evaluation solid.

### Warm (covered, moderate depth)
- Portfolio optimization variants (11 §01–08, 26) — core covered; alternatives/tax/ESG thinner.
- Credit portfolio (08 §06–08, 12; 10 §16, 22) — covered across two divisions.
- ML for finance (15 all files) — compact but complete at overview-to-partial depth.
- Macro-finance (27 §01–20) — broad coverage; term-premium estimation thin.

### Cold (thin or missing)
- **Market-data infrastructure** (18): feeds, symbology, corporate actions, PIT databases — generic DE covered, finance-specific missing. **Coldest knowledge area relative to importance.**
- **L4/L5 layers corpus-wide**: worked examples (7 files) and code (2 files) vs 500+ knowledge files — ratio ~1:70, should be ~1:10.
- **Pension/insurance ALM** (11 §22/24, 26 §07–08, 30 §17): allocation covered, liability-side modeling thin.
- **DeFi liquidation/MEV formalization** (23 §11, §17): overview-level; math missing.
- **HF econometrics** (14 §17, 13 §14): realized measures covered; microstructure-noise-robust estimators missing dedicated file.
- **Frontier maturity labeling** (28 §05, §28, §29): quantum/neuromorphic present but need honest maturity grades.

## 4. Heatmap by Layer (Corpus-Wide)

```
Layer  Coverage pattern                          Density
L1     ████████████████████████████████████████  ████████░░  Strong
L2     ████████████████████████████████████░░░░  ██████░░░░  Good
L3     ██████████████████████████████████░░░░░░  █████░░░░░  Good
L4     ████████████░░░░░░░░░░░░░░░░░░░░░░░░░░░░  ██░░░░░░░░  Thin
L5     ██████████░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░  ██░░░░░░░░  Thin (crisis-only)
```

**Interpretation:** the corpus is top-heavy at L1–L3 (facts/derivations/models) and bottom-light at L4–L5 (code/cases). For an AI platform, this means strong *explanation* and *derivation* capability but weaker *computation* and *narrative grounding*. Rebalancing toward L4/L5 is the highest-value content direction for v0.2→v1.0.

## 5. Division Pairs Worth Cross-Checking

Boundaries where the heatmap suggests possible overlap or gap:

| Pair | Concern |
|---|---|
| 05 ↔ 06 | Vol derivatives appear in both — boundary rule documented but verify no duplication |
| 08 ↔ 09 | Credit vs counterparty — clean split but WWR appears in both (intentional) |
| 10 ↔ 09 | XVA capital in both — 10 §28 vs 09 §09; verify consistency |
| 11 ↔ 12 | Portfolio vs trading — strategy files in 12 may duplicate allocation content |
| 14 ↔ 15 | TS-ML overlap — 14 §23 vs 15 §08; boundary is method-vs-application |
| 23 ↔ 04 | Digital instruments catalog (04 §17) vs DeFi mechanics (23) — verify no double-coverage |
| 25 ↔ 38 | Regulation division vs regulatory documents store — intentional split (analysis vs source texts) |

## 6. Heatmap Update Protocol

- Scores updated at each batch close and each release tag.
- Score changes require one-line justification in the batch log.
- A division's score may rise on coverage while falling on integrity (e.g., adding files to Div 12 before dedup would worsen its score despite more content) — integrity penalties are explicit in the table.
