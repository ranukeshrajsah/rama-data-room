---
title: "Capital Asset Pricing Model (CAPM)"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/04_FINANCIAL_ECONOMICS/02_CAPM.md
document_type: document
last_reviewed: 2026-11-30
---
# Capital Asset Pricing Model (CAPM)

## Definition

CAPM is an equilibrium model that describes the relationship between systematic risk and expected return for assets, assuming investors hold mean-variance efficient portfolios.

## Model

**Expected Return**: E[Rᵢ] = R_f + βᵢ(E[Rₘ] - R_f)

where:
- R_f: risk-free rate
- βᵢ = Cov(Rᵢ,Rₘ)/Var(Rₘ): systematic risk
- E[Rₘ]: expected market return
- E[Rₘ] - R_f: market risk premium

## Assumptions

1. Investors are mean-variance optimizers
2. Homogeneous expectations
3. Single investment period
4. No taxes or transaction costs
5. Unlimited borrowing/lending at risk-free rate
6. Markets are perfectly efficient

## Security Market Line

Linear relationship between beta and expected return.

## Applications

- Cost of capital estimation
- Portfolio performance evaluation
- Asset allocation
- Risk management

## Limitations

- Single factor (market)
- Empirical anomalies
- Beta instability
- Assumes normality

## Extensions

- ICAPM (intertemporal)
- Conditional CAPM
- Multifactor models (Fama-French)
