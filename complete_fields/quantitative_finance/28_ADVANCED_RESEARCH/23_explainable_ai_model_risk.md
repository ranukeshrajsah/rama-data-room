---
title: "23 — Explainable AI and Model Risk Management in Quant Finance"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/28_ADVANCED_RESEARCH/23_explainable_ai_model_risk.md
document_type: document
last_reviewed: 2026-11-30
adverse_action_notice: "\"Denied due to: credit score below 620, high credit utilization, high debt-to-income ratio.\" — compliant and specific."
---
# 23 — Explainable AI and Model Risk Management in Quant Finance

## 23.1 Why Explainability Matters

Machine learning models in finance face a fundamental tension: **accuracy vs. interpretability**. Regulators (SR 11-7, EU AI Act, SEC rules) require that models be explainable — you must be able to explain why a model made a decision, not just that it works on average.

**Use cases requiring explainability:**
- **Credit decisions:** adverse action notices must state specific reasons for denial (ECOA, FCRA).
- **Trading strategies:** PMs and risk committees need to understand strategy behavior.
- **Model validation:** validators must assess model appropriateness, not just performance.
- **Regulatory exams:** examiners ask "why did the model do this?"

## 23.2 Explainability Methods

### 23.2.1 Model-agnostic methods

- **LIME (Local Interpretable Model-agnostic Explanations):** perturb input, fit local linear model, interpret coefficients. Fast but unstable — different perturbations give different explanations.
- **SHAP (SHapley Additive exPlanations):** game-theoretic feature attribution; consistent and locally accurate. The de facto standard for tabular data.
- **Partial dependence plots (PDP):** show marginal effect of a feature on predictions.
- **Individual conditional expectation (ICE):** PDP for individual instances.

### 23.2.2 Model-specific methods

- **Linear models:** coefficients are directly interpretable.
- **Tree ensembles:** feature importance (mean decrease impurity), SHAP values.
- **Neural networks:** saliency maps, integrated gradients, layer-wise relevance propagation (LRP).
- **Attention mechanisms:** attention weights show which inputs the model focuses on (but attention ≠ explanation — Jain & Wallace 2019).

### 23.2.3 Counterfactual explanations

"What minimal change to the input would flip the prediction?" — e.g., "increase income by $5k to get approved." Useful for adverse action notices.

## 23.3 SHAP in Practice

### 23.3.1 Mechanics

SHAP values decompose a prediction into feature contributions:

$$f(x) = \phi_0 + \sum_{i=1}^{p} \phi_i,$$

where $\phi_0$ is the base value (average prediction) and $\phi_i$ is feature $i$'s contribution. Computed via Shapley values from cooperative game theory — fair attribution satisfying efficiency, symmetry, dummy, and additivity axioms.

### 23.3.2 Computational cost

Exact SHAP is $O(2^p)$ — exponential. Approximations:
- **KernelSHAP:** model-agnostic, polynomial.
- **TreeSHAP:** exact for tree ensembles, linear time.
- **DeepSHAP/GradientSHAP:** for neural networks.

### 23.3.3 Worked example: credit model

For a denied loan application, SHAP shows:
- FICO 580: −0.12 (below threshold)
- Utilization 85%: −0.08 (high)
- Income $45k: +0.03 (moderate)
- DTI 45%: −0.10 (high)
- Employment 2 years: −0.05 (short)

**Adverse action notice:** "Denied due to: credit score below 620, high credit utilization, high debt-to-income ratio." — compliant and specific.

## 23.4 Model Risk Management (SR 11-7)

The Fed's **SR 11-7** guidance requires:

1. **Model development:** documentation of methodology, assumptions, limitations.
2. **Independent validation:** validation by parties independent of developers.
3. **Ongoing monitoring:** performance monitoring, drift detection, recalibration.
4. **Governance:** model inventory, approval workflow, change management.
5. **Outcomes analysis:** backtesting, benchmarking, stress testing.

### 23.4.1 Validation activities

- **Conceptual soundness:** does the model make economic sense?
- **Input data quality:** are inputs accurate, complete, timely?
- **Output analysis:** are outputs reasonable, stable, interpretable?
- **Performance testing:** does the model perform as expected?
- **Backtesting:** does the model predict well out-of-sample?

## 23.5 Interpretability vs. Performance Trade-off

| Model | Accuracy | Interpretability | Use case |
|---|---|---|---|
| Linear regression | Low-medium | High | Baseline, regulatory |
| Logistic regression | Medium | High | Credit scoring |
| Random forest | Medium-high | Medium | Tabular data |
| Gradient boosting | High | Medium | Tabular data |
| Neural network | High | Low | Complex patterns |
| Deep RL | High | Very low | Sequential decisions |

**The trade-off:** more complex models are more accurate but less interpretable. The choice depends on the use case — credit scoring may require interpretability; high-frequency trading may prioritize performance.

## 23.6 Practical Implementation

### 23.6.1 Workflow

1. **Train model:** gradient boosting, neural net, etc.
2. **Compute SHAP:** global feature importance + local explanations.
3. **Validate:** check explanations make economic sense.
4. **Document:** write model documentation with explanations.
5. **Monitor:** track SHAP values for drift.
6. **Report:** include explanations in model risk reports.

### 23.6.2 Tools

- **Python:** `shap`, `lime`, `interpret` (InterpretML).
- **R:** `iml`, `DALEX`.
- **Visualization:** SHAP summary plots, force plots, dependence plots.

## 23.7 Limitations

1. **SHAP is not causal:** SHAP shows correlation, not causation.
2. **Computational cost:** SHAP for large datasets is expensive.
3. **Instability:** LIME explanations can be unstable.
4. **Adversarial explanations:** models can be manipulated to produce misleading explanations.
5. **Regulatory uncertainty:** regulators are still developing standards for AI explainability.

## 23.8 References

- Lundberg, S. M. and Lee, S.-I. (2017), "A Unified Approach to Interpreting Model Predictions," *NeurIPS*.
- Ribeiro, M. T. et al. (2016), "Why Should I Trust You?" *KDD*.
- Fed SR 11-7, "Supervisory Guidance on Model Risk Management" (2011).
- EU AI Act (2024), high-risk AI system requirements.
- Jain, S. and Wallace, B. C. (2019), "Attention Is Not Explanation," *NAACL*.
