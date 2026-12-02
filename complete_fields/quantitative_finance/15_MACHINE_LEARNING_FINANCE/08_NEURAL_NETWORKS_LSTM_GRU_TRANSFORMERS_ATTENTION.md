---
title: "15.8 Neural Networks for Financial Prediction II: LSTMs, GRUs, Transformers, and Attention for Time Series"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/15_MACHINE_LEARNING_FINANCE/08_NEURAL_NETWORKS_LSTM_GRU_TRANSFORMERS_ATTENTION.md
document_type: document
last_reviewed: 2026-11-30
---
# 15.8 Neural Networks for Financial Prediction II: LSTMs, GRUs, Transformers, and Attention for Time Series

## 15.8.1 Overview

Sequence models are designed for data where order matters and long-range dependencies exist — exactly the structure of financial time series. This chapter covers the three dominant families:

1. **Recurrent networks**: LSTM and GRU — gated memory for sequential data.
2. **Transformers**: self-attention for sequences — the architecture behind modern LLMs, increasingly applied to financial time series.
3. **Attention mechanisms**: how models learn to focus on relevant past observations.

We emphasize what works in finance (and what doesn't), with worked examples and honest assessment of when sequence models beat simpler baselines.

## 15.8.2 Recurrent Neural Networks: LSTM and GRU

### 15.8.2.1 The Vanishing Gradient Problem

A vanilla RNN updates hidden state $h_t = \tanh(W_h h_{t-1} + W_x x_t + b)$. Backpropagation through time requires multiplying Jacobian matrices; for long sequences the gradient either vanishes (can't learn long dependencies) or explodes (unstable training). LSTMs and GRUs solve this with **gating mechanisms**.

### 15.8.2.2 LSTM Architecture

The Long Short-Term Memory cell (Hochreiter & Schmidhuber 1997) maintains a cell state $c_t$ (the "memory") and three gates:

$$
\begin{aligned}
f_t &= \sigma(W_f [h_{t-1}, x_t] + b_f) && \text{(forget gate)} \\
i_t &= \sigma(W_i [h_{t-1}, x_t] + b_i) && \text{(input gate)} \\
\tilde{c}_t &= \tanh(W_c [h_{t-1}, x_t] + b_c) && \text{(candidate memory)} \\
o_t &= \sigma(W_o [h_{t-1}, x_t] + b_o) && \text{(output gate)} \\
c_t &= f_t \odot c_{t-1} + i_t \odot \tilde{c}_t && \text{(cell state update)} \\
h_t &= o_t \odot \tanh(c_t) && \text{(hidden state)}
\end{aligned}
$$

The forget gate $f_t$ controls what to discard; the input gate $i_t$ controls what to write; the output gate $o_t$ controls what to read. This additive cell-state update (vs. multiplicative in vanilla RNN) allows gradients to flow through hundreds of time steps.

### 15.8.2.3 GRU: Simplified Gating

The Gated Recurrent Unit (Cho et al. 2014) merges forget and input gates:

$$
\begin{aligned}
z_t &= \sigma(W_z [h_{t-1}, x_t]) && \text{(update gate)} \\
r_t &= \sigma(W_r [h_{t-1}, x_t]) && \text{(reset gate)} \\
\tilde{h}_t &= \tanh(W [r_t \odot h_{t-1}, x_t]) && \text{(candidate)} \\
h_t &= (1 - z_t) \odot h_{t-1} + z_t \odot \tilde{h}_t && \text{(hidden state)}
\end{aligned}
$$

GRUs have fewer parameters, train faster, and often match LSTM performance — the default choice for financial sequences unless you need the extra gate's expressiveness.

### 15.8.2.4 Bidirectional LSTMs: The Look-Ahead Trap

Standard LSTMs process sequences left-to-right. **Bidirectional LSTMs** run two LSTMs (forward and backward) and concatenate — the backward pass sees *future* data. For financial prediction this is **look-ahead bias** unless used carefully:

- **Valid use**: encoding a *completed* sequence (e.g., classifying a past earnings call, imputing missing historical values).
- **Invalid use**: predicting future returns — the backward LSTM sees the future you're trying to predict.

Never use bidirectional architectures for live prediction; only for offline feature extraction where the full sequence is genuinely available at decision time.

### 15.8.2.5 Financial LSTM Applications

- **Return prediction**: LSTM on windowed returns + features → predict next-period return. Works but often only marginally better than linear models; the low signal-to-noise means the LSTM mostly learns to predict "close to zero."
- **Volatility forecasting**: LSTMs on realized volatility sequences capture volatility clustering (long memory) better than GARCH for multivariate cases.
- **Anomaly detection**: LSTM autoencoder reconstruction error flags unusual market states.
- **Order flow prediction**: LSTM on sequences of order-book states predicts short-horizon price direction.

## 15.8.3 Transformers for Time Series

### 15.8.3.1 Self-Attention Mechanism

Transformers (Vaswani et al. 2017) replace recurrence with **self-attention**: each position attends to all others via learned similarity scores.

For input sequence $X \in \mathbb{R}^{T \times d}$, compute queries $Q = XW_Q$, keys $K = XW_K$, values $V = XW_V$; attention output:

$$
\mathrm{Attention}(Q,K,V) = \mathrm{softmax}\left(\frac{QK^\top}{\sqrt{d_k}}\right) V.
$$

The softmax weights determine how much each position "attends" to each other position. Multi-head attention runs $h$ parallel attention mechanisms with different projections.

### 15.8.3.2 Positional Encoding

Transformers have no inherent notion of order — positional encodings inject it:

$$
PE_{(pos, 2i)} = \sin\left(\frac{pos}{10000^{2i/d}}\right), \quad PE_{(pos, 2i+1)} = \cos\left(\frac{pos}{10000^{2i/d}}\right).
$$

For financial data, alternatives: learned positional embeddings, relative position biases, or time-aware encodings (timestamp → sinusoidal).

### 15.8.3.3 Causal vs. Bidirectional Attention

- **Causal (decoder) attention**: mask future positions ($j > i$ get $-\infty$ before softmax) — each position attends only to past. Required for prediction.
- **Full (encoder) attention**: all positions attend to all — for representation learning on completed sequences.

For financial forecasting, **causal masking is mandatory** — otherwise the model sees the future.

### 15.8.3.4 Financial Transformer Architectures

- **Temporal Fusion Transformer (TFT)** (Lim et al. 2021): designed for interpretable multi-horizon forecasting — variable selection networks, LSTM encoder, multi-head attention decoder. Applied to electricity, retail, and finance.
- **Informer** (Zhou et al. 2021): efficient attention for long sequences (ProbSparse attention) — for high-frequency financial data.
- **PatchTST** (Nie et al. 2023): patches time series into segments, treats as tokens — state-of-art for long-term forecasting.
- **Financial foundation models**: recent work (e.g., BloombergGPT, FinGPT) pretrains transformers on financial text + time series for transfer learning.

### 15.8.3.5 When Transformers Beat LSTMs in Finance

- **Long sequences**: attention has $O(1)$ path length between any two positions vs. $O(T)$ for RNNs — better for very long histories (years of daily data).
- **Parallel training**: much faster on GPUs — important for large cross-sectional datasets.
- **Interpretability**: attention weights show which past observations matter — useful for understanding regime dependence.
- **Multimodal**: transformers naturally handle mixed inputs (price series + text + fundamentals) via different token types.

**Caveat**: transformers have many parameters and need lots of data; for typical financial datasets (thousands of time points), LSTMs or simpler models often win.

## 15.8.4 Attention Mechanisms Beyond Transformers

### 15.8.4.1 Attention on Top of RNNs/MLPs

- **Bahdanau attention**: content-based scoring for encoder-decoder models.
- **Self-attention pooling**: replace final hidden state with attention-weighted sum of all hidden states — lets the model focus on relevant time steps.
- **Temporal attention**: learn weights over past timesteps for prediction — interpretable "which past days matter most."

### 15.8.4.2 Financial Interpretation

Attention weights can reveal:
- Which past returns/volatilities the model uses for prediction.
- Regime-dependent attention: does the model attend more to recent data in high-vol regimes?
- Event-driven attention: does it focus on earnings dates, macro releases?

This interpretability is valuable for model risk management and debugging.

## 15.8.5 Sequence Model Training for Finance

1. **Windowing**: create fixed-length windows (e.g., 60-day lookback → predict next 5 days). Window size is a hyperparameter — too short misses long memory, too long includes stale regimes.
2. **Normalization**: per-window z-score or rolling normalization; never global normalization (leaks future).
3. **Loss**: MSE/Huber for returns; cross-entropy for direction; quantile loss for risk.
4. **Regularization**: dropout (on inputs and between layers), weight decay, early stopping on purged validation.
5. **Ensembling**: average predictions from LSTM + GRU + TCN + transformer — diversity helps.

## 15.8.6 Worked Example: LSTM for Volatility Forecasting

Dataset: daily realized volatility for 100 stocks, 2010–2023.

1. **Input**: 60-day window of log realized vol + returns + VIX.
2. **Architecture**: 2-layer LSTM (128 units) → Dense(64) → Dense(1) predicting next-day vol.
3. **Loss**: MSE on log-vol (stabilizes scale).
4. **Validation**: purged walk-forward; compare to GARCH(1,1) baseline.
5. **Results**: LSTM QLIKE loss 0.82 vs. GARCH 0.91 — LSTM captures long memory and cross-asset info better.
6. **Ensemble**: LSTM + TCN + linear HAR model → QLIKE 0.79.

## 15.8.7 Common Pitfalls

- **Bidirectional leakage**: using bidirectional models for prediction.
- **Window overlap**: overlapping training windows share data — purge/embargo in CV.
- **Overfitting to noise**: LSTMs can memorize noise in small datasets; use strong regularization and early stopping.
- **Ignoring cross-sectional info**: univariate LSTMs miss the panel structure; consider multivariate or attention across assets.
- **Stationarity**: financial series are non-stationary; consider differencing, normalization, or regime-aware architectures.

## 15.8.8 References

- Hochreiter, S. and Schmidhuber, J. (1997), "Long Short-Term Memory," *Neural Computation*.
- Cho, K. et al. (2014), "Learning Phrase Representations using RNN Encoder-Decoder," *EMNLP* — GRU.
- Vaswani, A. et al. (2017), "Attention Is All You Need," *NeurIPS* — Transformer.
- Lim, B. et al. (2021), "Temporal Fusion Transformers for Interpretable Multi-Horizon Forecasting," *International Journal of Forecasting*.
- Zhou, H. et al. (2021), "Informer: Beyond Efficient Transformer for Long Sequence Time-Series Forecasting," *AAAI*.
- Nie, Y. et al. (2023), "A Time Series is Worth 64 Words: Long-term Forecasting with Transformers," *ICLR* — PatchTST.
- Gu, S., Kelly, B., and Xiu, D. (2020), "Empirical Asset Pricing via Machine Learning," *RFS*.
