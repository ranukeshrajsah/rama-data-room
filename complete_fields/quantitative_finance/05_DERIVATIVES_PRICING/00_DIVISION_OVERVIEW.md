---
title: "Division 5: Derivatives Pricing and Financial Mathematics"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/05_DERIVATIVES_PRICING/00_DIVISION_OVERVIEW.md
document_type: document
last_reviewed: 2026-11-30
---
# Division 5: Derivatives Pricing and Financial Mathematics

## Overview

Derivatives pricing covers the mathematical theory and computational methods for valuing financial derivatives. This division includes option pricing models, hedging strategies, exotic derivatives, and the PDE and simulation methods used in quantitative finance.

## Subdomains

### 5.1 Forward Pricing and Carry
- Forward contracts
- Futures contracts
- Cost of carry
- Convenience yield
- Storage costs
- Forward-spot relationship
- Contango and backwardation

### 5.2 Put-Call Parity
- European options
- American options violations
- Arbitrage bounds
- Dividend adjustments
- Early exercise considerations

### 5.3 Static Arbitrage Bounds
- Option price bounds
- Monotonicity properties
- Convexity in strike
- Calendar spread bounds
- Butterflies and convexity

### 5.4 Black-Scholes-Merton
- Derivation from no-arbitrage
- Partial differential equation
- Closed-form solution
- Greeks formulas
- Assumptions and limitations
- Extensions (dividends, FX)

### 5.5 Black-76
- Futures options
- Black-76 formula
- Caplet/Floorlet pricing
- Swaption pricing
- Commodity options

### 5.6 Bachelier Model
- Normal distribution model
- Arithmetic Brownian motion
- Option pricing formula
- Applications in rates
- Comparison with Black-Scholes

### 5.7 Binomial and Trinomial Models
- Cox-Ross-Rubinstein
- Jarrow-Rudd
- Trinomial trees
- American options
- Convergence properties
- Dividend handling

### 5.8 Replication and Hedging
- Delta hedging
- Dynamic replication
- Self-financing portfolios
- Hedging error
- Transaction costs
- Discrete hedging

### 5.9 Risk-Neutral Pricing
- Martingale measure
- Expectation pricing
- Girsanov theorem
- Numeraire choice
- Forward measure
- Libor market model

### 5.10 American and Bermudan Options
- Early exercise premium
- Free boundary problems
- Optimal exercise boundary
- Numerical methods
- Finite difference
- Least-squares Monte Carlo

### 5.11 Barrier Options
- Knock-in and knock-out
- Monitoring frequency
- Closed-form solutions
- Reflecting barriers
- Double barriers
- Parisian options

### 5.12 Asian Options
- Arithmetic average
- Geometric average
- Path-dependent options
- Monte Carlo methods
- Analytical approximations
- Variance reduction

### 5.13 Lookback Options
- Floating strike
- Fixed strike
- Extreme value statistics
- Analytical formulas
- Monte Carlo simulation

### 5.14 Digital Options
- Binary options
- Cash-or-nothing
- Asset-or-nothing
- Gap options
- Barrier digital options

### 5.15 Basket and Rainbow Options
- Multi-asset options
- Correlation effects
- Dimensionality curse
- Monte Carlo methods
- Approximation techniques
- Copula methods

### 5.16 Spread Options
- Exchange options
- Margrabe formula
- Best-of options
- Worst-of options
- Correlation sensitivity

### 5.17 Quanto and Composite Options
- Currency conversion
- Quanto adjustment
- Composite options
- Cross-currency derivatives
- Correlation impact

### 5.18 Cliquets and Autocallables
- Cliquet options
- Autocallable structures
- Mountain range options
- Napoleons
- Everest options

### 5.19 Convertible Bonds
- Bond + option
- Conversion features
- Call provisions
- Sinking fund
- Credit risk
- Numerical methods

### 5.20 Early Exercise
- Optimal stopping
- Free boundary
- Smooth pasting
- American put
- American call on dividend-paying stock

### 5.21 Optimal Stopping
- Dynamic programming
- Bellman equation
- Snell envelope
- Optimal exercise rule
- American options
- Real options

### 5.22 Model-Independent Pricing Bounds
- No-arbitrage bounds
- Static replication
- Semi-static hedging
- Model-independent formulas
- Carr-Madan bounds
- Breeden-Litzenberger

### 5.23 Utility-Indifference Pricing
- Utility maximization
- Indifference pricing
- Risk aversion impact
- Incomplete markets
- Super-replication
- Sub-replication

### 5.24 Super-Replication
- Hedging from above
- Minimum cost of super-replication
- Incomplete markets
- Convex risk measures
- Robust hedging

### 5.25 Incomplete-Market Pricing
- No unique price
- Price interval
- Sup and inf prices
- Risk-neutral measures
- Minimal entropy measure
- Knightian uncertainty

### 5.26 Transaction-Cost-Adjusted Pricing
- Bid-ask spreads
- Proportional costs
- Fixed costs
- Leland model
- Whalley-Wilmott
- Impact on optimal hedging

## Learning Objectives

By mastering Derivatives Pricing, one should be able to:

1. **Derive Black-Scholes** from no-arbitrage principles
2. **Calculate Greeks** for risk management
3. **Price exotic options** using various methods
4. **Handle American options** with early exercise
5. **Understand hedging** and replication
6. **Apply risk-neutral pricing** frameworks
7. **Use numerical methods** (trees, PDEs, Monte Carlo)
8. **Price path-dependent options** (Asian, barrier, lookback)
9. **Handle multi-asset options** and correlation
10. **Understand model limitations** and extensions

## Prerequisites

- Division 1: Mathematical Foundations (calculus, PDEs, probability)
- Division 2: Stochastic Finance (Brownian motion, Itô calculus, SDEs)
- Division 3: Financial Economics (no-arbitrage, risk-neutral pricing)

## Connections to Other Divisions

- **Stochastic Finance**: SDEs and Itô calculus are foundational
- **Financial Economics**: No-arbitrage and risk-neutral pricing
- **Volatility Modeling**: Volatility surface and advanced models
- **Numerical Methods**: PDE solvers, Monte Carlo, trees
- **Risk Management**: Greeks and hedging

## Recommended Textbooks

1. *Options, Futures, and Other Derivatives* - John Hull
2. *Paul Wilmott on Quantitative Finance* - Paul Wilmott
3. *Option Valuation* - Espen Gaarder Haug
4. *Stochastic Calculus for Finance II* - Steven Shreve
5. *The Volatility Surface* - Jim Gatheral

## Assessment

Competency in Derivatives Pricing is assessed through:

- **Theoretical derivation**: Deriving pricing formulas
- **Numerical implementation**: Implementing pricing algorithms
- **Greeks calculation**: Computing sensitivities
- **Model calibration**: Fitting models to market data
- **Exotic option pricing**: Handling complex payoffs
