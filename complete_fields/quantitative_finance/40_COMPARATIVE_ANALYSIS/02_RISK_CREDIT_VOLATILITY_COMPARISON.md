---
title: "Comparative Analysis — Risk Measures, Credit Models, and Strategies"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/40_COMPARATIVE_ANALYSIS/02_RISK_CREDIT_VOLATILITY_COMPARISON.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
scope: "Systematic comparison of risk measures (VaR vs ES), credit models (structural vs reduced-form), volatility models (GARCH variants), and trading strategies."
---
# Comparative Analysis — Risk Measures, Credit Models, and Strategies

**Status:** Deep
**Scope:** Systematic comparison of risk measures (VaR vs ES), credit models (structural vs reduced-form), volatility models (GARCH variants), and trading strategies.

---

## 1. Risk Measures Comparison

### 1.1 VaR vs. Expected Shortfall vs. Spectral Risk Measures

| Aspect | VaR | Expected Shortfall (ES) | Spectral Risk Measure |
|--------|-----|------------------------|----------------------|
| **Definition** | Quantile of loss | Mean beyond VaR | Weighted avg of VaR |
| **Coherence** | Not subadditive | Coherent | Coherent (if weights valid) |
| **Tail sensitivity** | Ignores beyond quantile | Captures tail | Captures full tail |
| **Regulatory** | Basel II (replaced) | Basel III FRTB | Academic |
| **Estimation** | Easy | Harder | Hardest |
| **Backtesting** | Kupiec/Christoffersen | Acerbi-Szekely | Limited |
| **Use case** | Quick risk summary | Regulatory capital, tail risk | Theoretical |

**Verdict:** ES for regulatory capital (FRTB); VaR for quick risk limits; spectral for research.

### 1.2 Parametric vs. Historical vs. Monte Carlo VaR

| Aspect | Parametric | Historical | Monte Carlo |
|--------|------------|------------|-------------|
| **Assumption** | Normal (or specified) | Empirical distribution | Simulated distribution |
| **Fat tails** | Underestimates | Captures | Captures (if model right) |
| **Correlation** | Parametric | Implicit (historical) | Explicit (model) |
| **Nonlinear** | Poor | Poor | Good (path-dependent) |
| **Speed** | Instant | Fast | Slow |
| **Data needs** | Mean, covariance | Historical P&L | Full model |
| **Best for** | Simple portfolios | Liquid portfolios | Exotic, nonlinear |

**Verdict:** Historical for liquid portfolios; Monte Carlo for complex payoffs; parametric for quick estimates.

### 1.3 Filtered Historical Simulation (FHS)

**Hybrid approach:** Scale historical returns by current volatility forecast.

| Aspect | FHS vs. Historical | FHS vs. Parametric |
|--------|-------------------|---------------------|
| **Volatility** | Adapts to current regime | Assumes normal |
| **Tail shape** | Historical | Normal |
| **Fat tails** | Captures | Misses |
| **Speed** | Fast | Instant |

**Verdict:** FHS is best compromise for liquid portfolios with time-varying volatility.

---

## 2. Credit Models Comparison

### 2.1 Structural vs. Reduced-Form

| Aspect | Structural (Merton) | Reduced-Form (Jarrow-Turnbull) |
|--------|---------------------|-------------------------------|
| **Default trigger** | Asset value < debt | Stochastic intensity |
| **Data needed** | Asset value, debt structure | CDS spreads, ratings |
| **Recovery** | Endogenous | Exogenous |
| **Calibration** | Asset value estimation | CDS curve bootstrap |
| **Early default** | No (Merton) / Yes (Black-Cox) | Yes |
| **Portfolio risk** | Via asset correlation | Via intensity correlation |
| **Best for** | Single-name, theory | CDS, portfolio credit |

**Verdict:** Structural for intuition and single-name; reduced-form for CDS and portfolio risk.

### 2.2 Merton vs. KMV/Moody's EDF

| Aspect | Merton | KMV/EDF |
|--------|-------|---------|
| **Model** | Theoretical (GBM) | Empirical calibration |
| **Data** | Asset value, debt | Market data, historical defaults |
| **Output** | PD from model | EDF (empirical PD) |
| **Calibration** | Theoretical | Historical default rates |
| **Accuracy** | Depends on assumptions | Better empirical fit |
| **Availability** | Public | Proprietary (Moody's) |

**Verdict:** Merton for theory; KMV for practice (if licensed).

### 2.3 Gaussian vs. Student-t Copula

| Aspect | Gaussian Copula | Student-t Copula |
|--------|-----------------|------------------|
| **Tail dependence** | Zero | Positive |
| **Crisis correlation** | Underestimates | Better |
| **Calibration** | Simpler | More parameters |
| **CDO pricing** | Standard (Li 2000) | More realistic |
| **2008 lesson** | Failed | Would have helped |

**Verdict:** Student-t for crisis-aware modeling; Gaussian for simplicity.

### 2.4 CreditMetrics vs. CreditRisk+ vs. KMV

| Aspect | CreditMetrics | CreditRisk+ | KMV |
|--------|---------------|-------------|-----|
| **Approach** | Rating migration | Default intensity | EDF + correlation |
| **Data** | Rating transitions | Default probabilities | Market data |
| **Loss distribution** | Monte Carlo | Panjer/FFT | Monte Carlo |
| **Migration risk** | Yes | No | No |
| **Best for** | Rating-based portfolios | Default-only portfolios | Market-based portfolios |

**Verdict:** CreditMetrics for rating-based; CreditRisk+ for simple default; KMV for market data.

---

## 3. Volatility Models Comparison

### 3.1 GARCH Family

| Model | Asymmetry | Long Memory | Parameters | Best For |
|-------|-----------|-------------|------------|----------|
| GARCH(1,1) | No | No | 3 | Baseline, all assets |
| EGARCH | Yes | No | 5 | Equities (leverage) |
| GJR-GARCH | Yes | No | 4 | Equities (simple asymmetry) |
| FIGARCH | No | Yes | 4 | Long memory, hyperbolic decay |
| HAR-RV | N/A | Yes | 4 | Realized vol forecasting |
| Realized GARCH | Yes | Yes | 5 | High-frequency data |

**Verdict:** EGARCH/GJR for equities; FIGARCH for long memory; HAR-RV for intraday data.

### 3.2 GARCH vs. Stochastic Volatility (Heston)

| Aspect | GARCH | Heston |
|--------|-------|--------|
| **Time series** | Discrete-time econometric | Continuous-time model |
| **Volatility** | Conditional variance | CIR process |
| **Option pricing** | Via simulation or approximation | Semi-closed-form |
| **Calibration** | MLE on returns | Option prices |
| **Best for** | Risk forecasting, VaR | Option pricing, smile |

**Verdict:** GARCH for risk forecasting; Heston for option pricing.

### 3.3 Realized Volatility vs. GARCH

| Aspect | Realized Vol | GARCH |
|--------|--------------|-------|
| **Data** | Intraday returns | Daily returns |
| **Accuracy** | Higher (more data) | Lower (less data) |
| **Noise** | Microstructure noise | Less sensitive |
| **Forecasting** | HAR-RV, realized GARCH | GARCH family |
| **Best for** | High-frequency strategies | Daily risk management |

**Verdict:** Realized vol for high-frequency; GARCH for daily.

---

## 4. Trading Strategy Comparison

### 4.1 Factor Strategies

| Factor | Horizon | Data | Capacity | Robustness | Evidence |
|--------|---------|------|----------|------------|----------|
| Value | Months–years | Fundamentals | Medium | High | Strong (Fama-French) |
| Momentum | Months | Prices | High | Medium | Strong (Jegadeesh-Titman) |
| Carry | Months | Rates | High | High | Strong (Koijen et al.) |
| Quality | Months | Fundamentals | Medium | High | Moderate (Novy-Marx) |
| Low Vol | Months | Prices | High | High | Moderate (Frazzini-Pedersen) |
| Size | Months–years | Market cap | Medium | Medium | Weakened post-1980s |

**Verdict:** Value, momentum, carry are most robust; quality and low vol promising.

### 4.2 Statistical Arbitrage

| Strategy | Horizon | Data | Complexity | Capacity | Evidence |
|----------|---------|------|------------|----------|----------|
| Pairs trading | Days–weeks | Prices | Low | Medium | Moderate (declining) |
| Residual reversal | Days | Prices | Medium | Medium | Moderate |
| Lead-lag | Intraday | Tick data | High | Low | Moderate |
| Index arbitrage | Intraday | Futures + stocks | High | Medium | Weak post-Reg NMS |

**Verdict:** Pairs trading declining; residual reversal and lead-lag more robust.

### 4.3 Trend Following

| Strategy | Horizon | Data | Complexity | Capacity | Evidence |
|----------|---------|------|------------|----------|----------|
| Time-series momentum | Months | Prices | Low | High | Strong (Moskowitz et al.) |
| Moving average | Days–weeks | Prices | Low | High | Moderate |
| Breakout | Days | Prices | Low | Medium | Moderate |
| Volatility breakout | Days | Prices | Medium | Medium | Moderate |

**Verdict:** Time-series momentum most robust; works across asset classes.

### 4.4 Market Making

| Strategy | Horizon | Data | Complexity | Capacity | Evidence |
|----------|---------|------|------------|----------|----------|
| Avellaneda-Stoikov | Intraday | Order book | Medium | Medium | Theoretical |
| Inventory-based | Intraday | Order book | Medium | Medium | Practical |
| Quote stuffing | Microseconds | Tick data | High | Low | Illegal |
| Latency arb | Microseconds | Tick data | High | Low | Declining |

**Verdict:** Avellaneda-Stoikov is theoretical standard; practical MM requires queue position and adverse selection models.

---

## 5. Cross-Model Validation

### 5.1 Out-of-Sample Testing

| Method | Strength | Weakness |
|--------|----------|----------|
| Walk-forward | Realistic, adaptive | Requires long data |
| K-fold CV | Uses all data | Time series leakage |
| Purged CV | Handles autocorrelation | Complex to implement |
| Deflated Sharpe | Corrects for multiple testing | Requires many trials |

### 5.2 Backtest Overfitting

- **Data snooping:** Testing many strategies on same data → false discoveries.
- **Multiple testing:** Hundreds of factors published; most fail out-of-sample.
- **Publication bias:** Only significant results published.
- **Solution:** Pre-registration, out-of-sample validation, deflated Sharpe ratio.

---

## 6. Practical Recommendations

| Application | Recommended Approach | Alternative |
|-------------|----------------------|-------------|
| Regulatory capital | ES (FRTB) | VaR (Basel II legacy) |
| Quick risk limits | VaR | ES |
| Tail risk analysis | ES, spectral | Historical simulation |
| Option pricing (equity) | Heston or Rough Vol | Local Vol + SLV for exotics |
| Option pricing (rates) | SABR or LMM | Local Vol for exotics |
| Credit portfolio | Gaussian/Student-t copula | CreditMetrics, KMV |
| CDS pricing | Reduced-form (Jarrow-Turnbull) | Structural (Merton) for intuition |
| Volatility forecasting | GARCH/EGARCH or HAR-RV | Realized GARCH for intraday |
| Factor investing | Value + momentum + carry | Quality, low vol |
| Statistical arbitrage | Residual reversal, lead-lag | Pairs (declining) |
| Trend following | Time-series momentum | Moving average, breakout |
| Market making | Avellaneda-Stoikov + queue models | Inventory-based |

---

## 7. References

- Artzner et al. (1999), Acerbi-Tasche (2002) — coherent risk measures.
- Jorion (2007), McNeil et al. (2015) — VaR/ES methods.
- Lando (1998), Duffie-Singleton (2003) — credit models.
- Bollerslev (1986), Nelson (1991), Corsi (2009) — GARCH family.
- Fama-French (1993, 2015), Asness et al. (2013), Koijen et al. (2018) — factors.
- Moskowitz et al. (2012), Jegadeesh-Titman (1993) — momentum.
- Gatev et al. (2006), Avellaneda-Lee (2010) — statistical arbitrage.
- Avellaneda-Stoikov (2008), Guéant (2017) — market making.
- Bailey-López de Prado (2014) — backtest overfitting.
