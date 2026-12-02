---
title: "Optimal Stopping: Snell Envelopes, Free Boundaries, and American Options"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/03_STOCHASTIC_FINANCE/15_OPTIMAL_STOPPING.md
document_type: document
last_reviewed: 2026-11-30
---
# Optimal Stopping: Snell Envelopes, Free Boundaries, and American Options

## 1. Introduction

**Optimal stopping** is the problem of choosing the best time to stop a stochastic process — to exercise an American option, to sell an asset, to abandon a project, or to enter a trade. It is one of the most elegant and practically important problems in stochastic finance. The solution involves the **Snell envelope** (the smallest supermartingale dominating the payoff), **free-boundary problems** (the exercise region is unknown and must be determined), and deep connections to martingale theory, potential theory, and PDEs. This chapter develops the theory of optimal stopping, the Snell envelope, free-boundary characterization, and applications to American options and real options.

## 2. Problem Formulation

### 2.1 The optimal stopping problem

Given a payoff process $X_t$ (e.g., the exercise value of an option) and a finite horizon $T$, the optimal stopping problem is

$$
V = \sup_{\tau \in \mathcal{T}_T} E[g(X_\tau)],

$$

where $\mathcal{T}_T$ is the set of stopping times $\tau \le T$ and $g$ is the payoff function. The optimal stopping time $\tau^*$ is the one that maximizes the expected payoff.

### 2.2 Examples

- **American call/put:** $X_t = S_t$, payoff $g(S_t) = (S_t - K)^+$ or $(K - S_t)^+$.
- **Real options:** $X_t$ is project value, payoff is exercise/abandonment value.
- **Secretary problem:** $X_t$ is candidate quality, payoff is 1 if hired.
- **Optimal entry/exit:** $X_t$ is asset price, payoff is spread between buy and sell.

## 3. The Snell Envelope

### 3.1 Definition

The **Snell envelope** of the payoff process $g(X_t)$ is the smallest supermartingale $S_t$ such that $S_t \ge g(X_t)$ for all $t$. Formally,

$$
S_t = \operatorname*{ess\,sup}_{\tau \ge t} E[g(X_\tau) \mid \mathcal{F}_t].

$$

The Snell envelope is the value process of the optimal stopping problem: $S_t = V_t$, the value of the option at time $t$.

### 3.2 Properties

- **Supermartingale:** $E[S_t \mid \mathcal{F}_s] \le S_s$ for $s < t$ — the value process is a supermartingale under the pricing measure (for a zero-interest-rate claim; with rates, it's a supermartingale after discounting).
- **Dominates payoff:** $S_t \ge g(X_t)$ — the option value is at least the immediate exercise value.
- **Smallest such:** any other supermartingale dominating $g$ is larger than $S$.

### 3.3 Optimal stopping time

The optimal stopping time is the first time the Snell envelope touches the payoff:

$$
\tau^* = \inf\{t : S_t = g(X_t)\}.

$$

This is the **hitting time** of the exercise region — the set of states where exercise is optimal.

## 4. Free-Boundary Problems

### 4.1 The exercise region

The state space partitions into:

- **Exercise region** $\mathcal{E} = \{x : V(x) = g(x)\}$ — where immediate exercise is optimal.
- **Continuation region** $\mathcal{C} = \{x : V(x) > g(x)\}$ — where waiting is optimal.

The boundary $\partial\mathcal{E}$ between them is the **free boundary** — unknown a priori and determined as part of the solution.

### 4.2 The free-boundary problem for American options

For an American put under Black–Scholes, the value function $V(t,S)$ satisfies:

- In the continuation region: $\partial_t V + \mathcal{A}V - rV = 0$ (the Black–Scholes PDE).
- In the exercise region: $V = K - S$ (the payoff).
- At the boundary: $V$ and $\partial_S V$ are continuous (smooth pasting).
- Terminal condition: $V(T,S) = (K-S)^+$.

The free boundary $S^*(t)$ is decreasing in $t$ (for a put) — as expiry approaches, the exercise region expands.

### 4.3 Smooth pasting condition

At the free boundary, the value function satisfies **smooth pasting**:

$$
\partial_S V(S^*(t), t) = g'(S^*(t)),

$$

i.e., the delta of the option equals the delta of the payoff at the exercise boundary. This condition determines the free boundary location and is analogous to the optimality condition in calculus (marginal value = marginal cost).

## 5. Applications

### 5.1 American options

American options are the canonical optimal stopping problem. The Snell envelope is the option value process; the exercise boundary is the free boundary. For American calls on non-dividend stocks, early exercise is never optimal (the call is European); for puts and for dividend-paying stocks, early exercise can be optimal.

### 5.2 Real options

Real options — investment timing, abandonment, expansion — are optimal stopping problems where the payoff is the project value minus exercise cost. The free boundary determines the optimal investment threshold.

### 5.3 Optimal entry and exit

For trading strategies, the optimal entry and exit times maximize expected profit. The Snell envelope gives the value of waiting; the optimal strategy exercises when the value of waiting equals the payoff of acting.

### 5.4 Snell envelope and martingale representation

The Snell envelope has a **Doob–Meyer decomposition**: $S_t = M_t - A_t$, where $M$ is a martingale and $A$ is an increasing process (the "local time" spent at the boundary). The optimal stopping time is when $A$ first increases — i.e., when the process hits the exercise region.

## 6. Numerical Methods

### 6.1 Binomial trees

The Cox–Ross–Rubinstein binomial tree approximates the optimal stopping problem by backward induction: at each node, compare the exercise value with the continuation value (expected discounted future value). This converges to the continuous-time solution.

### 6.2 Finite differences and penalty methods

For American options, finite-difference schemes solve the variational inequality. The **penalty method** adds a penalty for constraint violation:

$$
\partial_t V + \mathcal{A}V - rV + \rho\max(g - V, 0) = 0,

$$

with $\rho \to \infty$. Alternatively, the **Brennan–Schwartz** algorithm or **projected SOR** handles the constraint directly.

### 6.3 Longstaff–Schwartz (Monte Carlo)

For high-dimensional problems, the Longstaff–Schwartz method uses regression to estimate continuation values at each time step, then compares with exercise values. It converges to the Snell envelope but is computationally intensive.

## 7. Worked Examples

### 7.1 American put exercise boundary

For an American put with $K = 100$, $r = 0.05$, $\sigma = 0.2$, $T = 1$: the exercise boundary $S^*(t)$ is approximately $S^* \approx 80$ at $t = 0$, rising to $S^* \to 100$ as $t \to T$. Below $S^*$, exercise is optimal; above, continuation. The boundary is determined by the smooth-pasting condition.

### 7.2 Snell envelope for a simple claim

For a claim paying $g(X_t) = \max(X_t - K, 0)$ at any time $t \le T$, the Snell envelope is $S_t = \sup_{\tau \ge t} E[(X_\tau - K)^+ \mid \mathcal{F}_t]$. For GBM, this is the American call value — which equals the European call value when there are no dividends (early exercise is never optimal).

## 8. Summary

Optimal stopping is the problem of choosing the best time to stop a stochastic process. The Snell envelope — the smallest supermartingale dominating the payoff — is the value process; the optimal stopping time is the first hitting time of the exercise region. Free-boundary problems characterize the exercise region and boundary; smooth pasting determines the boundary location. Applications include American options, real options, and optimal entry/exit strategies. Numerical methods (binomial trees, finite differences, Monte Carlo) solve the problem in practice.

## 9. References

- Karatzas, I., & Shreve, S. E. (1998). *Methods of Mathematical Finance*. Springer.
- Øksendal, B. (2003). *Stochastic Differential Equations* (6th ed.). Springer.
- Revuz, D., & Yor, M. (1999). *Continuous Martingales and Brownian Motion* (3rd ed.). Springer.
- Shreve, S. E. (2004). *Stochastic Calculus for Finance II: Continuous-Time Models*. Springer.
