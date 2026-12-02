---
title: "Numerical Methods for SDEs: Euler, Milstein, Jumps, and Convergence"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/03_STOCHASTIC_FINANCE/17_NUMERICAL_SDE_METHODS.md
document_type: document
last_reviewed: 2026-11-30
---
# Numerical Methods for SDEs: Euler, Milstein, Jumps, and Convergence

## 1. Introduction

Most SDEs in finance — GBM, Heston, jump-diffusions, stochastic volatility — cannot be solved analytically. Numerical methods are essential for simulation-based pricing (Monte Carlo), calibration, and risk management. This chapter develops the standard numerical schemes for SDEs: the **Euler–Maruyama** method, the **Milstein** method (higher order), extensions to **SDEs with jumps**, and the theory of **weak and strong convergence**. We also cover variance reduction and practical implementation issues.

## 2. The Euler–Maruyama Scheme

### 2.1 Definition

For the SDE $dX_t = b(X_t)dt + \sigma(X_t)dW_t$ with $X_0 = x$, the Euler–Maruyama scheme with time step $\Delta t$ is

$$
X_{t+\Delta t} = X_t + b(X_t)\Delta t + \sigma(X_t)\Delta W_t,

$$

where $\Delta W_t \sim N(0, \Delta t)$ are independent increments. This is the stochastic analog of the forward Euler method for ODEs.

### 2.2 Convergence

- **Strong convergence:** $E[\max_t |X_t^{exact} - X_t^{Euler}|] = O(\Delta t^{1/2})$ — the error in the pathwise approximation.
- **Weak convergence:** $|E[f(X_T^{exact})] - E[f(X_T^{Euler})]| = O(\Delta t)$ — the error in expectations of smooth functions.

Strong convergence is harder (requires pathwise accuracy); weak convergence is what matters for Monte Carlo pricing (we need $E[\text{payoff}]$, not the path).

### 2.3 Application to GBM

For GBM $dS = \mu S dt + \sigma S dW$, the Euler scheme is

$$
S_{t+\Delta t} = S_t + \mu S_t \Delta t + \sigma S_t \Delta W_t = S_t(1 + \mu\Delta t + \sigma\Delta W_t).

$$

This can produce negative prices for large $\Delta W$ (when $1 + \mu\Delta t + \sigma\Delta W < 0$). The **log-Euler** scheme (simulating $\log S$) avoids this:

$$
\log S_{t+\Delta t} = \log S_t + (\mu - \tfrac12\sigma^2)\Delta t + \sigma\Delta W_t.

$$

For small $\Delta t$, both are equivalent; log-Euler is more stable.

## 3. The Milstein Scheme

### 3.1 Definition

The Milstein scheme adds a second-order correction term:

$$
X_{t+\Delta t} = X_t + b(X_t)\Delta t + \sigma(X_t)\Delta W_t + \frac12\sigma(X_t)\sigma'(X_t)\bigl((\Delta W_t)^2 - \Delta t\bigr).

$$

The correction term $\frac12\sigma\sigma'((\Delta W)^2 - \Delta t)$ accounts for the curvature of $\sigma$ — it improves strong convergence to $O(\Delta t)$.

### 3.2 Application to GBM

For GBM, $\sigma(S) = \sigma S$, so $\sigma'(S) = \sigma$. The Milstein scheme is

$$
S_{t+\Delta t} = S_t + \mu S_t\Delta t + \sigma S_t\Delta W_t + \frac12\sigma^2 S_t\bigl((\Delta W_t)^2 - \Delta t\bigr).

$$

This has strong convergence $O(\Delta t)$ vs Euler's $O(\Delta t^{1/2})$ — better for path-dependent options.

### 3.3 When to use Milstein

Milstein is better when:

- **Path-dependent options:** barrier, Asian, lookback — need accurate paths.
- **Strong convergence needed:** for hedging, Greeks by pathwise differentiation.
- **Large time steps:** Milstein's higher order helps with coarse grids.

For European options (weak convergence only), Euler is often sufficient and faster.

## 4. SDEs with Jumps

### 4.1 Euler scheme for jump-diffusions

For $dX = b(X)dt + \sigma(X)dW + \gamma(X)dN$ (finite activity jumps), the Euler scheme is

$$
X_{t+\Delta t} = X_t + b(X_t)\Delta t + \sigma(X_t)\Delta W_t + \gamma(X_t)\Delta N_t,

$$

where $\Delta N_t \sim \text{Poisson}(\lambda\Delta t)$ is the number of jumps in the interval. For small $\Delta t$, $\Delta N_t$ is 0 or 1 with high probability.

### 4.2 Milstein for jump-diffusions

The Milstein scheme for jump-diffusions adds correction terms for both diffusion and jumps:

$$
X_{t+\Delta t} = X_t + b\Delta t + \sigma\Delta W + \frac12\sigma\sigma'(\Delta W^2 - \Delta t) + \gamma\Delta N + \text{cross terms}.

$$

The cross terms involve $\sigma\gamma'$ and $\gamma\sigma'$ — interactions between diffusion and jumps. For most applications, Euler is sufficient for jump-diffusions because the jump term dominates the error.

### 4.3 Infinite activity jumps

For infinite activity (e.g., VG, NIG, CGMY), the jump integral must be approximated. Common approaches:

- **Truncation:** simulate only jumps larger than a threshold $\epsilon$; the small jumps are approximated by a diffusion (their variance is finite).
- **Series representation:** for subordinated processes (VG, NIG), simulate the subordinator and the Brownian motion separately.
- **Acceptance-rejection:** for general Lévy processes, simulate jumps via acceptance-rejection from a proposal distribution.

## 5. Weak vs Strong Convergence

### 5.1 Definitions

- **Strong convergence:** $E[\sup_t |X_t - X_t^{approx}|] \to 0$ as $\Delta t \to 0$. Measures pathwise accuracy.
- **Weak convergence:** $|E[f(X_T)] - E[f(X_T^{approx})]| \to 0$ for smooth $f$. Measures accuracy of expectations.

For Monte Carlo pricing, we need weak convergence (the option price is an expectation). For hedging and Greeks, strong convergence is better (need accurate paths).

### 5.2 Rates

| Scheme | Strong rate | Weak rate |
|---|---|---|
| Euler | $O(\Delta t^{1/2})$ | $O(\Delta t)$ |
| Milstein | $O(\Delta t)$ | $O(\Delta t)$ |
| Milstein + Richardson | $O(\Delta t^2)$ | $O(\Delta t^2)$ |
| High-order weak schemes | — | $O(\Delta t^2)$ or higher |

### 5.3 Weak schemes for European options

For European options, **weak schemes** can achieve higher order without the cost of strong schemes. The **Talay–Tubaro expansion** gives weak error expansions; **Richardson extrapolation** combines two Euler runs with different $\Delta t$ to cancel the leading error term, achieving $O(\Delta t^2)$ weak convergence.

## 6. Variance Reduction

### 6.1 Antithetic variates

For each Brownian path $W_t$, also simulate $-W_t$ (the antithetic path). The average of the two payoffs has lower variance because the errors are negatively correlated. Easy to implement, often reduces variance by 30–50%.

### 6.2 Control variates

Use a correlated quantity with known expectation as a control. For example, for an option on GBM, use the stock price itself (whose expectation is known) as a control variate:

$$
E[\text{payoff}] \approx E[\text{payoff}_{MC}] + \beta(E[S_T] - E[S_T^{MC}]),

$$

where $\beta$ is chosen to minimize variance.

### 6.3 Importance sampling

For rare events (deep OTM options, barrier hits), sample from a tilted distribution that makes the event more likely, then weight by the likelihood ratio. Essential for pricing deep OTM options and estimating tail risk.

### 6.4 Quasi-Monte Carlo

Replace pseudo-random numbers with low-discrepancy sequences (Sobol, Halton). QMC can achieve $O((\log n)^d/n)$ convergence vs $O(1/\sqrt{n})$ for standard MC — dramatically faster for low-dimensional problems.

## 7. Worked Examples

### 7.1 Euler for GBM

For $S_0 = 100$, $\mu = 0.05$, $\sigma = 0.2$, $T = 1$, $\Delta t = 0.01$ (100 steps): the Euler scheme generates 100 paths, each with 100 steps. The option price is the average of discounted payoffs. With 10,000 paths, the standard error is about $\sigma_{payoff}/\sqrt{10000}$ — typically a few cents for ATM options.

### 7.2 Milstein vs Euler for barrier option

For a down-and-out call, Milstein's higher strong convergence gives more accurate barrier hit detection. Euler may miss or falsely detect barrier crossings due to pathwise error; Milstein's $O(\Delta t)$ strong convergence reduces this error.

### 7.3 Jump-diffusion Euler

For Merton jump-diffusion with $\lambda = 2$, $\Delta t = 0.01$: the probability of a jump in each step is $\lambda\Delta t = 0.02$ — about 2% of steps have a jump. The Euler scheme adds $\gamma(X_t)\Delta N_t$ where $\Delta N_t$ is Poisson(0.02).

## 8. Summary

Numerical SDE methods are essential for pricing and risk management. The Euler–Maruyama scheme is simple and has weak convergence $O(\Delta t)$ — sufficient for European options. The Milstein scheme adds a second-order correction, improving strong convergence to $O(\Delta t)$ — better for path-dependent options. SDEs with jumps use augmented Euler/Milstein schemes. Weak vs strong convergence matters: Monte Carlo pricing needs weak convergence; hedging needs strong. Variance reduction (antithetic, control variates, importance sampling, QMC) dramatically improves efficiency.

## 9. References

- Glasserman, P. (2004). *Monte Carlo Methods in Financial Engineering*. Springer.
- Higham, D. J. (2001). "An Algorithmic Introduction to Numerical Simulation of Stochastic Differential Equations." *SIAM Review* 43(3), 525–546.
- Kloeden, P. E., & Platen, E. (1992). *Numerical Solution of Stochastic Differential Equations*. Springer.
- Øksendal, B. (2003). *Stochastic Differential Equations* (6th ed.). Springer.
- Talay, D., & Tubaro, L. (1990). "Expansion of the Global Error for Numerical Schemes Solving Stochastic Differential Equations." *Stochastic Analysis and Applications* 8(4), 483–509.
