---
title: "15.13 Autoencoders, VAEs, and Generative Models for Finance: Anomaly Detection and Synthetic Data"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/15_MACHINE_LEARNING_FINANCE/13_AUTOENCODERS_VAES_GENERATIVE_MODELS_FINANCE.md
document_type: document
last_reviewed: 2026-11-30
---
# 15.13 Autoencoders, VAEs, and Generative Models for Finance: Anomaly Detection and Synthetic Data

## 15.13.1 Overview

Generative models learn the underlying distribution of financial data, enabling:

1. **Anomaly detection**: identify unusual market states, fraud, or data errors.
2. **Synthetic data generation**: augment limited financial datasets, preserve privacy.
3. **Denoising**: reconstruct clean signals from noisy observations.
4. **Feature learning**: learn compressed representations for downstream tasks.

This chapter covers autoencoders, variational autoencoders (VAEs), generative adversarial networks (GANs), and diffusion models — with financial applications and pitfalls.

## 15.13.2 Autoencoders

### 15.13.2.1 Architecture

An autoencoder learns to compress input $x$ to latent $z$ and reconstruct $\hat{x}$:

$$
z = f_{\text{enc}}(x), \quad \hat{x} = f_{\text{dec}}(z), \quad \mathcal{L} = \|x - \hat{x}\|^2.
$$

**Types**:
- **Undercomplete**: latent dim < input dim — learns compressed representation.
- **Denoising**: input is corrupted $x + \epsilon$, target is clean $x$ — learns robust features.
- **Sparse**: add sparsity penalty on latent activations.
- **Contractive**: penalize Jacobian norm — learns stable representations.

### 15.13.2.2 Financial Applications

- **Dimensionality reduction**: compress 100+ features to 10-20 latent factors.
- **Anomaly detection**: high reconstruction error → anomaly.
- **Denoising**: remove microstructure noise from prices.
- **Feature learning**: pretrained encoder → features for supervised model.

### 15.13.2.3 Anomaly Detection with Autoencoders

Train autoencoder on "normal" data; anomalies have high reconstruction error:

$$
\text{anomaly score} = \|x - \hat{x}\|^2.
$$

**Financial anomalies**:
- Flash crashes, circuit breakers.
- Fraudulent transactions (unusual patterns).
- Data errors (bad ticks, splits).
- Regime changes (volatility spikes, correlation breakdowns).

**Threshold selection**: use percentile of reconstruction errors on validation set (e.g., 99th percentile).

## 15.13.3 Variational Autoencoders (VAEs)

### 15.13.3.1 VAE Architecture

VAEs are probabilistic autoencoders: encoder outputs distribution parameters $(\mu, \sigma)$, decoder reconstructs from sampled $z$:

$$
q_\phi(z|x) = \mathcal{N}(\mu_\phi(x), \sigma_\phi^2(x)), \quad p_\theta(x|z) = \mathcal{N}(\mu_\theta(z), \sigma_\theta^2(z)).
$$

**Loss** = reconstruction + KL divergence:

$$
\mathcal{L} = \mathbb{E}_{q_\phi(z|x)}[\log p_\theta(x|z)] - D_{KL}(q_\phi(z|x) \| p(z)).
$$

The KL term forces latent distribution toward prior $p(z) = \mathcal{N}(0,I)$ — enabling generation by sampling from prior.

### 15.13.3.2 Financial VAE Applications

- **Generative modeling**: sample synthetic return paths, price series.
- **Anomaly detection**: reconstruction probability (not just error) — more principled.
- **Data augmentation**: generate synthetic training data for rare events (crises, defaults).
- **Uncertainty quantification**: latent space captures data uncertainty.

### 15.13.3.3 VAE for Synthetic Financial Data

Generate synthetic OHLCV data preserving:
- Volatility clustering (GARCH-like).
- Fat tails (Student-t innovations).
- Cross-asset correlations.
- Regime switches.

**Use cases**:
- Privacy-preserving data sharing.
- Stress testing (generate crisis scenarios).
- Augmenting small datasets.

**Challenges**: VAEs may generate unrealistic paths (no arbitrage violations, unrealistic correlations). Need domain-specific constraints.

## 15.13.4 Generative Adversarial Networks (GANs)

### 15.13.4.1 GAN Architecture

Two networks compete:
- **Generator** $G(z)$: maps noise $z$ to synthetic data.
- **Discriminator** $D(x)$: distinguishes real from fake.

$$
\min_G \max_D \mathbb{E}_{x \sim p_{data}}[\log D(x)] + \mathbb{E}_{z \sim p_z}[\log(1 - D(G(z)))].
$$

### 15.13.4.2 Financial GANs

- **Time series GANs**: generate realistic price paths (e.g., Quant GANs, TimeGAN).
- **Market simulation**: generate synthetic order flow for backtesting.
- **Privacy**: generate synthetic transaction data.

**Challenges**: training instability (mode collapse, vanishing gradients), need careful architecture (WGAN, spectral normalization).

## 15.13.5 Diffusion Models

### 15.13.5.1 Diffusion Process

Diffusion models (Ho et al. 2020) learn to reverse a gradual noising process:

1. **Forward**: $q(x_t|x_{t-1}) = \mathcal{N}(\sqrt{1-\beta_t}x_{t-1}, \beta_t I)$ — add Gaussian noise over $T$ steps.
2. **Reverse**: learn $p_\theta(x_{t-1}|x_t)$ to denoise.

$$
x_T \sim \mathcal{N}(0,I), \quad x_{t-1} = \frac{1}{\sqrt{\alpha_t}}\left(x_t - \frac{1-\alpha_t}{\sqrt{1-\bar{\alpha}_t}}\epsilon_\theta(x_t,t)\right) + \sigma_t z.
$$

### 15.13.5.2 Financial Diffusion Models

- **Time series generation**: diffusion for realistic financial paths.
- **Imputation**: fill missing data by conditional generation.
- **Anomaly detection**: reconstruction error under diffusion.

**Advantages over GANs**: more stable training, better mode coverage, principled probabilistic framework.

## 15.13.6 Anomaly Detection: Comparative Methods

| Method | Strengths | Weaknesses |
|---|---|---|
| Autoencoder | Simple, fast | Deterministic, may miss subtle anomalies |
| VAE | Probabilistic, principled | More complex, may generate unrealistic samples |
| GAN | Sharp samples | Training instability, mode collapse |
| Diffusion | Stable, high quality | Slow sampling, computationally expensive |
| Isolation Forest | Fast, no neural net | Less expressive for complex patterns |
| LOF | Local density | Sensitive to parameters, slow for large data |

## 15.13.7 Synthetic Data for Financial ML

### 15.13.7.1 Privacy-Preserving Synthesis

Generate synthetic versions of sensitive financial data:
- Customer transactions → synthetic for model training.
- Portfolio holdings → synthetic for research.
- Credit scores → synthetic for benchmarking.

### 15.13.7.2 Data Augmentation

- **Rare events**: generate synthetic crisis scenarios, defaults.
- **Class imbalance**: oversample minority classes (fraud, defaults).
- **Domain adaptation**: generate data for new markets/geographies.

### 15.13.7.3 Stress Testing

Generate synthetic crisis scenarios:
- Market crashes (2020 COVID, 2008 GFC).
- Interest rate shocks.
- Credit events.
- Liquidity crises.

## 15.13.8 Practical Implementation

### 15.13.8.1 Libraries

- **PyTorch/TensorFlow**: autoencoders, VAEs, GANs, diffusion.
- **PyTorch Lightning**: simplified training.
- **TSGAN/TimeGAN**: time-series specific GANs.
- **Diffusion models**: guided-diffusion, score-based models.

### 15.13.8.2 Training Considerations

- **Normalization**: financial data needs careful normalization (log returns, z-scores).
- **Architecture**: CNNs for images, RNNs/Transformers for sequences, MLPs for tabular.
- **Loss functions**: reconstruction + KL (VAE), adversarial (GAN), denoising score matching (diffusion).
- **Validation**: check synthetic data quality (statistical properties, downstream task performance).

## 15.13.9 Worked Example: VAE for Anomaly Detection in Trading

Setup: detect anomalous trading days in 10 years of daily returns for 100 stocks.

1. **Data**: daily returns + volume + volatility features → 20-dim input.
2. **VAE**: encoder 20→64→32→16, latent dim 8, decoder symmetric.
3. **Training**: 2010-2018 data, reconstruction + KL loss.
4. **Anomaly score**: negative log-likelihood $-\log p(x|z)$.
5. **Validation**: 2019-2023; flag top 1% as anomalies.
6. **Results**: detects COVID crash (Feb 2020), 2022 bear market, Flash Crash (May 2010 — if in training, check reconstruction).
7. **Comparison**: autoencoder similar performance; VAE gives probabilistic scores.

## 15.13.10 Pitfalls

- **Mode collapse**: GANs may generate limited diversity.
- **Unrealistic samples**: synthetic data may violate financial constraints (no arbitrage, realistic correlations).
- **Overfitting**: VAEs may memorize training data instead of learning distribution.
- **Computational cost**: diffusion models are slow to sample.
- **Interpretability**: latent space may not align with financial concepts.

## 15.13.11 References

- Kingma, D. P. and Welling, M. (2014), "Auto-Encoding Variational Bayes," *ICLR* — VAE.
- Goodfellow, I. et al. (2014), "Generative Adversarial Nets," *NeurIPS* — GAN.
- Ho, J., Jain, A., and Abbeel, P. (2020), "Denoising Diffusion Probabilistic Models," *NeurIPS* — DDPM.
- Kingma, D. P. et al. (2019), "Improved Variational Inference with Inverse Autoregressive Flow," *NeurIPS* — normalizing flows.
- Yoon, J., Jarrett, D., and van der Schaar, M. (2019), "Time-Series Generative Adversarial Networks," *NeurIPS* — TimeGAN.
- Goodfellow, I., Bengio, Y., and Courville (2016), *Deep Learning* — Ch. 20 (generative models).
