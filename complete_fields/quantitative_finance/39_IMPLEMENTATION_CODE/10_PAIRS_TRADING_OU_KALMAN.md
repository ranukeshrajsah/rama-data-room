---
title: "Pairs Trading: Ornstein–Uhlenbeck Calibration and Kalman Filter Hedge Ratios"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/39_IMPLEMENTATION_CODE/10_PAIRS_TRADING_OU_KALMAN.md
document_type: document
last_reviewed: 2026-11-30
division: "39_IMPLEMENTATION_CODE · **Difficulty:** advanced · **Prerequisites:** `numpy`, `scipy`, `statsmodels`, `pandas`"
---
# Pairs Trading: Ornstein–Uhlenbeck Calibration and Kalman Filter Hedge Ratios

**Division:** 39_IMPLEMENTATION_CODE · **Difficulty:** advanced · **Prerequisites:** `numpy`, `scipy`, `statsmodels`, `pandas`

Pairs trading exploits mean reversion in the spread between two cointegrated assets. The spread $X_t = \log P_t^{(1)} - \beta \log P_t^{(2)}$ is modeled as an Ornstein–Uhlenbeck process $dX_t = \kappa(\mu - X_t)dt + \sigma dW_t$. This note covers OU parameter estimation via MLE, half-life computation, Kalman-filter hedge ratio estimation (time-varying $\beta$), and a complete trading signal generator.

## 1. OU process and MLE estimation

The OU process has exact discrete-time solution (AR(1) form):

$$X_{t+\Delta t} = \mu + \phi(X_t - \mu) + \epsilon_t, \quad \phi = e^{-\kappa\Delta t}$$

with $\epsilon_t \sim N(0, \sigma^2_{\epsilon})$, $\sigma^2_{\epsilon} = \frac{\sigma^2}{2\kappa}(1 - e^{-2\kappa\Delta t})$.

```python
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.stats import norm

def estimate_ou_mle(x, dt=1.0):
    """
    Estimate OU parameters (kappa, mu, sigma) via MLE on discrete observations.
    x: array of spread values at frequency dt
    Returns: dict with kappa, mu, sigma, half_life, log_likelihood
    """
    x = np.asarray(x)
    n = len(x)

    # AR(1) regression: x_t = c + phi*x_{t-1} + eps
    x_lag = x[:-1]
    x_curr = x[1:]

    # OLS for initial values
    X = np.column_stack([np.ones(n-1), x_lag])
    beta_ols = np.linalg.lstsq(X, x_curr, rcond=None)[0]
    c_ols, phi_ols = beta_ols
    mu_ols = c_ols / (1 - phi_ols)

    # Residual variance
    resid = x_curr - (c_ols + phi_ols * x_lag)
    sigma_eps_ols = np.sqrt(np.mean(resid**2))

    # Map to OU parameters
    phi_init = np.clip(phi_ols, 0.001, 0.999)
    kappa_init = -np.log(phi_init) / dt
    sigma_init = sigma_eps_ols * np.sqrt(2*kappa_init / (1 - phi_init**2))

    def neg_log_likelihood(params):
        kappa, mu, sigma = params
        if kappa <= 0 or sigma <= 0:
            return 1e10

        phi = np.exp(-kappa * dt)
        var_eps = (sigma**2 / (2*kappa)) * (1 - phi**2)
        if var_eps <= 0:
            return 1e10

        c = mu * (1 - phi)
        mu_cond = c + phi * x_lag
        ll = -0.5 * np.sum(np.log(2*np.pi*var_eps) + (x_curr - mu_cond)**2 / var_eps)
        return -ll

    # Optimize
    x0 = [kappa_init, mu_ols, sigma_init]
    bounds = [(1e-6, 10), (x.min()-1, x.max()+1), (1e-6, 10)]
    res = minimize(neg_log_likelihood, x0, method="L-BFGS-B", bounds=bounds)

    kappa, mu, sigma = res.x
    phi = np.exp(-kappa * dt)
    half_life = np.log(2) / kappa if kappa > 0 else np.inf

    return {
        "kappa": kappa,
        "mu": mu,
        "sigma": sigma,
        "phi": phi,
        "half_life": half_life,
        "log_likelihood": -res.fun,
        "converged": res.success,
    }

# Example: simulate OU and estimate
np.random.seed(42)
n = 500
dt = 1/252  # daily
kappa_true, mu_true, sigma_true = 5.0, 0.0, 0.3

# Exact OU simulation
x = np.zeros(n)
x[0] = mu_true
for t in range(1, n):
    phi = np.exp(-kappa_true * dt)
    var_eps = (sigma_true**2 / (2*kappa_true)) * (1 - phi**2)
    x[t] = mu_true + phi*(x[t-1] - mu_true) + np.sqrt(var_eps)*np.random.randn()

est = estimate_ou_mle(x, dt=dt)
print("OU MLE Estimates:")
print(f"  kappa: {est['kappa']:.3f} (true: {kappa_true})")
print(f"  mu: {est['mu']:.4f} (true: {mu_true})")
print(f"  sigma: {est['sigma']:.3f} (true: {sigma_true})")
print(f"  half-life: {est['half_life']:.1f} days")
print(f"  log-likelihood: {est['log_likelihood']:.2f}")
```

## 2. Kalman filter for time-varying hedge ratio

The hedge ratio $\beta_t$ may drift over time. A Kalman filter estimates it dynamically:

$$\beta_t = \beta_{t-1} + \eta_t, \quad \eta_t \sim N(0, Q)$$
$$y_t = \alpha + \beta_t x_t + \epsilon_t, \quad \epsilon_t \sim N(0, R)$$

where $y_t = \log P_t^{(1)}$, $x_t = \log P_t^{(2)}$.

```python
from pykalman import KalmanFilter

def kalman_hedge_ratio(y, x, Q=1e-5, R=1e-2):
    """
    Estimate time-varying hedge ratio via Kalman filter.
    y: log price of asset 1
    x: log price of asset 2
    Returns: beta_t series, alpha_t series
    """
    # State: [alpha_t, beta_t]
    # Transition: identity (random walk)
    # Observation: y_t = alpha_t + beta_t * x_t + noise

    kf = KalmanFilter(
        transition_matrices=np.eye(2),
        observation_matrices=np.array([[[1.0, 0.0]]]),  # placeholder
        transition_covariance=np.diag([Q, Q]),
        observation_covariance=np.array([[R]]),
        initial_state_mean=np.array([0.0, 1.0]),
        initial_state_covariance=np.eye(2)*1.0,
    )

    # Observation matrix depends on x_t: H_t = [1, x_t]
    # pykalman supports time-varying observation matrices
    n = len(y)
    obs_matrices = np.zeros((n, 1, 2))
    obs_matrices[:, 0, 0] = 1.0
    obs_matrices[:, 0, 1] = x.values

    kf.observation_matrices = obs_matrices

    # Fit
    state_means, state_covs = kf.filter(y.values.reshape(-1, 1))

    alpha_t = state_means[:, 0]
    beta_t = state_means[:, 1]

    return pd.Series(alpha_t, index=y.index), pd.Series(beta_t, index=y.index)

# Example: two correlated assets
np.random.seed(42)
n = 500
dates = pd.date_range("2020-01-01", periods=n, freq="B")

# Asset 2: GBM
logP2 = np.cumsum(np.random.normal(0.0003, 0.01, n)) + np.log(100)
P2 = np.exp(logP2)

# Asset 1: cointegrated with asset 2 + noise
beta_true = 1.2
alpha_true = 0.5
spread_noise = np.cumsum(np.random.normal(0, 0.005, n))  # OU-like noise
logP1 = alpha_true + beta_true * logP2 + spread_noise
P1 = np.exp(logP1)

y = pd.Series(logP1, index=dates)
x = pd.Series(logP2, index=dates)

alpha_hat, beta_hat = kalman_hedge_ratio(y, x, Q=1e-6, R=1e-3)

print("\nKalman Hedge Ratio Estimates:")
print(f"  beta_t mean: {beta_hat.mean():.3f} (true: {beta_true})")
print(f"  beta_t std: {beta_hat.std():.3f}")
print(f"  alpha_t mean: {alpha_hat.mean():.3f} (true: {alpha_true})")
print(f"  Last beta: {beta_hat.iloc[-1]:.3f}")

# Plot beta_t
import matplotlib.pyplot as plt
plt.figure(figsize=(12,4))
plt.plot(beta_hat.index, beta_hat.values, label="Kalman beta_t")
plt.axhline(beta_true, color='r', linestyle='--', label=f'True beta={beta_true}')
plt.legend(); plt.title("Time-Varying Hedge Ratio"); plt.show()
```

## 3. Pairs trading strategy

```python
def pairs_trading_signals(logP1, logP2, beta, alpha=0.0, lookback=60,
                          entry_z=2.0, exit_z=0.5):
    """
    Generate trading signals based on z-score of spread.
    Returns: position series (-1, 0, 1)
    """
    spread = logP1 - beta * logP2 - alpha
    spread_ma = spread.rolling(lookback).mean()
    spread_std = spread.rolling(lookback).std()
    z_score = (spread - spread_ma) / spread_std

    position = pd.Series(0, index=spread.index)
    in_position = False

    for i in range(lookback, len(z_score)):
        z = z_score.iloc[i]
        if not in_position:
            if z > entry_z:
                position.iloc[i] = -1  # short spread (short P1, long P2)
                in_position = True
            elif z < -entry_z:
                position.iloc[i] = 1   # long spread
                in_position = True
        else:
            if abs(z) < exit_z:
                position.iloc[i] = 0
                in_position = False
            elif z > entry_z and position.iloc[i-1] == 1:
                position.iloc[i] = -1  # flip
            elif z < -entry_z and position.iloc[i-1] == -1:
                position.iloc[i] = 1

    return position, z_score

# Example: use static beta for simplicity
beta_static = np.polyfit(x.values, y.values, 1)[0]
alpha_static = y.mean() - beta_static * x.mean()

pos, z = pairs_trading_signals(y, x, beta_static, alpha_static,
                                lookback=60, entry_z=2.0, exit_z=0.5)

print("\nPairs Trading Signals:")
print(f"  Positions: {pos.value_counts().to_dict()}")
print(f"  Z-score range: [{z.min():.2f}, {z.max():.2f}]")
print(f"  Current z-score: {z.iloc[-1]:.2f}")
print(f"  Current position: {pos.iloc[-1]}")

# P&L simulation (simplified)
spread_ret = pos.shift(1).fillna(0) * (y.diff() - beta_static * x.diff())
cum_pnl = spread_ret.cumsum()
print(f"\nCumulative P&L (log points): {cum_pnl.iloc[-1]:.4f}")
```

## 4. Cointegration testing

```python
from statsmodels.tsa.stattools import coint, adfuller

# Engle-Granger test
coint_result = coint(y, x)
print(f"\nEngle-Granger cointegration test:")
print(f"  statistic: {coint_result[0]:.4f}")
print(f"  p-value: {coint_result[1]:.4f}")
print(f"  Cointegrated: {coint_result[1] < 0.05}")

# ADF test on spread (should be stationary if cointegrated)
spread = y - beta_static * x - alpha_static
adf_result = adfuller(spread.dropna())
print(f"\nADF test on spread:")
print(f"  statistic: {adf_result[0]:.4f}")
print(f"  p-value: {adf_result[1]:.4f}")
print(f"  Stationary: {adf_result[1] < 0.05}")
```

## 5. References

- Gatev, E., Goetzmann, W. N. & Rouwenhorst, K. G. (2006). *Pairs Trading: Performance of a Relative-Value Arbitrage Rule.* RFS 19(3).
- Vidyamurthy, G. (2004). *Pairs Trading: Quantitative Methods and Analysis*, Ch. 3–4.
- Engle, R. F. & Granger, C. W. J. (1987). *Co-integration and Error Correction.* Econometrica 55(2).
- Kalman, R. E. (1960). *A New Approach to Linear Filtering and Prediction Problems.*
