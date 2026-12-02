---
title: "20.01 — Experiment Tracking: MLflow, Weights & Biases, and Quant Research"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/20_RESEARCH_INFRASTRUCTURE/01_experiment_tracking.md
document_type: document
last_reviewed: 2026-11-30
---
# 20.01 — Experiment Tracking: MLflow, Weights & Biases, and Quant Research

## 1. The Experiment Tracking Problem

Quantitative research is fundamentally an exercise in systematic search: you
evaluate thousands of model variants, parameter configurations, feature sets,
and data windows to find the combination that produces robust, profitable
results. Without disciplined experiment tracking, this search becomes
unreproducible, un-auditable, and prone to selection bias — you remember the
experiments that worked and forget the ones that didn't, leading to
**backtest overfitting** and false discoveries.

Experiment tracking solves three problems:

1. **Reproducibility** — record every input (code version, data version,
   parameters, random seed) needed to reproduce a result.
2. **Comparison** — systematically compare hundreds of experiments on
   multiple metrics (Sharpe, drawdown, turnover, capacity).
3. **Auditability** — maintain a complete record of what was tried, when,
   and why, for regulatory review and team knowledge transfer.

This chapter covers the dominant experiment tracking platforms (MLflow,
Weights & Biases, Neptune, Comet), their architectures, and how to adapt them
for quant research workflows.






## 2. What to Track in Quant Experiments

A quant experiment is defined by:

### 2.1 Code and configuration

- **Git commit hash** — the exact code version.
- **Configuration file** — model parameters, strategy parameters, data
  source, date range.
- **Environment** — Python version, package versions (requirements.txt or
  environment.yml), OS, CPU/GPU model.
- **Random seeds** — for stochastic simulations and ML training.

### 2.2 Data

- **Data version** — snapshot ID or checksum of the dataset used.
- **Data source** — vendor, API endpoint, file path.
- **Data transformations** — preprocessing steps, feature engineering.
- **Data quality metrics** — missing values, outliers, timestamp coverage.

### 2.3 Metrics

Quant-specific metrics to track:

- **Performance:** total return, annualized return, Sharpe ratio, Sortino
  ratio, Calmar ratio, max drawdown, volatility.
- **Risk:** VaR (95%, 99%), CVaR, beta, tracking error, concentration.
- **Trading:** turnover, transaction costs, capacity, market impact.
- **Statistical:** t-statistic, p-value, information ratio, deflated Sharpe.
- **ML-specific:** training/validation/test loss, accuracy, AUC, calibration.

### 2.4 Artifacts

- **Model files** — trained model weights, parameters.
- **Predictions** — output signals, forecasts.
- **Visualizations** — equity curves, drawdown charts, heatmaps.
- **Reports** — generated analysis, summary statistics.

## 3. MLflow

### 3.1 Architecture

MLflow is an open-source platform with modular components:

- **Tracking** — log parameters, metrics, artifacts for each run.
- **Projects** — package code as reproducible ML projects.
- **Models** — model registry for versioning and deployment.
- **Data** — data versioning (via plugins).

### 3.2 Tracking API

```python
import mlflow

# Start a run
with mlflow.start_run(run_name="momentum_strategy_v2"):
    # Log parameters
    mlflow.log_param("lookback", 20)
    mlflow.log_param("universe", "sp500")
    mlflow.log_param("rebalance", "monthly")
    
    # Log metrics
    mlflow.log_metric("sharpe_ratio", 1.45)
    mlflow.log_metric("max_drawdown", -0.18)
    mlflow.log_metric("annual_return", 0.12)
    mlflow.log_metric("turnover", 0.35)
    
    # Log artifacts
    mlflow.log_artifact("equity_curve.png")
    mlflow.log_artifact("trades.csv")
    
    # Log model (optional)
    mlflow.sklearn.log_model(model, "model")
```

### 3.3 MLflow Tracking Server

Run a local tracking server:

```bash
mlflow server --backend-store-uri sqlite:///mlflow.db --default-artifact-root ./mlruns
```

Access at `http://localhost:5000` for the web UI to browse and compare runs.

For team use, deploy to a server:

```bash
mlflow server \
  --backend-store-uri postgresql://user:pass@host/mlflow \
  --default-artifact-root s3://mlflow-artifacts \
  --host 0.0.0.0 --port 5000
```

### 3.4 MLflow Projects

Package code as reproducible projects:

```yaml
# MLproject
name: momentum-backtest
conda_env: environment.yml
entry_points:
  main:
    parameters:
      lookback: {type: int, default: 20}
      universe: {type: string, default: sp500}
    command: "python train.py --lookback {lookback} --universe {universe}"
```

```bash
# Run project
mlflow run . -P lookback=50 -P universe=nasdaq100
```

MLflow Projects handle environment creation, dependency installation, and
parameter passing.

### 3.5 MLflow for Quant: Adaptations

MLflow's default metrics are ML-oriented (loss, accuracy). For quant, extend
with custom metrics:

```python
class QuantMetrics:
    @staticmethod
    def sharpe(returns, periods_per_year=252):
        return returns.mean() / returns.std() * np.sqrt(periods_per_year)
    
    @staticmethod
    def max_drawdown(equity_curve):
        peak = equity_curve.cummax()
        drawdown = (equity_curve - peak) / peak
        return drawdown.min()

# Log quant metrics
with mlflow.start_run():
    returns = strategy.generate_returns()
    equity = (1 + returns).cumprod()
    
    mlflow.log_metric("sharpe", QuantMetrics.sharpe(returns))
    mlflow.log_metric("max_drawdown", QuantMetrics.max_drawdown(equity))
    mlflow.log_metric("calmar", annual_return / abs(max_drawdown))
    mlflow.log_metric("var_95", np.percentile(returns, 5))
```

## 4. Weights & Biases (W&B)

### 4.1 Overview

W&B is a cloud-based experiment tracking platform with a focus on ML
workflows. Key features:

- **Real-time dashboards** — live-updating plots during training.
- **Hyperparameter sweeps** — automated search over parameter grids.
- **Model registry** — version and deploy models.
- **Collaboration** — share runs, reports, and notebooks.

### 4.2 Quick start

```python
import wandb

# Initialize run
run = wandb.init(
    project="quant-research",
    name="heston-calibration",
    config={
        "model": "heston",
        "kappa": 2.0,
        "theta": 0.04,
        "sigma": 0.3,
        "rho": -0.7,
    }
)

# Log metrics during training
for epoch in range(100):
    loss = train_step()
    wandb.log({"loss": loss, "epoch": epoch})

# Log artifacts
wandb.log_artifact("model.pt", type="model")
wandb.log_artifact("calibration_report.pdf", type="report")

# Finish run
run.finish()
```

### 4.3 W&B Sweeps

Automated hyperparameter search:

```yaml
# sweep_config.yaml
program: train.py
method: bayes
metric:
  name: sharpe_ratio
  goal: maximize
parameters:
  lookback:
    min: 5
    max: 60
  threshold:
    min: 0.5
    max: 2.0
  universe:
    values: ["sp500", "nasdaq100", "russell2000"]
```

```bash
wandb sweep sweep_config.yaml
wandb agent sweep_id
```

W&B Sweeps support Bayesian optimization, grid search, and random search.

### 4.4 W&B for Quant Research

W&B's strength is real-time visualization and collaboration. For quant:

- **Live equity curves** — log equity curve at each rebalance.
- **Parameter sensitivity** — visualize how Sharpe varies with lookback.
- **Comparison reports** — generate reports comparing strategy variants.
- **Team sharing** — share runs with colleagues for review.

```python
import wandb
import plotly.graph_objects as go

wandb.init(project="quant-research", name="strategy-comparison")

# Log interactive plots
fig = go.Figure()
fig.add_trace(go.Scatter(x=dates, y=equity_curve, name="Strategy"))
fig.add_trace(go.Scatter(x=dates, y=benchmark, name="Benchmark"))
wandb.log({"equity_curve": wandb.Plotly(fig)})

# Log custom metrics
wandb.log({
    "sharpe": sharpe_ratio,
    "max_drawdown": max_drawdown,
    "turnover": turnover,
    "capacity": capacity_estimate,
})
```

## 5. Other Experiment Tracking Tools

### 5.1 Neptune

Open-source alternative to W&B with self-hosting option. Similar API,
stronger focus on reproducibility and metadata management.

### 5.2 Comet

Cloud-based with strong visualization and experiment comparison. Popular
in academic research.

### 5.3 Sacred

Lightweight, configuration-based experiment management. Good for simple
workflows but lacks dashboard and collaboration features.

### 5.4 DVC (Data Version Control)

While primarily for data versioning, DVC integrates with experiment tracking
by logging metrics and parameters alongside data versions. See 20.04 for
details.

### 5.5 Aim

Open-source, self-hosted experiment tracking with a focus on simplicity.

## 6. Best Practices for Quant Experiment Tracking

### 6.1 Naming conventions

Use consistent naming for runs:

```
{strategy_family}/{strategy_name}/{date}/{params_hash}

Examples:
- momentum/sp500_momentum/2024-01-15/a3f2b1c
- mean_reversion/nasdaq100_reversion/2024-01-15/b7c4d2e
- ml/lstm_price_prediction/2024-01-15/c9d1e3f
```

### 6.2 Metric hierarchy

Log metrics at appropriate frequencies:

- **Per-epoch/per-step:** loss, learning rate (for iterative algorithms).
- **Per-rebalance:** returns, Sharpe, drawdown (for trading strategies).
- **Per-experiment:** final metrics, summary statistics.

### 6.3 Artifact organization

Organize artifacts in a consistent structure:

```
artifacts/
├── models/
│   ├── run_123/model.pkl
│   └── run_124/model.pkl
├── predictions/
│   ├── run_123/signals.csv
│   └── run_124/signals.csv
├── reports/
│   ├── run_123/equity_curve.png
│   └── run_124/equity_curve.png
└── data/
    ├── run_123/train_data.parquet
    └── run_124/train_data.parquet
```

### 6.4 Experiment comparison

Use the tracking UI to compare experiments:

- Sort by Sharpe ratio, filter by universe, date range.
- Overlay equity curves for visual comparison.
- Identify parameter regions with consistent performance.

### 6.5 Reproducibility checklist

For each experiment, verify:

- [ ] Git commit hash recorded.
- [ ] Configuration file saved.
- [ ] Data version recorded (checksum or snapshot ID).
- [ ] Random seed fixed.
- [ ] Environment captured (requirements.txt, conda env).
- [ ] Metrics logged with enough precision.
- [ ] Artifacts saved (model, predictions, reports).

## 7. Integration with Backtesting Frameworks

### 7.1 Backtrader + MLflow

```python
import mlflow
import backtrader as bt

class MLflowStrategy(bt.Strategy):
    def __init__(self):
        self.mlflow_run = mlflow.start_run()
        mlflow.log_param("lookback", self.p.lookback)
    
    def next(self):
        # Trading logic
        ...
        # Log metrics periodically
        if len(self) % 100 == 0:
            mlflow.log_metric("equity", self.broker.getvalue())
            mlflow.log_metric("drawdown", self.broker.get_drawdown())
```

### 7.2 VectorBT + MLflow

```python
import mlflow
import vectorbt as vbt

with mlflow.start_run():
    # Run backtest
    pf = vbt.Portfolio.from_signals(close, entries, exits)
    
    # Log metrics
    mlflow.log_metric("sharpe", pf.sharpe_ratio())
    mlflow.log_metric("max_drawdown", pf.max_drawdown())
    mlflow.log_metric("total_return", pf.total_return())
    
    # Log artifacts
    mlflow.log_figure("equity_curve", pf.plot().fig)
```

### 7.3 Custom backtester + MLflow

```python
def run_experiment(config):
    with mlflow.start_run():
        # Log config
        mlflow.log_params(config)
        
        # Run backtest
        results = backtest(config)
        
        # Log metrics
        mlflow.log_metrics({
            "sharpe": results.sharpe,
            "max_drawdown": results.max_drawdown,
            "annual_return": results.annual_return,
            "turnover": results.turnover,
        })
        
        # Log artifacts
        mlflow.log_artifact(results.equity_curve_path)
        mlflow.log_artifact(results.trades_path)
        
        return results
```

## 8. Anti-Patterns in Experiment Tracking

1. **Not tracking experiments** — running experiments without logging;
   results are lost and can't be reproduced.
2. **Tracking too much** — logging every intermediate value creates noise;
   focus on decision-relevant metrics.
3. **No data versioning** — tracking code but not data version; results
   can't be reproduced if data changes.
4. **Over-reliance on dashboards** — dashboards are for exploration;
   maintain a written record of key findings.
5. **No cleanup** — thousands of old runs clutter the UI; archive or delete
   obsolete runs.

## 9. Key References

- MLflow documentation (`mlflow.org/docs`).
- Weights & Biases documentation (`docs.wandb.ai`).
- Neptune documentation (`docs.neptune.ai`).
- Comet documentation (`www.comet.com/docs`).
- *Experiment Tracking for ML* — various blog posts and tutorials.
- scikit-learn model evaluation guide.
