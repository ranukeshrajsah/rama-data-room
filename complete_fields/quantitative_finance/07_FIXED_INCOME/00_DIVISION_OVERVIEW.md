---
title: "Division 7: Fixed Income and Interest Rate Modeling"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/07_FIXED_INCOME/00_DIVISION_OVERVIEW.md
document_type: document
last_reviewed: 2026-11-30
---
# Division 7: Fixed Income and Interest Rate Modeling

## Overview

Fixed income and interest rate modeling covers the mathematics of bond pricing, yield curves, and the sophisticated models used to value interest rate derivatives and manage interest rate risk.

## Subdomains

### 7.1 Bond Valuation
- Zero-coupon bonds
- Coupon bonds
- Yield to maturity
- Clean vs dirty prices
- Accrued interest
- Day count conventions
- Price-yield relationship

### 7.2 Yield to Maturity
- YTM calculation
- Approximation formulas
- Spot rates vs YTM
- Yield curve construction
- Par yields
- Bootstrap methodology
- Forward rates

### 7.3 Spot, Forward and Par Rates
- Spot rate curve
- Forward rate curve
- Par yield curve
- Relationships between curves
- Bootstrap from market prices
- Interpolation methods
- Curve construction

### 7.4 Term Structure of Interest Rates
- Yield curve shapes
- Expectations hypothesis
- Liquidity preference
- Preferred habitat
- Term premium
- Empirical term structure
- Financial applications

### 7.5 Bootstrapping
- Zero curve from coupon bonds
- Iterative method
- Multiple curve framework
- OIS discounting
- SOFR transition
- Curve consistency
- Financial applications

### 7.6 Discount and Projection Curves
- Discounting curve
- Projection curve
- Dual curve framework
- Collateralized swaps
- CSA agreements
- OIS vs LIBOR
- Implementation

### 7.7 OIS Discounting
- Rationale for OIS discounting
- Multi-curve framework
- Tenor basis
- Spread adjustment
- Market practice
- Financial applications

### 7.8 Multi-Curve Framework
- Discount curve vs projection curve
- Tenor basis swaps
- Basis spread
- Curve construction
- Cross-currency basis
- Financial applications

### 7.9 SOFR and Benchmark Transition
- LIBOR discontinuation
- SOFR characteristics
- SOFR curve construction
- Term SOFR
- Transition impact
- Market implications

### 7.10 Duration and Convexity
- Macaulay duration
- Modified duration
- Dollar duration
- Convexity
- Key rate duration
- Portfolio duration
- Financial applications

### 7.11 DV01 and Key-Rate Duration
- DV01 definition
- Key rate duration
- Hedging with futures
- Risk mapping
- Portfolio sensitivity
- Financial applications

### 7.12 Nelson-Siegel and Nelson-Siegel-Svensson
- Nelson-Siegel parameterization
- Nelson-Siegel-Svensson extension
- Interpretation of parameters
- Fitting to market data
- Smoothness properties
- Financial applications

### 7.13 Principal Component Analysis of Yield Curves
- Level, slope, curvature factors
- PCA methodology
- Factor interpretation
- Variance explained
- Risk management
- Financial applications

### 7.14 Vasicek Model
- Mean-reverting short rate
- Ornstein-Uhlenbeck process
- Bond pricing formula
- Zero-coupon bonds
- Yield curve dynamics
- Calibration

### 7.15 Cox-Ingersoll-Ross
- Square-root process
- Non-negative rates
- Bond pricing formula
- Affine term structure
- Calibration
- Financial applications

### 7.16 Hull-White
- Extended Vasicek
- Time-dependent parameters
- Fitting to initial curve
- Trinomial trees
- Calibration
- Financial applications

### 7.17 Black-Karasinski
- Log-normal rates
- Positive rates
- Fitting to curve
- Numerical methods
- Calibration
- Financial applications

### 7.18 Heath-Jarrow-Morton
- Forward rate process
- No-arbitrage condition
- Volatility structure
- Implementation
- Calibration
- Financial applications

### 7.19 Libor Market Model
- Libor rate dynamics
- Log-normal forward rates
- Cap/Floor pricing
- Swaption pricing
- Correlation structure
- Calibration

### 7.20 Cheyette Models
- Markovian HJM
- Low-dimensional
- Computational efficiency
- Calibration
- Financial applications

### 7.21 Gaussian Term-Structure Models
- Multi-factor Gaussian
- Affine models
- Bond pricing
- Option pricing
- Calibration
- Financial applications

### 7.22 Caps, Floors and Collars
- Cap pricing
- Floor pricing
- Collar pricing
- Black model
- Caplet/Floorlet
- Financial applications

### 7.23 Swaps and Swaptions
- Interest rate swaps
- Swaption pricing
- Black model
- Lattice methods
- Monte Carlo
- Financial applications

### 7.24 Bermudan Swaptions
- Early exercise
- Lattice methods
- Monte Carlo
- Longstaff-Schwartz
- Financial applications

### 7.25 Mortgage Prepayment Modeling
- Prepayment risk
- PSA models
- CPR and SMM
- Prepayment options
- MBS valuation
- Financial applications

### 7.26 Callable and Putable Bonds
- Embedded options
- OAS calculation
- Option-adjusted spread
- Valuation methods
- Trees and Monte Carlo
- Financial applications

### 7.27 Inflation-Linked Securities
- TIPS
- Inflation swaps
- Inflation caps/floors
- Inflation modeling
- Jarrow-Yildirim model
- Financial applications

### 7.28 Real and Nominal Rate Modeling
- Real rate dynamics
- Inflation dynamics
- Fisher equation
- Inflation-linked derivatives
- Model calibration
- Financial applications

### 7.29 Repo and Funding Curves
- Repo rates
- Funding spreads
- Secured funding
- Unsecured funding
- Basis curves
- Financial applications

### 7.30 Bond Futures and Cheapest-to-Deliver
- Treasury futures
- CTD calculation
- Conversion factors
- Futures pricing
- Delivery options
- Financial applications

### 7.31 Convexity Adjustments
- Futures convexity
- Forward convexity
- Timing adjustments
- Quanto adjustments
- Financial applications

### 7.32 Interest Rate Risk Management
- Duration gap
- Convexity gap
- Immunization
- ALM
- Hedging strategies
- Financial applications

## Learning Objectives

By mastering Fixed Income and Interest Rate Modeling, one should be able to:

1. **Value bonds** using appropriate discount curves
2. **Construct yield curves** from market data
3. **Apply duration and convexity** for risk management
4. **Use term structure models** (Vasicek, Hull-White, HJM)
5. **Price interest rate derivatives** (caps, floors, swaptions)
6. **Handle multi-curve frameworks** (OIS discounting)
7. **Model prepayment risk** in MBS
8. **Understand inflation-linked securities**
9. **Manage interest rate risk** in portfolios
10. **Calibrate models** to market data

## Prerequisites

- Division 1: Mathematical Foundations (calculus, probability)
- Division 2: Stochastic Finance (SDEs, Itô calculus)
- Division 3: Financial Economics (no-arbitrage)

## Connections to Other Divisions

- **Stochastic Finance**: SDEs for interest rate processes
- **Derivatives Pricing**: Interest rate derivatives
- **Credit Risk**: Credit spreads and risky rates
- **XVA**: Funding and discounting
- **Risk Management**: Interest rate risk measurement

## Recommended Textbooks

1. *Fixed Income Securities* - Bruce Tuckman
2 *Interest Rate Models - Theory and Practice* - Damiano Brigo and Fabio Mercurio
3. *Options, Futures, and Other Derivatives* - John Hull (interest rate chapters)
4. *Fixed Income Mathematics* - Frank Fabozzi

## Assessment

Competency in Fixed Income is assessed through:

- **Bond valuation**: Zero-coupon and coupon bonds
- **Curve construction**: Bootstrapping and interpolation
- **Model application**: Term structure models
- **Derivative pricing**: Caps, floors, swaptions
- **Risk management**: Duration, convexity, DV01
