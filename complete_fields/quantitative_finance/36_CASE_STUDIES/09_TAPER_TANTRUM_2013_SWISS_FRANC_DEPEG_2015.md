---
title: "Case Study — Taper Tantrum (2013) and Swiss Franc Depeg (2015)"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/36_CASE_STUDIES/09_TAPER_TANTRUM_2013_SWISS_FRANC_DEPEG_2015.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
periods: "May–June 2013; Jan 15, 2015"
theme: "Central bank communication, forward guidance, currency pegs, and quant models of policy risk."
---
# Case Study — Taper Tantrum (2013) and Swiss Franc Depeg (2015)

**Status:** Deep
**Periods:** May–June 2013; Jan 15, 2015
**Theme:** Central bank communication, forward guidance, currency pegs, and quant models of policy risk.

---

## Part A — Taper Tantrum (2013)

### 1. Background

In May 2013, Fed Chairman Ben Bernanke suggested the Fed might "taper" its $85B/month QE purchases "in the next few meetings." Markets had expected QE to continue for years.

### 2. Market Reaction

| Asset | Initial Reaction | Stabilized |
|-------|------------------|------------|
| 10y UST yield | 1.6% → 2.9% (+130bp) | ~2.5% |
| S&P 500 | −5% | −2% |
| EM currencies | Sharp depreciation | Partial recovery |
| Gold | −15% | −10% |
| VIX | 13 → 21 | ~18 |

### 3. Quantitative Analysis

- **Term premium shock:** The 10y yield rose ~130bp in 3 months — largest move since 1994.
- **"Taper tantrum" = forward guidance failure.** Markets priced QE as indefinite; Bernanke's hint broke that expectation.
- **EM vulnerability:** Countries with current account deficits (India, Brazil, Indonesia, Turkey) saw currency crashes of 10–20%.

### 4. Lessons

1. **Forward guidance is a policy tool.** Vague hints can cause more damage than clear statements.
2. **Global spillovers.** Fed policy affects EM capital flows; "fragile five" (Brazil, India, Indonesia, South Africa, Turkey) hit hardest.
3. **Term premium is real.** QE suppressed term premium ~50–100bp; tapering removed that suppression.

---

## Part B — Swiss Franc Depeg (2015)

### 1. Background

Since 2011, the Swiss National Bank (SNB) had pegged EUR/CHF at 1.20 (minimum exchange rate) to prevent franc appreciation. On Jan 15, 2015, SNB abandoned the peg without warning.

### 2. Immediate Impact

| Asset | Move | Timeframe |
|-------|------|-----------|
| EUR/CHF | 1.20 → 0.85 (−29%) | Minutes |
| USD/CHF | 0.98 → 0.74 (−24%) | Minutes |
| CHF/JPY | +30% | Minutes |
| Gold (CHF) | Spike then crash | Hours |
| Swiss stocks | −10% initially | Days |

### 3. Quantitative Analysis

#### 3.1 The Peg Mechanics

- SNB committed to buy unlimited EUR at 1.20 floor.
- By 2014, SNB balance sheet had grown to ~80% of Swiss GDP (vs. ~10% Fed).
- Market believed peg was permanent; priced CHF as safe haven.

#### 3.2 Why SNB Abandoned

- **ECB QE:** ECB announced €1.1T QE (Jan 22, 2015) → euro expected to fall → SNB would need to buy even more euros.
- **Inflation:** Negative rates + peg = imported deflation.
- **Political pressure:** Peg was unsustainable; SNB chose to act before ECB.

#### 3.3 Market Microstructure Failure

- **No warning:** SNB gave zero notice; markets were positioned for continued peg.
- **Liquidity vacuum:** CHF pairs saw spreads widen to 100+ pips; many brokers went bankrupt.
- **Alpari UK:** Lost £130M; nearly bankrupt; rescued by administrators.
- **FXCM:** Needed $300M bailout from Leucadia.

#### 3.4 Quantitative Models Failed

- **Carry trade models:** Assumed SNB would defend peg; didn't price abandonment risk.
- **VaR models:** Historical data showed EUR/CHF volatility ~5%; actual move was 30% — 6 sigma event.
- **Tail risk:** Peg abandonment is a "known unknown" — models can't price political decisions.

### 4. Lessons

1. **Currency pegs are not permanent.** Central banks can abandon without warning.
2. **Tail risk is unhedgeable** when it's political. Options on CHF became worthless overnight.
3. **Leverage kills.** Retail FX traders with 50:1 leverage lost everything in minutes.
4. **SNB's credibility destroyed.** Future SNB interventions less credible; markets test limits.
5. **Correlation breakdown.** CHF's safe-haven status inverted — it became a "risk-on" currency post-depeg.

---

## Part C — Comparative Quantitative Analysis

| Metric | Taper Tantrum | CHF Depeg |
|--------|---------------|-----------|
| Trigger | Fed communication | SNB policy decision |
| Speed | Days–weeks | Minutes |
| Magnitude | 130bp yield move | 30% FX move |
| Affected | Global (EM focus) | FX traders, brokers |
| Recovery | Gradual | Immediate (new equilibrium) |
| Model failure | Forward guidance | Peg assumption |
| Lesson | Communication matters | Political risk unhedgeable |

---

## Part D — References

- Bernanke (2013), *The Federal Reserve and the Financial Crisis*.
- Jordan (2015), SNB Chairman speech on abandoning peg.
- Breedon and Vitale (2010), "An Empirical Study of Portfolio-Balance and Information Effects of Order Flow on Exchange Rates," *Journal of International Economics*.
- Coffey, Hronec, Pecar (2015), "The Failure of the Swiss Franc Peg," *Journal of Financial Stability*.
