---
title: Affine Processes and Transform Methods in Finance
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/03_STOCHASTIC_FINANCE/11_AFFINE_PROCESSES.md
document_type: document
last_reviewed: 2026-11-30
---
# Affine Processes and Transform Methods in Finance

## 1. Introduction

**Affine processes** are a class of Markov processes whose characteristic functions and Laplace transforms have an exponential-affine form in the state variables. This property — discovered and exploited systematically by Duffie, Pan, and Singleton (2000) — makes affine processes extraordinarily tractable for derivative pricing: bond prices, option prices, and credit derivatives all reduce to solving ordinary or partial differential equations rather than high-dimensional integrals. Affine processes underpin the vast majority of term-structure models (Vasicek, CIR, Hull–White, Heston) and credit risk models. This chapter develops the theory of affine processes, the transform formulas, and their applications.

## 2. Definition and Characterization

### 2.1 Definition

A Markov process $X_t$ on state space $\mathbb{R}^d$ (or a subset) is **affine** if its transition semigroup has the form

$$
E\bigl[e^{u'X_T} \mid X_t = x\bigr] = \exp\bigl(\phi(T-t,u) + \psi(T-t,u)'x\bigr),
$$

for all $u$ in some domain, where $\phi$ and $\psi$ are deterministic functions of time and $u$ (not of $x$). The key property: the log-transform is **affine** (linear plus constant) in the state $x$.

### 2.2 Equivalent characterization

Duffie, Filipović, and Schachermayer (2003) proved that a Markov process is affine iff its infinitesimal generator $\mathcal{A}$ maps exponentials to exponentials:

$$
\mathcal{A}e^{u'x} = e^{u'x}\bigl(F(u) + G(u)'x\bigr),
$$

for some functions $F: \mathbb{R}^d \to \mathbb{R}$ and $G: \mathbb{R}^d \to \mathbb{R}^d$. This is the **affine generator** condition.

### 2.3 Examples of affine processes

- **Brownian motion:** $dX = \sigma dW$ — trivially affine.
- **Ornstein–Uhlenbeck (Vasicek):** $dX = \kappa(\theta - X)dt + \sigma dW$ — affine.
- **CIR (square-root):** $dv = \kappa(\theta - v)dt + \xi\sqrt{v}dW$ — affine in $v$ (the drift and diffusion are affine in $v$).
- **Heston variance:** the variance process is affine; the joint $(\log S, v)$ process is affine.
- **Lévy processes:** $X_t = \gamma t + \sigma W_t + \sum Y_i$ — affine with $\phi$ linear in $t$.
- **Affine jump-diffusions:** any jump-diffusion with affine drift, diffusion, and jump compensator.

### 2.4 Non-affine examples

- **CEV model:** $dS = \sigma S^\beta dW$ with $\beta \ne 1/2$ — not affine unless $\beta = 1/2$ (CIR) or $\beta = 1$ (GBM).
- **Local volatility:** $\sigma(S,t)$ deterministic — not affine in general.
- **Rough volatility:** Volterra processes are not affine in the classical sense (though rough Heston has a fractional Riccati equation that is affine-like).







## 3. Transform Formulas

### 3.1 The Riccati equations

For an affine process, the functions $\phi$ and $\psi$ satisfy **Riccati equations** — systems of ODEs. For a one-factor model:

$$
\partial_\tau \psi(\tau,u) = F(\psi(\tau,u)), \qquad \partial_\tau \phi(\tau,u) = G(\psi(\tau,u)),
$$

with initial conditions $\psi(0,u) = u$, $\phi(0,u) = 0$. For multi-factor models, $\psi$ is a vector satisfying a system of Riccati equations.

### 3.2 Bond pricing

For an affine term structure model where the short rate is $r_t = r(X_t) = \delta_0 + \delta'X_t$ (affine in the state), the bond price is

$$
P(t,T) = E_t\Bigl[e^{-\int_t^T r_s ds}\Bigr] = \exp\bigl(\phi(T-t) + \psi(T-t)'X_t\bigr),
$$

where $\phi, \psi$ solve Riccati equations with $u = -\delta$ (the negative of the short-rate loading). For Vasicek and CIR, these have closed-form solutions.

### 3.3 Option pricing

For affine models, European option prices can be computed by Fourier inversion of the characteristic function. The Heston model is the canonical example: the characteristic function of $\log S_T$ is exponential-affine in $v_t$, and the Riccati equations have closed-form solutions.

## 4. Applications in Finance

### 4.1 Term structure models

Affine models dominate fixed income:

- **Vasicek:** Gaussian, allows negative rates, closed-form bond prices.
- **CIR:** nonnegative rates, closed-form bond prices, noncentral chi-squared transition density.
- **Hull–White:** time-dependent mean reversion, fits the initial yield curve exactly.
- **Duffie–Kan:** multi-factor affine models for the yield curve.

### 4.2 Stochastic volatility

The Heston model is affine in $(\log S, v)$: the characteristic function is exponential-affine in $v_0$, enabling fast Fourier pricing. Extensions (Heston with jumps, time-dependent parameters) preserve affinity.

### 4.3 Credit risk

Affine credit models (e.g., Duffie–Singleton, Lando) model default intensity as an affine function of state variables, giving closed-form credit spread and CDS option prices.

### 4.4 Commodity models

Affine models for commodity prices with stochastic convenience yield (e.g., Schwartz) allow closed-form futures and option prices.

## 5. Worked Examples

### 5.1 CIR bond price

For the CIR model $dr = \kappa(\theta - r)dt + \sigma\sqrt{r}dW$, the bond price is

$$
P(t,T) = A(t,T)e^{-B(t,T)r_t},
$$

where

$$
B(t,T) = \frac{2(e^{\gamma(T-t)} - 1)}{(\gamma + \kappa)(e^{\gamma(T-t)} - 1) + 2\gamma}, \qquad
A(t,T) = \Bigl(\frac{2\gamma e^{(\kappa+\gamma)(T-t)/2}}{(\gamma + \kappa)(e^{\gamma(T-t)} - 1) + 2\gamma}\Bigr)^{2\kappa\theta/\sigma^2},
$$

with $\gamma = \sqrt{\kappa^2 + 2\sigma^2}$. For $\kappa = 0.5$, $\theta = 0.05$, $\sigma = 0.1$, $r = 0.03$, $T-t = 1$: $\gamma = \sqrt{0.25 + 0.02} = 0.52$, $B = 2(e^{0.52} - 1)/((0.52+0.5)(e^{0.52}-1) + 2(0.52)) = 2(0.682)/((1.02)(0.682) + 1.04) = 1.364/(0.696 + 1.04) = 0.786$, and $P \approx A e^{-0.786 \times 0.03} \approx 0.976$ — a reasonable 1-year bond price.

### 5.2 Heston characteristic function

For Heston with $v_0 = 0.04$, $\kappa = 2$, $\theta = 0.04$, $\xi = 0.3$, $\rho = -0.7$, $T = 1$, $u = 1$: the characteristic function $\phi(1) = \exp(C + D v_0 + iu\log S_0)$ is computed by solving the Riccati equations for $C$ and $D$. The result is a complex number with modulus < 1 (since it's a characteristic function), used in Fourier inversion for option prices.

## 6. Limitations and Extensions

### 6.1 Limitations

- **Affine constraint:** many realistic models are not affine (CEV, local vol, rough vol).
- **Linear state dependence:** affine models have drift and diffusion linear in the state, which can be restrictive (e.g., CIR variance is affine but the spot variance in Heston is $v$, not affine in $S$).
- **Tail behavior:** affine models often have exponential tails, which may not match the power-law tails of some assets.

### 6.2 Extensions

- **Polynomial processes:** generalize affine to polynomial transforms (Cuchiero et al. 2012).
- **Affine Volterra processes:** rough affine models (Abi Jaber et al. 2019) extend affinity to Volterra processes, enabling rough Heston.
- **Time-inhomogeneous affine:** allow parameters to depend on time, fitting the initial curve exactly.

## 7. Summary

Affine processes are the most tractable class of Markov processes for derivative pricing, with exponential-affine transforms that reduce pricing to ODEs. They underpin term structure models, stochastic volatility, credit risk, and commodity models. The Riccati equations are the computational core; their closed-form solutions for Vasicek, CIR, and Heston make these models the workhorses of quantitative finance. Extensions to polynomial and Volterra processes broaden the affine framework to rough volatility.

## 8. References

- Duffie, D., Filipović, D., & Schachermayer, W. (2003). "Affine Processes and Applications in Finance." *Annals of Applied Probability* 13(3), 984–1053.
- Duffie, D., Pan, J., & Singleton, K. (2000). "Transform Analysis and Asset Pricing for Affine Jump-Diffusions." *Econometrica* 68(6), 1343–1376.
- Heston, S. L. (1993). "A Closed-Form Solution for Options with Stochastic Volatility..." *Review of Financial Studies* 6(2), 327–343.
- Karatzas, I., & Shreve, S. E. (1991). *Brownian Motion and Stochastic Calculus* (2nd ed.). Springer.
