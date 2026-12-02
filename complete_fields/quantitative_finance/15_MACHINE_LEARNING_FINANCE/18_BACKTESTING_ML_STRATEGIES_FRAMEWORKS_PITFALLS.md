---
title: "15.18 Backtesting Machine Learning Strategies: Frameworks, Pitfalls, and Best Practices"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/15_MACHINE_LEARNING_FINANCE/18_BACKTESTING_ML_STRATEGIES_FRAMEWORKS_PITFALLS.md
document_type: document
last_reviewed: 2026-11-30
---
# 15.18 Backtesting Machine Learning Strategies: Frameworks, Pitfalls, and Best Practices

## 15.18.1 Overview

Backtesting is the process of evaluating a trading strategy on historical data before deploying it live. For machine learning strategies, backtesting is particularly challenging because:

1. **Overfitting risk**: ML models can memorize noise in historical data.
2. **Look-ahead bias**: ML features may inadvertently use future information.
3. **Non-stationarity**: market regimes change, invalidating historical patterns.
4. **Transaction costs**: ML strategies may trade frequently, incurring high costs.
5. **Data mining bias**: trying many strategies/features inflates false positives.

This chapter covers backtesting frameworks, common pitfalls, and best practices for ML strategies.

## 15.18.2 Backtesting Frameworks

### 15.18.2.1 Event-Driven Backtesting

Simulate trading day-by-day or tick-by-tick:
- **VectorBT**: fast, vectorized backtesting for pandas DataFrames.
- **Backtrader**: event-driven, Python-based.
- **Zipline/Quantopian**: open-source, now defunct but forked.
- **LEAN (QuantConnect)**: institutional-grade, cloud-based.
- **Custom**: numpy/pandas vectorized for speed.

**For ML**: need to integrate model predictions into backtest loop — typically custom or QuantConnect LEAN.

### 15.18.2.2 Walk-Forward Backtesting

Rolling train/test windows:

```
Train: 2010-2015 → Test: 2016
Train: 2011-2016 → Test: 2017
...
```

**Advantages**: mimics live deployment, tests on unseen data.
**Disadvantages**: computationally expensive, only one path through time.

### 15.18.2.3 Combinatorial Purged CV Backtesting

Use CPCV (Ch. 15.3) for backtest evaluation — generates many train/test splits, provides distribution of performance metrics.

## 15.18.3 ML-Specific Backtesting Challenges

### 15.18.3.1 Prediction vs. Trading Backtest

ML models predict returns/signals; backtest converts to trades:

1. **Signal generation**: model outputs prediction $\hat{y}_t$.
2. **Position sizing**: convert prediction to position (e.g., $w_t = \hat{y}_t / \sigma_t$).
3. **Execution**: simulate trades with transaction costs, slippage.
4. **Performance**: compute returns, Sharpe, drawdown.

**Pitfall**: optimizing prediction accuracy (IC) doesn't guarantee trading profitability — need to backtest end-to-end.

### 15.18.3.2 Feature Look-Ahead in Backtest

Features computed using future data invalidate backtest:
- **Centered windows**: moving average using future data.
- **Full-sample normalization**: z-score using entire history.
- **Feature selection on full data**: selecting features using test period.

**Solution**: compute features using only trailing data; normalize within train fold only.

### 15.18.3.3 Model Retraining in Backtest

Should the model be retrained periodically?
- **Static model**: train once on initial period, use throughout — tests long-term stability.
- **Rolling retrain**: retrain every $k$ periods — mimics live deployment but computationally expensive.
- **Walk-forward**: retrain on expanding window — standard for time series.

**Recommendation**: walk-forward with periodic retraining for realistic assessment.

### 15.18.3.4 Transaction Costs and Market Impact

ML strategies may trade frequently:
- **Commission**: per-trade fee.
- **Spread**: bid-ask spread cost.
- **Slippage**: price moves between decision and execution.
- **Market impact**: large orders move prices.

**For ML**: include realistic cost model; test sensitivity to cost assumptions.

### 15.18.3.5 Capacity Constraints

ML strategies may have limited capacity:
- **Liquidity**: can't trade large sizes without impact.
- **Crowding**: if many use same strategy, returns decay.
- **Regulatory**: position limits, short-sale constraints.

## 15.18.4 Backtest Metrics for ML Strategies

### 15.18.4.1 Prediction Metrics

- **IC (Information Coefficient)**: correlation between predictions and realized returns.
- **Rank IC**: Spearman correlation — robust to outliers.
- **Hit rate**: fraction of correct direction predictions.
- **MSE/MAE**: prediction accuracy.

### 15.18.4.2 Trading Metrics

- **Sharpe ratio**: risk-adjusted return.
- **Sortino ratio**: downside risk-adjusted.
- **Maximum drawdown**: worst peak-to-trough decline.
- **Calmar ratio**: return / max drawdown.
- **Turnover**: trading frequency → cost impact.
- **Capacity**: assets under management before returns decay.

### 15.18.4.3 Statistical Significance

- **t-statistic**: is Sharpe significantly > 0?
- **Deflated Sharpe**: adjust for multiple testing.
- **Bootstrap confidence intervals**: distribution of Sharpe under resampling.
- **PBO**: probability of backtest overfitting.

## 15.18.5 Common Backtest Pitfalls

### 15.18.5.1 Overfitting to Backtest

- **Too many trials**: trying 1000s of strategies → best is noise.
- **Too complex models**: deep nets memorize noise.
- **Too many features**: feature mining → spurious correlations.

**Solutions**: regularization, simple models, proper validation, multiple testing correction.

### 15.18.5.2 Ignoring Transaction Costs

- **High turnover**: ML strategies may trade daily → costs eat returns.
- **Unrealistic fills**: assuming fills at close price when liquidity is thin.

**Solutions**: realistic cost model, turnover constraints, net-of-cost evaluation.

### 15.18.5.3 Survivorship Bias

- **Delisted stocks**: using only current index members → misses failures.
- **Merged/acquired**: missing delisting returns.

**Solutions**: point-in-time universe, include delisted stocks, use CRSP/Compustat with delisting returns.

### 15.18.5.4 Regime Dependence

- **Bull market bias**: strategy works in bull, fails in bear.
- **Volatility regimes**: different performance in high/low vol.

**Solutions**: test across regimes, regime-aware features, stress testing.

### 15.18.5.5 Data Snooping

- **Trying many hypotheses**: reporting only significant results.
- **Publication bias**: only publishing positive results.

**Solutions**: pre-registration, multiple testing correction, honest reporting of negative results.

## 15.18.6 Best Practices for ML Backtesting

### 15.18.6.1 Pre-Registration

Before backtesting:
- Define hypothesis, features, model, evaluation metric.
- Commit to analysis plan.
- Reduces data snooping.

### 15.18.6.2 Proper Validation

- **Purged CV**: remove overlapping observations.
- **Walk-forward**: rolling train/test.
- **Nested CV**: hyperparameter tuning inside CV.
- **Out-of-sample**: truly held-out period.

### 15.18.6.3 Realistic Assumptions

- **Transaction costs**: commissions, spread, slippage, impact.
- **Execution**: realistic fills, partial fills, latency.
- **Capacity**: liquidity constraints.
- **Regulatory**: position limits, short-sale rules.

### 15.18.6.4 Robustness Testing

- **Sensitivity analysis**: vary parameters, check stability.
- **Regime analysis**: performance across different periods.
- **Stress testing**: crisis scenarios, extreme events.
- **Monte Carlo**: bootstrap returns, simulate paths.

### 15.18.6.5 Documentation

- **Code versioning**: Git for reproducibility.
- **Data versioning**: DVC for datasets.
- **Model versioning**: MLflow for tracking.
- **Experiment log**: all trials, parameters, results.

## 15.18.7 Worked Example: Backtesting ML Momentum Strategy

Setup: 500 US stocks, daily data 2010-2023.

1. **Features**: momentum (12-1), volatility, volume, fundamentals.
2. **Model**: LightGBM predicting 5-day forward return.
3. **Validation**: CPCV N=10, k=2 → 45 splits.
4. **Backtest**: walk-forward, retrain annually, trade daily.
5. **Costs**: 5 bps commission + 10 bps slippage per trade.
6. **Results**:
   - In-sample Sharpe: 1.8
   - Out-of-sample Sharpe: 1.2
   - Max drawdown: -15%
   - Turnover: 200% annually → cost drag 30 bps/year
   - Net Sharpe: 1.0
7. **Conclusion**: strategy profitable but costs significant; consider lower turnover.

## 15.18.8 References

- López de Prado, M. (2018), *Advances in Financial ML* — Ch. 11-12 (backtest overfitting).
- Bailey, D. H. and López de Prado, M. (2014), "The Deflated Sharpe Ratio," *JPM*.
- Bailey, D. H. et al. (2017), "The Probability of Backtest Overfitting," *Journal of Computational Finance*.
- Harvey, C. R. and Liu, Y. (2015), "Backtesting," *Journal of Portfolio Management*.
- White, H. (2000), "A Reality Check for Data Snooping," *Econometrica*.
- McLean, R. D. and Pontiff, J. (2016), "Does Academic Research Destroy Stock Return Predictability?," *Journal of Finance*.
