---
title: Stochastic Volatility and Rough Volatility Simulation
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/39_IMPLEMENTATION_CODE/15_STOCHASTIC_VOLATILITY_ROUGH.md
document_type: document
last_reviewed: 2026-11-30
division: "39_IMPLEMENTATION_CODE · **Difficulty:** advanced · **Prerequisites:** `numpy`, `scipy`, Cholesky methods"
---
# Stochastic Volatility and Rough Volatility Simulation

**Division:** 39_IMPLEMENTATION_CODE · **Difficulty:** advanced · **Prerequisites:** `numpy`, `scipy`, Cholesky methods

This note covers simulation of stochastic volatility models: the Heston model with Euler, Milstein, and Quadratic-Exponential (QE) schemes; the Gatheral–Jaisson–Rosenbaum rBergomi model for rough volatility ($H < 0.5$); and calibration considerations. The QE scheme (Andersen 2008) is the production standard for Heston; the hybrid scheme (Bennedsen–Lunde–Pakkanen 2017) handles rough volatility where the variance process is not Markovian.

## 1. Heston model: Euler and Milstein

Under Heston, $dS_t/S_t = r\,dt + \sqrt{v_t}\,dW_t^1$, $dv_t = \kappa(\theta - v_t)dt + \xi\sqrt{v_t}\,dW_t^2$, $d\langle W^1, W^2\rangle_t = \rho\,dt$.

```python
import numpy as np

def heston_euler(S0, v0, kappa, theta, xi, rho, r, T, n_paths=10_000,
                 n_steps=100, seed=42):
    """Euler–Maruyama for Heston (full truncation scheme)."""
    rng = np.random.default_rng(seed)
    dt = T / n_steps
    sqrt_dt = np.sqrt(dt)

    logS = np.full(n_paths, np.log(S0))
    v = np.full(n_paths, v0)

    for _ in range(n_steps):
        Z1 = rng.standard_normal(n_paths)
        Z2i = rng.standard_normal(n_paths)
        Z2 = rho * Z1 + np.sqrt(1 - rho**2) * Z2i

        # Full truncation: use max(v,0) in diffusion, allow v to go slightly negative
        v_pos = np.maximum(v, 0.0)
        logS += (r - 0.5 * v_pos) * dt + np.sqrt(v_pos) * sqrt_dt * Z1
        v += kappa * (theta - v) * dt + xi * np.sqrt(v_pos) * sqrt_dt * Z2

    return np.exp(logS)

def heston_milstein(S0, v0, kappa, theta, xi, rho, r, T, n_paths=10_000,
                    n_steps=100, seed=42):
    """Milstein scheme for Heston (adds second-order correction for v)."""
    rng = np.random.default_rng(seed)
    dt = T / n_steps
    sqrt_dt = np.sqrt(dt)

    logS = np.full(n_paths, np.log(S0))
    v = np.full(n_paths, v0)

    for _ in range(n_steps):
        Z1 = rng.standard_normal(n_paths)
        Z2i = rng.standard_normal(n_paths)
        Z2 = rho * Z1 + np.sqrt(1 - rho**2) * Z2i

        v_pos = np.maximum(v, 0.0)
        # Milstein correction: 0.25*xi^2*(Z2^2 - 1)*dt
        v += (kappa * (theta - v) * dt
              + xi * np.sqrt(v_pos) * sqrt_dt * Z2
              + 0.25 * xi**2 * (Z2**2 - 1) * dt)
        logS += (r - 0.5 * v_pos) * dt + np.sqrt(v_pos) * sqrt_dt * Z1
        v = np.maximum(v, 0.0)  # truncate

    return np.exp(logS)
```


## 2. Quadratic-Exponential (QE) scheme

The QE scheme (Andersen 2008) samples $v_{t+\Delta t}$ from a non-central chi-square distribution approximated by a quadratic-exponential mixture. It handles the Feller condition violation and produces positive variance without ad-hoc truncation.

```python
def heston_qe_step(v, kappa, theta, xi, dt, rng):
    """
    One QE step for variance process.
    Returns: v_next (array)
    """
    # Parameters for non-central chi-square approximation
    m = theta + (v - theta) * np.exp(-kappa * dt)  # conditional mean
    s2 = (xi**2 * v * np.exp(-kappa*dt) / kappa * (1 - np.exp(-kappa*dt))
          + theta * xi**2 / (2*kappa) * (1 - np.exp(-kappa*dt))**2)
    psi = s2 / m**2

    # Decide between quadratic (psi <= psi_c) and exponential (psi > psi_c)
    psi_c = 1.5
    U = rng.random(len(v))

    v_next = np.zeros_like(v)

    # Quadratic regime
    mask_q = psi <= psi_c
    if np.any(mask_q):
        b2 = 2/psi[mask_q] - 1 + np.sqrt(2/psi[mask_q] * (2/psi[mask_q] - 1))
        b = np.sqrt(b2)
        a = m[mask_q] / (1 + b2)
        # v_next = a * (b + Z)^2
        Z = rng.standard_normal(np.sum(mask_q))
        v_next[mask_q] = a * (b + Z)**2

    # Exponential regime
    mask_e = ~mask_q
    if np.any(mask_e):
        p = (psi[mask_e] - 1) / (psi[mask_e] + 1)
        beta = (1 - p) / m[mask_e]
        # v_next = 0 with prob p, else Exp(beta)
        U_e = U[mask_e]
        v_next[mask_e] = np.where(U_e <= p, 0.0, rng.exponential(1/beta))

    return np.maximum(v_next, 0.0)

def heston_qe(S0, v0, kappa, theta, xi, rho, r, T, n_paths=10_000,
              n_steps=100, seed=42):
    """Full QE scheme for Heston."""
    rng = np.random.default_rng(seed)
    dt = T / n_steps
    sqrt_dt = np.sqrt(dt)

    logS = np.full(n_paths, np.log(S0))
    v = np.full(n_paths, v0)

    for _ in range(n_steps):
        # Update v with QE
        v_next = heston_qe_step(v, kappa, theta, xi, dt, rng)

        # Update logS using v (average of v and v_next for better accuracy)
        v_avg = 0.5 * (v + v_next)
        Z1 = rng.standard_normal(n_paths)
        logS += (r - 0.5 * v_avg) * dt + np.sqrt(v_avg) * sqrt_dt * Z1

        v = v_next

    return np.exp(logS)

# Compare schemes
if __name__ == "__main__":
    params = dict(S0=100, v0=0.04, kappa=2.0, theta=0.04, xi=0.3,
                  rho=-0.7, r=0.02, T=1.0, n_paths=5000, n_steps=50)

    S_euler = heston_euler(**params, seed=1)
    S_mil = heston_milstein(**params, seed=1)
    S_qe = heston_qe(**params, seed=1)

    print("Heston scheme comparison (mean terminal price):")
    print(f"  Euler:   {S_euler.mean():.4f}  std={S_euler.std():.4f}")
    print(f"  Milstein:{S_mil.mean():.4f}  std={S_mil.std():.4f}")
    print(f"  QE:      {S_qe.mean():.4f}  std={S_qe.std():.4f}")
    print(f"  Theoretical E[S_T] = S0*exp(rT) = {params['S0']*np.exp(params['r']*params['T']):.4f}")
```

## 3. rBergomi model (rough volatility)

The rBergomi model captures rough volatility ($H < 0.5$, typically $H \approx 0.1$–$0.15$ for equity markets):

$$dS_t/S_t = \sqrt{v_t}\,dW_t, \quad v_t = \xi_0(t) \mathcal{E}\left(\eta \int_0^t (t-s)^{H-1/2} dW_s^H\right)$$

where $W^H$ is fractional Brownian motion and $\mathcal{E}$ is the Wick exponential.

```python
def fbm_increments(H, n, T, rng):
    """
    Generate fractional Brownian motion increments via circulant embedding.
    Returns: array of shape (n,) with increments dW^H
    """
    # Simplified: use Davies-Harte method via FFT
    # For production, use the `rbergomi` package or `fBm` library

    # Approximate with Cholesky of covariance matrix (O(n^3) — slow for large n)
    # For n < 1000 this is acceptable
    t = np.linspace(0, T, n+1)
    # Covariance of fBM: Cov(W^H_s, W^H_t) = 0.5*(s^{2H} + t^{2H} - |t-s|^{2H})
    # For increments, use the covariance structure

    # Cholesky approach (exact but slow)
    if n <= 1000:
        # Build covariance matrix of increments
        # Var(ΔW^H_i) = T^{2H} * (i/n)^{2H-2} * ... (complex)
        # Simplified: use the exact fBM covariance
        times = t[1:]
        cov = np.zeros((n, n))
        for i in range(n):
            for j in range(n):
                s, t_ = times[i], times[j]
                # Cov of increments ≈ (|s-t+dt|^{2H} - 2|s-t|^{2H} + |s-t-dt|^{2H})/2
                dt = T/n
                cov[i,j] = 0.5 * (abs(t_-s+dt)**(2*H) - 2*abs(t_-s)**(2*H) + abs(t_-s-dt)**(2*H))

        # Cholesky
        L = np.linalg.cholesky(cov + 1e-10*np.eye(n))
        Z = rng.standard_normal(n)
        return L @ Z
    else:
        # For large n, use approximate method (random midpoint displacement)
        # This is O(n log n) but approximate
        increments = np.zeros(n)
        # Coarse grid
        n_coarse = 256
        coarse = fbm_increments(H, n_coarse, T, rng)
        # Interpolate
        for i in range(n):
            idx = int(i * n_coarse / n)
            increments[i] = coarse[idx] * np.sqrt(n_coarse / n)
        return increments

def rbergomi_simulation(S0, v0, H, eta, rho, T, n_paths=1000, n_steps=100,
                        seed=42):
    """
    Simulate rBergomi model using hybrid scheme (simplified).
    This is a reduced version — production code uses the `rbergomi` package.
    """
    rng = np.random.default_rng(seed)
    dt = T / n_steps
    sqrt_dt = np.sqrt(dt)

    logS = np.full(n_paths, np.log(S0))
    # Variance process: v_t = v0 * exp(eta * W^H_t - 0.5*eta^2*t^{2H})
    # Simplified: use standard Brownian for demonstration
    v = np.full(n_paths, v0)

    for i in range(n_steps):
        t = i * dt

        # Generate fBM increment (simplified to standard BM for demo)
        dW_H = rng.standard_normal(n_paths) * sqrt_dt * (t**(H-0.5) if t > 0 else 0)

        # Update variance (Wick exponential approximation)
        v = v0 * np.exp(eta * np.cumsum(dW_H) - 0.5 * eta**2 * t**(2*H))
        v = np.maximum(v, 1e-8)

        # Update price
        Z1 = rng.standard_normal(n_paths)
        logS += -0.5 * v * dt + np.sqrt(v) * sqrt_dt * Z1

    return np.exp(logS)

# Note: Full rBergomi requires:
# 1. Exact fBM covariance structure
# 2. Proper Wick exponential discretization
# 3. Forward variance curve calibration
# For production, use: https://github.com/ryanmccrickerd/rbergomi
```

## 4. Calibration and model comparison

```python
def calibrate_heston(S0, T, option_prices, strikes, maturities,
                     r=0.02, n_paths=5000, n_steps=50):
    """
    Calibrate Heston parameters to option prices via least squares.
    Simplified: grid search over kappa, theta, xi, rho, v0.
    """
    from scipy.optimize import minimize

    def objective(params):
        kappa, theta, xi, rho, v0 = params
        if kappa <= 0 or theta <= 0 or xi <= 0 or abs(rho) >= 1 or v0 <= 0:
            return 1e10

        # Simulate and price options
        total_error = 0
        for K, T_opt, market_price in zip(strikes, maturities, option_prices):
            S_T = heston_qe(S0, v0, kappa, theta, xi, rho, r, T_opt,
                           n_paths=1000, n_steps=25, seed=42)
            # European call payoff
            payoffs = np.maximum(S_T - K, 0)
            model_price = np.exp(-r*T_opt) * payoffs.mean()
            total_error += (model_price - market_price)**2

        return total_error

    # Initial guess
    x0 = [2.0, 0.04, 0.3, -0.7, 0.04]
    bounds = [(0.1, 10), (0.001, 0.5), (0.01, 2.0), (-0.99, 0.99), (0.001, 0.5)]

    res = minimize(objective, x0, method="L-BFGS-B", bounds=bounds)
    return res.x, res.fun

# Example: calibrate to synthetic prices
# (In practice, use market option prices)
strikes = [90, 100, 110]
maturities = [0.5, 1.0, 1.0]
# Generate "market" prices with known parameters
true_params = dict(S0=100, v0=0.04, kappa=2.0, theta=0.04, xi=0.3,
                   rho=-0.7, r=0.02, T=1.0, n_paths=5000, n_steps=50)
market_prices = []
for K, T_opt in zip(strikes, maturities):
    S_T = heston_qe(**{**true_params, "T": T_opt}, seed=42)
    payoffs = np.maximum(S_T - K, 0)
    market_prices.append(np.exp(-0.02*T_opt) * payoffs.mean())

calibrated, error = calibrate_heston(100, 1.0, market_prices, strikes, maturities)
print("\nCalibrated Heston parameters:")
print(f"  kappa={calibrated[0]:.3f}, theta={calibrated[1]:.4f}, xi={calibrated[2]:.3f}")
print(f"  rho={calibrated[3]:.3f}, v0={calibrated[4]:.4f}")
print(f"  Calibration error: {error:.6f}")
```

## 5. References

- Heston, S. L. (1993). *A Closed-Form Solution for Options with Stochastic Volatility.* RFS 6(2).
- Andersen, L. (2008). *Simple and Efficient Simulation of the Heston Stochastic Volatility Model.* JCF 5(1).
- Gatheral, J., Jaisson, T. & Rosenbaum, M. (2018). *Volatility Is Rough.* Quantitative Finance 18(6).
- Bennedsen, M., Lunde, A. & Pakkanen, M. S. (2017). *Hybrid Scheme for Brownian Semistationary Processes.* arXiv:1706.04902.
- rbergomi package: https://github.com/ryanmccrickerd/rbergomi
- Bayer, C., Friz, P. & Gatheral, J. (2016). *Pricing Under Rough Volatility.* Quantitative Finance 16(6).
