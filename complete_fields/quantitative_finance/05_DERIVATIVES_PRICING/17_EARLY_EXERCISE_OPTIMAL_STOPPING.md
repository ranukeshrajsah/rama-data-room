---
title: "Early Exercise and Optimal Stopping: Snell Envelope, Longstaff–Schwartz, and American Options"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/05_DERIVATIVES_PRICING/17_EARLY_EXERCISE_OPTIMAL_STOPPING.md
document_type: document
last_reviewed: 2026-11-30
---
# Early Exercise and Optimal Stopping: Snell Envelope, Longstaff–Schwartz, and American Options

## 17.1 Optimal Stopping Theory

An American option is an **optimal stopping problem** — the holder chooses the exercise time $\tau$ to maximize the expected discounted payoff:

$$V_0 = \sup_{\tau \in \mathcal{T}} \mathbb{E}^{\mathbb{Q}}\left[e^{-r\tau}\phi(S_\tau)\right],$$

where $\mathcal{T}$ is the set of all stopping times (exercise strategies) and $\phi(S)$ is the intrinsic value. The optimal stopping time $\tau^*$ is the first time the option value equals the intrinsic value — the **exercise boundary**.

The general theory of optimal stopping (Snell, 1952; Dynkin, 1963) provides the mathematical framework:

### 17.1.1 The Snell envelope

The **Snell envelope** $U_t$ of the payoff process $\phi(S_t)$ is the smallest supermartingale that dominates $\phi(S_t)$. Formally,

$$U_t = \operatorname*{ess\,sup}_{\tau \ge t} \mathbb{E}^{\mathbb{Q}}\left[e^{-r(\tau - t)}\phi(S_\tau) \big| \mathcal{F}_t\right].$$

The Snell envelope is the value of the optimal stopping problem — it gives the option price at each time $t$ as the supremum over all future exercise strategies. The optimal stopping time is

$$\tau^* = \inf\{t : U_t = \phi(S_t)\},$$

the first time the Snell envelope touches the payoff — the exercise boundary.

### 17.1.2 The Bellman equation

The Snell envelope satisfies the **Bellman equation** (dynamic programming principle):

$$U_t = \max\left(\phi(S_t),\; \mathbb{E}^{\mathbb{Q}}\left[e^{-r\Delta t}U_{t+\Delta t} \big| \mathcal{F}_t\right]\right).$$

At each time, the holder chooses between exercising (getting $\phi(S_t)$) and continuing (getting the discounted expected future value). This is the discrete-time analogue of the continuous-time free-boundary problem.



## 17.2 American Options as Optimal Stopping

### 17.2.1 The free-boundary problem

For an American put, the option value $V(S,t)$ satisfies the Black-Scholes PDE in the **continuation region** $S > S^*(t)$ and equals the intrinsic value $K - S$ in the **exercise region** $S \le S^*(t)$. The boundary $S^*(t)$ is the **free boundary** — unknown and determined as part of the solution.

The boundary conditions are:

- **Value matching:** $V(S^*(t), t) = K - S^*(t)$ — the option value equals intrinsic value at the boundary.
- **Smooth pasting:** $\frac{\partial V}{\partial S}(S^*(t), t) = -1$ — the delta equals the intrinsic delta at the boundary.

The smooth-pasting condition is the continuous-time analogue of the discrete-time max operation — it ensures the transition between continuation and exercise is smooth.

### 17.2.2 Early exercise premium

The American option price decomposes as

$$V_{Am} = V_{Eur} + V_{EEP},$$

where $V_{EEP}$ is the **early exercise premium** — the additional value from the right to exercise early. For a non-dividend-paying stock, the American call has $V_{EEP} = 0$ (early exercise is never optimal); the American put has $V_{EEP} > 0$.

### 17.2.3 Worked example: American put boundary

For $S_0 = 100$, $K = 100$, $r = 0.05$, $\sigma = 0.2$, $T = 1$, $q = 0$: the American put's exercise boundary at $t = 0$ is approximately $S^*(0) \approx 78$–$82$. Below this boundary, exercise is optimal; above, continuation is optimal. The boundary decreases over time — near maturity, the boundary approaches the strike ($S^*(T) = K$) because there is no time value left.

## 17.3 Numerical Methods for American Options

### 17.3.1 Trees and finite differences

The standard methods for American options are:

- **Binomial/trinomial trees:** at each node, take $\max(\text{continuation}, \text{intrinsic})$. Converges to the true American price but slowly ($O(1/N)$) and with oscillations for the exercise boundary.
- **Finite differences:** at each time step, solve the PDE then apply $V = \max(V, \phi)$. Crank–Nicolson with Rannacher smoothing is the standard. More accurate than trees for the same grid size.
- **Penalty methods:** replace the max constraint with a penalty term — smoother convergence but more complex to implement.
- **Front-tracking:** explicitly track the exercise boundary and apply smooth pasting — most accurate but most complex.

### 17.3.2 Monte Carlo: the challenge

Naive Monte Carlo cannot price American options because the exercise decision depends on the continuation value, which is itself an expectation — a nested simulation problem. The standard solution is **Longstaff–Schwartz (LSM)** regression.

## 17.4 Longstaff–Schwartz (LSM) Algorithm

### 17.4.1 The algorithm

Longstaff & Schwartz (2001) proposed a regression-based method for American option pricing by simulation:

1. **Simulate paths:** generate $N$ paths of the underlying $S_t$ at discrete times $t_0, t_1, \ldots, t_n = T$.
2. **Terminal payoff:** at maturity, set the option value to the payoff $\phi(S_T)$.
3. **Backward induction:** step backward in time. At each exercise date $t_i$:
   - For each path, compute the **continuation value** by regressing the discounted future cash flows on basis functions of the current state.
   - Exercise if the immediate payoff $\phi(S_{t_i})$ exceeds the estimated continuation value; otherwise continue.
   - Record the exercise decision and cash flow for each path.
4. **Option price:** the average discounted cash flow across all paths.

### 17.4.2 The regression

The continuation value at time $t_i$ is estimated by regressing the discounted future cash flows $Y_j$ on basis functions $X_j(S_{t_i})$:

$$\hat{C}(S_{t_i}) = \sum_{k=0}^K \beta_k X_k(S_{t_i}),$$

where the basis functions are typically polynomials in $S$ (e.g., $1, S, S^2, S^3$) or more sophisticated functions (e.g., $S, S^2, \ln S$, or spline basis). The regression is weighted by the discounted cash flows — paths that exercised early have their cash flow discounted back to $t_i$.

**Worked example — LSM for American put.** $S_0 = 100$, $K = 100$, $r = 0.05$, $\sigma = 0.2$, $T = 1$, $n = 50$ exercise dates, $N = 10{,}000$ paths, basis functions $\{1, S, S^2\}$. At each exercise date, regress the discounted future cash flows on $\{1, S, S^2\}$ using only in-the-money paths (where exercise is possible), then exercise if $K - S > \hat{C}(S)$. The LSM price converges to the true American price as $N \to \infty$ and the basis functions become rich enough.

### 17.4.3 LSM properties

- **Bias:** LSM is biased low (the regression underestimates the continuation value, leading to premature exercise) but consistent as $N \to \infty$.
- **Variance:** the standard error is $O(1/\sqrt{N})$ — same as standard MC.
- **High-dimensional:** LSM handles high-dimensional problems (e.g., Bermudan basket options) where PDE is infeasible.
- **Exercise dates:** LSM requires discrete exercise dates — for continuous exercise (American), use many exercise dates or a continuous-time extension.

### 17.4.4 Improvements to LSM

- **More basis functions:** use richer basis functions (splines, neural networks) to reduce bias.
- **Weighted regression:** weight the regression by the probability of exercise — improves efficiency.
- **Primal-dual methods:** compute both lower and upper bounds on the option price — gives error estimates.
- **Forward induction:** Andersen & Broadie (2004) proposed a forward method that avoids backward induction — more efficient for high dimensions.

## 17.5 Primal-Dual Methods for American Options

### 17.5.1 The dual approach

The **dual formulation** of optimal stopping (Rogers, 2002; Haugh & Kogan, 2004) expresses the American option price as

$$V_0 = \inf_{M \in \mathcal{M}} \mathbb{E}^{\mathbb{Q}}\left[\sup_{t \in [0,T]} \left(e^{-rt}\phi(S_t) - M_t\right)\right],$$

where $\mathcal{M}$ is the set of martingales with $M_0 = 0$. The optimal martingale $M^*$ makes the supremum equal to the Snell envelope. The dual gives an **upper bound** on the option price — complementary to the LSM lower bound.

### 17.5.2 Primal-dual gap

By computing both the LSM lower bound and the dual upper bound, one obtains a **primal-dual gap** — an estimate of the pricing error. A small gap indicates the LSM exercise strategy is near-optimal; a large gap indicates the basis functions are insufficient.

## 17.6 Bermudan Options

### 17.6.1 Definition

A Bermudan option can be exercised at **discrete** dates (e.g., quarterly) but not continuously. Bermudans are intermediate between European (one date) and American (any time). They are common in callable bonds, Bermudan swaptions, and structured products.

### 17.6.2 Pricing methods

- **Trees:** at each exercise date, take $\max(\text{continuation}, \text{intrinsic})$. For a Bermudan swaption on a Hull–White trinomial tree, this is standard.
- **PDE:** at each exercise date, apply the constraint $V = \max(V, \phi)$. Between dates, solve the PDE normally.
- **LSM:** for high-dimensional Bermudans, use LSM at each exercise date.
- **Forward induction:** Andersen & Broadie (2004) — more efficient than LSM for moderate dimensions.

### 17.6.3 Worked example: Bermudan swaption

A 5y5y Bermudan swaption (option to enter a 5y swap at par on any of 5 annual dates) under Hull–White. On a trinomial tree with 50 time steps per year, the Bermudan swaption price is ~5–15% higher than the European swaption and ~2–5% lower than the American swaption.

## 17.7 Real Options

### 17.7.1 Definition

Real options are options on **real assets** — the right to invest, defer, expand, or abandon a project. Examples: the option to build a factory (investment option), the option to expand capacity (expansion option), the option to abandon a project (abandonment option).

### 17.7.2 Pricing

Real options are priced by the same optimal stopping framework as financial options — the underlying is the project's cash flow, the exercise is the investment decision, and the volatility is the uncertainty in project returns. The Black-Scholes framework applies with appropriate adjustments for the project's cash flow dynamics.

### 17.7.3 Applications

- **R&D:** the option to continue or abandon a research project.
- **Natural resources:** the option to extract or defer extraction (oil, minerals).
- **M&A:** the option to acquire or divest a business.
- **Infrastructure:** the option to expand or abandon a project.

## 17.8 American Option Greeks

### 17.8.1 Delta and gamma

The American option's delta and gamma are computed from the option value function $V(S,t)$ — the same as European but with the early-exercise constraint. Near the exercise boundary, delta jumps (for a put, delta goes from $-1$ in the exercise region to $>-1$ in the continuation region) — the **delta discontinuity** at the boundary is a known feature.

### 17.8.2 Theta and early exercise

The American option's theta is more complex — near the exercise boundary, theta can be positive (the option gains value as time passes because the exercise boundary moves). This is the **theta anomaly** — American options can have positive theta in some regions.

### 17.8.3 Vega

The American option's vega is generally lower than the European's — early exercise reduces the time value and hence the vol sensitivity. For a deep ITM American put, vega is near zero (the option is exercised immediately).

## 17.9 Summary

American options are optimal stopping problems — the holder chooses the exercise time to maximize expected discounted payoff. The Snell envelope gives the option value as the smallest supermartingale dominating the payoff; the optimal exercise time is when the Snell envelope touches the payoff. The free-boundary problem requires numerical methods: trees and finite differences for low dimensions, Longstaff–Schwartz regression for high dimensions, primal-dual methods for error estimation. Bermudan options (discrete exercise) are intermediate; real options apply the same framework to real assets. The early-exercise premium is the additional value from the right to exercise early — zero for non-dividend calls, positive for puts and dividend calls.

## 17.10 The Snell Envelope in Detail

### 17.10.1 Definition and properties

The Snell envelope $U_t$ of the payoff process $\phi(S_t)$ is the smallest supermartingale that dominates $\phi(S_t)$. Formally,

$$U_t = \operatorname*{ess\,sup}_{\tau \ge t} \mathbb{E}^{\mathbb{Q}}\left[e^{-r(\tau - t)}\phi(S_\tau) \big| \mathcal{F}_t\right].$$

The Snell envelope is the value of the optimal stopping problem — it gives the option price at each time $t$ as the supremum over all future exercise strategies. The optimal stopping time is

$$\tau^* = \inf\{t : U_t = \phi(S_t)\},$$

the first time the Snell envelope touches the payoff — the exercise boundary.

### 17.10.2 Properties

The Snell envelope has several key properties:

- **Supermartingale:** $U_t$ is a supermartingale — its expected value decreases over time (the option's time value decays).
- **Dominates payoff:** $U_t \ge \phi(S_t)$ — the option value is always at least the intrinsic value.
- **Smallest supermartingale:** $U_t$ is the smallest supermartingale that dominates $\phi(S_t)$ — any smaller supermartingale would violate the optimality.
- **Snell envelope = option price:** for an American option, $U_t$ is the option price at time $t$.

### 17.10.3 Discrete vs. continuous time

In discrete time, the Snell envelope is computed by backward induction — at each time step, $U_t = \max(\phi(S_t), \mathbb{E}[e^{-r\Delta t}U_{t+\Delta t} | \mathcal{F}_t])$. In continuous time, the Snell envelope satisfies a variational inequality — the option price satisfies the PDE in the continuation region and equals the intrinsic value in the exercise region.

## 17.11 The Free-Boundary Problem in Detail

### 17.11.1 The exercise boundary

For an American put, the exercise boundary $S^*(t)$ separates the continuation region ($S > S^*(t)$) from the exercise region ($S \le S^*(t)$). The boundary is unknown and determined as part of the solution — it is a **free boundary**.

### 17.11.2 Boundary conditions

The boundary conditions are:

- **Value matching:** $V(S^*(t), t) = K - S^*(t)$ — the option value equals intrinsic value at the boundary.
- **Smooth pasting:** $\frac{\partial V}{\partial S}(S^*(t), t) = -1$ — the delta equals the intrinsic delta at the boundary.

The smooth-pasting condition is the continuous-time analogue of the discrete-time max operation — it ensures the transition between continuation and exercise is smooth.

### 17.11.3 Boundary behavior

The exercise boundary has several properties:

- **Monotonicity:** for an American put, $S^*(t)$ is decreasing in $t$ — the boundary moves toward the strike as maturity approaches.
- **Terminal value:** $S^*(T) = K$ — at maturity, the boundary is at the strike (the option is exercised if ITM).
- **Early exercise premium:** the American put's early exercise premium is positive — the right to exercise early has value.

## 17.12 Longstaff–Schwartz in Detail

### 17.12.1 The algorithm

Longstaff & Schwartz (2001) proposed a regression-based method for American option pricing by simulation:

1. **Simulate paths:** generate $N$ paths of the underlying $S_t$ at discrete times $t_0, t_1, \ldots, t_n = T$.
2. **Terminal payoff:** at maturity, set the option value to the payoff $\phi(S_T)$.
3. **Backward induction:** step backward in time. At each exercise date $t_i$:
   - For each path, compute the **continuation value** by regressing the discounted future cash flows on basis functions of the current state.
   - Exercise if the immediate payoff $\phi(S_{t_i})$ exceeds the estimated continuation value; otherwise continue.
   - Record the exercise decision and cash flow for each path.
4. **Option price:** the average discounted cash flow across all paths.

### 17.12.2 The regression

The continuation value at time $t_i$ is estimated by regressing the discounted future cash flows $Y_j$ on basis functions $X_j(S_{t_i})$:

$$\hat{C}(S_{t_i}) = \sum_{k=0}^K \beta_k X_k(S_{t_i}),$$

where the basis functions are typically polynomials in $S$ (e.g., $1, S, S^2, S^3$) or more sophisticated functions (e.g., $S, S^2, \ln S$, or spline basis). The regression is weighted by the discounted cash flows — paths that exercised early have their cash flow discounted back to $t_i$.

### 17.12.3 LSM properties

- **Bias:** LSM is biased low (the regression underestimates the continuation value, leading to premature exercise) but consistent as $N \to \infty$.
- **Variance:** the standard error is $O(1/\sqrt{N})$ — same as standard MC.
- **High-dimensional:** LSM handles high-dimensional problems (e.g., Bermudan basket options) where PDE is infeasible.
- **Exercise dates:** LSM requires discrete exercise dates — for continuous exercise (American), use many exercise dates or a continuous-time extension.

### 17.12.4 Improvements to LSM

- **More basis functions:** use richer basis functions (splines, neural networks) to reduce bias.
- **Weighted regression:** weight the regression by the probability of exercise — improves efficiency.
- **Primal-dual methods:** compute both lower and upper bounds on the option price — gives error estimates.
- **Forward induction:** Andersen & Broadie (2004) proposed a forward method that avoids backward induction — more efficient for high dimensions.

## 17.13 Primal-Dual Methods in Detail

### 17.13.1 The dual approach

The **dual formulation** of optimal stopping (Rogers, 2002; Haugh & Kogan, 2004) expresses the American option price as

$$V_0 = \inf_{M \in \mathcal{M}} \mathbb{E}^{\mathbb{Q}}\left[\sup_{t \in [0,T]} \left(e^{-rt}\phi(S_t) - M_t\right)\right],$$

where $\mathcal{M}$ is the set of martingales with $M_0 = 0$. The optimal martingale $M^*$ makes the supremum equal to the Snell envelope. The dual gives an **upper bound** on the option price — complementary to the LSM lower bound.

### 17.13.2 Primal-dual gap

By computing both the LSM lower bound and the dual upper bound, one obtains a **primal-dual gap** — an estimate of the pricing error. A small gap indicates the LSM exercise strategy is near-optimal; a large gap indicates the basis functions are insufficient.

### 17.13.3 Applications

Primal-dual methods are used for:

- **Error estimation:** the primal-dual gap gives a rigorous error bound on the LSM price.
- **High-dimensional problems:** the dual method can be more efficient than LSM for high-dimensional American options.
- **Model validation:** the primal-dual gap validates the LSM exercise strategy — a small gap indicates the strategy is near-optimal.

## 17.14 Bermudan Options in Detail

### 17.14.1 Definition

A Bermudan option can be exercised at **discrete** dates (e.g., quarterly) but not continuously. Bermudans are intermediate between European (one date) and American (any time). They are common in callable bonds, Bermudan swaptions, and structured products.

### 17.14.2 Pricing methods

- **Trees:** at each exercise date, take $\max(\text{continuation}, \text{intrinsic})$. For a Bermudan swaption on a Hull–White trinomial tree, this is standard.
- **PDE:** at each exercise date, apply the constraint $V = \max(V, \phi)$. Between dates, solve the PDE normally.
- **LSM:** for high-dimensional Bermudans, use LSM at each exercise date.
- **Forward induction:** Andersen & Broadie (2004) — more efficient than LSM for moderate dimensions.

### 17.14.3 Worked example: Bermudan swaption

A 5y5y Bermudan swaption (option to enter a 5y swap at par on any of 5 annual dates) under Hull–White. On a trinomial tree with 50 time steps per year, the Bermudan swaption price is ~5–15% higher than the European swaption and ~2–5% lower than the American swaption.

## 17.15 Real Options in Detail

### 17.15.1 Definition

Real options are options on **real assets** — the right to invest, defer, expand, or abandon a project. Examples: the option to build a factory (investment option), the option to expand capacity (expansion option), the option to abandon a project (abandonment option).

### 17.15.2 Pricing

Real options are priced by the same optimal stopping framework as financial options — the underlying is the project's cash flow, the exercise is the investment decision, and the volatility is the uncertainty in project returns. The Black-Scholes framework applies with appropriate adjustments for the project's cash flow dynamics.

### 17.15.3 Applications

- **R&D:** the option to continue or abandon a research project.
- **Natural resources:** the option to extract or defer extraction (oil, minerals).
- **M&A:** the option to acquire or divest a business.
- **Infrastructure:** the option to expand or abandon a project.

## 17.16 American Option Greeks in Detail

### 17.16.1 Delta and gamma

The American option's delta and gamma are computed from the option value function $V(S,t)$ — the same as European but with the early-exercise constraint. Near the exercise boundary, delta jumps (for a put, delta goes from $-1$ in the exercise region to $>-1$ in the continuation region) — the **delta discontinuity** at the boundary is a known feature.

### 17.16.2 Theta and early exercise

The American option's theta is more complex — near the exercise boundary, theta can be positive (the option gains value as time passes because the exercise boundary moves). This is the **theta anomaly** — American options can have positive theta in some regions.

### 17.16.3 Vega

The American option's vega is generally lower than the European's — early exercise reduces the time value and hence the vol sensitivity. For a deep ITM American put, vega is near zero (the option is exercised immediately).

## 17.17 American Option Risks

### 17.17.1 Model risk

American options are sensitive to model choice — the early-exercise boundary, the dividend model, and the interest rate model all matter. Model risk is a key concern for American options, especially for dividend-paying stocks and Bermudan swaptions.

### 17.17.2 Exercise risk

The early-exercise decision is optimal only under the model's assumptions — if the model is wrong (e.g., wrong dividend forecast, wrong volatility), the exercise decision may be suboptimal. Exercise risk is a key concern for American options.

### 17.17.3 Liquidity risk

American options are typically OTC — the market is less liquid than European options. Exiting a position may be difficult, especially for bespoke structures. Liquidity risk is a key concern for large positions.

## 17.18 American Option Pricing in Practice

### 17.18.1 Model selection

The choice of pricing model depends on the product:

- **American puts/calls:** binomial trees or finite differences — for low dimensions.
- **Bermudan swaptions:** Hull–White trinomial tree or LSM — for rates.
- **Bermudan baskets:** LSM or forward induction — for high dimensions.
- **Callable bonds:** Hull–White trinomial tree — for rates.
- **Convertible bonds:** 2D/3D PDE or Monte Carlo — for multi-factor dynamics.

### 17.18.2 Calibration

American options are priced off the implied vol surface — the calibration must fit the surface exactly for vanillas and produce consistent prices for Americans. The early-exercise feature makes American options more sensitive to the vol surface dynamics than Europeans.

### 17.18.3 Hedging

American options are hedged by delta-hedging with the underlying — the same as European options but with the early-exercise constraint. The delta is state-dependent — it changes at the exercise boundary. Near the boundary, the delta jumps (for a put, from $-1$ in the exercise region to $>-1$ in the continuation region) — the hedge must be rebalanced frequently near the boundary.

**References:** Shreve (2004), *Stochastic Calculus for Finance II*, Ch. 8; Karatzas & Shreve (1998), *Methods of Mathematical Finance*, Ch. 3; Longstaff & Schwartz (2001), "Valuing American options by simulation"; Rogers (2002), "Monte Carlo valuation of American options"; Haugh & Kogan (2004), "Pricing American options: a duality approach"; Andersen & Broadie (2004), "Primal-dual simulation algorithm for pricing multidimensional American options"; Glasserman (2004), *Monte Carlo Methods in Financial Engineering*, Ch. 8.
