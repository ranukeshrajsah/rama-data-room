---
title: "22.04 — Electricity Market Design: Merit Order, Capacity Markets, and Scarcity Pricing"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/22_COMMODITIES_ENERGY/04_electricity_market_design.md
document_type: document
last_reviewed: 2026-11-30
---
# 22.04 — Electricity Market Design: Merit Order, Capacity Markets, and Scarcity Pricing

## 1. The Economics of Electricity Markets

Electricity markets are uniquely complex among commodity markets due to
the physical constraints of power systems: electricity must be generated
and consumed instantaneously (with limited storage), transmission is
constrained by grid topology, and supply is characterized by discrete
generation units with different cost structures and operational
constraints. Market design determines how prices are formed, how
generators are compensated, and how reliability is maintained.

This chapter covers the core mechanisms of electricity market design:
the merit order and energy-only markets, capacity markets, scarcity
pricing, ancillary services, and the challenges of integrating renewables.

## 2. Energy-Only Markets and the Merit Order

### 2.1 The merit order curve

In an energy-only market, generators are dispatched in order of marginal
cost — the **merit order**. The market clearing price is set by the
marginal generator (the most expensive unit needed to meet demand).

**Example merit order:**

1. **Nuclear** — $10–20/MWh marginal cost, must-run.
2. **Coal** — $20–40/MWh, inflexible.
3. **Natural gas** — $30–80/MWh, flexible.
4. **Oil peakers** — $100–300/MWh, peaking capacity.
5. **Wind/solar** — $0 marginal cost, intermittent.

The market clears where supply meets demand; the price is set by the
marginal unit.

### 2.2 Energy-only market design

In an energy-only market, generators are paid only for energy produced —
no capacity payments. Prices are set by the marginal cost of the last
generator dispatched.

**Advantages:**

- **Economic efficiency** — prices reflect marginal costs.
- **Simplicity** — no complex capacity market rules.
- **Incentives for efficiency** — generators maximize profits by reducing
  costs.

**Disadvantages:**

- **Missing money problem** — peaking plants may not recover fixed costs
  if they run infrequently (the "missing money" problem).
- **Price volatility** — prices can spike to $1,000+/MWh during scarcity.
- **Investment risk** — uncertain returns discourage new capacity.

### 2.3 The missing money problem

Energy-only markets may not provide sufficient revenue for peaking capacity:

- **Peakers** run only during scarcity (few hours/year).
- **Energy revenue** may not cover fixed costs.
- **Result:** Insufficient peaking capacity → reliability risk.

**Solutions:**

- **Scarcity pricing** — allow prices to rise to $1,000–2,000/MWh during
  scarcity (vs $1,000 cap in some markets).
- **Operating reserves** — payments for standby capacity.
- **Capacity markets** — separate payments for available capacity.

## 3. Scarcity Pricing

### 3.1 Scarcity pricing mechanism

During scarcity (demand exceeds available supply), prices are allowed to
rise above marginal cost to:

- **Ration demand** — high prices reduce consumption.
- **Incentivize supply** — high prices incentivize generators to produce.
- **Reflect value of reliability** — price of lost load (VOLL).

**VOLL (Value of Lost Load):** The economic cost of unserved energy —
typically $5,000–10,000/MWh. Scarcity prices are set to reflect VOLL.

### 3.2 Scarcity pricing caps

- **PJM:** $1,000/MWh cap (soft cap), $2,000/MWh hard cap.
- **ERCOT:** $2,000/MWh system-wide offer cap.
- **CAISO:** $1,000/MWh cap.
- **Nord Pool:** No cap, but market power mitigation.

### 3.3 Scarcity pricing and market power

High scarcity prices create incentives for market power:

- **Withholding** — generators may withhold capacity to drive prices up.
- **Economic withholding** — offering at high prices even when marginal
  cost is low.
- **Mitigation** — market monitors detect and penalize market power abuse.

## 4. Capacity Markets

### 4.1 Capacity market design

Capacity markets provide payments for available capacity (not energy
produced). Generators are paid for being available to produce during
scarcity events.

**Mechanism:**

1. **Capacity auction** — generators bid for capacity obligations.
2. **Capacity payment** — generators receive payment for committed capacity.
3. **Performance** — generators must deliver during scarcity events or
   face penalties.

### 4.2 Capacity market types

- **Centralized capacity market** — ISO/RTO runs capacity auction (PJM,
  ISO-NE, NYISO).
- **Decentralized capacity market** — bilateral contracts between utilities
  and generators.
- **Strategic reserve** — government-owned backup capacity.

### 4.3 Capacity market parameters

- **Capacity obligation period:** Usually 1 year (PJM) or 3 years (some
  markets).
- **Capacity demand curve:** Price-quantity relationship for capacity.
- **Performance requirements:** Must deliver during defined scarcity
  events (e.g., 5+ hours/year).
- **Penalties:** Non-performance penalties can be substantial.

### 4.4 Capacity market controversies

- **Over-procurement** — capacity markets may procure too much capacity,
  raising costs.
- **Market power** — generators may exercise market power in capacity
  auctions.
- **Double counting** — capacity payments plus energy payments may
  overcompensate generators.
- **Renewable integration** — how to value intermittent renewables in
  capacity markets.

## 5. Ancillary Services

### 5.1 Types of ancillary services

- **Frequency regulation** — maintain grid frequency (50/60 Hz) by
  adjusting generation in real-time.
- **Spinning reserves** — capacity that can respond within 10 minutes.
- **Non-spinning reserves** — capacity that can respond within 30 minutes.
- **Voltage support** — maintain voltage levels.
- **Black start** — ability to restart grid after blackout.

### 5.2 Ancillary services markets

- **PJM:** Regulation market, synchronized reserves, non-synchronized
  reserves.
- **ERCOT:** Responsive reserves, regulation up/down, ERCOT Contingency
  Reserve Service (ECRS).
- **CAISO:** Regulation, spinning/non-spinning reserves, flexibility
  ramping product.

### 5.3 Ancillary services pricing

- **Regulation:** $10–50/MW-hour.
- **Spinning reserves:** $5–20/MW-hour.
- **Non-spinning reserves:** $1–10/MW-hour.

## 6. Renewable Integration Challenges

### 6.1 Intermittency

Wind and solar are intermittent — output varies with weather:

- **Wind:** Capacity factor ~35–45%, output varies with wind speed.
- **Solar:** Capacity factor ~15–25%, output varies with sunlight.

**Challenges:**

- **Supply variability** — rapid changes in renewable output require
  fast-ramping resources.
- **Forecasting errors** — weather forecasts are imperfect.
- **Curtailment** — excess renewable generation may be curtailed.

### 6.2 Market design solutions

- **Flexible ramping product** — CAISO's product for ramping capability.
- **Enhanced energy storage** — batteries provide flexibility.
- **Demand response** — price-responsive demand.
- **Geographic diversity** — spread renewables across regions.

### 6.3 Negative prices

When renewable output exceeds demand, prices can go negative:

- **Germany:** Negative prices ~5% of hours (2023).
- **California:** Negative prices during solar oversupply.
- **Impact:** Renewable generators pay to produce — reduces incentives.

**Solutions:**

- **Curtailment** — reduce renewable output.
- **Storage** — shift excess generation to later.
- **Demand response** — increase consumption during negative prices.

## 7. Electricity Market Reforms

### 7.1 Liberalization trends

- **Vertical unbundling** — separate generation, transmission, distribution.
- **Retail competition** — customers choose suppliers.
- **Wholesale markets** — competitive generation markets.
- **Renewable mandates** — RPS, feed-in tariffs, auctions.

### 7.2 Market power concerns

- **Concentration** — few generators in some markets.
- **Withholding** — economic or physical withholding.
- **Collusion** — tacit or explicit coordination.
- **Mitigation** — price caps, market monitoring, divestiture requirements.

## 8. Worked Example: Merit Order Dispatch

**Scenario:** PJM summer afternoon, demand = 150,000 MW.

**Generation stack:**

| Unit | Capacity (MW) | Marginal Cost ($/MWh) | Cumulative (MW) |
|---|---|---|---|
| Nuclear | 20,000 | 15 | 20,000 |
| Coal | 30,000 | 30 | 50,000 |
| Gas (CC) | 40,000 | 50 | 90,000 |
| Gas (CT) | 30,000 | 80 | 120,000 |
| Oil peakers | 10,000 | 150 | 130,000 |
| Wind | 15,000 | 0 | 145,000 |
| Solar | 10,000 | 0 | 155,000 |

**Dispatch:** To meet 150,000 MW demand:

- Use all nuclear (20,000), coal (30,000), gas CC (40,000), gas CT (30,000),
  wind (15,000), solar (10,000) = 145,000 MW.
- Need 5,000 MW more → use oil peakers at $150/MWh.

**Market clearing price:** $150/MWh (set by marginal oil peaker).

**All generators paid $150/MWh** for energy produced — inframarginal units
(nuclear, coal, gas) earn scarcity rents.

## 9. Key References

- Joskow, P. L., "Lessons Learned from Electricity Market Liberalization,"
  *Energy Journal* 29(2), 2008.
- Hogan, W. W., "On Adding Transmission Constraints to the Optimization
  of Long-Term Generation Capacity Expansion Planning," *Operations
  Research* 60(5), 2012.
- PJM Manual 11: Energy & Ancillary Services Market Operations.
- ERCOT Protocols; CAISO Tariff.
- FERC Orders 888, 889, 2000 (Standard Market Design).
- Joskow, P. L. and Tirole, J., "Transmission Rights and Market Power on
  Electric Power Networks," *RAND Journal of Economics* 31(2), 2000.
