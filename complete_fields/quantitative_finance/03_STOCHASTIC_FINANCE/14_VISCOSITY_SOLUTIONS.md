---
title: Viscosity Solutions and Weak Solutions for Financial PDEs
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/03_STOCHASTIC_FINANCE/14_VISCOSITY_SOLUTIONS.md
document_type: document
last_reviewed: 2026-11-30
---
# Viscosity Solutions and Weak Solutions for Financial PDEs

## 1. Introduction

Many problems in mathematical finance lead to PDEs that cannot be solved classically — the coefficients may be discontinuous, the boundary conditions may be nonsmooth, or the solution may develop singularities (e.g., at expiry for options, or at exercise boundaries for American options). **Viscosity solutions** (Crandall–Lions 1983) provide a weak notion of solution that exists under very general conditions and coincides with classical solutions when they exist. They are the standard framework for pricing exotic options, solving HJB equations in stochastic control, and handling free-boundary problems. This chapter develops the theory of viscosity solutions, comparison principles, and their application to financial PDEs.

## 2. Motivation: Why Classical Solutions Fail

### 2.1 Examples of nonsmooth problems

- **American options:** the value function has a kink at the exercise boundary — not $C^1$.
- **Barrier options:** the payoff is discontinuous at the barrier.
- **HJB equations:** the optimal control may switch discontinuously, making the value function nonsmooth.
- **Degenerate diffusion:** when $\sigma(x) = 0$ at some points, the PDE degenerates (loses second-order terms).
- **Rough coefficients:** local volatility surfaces can have discontinuities or kinks.

In these cases, classical solutions (requiring $C^{1,2}$ regularity) may not exist, but the financial problem still has a well-defined answer. Viscosity solutions provide the right notion of "solution" for these problems.

### 2.2 The idea of viscosity solutions

The key insight: instead of requiring the solution to satisfy the PDE pointwise, we require it to satisfy the PDE in a **weak sense** — through test functions that touch the solution from above or below. A function $u$ is a viscosity solution if, whenever a smooth test function $\varphi$ touches $u$ from above at a point $x_0$, the PDE holds for $\varphi$ at $x_0$; similarly for test functions touching from below.

## 3. Definition of Viscosity Solutions

### 3.1 Second-order PDEs

Consider the PDE

$$
F(x, u, Du, D^2u) = 0,
$$

where $F$ is a function of position $x$, value $u$, gradient $Du$, and Hessian $D^2u$. A continuous function $u$ is a **viscosity subsolution** if for every smooth test function $\varphi$ such that $u - \varphi$ has a local maximum at $x_0$ (i.e., $\varphi$ touches $u$ from above),

$$
F(x_0, u(x_0), D\varphi(x_0), D^2\varphi(x_0)) \le 0.

$$

Similarly, $u$ is a **viscosity supersolution** if for every $\varphi$ such that $u - \varphi$ has a local minimum at $x_0$ (touches from below),

$$
F(x_0, u(x_0), D\varphi(x_0), D^2\varphi(x_0)) \ge 0.

$$

A **viscosity solution** is both a subsolution and a supersolution.

### 3.2 First-order PDEs (HJB)

For first-order PDEs (no $D^2u$ term), the definition is analogous with $D^2\varphi$ omitted. HJB equations are typically first-order in the control variable but second-order in the state (due to diffusion), so they require the full second-order definition.

### 3.3 Consistency and stability

Viscosity solutions are **consistent**: if $u$ is a classical $C^2$ solution, it is also a viscosity solution. They are **stable**: uniform limits of viscosity solutions are viscosity solutions — crucial for numerical approximation.

## 4. Key Theorems

### 4.1 Comparison principle

The **comparison principle** states that if $u$ is a subsolution and $v$ is a supersolution with $u \le v$ on the boundary, then $u \le v$ everywhere. This implies **uniqueness** of viscosity solutions. For financial PDEs, the comparison principle holds under standard conditions (proper $F$, bounded coefficients).

### 4.2 Existence

Viscosity solutions exist under very general conditions — essentially whenever the stochastic control problem or stopping problem has a finite value. The Perron method constructs the solution as the supremum of subsolutions.

### 4.3 Convergence of numerical schemes

The **Barles–Souganidis theorem** (1991) proves that monotone, consistent, stable numerical schemes converge to the viscosity solution. This is the theoretical foundation for finite-difference methods for American options, HJB equations, and free-boundary problems.

## 5. Applications in Finance

### 5.1 American options

The American option value $V(t,S)$ satisfies the variational inequality

$$
\max\bigl(\partial_t V + \mathcal{A}V - rV,\ g(S) - V\bigr) = 0,

$$

where $\mathcal{A}$ is the risk-neutral generator and $g$ is the exercise payoff. This is a **free-boundary problem**: the exercise boundary $S^*(t)$ is unknown and must be determined as part of the solution. Viscosity solution theory provides existence, uniqueness, and convergence of numerical schemes (e.g., the penalty method, projected SOR).

### 5.2 HJB equations in stochastic control

The HJB equation for stochastic control is a nonlinear PDE:

$$
\partial_t V + \sup_u\bigl\{f(x,u) + b(x,u)V_x + \frac12\sigma^2(x,u)V_{xx}\bigr\} = 0.

$$

The supremum makes the equation nonlinear (and possibly non-smooth). Viscosity solutions handle the case where the optimal control is discontinuous or the value function has kinks.

### 5.3 Obstacle problems

American options and real options are **obstacle problems**: the value function must stay above the exercise payoff (the obstacle), and the PDE holds only where $V > g$. Viscosity solutions provide the right framework for these problems.

### 5.4 Transaction costs and singular control

With transaction costs, the HJB equation becomes a **variational inequality** with gradient constraints:

$$
\max\bigl(\partial_t V + \mathcal{A}V - rV,\ \pm V_x - \text{cost}\bigr) = 0,

$$

which is a singular control problem. Viscosity solutions handle the nonsmoothness.

## 6. Numerical Methods

### 6.1 Finite differences

Standard finite-difference schemes (implicit, Crank–Nicolson) solve the PDE numerically. For American options, the **penalty method** adds a penalty term for constraint violation:

$$
\partial_t V + \mathcal{A}V - rV + \rho\max(g - V, 0) = 0,

$$

with $\rho \to \infty$ approximating the constraint. This converges to the viscosity solution.

### 6.2 Policy iteration for HJB

For HJB equations, **policy iteration** (Howard's algorithm) alternates between solving a linear PDE (for fixed control) and updating the control. This converges to the viscosity solution under standard conditions.

### 6.3 Monte Carlo with regression

For high-dimensional problems, Monte Carlo methods (Longstaff–Schwartz) avoid the curse of dimensionality but converge slowly. They are consistent with viscosity solutions in the limit.

## 7. Worked Examples

### 7.1 American put as obstacle problem

For an American put with strike $K = 100$, the obstacle is $g(S) = (100 - S)^+$. The value function $V(t,S) \ge g(S)$ for all $S$, with equality in the exercise region (low $S$). The free boundary $S^*(t)$ separates exercise (below) from continuation (above). Viscosity solution theory guarantees a unique solution and convergence of finite-difference schemes.

### 7.2 HJB for Merton's problem

The HJB equation for Merton's portfolio problem is

$$
0 = \sup_{c,\pi}\Bigl\{U(c) + [rX + \pi(\mu-r)X - c]V_X + \frac12\pi^2\sigma^2 X^2 V_{XX} - \rho V\Bigr\}.

$$

The optimal controls $c^*, \pi^*$ are found by maximizing the expression. The value function $V$ is $C^2$ in the interior but may have kinks at boundaries — viscosity solutions handle this.

## 8. Summary

Viscosity solutions provide a weak but powerful notion of solution for financial PDEs that may be nonsmooth, degenerate, or have free boundaries. They exist under very general conditions, satisfy comparison principles (uniqueness), and are the limit of monotone numerical schemes. They are the standard framework for American options, HJB equations in stochastic control, obstacle problems, and singular control. The Barles–Souganidis theorem guarantees convergence of finite-difference methods to the viscosity solution.

## 9. References

- Barles, G., & Souganidis, P. E. (1991). "Convergence of Approximation Schemes for Fully Nonlinear Second Order Equations." *Asymptotic Analysis* 4(3), 271–283.
- Crandall, M. G., & Lions, P.-L. (1983). "Viscosity Solutions of Hamilton–Jacobi Equations." *Transactions of the American Mathematical Society* 277(1), 1–42.
- Fleming, W. H., & Soner, H. M. (2006). *Controlled Markov Processes and Viscosity Solutions* (2nd ed.). Springer.
- Karatzas, I., & Shreve, S. E. (1998). *Methods of Mathematical Finance*. Springer.
- Øksendal, B. (2003). *Stochastic Differential Equations* (6th ed.). Springer.
