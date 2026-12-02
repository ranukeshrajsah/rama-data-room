---
title: Heston Stochastic Volatility Model
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/06_VOLATILITY_MODELING/01_HESTON_MODEL.md
document_type: document
last_reviewed: 2026-11-30
---
# Heston Stochastic Volatility Model

## Definition

The Heston model is a stochastic volatility model where the variance of asset returns follows a mean-reverting square-root process.

## Model Dynamics

**Asset Price**: dS = μSdt + √v S dW₁

**Variance**: dv = κ(θ - v)dt + ξ√v dW₂

**Correlation**: dW₁dW₂ = ρdt

## Parameters

- κ: mean reversion speed
- θ: long-run variance
- ξ: volatility of volatility
- ρ: correlation between price and variance shocks
- v₀: initial variance

## Characteristic Function

**Formula**: Complex expression involving model parameters.

**Applications**: Fourier pricing methods (Carr-Madan, Lewis).

## Option Pricing

**FFT Methods**: Fast computation of option prices for multiple strikes.

**Monte Carlo**: Simulation of SDEs.

**PDE**: Two-dimensional PDE in (S,v) space.

## Calibration

**Objective**: Fit to implied volatility surface.

**Challenges**: Surface fit, parameter stability, local minima.

## Advantages

- Captures volatility smile
- Mean-reverting variance
- Closed-form characteristic function
- Popular in industry

## Limitations

- Slow mean reversion needed for realistic skew
- Cannot generate very steep skews
- Parameters may change over time

## Extensions

- Heston with jumps
- Time-dependent parameters
- Multi-factor Heston
- Rough Heston

## Applications

- Equity options
- FX options
- Index options
- Volatility surface modeling

## Key References

- *A Closed-Form Solution for Options with Stochastic Volatility* - Heston (1993)
- *The Volatility Surface* - Jim Gatheral
