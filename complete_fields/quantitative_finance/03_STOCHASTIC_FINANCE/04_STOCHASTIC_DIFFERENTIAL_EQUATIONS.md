---
title: Stochastic Differential Equations in Quantitative Finance
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/03_STOCHASTIC_FINANCE/04_STOCHASTIC_DIFFERENTIAL_EQUATIONS.md
document_type: document
last_reviewed: 2026-11-30
---
# Stochastic Differential Equations in Quantitative Finance

## Definition

Stochastic differential equations (SDEs) describe the evolution of systems subject to random perturbations. They are the mathematical framework for modeling asset prices, interest rates, and other financial quantities in continuous time.

## General Form

**SDE**: dXₜ = μ(Xₜ,t)dt + σ(Xₜ,t)dWₜ

where:
- Xₜ: state variable
- μ(Xₜ,t): drift coefficient
- σ(Xₜ,t): diffusion coefficient
- Wₜ: Brownian motion

**Integral Form**: Xₜ = X₀ + ∫₀ᵗ μ(Xₛ,s)ds + ∫₀ᵗ σ(Xₛ,s)dWₛ








## Solution Concepts

### Strong Solution

**Definition**: Process X satisfying SDE for given Brownian motion W.

**Uniqueness**: Pathwise uniqueness.

**Financial Application**: 
- Specific scenario simulation
- Monte Carlo methods
- Path-dependent options

### Weak Solution

**Definition**: Probability law of X satisfies SDE.

**Uniqueness**: Uniqueness in distribution.

**Financial Application**: 
- Model calibration
- Distribution matching
- Option pricing when path not needed

## Existence and Uniqueness

### Lipschitz Condition

If coefficients satisfy:
$$|\mu(x,t) - \mu(y,t)| + |\sigma(x,t) - \sigma(y,t)| \leq K|x-y|$$

then SDE has unique strong solution.

### Linear Growth Condition

If |μ(x,t)| + |σ(x,t)| ≤ K(1 + |x|), then solution exists for all time.

**Financial Application**: 
- Model validity
- Numerical stability
- Well-posedness

## Linear SDEs

### General Linear SDE

**Form**: dXₜ = (aₜXₜ + bₜ)dt + (cₜXₜ + dₜ)dWₜ

**Solution**: Can be solved explicitly using integrating factor.

### Ornstein-Uhlenbeck Process

**SDE**: dXₜ = κ(θ - Xₜ)dt + σdWₜ

**Solution**: Xₜ = θ + (X₀ - θ)e^{-κt} + σ∫₀ᵗ e^{-κ(t-s)}dWₛ

**Properties**:
- Mean-reverting: E[Xₜ] = θ + (X₀ - θ)e^{-κt}
- Stationary distribution: N(θ, σ²/(2κ))
- Mean reversion speed: κ

**Financial Application**: 
- Vasicek interest rate model
- Mean-reverting volatility
- Commodity prices

### Geometric Brownian Motion

**SDE**: dSₜ = μSₜdt + σSₜdWₜ

**Solution**: Sₜ = S₀exp((μ - σ²/2)t + σWₜ)

**Properties**:
- Log-normal distribution
- E[Sₜ] = S₀e^{μt}
- Positive values

**Financial Application**: 
- Black-Scholes model
- Asset price modeling
- Stock price dynamics

### Arithmetic Brownian Motion

**SDE**: dXₜ = μdt + σdWₜ

**Solution**: Xₜ = X₀ + μt + σWₜ

**Properties**:
- Normal distribution
- Can be negative

**Financial Application**: 
- Simple diffusion models
- Ornstein-Uhlenbeck as extension
- Spread modeling

## Multi-Dimensional SDEs

**Vector SDE**: dXₜ = μ(Xₜ,t)dt + σ(Xₜ,t)dWₜ

where Xₜ ∈ ℝⁿ, Wₜ ∈ ℝᵐ, σ is n×m matrix.

**Financial Application**: 
- Multi-asset models
- Factor models
- Portfolio dynamics

## Itô-Taylor Expansion

**Taylor Expansion**: Extension of deterministic Taylor expansion to stochastic case.

**Order**: Strong order, weak order classifications.

**Financial Application**: 
- Higher-order numerical methods
- Scheme construction
- Error analysis

## Numerical Methods

### Euler-Maruyama

**Scheme**: X_{t+Δt} = X_t + μ(X_t,t)Δt + σ(X_t,t)√Δt·Z

**Strong Order**: 0.5

**Weak Order**: 1

**Financial Application**: 
- Simple SDE simulation
- Option pricing
- Path generation

### Milstein Scheme

**Scheme**: X_{t+Δt} = X_t + μΔt + σ√Δt·Z + (1/2)σσ'σ(Z² - 1)Δt

**Strong Order**: 1

**Financial Application**: 
- More accurate simulation
- Stochastic volatility
- Complex SDEs

### Higher-Order Methods

**Runge-Kutta**: Stochastic Runge-Kutta schemes.

**Stochastic Taylor**: Higher-order Itô-Taylor expansions.

**Financial Application**: 
- High precision requirements
- Calibration
- Complex models

## Applications in Quantitative Finance

### 1. Asset Price Models

**Geometric Brownian Motion**: dS = μSdt + σSdW

**Extensions**: 
- Stochastic volatility
- Jump-diffusion
- Regime-switching

**Financial Application**: 
- Option pricing
- Risk management
- Portfolio optimization

### 2. Interest Rate Models

**Vasicek**: dr = κ(θ - r)dt + σdW

**CIR**: dr = κ(θ - r)dt + σ√r dW

**Hull-White**: dr = (θ(t) - ar)dt + σdW

**Financial Application**: 
- Bond pricing
- Interest rate derivatives
- Term structure modeling

### 3. Stochastic Volatility

**Heston**: 
- dS = μSdt + √v S dWᴱ
- dv = κ(θ - v)dt + ξ√v dWᵛ

**SABR**: 
- dF = αFᵝ dW
- dα = να dZ

**Financial Application**: 
- Volatility smile
- Exotic options
- Model calibration

### 4. Portfolio Dynamics

**Self-Financing**: dV = Σ θᵢ dSⁱ

**Wealth Process**: SDE for portfolio value.

**Financial Application**: 
- Portfolio optimization
- Dynamic hedging
- Risk measurement

### 5. Optimal Control

**HJB Equation**: PDE for optimal control problem derived from SDE.

**Merton Problem**: Portfolio choice with SDE dynamics.

**Financial Application**: 
- Portfolio optimization
- Consumption-investment
- Dynamic programming

## Change of Variables

### Itô's Lemma Application

**Transformation**: Yₜ = f(Xₜ,t)

**SDE for Y**: Apply Itô's lemma to get dY.

**Financial Application**: 
- Log transformation
- Change of numeraire
- Model simplification

## Stochastic Exponential

**Definition**: For process X:
$$\mathcal{E}(X)_t = \exp\left(X_t - \frac{1}{2}[X,X]_t\right)$$

**Properties**: Solution of dZ = Z dX.

**Financial Application**: 
- Exponential martingales
- Girsanov theorem
- Radon-Nikodym derivative

## Common Pitfalls

1. **Strong vs weak**: Need to specify which solution concept
2. **Numerical stability**: Discretization can introduce instability
3. **Parameter regimes**: Some parameter values cause numerical issues
4. **Boundary conditions**: SDEs with boundaries need special treatment
5. **Multi-dimensional correlations**: Need to handle correlation matrix

## Key References

- *Stochastic Differential Equations* - Bernt Øksendal
- *Numerical Solution of SDEs* - Kloeden and Platen
- *Stochastic Calculus for Finance II* - Steven Shreve

## Exercises

1. Solve geometric Brownian motion SDE
2. Apply Euler-Maruyama to Ornstein-Uhlenbeck
3. Derive solution of linear SDE
4. Apply Itô's lemma to SDE
5. Compare Euler and Milstein schemes
