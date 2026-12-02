---
title: Portfolio Optimization with CVXPY
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/39_IMPLEMENTATION_CODE/06_PORTFOLIO_OPTIMIZATION_CVXPY.md
document_type: document
last_reviewed: 2026-11-30
division: "39_IMPLEMENTATION_CODE · **Difficulty:** advanced · **Prerequisites:** `cvxpy`, `numpy`, `pandas`, `scipy`"
---
# Portfolio Optimization with CVXPY

**Division:** 39_IMPLEMENTATION_CODE · **Difficulty:** advanced · **Prerequisites:** `cvxpy`, `numpy`, `pandas`, `scipy`

Mean-variance optimization and its convex generalizations are solved as disciplined convex programs (DCP). CVXPY provides a solver-agnostic modeling layer: you state the objective and constraints in mathematical notation, and the solver (Clarabel, OSQP, SCS, ECOS) handles the numerics. This note covers minimum-variance, mean-variance (Markowitz), risk-parity, transaction-cost-aware, and robust formulations.

## 1. Setup: expected returns and covariance

```python
import numpy as np
import pandas as pd
import cvxpy as cp

# Example: 5-asset universe, synthetic returns
np.random.seed(42)
n_assets = 5
tickers = ["AAPL","MSFT","GOOG","AMZN","TSLA"]

# Simulate correlated returns with realistic moments
n_obs = 1000
mu_true = np.array([0.08, 0.10, 0.07, 0.12, 0.15])  # annual expected returns
cov_true = np.array([
    [0.04, 0.02, 0.015, 0.02, 0.03],
    [0.02, 0.05, 0.02, 0.025, 0.035],
    [0.015, 0.02, 0.03, 0.018, 0.025],
    [0.02, 0.025, 0.018, 0.045, 0.04],
    [0.03, 0.035, 0.025, 0.04, 0.08],
])  # annual covariance

returns = np.random.multivariate_normal(mu_true, cov_true/252, size=n_obs)
mu = returns.mean(axis=0) * 252        # annualized mean
Sigma = np.cov(returns.T) * 252        # annualized covariance

print("Expected returns (%):")
print(pd.Series(mu*100, index=tickers).round(2))
print("\nVolatilities (%):")
print(pd.Series(np.sqrt(np.diag(Sigma))*100, index=tickers).round(2))
```

## 2. Minimum-variance portfolio

```python
# Variables
w = cp.Variable(n_assets)

# Objective: minimize portfolio variance w'Σw
objective = cp.Minimize(cp.quad_form(w, Sigma))

# Constraints: fully invested, long-only, no single asset > 40%
constraints = [
    cp.sum(w) == 1,           # weights sum to 1
    w >= 0,                   # long-only
    w <= 0.4,                 # concentration limit
]

prob = cp.Problem(objective, constraints)
prob.solve(solver=cp.CLARABEL)

w_mv = w.value
print("\nMinimum-variance weights:")
print(pd.Series(w_mv, index=tickers).round(4))
print(f"Portfolio vol: {np.sqrt(w_mv @ Sigma @ w_mv)*100:.2f}%")
print(f"Portfolio return: {w_mv @ mu*100:.2f}%")
```

## 3. Mean-variance (Markowitz) with risk aversion

```python
# Maximize: mu'w - gamma * w'Σw
# Equivalent to minimizing: gamma * w'Σw - mu'w
gamma = 5.0  # risk aversion parameter

w_mv2 = cp.Variable(n_assets)
prob_mv = cp.Problem(
    cp.Minimize(gamma * cp.quad_form(w_mv2, Sigma) - mu @ w_mv2),
    [cp.sum(w_mv2) == 1, w_mv2 >= 0, w_mv2 <= 0.4]
)
prob_mv.solve(solver=cp.CLARABEL)

w_markowitz = w_mv2.value
print("\nMarkowitz (gamma=5) weights:")
print(pd.Series(w_markowitz, index=tickers).round(4))
print(f"Return: {w_markowitz @ mu*100:.2f}%  Vol: {np.sqrt(w_markowitz @ Sigma @ w_markowitz)*100:.2f}%")
```

## 4. Efficient frontier

```python
# Trace the frontier by varying target return
frontier_returns = np.linspace(mu.min(), mu.max(), 20)
frontier_vols = []
frontier_weights = []

for target_ret in frontier_returns:
    prob_f = cp.Problem(
        cp.Minimize(cp.quad_form(w, Sigma)),
        [cp.sum(w) == 1, w >= 0, w <= 0.4, mu @ w >= target_ret]
    )
    prob_f.solve(solver=cp.CLARABEL)
    if prob_f.status == "optimal":
        frontier_vols.append(np.sqrt(w.value @ Sigma @ w.value))
        frontier_weights.append(w.value.copy())
    else:
        frontier_vols.append(np.nan)
        frontier_weights.append(None)

import matplotlib.pyplot as plt
plt.figure(figsize=(8,6))
plt.plot(np.array(frontier_vols)*100, np.array(frontier_returns)*100, 'b-o', markersize=3)
plt.scatter(np.sqrt(w_mv @ Sigma @ w_mv)*100, w_mv @ mu*100, c='red', s=100, label='Min-Var')
plt.scatter(np.sqrt(w_markowitz @ Sigma @ w_markowitz)*100, w_markowitz @ mu*100,
            c='green', s=100, label='Markowitz')
plt.xlabel('Volatility (%)'); plt.ylabel('Expected Return (%)')
plt.title('Efficient Frontier'); plt.legend(); plt.grid(alpha=0.3); plt.show()
```

## 5. Risk parity (equal risk contribution)

Risk parity allocates so each asset contributes equally to portfolio risk. This is a convex problem when formulated with log-barriers:

```python
# Equal risk contribution: w_i * (Σw)_i / sigma_p = constant for all i
# Solve via CVXPY with exponential cone or use iterative method
# Simpler: use cvxpy with the ERC formulation

def risk_parity_weights(Sigma, max_iter=100, tol=1e-8):
    """Iterative ERC solver (Spinu 2013)."""
    n = Sigma.shape[0]
    w = np.ones(n)/n
    for _ in range(max_iter):
        sigma_p = np.sqrt(w @ Sigma @ w)
        marginal = Sigma @ w / sigma_p          # marginal risk contributions
        rc = w * marginal                        # risk contributions
        target = sigma_p / n                     # equal target
        # Update: w_i *= target / rc_i
        w_new = w * target / rc
        w_new /= w_new.sum()
        if np.max(np.abs(w_new - w)) < tol:
            return w_new
        w = w_new
    return w

w_rp = risk_parity_weights(Sigma)
print("\nRisk parity weights:")
print(pd.Series(w_rp, index=tickers).round(4))
# Check equal risk contribution
sigma_p = np.sqrt(w_rp @ Sigma @ w_rp)
rc = w_rp * (Sigma @ w_rp) / sigma_p
print("Risk contributions (%):")
print(pd.Series(rc*100, index=tickers).round(2))
```

## 6. Transaction-cost-aware optimization

```python
# Minimize: w'Σw + lambda * sum(|w - w_prev|)
# Transaction costs modeled as L1 penalty on weight changes
w_prev = np.array([0.2, 0.2, 0.2, 0.2, 0.2])  # current holdings
lambda_tc = 0.001  # transaction cost penalty

w_tc = cp.Variable(n_assets)
turnover = cp.norm1(w_tc - w_prev)
prob_tc = cp.Problem(
    cp.Minimize(cp.quad_form(w_tc, Sigma) + lambda_tc * turnover),
    [cp.sum(w_tc) == 1, w_tc >= 0, w_tc <= 0.4]
)
prob_tc.solve(solver=cp.CLARABEL)

w_tc_opt = w_tc.value
print("\nWith transaction costs:")
print(pd.Series(w_tc_opt, index=tickers).round(4))
print(f"Turnover: {np.sum(np.abs(w_tc_opt - w_prev)):.4f}")
print(f"Vol: {np.sqrt(w_tc_opt @ Sigma @ w_tc_opt)*100:.2f}%")
```

## 7. Robust optimization (uncertainty in mu)

```python
# Robust: maximize worst-case return over uncertainty set
# mu in [mu_hat - delta, mu_hat + delta]
delta = 0.02  # 2% uncertainty in expected returns

w_rob = cp.Variable(n_assets)
# Worst-case return = min over box uncertainty = sum(min(mu_i - delta, mu_i + delta) * w_i)
# For long-only w, worst case = (mu - delta) @ w
rob_return = (mu - delta) @ w_rob
prob_rob = cp.Problem(
    cp.Minimize(gamma * cp.quad_form(w_rob, Sigma) - rob_return),
    [cp.sum(w_rob) == 1, w_rob >= 0, w_rob <= 0.4]
)
prob_rob.solve(solver=cp.CLARABEL)

print("\nRobust (delta=2%) weights:")
print(pd.Series(w_rob.value, index=tickers).round(4))
print(f"Worst-case return: {(mu - delta) @ w_rob.value*100:.2f}%")
```

## 8. Solver selection

| Problem type | Recommended solver | Notes |
|---|---|---|
| QP (mean-variance) | CLARABEL, OSQP | Interior-point or ADMM; OSQP for large problems |
| SOCP (risk parity via cone) | CLARABEL, ECOS | Second-order cone formulation |
| LP (transaction costs only) | CLARABEL, GLPK | Linear objective |
| SDP (robust covariance) | SCS, MOSEK | Semidefinite for worst-case covariance |

## 9. References

- Markowitz, H. (1952). *Portfolio Selection.* JF 7(1).
- Rockafellar & Uryasev (2000). *Optimization of Conditional Value-at-Risk.* J Risk 2(3).
- Spinu, F. (2013). *An Algorithm for Computing Risk Parity Weights.* arXiv:1311.4057.
- CVXPY documentation: https://www.cvxpy.org
- Boyd & Vandenberghe (2004). *Convex Optimization*, Ch. 4.
