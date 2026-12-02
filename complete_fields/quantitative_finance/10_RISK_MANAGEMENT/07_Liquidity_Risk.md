---
title: "07 — Liquidity Risk: Funding, Market, and Regulatory Metrics"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/10_RISK_MANAGEMENT/07_Liquidity_Risk.md
document_type: document
last_reviewed: 2026-11-30
---
# 07 — Liquidity Risk: Funding, Market, and Regulatory Metrics

## 7.1 The Two Faces of Liquidity Risk

Liquidity risk has two distinct dimensions that are often conflated:

**Funding liquidity risk** is the risk that the institution cannot meet its
short-term obligations — cannot roll over debt, cannot meet margin calls,
cannot repay depositors — even if it is solvent in the mark-to-market sense.
It is a *cash-flow timing* problem: assets may be worth more than liabilities
in liquidation value, but the cash arrives too late.

**Market liquidity risk** is the risk that the institution cannot exit or
enter positions at reasonable prices — that selling a position moves the
price against it, or that no buyer exists at any price within the required
horizon. It is a *price impact* problem: the asset's liquidation value is
less than its mark-to-market value.

The 2008 crisis demonstrated their interaction: funding stress forced
fire sales, which destroyed market liquidity, which triggered more funding
stress — a liquidity spiral. Modern risk management treats them jointly
because the binding constraint is usually the interaction, not either alone.


## 7.2 Measuring Market Liquidity

### 7.2.1 Bid-ask spread and effective spread

The simplest measure is the quoted or effective bid-ask spread:

$$\text{Effective spread} = 2\,|\log P_t - \log M_t|,$$

where $P_t$ is the transaction price and $M_t$ is the midpoint. For a
portfolio, liquidity cost is $\sum_i w_i \times \text{spread}_i$ — but this
ignores that the firm's own trading moves the price (market impact).

### 7.2.2 Market impact and the square-root law

The standard model for market impact is the **square-root law**: the
permanent price impact of a metaorder of size $Q$ is

$$I(Q) \approx Y \cdot \sigma \cdot \sqrt{\frac{Q}{V}},$$

where $\sigma$ is daily volatility, $V$ is daily volume, and $Y \approx 0.5$–$1$
is a calibration constant (Almgren et al. 2005; see also 13 for the
microstructure derivation). The square-root scaling — impact grows with
$\sqrt{Q/V}$, not linearly — reflects that large orders are split and
executed over time, and that liquidity is replenished. For a portfolio
liquidation, the total impact cost is approximately

$$\text{Impact cost} \approx \sum_i Y_i \sigma_i \sqrt{\frac{Q_i}{V_i}}
\times Q_i,$$

which is the foundation of liquidity-adjusted VaR (LaVaR) and of
optimal-execution models (05/13).

### 7.2.3 Amihud illiquidity

For assets without continuous quotes, the Amihud (2002) measure is standard:

$$\text{ILLIQ}_i = \frac{1}{D}\sum_{d=1}^D \frac{|r_{i,d}|}{\text{DollarVol}_{i,d}},$$

— the average absolute return per dollar of volume. High ILLIQ means small
trades move prices a lot. It is widely used for equities, bonds, and
crypto, and is the basis for many liquidity risk factors in academic and
proprietary models.

### 7.2.4 Liquidity-adjusted VaR (LaVaR)

LaVaR augments market-risk VaR with a liquidity-risk premium:

$$\text{LaVaR} = \text{VaR} + \text{Liquidity risk premium},$$

where the premium is typically the expected cost of liquidating the
portfolio over a stressed horizon — computed from bid-ask spreads,
market-impact models, and liquidation-horizon assumptions. For a portfolio
of $N$ positions with total value $V$, a common approximation:

$$\text{LaVaR}_\alpha \approx z_\alpha \sigma_V + \text{Impact}(V_{\text{liq}}),$$

where $V_{\text{liq}}$ is the portion of the portfolio that cannot be
liquidated within the horizon at acceptable cost. FRTB operationalizes
this through liquidity horizons (06): positions that cannot be exited in
10 days get charged at 20, 40, 60, or 120 days, effectively building
liquidity cost into capital.

## 7.3 Funding Liquidity and the LCR

The **Liquidity Coverage Ratio (LCR)**, introduced in Basel III (2013),
requires banks to hold enough High-Quality Liquid Assets (HQLA) to cover
net cash outflows over a 30-day stress horizon:

$$\text{LCR} = \frac{\text{HQLA}}{\text{Net cash outflows}_{30d}} \ge 100\%.$$

HQLA is tiered: Level 1 (central bank reserves, sovereign bonds of the
highest-rated issuers) counts at 0% haircut; Level 2A (sovereign bonds of
lower-rated issuers, covered bonds) at 15% haircut; Level 2B (corporate
bonds, equities, REITs) at 25–50% haircut. Net outflows include runoff
assumptions for deposits (e.g., 5–10% of stable retail deposits, 100% of
wholesale funding), contingent liabilities (undrawn credit lines at 10–50%
runoff), and contractual obligations.

The LCR is a *stock* measure — it says nothing about funding beyond 30
days. The **Net Stable Funding Ratio (NSFR)** complements it:

$$\text{NSFR} = \frac{\text{Available stable funding}}{\text{Required stable
funding}} \ge 100\%,$$

where stable funding (capital, long-term deposits, secured funding) must
cover the portion of assets that cannot be easily liquidated or refinanced
(retail deposits, loans >1 year, illiquid securities). The NSFR is a
*maturity-mismatch* measure — it ensures the bank's funding structure is
broadly matched to its asset liquidity profile.

## 7.4 The Liquidity Spiral and Fire Sales

The canonical model of liquidity crisis dynamics is the **Brunnermeier–
Pedersen (2009) liquidity spiral**: margins and haircuts are increasing
functions of volatility and market liquidity. A negative shock raises
volatility → margins rise → leveraged institutions must sell assets →
prices fall and market liquidity falls → margins rise further → more
selling. The spiral is self-reinforcing and can be triggered by a shock
that would be innocuous in a frictionless market.

The policy implication is that liquidity risk cannot be managed by
holding more capital alone — the binding constraint is often the *speed*
of asset liquidation and the *procyclicality* of margin. This is why
post-2008 regulation introduced countercyclical capital buffers (CCyB),
liquidity coverage requirements, and central bank facilities (discount
window, standing repo) that break the spiral by providing liquidity when
private markets freeze.

## 7.5 Internal Liquidity Stress Testing

Banks run internal liquidity stress tests that go beyond the LCR's 30-day
horizon: typically 3–12 month scenarios covering (i) idiosyncratic stress
(deposit run on the bank), (ii) market-wide stress (2008-style freeze), and
(iii) combined stress. The output is a survival horizon — how long the
bank can meet obligations under the scenario — and a funding-gap profile
over time.

Key design choices:

- **Horizon**: longer horizons capture slow-burn risks (commercial real
  estate losses, funding rollover) that 30-day LCR misses.
- **Deposit behavior**: assumptions about deposit stickiness are critical
  and often the most uncertain input; conservative assumptions (all
  wholesale funding rolls at 0%, retail deposits run at 10–20%) are
  standard but may overstate risk.
- **Contingent liquidity**: central bank facilities, collateral
  transformations (repo of HQLA), and asset sales are typically modeled
  as available but at stressed prices.
- **Reverse stress**: what deposit outflow or funding cost would cause
  failure? This is the liquidity analogue of reverse stress testing
  (03).

## 7.6 Liquidity Risk in Asset Management and Trading

For non-bank institutions, liquidity risk takes different forms:

- **Mutual funds and ETFs**: daily liquidity promises against potentially
  illiquid holdings create first-mover advantage — the 2020 "dash for
  cash" saw bond ETFs trade at discounts to NAV when authorized
  participants could not keep up with redemptions. This is a structural
  liquidity mismatch analogous to bank fractional reserve.
- **Hedge funds**: lock-ups, gates, and side pockets are contractual
  liquidity management tools; the risk is that they fail when needed
  (gates can be overridden by investor pressure, and side pockets
  crystallize losses).
- **Trading desks**: position-level liquidity risk — the cost of
  unwinding under stress — is captured by liquidation-horizon-adjusted
  VaR/ES (FRTB) and by market-impact models in execution algorithms.

## 7.7 Practical Metrics for Portfolio Managers

For a portfolio manager, liquidity risk is primarily a *liquidation cost*
problem. The practical toolkit:

1. **Days-to-liquidate**: for each position, estimate the number of days
   to exit at acceptable cost using $Q/V$ ratios and impact models. A
   position requiring >5 days to exit is a liquidity risk; >20 days is
   a concentration risk.
2. **Liquidity-adjusted VaR**: add expected liquidation cost to VaR;
   this is the number that matters for capital allocation and limit
   setting.
3. **Stressed bid-ask**: use crisis-period spreads, not calm-period
   averages; 2008 spreads were 10–50× normal levels.
4. **Funding dependency**: what fraction of the portfolio is funded by
   short-term repo or margin? High dependency = high rollover risk.
5. **Redemption/liquidity mismatch**: for funds, compare investor
   redemption terms (daily, weekly, monthly) to asset liquidity; mismatches
   are the primary source of fire-sale risk.

## 7.8 References

- Basel Committee, *Basel III: A global regulatory framework for more
  resilient banks and banking systems*, 2010; *Liquidity Coverage Ratio
  and Net Stable Funding Ratio*, 2013.
- Brunnermeier & Pedersen, "Market liquidity and funding liquidity",
  *Review of Financial Studies* 22(6), 2009.
- Amihud, "Illiquidity and stock returns: cross-section and time-series
  effects", *Journal of Financial Markets* 5(1), 2002.
- Almgren, Thum, Hauptmann, Li, "Direct estimation of equity market
  impact", *Risk* 18(7), 2005.
- Acharya, Pedersen, Philippon, Richardson, "Measuring systemic risk",
  *Review of Financial Studies* 30(1), 2017 (SRISK measure).
