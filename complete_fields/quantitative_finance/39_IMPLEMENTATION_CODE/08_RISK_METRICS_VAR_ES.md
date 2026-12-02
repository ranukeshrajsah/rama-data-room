---
title: "Risk Metrics: VaR, Expected Shortfall, and Conformal Prediction"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/39_IMPLEMENTATION_CODE/08_RISK_METRICS_VAR_ES.md
document_type: document
last_reviewed: 2026-11-30
division: "39_IMPLEMENTATION_CODE · **Difficulty:** intermediate–advanced · **Prerequisites:** `numpy`, `pandas`, `scipy`, `statsmodels`"
---
# Risk Metrics: VaR, Expected Shortfall, and Conformal Prediction

**Division:** 39_IMPLEMENTATION_CODE · **Difficulty:** intermediate–advanced · **Prerequisites:** `numpy`, `pandas`, `scipy`, `statsmodels`

Value-at-Risk (VaR) estimates the maximum loss over a horizon at a confidence level; Expected Shortfall (ES, a.k.a. CVaR) averages losses beyond VaR. Both are regulatory requirements (Basel III FRTB). This note implements historical, parametric, filtered historical simulation, and conformal-prediction-based VaR, plus quantile regression for dynamic VaR.

## 1. Historical VaR and ES

```python
import numpy as np
import pandas as pd

def historical_var_es(returns, alpha=0.05, horizon=1):
    """
    returns: pd.Series of returns (e.g., daily P&L)
    alpha: confidence level (0.05 = 95% VaR)
    Returns: VaR, ES (both positive numbers = losses)
    """
    losses = -returns * horizon  # losses positive
    var = np.quantile(losses, 1 - alpha)
    es = losses[losses >= var].mean()
    return var, es

# Example
np.random.seed(42)
returns = pd.Series(np.random.normal(0, 0.01, 1000))
var_95, es_95 = historical_var_es(returns, alpha=0.05)
var_99, es_99 = historical_var_es(returns, alpha=0.01)
print(f"95% VaR: {var_95:.4f}  ES: {es_95:.4f}")
print(f"99% VaR: {var_99:.4f}  ES: {es_99:.4f}")
```

## 2. Parametric VaR (Gaussian assumption)

```python
def parametric_var_es(returns, alpha=0.05, horizon=1):
    """Assumes normal distribution: VaR = mu + sigma * z_alpha"""
    from scipy.stats import norm
    mu = returns.mean() * horizon
    sigma = returns.std() * np.sqrt(horizon)
    z = norm.ppf(1 - alpha)
    var = -(mu + sigma * z)  # positive loss
    # ES for normal: sigma * phi(z) / alpha - mu
    es = -(mu + sigma * norm.pdf(z) / alpha)
    return var, es

var_p, es_p = parametric_var_es(returns, alpha=0.05)
print(f"\nParametric 95% VaR: {var_p:.4f}  ES: {es_p:.4f}")
```

## 3. Filtered Historical Simulation (FHS)

FHS uses GARCH conditional volatility + empirical residuals — the industry standard for regulatory VaR:

```python
from arch import arch_model

def fhs_var_es(returns, alpha=0.05, horizon=1):
    """Filtered Historical Simulation."""
    # Fit GARCH
    mod = arch_model(returns, mean="Constant", vol="GARCH", p=1, q=1, dist="t")
    res = mod.fit(disp="off", show_warning=False)

    # 1-step ahead forecast
    forecast = res.forecast(horizon=horizon)
    vol_forecast = np.sqrt(forecast.variance.iloc[-1, 0])

    # Standardized residuals
    std_resid = res.std_resid

    # VaR = -vol * quantile(std_resid, alpha)
    var = -vol_forecast * np.quantile(std_resid, alpha)

    # ES = -vol * mean(std_resid[std_resid <= quantile])
    q = np.quantile(std_resid, alpha)
    es = -vol_forecast * std_resid[std_resid <= q].mean()

    return var, es, res

var_fhs, es_fhs, garch_res = fhs_var_es(returns, alpha=0.05)
print(f"\nFHS 95% VaR: {var_fhs:.4f}  ES: {es_fhs:.4f}")
```

## 4. Conformal prediction for VaR

Conformal prediction provides distribution-free coverage guarantees. For VaR at level $\alpha$, we calibrate on a holdout set:

```python
def conformal_var(returns_train, returns_calib, returns_test, alpha=0.05):
    """
    Split conformal VaR: calibrate on returns_calib, test on returns_test.
    Returns: VaR threshold and coverage check.
    """
    # Nonconformity score: -return (higher = more extreme loss)
    # Calibrate: find quantile of nonconformity scores
    scores_calib = -returns_calib
    n = len(scores_calib)
    # Conformal quantile: ceil((n+1)*(1-alpha))/n
    q_level = np.ceil((n + 1) * (1 - alpha)) / n
    q = np.quantile(scores_calib, q_level)

    # Test coverage
    scores_test = -returns_test
    covered = (scores_test <= q).mean()  # fraction below threshold

    return q, covered, q_level

# Split data: train (fit model), calibrate, test
n = len(returns)
train = returns[:int(0.5*n)]
calib = returns[int(0.5*n):int(0.75*n)]
test = returns[int(0.75*n):]

# Simple approach: use empirical quantile of calibration set as VaR
var_conf, coverage, q_level = conformal_var(train, calib, test, alpha=0.05)
print(f"\nConformal VaR threshold: {var_conf:.4f}")
print(f"Coverage: {coverage:.3f} (target: {1-0.05:.3f})")
print(f"Quantile level used: {q_level:.4f}")
```

## 5. Quantile regression for dynamic VaR

```python
import statsmodels.api as sm

def quantile_regression_var(features, returns, alpha=0.05):
    """
    Fit quantile regression: Q_alpha(returns | features) = VaR
    features: matrix of predictors (lagged returns, vol, etc.)
    """
    X = sm.add_constant(features)
    model = sm.QuantReg(returns, X)
    res = model.fit(q=alpha, max_iter=1000)
    return res

# Example: use lagged absolute returns as volatility proxy
lagged_abs = returns.abs().shift(1).fillna(returns.abs().mean())
features = pd.DataFrame({"vol_proxy": lagged_abs})

# Align data
valid_idx = features.index.intersection(returns.index)
X_valid = features.loc[valid_idx]
y_valid = returns.loc[valid_idx]

qr_res = quantile_regression_var(X_valid.values, y_valid.values, alpha=0.05)
print("\nQuantile regression coefficients:")
print(qr_res.params)
print(f"Pseudo R²: {qr_res.prsquared:.4f}")
```

## 6. Backtesting VaR models

```python
def backtest_var(returns, var_series, alpha=0.05):
    """
    Kupiec POF test + Christoffersen independence test.
    var_series: predicted VaR (positive = loss threshold)
    """
    violations = (returns < -var_series).astype(int)
    n = len(violations)
    x = violations.sum()
    p = alpha

    # Kupiec POF test
    if x == 0:
        lr_pof = -2 * np.log((1-p)**n)
    elif x == n:
        lr_pof = -2 * np.log(p**n)
    else:
        lr_pof = -2 * (np.log((1-p)**(n-x) * p**x) -
                       np.log((1-x/n)**(n-x) * (x/n)**x))

    from scipy.stats import chi2
    p_pof = 1 - chi2.cdf(lr_pof, 1)

    # Christoffersen independence test
    n00 = ((violations == 0) & (violations.shift(1) == 0)).sum()
    n01 = ((violations == 0) & (violations.shift(1) == 1)).sum()
    n10 = ((violations == 1) & (violations.shift(1) == 0)).sum()
    n11 = ((violations == 1) & (violations.shift(1) == 1)).sum()

    pi01 = n01 / (n00 + n01) if (n00 + n01) > 0 else 0
    pi11 = n11 / (n10 + n11) if (n10 + n11) > 0 else 0
    pi = (n01 + n11) / (n00 + n01 + n10 + n11)

    if pi01 == 0 or pi11 == 0 or pi == 0 or pi == 1:
        lr_ind = 0
    else:
        lr_ind = -2 * (np.log((1-pi)**(n00+n10) * pi**(n01+n11)) -
                       np.log((1-pi01)**n00 * pi01**n01 *
                              (1-pi11)**n10 * pi11**n11))

    p_ind = 1 - chi2.cdf(lr_ind, 1)

    return {
        "violations": x,
        "violation_rate": x/n,
        "expected_rate": alpha,
        "pof_pvalue": p_pof,
        "independence_pvalue": p_ind,
        "pass_pof": p_pof > 0.05,
        "pass_independence": p_ind > 0.05,
    }

# Example: rolling VaR backtest
var_series = pd.Series(index=returns.index, dtype=float)
for i in range(250, len(returns)):  # 1-year warmup
    window = returns.iloc[i-250:i]
    var_fhs, es_fhs, _ = fhs_var_es(window, alpha=0.05)
    var_series.iloc[i] = var_fhs

valid = var_series.dropna()
bt_results = backtest_var(returns.loc[valid.index], valid, alpha=0.05)
print("\nVaR Backtest Results:")
for k, v in bt_results.items():
    print(f"  {k}: {v}")
```

## 7. References

- Jorion, P. (2007). *Value at Risk*, 3rd ed., Ch. 3–4.
- McNeil, A. J., Frey, R. & Embrechts, P. (2015). *Quantitative Risk Management*, Ch. 9.
- Vovk, V., Gammerman, A. & Shafer, G. (2005). *Algorithmic Learning in a Random World*.
- Rockafellar & Uryasev (2000). *Optimization of Conditional Value-at-Risk.* J. Risk 2(3).
