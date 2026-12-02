---
title: "13 — Risk Concentration, Correlation Breakdowns, and Wrong-Way Exposure"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/10_RISK_MANAGEMENT/13_Concentration_Correlation_Breakdowns.md
document_type: document
last_reviewed: 2026-11-30
---
# 13 — Risk Concentration, Correlation Breakdowns, and Wrong-Way Exposure

## 13.1 Concentration Risk

Concentration risk is the risk that losses are dominated by a small
number of positions, counterparties, or risk factors. A portfolio that
appears diversified across 500 names may be concentrated in a single
factor (e.g., all tech stocks), a single region, or a single risk driver
(e.g., duration). Concentration is dangerous because diversification —
the primary risk-reduction mechanism — fails when exposures are
correlated in the tail.

### 13.1.1 Measuring concentration

- **Herfindahl-Hirschman Index (HHI)**: $\text{HHI} = \sum_i w_i^2$;
  ranges from $1/n$ (perfectly diversified) to 1 (single position).
  HHI > 0.1 indicates high concentration.
- **Top-N weight**: sum of weights of the N largest positions;
  a simple measure of concentration.
- **Effective number of bets (ENB)**: $1/\text{HHI}$; the number of
  equal-weighted positions that would produce the same concentration.
- **Factor concentration**: exposure to a single factor (e.g., value,
  momentum, duration) as a fraction of total risk.
- **Correlation concentration**: average pairwise correlation of
  positions; high correlation reduces effective diversification.

### 13.1.2 Concentration limits

Risk limits typically include:

- **Single-name limit**: max weight per position (e.g., 5% of portfolio).
- **Sector limit**: max weight per sector (e.g., 25%).
- **Factor limit**: max exposure to any single factor (e.g., 30% of
  risk budget).
- **Counterparty limit**: max exposure to any single counterparty
  (e.g., 10% of capital).
- **Geographic limit**: max exposure to any single country or region.

## 13.2 Correlation Breakdowns

Correlations are not stable — they rise in crises as assets move
together. A portfolio diversified across asset classes in calm times
may become concentrated in a crisis when correlations spike toward 1.

### 13.2.1 Correlation regimes

- **Normal regime**: correlations are moderate (0.2–0.5 for equities,
  0.0–0.3 for stocks-bonds).
- **Crisis regime**: correlations spike (0.6–0.9 for equities, 0.3–0.6
  for stocks-bonds); diversification fails.
- **Flight-to-quality regime**: correlations between risky assets and
  safe assets turn negative (stocks-bonds correlation falls or turns
  negative); safe assets provide hedge.

### 13.2.2 Estimating crisis correlations

- **Stressed window**: estimate correlations on a crisis subsample
  (e.g., 2008, 2020) rather than the full sample.
- **EWMA with crisis weighting**: weight recent observations more
  heavily; crises are recent.
- **Regime-switching models**: model correlations as regime-dependent;
  estimate the probability of being in a crisis regime.
- **Copulas with tail dependence**: model joint tail behavior directly;
  captures correlation spikes in extremes.

### 13.2.3 Stress-testing correlation breakdowns

Stress tests should include scenarios where correlations break down:
e.g., "all risk assets fall 20% simultaneously" or "correlations spike
to 0.8". These scenarios reveal concentration risk that calm-period
models miss.

## 13.3 Wrong-Way Risk in Portfolio Context

Wrong-way risk occurs when exposure to a counterparty is positively
correlated with the counterparty's credit quality — the counterparty
is most likely to default when the exposure is highest. This amplifies
losses beyond what independent models predict.

### 13.3.1 Examples

- **Sovereign-bank nexus**: a bank lending to its own government;
  if the government defaults, the bank's assets fall and its own
  credit quality deteriorates.
- **CDS on counterparty**: a bank selling CDS protection on a
  counterparty that is also a derivative counterparty; if the
  counterparty defaults, both the CDS and the derivatives lose.
- **Wrong-way collateral**: collateral that is correlated with the
  counterparty's credit quality (e.g., a bank accepting its own stock
  as collateral).

### 13.3.2 Mitigation

- **Avoid wrong-way structures**: do not enter trades where exposure
  is correlated with counterparty credit quality.
- **Haircut wrong-way collateral**: apply higher haircuts to collateral
  that is correlated with counterparty risk.
- **Limit wrong-way exposure**: cap exposure to counterparties where
  wrong-way risk is identified.
- **CVA capital**: hold additional capital for wrong-way risk; the
  CVA calculation should include wrong-way adjustments.

## 13.4 References

- Acharya, Pedersen, Philippon, Richardson, "Measuring systemic risk",
  *Review of Financial Studies* 30(1), 2017.
- Brigo, Morini, Pallavicini, "Counterparty risk under collateralization
  with rehypothecation and netting", *Mathematical Finance* 23(4), 2013.
- Longin & Solnik, "Extreme correlation of international equity markets",
  *Journal of Finance* 56(2), 2001.
- Embrechts, McNeil, Straumann, "Correlation and dependence in risk
  management: properties and pitfalls", 2002.
