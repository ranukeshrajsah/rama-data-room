---
title: "21.05 — Currency Crisis Models: Krugman, Obstfeld, and First/Second-Generation Theory"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/21_INTERNATIONAL_FINANCE/05_currency_crises.md
document_type: document
last_reviewed: 2026-11-30
---
# 21.05 — Currency Crisis Models: Krugman, Obstfeld, and First/Second-Generation Theory

## 1. The Currency Crisis Literature

Currency crises — sudden, massive depreciations or devaluations of
exchange rates — have been a defining feature of international finance
since Bretton Woods collapsed in 1973. The theoretical literature evolved
through three generations:

- **First generation (Krugman 1979)** — balance-of-payments crises driven by
  inconsistent macroeconomic policies (fiscal deficits monetized, overvalued
  pegs).
- **Second generation (Obstfeld 1994, Eichengreen–Goldstein–Tobin)** —
  self-fulfilling crises where weak fundamentals are necessary but not
  sufficient; multiple equilibria and speculative attacks on otherwise
  sound economies.
- **Third generation (Asian crisis literature, 1997–98)** — balance-sheet
  and financial-sector crises where currency depreciation and corporate
  bankruptcies reinforce each other.

This chapter develops the canonical models, examines the empirical record,
and discusses crisis prediction and policy responses.

## 2. First-Generation Models: Krugman's Balance-of-Payments Crisis

### 2.1 Setup

Krugman (1979, *Journal of International Economics*) considers a small open
economy with a fixed exchange rate, perfect capital mobility, and a
government running a persistent fiscal deficit financed by domestic credit
expansion. The government eventually exhausts its foreign reserves defending
the peg — the **balance-of-payments crisis**.

### 2.2 The mechanics

Domestic credit expansion increases the money supply. Under a fixed exchange
rate with perfect capital mobility, the central bank must sell foreign reserves
to maintain the peg — but this contracts the domestic money supply, offsetting
the credit expansion. As long as the government finances its deficit by
domestic credit, reserve losses are inevitable.

The government can postpone the crisis by borrowing foreign reserves or
running down domestic credit, but eventually reserves are exhausted and the
peg must break. The key insight: **the crisis is predictable in timing but
not in its exact date** — speculators know reserves are finite and will
attack before exhaustion, accelerating the collapse.

### 2.3 Worked example

Suppose:

- Fiscal deficit: $5\%$ of GDP per year.
- Money-financed share: $60\%$ → domestic credit grows at $3\%$ of GDP/year.
- Foreign reserves: $30\%$ of GDP.

Time to crisis: $30 / 3 = 10$ years of credit expansion exhaust reserves.
Speculators, anticipating this, attack earlier — the crisis occurs when
speculative pressure makes defense uneconomic, perhaps at year 7–8.

### 2.4 Empirical relevance

First-generation models fit:

- **Latin American crises of the 1970s–80s** — Mexico (1982), Argentina
  (2001), Brazil (multiple).
- **EMS crises of 1992–93** — speculative attacks on pegged European
  currencies with inconsistent policies.
- **Turkey 1994, 2001** — fiscal deficits and money financing.

They fail for:

- **Asian crisis 1997** — fundamentals were strong; crisis was self-fulfilling.
- **Russia 1998** — fiscal deficit mattered, but contagion was key.
- **Sudden stops** — crises triggered by capital flow reversals, not BoP
  exhaustion.

## 3. Second-Generation Models: Self-Fulfilling Crises

### 3.1 Obstfeld (1994)

Obstfeld's model shows that even a country with **sound fundamentals** can
suffer a speculative attack if there are **multiple equilibria**. The
mechanism:

- The government has a target for unemployment or output that requires
  maintaining the peg.
- A speculative attack raises interest rates (to defend the peg).
- Higher interest rates increase unemployment/debt-service costs.
- If the cost of defense exceeds the cost of devaluation, the government
  abandons the peg — validating the attack.
- If speculators expect abandonment, they attack — self-fulfilling.

The model generates **multiple equilibria**: a "good" equilibrium where
speculators don't attack and the peg holds, and a "bad" equilibrium where
they do and the peg collapses. The sunspot-like indeterminacy explains why
crises seem unpredictable ex ante but obvious ex post.

### 3.2 The escape-clause approach

The government can pre-commit to an "escape clause" — a contingency under
which it will devalue — but the clause itself can be self-fulfilling:
speculators attack exactly when the clause is triggered, making the
commitment non-credible. Obstfeld's model shows that escape clauses may
not improve welfare if they increase speculative pressure.

### 3.3 Empirical relevance

Second-generation models fit:

- **EMS crisis 1992** — UK and Italy had sound fundamentals but abandoned
  pegs under speculative pressure.
- **Scandinavian crises 1992** — Norway, Sweden, Finland abandoned pegs
  despite reasonable fundamentals.
- **Mexican crisis 1994** — peso defense was costly; devaluation was
  inevitable once reserves fell below a threshold.

## 4. Third-Generation Models: Balance-Sheet and Financial Crises

### 4.1 The Asian crisis template

The 1997 Asian crisis (Thailand, Indonesia, Korea, Malaysia) combined:

- **Currency depreciation** → corporate balance-sheet distress (foreign-
  currency debt becomes more expensive in domestic currency).
- **Corporate bankruptcies** → bank failures (banks lent to corporations).
- **Bank failures** → credit crunch → further output decline.
- **Output decline** → fiscal deterioration → further depreciation pressure.

The feedback loop between currency and balance sheets is the core mechanism
(Krugman 1999, *Journal of Economic Perspectives*). Models by Corsetti,
Pesenti, and Roubini (1999) formalize this with overlapping generations
and collateral constraints.

### 4.2 The balance-sheet channel

A firm with foreign-currency debt $D^*$ and domestic-currency assets has a
balance-sheet identity:

$$B = A - S \cdot D^*,$$

where $S$ is the exchange rate (domestic per foreign). A depreciation ($dS > 0$)
reduces net worth $B$. If lenders require collateral $B \geq \theta D$,
depreciation can trigger credit rationing and bankruptcy — even if the
firm's real economic position is unchanged.

**Worked example.** A Thai firm borrows $100M at 8% in USD, converts to
baht at $S = 25$ baht/USD → $2.5B baht debt. Assets generate $300M baht/year.
If the baht depreciates to $S = 40$, the debt is now $4B baht — the firm's
net worth collapses, and it defaults. The depreciation was triggered by
speculative attack, not by any change in the firm's fundamentals.

### 4.3 Sudden stops

Calvo (1998) shows that emerging markets are vulnerable to **sudden stops**:
sudden reversals of capital inflows that force abrupt adjustment. The
mechanism: capital inflows finance current account deficits; when inflows
stop, the country must adjust immediately — either by depleting reserves or
by sharp depreciation and demand compression. The output cost is large
because adjustment is abrupt and credit-dependent investment collapses.

## 5. Empirical Evidence and Crisis Prediction

### 5.1 Currency crisis database

Kaminsky, Lizondo, and Reinhart (1998) compiled a database of 20 currency
crises in 1970–1996. Leading indicators:

- **Real exchange rate overvaluation** — deviation from PPP > 1 standard
  deviation.
- **Current account/GDP** — deficit > 4% of GDP.
- **Credit growth** — domestic credit/GDP growth > 20% per year.
- **Reserve loss** — reserves decline > 10% in a quarter.
- **Fiscal deficit** — > 5% of GDP.

The composite "crisis index" correctly predicts ~60% of crises with ~10%
false positives — useful but imperfect.

### 5.2 Early warning systems

Modern EWS models (IMF, World Bank, academic) use:

- **Logit/probit models** — probability of crisis as function of fundamentals.
- **Markov-switching models** — regime-dependent crisis probabilities.
- **Machine learning** — random forests, neural networks on high-dimensional
  data (with overfitting risk).
- **Contagion models** — regional spillovers, trade linkages.

**Limitations:** EWS models have high false-positive rates; political will
to act on warnings is lacking; crises are partly self-fulfilling and thus
inherently unpredictable.

### 5.3 The impossibility of perfect prediction

If a crisis were perfectly predictable, speculators would attack earlier,
making the crisis happen sooner — a **self-defeating prophecy**. This
endogenous timing is why EWS models have limited practical value: they
identify vulnerability, not timing.

## 6. Policy Responses and Crisis Resolution

### 6.1 Exchange rate policy

- **Defend the peg** — raise interest rates, sell reserves, impose capital
  controls. Works if defense costs are tolerable; fails if reserves
  insufficient or political costs too high.
- **Devalue/float** — accept depreciation, adjust policy mix. Works if
  fundamentals are sound; fails if depreciation triggers debt deflation.
- **Currency board** — hard peg with full reserve backing; credibility
  high but inflexible.
- **Dollarization** — adopt foreign currency; eliminates exchange rate risk
  but loses monetary sovereignty.

### 6.2 IMF programs

IMF-supported programs typically require:

- **Fiscal consolidation** — reduce deficits.
- **Monetary tightening** — raise rates to defend currency.
- **Structural reforms** — privatization, deregulation, governance.
- **Capital account measures** — temporary controls on outflows.

**Criticism:** Procyclical austerity worsens recessions; conditionality is
politically toxic; IMF programs have mixed success (success rate ~50–60%).

### 6.3 Capital controls

Malaysia (1998) imposed controls during the Asian crisis and recovered
faster than IMF-program countries. Iceland (2008) used controls successfully.
Modern consensus: temporary, targeted controls can be effective as a
crisis-management tool, but permanent controls reduce growth.

## 7. Worked Example: Krugman Model Calibration

Suppose a country has:

- Fiscal deficit: $4\%$ of GDP.
- Money-financed share: $50\%$ → credit growth $2\%$ of GDP/year.
- Foreign reserves: $20\%$ of GDP.
- Current account deficit: $5\%$ of GDP (requires capital inflows).

Time to reserve exhaustion: $20 / 2 = 10$ years.

Speculative attack dynamics: speculators know the government must eventually
float. They attack when the expected cost of defense exceeds the cost of
devaluation. If defense requires raising interest rates by $5\%$ (cost:
$2\%$ of GDP in debt service and output loss), and devaluation costs $3\%$
of GDP in inflation and competitiveness loss, speculators attack when
reserve losses reach $17\%$ of GDP — perhaps year 7–8.

**Key insight:** The crisis is predictable in direction (peg will break) but
not in timing (depends on speculator coordination).

## 8. Key References

- Krugman, P., "A Model of Balance-of-Payments Crises," *Journal of Money,
  Credit and Banking* 11(3), 1979.
- Obstfeld, M., "The Logic of Currency Crises," *Quarterly Journal of
  Economics* 109(4), 1994.
- Eichengreen, B., Goldstein, M., and Tobin, D., "Living with the
  Constraint: Inflation Targeting and the Foreign Exchange Market," NBER
  Macroeconomics Annual, 1999.
- Krugman, P., "Balance Sheets, the Transfer Problem, and Financial
  Crises," *International Tax and Public Finance* 6(4), 1999.
- Calvo, G. A., "Capital Flows and Capital-Market Crises: The Simple
  Economics of Sudden Stops," *Journal of Applied Economics* 1(1), 1998.
- Kaminsky, G., Lizondo, S., and Reinhart, C. M., "Leading Indicators of
  Currency Crises," *IMF Staff Papers* 45(1), 1998.
