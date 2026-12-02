---
title: "05 — Operational Risk: Loss Distribution, LDA, and AMA"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/10_RISK_MANAGEMENT/05_Operational_Risk_LDA_AMA.md
document_type: document
last_reviewed: 2026-11-30
---
# 05 — Operational Risk: Loss Distribution, LDA, and AMA

## 5.1 Definition and Scope

Operational risk is the risk of loss resulting from inadequate or failed
internal processes, people, systems, or external events — everything that is
not market risk or credit risk. It includes fraud, execution errors,
systems outages, model failures, cyber incidents, legal liabilities, and
business disruption. Basel II introduced the first explicit capital charge
for it; the losses are real and can be catastrophic — Barings Bank (1995,
$1.3B, rogue trader Nick Leeson), SocGen (2008, €4.9B, Kerviel), UBS
(2011, $2.3B, Adoboli) — but unlike market risk they are difficult to model
because (i) losses are discrete and lumpy, (ii) there are few observations,
and (iii) the loss-generating process is structural, not statistical.

Basel defines seven operational-risk event types: internal fraud; external
fraud; employment practices and workplace safety; clients, products and
business practices; damage to physical assets; business disruption and
system failures; and execution, delivery and process management. The
"other" catch-all covers anything not fitting these categories.

## 5.2 The Loss Distribution Approach (LDA)

LDA is the dominant operational-risk modeling framework, used under Basel
II's Advanced Measurement Approach (AMA) and still the conceptual basis
for internal models today. The idea: model the annual loss $L$ for each
business unit / event type as a compound distribution

$$L = \sum_{i=1}^{N} X_i,$$

where $N$ is the annual number of loss events (frequency) and $X_i$ are the
individual loss severities. The annual loss distribution is obtained by
Monte Carlo simulation: draw $N \sim F_N$, draw $N$ severities
$X_i \sim F_X$, sum.

### 5.2.1 Frequency distributions

The standard choices for $N$:

- **Poisson:** $N \sim \mathrm{Poisson}(\lambda)$ — the workhorse. The
  Poisson assumption implies events are independent and arrive at constant
  rate $\lambda$. For rare, independent events (internal fraud, system
  failures) this is reasonable; for clustered events (a system outage
  generating many loss records) it underestimates frequency variance.
- **Negative binomial:** $N \sim \mathrm{NegBin}(r, p)$ — overdispersed
  relative to Poisson (variance > mean), capturing event clustering. The
  Poisson is the limit $r\to\infty$.
- **Binomial / empirical:** for bounded counts or when historical
  frequencies are directly empirical.

Estimation: maximum likelihood on historical event counts. With only 5–10
annual observations per cell, $\hat\lambda$ is noisy; credibility
adjustments (shrinkage toward industry/peer averages, or Bayesian
hierarchical models pooling across business units) are standard practice.

### 5.2.2 Severity distributions

The standard is the **generalized Pareto distribution (GPD)** fitted to
losses above a threshold $u$ via peaks-over-threshold (POT):

$$\Pr(X > x \mid X > u) = \left(1 + \frac{\xi(x-u)}{\beta}\right)^{-1/\xi},
\qquad x > u,$$

with scale $\beta > 0$ and shape $\xi$. The GPD nests the exponential
($\xi=0$), heavy-tailed Pareto-type ($\xi>0$), and bounded ($\xi<0$) cases.
Operational losses empirically have $\hat\xi \in [0.3, 0.8]$ — very heavy
tails — so the exponential (which is $\xi=0$) systematically understates
the tail.

The full severity distribution combines a body (empirical or lognormal/
gamma below $u$) with the GPD tail above $u$. Threshold selection is a
bias-variance tradeoff: too low → poor GPD fit; too high → few exceedances
→ noisy tail estimate. Standard methods: mean-excess plots, parameter
stability plots, or Pickands-type estimators.

### 5.2.3 Aggregation and capital

Once $F_N$ and $F_X$ are estimated, Monte Carlo produces the annual loss
distribution; the operational-risk capital charge is typically the 99.9th
percentile (Basel II AMA) minus expected loss, floored and scaled by
supervisory factors. The famous result: operational-risk capital is
*dominated by the tail* — a single $\$100$M event has more impact on the
99.9% quantile than a thousand $\$10$k events, because the sum is driven
by the maximum order statistics, not the mean.

## 5.3 Data: The ORX and Internal Loss Data

Operational-risk modeling is data-starved. The key data sources:

- **Internal loss data** — the bank's own loss events. Basel requires 5
  years of data (10 for AMA approval); most banks have far fewer because
  they only recently began systematic collection. The internal data is
  typically sparse: a large bank might have 5,000–50,000 events over 10
  years across all event types and business lines, but per-cell counts
  are often <50.
- **ORX (Operational Riskdata eXchange)** — industry consortium pooling
  anonymized loss data across ~100+ banks; the de facto external data
  source for AMA modeling. ORX data is invaluable for rare-event tails
  but is subject to reporting heterogeneity (different banks define and
  collect losses differently).
- **Scenario analysis** — expert judgment fills gaps where data is absent.
  Each business unit submits plausible worst-case scenarios; these are
  translated into loss distributions and combined with LDA.
- **External loss data** — public operational-loss events at other
  institutions (e.g., the Basel "loss data collection" exercises), used
  for benchmarking and scenario design.

The standard AMA formula combines the three: internal LDA + external data
+ scenario analysis, with supervisory floors and scaling factors. Post-
crisis reforms (Basel III) largely replaced AMA with the **Standardized
Measurement Approach (SMA)**, which is simpler but less risk-sensitive —
banks now compute operational capital as a function of the business
indicator (a proxy for size/complexity) times an internal-loss multiplier,
reverting much of the modeling sophistication but improving comparability
and reducing model risk.

## 5.4 Key Modeling Challenges

**Thin tails and truncation.** Losses below a de minimis threshold
(e.g., $\$10$k) are often not recorded — a truncation that biases severity
distributions. The GPD body-below-threshold must be modeled explicitly or
the threshold raised.

**Correlation across event types.** LDA typically assumes independence
across cells; in reality a cyber outage can generate losses across
multiple event types simultaneously. Copula or scenario-based aggregation
across cells is needed for firm-level capital.

**Non-stationarity.** Operational risk is not stationary — a bank that
implements new controls reduces its loss rate; a bank that acquires a
new business inherits its risk profile. Static LDA calibration over 5–10
years lags these changes. Time-varying intensity models (Cox processes,
regime-switching) are research-grade but rarely used in production.

**Moral hazard and near-misses.** Loss data captures only realized losses;
near-misses (averted disasters) are systematically under-reported but are
the best predictors of future losses. Leading indicators (control
breaches, audit findings, near-miss reports) should feed scenario analysis.

**Cyber risk.** The fastest-growing operational-risk category has almost
no historical loss data at the severity levels that matter ($\$100$M+
events). Scenario analysis and external data (e.g., cyber insurance
claims, public breach databases) are the primary tools — a structural
argument for capital frameworks that accommodate expert judgment.

## 5.5 Scenario Analysis and Control Integration

Scenario analysis is the qualitative complement to LDA. The methodology:

1. **Identify scenarios** — workshops with business lines, risk, and
   compliance produce a library of plausible severe events: "a rogue trader
   circumvents limits for 6 months", "a core banking system fails during
   month-end close", "a major counterparty defaults and collateral
   disputes delay recovery by 90 days".
2. **Quantify** — each scenario is translated into a loss distribution
   (frequency × severity, or a direct loss estimate with uncertainty).
3. **Combine** — scenario-based capital is compared to LDA-based capital;
   the higher of the two is typically used, with scenarios providing the
   floor where data is thin.

The critical integration is with **control effectiveness**: a scenario's
loss distribution should depend on the state of the controls designed to
prevent it. A fraud scenario is less severe if dual authorization is in
place and tested. This links operational-risk capital to operational-risk
management — the capital charge should fall when controls improve, creating
the correct incentive to invest in risk reduction.

## 5.6 AMA vs. SMA and the Future of Op Risk Capital

Basel III's SMA replaced AMA for most banks, simplifying to:

$$\text{OpRiskCapital} = \text{BIC} \times \text{ILM},$$

where BIC (Business Indicator Component) is a function of gross income,
interest income, and other size proxies, and ILM (Internal Loss Multiplier)
scales by the bank's own historical operational losses relative to peers.
The SMA is less risk-sensitive than AMA but more robust to model gaming and
more comparable across banks. The tradeoff: a bank with genuinely low
operational risk cannot demonstrate it beyond the ILM; a bank with hidden
risk cannot hide it either.

For internal economic capital, most sophisticated banks continue to use
LDA-style models (or variants like the Loss Distribution Approach with
credibility weighting) because they provide the granularity needed for
RAROC and limit-setting — the regulatory SMA is a floor, not a ceiling, on
internal measurement.

## 5.7 Worked Example: LDA for a Trading Desk

A rates-trading desk has 8 years of loss data: 47 events, total losses
$\$2.3$M. Frequency: $\hat\lambda = 47/8 = 5.9$ events/year (Poisson).
Severity: 12 events above $\$50$k threshold; GPD fit gives $\hat\xi = 0.45$,
$\hat\beta = \$38$k. Monte Carlo with 100,000 simulations:

- Mean annual loss: $\approx \lambda \times \mathbb{E}[X] \approx
  5.9 \times \$49$k \approx $\$289$k.
- 99.9th percentile: $\approx \$1.8$M (dominated by the probability of 1–2
  large events in a year, each potentially $\$500$k–$\$1$M given $\xi=0.45$).
- Expected shortfall at 99%: $\approx \$950$k.

The capital implication: the desk needs ~$\$1.8$M of operational-risk
capital at the 99.9% level, or ~$\$950$k at 99% — an order of magnitude
larger than its expected loss, illustrating the heavy-tailed nature of
operational risk and why it cannot be managed by expected-loss budgeting
alone.

## 5.8 References

- Basel Committee, *International Convergence of Capital Measurement and
  Capital Standards* (Basel II), 2006; *Basel III* reforms, 2010–2017.
- Operational Riskdata eXchange (ORX) consortium documentation.
- Moscadelli, "The modelling of operational risk: experience with the loss
  distribution approach", *Occasional Paper Series* No. 29, ECB, 2004.
- McNeil, Frey, Embrechts, *Quantitative Risk Management*, Princeton UP,
  2005, Chapter 8 (operational risk).
- Dutta & Perry, "A tale of tails: evidence on extreme operational risk
  losses", *Journal of Banking & Finance* 30(8), 2006.
