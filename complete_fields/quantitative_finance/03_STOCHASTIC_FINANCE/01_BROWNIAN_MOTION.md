---
title: Brownian Motion in Quantitative Finance
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/03_STOCHASTIC_FINANCE/01_BROWNIAN_MOTION.md
document_type: document
last_reviewed: 2026-11-30
---
# Brownian Motion in Quantitative Finance

## Definition

Brownian motion (Wiener process) is a continuous-time stochastic process that serves as the fundamental building block for modeling randomness in financial markets. It is the mathematical foundation for the Black-Scholes model and most continuous-time financial models.

## Mathematical Definition

**Standard Brownian Motion**: A stochastic process Wₜ defined for t ≥ 0 is a standard Brownian motion if:

1. **W₀ = 0** (starts at zero)
2. **Independent increments**: For 0 ≤ t₁ < t₂ < ... < tₙ, the increments Wₜ₂ - Wₜ₁, Wₜ₃ - Wₜ₂, ..., Wₜₙ - Wₜₙ₋₁ are independent
3. **Gaussian increments**: Wₜ - Wₛ ~ N(0, t-s) for 0 ≤ s < t
4. **Continuous paths**: Wₜ is almost surely continuous in t

**Properties**:
- Mean: E[Wₜ] = 0 for all t
- Variance: Var(Wₜ) = t
- Covariance: Cov(Wₛ, Wₜ) = min(s,t)
- Markov property: Future depends only on current state
- Martingale property: E[Wₜ | Fₛ] = Wₛ for s ≤ t

## Path Properties

### Continuity
- Brownian motion has continuous paths almost surely
- This is a defining property, different from many other stochastic processes

### Nowhere Differentiability
- Brownian motion paths are nowhere differentiable almost surely
- Infinitely oscillatory at every point
- Cannot define derivative dWₜ/dt in classical sense
- This motivates Itô calculus (need to define ∫dWₜ differently)

### Quadratic Variation
- Quadratic variation of Brownian motion over [0,t] is [W,W]ₜ = t almost surely
- This is the key property that leads to Itô's lemma
- Captures the "roughness" of Brownian paths

### Scaling Property
- For c > 0, {c^{1/2}Wₜ₍ₙ₎, t ≥ 0} is also a Brownian motion
- Self-similarity with Hurst parameter H = 1/2

### Reflection Principle
- Brownian motion reflected at hitting time is also Brownian motion
- Used for first passage time calculations

## Construction

### Wiener Measure
- Probability measure on space of continuous functions
- Induced by Brownian motion
- Existence via Kolmogorov extension theorem

### Lévy Construction
- Haar wavelet expansion
- Wₜ = Σ Zₙφₙ(t) where Zₙ are i.i.d. N(0,1)

### Donsker's Theorem (Invariance Principle)
- Random walk scaled appropriately converges to Brownian motion
- Sₙ/(n√n) → Wₜ in distribution

## Multi-Dimensional Brownian Motion

**Definition**: d-dimensional Brownian motion Wₜ = (Wₜ¹, Wₜ², ..., Wₜᵈ) where:
- Each component Wₜⁱ is independent standard Brownian motion
- Cov(Wₜⁱ, Wₜʲ) = 0 for i ≠ j

**Correlated Brownian Motion**: With correlation matrix ρ:
- dWₜⁱdWₜʲ = ρᵢⱼdt
- Can be constructed from independent Brownian motions via Cholesky decomposition

## Applications in Quantitative Finance

### 1. Geometric Brownian Motion

**SDE**: dSₜ = μSₜdt + σSₜdWₜ

**Solution**: Sₜ = S₀exp((μ - σ²/2)t + σWₜ)

**Properties**:
- Log-normal distribution for Sₜ
- E[Sₜ] = S₀e^{μt}
- Var(Sₜ) = S₀²e^{2μt}(e^{σ²t} - 1)

**Financial Application**: 
- Black-Scholes model for asset prices
- Foundation for option pricing
- Simple model for stock prices

### 2. Risk-Neutral Pricing

**Martingale Property**: Under risk-neutral measure Q, discounted prices are martingales.

**Girsanov Theorem**: Change measure to make discounted asset price martingale.

**Financial Application**: 
- Arbitrage-free pricing
- Derivative valuation
- Complete markets

### 3. Volatility Modeling

**Quadratic Variation**: [W,W]ₜ = t

**Financial Interpretation**: 
- Cumulative variance
- Realized volatility
- Volatility estimation

### 4. Monte Carlo Simulation

**Euler Discretization**: Wₜ₊Δₜ ≈ Wₜ + √Δₜ·Z where Z ~ N(0,1)

**Brownian Bridge**: Conditional distribution of Wₜ given W₀ and Wₜ.

**Financial Application**: 
- Option pricing
- Risk simulation
- Path-dependent options

### 5. First Passage Times

**Hitting Time**: τₐ = inf{t ≥ 0 : Wₜ = a}

**Distribution**: P(τₐ ≤ t) = 2(1 - Φ(a/√t))

**Financial Application**: 
- Barrier options
- Default times
- Risk management

### 6. Brownian Bridge

**Definition**: Brownian motion conditioned on W₀ = 0 and W₁ = 0.

**Properties**:
- Gaussian with mean 0
- Covariance: Cov(Bₛ, Bₜ) = s(1-t) for s ≤ t

**Financial Application**: 
- Path-dependent options
- Interpolation between dates
- Variance reduction in Monte Carlo

## Itô Calculus Foundation

### Itô Integral
For adapted process Hₜ:
$$\int_0^T Hₜ dWₜ = \lim_{n \to \infty} \sum_{i=0}^{n-1} H_{t_i}(W_{t_{i+1}} - W_{t_i})$$

**Itô Isometry**:
$$E\left[\left(\int_0^T Hₜ dWₜ\right)^2\right] = E\left[\int_0^T Hₜ^2 dt\right]$$

### Itô's Lemma for Brownian Motion
For function f(t, Wₜ):
$$df = \frac{\partial f}{\partial t}dt + \frac{\partial f}{\partial W}dW + \frac{1}{2}\frac{\partial^2 f}{\partial W^2}dt$$

The extra term (1/2)∂²f/∂W² dt comes from quadratic variation of Brownian motion.

## Extended Brownian Motion

### Arithmetic Brownian Motion
**SDE**: dXₜ = μdt + σdWₜ

**Solution**: Xₜ = X₀ + μt + σWₜ

**Financial Application**: 
- Simple diffusion processes
- Ornstein-Uhlenbeck as extension

### Brownian Motion with Drift
**SDE**: dXₜ = μdt + σdWₜ (same as arithmetic BM)

### Scaled Brownian Motion
**Process**: Xₜ = σWₜ

**Properties**: Var(Xₜ) = σ²t

**Financial Application**: 
- Volatility scaling
- Normalization

### Time-Changed Brownian Motion
**Process**: W_{τₜ} where τₜ is increasing process

**Financial Application**: 
- Stochastic volatility
- Time change models
- Subordinated processes

## Numerical Simulation

### Euler-Maruyama Scheme
**Discretization**: W_{t+Δt} = W_t + √Δt·Z

**Accuracy**: Strong order 0.5, weak order 1

### Milstein Scheme
**Higher order**: Includes derivative term

**Financial Application**: 
- More accurate SDE simulation
- Option pricing

### Quasi-Random Sequences
**Low discrepancy**: Sobol, Halton sequences

**Financial Application**: 
- Variance reduction
- Faster convergence in Monte Carlo

## Advanced Topics

### Fractional Brownian Motion
**Definition**: Generalization with Hurst parameter H ≠ 1/2

**Properties**:
- Long memory for H > 1/2
- Rough for H < 1/2
- H = 1/2: standard Brownian motion

**Financial Application**: 
- Volatility modeling
- Rough volatility
- Long-range dependence

### Brownian Sheet
**Multi-parameter**: W(t,s) with two parameters

**Financial Application**: 
- Multi-dimensional models
- Surface models

### Local Time
**Definition**: Time Brownian motion spends at level.

**Occupation Formula**: Relates local time to occupation time.

**Financial Application**: 
- Barrier options
- Path-dependent derivatives

## Common Pitfalls

1. **Confusing Wₜ and dWₜ**: Wₜ is the process, dWₜ is the increment
2. **Differentiability**: Brownian motion is nowhere differentiable
3. **Quadratic variation**: Often forgotten, crucial for Itô's lemma
4. **Filtration**: Need to respect information structure
5. **Measure change**: Risk-neutral measure differs from physical measure

## Key References

- *Brownian Motion and Stochastic Calculus* - Karatzas and Shreve
- *Stochastic Calculus for Finance II* - Steven Shreve
- *Continuous Martingales and Brownian Motion* - Revuz and Yor
- *Brownian Motion* - Schilling and Partzsch

## Exercises

1. Prove Brownian motion has independent increments
2. Compute quadratic variation of Brownian motion
3. Apply Itô's lemma to f(Wₜ) = Wₜ²
4. Simulate Brownian motion paths using Euler scheme
5. Calculate first passage time distribution
