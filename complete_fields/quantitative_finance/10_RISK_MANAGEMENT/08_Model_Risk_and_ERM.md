---
title: "08 — Model Risk Management and Enterprise Risk Management"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/10_RISK_MANAGEMENT/08_Model_Risk_and_ERM.md
document_type: document
last_reviewed: 2026-11-30
---
# 08 — Model Risk Management and Enterprise Risk Management

## 08.1 Model Risk: Definition and Scope

**Model risk** is the risk of loss arising from decisions based on
quantitative models that are flawed, misused, or poorly understood. It has
two components (per the Federal Reserve's SR 11-7 guidance and the Basel
Committee's principles):

- **Intrinsic model risk**: the model itself is wrong — misspecified
  functional form, incorrect assumptions, estimation error, or inadequate
  data.
- **Use risk**: the model is applied incorrectly — wrong inputs, wrong
  interpretation, inappropriate use outside the model's validated domain,
  or failure to account for model uncertainty.

Model risk is pervasive in modern finance: every VaR model, every pricing
model, every credit model, every portfolio optimizer is a source. The
2008 crisis was in part a model-risk crisis — VaR models assumed Gaussian
copulas, Gaussian returns, and static correlations; CDO pricing models
assumed independent defaults; liquidity models assumed continuous markets.
The losses were not from fraud or operational failure but from *correctly
applied wrong models*.

## 08.2 The Model Risk Management Lifecycle

### 08.2.1 Development and documentation

Every model must have a **model card** or **model documentation** that
specifies: purpose and intended use; mathematical formulation; data
sources and preprocessing; estimation methodology; validation approach;
known limitations; and version control. The documentation must be
sufficient for an independent validator to reproduce the model's outputs
without access to the original developer — a high bar that many legacy
models fail.

### 08.2.2 Validation

Validation is the independent assessment of model quality. The standard
components (per SR 11-7 and Basel principles):

- **Conceptual soundness**: is the model's theory appropriate for the
  problem? Does it make sense economically?
- **Input data**: are the data sources reliable, current, and correctly
  transformed? Are there look-ahead biases or survivorship issues?
- **Implementation**: does the code correctly implement the documented
  model? Are there bugs, numerical instabilities, or edge cases?
- **Outcomes analysis**: does the model's output match realized outcomes?
  Backtesting, benchmarking against alternatives, and sensitivity analysis.
- **Governance**: is the model used only for its intended purpose? Are
  limitations communicated to users?

Validation is not a one-time event; it is ongoing, with periodic reviews
(typically annual for material models) and ad-hoc reviews when the model
is changed or when performance deteriorates.

### 08.2.3 Monitoring and inventory

Banks maintain a **model inventory** — a comprehensive register of every
quantitative model in use, with metadata: owner, purpose, validation
status, last review date, materiality rating, and usage restrictions.
The inventory is the foundation of model risk governance; without it,
models proliferate unchecked.

Materiality rating determines the validation intensity: a model used for
$\$10$B of daily trading decisions is "high materiality" and requires
annual validation; a model used for a minor reporting function is "low
materiality" and may require only documentation review.

### 08.2.4 Change management

Model changes — recalibration, re-estimation, methodology updates —
must go through the same validation process as new models. The change
control process ensures that a "minor" recalibration doesn't introduce
a major methodological shift that bypasses review. Version control and
audit trails are essential.

## 08.3 Key Model Risk Categories

### 08.3.1 Market-risk models

VaR/ES models, pricing models, volatility models, correlation models.
The primary risks: distributional assumptions (Gaussian vs. heavy-tailed),
correlation estimation (full-sample vs. stressed), and the gap between
model and reality in tail events.

### 08.3.2 Credit-risk models

PD/LGD/EAD models, expected loss models, CCF models. The primary risks:
default correlation (the Gaussian copula assumption in CDO pricing was
the canonical failure), downturn vs. through-the-cycle calibration, and
the procyclicality of point-in-time PDs.

### 08.3.3 Operational-risk models

LDA models, scenario analysis, loss distribution models. The primary risks:
thin data, non-stationarity, and the difficulty of validating tail
estimates with limited observations.

### 08.3.4 Liquidity-risk models

Market-impact models, liquidation-horizon models, funding models. The
primary risks: the square-root law's calibration constant varies across
assets and regimes; liquidity is not stationary (it evaporates in crises);
and the models assume continuous markets that may not exist under stress.

### 08.3.5 Valuation models

Pricing models for complex derivatives, structured products, and
hard-to-value assets. The primary risks: model choice (Black-Scholes vs.
stochastic volatility vs. local vol), calibration to market data, and
the "model reserve" — the additional capital held for model uncertainty
in valuation.

## 08.4 Quantifying Model Risk

Model risk is difficult to quantify because it is a second-order risk —
the risk that the risk measure itself is wrong. Approaches:

- **Model uncertainty bands**: compute the risk measure under multiple
  plausible models (e.g., VaR under Gaussian, Student-$t$, and
  historical simulation) and take the range or a conservative bound as
  the model-risk-adjusted measure.
- **Sensitivity analysis**: vary model parameters within reasonable
  bounds and measure the impact on outputs; large sensitivity indicates
  high model risk.
- **Benchmarking**: compare model outputs to independent implementations
  or alternative methodologies; divergence signals model risk.
- **Backtesting**: for predictive models, test whether forecasts match
  realized outcomes; persistent forecast errors indicate model risk.
- **Model reserves**: for valuation models, hold an explicit reserve for
  model uncertainty — the difference between the model price and the
  price under a conservative alternative.

## 08.5 Enterprise Risk Management (ERM)

ERM is the firm-wide framework for identifying, measuring, monitoring,
and managing all risks — market, credit, operational, liquidity,
strategic, and reputational — in a coordinated way. The COSO ERM
framework (2004, updated 2017) and ISO 31000 provide the canonical
structure.

### 08.5.1 ERM components

- **Governance**: board and executive oversight, risk appetite statement,
  risk policies, and accountability structures.
- **Risk identification**: systematic process for identifying risks across
  all business lines and functions.
- **Risk assessment**: measurement and evaluation of likelihood and
  impact, typically using the same risk models as for regulatory capital.
- **Risk response**: avoidance, mitigation, transfer (insurance,
  hedging), or acceptance, with explicit risk-treatment plans.
- **Monitoring and reporting**: ongoing tracking of risk exposures and
  KRIs (key risk indicators), with escalation procedures.
- **Integration**: embedding risk management into strategy, budgeting,
  and performance evaluation — not a siloed compliance function.

### 08.5.2 Risk appetite and tolerance

The risk appetite statement defines the level of risk the firm is willing
to take in pursuit of its objectives. It is expressed in quantitative
terms: maximum economic capital, maximum drawdown, maximum leverage,
maximum concentration limits. Risk tolerance is the acceptable variation
around the appetite — the range within which risk can fluctuate without
triggering escalation.

### 08.5.3 Three lines of defense

The canonical governance model:

1. **First line**: business units own and manage their risks.
2. **Second line**: risk management and compliance provide oversight,
   challenge, and aggregation.
3. **Third line**: internal audit provides independent assurance.

The effectiveness of ERM depends on the independence and authority of
the second and third lines — a risk function that reports to the trading
desk it oversees is not independent.

## 08.6 Model Risk in Practice: Case Studies

**VaR models and the 2008 crisis.** Pre-crisis VaR models used 250-day
windows with Gaussian or Student-$t$ assumptions; they showed low
market-risk capital because (i) the window excluded the 2000–2002
dot-com crash and early-2000s stress, (ii) correlations were estimated
on calm periods, and (iii) the models did not capture liquidity risk or
wrong-way risk. The Basel 2.5 response (stressed VaR, IRC) was a
retrospective patch; FRTB (06) was the structural fix.

**CDO pricing and the Gaussian copula.** The Gaussian copula model for
CDO tranche pricing assumed default correlations were constant and
normally distributed; when correlations spiked in 2007–2008, the model
severely understated tail risk. The "copula war" of 2009–2010 (Li's
"Gaussian copula formula" paper, 2000) exposed how a convenient
mathematical assumption became a systemic risk.

**Liquidity models and the 2010 Flash Crash.** Market-impact models
calibrated on normal-volume data underestimated the impact of large
orders in a thin market; the Flash Crash showed that liquidity is not
stationary and that models assuming continuous markets fail precisely
when needed most.

## 08.7 Best Practices

- **Model inventory**: maintain a comprehensive, current inventory of
  all models with materiality ratings and validation status.
- **Independent validation**: validators must be independent of model
  developers; the validation team should have the authority to restrict
  model usage.
- **Conservative defaults**: when model uncertainty is high, use
  conservative assumptions (higher volatility, lower correlations,
  stressed liquidity) rather than best-estimate assumptions.
- **Ongoing monitoring**: models must be monitored continuously, not just
  at annual review; performance deterioration triggers re-validation.
- **Integration with ERM**: model risk should be a component of the firm-
  wide risk framework, not a separate compliance exercise.
- **Documentation**: every model must have sufficient documentation for
  independent reproduction; undocumented models are unvalidatable.

## 08.8 References

- Federal Reserve, SR 11-7, "Guidance on Model Risk Management", 2011.
- Basel Committee, "Principles for the Sound Management of Model Risk",
  2011.
- COSO, "Enterprise Risk Management — Integrating with Strategy and
  Performance", 2017.
- ISO 31000, "Risk management — Principles and guidelines", 2018.
- Taleb, "The Black Swan", Random House, 2007 (model uncertainty and
  black swan events).
- Mandelbrot & Taleb, "A new look at economic underdevelopment", 2004
  (heavy tails and model risk).
