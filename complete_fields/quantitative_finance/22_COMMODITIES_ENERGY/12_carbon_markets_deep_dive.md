---
title: "22.12 — Carbon Markets in Depth: EU ETS, Compliance, and Price Dynamics"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/22_COMMODITIES_ENERGY/12_carbon_markets_deep_dive.md
document_type: document
last_reviewed: 2026-11-30
---
# 22.12 — Carbon Markets in Depth: EU ETS, Compliance, and Price Dynamics

## 1. Emissions Trading as a Commodity Market

Carbon allowances are now a major traded commodity: the EU ETS alone
represents ~€80 billion/year in allowance value, and global carbon markets
traded ~13 billion tonnes CO₂e in 2023. Unlike physical commodities,
carbon allowances are pure regulatory constructs — their value derives
entirely from the obligation to surrender them for emissions. This chapter
develops the economics of cap-and-trade systems, allowance price dynamics,
hedging and compliance strategies, and links between carbon and energy
markets.

## 2. Cap-and-Trade Mechanics

### 2.1 The EU ETS design

The EU Emissions Trading System (Phase 4, 2021–2030):

- **Cap:** Total emissions capped at ~1.2 billion tonnes CO₂e/year,
  declining ~4.3%/year linearly (Linear Reduction Factor, rising to 4.4%
  under the 2023 revision).
- **Allocation:** ~57% auctioned, ~43% free allocation to trade-exposed
  industries (CBAM phase-in reduces free allocation for CBAM sectors
  2026–2034).
- **Compliance:** Covered installations must surrender allowances equal to
  verified emissions by 30 September each year; penalty €100/tCO₂e plus
  surrender obligation.
- **Market Stability Reserve (MSR):** Since 2019, allowances are placed
  in/withdrawn from a reserve based on the Total Number of Allowances in
  Circulation (TNAC); intake rate 24% of TNAC when TNAC > 833 Mt.

### 2.2 Other systems

- **California Cap-and-Trade:** ~80% coverage of state emissions; linkage
  with Québec since 2014; price containment via allowance price ceiling
  (~$65/tCO₂e in 2024, rising ~5%+inflation annually).
- **RGGI:** Nine Northeastern states; power-sector only; cost-containment
  reserve (CCR) price floor ~$2.5–7/tCO₂e.
- **China ETS:** Power sector, ~4.5 billion tonnes — largest by volume,
  lowest price (~¥50–100/tCO₂e).
- **UK ETS:** Post-Brexit UK system, similar to EU design.
- **Korea ETS, New Zealand ETS, Switzerland ETS:** Smaller systems with
  varying designs.

## 3. Carbon Price Dynamics

### 3.1 Fundamental drivers

- **Power sector fuel switching:** When gas is expensive relative to coal,
  generators burn more coal → higher emissions → higher allowance demand
  → higher carbon prices. This is the dominant short-run driver: EU carbon
  prices correlate strongly with the **clean dark spread** (power price
  minus coal cost) inverted — i.e., with coal's competitiveness.
- **Industrial output:** Cement, steel, chemicals emissions track GDP.
- **Policy tightening:** Faster cap decline, MSR intake, CBAM phase-out of
  free allocation → structural price support.
- **Speculative positioning:** Financial investors hold ~10–20% of EUAs;
  positioning swings amplify price moves.

### 3.2 Empirical regularities

- **EU ETS price history:** €7–8/tCO₂e (2018) → €30–50 (2021 energy crisis)
  → €80–100 (2023). Driven by gas price spikes forcing coal burn and
  accelerated cap tightening.
- **Volatility:** Daily vol ~2–3%; annualized ~30–50%; spikes during
  energy crises (Feb 2022, Aug 2022).
- **Correlation with energy:** Strong positive correlation with TTF gas
  and power prices; negative correlation with coal prices.

### 3.3 Carbon as a macro factor

Carbon prices are increasingly a systematic risk factor:

- **Equity sectors:** Utilities, airlines, cement, steel, autos face
  carbon costs; low-carbon sectors benefit.
- **Sovereign risk:** High-emission economies face larger adjustment costs.
- **Inflation:** Carbon costs pass through to power and industrial prices.

## 4. Carbon Trading Strategies

### 4.1 Compliance trading

Covered entities manage allowance positions to minimize cost:

- **Hedge forward:** Buy allowances forward to lock in compliance costs.
- **Banking/borrowing:** Save allowances for future compliance (banking
  is unlimited within a phase).
- **Offset use:** Limited use of certified offsets (CDM/JI credits phase
  out post-2020 in EU ETS).

### 4.2 Speculation and relative value

- **Directional trades:** Long/short EUA futures on policy and energy views.
- **Calendar spreads:** Trade EUA Dec vs spot (Dec is the most liquid).
- **Cross-market:** EU-UK, EU-California spreads (weakly linked).
- **Carbon-energy spreads:** Long EUA/short TTF when expecting fuel
  switching; short EUA/long TTF when expecting gas abundance.

### 4.3 Carbon-linked financial products

- **EUA futures/options:** ICE Futures Europe (EUA Dec futures ~5M
  contracts/year), EEX.
- **Carbon ETFs:** KEUA, GRN (small, tracking EUA spot).
- **Green bonds:** Finance emissions-reducing projects; not carbon-price
  instruments per se but linked to decarbonization.

## 5. CBAM and the Future of Carbon Pricing

### 5.1 Carbon Border Adjustment Mechanism

The EU CBAM (transitional 2023–2025, definitive 2026+) applies a carbon
cost to imports of cement, iron/steel, aluminum, fertilizers, electricity,
and hydrogen — leveling the playing field between EU producers (paying
EUA costs) and foreign producers (potentially lower carbon costs).

**Implications:**

- **Trade diversion** — importers shift to lower-carbon or CBAM-exempt
  sources.
- **Carbon leakage mitigation** — reduces incentive to relocate production.
- **Global carbon pricing pressure** — trading partners adopt carbon
  pricing or face CBAM costs.

### 5.2 Voluntary carbon markets

Separate from compliance markets:

- **Credits:** Verified emissions reductions (VCS, Gold Standard).
- **Prices:** $5–30/tCO₂e (highly variable, quality concerns).
- **Buyers:** Corporates with net-zero commitments.
- **Criticisms:** Additionality questions, double counting, quality
  verification challenges.

## 6. Worked Example: Fuel Switching and Carbon Price

**Scenario:** EU power market, winter 2024.

**Prices:**

- TTF gas: €35/MWh
- API2 coal: €12/MWh
- EUA: €85/tCO₂e
- Power price: €90/MWh

**Clean dark spread (coal generation margin):**

$$\text{CDS} = \text{Power} - \text{Coal Cost} - \text{Carbon Cost}.$$

Coal emission factor ~0.95 tCO₂e/MWh → carbon cost = 0.95 × 85 = €81/MWh.

$$\text{CDS} = 90 - 12 - 81 = -\$3/MWh \text{ (negative — coal uneconomic)}.$$

**Clean spark spread (gas):**

Gas emission factor ~0.35 tCO₂e/MWh → carbon cost = 0.35 × 85 = €30/MWh.
Heat rate ~7.5 MWh_th/MWh_e, gas price €35/MWh_th → fuel cost = €35 × 7.5/3.6
≈ €73/MWh... (simplified: gas variable cost ≈ €75/MWh).

$$\text{CSS} = 90 - 75 - 30 = -\$15/MWh \text{ (also negative)}.$$

**Interpretation:** At €90/MWh power and these fuel/carbon prices, both
coal and gas are marginal; the market clears at the bid of the last needed
unit — likely renewables + nuclear setting the floor, with gas/coal
providing peaking. If power rises to €120, gas becomes economic and sets
the marginal price; carbon cost is embedded in that price.

## 7. Key References

- European Commission, EU ETS Directive (2003/87/EC) and revisions.
- ICAP (International Carbon Action Partnership) ETS status reports.
- World Bank Carbon Pricing Dashboard.
- EEX and ICE EUA futures data.
- Böhringer, C. et al., "The EU ETS: A Critical Appraisal," *Energy
  Economics* (various).
- NGFS (Network for Greening the Financial System) climate scenarios.
