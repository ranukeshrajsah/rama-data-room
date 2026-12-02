---
title: "20 — Transfer Learning and Federated Learning for Finance"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/28_ADVANCED_RESEARCH/20_transfer_federated_learning_finance.md
document_type: document
last_reviewed: 2026-11-30
---
# 20 — Transfer Learning and Federated Learning for Finance

## 20.1 Transfer Learning

**Transfer learning** applies knowledge learned in one domain (source) to a different but related domain (target). In finance:

- **Cross-asset transfer:** train on equities, fine-tune on bonds or FX.
- **Cross-market transfer:** train on US data, fine-tune on European or Asian markets.
- **Cross-frequency transfer:** train on daily data, fine-tune on intraday.
- **Cross-task transfer:** pretrain on forecasting, fine-tune on classification or anomaly detection.

The motivation: financial data is scarce relative to the complexity of models; transfer learning leverages abundant data from related tasks.

### 20.1.1 Pretraining strategies

- **Self-supervised pretraining:** predict masked returns, next-token prediction on price series, contrastive learning on market regimes.
- **Supervised pretraining:** train on a large cross-section of stocks/assets, then fine-tune on the target.
- **Multi-task learning:** train jointly on multiple related tasks (return prediction + volatility forecasting + regime classification).

### 20.1.2 Worked example: cross-asset vol forecasting

Train a transformer on realized volatility of 5,000 global equities (abundant data); fine-tune on 50 emerging-market equities (scarce data). Result: 15% lower RMSE than training from scratch — the model transfers volatility-clustering patterns.








## 20.2 Federated Learning

**Federated learning (FL)** trains models across decentralized data sources without moving raw data — each participant trains locally and shares only model updates (gradients). Critical for finance because:

- **Data privacy:** banks cannot share client data; regulators restrict cross-institution data sharing.
- **Proprietary data:** each institution's data is a competitive advantage.
- **Regulatory:** GDPR, banking secrecy laws limit data movement.

### 20.2.1 Federated averaging (FedAvg)

The canonical FL algorithm (McMahan et al. 2017):

1. **Initialize** global model $w_0$.
2. **Each round:** send $w_t$ to $K$ participants.
3. **Local training:** each participant trains on local data → $w_{t+1}^k$.
4. **Aggregate:** $w_{t+1} = \sum_k \frac{n_k}{n} w_{t+1}^k$ (weighted by data size).
5. **Repeat.**

### 20.2.2 Financial applications

- **Credit scoring:** banks jointly train a default model without sharing loan-level data.
- **Fraud detection:** banks share fraud patterns without sharing transaction data.
- **Market surveillance:** exchanges train manipulation-detection models across venues.
- **Macro nowcasting:** central banks share indicators without sharing confidential data.

### 20.2.3 Challenges

- **Non-IID data:** each bank's data differs → model may not generalize.
- **Communication cost:** frequent model exchanges are expensive.
- **Security:** gradient updates can leak information (membership inference attacks).
- **Incentives:** participants may free-ride on others' data.

## 20.3 Privacy-Preserving ML

### 20.3.1 Differential privacy

Add calibrated noise to gradients or outputs to guarantee privacy:

$$\tilde g = g + \mathcal{N}(0, \sigma^2 I),$$

where $\sigma$ is calibrated to the privacy budget $\epsilon$. Used in FL and in publishing aggregate statistics.

### 20.3.2 Secure multi-party computation (SMPC)

Compute on encrypted data without decrypting — e.g., compute portfolio risk across banks without revealing individual positions. Computationally expensive but theoretically sound.

### 20.3.3 Homomorphic encryption

Compute on encrypted data directly — e.g., compute on encrypted returns for privacy-preserving analytics. Currently too slow for most applications.

## 20.4 Worked Example: Federated Credit Model

**Setup:** 10 regional banks want to jointly train a consumer default model.

- **Local data:** each bank has 100k–1M loan records (non-IID: different regions, demographics).
- **Global model:** gradient boosting; federated averaging with secure aggregation.
- **Privacy:** differential privacy with $\epsilon = 1.0$ per round.

**Results:**
- Gini: 0.74 vs. 0.71 for individual bank models — **4% improvement**.
- No raw data shared; only encrypted gradients.
- Regulatory approval obtained in EU under GDPR-compliant FL framework.

## 20.5 Limitations

1. **Heterogeneity:** non-IID data across institutions degrades FL performance.
2. **Communication:** FL requires many rounds; bandwidth costs are real.
3. **Trust:** participants must trust the aggregation server or use secure aggregation.
4. **Regulatory uncertainty:** FL is new; regulators are still developing frameworks.

## 20.6 References

- McMahan, B. et al. (2017), "Communication-Efficient Learning of Deep Networks from Decentralized Data," *AISTATS*.
- Yang, Q. et al. (2019), "Federated Machine Learning: Concept and Applications," *ACM TIST*.
- Dwork, C. and Roth, A. (2014), "The Algorithmic Foundations of Differential Privacy," *Foundations and Trends in TCS*.
- Bonawitz, K. et al. (2017), "Practical Secure Aggregation for Privacy-Preserving Machine Learning," *CCS*.
- Kairouz, P. et al. (2021), "Advances and Open Problems in Federated Learning," *Foundations and Trends in ML*.
