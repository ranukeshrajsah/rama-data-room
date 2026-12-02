---
title: "12. Causality Testing: Granger, Toda-Yamamoto, and Nonlinear Extensions"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/14_TIME_SERIES_ECONOMETRICS/12_Causality_Granger_Toda_Yamamoto.md
document_type: document
last_reviewed: 2026-11-30
---
# 12. Causality Testing: Granger, Toda-Yamamoto, and Nonlinear Extensions

## 12.1 The Concept of Granger Causality

**Granger causality** (Granger 1969) tests whether past values of $x_t$ improve forecasts of $y_t$ beyond past values of $y_t$ alone. It is **predictive causality**, not structural causality — $x$ "Granger-causes" $y$ if $x$ contains information about future $y$.

Formally, $x$ does **not** Granger-cause $y$ iff

$$
\mathbb{E}[y_{t+1} \mid \mathcal{F}_t^y, \mathcal{F}_t^x] = \mathbb{E}[y_{t+1} \mid \mathcal{F}_t^y],
$$

where $\mathcal{F}_t^y$ is the information set of $y$'s past and $\mathcal{F}_t^x$ adds $x$'s past. The test compares restricted (only $y$ lags) vs. unrestricted (both $y$ and $x$ lags) models.

## 12.2 The Granger Causality Test

For VAR($p$) or univariate models:

$$
\begin{aligned}
\text{Restricted:} \quad & y_t = \alpha_0 + \sum_{i=1}^p \alpha_i y_{t-i} + u_t \\
\text{Unrestricted:} \quad & y_t = \alpha_0 + \sum_{i=1}^p \alpha_i y_{t-i} + \sum_{j=1}^q \beta_j x_{t-j} + v_t
\end{aligned}
$$

Test $H_0: \beta_1 = \cdots = \beta_q = 0$ via $F$-test or Wald test. Reject → $x$ Granger-causes $y$.

### 12.2.1 Worked Example: Returns and Volatility

Does lagged volume Granger-cause returns? VAR(5): $r_t = \alpha + \sum \beta_i r_{t-i} + \sum \gamma_j V_{t-j} + \varepsilon_t$. $F$-test on $\gamma_j$: $F = 3.2$, $p = 0.008$ → volume Granger-causes returns. Interpretation: high volume predicts higher absolute returns (volatility-volume relation) — but the sign of return may be unpredictable; it's volatility that's forecastable.

## 12.3 Issues with Standard Granger Tests

### 12.3.1 Integration and Spurious Causality

If $x$ and $y$ are I(1), standard Granger tests have nonstandard distributions — use **VECM-based** causality tests for cointegrated systems (Chapter 6). Testing causality in levels of I(1) variables is invalid.

### 12.3.2 Lag Length Sensitivity

Results depend on lag choice $p$; too few → omitted dynamics, too many → low power. Use AIC/BIC or sequential testing.

### 12.3.3 Nonlinear Causality

Linear Granger tests miss nonlinear predictability — e.g., volatility predicting returns asymmetrically. Nonlinear extensions: kernel-based tests, neural-network Granger causality, transfer entropy.

## 12.4 Toda-Yamamoto Causality Test

Toda & Yamamoto (1995) proposed a test robust to integration order: augment the VAR with extra lags equal to the maximum integration order $d_{max}$.

For $x, y$ possibly I($d$), fit VAR($p + d_{max}$) and test causality on the first $p$ lags of $x$ only (the extra lags capture the unit-root dynamics):

$$
y_t = \alpha + \sum_{i=1}^{p+d_{max}} \alpha_i y_{t-i} + \sum_{j=1}^{p+d_{max}} \beta_j x_{t-j} + \varepsilon_t.
$$

Test $H_0: \beta_1 = \cdots = \beta_p = 0$ (excluding the last $d_{max}$ lags of $x$). The Wald statistic has standard $\chi^2$ distribution — no need to pre-test for unit roots or cointegration.

### Worked example: TY test for stock-bond causality

Stock returns and bond returns, both possibly I(1). Set $d_{max} = 1$, VAR(6) with $p=5$ lags + 1 extra. Test stock→bond causality on first 5 lags: $W = 12.4$, $p = 0.03$ → reject → stock returns Granger-cause bond returns. TY avoids the spurious-regression problem of level VARs.

## 12.5 Nonlinear and Nonparametric Causality

### 12.5.1 Diks-Panchenko Test

Nonparametric Granger causality using kernel density estimation — detects nonlinear predictability without functional form assumptions. Test statistic based on $L_2$ distance between conditional densities with and without $x$'s lags.

### 12.5.2 Transfer Entropy

Information-theoretic measure: $TE_{x \to y} = I(y_{t+1}; x_t \mid y_t^{(p)})$ — mutual information between $x$'s past and $y$'s future conditional on $y$'s past. Nonzero → causal influence. Robust to nonlinearity but computationally intensive.

### 12.5.3 Neural Network Granger Causality

Use neural networks to model $y_t = f(y_{t-1},\ldots,x_{t-1},\ldots) + \varepsilon_t$; test whether $x$ lags improve out-of-sample prediction via permutation tests on input importance.

## 12.6 Financial Applications

- **Return predictability:** does lagged volume/volatility predict returns? (Usually weak for returns, strong for volatility.)
- **Lead-lag:** does large-cap lead small-cap? (Yes — documented lead-lag.)
- **Cross-asset:** does bond market predict stock market? (Flight-to-quality.)
- **Volatility spillovers:** does VIX predict stock volatility? (Yes.)
- **Pairs trading:** does one leg predict the other? (Cointegration implies bidirectional causality.)

## 12.7 Limitations

- **Predictive, not structural:** Granger causality ≠ economic causality. Third variables can drive both.
- **Linear vs. nonlinear:** standard tests miss nonlinear predictability.
- **Integration:** must handle I(1) correctly (VECM or TY).
- **Multiple testing:** testing many pairs inflates false positives — use FDR correction.
- **Regime dependence:** causality may vary by regime — test per regime.

## 12.8 Summary

Granger causality tests predictive content; Toda-Yamamoto makes it robust to integration; nonlinear extensions capture non-linear predictability. In finance, causality is strongest for volatility (volume→volatility, VIX→stock vol) and lead-lag (large→small cap), weaker for returns — consistent with market efficiency for prices but predictability for risk.

## 12.9 Nonlinear Causality: Detailed Methods

### 12.9.1 Diks-Panchenko Test

Nonparametric Granger causality using kernel density estimation. Test statistic based on $L_2$ distance between conditional densities with and without $x$'s lags:

$$
T \cdot \hat{S}_{xz} \xrightarrow{d} N(0,1),
$$

where $\hat{S}_{xz}$ measures the difference in conditional densities. Detects nonlinear predictability without functional form assumptions.

### 12.9.2 Transfer Entropy

Information-theoretic measure:

$$
TE_{x \to y} = I(y_{t+1}; x_t \mid y_t^{(p)}) = H(y_{t+1} \mid y_t^{(p)}) - H(y_{t+1} \mid y_t^{(p)}, x_t^{(q)}),
$$

mutual information between $x$'s past and $y$'s future conditional on $y$'s past. Nonzero → causal influence. Robust to nonlinearity but computationally intensive (kernel density estimation).

### 12.9.3 Neural Network Granger Causality

Use neural networks to model $y_t = f(y_{t-1},\ldots,x_{t-1},\ldots) + \varepsilon_t$; test whether $x$ lags improve out-of-sample prediction via permutation tests on input importance. State-of-the-art for detecting nonlinear causality.

## 12.10 Causality in Financial Markets: Empirical Findings

### 12.10.1 What Granger-Causes What?

- **Volume → volatility:** high volume predicts high volatility (strong, robust).
- **VIX → stock volatility:** VIX predicts future stock vol (strong).
- **Large-cap → small-cap:** large-cap returns lead small-cap (lead-lag effect).
- **Bond → stock:** flight-to-quality — bond returns predict stock returns during stress.
- **Past returns → future returns:** weak — near market efficiency.
- **Volatility → returns:** leverage effect — negative returns predict higher volatility.

### 12.10.2 Causality and Trading

Causality findings translate to trading strategies:

- **Volatility timing:** use VIX/volume to predict volatility → adjust position sizes.
- **Lead-lag:** trade small-cap after large-cap moves.
- **Pairs trading:** cointegration implies bidirectional causality in error-correction terms.
- **Momentum:** past returns weakly predict future returns — mostly microstructure effects.

## 12.11 Practical Implementation

### 12.11.1 Test Selection

- **Stationary series:** standard Granger F-test.
- **I(1) series:** VECM-based causality or Toda-Yamamoto.
- **Nonlinear:** Diks-Panchenko, transfer entropy, NN Granger.
- **Many pairs:** multiple testing correction (FDR, Bonferroni).

### 12.11.2 Lag Selection

Use AIC/BIC or sequential testing; typical 1–5 lags for daily, 4–12 for monthly. Too few → omitted dynamics; too many → low power.

## 12.12 Summary (Extended)

Granger causality tests predictive content; Toda-Yamamoto makes it robust to integration; nonlinear extensions capture non-linear predictability. In finance, causality is strongest for volatility (volume→volatility, VIX→stock vol) and lead-lag (large→small cap), weaker for returns — consistent with market efficiency for prices but predictability for risk.

## References

- Granger, C. W. J. (1969). Investigating causal relations by econometric models and cross-spectral methods. *Econometrica*, 37(3), 424–438.
- Toda, H. Y., & Yamamoto, T. (1995). Statistical inference in vector autoregressions with possibly integrated processes. *Journal of Econometrics*, 66(1–2), 225–250.
- Diks, C., & Panchenko, V. (2006). A new statistic and practical guidelines for nonparametric Granger causality testing. *Journal of Economic Dynamics and Control*, 30(9–10), 1647–1669.
- Hamilton, J. D. (1994). *Time Series Analysis*. Princeton University Press.
- Lütkepohl, H. (2005). *New Introduction to Multiple Time Series Analysis*. Springer.
