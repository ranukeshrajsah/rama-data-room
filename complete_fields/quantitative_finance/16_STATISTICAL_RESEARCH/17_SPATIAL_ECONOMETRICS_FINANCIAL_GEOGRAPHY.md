---
title: "16.17 Spatial Econometrics for Financial Applications: Spatial Autoregression, Spatial Error Models, Spatial Durbin, and Financial Geography"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/16_STATISTICAL_RESEARCH/17_SPATIAL_ECONOMETRICS_FINANCIAL_GEOGRAPHY.md
document_type: document
last_reviewed: 2026-11-30
---
# 16.17 Spatial Econometrics for Financial Applications: Spatial Autoregression, Spatial Error Models, Spatial Durbin, and Financial Geography

## 16.17.1 Overview

**Spatial econometrics** models relationships where observations are not independent — values at one location affect values at nearby locations. In finance, this applies to:

- **Regional economics**: state/county-level economic indicators.
- **Real estate**: property prices, mortgage markets.
- **Banking**: branch networks, regional credit conditions.
- **Trade**: international trade flows, supply chains.
- **Contagion**: regional financial crises.

This chapter covers the main spatial econometric models and their financial applications.

## 16.17.2 Spatial Dependence

### 16.17.2.1 Why Spatial?

Financial variables exhibit spatial correlation:
- **Regional shocks**: local economic conditions affect nearby areas.
- **Contagion**: crises spread geographically.
- **Arbitrage**: price differences across regions persist due to frictions.
- **Networks**: firms/banks connected across regions.

### 16.17.2.2 Spatial Weight Matrix

Define $W$ as $n \times n$ matrix of spatial weights $w_{ij}$:
- **Contiguity**: $w_{ij} = 1$ if regions $i,j$ share border.
- **Distance**: $w_{ij} = 1/d_{ij}$ or $1/d_{ij}^2$.
- **Economic distance**: based on trade flows, credit exposure.
- **Row-standardized**: $w_{ij} = w_{ij} / \sum_j w_{ij}$.

## 16.17.3 Spatial Autoregressive Models

### 16.17.3.1 Spatial Lag Model (SAR)

Dependent variable depends on neighbors:

$$
y = \rho W y + X\beta + \varepsilon, \quad \varepsilon \sim N(0, \sigma^2 I),
$$

where $\rho$ is spatial autoregressive coefficient.

**Interpretation**: $\rho > 0$ means positive spatial spillovers.

### 16.17.3.2 Spatial Error Model (SEM)

Error term is spatially correlated:

$$
y = X\beta + u, \quad u = \lambda W u + \varepsilon.

$$

### 16.17.3.3 Spatial Durbin Model (SDM)

Combines lag and error:

$$
y = \rho W y + X\beta + W X \theta + \varepsilon.

$$

Captures both direct and indirect effects.

## 16.17.4 Estimation

### 16.17.4.1 Maximum Likelihood

Spatial models require ML or GMM due to endogenous $Wy$.

**Log-likelihood** (SAR):

$$
\ln L = -\frac{n}{2}\ln(2\pi\sigma^2) + \ln|I - \rho W| - \frac{1}{2\sigma^2}(y - \rho Wy - X\beta)^\top(y - \rho Wy - X\beta).

$$

The Jacobian term $\ln|I - \rho W|$ accounts for spatial dependence.

### 16.17.4.2 GMM

Instrumental variables approach: use $WX$ as instruments for $Wy$.

### 16.17.4.3 Software

- **R**: `spdep`, `splm`.
- **Python**: `spreg` (PySAL), `libpysal`.
- **Stata**: `spreg`, `xsmle`.

## 16.17.5 Financial Applications

### 16.17.5.1 Regional Economic Indicators

- **State-level GDP**: spatial spillovers from neighboring states.
- **Unemployment**: regional labor market interdependence.
- **Housing prices**: spatial price diffusion.

### 16.17.5.2 Banking and Credit

- **Branch networks**: credit conditions propagate through branches.
- **Regional credit**: local bank health affects regional lending.
- **Mortgage markets**: spatial patterns in foreclosure, delinquency.

### 16.17.5.3 Real Estate

- **Property prices**: spatial autocorrelation in prices.
- **Commercial real estate**: regional office markets.
- **REIT performance**: geographic diversification effects.

### 16.17.5.4 International Finance

- **Exchange rates**: regional currency co-movements.
- **Sovereign debt**: contagion across countries.
- **Trade flows**: spatial patterns in bilateral trade.

### 16.17.5.5 Contagion and Crises

- **Financial crises**: spatial spread of banking crises.
- **Sovereign defaults**: regional default clustering.
- **Pandemic effects**: geographic spread of economic shocks.

## 16.17.6 Spatial Panel Data

### 16.17.6.1 Spatial Panel Models

Combine spatial and panel (time + space) dimensions:

$$
y_{it} = \rho \sum_j w_{ij} y_{jt} + X_{it}\beta + \mu_i + \lambda_t + \varepsilon_{it},
$$

where $\mu_i$ are region fixed effects, $\lambda_t$ are time fixed effects.

### 16.17.6.2 Financial Applications

- **Banking panels**: bank performance across regions over time.
- **Real estate panels**: property prices across cities over time.
- **Regional macro**: GDP, unemployment across states.

## 16.17.7 Spatial Quantile Regression

Model spatial dependence in quantiles (e.g., upper tail of house prices):

$$
Q_\tau(y_i) = \rho_\tau \sum_j w_{ij} y_j + X_i\beta_\tau + \varepsilon_i.

$$

Useful for tail risk and extreme events.

## 16.17.8 Network Econometrics

Alternative to geographic space: **network space** based on:
- Trade flows.
- Credit exposure.
- Ownership links.
- Supply chains.

**Spatial weight matrix** becomes adjacency matrix of financial network.

## 16.17.9 Pitfalls

- **Weight matrix specification**: results sensitive to $W$ choice.
- **Endogeneity**: $Wy$ correlated with error term.
- **Interpretation**: direct vs. indirect effects complex.
- **Computational cost**: ML estimation expensive for large $n$.
- **Non-stationarity**: spatial processes may be non-stationary.

## 16.17.10 Worked Example: Regional Housing Prices

Setup: 100 US counties, quarterly house price index 2000-2023.

1. **Spatial weights**: contiguity + distance decay.
2. **Model**: spatial lag $y = \rho Wy + X\beta + \varepsilon$.
3. **Covariates**: income, unemployment, mortgage rates, population.
4. **Results**: $\hat{\rho} = 0.35$ — significant spatial spillovers.
5. **Interpretation**: 1% increase in neighbor prices → 0.35% increase in own prices.

## 16.17.11 References

- Anselin, L. (1988), *Spatial Econometrics: Methods and Models*, Kluwer.
- Anselin, L. (2001), "Spatial Effects in Econometric Practice," *Journal of Regional Science*.
- LeSage, J. and Pace, R. K. (2009), *Introduction to Spatial Econometrics*, Chapman & Hall/CRC.
- Elhorst, J. P. (2014), *Spatial Econometrics: From Cross-Sectional Data to Spatial Panels*, Springer.
- Kelejian, H. H. and Prucha, I. R. (1998), "A Generalized Spatial Two-Stage Least Squares Procedure for Estimating a Spatial Autoregressive Model with Autoregressive Disturbances," *Journal of Real Estate Finance and Economics*.
- Gibbons, S. and Overman, H. G. (2012), "Mostly Pointless Spatial Econometrics?," *Journal of Regional Science*.
