---
title: "Markov Processes, Generators, and Feller Processes"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/03_STOCHASTIC_FINANCE/12_MARKOV_GENERATORS_FELLER.md
document_type: document
last_reviewed: 2026-11-30
---
# Markov Processes, Generators, and Feller Processes

## 1. Introduction

The theory of Markov processes provides the mathematical foundation for stochastic modeling in finance. A **Markov process** is one where the future depends only on the present, not the past — the mathematical formalization of the "memoryless" property. The **infinitesimal generator** is the operator that encodes the local dynamics of a Markov process, generalizing the drift and diffusion coefficients of SDEs to a broad class of processes including jump processes and diffusions. **Feller processes** are a subclass with nice regularity properties (continuity of the semigroup, positive maximum principle) that make them particularly tractable for PDE methods. This chapter develops these concepts and their applications to financial modeling.

## 2. Markov Processes

### 2.1 Definition

A stochastic process $X_t$ is **Markov** if for any bounded measurable function $f$ and times $s < t$,

$$
E[f(X_t) \mid \mathcal{F}_s] = E[f(X_t) \mid X_s],
$$

i.e., the conditional expectation depends only on the current state $X_s$, not the entire history $\mathcal{F}_s$. Equivalently, the transition probabilities satisfy the **Chapman–Kolmogorov equation**:

$$
P(X_{t+s} \in A \mid X_0 = x) = \int P(X_s \in dy \mid X_0 = x)\,P(X_{t+s} \in A \mid X_0 = y).

$$

### 2.2 Examples

- **Brownian motion:** Markov, strong Markov, continuous paths.
- **Poisson process:** Markov, pure jump, independent increments.
- **Lévy processes:** Markov (since increments are independent), càdlàg paths.
- **Geometric Brownian motion:** Markov (as a function of $\log S$).
- **Ornstein–Uhlenbeck:** Markov, mean-reverting.
- **Heston variance:** Markov (as a function of $(\log S, v)$).
- **Rough volatility:** **not Markov** — the Volterra kernel introduces memory, requiring the forward variance curve as state.

### 2.3 The Markov property and finance

The Markov property is the mathematical basis for **dynamic programming** in finance: optimal stopping, optimal control, and equilibrium pricing all rely on the Markov property to reduce the state space to the current state variables. When a model is non-Markovian (e.g., rough volatility), one must augment the state space (e.g., with the forward variance curve) to restore Markovianity.

## 3. The Infinitesimal Generator

### 3.1 Definition

The **infinitesimal generator** $\mathcal{A}$ of a Markov process $X_t$ is defined on a domain $\mathcal{D}(\mathcal{A})$ by

$$
\mathcal{A}f(x) = \lim_{t\downarrow0}\frac{E_x[f(X_t)] - f(x)}{t},
$$

for functions $f$ where the limit exists. The generator encodes the local dynamics: drift, diffusion, and jump intensities.

### 3.2 Generator of key processes

- **Brownian motion with drift:** $dX = \mu dt + \sigma dW$ has $\mathcal{A}f = \mu f' + \frac12\sigma^2 f''$.
- **Itô diffusion:** $dX = b(X)dt + \sigma(X)dW$ has $\mathcal{A}f = bf' + \frac12\sigma^2 f''$.
- **Poisson process with rate $\lambda$:** $\mathcal{A}f(x) = \lambda(f(x+1) - f(x))$.
- **Compound Poisson with jump distribution $F$:** $\mathcal{A}f(x) = \lambda\int (f(x+y) - f(x))F(dy)$.
- **General jump-diffusion:**
  $$
  \mathcal{A}f = bf' + \frac12\sigma^2 f'' + \lambda\int (f(x+y) - f(x))F(dy).
  $$
- **Lévy process:** $\mathcal{A}f(x) = \gamma f'(x) + \frac12\sigma^2 f''(x) + \int (f(x+y) - f(x) - yf'(x)\mathbf{1}_{|y|<1})\nu(dy)$.

### 3.3 The generator and PDEs

The generator is the link between stochastic processes and PDEs. The **backward Kolmogorov equation** for $u(t,x) = E[f(X_T) \mid X_t = x]$ is

$$
\partial_t u + \mathcal{A}u = 0, \qquad u(T,x) = f(x).

$$

For option pricing, $u$ is the option price and $\mathcal{A}$ is the risk-neutral generator. For American options, the variational inequality replaces the PDE.

### 3.4 The adjoint generator and Fokker–Planck

The **adjoint** $\mathcal{A}^*$ acts on probability densities and gives the **forward Kolmogorov (Fokker–Planck) equation**:

$$
\partial_t p = \mathcal{A}^* p,
$$

which describes the evolution of the probability density of $X_t$. For diffusion processes, this is the familiar Fokker–Planck PDE.

## 4. Feller Processes

### 4.1 Definition

A **Feller process** is a Markov process whose transition semigroup $P_t f(x) = E_x[f(X_t)]$ maps $C_0$ (continuous functions vanishing at infinity) into itself and is strongly continuous:

$$
\lim_{t\downarrow0} \|P_t f - f\|_\infty = 0 \quad \text{for all } f \in C_0.
$$

### 4.2 Key properties

- **Positive maximum principle:** $\mathcal{A}f(x) \le 0$ whenever $f$ has a maximum at $x$ — ensures the generator corresponds to a positive semigroup.
- **Hille–Yosida theorem:** the generator of a Feller process is a closed, densely defined operator satisfying the positive maximum principle; conversely, any such operator generates a Feller semigroup.
- **Boundary behavior:** Feller processes can have boundaries that are absorbing, reflecting, or entrance — controlled by the generator's behavior near the boundary.

### 4.3 Examples

- **Brownian motion:** Feller on $\mathbb{R}$.
- **CIR variance:** Feller on $[0,\infty)$ — the boundary at 0 is attainable but reflecting (when Feller condition holds) or entrance (when it fails).
- **Heston variance:** Feller on $[0,\infty)$ — same boundary behavior as CIR.
- **Poisson process:** Feller on $\mathbb{Z}_+$.
- **Stable process:** Feller on $\mathbb{R}$.

### 4.4 Financial relevance

Feller processes are important because:

- **Boundary conditions:** variance processes (CIR, Heston) are Feller on $[0,\infty)$; the boundary at 0 affects option prices near expiry.
- **PDE methods:** Feller processes have well-posed backward equations, enabling finite-difference pricing.
- **Martingale problems:** Feller processes are characterized by martingale problems (Stroock–Varadhan), providing a rigorous framework for SDEs with irregular coefficients.

## 5. Generators in Finance

### 5.1 Risk-neutral generator

Under the risk-neutral measure $\mathbb{Q}$, the asset price $S_t$ is a semimartingale with generator $\mathcal{A}^{\mathbb{Q}}$. The option price $C(t,S) = E^{\mathbb{Q}}[e^{-r(T-t)}(S_T-K)^+ \mid S_t = S]$ solves

$$
\partial_t C + \mathcal{A}^{\mathbb{Q}}C - rC = 0,
$$

which is the Black–Scholes PDE for GBM, the Heston PDE for stochastic volatility, etc.

### 5.2 Infinitesimal portfolio theory

The generator is used in **continuous-time portfolio theory** (Karatzas–Shreve): the wealth process $V_t$ has generator $\mathcal{A}V$, and optimal portfolios solve a stochastic control problem involving $\mathcal{A}$.

### 5.3 Generator for jump processes

For jump-diffusions, the generator includes the jump term:

$$
\mathcal{A}f(x) = bf'(x) + \frac12\sigma^2 f''(x) + \lambda\int (f(x+y) - f(x))F(dy),
$$

which is a **nonlocal** operator — the value at $x$ depends on values at all $x+y$. This makes PDE methods for jump models harder (integral terms require special discretization).

## 6. Worked Examples

### 6.1 CIR generator and bond pricing

For CIR $dr = \kappa(\theta - r)dt + \sigma\sqrt{r}dW$, the generator is

$$
\mathcal{A}f(r) = \kappa(\theta - r)f'(r) + \frac12\sigma^2 r f''(r).

$$

The bond price $P(t,r,T) = E[e^{-\int_t^T r_s ds} \mid r_t = r]$ solves $\partial_t P + \mathcal{A}P - rP = 0$ with $P(T,r,T) = 1$. The affine ansatz $P = e^{A(t,T) - B(t,T)r}$ reduces this to Riccati ODEs for $A$ and $B$.

### 6.2 Boundary at zero for CIR

The CIR process has boundary at $r = 0$. The Feller condition $2\kappa\theta \ge \sigma^2$ determines whether 0 is attainable. If satisfied, 0 is an **entrance** boundary (the process can start at 0 but never reaches it); if violated, 0 is **regular** (attainable and reflecting). This affects bond prices near $r = 0$.

## 7. Summary

Markov processes provide the probabilistic foundation for stochastic finance. The infinitesimal generator encodes local dynamics and links processes to PDEs via backward and forward equations. Feller processes have the regularity properties needed for rigorous PDE methods and boundary analysis. Together, these concepts underpin option pricing, term structure modeling, credit risk, and portfolio optimization.

## 8. References

- Ethier, S. N., & Kurtz, T. G. (1986). *Markov Processes: Characterization and Convergence*. Wiley.
- Karatzas, I., & Shreve, S. E. (1991). *Brownian Motion and Stochastic Calculus* (2nd ed.). Springer.
- Øksendal, B. (2003). *Stochastic Differential Equations* (6th ed.). Springer.
- Protter, P. (2005). *Stochastic Integration and Differential Equations* (2nd ed.). Springer.
- Stroock, D. W., & Varadhan, S. R. S. (1979). *Multidimensional Diffusion Processes*. Springer.
