---
title: "Malliavin Calculus, White Noise Analysis, and Rough Paths"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/03_STOCHASTIC_FINANCE/18_MALLIAVIN_WHITE_NOISE_ROUGH_PATHS.md
document_type: document
last_reviewed: 2026-11-30
---
# Malliavin Calculus, White Noise Analysis, and Rough Paths

## 1. Introduction

Three advanced mathematical frameworks extend stochastic calculus beyond the classical Itô framework: **Malliavin calculus** (differentiation on Wiener space), **white noise analysis** (distribution theory on Gaussian spaces), and **rough path theory** (pathwise integration for rough processes). Each addresses limitations of classical stochastic analysis and has found applications in finance: Malliavin calculus for Greeks (sensitivities), white noise for infinite-dimensional models, and rough paths for volatility modeling (rough volatility). This chapter provides an introduction to each, with emphasis on their financial applications.

## 2. Malliavin Calculus

### 2.1 Motivation

Classical Itô calculus provides integration and differentiation for adapted processes, but does not provide a notion of **derivative with respect to the Brownian path** — essential for computing Greeks (sensitivities of option prices to model parameters) and for anticipative processes. Malliavin calculus fills this gap by defining a derivative operator $D$ on Wiener space.

### 2.2 The Malliavin derivative

For a Brownian motion $W = (W_t)_{t \in [0,T]}$, the **Malliavin derivative** $D_t F$ of a random variable $F$ (a functional of the Brownian path) is defined by

$$
D_t F = \lim_{\epsilon \to 0} \frac{F(W + \epsilon \mathbf{1}_{[t,T]}) - F(W)}{\epsilon},

$$

i.e., the sensitivity of $F$ to an infinitesimal perturbation of the Brownian path at time $t$. For $F = W_s$, $D_t W_s = \mathbf{1}_{t \le s}$.

### 2.3 The divergence operator (Skorokhod integral)

The **Skorokhod integral** $\delta(u)$ is the adjoint of the Malliavin derivative: for adapted integrands, it coincides with the Itô integral; for non-adapted integrands, it generalizes Itô integration. The **Malliavin integration by parts formula** is

$$
E[F \cdot \delta(u)] = E\Bigl[\int_0^T D_t F \cdot u_t \,dt\Bigr],

$$

which is the key tool for computing Greeks.

### 2.4 Financial applications

- **Greeks by Malliavin calculus:** option Greeks (delta, gamma, vega) can be computed as expectations involving Malliavin derivatives, avoiding finite differences. For example, the delta of an option is
  $$
  \Delta = E\Bigl[e^{-rT}\frac{\text{payoff}}{S_0}\int_0^T \frac{D_t S_T}{\sigma S_t}dt\Bigr]
  $$
  (under appropriate conditions), which is a smooth expectation — no pathwise differentiation needed.
- **Anticipative processes:** Malliavin calculus handles non-adapted integrands, useful for insider trading models and some volatility models.
- **Density estimation:** Malliavin calculus provides formulas for the density of $X_T$ in terms of Malliavin derivatives — useful for calibration and risk management.

## 3. White Noise Analysis

### 3.1 White noise as a distribution

**White noise** $\dot W_t$ is the formal derivative of Brownian motion — a generalized process (distribution) that is not a function. White noise analysis (Hida, Kuo, Potthoff, Streit 1993) provides a rigorous framework for white noise as a random distribution on a nuclear space.

### 3.2 The white noise space

The construction uses:

- **Test functions:** a nuclear space $(E)$ of smooth functions (e.g., Schwartz space $\mathcal{S}(\mathbb{R})$).
- **White noise measure:** a Gaussian measure on the dual space $E'$, where $\dot W$ is a random element.
- **Hida distributions:** generalized functionals of white noise, including stochastic integrals and solutions of SPDEs.

### 3.3 Financial applications

White noise analysis provides:

- **Infinite-dimensional models:** term structure models where the state is a function (e.g., the entire yield curve) are naturally formulated in white noise spaces.
- **SPDEs:** stochastic partial differential equations for forward curves, volatility surfaces, and other infinite-dimensional objects.
- **Malliavin calculus connection:** white noise analysis is closely related to Malliavin calculus — both use Gaussian analysis on Wiener space.

## 4. Rough Path Theory

### 4.1 Motivation

Classical stochastic integration (Itô, Stratonovich) requires the integrator to be a semimartingale. For processes with $H < 1/2$ Hurst exponent (e.g., fractional Brownian motion with $H < 1/2$, which drives rough volatility), the integral is not defined classically. **Rough path theory** (Lyons 1998, Friz–Victoir 2010) provides a pathwise framework for integration of very rough signals.

### 4.2 Rough paths

A **rough path** is a pair $(X, \mathbb{X})$ where $X$ is a path and $\mathbb{X}$ is its **iterated integral** (the "area" or second-level object). For $H > 1/2$, the iterated integral can be defined by Young integration; for $H < 1/2$, it must be specified as part of the data — the rough path is not determined by $X$ alone.

### 4.3 Integration and SDEs

Rough path theory defines:

- **Integration:** $\int f(X)dX$ for controlled paths.
- **SDEs:** $dY = f(Y)dX$ for rough drivers $X$ — solutions exist and are unique under Lipschitz conditions on $f$.
- **Continuity:** the solution map is continuous in the rough path topology — a key advantage over classical SDEs (which require probabilistic arguments).

### 4.4 Financial applications

- **Rough volatility:** rBergomi and rough Heston are Volterra processes driven by fBm with $H \approx 0.1$. Rough path theory provides the integration framework for these models — the stochastic Volterra equation is well-defined as a rough path SDE.
- **Pathwise hedging:** rough path theory gives pathwise (rather than probabilistic) hedging strategies, which are more robust.
- **Model-free finance:** rough paths have been used to develop model-free definitions of stochastic integrals and arbitrage (Lyons–Caruana).

## 5. Comparison and Relationships

| Framework | Object | Key tool | Financial use |
|---|---|---|---|
| Malliavin calculus | Functionals of Brownian path | Derivative $D$, divergence $\delta$ | Greeks, density estimation |
| White noise analysis | Random distributions | Hida distributions | Infinite-dim models, SPDEs |
| Rough path theory | Rough paths $(X,\mathbb{X})$ | Rough integration | Rough volatility, pathwise hedging |

All three extend classical stochastic calculus: Malliavin adds differentiation, white noise adds distribution theory, rough paths add pathwise integration. They are complementary — Malliavin calculus and white noise are closely related (both Gaussian analysis), while rough paths address a different problem (roughness vs smoothness).

## 6. Summary

Malliavin calculus provides differentiation on Wiener space, enabling Greeks computation and density estimation. White noise analysis provides a distributional framework for infinite-dimensional Gaussian models. Rough path theory provides pathwise integration for rough processes, essential for rough volatility models. All three extend classical stochastic calculus and have found important applications in quantitative finance.

## 7. References

- Carmona, R. (1996). *Statistical Analysis of Financial Data*. Springer.
- Friz, P. K., & Victoir, N. B. (2010). *Multidimensional Stochastic Processes as Rough Paths*. Cambridge University Press.
- Hida, T., Kuo, H.-H., Potthoff, J., & Streit, L. (1993). *White Noise: An Infinite Dimensional Calculus*. Kluwer.
- Lyons, T. J. (1998). "Differential Equations Driven by Rough Signals." *Revista Matemática Iberoamericana* 14(2), 215–310.
- Nualart, D. (2006). *The Malliavin Calculus and Related Topics* (2nd ed.). Springer.
