---
title: "Division 2: Stochastic Finance"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/03_STOCHASTIC_FINANCE/00_DIVISION_OVERVIEW.md
document_type: document
last_reviewed: 2026-11-30
---
# Division 2: Stochastic Finance

## Overview

Stochastic finance provides the mathematical foundation for modeling randomness in financial markets. This division covers probability spaces, stochastic processes, stochastic calculus, and the theory that underpins modern quantitative finance, particularly option pricing and risk management.

## Subdomains

### 2.1 Probability Spaces and Filtrations
- Sample spaces and sigma-algebras
- Probability measures
- Filtrations and information flow
- Adapted processes
- Stopping times
- Optional sigma-algebra
- Financial time evolution

### 2.2 Brownian Motion and Wiener Processes
- Definition and properties
- Construction of Brownian motion
- Wiener measure
- Path properties (continuity, nowhere differentiability)
- Quadratic variation
- Markov property
- Scaling properties
- Multi-dimensional Brownian motion
- Financial applications as noise source

### 2.3 Geometric Brownian Motion
- Definition: dS = μSdt + σSdW
- Solution: Sₜ = S₀exp((μ-σ²/2)t + σWₜ)
- Log-normal property
- Martingale property (when μ = r)
- Black-Scholes model foundation
- Parameter interpretation
- Simulation methods

### 2.4 Itô Calculus and Itô's Lemma
- Itô integral definition
- Itô's lemma for functions of SDEs
- Chain rule in stochastic calculus
- Multi-dimensional Itô's lemma
- Product rule (Itô product rule)
- Integration by parts
- Financial applications: derivatives, Greeks

### 2.5 Stratonovich Calculus
- Stratonovich integral definition
- Comparison with Itô integral
- Chain rule similarity to ordinary calculus
- Conversion between Itô and Stratonovich
- Applications in physics-based models
- Financial applications (limited)

### 2.6 Stochastic Differential Equations
- Definition and interpretation
- Strong and weak solutions
- Existence and uniqueness theorems
- Linear SDEs (Ornstein-Uhlenbeck, etc.)
- Geometric Brownian motion
- Multi-dimensional SDEs
- Numerical solution methods
- Financial applications: asset prices, rates

### 2.7 Strong and Weak Solutions
- Strong solution: pathwise uniqueness
- Weak solution: uniqueness in law
- Girsanov transformation
- Change of measure
- Financial applications: model calibration

### 2.8 Existence and Uniqueness of SDE Solutions
- Lipschitz conditions
- Linear growth conditions
- Picard iteration
- Global existence
- Uniqueness theorems
- Financial applications: model validity

### 2.9 Martingales and Local Martingales
- Martingale definition
- Martingale property under filtration
- Examples: Brownian motion, discounted prices
- Local martingales
- Martingale representation theorem
- Financial applications: risk-neutral pricing

### 2.10 Semimartingales
- Definition and decomposition
- Itô processes as semimartingales
- Quadratic variation
- Predictable compensator
- Financial applications: general processes

### 2.11 Stopping Times and Optional Sampling
- Stopping time definition
- Optional stopping theorem
- Bounded stopping times
- Martingale convergence
- Financial applications: American options, optimal stopping

### 2.12 Quadratic Variation and Covariation
- Definition for semimartingales
- Quadratic variation of Brownian motion
- Covariation
- Itô isometry
- Financial applications: volatility, correlation

### 2.13 Girsanov Theorem
- Change of probability measure
- Radon-Nikodym derivative
- Brownian motion under new measure
- Market price of risk
- Financial applications: risk-neutral pricing

### 2.14 Change of Probability Measures
- Equivalent martingale measures
- Complete vs incomplete markets
- Fundamental theorem of asset pricing
- Unique vs multiple measures
- Financial applications: arbitrage-free pricing

### 2.15 Feynman-Kac Representation
- PDE to stochastic process connection
- Expectation representation of PDE solutions
- Parabolic PDEs
- Financial applications: option pricing PDEs

### 2.16 Poisson Processes
- Definition and properties
- Exponential inter-arrival times
- Independent increments
- Compound Poisson processes
- Financial applications: jumps, defaults

### 2.17 Compound Poisson Processes
- Poisson process with random jump sizes
- Lévy-Khintchine representation
- Moment generating function
- Financial applications: jump-diffusion models

### 2.18 Jump-Diffusion Processes
- Merton jump-diffusion model
- Combination of diffusion and jumps
- Calibration to market
- Financial applications: equity options, credit

### 2.19 Lévy Processes and Lévy-Itô Decomposition
- Lévy process definition
- Lévy-Khintchine formula
- Lévy-Itô decomposition
- Infinite activity vs finite activity
- Financial applications: VG, CGMY, NIG models

### 2.20 Markov Processes and Markov Chains
- Markov property
- Discrete-time Markov chains
- Continuous-time Markov chains
- Transition matrices
- Financial applications: regime switching, credit ratings

### 2.21 Diffusion Processes
- Itô diffusions
- Generator
- Kolmogorov forward/backward equations
- Stationary distributions
- Financial applications: mean-reverting models

### 2.22 Affine Processes
- Definition: affine drift and diffusion
- Affine term structure models
- Fourier transform methods
- Financial applications: interest rates, options

### 2.23 Fractional Brownian Motion
- Hurst parameter
- Long memory processes
- Rough volatility
- Financial applications: volatility modeling

### 2.24 Rough Paths and Rough Volatility
- Rough path theory
- Volatility as rough process
- Gatheral's rough volatility model
- Financial applications: volatility smile

### 2.25 Hawkes Processes
- Self-exciting point processes
- Kernel functions
- Clustering
- Financial applications: order flow, default clustering

### 2.26 Stochastic Integration
- Itô integral construction
- Predictable integrands
- Itô isometry
- Martingale integrals
- Financial applications: trading strategies

### 2.27 Stochastic Control
- Dynamic programming principle
- Hamilton-Jacobi-Bellman equation
- Optimal stopping
- Merton portfolio problem
- Financial applications: portfolio optimization, execution


## Learning Objectives

By mastering Stochastic Finance, one should be able to:

1. **Construct probability spaces** for financial models
2. **Understand Brownian motion** as fundamental building block
3. **Apply Itô's lemma** to functions of stochastic processes
4. **Solve SDEs** analytically and numerically
5. **Use martingale theory** for pricing and hedging
6. **Apply Girsanov theorem** for change of measure
7. **Model jumps** with Poisson and Lévy processes
8. **Understand stopping times** for American options
9. **Apply stochastic control** to portfolio optimization
10. **Connect PDEs and stochastic processes** via Feynman-Kac

## Prerequisites

- Division 1: Mathematical Foundations (especially probability theory, measure theory, PDEs)
- Familiarity with stochastic processes
- Understanding of financial markets and derivatives

## Connections to Other Divisions

- **Mathematical Foundations**: Probability and measure theory provide foundation
- **Financial Economics**: Asset pricing theory uses stochastic calculus
- **Derivatives Pricing**: Stochastic calculus is essential for option pricing
- **Fixed Income**: Interest rate models are SDEs
- **Numerical Methods**: SDEs require numerical solution methods
- **Risk Management**: Stochastic models underpin risk measurement

## Recommended Textbooks

1. *Stochastic Calculus for Finance I & II* - Steven Shreve
2. *Brownian Motion and Stochastic Calculus* - Ioannis Karatzas and Steven Shreve
3. *Continuous-Time Finance* - Robert Merton
4. *Stochastic Differential Equations* - Bernt Øksendal
5. *Financial Calculus* - Martin Baxter and Andrew Rennie

## Assessment

Competency in Stochastic Finance is assessed through:

- **Theoretical understanding**: Proofs, derivations, and conceptual mastery
- **Computational proficiency**: Solving SDEs, simulating processes
- **Application**: Applying stochastic calculus to financial problems
- **Model construction**: Building and calibrating stochastic models
