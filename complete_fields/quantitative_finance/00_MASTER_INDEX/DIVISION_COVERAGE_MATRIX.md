---
title: Division-by-Division Coverage Matrix
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/00_MASTER_INDEX/DIVISION_COVERAGE_MATRIX.md
document_type: document
last_reviewed: 2026-11-30
status: "Living document; regenerated each curation pass"
scope: "All knowledge divisions (canonical numbering `02`–`30`), infrastructure divisions (`32`–`43`), and the architecture layer (`00`, `01`)."
---
# Division-by-Division Coverage Matrix

**RQFI Corpus — Master Index Supplement**
**Status:** Living document; regenerated each curation pass
**Scope:** All knowledge divisions (canonical numbering `02`–`30`), infrastructure divisions (`32`–`43`), and the architecture layer (`00`, `01`).

---

## 1. How to Read This Matrix

Each row describes one division: its canonical directory, file count, approximate word count, dominant topic clusters (derived from actual filenames on disk), declared depth status, and the primary canonical references the division is expected to lean on. Word counts are computed by `wc -w` over all `*.md` files in the directory; they include the `00_DIVISION_OVERVIEW` file where present.

Depth status vocabulary:

- **Deep** — division overview plus 15+ topical files; most files 1,500–4,000 words.
- **Partial** — overview plus topical files but uneven depth; some topics remain single-file stubs.
- **Overview** — overview file(s) plus a handful of topical files, typically < 20 files.
- **Thin** — fewer than 10 files or < 15,000 words; flagged for the gap-analysis fill list.

> **Numbering note.** The corpus contains a legacy duplicate directory set (`NN+1` numbered directories, e.g., `05_FINANCIAL_INSTRUMENTS/` alongside canonical `04_FINANCIAL_INSTRUMENTS/`). All `NN+1` directories are empty scaffolds retained for backward compatibility; this matrix reports only populated canonical directories.

---

## 2. Knowledge Divisions — Coverage Matrix

### Division 1 — Mathematical Foundations (`02_MATHEMATICAL_FOUNDATIONS/`)

| Metric | Value |
|---|---|
| Files | 25 |
| Words | ~47,600 |
| Status | **Deep** |

Topic list: division overview; calculus; linear algebra; probability theory; optimization; partial differential equations; measure theory; Fourier analysis; complex analysis; convex analysis; information theory; game theory; special functions; numerical analysis; ordinary differential equations; Laplace transforms; graph theory; combinatorics; functional analysis; probability distributions; stochastic processes; real and functional analysis; numerical linear algebra; matrix and tensor analysis; calculus of variations.

Assessment: the strongest division in the corpus. Gaps are at the frontier (e.g., rough-path-specific functional analysis depth, quantum-probability foundations) and are deferred to Division 28.

### Division 2 — Stochastic Finance (`03_STOCHASTIC_FINANCE/`)

| Metric | Value |
|---|---|
| Files | 22 |
| Words | ~22,600 |
| Status | **Partial → Deep** |

Topic list: overview; Brownian motion; Itô calculus; martingales; SDEs; Girsanov's theorem; Poisson processes; Lévy processes; Lévy models detail; geometric Brownian motion; Merton jump-diffusion; affine processes; Markov generators and Feller theory; stochastic control / HJB; viscosity solutions; optimal stopping; reflected SDEs and jumps; numerical SDE methods; Malliavin calculus and white noise / rough paths; stochastic volatility (Heston, SABR, rough vol).

Assessment: machinery is well covered. Duplication exists between `09_LEVY_MODELS_DETAIL`, `09_ROUGH_PATHS_AND_SIGNATURE_METHODS_FINANCE`, and `09_ROUGH_PATHS_AND_SIGNATURE_METHODS_IN_FINANCE` — three files sharing the `09_` prefix should be consolidated or cross-linked.

### Division 3 — Financial Economics (`04_FINANCIAL_ECONOMICS/`)

| Metric | Value |
|---|---|
| Files | 17 |
| Words | ~33,700 |
| Status | **Partial** |

Topic list: overview; no-arbitrage; CAPM; general equilibrium; consumption-based asset pricing; factor models; market efficiency; behavioral finance; information economics; incomplete markets; learning and rational expectations; sunspot equilibria; herding and information cascades; limits to arbitrage; microstructure foundations; noise-trader models; social networks in finance.

Assessment: pricing-theory core is solid. Missing depth: recursive utility / Epstein–Zin in dedicated file, long-run risks (Bansal–Yaron), rare disasters (Barro), intermediary asset pricing (He–Krishnamurthy), and international asset pricing linkage to Division 21.

### Division 4 — Financial Instruments (`04_FINANCIAL_INSTRUMENTS/`)

| Metric | Value |
|---|---|
| Files | 18 |
| Words | ~40,000 |
| Status | **Partial** |

Topic list: overview; equity instruments; debt instruments; money-market instruments; derivatives catalog; structured products; hybrid capital; commodity instruments; currency instruments; private-market instruments; insurance instruments; securitized products; fund instruments; green/sustainable instruments; emerging-market instruments; municipal and agency debt; inflation/pension/guarantee instruments; digital asset instruments.

Assessment: broad catalog coverage. Market-convention tables (day-count, calendars, settlement cycles) are thinner than product descriptions — flagged in the gap register.

### Division 5 — Derivatives Pricing (`05_DERIVATIVES_PRICING/`)

| Metric | Value |
|---|---|
| Files | 22 |
| Words | ~77,400 |
| Status | **Deep (largest division)** |

Topic list: overview; Black–Scholes; Black–Scholes deep-dive; binomial/trinomial trees; finite-difference PDE; Monte Carlo / QMC; variance reduction; barrier/asian/lookback/digital exotics; cliquets/autocallables/bermudans; IR swaps/caps/floors/swaptions; IR exotics (CMS, LMM); CDS; CDO/TRS/nth-to-default; FX derivatives; commodity derivatives; weather derivatives; variance swaps / VIX products; early exercise and optimal stopping; calibration (SABR, SVI, local vol); hedging and Greeks; model risk and validation/XVA; ML pricing.

Assessment: deepest pricing coverage. Watch for overlap with Divisions 6, 8, 9 — the boundary rule is that Division 5 owns *pricing mechanics*, Division 6 owns *volatility dynamics*, Division 8 owns *credit events*, Division 9 owns *counterparty exposure*.

### Division 6 — Volatility Modeling (`06_VOLATILITY_MODELING/`)

| Metric | Value |
|---|---|
| Files | 15 |
| Words | ~26,200 |
| Status | **Partial** |

Topic list: overview; Heston; historical/realized/implied volatility; GARCH family; implied volatility surfaces; stochastic volatility; rough volatility; volatility forecasting; volatility risk premium; jumps and semimartingales; high-frequency volatility estimation; multivariate volatility; volatility derivatives; surface construction (SVI/SSVI); vol-of-vol and exotic vol products.

### Division 7 — Fixed Income (`07_FIXED_INCOME/`)

| Metric | Value |
|---|---|
| Files | 11 |
| Words | ~18,700 |
| Status | **Partial** |

Topic list: bond mathematics and valuation; yield-curve construction and bootstrapping; duration/convexity/key-rate risk; short-rate models (Vasicek, CIR, Hull–White); HJM/LMM and multi-curve frameworks; IR options; embedded options, MBS, inflation-linked bonds; term-structure empirics, negative rates, immunization; exotic rates; structured notes, CMS, curve trading.

### Division 8 — Credit Risk (`08_CREDIT_RISK/`)

| Metric | Value |
|---|---|
| Files | 13 |
| Words | ~17,900 |
| Status | **Partial** |

Topic list: PD/LGD/EAD expected-loss framework; structural models (Merton/KMV); reduced-form intensity models; spreads, ratings, migrations; CDS pricing; copulas, CreditMetrics, large homogeneous pool; CDO tranches and base correlation; portfolio simulation and wrong-way risk; Basel IRB and CVA capital; IFRS 9 / CECL provisioning; wrong-way risk, XVA, sovereign and climate credit; portfolio optimization, CDS basis, climate stress.

### Division 9 — Counterparty Risk & XVA (`09_COUNTERPARTY_RISK_XVA/`)

| Metric | Value |
|---|---|
| Files | 17 |
| Words | ~25,100 |
| Status | **Partial** |

Topic list: CCR and exposure basics; XVA definitions and replication; unilateral vs bilateral CVA; exposure modeling (EE/PE/EPE); PFE and gap risk; netting and collateral (CSA/VM/IM); SIMM/ISDA margining; wrong/right-way risk; SA-CCR/IMM capital; XVA desk operations; FVA; MVA/KVA; XVA hedging and Basel cleared trades; advanced XVA topics; XVA quantitative methods; worked examples.

### Division 10 — Risk Management (`10_RISK_MANAGEMENT/`)

| Metric | Value |
|---|---|
| Files | 30 |
| Words | ~25,600 |
| Status | **Partial** |

Topic list: VaR methodologies; expected shortfall and spectral risk; stress and reverse stress testing; economic capital and RAROC; operational risk (LDA/AMA); market risk and FRTB; liquidity risk; model risk and ERM; copulas and EVT; risk reporting, limits, KRIs; counterparty/wrong-way/XVA; systemic and macroprudential risk; concentration/correlation breakdowns; GARCH volatility forecasting; Bayesian forecasting; credit portfolio credit VaR; insurance hedging instruments; FX/commodity risk; deep-learning risk; capital allocation; liquidity-adjusted measures; credit portfolio optimization; scenario generation; model-risk quantification; insurance-linked securities; risk aggregation; systemic early warning; SA-CCR/CVA capital; regime detection.

Assessment: breadth is high but files are comparatively short — many topics are single-file overviews rather than deep treatments. Top gap: coherent first-principles treatment of the risk-measure lattice (coherence, law-invariance, elicitability) as a dedicated file.

### Division 11 — Portfolio Theory (`11_PORTFOLIO_THEORY/`)

| Metric | Value |
|---|---|
| Files | 39 |
| Words | ~22,900 |
| Status | **Partial (high file count, moderate depth)** |

Topic list: mean-variance; Black–Litterman/Bayesian; factor investing (multiple files); risk parity/all-weather (two files); shrinkage/minimum-variance/robust; rebalancing/transaction costs; performance attribution/IR; Kelly and dynamic allocation/LDI; hedge funds/CTAs; alternatives; tax-efficient portfolio; downside protection/portfolio insurance; multi-period optimization; behavioral portfolio; factor timing/regime detection; multi-asset allocation; ESG/SRI (three overlapping files); endowment model; retirement decumulation; completion portfolio/portable alpha; pension LDI (two files); minimum tracking error; fixed-income factor investing; constrained optimization; real assets/infrastructure (three files); dynamic asset allocation; tax-advantaged strategies.

Assessment: **internal duplication is the worst in the corpus** — `Real_Assets_Infrastructure` appears three times (`27`, `29`, `32`), `Factor_Investing_Comprehensive` twice (`35`, `37`), risk parity/all-weather twice (`04`, `34`). A deduplication pass is required before further expansion.

### Division 12 — Quantitative Trading (`12_QUANTITATIVE_TRADING/`)

| Metric | Value |
|---|---|
| Files | 63 |
| Words | ~28,700 |
| Status | **Partial (inflated file count)** |

Topic list (canonical `01`–`45` block): alpha frameworks/factor models; statistical arbitrage/pairs; mean reversion and momentum; market making (Avellaneda–Stoikov); optimal execution (Almgren–Chriss); microstructure/order flow; backtesting pitfalls; capacity/crowding/strategy lifecycle; crypto strategies; volatility trading; event-driven; ML strategies; HFT; options strategies; futures basis; stat-arb advanced; time-series momentum; currency macro; alternative data; smart routing; fixed-income quant; index/ETF arbitrage; commodity strategies; EM quant; research process; risk budgeting; FI relative value; variance swaps; structured products/exotics; regulatory arbitrage; behavioral/sentiment; innovation/inflation/rates; strategy risk management; distressed M&A; global macro; private markets quant; tail-risk/crisis alpha; credit FI quant; index/ETF arb (duplicate of 39 vs 22); government bond quant; REIT/real estate; convertible arb; MBS quant; EM debt quant.

Second block (`50`–`74`): a later wave of overlapping files — `Tail_Risk_Crisis_Alpha` (`50`, `56`, `60`, `68`), `Volatility_Trading_Strategies` (`10`, `53`), `Options_Volatility_Surface`/`Volatility_Surface_Dispersion` (`54`, `64`), `Innovation_Inflation_Rates` (`32`, `55`, `57`, `65`), `Machine_Learning_AI` (`69`). File count is inflated by near-duplicate filenames; effective topical coverage is closer to ~40 files.

### Division 13 — Market Microstructure (`13_MARKET_MICROSTRUCTURE/`)

| Metric | Value |
|---|---|
| Files | 28 |
| Words | ~37,900 |
| Status | **Deep** |

Topic list: overview; market organization (exchanges/ECNs/ATS/dark pools); order types and matching engines; limit-order-book dynamics; Glosten–Milgrom adverse selection; Kyle informed trading; Avellaneda–Stoikov market making; spread decomposition; price-impact models; latency infrastructure; HFT arms race; order-flow toxicity/VPIN; queue position; fragmentation; tick-data cleaning; market-quality metrics; intraday volatility/auctions/flash events; TCA and optimal execution; smart order routing; market-making practice; manipulation; other asset classes; connectivity protocols; liquidity commonality; price discovery/lead-lag; regulation and market design; practical guide; research frontiers.

### Division 14 — Time Series & Econometrics (`14_TIME_SERIES_ECONOMETRICS/`)

| Metric | Value |
|---|---|
| Files | 38 |
| Words | ~35,500 |
| Status | **Partial** |

Topic list: overview; AR/MA/ARMA/ARIMA; SARIMA/ETS/Theta; stationarity/unit roots; structural breaks; cointegration; VECM/BEKK; VAR/SVAR; state-space/Kalman; regime switching; long memory; nonlinear GARCH variants; Granger/Toda–Yamamoto causality; forecast evaluation (DM/MCS); bootstrap; nowcasting/MIDAS/dynamic factor; high-dimensional TS; realized volatility; copulas; extremes/heavy tails; nonlinear TS; functional TS; panel TS; ML time series; wavelets; stationarity transformations; robust estimation; simulation; data infrastructure; long-memory synthesis; workflow; R/Python implementation; advanced topics synthesis; event studies; credit-risk default TS; term-structure TS; derivatives-pricing TS.

### Division 15 — Machine Learning in Finance (`15_MACHINE_LEARNING_FINANCE/`)

| Metric | Value |
|---|---|
| Files | 19 |
| Words | ~26,700 |
| Status | **Partial** |

Topic list: overview; feature engineering (technical indicators); feature engineering (alt data/text/microstructure); cross-validation with purging/embargo/combinatorial CV; regularization; linear models/twists/GLM/quantile; tree ensembles (RF/GBM/XGBoost/LightGBM/CatBoost/NGBoost); MLP/CNN/TCN; LSTM/GRU/transformers/attention; RL fundamentals; RL for market making/execution/portfolio; NLP finance/sentiment/LLM embeddings/RAG; graph neural networks; autoencoders/VAEs; conformal prediction/UQ; interpretability (SHAP/LIME); leakage/overfitting pitfalls; hyperparameter optimization/drift; backtesting ML strategies.

### Division 16 — Statistical Research (`16_STATISTICAL_RESEARCH/`)

| Metric | Value |
|---|---|
| Files | 24 |
| Words | ~29,100 |
| Status | **Partial** |

Topic list: overview; hypothesis testing; multiple-testing corrections; Bayesian inference/conjugate priors; hierarchical models; MCMC (MH/Gibbs); HMC/NUTS; variational inference; Gaussian processes; bootstrap; information criteria; asymptotic theory; Bayesian nonparametrics/causal ML; causal inference (potential outcomes/IV/RDD/synthetic control/DID/matching); semiparametric/kernel regression/GAM; EVT (GEV/GPD/POT/Hill); robust statistics; survival analysis; spatial econometrics; mixed models; multivariate TS/state-space/VAR/cointegration; hierarchical Bayesian models; Bayesian model comparison/averaging/decision theory; nonparametric Bayesian methods.

### Division 17 — Numerical Methods (`17_NUMERICAL_METHODS/`)

| Metric | Value |
|---|---|
| Files | 18 |
| Words | ~27,700 |
| Status | **Partial** |

Topic list: overview; dense linear algebra factorizations; iterative solvers/sparse/preconditioning; root finding; unconstrained optimization; constrained optimization; stochastic/robust optimization; interpolation; numerical integration/quadrature; ODE solvers; PDE solvers; Monte Carlo variance reduction; automatic differentiation; numerical stability/conditioning; parallel computing; RNG/QMC; FFT; uncertainty quantification/polynomial chaos.

### Division 18 — Data Engineering (`18_DATA_ENGINEERING/`)

| Metric | Value |
|---|---|
| Files | 19 |
| Words | ~13,800 |
| Status | **Thin (lowest words-per-file in corpus)** |

Topic list: overview; pipeline architectures; database systems; data lakes/warehouses/lakehouse; file formats; streaming architectures; data quality/validation; schema evolution/versioning; partitioning/indexing/time series; data cataloging/lineage; reproducible pipelines; API design; cloud object storage; governance/compliance; data mesh; real-time analytics; data contracts; feature stores; data observability.

Assessment: many files are short overviews. This division is a priority fill target — market-data specifics (feeds, symbology, corporate actions, point-in-time databases) are under-covered relative to generic data-engineering breadth.

### Division 19 — Software Engineering (`19_SOFTWARE_ENGINEERING/`)

| Metric | Value |
|---|---|
| Files | 18 |
| Words | ~24,700 |
| Status | **Partial** |

Topic list: Python numerical ecosystem; C++/latency systems; memory/cache optimization; GPU (CUDA/CuPy/JAX); design patterns for trading; event-driven architecture; testing financial code; code quality/refactoring; debugging numerics; packaging/deployment/observability; low-latency networking; alternative stacks; numerical kernels; performance engineering; build systems; SIMD/cache-oblivious/NUMA/formal methods; distributed systems/kernel bypass/FPGA.

### Division 20 — Research Infrastructure (`20_RESEARCH_INFRASTRUCTURE/`)

| Metric | Value |
|---|---|
| Files | 17 |
| Words | ~20,700 |
| Status | **Partial** |

Topic list: experiment tracking; job schedulers; compute infrastructure; data versioning; notebooks vs scripts; reproducibility; CI/CD; collaborative tools; compute economics; archival/citation; compute scheduling; data pipelines; compute economics unit; reproducible environments; quantum computing in finance; cloud economics/data platforms/ML infrastructure.

### Division 21 — International Finance (`21_INTERNATIONAL_FINANCE/`)

| Metric | Value |
|---|---|
| Files | 18 |
| Words | ~23,500 |
| Status | **Partial** |

Topic list: exchange rates/PPP; interest parity; Dornbusch/Mundell–Fleming; balance of payments; currency crises; sovereign debt crises; capital controls; FX derivatives; EM currencies/carry; safe havens/intervention; exchange-rate regimes; FX microstructure; global imbalances; FX forecasting; EM sovereign debt; FX options/exotics/EM capital flows/sudden stops; currency regimes/IMF programs.

### Division 22 — Commodities & Energy (`22_COMMODITIES_ENERGY/`)

| Metric | Value |
|---|---|
| Files | 19 |
| Words | ~19,900 |
| Status | **Partial** |

Topic list: commodity pricing models; futures term structure; energy markets; electricity market design; renewable energy finance; metals; agriculture/shipping; commodity indices; weather derivatives; trading strategies/structured products; value-chain spreads; carbon markets; factor investing; commodity volatility; power markets; LNG markets; agricultural derivatives/power shapes/LNG/shipping; carbon markets/metals/indices.

### Division 23 — Digital Assets & DeFi (`23_DIGITAL_ASSETS_DEFI/`)

| Metric | Value |
|---|---|
| Files | 19 |
| Words | ~23,800 |
| Status | **Partial** |

Topic list: blockchain fundamentals; Ethereum/smart contracts; tokenomics; stablecoins; consensus (PoW/PoS/BFT/DPoS); EVM deep-dive; tokenomics supply/staking/governance/vesting; stablecoin types; DeFi primitives (AMM/lending/derivatives/yield); yield farming/liquidity mining; MEV; oracle problem; cross-chain bridges; NFT markets; crypto market structure; quantitative crypto strategies; DeFi risk; crypto regulation (securities vs commodities, Howey, MiCA).

### Division 24 — Structured Finance (`24_STRUCTURED_FINANCE/`)

| Metric | Value |
|---|---|
| Files | 16 |
| Words | ~19,200 |
| Status | **Partial** |

Topic list: overview; securitization types; waterfall/credit enhancement; tranche pricing/correlation; prepayment models; mortgage delinquency/default; covered bonds; project finance/PPP; CLOs; synthetic securitization; rating agency models; post-2008 reforms; ESG/whole-loan/servicer advances/triggers; advanced topics; quantitative methods; practice/case studies.

### Division 25 — Regulation & Governance (`25_REGULATION_GOVERNANCE/`)

| Metric | Value |
|---|---|
| Files | 15 |
| Words | ~15,900 |
| Status | **Partial** |

Topic list: overview; Basel III/IV; Solvency II; MiFID II; EMIR/Dodd–Frank/clearing; Volcker/ring-fencing; resolution regimes; conduct/market abuse; data privacy; AML/KYC/beneficial ownership; macroprudential policy/central banks/FSB; crisis/stress/model risk/operational resilience; global regulatory architecture; implementation/case studies; regulatory geography.

### Division 26 — Financial Institutions (`26_FINANCIAL_INSTITUTIONS/`)

| Metric | Value |
|---|---|
| Files | 14 |
| Words | ~15,000 |
| Status | **Partial** |

Topic list: overview; banking business models; money creation/fractional reserve; deposit insurance/bank runs; securitization/origination; asset management; insurance; pension systems; fintech business models; fintech regulation; shadow banking/NBFI/MMF; stablecoins/central banks/development/microfinance; future of institutions; banking economics/case studies.

### Division 27 — Macro-Finance (`27_MACRO_FINANCE/`)

| Metric | Value |
|---|---|
| Files | 21 |
| Words | ~23,200 |
| Status | **Partial** |

Topic list: overview; business cycle models; DSGE; monetary policy transmission; policy rules (Taylor and beyond); inflation dynamics/Phillips curve/NAIRU; fiscal multipliers; yield-curve term premium/forecasting; financial accelerator; housing/mortgage markets; global imbalances; exchange-rate regimes; liquidity trap/ZLB/QE; macroprudential policy; nowcasting; natural rate r*; global savings glut/demographics; CBDC/fintech/macro; fiscal dominance; inequality/secular stagnation/demographics.

### Division 28 — Advanced Research (`28_ADVANCED_RESEARCH/`)

| Metric | Value |
|---|---|
| Files | 31 |
| Words | ~25,800 |
| Status | **Partial (frontier coverage)** |

Topic list: overview; rough volatility/rough paths; signature methods; deep hedging; neural SDEs/generative models; quantum finance; topological data analysis in markets; causal ML; agent-based market simulation; mechanism/market design; RL market making; LLM alpha research; neurofinance; econophysics/complexity; systemic risk/contagion networks; conformal prediction; GNNs in markets; symbolic regression for alpha; foundation models for time series; optimal transport in finance; transfer/federated learning; deep RL portfolio management; alternative-data NLP pipelines; explainable AI/model risk; quantum-inspired classical algorithms; multi-agent RL trading; Bayesian deep learning; causal discovery; quantum/neuromorphic frontiers; neuromorphic/photonic/quantum ML; agent-based macro/econophysics/network contagion.

### Division 29 — Professional Practice (`29_PROFESSIONAL_PRACTICE/`)

| Metric | Value |
|---|---|
| Files | 17 |
| Words | ~14,100 |
| Status | **Partial** |

Topic list: overview; career paths; interview prep (probability/brain teasers); interview prep (coding/system design); research workflow idea-to-production; reading lists by level; certifications (FRM/CFA/PRM); ethics/codes; communication/memos/PM presentation; career development/mentorship/model failure; career transitions/global hubs; salary negotiation/managing up; personal research agenda/open source; leadership/team management; personal brand/public track record; quant recruiting/firm profiles/visa sponsorship; PhD vs industry/side projects/open source.

### Division 30 — Integrated Applications (`30_INTEGRATED_APPLICATIONS/`)

| Metric | Value |
|---|---|
| Files | 25 |
| Words | ~24,300 |
| Status | **Partial** |

Topic list: overview; market-making desk; launching an ETF; pension LDI program; bank balance-sheet stress test; risk-parity fund; ML credit model; derivatives pricing library; research platform; merger arbitrage; activist campaign; sovereign wealth allocation; crypto trading operation; robo-advisor; central bank stress test; CCP default waterfall; volatility-arbitrage desk; insurance-linked securities; convertible arbitrage; EM local-currency debt; OCIO platform; fund-of-funds/OCIO; frontier markets/next-gen; vol arb/ILS/cat bonds/pension risk/OCIO; systematic macro/CTA/global macro.

---

## 3. Infrastructure Divisions — Coverage Matrix

| Division | Directory | Files | Words | Contents |
|---|---|---|---|---|
| 32 — Equations & Models Registry | `32_EQUATIONS_MODELS_REGISTRY/` | 9 | ~12,200 | Master registry; option pricing; interest-rate; credit; volatility; risk measures/portfolio; microstructure; asset-pricing/econometric; commodity/FX/digital models |
| 33 — Financial Datasets | `33_FINANCIAL_DATASETS/` | 5 | ~7,500 | Master catalog; equity/fundamentals; FI/derivatives/macro; crypto/alternative; quality/access/governance |
| 34 — Knowledge Graph | `34_KNOWLEDGE_GRAPH/` | 2 | ~5,800 | Master graph; model/instrument/regulation matrix |
| 35 — Worked Examples | `35_WORKED_EXAMPLES/` | 7 | ~7,600 | Index; options; VaR/ES; fixed income; portfolio optimization; econometrics/GARCH/pairs; credit/execution/misc |
| 36 — Case Studies | `36_CASE_STUDIES/` | 10 | ~6,600 | 2008 crisis; LTCM; Flash Crash 2010; COVID March 2020; Archegos; SVB 2023; GameStop; Bitcoin halving; Taper Tantrum/CHF depeg; yen carry unwind 2024 |
| 37 — Academic Literature | `37_ACADEMIC_LITERATURE/` | 5 | ~10,000 | Index; asset pricing; derivatives/vol; risk/portfolio/microstructure; books/textbooks/regulatory |
| 38 — Regulatory Documents | `38_REGULATORY_DOCUMENTS/` | 4 | ~5,500 | Master catalog; Basel; US regulation; EU regulation/XVA rules |
| 39 — Implementation Code | `39_IMPLEMENTATION_CODE/` | 2 | ~3,700 | Master code library; credit/execution/advanced |
| 40 — Comparative Analysis | `40_COMPARATIVE_ANALYSIS/` | 2 | ~3,000 | Option pricing/volatility comparison; risk/credit/vol comparison |
| 41 — Quality Audits | `41_QUALITY_AUDITS/` | 2 | ~4,200 | Audit framework; known gaps/consolidation |
| 42 — Progress Registry | `42_PROGRESS_REGISTRY/` | 1 | ~2,100 | Corpus progress (superseded by this pass's expansion) |
| 43 — Version History | `43_VERSION_HISTORY/` | 1 | ~1,000 | Changelog |

---

## 4. Corpus-Level Summary

| Layer | Directories | Files | Words (approx.) |
|---|---|---|---|
| Architecture (00–01) | 2 | 3 | ~4,500 |
| Knowledge divisions (02–30 canonical) | 29 | ~480 | ~735,000 |
| Infrastructure (32–43) | 12 | ~49 | ~75,000 |
| **Total** | **43** | **~532 + legacy scaffolds** | **~815,000** |

*(Figures regenerated at last audit; the canonical count excludes the 26 empty `NN+1` scaffold directories.)*

## 5. Boundary Rules Between Adjacent Divisions

To prevent future duplication, ownership is assigned as follows:

- **Volatility dynamics** → Division 6; **pricing a claim on volatility** → Division 5.
- **Credit event modeling** → Division 8; **counterparty exposure of a derivatives book** → Division 9; **pricing the derivative** → Division 5.
- **Order-book mechanics** → Division 13; **the trading strategy built on it** → Division 12.
- **Generic ML method** → Division 15 or 16; **its finance-specific failure modes** → Division 15; **deployment in a trading system** → Division 19/20.
- **Regulatory text** → Division 25 and/or 38; **capital calculation mechanics** → Division 8/9/10; **business impact** → Division 26.
