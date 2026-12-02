---
title: "20. Nonlinear Time Series: Threshold, Regime, and Beyond"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/14_TIME_SERIES_ECONOMETRICS/20_Nonlinear_Time_Series.md
document_type: document
last_reviewed: 2026-11-30
---
# 20. Nonlinear Time Series: Threshold, Regime, and Beyond

## 20.1 Nonlinearity in Financial Data

Linear models assume constant parameters and symmetric responses. Financial data exhibit:

- **Asymmetry:** negative returns have different dynamics than positive (leverage effect).
- **Regime dependence:** parameters change with volatility, trend, or state.
- **Threshold effects:** large deviations trigger different behavior.
- **Volatility clustering:** variance depends on past shocks nonlinearly.

## 20.2 Nonlinear Autoregressive (NAR) Models

General nonlinear AR:

$$
y_t = f(y_{t-1},\ldots,y_{t-p}) + \varepsilon_t,
$$

where $f$ is a nonlinear function — neural network, kernel regression, or parametric form. Captures complex dynamics but risks overfitting.

### 20.2.1 Neural Network AR

$$
y_t = \beta_0 + \sum_j \beta_j \tanh\left(\sum_i w_{ij} y_{t-i} + b_j\right) + \varepsilon_t,
$$

hidden layer with tanh activation — universal approximator. Used for nonlinear forecasting but needs careful regularization.

## 20.3 Threshold Autoregressive (TAR) Models

Covered in Chapter 9 (regime switching). TAR uses observable threshold; SETAR uses lagged dependent variable.

## 20.4 Markov-Switching AR

Covered in Chapter 9 — latent regime with Markov transitions.

## 20.5 GARCH as Nonlinear Model

GARCH is inherently nonlinear: variance depends on squared past returns — asymmetric response to shocks. Covered in Chapter 11.

## 20.6 Bilinear Models

$$
y_t = \sum_{i,j} \phi_{ij} y_{t-i} \varepsilon_{t-j} + \varepsilon_t,

$$

products of lagged values and errors — captures multiplicative interactions. Rarely used in practice; mostly theoretical.

## 20.7 Nonparametric Time Series

### 20.7.1 Kernel Regression

$$
\hat f(x) = \frac{\sum_t K_h(x - y_{t-1}) y_t}{\sum_t K_h(x - y_{t-1})},
$$

nonparametric estimate of conditional mean — captures arbitrary nonlinearities. Needs large samples; suffers curse of dimensionality.

### 20.7.2 Local Polynomial

Local linear/quadratic regression — better boundary behavior than kernel.

## 20.8 Nonlinear Cointegration

Standard cointegration assumes linear error correction. **Nonlinear cointegration** allows nonlinear adjustment:

$$
\Delta y_t = -\alpha g(z_{t-1}) + \varepsilon_t, \quad z_t = y_t - \beta x_t,
$$

where $g$ is nonlinear — e.g., exponential adjustment (large deviations correct faster). ESTAR models (Chapter 9) capture this.

## 20.9 Practical Considerations

- **Interpretability:** nonlinear models harder to interpret than linear.
- **Overfitting:** more parameters → higher variance; need regularization.
- **Computation:** ML estimation for complex nonlinear models is slow.
- **Forecasting:** nonlinear models can overfit in-sample but underperform out-of-sample — market efficiency limits predictability.

## 20.10 Financial Applications

- **Volatility forecasting:** GARCH variants (Chapter 11) — the main nonlinear model in finance.
- **Pairs trading:** nonlinear mean-reversion via ESTAR or threshold cointegration.
- **Trading strategies:** regime-dependent parameters — momentum in trends, mean-reversion in ranges.
- **Risk management:** nonlinear dependence via copulas (Chapter 18).

## 20.11 Summary

Nonlinear time series models capture asymmetry, regime dependence, and threshold effects that linear models miss. Key families: TAR/SETAR (thresholds), Markov-switching (latent regimes), STAR/ESTAR (smooth transitions), GARCH (volatility nonlinearity), neural networks (flexible). Financial applications center on volatility (GARCH) and regime-dependent trading; nonlinear mean-reversion for pairs trading. The challenge is balancing flexibility against overfitting — market efficiency limits exploitable nonlinearity.

## References

- Tong, H. (1990). *Non-linear Time Series: A Dynamical System Approach*. Oxford University Press.
- Teräsvirta, T. (1994). Specification, estimation, and evaluation of smooth transition autoregressive models. *JASA*.
- Hamilton, J. D. (1994). *Time Series Analysis*. Princeton University Press.
- White, H. (1989). *Learning in Neural Networks*. MIT Press.
