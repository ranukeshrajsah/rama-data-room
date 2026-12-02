---
title: "04 — Neural SDEs and Generative Models for Financial Markets"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/28_ADVANCED_RESEARCH/04_neural_sde_generative_models.md
document_type: document
last_reviewed: 2026-11-30
---
# 04 — Neural SDEs and Generative Models for Financial Markets

## 4.1 From Simulated Paths to Learned Dynamics

Classical asset pricing models specify a stochastic process for prices — geometric Brownian motion, Heston, rough Bergomi — and calibrate parameters to market data. **Neural SDEs** flip this: learn the drift and diffusion functions directly from data using neural networks, without assuming a parametric form.

A neural SDE is:

$$dX_t = \mu_\theta(X_t, t)\,dt + \sigma_\theta(X_t, t)\,dW_t,$$

where $\mu_\theta$ and $\sigma_\theta$ are neural networks parameterized by $\theta$. The model is trained so that the distribution of simulated paths matches the empirical distribution of observed paths.

## 4.2 Why Neural SDEs?

1. **Flexibility:** can capture nonlinear drift, state-dependent volatility, jumps, and regime switching without hand-specifying the model.
2. **Arbitrage-free by construction:** if the SDE is a true martingale under the risk-neutral measure, no-arbitrage holds. Neural SDEs can be constrained to be martingales.
3. **Generative:** produce unlimited synthetic paths for backtesting, stress testing, and scenario analysis.
4. **Differentiable:** the SDE solver is differentiable, enabling end-to-end training with gradient descent.

## 4.3 The Neural SDE Framework

### 4.3.1 Architecture

The standard neural SDE (Kidger et al. 2021, *NeurIPS*) uses:

- **Latent state:** $Z_t \in \mathbb{R}^{d_z}$ evolves as $dZ_t = f_\theta(Z_t)dt + g_\theta(Z_t)dW_t$.
- **Readout:** $X_t = h_\theta(Z_t)$ maps latent state to observed variables.
- **SDE solver:** Euler–Maruyama or a higher-order scheme (e.g., stochastic Runge–Kutta) discretizes the SDE.

The **latent state** allows the model to capture hidden factors (e.g., volatility regimes, market sentiment) that are not directly observed.

### 4.3.2 Training: Adversarial and Likelihood-Based

Two training paradigms:

1. **Adversarial (GAN):** a discriminator distinguishes real paths from simulated paths; the generator (neural SDE) is trained to fool the discriminator. This is **Neural SDE GAN** (Kidger et al. 2021) — flexible but unstable.
2. **Likelihood-based:** maximize the likelihood of observed data under the SDE. Requires solving the Fokker–Planck equation or using the **path signature** to approximate the likelihood. More stable but less flexible.

### 4.3.3 The Signature Connection

The **signature** of a path is a sufficient statistic for the path's law (up to tree-like equivalence). Neural SDEs can be trained to match the **signature moments** of real and simulated paths — a moment-matching approach that avoids adversarial training (Chevyrev–Oberhauser 2022).

## 4.4 Financial Applications

### 4.4.1 Synthetic market generation

Neural SDEs generate synthetic price paths that match the statistical properties of real markets — volatility clustering, fat tails, leverage effect, and regime switching. Applications:

- **Backtesting:** generate thousands of synthetic histories for strategy validation.
- **Stress testing:** generate adversarial scenarios (crashes, spikes) that are statistically plausible.
- **Privacy:** synthetic data can be shared without revealing real trades.

### 4.4.2 Arbitrage-free pricing

A neural SDE trained on risk-neutral dynamics can price derivatives by Monte Carlo simulation. The key is to constrain the SDE to be a martingale under the pricing measure — e.g., by parameterizing the drift as $\mu = -\frac{1}{2}\sigma^2$ (log-martingale).

### 4.4.3 Market making and execution

Neural SDEs can model the **order book dynamics** — the joint evolution of bid/ask prices, depths, and order flow. This enables:

- **Optimal execution:** learn the price impact of trading and optimize execution schedules.
- **Market making:** learn the optimal bid/ask spread and inventory policy.
- **Risk management:** simulate future order book states for Value-at-Risk.

## 4.5 Comparison with Classical Models

| Feature | Classical (Heston, rough Bergomi) | Neural SDE |
|---|---|---|
| Parametric form | Yes (few parameters) | No (learned) |
| Calibration | Fast, stable | Slow, may overfit |
| Interpretability | High (parameters have meaning) | Low (black box) |
| Flexibility | Limited | High |
| Arbitrage-free | By construction | Must be constrained |
| Data requirements | Moderate (option prices) | High (tick data) |

## 4.6 Worked Example: Neural SDE for Equity Returns

**Setup:** model daily log-returns of SPX as a neural SDE with latent state dimension 3.

**Architecture:**
- $dZ_t = f_\theta(Z_t)dt + g_\theta(Z_t)dW_t$ where $f, g$ are 2-layer MLPs.
- $r_t = h_\theta(Z_t) = \mu_\theta(Z_t) + \sigma_\theta(Z_t) \epsilon_t$.

**Training:** adversarial — discriminator is a 1D CNN on return paths; generator is the neural SDE. Train on 10 years of daily SPX returns (2520 observations).

**Results:**
- Captures volatility clustering (autocorrelation of squared returns ~0.3, matching data).
- Fat tails (kurtosis ~5, matching data).
- Leverage effect (correlation between returns and vol ~-0.7).
- Fails to capture extreme events (2008, 2020) without explicit tail modeling.

## 4.7 Limitations and Open Problems

1. **Identifiability:** many neural SDEs can fit the same data; the "true" dynamics are not unique.
2. **Extrapolation:** neural SDEs may behave erratically outside the training distribution.
3. **Calibration:** no closed-form likelihood; training is slow and unstable.
4. **Regulatory:** black-box models face model risk challenges; need interpretability.
5. **Arbitrage:** unconstrained neural SDEs can admit arbitrage; must be carefully constrained.

## 4.8 References

- Kidger, P. et al. (2021), "Neural SDEs as Infinite-Dimensional GANs," *ICML*.
- Kidger, P. (2022), "On Neural Differential Equations," *PhD Thesis, Oxford*.
- Chevyrev, I. and Oberhauser, H. (2022), "Signature Moments to Characterize Laws of Stochastic Processes."
- Bayer, C. et al. (2021), "A Primer on Signature Methods in Finance."
- Horvath, B. et al. (2020), "Neural Stochastic Differential Equations for Bayesian Time Series Analysis," *NeurIPS*.
- Salvi, C. et al. (2021), "The Signature Kernel Is the Solution of a Goursat PDE."
