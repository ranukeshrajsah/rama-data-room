---
title: "Worked Examples — Index and Summary"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/35_WORKED_EXAMPLES/00_INDEX.md
document_type: index
last_reviewed: 2026-11-30
status: Deep
scope: "Master index of all 18 worked examples in the corpus, organized by topic with prerequisites and estimated difficulty."
---
# Worked Examples — Index and Summary

**Status:** Deep
**Scope:** Master index of all 18 worked examples in the corpus, organized by topic with prerequisites and estimated difficulty.

---

## 1. Example Inventory

| # | Example | File | Topic | Difficulty | Prerequisites |
|---|---------|------|-------|------------|---------------|
| 1.1 | Black–Scholes call | `01_OPTION_PRICING_EXAMPLES.md` | Option pricing | ★☆☆ | Basic calculus, normal CDF |
| 1.2 | BS with dividends | `01_OPTION_PRICING_EXAMPLES.md` | Option pricing | ★☆☆ | Example 1.1 |
| 1.3 | Implied vol inversion | `01_OPTION_PRICING_EXAMPLES.md` | Calibration | ★★☆ | Example 1.1, Newton's method |
| 1.4 | Black-76 futures option | `01_OPTION_PRICING_EXAMPLES.md` | Option pricing | ★☆☆ | Example 1.1 |
| 1.5 | Heston parameter interpretation | `01_OPTION_PRICING_EXAMPLES.md` | Stochastic vol | ★★☆ | Heston model knowledge |
| 1.6 | Put-call parity arbitrage | `01_OPTION_PRICING_EXAMPLES.md` | Arbitrage | ★★☆ | Example 1.1 |
| 2.1 | Parametric VaR | `02_VAR_ES_EXAMPLES.md` | Risk measurement | ★☆☆ | Normal distribution |
| 2.2 | Historical VaR | `02_VAR_ES_EXAMPLES.md` | Risk measurement | ★☆☆ | Quantiles |
| 2.3 | Filtered historical sim | `02_VAR_ES_EXAMPLES.md` | Risk measurement | ★★☆ | GARCH basics |
| 2.4 | Expected Shortfall | `02_VAR_ES_EXAMPLES.md` | Risk measurement | ★★☆ | Normal density |
| 2.5 | Monte Carlo VaR | `02_VAR_ES_EXAMPLES.md` | Simulation | ★★☆ | Correlated normals |
| 2.6 | Kupiec VaR backtest | `02_VAR_ES_EXAMPLES.md` | Model validation | ★★★ | Hypothesis testing |
| 3.1 | Bond duration/convexity | `03_FIXED_INCOME_EXAMPLES.md` | Fixed income | ★★☆ | Discounting |
| 3.2 | Yield curve bootstrap | `03_FIXED_INCOME_EXAMPLES.md` | Term structure | ★★☆ | Bootstrapping |
| 3.3 | Forward rate calculation | `03_FIXED_INCOME_EXAMPLES.md` | Term structure | ★☆☆ | Example 3.2 |
| 3.4 | IRS valuation | `03_FIXED_INCOME_EXAMPLES.md` | Derivatives | ★★☆ | Swap mechanics |
| 3.5 | Convexity bias | `03_FIXED_INCOME_EXAMPLES.md` | Futures | ★★★ | Jensen's inequality |
| 3.6 | Key rate duration | `03_FIXED_INCOME_EXAMPLES.md` | Risk | ★★★ | Yield curve fitting |
| 4.1 | Two-asset MVO | `04_PORTFOLIO_OPTIMIZATION_EXAMPLES.md` | Portfolio | ★★☆ | Matrix algebra |
| 4.2 | Minimum variance | `04_PORTFOLIO_OPTIMIZATION_EXAMPLES.md` | Portfolio | ★★☆ | Example 4.1 |
| 4.3 | Black–Litterman | `04_PORTFOLIO_OPTIMIZATION_EXAMPLES.md` | Portfolio | ★★★ | Bayesian updating |
| 4.4 | Risk parity | `04_PORTFOLIO_OPTIMIZATION_EXAMPLES.md` | Portfolio | ★★☆ | Covariance |
| 4.5 | Kelly criterion | `04_PORTFOLIO_OPTIMIZATION_EXAMPLES.md` | Sizing | ★★☆ | Probability, growth |
| 4.6 | Volatility targeting | `04_PORTFOLIO_OPTIMIZATION_EXAMPLES.md` | Risk | ★☆☆ | GARCH |
| 5.1 | GARCH forecast | `05_ECONOMETRICS_GARCH_PAIRS_EXAMPLES.md` | Volatility | ★★☆ | Time series |
| 5.2 | EGARCH asymmetry | `05_ECONOMETRICS_GARCH_PAIRS_EXAMPLES.md` | Volatility | ★★☆ | Example 5.1 |
| 5.3 | OU pairs trading | `05_ECONOMETRICS_GARCH_PAIRS_EXAMPLES.md` | Trading | ★★☆ | Mean reversion |
| 5.4 | ADF/cointegration | `05_ECONOMETRICS_GARCH_PAIRS_EXAMPLES.md` | Econometrics | ★★★ | Unit roots |
| 5.5 | AR(1) forecast | `05_ECONOMETRICS_GARCH_PAIRS_EXAMPLES.md` | Forecasting | ★☆☆ | Autocorrelation |
| 5.6 | GARCH vs EWMA | `05_ECONOMETRICS_GARCH_PAIRS_EXAMPLES.md` | Volatility | ★★☆ | Example 5.1 |
| 6.1 | CDS credit triangle | `06_CREDIT_EXECUTION_MISC_EXAMPLES.md` | Credit | ★★☆ | Hazard rates |
| 6.2 | CDS bootstrap | `06_CREDIT_EXECUTION_MISC_EXAMPLES.md` | Credit | ★★★ | Example 6.1 |
| 6.3 | Almgren–Chriss | `06_CREDIT_EXECUTION_MISC_EXAMPLES.md` | Execution | ★★★ | Market impact |
| 6.4 | Variance swap | `06_CREDIT_EXECUTION_MISC_EXAMPLES.md` | Volatility | ★★☆ | Option replication |
| 6.5 | Covered interest parity | `06_CREDIT_EXECUTION_MISC_EXAMPLES.md` | FX | ★★☆ | Forward pricing |
| 6.6 | Sharpe/IR | `06_CREDIT_EXECUTION_MISC_EXAMPLES.md` | Performance | ★☆☆ | Return stats |

**Total: 36 sub-examples across 18 numbered examples.**

---


## 2. Learning Paths

### 2.1 Beginner Path (Derivatives)

1.1 → 1.2 → 1.4 → 1.6 → 3.1 → 2.1 → 4.1 → 6.6

### 2.2 Intermediate Path (Risk Management)

2.1 → 2.2 → 2.4 → 3.1 → 3.2 → 5.1 → 4.5 → 6.1

### 2.3 Advanced Path (Quant Research)

1.3 → 1.5 → 2.3 → 2.5 → 2.6 → 3.6 → 4.3 → 5.4 → 6.2 → 6.3

### 2.4 Trading Path (Systematic)

5.1 → 5.3 → 5.4 → 4.4 → 4.6 → 6.3 → 6.5

---

## 3. Coverage by Division

| Division | Examples | Coverage |
|----------|----------|----------|
| 05 Derivatives Pricing | 1.1–1.6 | ✅ Strong |
| 07 Fixed Income | 3.1–3.6 | ✅ Strong |
| 08 Credit Risk | 6.1–6.2 | ✅ Adequate |
| 10 Risk Management | 2.1–2.6 | ✅ Strong |
| 11 Portfolio Theory | 4.1–4.6 | ✅ Strong |
| 14 Time Series | 5.1–5.6 | ✅ Strong |
| 13 Microstructure | 6.3 | ⚠️ Thin |
| 21 International FX | 6.5 | ⚠️ Thin |
| 22 Commodities | — | ❌ Missing |
| 23 Crypto | — | ❌ Missing |

**Gaps to fill:** Commodity pricing example (Gibson–Schwartz), crypto example (funding rate arbitrage), microstructure example (order book imbalance).

---

## 4. Verification and Reproducibility

All examples are designed to be reproducible:

- **Inputs:** All parameters stated explicitly.
- **Intermediate steps:** Shown to 4+ significant figures.
- **Verification:** Parity checks, alternative methods, or sanity bounds provided where applicable.
- **Code:** Corresponding Python implementations in `39_IMPLEMENTATION_CODE/`.

**Known approximations:**
- Example 1.3 (implied vol): Newton–Raphson shown with one iteration; full convergence requires 2–3 more steps.
- Example 6.1 (CDS): Actuarial approximation used; exact requires integral formulation.
- Example 6.3 (Almgren–Chriss): Conceptual rather than numerical; full solution requires optimization.
- Example 4.5 (Kelly): Multi-asset weights shown; practical implementation uses fractional Kelly.

---

## 5. Pedagogical Notes

Each example follows a consistent structure:

1. **Problem statement** — clear inputs and objective.
2. **Step-by-step solution** — numbered steps with formulas.
3. **Numerical result** — boxed final answer.
4. **Interpretation** — what the number means practically.
5. **Verification** — alternative method or sanity check.
6. **Reference** — canonical citation where applicable.

**Difficulty rating:**
- ★☆☆ = plug-and-chug with formula provided.
- ★★☆ = requires understanding of model assumptions and intermediate steps.
- ★★★ = requires synthesis of multiple concepts or advanced methods.
