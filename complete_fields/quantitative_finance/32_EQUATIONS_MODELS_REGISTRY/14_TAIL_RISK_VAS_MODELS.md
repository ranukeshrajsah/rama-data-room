---
title: "Tail-Risk and VaR Models — EVT, Filtered Historical Simulation, and Copula-GARCH"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/32_EQUATIONS_MODELS_REGISTRY/14_TAIL_RISK_VAS_MODELS.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (expanded)"
scope: "Extreme-value-theory-based VaR (GEV, POT/GPD), filtered historical simulation (FHS), copula-GARCH dependence modeling, and related tail-risk estimators. Extends `05_RISK_MEASURES_PORTFOLIO_MODELS.md`."
---
# Tail-Risk and VaR Models — EVT, Filtered Historical Simulation, and Copula-GARCH

**Status:** Deep (expanded)
**Scope:** Extreme-value-theory-based VaR (GEV, POT/GPD), filtered historical simulation (FHS), copula-GARCH dependence modeling, and related tail-risk estimators. Extends `05_RISK_MEASURES_PORTFOLIO_MODELS.md`.

---

## 1. Extreme Value Theory (EVT) for VaR

### 1.1 Block Maxima — Generalized Extreme Value (GEV)

Model the distribution of block maxima (e.g., daily maxima over 30-day blocks) with the GEV distribution:

$$G(z) = \exp\left\{-\left[1 + \xi\left(\frac{z - \mu}{\sigma}\right)\right]^{-1/\xi}\right\},$$

with location $\mu$, scale $\sigma > 0$, and shape $\xi$ (tail index; $\xi > 0$ = heavy tail / Fréchet, $\xi = 0$ = Gumbel, $\xi < 0$ = bounded Weibull). VaR at level $\alpha$ for horizon $T$:

$$\mathrm{VaR}_\alpha = \mu + \frac{\sigma}{\xi}\left[(-\ln \alpha)^{-\xi} - 1\right].$$

### 1.2 Peaks-over-Threshold (POT) — Generalized Pareto Distribution

More data-efficient: for exceedances $Y = X - u$ over threshold $u$, fit the GPD

$$H(y) = 1 - \left(1 + \xi \frac{y}{\beta}\right)^{-1/\xi}, \quad y \ge 0.$$

The tail probability is then

$$P(X > x) = \frac{N_u}{N}\left(1 + \xi\frac{x - u}{\beta}\right)^{-1/\xi}, \quad x > u,$$

where $N_u$ = number of exceedances, $N$ = total observations. Quantile:

$$q_\alpha = u + \frac{\beta}{\xi}\left[\left(\frac{N}{N_u}(1-\alpha)\right)^{-\xi} - 1\right].$$

**Threshold selection:** pick $u$ so that exceedances are approximately GPD (e.g., mean-excess plot linearity); typical $u$ = 80–90th percentile for daily returns.

### 1.3 Properties and Limitations

- **Strengths:** captures heavy tails asymptotically without assuming a specific distribution; POT uses more data than block maxima; quantile extrapolation beyond observed data is theoretically grounded.
- **Limitations:** requires iid or weakly dependent data (filter with GARCH first — see §3); tail index $\xi$ estimates are noisy; assumes stationarity of the tail; for multivariate risk, EVT must be combined with dependence modeling (copulas, §4).

**Canonical reference:** McNeil, Frey, Embrechts (2005) *Quantitative Risk Management*, Ch. 7; Embrechts, Klüppelberg, Mikosch (1997) *Modelling Extremal Events*.

---

## 2. Filtered Historical Simulation (FHS)

### 2.1 Method

Barone-Adesi, Giannopoulos, Vosper (1999) combine GARCH filtering with empirical residuals:

1. Fit a GARCH(1,1) (or EGARCH) to returns: $r_t = \mu_t + \sigma_t z_t$, $z_t$ standardized residuals.
2. Compute filtered residuals $\hat z_t = (r_t - \hat\mu_t)/\hat\sigma_t$.
3. Forecast $\sigma_{t+1}$ from the GARCH model.
4. VaR for horizon $h$: resample residuals $z_{t+1},\ldots,z_{t+h}$ (iid bootstrap or block bootstrap), propagate through the GARCH recursion with $\sigma$ forecasts, and take the empirical quantile of simulated P&L.

### 2.2 Properties

- **Captures:** time-varying volatility (via GARCH filter) AND empirical fat tails/skew (via residual bootstrap).
- **Avoids:** normality assumption of parametric VaR and distributional assumption of EVT.
- **Fast:** no optimization beyond the initial GARCH fit.

### 2.3 Limitations

- Assumes residuals are iid (no volatility clustering in residuals, no serial dependence).
- Horizon $h > 1$ requires either assuming constant $\sigma$ or simulating GARCH paths — the latter reintroduces model dependence.
- For nonlinear portfolios, must be combined with full revaluation.

**Canonical reference:** Barone-Adesi, Giannopoulos, Vosper (1999), *Journal of Banking & Finance* 23(12); also in McNeil–Frey–Embrechts (2005).

---

## 3. Copula-GARCH Models

### 3.1 Setup

Model each asset's return as $r_{i,t} = \mu_i + \sigma_{i,t} z_{i,t}$ where $\sigma_{i,t}$ follows GARCH and $z_{i,t}$ are correlated innovations linked by a copula:

$$C(u_1,\ldots,u_n) = P(Z_1 \le z_1,\ldots,Z_n \le z_n),$$

with $u_{i,t} = F_{z_i}(z_{i,t})$ the marginal CDFs. Common choices: Gaussian copula, t-copula (tail dependence), Clayton (lower-tail asymmetry for equities).

### 3.2 Properties

- **Separates** marginal dynamics (GARCH) from dependence structure (copula).
- **t-copula** captures joint extreme moves (crash correlation) that Gaussian copula misses.
- **Calibration:** estimate GARCH per asset, extract residuals, fit copula parameters (e.g., t-copula $\nu$ and correlation matrix) by maximum likelihood.

### 2.3 Limitations

- Copula choice is critical and hard to validate; wrong copula → wrong tail dependence → wrong portfolio VaR.
- Dynamic copulas (time-varying correlation, regime-switching copula) are an active research area.
- Computational cost for large portfolios (copula likelihood is $O(n^2)$ or worse).

**Canonical reference:** Patton (2006), "Modelling Asymmetric Exchange Rate Dependence," *International Economic Review*; Joe (1997) *Multivariate Models and Dependence Concepts*; McNeil–Frey–Embrechts (2005) §10.

---

## 4. Related Tail-Risk Estimators

- **Expected Shortfall via EVT:** once GPD is fit to exceedances, ES has a closed form:
  $$\mathrm{ES}_\alpha = \frac{\mathrm{VaR}_\alpha}{1-\xi} + \frac{\beta - \xi u}{1-\xi},$$
  (for $\xi < 1$).
- **Hill estimator** for the tail index $\xi$ directly: $\hat\xi = \frac{1}{k}\sum_{i=1}^k \ln X_{(i)} - \ln X_{(k+1)}$ for the $k$ largest order statistics — simple but sensitive to $k$.
- **Spectral risk measures** on EVT-fitted tails (see `13_PORTFOLIO_RISK_MODELS_DEEP.md` §3).
- **Backtesting:** Kupiec POF, Christoffersen independence, Acerbi–Szekely for ES.

---

## 5. Comparison and When-to-Use

| Method | Tail model | Volatility dynamics | Dependence | Speed | Best for |
|--------|-----------|---------------------|------------|-------|----------|
| Parametric (normal) | Normal | GARCH optional | Gaussian | Instant | Simple portfolios, quick risk |
| Historical | Empirical | Implicit | Empirical | Fast | Liquid, linear portfolios |
| FHS | Empirical residuals | GARCH filter | Implicit | Fast | Liquid portfolios, time-varying vol |
| EVT-POT | GPD tail | iid assumption | Univariate | Fast | Single-asset tail risk |
| Copula-GARCH | Empirical/copula | GARCH per asset | Explicit copula | Medium | Multi-asset tail dependence |
| Monte Carlo | Full model | Full model | Full model | Slow | Nonlinear/exotic payoffs |

**Recommendation:** FHS as the default for liquid portfolios; EVT-POT for univariate tail extrapolation; copula-GARCH (t-copula) for multi-asset crash risk; full Monte Carlo for nonlinear payoffs.

**Canonical references:** McNeil, Frey, Embrechts (2005); Embrechts–Klüppelberg–Mikosch (1997); Barone-Adesi–Giannopoulos–Vosper (1999); Patton (2006); Joe (1997); Acerbi & Szekely (2014) for ES backtesting.
