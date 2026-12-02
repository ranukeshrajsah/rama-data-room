---
title: "24 — Model Risk Quantification, Validation, and Governance Deep-Dive"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/10_RISK_MANAGEMENT/24_Model_Risk_Quantification_Validation.md
document_type: document
last_reviewed: 2026-11-30
---
# 24 — Model Risk Quantification, Validation, and Governance Deep-Dive

## 24.1 Quantifying Model Risk

Model risk is a second-order risk — the risk that the risk measure
itself is wrong. Quantification approaches:

### 24.1.1 Model uncertainty bands

Compute the risk measure under multiple plausible models (Gaussian,
Student-t, historical simulation, different copulas) and take the
range or a conservative bound as the model-risk-adjusted measure.
The width of the band is itself a measure of model risk.

### 24.1.2 Sensitivity analysis

Vary model parameters within reasonable bounds and measure the impact
on outputs. Large sensitivity indicates high model risk. For VaR
models, vary the confidence level, window length, and distribution
assumptions; for pricing models, vary the volatility model and
correlation assumptions.

### 24.1.3 Benchmarking

Compare model outputs to independent implementations or alternative
methodologies. Divergence signals model risk. For VaR, compare
parametric vs. historical vs. Monte Carlo; for credit models,
compare structural vs. reduced-form; for liquidity models, compare
square-root vs. linear impact.

### 24.1.4 Model reserves

For valuation models, hold an explicit reserve for model uncertainty —
the difference between the model price and the price under a
conservative alternative. This is standard for illiquid derivatives
and structured products.

## 24.2 Model Validation Framework

### 24.2.1 Validation components

- **Conceptual soundness**: is the model's theory appropriate?
- **Input data**: are data sources reliable and correctly transformed?
- **Implementation**: does the code correctly implement the model?
- **Outcomes analysis**: does the model match realized outcomes?
- **Governance**: is the model used only for its intended purpose?

### 24.2.2 Validation frequency

- **High-materiality models**: annual validation minimum; quarterly
  monitoring.
- **Medium-materiality models**: biennial validation; annual monitoring.
- **Low-materiality models**: documentation review; periodic monitoring.

### 24.2.3 Validation independence

Validators must be independent of model developers. The validation
team should have the authority to restrict model usage and require
remediation. Independence is the key to effective validation.

## 24.3 Model Governance

### 24.3.1 Model inventory

A comprehensive register of all models with metadata: owner, purpose,
validation status, last review date, materiality rating, usage
restrictions. The inventory is the foundation of model governance.

### 24.3.2 Change management

Model changes go through the same validation process as new models.
Version control and audit trails are essential.

### 24.3.3 Model risk appetite

The firm's risk appetite for model risk defines the acceptable level
of model uncertainty. Models that exceed the appetite require
remediation or replacement.

## 24.4 References

- Federal Reserve, SR 11-7, "Guidance on Model Risk Management", 2011.
- Basel Committee, "Principles for the Sound Management of Model Risk",
  2011.
- Taleb, "The Black Swan", Random House, 2007.
- Mandelbrot & Taleb, "A new look at economic underdevelopment", 2004.
