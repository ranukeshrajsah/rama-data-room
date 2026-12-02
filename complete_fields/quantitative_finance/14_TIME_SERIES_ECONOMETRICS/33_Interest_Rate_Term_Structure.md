---
title: 33. Interest Rate Modeling and the Term Structure
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/14_TIME_SERIES_ECONOMETRICS/33_Interest_Rate_Term_Structure.md
document_type: document
last_reviewed: 2026-11-30
---
# 33. Interest Rate Modeling and the Term Structure

## 33.1 The Term Structure Problem

Modeling interest rates across maturities — the **yield curve** — is central to fixed income. The term structure reflects expectations of future rates, term premia, and risk factors.

### 33.1.1 Key Concepts

- **Short rate:** instantaneous risk-free rate $r_t$.
- **Bond price:** $P(t,T) = \mathbb{E}[e^{-\int_t^T r_s ds}]$ — discounted expected payoff.
- **Yield:** $y(t,T) = -\ln P(t,T)/(T-t)$ — annualized return.
- **Forward rate:** $f(t,T) = -\partial \ln P(t,T)/\partial T$ — instantaneous forward.

## 33.2 Single-Factor Models

### 33.2.1 Vasicek Model

$$
dr_t = \kappa(\theta - r_t)dt + \sigma dW_t,
$$

mean-reverting Gaussian short rate. Bond prices have closed form. Allows negative rates — acceptable post-2008.

### 33.2.2 CIR Model

$$
dr_t = \kappa(\theta - r_t)dt + \sigma\sqrt{r_t} dW_t,
$$

square-root diffusion — keeps rates positive. Bond prices closed form.

### 33.2.3 Hull-White

$$
dr_t = [\theta(t) - \kappa r_t]dt + \sigma dW_t,
$$

time-dependent mean reversion level — fits initial yield curve exactly.

## 33.3 Multi-Factor Models

### 33.3.1 Two-Factor Models

Level + slope: $r_t = x_t + y_t$ where $x_t$ is long-run level, $y_t$ is short-term deviation. Captures yield curve twists.

### 33.3.2 Three-Factor Models

Level + slope + curvature: captures humped yield curves.

## 33.4 Affine Term Structure Models

General affine models: bond prices are exponential-affine in state variables:

$$
P(t,T) = e^{A(t,T) + B(t,T)'X_t},
$$

where $X_t$ are state variables (factors). Vasicek, CIR, Hull-White are special cases. Duffie-Kan (1996) provide general framework.

## 33.5 No-Arbitrage and HJM

Heath-Jarrow-Morton (1990): model entire forward rate curve $f(t,T)$ as stochastic process — no-arbitrage requires drift = volatility squared. Most general framework; computationally intensive.

## 33.6 Empirical Term Structure

- **PCA:** first 3 components explain ~99% variance — level, slope, curvature.
- **Expectations hypothesis:** forward rates predict future short rates (weakly).
- **Term premium:** extra yield for holding long bonds — varies over time.
- **Regime dependence:** yield curve dynamics change with monetary policy.

## 33.7 Financial Applications

- **Bond pricing:** model yields for valuation.
- **Risk management:** duration, convexity, VaR for bond portfolios.
- **Derivatives:** interest rate swaps, caps, floors, swaptions.
- **Monetary policy:** yield curve as policy signal.
- **Macro forecasting:** yield curve predicts recessions (inverted curve).

## 33.8 Summary

Interest rate modeling spans single-factor (Vasicek, CIR) to multi-factor and affine models. The yield curve is summarized by level, slope, curvature (PCA). No-arbitrage requires specific drift-volatility relationships (HJM). Applications: bond pricing, risk management, derivatives, monetary policy analysis. Essential for fixed income — connects time-series econometrics to term structure theory.

## References

- Vasicek, O. (1977). An equilibrium characterization of the term structure. *Journal of Financial Economics*, 5(2).
- Cox, J. C., Ingersoll, J. E., & Ross, S. A. (1985). A theory of the term structure of interest rates. *Econometrica*, 53(2).
- Heath, D., Jarrow, R., & Morton, A. (1992). Bond pricing and the term structure of interest rates. *Econometrica*, 60(1).
- Duffie, D., & Kan, R. (1996). A yield-factor model of interest rates. *Mathematical Finance*, 6(4).
- Litterman, R., & Scheinkman, J. (1991). Common factors affecting bond returns. *Journal of Fixed Income*, 1(1).
