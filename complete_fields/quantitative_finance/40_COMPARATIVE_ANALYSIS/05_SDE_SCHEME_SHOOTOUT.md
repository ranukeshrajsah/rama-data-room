---
title: "Comparative Analysis — SDE Discretization Shootout: Euler vs Milstein vs Quadratic-Exponential (QE) Schemes"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/40_COMPARATIVE_ANALYSIS/05_SDE_SCHEME_SHOOTOUT.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (expanded)"
scope: "Head-to-head comparison of numerical schemes for simulating SDEs in quantitative finance: strong/weak convergence, positivity preservation, computational cost, and when each scheme is appropriate."
---
# Comparative Analysis — SDE Discretization Shootout: Euler vs Milstein vs Quadratic-Exponential (QE) Schemes

**Status:** Deep (expanded)
**Scope:** Head-to-head comparison of numerical schemes for simulating SDEs in quantitative finance: strong/weak convergence, positivity preservation, computational cost, and when each scheme is appropriate.

---

## 1. Theoretical Foundations

Consider an SDE $dX_t = a(X_t,t)dt + b(X_t,t)dW_t$ on $[0,T]$. A numerical scheme with step $\Delta t$ produces approximations $\hat X_n$.

| Scheme | Strong order | Weak order | Positivity | Cost per step | Stability |
|--------|-------------|------------|------------|---------------|-----------|
| Euler–Maruyama | 0.5 | 1.0 | No (can go negative) | 1 eval | Conditional |
| Milstein | 1.0 | 1.0 | No (still can go negative) | 1 eval + derivative | Conditional |
| Stochastic Runge–Kutta | 1.0+ | 1.0+ | No | 2–3 evals | Better |
| Exact (when available) | — | — | Yes | Closed-form | Exact |
| Quadratic-Exponential (QE) | — | 1.0+ | Yes (by construction) | 1–2 evals + sampling | Excellent for CIR-type |
| Implicit / truncated | 0.5–1.0 | 1.0 | Yes (with truncation) | Higher | Unconditionally stable |

**Key distinction:** strong convergence = pathwise accuracy (needed for path-dependent payoffs, American options); weak convergence = distributional accuracy (sufficient for European option pricing). Most finance applications need only weak convergence.

---

## 2. Euler–Maruyama Scheme

$$\hat X_{n+1} = \hat X_n + a(\hat X_n, t_n)\Delta t + b(\hat X_n, t_n)\sqrt{\Delta t}\, Z_n, \quad Z_n \sim N(0,1).$$

- **Strong order 0.5, weak order 1.0** (for Lipschitz coefficients).
- **Fails for non-Lipschitz drift/diffusion:** CIR-type processes $dX = \kappa(\theta - X)dt + \sigma\sqrt{X}dW$ have non-Lipschitz $\sqrt{X}$ at $X=0$ — Euler can produce negative $X$, causing $\sqrt{X}$ to be undefined.
- **Fix:** reflection ($X \to |X|$), truncation ($X \to \max(X,0)$), or implicit schemes — all introduce bias.

**When to use:** simple processes with Lipschitz coefficients (GBM, arithmetic Brownian), quick prototyping, baseline comparison.

---

## 3. Milstein Scheme

$$\hat X_{n+1} = \hat X_n + a\Delta t + b\sqrt{\Delta t}Z_n + \frac{1}{2}b b' \Delta t (Z_n^2 - 1),$$

where $b' = \partial b/\partial x$. The extra term corrects for the Itô–Taylor expansion's second-order term.

- **Strong order 1.0** — better pathwise accuracy than Euler.
- **Still fails for positivity:** the correction term doesn't prevent negative values for CIR-type processes.
- **Cost:** requires $b'(x)$ — analytic for simple models, expensive for complex ones.

**When to use:** path-dependent payoffs (barriers, Asian options) where strong convergence matters; models with known $b'$.

---

## 4. Quadratic-Exponential (QE) Scheme

Andersen (2008) proposed a scheme specifically for CIR-type processes ($dX = \kappa(\theta-X)dt + \sigma\sqrt{X}dW$) that **exactly preserves positivity**:

- **Low-variance regime** ($\psi = \frac{\sigma^2(1-e^{-\kappa\Delta t})}{4\kappa\theta} < 1.5$): approximate the transition as a quadratic function of a Gaussian.
- **High-variance regime** ($\psi \ge 1.5$): approximate as exponential of a Gaussian.

$$\hat X_{n+1} = \begin{cases} \text{Quadratic in } Z_n & \psi < 1.5 \\ \text{Exponential of } Z_n & \psi \ge 1.5 \end{cases}$$

- **Positivity:** guaranteed by construction (quadratic/exponential maps to $\mathbb{R}^+$).
- **Weak order:** ~1.0 for European payoffs; excellent for CIR/Heston variance processes.
- **Cost:** requires sampling from a non-central chi-squared or Gaussian — slightly more expensive than Euler but still fast.
- **Limitation:** designed for CIR-type (square-root diffusion); not general-purpose.

**When to use:** Heston/CIR variance simulation, short-rate models (Hull–White with positivity), any process where positivity is critical.

---

## 5. Other Notable Schemes

- **Truncated Euler:** Euler with $X \to \max(X, 0)$ — simple fix, introduces small bias.
- **Implicit Euler:** $X_{n+1} = X_n + a(X_{n+1})\Delta t + b(X_n)\sqrt{\Delta t}Z_n$ — unconditionally stable but requires solving nonlinear equations.
- **Predictor–corrector:** two-step method balancing accuracy and stability.
- **Exact simulation:** when available (GBM, OU process, CIR via non-central chi-squared), always prefer — no discretization error.

---

## 6. Empirical Evidence and Benchmarking

Andersen (2008) benchmarks QE against Euler-with-reflection for CIR processes: QE is **significantly more accurate** for the same $\Delta t$ and preserves positivity. For Heston simulation, QE for the variance process + exact or Milstein for the log-spot is the standard approach.

For general SDEs, Glasserman (2004) *Monte Carlo Methods in Financial Engineering* provides the canonical reference on convergence rates and scheme selection.

---

## 7. Regime Dependence and Practical Considerations

| Regime/Use case | Best scheme | Why |
|-----------------|-------------|-----|
| European option, GBM | Exact log-Euler | Closed-form, no error |
| European option, CIR/Heston | QE | Positivity + accuracy |
| Path-dependent (barrier, Asian) | Milstein or exact | Strong convergence needed |
| American option (LSM) | Euler or Milstein | Many paths, speed matters |
| Rough volatility | Specialized schemes (hybrid, rBergomi) | Non-Markovian, need special handling |
| Quick prototyping | Euler | Simplicity |
| Production risk | QE or exact | Accuracy + stability |

---

## 8. Recommendation Matrix

| Process type | Scheme | Step size | Notes |
|--------------|--------|-----------|-------|
| GBM / lognormal | Exact log-Euler | Any | Closed-form |
| CIR / square-root | QE | $\Delta t \sim 1/252$ | Andersen (2008) |
| OU / Vasicek | Exact | Any | Closed-form |
| General Lipschitz SDE | Euler or Milstein | $\Delta t \le 1/1000$ for accuracy | Check strong/weak order |
| Non-Lipschitz (CIR, Heston) | QE or implicit | Moderate | Positivity critical |
| Path-dependent payoff | Milstein or exact | Small $\Delta t$ | Strong convergence |
| Rough paths | Hybrid scheme | Small $\Delta t$ | Special handling |

**Bottom line:** use exact simulation when available; QE for CIR-type processes; Milstein for path-dependent payoffs; Euler for prototyping and simple models. Always check positivity and convergence order for your specific SDE.

**Canonical references:** Kloeden & Platen (1992) *Numerical Solution of SDEs*; Glasserman (2004); Andersen (2008), "Simple and Efficient Simulation of the Heston Stochastic Volatility Model," *Journal of Computational Finance*; Higham (2001) for convergence analysis.
