---
title: "06 — Market Risk under Basel: From Basel 2.5 to FRTB"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/10_RISK_MANAGEMENT/06_Market_Risk_Basel_FRTB.md
document_type: document
last_reviewed: 2026-11-30
---
# 06 — Market Risk under Basel: From Basel 2.5 to FRTB

## 6.1 The Regulatory Market-Risk Stack

Market risk is the risk of loss from adverse movements in market prices —
equity prices, interest rates, FX rates, commodity prices, and the
volatilities and correlations that govern them. For banks, it is the risk
of the *trading book*; for asset managers and prop desks it is essentially
all risk. The Basel framework has evolved through three generations:

- **Basel 1/2 standardized approach** — crude risk-weighted assets; 1988–2006.
- **Basel 2.5 / Basel 2.5+ (2009–2012)** — added stressed VaR (SVaR),
  incremental risk charge (IRC) for default and migration risk in the
  trading book, and comprehensive risk measure (CRM) for securitizations.
  This was the post-crisis patch: banks had to hold capital against both
  VaR at 99% over 10 days AND VaR calibrated to a stressed 12-month window
  (typically 2007–2008), plus IRC at 99.9% over one year.
- **FRTB (Fundamental Review of the Trading Book, 2016–2019)** — a
  ground-up redesign replacing VaR with Expected Shortfall at 97.5%,
  introducing liquidity horizons, non-modellable risk factors (NMRF),
  and the Internal Models Approach (IMA) eligibility criteria.

The conceptual shift in FRTB is from "how much can we lose on a bad day?"
(VaR) to "what is our expected loss in the worst 2.5% of outcomes?"
(ES), and from a single 10-day horizon to a liquidity-horizon-weighted
measure that recognizes some risks cannot be exited quickly.

## 6.2 FRTB Architecture

### 6.2.1 Expected Shortfall at 97.5%

FRTB replaced 99% VaR with **97.5% Expected Shortfall**. The choice of
97.5% (not 99%) is deliberate: ES at 97.5% is roughly comparable in
magnitude to VaR at 99% under typical distributions, but ES captures tail
severity and is subadditive. The ES must be computed over a 10-day
liquidity-adjusted horizon, but unlike Basel 2.5's simple scaling, FRTB
uses a more sophisticated liquidity-horizon framework (Section 6.2.2).

### 6.2.2 Liquidity Horizons and the ES Formula

FRTB recognizes that different risk factors have different liquidity
profiles — an equity index can be hedged in days, but a structured credit
position may take months to unwind. The framework assigns each risk
factor to one of five liquidity horizons: 10, 20, 40, 60, and 120 days.
The capital requirement is a weighted sum of ES computed at each horizon:

$$\text{ES} = \sqrt{\sum_{j=1}^{5} \text{ES}_j^2 \cdot \Delta t_j +
\sum_{j\ne k} \rho_{jk} \text{ES}_j \text{ES}_k \cdot \sqrt{\Delta t_j
\Delta t_k}},$$

where $\text{ES}_j$ is the expected shortfall for risk factors in horizon
bucket $j$, $\Delta t_j$ is the horizon length, and $\rho_{jk}$ is a
supervisory correlation (typically 0.5) between horizons. This is a
square-root aggregation that partially recognizes diversification across
horizons while penalizing the longest-dated risks.

The liquidity horizon assignment is based on the asset class and the
bank's own liquidity assessment: NMRFs (Section 6.3) automatically get
120-day horizons.

### 6.2.3 Risk Classes and Sensitivities

FRTB organizes market risk into three risk classes:

- **General Interest Rate Risk (GIRR)** — yield curve movements, including
  inflation and cross-currency basis.
- **Credit Spread Risk (CSR)** — non-securitization credit spreads
  (corporate, sovereign, local government).
- **Equity Risk** — equity prices, repo rates, dividends.
- **Commodity Risk** — commodity prices and curves.
- **FX Risk** — exchange rates.

Each risk class is further decomposed into *sensitivities* — delta
(first-order), vega (volatility), and curvature (second-order) — computed
for a prescribed set of risk factors. The ES is computed on the portfolio's
sensitivity vector, not on individual positions, which is a fundamental
difference from the old VaR approach that revalued the full portfolio.

### 6.2.4 The Internal Models Approach (IMA)

Banks can use internal models for market-risk capital if they meet
supervisory standards: (i) the model must be "backtestable" — ES must be
backtested at 97.5% over the most recent 12 months; (ii) the bank must
have a robust model-validation framework; (iii) the trading desk must
meet P&L attribution (PLAT) requirements — the hypothetical P&L from the
risk model must correlate sufficiently with actual P&L (correlation
$\ge 0.80$ for green-zone desks, $\ge 0.70$ for amber). Desks that fail
PLAT or backtesting are moved to the standardized approach (SA) — a
powerful incentive to maintain model quality.

### 6.2.5 Standardized Approach (SA)

The FRTB SA is a sensitivity-based method: banks compute delta, vega,
and curvature risk charges for each risk class, aggregate them with
supervisory correlation parameters, and add the NMRF charge. It is more
conservative than IMA but simpler and more comparable across banks. Most
banks expect to use SA for a significant fraction of their trading book
even if they qualify for IMA, because the IMA eligibility requirements
are stringent.

## 6.3 Non-Modellable Risk Factors (NMRF)

An NMRF is a risk factor that cannot be modeled under IMA because it
lacks sufficient observable price data — typically illiquid or exotic
instruments (deep out-of-the-money options, structured products, certain
EM instruments). NMRFs are penalized heavily: they attract the maximum
liquidity horizon (120 days) and a separate capital charge based on
stress scenarios. The NMRF framework is designed to prevent banks from
hiding risk in instruments too illiquid to model — the "modelable"
designation requires 24 observations of the risk factor over the past
12 months (with gaps for illiquidity), a bar that many exotic positions
cannot meet.

## 6.4 The Standardized Approach in Detail

The FRTB SA computes three risk charges per risk class:

**Delta risk.** For each sensitivity $s_k$ to risk factor $k$, the delta
charge is $|s_k| \times \text{RW}_k$ where RW is a supervisory risk
weight. Sensitivities are aggregated using a correlation matrix:

$$\text{Delta charge} = \sqrt{\sum_k \text{RW}_k^2 s_k^2 +
\sum_{k\ne l} \rho_{kl} \text{RW}_k \text{RW}_l s_k s_l},$$

with supervisory correlations $\rho_{kl}$ that are lower for cross-bucket
and higher within-bucket.

**Vega risk.** Similar structure but applied to vega sensitivities, with
risk weights that scale with the square root of time to expiry — longer-dated
options get higher charges because their volatilities are harder to hedge.

**Curvature risk.** Captures the second-order (gamma) risk that delta and
vega miss; computed by shocking each risk factor up and down and measuring
the P&L asymmetry.

The SA is intentionally conservative — supervisory correlations are set
below historical averages, and risk weights include a margin for model
risk. This conservatism is the price of simplicity and comparability.

## 6.5 Implementation Challenges

**Data and infrastructure.** FRTB requires granular sensitivity
computation for every position — a data-engineering challenge that has
delayed implementation for many banks. The move from VaR (which needs
historical P&L) to ES-based sensitivities (which needs full revaluation
greeks for every risk factor) is a fundamental shift in risk infrastructure.

**PLAT and backtesting.** The IMA eligibility criteria are demanding:
PLAT requires the risk model's hypothetical P&L to track actual P&L with
high correlation, which fails for desks with significant illiquid or
exotic positions. Backtesting ES at 97.5% requires a long history of
daily P&L — many banks do not have the data depth.

**Liquidity horizon assignment.** Banks must justify their liquidity
horizon assignments to regulators; aggressive assignments (shorter
horizons) reduce capital but risk supervisory challenge. The framework
creates an incentive to overstate liquidity to reduce capital — a classic
model-risk problem.

**NMRF identification.** The NMRF charge can be punitive; banks have
incentives to argue that risk factors are "modelable" by finding the
required 24 observations. Supervisors scrutinize this carefully.

## 6.6 Comparison with Basel 2.5

| Feature | Basel 2.5 | FRTB |
|---|---|---|
| Primary measure | VaR 99% / SVaR 99% | ES 97.5% |
| Horizon | 10 days (scaled) | Liquidity horizons 10–120d |
| Tail measure | VaR | ES |
| Subadditivity | No (VaR fails) | Yes (ES coherent) |
| NMRFs | Not explicit | Separate punitive charge |
| IMA eligibility | Qualitative | PLAT + backtesting |
| Capital impact | Lower | Higher (ES > VaR at same confidence) |

The capital impact of FRTB is estimated at 20–40% higher market-risk
capital for the average bank, with the largest increases for desks with
illiquid or exotic positions. The framework is still being phased in —
the Basel Committee has delayed implementation multiple times, and the
final timeline remains uncertain.

## 6.7 Practical Implications for Risk Managers

- **Model ES, not just VaR.** FRTB makes ES the primary measure; internal
  risk systems should compute ES at multiple horizons and confidence
  levels, not just 99% VaR.
- **Invest in sensitivity infrastructure.** The SA requires full
  sensitivity vectors for every position; banks without this capability
  will be forced into SA regardless of IMA eligibility.
- **Monitor PLAT.** The correlation between hypothetical and actual P&L
  is a leading indicator of IMA eligibility; desks should track it
  continuously.
- **Liquidity horizon discipline.** Assign horizons conservatively and
  document the justification; the capital savings from aggressive
  assignment are not worth the supervisory risk.
- **NMRF strategy.** Where possible, restructure positions to reduce
  NMRF exposure; where not, ensure the NMRF charge is budgeted into the
  desk's capital allocation.

## 6.8 References

- Basel Committee, *Minimum Capital Requirements for Market Risk*
  (FRTB), January 2016; *Targeted Revisions*, January 2019.
- Basel Committee, *Explanatory Note on the Minimum Capital Requirements
  for Market Risk*, January 2019.
- BCBS, *Frequently Asked Questions on Market Risk Capital
  Requirements*, 2017–2023.
- Glasserman & Kang, "Stress scenario selection by empirical loss
  maximization", *Journal of Banking & Finance* 70, 2016.
