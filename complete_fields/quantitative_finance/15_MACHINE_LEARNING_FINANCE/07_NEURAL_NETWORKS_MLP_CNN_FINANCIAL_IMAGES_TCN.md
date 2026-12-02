---
title: "15.7 Neural Networks for Financial Prediction I: MLPs, CNNs on Financial Images, and Temporal Convolutional Networks"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/15_MACHINE_LEARNING_FINANCE/07_NEURAL_NETWORKS_MLP_CNN_FINANCIAL_IMAGES_TCN.md
document_type: document
last_reviewed: 2026-11-30
---
# 15.7 Neural Networks for Financial Prediction I: MLPs, CNNs on Financial Images, and Temporal Convolutional Networks

## 15.7.1 Overview and Motivation

Neural networks in finance occupy a paradoxical position: they can approximate arbitrarily complex functions, yet financial data are noisy, non-stationary, and low signal-to-noise — exactly the regime where deep models overfit catastrophically. The empirical literature (e.g., Gu, Kelly, Xiu 2020, *RFS*; Chen, Pelger, Zhu 2024) shows that neural networks *can* beat linear models for return prediction, but only with careful architecture design, regularization, and honest validation. This chapter covers the feed-forward architectures first; sequence models (LSTM/GRU/Transformers) follow in Chapter 15.8.

Topics:

1. MLPs: universal approximators, financial pitfalls, regularization.
2. CNNs for financial images: Gramian Angular Fields, recurrence plots, chart images.
3. Temporal Convolutional Networks (TCNs): dilated causal convolutions for sequences.
4. Architecture design principles for financial tabular data.
5. Training, regularization, and validation in finance.
6. Worked examples.

## 15.7.2 Multi-Layer Perceptrons (MLPs)

### 15.7.2.1 Architecture and Universal Approximation

An MLP is a composition of affine maps and elementwise nonlinearities:

$$
f_\theta(x) = W_L \sigma(W_{L-1} \sigma(... \sigma(W_1 x + b_1) ... ) + b_L),
$$

with activation $\sigma$ (ReLU, tanh, GELU, SiLU). The universal approximation theorem (Cybenko 1989; Hornik 1991) guarantees that a sufficiently wide single-hidden-layer network can approximate any continuous function on a compact set — the theoretical justification for MLPs on tabular financial features.

### 15.7.2.2 Why MLPs Struggle on Financial Tabular Data

Despite universality, MLPs underperform tree ensembles on *typical* financial tabular data for structural reasons:

- **Axis-aligned interactions**: trees naturally capture "if volatility > X and momentum < Y" logic; MLPs must learn these interactions through many neurons, requiring more data.
- **Irrelevant features**: MLPs distribute weight across all inputs; a few noisy features degrade performance. Feature selection or attention is needed.
- **Non-stationarity**: MLP weights tuned on 2015 data may be meaningless in 2020; trees' discrete splits are more robust to distribution shift.
- **Small effective sample size**: financial time series have few independent observations; deep MLPs have millions of parameters → severe overfitting without strong regularization.

**When MLPs do win**: very large cross-sectional datasets (millions of stock-days), when combined with feature engineering, or as part of hybrid architectures (e.g., MLP on top of learned embeddings).

### 15.7.2.3 MLP Design for Finance

Practical MLP for financial prediction:

```
Input (p features, standardized)
→ Linear(p, 256) → BatchNorm → ReLU → Dropout(0.3)
→ Linear(256, 128) → BatchNorm → ReLU → Dropout(0.3)
→ Linear(128, 64) → ReLU
→ Linear(64, 1)  [regression] or Linear(64, n_classes) [classification]
```

Key choices:

- **Batch normalization**: stabilizes training, acts as regularizer.
- **Dropout**: 0.2–0.5; critical for financial data.
- **Weight decay** ($L_2$): 1e-4 to 1e-2; equivalent to ridge on weights.
- **Early stopping**: on purged validation set — mandatory.
- **Learning rate**: Adam, 1e-3 to 1e-4, cosine decay.
- **Ensemble**: train 5–10 MLPs with different seeds; average — reduces variance substantially.

### 15.7.2.4 Quantile and Distributional Outputs

For risk forecasting, replace the linear output with a **distributional head**:

- Predict parameters $(\mu, \sigma)$ of a Gaussian or Student-t: loss = negative log-likelihood.
- Predict quantiles directly: pinball loss for $\tau \in \{0.01,...,0.99\}$.
- Predict mixture parameters: mixture density network.

This gives calibrated predictive distributions — essential for VaR/ES and position sizing.

## 15.7.3 Convolutional Neural Networks for Financial Images

### 15.7.3.1 Why Images?

Financial time series can be converted to 2D images, enabling CNNs to exploit spatial patterns (local trends, texture, periodicity) that 1D models miss. Three main encodings:

### 15.7.3.2 Gramian Angular Fields (GAF)

Given a normalized time series $x_1,...,x_n \in [-1,1]$, encode as angles $\phi_i = \arccos(x_i)$. The Gramian matrix:

$$
G_{ij} = \cos(\phi_i + \phi_j) \quad \text{(GASF)} \quad \text{or} \quad G_{ij} = \sin(\phi_i - \phi_j) \quad \text{(GADF)}.
$$

The resulting $n \times n$ image preserves temporal structure in a way CNNs can exploit: similar temporal patterns produce similar image patches regardless of position. GAF has been applied to financial series classification (Wang & Oates 2015).

**Normalization is critical**: min-max or z-score per window; use sliding windows (e.g., 60-day windows → 60×60 images).

### 15.7.3.3 Recurrence Plots

Recurrence plot $R_{ij} = \Theta(\varepsilon - |x_i - x_j|)$ marks times when the series revisits similar states. For financial data, recurrence plots capture regime structure (trending vs. mean-reverting vs. volatile) that is invisible in raw values. CNNs on recurrence plots can classify market regimes.

### 15.7.3.4 Markov Transition Fields (MTF)

Discretize the series into quantile bins, build a Markov transition matrix, and render it as an image weighted by transition probabilities. Captures the *dynamics* of state transitions — useful for regime detection.

### 15.7.3.5 Candlestick / Chart Images

Raw OHLC rendered as candlestick charts, fed to CNNs (e.g., ResNet). Studies show CNNs can learn chart patterns, but the signal is weak and the approach is fragile — chart images discard volume information unless overlaid, and the CNN must learn what humans already encoded in technical indicators. Generally inferior to engineered features + tabular models, but useful for research exploration.

### 15.7.3.6 CNN Architecture for Financial Images

```
Input: 1×64×64 image (grayscale GAF)
→ Conv(1,32,3) → BN → ReLU → MaxPool(2)
→ Conv(32,64,3) → BN → ReLU → MaxPool(2)
→ Conv(64,128,3) → BN → ReLU → AdaptiveAvgPool
→ Flatten → Dropout(0.5) → Linear(128,1)
```

Use transfer learning: pretrained ResNet18 on ImageNet, replace final layer — financial images are different enough that full fine-tuning is usually needed, but pretrained early layers help.

## 15.7.4 Temporal Convolutional Networks (TCNs)

### 15.7.4.1 Architecture

TCNs use **dilated causal convolutions** for sequence modeling — an alternative to RNNs that avoids vanishing gradients and enables parallel training.

A 1D convolution with dilation $d$ and kernel size $k$ has receptive field growing exponentially with depth:

$$
\text{RF} = 1 + \sum_{l=1}^{L} (k-1) d_l,
$$

with $d_l = 2^{l-1}$ (exponential dilation), a depth-$L$ network covers $RF \approx (k-1)2^L$ time steps. Causal convolutions ensure output at time $t$ depends only on $x_{\le t}$ — no look-ahead.

### 15.7.4.2 TCN Block

Each block: dilated conv → weight norm → ReLU → dropout → residual connection → (optional) second conv. Stacking blocks with increasing dilation gives long memory with few parameters.

### 15.7.4.3 Financial TCN Applications

- **Volatility forecasting**: TCNs capture long-range dependencies in volatility clustering better than GARCH for multivariate series.
- **Return prediction**: TCN on raw returns + engineered features; often competitive with LSTMs at lower cost.
- **High-frequency**: TCN's parallel training is much faster than RNNs on tick data.

### 15.7.4.4 TCN vs. LSTM vs. Transformer

| Property | TCN | LSTM | Transformer |
|---|---|---|---|
| Parallel training | Yes | No (sequential) | Yes |
| Long memory | Exponential RF | Gated, can forget | Attention, full context |
| Parameters | Fewer | Moderate | Many |
| Inductive bias | Local + dilation | Recurrence | None (learns) |
| Best for | Medium sequences, HF data | Variable-length, gated memory | Long sequences, attention |

## 15.7.5 Hybrid Architectures

Modern financial ML often combines architectures:

- **Tabular + sequence**: MLP on cross-sectional features + TCN/LSTM on time series → concatenate → final MLP.
- **Multi-task**: shared encoder, multiple heads (return prediction, volatility, direction).
- **Autoencoder + predictor**: unsupervised pretraining on returns, fine-tune on prediction task.

## 15.7.6 Training and Validation in Finance

1. **Data splitting**: purged CPCV (Ch. 15.3) — never random.
2. **Loss functions**: MSE for returns (but sensitive to outliers — consider Huber or quantile loss); cross-entropy for classification; custom IC loss for ranking.
3. **Regularization**: dropout, weight decay, early stopping, data augmentation (jittering returns, time-shift augmentation).
4. **Ensembling**: average 5–10 models with different seeds/architectures — the single biggest performance boost in practice.
5. **Calibration**: for probabilistic outputs, check calibration on held-out data; apply temperature scaling if needed.

## 15.7.7 Worked Example: MLP for Cross-Sectional Return Prediction

Dataset: 500 US equities, daily 2015–2023, 100 features (Ch. 15.1–15.2).

1. **Preprocessing**: cross-sectional rank-transform features each day (robust, bounded); target = 5-day forward return, cross-sectionally demeaned.
2. **Architecture**: MLP 100→256→128→64→1, BatchNorm, Dropout 0.3, ReLU.
3. **Training**: Adam lr=1e-3, batch=512 stock-days, early stopping on purged validation IC.
4. **Validation**: CPCV N=8, k=2 → 28 splits; mean IC = 0.035, std = 0.008.
5. **Comparison**: ridge IC = 0.036, LightGBM IC = 0.042 — MLP competitive but not dominant; ensemble of all three IC = 0.048.
6. **Conclusion**: MLP adds value in ensemble but doesn't beat trees alone — typical for financial tabular data.

## 15.7.8 References

- Cybenko, G. (1989), "Approximation by Superpositions of a Sigmoidal Function," *Mathematical Control Signals and Systems*.
- Wang, Z. and Oates, T. (2015), "Imaging Time-Series to Improve Classification and Imputation," *IJCAI* — GAF.
- Bai, S., Kolter, J. Z., and Koltun, V. (2018), "An Empirical Evaluation of Generic Convolutional and Recurrent Networks for Sequence Modeling," *arXiv* — TCN.
- Gu, S., Kelly, B., and Xiu, D. (2020), "Empirical Asset Pricing via Machine Learning," *Review of Financial Studies*.
- Chen, L., Pelger, M., and Zhu, J. (2024), "Deep Learning in Asset Pricing," *Management Science*.
- Goodfellow, I., Bengio, Y., and Courville (2016), *Deep Learning*, MIT Press — Ch. 6 (CNNs), Ch. 10 (RNNs).
