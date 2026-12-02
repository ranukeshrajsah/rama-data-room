---
title: Black-Scholes-Merton Model
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/05_DERIVATIVES_PRICING/01_BLACK_SCHOLES.md
document_type: document
last_reviewed: 2026-11-30
---
# Black-Scholes-Merton Model

## Definition

The Black-Scholes-Merton (BSM) model is a mathematical model for pricing European-style options. It provides a closed-form solution and is the foundation of modern option pricing theory.

## Assumptions

1. Asset price follows geometric Brownian motion
2. No arbitrage opportunities exist
3. Risk-free rate is constant
4. Volatility is constant
5. No dividends (or continuous dividend yield)
6. No transaction costs
7. Continuous trading
8. Short selling allowed with full proceeds

## Model Dynamics

**SDE**: dS = μSdt + σSdW

**Solution**: Sₜ = S₀exp((μ - σ²/2)t + σWₜ)

**Log-return**: ln(Sₜ/S₀) ~ N((μ - σ²/2)t, σ²t)

## PDE Derivation

**Portfolio**: Long option, short Δ shares

**Self-financing**: dV = ΔdS

**Apply Itô's Lemma**: dV = (∂V/∂t + μS∂V/∂S + ½σ²S²∂²V/∂S²)dt + σS∂V/∂S dW

**No-arbitrage**: Choose Δ = ∂V/∂S to eliminate dW

**Result**: ∂V/∂t + rS∂V/∂S + ½σ²S²∂²V/∂S² = rV

## Closed-Form Solution

**Call Option**: C = S₀N(d₁) - Ke^{-rT}N(d₂)

**Put Option**: P = Ke^{-rT}N(-d₂) - S₀N(-d₁)

where:
- d₁ = [ln(S₀/K) + (r + σ²/2)T] / (σ√T)
- d₂ = d₁ - σ√T
- N(·): standard normal CDF

## Greeks

**Delta**: ∂C/∂S = N(d₁)

**Gamma**: ∂²C/∂S² = N'(d₁)/(Sσ√T)

**Theta**: ∂C/∂t = -(SN'(d₁)σ)/(2√T) - rKe^{-rT}N(d₂)

**Vega**: ∂C/∂σ = S√T N'(d₁)

**Rho**: ∂C/∂r = KTe^{-rT}N(d₂)

## Extensions

### With Dividends

**Continuous Yield**: Replace S with Se^{-qT}

**Discrete Dividends**: Adjust stock price by present value of dividends

### FX Options

**Garman-Kohlhagen**: Replace r with r - r_f

### Futures Options

**Black-76**: Replace S with Fe^{-rT}

## Limitations

- Constant volatility (smile/skew)
- Log-normal distribution (fat tails)
- No jumps
- Constant parameters

## Applications

- European option pricing
- Greeks calculation
- Implied volatility computation
- Hedging strategies
- Risk management

## Common Pitfalls

1. **Using wrong dividend treatment**: Discrete vs continuous
2. **Ignoring time units**: Consistent annualization
3. **Normal vs log-normal**: Prices are log-normal, returns are normal
4. **American options**: BSM doesn't apply
5. **Volatility smile**: BSM doesn't capture skew/smile

## Key References

- *The Pricing of Options and Corporate Liabilities* - Black and Scholes (1973)
- *Theory of Rational Option Pricing* - Merton (1973)
- *Options, Futures, and Other Derivatives* - John Hull

## Exercises

1. Derive Black-Scholes PDE
2. Compute Black-Scholes price for given parameters
3. Calculate all Greeks
4. Compute implied volatility using Newton-Raphson
5. Extend to dividend-paying stock
