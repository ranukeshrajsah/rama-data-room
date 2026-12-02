---
title: 23. Machine Learning for Financial Time Series
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/14_TIME_SERIES_ECONOMETRICS/23_Machine_Learning_Time_Series.md
document_type: document
last_reviewed: 2026-11-30
---
# 23. Machine Learning for Financial Time Series

## 23.1 ML vs. Traditional Econometrics

Traditional econometrics (ARIMA, GARCH, VAR) uses parametric models with strong assumptions. Machine learning offers flexible nonlinear models but risks overfitting — market efficiency limits predictability.

### 23.1.1 When ML Helps

- **Volatility forecasting:** nonlinear interactions matter — ML outperforms GARCH.
- **Nowcasting:** high-dimensional data — factor models + ML.
- **Credit risk:** default prediction with many features.
- **Microstructure:** short-horizon prediction from order-book features.

### 23.1.2 When ML Doesn't Help

- **Return forecasting:** near-efficient — ML can't beat random walk.
- **Small samples:** overfitting dominates.
- **Interpretability needed:** regulation requires explainable models.

## 23.2 Regularized Regression

### 23.2.1 LASSO for Time Series

$$
\min_\beta \sum_t (y_t - x_t'\beta)^2 + \lambda \sum_j |\beta_j|,
$$

where $x_t$ contains lagged values and predictors. Selects sparse subset — interpretable. Lag-group LASSO selects lag order.

### 23.2.2 Ridge and Elastic Net

- **Ridge:** $L_2$ penalty — shrinkage, better for correlated predictors.
- **Elastic net:** combination — handles correlation + sparsity.

## 23.3 Tree-Based Methods

### 23.3.1 Random Forest

Ensemble of decision trees — captures nonlinearities and interactions. For time series, use lagged features; need careful validation to avoid look-ahead bias.

### 23.3.2 Gradient Boosting

Sequential trees — state-of-art for tabular data (XGBoost, LightGBM). For financial forecasting, often best ML method.

## 23.4 Neural Networks

### 23.4.1 RNN/LSTM

Sequential models capturing long-range dependencies. For financial time series, LSTM sometimes outperforms linear models for volatility but not returns.

### 23.4.2 Transformers

Attention-based — state-of-art for sequence modeling. For financial data, computationally expensive; gains over LSTM marginal.

## 23.5 Deep Learning for Volatility

### 23.5.1 GARCH-NN Hybrids

Neural network for volatility with GARCH structure — captures nonlinear volatility dynamics. Outperforms pure GARCH for volatility forecasting.

### 23.5.2 Realized Volatility Prediction

ML models (gradient boosting, neural nets) predict realized volatility from intraday features — better than HAR for short horizons.

## 23.6 Practical Considerations

- **Validation:** time-series cross-validation — never use future data.
- **Feature engineering:** lagged returns, volatility, volume, macro variables.
- **Regularization:** early stopping, dropout, weight decay.
- **Interpretability:** SHAP, LIME for model explanation.
- **Computation:** GPU for deep learning; CPU sufficient for trees.

## 23.7 Financial Applications

- **Volatility forecasting:** ML outperforms GARCH — main success.
- **Credit risk:** default prediction with many features.
- **Fraud detection:** anomaly detection in transactions.
- **Market making:** short-horizon prediction from order-book features.
- **Nowcasting:** high-dimensional macro data.

## 23.8 Summary

ML for financial time series helps mainly for volatility forecasting, credit risk, and high-dimensional nowcasting — not return forecasting (market efficiency). Regularized regression (LASSO, ridge) and tree methods (gradient boosting) are most practical; deep learning offers marginal gains at high computational cost. The key challenge is avoiding overfitting — time-series validation and regularization are essential.

## References

- Gu, S., Kelly, B., & Xiu, D. (2020). Empirical asset pricing via machine learning. *Review of Financial Studies*, 33(5), 2223–2273.
- Dixon, M. F., Halperin, I., & Bilokon, P. (2020). *Machine Learning in Finance*. Springer.
- Hastie, T., Tibshirani, R., & Friedman, J. (2009). *The Elements of Statistical Learning*. Springer.
- Kelly, B., Pruitt, S., & Su, Y. (2019). Characteristics are covariances. *Journal of Finance*, 74(4).
