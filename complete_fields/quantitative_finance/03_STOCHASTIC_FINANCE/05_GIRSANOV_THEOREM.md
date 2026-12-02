---
title: Girsanov Theorem in Quantitative Finance
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/03_STOCHASTIC_FINANCE/05_GIRSANOV_THEOREM.md
document_type: document
last_reviewed: 2026-11-30
---
# Girsanov Theorem in Quantitative Finance

## Definition

Girsanov theorem describes how Brownian motion transforms under a change of probability measure. It is fundamental to risk-neutral pricing, allowing conversion between physical and risk-neutral probability measures.

## Statement of Theorem

**Girsanov Theorem**: Let Wₜ be a Brownian motion under measure P. Define new measure Q by:
$$\frac{dQ}{dP} = \exp\left(-\int_0^T \lambda_t dW_t - \frac{1}{2}\int_0^T \lambda_t^2 dt\right)$$

where λₜ is adapted and satisfies Novikov condition:
$$E\left[\exp\left(\frac{1}{2}\int_0^T \lambda_t^2 dt\right)\right] < \infty$$

Then under Q:
$$\tilde{W}_t = W_t + \int_0^t \lambda_s ds$$

is a Brownian motion.

## Radon-Nikodym Derivative

**Definition**: The process Zₜ = dQ/dP|Fₜ is the Radon-Nikodym derivative.

**Properties**:
- Zₜ is a P-martingale
- E[Zₜ] = 1
- Zₜ > 0 almost surely

**Financial Application**: 
- State price density
- Stochastic discount factor
- Change of numeraire

## Market Price of Risk

**Definition**: For asset with dynamics dS = μSdt + σSdW, the market price of risk is:
$$\lambda = \frac{\mu - r}{\sigma}$$

**Interpretation**: Excess return per unit of risk.

**Financial Application**: 
- Sharpe ratio connection
- Risk compensation
- Equilibrium pricing

## Risk-Neutral Measure

**Construction**: Choose λ = (μ - r)/σ to make discounted asset price martingale.

**Under Q**: dS = rSdt + σSdWᵠ

**Martingale Property**: e^{-rt}Sₜ is Q-martingale.

**Financial Application**: 
- Risk-neutral pricing
- Derivative valuation
- Arbitrage-free pricing

## Applications in Quantitative Finance

### 1. Option Pricing

**Black-Scholes Derivation**:
- Physical measure: dS = μSdt + σSdW
- Risk-neutral measure: dS = rSdt + σSdWᵠ
- Price as discounted expectation under Q

**Financial Application**: 
- European options
- General derivative pricing
- Risk-neutral framework

### 2. Change of Numeraire

**Numeraire**: Asset used as unit of account.

**Change of Measure**: Changing numeraire induces change of measure.

**Financial Application**: 
- Foreign exchange options
- Bond options
- Forward measures

### 3. Forward Measure

**Definition**: Measure under which bond price is numeraire.

**Application**: Cap/Floor pricing.

**Financial Application**: 
- Interest rate derivatives
- Libor market model
- Caps and floors

### 4. Multi-Asset Models

**Correlated Brownian Motion**: dWᵢ = dWᵢᵠ + λᵢdt

**Correlation Preservation**: Correlation structure preserved under change of measure.

**Financial Application**: 
- Multi-asset options
- Basket options
- Correlation modeling

## Common Pitfalls

1. **Novikov condition**: Need to verify technical condition
2. **Adaptedness**: λₜ must be adapted
3. **Equivalent measures**: P and Q must be equivalent
4. **Multiple assets**: Need consistent market price of risk
5. **Incomplete markets**: May not have unique risk-neutral measure

## Key References

- *Brownian Motion and Stochastic Calculus* - Karatzas and Shreve
- *Stochastic Calculus for Finance II* - Steven Shreve
- *Continuous-Time Finance* - Robert Merton

## Exercises

1. Apply Girsanov theorem to simple Brownian motion
2. Compute market price of risk for given asset
3. Convert physical measure to risk-neutral measure
4. Price option using risk-neutral expectation
5. Apply change of numeraire
