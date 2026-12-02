---
title: Probability Distributions in Quantitative Finance
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/02_MATHEMATICAL_FOUNDATIONS/19_PROBABILITY_DISTRIBUTIONS.md
document_type: document
last_reviewed: 2026-11-30
---
# Probability Distributions in Quantitative Finance

## Definition

Probability distributions describe how values are distributed for random variables. In finance, they model asset returns, risk factors, and are fundamental to pricing, risk management, and statistical inference.

## Discrete Distributions

### Bernoulli Distribution

**Definition**: X ∈ {0,1} with P(X=1) = p, P(X=0) = 1-p

**PMF**: P(X=k) = pᵏ(1-p)¹⁻ᵏ

**Mean**: E[X] = p

**Variance**: Var(X) = p(1-p)

**Financial Application**: 
- Default/no-default events
- Binary outcomes
- Success/failure modeling

### Binomial Distribution

**Definition**: Number of successes in n independent Bernoulli trials.

**PMF**: P(X=k) = C(n,k) pᵏ(1-p)ⁿ⁻ᵏ

**Mean**: E[X] = np

**Variance**: Var(X) = np(1-p)

**Financial Application**: 
- Number of defaults in portfolio
- Binomial option pricing
- Credit risk aggregation

### Poisson Distribution

**PMF**: P(X=k) = e^{-λ}λᵏ/k!

**Mean**: E[X] = λ

**Variance**: Var(X) = λ

**Financial Application**: 
- Number of trades in time interval
- Jump arrivals in jump-diffusion
- Rare event modeling

### Geometric Distribution

**PMF**: P(X=k) = (1-p)ᵏ⁻¹p for k = 1,2,...

**Mean**: E[X] = 1/p

**Variance**: Var(X) = (1-p)/p²

**Financial Application**: 
- Time until first success
- Trading frequency
- Default time modeling

### Negative Binomial Distribution

**PMF**: P(X=k) = C(k+r-1,k) pʳ(1-p)ᵏ

**Mean**: E[X] = r(1-p)/p

**Variance**: Var(X) = r(1-p)/p²

**Financial Application**: 
- Number of failures before r successes
- Overdispersed count data
- Insurance claim modeling

## Continuous Distributions

### Uniform Distribution

**PDF**: f(x) = 1/(b-a) for x ∈ [a,b]

**Mean**: E[X] = (a+b)/2

**Variance**: Var(X) = (b-a)²/12

**Financial Application**: 
- Random number generation
- Prior distributions
- Uniform priors in Bayesian analysis

### Normal (Gaussian) Distribution

**PDF**: f(x) = (1/√(2πσ²))exp(-(x-μ)²/(2σ²))

**Mean**: E[X] = μ

**Variance**: Var(X) = σ²

**Properties**:
- Symmetric
- Bell-shaped
- Determined by mean and variance
- CLT limit distribution

**Financial Application**: 
- Log-normal model for asset prices
- Black-Scholes assumptions
- Factor models

### Log-Normal Distribution

**Definition**: If ln(X) ~ N(μ,σ²), then X is log-normal.

**PDF**: f(x) = (1/(xσ√(2π)))exp(-(ln x - μ)²/(2σ²)) for x > 0

**Mean**: E[X] = exp(μ + σ²/2)

**Variance**: Var(X) = exp(2μ + σ²)(exp(σ²) - 1)

**Financial Application**: 
- Asset prices (Sₜ = S₀exp(μt + σWₜ))
- Positive random variables
- Geometric Brownian motion

### Exponential Distribution

**PDF**: f(x) = λe^{-λx} for x ≥ 0

**Mean**: E[X] = 1/λ

**Variance**: Var(X) = 1/λ²

**Memoryless Property**: P(X > s+t | X > s) = P(X > t)

**Financial Application**: 
- Inter-arrival times
- Default time modeling
- Poisson process inter-arrivals

### Gamma Distribution

**PDF**: f(x) = (βᵅ/Γ(α))x^{α-1}e^{-βx} for x ≥ 0

**Mean**: E[X] = α/β

**Variance**: Var(X) = α/β²

**Special Cases**:
- α = 1: Exponential
- α = n/2, β = 1/2: Chi-square with n degrees of freedom

**Financial Application**: 
- Sum of exponential random variables
- Bayesian inference
- Risk aggregation

### Beta Distribution

**PDF**: f(x) = (x^{α-1}(1-x)^{β-1})/B(α,β) for x ∈ [0,1]

**Mean**: E[X] = α/(α+β)

**Variance**: Var(X) = αβ/((α+β)²(α+β+1))

**Financial Application**: 
- Bayesian parameter estimation
- Distribution of recovery rates
- Proportions and percentages

### Student's t Distribution

**PDF**: f(x) = Γ((ν+1)/2)/(√(νπ)Γ(ν/2))(1 + x²/ν)^{-(ν+1)/2}

**Mean**: E[X] = 0 for ν > 1

**Variance**: Var(X) = ν/(ν-2) for ν > 2

**Properties**:
- Heavier tails than normal
- Converges to normal as ν → ∞

**Financial Application**: 
- Fat-tailed return distributions
- Robust statistics
- Small sample inference

### Chi-Square Distribution

**PDF**: f(x) = (1/(2^{k/2}Γ(k/2)))x^{k/2-1}e^{-x/2} for x ≥ 0

**Mean**: E[X] = k

**Variance**: Var(X) = 2k

**Financial Application**: 
- Goodness-of-fit tests
- Variance estimation
- Portfolio variance testing

### Cauchy Distribution

**PDF**: f(x) = 1/(πγ[1 + ((x-x₀)/γ)²])

**Properties**:
- No defined mean or variance
- Very heavy tails
- Stable distribution

**Financial Application**: 
- Extreme returns
- Robust statistics examples
- Stable distributions

## Multivariate Distributions

### Multivariate Normal

**PDF**: f(x) = (2π)^{-n/2}|Σ|^{-1/2}exp(-½(x-μ)ᵀΣ⁻¹(x-μ))

**Mean**: E[X] = μ

**Covariance**: Cov(X) = Σ

**Financial Application**: 
- Joint distribution of asset returns
- Factor models
- Portfolio theory

### Multivariate t Distribution

**Properties**: Heavier tails than multivariate normal.

**Financial Application**: 
- Joint fat tails
- Copula alternatives
- Robust multivariate analysis

### Mixture Distributions

**Definition**: Weighted sum of component distributions.

**Financial Application**: 
- Regime-switching models
- Heterogeneous populations
- Hidden Markov models

## Distribution Properties

### Moments

**n-th Moment**: E[Xⁿ]

**Central Moment**: E[(X - μ)ⁿ]

**Skewness**: E[(X-μ)³]/σ³

**Kurtosis**: E[(X-μ)⁴]/σ⁴

**Financial Application**: 
- Return distribution characterization
- Risk measurement
- Higher-moment models

### Tail Behavior

**Heavy Tails**: Slower decay than exponential.

**Light Tails**: Faster decay than exponential.

**Financial Application**: 
- Extreme value theory
- Tail risk
- Stress testing

## Applications in Quantitative Finance

### 1. Asset Return Modeling

**Normal Distribution**: Traditional assumption, may underestimate tail risk.

**Student's t**: Captures fat tails.

**Mixture Models**: Captures skewness and kurtosis.

**Financial Application**: 
- Return distribution fitting
- Risk modeling
- Option pricing

### 2. Risk Measurement

**VaR**: Quantile of loss distribution.

**ES**: Expected loss beyond VaR.

**Financial Application**: 
- Both depend on assumed distribution
- Heavy-tailed distributions give higher tail risk
- Stress testing

### 3. Credit Risk

**Poisson**: Number of defaults.

**Beta**: Recovery rates.

**Binomial**: Default events.

**Financial Application**: 
- Credit portfolio models
- CDO valuation
- Default correlation

### 4. Option Pricing

**Log-Normal**: Black-Scholes assumes log-normal prices.

**Jump-Diffusion**: Mixture of normal and Poisson.

**Stochastic Volatility**: Complex distribution for returns.

**Financial Application**: 
- Model calibration
- Implied distributions
- Smile modeling

### 5. Monte Carlo Simulation

**Distribution Sampling**: Generate samples from specified distributions.

**Financial Application**: 
- Option pricing
- Risk simulation
- Strategy testing

## Estimation and Fitting

### Parameter Estimation

**Method of Moments**: Match sample moments to theoretical moments.

**Maximum Likelihood**: Maximize likelihood of observed data.

**Bayesian Estimation**: Combine prior with likelihood.

**Financial Application**: 
- Model calibration
- Parameter estimation
- Uncertainty quantification

### Goodness of Fit

**Chi-Square Test**: Compare observed vs expected frequencies.

**Kolmogorov-Smirnov Test**: Compare empirical and theoretical CDFs.

**Anderson-Darling Test**: Weighted comparison emphasizing tails.

**Financial Application**: 
- Model validation
- Distribution selection
- Backtesting

## Common Pitfalls

1. **Normality assumption**: Financial returns often have fat tails
2. **Stationarity**: Parameters may change over time
3. **Tail dependence**: Marginal distributions don't capture joint tail behavior
4. **Parameter uncertainty**: Estimated parameters have sampling error
5. **Overfitting**: Complex distributions may overfit historical data

## Key References

- *Statistical Distributions* - Evans, Hastings, and Peacock
- *Continuous Univariate Distributions* - Johnson, Kotz, and Balakrishnan
- *Extreme Value Theory* - Embrechts, Klüppelberg, and Mikosch

## Exercises

1. Compute moments of log-normal distribution
2. Fit Student's t to return data
3. Generate samples from multivariate normal
4. Apply chi-square goodness-of-fit test
5. Compare tail behavior of normal vs t distribution
