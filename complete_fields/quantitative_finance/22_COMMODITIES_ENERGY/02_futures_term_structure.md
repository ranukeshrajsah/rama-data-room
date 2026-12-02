---
title: "22.02 — Commodity Futures Term Structure: Contango, Backwardation, and Roll Yield"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/22_COMMODITIES_ENERGY/02_futures_term_structure.md
document_type: document
last_reviewed: 2026-11-30
key_insight: "The term structure is not about expected spot prices —"
---
# 22.02 — Commodity Futures Term Structure: Contango, Backwardation, and Roll Yield

## 1. The Term Structure of Commodity Futures

Unlike financial futures (which reflect expected spot prices plus cost of
carry), commodity futures term structures reflect the complex interaction
of storage costs, convenience yields, inventory levels, and expected future
supply-demand conditions. The shape of the futures curve — contango
(upward-sloping) or backwardation (downward-sloping) — has profound
implications for investors, hedgers, and speculators.

This chapter examines the determinants of commodity futures term structure,
the concept of roll yield, the performance of futures-based indices, and
strategies for navigating term structure dynamics.

## 2. Contango vs Backwardation

### 2.1 Definitions

- **Contango:** Futures prices increase with maturity ($F(T_1) < F(T_2)$ for
  $T_1 < T_2$). The curve slopes upward.
- **Backwardation:** Futures prices decrease with maturity ($F(T_1) > F(T_2)$).
  The curve slopes downward.
- **Flat:** Futures prices approximately equal across maturities.

### 2.2 Determinants

The term structure is determined by:

$$F(0,T) = S_0 e^{(r + u - y)T},$$

where $r$ is the risk-free rate, $u$ storage cost, and $y$ convenience yield.

- **Contango** when $r + u > y$: storage costs exceed convenience yield.
- **Backwardation** when $y > r + u$: convenience yield exceeds storage costs.

**Key insight:** The term structure is not about expected spot prices —
it's about the cost of carry (storage + financing) versus the benefit of
holding the physical commodity (convenience yield).

### 2.3 Seasonal patterns

Many commodities exhibit seasonal term structure:

- **Energy:** Backwardated in winter (high demand), contango in summer
  (low demand, high storage).
- **Agriculture:** Backwardated pre-harvest (scarcity), contango
  post-harvest (abundance).
- **Metals:** Generally contango (low storage costs, abundant supply).

## 3. Roll Yield

### 3.1 Definition

**Roll yield** is the return from rolling futures positions from expiring
contracts to longer-dated contracts. It is the difference between the
futures return and the spot return:

$$\text{Roll Yield} = \text{Futures Return} - \text{Spot Return}.$$

When a futures contract approaches expiry, the investor must roll to the
next contract. The roll yield depends on the term structure:

- **Contango:** Futures prices rise with maturity → rolling from near to
  far contract means buying at a higher price → **negative roll yield**.
- **Backwardation:** Futures prices fall with maturity → rolling from
  near to far contract means buying at a lower price → **positive roll
  yield**.

### 3.2 Roll yield formula

For a commodity with spot price $S$ and futures curve $F(T)$, the roll
yield over period $[t, t+\Delta t]$ is approximately:

$$\text{Roll Yield} \approx \frac{F(t, T_2) - F(t, T_1)}{F(t, T_1)}
\times \frac{\Delta t}{T_2 - T_1},$$

where $T_1$ is the near contract maturity and $T_2$ is the far contract.

**Worked example:** Suppose WTI crude oil:

- Spot: $\$80/bbl
- 1-month futures: $\$79/bbl
- 2-month futures: $\$78/bbl
- Backwardation of $1/bbl per month.

Rolling from 1-month to 2-month contract: buy at $\$78$ instead of $\$79$ →
**positive roll yield of $1/79 = 1.27\%$ per month**.

### 3.3 Roll yield and total return

Total return of a futures-based investment:

$$\text{Total Return} = \text{Spot Return} + \text{Roll Yield} + \text{Collateral Return}.$$

- **Spot return:** Change in spot price.
- **Roll yield:** Return from rolling futures.
- **Collateral return:** Return on margin/collateral (typically T-bill rate).

For most commodities, roll yield is the dominant component over long
periods — spot returns are small compared to roll yield for backwardated
commodities.

## 4. Futures-Based Indices and Roll Yield

### 4.1 GSCI and BCOM

Major commodity indices use futures:

- **GSCI (S&P GSCI):** Production-weighted, rolls futures monthly.
- **BCOM (Bloomberg Commodity Index):** Equal-weighted, rolls futures.

Both suffer from roll yield drag in contango and benefit in backwardation.

### 4.2 Roll yield performance

**Historical evidence:**

- **GSCI (1970–2020):** ~3% annualized return vs ~7% spot return — roll
  yield drag of ~4% per year due to contango.
- **Energy:** High roll yield volatility — large positive in backwardation,
  large negative in contango.
- **Agriculture:** Seasonal roll yield patterns.
- **Metals:** Generally negative roll yield (contango).

### 4.3 Optimized roll strategies

To mitigate roll yield drag:

- **Roll at optimal time** — roll when curve is most favorable.
- **Spread positions** — long near, short far (calendar spreads).
- **Dynamic allocation** — weight by term structure signal.
- **Alternative indices** — use optimized roll strategies (e.g., BNP
  Paribas Optimum Yield).

## 5. Term Structure Strategies

### 5.1 Calendar spreads

Trade the term structure directly:

- **Long spread:** Long near, short far — profits from backwardation
  steepening.
- **Short spread:** Short near, long far — profits from contango steepening.

**Example:** If WTI curve is in backwardation and you expect it to
steepen, buy 1-month futures, sell 2-month futures.

### 5.2 Curve trading

Trade relative value across the curve:

- **Butterfly spreads** — long wings, short belly.
- **Condors** — long wings, short body.
- **Curve steepeners/flatteners** — long/short different maturities.

### 5.3 Roll yield harvesting

Systematically harvest positive roll yield:

- **Long backwardated commodities** — energy in backwardation.
- **Short contangoed commodities** — agriculture in contango.
- **Dynamic allocation** — rotate based on term structure signals.

**Risk:** Roll yield can reverse quickly; position sizing and stop-losses
are essential.

## 6. Term Structure Dynamics

### 6.1 Drivers of term structure changes

- **Inventory changes** — low inventories → backwardation; high → contango.
- **Seasonal demand** — winter energy demand, harvest cycles.
- **Supply shocks** — OPEC cuts, weather events, geopolitical risks.
- **Storage capacity** — when storage fills, contango steepens.
- **Speculative positioning** — large speculative positions can distort
  the curve.

### 6.2 Term structure as a signal

The term structure contains information about:

- **Future supply-demand** — backwardation signals scarcity; contango
  signals abundance.
- **Inventory levels** — steep backwardation = very low inventories.
- **Market expectations** — curve shape reflects expected future prices.

**Trading signal:** Backwardation → bullish for spot; contango → bearish.

## 7. Worked Example: Roll Yield Calculation

**Scenario:** Investor holds $10M in WTI crude oil futures.

**Current positions:**

- Long 10,000 barrels of 1-month futures at $79/bbl = $790k notional.
- Margin: $790k (100% margin for simplicity).

**After 1 month:** 1-month futures expire at $80/bbl (spot rose $1).

**Roll to 2-month futures:** 2-month futures now at $78/bbl (was $77).

**Roll yield:** Buy 10,000 barrels at $78 instead of $79 → save $10k.

**Total return:**

- Spot return: $80 - $79 = $1/bbl × 10,000 = $10k.
- Roll yield: $79 - $78 = $1/bbl × 10,000 = $10k.
- **Total:** $20k on $790k = 2.53% for the month.

**Key insight:** In backwardation, roll yield adds to spot returns.

## 8. Key References

- Gorton, G. and Rouwenhorst, K. G., "Facts and Fantasies about Commodity
  Futures," *Financial Analysts Journal* 62(2), 2006.
- Erb, C. B. and Harvey, C. R., "The Strategic and Tactical Value of
  Commodity Futures," *Financial Analysts Journal* 62(2), 2006.
- Kat, H. M. and Oomen, R. A., "What Every Investor Should Know About
  Commodity Futures," *Financial Analysts Journal* 63(3), 2007.
- Working, H., "The Theory of Price of Storage," *American Economic
  Review* 39(6), 1949.
- S&P GSCI methodology; Bloomberg Commodity Index methodology.
