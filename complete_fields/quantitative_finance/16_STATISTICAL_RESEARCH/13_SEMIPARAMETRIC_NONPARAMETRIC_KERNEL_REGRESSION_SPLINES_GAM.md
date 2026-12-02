---
title: "16.13 Semiparametric and Nonparametric Methods: Kernel Regression, Local Polynomial, Splines, GAMs, and Isotonic Regression"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/16_STATISTICAL_RESEARCH/13_SEMIPARAMETRIC_NONPARAMETRIC_KERNEL_REGRESSION_SPLINES_GAM.md
document_type: document
last_reviewed: 2026-11-30
---
# 16.13 Semiparametric and Nonparametric Methods: Kernel Regression, Local Polynomial, Splines, GAMs, and Isotonic Regression

## 16.13.1 Overview

Parametric models assume a specific functional form (linear, logistic). **Semiparametric** models combine parametric and nonparametric components (e.g., linear in some variables, flexible in others). **Nonparametric** methods make minimal assumptions about functional form, learning the relationship directly from data.

This chapter covers the main nonparametric/semiparametric tools for financial research:

1. **Kernel regression and kernel density estimation**.
2. **Local polynomial regression**.
3. **Splines and smoothing splines**.
4. **Generalized Additive Models (GAMs)**.
5. **Isotonic regression**.
6. **k-NN and kernel methods for classification**.
7. **Financial applications and pitfalls**.


## 16.13.2 Kernel Methods

### 16.13.1.1 Kernel Density Estimation (KDE)

Estimate probability density $f(x)$ from data $x_1,...,x_n$:

$$
\hat{f}(x) = \frac{1}{nh} \sum_{i=1}^{n} K\left(\frac{x - x_i}{h}\right),
$$

where $K$ is kernel function (Gaussian, Epanechnikov, etc.), $h$ is bandwidth.

**Bandwidth selection**: Silverman's rule $h = 0.9 \min(\hat{\sigma}, \text{IQR}/1.34) n^{-1/5}$; or cross-validation.

**Financial applications**:
- Estimate return distributions (fat tails, skewness).
- Estimate risk-neutral densities from option prices.
- Estimate conditional densities for VaR.

### 16.13.1.2 Kernel Regression (Nadaraya–Watson)

Estimate conditional mean $m(x) = \mathbb{E}[Y|X=x]$:

$$
\hat{m}(x) = \frac{\sum_{i=1}^{n} K_h(x - X_i) Y_i}{\sum_{i=1}^{n} K_h(x - X_i)},
$$

where $K_h(u) = \frac{1}{h}K(u/h)$.

**Properties**: consistent but biased at boundaries; sensitive to bandwidth.

**Financial applications**:
- Nonparametric factor models.
- Conditional expected returns.
- Volatility surfaces.

## 16.13.3 Local Polynomial Regression

Local polynomial regression fits polynomial locally, reducing boundary bias:

$$
\hat{m}(x) = \hat{\beta}_0, \quad \text{where } (\hat{\beta}_0,...,\hat{\beta}_p) = \arg\min_\beta \sum_i K_h(x-X_i) (Y_i - \sum_{j=0}^p \beta_j (X_i-x)^j)^2.
$$

**Local linear** ($p=1$) is most common — reduces bias vs. kernel regression.
**Local quadratic** ($p=2$) for curvature.

**Bandwidth**: larger $h$ → smoother but more bias; smaller $h$ → less bias but more variance. Use CV or plug-in.

## 16.13.4 Splines

### 16.13.4.1 Basis Splines (B-splines)

Piecewise polynomial functions with smooth joins at **knots**:

$$
m(x) = \sum_{j=1}^{J} \beta_j B_j(x),
$$

where $B_j$ are B-spline basis functions.

**Types**:
- **Regression splines**: fixed knots, estimate coefficients.
- **Smoothing splines**: minimize $\sum_i (Y_i - m(X_i))^2 + \lambda \int m''(x)^2 dx$ — smoothness penalty.

**Knot placement**: quantiles of $X$ (equal-frequency) or evenly spaced; more knots where function curves.

### 16.13.4.2 Financial Applications

- **Yield curves**: spline interpolation of bond yields.
- **Volatility surfaces**: spline smoothing of implied vol.
- **Term structure**: flexible modeling of interest rates.

## 16.13.5 Generalized Additive Models (GAMs)

GAMs extend linear models with nonlinear smooth terms:

$$
g(\mathbb{E}[Y]) = \beta_0 + \sum_{j=1}^{p} f_j(X_j),
$$

where $f_j$ are smooth functions (splines, kernels).

**Advantages**: interpretable (each $f_j$ shows effect of $X_j$), flexible, handles nonlinearity.
**Disadvantages**: assumes additivity (no interactions unless explicitly included).

**Financial applications**:
- Credit scoring: nonlinear effects of ratios.
- Return prediction: nonlinear factor exposures.
- Risk models: flexible volatility modeling.

## 16.13.6 Isotonic Regression

Isotonic regression fits monotone function:

$$
\hat{m} = \arg\min_m \sum_i (Y_i - m(X_i))^2 \quad \text{s.t. } m(x_i) \leq m(x_{i+1}) \text{ if } x_i \leq x_{i+1}.
$$

**Use cases**:
- Calibration: map predicted scores to probabilities monotonically.
- Credit scoring: PD must increase with risk score.
- Quantile regression: monotone quantile functions.

## 16.13.7 k-NN and Kernel Classification

### 16.13.7.1 k-Nearest Neighbors

Classify $x$ by majority vote of $k$ nearest neighbors in feature space. Simple but suffers in high dimensions (curse of dimensionality).

### 16.13.7.2 Kernel Classification

$$
\hat{P}(Y=1|X=x) = \frac{\sum_i K_h(x-X_i) Y_i}{\sum_i K_h(x-X_i)}.
$$

## 16.13.8 Financial Applications Summary

| Application | Method |
|---|---|
| Yield curve fitting | Splines, kernel regression |
| Volatility surface | Local polynomial, splines |
| Credit scoring | GAMs, isotonic calibration |
| Return prediction | Kernel regression, GAMs |
| Density estimation | KDE |
| Calibration | Isotonic regression |

## 16.13.9 Pitfalls

- **Bandwidth selection**: critical; too small → noisy, too large → biased.
- **Boundary bias**: kernel methods biased at edges; local polynomial fixes.
- **Curse of dimensionality**: nonparametric methods need lots of data in high dimensions.
- **Interpretability**: flexible but harder to interpret than parametric.
- **Computational cost**: kernel methods $O(n^2)$ for some applications.

## 16.13.10 References

- Nadaraya, E. A. (1964), "On Estimating Regression," *Theory of Probability & Its Applications*.
- Watson, G. S. (1964), "Smooth Regression Analysis," *Sankhya*.
- Hastie, T. J. and Tibshirani, R. J. (1990), *Generalized Additive Models*, Chapman & Hall.
- Wahba, G. (1990), *Spline Models for Observational Data*, SIAM.
- Fan, J. and Gijbels, I. (1996), *Local Polynomial Modelling and Its Applications*, Chapman & Hall.
- Silverman, B. W. (1986), *Density Estimation for Statistics and Data Analysis*, Chapman & Hall.
