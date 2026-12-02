---
title: Yield Curve Bootstrap and CDS Pricing
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/39_IMPLEMENTATION_CODE/09_YIELD_CURVE_BOOTSTRAP_CDS.md
document_type: document
last_reviewed: 2026-11-30
division: "39_IMPLEMENTATION_CODE · **Difficulty:** advanced · **Prerequisites:** `numpy`, `scipy`, `pandas`"
---
# Yield Curve Bootstrap and CDS Pricing

**Division:** 39_IMPLEMENTATION_CODE · **Difficulty:** advanced · **Prerequisites:** `numpy`, `scipy`, `pandas`

This note implements a complete fixed-income pricing stack: bootstrap a risk-free yield curve from deposit and swap rates, then price credit default swaps (CDS) using the reduced-form intensity model. The bootstrap solves for discount factors that reprice market instruments exactly; CDS pricing uses the standard hazard-rate integral formulation.

## 1. Bootstrapping the risk-free curve

Given market instruments — overnight/term deposits (simple rates) and par swap rates — we solve for the discount factor curve $P(0,T)$ sequentially:

$$P(0,T_i) \text{ such that } \sum_{j=1}^{n} c_j P(0,t_j) + P(0,T_n) = 1$$

for par swaps, where $c_j = s \cdot \tau_j$ (spread times year fraction).

```python
import numpy as np
import pandas as pd
from scipy.optimize import brentq
from scipy.interpolate import CubicSpline

def bootstrap_curve(deposits, swaps, interp_method="cubic"):
    """
    deposits: list of (maturity_years, rate) for simple deposits
    swaps: list of (maturity_years, fixed_rate, fixed_freq_per_year)
    Returns: function P(T) -> discount factor, and zero rates
    """
    # Sort instruments by maturity
    instruments = []
    for mat, rate in deposits:
        instruments.append({"type": "dep", "mat": mat, "rate": rate})
    for mat, rate, freq in swaps:
        instruments.append({"type": "swap", "mat": mat, "rate": rate, "freq": freq})
    instruments.sort(key=lambda x: x["mat"])

    # Storage: known discount factors at pillar dates
    pillar_dates = [0.0]
    pillar_dfs = [1.0]

    for inst in instruments:
        T = inst["mat"]
        if inst["type"] == "dep":
            # Simple rate: P(0,T) = 1 / (1 + r*T)
            df = 1.0 / (1.0 + inst["rate"] * T)
            pillar_dates.append(T)
            pillar_dfs.append(df)

        elif inst["type"] == "swap":
            # Par swap: fixed leg PV = floating leg PV = 1 - P(0,T)
            # Fixed leg: sum(c_j * P(0,t_j)) + P(0,T) = 1
            # where c_j = s * tau_j
            freq = inst["freq"]
            s = inst["rate"]
            # Generate payment dates
            n_payments = int(T * freq)
            pay_dates = [i/freq for i in range(1, n_payments+1)]

            # For known dates, use existing DFs; for the final date, solve
            # We need P(0,T) such that the swap prices at par
            def swap_residual(df_final):
                # Build temporary DF function
                temp_dates = pillar_dates + [T]
                temp_dfs = pillar_dfs + [df_final]
                # Interpolate for intermediate dates
                temp_dfs_arr = np.array(temp_dfs)
                temp_dates_arr = np.array(temp_dates)

                pv_fixed = 0.0
                for pd_date in pay_dates[:-1]:  # all but final
                    # Interpolate DF
                    df_i = np.interp(pd_date, temp_dates_arr, temp_dfs_arr)
                    tau = 1.0/freq
                    pv_fixed += s * tau * df_i
                # Final payment includes notional
                pv_fixed += (1 + s/freq) * df_final

                # Floating leg = 1 - P(0,T) (for par swap at inception)
                pv_float = 1.0 - df_final

                return pv_fixed - pv_float

            # Solve for df_final
            try:
                df_final = brentq(swap_residual, 0.5, 1.5, xtol=1e-10)
            except ValueError:
                # Fallback: use last known DF * exp(-rate * dt)
                df_final = pillar_dfs[-1] * np.exp(-inst["rate"] * (T - pillar_dates[-1]))

            pillar_dates.append(T)
            pillar_dfs.append(df_final)

    # Sort and create interpolation
    order = np.argsort(pillar_dates)
    pillar_dates = np.array(pillar_dates)[order]
    pillar_dfs = np.array(pillar_dfs)[order]

    # Zero rates for interpolation
    zero_rates = -np.log(pillar_dfs) / pillar_dates
    zero_rates[0] = zero_rates[1] if len(zero_rates) > 1 else zero_rates[0]

    # Interpolator: cubic on zero rates, convert back to DF
    if interp_method == "cubic" and len(pillar_dates) > 3:
        zero_spline = CubicSpline(pillar_dates, zero_rates, bc_type="natural")
        def P(T):
            T = np.asarray(T)
            z = zero_spline(T)
            return np.exp(-z * T)
    else:
        # Linear interpolation on zero rates
        def P(T):
            T = np.asarray(T)
            z = np.interp(T, pillar_dates, zero_rates)
            return np.exp(-z * T)

    return P, pillar_dates, pillar_dfs, zero_rates

# Example: bootstrap from deposits and swaps
deposits = [(0.25, 0.02), (0.5, 0.022), (1.0, 0.025)]
swaps = [(2.0, 0.028, 2), (3.0, 0.030, 2), (5.0, 0.032, 2), (10.0, 0.035, 2)]

P, dates, dfs, zrs = bootstrap_curve(deposits, swaps)
print("Pillar dates:", dates)
print("Discount factors:", dfs.round(6))
print("Zero rates (%):", (zrs*100).round(3))
print(f"\nP(5Y): {P(5.0):.6f}  P(10Y): {P(10.0):.6f}")
```

## 2. CDS pricing: reduced-form model

A CDS has two legs: premium leg (periodic payments until default or maturity) and protection leg (payment of $(1-R)$ at default, where $R$ is recovery). Under the reduced-form model with hazard rate $h(t)$:

$$\text{PV}_{prot} = (1-R) \int_0^T P(0,t) h(t) e^{-\int_0^t h(s)ds} dt$$

$$\text{PV}_{prem} = s \sum_{i=1}^n \tau_i P(0,t_i) e^{-\int_0^{t_i} h(s)ds} + s \int_0^T P(0,t) e^{-\int_0^t h(s)ds} dt$$

where $s$ is the CDS spread and $\tau_i$ the year fractions.

```python
def cds_price(P, T, spread, recovery=0.4, freq=4, hazard_rate=None,
              survival_probs=None):
    """
    Price a CDS given discount curve P(T) and either constant hazard or
    survival probability curve.
    """
    if hazard_rate is not None:
        # Constant hazard: Q(t) = exp(-h*t)
        Q = lambda t: np.exp(-hazard_rate * t)
        h = lambda t: hazard_rate
    elif survival_probs is not None:
        # Interpolate survival curve
        sp_dates, sp_vals = survival_probs
        Q = lambda t: np.interp(t, sp_dates, sp_vals)
        # Numerical hazard: h = -d ln Q / dt
        def h(t):
            dt = 0.001
            return -(np.log(Q(t+dt)) - np.log(Q(t-dt))) / (2*dt)
    else:
        raise ValueError("Provide hazard_rate or survival_probs")

    # Premium leg dates
    n_payments = int(T * freq)
    pay_dates = np.array([i/freq for i in range(1, n_payments+1)])
    year_fracs = np.diff(np.concatenate([[0], pay_dates]))

    # PV of premium leg
    pv_premium = 0.0
    for t_i, tau_i in zip(pay_dates, year_fracs):
        pv_premium += spread * tau_i * P(t_i) * Q(t_i)
    # Accrual on default (approximate)
    pv_premium += spread * 0.5 / freq * sum(
        P(t_i) * (Q(t_i - 1/freq) - Q(t_i)) for t_i in pay_dates
    )

    # PV of protection leg (numerical integration)
    t_grid = np.linspace(0, T, 1000)
    integrand = P(t_grid) * h(t_grid) * Q(t_grid)
    pv_protection = (1 - recovery) * np.trapz(integrand, t_grid)

    # CDS value to protection buyer = PV_protection - PV_premium
    # Positive = value to buyer (protection worth more than premium paid)
    cds_value = pv_protection - pv_premium
    return cds_value, pv_protection, pv_premium

# Example: price a 5Y CDS with 100bp spread, 40% recovery, flat 2% hazard
cds_val, pv_prot, pv_prem = cds_price(P, T=5.0, spread=0.01,
                                       recovery=0.4, hazard_rate=0.02)
print(f"\nCDS value to protection buyer: {cds_val:.6f}")
print(f"PV protection leg: {pv_prot:.6f}")
print(f"PV premium leg: {pv_prem:.6f}")
print(f"Upfront equivalent: {cds_val:.4f} per $1 notional")

# Implied hazard from market spread: solve for h such that CDS value = 0
def implied_hazard(P, T, spread, recovery=0.4, freq=4):
    """Find hazard rate h such that CDS prices at par (value=0)."""
    def objective(h):
        val, _, _ = cds_price(P, T, spread, recovery, freq, hazard_rate=h)
        return val
    try:
        h = brentq(objective, 0.0001, 0.5, xtol=1e-8)
        return h
    except ValueError:
        return np.nan

h_implied = implied_hazard(P, T=5.0, spread=0.01, recovery=0.4)
print(f"\nImplied hazard rate for 100bp 5Y CDS: {h_implied:.4f}")
print(f"Approx credit spread ≈ hazard * (1-R) = {h_implied*(1-0.4)*10000:.0f}bp")
```

## 3. Bootstrap CDS curve from market spreads

```python
def bootstrap_cds_curve(P, cds_quotes, recovery=0.4, freq=4):
    """
    cds_quotes: list of (maturity, spread) sorted by maturity
    Returns: survival probability curve Q(t)
    """
    quotes = sorted(cds_quotes, key=lambda x: x[0])
    pillar_times = [0.0]
    pillar_surv = [1.0]

    for T_i, spread_i in quotes:
        # Solve for Q(T_i) such that CDS prices at par
        def objective(q_final):
            temp_times = pillar_times + [T_i]
            temp_surv = pillar_surv + [q_final]
            # Linear interpolation on survival probs
            def Q(t):
                return np.interp(t, temp_times, temp_surv)
            # Numerical hazard
            def h(t):
                dt = 0.001
                return max(0, -(np.log(Q(t+dt)) - np.log(Q(t-dt))) / (2*dt))
            val, _, _ = cds_price(P, T_i, spread_i, recovery, freq,
                                  survival_probs=(temp_times, temp_surv))
            return val

        try:
            q_final = brentq(objective, 0.01, 1.0, xtol=1e-8)
        except ValueError:
            q_final = pillar_surv[-1] * np.exp(-spread_i/(1-recovery) * (T_i - pillar_times[-1]))

        pillar_times.append(T_i)
        pillar_surv.append(q_final)

    return pillar_times, pillar_surv

# Example: bootstrap from CDS spreads
cds_quotes = [(1.0, 0.005), (3.0, 0.008), (5.0, 0.010), (10.0, 0.012)]
cds_times, cds_surv = bootstrap_cds_curve(P, cds_quotes, recovery=0.4)
print("\nCDS-implied survival probabilities:")
for t, q in zip(cds_times, cds_surv):
    print(f"  T={t:.0f}Y: Q={q:.4f}  (cum default prob = {1-q:.2%})")
```

## 4. References

- Hull, J. C. & White, A. (2000). *Valuing Credit Default Swaps I: No Counterparty Default Risk.* J. Derivatives 8(1).
- Lando, D. (2004). *Credit Risk Modeling: Theory and Applications*, Ch. 3.
- O'Kane, D. & Turnbull, S. (2003). *Valuation of Credit Default Swaps.* Lehman Brothers working paper.
- ISDA CDS Standard Model documentation.
