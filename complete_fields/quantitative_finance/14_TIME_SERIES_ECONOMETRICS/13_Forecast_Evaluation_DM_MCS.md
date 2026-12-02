---
title: "13. Forecast Evaluation: Accuracy, Tests, and Model Selection"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/14_TIME_SERIES_ECONOMETRICS/13_Forecast_Evaluation_DM_MCS.md
document_type: document
last_reviewed: 2026-11-30
---
# 13. Forecast Evaluation: Accuracy, Tests, and Model Selection

## 13.1 Why Forecast Evaluation Matters

Forecasts drive trading strategies, risk management, and economic policy. Evaluating forecast accuracy determines which models to use, whether forecasts add value over benchmarks, and whether forecast revisions contain information. Financial forecasts face special challenges: fat-tailed errors, conditional heteroskedasticity, and near-efficient markets that limit predictability.

## 13.2 Point Forecast Accuracy Measures

For $h$-step-ahead forecasts $\hat y_{t+h}$ vs. actuals $y_{t+h}$, $t = 1,\ldots,T$:

- **RMSE:** $\sqrt{\frac{1}{T}\sum_t (y_{t+h} - \hat y_{t+h})^2}$ — penalizes large errors quadratically.
- **MAE:** $\frac{1}{T}\sum_t |y_{t+h} - \hat y_{t+h}|$ — robust to outliers.
- **MAPE:** $\frac{100}{T}\sum_t |y_{t+h} - \hat y_{t+h}|/|y_{t+h}|$ — percentage error; problematic when $y$ near zero.
- **MdAPE:** median absolute percentage error — more robust.
- **MASE (Hyndman & Koehler 2006):** mean absolute scaled error — scales MAE by the in-sample one-step naive forecast MAE:
$$
\text{MASE} = \frac{\frac{1}{T}\sum_t |y_{t+h} - \hat y_{t+h}|}{\frac{1}{T-p}\sum_{t=p+1}^{T} |y_t - y_{t-1}|}.
$$
MASE < 1 means the forecast beats the naive (random walk) benchmark — interpretable across series.
- **Theil's U:** ratio of RMSE of model to RMSE of naive — < 1 means better than naive.

### Worked example: Comparing forecasts

Stock returns forecast by ARIMA vs. historical mean vs. naive (last value). RMSE: ARIMA 0.018, mean 0.019, naive 0.021. MASE: ARIMA 0.95 (beats naive by 5%), mean 1.0, naive 1.0 by construction. ARIMA adds modest value — consistent with weak predictability.

## 13.3 Density Forecast Evaluation

Point forecasts ignore uncertainty; **density forecasts** $f(y_{t+h} | \mathcal{F}_t)$ give full predictive distributions. Evaluation via **scoring rules**:

- **Log-score:** $\ln f(y_{t+h} | \mathcal{F}_t)$ — proper scoring rule; sensitive to tails.
- **CRPS (Continuous Ranked Probability Score):** $\int (F(z) - \mathbb{1}_{y \le z})^2 dz$ — measures distance between predictive CDF and outcome; robust, proper.
- **Pinball loss:** for quantile forecasts at level $\tau$: $L_\tau = (y - q_\tau)(\tau - \mathbb{1}_{y < q_\tau})$ — used for VaR/backtesting.

For volatility forecasting, the **QLIKE** loss is preferred:

$$
QLIKE = \frac{\hat\sigma_t^2}{\sigma_t^2} - \ln\frac{\hat\sigma_t^2}{\sigma_t^2} - 1,
$$

robust to noise in realized volatility proxy and consistent for the true volatility.

## 13.4 Testing Forecast Accuracy: Diebold-Mariano

To test whether two forecasts have equal accuracy, the **Diebold-Mariano (1995)** test compares loss differentials:

$$
d_t = L(e_{1t}) - L(e_{2t}), \qquad H_0: \mathbb{E}[d_t] = 0.
$$

Under $H_0$, $\bar d \sim N(0, \sigma_d^2/T)$ asymptotically, but with autocorrelated $d_t$ use HAC standard errors. Significant $\bar d$ → one forecast is more accurate.

### Worked example: DM test for volatility models

GARCH vs. EWMA volatility forecasts; loss = QLIKE. Compute $d_t$ for 1000 days; $\bar d = 0.02$, HAC SE = 0.008 → $t = 2.5$ → GARCH significantly better. If using squared-error loss instead, result may differ — loss function choice matters.

### 13.4.1 Extensions

- **Clark-West (2007):** adjusted DM for nested models (e.g., AR(1) vs. white noise) — standard DM has size distortions when models are nested.
- **Giacomini-White (2006):** conditional predictive ability — tests whether one model is better *conditional* on observables (e.g., better in high-vol regimes).
- **Model Confidence Set (Hansen, Lunde & Nason 2011):** identifies the set of models not significantly worse than the best — accounts for multiple comparisons.

## 13.5 The Model Confidence Set (MCS)

When comparing many models, testing each pairwise inflates Type I error. The **MCS** (Hansen, Lunde & Nason 2011) constructs a confidence set of "superior" models:

1. Compute loss for each model.
2. Test $H_0$: all models equal vs. $H_1$: some model is better — using a max-$t$ or range statistic.
3. If reject, eliminate the worst model and repeat until no rejection.
4. The surviving set is the MCS at confidence level $1-\alpha$.

The MCS is the standard tool in forecast competitions (M3, M4) and volatility forecast comparisons — it avoids the "winner's curse" of selecting the ex-post best model.

## 13.6 Forecast Combination

Combining forecasts often beats individual models (Bates & Granger 1969; Clemen 1989):

$$
\hat y_{t+h}^{comb} = \sum_{j=1}^J w_j \hat y_{t+h}^{(j)}, \quad \sum w_j = 1.
$$

- **Simple average:** $w_j = 1/J$ — robust, hard to beat.
- **Inverse-MSE weights:** $w_j \propto 1/\text{MSE}_j$.
- **Ridge/OLS combination:** estimate weights by regressing actuals on forecasts — risks overfitting.
- **Discounted MSFE:** weights decay with recent performance.

For financial forecasts, simple averages or shrinkage toward equal weights perform best — forecast combination is a form of regularization.

## 13.7 Real-Time vs. Pseudo Real-Time Forecasting

- **Real-time:** use only data available at forecast origin — essential for honest evaluation.
- **Pseudo real-time:** use revised historical data — overstates accuracy if revisions matter (e.g., GDP).

For financial data (no revisions), the distinction is less critical, but for macro nowcasting (Chapter 15) real-time vintages matter enormously.

## 13.8 Evaluating Forecast Revisions and News

Beyond accuracy, evaluate whether forecast *revisions* contain information:

- **Efficiency:** revisions should be uncorrelated with past forecast errors.
- **Predictive content:** do revisions predict future actuals better than levels?
- **News vs. noise:** decompose revisions into "news" (updating on new info) and "noise" (measurement error) — important for central bank communication.

## 13.9 Financial Applications

- **Strategy evaluation:** does the forecast add value net of transaction costs?
- **Risk management:** VaR backtesting (Kupiec, Christoffersen tests) — covered in risk chapters.
- **Model risk:** forecast uncertainty feeds into position sizing and capital allocation.
- **Regulatory:** SR 11-7 model validation requires forecast accuracy documentation.

## 13.10 Summary

Forecast evaluation uses point accuracy (RMSE, MAE, MASE), density scores (log-score, CRPS, QLIKE for volatility), and formal tests (Diebold-Mariano, Clark-West, Giacomini-White). The Model Confidence Set handles multiple comparisons; forecast combination improves robustness. Financial forecasts face near-efficiency — modest accuracy gains, but proper evaluation distinguishes real skill from noise.

## 13.11 Density Forecast Evaluation: Detailed Methods

### 13.11.1 Log-Score

$$
LS = \frac{1}{T}\sum_t \ln f(y_{t+h} | \mathcal{F}_t),
$$

proper scoring rule; sensitive to tail calibration. For Gaussian forecasts, $LS = -\frac{1}{2}\ln(2\pi\hat\sigma^2) - (y-\hat y)^2/(2\hat\sigma^2)$.

### 13.11.2 CRPS

$$
CRPS = \int_{-\infty}^{\infty} \left(F(z) - \mathbb{1}_{y \le z}\right)^2 dz,
$$

measures distance between predictive CDF and outcome; robust, proper. For Gaussian, closed form exists.

### 13.11.3 Pinball Loss (Quantile)

For quantile forecasts at level $\tau$:

$$
L_\tau = (y - q_\tau)(\tau - \mathbb{1}_{y < q_\tau}).
$$

Used for VaR backtesting — average pinball loss across quantiles = quantile-weighted CRPS.

### 13.11.4 QLIKE for Volatility

$$
QLIKE = \frac{\hat\sigma^2}{\sigma^2} - \ln\frac{\hat\sigma^2}{\sigma^2} - 1,
$$

robust to noise in realized volatility proxy; consistent for true volatility. Preferred over MSE for volatility forecast comparison (Patton 2011).

## 13.12 The Model Confidence Set: Detailed Algorithm

1. Compute loss $L_{i,t}$ for each model $i$.
2. Test $H_0$: all models equal vs. $H_1$: some model better — using max-$t$ or range statistic:
$$
t_{i} = \frac{\bar d_i}{\hat\sigma_{d_i}}, \quad \bar d_i = \bar L_i - \bar L_{best}.
$$
3. If $\max_i |t_i| > c_{1-\alpha}$, eliminate worst model; repeat.
4. Surviving set is MCS at confidence $1-\alpha$.

The MCS avoids the "winner's curse" — selecting ex-post best model that won't replicate.

## 13.13 Forecast Combination: Detailed Methods

- **Simple average:** $w_j = 1/J$ — robust, hard to beat.
- **Inverse-MSE:** $w_j \propto 1/\text{MSE}_j$.
- **Ridge/OLS:** estimate weights by regressing actuals on forecasts — risks overfitting.
- **Discounted MSFE:** weights decay with recent performance.
- **Bayesian model averaging:** weights = posterior model probabilities.

For financial forecasts, simple averages or shrinkage toward equal weights perform best — combination is regularization.

## 13.14 Real-Time vs. Pseudo Real-Time

- **Real-time:** use only data available at forecast origin — essential for honest evaluation.
- **Pseudo real-time:** use revised historical data — overstates accuracy if revisions matter (GDP, employment).

For financial data (no revisions), distinction less critical; for macro nowcasting (Chapter 15) real-time vintages matter enormously.

## 13.15 Summary (Extended)

Forecast evaluation uses point accuracy (RMSE, MAE, MASE), density scores (log-score, CRPS, QLIKE), and formal tests (Diebold-Mariano, Clark-West, Giacomini-White). The Model Confidence Set handles multiple comparisons; forecast combination improves robustness. Financial forecasts face near-efficiency — modest accuracy gains, but proper evaluation distinguishes real skill from noise.

## References

- Diebold, F. X., & Mariano, R. S. (1995). Comparing predictive accuracy. *Journal of Business & Economic Statistics*, 13(3), 253–263.
- Hyndman, R. J., & Koehler, A. B. (2006). Another look at measures of forecast accuracy. *International Journal of Forecasting*, 22(4), 679–688.
- Hansen, P. R., Lunde, A., & Nason, J. M. (2011). The model confidence set. *Econometrica*, 79(2), 453–497.
- Clark, T. E., & West, K. D. (2007). Approximately normal tests for equal predictive accuracy in nested models. *Journal of Econometrics*, 138(1), 291–311.
- Giacomini, R., & White, H. (2006). Tests of conditional predictive ability. *Econometrica*, 74(6), 1545–1578.
- Bates, J. M., & Granger, C. W. J. (1969). The combination of forecasts. *Operational Research Quarterly*, 20(4), 451–468.
- Patton, A. J. (2011). Volatility forecast comparison using imperfect volatility proxies. *Journal of Econometrics*, 160(1), 246–256.
