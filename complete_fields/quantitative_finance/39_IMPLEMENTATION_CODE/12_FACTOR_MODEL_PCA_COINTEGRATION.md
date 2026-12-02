---
title: "Factor Models, Cointegration, and PCA Estimation"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/39_IMPLEMENTATION_CODE/12_FACTOR_MODEL_PCA_COINTEGRATION.md
document_type: document
last_reviewed: 2026-11-30
division: "39_IMPLEMENTATION_CODE · **Difficulty:** intermediate–advanced · **Prerequisites:** `numpy`, `pandas`, `statsmodels`, `sklearn`"
---
# Factor Models, Cointegration, and PCA Estimation

**Division:** 39_IMPLEMENTATION_CODE · **Difficulty:** intermediate–advanced · **Prerequisites:** `numpy`, `pandas`, `statsmodels`, `sklearn`

Factor models decompose asset returns into systematic (factor) and idiosyncratic components. PCA extracts statistical factors; cointegration identifies long-run equilibrium relationships for pairs trading. This note covers PCA-based factor extraction, Fama–French-style factor estimation, Engle–Granger and Johansen cointegration tests, and factor-mimicking portfolio construction.

## 1. PCA factor extraction

```python
import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

def pca_factors(returns, n_factors=3):
    """
    Extract principal components from returns.
    returns: DataFrame (T x N) of returns
    Returns: factors (T x K), loadings (N x K), explained variance
    """
    # Standardize returns (zero mean, unit variance)
    scaler = StandardScaler()
    X = scaler.fit_transform(returns.values)

    # PCA
    pca = PCA(n_components=n_factors)
    factors = pca.fit_transform(X)
    loadings = pca.components_.T  # N x K

    # Explained variance
    explained = pca.explained_variance_ratio_
    cumulative = np.cumsum(explained)

    return pd.DataFrame(factors, index=returns.index,
                        columns=[f"PC{i+1}" for i in range(n_factors)]), \
           pd.DataFrame(loadings, index=returns.columns,
                        columns=[f"PC{i+1}" for i in range(n_factors)]), \
           explained, cumulative

# Example: extract factors from synthetic asset returns
np.random.seed(42)
n_assets = 20
n_obs = 1000

# Simulate factor structure: 3 factors, 20 assets
n_factors_true = 3
B = np.random.randn(n_assets, n_factors_true) * 0.5  # loadings
F = np.random.randn(n_obs, n_factors_true) * 0.02    # factor returns
E = np.random.randn(n_obs, n_assets) * 0.01          # idiosyncratic

returns_syn = pd.DataFrame(F @ B.T + E,
                           columns=[f"Asset{i}" for i in range(n_assets)],
                           index=pd.date_range("2020-01-01", periods=n_obs, freq="B"))

factors, loadings, explained, cumulative = pca_factors(returns_syn, n_factors=3)
print("Explained variance ratio:")
print(explained.round(3))
print(f"Cumulative: {cumulative.round(3)}")
print(f"\nFirst 3 PCs explain {cumulative[2]:.1%} of variance")
```

## 2. Fama–French style factor model

```python
def estimate_factor_model(returns, factors, method="ols"):
    """
    Estimate factor loadings (betas) for each asset.
    returns: DataFrame (T x N) of asset returns
    factors: DataFrame (T x K) of factor returns
    Returns: betas (N x K), alphas (N), R² (N)
    """
    # Align data
    common_idx = returns.index.intersection(factors.index)
    R = returns.loc[common_idx]
    F = factors.loc[common_idx]

    # Add constant
    F_with_const = sm.add_constant(F.values)

    betas = {}
    alphas = {}
    r2s = {}

    for asset in R.columns:
        y = R[asset].values
        # OLS: y = alpha + beta'F + epsilon
        model = sm.OLS(y, F_with_const).fit()
        betas[asset] = model.params[1:]  # exclude constant
        alphas[asset] = model.params[0]
        r2s[asset] = model.rsquared

    return (pd.DataFrame(betas, index=F.columns).T,
            pd.Series(alphas, name="alpha"),
            pd.Series(r2s, name="R2"))

import statsmodels.api as sm

# Example: market factor only
market_ret = returns_syn.mean(axis=1)  # equal-weighted market proxy
factors_df = pd.DataFrame({"MKT": market_ret})

betas, alphas, r2s = estimate_factor_model(returns_syn, factors_df)
print("\nFactor Model (Market only):")
print(f"Mean beta: {betas['MKT'].mean():.3f}")
print(f"Mean R²: {r2s.mean():.3f}")
print(f"Mean alpha (annualized): {(alphas.mean()*252*100):.2f}%")
```

## 3. Cointegration testing

### Engle–Granger test

```python
from statsmodels.tsa.stattools import coint

def engle_granger_test(y1, y2, max_lag=None, autolag="aic"):
    """
    Engle-Granger cointegration test.
    Returns: test statistic, p-value, critical values
    """
    result = coint(y1, y2, maxlag=max_lag, autolag=autolag)
    return {
        "statistic": result[0],
        "pvalue": result[1],
        "critical_values": result[2],
        "cointegrated": result[1] < 0.05,
    }

# Example: test cointegration between two assets
# Use log prices
logP1 = np.log(100 * np.exp(np.cumsum(np.random.normal(0.0003, 0.01, n_obs))))
logP2 = 1.2 * logP1 + np.cumsum(np.random.normal(0, 0.005, n_obs)) + 0.5

coint_result = engle_granger_test(logP1, logP2)
print("\nEngle-Granger Cointegration Test:")
print(f"  Statistic: {coint_result['statistic']:.4f}")
print(f"  P-value: {coint_result['pvalue']:.4f}")
print(f"  Critical values: {coint_result['critical_values']}")
print(f"  Cointegrated: {coint_result['cointegrated']}")
```

### Johansen test (multivariate)

```python
from statsmodels.tsa.vector_ar.vecm import coint_johansen

def johansen_test(data, det_order=0, k_ar_diff=1):
    """
    Johansen cointegration test for multivariate time series.
    data: DataFrame (T x N) of log prices
    det_order: -1 (no deterministic), 0 (constant), 1 (trend)
    k_ar_diff: number of lagged differences
    """
    result = coint_johansen(data.values, det_order=det_order, k_ar_diff=k_ar_diff)

    return {
        "eigenvalues": result.eig,
        "trace_stats": result.lr1,      # trace statistic
        "trace_pvalues": result.cvt,    # trace critical values
        "max_eig_stats": result.lr2,    # max eigenvalue statistic
        "max_eig_pvalues": result.cvt[:, 1],
        "n_cointegrating": result.rkt,  # number of cointegrating relations
    }

# Example: 3-asset system
logP3 = 0.8 * logP1 + np.cumsum(np.random.normal(0, 0.008, n_obs)) + 0.3
prices_df = pd.DataFrame({"A": logP1, "B": logP2, "C": logP3})

joh_result = johansen_test(prices_df, det_order=0, k_ar_diff=1)
print("\nJohansen Cointegration Test:")
print(f"  Eigenvalues: {joh_result['eigenvalues'].round(4)}")
print(f"  Trace statistics: {joh_result['trace_stats'].round(3)}")
print(f"  Number of cointegrating relations: {joh_result['n_cointegrating']}")
```

## 4. Factor-mimicking portfolio

```python
def factor_mimicking_portfolio(returns, factors, target_factor_idx=0,
                                long_only=True):
    """
    Construct portfolio that mimics a specific factor.
    Uses regression of factor returns on asset returns.
    """
    # Align data
    common_idx = returns.index.intersection(factors.index)
    R = returns.loc[common_idx]
    F = factors.loc[common_idx]

    target = F.iloc[:, target_factor_idx].values

    # Regress target factor on asset returns: target = w'R + eps
    # w = (R'R)^-1 R'target
    R_mat = R.values
    w = np.linalg.lstsq(R_mat, target, rcond=None)[0]

    if long_only:
        w = np.maximum(w, 0)
        w /= w.sum()
    else:
        # Normalize to unit exposure
        w = w / np.sum(np.abs(w))

    return pd.Series(w, index=R.columns, name="weights")

# Example: mimic first PC
w_mimic = factor_mimicking_portfolio(returns_syn, factors, target_factor_idx=0,
                                      long_only=False)
print("\nFactor-mimicking portfolio weights (top 5):")
print(w_mimic.abs().sort_values(ascending=False).head())
```

## 5. References

- Fama, E. F. & French, K. R. (1993). *Common Risk Factors in the Returns on Stocks and Bonds.* JFE 33(1).
- Connor, G. & Korajczyk, R. A. (1986). *Performance Measurement with the Arbitrage Pricing Theory.* JFE 15(3).
- Engle, R. F. & Granger, C. W. J. (1987). *Co-integration and Error Correction.* Econometrica 55(2).
- Johansen, S. (1991). *Estimation and Hypothesis Testing of Cointegration Vectors.* Econometrica 59(6).
- Jolliffe, I. T. (2002). *Principal Component Analysis*, 2nd ed.
