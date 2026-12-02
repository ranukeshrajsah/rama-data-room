---
title: "04. Credit Spreads, Ratings, and Migration: From Market Quotes to Risk Measures"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/08_CREDIT_RISK/04_credit_spreads_ratings_and_migration.md
document_type: document
last_reviewed: 2026-11-30
---
# 04. Credit Spreads, Ratings, and Migration: From Market Quotes to Risk Measures

## 4.1 Introduction

Credit spreads are the market's price of default risk; ratings are agencies' ordinal summaries of credit quality; migration matrices describe rating transitions over time. This chapter develops the relationship between spreads, hazard rates, and ratings; the mechanics of credit curves and their bootstrap; rating transition matrices and their use in portfolio credit risk; the market for credit indices; and the empirical regularities (spread levels by rating, spread volatility, rating drift) that inform both pricing and risk management.

**Canonical references..** Fabozzi, *Bond Markets*; Bluhm–Overbeck–Wagner, Ch. 2–3; Lando, *Credit Risk Modeling*, Ch. 2–3; Hull, Ch. 31; Jarrow, Lando & Turnbull (1997) on ratings and spreads; CreditRisk+ / KMV technical documentation.

## 4.2 Credit Spreads: Definitions and Decomposition

### 4.2.1 Spread measures

For a corporate bond, the credit spread is the yield difference over the risk-free (government or swap) benchmark:

$$s = y_{corp} - y_{rf}.$$

For CDS, the spread is the annual premium (in bp) for protection. For a par CDS, the fair spread $s^*$ equates premium and protection legs (Chapter 08.03 formula). Different spread measures answer different questions:

- **Bond spread (G-spread, I-spread, Z-spread)**: static yield difference vs. a benchmark curve; the Z-spread is the parallel shift to the risk-free curve repricing the bond — most comparable to CDS-implied spreads.
- **CDS spread**: the purest default-risk price — no duration/coupon effects, standard 5Y maturity dominates.
- **Asset swap spread**: bond spread over Libor/SOFR after swapping fixed to floating — isolates credit from rates.

### 4.2.2 Spread decomposition

Observed spreads = expected loss + risk premium + liquidity premium + tax/regulatory effects:

$$s \approx PD\times LGD + \text{risk premium} + \text{liquidity premium}.$$

The risk premium compensates for systematic default risk (correlation with market factors); the liquidity premium compensates for trading costs and fire-sale risk. For investment grade, the premium is ~50–70% of the spread; for distressed, expected loss dominates. Separating these components is the central problem of credit-curve construction (Chapter 08.05).

### 4.2.3 Spread–hazard relationship

Under recovery-of-market-value with deterministic hazard, the par CDS spread satisfies

$$s^* \approx h\times LGD \times \frac{\text{RPV01}_{risky}}{\text{RPV01}_{risk-free}} \approx h\times LGD,$$

so hazard $h \approx s^*/LGD$. For a 100bp 5Y CDS with 40% recovery: $h \approx 1.67\%$, 5Y PD $= 1-e^{-0.0835}=8.0\%$. The credit triangle: spread = hazard × LGD is the practitioner's rule of thumb, exact only for small spreads and flat curves.

## 4.3 Credit Curves and Their Bootstrap

### 4.3.1 The CDS curve

Market CDS quotes by maturity (6M, 1Y, 3Y, 5Y, 7Y, 10Y) define the credit curve. Bootstrapping extracts piecewise-constant hazard rates $h_i$ on intervals $[T_{i-1},T_i]$ such that model CDS prices match market quotes. The recursion (Chapter 08.03.8) proceeds maturity by maturity:

$$s_n \times RPV01_n = LGD \times \sum_{i=1}^{n} \int_{T_{i-1}}^{T_i} D(t,u) h_i Q(t,u) du,$$

solving for $h_n$ given $h_1,\dots,h_{n-1}$. Interpolation between pillars uses piecewise-constant hazard (standard), piecewise-linear hazard, or smooth parametric forms. The resulting survival curve $Q(t,T) = e^{-\int_t^T h}$ is the input to CVA, bond pricing, and wrong-way-risk models.

### 4.3.2 Credit curve shapes

Empirical hazard curves:

- **Investment grade**: upward-sloping — long-run default risk accumulates; reflects stable firms' hazard growing slowly with horizon.
- **Distressed**: humped or inverted — near-term default risk dominates; if the firm survives the near term, conditional hazard falls (the "term structure of credit risk" reflects information arrival).
- **Cross-over at rating boundaries**: curves for BB/B can cross — short-end spreads high (near-term distress), long-end lower (recovery or restructuring expectations).

### 4.3.3 Bond-implied vs. CDS-implied curves

Bond spreads and CDS spreads for the same name can diverge (the **CDS–bond basis**):

$$\text{basis} = s_{CDS} - s_{bond}.$$

Causes: cheapest-to-deliver option in CDS (buyer chooses cheapest bond to deliver), funding/liquidity differences, tax effects (bond spreads include tax; CDS don't), counterparty risk in CDS itself (CVA on CDS!), and balance-sheet costs. Basis typically ±10–50bp; extreme in stress (negative basis when CDS protection is expensive relative to bonds — e.g., 2008, 2020). For curve construction, CDS curves are preferred for derivatives pricing; bond curves for cash bond valuation.

### 4.3.4 Index curves

CDS indices (CDX IG, iTraxx Europe, CDX HY) reference portfolios of ~125 names. Index spreads trade as single instruments; the index curve is bootstrapped like a single-name curve but represents average portfolio risk. Index tranches (equity, mezzanine, senior) decompose index risk by loss attachment — Chapter 08.07 develops tranche pricing via base correlation.

## 4.4 Rating Systems and Transition Matrices

### 4.4.1 Rating scales

S&P/Fitch: AAA, AA+, AA, AA−, A+, ..., CCC, CC, C, D. Moody's: Aaa, Aa1..., Caa, Ca, C. Ratings are ordinal categories summarizing PD ranges. Through-the-cycle ratings smooth the cycle; point-in-time measures (Moody's EDF, market spreads) are more responsive.

### 4.4.2 Transition matrices

A one-year rating transition matrix $M$ gives $M_{ij} = \Pr(R_{t+1}=j | R_t = i)$. Example (S&P corporate, approximate annual averages):

| From\To | AAA | AA | A | BBB | BB | B | CCC | D |
|---|---|---|---|---|---|---|---|---|
| AAA | 0.91 | 0.08 | 0.01 | 0.00 | ... | | | 0.00 |
| AA | 0.02 | 0.90 | 0.07 | 0.01 | ... | | | 0.00 |
| BBB | 0.00 | 0.05 | 0.86 | 0.05 | 0.02 | ... | | 0.004 |
| BB | 0.00 | 0.01 | 0.05 | 0.10 | 0.75 | 0.07 | ... | 0.02 |

Key features: transitions concentrate near the diagonal (ratings are sticky); downgrade risk rises for lower ratings; default column increases sharply below investment grade. Multi-year transitions are computed by matrix powers $M^n$ under the Markov assumption — but real transitions are not Markov (downgrade momentum exists), and agencies adjust matrices for the cycle.

### 4.4.3 Generators and continuous-time transitions

The continuous-time analog is the generator matrix $Q$ with $Q_{ij}$ = transition intensity $i\to j$ ($i\ne j$), $Q_{ii} = -\sum_{j\ne i}Q_{ij}$. Transition probabilities over $t$: $P(t) = e^{Qt}$. Estimation from discrete annual data uses the EM algorithm or Kalbfleisch–Prentice methods (Lando). For portfolio simulation, continuous-time generators allow irregular time steps and simultaneous transitions.

### 4.4.4 Uses of transition matrices

- **Portfolio credit VaR**: simulate rating migrations over horizon; value portfolio under each scenario (CreditMetrics-style, Chapter 08.06).
- **Expected loss by rating**: $EL = \sum_j PD_j\times LGD_j\times EAD$ where $PD_j$ is cumulative default prob over horizon from the transition matrix.
- **Regulatory capital**: Basel standardized approach uses rating-based risk weights; IRB uses own PD estimates.
- **Migration risk**: bonds don't just default or survive — rating downgrades widen spreads and cause mark-to-market losses even without default. This is **spread risk / migration risk**, distinct from default risk, and material for total-return portfolios.

## 4.5 Empirical Regularities

### 4.5.1 Spread levels by rating (approximate, USD corporates, 2020s)

| Rating | 5Y CDS spread (bp) | Approx. hazard (LGD 60%) |
|---|---|---|
| AAA | 20–40 | 0.3–0.7% |
| AA | 40–70 | 0.7–1.2% |
| A | 60–100 | 1.0–1.7% |
| BBB | 100–160 | 1.7–2.7% |
| BB | 250–450 | 4–7.5% |
| B | 500–900 | 8–15% |
| CCC | 1500–3000+ | 25–50%+ |

These are illustrative; actual spreads vary with cycle, sector, and liquidity. The spread-rating relationship is monotone but noisy — ratings explain ~50–70% of spread variation; the rest is sector, liquidity, and firm-specific factors.

### 4.5.2 Spread dynamics

Credit spreads are mean-reverting but persistent (half-life months to years), volatile (5Y CDS spread vol ~30–60% annualized for HY, ~20–30% IG), and correlated with equity markets (spreads widen when equities fall — the credit-equity connection underlying wrong-way risk in Chapter 09.07). Spread changes are fat-tailed: crises produce 5–10× spread widening in weeks.

### 4.5.3 Rating drift and stability

Ratings exhibit **drift**: downgrades are more likely after a downgrade (momentum); upgrades similarly. This violates the Markov assumption and is modeled via duration dependence or hidden Markov models. For IFRS 9 staging, migration risk matters: a stage-2 (significant increase in credit risk) trigger is often a rating downgrade or spread widening threshold.

## 4.6 Worked Examples

**Example 1 (spread → PD).** BBB 5Y CDS at 120bp, LGD 60%: $h \approx 0.012/0.6 = 2.0\%$; 5Y PD $= 1-e^{-0.10} = 9.5\%$ (using exact integral ~9.3%). Compare physical PD for BBB ~1.5–2%/yr → 5Y ~8–10% — market-implied is somewhat higher (risk premium).

**Example 2 (transition matrix EL).** $\$1$mm BBB exposure, LGD 60%, 1Y horizon. From matrix: $\Pr(D|BBB) \approx 0.4\%$ → EL $= 0.004\times0.6\times1{,}000{,}000 = \$2{,}400$. But rating migration also causes losses: expected spread widening from BBB→BB (~150bp) on a 5Y bond ≈ duration 4 × 1.5% × $1$mm = $60{,}000$ mark-to-market — migration risk dwarfs EL for total-return accounting.

**Example 3 (basis).** Same name: CDS 100bp, bond Z-spread 130bp → basis −30bp (CDS cheap vs bonds — bond cheapness, typical when cash bonds are illiquid or funding costs high). For curve construction, use CDS curve for derivatives, bond spread for cash positions.

## 4.7 Summary

Credit spreads are the market price of default risk decomposed into expected loss, risk premium, and liquidity; the credit triangle $s \approx h\times LGD$ links spreads to hazard rates. Credit curves are bootstrapped from CDS quotes into hazard term structures; the CDS–bond basis reflects cheapest-to-deliver, funding, and tax effects. Ratings provide ordinal PD categories; transition matrices (and their continuous-time generators) drive portfolio migration and default simulation. Empirically, spreads are monotone in rating but noisy, volatile, and correlated with equity — the foundation for wrong-way risk analysis in Chapter 09.07. Chapters 08.05–08.07 develop CDS pricing mechanics, index tranches, and portfolio correlation models.
