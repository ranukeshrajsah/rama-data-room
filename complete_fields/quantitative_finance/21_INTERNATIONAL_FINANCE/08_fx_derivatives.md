---
title: "21.08 — Currency Swaps, Forwards, and the Cross-Currency Basis"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/21_INTERNATIONAL_FINANCE/08_fx_derivatives.md
document_type: document
last_reviewed: 2026-11-30
---
# 21.08 — Currency Swaps, Forwards, and the Cross-Currency Basis

## 1. FX Derivatives: The Infrastructure of International Finance

Foreign exchange derivatives — forwards, futures, swaps, and options — are
the largest derivatives market in the world (~$7.5 trillion/day turnover,
BIS 2022), far exceeding equity and interest-rate derivatives. They serve
three functions: hedging currency risk, speculating on exchange rate
movements, and intermediating cross-border funding. The pricing of these
instruments is governed by covered interest parity (CIP), but post-2008
CIP deviations have created a rich literature on the cross-currency basis
and its role as a measure of dollar funding liquidity.

This chapter covers the mechanics and pricing of FX forwards, futures, and
swaps; the cross-currency basis and its determinants; and the role of FX
derivatives in global financial intermediation.

## 2. FX Forwards

### 2.1 Mechanics

An FX forward is an agreement to exchange one currency for another at a
pre-agreed rate $F$ on a future date $T$. Unlike futures, forwards are
over-the-counter (OTC), customized, and carry counterparty risk.

**Payoff at maturity** for a long position (buying foreign currency forward):

$$\text{Payoff} = N \times (S_T - F) \times \text{units},$$

where $N$ is the notional in domestic currency, $S_T$ the spot rate at
maturity, and $F$ the contracted forward rate.

### 2.2 Pricing via CIP

Under covered interest parity, the no-arbitrage forward is:

$$F = S \frac{1 + i_{\text{dom}}}{1 + i_{\text{for}}}$$

with continuously compounded rates and maturity $T$:

$$F = S e^{(r_{\text{dom}} - r_{\text{for}})T}.$$

The forward premium $(F - S)/S$ equals the interest differential — the
higher-yield currency trades at a forward discount.

**Worked example.** $S = 1.10$ USD/EUR, $r_{\text{USD}} = 5\%$,
$r_{\text{EUR}} = 3\%$, $T = 1$ year. Then:

$$F = 1.10 \times e^{(0.05 - 0.03) \times 1} = 1.10 \times e^{0.02} = 1.1222.$$

A US investor buying EUR forward pays 1.1222 USD/EUR — the EUR is at a
forward premium reflecting lower European rates. If the spot rate at
maturity is 1.15, the investor gains $1.15 - 1.1222 = 0.0278$ USD per EUR.

### 2.3 Forward points

The **forward points** are $F - S$, quoted in pips. For the example above,
forward points = $+122$ pips (EUR at a forward premium of 122 pips over
spot). Forward points are determined by the interest differential and the
cross-currency basis:

$$F = S \left(1 + \frac{i_{\text{dom}} - i_{\text{for}} - b}{1 + i_{\text{for}}}\right),$$

where $b$ is the cross-currency basis (positive $b$ means the foreign
currency borrower pays extra).

## 3. FX Futures

### 3.1 Mechanics

FX futures are exchange-traded, standardized contracts with daily mark-to-
market, margin requirements, and central counterparty clearing. They trade
on CME, ICE, and other exchanges.

**Key differences from forwards:**

- **Standardized** — fixed contract sizes, maturity dates.
- **Cleared** — counterparty risk eliminated via CCP.
- **Margined** — daily settlement, margin calls.
- **Less flexible** — can't customize notional or maturity.

### 3.2 Pricing

Same no-arbitrage logic as forwards, but with the futures rate reflecting
daily margining (cost of carry differs slightly due to margin interest).
In practice, futures prices are very close to forward prices for liquid
pairs.

### 3.3 Market size

FX futures are much smaller than forwards/swaps (~$150B/day vs $7.5T/day
total FX derivatives), used mainly by speculators and hedgers who prefer
exchange-traded instruments.

## 4. FX Swaps

### 4.1 Mechanics

An FX swap is a simultaneous spot and forward transaction in opposite
directions:

- **Near leg:** Buy/sell currency A for currency B at spot rate $S$.
- **Far leg:** Sell/buy currency A for currency B at forward rate $F$.

The swap points $(F - S)$ are the price of the swap — they compensate for
the interest differential plus the cross-currency basis.

**Use cases:**

- **Rolling hedges** — extend existing forward hedges.
- **Funding** — borrow in one currency, lend in another.
- **Position management** — adjust currency exposure without changing
  underlying asset holdings.

### 4.2 The FX swap market

FX swaps are the largest segment of the FX derivatives market (~$3.8 trillion/
day, BIS 2022). They are the primary tool for:

- **Cross-currency funding** — banks and corporations borrow in foreign
  currency via FX swaps.
- **Hedging** — institutional investors hedge currency exposure via swaps.
- **Speculation** — relative value trades on interest differentials.

## 5. The Cross-Currency Basis

### 5.1 Definition

The **cross-currency basis** is the deviation of the FX swap-implied exchange
rate from CIP. It measures the cost of borrowing one currency against another:

$$b = \frac{1}{T} \ln\left(\frac{F^{\text{mkt}} / S}{F^{\text{CIP}} / S}\right)
= \frac{1}{T} \ln\left(\frac{F^{\text{mkt}}}{F^{\text{CIP}}}\right).$$

A positive basis means the foreign currency borrower pays extra; a negative
basis means the domestic currency borrower pays extra.

### 5.2 Post-2008 emergence

Pre-2008, the basis was near zero for major pairs. Post-2008, it became
large and persistent:

- **EUR/USD basis:** ~-20 to -60 bp (dollar borrowers pay extra).
- **JPY/USD basis:** ~-30 to -50 bp.
- **EM pairs:** can reach -200 to -500 bp during stress.

The basis widened dramatically during crises: 2008 (Lehman), 2011 (euro
crisis), 2015 (China devaluation), 2020 (COVID), 2022 (UK gilt crisis).

### 5.3 Determinants of the basis

The basis is determined by:

1. **Dollar funding demand** — non-US banks need dollars to fund dollar
   assets; the basis is the price of dollar liquidity.
2. **Balance sheet constraints** — post-GFC regulation (Basel III leverage
   ratio) limits dealer balance sheet, raising the cost of arbitrage.
3. **Credit risk** — counterparty risk in FX swaps.
4. **Regulatory constraints** — capital requirements, liquidity rules.
5. **Hedging demand** — institutional investors hedging foreign assets
   create demand for FX swaps.

### 5.4 The basis as a risk factor

The cross-currency basis is now recognized as a priced risk factor:

- **Lustig, Roussanov, and Verdelhan (2011)** — the basis is a priced
  factor in international asset pricing.
- **Du, Tepper, and Verdelhan (2018)** — CIP deviations reflect balance-sheet
  constraints and are countercyclical.
- **Borio, McCauley, and McGuire (2012)** — the basis measures dollar
  funding liquidity globally.

## 6. FX Derivatives in Global Financial Intermediation

### 6.1 The role of FX swaps in funding

Non-US banks (European, Japanese, emerging market) need dollars to fund
their dollar-denominated assets. They obtain dollars via:

1. **Direct dollar borrowing** — issue dollar bonds, borrow from money
   markets.
2. **FX swaps** — borrow foreign currency, swap into dollars.
3. **Repo markets** — use dollar assets as collateral.

The FX swap market is the largest source of dollar funding for non-US
banks — the "dollar funding gap" is bridged by FX swaps.

### 6.2 The dollar funding gap

The BIS estimates that non-US banks have ~$13 trillion in dollar liabilities
but only ~$7 trillion in dollar assets — a $6 trillion funding gap financed
by FX swaps, repos, and other instruments. This gap makes the global
financial system vulnerable to dollar funding stress.

### 6.3 The basis and financial stability

When the basis widens (dollar funding stress), it signals:

- **Banking sector stress** — banks can't access dollar funding cheaply.
- **Global risk-off** — investors flee to dollars.
- **Crisis risk** — basis spikes precede or accompany crises.

Central banks monitor the basis as an early warning indicator of financial
stress.

## 7. FX Options

### 7.1 Mechanics

FX options give the holder the right (not obligation) to exchange currencies
at a pre-agreed rate. Types:

- **Vanilla options** — standard calls and puts.
- **Barrier options** — knock-in/knock-out features.
- **Digital options** — fixed payoff if condition met.
- **Exotic options** — Asian, lookback, basket.

### 7.2 Pricing

FX options are priced using Garman–Kohlhagen model (Black-Scholes adapted
for FX):

$$C = S e^{-r_f T} N(d_1) - K e^{-r_d T} N(d_2),$$

where $r_f$ is the foreign interest rate, $r_d$ the domestic rate, and
$d_1, d_2$ are the standard Black-Scholes terms with $S$ as spot and $K$
as strike.

### 7.3 Market size

FX options are ~$300B/day turnover — smaller than forwards/swaps but
significant for hedging and speculation.

## 8. Worked Example: FX Swap Pricing

**Scenario:** A European bank needs $100M for 3 months. It has €90M and
wants to borrow dollars via FX swap.

**Given:**
- Spot: $S = 1.10$ USD/EUR
- USD 3-month rate: $r_{\text{USD}} = 5.5\%$
- EUR 3-month rate: $r_{\text{EUR}} = 3.0\%$
- Basis: $b = -30$ bp (dollar borrowers pay extra)
- Notional: $100M USD ≈ €90.9M

**Step 1: Compute CIP forward**

$$F_{\text{CIP}} = 1.10 \times e^{(0.055 - 0.030) \times 0.25} = 1.10 \times e^{0.00625} = 1.1069.$$

**Step 2: Adjust for basis**

The basis means the dollar borrower pays extra. The market forward is:

$$F_{\text{mkt}} = F_{\text{CIP}} \times e^{b \times T} = 1.1069 \times e^{-0.003 \times 0.25} = 1.1069 \times 0.99925 = 1.1061.$$

**Step 3: Execute swap**

- Near leg: Bank lends €90.9M, receives $100M (spot).
- Far leg (3 months): Bank repays $100M, receives €90.9M × (1.1061/1.10)
  = €91.4M.

**Effective cost:** The bank pays $(91.4 - 90.9) / 90.9 = 0.55\%$ for 3
months = $2.2\%$ annualized — the USD rate (5.5%) minus the EUR rate (3.0%)
plus the basis (-30 bp) gives an effective dollar borrowing cost of ~5.2%.

## 9. Key References

- BIS Triennial Central Bank Survey (2022) — FX turnover data.
- Lustig, H., Roussanov, N., and Verdelhan, A., "Common Risk Factors in
  Currency Markets," *Review of Financial Studies* 24(11), 2011.
- Du, W., Tepper, A., and Verdelhan, A., "Deviations from Covered Interest
  Rate Parity," *Journal of Finance* 73(3), 2018.
- Borio, C., McCauley, R. N., and McGuire, P., "Dollar Debt and
  Currency Mismatch," *BIS Quarterly Review*, 2012.
- Garman, M. B. and Kohlhagen, S. W., "Foreign Currency Options Value,"
  *Journal of International Money and Finance* 2(3), 1983.
- Melvin, W. R. and Prins, J., "Equity Hedging and Exchange Rates," *Journal
  of International Money and Finance* 32, 2013.
