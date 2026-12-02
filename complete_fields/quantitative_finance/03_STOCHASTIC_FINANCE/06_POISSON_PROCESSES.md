---
title: Poisson Processes in Quantitative Finance
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/03_STOCHASTIC_FINANCE/06_POISSON_PROCESSES.md
document_type: document
last_reviewed: 2026-11-30
---
# Poisson Processes in Quantitative Finance

## Definition

A Poisson process is a counting process that models the occurrence of random events over time. In finance, it's used to model jumps, defaults, and other discrete events that occur randomly in continuous time.

## Mathematical Definition

**Poisson Process Nₜ**: Counting process with:
1. N₀ = 0
2. Independent increments
3. Stationary increments: Nₜ - Nₛ ~ Poisson(λ(t-s)) for t > s
4. P(Nₜ₊ₕ - Nₜ = 1) = λh + o(h)
5. P(Nₜ₊ₕ - Nₜ ≥ 2) = o(h)

**Properties**:
- Mean: E[Nₜ] = λt
- Variance: Var(Nₜ) = λt
- Inter-arrival times: Exponential with rate λ

## Compound Poisson Process

**Definition**: Nₜ is Poisson process, Yᵢ are i.i.d. jump sizes:
$$X_t = \sum_{i=1}^{N_t} Y_i$$

**Mean**: E[Xₜ] = λtE[Y₁]

**Variance**: Var(Xₜ) = λtE[Y₁²]

**Characteristic Function**: E[e^{iuXₜ}] = exp(λt(φ_Y(u) - 1))

**Financial Application**: 
- Jump-diffusion models
- Default losses
- Insurance claims

## Applications in Quantitative Finance

### 1. Merton Jump-Diffusion Model

**SDE**: dS = μSdt + σSdW + S dJ

where dJ = (Y - 1)dN with N Poisson process.

**Solution**: Product of GBM and jump process.

**Financial Application**: 
- Equity options with jumps
- Volatility smile
- Fat-tailed returns

### 2. Credit Risk

**Default Events**: Poisson process models time to default.

**Hazard Rate**: λ(t) such that survival probability is exp(-∫₀ᵗ λ(s)ds)

**Financial Application**: 
- Credit default swaps
- Hazard rate modeling
- Default probability

### 3. Insurance

**Claims**: Compound Poisson process for claim arrivals and sizes.

**Premium Calculation**: Based on expected claims.

**Financial Application**: 
- Reinsurance pricing
- Risk aggregation
- Solvency

### 4. Market Microstructure

**Order Arrivals**: Poisson process for order arrivals.

**Trade Execution**: Execution times as Poisson process.

**Financial Application**: 
- Market impact modeling
- Execution algorithms
- Liquidity analysis

## Doubly Stochastic Poisson Process

**Cox Process**: Poisson process with stochastic intensity λₜ.

**Definition**: Nₜ given λₜ is Poisson with parameter ∫₀ᵗ λₛds.

**Financial Application**: 
- Stochastic hazard rates
- Intensity-based credit models
- Clustering of events

## Hawkes Processes

**Self-Exciting**: Intensity depends on past events.

**Intensity**: λₜ = μ + Σ h(t - τᵢ) where τᵢ are past event times.

**Financial Application**: 
- Order flow clustering
- Default clustering
- Market microstructure

## Common Pitfalls

1. **Independence assumption**: Events may not be independent
2. **Constant intensity**: Real-world processes often have time-varying intensity
3. **Overdispersion**: Variance may exceed mean
4. **Clustering**: Self-exciting behavior not captured by simple Poisson

## Key References

- *Stochastic Calculus for Finance II* - Steven Shreve
- *Point Processes* - Daley and Vere-Jones
- *Jump-Diffusion Models* - Rama Cont and Peter Tankov

## Exercises

1. Compute moments of compound Poisson process
2. Apply Merton jump-diffusion to option pricing
3. Calibrate Poisson process to default data
4. Model hazard rate as stochastic process
5. Simulate Hawkes process for order flow
