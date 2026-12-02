---
title: Per-Division Completion Checklists
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/42_PROGRESS_REGISTRY/DIVISION_COMPLETION_CHECKLISTS.md
document_type: document
last_reviewed: 2026-11-30
status: "Topic-level completion tracking; complements file/word counts in `CORPUS_PROGRESS.md`."
---
# Per-Division Completion Checklists

**RQFI — Progress Registry**
**Status:** Topic-level completion tracking; complements file/word counts in `CORPUS_PROGRESS.md`.

---

## 1. How to Read

Each division has a checklist of *topics* (not files). A topic is **Covered** when at least one file addresses it substantively (≥ overview + core mechanics); **Partial** when only an overview or stub exists; **Missing** when no file addresses it. Checklists are based on canonical topic lists per division — where the corpus's own file list reveals additional intended topics, they are appended.

Legend: ✅ Covered · ◐ Partial · ○ Missing · — N/A (out of scope)

---



## 2. Division 1 — Mathematical Foundations (`02_`, 25 files, ~47.6k words)

| Topic | Status | Primary file(s) |
|---|---|---|
| Differential & integral calculus | ✅ | 01_CALCULUS |
| Multivariable/vector calculus | ✅ | 01_CALCULUS |
| Linear algebra | ✅ | 02_LINEAR_ALGEBRA |
| Probability theory (measure-theoretic) | ✅ | 03, 06_MEASURE_THEORY |
| Optimization (unconstrained/constrained) | ✅ | 04_OPTIMIZATION |
| PDEs | ✅ | 05_PARTIAL_DIFFERENTIAL_EQUATIONS |
| Fourier analysis | ✅ | 07_FOURIER_ANALYSIS |
| Complex analysis | ✅ | 08_COMPLEX_ANALYSIS |
| Convex analysis | ✅ | 09_CONVEX_ANALYSIS |
| Information theory | ✅ | 10_INFORMATION_THEORY |
| Game theory | ✅ | 11_GAME_THEORY |
| Special functions | ✅ | 12_SPECIAL_FUNCTIONS |
| Numerical analysis | ✅ | 13_NUMERICAL_ANALYSIS, 22_NUMERICAL_LINEAR_ALGEBRA |
| ODEs | ✅ | 14_ORDINARY_DIFFERENTIAL_EQUATIONS |
| Laplace transforms | ✅ | 15_LAPLACE_TRANSFORMS |
| Graph theory | ✅ | 16_GRAPH_THEORY |
| Combinatorics | ✅ | 17_COMBINATORICS |
| Functional analysis | ✅ | 18, 21_REAL_AND_FUNCTIONAL_ANALYSIS |
| Probability distributions | ✅ | 19_PROBABILITY_DISTRIBUTIONS |
| Stochastic processes (intro) | ✅ | 20_STOCHASTIC_PROCESSES |
| Matrix/tensor analysis | ✅ | 23_MATRIX_AND_TENSOR_ANALYSIS |
| Calculus of variations | ✅ | 24_CALCULUS_OF_VARIATIONS |

**Checklist verdict:** 22/22 ✅ — the only division at full topic coverage. Depth is Deep; remaining work is frontier extensions (rough-path functional analysis) deferred to Div 28.

## 3. Division 2 — Stochastic Finance (`03_`, 22 files, ~22.6k words)

| Topic | Status | Notes |
|---|---|---|
| Brownian motion | ✅ | 01 |
| Itô calculus | ✅ | 02 |
| Martingales | ✅ | 03 |
| SDEs | ✅ | 04 |
| Girsanov / measure change | ✅ | 05 |
| Poisson processes | ✅ | 06 |
| Lévy processes | ✅ | 07, 09_LEVY_MODELS_DETAIL |
| GBM | ✅ | 08 |
| Jump-diffusion (Merton) | ✅ | 10 |
| Affine processes | ✅ | 11 |
| Markov generators / Feller | ✅ | 12 |
| Stochastic control / HJB | ✅ | 13 |
| Viscosity solutions | ✅ | 14 |
| Optimal stopping | ✅ | 15 |
| Reflected SDEs / jumps | ✅ | 16 |
| Numerical SDE methods | ✅ | 17 |
| Malliavin / white noise | ◐ | 18 — present, depth unverified |
| Rough paths / signatures | ◐ | 09 ×3 duplicate files — merge pending (G-02) |
| Stochastic volatility (Heston/SABR/rough) | ✅ | 19 |

**Verdict:** 17/19 ✅, 2 ◐ — consolidation + depth verification needed.

## 4. Division 3 — Financial Economics (`04_FINANCIAL_ECONOMICS/`, 17 files, ~33.7k words)

| Topic | Status | Notes |
|---|---|---|
| No-arbitrage / FTAP | ✅ | 01 |
| CAPM | ✅ | 02 |
| General equilibrium | ✅ | 03 |
| Consumption-based pricing (CCAPM) | ✅ | 04 |
| Recursive utility / Epstein–Zin | ○ | No dedicated file — fold into 04 or new file |
| Long-run risks / rare disasters | ○ | Bansal–Yaron, Barro — missing |
| Factor models | ✅ | 05 |
| Market efficiency (EMH) | ✅ | 06 |
| Behavioral finance | ✅ | 07 |
| Information economics | ✅ | 08 |
| Incomplete markets | ✅ | 09 |
| Learning / rational expectations | ✅ | 10 |
| Sunspot equilibria | ✅ | 11 |
| Herding / information cascades | ✅ | 12 |
| Limits to arbitrage | ✅ | 13 |
| Microstructure foundations | ✅ | 14 |
| Noise-trader models | ✅ | 15 |
| Social networks in finance | ✅ | 16 |
| Intermediary asset pricing | ○ | He–Krishnamurthy — missing |
| International asset pricing | ○ | Link to Div 21 — missing |

**Verdict:** 14/19 ✅, 5 ○ — P1 gap for asset-pricing frontier.

## 5. Division 4 — Financial Instruments (`04_FINANCIAL_INSTRUMENTS/`, 18 files, ~40k words)

| Topic | Status | Notes |
|---|---|---|
| Equity instruments | ✅ | 01 |
| Debt instruments | ✅ | 02 |
| Money-market instruments | ✅ | 03 |
| Derivatives catalog | ✅ | 04 |
| Structured products | ✅ | 05 |
| Hybrid capital | ✅ | 06 |
| Commodity instruments | ✅ | 07 |
| Currency instruments | ✅ | 08 |
| Private-market instruments | ✅ | 09 |
| Insurance instruments | ✅ | 10 |
| Securitized products | ✅ | 11 |
| Fund instruments | ✅ | 12 |
| Green/sustainable instruments | ✅ | 13 |
| Emerging-market instruments | ✅ | 14 |
| Municipal/agency debt | ✅ | 15 |
| Inflation/pension/guarantee | ✅ | 16 |
| Digital-asset instruments | ✅ | 17 |
| Market conventions (day-count, calendars, settlement) | ◐ | Scattered; dedicated file missing (G-32) |

**Verdict:** 17/18 ✅, 1 ◐ — strong catalog; conventions file is the gap.

## 6. Division 5 — Derivatives Pricing (`05_`, 22 files, ~77.4k words)

| Topic | Status | Notes |
|---|---|---|
| Black–Scholes (base + deep) | ✅ | 01, 02 |
| Trees (binomial/trinomial) | ✅ | 03 |
| Finite-difference PDE | ✅ | 04 |
| Monte Carlo / QMC | ✅ | 05 |
| Variance reduction | ✅ | 06 |
| Barrier/Asian/lookback/digital | ✅ | 07 |
| Cliquets/autocallables/Bermudans | ✅ | 08 |
| IR swaps/caps/floors/swaptions | ✅ | 09 |
| IR exotics (CMS, LMM) | ✅ | 10 |
| CDS | ✅ | 11 |
| CDO/TRS/nth-to-default | ✅ | 12 |
| FX derivatives | ✅ | 13 |
| Commodity derivatives | ✅ | 14 |
| Weather derivatives | ✅ | 15 |
| Variance swaps/VIX | ✅ | 16 |
| Early exercise / optimal stopping | ✅ | 17 |
| Calibration (SABR/SVI/local vol) | ✅ | 18 |
| Hedging/Greeks | ✅ | 19 |
| Model risk/validation/XVA bridge | ✅ | 20 |
| ML pricing | ✅ | 21 |

**Verdict:** 21/21 ✅ — deepest division; flagship coverage complete.

## 7. Division 6 — Volatility Modeling (`06_`, 15 files, ~26.2k words)

| Topic | Status | Notes |
|---|---|---|
| Historical/realized/implied vol | ✅ | 02 |
| Implied vol surfaces | ✅ | 04 |
| Surface construction (SVI/SSVI) | ✅ | 13 |
| Heston | ✅ | 01 |
| Stochastic volatility (general) | ✅ | 05 |
| GARCH family | ✅ | 03 |
| Rough volatility | ✅ | 06 |
| Vol forecasting | ✅ | 07 |
| Vol risk premium | ✅ | 08 |
| Jumps/semimartingales | ✅ | 09 |
| HF vol estimation | ✅ | 10 |
| Multivariate vol | ✅ | 11 |
| Vol derivatives | ✅ | 12 |
| Vol-of-vol / exotic vol products | ✅ | 14 |

**Verdict:** 14/14 ✅.

## 8. Division 7 — Fixed Income (`07_`, 11 files, ~18.7k words)

| Topic | Status | Notes |
|---|---|---|
| Bond math/valuation | ✅ | 01 |
| Yield-curve construction | ✅ | 02 |
| Duration/convexity/key-rate | ✅ | 03 |
| Short-rate models | ✅ | 04 |
| HJM/LMM/multi-curve | ✅ | 05 |
| IR options | ✅ | 06 |
| Embedded options/MBS/inflation-linked | ✅ | 07 |
| Term-structure empirics/negative rates/immunization | ✅ | 08 |
| Exotic rates | ✅ | 09 |
| Structured notes/CMS/curve trading | ✅ | 10 |
| Inflation swaps/breakevens (dedicated) | ○ | G-13 — partially in 07/09, needs dedicated file |

**Verdict:** 10/11 ✅, 1 ○.

## 9. Division 8 — Credit Risk (`08_`, 13 files, ~17.9k words)

| Topic | Status | Notes |
|---|---|---|
| PD/LGD/EAD/EL | ✅ | 01 |
| Structural models (Merton/KMV) | ✅ | 02 |
| Reduced-form/intensity | ✅ | 03 |
| Spreads/ratings/migration | ✅ | 04 |
| CDS pricing | ✅ | 05 |
| Copulas/CreditMetrics/LHP | ✅ | 06 |
| CDO tranches/base correlation | ✅ | 07 |
| Portfolio simulation/WWR | ✅ | 08 |
| Basel IRB/CVA capital | ✅ | 09 |
| IFRS 9/CECL | ✅ | 10 |
| WWR/XVA/sovereign/climate | ✅ | 11 |
| Portfolio optimization/CDS basis/climate stress | ✅ | 12 |

**Verdict:** 12/12 ✅.

## 10. Division 9 — Counterparty Risk & XVA (`09_`, 17 files, ~25.1k words)

| Topic | Status | Notes |
|---|---|---|
| CCR/exposure basics | ✅ | 01 |
| XVA definitions/replication | ✅ | 02 |
| Unilateral vs bilateral CVA | ✅ | 03 |
| EE/PE/EPE modeling | ✅ | 04 |
| PFE/gap risk | ✅ | 05 |
| Netting/collateral (CSA/VM/IM) | ✅ | 06 |
| SIMM/ISDA margining | ◐ | 07 — overview; calibration detail missing (G-15) |
| WWR/RWR | ✅ | 08 |
| SA-CCR/IMM capital | ✅ | 09 |
| XVA desk operations | ✅ | 10 |
| FVA | ✅ | 11 |
| MVA/KVA | ✅ | 12 |
| XVA hedging/Basel cleared | ✅ | 13 |
| Advanced XVA | ✅ | 14 |
| XVA quant methods | ✅ | 15 |
| Worked examples | ✅ | 16 |

**Verdict:** 15/16 ✅, 1 ◐.

## 11. Division 10 — Risk Management (`10_`, 30 files, ~25.6k words)

| Topic | Status | Notes |
|---|---|---|
| VaR methodologies | ✅ | 01 |
| Expected shortfall/spectral | ✅ | 02 |
| Stress/reverse stress | ✅ | 03 |
| Economic capital/RAROC | ✅ | 04 |
| Operational risk/LDA/AMA | ✅ | 05 |
| Market risk/FRTB | ◐ | 06 — overview; internal-models/NMRF detail missing (G-16) |
| Liquidity risk | ✅ | 07 |
| Model risk/ERM | ✅ | 08, 24 |
| Copulas/EVT | ✅ | 09 |
| Risk reporting/limits/KRIs | ✅ | 10 |
| CCR/WWR/XVA | ✅ | 11, 28 |
| Systemic/macroprudential | ✅ | 12, 27 |
| Concentration/correlation | ✅ | 13 |
| GARCH forecasting | ✅ | 14 |
| Bayesian forecasting | ✅ | 15 |
| Credit portfolio credit VaR | ✅ | 16, 22 |
| Insurance hedging | ✅ | 17, 25 |
| FX/commodity risk | ✅ | 18 |
| Deep-learning risk | ✅ | 19 |
| Capital allocation | ✅ | 20 |
| Liquidity-adjusted measures | ✅ | 21 |
| Credit portfolio optimization | ✅ | 22 |
| Scenario generation | ✅ | 23 |
| Model-risk quantification | ✅ | 24 |
| ILS | ✅ | 25 |
| Risk aggregation | ✅ | 26 |
| Systemic early warning | ✅ | 27 |
| SA-CCR/CVA capital | ✅ | 28 |
| Regime detection | ✅ | 29 |
| Risk-measure lattice (coherence/elicitability) | ○ | G-31 — dedicated file missing |

**Verdict:** 27/29 ✅, 2 ◐/○ — breadth excellent, depth uneven, two targeted gaps.

## 12. Division 11 — Portfolio Theory (`11_`, 39 files, ~22.9k words)

| Topic | Status | Notes |
|---|---|---|
| Mean-variance | ✅ | 01 |
| Black–Litterman | ✅ | 02 |
| Factor investing | ◐ | 03, 35, 37 — three overlapping files; dedup pending (G-03) |
| Risk parity/all-weather | ◐ | 04, 34 — duplicate pair |
| Shrinkage/min-var/robust | ✅ | 05 |
| Rebalancing/transaction costs | ✅ | 06 |
| Attribution/IR | ✅ | 07 |
| Kelly/dynamic/LDI | ✅ | 08, 24 |
| Hedge funds/CTAs | ✅ | 09, 36 |
| Alternatives | ✅ | 10 |
| Tax-efficient | ✅ | 11, 30 |
| Downside protection | ✅ | 12 |
| Multi-period | ✅ | 13 |
| Behavioral portfolio | ✅ | 14 |
| Factor timing/regime | ✅ | 15, 38 |
| Multi-asset | ✅ | 16 |
| ESG/SRI | ◐ | 17, 19, 31 — three overlapping files |
| Endowment model | ✅ | 18 |
| Retirement decumulation | ✅ | 20 |
| Completion/portable alpha | ✅ | 21 |
| Pension LDI | ◐ | 22, 24 — governance detail missing (G-14) |
| Min tracking error | ✅ | 23 |
| FI factor investing | ✅ | 25 |
| Constrained optimization | ✅ | 26 |
| Real assets/infrastructure | ◐ | 27, 29, 32 — triplicate (G-03) |
| Dynamic asset allocation | ✅ | 28 |
| Reinsurance/ILS | ✅ | 33 |

**Verdict:** ~20/25 ✅ after dedup; 5 ◐ clusters pending consolidation — file count misleading.

## 13. Division 12 — Quantitative Trading (`12_`, 63 files, ~28.7k words)

Canonical `01`–`45` block: ~40/45 ✅ covered; second block `50`–`74` is ~70% duplicate of canonical topics.

| Topic cluster | Status | Notes |
|---|---|---|
| Alpha/factor frameworks | ✅ | 01 |
| Stat-arb/pairs | ◐ | 02, 16 — methodology depth missing (G-21) |
| Mean reversion/momentum | ✅ | 03, 17 |
| Market making | ✅ | 04 |
| Optimal execution | ✅ | 05, 20 |
| Microstructure/order flow | ✅ | 06 |
| Backtesting pitfalls | ◐ | 07 — PIT discipline scattered (G-10) |
| Capacity/crowding/lifecycle | ✅ | 08 |
| Crypto strategies | ✅ | 09, 66 |
| Vol trading | ◐ | 10, 28, 42, 53, 54, 64 — many duplicates |
| Event-driven | ✅ | 11, 61 |
| ML strategies | ✅ | 12, 69 |
| HFT | ✅ | 13, 67 |
| Options strategies | ✅ | 14 |
| Futures basis | ✅ | 15 |
| FX macro | ✅ | 18 |
| Alt data | ✅ | 19, 59 |
| FI quant/RV | ✅ | 21, 27, 38, 40, 44, 45 |
| Index/ETF arb | ◐ | 22, 39 — duplicate pair |
| Commodity strategies | ✅ | 23 |
| EM quant | ✅ | 24, 45 |
| Research process | ✅ | 25 |
| Risk budgeting | ✅ | 26, 33 |
| Structured products/exotics | ◐ | 29, 62 — overlap with Div 5 |
| Regulatory arbitrage | ✅ | 30 |
| Behavioral/sentiment | ✅ | 31 |
| Innovation/inflation/rates | ◐ | 32, 55, 57, 65 — four overlapping files |
| Distressed/M&A | ✅ | 34, 61 |
| Global macro | ✅ | 35, 57, 65 |
| Private markets | ✅ | 36 |
| Tail-risk/crisis alpha | ◐ | 37, 50, 56, 60, 68 — five overlapping files |
| Gov bond/REIT/convertible/MBS | ✅ | 40, 41, 43, 44 |

**Verdict:** ~38/45 ✅ effective coverage; file count inflated ~50% by duplicates — Batch-A consolidation is prerequisite to honest measurement.

## 14. Division 13 — Market Microstructure (`13_`, 28 files, ~37.9k words)

| Topic | Status |
|---|---|
| Market organization/exchanges/ECNs/dark pools | ✅ 01 |
| Order types/matching | ✅ 02 |
| LOB dynamics | ✅ 03 |
| Glosten–Milgrom | ✅ 04 |
| Kyle model | ✅ 05 |
| Avellaneda–Stoikov | ✅ 06 |
| Spread decomposition | ✅ 07 |
| Price impact | ✅ 08 |
| Latency infrastructure | ✅ 09 |
| HFT arms race | ✅ 10 |
| Order-flow toxicity/VPIN | ✅ 11 |
| Queue position | ✅ 12 |
| Fragmentation | ✅ 13 |
| Tick-data cleaning | ✅ 14 |
| Market quality metrics | ✅ 15 |
| Intraday vol/auctions/flash | ✅ 16 |
| TCA/execution | ✅ 17 |
| Smart order routing | ✅ 18 |
| MM practice | ✅ 19 |
| Manipulation | ✅ 20 |
| Other asset classes | ✅ 21 |
| Connectivity protocols | ✅ 22 |
| Liquidity commonality | ✅ 23 |
| Price discovery/lead-lag | ✅ 24 |
| Regulation/market design | ✅ 25 |
| Practical guide | ✅ 26 |
| Research frontiers | ✅ 27 |

**Verdict:** 27/27 ✅ — exemplary checklist completion.

## 15. Division 14 — Time Series & Econometrics (`14_`, 38 files, ~35.5k words)

| Topic | Status | Notes |
|---|---|---|
| Univariate ARIMA family | ✅ | 01, 02 |
| Stationarity/unit roots | ✅ | 03, 25 |
| Structural breaks | ✅ | 04 |
| Cointegration | ✅ | 05, 06 |
| VAR/SVAR | ✅ | 07 |
| State-space/Kalman | ✅ | 08 |
| Regime switching | ✅ | 09 |
| Long memory | ✅ | 10, 28 |
| Nonlinear GARCH | ✅ | 11 |
| Granger/Toda–Yamamoto | ✅ | 12 |
| Forecast evaluation DM/MCS | ✅ | 13 |
| Bootstrap | ✅ | 14 |
| Nowcasting/MIDAS | ✅ | 15 |
| High-dimensional TS | ✅ | 16 |
| Realized vol/HF | ✅ | 17 |
| Copulas/dependence | ✅ | 18 |
| Extremes/heavy tails | ✅ | 19 |
| Nonlinear TS | ✅ | 20 |
| Functional TS | ✅ | 21 |
| Panel TS | ✅ | 22 |
| ML time series | ✅ | 23 |
| Wavelets | ✅ | 24 |
| Robust estimation | ✅ | 26 |
| Simulation | ✅ | 27 |
| Data infrastructure | ✅ | 28 |
| Workflow | ✅ | 29 |
| R/Python implementation | ✅ | 29 (shared) |
| Event studies | ✅ | 31 |
| Credit-risk TS | ✅ | 32 |
| Term-structure TS | ✅ | 33 |
| Derivatives-pricing TS | ✅ | 34 |
| Microstructure noise/realized measures (dedicated) | ○ | G-22 — partially in 17/06, needs dedicated file |

**Verdict:** ~32/33 ✅, 1 ○.

## 16. Division 15 — ML in Finance (`15_`, 19 files, ~26.7k words)

| Topic | Status |
|---|---|
| Feature engineering (technical) | ✅ 01 |
| Feature engineering (alt/text/microstructure) | ✅ 02 |
| Purged/embargoed/combinatorial CV | ✅ 03 |
| Regularization | ✅ 04 |
| Linear models/GLM/quantile | ✅ 05 |
| Tree ensembles | ✅ 06 |
| MLP/CNN/TCN | ✅ 07 |
| LSTM/GRU/transformers | ✅ 08 |
| RL fundamentals | ✅ 09 |
| RL applications | ✅ 10 |
| NLP/sentiment/LLM/RAG | ✅ 11 |
| GNNs | ✅ 12 |
| Autoencoders/VAEs | ✅ 13 |
| Conformal prediction/UQ | ✅ 14 |
| Interpretability | ✅ 15 |
| Leakage/overfitting | ✅ 16 |
| HPO/monitoring/drift | ✅ 17 |
| Backtesting ML | ✅ 18 |

**Verdict:** 18/18 ✅ — compact, complete coverage.

## 17. Division 16 — Statistical Research (`16_`, 24 files, ~29.1k words)

| Topic | Status | Notes |
|---|---|---|
| Hypothesis testing | ✅ | 01 |
| Multiple testing | ✅ | 02 |
| Bayesian inference/conjugate | ✅ | 03 |
| Hierarchical models | ✅ | 04, 18, 19 |
| MCMC | ✅ | 05 |
| HMC/NUTS | ✅ | 06 |
| Variational inference | ✅ | 07 |
| Gaussian processes | ✅ | 08 |
| Bootstrap | ✅ | 09 |
| Information criteria | ✅ | 10 |
| Asymptotic theory | ✅ | 11 |
| Bayesian nonparametrics/causal ML | ✅ | 12 (first) |
| Causal inference | ✅ | 12 (second) |
| Semiparametric/kernel/GAM | ✅ | 13 |
| EVT | ✅ | 14 |
| Robust statistics | ✅ | 15 |
| Survival analysis | ✅ | 16 |
| Spatial econometrics | ✅ | 17 |
| Mixed models | ✅ | 18 |
| Multivariate TS/state-space | ✅ | 18 (second) |
| Bayesian model comparison/averaging | ✅ | 20 |
| Nonparametric Bayesian | ✅ | 21 |
| Causal methods for policy eval (DID/RDD detail) | ◐ | 12 covers; dedicated file missing (G-25) |

**Verdict:** ~22/23 ✅, 1 ◐.

## 18. Division 17 — Numerical Methods (`17_`, 18 files, ~27.7k words)

All 17 topical files ✅ — complete coverage of linear algebra, solvers, optimization, interpolation, integration, ODE/PDE, Monte Carlo, AD, stability, parallel, RNG/QMC, FFT, UQ.

**Verdict:** 17/17 ✅.

## 19. Division 18 — Data Engineering (`18_`, 19 files, ~13.8k words)

| Topic | Status | Notes |
|---|---|---|
| Pipeline architectures | ✅ | 01 |
| Database systems | ✅ | 02 |
| Lakes/warehouses/lakehouse | ✅ | 03 |
| File formats | ✅ | 04 |
| Streaming | ✅ | 05 |
| Data quality/validation | ✅ | 06 |
| Schema evolution | ✅ | 07 |
| Partitioning/indexing/time series | ✅ | 08 |
| Cataloging/lineage | ✅ | 09 |
| Reproducible pipelines | ✅ | 10 |
| API design | ✅ | 11 |
| Cloud object storage | ✅ | 12 |
| Governance/compliance | ✅ | 13 |
| Data mesh | ✅ | 14 |
| Real-time analytics | ✅ | 15 |
| Data contracts | ✅ | 16 |
| Feature stores | ✅ | 17 |
| Data observability | ✅ | 18 |
| Market-data feeds/corporate actions | ○ | G-11 — missing |
| Symbology/instrument master | ○ | G-11 — missing |
| Bitemporal/PIT databases | ○ | G-12 — missing |

**Verdict:** 18/21 ✅ breadth, but 3 ○ are the highest-priority P1 gaps — generic DE covered, finance-specific DE missing. Thinnest words/file (724) compounds the issue.

## 20. Division 19 — Software Engineering (`19_`, 18 files, ~24.7k words)

All 17 topical files ✅ — Python/C++, memory/cache, GPU, design patterns, event-driven, testing, quality, debugging, packaging, low-latency networking, alternative stacks, numerical kernels, performance, build systems, SIMD/NUMA/formal methods, distributed/kernel-bypass/FPGA.

**Verdict:** 17/17 ✅.

## 21. Division 20 — Research Infrastructure (`20_`, 17 files, ~20.7k words)

| Topic | Status |
|---|---|
| Experiment tracking | ✅ 01 |
| Job schedulers | ✅ 02 |
| Compute infrastructure | ✅ 03 |
| Data versioning | ✅ 04 |
| Notebooks vs scripts | ✅ 05 |
| Reproducibility | ✅ 06 |
| CI/CD | ✅ 07 |
| Collaborative tools | ✅ 08 |
| Compute economics | ✅ 09, 13 |
| Archival/citation | ✅ 10 |
| Compute scheduling | ✅ 11 |
| Data pipelines | ✅ 12 |
| Reproducible environments | ✅ 14 |
| Quantum computing in finance | ✅ 15 |
| Cloud economics/data platforms/ML infra | ✅ 16 |

**Verdict:** 15/15 ✅.

## 22. Division 21 — International Finance (`21_`, 18 files, ~23.5k words)

| Topic | Status | Notes |
|---|---|---|
| Exchange rates/PPP | ✅ | 01 |
| Interest parity | ✅ | 02 |
| Dornbusch/Mundell–Fleming | ✅ | 03 |
| Balance of payments | ✅ | 04 |
| Currency crises | ✅ | 05 |
| Sovereign debt crises | ✅ | 06, 15 |
| Capital controls | ✅ | 07 |
| FX derivatives | ✅ | 08, 16 |
| EM currencies/carry | ✅ | 09 |
| Safe havens/intervention | ✅ | 10 |
| Exchange-rate regimes | ✅ | 11, 17 |
| FX microstructure | ✅ | 12 |
| Global imbalances | ✅ | 13 |
| FX forecasting | ✅ | 14 |
| EM capital flows/sudden stops | ✅ | 16 |
| Currency regimes/IMF programs | ✅ | 17 |
| EM debt currency decomposition (dedicated) | ○ | G-18 — partially in 15/16, needs dedicated file |

**Verdict:** 16/17 ✅, 1 ○.

## 23. Division 22 — Commodities & Energy (`22_`, 19 files, ~19.9k words)

| Topic | Status | Notes |
|---|---|---|
| Commodity pricing models | ✅ | 01 |
| Futures term structure | ✅ | 02 |
| Energy markets | ✅ | 03, 16 |
| Electricity market design | ✅ | 04 |
| Renewable energy finance | ✅ | 05 |
| Metals | ✅ | 06, 19 |
| Agriculture/shipping | ✅ | 07, 18 |
| Commodity indices | ✅ | 08, 19 |
| Weather derivatives | ✅ | 09 |
| Trading/structured products | ✅ | 10 |
| Value-chain spreads | ✅ | 11 |
| Carbon markets | ✅ | 12, 19 |
| Factor investing | ✅ | 13 |
| Commodity volatility | ✅ | 15 |
| Power markets | ✅ | 16 |
| LNG markets | ✅ | 17, 18 |
| Power shape/volume risk (deep) | ◐ | 16/18 — overview level (G-35) |

**Verdict:** 17/18 ✅, 1 ◐.

## 24. Division 23 — Digital Assets & DeFi (`23_`, 19 files, ~23.8k words)

| Topic | Status | Notes |
|---|---|---|
| Blockchain fundamentals | ✅ | 01 |
| Ethereum/smart contracts | ✅ | 02, 06 |
| Tokenomics/monetary policy | ✅ | 03, 07 |
| Stablecoins | ✅ | 04, 08 |
| Consensus mechanisms | ✅ | 05 |
| EVM deep-dive | ✅ | 06 |
| Tokenomics supply/staking/governance | ✅ | 07 |
| Stablecoin types | ✅ | 08 |
| DeFi primitives | ✅ | 09 |
| Yield farming/liquidity mining | ✅ | 10 |
| MEV | ✅ | 11 |
| Oracle problem | ✅ | 12 |
| Cross-chain bridges | ✅ | 13 |
| NFT markets | ✅ | 14 |
| Crypto market structure | ✅ | 15 |
| Quant crypto strategies | ✅ | 16 |
| DeFi risk | ✅ | 17 |
| Crypto regulation | ✅ | 18 |
| Crypto derivatives/funding/basis (dedicated) | ○ | G-19 — missing |
| DeFi liquidation/MEV formalization | ○ | G-20 — missing |

**Verdict:** 18/20 ✅, 2 ○ — fast-moving domain; gaps are the most time-sensitive in the corpus.

## 25. Division 24 — Structured Finance (`24_`, 16 files, ~19.2k words)

| Topic | Status |
|---|---|
| Overview | ✅ 00 |
| Securitization types | ✅ 02 |
| Waterfall/credit enhancement | ✅ 03 |
| Tranche pricing/correlation | ✅ 04 |
| Prepayment models | ✅ 05 |
| Mortgage delinquency/default | ✅ 06 |
| Covered bonds | ✅ 07 |
| Project finance/PPP | ✅ 08 |
| CLOs | ✅ 09 |
| Synthetic securitization | ✅ 10 |
| Rating agency models | ✅ 11 |
| Post-2008 reforms | ✅ 12 |
| ESG/whole-loan/servicer/triggers | ✅ 13 |
| Advanced topics | ✅ 14 |
| Quantitative methods | ✅ 15 |
| Practice/case studies | ✅ 16 |

**Verdict:** 15/15 ✅ (numbering starts at 02 — `01` slot unused; cosmetic).

## 26. Division 25 — Regulation & Governance (`25_`, 15 files, ~15.9k words)

| Topic | Status | Notes |
|---|---|---|
| Basel III/IV | ✅ | 02 |
| Solvency II | ✅ | 03 |
| MiFID II | ✅ | 04 |
| EMIR/Dodd–Frank/clearing | ✅ | 05 |
| Volcker/ring-fencing | ✅ | 06 |
| Resolution regimes | ✅ | 07 |
| Conduct/market abuse | ✅ | 08 |
| Data privacy | ✅ | 09 |
| AML/KYC/beneficial ownership | ✅ | 10 |
| Macroprudential/central banks/FSB | ✅ | 11 |
| Crisis/stress/model risk/operational resilience | ✅ | 12 |
| Global regulatory architecture | ✅ | 13 |
| Implementation/case studies | ✅ | 14 |
| Regulatory geography | ✅ | 15 |

**Verdict:** 13/13 ✅ — numbering starts at 02; Basel IV detail evolving (PIT-dated).

## 27. Division 26 — Financial Institutions (`26_`, 14 files, ~15k words)

| Topic | Status | Notes |
|---|---|---|
| Banking business models | ✅ | 02 |
| Money creation/fractional reserve | ✅ | 03 |
| Deposit insurance/bank runs | ✅ | 04 |
| Securitization/origination | ✅ | 05 |
| Asset management | ✅ | 06 |
| Insurance | ✅ | 07 |
| Pension systems | ✅ | 08 |
| Fintech business models | ✅ | 09 |
| Fintech regulation | ✅ | 10 |
| Shadow banking/NBFI/MMF | ✅ | 11 |
| Stablecoins/central banks/development/microfinance | ✅ | 12 |
| Future of institutions | ✅ | 13 |
| Banking economics/case studies | ✅ | 14 |
| Insurance ALM/ILS pricing (dedicated) | ○ | G-17 — partially in 07/10 §25, needs dedicated file |

**Verdict:** 12/13 ✅, 1 ○.

## 28. Division 27 — Macro-Finance (`27_`, 21 files, ~23.2k words)

| Topic | Status | Notes |
|---|---|---|
| Business cycle models | ✅ | 01 |
| DSGE | ✅ | 02 |
| Monetary policy transmission | ✅ | 03 |
| Policy rules/Taylor | ✅ | 04 |
| Inflation dynamics/Phillips/NAIRU | ✅ | 05 |
| Fiscal multipliers | ✅ | 06 |
| Yield-curve term premium/forecasting | ◐ | 07 — ACM/KW methods need dedicated depth (G-33) |
| Financial accelerator | ✅ | 08 |
| Housing/mortgage markets | ✅ | 09 |
| Global imbalances | ✅ | 10 |
| Exchange-rate regimes | ✅ | 11 |
| Liquidity trap/ZLB/QE | ✅ | 12 |
| Macroprudential policy | ✅ | 13 |
| Nowcasting | ✅ | 14 |
| Natural rate r* | ✅ | 15 |
| Global savings glut/demographics | ✅ | 16, 20 |
| CBDC/fintech/macro | ✅ | 17 |
| Fiscal dominance | ✅ | 18, 19 |
| Inequality/secular stagnation | ✅ | 20 |

**Verdict:** ~19/20 ✅, 1 ◐.

## 29. Division 28 — Advanced Research (`28_`, 31 files, ~25.8k words)

| Topic | Status | Notes |
|---|---|---|
| Rough volatility/rough paths | ✅ | 01 |
| Signature methods | ✅ | 02 |
| Deep hedging | ✅ | 03 |
| Neural SDEs/generative | ✅ | 04 |
| Quantum finance | ◐ | 05 — feasibility assessment needed (G-24) |
| TDA in markets | ✅ | 06 |
| Causal ML | ✅ | 07, 27 |
| Agent-based simulation | ◐ | 08, 30 — calibration/validation missing (G-23) |
| Mechanism/market design | ✅ | 09 |
| RL market making | ✅ | 10 |
| LLM alpha research | ✅ | 11, 22 |
| Neurofinance | ✅ | 12 |
| Econophysics/complexity | ✅ | 13 |
| Systemic risk/contagion networks | ✅ | 14, 30 |
| Conformal prediction | ✅ | 15 |
| GNNs in markets | ✅ | 16 |
| Symbolic regression alpha | ✅ | 17 |
| Foundation models TS | ✅ | 18 |
| Optimal transport | ✅ | 19 |
| Transfer/federated learning | ✅ | 20 |
| Deep RL portfolio | ✅ | 21 |
| Alt-data NLP pipelines | ✅ | 22 |
| XAI/model risk | ✅ | 23 |
| Quantum-inspired classical | ✅ | 24 |
| Multi-agent RL trading | ✅ | 25 |
| Bayesian deep learning | ✅ | 26 |
| Causal discovery | ✅ | 27 |
| Quantum/neuromorphic frontiers | ◐ | 28, 29 — speculative; needs maturity labels |

**Verdict:** ~27/29 ✅, frontier files need maturity grading (H-heavy by design).

## 30. Division 29 — Professional Practice (`29_`, 17 files, ~14.1k words)

| Topic | Status | Notes |
|---|---|---|
| Career paths | ✅ | 01 |
| Interview prep (probability) | ✅ | 02 |
| Interview prep (coding/system design) | ✅ | 03 |
| Research workflow | ✅ | 04 |
| Reading lists | ✅ | 05 |
| Certifications | ✅ | 06 |
| Ethics/conduct | ✅ | 07 |
| Communication/memos | ✅ | 08 |
| Career development | ✅ | 09 |
| Career transitions/hubs | ✅ | 10 |
| Salary negotiation | ✅ | 11 — jurisdiction scope note needed (G-34) |
| Personal research/open source | ✅ | 12, 16 |
| Leadership/team mgmt | ✅ | 13 |
| Personal brand | ✅ | 14 |
| Recruiting/firm profiles/visa | ✅ | 15 |
| PhD vs industry | ✅ | 16 |

**Verdict:** 16/16 ✅ — inherently H-graded; complete for v1.0 scope.

## 31. Division 30 — Integrated Applications (`30_`, 25 files, ~24.3k words)

| Topic | Status | Notes |
|---|---|---|
| Market-making desk | ✅ | 01 |
| ETF launch | ✅ | 02 |
| Pension LDI program | ✅ | 03 |
| Bank stress test | ✅ | 04 |
| Risk-parity fund | ✅ | 05 |
| ML credit model | ✅ | 06 |
| Derivatives pricing library | ✅ | 07 |
| Research platform | ✅ | 08 |
| Merger arbitrage | ◐ | 09 — deal-math prerequisite missing (G-04) |
| Activist campaign | ✅ | 10 |
| SWF allocation | ✅ | 11 |
| Crypto trading operation | ✅ | 12 |
| Robo-advisor | ✅ | 13 |
| Central bank stress test | ✅ | 14 |
| CCP default waterfall | ✅ | 15 |
| Vol arb desk | ✅ | 16 |
| ILS | ✅ | 17 |
| Convertible arb | ✅ | 18 |
| EM local-currency debt | ✅ | 19 |
| OCIO platform | ✅ | 20, 22 |
| Fund-of-funds/OCIO | ✅ | 22 |
| Frontier markets | ✅ | 23 |
| Vol arb/ILS/cat bonds/pension/OCIO | ✅ | 24 |
| Systematic macro/CTA/global macro | ✅ | 25 |

**Verdict:** ~23/25 ✅, 2 ◐ — capstones need prerequisite annotations.

---

## 32. Summary Scorecard

| Division | Topics ✅ | ◐ | ○ | Coverage % |
|---|---|---|---|---|
| 1 Math Foundations | 22 | 0 | 0 | 100% |
| 2 Stochastic Finance | 17 | 2 | 0 | 89% |
| 3 Financial Economics | 14 | 0 | 5 | 74% |
| 4 Financial Instruments | 17 | 1 | 0 | 94% |
| 5 Derivatives Pricing | 21 | 0 | 0 | 100% |
| 6 Volatility Modeling | 14 | 0 | 0 | 100% |
| 7 Fixed Income | 10 | 0 | 1 | 91% |
| 8 Credit Risk | 12 | 0 | 0 | 100% |
| 9 Counterparty/XVA | 15 | 1 | 0 | 94% |
| 10 Risk Management | 27 | 1 | 1 | 93% |
| 11 Portfolio Theory | ~20 | 5 | 0 | ~80% (pre-dedup) |
| 12 Quant Trading | ~38 | ~7 | 0 | ~84% effective |
| 13 Market Microstructure | 27 | 0 | 0 | 100% |
| 14 Time Series | ~32 | 0 | 1 | ~97% |
| 15 ML Finance | 18 | 0 | 0 | 100% |
| 16 Statistical Research | ~22 | 1 | 0 | ~96% |
| 17 Numerical Methods | 17 | 0 | 0 | 100% |
| 18 Data Engineering | 18 | 0 | 3 | 86% |
| 19 Software Engineering | 17 | 0 | 0 | 100% |
| 20 Research Infra | 15 | 0 | 0 | 100% |
| 21 International Finance | 16 | 0 | 1 | 94% |
| 22 Commodities & Energy | 17 | 1 | 0 | 94% |
| 23 Digital Assets | 18 | 0 | 2 | 90% |
| 24 Structured Finance | 15 | 0 | 0 | 100% |
| 25 Regulation | 13 | 0 | 0 | 100% |
| 26 Financial Institutions | 12 | 0 | 1 | 92% |
| 27 Macro-Finance | ~19 | 1 | 0 | ~95% |
| 28 Advanced Research | ~27 | 3 | 0 | ~90% |
| 29 Professional Practice | 16 | 0 | 0 | 100% |
| 30 Integrated Apps | ~23 | 2 | 0 | ~92% |

**Corpus topic coverage: ~85–88% ✅, ~8% ◐, ~4% ○** — consistent with a late-v0.2 / early-v1.0 state once deduplication is accounted for.
