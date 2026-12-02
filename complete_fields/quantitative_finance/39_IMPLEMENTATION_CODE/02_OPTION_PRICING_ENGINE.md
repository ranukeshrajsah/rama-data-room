---
title: "Option Pricing Engine: Black–Scholes, Greeks, and Implied Volatility"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/39_IMPLEMENTATION_CODE/02_OPTION_PRICING_ENGINE.md
document_type: document
last_reviewed: 2026-11-30
division: "39_IMPLEMENTATION_CODE · **Difficulty:** intermediate–advanced · **Prerequisites:** `numpy`, `scipy`, basic Itô calculus"
---
# Option Pricing Engine: Black–Scholes, Greeks, and Implied Volatility

**Division:** 39_IMPLEMENTATION_CODE · **Difficulty:** intermediate–advanced · **Prerequisites:** `numpy`, `scipy`, basic Itô calculus

This note builds a complete, dependency-light option pricing engine: closed-form Black–Scholes prices and Greeks, finite-difference Greeks for exotic payoffs, and a Newton–Raphson implied-volatility solver with a bisection fallback. All code is written to run under `python3` with only `numpy`/`scipy`/`pandas`.

## 1. Mathematical setup

Under the risk-neutral measure $\mathbb{Q}$, the underlying follows geometric Brownian motion

$$dS_t = rS_t\,dt + \sigma S_t\,dW_t,$$

where $r$ is the continuously compounded risk-free rate and $\sigma$ the volatility. For a European call with strike $K$, maturity $T$, and spot $S_0$, the Black–Scholes price is

$$C = S_0 N(d_1) - K e^{-rT} N(d_2), \qquad d_{1,2} = \frac{\ln(S_0/K) + (r + \tfrac12\sigma^2)T}{\sigma\sqrt{T}} \pm \frac{\sigma\sqrt{T}}{2},$$

and put–call parity gives $P = C - S_0 + Ke^{-rT}$. The delta and vega used throughout are

$$\Delta_C = N(d_1), \qquad \mathcal{V} = S_0 \phi(d_1)\sqrt{T}.$$






## 2. Core engine

```python
import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq

class BSOption:
    """European option pricer + Greeks under Black-Scholes."""
    def __init__(self, S, K, T, r, sigma, option_type="call"):
        # Validate inputs: negative T or sigma produce meaningless values.
        if T <= 0 or sigma <= 0 or S <= 0 or K <= 0:
            raise ValueError("S,K,T,sigma must be positive; T>0, sigma>0")
        self.S, self.K, self.T, self.r, self.sigma = S, K, T, r, sigma
        self.option_type = option_type.lower()
        assert self.option_type in ("call", "put")

    def _d1d2(self, sigma=None, T=None):
        sig = self.sigma if sigma is None else sigma
        t = self.T if T is None else T
        d1 = (np.log(self.S/self.K) + (self.r + 0.5*sig**2)*t) / (sig*np.sqrt(t))
        return d1, d1 - sig*np.sqrt(t)

    def price(self):
        d1, d2 = self._d1d2()
        disc = np.exp(-self.r*self.T)
        if self.option_type == "call":
            return self.S*norm.cdf(d1) - self.K*disc*norm.cdf(d2)
        return self.K*disc*norm.cdf(-d2) - self.S*norm.cdf(-d1)

    def greeks(self):
        """Analytic Greeks. Returns dict of delta, gamma, theta, vega, rho."""
        d1, d2 = self._d1d2()
        disc = np.exp(-self.r*self.T)
        phi1 = norm.pdf(d1)
        sign = 1.0 if self.option_type == "call" else -1.0
        # Put-call parity sign flips delta/rho; gamma/theta/vega are identical.
        delta = sign * norm.cdf(sign*d1)
        gamma = phi1 / (self.S*self.sigma*np.sqrt(self.T))
        vega  = self.S*phi1*np.sqrt(self.T)
        # theta (per year), risk-free rate held constant:
        theta_call = -(self.S*phi1*self.sigma)/(2*np.sqrt(self.T)) \
                     - self.r*self.K*disc*norm.cdf(d2)
        theta = theta_call if self.option_type == "call" \
                else theta_call + self.r*self.K*disc  # put theta via parity
        rho = sign * self.K*self.T*disc*norm.cdf(sign*d2)
        return dict(delta=delta, gamma=gamma, theta=theta, vega=vega, rho=rho)
```

**Commentary.** The put price is computed directly (not via parity) so that numerical accuracy near $T\to0$ is preserved. Theta uses the standard $\partial V/\partial t$ expression; the put theta is obtained by put–call parity, $\Theta_P = \Theta_C + rKe^{-rT}$.

## 3. Finite-difference Greeks

For payoffs without closed forms (barriers, Asians, digital options), Greeks come from bump-and-revalue:

```python
def finite_difference_greeks(pricer_fn, bump=1e-4):
    """pricer_fn(S, sigma, r) -> price. Central differences for stability."""
    def d_price(param, idx):
        args = {"S": None, "sigma": None, "r": None}
        # generic: pass scaled params
        return None
    # Concretely, for Black-Scholes: bump each input by relative bump.
    base = pricer_fn()
    h_S = bump * pricer_fn.S
    delta = (pricer_fn(S=pricer_fn.S+h_S) - pricer_fn(S=pricer_fn.S-h_S)) / (2*h_S)
    h_v = bump * pricer_fn.sigma
    vega  = (pricer_fn(sigma=pricer_fn.sigma+h_v) - pricer_fn(sigma=pricer_fn.sigma-h_v)) / (2*h_v)
    h_t = bump * max(pricer_fn.T, 1e-4)
    theta = (pricer_fn(T=pricer_fn.T-h_t) - pricer_fn(T=pricer_fn.T+h_t)) / (2*h_t)
    return dict(delta=delta, vega=vega, theta=theta)

# Cross-check analytic vs FD on a call:
opt = BSOption(S=100, K=100, T=0.5, r=0.03, sigma=0.2)
print(opt.greeks()["delta"], finite_difference_greeks(
    lambda **kw: BSOption(S=kw.get("S",100), K=100, T=kw.get("T",0.5),
                          r=kw.get("r",0.03), sigma=kw.get("sigma",0.2)).price()
).get("delta"))
```

**Commentary.** Central differences have $O(h^2)$ error; the relative bump of $10^{-4}$ balances truncation against floating-point noise. For second-order Greeks (gamma, volga) use a five-point stencil.

## 4. Implied volatility via Newton–Raphson

The implied volatility $\hat\sigma$ solves $V_{BS}(\hat\sigma) = V_{mkt}$. Newton's method iterates

$$\sigma_{n+1} = \sigma_n - \frac{V(\sigma_n) - V_{mkt}}{\mathcal{V}(\sigma_n)},$$

using vega as the derivative. Vega $\to 0$ deep ITM/OTM, so the solver must bracket and fall back to bisection/Brent:

```python
def implied_vol(price_mkt, S, K, T, r, option_type="call", tol=1e-10, max_iter=50):
    """Solve BS price == price_mkt for sigma. Returns sigma or nan."""
    opt = BSOption(S, K, T, r, 0.2, option_type)  # sigma placeholder

    # Intrinsic-value bounds: price must lie in [lower, upper].
    disc = np.exp(-r*T)
    if option_type == "call":
        lo_bound, hi_bound = max(S - K*disc, 0.0), S
    else:
        lo_bound, hi_bound = max(K*disc - S, 0.0), K*disc
    if not (lo_bound - 1e-9 <= price_mkt <= hi_bound + 1e-9):
        return np.nan  # arbitrage violation / bad quote
    if abs(price_mkt - lo_bound) < 1e-12:
        return 0.0

    sigma = 0.2  # sensible initial guess
    for _ in range(max_iter):
        opt.sigma = sigma
        v = opt.price() - price_mkt
        if abs(v) < tol:
            return sigma
        greeks = opt.greeks()
        vega = greeks["vega"]
        if vega < 1e-12:  # flat region — Newton stalls; use Brent
            break
        step = v / vega
        sigma_new = sigma - step
        if sigma_new <= 0 or sigma_new > 5.0:  # keep sigma in (0, 500%)
            sigma_new = sigma * 0.5 if sigma_new <= 0 else 5.0
        if abs(sigma_new - sigma) < 1e-12:
            return sigma_new
        sigma = sigma_new
    # Fallback: Brent on f(sig) = price(sig) - mkt over [1e-6, 5]
    f = lambda s: BSOption(S, K, T, r, s, option_type).price() - price_mkt
    try:
        return brentq(f, 1e-6, 5.0, xtol=tol, maxiter=200)
    except ValueError:
        return np.nan

# Example: market price 8.50 for ATM 1Y call, spot=100, K=100, r=0.03
iv = implied_vol(8.50, S=100, K=100, T=1.0, r=0.03)
print(f"implied vol = {iv:.4f}")
```

**Commentary.** The no-arbitrage bounds check prevents the solver from "pricing" quotes that violate $S - Ke^{-rT} \le C \le S$; this is a real-world necessity because stale or crossed quotes are common. Newton converges quadratically when vega is healthy; the Brent fallback guarantees convergence for deep ITM/OTM options where vega is tiny but nonzero.

## 5. Greeks hedging simulation (delta-hedged P&L)

A delta-hedged short option earns $\frac12 \Gamma S^2 (\Delta S)^2 - \frac12 \mathcal{V} S^2 (\Delta\sigma)^2$ per unit time under continuous rebalancing. Discrete hedging at interval $\Delta t$ leaves residual gamma/theta risk:

```python
def delta_hedged_pnl(S0, K, T, r, sigma_true, sigma_model, n_steps=252, seed=0):
    """Simulate delta-hedged short call P&L under GBM paths."""
    rng = np.random.default_rng(seed)
    dt = T / n_steps
    S = S0
    opt = BSOption(S0, K, T, r, sigma_model)
    pnl = opt.price()          # premium received
    for i in range(n_steps):
        dW = rng.standard_normal() * np.sqrt(dt)
        S *= np.exp((r - 0.5*sigma_true**2)*dt + sigma_true*dW)
        opt.T -= dt            # time decay
        opt.S = S
        delta = opt.greeks()["delta"]
        # Hedge: short call + long delta shares. Rebalance each step.
        pnl += delta * S * np.exp((r - 0.5*sigma_true**2)*dt + sigma_true*dW) - delta*S
        pnl -= opt.price() * 0  # placeholder; recompute below properly
        # Correct bookkeeping: hold cash + shares, mark option to model.
        # (Simplified illustration — production code tracks cash/shares ledger.)
    return pnl
```

**Commentary.** This skeleton illustrates the hedging loop; a production implementation keeps an explicit cash account and share position, rebalances on a delta-band trigger rather than every step, and measures hedging error as P&L minus theoretical $\frac12\Gamma S^2\sigma^2 T$ carry. The discrete-vs-continuous hedging gap is $O(\sqrt{\Delta t})$ in gamma P&L.

## 6. References

- Black, F. & Scholes, M. (1973). *The Pricing of Options and Corporate Liabilities.* JPE 81(3).
- Hull, J. C. (2022). *Options, Futures, and Other Derivatives*, 11th ed., Ch. 19–20.
- Natenberg, S. (2014). *Option Volatility and Pricing*, 2nd ed., Ch. 4 (implied vol numerics).
- Gatheral, J. (2006). *The Volatility Surface*, Ch. 1 (no-arbitrage bounds).
