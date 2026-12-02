---
title: "21.02 — Uncovered and Covered Interest Parity: Theory, Evidence, and Applications"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/21_INTERNATIONAL_FINANCE/02_interest_parity.md
document_type: document
last_reviewed: 2026-11-30
---
# 21.02 — Uncovered and Covered Interest Parity: Theory, Evidence, and Applications

## 1. Interest Parity as the Foundation of FX Pricing

Interest rate parity (IRP) is the analytical spine of international finance:
it links spot exchange rates, forward rates, and nominal interest rates into
a single arbitrage-consistent framework. Two versions exist with sharply
different empirical content:

- **Covered interest parity (CIP)** — an arbitrage condition enforced by the
  forward market; holds almost exactly in deep currencies.
- **Uncovered interest parity (UIP)** — an equilibrium condition on expected
  depreciation; fails systematically, and its failure is the foundation of
  the carry trade and the cross-currency basis.

This chapter develops both conditions rigorously, examines the post-2008
literature on CIP deviations, and derives the pricing of FX forwards, swaps,
and cross-currency basis trades.

## 2. Setup and Notation

Let $S_t$ denote the spot exchange rate in **domestic currency per unit of
foreign currency** (e.g., USD per EUR; $S$ rising = domestic depreciation).
Let $i_t$ and $i_t^*$ be the one-period nominal interest rates in domestic
and foreign currency, assumed default-free and observed at $t$ for maturity
$t+1$. The forward rate $F_t$ is the agreed exchange rate for delivery at
$t+1$.

An investor faces two ways to invest one unit of domestic currency abroad for
one period:

**Route A — domestic investment:**
$$1 \times (1 + i_t) \text{ units of domestic currency at } t+1.$$

**Route B — foreign investment, hedged via forward:** convert to foreign
currency at $S_t$, invest at $i_t^*$, and sell the proceeds forward at $F_t$:
$$\frac{1}{S_t}(1 + i_t^*) \times F_t \text{ units of domestic currency at } t+1.$$

## 3. Covered Interest Parity

### 3.1 The arbitrage argument

If Route A and Route B yield different returns, arbitrageurs exploit the
difference risk-free: borrow in the cheap route, invest in the expensive
route, and pocket the spread. In equilibrium with free capital mobility and
no transaction costs:

$$(1 + i_t) = \frac{F_t}{S_t}(1 + i_t^*).$$

Solving for the forward rate:

$$\boxed{F_t = S_t \frac{1 + i_t}{1 + i_t^*}}$$

Taking logs (with $s = \ln S$, $f = \ln F$) and using the approximation
$\ln(1+i) \approx i$ for small rates:

$$f_t - s_t \approx i_t - i_t^*.$$

The **forward premium** (or discount) equals the interest differential: the
currency with the higher interest rate trades at a forward discount —
exactly offsetting the interest advantage, so that hedged investment yields
are equalized.

### 3.2 CIP with continuous compounding

With continuously compounded rates $r, r^*$ and maturity $T$:

$$F_t = S_t e^{(r - r^*)T}.$$

The CIP-implied forward is the no-arbitrage forward. Any deviation creates a
covered arbitrage: e.g., if $F^{\text{mkt}} > F^{\text{CIP}}$, borrow foreign
at $i^*$, convert to domestic at spot, invest domestic at $i$, sell forward at
$F^{\text{mkt}}$ — locking in a riskless profit of
$(F^{\text{mkt}}/S_t)(1+i_t) - (1+i_t^*) > 0$ per unit.

### 3.3 Empirical evidence: CIP holds, with a basis

Pre-2008, CIP deviations were tiny (< 5 bp) and transitory. Post-2008, a
persistent **cross-currency basis** emerged: the dollar Libor-OIS spread and
the basis on FX swaps widened dramatically during crises (2008, 2011 euro
crisis, March 2020 COVID shock) and never fully closed for several pairs.

The basis $b$ modifies CIP:

$$F_t = S_t \frac{1 + i_t}{1 + i_t^*} e^{-b \cdot T}$$

or in money-market terms, borrowing dollars against foreign collateral costs
$dollar\_rate + basis$. For EUR/USD the basis reached ~60 bp at 3-month
maturity in 2008 and ~40 bp in March 2020; for JPY/USD ~50 bp. The basis is
the price of **dollar funding liquidity**: non-US banks need dollars to fund
dollar assets, and the basis measures the scarcity premium (see 21.08).

**Causes of CIP deviations (post-crisis literature):**

1. **Balance-sheet constraints** — post-GFC regulation (Basel III leverage
   ratio) makes arbitrage capital-intensive; CIP deviations are the shadow
   price of dealer balance sheet.
2. **Counterparty risk and credit** — the arbitrage is no longer risk-free.
3. **Margin and funding costs** — collateral posting for FX swaps consumes
   balance sheet.

Du, Tepper, and Verdelhan (2018, *Journal of Finance*) document that CIP
deviations are large, persistent, and concentrated in crisis periods —
evidence that limits to arbitrage, not risk premia, drive the wedge.

## 4. Uncovered Interest Parity

### 4.1 The expectation hypothesis

Replace the forward hedge with an *expected* future spot rate. UIP asserts
that expected depreciation equals the interest differential:

$$\frac{E_t[S_{t+1}] - S_t}{S_t} \approx i_t - i_t^*,$$

or equivalently $E_t[s_{t+1}] - s_t \approx i_t - i_t^*$ in logs. The logic:
if UIP did not hold, investors would shift funds to the high-yield currency
until expected returns equalized. UIP is an *equilibrium* condition — it
requires risk neutrality or a specific risk premium; it is not an arbitrage
condition because the exchange rate outcome is uncertain.

### 4.2 The forward premium puzzle

Fama's regression tests UIP directly. Define the forward premium
$f_t - s_t$ (log forward minus log spot) and the ex-post depreciation
$s_{t+1} - s_t$. UIP predicts:

$$s_{t+1} - s_t = \alpha + \beta (f_t - s_t) + \varepsilon_{t+1}, \quad \beta = 1.$$

Empirically, $\hat\beta < 0$ across major currencies and decades — typically
$\hat\beta \approx -1$ to $-0.5$ in post-Bretton Woods data. Interpretation:
when the foreign currency trades at a forward premium ($f_t - s_t > 0$,
foreign interest lower... wait — check sign: $f - s \approx i - i^*$, so
$f - s > 0$ means domestic rate higher; the foreign currency is at a forward
discount). A positive forward premium predicts *appreciation* of the foreign
currency — the opposite of UIP.

This is the **forward premium puzzle**: high-interest-rate currencies tend to
appreciate rather than depreciate, so investing in high-yield currencies
earns both the interest differential AND the expected appreciation — the
carry trade's excess return (see 21.09).

### 4.3 Why UIP fails: risk premia and limits to arbitrage

Candidate explanations:

1. **Time-varying risk premium** — the expected depreciation equals the
   interest differential *plus* a risk premium that covaries with the carry.
   High-yield currencies are risky (crisis-prone); investors demand
   compensation, so they don't fully arbitrage away the differential.
2. **Peso problem** — rare, large depreciations (currency crashes) are
   underweighted in sample averages; UIP may hold ex ante but fail ex post.
3. **Limits to arbitrage** — funding constraints, career risk, and capital
   requirements prevent full arbitrage.
4. **Central bank behavior** — inflation-targeting central banks lean against
   the wind, generating predictable policy-rate differentials correlated
   with expected appreciation.

## 5. Term Structure of FX Rates

### 5.1 Money-market vs. swap-market conventions

FX quotes embed the relevant interest rates:

- **Spot/forward outrights** — derived from deposit rates (Libor→now risk-free
  rates: SOFR, €STR, TONA) for the two currencies over the period.
- **FX swaps** — the dominant instrument; the near leg is spot, the far leg
  is forward, and the **swap points** (basis) compensate for the interest
  differential plus the cross-currency basis.

### 5.2 Cross-currency basis swaps

The basis swap exchanges floating interest payments in two currencies plus
an exchange of notional at maturity. The quoted spread over the flat
interest differential is the basis — the market price of dollar funding
liquidity. A negative basis on EUR/USD (paying EUR Libor flat, receiving
dollar Libor minus 20 bp) means the dollar borrower pays extra.

### 5.3 CIP in a multi-curve world

Post-Libor reform, CIP must be expressed against the relevant overnight
benchmark curves (SOFR for USD, €STR for EUR, TONA for JPY), with tenor
basis and the FX basis layered on top. The arbitrage-free forward is:

$$F_t = S_t \frac{P_{\text{dom}}(0,T) + b_{\text{dom}}}{P_{\text{for}}(0,T) + b_{\text{for}}}$$

where $P$ are discount factors and $b$ are the cross-currency basis
adjustments — in practice, dealers quote the basis directly and derive
forwards from it.

## 6. Applications

### 6.1 Hedging currency risk

A US investor holding €10M of European equities hedges by selling EUR/USD
forward: at $S = 1.10$, $F = 1.1034$ (from the worked example), the hedge
locks in $10 \times 1.1034 = \$11.034$M at maturity regardless of spot
moves. The hedge cost is the interest differential — approximately the
CIP-implied forward points.

### 6.2 Covered arbitrage (when basis dislocates)

During extreme basis dislocations (March 2020), the covered trade — borrow
USD via FX swap at an elevated basis, invest in foreign assets — offered
riskless-ish returns; the constraint was balance-sheet capacity, which is
why the dislocation persisted.

### 6.3 Carry trade implementation

Borrow in the low-rate currency, invest in the high-rate currency, leave
unhedged (UIP says the depreciation offsets the carry; the puzzle says it
doesn't on average). Funding via FX swaps at the basis-adjusted rate gives
the true all-in cost — the basis can consume much of the carry for EM pairs.

## 7. Worked Example: Forward Premium Regression

Using monthly data for USD/JPY, 2000–2023:

- Mean forward premium $(f - s)$: approximately +0.15% per month (JPY at a
  forward discount, reflecting lower Japanese rates).
- Mean ex-post depreciation $(s_{t+1} - s_t)$: approximately +0.05% per month.
- Regression slope $\hat\beta \approx -0.8$: a 1% forward premium predicts a
  0.8% *appreciation* of the foreign currency (JPY) — opposite to UIP.

Annualized, the carry trade (long JPY... in this case long the high-yielder —
swap roles) earned positive excess returns with high Sharpe but severe
crash risk (August 2008 unwind).

## 8. Extensions and Open Questions

- **UIP with stochastic volatility/risk premia** — models where the risk
  premium is a function of volatility state can rationalize the puzzle.
- **CIP deviations as a funding-liquidity factor** — the basis is now a
  priced factor in asset pricing (see 21.08).
- **Post-Libor basis dynamics** — how SOFR/TONA/€STR curves change the
  arbitrage mechanics and the basis behavior.

## 9. Key References

- Fama, E. F., "Forward and Spot Exchange Rates," *JME* 14(3), 1984.
- Engel, C., "The Forward Discount Anomaly and the Risk Premium," *IER*
  57(1), 2016.
- Du, W., Tepper, A., and Verdelhan, A., "Deviations from Covered Interest
  Rate Parity," *Journal of Finance* 73(3), 2018.
- Burnside, E., Eichenbaum, M., and Rebelo, S., "Carry Trade and Momentum
  in Currency Markets," *Annual Review of Financial Economics* 3, 2011.
- BIS Quarterly Review articles on cross-currency bases (2014–2021).
