---
title: "Division 6: Volatility and Advanced Options Modeling"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/06_VOLATILITY_MODELING/00_DIVISION_OVERVIEW.md
document_type: document
last_reviewed: 2026-11-30
---
# Division 6: Volatility and Advanced Options Modeling

## Overview

Volatility modeling covers the advanced techniques for pricing options when volatility is not constant. This includes stochastic volatility models, local volatility, volatility surfaces, and the smile/skew observed in market prices.

## Subdomains

### 6.1 Historical and Realized Volatility
- Historical volatility calculation
- Realized volatility from high-frequency data
- Volatility estimators
- ARCH effects
- Volatility clustering
- Intraday patterns

### 6.2 Implied Volatility
- Black-Scholes inversion
- Volatility smile
- Volatility skew
- Volatility term structure
- Volatility surface
- Market conventions

### 6.3 Volatility Smiles and Skews
- Equity index smiles
- FX volatility skew
- Commodity volatility
- Smile dynamics
- Sticky strike vs sticky delta
- Risk reversals and butterflies

### 6.4 Volatility Term Structures
- Short-term vs long-term volatility
- Term structure models
- Forward volatility
- Volatility futures
- VIX term structure
- Seasonality

### 6.5 Volatility Surface Construction
- Interpolation methods
- Extrapolation techniques
- SABR parameterization
- SVI parameterization
- No-arbitrage constraints
- Surface calibration

### 6.6 SVI and SSVI
- SVI formula
- SSVI (stochastic SVI)
- Arbitrage-free parameterization
- Volatility surface arbitrage
- Calibration procedures
- Financial applications

### 6.7 Local Volatility
- Dupire equation
- Volatility from option prices
- Local volatility surface
- Calibration methods
- Advantages and limitations
- Financial applications

### 6.8 Stochastic Volatility
- Heston model
- SABR model
- Hull-White volatility
- Scott model
- Stein-Stein model
- General SV models

### 6.9 Heston Model
- Mean-reverting variance
- Square-root process
- Characteristic function
- Fourier pricing
- Calibration
- Extensions

### 6.10 SABR Model
- Stochastic alpha-beta-rho
- CEV model
- Smile dynamics
- Approximate formulas
- Implied volatility
- Calibration

### 6.11 Local-Stochastic Volatility
- Combining local and stochastic volatility
- Heston with local volatility
- SABR with local volatility
- Calibration challenges
- Pricing methods
- Financial applications

### 6.12 Rough Volatility
- Hurst parameter < 0.5
- Rough Bergomi
- Gatheral's rough volatility
- Fractional Brownian motion
- Volatility of volatility
- Market fit

### 6.13 Rough Bergomi
- Fractional Ornstein-Uhlenbeck
- Forward variance dynamics
- Volatility of volatility kernel
- Option pricing
- Calibration
- Performance

### 6.14 Bergomi Forward Variance Models
- Forward variance process
- Wishart process
- Multi-factor models
- Correlation structure
- Term structure
- Financial applications

### 6.15 Merton Jump-Diffusion
- Jump component
- Poisson process
- Jump size distribution
- Characteristic function
- Option pricing
- Calibration

### 6.16 Variance Gamma
- Pure jump process
- Gamma subordinator
- Time change
- Option pricing
- Volatility modeling
- Financial applications

### 6.17 Normal Inverse Gaussian
- Subordinated Brownian motion
- IG subordinator
- Semi-heavy tails
- Option pricing
- Calibration
- Financial applications

### 6.18 CGMY Processes
- Tempered stable processes
- CGMY parameters
- Lévy measure
- Option pricing
- Calibration
- Financial applications

### 6.19 Volatility-of-Volatility
- Vol-of-vol parameter
- SABR vol-of-vol
- Heston vol-of-vol
- Impact on smile
- Estimation
- Financial applications

### 6.20 VIX Construction and Derivatives
- VIX calculation methodology
- VIX futures
- VIX options
- Variance swaps
- Volatility derivatives
- Trading strategies

### 6.21 Variance and Volatility Swaps
- Variance swap definition
- Volatility swap definition
- Replication strategies
- VIX futures
- Gamma trading
- Financial applications

### 6.22 Gamma Swaps
- Gamma swap definition
- Convexity exposure
- Trading strategies
- Risk management
- Financial applications

### 6.23 Dispersion and Correlation Trading
- Index vs component volatility
- Dispersion trading
- Correlation swaps
- Trading strategies
- Risk management
- Financial applications

### 6.24 Smile Dynamics
- Sticky strike
- Sticky delta
- Sticky moneyness
- Regime switching
- Time decay
- Financial applications

### 6.25 Vanna-Volga
- Second-order Greeks
- Smile approximation
- Barrier options
- Exotic options
- Calibration
- Financial applications

### 6.26 Higher-Order Greeks
- Vanna, Volga, Charm, Vomma
- Third-order Greeks
- Risk management
- Hedging
- Financial applications

### 6.27 Volatility Surface Arbitrage
- No-arbitrage conditions
- Static arbitrage
- Calendar arbitrage
- Butterfly arbitrage
- Detection methods
- Financial applications

### 6.28 Volatility Calibration
- Objective functions
- Calibration algorithms
- Regularization
- Stability issues
- Model risk
- Financial applications

### 6.29 Volatility Stability and Limitations
- Calibration stability
- Model risk
- Overfitting
- Parameter uncertainty
- Out-of-sample performance
- Financial applications

## Learning Objectives

By mastering Volatility Modeling, one should be able to:

1. **Understand volatility smiles** and their causes
2. **Construct volatility surfaces** from market data
3. **Apply stochastic volatility models** (Heston, SABR)
4. **Calibrate models** to market data
5. **Price options** under advanced volatility models
6. **Understand local volatility** and its limitations
7. **Apply rough volatility** models
8. **Trade volatility derivatives** (variance swaps, VIX)
9. **Understand smile dynamics** and parameterizations
10. **Handle model risk** in volatility modeling

## Prerequisites

- Division 1: Mathematical Foundations (calculus, statistics)
- Division 2: Stochastic Finance (SDEs, Itô calculus)
- Division 5: Derivatives Pricing (Black-Scholes, Greeks)

## Connections to Other Divisions

- **Stochastic Finance**: SDEs for volatility processes
- **Derivatives Pricing**: Advanced option pricing methods
- **Numerical Methods**: Calibration and pricing algorithms
- **Risk Management**: Volatility risk and Greeks
- **Market Microstructure**: Realized volatility from high-frequency data

## Recommended Textbooks

1. *The Volatility Surface* - Jim Gatheral
2. *Stochastic Volatility Modeling* - Lorenzo Bergomi
3. *Option Valuation under Stochastic Volatility* - Lewis
4. *Volatility and Correlation* - Alexander
5. *The Heston Model and its Extensions* - Mikhailov and Nögel

## Assessment

Competency in Volatility Modeling is assessed through:

- **Model understanding**: Stochastic volatility models and local volatility
- **Calibration**: Fitting models to market data
- **Pricing**: Option pricing under advanced models
- **Surface construction**: Building arbitrage-free surfaces
- **Trading**: Volatility derivatives strategies
