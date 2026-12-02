---
title: "Equations and Models Registry — Volatility Models"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/32_EQUATIONS_MODELS_REGISTRY/04_VOLATILITY_MODELS.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
scope: "GARCH family, stochastic volatility, realized volatility, rough volatility, and econometric volatility models."
---
# Equations and Models Registry — Volatility Models

**Status:** Deep
**Scope:** GARCH family, stochastic volatility, realized volatility, rough volatility, and econometric volatility models.

---

## 1. GARCH Family

### 1.1 GARCH(p,q)

$$\sigma_t^2 = \omega + \sum_{i=1}^q \alpha_i \varepsilon_{t-i}^2 + \sum_{j=1}^p \beta_j \sigma_{t-j}^2$$

Stationarity: $\sum \alpha_i + \sum \beta_j < 1$.
Unconditional variance: $\bar\sigma^2 = \omega/(1 - \sum\alpha_i - \sum\beta_j)$.

### 1.2 GARCH(1,1) — Most Common

$$\sigma_t^2 = \omega + \alpha\varepsilon_{t-1}^2 + \beta\sigma_{t-1}^2$$

**Persistence:** $\alpha + \beta$ typically 0.97–0.995 for daily equity returns.

**Kurtosis (normal innovations):**
$$\kappa = \frac{6(\alpha^2 + \alpha\beta)}{1 - 3\alpha^2 - 2\alpha\beta - \beta^2}$$

### 1.3 EGARCH

$$\ln\sigma_t^2 = \omega + \sum_{i=1}^q \alpha_i (|z_{t-i}| - E|z_{t-i}|) + \sum_{k=1}^o \gamma_k z_{t-k} + \sum_{j=1}^p \beta_j \ln\sigma_{t-j}^2$$

where $z_t = \varepsilon_t/\sigma_t$.

**Asymmetry:** $\gamma_k$ captures leverage effect; positive shocks increase vol less than negative shocks.

### 1.4 GJR-GARCH

$$\sigma_t^2 = \omega + (\alpha + \gamma I_{\varepsilon_{t-1}<0})\varepsilon_{t-1}^2 + \beta\sigma_{t-1}^2$$

### 1.5 TGARCH

$$\sigma_t = \omega + \sum_{i=1}^q (\alpha_i^+ \varepsilon_{t-i}^+ - \alpha_i^- \varepsilon_{t-i}^-) + \sum_{j=1}^p \beta_j \sigma_{t-j}$$

### 1.6 FIGARCH

Fractionally integrated GARCH:
$$\phi(L)(1-L)^d \varepsilon_t^2 = \omega + \psi(L)\nu_t$$

$d \in (0,1)$ controls long memory; hyperbolic decay of autocorrelations.

### 1.7 HYGARCH / Component GARCH

Separates short-run and long-run components:
$$\sigma_t^2 = q_t + \phi(\sigma_{t-1}^2 - q_{t-1}) + \alpha(\varepsilon_{t-1}^2 - \sigma_{t-1}^2)$$
$$q_t = \omega + \rho q_{t-1} + \beta(\varepsilon_{t-1}^2 - \sigma_{t-1}^2)$$

---

## 2. Realized Volatility Models

### 2.1 Realized Variance (RV)

$$RV_t = \sum_{i=1}^M r_{t,i}^2$$
where $r_{t,i}$ are intraday returns.

### 2.2 HAR-RV (Corsi 2009)

$$RV_{t+1} = \beta_0 + \beta_d RV_t^{(d)} + \beta_w RV_t^{(w)} + \beta_m RV_t^{(m)} + \varepsilon_{t+1}$$

where $RV^{(d)}, RV^{(w)}, RV^{(m)}$ are daily, weekly (5-day), monthly (22-day) averages.

**Interpretation:** $\beta_d \approx 0.3$, $\beta_w \approx 0.3$, $\beta_m \approx 0.2$ typical; captures long memory.

### 2.3 Realized GARCH

Combines GARCH with realized measures:
$$\sigma_t^2 = \omega + \alpha\varepsilon_{t-1}^2 + \beta\sigma_{t-1}^2 + \gamma RV_{t-1}$$

### 2.4 HEAVY Model

Separate equations for conditional variance of returns and realized variance:
$$\sigma_t^2 = \omega + \alpha\varepsilon_{t-1}^2 + \beta\sigma_{t-1}^2 + \gamma RV_{t-1}$$
$$\mu_t = \omega_R + \alpha_R |\varepsilon_{t-1}| + \beta_R \mu_{t-1} + \gamma_R RV_{t-1}$$

---

## 3. Stochastic Volatility Models

### 3.1 Heston (1993)

See `01_OPTION_PRICING_MODELS.md` §2. Variance follows CIR process.

### 3.2 Hull–White SV (1987)

$$dv_t = \kappa(\theta - v_t)dt + \xi_v v_t dW_t^v$$
Lognormal volatility; no closed-form but tractable via Fourier.

### 3.3 3/2 Model

$$dv_t = v_t(\eta - \kappa v_t)dt + \xi v_t^{3/2}dW_t^v$$

Empirically fits variance risk premium better than Heston.

### 3.4 SABR (see `01_OPTION_PRICING_MODELS.md` §6)

### 3.5 Rough Volatility (see `01_OPTION_PRICING_MODELS.md` §9)

---

## 4. Econometric Volatility Models

### 4.1 ARCH(q)

$$\sigma_t^2 = \omega + \sum_{i=1}^q \alpha_i \varepsilon_{t-i}^2$$

### 4.2 EWMA (RiskMetrics)

$$\sigma_t^2 = \lambda\sigma_{t-1}^2 + (1-\lambda)\varepsilon_{t-1}^2$$

$\lambda = 0.94$ for daily data (J.P. Morgan RiskMetrics 1996).

### 4.3 APARCH

$$\sigma_t^\delta = \omega + \sum_{i=1}^q \alpha_i(|\varepsilon_{t-i}| - \gamma_i\varepsilon_{t-i})^\delta + \sum_{j=1}^p \beta_j\sigma_{t-j}^\delta$$

### 4.4 Markov Switching GARCH

Regime-dependent GARCH parameters:
$$\sigma_t^2 = \omega_{s_t} + \alpha_{s_t}\varepsilon_{t-1}^2 + \beta_{s_t}\sigma_{t-1}^2$$

---

## 5. High-Frequency Volatility

### 5.1 Pre-Averaging

$$\bar{P}_t = \frac{1}{\sqrt{K_n}}\sum_{i=1}^{K_n} g(i/K_n) r_{t,i}$$

Noise-robust realized variance estimator.

### 5.2 Two-Scale Realized Variance (TSRV)

$$TSRV = RV^{(all)} - \frac{n_K}{n_{all}} RV^{(K)}$$

Corrects for microstructure noise.

### 5.3 Multipower Variation

$$MPV = \frac{\mu_1^{-r}}{n^{1-r/2}}\sum_{i=r}^{n} |r_i| |r_{i-1}| \cdots |r_{i-r+1}|$$

Robust to jumps.

**Canonical reference:** Barndorff-Nielsen and Shephard (2004), *Econometrica* 72(3); Aït-Sahalia and Jacod (2014), *High-Frequency Financial Econometrics*.

---

## 6. Volatility Forecasting Performance

| Model | Horizon | Data | RMSE Rank | Notes |
|-------|---------|------|-----------|-------|
| GARCH(1,1) | 1-day | Daily | Baseline | Good for risk |
| EGARCH | 1-day | Daily | Better for equities | Leverage |
| HAR-RV | 1-day | Intraday | Best | Uses RV |
| Realized GARCH | 1-day | Intraday | Best | Combines both |
| FIGARCH | Multi-day | Daily | Good for long memory | Slow decay |
| Rough Vol | Any | Intraday | State-of-art | Expensive |

## 7. Implementation Notes

- **Python:** `arch` package (GARCH/EGARCH/GJR/FIGARCH), `rmgarch` (R), `pyflux` (TensorFlow-based), `highfrequency` (R), `numba` for speed.
- **Estimation:** Maximum likelihood for GARCH; QMLE for robustness; bootstrap for inference.
- **Validation:** Ljung–Box on squared residuals; QQ-plot of standardized residuals; out-of-sample DM test.
- **Pitfalls:** GARCH persistence near 1 (IGARCH); parameter instability; ignoring intraday seasonality.
