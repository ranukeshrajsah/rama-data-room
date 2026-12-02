---
title: "22.11 — Commodity Value Chains, Basis Trading, and Crack Spreads"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/22_COMMODITIES_ENERGY/11_value_chain_spreads.md
document_type: document
last_reviewed: 2026-11-30
worked_example: "WTI futures at $75, local Cushing cash at $72"
---
# 22.11 — Commodity Value Chains, Basis Trading, and Crack Spreads

## 1. The Physical-Commercial Interface

Commodity markets are not purely financial: behind every futures contract
is a physical supply chain — wells, mines, farms, refineries, pipelines,
ports, and end users. The interface between physical and paper markets —
the **basis** (cash price minus futures price), **crack spreads** (refining
margins), and **calendar spreads** — is where much of the trading
opportunity and risk resides. This chapter covers basis trading, crack
and crush spreads, the economics of commodity logistics, and how physical
traders arbitrage paper-physical dislocations.

## 2. The Basis

### 2.1 Definition

The **basis** is the difference between the local cash (spot) price and
the futures price for the same commodity:

$$\text{Basis} = S_{\text{local}} - F_{\text{delivery}}.$$

Basis reflects transportation costs, quality differences, and local
supply-demand conditions. A negative basis (local price below futures)
means local oversupply or high transport costs; positive basis means local
scarcity.

### 2.2 Basis trading

**Long basis (long cash, short futures):**

- Buy physical commodity locally.
- Sell futures to hedge.
- Profit if basis narrows (local price rises relative to futures).

**Short basis (short cash, long futures):**

- Sell physical commodity forward.
- Buy futures to hedge.
- Profit if basis widens.

**Worked example:** WTI futures at $75, local Cushing cash at $72
(negative basis of -$3 due to storage glut). Trader buys physical at $72,
sells futures at $75 → locks in $3/bbl margin if basis converges at
delivery. If basis stays -$3, the hedge loses $3 — basis risk remains.

### 2.3 Basis convergence

At futures expiry, the futures price converges to the delivery-point cash
price — basis goes to zero *at the delivery location*, but not necessarily
at the trader's location. Basis risk is the residual risk that local
conditions diverge from delivery-point conditions.

## 3. Crack Spreads (Petroleum)

### 3.1 Definition

The **crack spread** is the margin a refiner earns from converting crude
oil into products:

$$\text{Crack Spread} = \text{Product Value} - \text{Crude Cost}.$$

The standard **3-2-1 crack spread** (NYMEX):

$$\text{3-2-1} = 2 \times \text{Gasoline} + 1 \times \text{Heating Oil}
- 3 \times \text{Crude Oil}.$$

(3 barrels of crude → 2 barrels gasoline + 1 barrel distillate; the "3-2-1"
reflects typical refinery yield.)

### 2.2 Trading crack spreads

- **Long crack spread:** Buy crude futures, sell product futures — profits
  if refining margins widen.
- **Short crack spread:** Sell crude futures, buy product futures — profits
  if margins narrow (refinery outages, demand destruction).

**Worked example:** WTI at $75, RBOB gasoline at $2.30/gal, heating oil at
$2.40/gal. Crack spread = $(2 \times 2.30 + 2.40) - 3 \times 75/42
= 6.95 - 5.36 = \$1.59/gal ≈ \$67/bbl$ margin — strong refining economics.

### 2.3 Crack spread drivers

- **Seasonal demand** — gasoline in summer (driving season), distillate in
  winter (heating).
- **Refinery outages** — unplanned downtime tightens product supply →
  crack spreads widen.
- **Crude differentials** — heavy/sour crudes are cheaper → higher margins
  for complex refineries.
- **Biofuel mandates** — RIN costs affect gasoline economics.

## 4. Crush Spreads (Oilseeds)

### 4.1 Definition

The **crush spread** is the margin from processing oilseeds into meal and
oil:

$$\text{Crush} = \text{Meal Value} + \text{Oil Value} - \text{Bean Cost}.$$

For soybeans: 1 bushel (60 lb) → ~47 lb meal + ~11 lb oil + ~2 lb waste.

### 4.2 Trading crush spreads

- **Long crush:** Buy bean futures, sell meal and oil futures — profits if
  crush margin widens.
- **Short crush:** Sell bean futures, buy meal and oil futures — profits
  if margins narrow.

**Worked example:** Soybeans $12/bu, meal $350/ton, oil $0.50/lb.
Crush value = $(47/2000) \times 350 + (11/2000) \times 0.50 \times 2000
- 12 = 8.23 + 5.50 - 12 = \$1.73/bu$ — modest margin.

### 4.3 Crush drivers

- **Meal demand** — animal feed (poultry, pork, dairy).
- **Oil demand** — food, biodiesel.
- **Export demand** — China soybean imports.
- **Crush capacity** — US crush capacity ~2.3 billion bushels/year.

## 5. Calendar Spreads and Inter-Commodity Spreads

### 5.1 Calendar spreads

Long one maturity, short another:

- **Bull spread (long far, short near):** Profits if curve steepens or
  far month outperforms.
- **Bear spread (long near, short far):** Profits if curve flattens or
  near month outperforms.

**Example:** WTI in steep backwardation (near $80, far $70). Long Dec,
short Jun spread profits if backwardation steepens or Dec outperforms.

### 5.2 Inter-commodity spreads

Trade relative value between related commodities:

- **Brent-WTI:** Reflects US export constraints/pipeline capacity.
- **HO-RBOB:** Heating oil vs gasoline — seasonal demand shifts.
- **Gold-silver ratio:** Mean-reverting precious metals spread.
- **Corn-wheat:** Feed vs food grain substitution.
- **Soybean complex:** Beans-meal-oil crush relationships.

## 6. The Economics of Commodity Logistics

### 6.1 Storage economics

Storage is the key physical margin:

- **Storage cost:** $0.05–0.50/bbl/month for crude; $0.02–0.10/bu/month
  for grains.
- **Storage capacity:** Cushing ~76M barrels; US total ~700M barrels.
- **Convenience yield:** Value of having inventory available — embedded
  in futures curve (see 22.01).

### 6.2 Transportation economics

- **Pipeline tariffs:** $1–5/bbl for long-haul crude.
- **Rail costs:** $10–20/bbl for Bakken to coast.
- **Tanker rates:** VLCC $30k–150k/day; product tankers $10k–50k/day.
- **Barge costs:** $5–15/bbl for inland waterway.

### 6.3 Quality differentials

Crude oil quality (API gravity, sulfur content) affects pricing:

- **Light sweet:** Higher value (more gasoline/diesel yield).
- **Heavy sour:** Lower value, but complex refineries can process.
- **Differentials:** WTI vs LLS, Brent vs Forties, Urals vs Brent.

## 7. Paper-Physical Arbitrage

### 7.1 The arbitrage mechanism

When paper prices diverge from physical fundamentals:

- **Paper > physical:** Short futures, buy physical → deliver against
  short futures at expiry.
- **Physical > paper:** Long futures, sell physical forward → buy back
  futures at expiry.

**Example (March 2020):** WTI May futures went negative (-$37/bbl) because
Cushing storage was full and longs couldn't take delivery. Physical traders
with storage capacity bought futures at negative prices and stored oil —
riskless profit if they could store.

### 7.2 Constraints on arbitrage

- **Storage capacity** — finite; when full, arbitrage stops.
- **Delivery specifications** — must meet exchange delivery standards.
- **Capital requirements** — large positions need significant margin.
- **Logistics** — physical delivery requires transport, quality control.

## 8. Worked Example: Crack Spread Trade

**Scenario:** NYMEX crack spread at $25/bbl, historically low (5th percentile).

**Trade:** Long crack spread — buy WTI futures, sell RBOB and HO futures
in 3:2:1 ratio.

**Position:** $30M notional.

**Outcomes:**

- **Crack widens to $40:** Profit = $15/bbl × 400,000 bbl = $6M.
- **Crack narrows to $15:** Loss = -$10/bbl × 400,000 bbl = -$4M.
- **Crack unchanged:** No gain/loss.

**Catalysts:** Refinery outages (planned/unplanned), seasonal demand
shift, crude differential widening.

## 9. Key References

- EIA (Energy Information Administration) crack spread data.
- CME crack spread futures specifications.
- CBOT soybean complex contract specifications.
- Cushing storage data (EIA weekly petroleum status report).
- *Commodity Trading Manual* (Chicago Board of Trade).
