---
title: "Regime Detection: Hamilton Filter and Hidden Markov Models"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/39_IMPLEMENTATION_CODE/11_REGIME_DETECTION_HMM.md
document_type: document
last_reviewed: 2026-11-30
division: "39_IMPLEMENTATION_CODE · **Difficulty:** advanced · **Prerequisites:** `numpy`, `scipy`, `statsmodels`, `hmmlearn`"
---
# Regime Detection: Hamilton Filter and Hidden Markov Models

**Division:** 39_IMPLEMENTATION_CODE · **Difficulty:** advanced · **Prerequisites:** `numpy`, `scipy`, `statsmodels`, `hmmlearn`

Financial markets exhibit regime switching — bull/bear markets, high/low volatility states. This note implements two approaches: the **Hamilton filter** (Markov-switching autoregression, MSAR) for regime-dependent returns, and a **Gaussian HMM** for volatility regime detection, plus regime-conditional backtesting.

## 1. Hamilton filter for Markov-switching models

The Hamilton (1989) filter computes filtered probabilities of being in regime $s_t$ given data up to $t$:

$$\xi_{t|t-1} = P' \xi_{t-1|t-1}, \quad \xi_{t|t} = \frac{\xi_{t|t-1} \odot f(y_t | s_t)}{\mathbf{1}'(\xi_{t|t-1} \odot f(y_t | s_t))}$$

where $P$ is the transition matrix, $f(y_t|s_t)$ the regime-conditional density.

```python
import numpy as np
import pandas as pd
from scipy.stats import norm

def hamilton_filter(y, P, mu, sigma2, pi0=None):
    """
    Hamilton filter for 2-regime Markov-switching model.
    y: observations (returns)
    P: 2x2 transition matrix [[p11, p12], [p21, p22]]
    mu: regime means [mu1, mu2]
    sigma2: regime variances [var1, var2]
    pi0: initial probabilities [pi1, pi2] (default: stationary)
    Returns: filtered probs, smoothed probs, log-likelihood
    """
    n = len(y)
    K = 2  # 2 regimes

    # Initial probabilities (stationary distribution)
    if pi0 is None:
        # Solve pi = pi P
        # pi1 = p21 / (p12 + p21), pi2 = p12 / (p12 + p21)
        p12, p21 = P[0,1], P[1,0]
        pi0 = np.array([p21/(p12+p21), p12/(p12+p21)])

    # Storage
    xi_filtered = np.zeros((n, K))
    xi_predicted = np.zeros((n, K))
    loglik = 0.0

    # Initialize
    xi_prev = pi0.copy()

    for t in range(n):
        # Predict: xi_{t|t-1} = P' xi_{t-1|t-1}
        xi_pred = P.T @ xi_prev
        xi_predicted[t] = xi_pred

        # Emission densities: f(y_t | s_t=k) ~ N(mu_k, sigma2_k)
        f = np.array([
            norm.pdf(y[t], loc=mu[0], scale=np.sqrt(sigma2[0])),
            norm.pdf(y[t], loc=mu[1], scale=np.sqrt(sigma2[1])),
        ])

        # Update: xi_{t|t} ∝ xi_{t|t-1} * f(y_t|s_t)
        xi_joint = xi_pred * f
        denom = xi_joint.sum()
        if denom < 1e-300:
            xi_filt = xi_pred / xi_pred.sum()
        else:
            xi_filt = xi_joint / denom
        xi_filtered[t] = xi_filt

        # Log-likelihood contribution
        loglik += np.log(denom + 1e-300)

        xi_prev = xi_filt

    # Smoothed probabilities (backward pass)
    xi_smoothed = np.zeros((n, K))
    xi_smoothed[-1] = xi_filtered[-1]

    for t in range(n-2, -1, -1):
        # xi_{t|T} = xi_{t|t} * P * (xi_{t+1|T} / xi_{t+1|t})
        ratio = xi_smoothed[t+1] / np.maximum(xi_predicted[t+1], 1e-300)
        xi_smoothed[t] = xi_filtered[t] * (P @ ratio)
        xi_smoothed[t] /= xi_smoothed[t].sum()

    return xi_filtered, xi_smoothed, loglik

# Example: simulate 2-regime returns and filter
np.random.seed(42)
n = 1000

# True parameters
P_true = np.array([[0.95, 0.05], [0.10, 0.90]])  # persistent regimes
mu_true = np.array([0.001, -0.002])  # bull/bear means
sigma2_true = np.array([0.0001, 0.0004])  # low/high vol

# Simulate regimes and returns
regimes = np.zeros(n, dtype=int)
regimes[0] = 0
y = np.zeros(n)
for t in range(1, n):
    regimes[t] = np.random.choice(2, p=P_true[regimes[t-1]])
    y[t] = np.random.normal(mu_true[regimes[t]], np.sqrt(sigma2_true[regimes[t]]))

# Estimate parameters via simple method (in practice: EM algorithm)
# For demo, use true parameters
xi_filt, xi_smooth, ll = hamilton_filter(y, P_true, mu_true, sigma2_true)

print("Hamilton Filter Results:")
print(f"  Log-likelihood: {ll:.2f}")
print(f"  Mean P(regime 1 | data): {xi_smooth[:,0].mean():.3f}")
print(f"  True regime 1 freq: {(regimes==0).mean():.3f}")

# Plot filtered probabilities
import matplotlib.pyplot as plt
plt.figure(figsize=(14,4))
plt.plot(xi_smooth[:,0], label="P(Bull | data)", alpha=0.8)
plt.plot(regimes == 0, label="True bull", alpha=0.3, color='r')
plt.legend(); plt.title("Regime Probabilities"); plt.show()
```

## 2. Gaussian HMM for volatility regimes

```python
from hmmlearn.hmm import GaussianHMM

def fit_hmm_volatility(returns, n_states=2, covariance_type="diag"):
    """
    Fit Gaussian HMM to returns for regime detection.
    Returns: fitted model, predicted states, probabilities
    """
    # Use absolute returns or squared returns as features for volatility regimes
    # Or use returns directly for mean/vol regimes
    X = returns.values.reshape(-1, 1)

    model = GaussianHMM(
        n_components=n_states,
        covariance_type=covariance_type,
        n_iter=100,
        random_state=42,
        tol=1e-4,
    )
    model.fit(X)

    # Predict states and probabilities
    states = model.predict(X)
    probs = model.predict_proba(X)

    return model, states, probs

# Example: fit HMM on SPY returns
import yfinance as yf
df = yf.download("SPY", start="2015-01-01", end="2024-12-31", progress=False)
spy_returns = 100 * np.log(df["Close"] / df["Close"].shift(1)).dropna()

model, states, probs = fit_hmm_volatility(spy_returns, n_states=3)

print("\nHMM Results (3 states):")
for i in range(3):
    mean = model.means_[i,0]
    var = model.covars_[i,0,0] if model.covariance_type == "diag" else model.covars_[i][0,0]
    freq = (states == i).mean()
    print(f"  State {i}: mean={mean:.4f}%, var={var:.6f}, freq={freq:.1%}")

# Transition matrix
print("\nTransition matrix:")
print(model.transmat_.round(3))

# Plot state probabilities
plt.figure(figsize=(14,4))
for i in range(3):
    plt.plot(probs[:,i], label=f"P(State {i})", alpha=0.7)
plt.legend(); plt.title("HMM State Probabilities"); plt.show()
```

## 3. Regime-conditional strategy

```python
def regime_conditional_strategy(returns, probs, high_vol_state, threshold=0.7):
    """
    Adjust position based on regime probability.
    probs: P(high vol state | data)
    Returns: position series
    """
    position = pd.Series(1.0, index=returns.index)  # default long

    # Reduce exposure in high-vol regimes
    high_vol_prob = probs[:, high_vol_state]
    position[high_vol_prob > threshold] = 0.5  # half position
    position[high_vol_prob > 0.9] = 0.0         # exit

    return position

# Example: use HMM probabilities
high_vol_state = np.argmax([model.covars_[i][0,0] for i in range(3)])
pos = regime_conditional_strategy(spy_returns, probs, high_vol_state)

# Backtest
strat_returns = pos.shift(1).fillna(1) * spy_returns / 100
cum_ret = (1 + strat_returns).cumprod()
buy_hold = (1 + spy_returns/100).cumprod()

print("\nRegime-conditional vs Buy-and-Hold:")
print(f"  Strategy final: {cum_ret.iloc[-1]:.2f}x")
print(f"  Buy&Hold final: {buy_hold.iloc[-1]:.2f}x")
print(f"  Strategy vol: {strat_returns.std()*np.sqrt(252)*100:.2f}%")
print(f"  B&H vol: {spy_returns.std()*np.sqrt(252):.2f}%")
```

## 4. EM algorithm for parameter estimation

```python
def em_hamilton(y, n_regimes=2, n_iter=100, tol=1e-6):
    """
    EM algorithm for Markov-switching model.
    Simplified for 2 regimes with Gaussian emissions.
    """
    n = len(y)
    K = n_regimes

    # Initialize parameters
    P = np.full((K, K), 0.1/(K-1))
    np.fill_diagonal(P, 0.9)
    mu = np.quantile(y, [0.25, 0.75])[:K]
    sigma2 = np.var(y) * np.ones(K)
    pi0 = np.ones(K) / K

    prev_ll = -np.inf

    for iteration in range(n_iter):
        # E-step: compute filtered and smoothed probs
        xi_filt, xi_smooth, ll = hamilton_filter(y, P, mu, sigma2, pi0)

        # M-step: update parameters
        # Transition matrix
        for i in range(K):
            for j in range(K):
                num = np.sum(xi_smooth[:-1, i] * xi_smooth[1:, j])
                den = np.sum(xi_smooth[:-1, i])
                P[i,j] = num / den if den > 0 else 1/K

        # Regime parameters
        for k in range(K):
            w = xi_smooth[:, k]
            w_sum = w.sum()
            if w_sum > 0:
                mu[k] = np.sum(w * y) / w_sum
                sigma2[k] = np.sum(w * (y - mu[k])**2) / w_sum

        # Check convergence
        if abs(ll - prev_ll) < tol:
            break
        prev_ll = ll

    return P, mu, sigma2, pi0, ll, iteration

# Estimate on simulated data
P_est, mu_est, sigma2_est, pi0_est, ll_est, n_iter = em_hamilton(y, n_regimes=2)
print("\nEM Estimates:")
print(f"  Transition matrix:\n{P_est.round(3)}")
print(f"  Regime means: {mu_est.round(5)}")
print(f"  Regime variances: {sigma2_est.round(6)}")
print(f"  Log-likelihood: {ll_est:.2f}  (converged in {n_iter} iters)")
```

## 5. References

- Hamilton, J. D. (1989). *A New Approach to the Economic Analysis of Nonstationary Time Series and the Business Cycle.* Econometrica 57(2).
- Kim, C.-J. & Nelson, C. R. (1999). *State-Space Models with Regime Switching*, Ch. 4.
- Rabiner, L. R. (1989). *A Tutorial on Hidden Markov Models.* Proc. IEEE 77(2).
- `hmmlearn` documentation: https://hmmlearn.readthedocs.io
- Ang, A. & Bekaert, G. (2002). *International Asset Allocation with Regime Shifts.* RFS 15(4).
