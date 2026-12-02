---
title: "Model Risk, Validation, and xVA-Adjacent Pricing"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/05_DERIVATIVES_PRICING/20_MODEL_RISK_VALIDATION_XVA.md
document_type: document
last_reviewed: 2026-11-30
---
# Model Risk, Validation, and xVA-Adjacent Pricing

## 20.1 Model Risk: Definition and Sources

Model risk is the risk that a pricing or risk-management model produces incorrect results due to model misspecification, calibration errors, implementation bugs, or misuse. It is distinct from market risk (price movements) and credit risk (default) — it is the risk that the **model itself** is wrong.

### 20.1.1 Sources of model risk

- **Model misspecification:** the model's assumptions are wrong — e.g., assuming constant volatility when vol is stochastic, or assuming lognormal returns when returns have fat tails.
- **Calibration error:** the model is calibrated to incorrect or stale market data — e.g., using last week's vol surface or a mis-specified interpolation.
- **Implementation error:** the model is correctly specified but incorrectly implemented — e.g., a bug in the Monte Carlo code or a sign error in the PDE.
- **Parameter instability:** small changes in market data cause large changes in model outputs — the model is overfit or ill-conditioned.
- **Extrapolation risk:** the model is applied outside its calibration range — e.g., pricing a 10-year option with a model calibrated to 1-year options.
- **Model risk vs. parameter risk:** model risk is the risk of choosing the wrong model; parameter risk is the risk of estimating parameters incorrectly within a chosen model.

### 20.1.2 Model risk in practice

Model risk is a major source of losses in derivatives trading — the 2008 crisis was partly a model risk event (CDO models underestimated correlation risk). Regulators (Basel, SR 11-7) require banks to have model validation frameworks — independent review of models, backtesting, and ongoing monitoring.

## 20.2 Model Validation

### 20.2.1 The validation framework

Model validation is the independent assessment of a model's conceptual soundness, implementation accuracy, and ongoing performance. The validation framework typically includes:

1. **Conceptual review:** is the model theoretically sound? Are the assumptions reasonable? Is the model appropriate for the intended use?
2. **Implementation review:** is the model correctly implemented? Are there bugs? Is the numerical method stable and accurate?
3. **Calibration review:** is the model calibrated to appropriate market data? Are the calibration procedures robust?
4. **Backtesting:** does the model produce accurate prices and risk measures out-of-sample?
5. **Benchmarking:** does the model produce results consistent with alternative models or market prices?
6. **Sensitivity analysis:** how sensitive are the model outputs to parameter changes and market data?
7. **Ongoing monitoring:** is the model performing as expected over time? Are there drift or degradation issues?

### 20.2.2 Backtesting

Backtesting compares model predictions to realized outcomes:

- **Pricing backtest:** calibrate the model to market data at time $t$, price options at time $t$, and compare to market prices at time $t+1$ — the model should produce prices within bid-ask spreads.
- **Risk backtest:** compute the model's risk measures (VaR, expected shortfall) and compare to realized P&L — the model should produce risk measures that are exceeded at the expected frequency.
- **Hedge backtest:** simulate the hedging strategy using the model's Greeks and compare to realized hedging P&L — the model should produce realistic hedge ratios.

### 20.2.3 Benchmarking

Benchmarking compares the model to alternative models or market prices:

- **Cross-model benchmarking:** price the same instrument with multiple models (e.g., Black-Scholes, Heston, local vol) and compare — large differences indicate model risk.
- **Market benchmarking:** compare model prices to market prices for liquid instruments — the model should match market prices within bid-ask spreads.
- **Limit benchmarking:** compare model prices to theoretical bounds (e.g., no-arbitrage bounds) — the model should not violate bounds.

### 20.2.4 Sensitivity analysis

Sensitivity analysis examines how model outputs change with input changes:

- **Parameter sensitivity:** how do prices change with model parameters (vol, correlation, mean reversion)?
- **Market data sensitivity:** how do prices change with market data (spot, rates, implied vols)?
- **Model sensitivity:** how do prices change with model choice (Black-Scholes vs. Heston vs. local vol)?

Large sensitivities indicate model risk — the model is fragile and small input errors can cause large output errors.

## 20.3 xVA: The Family of Valuation Adjustments

xVA (valuation adjustments) are adjustments to the risk-free price of a derivative to account for counterparty credit risk, funding costs, and other frictions. The main xVA measures:

### 20.3.1 CVA (Credit Valuation Adjustment)

CVA is the adjustment for **counterparty credit risk** — the risk that the counterparty defaults before the derivative matures. CVA is the expected loss from counterparty default:

$$\text{CVA} = \mathbb{E}^{\mathbb{Q}}\left[\int_0^T \text{EE}(t) \cdot \text{PD}(t) \cdot \text{LGD} \cdot P(t) \, dt\right],$$

where $\text{EE}(t)$ is the expected exposure at time $t$, $\text{PD}(t)$ is the probability of default, $\text{LGD}$ is the loss given default, and $P(t)$ is the discount factor. CVA is subtracted from the derivative's value — the derivative is worth less than the risk-free price because of counterparty risk.

### 20.3.2 DVA (Debit Valuation Adjustment)

DVA is the adjustment for **own credit risk** — the benefit to the bank from its own potential default. DVA is the negative of CVA from the bank's perspective — if the bank defaults, it doesn't have to pay its obligations, which is a benefit. DVA is added to the derivative's value.

**CVA-DVA symmetry:** under certain conditions, CVA and DVA are symmetric — the CVA to one party is the DVA to the other. In practice, CVA and DVA are computed separately due to netting and collateral agreements.

### 20.3.3 FVA (Funding Valuation Adjustment)

FVA is the adjustment for **funding costs** — the cost of funding the derivative's cash flows. If the derivative requires borrowing to hedge or collateralize, the funding cost is a real cost that must be accounted for. FVA is computed by discounting the derivative's cash flows at the **funding rate** (the bank's cost of funds) rather than the risk-free rate.

### 20.3.4 MVA (Margin Valuation Adjustment)

MVA is the adjustment for **margin costs** — the cost of posting collateral (margin) to the counterparty. If the counterparty requires initial margin or variation margin, the bank must fund the collateral, incurring a funding cost. MVA is the present value of the expected margin funding costs.

### 20.3.5 KVA (Capital Valuation Adjustment)

KVA is the adjustment for **capital costs** — the cost of holding regulatory capital against the derivative's risk. Under Basel III, banks must hold capital for counterparty credit risk, market risk, and operational risk. KVA is the present value of the expected capital costs, adjusted for the return on capital.

### 20.3.6 ColVA (Collateral Valuation Adjustment)

ColVA is the adjustment for **collateral** — the impact of collateral on the derivative's value. If the derivative is collateralized, the collateral reduces the exposure (and hence CVA) but introduces funding costs (the collateral must be funded). ColVA captures the net effect of collateral.

## 20.4 xVA Pricing

### 20.4.1 The xVA framework

xVA pricing adjusts the risk-free price of a derivative for counterparty credit risk, funding costs, and regulatory capital. The adjusted price is

$$V_{xVA} = V_{risk-free} - \text{CVA} + \text{DVA} - \text{FVA} - \text{MVA} - \text{KVA} + \text{ColVA}.$$

The sign conventions vary by institution — the key is that CVA, FVA, MVA, and KVA are costs (reduce value) while DVA is a benefit (increases value).

### 20.4.2 Exposure modeling

xVA requires modeling the derivative's **exposure** — the potential loss if the counterparty defaults. Exposure is computed by Monte Carlo simulation of the derivative's value at future dates, under the risk-neutral measure. The exposure profile $\text{EE}(t)$ is the expected positive exposure at time $t$.

### 20.4.3 Wrong-way risk

Wrong-way risk occurs when the counterparty's credit quality is correlated with the derivative's value — e.g., a bank sells a put option on its own stock to a counterparty; if the stock falls, the option value increases AND the bank's credit quality deteriorates — double jeopardy. Wrong-way risk is modeled by correlating the counterparty's default intensity with the derivative's value.

### 20.4.4 Netting and collateral

Netting agreements and collateral reduce exposure — a netted portfolio has lower CVA than the sum of individual CVAs. Collateral (initial margin, variation margin) reduces exposure but introduces funding costs. The netting and collateral terms are critical for xVA pricing.

## 20.5 xVA in Practice

### 20.5.1 xVA desks

Major banks have dedicated xVA desks that compute and manage xVA for their derivative portfolios. The xVA desk is responsible for:

- Computing CVA, DVA, FVA, MVA, KVA, ColVA for all derivatives.
- Hedging xVA risk (e.g., hedging CVA with CDS on the counterparty).
- Reporting xVA to regulators and senior management.
- Ensuring xVA is included in derivative pricing and risk management.

### 20.5.2 xVA hedging

xVA risk is hedged by:

- **CVA hedging:** buy CDS on the counterparty to hedge CVA risk.
- **DVA hedging:** sell CDS on the bank to hedge DVA risk (controversial — DVA is a benefit, not a cost).
- **FVA hedging:** use interest-rate swaps to hedge funding rate risk.
- **MVA hedging:** use repo or securities lending to hedge margin funding costs.

### 20.5.3 xVA and model risk

xVA is itself subject to model risk — the exposure model, the default model, and the funding model all have uncertainties. xVA model risk is a key concern for regulators — the xVA models must be validated and the xVA must be stress-tested.

## 20.6 Model Governance

### 20.6.1 Model lifecycle

Models go through a lifecycle: development, validation, implementation, use, monitoring, and retirement. Each stage has governance requirements:

- **Development:** model documentation, theoretical review, implementation testing.
- **Validation:** independent review, backtesting, benchmarking, sensitivity analysis.
- **Implementation:** production testing, parallel runs, user acceptance testing.
- **Use:** model risk management, limit setting, escalation procedures.
- **Monitoring:** ongoing performance monitoring, model drift detection, recalibration.
- **Retirement:** model decommissioning, data archiving, documentation.

### 20.6.2 Model risk management

Model risk management (MRM) is the framework for identifying, measuring, and managing model risk. MRM includes:

- **Model inventory:** a comprehensive list of all models used by the institution.
- **Model tiering:** models are tiered by risk — high-risk models (used for pricing, regulatory capital) require more rigorous validation.
- **Validation standards:** models must meet validation standards before production use.
- **Ongoing monitoring:** models must be monitored for performance degradation.
- **Escalation:** model issues must be escalated to senior management and regulators.

### 20.6.3 Regulatory requirements

Regulators (Basel, SR 11-7, EBA guidelines) require banks to have robust model risk management frameworks. Key requirements:

- **Independent validation:** models must be validated by an independent team (not the developers).
- **Documentation:** models must be documented — assumptions, limitations, calibration, validation results.
- **Backtesting:** models must be backtested regularly.
- **Ongoing monitoring:** models must be monitored for performance degradation.
- **Model risk capital:** banks must hold capital for model risk (under Basel III's operational risk framework).

## 20.7 Summary

Model risk is the risk that a pricing or risk-management model produces incorrect results. Model validation is the independent assessment of a model's conceptual soundness, implementation accuracy, and ongoing performance — it includes conceptual review, implementation review, calibration review, backtesting, benchmarking, and sensitivity analysis. xVA (CVA, DVA, FVA, MVA, KVA, ColVA) adjusts derivative prices for counterparty credit risk, funding costs, and regulatory capital — it is a major source of model risk and requires sophisticated exposure modeling. Model governance ensures models are developed, validated, implemented, and monitored according to regulatory standards. The 2008 crisis demonstrated the consequences of inadequate model risk management — modern derivatives pricing requires robust model validation and xVA frameworks.

## 20.8 Model Risk in Detail

### 20.8.1 Sources of model risk

- **Model misspecification:** the model's assumptions are wrong — e.g., assuming constant volatility when vol is stochastic, or assuming lognormal returns when returns have fat tails.
- **Calibration error:** the model is calibrated to incorrect or stale market data — e.g., using last week's vol surface or a mis-specified interpolation.
- **Implementation error:** the model is correctly specified but incorrectly implemented — e.g., a bug in the Monte Carlo code or a sign error in the PDE.
- **Parameter instability:** small changes in market data cause large changes in model outputs — the model is overfit or ill-conditioned.
- **Extrapolation risk:** the model is applied outside its calibration range — e.g., pricing a 10-year option with a model calibrated to 1-year options.
- **Model risk vs. parameter risk:** model risk is the risk of choosing the wrong model; parameter risk is the risk of estimating parameters incorrectly within a chosen model.

### 20.8.2 Model risk in practice

Model risk is a major source of losses in derivatives trading — the 2008 crisis was partly a model risk event (CDO models underestimated correlation risk). Regulators (Basel, SR 11-7) require banks to have model validation frameworks — independent review of models, backtesting, and ongoing monitoring.

### 20.8.3 Measuring model risk

Model risk is measured by:

- **Model comparison:** price the same instrument with multiple models and compare — the spread between model prices is a measure of model risk.
- **Sensitivity analysis:** measure how much prices change with model parameters — large sensitivities indicate model risk.
- **Backtesting:** compare model predictions to realized outcomes — systematic errors indicate model risk.
- **Stress testing:** test the model under extreme scenarios — the model should produce reasonable results even in stress.

## 20.9 Model Validation in Detail

### 20.9.1 The validation framework

Model validation is the independent assessment of a model's conceptual soundness, implementation accuracy, and ongoing performance. The validation framework typically includes:

1. **Conceptual review:** is the model theoretically sound? Are the assumptions reasonable? Is the model appropriate for the intended use?
2. **Implementation review:** is the model correctly implemented? Are there bugs? Is the numerical method stable and accurate?
3. **Calibration review:** is the model calibrated to appropriate market data? Are the calibration procedures robust?
4. **Backtesting:** does the model produce accurate prices and risk measures out-of-sample?
5. **Benchmarking:** does the model produce results consistent with alternative models or market prices?
6. **Sensitivity analysis:** how sensitive are the model outputs to parameter changes and market data?
7. **Ongoing monitoring:** is the model performing as expected over time? Are there drift or degradation issues?

### 20.9.2 Backtesting

Backtesting compares model predictions to realized outcomes:

- **Pricing backtest:** calibrate the model to market data at time $t$, price options at time $t$, and compare to market prices at time $t+1$ — the model should produce prices within bid-ask spreads.
- **Risk backtest:** compute the model's risk measures (VaR, expected shortfall) and compare to realized P&L — the model should produce risk measures that are exceeded at the expected frequency.
- **Hedge backtest:** simulate the hedging strategy using the model's Greeks and compare to realized hedging P&L — the model should produce realistic hedge ratios.

### 20.9.3 Benchmarking

Benchmarking compares the model to alternative models or market prices:

- **Cross-model benchmarking:** price the same instrument with multiple models (e.g., Black-Scholes, Heston, local vol) and compare — large differences indicate model risk.
- **Market benchmarking:** compare model prices to market prices for liquid instruments — the model should match market prices within bid-ask spreads.
- **Limit benchmarking:** compare model prices to theoretical bounds (e.g., no-arbitrage bounds) — the model should not violate bounds.

### 20.9.4 Sensitivity analysis

Sensitivity analysis examines how model outputs change with input changes:

- **Parameter sensitivity:** how do prices change with model parameters (vol, correlation, mean reversion)?
- **Market data sensitivity:** how do prices change with market data (spot, rates, implied vols)?
- **Model sensitivity:** how do prices change with model choice (Black-Scholes vs. Heston vs. local vol)?

Large sensitivities indicate model risk — the model is fragile and small input errors can cause large output errors.

## 20.10 xVA in Detail

### 20.10.1 CVA (Credit Valuation Adjustment)

CVA is the adjustment for **counterparty credit risk** — the risk that the counterparty defaults before the derivative matures. CVA is the expected loss from counterparty default:

$$\text{CVA} = \mathbb{E}^{\mathbb{Q}}\left[\int_0^T \text{EE}(t) \cdot \text{PD}(t) \cdot \text{LGD} \cdot P(t) \, dt\right],$$

where $\text{EE}(t)$ is the expected exposure at time $t$, $\text{PD}(t)$ is the probability of default, $\text{LGD}$ is the loss given default, and $P(t)$ is the discount factor. CVA is subtracted from the derivative's value — the derivative is worth less than the risk-free price because of counterparty risk.

### 20.10.2 DVA (Debit Valuation Adjustment)

DVA is the adjustment for **own credit risk** — the benefit to the bank from its own potential default. DVA is the negative of CVA from the bank's perspective — if the bank defaults, it doesn't have to pay its obligations, which is a benefit. DVA is added to the derivative's value.

**CVA-DVA symmetry:** under certain conditions, CVA and DVA are symmetric — the CVA to one party is the DVA to the other. In practice, CVA and DVA are computed separately due to netting and collateral agreements.

### 20.10.3 FVA (Funding Valuation Adjustment)

FVA is the adjustment for **funding costs** — the cost of funding the derivative's cash flows. If the derivative requires borrowing to hedge or collateralize, the funding cost is a real cost that must be accounted for. FVA is computed by discounting the derivative's cash flows at the **funding rate** (the bank's cost of funds) rather than the risk-free rate.

### 20.10.4 MVA (Margin Valuation Adjustment)

MVA is the adjustment for **margin costs** — the cost of posting collateral (margin) to the counterparty. If the counterparty requires initial margin or variation margin, the bank must fund the collateral, incurring a funding cost. MVA is the present value of the expected margin funding costs.

### 20.10.5 KVA (Capital Valuation Adjustment)

KVA is the adjustment for **capital costs** — the cost of holding regulatory capital against the derivative's risk. Under Basel III, banks must hold capital for counterparty credit risk, market risk, and operational risk. KVA is the present value of the expected capital costs, adjusted for the return on capital.

### 20.10.6 ColVA (Collateral Valuation Adjustment)

ColVA is the adjustment for **collateral** — the impact of collateral on the derivative's value. If the derivative is collateralized, the collateral reduces the exposure (and hence CVA) but introduces funding costs (the collateral must be funded). ColVA captures the net effect of collateral.

## 20.11 xVA Pricing in Detail

### 20.11.1 The xVA framework

xVA pricing adjusts the risk-free price of a derivative for counterparty credit risk, funding costs, and regulatory capital. The adjusted price is

$$V_{xVA} = V_{risk-free} - \text{CVA} + \text{DVA} - \text{FVA} - \text{MVA} - \text{KVA} + \text{ColVA}.$$

The sign conventions vary by institution — the key is that CVA, FVA, MVA, and KVA are costs (reduce value) while DVA is a benefit (increases value).

### 20.11.2 Exposure modeling

xVA requires modeling the derivative's **exposure** — the potential loss if the counterparty defaults. Exposure is computed by Monte Carlo simulation of the derivative's value at future dates, under the risk-neutral measure. The exposure profile $\text{EE}(t)$ is the expected positive exposure at time $t$.

### 20.11.3 Wrong-way risk

Wrong-way risk occurs when the counterparty's credit quality is correlated with the derivative's value — e.g., a bank sells a put option on its own stock to a counterparty; if the stock falls, the option value increases AND the bank's credit quality deteriorates — double jeopardy. Wrong-way risk is modeled by correlating the counterparty's default intensity with the derivative's value.

### 20.11.4 Netting and collateral

Netting agreements and collateral reduce exposure — a netted portfolio has lower CVA than the sum of individual CVAs. Collateral (initial margin, variation margin) reduces exposure but introduces funding costs. The netting and collateral terms are critical for xVA pricing.

## 20.12 xVA in Practice

### 20.12.1 xVA desks

Major banks have dedicated xVA desks that compute and manage xVA for their derivative portfolios. The xVA desk is responsible for:

- Computing CVA, DVA, FVA, MVA, KVA, ColVA for all derivatives.
- Hedging xVA risk (e.g., hedging CVA with CDS on the counterparty).
- Reporting xVA to regulators and senior management.
- Ensuring xVA is included in derivative pricing and risk management.

### 20.12.2 xVA hedging

xVA risk is hedged by:

- **CVA hedging:** buy CDS on the counterparty to hedge CVA risk.
- **DVA hedging:** sell CDS on the bank to hedge DVA risk (controversial — DVA is a benefit, not a cost).
- **FVA hedging:** use interest-rate swaps to hedge funding rate risk.
- **MVA hedging:** use repo or securities lending to hedge margin funding costs.

### 20.12.3 xVA and model risk

xVA is itself subject to model risk — the exposure model, the default model, and the funding model all have uncertainties. xVA model risk is a key concern for regulators — the xVA models must be validated and the xVA must be stress-tested.

## 20.13 Model Governance in Detail

### 20.13.1 Model lifecycle

Models go through a lifecycle: development, validation, implementation, use, monitoring, and retirement. Each stage has governance requirements:

- **Development:** model documentation, theoretical review, implementation testing.
- **Validation:** independent review, backtesting, benchmarking, sensitivity analysis.
- **Implementation:** production testing, parallel runs, user acceptance testing.
- **Use:** model risk management, limit setting, escalation procedures.
- **Monitoring:** ongoing performance monitoring, model drift detection, recalibration.
- **Retirement:** model decommissioning, data archiving, documentation.

### 20.13.2 Model risk management

Model risk management (MRM) is the framework for identifying, measuring, and managing model risk. MRM includes:

- **Model inventory:** a comprehensive list of all models used by the institution.
- **Model tiering:** models are tiered by risk — high-risk models (used for pricing, regulatory capital) require more rigorous validation.
- **Validation standards:** models must meet validation standards before production use.
- **Ongoing monitoring:** models must be monitored for performance degradation.
- **Escalation:** model issues must be escalated to senior management and regulators.

### 20.13.3 Regulatory requirements

Regulators (Basel, SR 11-7, EBA guidelines) require banks to have robust model risk management frameworks. Key requirements:

- **Independent validation:** models must be validated by an independent team (not the developers).
- **Documentation:** models must be documented — assumptions, limitations, calibration, validation results.
- **Backtesting:** models must be backtested regularly.
- **Ongoing monitoring:** models must be monitored for performance degradation.
- **Model risk capital:** banks must hold capital for model risk (under Basel III's operational risk framework).

## 20.14 xVA and Model Risk

### 20.14.1 xVA model risk

xVA is itself subject to model risk — the exposure model, the default model, and the funding model all have uncertainties. xVA model risk is a key concern for regulators — the xVA models must be validated and the xVA must be stress-tested.

### 20.14.2 xVA validation

xVA validation includes:

- **Exposure model validation:** the exposure model must be validated against market data and alternative models.
- **Default model validation:** the default model must be validated against historical default data and CDS spreads.
- **Funding model validation:** the funding model must be validated against market funding rates.
- **Backtesting:** xVA must be backtested — compare model xVA to realized losses and gains.

### 20.14.3 xVA stress testing

xVA must be stress-tested under extreme scenarios — e.g., a 2008-style crisis, a sovereign default, or a major counterparty failure. The xVA should produce reasonable results even in stress — if not, the xVA model may be inadequate.

**References:** Basel Committee on Banking Supervision (2011), "Principles for the sound management of model risk"; Gregory (2010), *The xVA Challenge*; Piterbarg (2010), *Funding Beyond Discounting*; O'Kane (2008), *Modelling Single-name and Multi-name Credit Derivatives*; Glasserman (2013), *Monte Carlo Methods in Financial Engineering*, Ch. 15; Rebonato (2004), *Volatility and Correlation*.
