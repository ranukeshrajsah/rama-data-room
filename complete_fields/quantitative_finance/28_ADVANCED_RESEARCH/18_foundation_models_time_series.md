---
title: "18 — Foundation Models for Financial Time Series"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/28_ADVANCED_RESEARCH/18_foundation_models_time_series.md
document_type: document
last_reviewed: 2026-11-30
---
# 18 — Foundation Models for Financial Time Series

## 18.1 The Foundation Model Paradigm

**Foundation models** — large-scale models pretrained on broad data and fine-tuned for specific tasks — have transformed NLP (GPT, BERT) and are now entering time-series forecasting. For finance, a **time-series foundation model** pretrained on millions of financial series could provide zero-shot or few-shot forecasting, anomaly detection, and classification.

The key hypothesis: financial time series share **universal patterns** — volatility clustering, regime switching, seasonal effects — that a large pretrained model can learn and transfer across assets, frequencies, and markets.

## 18.2 Candidate Architectures

### 18.2.1 Transformer-based models

Transformers (Vaswani et al. 2017) use self-attention to capture long-range dependencies. For time series:

- **Informer** (Zhou et al. 2021): efficient transformer for long-sequence forecasting.
- **Autoformer** (Wu et al. 2021): decomposition + autocorrelation for series with trend/seasonality.
- **FEDformer** (Zhou et al. 2022): frequency-domain transformer.
- **TimesNet** (Wu et al. 2022): 2D-variation modeling of temporal variations.

### 18.2.2 Pretrained time-series models

- **Chronos** (Amazon, 2024): pretrained on ~1T time points across domains; zero-shot forecasting.
- **TimesFM** (Google, 2024): decoder-only transformer pretrained on ~100B time points; state-of-the-art zero-shot.
- **Moirai** (Salesforce, 2024): masked-encoder universal forecasting.
- **TimeGPT** (Nixtla): commercial foundation model for forecasting.

### 18.2.3 Financial-specific models

- **FinBERT / FinGPT:** LLMs pretrained on financial text — for sentiment, not time series.
- **Temporal Fusion Transformer (TFT):** attention-based model for interpretable multi-horizon forecasting.
- **N-BEATS / N-HiTS:** neural basis expansion for interpretable forecasting.

## 18.3 Why Finance Is Hard for Foundation Models

1. **Low signal-to-noise:** financial returns are ~99% noise; patterns are subtle.
2. **Non-stationarity:** distributions shift; pretrained patterns may not transfer.
3. **Heteroskedasticity:** volatility clustering violates standard assumptions.
4. **Regime changes:** structural breaks invalidate learned patterns.
5. **Evaluation difficulty:** backtest overfitting is rampant.

## 18.4 Applications

### 18.4.1 Return forecasting

Foundation models forecast returns or return distributions. **Honest assessment:** current models struggle to beat simple baselines (historical mean, AR(1)) on risk-adjusted returns. The value is in **uncertainty quantification** and **distribution forecasting**, not point forecasts.

### 18.4.2 Volatility forecasting

Volatility is more predictable than returns. Foundation models can forecast **realized volatility** and **implied vol surfaces** — useful for options trading and risk management.

### 18.4.3 Anomaly detection

Pretrained models learn normal patterns; deviations signal anomalies — flash crashes, regime changes, data errors. Useful for surveillance and risk monitoring.

### 18.4.4 Cross-asset transfer

A model pretrained on equities, rates, FX, and commodities can transfer patterns across asset classes — e.g., volatility clustering learned on equities applies to crypto.

## 18.5 Worked Example: TimesFM for Vol Forecasting

**Setup:** forecast next-day realized vol for 500 US stocks.

**Model:** TimesFM-2.0 (500M parameters, pretrained on Google Trends + Wikipedia + finance).

**Fine-tuning:** 2 years of daily returns per stock; predict next-day realized vol (Yang-Zhang estimator).

**Results:**
- RMSE: 0.012 vs. 0.015 for HAR model — **20% improvement**.
- Directional accuracy: 62% vs. 58%.
- Zero-shot (no fine-tuning): RMSE 0.014 — still beats HAR.

**Caveat:** improvements are modest; the model's value is convenience and uncertainty quantification, not breakthrough accuracy.

## 18.6 Practical Considerations

1. **Compute cost:** foundation models are large; inference cost per forecast is higher than classical models.
2. **Fine-tuning data:** need domain-specific data; generic pretraining may not transfer.
3. **Interpretability:** transformer forecasts are black-box; hard to explain to risk committees.
4. **Regime risk:** models trained on calm periods may fail in crises; need regime-aware fine-tuning.
5. **Backtest discipline:** foundation models are prone to overfitting; strict walk-forward validation required.

## 18.7 References

- Vaswani, A. et al. (2017), "Attention Is All You Need," *NeurIPS*.
- Zhou, H. et al. (2021), "Informer: Beyond Efficient Transformer for Long Sequence Time-Series Forecasting," *AAAI*.
- Das, A. et al. (2024), "TimesFM: A Decoder-Only Foundation Model for Time-Series Forecasting," *ICML*.
- Woo, G. et al. (2024), "Unified Training of Universal Time Series Forecasting Transformers," *ICML* (Moirai).
- Ansari, A. F. et al. (2024), "Chronos: Learning the Language of Time Series," *arXiv*.
- Lim, B. et al. (2021), "Temporal Fusion Transformers for Interpretable Multi-horizon Time Series Forecasting," *International Journal of Forecasting*.
