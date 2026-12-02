---
title: "Reflected SDEs, SDEs with Jumps, and Constrained Diffusions"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/03_STOCHASTIC_FINANCE/16_REFLECTED_SDE_JUMPS.md
document_type: document
last_reviewed: 2026-11-30
---
# Reflected SDEs, SDEs with Jumps, and Constrained Diffusions

## 1. Introduction

Standard SDEs describe unconstrained diffusion processes. In finance, however, many quantities are constrained: interest rates and variances must be nonnegative, prices cannot go below zero, and some processes are reflected at boundaries (e.g., variance at zero, exchange rates at central parity). **Reflected SDEs** handle boundary constraints by adding a reflection term (local time) that pushes the process back into the domain. **SDEs with jumps** extend the framework to discontinuous processes. This chapter develops both, with applications to interest rate models, stochastic volatility, and constrained processes.

## 2. Reflected SDEs

### 2.1 Motivation

Consider the CIR process $dv = \kappa(\theta - v)dt + \xi\sqrt{v}dW$. The square-root diffusion coefficient $\sqrt{v}$ is only defined for $v \ge 0$; if $v$ reaches 0, the process must be defined there. When the Feller condition $2\kappa\theta \ge \xi^2$ holds, 0 is an entrance boundary (the process never reaches it); when violated, 0 is attainable and the process must be **reflected** or defined by a boundary condition.

Similarly, interest rates in Vasicek can go negative (Gaussian), which is sometimes acceptable but often not; models like CIR keep rates nonnegative by construction.

### 2.2 Definition

A **reflected SDE** on a domain $D \subset \mathbb{R}^d$ (typically $[0,\infty)$ or a half-space) is

$$
X_t = x + \int_0^t b(X_s)ds + \int_0^t \sigma(X_s)dW_s + L_t,

$$

where $L_t$ is a **regulator** or **local time** process that keeps $X_t$ in $D$. For $D = [0,\infty)$, $L_t$ is a nondecreasing process that increases only when $X_t = 0$:

$$
L_t = \int_0^t \mathbf{1}_{\{X_s = 0\}}dL_s, \qquad X_t \ge 0.

$$

The regulator is minimal — it only pushes when necessary.

### 2.3 Skorokhod problem

The **Skorokhod problem** asks: given an unconstrained process $Y_t$, find the minimal regulator $L_t$ such that $X_t = Y_t + L_t$ stays in $D$. For $D = [0,\infty)$, the solution is explicit:

$$
L_t = -\inf_{0 \le s \le t} Y_s \wedge 0, \qquad X_t = Y_t - \inf_{0 \le s \le t} Y_s \wedge 0.

$$

This is the **reflection map** — it reflects the path at 0. For more complex domains (e.g., cones, polyhedra), the Skorokhod problem is more involved but has been solved under general conditions (Lions–Sznitman, Tanaka).

### 2.4 Examples in finance

- **CIR variance at zero:** when the Feller condition fails, the variance process is reflected at 0.
- **Interest rates:** some short-rate models (e.g., reflected Brownian motion for rates) use reflection to keep rates nonnegative.
- **Stochastic volatility with absorption:** some models absorb variance at 0 rather than reflect.
- **Queueing and inventory:** reflected Brownian motion models queue lengths and inventory levels.

## 3. SDEs with Jumps

### 3.1 SDE with Poisson jumps

An SDE with jumps has the form

$$
dX_t = b(X_t)dt + \sigma(X_t)dW_t + \int_{\mathbb{R}} \gamma(X_{t-}, z)\,N(dt,dz),

$$

where $N(dt,dz)$ is a Poisson random measure with intensity $dt\,\nu(dz)$ and $\gamma(x,z)$ is the jump size as a function of state $x$ and mark $z$. The integral is over all jump sizes; for finite activity, it reduces to a sum over jump times.

### 3.2 Itô's formula with jumps

For $f \in C^2$ and $X$ an Itô process with jumps,

$$
f(X_t) = f(X_0) + \int_0^t f'(X_{s-})dX_s + \frac12\int_0^t f''(X_{s-})d[X^c]_s + \sum_{s \le t}\bigl[f(X_s) - f(X_{s-}) - f'(X_{s-})\Delta X_s\bigr].

$$

The jump term accounts for the discontinuity: when $X$ jumps from $X_{s-}$ to $X_s = X_{s-} + \Delta X_s$, $f$ changes by $f(X_s) - f(X_{s-})$, which differs from the linear approximation $f'(X_{s-})\Delta X_s$ by the second-order term.

### 3.3 Existence and uniqueness

SDEs with jumps have unique strong solutions under Lipschitz conditions on $b, \sigma, \gamma$ (similar to continuous SDEs). For jump-diffusions with finite activity, the solution is constructed by alternating between diffusion (between jumps) and jump (at jump times). For infinite activity (Lévy-driven SDEs), more care is needed but existence holds under integrability conditions on $\gamma$.

### 3.4 Examples in finance

- **Merton jump-diffusion:** $dS/S = (r-q-\lambda k)dt + \sigma dW + (e^Y - 1)dN$.
- **Stochastic volatility with jumps:** $dS/S = \sqrt{v}dW_1 + (e^Y-1)dN$, $dv = \kappa(\theta-v)dt + \xi\sqrt{v}dW_2$.
- **Affine jump-diffusions:** state variables follow affine jump-diffusions, enabling transform pricing.
- **Rough volatility with jumps:** Volterra SDEs with jump terms — an active research area.

## 4. Constrained and Reflected Processes in Finance

### 4.1 Nonnegative interest rates

The CIR model keeps rates nonnegative by construction (square-root diffusion). The Vasicek model allows negative rates (Gaussian). Some models (e.g., reflected Brownian motion for rates) use reflection to enforce nonnegativity while allowing more flexible dynamics.

### 4.2 Variance processes

Heston and CIR variance processes are Feller on $[0,\infty)$ — they can touch 0 but not go below. When the Feller condition fails, reflection or absorption is needed. The boundary behavior affects option prices near expiry.

### 4.3 Constrained portfolio weights

Portfolio weights are constrained (no short selling, leverage limits). These constraints lead to **singular control** problems where the optimal strategy involves trading only at boundaries — the HJB equation becomes a variational inequality.

## 5. Numerical Methods

### 5.1 Euler scheme for reflected SDEs

The Euler scheme for reflected SDEs projects the unconstrained Euler step onto the domain:

$$
X_{t+\Delta} = \max\bigl(0,\ X_t + b(X_t)\Delta + \sigma(X_t)\Delta W\bigr),

$$

for $D = [0,\infty)$. This converges weakly but not strongly (the reflection introduces a boundary layer).

### 5.2 SDEs with jumps

For SDEs with jumps, the Euler scheme adds jump terms:

$$
X_{t+\Delta} = X_t + b(X_t)\Delta + \sigma(X_t)\Delta W + \sum_{i=1}^{N_\Delta} \gamma(X_{t_i-}, z_i),

$$

where $N_\Delta$ is the number of jumps in $[t, t+\Delta]$. For finite activity, this is straightforward; for infinite activity, the jump integral must be truncated or approximated.

## 6. Worked Examples

### 6.1 Reflected Brownian motion

For $dX = dW + dL$ on $[0,\infty)$ with $X_0 = 0$: the solution is $X_t = |W_t|$ — reflected Brownian motion is the absolute value of Brownian motion. The regulator is $L_t = -\min(0, \min_{s\le t}W_s)$, the running minimum of $W$.

### 6.2 CIR at zero

For CIR with $\kappa = 1$, $\theta = 0.01$, $\sigma = 0.3$, Feller condition $2(1)(0.01) = 0.02 < 0.09 = \sigma^2$ — violated. The variance can reach 0. At 0, the drift is $\kappa\theta = 0.01 > 0$, pushing it back up — the process is reflected (or has an entrance boundary in the Feller sense). Simulation requires care near 0 (e.g., absorption or reflection scheme).

## 7. Summary

Reflected SDEs handle boundary constraints via a regulator (local time) that keeps the process in its domain — essential for nonnegative rates and variances. SDEs with jumps extend the framework to discontinuous processes, with Itô's formula acquiring a jump correction term. Together, they provide the mathematical tools for modeling constrained and discontinuous financial quantities. Numerical methods (Euler with projection, jump-augmented schemes) handle both in practice.

## 8. References

- Ikeda, N., & Watanabe, S. (1989). *Stochastic Differential Equations and Diffusion Processes* (2nd ed.). North-Holland.
- Karatzas, I., & Shreve, S. E. (1991). *Brownian Motion and Stochastic Calculus* (2nd ed.). Springer.
- Lions, P.-L., & Sznitman, A.-S. (1984). "Stochastic Differential Equations with Reflecting Boundary Conditions." *Communications on Pure and Applied Mathematics* 37(4), 511–537.
- Øksendal, B. (2003). *Stochastic Differential Equations* (6th ed.). Springer.
- Protter, P. (2005). *Stochastic Integration and Differential Equations* (2nd ed.). Springer.
