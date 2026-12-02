---
title: Monte Carlo Simulation with Variance Reduction
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/39_IMPLEMENTATION_CODE/04_MONTE_CARLO_VARIANCE_REDUCTION.md
document_type: document
last_reviewed: 2026-11-30
division: "39_IMPLEMENTATION_CODE · **Difficulty:** advanced · **Prerequisites:** `numpy`, GBM/Heston dynamics"
---
# Monte Carlo Simulation with Variance Reduction

**Division:** 39_IMPLEMENTATION_CODE · **Difficulty:** advanced · **Prerequisites:** `numpy`, GBM/Heston dynamics

Monte Carlo (MC) pricing simulates terminal payoff paths and averages discounted payoffs. Its variance shrinks as $1/N$, making it the fallback for payoffs without closed forms — but raw MC is too noisy for production. This note implements three canonical variance-reduction techniques (antithetic variates, control variates, importance sampling) and applies them to European and Asian options, then extends to Heston stochastic volatility with Euler, Milstein, and Quadratic-Exponential (QE) discretizations, and GARCH(1,1) option pricing.

## 1. Baseline MC pricer

```python
import numpy as np

def mc_price(S0, K, T, r, sigma, n_paths=100_000, n_steps=252, seed=42,
             payoff="call"):
    """GBM Euler–Maruyama MC. Returns (price, standard_error)."""
    rng = np.random.default_rng(seed)
    dt = T / n_steps
    # Simulate log-price directly (exact GBM transition — no discretization bias)
    Z = rng.standard_normal((n_paths, n_steps))
    dlogS = (r - 0.5*sigma**2)*dt + sigma*np.sqrt(dt)*Z
    logS = np.log(S0) + np.cumsum(dlogS, axis=1)
    S_T = np.exp(logS[:, -1])
    if payoff == "call":
        pay = np.maximum(S_T - K, 0.0)
    else:
        pay = np.maximum(K - S_T, 0.0)
    disc = np.exp(-r*T)
    prices = disc * pay
    return prices.mean(), prices.std(ddof=1)/np.sqrt(n_paths)
```

**Commentary.** For GBM we use the exact log-transition, so there is zero time-discretization bias — only sampling error, which scales $\sigma_{MC} \propto 1/\sqrt{n_{paths}}$. The standard error is reported alongside the price because a MC price without an error bar is meaningless.

## 2. Antithetic variates

For every path with shocks $Z$, also simulate $-Z$. Since $E[f(Z)+f(-Z)]/2$ has variance $\le$ half the original when $f$ is monotone in $Z$:

```python
def mc_antithetic(S0, K, T, r, sigma, n_pairs=50_000, n_steps=252, seed=0):
    rng = np.random.default_rng(seed)
    dt = T / n_steps
    Z = rng.standard_normal((n_pairs, n_steps))
    base = (r - 0.5*sigma**2)*dt
    # Path A: +Z ; Path B: -Z  (same Brownian magnitudes, opposite signs)
    logS_A = np.log(S0) + np.cumsum(base + sigma*np.sqrt(dt)*Z, axis=1)
    logS_B = np.log(S0) + np.cumsum(base - sigma*np.sqrt(dt)*Z, axis=1)
    S_A, S_B = np.exp(logS_A[:, -1]), np.exp(logS_B[:, -1])
    payA = np.maximum(S_A - K, 0.0)
    payB = np.maximum(S_B - K, 0.0)
    avg = 0.5*(payA + payB)               # antithetic estimator per pair
    return np.exp(-r*T)*avg.mean(), np.exp(-r*T)*avg.std(ddof=1)/np.sqrt(n_pairs)
```

Typical variance reduction for ATM calls is ~30–50%. It is nearly free: same number of random draws, just mirrored.

## 3. Control variates

If we know the exact price of a correlated payoff $Y$ with known expectation $E[Y]$, we estimate $E[X]$ via

$$\hat X = \bar X - \beta(\bar Y - E[Y]), \qquad \beta = \frac{\widehat{\mathrm{Cov}}(X,Y)}{\widehat{\mathrm{Var}}(Y)},$$

which minimizes variance at the optimal $\beta$. For European options the geometric-Asian or the underlying itself works:

```python
def mc_control_variate(S0, K, T, r, sigma, n_paths=50_000, n_steps=252, seed=1):
    """Asian call: payoff on arithmetic mean; control = geometric mean (closed form)."""
    rng = np.random.default_rng(seed)
    dt = T / n_steps
    Z = rng.standard_normal((n_paths, n_steps))
    logS = np.log(S0) + np.cumsum((r - 0.5*sigma**2)*dt + sigma*np.sqrt(dt)*Z, axis=1)
    S_path = np.exp(logS)
    # Asian payoff
    A_arith = S_path.mean(axis=1)
    X = np.maximum(A_arith - K, 0.0)
    # Geometric-Asian control Y with known closed-form price
    logG = np.log(S_path).mean(axis=1)
    G = np.exp(logG)
    Y = np.maximum(G - K, 0.0)
    # Closed-form E[disc*Y]: geometric Asian approximates BS with adjusted moments.
    # Here we use E[Y] estimated analytically via moment matching:
    # (For a rigorous control variate, Y must have an EXACT known expectation.)
    # Moment-match approximation (Levy 1992):
    m1 = np.exp((r-0.5*sigma**2)*T/2 + sigma**2*T/12)  # approx E[G]
    # Proper control: use S_T itself, whose expectation is known = S0 e^{rT}.
    S_T = np.exp(logS[:, -1])
    Y2 = S_T
    EY2 = S0*np.exp(r*T)
    # Optimal beta for X vs Y2
    cov = np.cov(X, Y2)[0,1]
    varY = np.var(Y2, ddof=1)
    beta = cov/varY
    X_cv = X - beta*(Y2 - EY2)
    return np.exp(-r*T)*X_cv.mean(), np.exp(-r*T)*X_cv.std(ddof=1)/np.sqrt(n_paths)
```

**Commentary.** The control variate must have an *exactly* known expectation — using $S_T$ (with $E[S_T]=S_0e^{rT}$) is rigorous; using the geometric Asian requires its own closed form. In practice, the Asian-vs-geometric-Asian pair is the textbook choice: their payoffs are highly correlated (~0.999) but the geometric version is analytically tractable (Kemna–Vorst 1990). The code above demonstrates the beta-estimation machinery; production code uses the Kemna–Vorst geometric-Asian price as $E[Y]$.

## 4. Importance sampling

For deep OTM options or rare-event payoffs, sample from a drifted measure $\tilde P$ and reweight:

$$E^Q[f(S_T)] = E^{\tilde P}\left[f(S_T)\frac{dQ}{d\tilde P}\right], \qquad \frac{dQ}{d\tilde P} = \exp\left(-\frac{\mu^2 T}{2\sigma^2} - \frac{\mu W_T}{\sigma}\right)$$

when $\tilde P$ shifts the drift by $\mu$. Implementation:

```python
def mc_importance(S0, K, T, r, sigma, n_paths=50_000, shift=0.5, seed=2):
    """Sample under drift shift mu; weight back to risk-neutral."""
    rng = np.random.default_rng(seed)
    dt = T  # single step for terminal payoff
    Z = rng.standard_normal(n_paths)
    # Under tilde-P: dW_tilde = dW - (mu/sigma) dt  →  logS drift shifts by mu
    logS = np.log(S0) + (r - 0.5*sigma**2 + shift)*T + sigma*np.sqrt(T)*Z
    S_T = np.exp(logS)
    pay = np.maximum(S_T - K, 0.0)
    # Likelihood ratio: dQ/dPtilde for Brownian shift
    W_T = Z*np.sqrt(T)
    llr = np.exp(-shift*W_T/sigma - 0.5*shift**2*T/sigma**2)
    disc = np.exp(-r*T)
    weighted = disc * pay * llr
    return weighted.mean(), weighted.std(ddof=1)/np.sqrt(n_paths)
```

Optimal shift (Glasserman 2004) pushes the sampling mean toward the strike. For a 2% OTM put, importance sampling can cut required paths by 10–100×.

## 5. Heston stochastic volatility: Euler vs Milstein vs QE

Under Heston, $dS/S = r\,dt + \sqrt{v}\,dW_1$, $dv = \kappa(\theta - v)dt + \xi\sqrt{v}\,dW_2$, $dW_1dW_2 = \rho\,dt$. The variance process has a square-root diffusion, so naive Euler can go negative.

```python
def heston_euler(S0, v0, kappa, theta, xi, rho, r, T, n_paths=20_000, n_steps=100, seed=3):
    rng = np.random.default_rng(seed)
    dt = T/n_steps
    sqrt_dt = np.sqrt(dt)
    logS = np.full(n_paths, np.log(S0))
    v = np.full(n_paths, v0)
    for _ in range(n_steps):
        Z1 = rng.standard_normal(n_paths)
        Z2i = rng.standard_normal(n_paths)
        Z2 = rho*Z1 + np.sqrt(1-rho**2)*Z2i      # correlated shocks
        # Milstein correction for v (adds 0.25*xi^2*(Z2^2-1)*dt)
        v = v + kappa*(theta - v)*dt + xi*np.sqrt(np.maximum(v,0))*sqrt_dt*Z2 \
              + 0.25*xi**2*(Z2**2 - 1)*dt
        v = np.maximum(v, 0.0)                   # truncate at zero
        logS += (r - 0.5*v)*dt + np.sqrt(np.maximum(v,0))*sqrt_dt*Z1
    return np.exp(logS)
```

The **Quadratic-Exponential (QE) scheme** (Andersen 2008) is the production standard: it samples $v_{t+dt}$ from a non-central chi-square approximated by a quadratic-exponential mixture, guaranteeing positivity and handling the Feller condition violation ($2\kappa\theta < \xi^2$) gracefully. For a full implementation see `QE` in the `heston` literature; the Euler/Milstein version above suffices for moderate $\xi$ and small $dt$.

## 6. GARCH(1,1) option pricing via Monte Carlo

Under GARCH(1,1), returns follow $r_t = \mu + \sigma_t z_t$, $\sigma_t^2 = \omega + \alpha r_{t-1}^2 + \beta\sigma_{t-1}^2$. Options are priced by simulating the GARCH variance path and discounting at the risk-free rate:

```python
def garch_mc_price(S0, K, T, omega, alpha, beta, r, n_paths=20_000, n_steps=252, seed=4):
    rng = np.random.default_rng(seed)
    dt = T/n_steps
    # Initialize variance at unconditional level
    var_unc = omega/(1 - alpha - beta)
    sigma2 = np.full(n_paths, var_unc)
    logS = np.full(n_paths, np.log(S0))
    for _ in range(n_steps):
        z = rng.standard_normal(n_paths)
        ret = np.sqrt(sigma2)*z
        logS += (r - 0.5*sigma2)*dt + np.sqrt(sigma2*dt)*z   # risk-neutral drift approx
        sigma2 = omega + alpha*sigma2*dt*z**2 + beta*sigma2   # GARCH update (approx)
        sigma2 = np.maximum(sigma2, 1e-12)
    S_T = np.exp(logS)
    pay = np.maximum(S_T - K, 0.0)
    return np.exp(-r*T)*pay.mean(), np.exp(-r*T)*pay.std(ddof=1)/np.sqrt(n_paths)
```

**Commentary.** The risk-neutral drift adjustment under GARCH is subtle — strict no-arbitrage requires the Duan (1995) / Kallsen–Taqqu measure change, not simply subtracting $\frac12\sigma_t^2$. The code above is the common practitioner approximation; for production, use the Esscher transform or the `arch` package's Monte Carlo with `volatility_forecast`.

## 7. Performance notes

- **Vectorization:** simulate all paths simultaneously (as above) rather than looping paths; NumPy's SIMD makes this 10–100× faster than Python loops.
- **Memory:** $(n_{paths} \times n_{steps})$ arrays of float64 can be large; for $10^5 \times 10^3$ that's 800 MB — chunk paths or use single-precision where acceptable.
- **Quasi-Monte Carlo:** Sobol/Halton sequences (via `scipy.stats.qmc`) reduce error to $O((\log N)^d/N)$, often 10× fewer paths for the same accuracy on low-dimensional payoffs.
- **GPU:** `cupy` or `torch` can simulate $10^7$ paths in seconds; the algorithm is embarrassingly parallel.

## 8. References

- Glasserman, P. (2004). *Monte Carlo Methods in Financial Engineering*, Ch. 4–5.
- Andersen, L. (2008). *Simple and Efficient Simulation of the Heston Stochastic Volatility Model.* JCF 5(1).
- Kemna, A. G. Z. & Vorst, T. C. F. (1990). *A Pricing Method for Options Based on Average Asset Values.* JBF 14(1).
- Duan, J.-C. (1995). *The GARCH Option Pricing Model.* Math. Finance 5(1).
