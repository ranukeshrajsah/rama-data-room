---
title: "Division 2: Stochastic Finance - Detailed Topics"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/03_STOCHASTIC_FINANCE/08_GEOMETRIC_BROWNIAN_MOTION.md
document_type: document
last_reviewed: 2026-11-30
---
# Division 2: Stochastic Finance - Detailed Topics

## Topic: Geometric Brownian Motion

## Definition

Geometric Brownian motion (GBM) is a continuous-time stochastic process where the logarithm of the process follows Brownian motion with drift. It is the standard model for asset prices in the Black-Scholes framework.

## Mathematical Formulation

**SDE**: dSₜ = μSₜdt + σSₜdWₜ

**Solution**: Sₜ = S₀exp((μ - σ²/2)t + σWₜ)

**Log-return**: ln(Sₜ/S₀) ~ N((μ - σ²/2)t, σ²t)

## Properties

**Positivity**: Sₜ > 0 for all t (positive support)

**Log-normal**: Sₜ follows log-normal distribution

**Moments**:
- E[Sₜ] = S₀e^{μt}
- Var(Sₜ) = S₀²e^{2μt}(e^{σ²t} - 1)
- E[ln(Sₜ)] = ln(S₀) + (μ - σ²/2)t
- Var(ln(Sₜ)) = σ²t

**Self-similarity**: Sₐₜ/S₀ has same distribution as Sₜ^a

## Applications

**Asset Pricing**: Standard model for stock prices

**Option Pricing**: Black-Scholes foundation

**Risk Management**: Volatility and drift estimation

**Simulation**: Monte Carlo methods for option pricing

## Parameter Estimation

**Drift**: μ̂ = (1/T)ln(S_T/S₀) + σ²/2

**Volatility**: σ̂ = √(1/T)∑(ln(Sₜ/Sₜ₋₁) - μ̂₍ₗₒ₎)²

**Historical**: Estimated from historical returns

**Implied**: Inverted from option prices

## Extensions

**With Dividends**: dS = (μ - q)Sdt + σSdW

**Time-varying parameters**: μ(t), σ(t)

**Multi-asset**: Correlated GBM for portfolios

## Numerical Simulation

**Euler**: S_{t+Δt} = Sₜexp((μ - σ²/2)Δt + σ√Δt·Z)

**Milstein**: Higher-order accuracy

**Antithetic**: Variance reduction

## Common Pitfalls

1. **Negative prices**: GBM ensures positivity
2. **Normal vs log-normal**: Returns are normal, prices are log-normal
3. **Parameter estimation**: Need sufficient data
4. **Volatility clustering**: GBM assumes constant volatility
5. **Fat tails**: GBM doesn't capture heavy tails

## Key References

- *Continuous-Time Finance* - Robert Merton
- *Brownian Motion and Stochastic Calculus* - Karatzas and Shreve

## Exercises

1. Derive GBM solution using Itô's lemma
2. Calculate expected value and variance
3. Simulate GBM paths using Euler scheme
4. Estimate parameters from simulated data
5. Extend to dividend-paying stock
