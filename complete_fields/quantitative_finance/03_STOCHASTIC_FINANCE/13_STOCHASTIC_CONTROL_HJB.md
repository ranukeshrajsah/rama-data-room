---
title: "Stochastic Control and Hamilton–Jacobi–Bellman Equations"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/03_STOCHASTIC_FINANCE/13_STOCHASTIC_CONTROL_HJB.md
document_type: document
last_reviewed: 2026-11-30
---
# Stochastic Control and Hamilton–Jacobi–Bellman Equations

## 1. Introduction

**Stochastic control** is the mathematical framework for sequential decision-making under uncertainty — choosing actions over time to optimize an objective when the state evolves stochastically. In finance, it underpins **optimal portfolio selection** (Merton's problem), **optimal stopping** (American options, real options), **utility maximization**, and **equilibrium asset pricing**. The central tool is the **Hamilton–Jacobi–Bellman (HJB) equation**, a nonlinear PDE that characterizes the value function. This chapter develops stochastic control theory, the HJB equation, verification theorems, and applications to portfolio optimization and option pricing.

## 2. Problem Formulation

### 2.1 Controlled diffusion

Consider a state process $X_t$ controlled by an action $u_t \in U$:

$$
dX_t = b(X_t, u_t)\,dt + \sigma(X_t, u_t)\,dW_t,

$$

where $W_t$ is Brownian motion, $b$ is the drift, $\sigma$ is the volatility, and $U$ is the set of admissible controls. The controller chooses $u_t$ (possibly depending on $X_t$ and time $t$) to maximize an expected payoff:

$$
V(x) = \sup_{u \in \mathcal{U}} E\Bigl[\int_0^T f(X_t, u_t)\,dt + g(X_T) \Bigr],

$$

where $f$ is the running payoff (e.g., consumption, dividends) and $g$ is the terminal payoff (e.g., bequest, liquidation value).

### 2.2 Value function

The **value function** $V(x)$ is the supremum over all admissible controls. It satisfies the **dynamic programming principle**: for any stopping time $\tau$,

$$
V(x) = \sup_u E\Bigl[\int_0^\tau f(X_t,u_t)dt + V(X_\tau)\Bigr].

$$

This principle is the foundation of the HJB equation.

## 3. The HJB Equation

### 3.1 Derivation

Applying Itô's formula to $V(X_t)$ and using the dynamic programming principle yields the **HJB equation**:

$$
0 = \sup_{u \in U}\Bigl\{ f(x,u) + b(x,u)\partial_x V + \frac12\sigma^2(x,u)\partial_{xx}V + \partial_t V \Bigr\},
$$

with terminal condition $V(T,x) = g(x)$. The supremum is over the control $u$ at each state $x$ — the optimal control $u^*(x)$ is the maximizer of the expression inside the braces.

### 3.2 Interpretation

The HJB equation balances:

- $f(x,u)$: immediate payoff rate.
- $b(x,u)\partial_x V$: expected change in value due to drift.
- $\frac12\sigma^2(x,u)\partial_{xx}V$: expected change due to diffusion (convexity).
- $\partial_t V$: time decay.

The optimal control maximizes the sum — trading off immediate payoff against future value.

### 3.3 Verification theorem

If a $C^{1,2}$ function $V$ satisfies the HJB equation and the boundary conditions, and the optimal control $u^*(x)$ is admissible, then $V$ is the value function and $u^*$ is optimal. This is the **verification theorem** — it converts the stochastic control problem into a PDE problem.

## 4. Applications in Finance

### 4.1 Merton's portfolio problem

The classic problem: an investor with wealth $X_t$ chooses portfolio weight $\pi_t$ (fraction in risky asset) and consumption $c_t$ to maximize expected utility:

$$
dX_t = [rX_t + \pi_t(\mu - r)X_t - c_t]dt + \pi_t\sigma X_t dW_t,
$$

$$
\max E\Bigl[\int_0^T e^{-\rho t}U(c_t)dt + e^{-\rho T}U(X_T)\Bigr].

$$

The HJB equation is

$$
0 = \sup_{c,\pi}\Bigl\{ e^{-\rho t}U(c) + [rX + \pi(\mu-r)X - c]V_X + \frac12\pi^2\sigma^2 X^2 V_{XX} - \rho V \Bigr\}.

$$

The optimal portfolio weight is $\pi^* = \frac{\mu - r}{\gamma\sigma^2}$ (for CRRA utility $U(c) = c^{1-\gamma}/(1-\gamma)$) — the famous **Merton share**, independent of wealth.

### 4.2 Optimal stopping and American options

American options are optimal stopping problems: the holder chooses when to exercise. The value function satisfies a **variational inequality** (not a PDE):

$$
\max\bigl(\partial_t V + \mathcal{A}V - rV,\ g - V\bigr) = 0,
$$

where $g$ is the exercise payoff. The option is exercised when $V = g$ (the exercise region) and held when $V > g$ (the continuation region). The boundary between regions is the **free boundary** — see the chapter on optimal stopping.

### 4.3 Utility maximization and equilibrium

In continuous-time equilibrium models (Harrison–Kreps, Duffie–Huang), agents optimize expected utility, and equilibrium prices are determined by the aggregate demand. The HJB equation characterizes each agent's optimal strategy; equilibrium is found by market clearing.

### 4.4 Real options

Real options (investment timing, abandonment, expansion) are optimal stopping or optimal switching problems. The HJB equation (or variational inequality for switching) determines the optimal exercise boundaries.

## 5. Numerical Solution of HJB Equations

### 5.1 Finite differences

The HJB equation is a nonlinear PDE. Standard finite-difference schemes (implicit, Crank–Nicolson) solve it by iterating: at each time step, solve the linear PDE for a given control, then update the control to maximize. This is the **policy iteration** or **Howard's algorithm**.

### 5.2 Policy iteration

1. Start with a guess for the control $u^{(0)}$.
2. Solve the linear PDE $\partial_t V + \mathcal{L}^{u^{(k)}}V + f^{u^{(k)}} = 0$ for $V^{(k)}$.
3. Update the control: $u^{(k+1)}(x) = \arg\max_u \{f(x,u) + \mathcal{L}^u V^{(k)}\}$.
4. Repeat until convergence.

This converges quadratically for many problems and is the standard method for solving HJB equations numerically.

### 5.3 Monte Carlo and regression

For high-dimensional problems, Monte Carlo methods (Longstaff–Schwartz for American options) or regression-based methods approximate the value function without solving the PDE.

## 6. Extensions

### 6.1 Jump-diffusion control

When the state has jumps, the HJB equation includes an integral term:

$$
0 = \sup_u\Bigl\{ f + bV_x + \frac12\sigma^2 V_{xx} + \lambda\int (V(x+y) - V(x))F(dy) \Bigr\}.

$$

The integral term makes the equation **nonlocal** — the value at $x$ depends on values at all $x+y$ — requiring special numerical methods.

### 6.2 Constrained controls

When controls are constrained (e.g., no short selling, transaction costs), the HJB equation becomes a **variational inequality** or includes Lagrange multipliers. Transaction costs lead to **singular control** problems where the optimal strategy involves trading only at boundaries.

### 6.3 Mean-field games

In large populations of interacting agents, stochastic control becomes a **mean-field game**: each agent's control depends on the distribution of all agents' states. The HJB equation is coupled with a Fokker–Planck equation for the distribution — a system of PDEs.

## 7. Worked Examples

### 7.1 Merton share calculation

For $\mu - r = 0.06$, $\sigma = 0.2$, $\gamma = 3$ (relative risk aversion): the Merton share is

$$
\pi^* = \frac{0.06}{3 \times 0.04} = \frac{0.06}{0.12} = 0.5.

$$

The investor holds 50% in the risky asset — a reasonable allocation for moderate risk aversion.

### 7.2 HJB for a simple stopping problem

For an American put with payoff $(K - S)^+$, the HJB variational inequality is

$$
\max\bigl(\partial_t V + \mathcal{A}V - rV,\ (K-S) - V\bigr) = 0,
$$

where $\mathcal{A}$ is the Black–Scholes generator. The exercise boundary $S^*(t)$ is where $V = K - S$; below it, exercise is optimal.

## 8. Summary

Stochastic control provides the mathematical framework for sequential decision-making under uncertainty. The HJB equation — a nonlinear PDE involving the infinitesimal generator — characterizes the value function and optimal control. Verification theorems connect the PDE solution to the stochastic problem. Applications include Merton's portfolio problem, American options, utility maximization, real options, and equilibrium pricing. Numerical solution via policy iteration or Monte Carlo is standard in practice.

## 9. References

- Fleming, W. H., & Soner, H. M. (2006). *Controlled Markov Processes and Viscosity Solutions* (2nd ed.). Springer.
- Fleming, W. H., & Rishel, R. W. (1975). *Deterministic and Stochastic Optimal Control*. Springer.
- Karatzas, I., & Shreve, S. E. (1998). *Methods of Mathematical Finance*. Springer.
- Merton, R. C. (1971). "Optimum Consumption and Portfolio Rules in a Continuous-Time Model." *Journal of Economic Theory* 3(4), 373–413.
- Øksendal, B. (2003). *Stochastic Differential Equations* (6th ed.). Springer.
