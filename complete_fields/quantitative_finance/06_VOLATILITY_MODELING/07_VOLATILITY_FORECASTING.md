---
title: Volatility Forecasting and Evaluation
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/06_VOLATILITY_MODELING/07_VOLATILITY_FORECASTING.md
document_type: document
last_reviewed: 2026-11-30
---
# Volatility Forecasting and Evaluation

## 1. Introduction

Volatility forecasting is the task of predicting future volatility — conditional variance, realized variance, or implied volatility — from current information. It is central to risk management (VaR, expected shortfall, position sizing), derivatives pricing (hedging, volatility trading), and portfolio construction (mean-variance optimization). This chapter develops the forecasting framework: the information set, the forecast targets, the model classes (GARCH, HAR, realized-GARCH, machine learning), and the evaluation criteria (MSE, QLIKE, Mincer–Zarnowitz, Diebold–Mariano). A recurring theme is that **the best forecast depends on the horizon and the loss function** — a model that wins for one-day-ahead variance forecasting may lose for option pricing.

## 2. Forecast Targets

### 2.1 Conditional variance vs realized variance

Two distinct targets:

- **Conditional variance** $h_{t+1} = E_t[r_{t+1}^2]$ — the model-implied one-period-ahead variance. This is what GARCH forecasts directly. It is a *model* object, not directly observable.
- **Realized variance** $RV_{t+1} = \sum_j r_{t+1,j}^2$ — the ex-post measure of what volatility actually was, computed from high-frequency data. This is the natural *evaluation* target because it is observable (up to microstructure noise) and model-free.

The relationship: $E[RV_{t+1} \mid \mathcal{F}_t] = E[h_{t+1} \mid \mathcal{F}_t]$ under correct specification, so a good forecast of $h_{t+1}$ should also forecast $RV_{t+1}$. In practice, $RV$ is noisy (microstructure, jumps), so forecasts are evaluated against $RV$ with appropriate loss functions.

### 2.2 Multi-horizon forecasts

Forecasts are needed at horizons from 1 day (risk management) to 1 year (strategic allocation). The forecast $\hat h_{t+s}$ for horizon $s$ depends on the model's dynamics: GARCH forecasts mean-revert geometrically; HAR forecasts have a different decay structure; rough volatility models have power-law decay. For long horizons, all models converge to the unconditional variance, but the *rate* of convergence differs and matters for applications.

### 2.3 Volatility vs variance

Most models forecast variance $h$, but practitioners need volatility $\sigma = \sqrt{h}$. Since $E[\sqrt{h}] \ne \sqrt{E[h]}$ (Jensen's inequality), a forecast of $\sigma$ requires either simulation or a delta-method approximation:

$$
E[\sqrt{h_{t+1}}] \approx \sqrt{\hat h_{t+1}} - \frac{\operatorname{Var}(h_{t+1})}{8\hat h_{t+1}^{3/2}}.
$$

For most applications the difference is small (a few percent), but for volatility derivatives (vol swaps) it matters.








## 3. Model Classes for Volatility Forecasting

### 3.1 GARCH-family models

GARCH(1,1), EGARCH, GJR-GARCH, and their extensions forecast conditional variance by iterating the variance equation. They are the workhorse for daily forecasting because they are fast, robust, and well-understood. Their weakness: they use only daily returns, ignoring the rich information in high-frequency data.

### 3.2 HAR and realized-volatility models

The HAR model (Corsi 2009) regresses daily realized variance on daily, weekly, and monthly RV components:

$$
RV_{t+1} = \beta_0 + \beta_d RV_t + \beta_w \overline{RV}_t^{(5)} + \beta_m \overline{RV}_t^{(22)} + \varepsilon_{t+1},
$$

where $\overline{RV}_t^{(k)}$ is the $k$-day average. HAR captures long memory parsimoniously and is hard to beat for RV forecasting. Extensions: HAR-RV (separate jump and continuous components), SHAR (semivariance), and HAR with leverage terms.

### 3.3 Realized-GARCH

Hansen, Huang, and Shek (2012) combine GARCH dynamics with realized measures:

$$
h_t = \omega + \alpha r_{t-1}^2 + \beta h_{t-1} + \gamma RV_{t-1},
$$

with $RV_{t-1}$ entering as an additional regressor. This dramatically improves short-horizon forecasts because RV is a much better proxy for current volatility than lagged squared returns.

### 3.4 Machine learning methods

Gradient-boosted trees (XGBoost, LightGBM), random forests, and neural networks can forecast volatility using a large feature set: lagged returns, lagged RV at multiple horizons, implied volatilities, macro variables, and calendar effects. They often outperform GARCH/HAR for short horizons but require careful validation to avoid overfitting. Key considerations:

- **Feature engineering:** realized volatility at multiple horizons, bipower variation (jump-robust), implied vol (forward-looking), VIX, yield curve slopes.
- **Loss function:** QLIKE is preferred over MSE because it is robust to outliers and scale-invariant.
- **Interpretability:** for risk management, some interpretability is needed; SHAP values or simpler models may be preferred.

### 3.5 Combination forecasts

Empirically, **forecast combinations** often beat individual models. A simple average of GARCH, HAR, and a machine learning forecast, or a regression-based combination with weights estimated on a validation set, provides robust improvements. The combination literature (Timmermann 2006) shows that combining forecasts reduces model risk.

## 4. Evaluation Criteria

### 4.1 Mean squared error (MSE)

$$
MSE = \frac{1}{n}\sum_{t=1}^n (\hat h_{t+1} - RV_{t+1})^2.
$$

MSE is the most common criterion but has drawbacks: it is dominated by large errors (outliers), it is not scale-invariant, and it penalizes over- and under-prediction symmetrically when the loss is asymmetric in practice.

### 4.2 QLIKE (Quasi-Likelihood)

$$
QLIKE = \frac{1}{n}\sum_{t=1}^n \left(\frac{\hat h_{t+1}}{RV_{t+1}} - \log\frac{\hat h_{t+1}}{RV_{t+1}} - 1\right).
$$

QLIKE is the loss function implied by the Gaussian quasi-likelihood and is **robust** (finite expectation even if $RV$ has heavy tails) and **scale-invariant** (multiplying both forecast and realization by a constant leaves QLIKE unchanged). Patton (2011) showed QLIKE is the preferred loss for volatility forecast evaluation because it is consistent for the true conditional variance under correct specification.

### 4.3 Mincer–Zarnowitz regression

Regress realized variance on forecast:

$$
RV_{t+1} = \alpha + \beta \hat h_{t+1} + \varepsilon_{t+1}.
$$

Under correct specification, $\alpha = 0$ and $\beta = 1$. Deviations indicate bias ($\alpha \ne 0$) or inefficiency ($\beta \ne 1$). The regression $R^2$ measures forecast quality, though $R^2$ for volatility forecasts is typically low (5–20%) because volatility is inherently noisy.

### 4.4 Diebold–Mariano test

To compare two forecasts, the Diebold–Mariano (1995) test uses the loss differential $d_t = L(e_{1,t}) - L(e_{2,t})$ and tests whether $E[d_t] = 0$ using a Newey–West HAC standard error (to account for autocorrelation in the loss differential). Significant positive $E[d]$ means forecast 1 is better.

### 4.5 Economic evaluation

For risk management, the relevant evaluation is whether the forecast produces accurate VaR and expected shortfall. For volatility trading, it is whether the forecast identifies mispriced options. For portfolio construction, it is whether the forecast improves out-of-sample Sharpe ratios. These economic criteria can rank models differently from statistical criteria.

## 5. Practical Forecasting Workflow

### 5.1 Data preparation

1. **Compute realized variance** at the appropriate frequency (5-minute for equities, 1-minute for FX) using noise-robust estimators (subsampling, pre-averaging, realized kernels).
2. **Handle overnight returns** separately for equities.
3. **Clean outliers** and jumps (use bipower variation or truncation).
4. **Align time zones** and trading calendars.

### 5.2 Model estimation

- Estimate GARCH/HAR on a rolling window (e.g., 5 years) or expanding window.
- For machine learning, use a train/validation/test split with purged cross-validation (to avoid look-ahead bias from overlapping windows).
- Re-estimate periodically (weekly or monthly) as parameters drift.

### 5.3 Forecast generation

- For GARCH, iterate the variance equation $s$ steps ahead.
- For HAR, use the estimated coefficients on the latest RV components.
- For machine learning, apply the trained model to the latest feature vector.
- For combinations, average or regress the individual forecasts.

### 5.4 Forecast evaluation

- Compute QLIKE and MSE against realized variance.
- Run Mincer–Zarnowitz regressions.
- Use Diebold–Mariano to test for significant differences.
- Evaluate economic metrics (VaR coverage, option pricing errors).

## 6. Worked Examples

### 6.1 GARCH(1,1) one-day-ahead forecast

With $\hat\omega = 0.00002$, $\hat\alpha = 0.08$, $\hat\beta = 0.91$, current $h_t = 0.0016$ and $r_t = -0.03$ (3% drop):

$$
\hat h_{t+1} = 0.00002 + 0.08(0.0009) + 0.91(0.0016) = 0.00002 + 0.000072 + 0.001456 = 0.001548.
$$

The forecast variance is 0.001548, slightly below current $h_t$ because the unconditional mean $\bar h = 0.00002/(1-0.99) = 0.002$... wait, $\alpha+\beta = 0.99$, so $\bar h = 0.00002/0.01 = 0.002$. The forecast 0.001548 is below $\bar h$ because $h_t = 0.0016$ is below $\bar h$ and the negative return had only a modest effect. Annualized vol: $\sqrt{0.001548 \times 252} \approx 62\%$.

### 6.2 HAR forecast

With $RV_t = 0.0015$, $\overline{RV}^{(5)} = 0.0012$, $\overline{RV}^{(22)} = 0.0009$, and coefficients $\beta_0 = 0.0001$, $\beta_d = 0.3$, $\beta_w = 0.4$, $\beta_m = 0.2$:

$$
\hat RV_{t+1} = 0.0001 + 0.3(0.0015) + 0.4(0.0012) + 0.2(0.0009) = 0.0001 + 0.00045 + 0.00048 + 0.00018 = 0.00121.
$$

The HAR forecast is lower than current RV because the weekly and monthly components are below the daily component — volatility is expected to decline.

### 6.3 QLIKE comparison

Forecast A: $\hat h = 0.0015$, realized $RV = 0.002$. Forecast B: $\hat h = 0.0018$. 

QLIKE A: $(0.0015/0.002) - \log(0.0015/0.002) - 1 = 0.75 - \log(0.75) - 1 = 0.75 + 0.288 - 1 = 0.038$.

QLIKE B: $(0.0018/0.002) - \log(0.0018/0.002) - 1 = 0.9 - \log(0.9) - 1 = 0.9 + 0.105 - 1 = 0.005$.

Forecast B has lower QLIKE — it is closer to the realized variance in the QLIKE metric, even though both are below $RV$.

## 7. Challenges and Pitfalls

### 7.1 Volatility is inherently unpredictable

The $R^2$ of volatility forecasts is typically 5–20% even for good models. This is not a failure of the models but a reflection of the fact that volatility is driven by unpredictable news arrival. Expectations of "beating the market" on volatility are unrealistic.

### 7.2 Regime changes

Volatility dynamics change across regimes (calm vs crisis, pre- vs post-2008). Models estimated on one regime may fail in another. Markov-switching models or regime-dependent parameters can help but add complexity.

### 7.3 The volatility risk premium

Implied volatility systematically exceeds expected realized volatility (the variance risk premium). For pricing and hedging, implied vol is the relevant forecast; for risk management, expected realized vol is. Confusing the two leads to systematic errors.

### 7.4 Overfitting in machine learning

Machine learning models can overfit volatility's noise. Proper validation (purged cross-validation, walk-forward) and regularization are essential. Simple models (GARCH, HAR) are often hard to beat out-of-sample.

## 8. Summary

Volatility forecasting is a mature field with well-established methods. GARCH-family models remain the workhorse for daily forecasting; HAR and realized-GARCH incorporate high-frequency information; machine learning offers potential improvements but requires careful validation. Evaluation should use QLIKE (robust, scale-invariant) and Mincer–Zarnowitz regressions, with Diebold–Mariano tests for model comparison. The key practical insight: **the best forecast depends on the horizon, the loss function, and the application** — there is no universally best model.

## 9. References

- Andersen, T. G., Bollerslev, T., Diebold, F. X., & Labys, P. (2003). "Modeling and Forecasting Realized Volatility." *Econometrica* 71(2), 579–625.
- Bollerslev, T. (1986). "Generalized Autoregressive Conditional Heteroskedasticity." *Journal of Econometrics* 31(3), 307–327.
- Corsi, F. (2009). "A Simple Approximate Long-Memory Model of Realized Volatility." *Journal of Financial Econometrics* 7(2), 174–196.
- Diebold, F. X., & Mariano, R. S. (1995). "Comparing Predictive Accuracy." *Journal of Business & Economic Statistics* 13(3), 253–263.
- Engle, R. F. (1982). "Autoregressive Conditional Heteroskedasticity..." *Econometrica* 50(4), 987–1007.
- Hansen, P. R., Huang, Z., & Shek, H. H. (2012). "Realized GARCH..." *Journal of Applied Econometrics* 27(6), 877–906.
- Patton, A. J. (2011). "Volatility Forecast Comparison Using Imperfect Volatility Proxies." *Journal of Econometrics* 160(1), 246–256.
- Timmermann, A. (2006). "Forecast Combinations." In *Handbook of Economic Forecasting*.
