---
title: GARCH Model Fitting with the arch Package
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/39_IMPLEMENTATION_CODE/05_GARCH_FITTING_ARCH.md
document_type: document
last_reviewed: 2026-11-30
division: "39_IMPLEMENTATION_CODE · **Difficulty:** intermediate · **Prerequisites:** `arch`, `pandas`, `numpy`, `matplotlib`"
---
# GARCH Model Fitting with the `arch` Package

**Division:** 39_IMPLEMENTATION_CODE · **Difficulty:** intermediate · **Prerequisites:** `arch`, `pandas`, `numpy`, `matplotlib`

GARCH (Generalized Autoregressive Conditional Heteroskedasticity) models time-varying volatility — the dominant stylized fact of financial returns. This note covers fitting GARCH(1,1) and EGARCH to return series with the `arch` package, diagnostics, forecasting, and backtesting Value-at-Risk.

## 1. Data preparation

```python
import numpy as np
import pandas as pd
from arch import arch_model
import matplotlib.pyplot as plt

# Load returns (log returns preferred — closer to normality than simple returns)
# Example: SPY daily returns
import yfinance as yf
df = yf.download("SPY", start="2015-01-01", end="2024-12-31", progress=False)
returns = 100 * np.log(df["Close"] / df["Close"].shift(1)).dropna()
returns.name = "returns"
print(returns.describe())
print(f"\nKurtosis: {returns.kurtosis():.2f}  Skewness: {returns.skewness():.2f}")
```

**Commentary.** Financial returns are fat-tailed (excess kurtosis > 0) and slightly skewed — Gaussian innovations are a first approximation; Student-$t$ innovations are standard practice.

## 2. Fitting GARCH(1,1)

```python
# Mean model: constant mean (or AR(1) for autocorrelated returns)
# Volatility: GARCH(1,1); Distribution: Student-t (fat tails)
mod = arch_model(returns, mean="Constant", vol="GARCH", p=1, q=1,
                 dist="t")
res = mod.fit(disp="off", show_warning=False)
print(res.summary())
```

Key parameters:
- $\omega$ (omega): baseline variance
- $\alpha$ (alpha[1]): ARCH term — reaction to recent shocks
- $\beta$ (beta[1]): GARCH term — persistence of past variance
- $\nu$ (nu): Student-t degrees of freedom (lower = fatter tails)
- Persistence $= \alpha + \beta$; values near 1 indicate near-integrated volatility (IGARCH-like).

```python
params = res.params
print(f"\nPersistence (alpha+beta): {params['alpha[1]'] + params['beta[1]']:.4f}")
print(f"Unconditional variance: {params['omega'] / (1 - params['alpha[1]'] - params['beta[1]']):.6f}")
print(f"Student-t df: {params['nu']:.2f}")
```

## 3. Diagnostics

```python
# Standardized residuals should be ~iid — check for remaining ARCH effects
std_resid = res.std_resid
print(f"\nStd resid kurtosis: {std_resid.kurtosis():.2f}  (should be ~3 for t-dist)")
print(f"Std resid skewness: {std_resid.skewness():.2f}")

# Ljung-Box test on squared standardized residuals (ARCH effects)
from statsmodels.stats.diagnostic import acorr_ljungbox
lb = acorr_ljungbox(std_resid**2, lags=[10], return_df=True)
print(f"\nLjung-Box p-value (squared resid): {lb['lb_pvalue'].iloc[0]:.4f}")
# p < 0.05 → remaining ARCH effects → try EGARCH/GJR-GARCH

# News impact curve
fig, ax = plt.subplots(figsize=(8,5))
res.plot_news_impact(ax=ax)
ax.set_title("GARCH(1,1) News Impact Curve")
plt.show()
```

## 4. EGARCH for asymmetric volatility

Leverage effect: negative returns increase future volatility more than positive returns of the same magnitude. EGARCH captures this:

```python
mod_egarch = arch_model(returns, mean="Constant", vol="EGARCH", p=1, q=1,
                        dist="t")
res_egarch = mod_egarch.fit(disp="off", show_warning=False)
print(res_egarch.summary())

# Compare AIC/BIC
print(f"\nGARCH AIC: {res.aic:.2f}  BIC: {res.bic:.2f}")
print(f"EGARCH AIC: {res_egarch.aic:.2f}  BIC: {res_egarch.bic:.2f}")
```

EGARCH models $\log\sigma_t^2 = \omega + \beta\log\sigma_{t-1}^2 + \gamma(|z_{t-1}| - E|z_{t-1}|) + \alpha z_{t-1}$, where $\alpha < 0$ captures the leverage effect.

## 5. Volatility forecasting

```python
# 1-step ahead forecast
forecast = res.forecast(horizon=5)
# forecast.variance is DataFrame: columns = horizons, rows = dates
print("\n5-day ahead variance forecast:")
print(forecast.variance.tail())

# Conditional volatility (in-sample)
cond_vol = res.conditional_volatility
plt.figure(figsize=(12,4))
plt.plot(cond_vol.index, cond_vol.values, label="GARCH(1,1) vol")
plt.plot(returns.abs().rolling(21).mean().index,
         returns.abs().rolling(21).mean().values,
         label="21-day MA |returns|", alpha=0.7)
plt.legend(); plt.title("Conditional Volatility vs Realized"); plt.show()
```

## 6. VaR backtesting

```python
# Filtered historical simulation: use GARCH conditional vol + empirical residuals
std_resid = res.std_resid
# 1-day ahead VaR at 99% confidence
alpha_var = 0.01
var_99 = -res.forecast(horizon=1).variance.iloc[-1,0]**0.5 * \
         np.quantile(std_resid, alpha_var)

# Backtest: rolling 1-step forecasts
forecasts = []
for i in range(100, len(returns)):
    train = returns.iloc[:i]
    m = arch_model(train, mean="Constant", vol="GARCH", p=1, q=1, dist="t")
    r_i = m.fit(disp="off", show_warning=False)
    f = r_i.forecast(horizon=1)
    vol_next = np.sqrt(f.variance.iloc[-1,0])
    # VaR using empirical residual quantile
    var_i = -vol_next * np.quantile(r_i.std_resid, alpha_var)
    forecasts.append({"date": returns.index[i], "var": var_i,
                      "actual": returns.iloc[i]})

bt = pd.DataFrame(forecasts).set_index("date")
violations = (bt["actual"] < bt["var"]).sum()
print(f"\nVaR violations: {violations} / {len(bt)} = {violations/len(bt)*100:.1f}%")
print(f"Expected at 99%: ~1%  →  {'PASS' if 0.005 < violations/len(bt) < 0.02 else 'FAIL'}")
```

## 7. Model comparison and selection

```python
# Compare GARCH variants: GARCH, EGARCH, GJR-GARCH, APARCH
results = {}
for vol_model in ["GARCH", "EGARCH", "GARCH", "APARCH"]:
    p, q = (1, 1)
    if vol_model == "GJR-GARCH":
        p, q = (1, 1)  # GJR uses o=1 parameter
    try:
        m = arch_model(returns, mean="Constant", vol=vol_model, p=p, q=q,
                       dist="t", o=1 if vol_model=="GJR-GARCH" else 0)
        r = m.fit(disp="off", show_warning=False)
        results[vol_model] = {"aic": r.aic, "bic": r.bic, "params": r.params}
    except Exception as e:
        print(f"{vol_model} failed: {e}")

comp = pd.DataFrame(results).T
print("\nModel comparison:")
print(comp[["aic","bic"]])
```

## 8. References

- Bollerslev, T. (1986). *Generalized Autoregressive Conditional Heteroskedasticity.* Econometrica 54(3).
- Nelson, D. B. (1991). *Conditional Heteroskedasticity in Asset Returns.* Econometrica 59(2).
- Glosten, L. R., Jagannathan, R. & Runkle, D. E. (1993). *On the Relation between Expected Returns and Expected Volatility.* JF 48(5).
- `arch` package documentation: https://arch.readthedocs.io
