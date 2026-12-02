---
title: "16.20 Bayesian Model Comparison, Model Averaging, and Decision Theory for Financial Research"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/16_STATISTICAL_RESEARCH/20_BAYESIAN_MODEL_COMPARISON_MODEL_AVERAGING_DECISION_THEORY.md
document_type: document
last_reviewed: 2026-11-30
---
# 16.20 Bayesian Model Comparison, Model Averaging, and Decision Theory for Financial Research

## 16.20.1 Overview

Financial research rarely has a single "true" model — model uncertainty is pervasive. Bayesian methods provide principled tools for:

- **Model comparison**: Bayes factors, posterior model probabilities.
- **Model averaging**: combine predictions across models weighted by posterior probability.
- **Decision theory**: choose actions maximizing expected utility under uncertainty.

This chapter covers these tools and their financial applications.

## 16.20.2 Bayes Factors and Model Comparison

### 16.20.2.1 Bayes Factor

For models $M_0, M_1$, the **Bayes factor** is ratio of marginal likelihoods:

$$
BF_{10} = \frac{p(y|M_1)}{p(y|M_0)} = \frac{\int p(y|\theta_1, M_1) p(\theta_1|M_1) d\theta_1}{\int p(y|\theta_0, M_0) p(\theta_0|M_0) d\theta_0}.

$$

**Interpretation**: $BF_{10} > 1$ favors $M_1$; magnitude indicates strength of evidence.

### 16.20.2.2 Posterior Model Probability

With prior model probabilities $P(M_k)$:

$$
P(M_k|y) = \frac{p(y|M_k) P(M_k)}{\sum_j p(y|M_j) P(M_j)}.

$$

### 16.20.2.3 Bayes Factor Interpretation (Kass & Raftery)

| $2\ln BF$ | Evidence |
|---|---|
| 0-2 | Not worth more than a bare mention |
| 2-6 | Positive |
| 6-10 | Strong |
| >10 | Very strong |

### 16.20.2.4 Financial Applications

- **Factor selection**: does adding momentum factor improve model?
- **Model choice**: GARCH vs. EGARCH vs. GJR-GARCH for volatility.
- **Feature selection**: does adding alternative data improve predictions?
- **Nested vs. non-nested**: compare fundamentally different models.

## 16.20.3 Bayesian Model Averaging (BMA)

### 16.20.3.1 Concept

Instead of selecting one model, average predictions across models weighted by posterior probability:

$$
\hat{y} = \sum_{k=1}^{K} P(M_k|y) \cdot \mathbb{E}[y|M_k, y].

$$

### 16.20.3.2 Benefits

- **Accounts for model uncertainty**: predictions reflect uncertainty about which model is correct.
- **Robust**: less sensitive to model selection errors.
- **Calibration**: prediction intervals properly account for model uncertainty.

### 16.20.3.3 Financial Applications

- **Return prediction**: average across linear, tree, neural models.
- **Volatility forecasting**: average across GARCH variants.
- **Credit scoring**: average across logistic, survival, ML models.
- **Risk management**: average VaR estimates across models.

### 16.20.3.4 Implementation

- **BMS package** (R): Bayesian Model Averaging for regression.
- **BMA package** (R): general BMA.
- **Custom**: enumerate models, compute marginal likelihoods, weight predictions.
- **MCMC**: sample from posterior model space (reversible jump MCMC).

## 16.20.4 Bayesian Decision Theory

### 16.20.4.1 Expected Utility

Choose action $a$ maximizing expected utility:

$$
a^* = \arg\max_a \mathbb{E}[U(a, \theta)|y] = \arg\max_a \int U(a,\theta) p(\theta|y) d\theta.

$$

### 16.20.4.2 Financial Applications

- **Portfolio allocation**: choose weights maximizing expected utility (mean-variance, CRRA).
- **Trading decisions**: buy/sell/hold based on posterior predictive distribution.
- **Risk management**: choose hedge ratio minimizing expected loss.
- **Insurance pricing**: premium = expected loss + risk loading.

### 16.20.4.3 Utility Functions

- **Mean-variance**: $U = \mu - \frac{\gamma}{2}\sigma^2$.
- **CRRA**: $U(W) = W^{1-\gamma}/(1-\gamma)$ — constant relative risk aversion.
- **CARA**: $U(W) = -e^{-\gamma W}$ — constant absolute risk aversion.
- **Loss functions**: squared error, absolute error, asymmetric (Linex).

## 16.20.5 Posterior Predictive Distribution

### 16.20.5.1 Concept

Predictive distribution for new observation $y_{\text{new}}$:

$$
p(y_{\text{new}}|y) = \int p(y_{\text{new}}|\theta) p(\theta|y) d\theta.

$$

Accounts for parameter uncertainty — wider than plug-in predictive.

### 16.20.5.2 Financial Applications

- **VaR**: compute from posterior predictive distribution of returns.
- **Prediction intervals**: credible intervals for forecasts.
- **Stress testing**: simulate from posterior predictive.

## 16.20.6 Model Checking and Validation

### 16.20.6.1 Posterior Predictive Checks

Simulate replicated data → compare to observed → check model adequacy.

### 16.20.6.2 Cross-Validation

- **LOO-CV** (Leave-One-Out): efficient for Bayesian models.
- **WAIC** (Watanabe-Akaike Information Criterion): Bayesian model comparison.
- **PSIS-LOO**: Pareto-smoothed importance sampling for stable LOO.

### 16.20.6.3 Financial Applications

- **Model selection**: compare volatility models via LOO-CV.
- **Out-of-sample testing**: walk-forward Bayesian updating.
- **Ensemble weighting**: use LOO-CV weights for model averaging.

## 16.20.7 Worked Example: Bayesian Model Averaging for Return Prediction

Setup: predict next-day returns for S&P 500.

1. **Models**: 
   - $M_1$: linear regression on momentum + volatility.
   - $M_2$: GARCH(1,1) volatility model.
   - $M_3$: random forest on technical indicators.
   - $M_4$: LSTM neural network.
2. **BMA**: compute posterior model probabilities via marginal likelihoods.
3. **Results**: $P(M_1|y) = 0.3$, $P(M_2|y) = 0.2$, $P(M_3|y) = 0.35$, $P(M_4|y) = 0.15$.
4. **Prediction**: $\hat{y} = 0.3\hat{y}_1 + 0.2\hat{y}_2 + 0.35\hat{y}_3 + 0.15\hat{y}_4$.
5. **Advantage**: more robust than selecting single best model; accounts for model uncertainty.

## 16.20.8 Pitfalls

- **Marginal likelihood computation**: can be computationally difficult.
- **Prior sensitivity**: Bayes factors sensitive to prior choice.
- **Model space**: BMA only averages over considered models — may miss true model.
- **Interpretation**: posterior model probabilities ≠ frequentist p-values.
- **Decision theory**: utility function choice critical; wrong utility → wrong decisions.

## 16.20.9 References

- Kass, R. E. and Raftery, A. E. (1995), "Bayes Factors," *Journal of the American Statistical Association*.
- Hoeting, J. A. et al. (1999), "Bayesian Model Averaging: A Tutorial," *Statistical Science*.
- Watanabe, S. (2010), "Asymptotic Equivalence of Bayes Cross Validation and Widely Applicable Information Criterion in Singular Learning Theory," *Journal of Machine Learning Research* — WAIC.
- Vehtari, A. et al. (2017), "Practical Bayesian Model Evaluation Using Leave-One-Out Cross-Validation and WAIC," *Statistics and Computing* — PSIS-LOO.
- Berger, J. O. (1985), *Statistical Decision Theory and Bayesian Analysis*, 2nd ed., Springer.
- DeGroot, M. H. (1970), *Optimal Statistical Decisions*, McGraw-Hill.
