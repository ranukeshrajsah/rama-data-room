---
title: "12 — Machine Learning Strategies in Quantitative Trading"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/12_QUANTITATIVE_TRADING/12_Machine_Learning_Strategies.md
document_type: document
last_reviewed: 2026-11-30
---
# 12 — Machine Learning Strategies in Quantitative Trading

## 12.1 The ML Revolution in Trading

Machine learning has transformed quantitative trading over the past
decade. Where traditional strategies relied on hand-crafted signals
and linear models, ML can discover complex, nonlinear patterns in
high-dimensional data. The challenge: ML is powerful but prone to
overfitting, and the alpha it finds may be spurious.

### 12.1.1 The ML workflow

1. **Data**: collect features (prices, fundamentals, alternative data)
   and labels (future returns, price movements).
2. **Feature engineering**: transform raw data into predictive features
   (lagged returns, moving averages, ratios, technical indicators).
3. **Model selection**: choose the ML algorithm (linear regression,
   random forest, gradient boosting, neural network, reinforcement
   learning).
4. **Training**: fit the model on historical data, tuning hyperparameters
   via cross-validation.
5. **Validation**: test on out-of-sample data; check for overfitting.
6. **Deployment**: implement in production, monitor performance,
   retrain periodically.

## 12.2 ML Algorithms for Trading

### 12.2.1 Linear models

- **Lasso/Ridge regression**: regularized linear models that select
  features and prevent overfitting; the workhorse for cross-sectional
  return prediction.
- **Elastic net**: combines L1 and L2 regularization; balances
  feature selection and shrinkage.

### 12.2.2 Tree-based models

- **Random forest**: ensemble of decision trees; robust to overfitting
  and handles nonlinear relationships.
- **Gradient boosting** (XGBoost, LightGBM, CatBoost): sequential
  trees that correct previous errors; state-of-the-art for tabular
  data; the dominant algorithm for financial prediction tasks.

### 12.2.3 Neural networks

- **Feedforward networks**: multi-layer perceptrons for nonlinear
  prediction; require careful regularization.
- **Recurrent networks** (LSTM, GRU): process sequential data (time
  series); capture temporal dependencies.
- **Convolutional networks** (CNN): process image-like data (order
  books, chart patterns); extract spatial features.
- **Transformers**: attention-based models for sequence data;
  increasingly used for financial time series.

### 12.2.4 Reinforcement learning

RL agents learn optimal policies through trial and error: the agent
takes actions (trades), observes rewards (P&L), and learns to maximize
long-term reward. RL is used for: (i) execution optimization, (ii)
portfolio allocation, and (iii) market making.

## 12.3 Feature Engineering for Trading

### 12.3.1 Price-based features

- **Returns**: lagged returns at various horizons (1, 5, 21, 63 days).
- **Volatility**: realized volatility, implied volatility, vol-of-vol.
- **Technical indicators**: moving averages, RSI, MACD, Bollinger
  Bands, etc.
- **Price patterns**: chart patterns, candlestick patterns, support/
  resistance levels.

### 12.3.2 Fundamental features

- **Valuation**: P/E, P/B, P/S, EV/EBITDA, dividend yield.
- **Profitability**: ROE, ROA, gross margin, operating margin.
- **Growth**: revenue growth, earnings growth, EPS growth.
- **Quality**: accruals, leverage, stability, efficiency.

### 12.3.3 Alternative data

- **Sentiment**: news sentiment, social media sentiment, analyst
  sentiment.
- **Web data**: web traffic, search trends, app downloads.
- **Satellite**: parking lot occupancy, nighttime lights, shipping
  activity.
- **On-chain**: exchange flows, whale movements, network metrics.

## 12.4 Overfitting in ML Trading

ML is particularly prone to overfitting because:

- **High dimensionality**: thousands of features and millions of
  parameters can fit noise.
- **Nonlinear models**: complex models (deep neural networks) can
  memorize training data.
- **Multiple testing**: trying many models and hyperparameters
  increases the chance of finding a spurious result.

### 12.4.1 Mitigation

- **Regularization**: L1/L2 penalties, dropout, early stopping.
- **Cross-validation**: use time-series cross-validation (not random
  splits) to preserve temporal structure.
- **Feature selection**: use domain knowledge to select relevant
  features; avoid using all available features.
- **Ensemble methods**: combine multiple models to reduce variance.
- **Out-of-sample testing**: reserve the most recent data for
  validation; never use it for training.
- **Parsimony**: prefer simpler models when performance is similar.

## 12.5 References

- Gu, Kelly, Xiu, "Empirical asset pricing via machine learning",
  *Review of Financial Studies* 33(5), 2020.
- Dixon, Halperin, Bilokon, "Machine Learning in Finance", Springer,
  2020.
- López de Prado, *Advances in Financial Machine Learning*, Wiley,
  2018.
- Harvey, Liu, Zhu, "...and the cross-section of expected returns",
  *Review of Financial Studies* 29(1), 2016.
- Krauss, Do, Huck, "Deep neural networks, gradient-boosted trees,
  random forests: Statistical arbitrage on the S&P 500", *European
  Journal of Operational Research* 259(2), 2017.
