---
title: "Division 8: Credit Risk and Credit Derivatives"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/08_CREDIT_RISK/00_DIVISION_OVERVIEW.md
document_type: document
last_reviewed: 2026-11-30
---
# Division 8: Credit Risk and Credit Derivatives

## Overview

Credit risk covers the modeling of default probability, loss given default, exposure at default, and the pricing of credit derivatives. This division includes structural models, reduced-form models, credit spreads, and credit portfolio modeling.

## Subdomains

### 8.1 Default Probability
- Probability of default (PD)
- Survival probability
- Hazard rates
- Default intensity
- Merton model
- Credit spreads
- Financial applications

### 8.2 Probability of Default
- PD estimation
- Historical default rates
- Market-implied PD
- Rating agencies
- Transition matrices
- Maturity adjustment
- Financial applications

### 8.3 Loss Given Default
- LGD estimation
- Recovery rates
- Seniority structures
- Collateral
- Recovery modeling
- Industry LGD
- Financial applications

### 8.4 Exposure at Default
- EAD calculation
- Potential future exposure
- Current exposure
- Exposure profiles
- Netting agreements
- Collateralization
- Financial applications

### 8.5 Recovery Rates
- Recovery rate estimation
- Historical recovery data
- Industry effects
- Seniority impact
- Causal factors
- Financial applications

### 8.6 Structural Credit Models
- Merton model
- Black-Cox model
- First passage time
- Asset value process
- Default threshold
- Limitations
- Financial applications

### 8.7 Merton Model
- Equity as option on assets
- Default when assets < debt
- PD from asset value
- Credit spread formula
- Calibration
- Extensions

### 8.8 Black-Cox Model
- Exponential default barrier
- Stochastic interest rates
- First passage time
- Closed-form solutions
- Calibration
- Financial applications

### 8.9 Reduced-Form Credit Models
- Hazard rate approach
- Default intensity
- Survival probability
- Cox process
- Jarrow-Turnbull
- Duffie-Singleton

### 8.10 Hazard Rates and Survival Probabilities
- Hazard rate definition
- Survival probability: exp(-∫λ)
- Intensity modeling
- Cox processes
- Credit spreads
- Financial applications

### 8.11 Credit Spread Modeling
- Spread term structure
- Hazard rate models
- Stochastic intensity
- Credit curve construction
- Calibration
- Financial applications

### 8.12 CDS Pricing
- CDS mechanics
- Hazard rate approach
- Survival probability
- Recovery rate
- Pricing formula
- Calibration

### 8.13 CDS Indices
- Index composition
- Tranche pricing
- Base correlation
- Standard tranches
- CDX/iTraxx
- Financial applications

### 8.14 Credit Curves
- Hazard rate curve
- Survival curve
- Bootstrap from CDS
- Interpolation
- Calibration
- Financial applications

### 8.15 Credit Migration Matrices
- Rating transitions
- Markov chains
- Generator matrix
- Migration risk
- Portfolio modeling
- Financial applications

### 8.16 CreditMetrics
- Gaussian copula
- Monte Carlo simulation
- Portfolio VaR
- Credit risk VaR
- Correlation estimation
- Financial applications

### 8.17 Vasicek ASRF
- Asymptotic single risk factor
- Regulatory capital
- Basel II formula
- Portfolio loss distribution
- Correlation parameter
- Financial applications

### 8.18 Credit Portfolio Models
- Correlation modeling
- Copula approaches
- Monte Carlo simulation
- Factor models
- Credit VaR
- Financial applications

### 8.19 Gaussian and Other Copula Models
- Gaussian copula
- t-copula
- Archimedean copulas
- Dynamic copulas
- Tail dependence
- Financial applications

### 8.20 Base Correlation
- Equity tranche correlation
- Compound correlation
- Base correlation mapping
- Tranche pricing
- Calibration
- Financial applications

### 8.21 Correlation Skew
- Implied correlation
- Base correlation skew
- Market quotes
- Model implications
- Trading strategies
- Financial applications

### 8.22 CDO and CLO Structures
- Securitization mechanics
- Tranche structure
- Waterfall
- Credit enhancement
- Modeling
- Financial applications

### 8.23 Tranche Valuation
- Gaussian copula
- Base correlation
- Expected loss
- Tranche spread
- Monte Carlo
- Financial applications

### 8.24 Default Clustering
- Correlated defaults
- Contagion
- Systemic risk
- Hawkes processes
- Factor models
- Financial applications

### 8.25 Hawkes Credit Models
- Self-exciting intensity
- Default clustering
- Parameter estimation
- Calibration
- Financial applications

### 8.26 Sovereign Credit Risk
- Country risk
- CDS spreads
- Contagion
- Political risk
- Financial applications

### 8.27 Wrong-Way Risk
- Correlation between exposure and default
- Risk management
- CVA adjustments
- Modeling
- Financial applications

### 8.28 Credit Stress Testing
- Scenario analysis
- Severe scenarios
- Recovery stress
- Regulatory requirements
- Financial applications

### 8.29 IFRS 9 and CECL Expected Credit Loss
- ECL calculation
- Forward-looking information
- PD, LGD, EAD modeling
- Stage classification
- Provisioning
- Financial applications

## Learning Objectives

By mastering Credit Risk, one should be able to:

1. **Model default probability** using structural and reduced-form approaches
2. **Estimate LGD and recovery rates**
3. **Calculate exposure at default**
4. **Price CDS and credit derivatives**
5. **Apply credit portfolio models**
6. **Understand CDO/CLO structures**
7. **Model correlated defaults**
8. **Apply regulatory capital formulas**
9. **Calculate expected credit loss**
10. **Manage credit risk in portfolios**

## Prerequisites

- Division 1: Mathematical Foundations (probability, statistics)
- Division 2: Stochastic Finance (SDEs, Poisson processes)
- Division 3: Financial Economics (risk-neutral pricing)

## Connections to Other Divisions

- **Stochastic Finance**: Intensity processes and hazard rates
- **Derivatives Pricing**: Credit derivatives pricing
- **Risk Management**: Credit VaR and ECL
- **XVA**: CVA incorporates credit risk
- **Portfolio Theory**: Credit portfolio optimization

## Recommended Textbooks

1. *Credit Risk Modeling* - Tasche
2. *Credit Derivatives Pricing Models* - Philipp Schönbucher
3. *The Econometrics of Financial Markets* - Campbell, Lo, MacKinlay
4. *Credit Risk* - Darrell Duffie and Kenneth Singleton

## Assessment

Competency in Credit Risk is assessed through:

- **Default modeling**: Structural and reduced-form models
- **Derivative pricing**: CDS and tranche pricing
- **Portfolio modeling**: Correlated defaults and VaR
- **Regulatory compliance**: Basel formulas and ECL
- **Risk management**: Credit risk measurement
