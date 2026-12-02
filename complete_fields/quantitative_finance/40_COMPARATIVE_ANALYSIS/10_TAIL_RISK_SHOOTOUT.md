---
title: "Comparative Analysis — Tail Risk Shootout: Parametric vs Filtered Historical Simulation vs EVT"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/40_COMPARATIVE_ANALYSIS/10_TAIL_RISK_SHOOTOUT.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (expanded)"
scope: "Head-to-head comparison of Value-at-Risk and Expected Shortfall estimation methods: parametric (variance-covariance), historical simulation, filtered historical simulation (FHS), and extreme value theory (EVT) approaches for tail risk measurement."
---
# Comparative Analysis — Tail Risk Shootout: Parametric vs Filtered Historical Simulation vs EVT

**Status:** Deep (expanded)
**Scope:** Head-to-head comparison of Value-at-Risk and Expected Shortfall estimation methods: parametric (variance-covariance), historical simulation, filtered historical simulation (FHS), and extreme value theory (EVT) approaches for tail risk measurement.

---

## 1. Theoretical Foundations

| Dimension | Parametric (Variance-Covariance) | Historical Simulation | Filtered Historical Simulation (FHS) | EVT (POT/GPD) |
|-----------|----------------------------------|----------------------|--------------------------------------|----------------|
| Assumption | Normal (or specified) distribution | Empirical distribution | GARCH filter + empirical residuals | Extreme value theory |
| Volatility | Constant or GARCH | Implicit (historical) | GARCH forecast | iid or filtered |
| Tail shape | Normal (or specified) | Empirical | Empirical residuals | GPD tail |
| Fat tails | Misses (normal) | Captures | Captures | Captures asymptotically |
| Correlation | Parametric | Implicit | Implicit | Univariate / copula |
| Speed | Instant | Fast | Fast | Fast |
| Data needed | Mean, covariance | Historical P&L | Returns + GARCH fit | Extreme observations |
| Horizon | Any (via scaling) | Historical window | Any (via simulation) | Any (via extrapolation) |

**Key distinction:** parametric assumes a distribution; historical uses raw empirical data; FHS filters volatility then uses residuals; EVT models the tail asymptotically.

---

## 2. Parametric (Variance-Covariance) VaR

### 2.1 Method

Assume portfolio returns are normally distributed with mean $\mu$ and variance $\sigma^2$:

$$\mathrm{VaR}_\alpha = -(\mu + \sigma z_\alpha),$$

where $z_\alpha = \Phi^{-1}(\alpha)$ is the standard normal quantile.

### 2.2 Properties

- **Strengths:** simple, fast, closed-form; works for any portfolio with known mean/covariance.
- **Weaknesses:** normality assumption fails for fat-tailed returns; underestimates tail risk; ignores volatility clustering; assumes constant correlation.
- **Fix:** use Student-t or other fat-tailed distributions; combine with GARCH for time-varying volatility.

### 2.3 Empirical Performance

- **Underestimates VaR** for equity portfolios (normal tails too thin).
- **Acceptable** for diversified portfolios (CLT helps) or short horizons.
- **Fails badly** for concentrated portfolios, commodities, emerging markets.

---

## 3. Historical Simulation

### 3.1 Method

Use the empirical distribution of historical portfolio returns:

$$\mathrm{VaR}_\alpha = -\text{quantile}_\alpha(\{R_{t}\}_{t=1}^T).$$

No distributional assumption — the empirical quantile is the VaR.

### 3.2 Properties

- **Strengths:** captures fat tails, skewness, and nonlinear payoffs (if full revaluation); no model assumptions.
- **Weaknesses:** assumes stationarity (past = future); ignores volatility clustering (uses raw returns); limited by sample size (can't extrapolate beyond observed data); window length trade-off (long window = stale, short window = noisy).
- **Filtered version:** scale historical returns by current volatility (FHS, see §4).

### 3.3 Empirical Performance

- **Better than parametric** for fat-tailed assets.
- **Worse than FHS** for time-varying volatility (doesn't adapt to current regime).
- **Standard** for liquid portfolios in practice.

---

## 4. Filtered Historical Simulation (FHS)

### 4.1 Method

1. Fit GARCH(1,1) to returns: $r_t = \mu_t + \sigma_t z_t$.
2. Compute standardized residuals $\hat z_t = (r_t - \hat\mu_t)/\hat\sigma_t$.
3. Forecast $\sigma_{t+1}$ from GARCH.
4. VaR: resample residuals, propagate through GARCH recursion, take empirical quantile.

### 4.2 Properties

- **Captures:** time-varying volatility (GARCH) + empirical tail shape (residuals).
- **Avoids:** normality assumption (parametric) and stationarity assumption (historical).
- **Fast:** no optimization beyond initial GARCH fit.

### 4.3 Empirical Performance

- **Best compromise** for liquid portfolios with time-varying volatility.
- **Outperforms** historical simulation for volatility clustering.
- **Outperforms** parametric for fat tails.
- **Standard** for Basel market risk and many internal risk systems.

---

## 5. Extreme Value Theory (EVT)

### 5.1 Method

Model the tail of the return distribution using extreme value theory:

- **Block maxima:** fit GEV distribution to block maxima.
- **Peaks-over-threshold (POT):** fit GPD to exceedances over threshold $u$.

$$P(X > x) = \frac{N_u}{N}\left(1 + \xi\frac{x-u}{\beta}\right)^{-1/\xi}, \quad x > u.$$

### 5.2 Properties

- **Strengths:** asymptotically justified for tails; extrapolates beyond observed data; captures heavy tails explicitly.
- **Weaknesses:** requires iid or weakly dependent data (filter with GARCH first); tail index estimation noisy; threshold selection subjective; univariate (needs copulas for multivariate).

### 5.3 Empirical Performance

- **Best for univariate tail risk** — single asset, single risk factor.
- **Combined with GARCH** (filter then EVT on residuals) — best for time-varying volatility + heavy tails.
- **Standard** for operational risk, insurance, and extreme event modeling.

---

## 6. Empirical Evidence Summary

| Finding | Evidence | Source |
|---------|----------|--------|
| Parametric VaR underestimates tail risk | Normal tails too thin for equities | McNeil–Frey–Embrechts (2005) |
| Historical simulation captures fat tails | Empirical quantiles match data | Standard result |
| FHS outperforms historical for time-varying vol | GARCH filter adapts to regime | Barone-Adesi et al. (1999) |
| EVT-POT extrapolates tails | GPD fits exceedances well | Embrechts et al. (1997) |
| FHS is best compromise for liquid portfolios | Balances speed, accuracy, flexibility | Practitioner consensus |

---

## 7. Regime Dependence

| Regime/Asset | Best method | Why |
|--------------|-------------|-----|
| Diversified portfolio, short horizon | Parametric | CLT helps, fast |
| Liquid equity portfolio | FHS | Time-varying vol + fat tails |
| Illiquid / concentrated | Historical or MC | Full revaluation, no assumptions |
| Single asset tail risk | EVT-POT | Asymptotic tail modeling |
| Operational risk | EVT-POT | Extreme events, heavy tails |
| Regulatory capital | FHS or MC | Basel/FRTB standards |
| Quick risk estimate | Parametric | Speed |
| Nonlinear payoff | Monte Carlo | Full revaluation |

---

## 8. Recommendation Matrix

| Use case | Primary choice | Fallback | Avoid |
|----------|---------------|----------|-------|
| Liquid portfolio, daily VaR | FHS | Historical | Parametric (normal) |
| Single asset, extreme tail | EVT-POT | FHS | Parametric |
| Diversified portfolio, quick | Parametric | Historical | — |
| Illiquid portfolio | Historical or MC | FHS | Parametric |
| Operational risk | EVT-POT | Historical | Parametric |
| Nonlinear/exotic payoff | Monte Carlo | FHS (approx) | Parametric |
| Regulatory capital | FHS or MC | — | Parametric (normal) |
| Time-varying volatility | FHS | Historical + scaling | Parametric (constant vol) |

**Bottom line:** FHS is the best default for liquid portfolios; EVT-POT for univariate tail risk; historical simulation for illiquid/nonlinear; parametric only for quick estimates or diversified portfolios. Always combine with backtesting (Kupiec, Christoffersen, Acerbi–Szekely).

**Canonical references:** McNeil, Frey, Embrechts (2005); Embrechts, Klüppelberg, Mikosch (1997); Barone-Adesi, Giannopoulos, Vosper (1999); Jorion (2007) *Value at Risk*; Acerbi & Szekely (2014) for ES backtesting.
