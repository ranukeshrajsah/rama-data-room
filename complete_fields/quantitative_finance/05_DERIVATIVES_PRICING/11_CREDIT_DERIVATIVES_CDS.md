---
title: "Credit Derivatives I: Credit Default Swaps and Single-Name Credit"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/05_DERIVATIVES_PRICING/11_CREDIT_DERIVATIVES_CDS.md
document_type: document
last_reviewed: 2026-11-30
---
# Credit Derivatives I: Credit Default Swaps and Single-Name Credit

## 11.1 The Credit Derivative Landscape

Credit derivatives transfer credit risk from one party to another. The underlying is not a price or rate but the **creditworthiness of a reference entity** — its probability of default, recovery rate, and the timing of default. The market for credit derivatives exploded in the 2000s and contracted after 2008, but CDS, CDOs, and related products remain central to credit risk management and pricing.

The core instruments:

- **Credit default swap (CDS):** insurance against default of a reference entity — the workhorse.
- **CDS index:** a portfolio of CDS on a standardized basket (CDX, iTraxx) — the most liquid credit instrument.
- **nth-to-default:** a basket CDS that pays on the nth default — used for correlation trading.
- **CDO tranches:** tranched exposure to a pool of credits — the instrument that caused the 2008 crisis.
- **Total return swap (TRS):** exchange of total return (coupon + price change) for a funding rate.
- **Credit-linked notes (CLN):** bonds with embedded credit risk.
- **Exotics:** callable CDS, CDS options, CDS-on-CDS, basket CDS, quanto CDS.

This chapter covers single-name CDS and credit modeling; §12 covers CDOs, nth-to-default, and TRS.

## 11.2 Credit Default Swaps

### 11.2.1 Definition

A CDS is a contract between a **protection buyer** and a **protection seller** on a reference entity (a corporation, sovereign, or financial institution). The buyer pays a periodic premium (the CDS spread) and receives a payment if the reference entity defaults.

**Standard terms (post-2009 Big Bang):**

- **Notional:** typically $10M–$100M for corporates, $1M–$10M for sovereigns.
- **Premium:** paid quarterly in arrears, as a spread over LIBOR (e.g., 100bp = 1% p.a.).
- **Default payment:** physical settlement (deliver a defaulted bond) or cash settlement (pay $1 - R$ where $R$ is the recovery rate).
- **Credit events:** bankruptcy, failure to pay, restructuring (for corporates); failure to pay, repudiation, moratorium (for sovereigns).
- **Maturity:** 1Y, 3Y, 5Y, 7Y, 10Y — 5Y is the most liquid.

### 11.2.2 CDS valuation

The CDS value is the difference between the **premium leg** (the buyer's payments) and the **protection leg** (the seller's default payment). At inception, the CDS is struck at the market spread so the value is zero; subsequently, the value fluctuates with credit spreads.

**Premium leg PV:**

$$V_{prem} = s \cdot \sum_{i=1}^n \Delta t_i \cdot P(t,T_i) \cdot \mathbb{Q}(\tau > T_i),$$

where $s$ is the CDS spread, $\Delta t_i$ is the accrual period, $P(t,T_i)$ is the discount factor, and $\mathbb{Q}(\tau > T_i)$ is the risk-neutral survival probability to $T_i$.

**Protection leg PV:**

$$V_{prot} = (1 - R) \int_0^T P(t,u) \, d\mathbb{Q}(\tau \le u) = (1-R)\int_0^T P(t,u) \lambda(u) \mathbb{Q}(\tau > u) \, du,$$

where $R$ is the recovery rate, $\lambda(u)$ is the hazard rate, and $d\mathbb{Q}(\tau \le u)$ is the default probability density.

The **par CDS spread** is the spread $s$ that makes $V_{prem} = V_{prot}$:

$$s = \frac{(1-R)\int_0^T P(t,u) \lambda(u) \mathbb{Q}(\tau > u) \, du}{\sum_{i=1}^n \Delta t_i \, P(t,T_i) \mathbb{Q}(\tau > T_i)}.$$

For a flat hazard rate $\lambda$ and small $\Delta t$, this simplifies to $s \approx \lambda(1-R)$ — the **credit triangle**.

### 11.2.3 Worked example: CDS pricing

Consider a 5Y CDS on a corporate with spread $s = 200$bp, recovery $R = 40\%$, flat hazard rate $\lambda = s/(1-R) = 0.02/0.6 = 0.0333$ (3.33% annual default intensity). The survival probability to year $t$ is $\mathbb{Q}(\tau > t) = e^{-\lambda t}$. The premium leg PV (quarterly payments, $\Delta t = 0.25$, discount factor $P = e^{-0.03t}$ for $r = 3\%$) is approximately

$$V_{prem} \approx 0.02 \times 0.25 \sum_{i=1}^{20} e^{-0.03 \cdot 0.25i} e^{-0.0333 \cdot 0.25i} \approx 0.02 \times 0.25 \times \frac{1 - e^{-0.0633 \times 5}}{0.0633} \approx 0.02 \times 0.25 \times 17.2 \approx 0.086.$$

The protection leg PV is

$$V_{prot} \approx (1-0.4) \int_0^5 e^{-0.03u} \cdot 0.0333 \cdot e^{-0.0333u} \, du = 0.6 \times 0.0333 \times \frac{1 - e^{-0.0633 \times 5}}{0.0633} \approx 0.6 \times 0.0333 \times 17.2 \approx 0.344.$$

Wait — this gives $V_{prot} > V_{prem}$, which is wrong. The issue: the protection leg integral should use the **default density** $\lambda e^{-\lambda u}$, not $\lambda e^{-\lambda u}$ times survival — let me redo.

The protection leg is $(1-R)\int_0^T P(t,u) \lambda(u) \mathbb{Q}(\tau > u) du = (1-R)\lambda \int_0^T e^{-ru} e^{-\lambda u} du = (1-R)\lambda \frac{1 - e^{-(r+\lambda)T}}{r+\lambda}$. For $r = 0.03$, $\lambda = 0.0333$, $T = 5$: $(0.6)(0.0333)\frac{1 - e^{-0.0633 \times 5}}{0.0633} = 0.02 \times \frac{1 - e^{-0.3165}}{0.0633} = 0.02 \times \frac{1 - 0.729}{0.0633} = 0.02 \times 4.28 = 0.0856$. So $V_{prot} \approx 0.0856$ — matching $V_{prem} \approx 0.086$. Good, the CDS is roughly at par (small difference due to discretization).

### 11.2.4 The credit triangle

The relationship $s \approx \lambda(1-R)$ is the **credit triangle** — it links spread, hazard rate, and recovery. For investment-grade credits ($s \sim 100$bp, $R \sim 40\%$), $\lambda \sim 1.67\%$; for high-yield ($s \sim 500$bp), $\lambda \sim 8.3\%$. The triangle is approximate — real CDS pricing uses the full integral with term structure of hazard rates.

### 11.2.5 CDS valuation after inception

For an existing CDS with spread $s_{old}$ and current market spread $s_{new}$, the value to the protection buyer is

$$V_{CDS} = (s_{new} - s_{old}) \cdot \text{RPV01} + \text{accrual},$$

where RPV01 (risky present value of 1bp) is the risky annuity $\sum_i \Delta t_i P(t,T_i) \mathbb{Q}(\tau > T_i)$. If spreads widen ($s_{new} > s_{old}$), the protection buyer gains; if spreads tighten, the buyer loses.

## 11.3 Hazard Rate Models

### 11.3.1 The hazard rate

The hazard rate $\lambda(t)$ is the instantaneous default intensity — the probability of default per unit time, conditional on survival to $t$. The survival probability is

$$\mathbb{Q}(\tau > t) = \exp\left(-\int_0^t \lambda(u)\,du\right).$$

### 11.3.2 Calibration to CDS spreads

The market quotes CDS spreads for standard maturities (1Y, 3Y, 5Y, 7Y, 10Y). The hazard rate curve $\lambda(t)$ is calibrated to these spreads by bootstrapping: solve for $\lambda$ in each maturity bucket so that the model CDS price matches the market spread. This gives a piecewise-constant or piecewise-linear hazard rate curve.

### 11.3.3 Recovery rate

The recovery rate $R$ is the fraction of notional recovered in default. For senior unsecured bonds, $R \sim 40\%$; for subordinated, $R \sim 20\%$; for sovereigns, $R$ varies widely (Argentina ~30%, Greece ~25%). The recovery rate is typically assumed constant but can be modeled stochastically (recovery risk).

### 11.3.4 Reduced-form vs. structural models

- **Reduced-form (intensity) models:** default is an exogenous Poisson process with intensity $\lambda(t)$. Used for CDS pricing — tractable and flexible.
- **Structural models:** default occurs when the firm's asset value falls below a barrier (Merton, 1974). More economically intuitive but harder to calibrate — used for equity-credit models and CDO pricing.

## 11.4 CDS Indices

### 11.4.1 CDX and iTraxx

CDS indices are standardized portfolios of CDS on a fixed basket of reference entities:

- **CDX IG:** 125 investment-grade North American corporates.
- **CDX HY:** 100 high-yield North American corporates.
- **iTraxx Europe:** 125 investment-grade European corporates.
- **iTraxx XO:** 100 crossover (BB/B) European corporates.

The index trades as a single instrument — the spread is the weighted average of constituent spreads. Index options (payer/receiver swaptions on the index) are the most liquid credit options.

### 11.4.2 Index pricing

The index CDS is priced as a portfolio of single-name CDS, but with a simplification: the index spread is a single number, and the index is treated as a single credit with a single hazard rate. This is an approximation — the index's "hazard rate" is the weighted average of constituent hazard rates, adjusted for correlation.

### 11.4.3 Index options

An index payer swaption gives the right to buy protection on the index at a fixed spread. Priced by a model for the index spread's dynamics — typically a shifted-lognormal or normal model calibrated to index option vols. The index option market is the most liquid credit options market.

## 11.5 Credit Modeling: The Merton Model

### 11.5.1 The structural approach

The Merton (1974) model treats the firm's equity as a call option on the firm's assets. The firm's asset value $V_A$ follows GBM; default occurs if $V_A(T) < D$ (debt face value) at maturity $T$. The equity value is

$$E = V_A N(d_1) - D e^{-rT} N(d_2), \quad d_{1,2} = \frac{\ln(V_A/D) + (r + \tfrac12\sigma_A^2)T}{\sigma_A\sqrt{T}} \mp \frac12\sigma_A\sqrt{T},$$

and the default probability is $\mathbb{Q}(V_A(T) < D) = N(-d_2)$. The credit spread is determined by the asset volatility $\sigma_A$ and leverage $D/V_A$.

### 11.5.2 Extensions

- **First-passage models:** default can occur before maturity if $V_A$ hits a barrier — more realistic but harder to solve.
- **Stochastic recovery:** recovery $R$ is random, correlated with default — important for CDO pricing.
- **Jump-diffusion:** asset value has jumps — captures sudden defaults.

The Merton model is the foundation for structural credit models and CDO pricing (§12).

## 11.6 Credit Spreads and the Credit Triangle

### 11.6.1 Spread decomposition

The CDS spread $s$ is approximately $\lambda(1-R)$ — the credit triangle. For a 5Y CDS at 200bp with $R = 40\%$, $\lambda \approx 3.33\%$. The hazard rate is the market's implied default intensity.

### 11.6.2 Spread dynamics

Credit spreads are volatile and mean-reverting. The CDS spread follows a process similar to interest rates but with higher volatility and occasional jumps (on news). Models for spread dynamics include:

- **Hull–White for spreads:** $ds = \kappa(\theta - s)dt + \sigma dW$ — Gaussian, allows negative spreads.
- **CIR for spreads:** $ds = \kappa(\theta - s)dt + \sigma\sqrt{s}dW$ — keeps spreads positive.
- **Lognormal for spreads:** $ds/s = \kappa(\theta - \ln s)dt + \sigma dW$ — for index options.

### 11.6.3 Spread-basis and curve dynamics

The CDS spread curve (spreads by maturity) can invert (short spreads > long spreads) for distressed credits — signaling imminent default. The spread curve dynamics are important for CDS options and forward CDS.

## 11.7 Applications

### 11.7.1 Hedging credit risk

Banks and insurers use CDS to hedge loan portfolios and insurance liabilities. A bank with a loan to a corporate buys CDS protection; if the corporate defaults, the CDS pays off, offsetting the loan loss.

### 11.7.2 Relative value trading

Traders use CDS to express views on credit spreads — buying protection when spreads are tight (expecting widening), selling when spreads are wide (expecting tightening). Index CDS are the most liquid instruments for macro credit views.

### 11.7.3 Structured credit

CDS are the building blocks for CDOs, nth-to-default, and credit-linked notes — the structured credit products that dominate the market (§12).

## 11.8 Summary

Credit default swaps transfer credit risk for a periodic premium; the CDS spread is approximately $\lambda(1-R)$ (the credit triangle). CDS are valued by discounting the premium leg (risky annuity) and protection leg (default integral) under risk-neutral survival probabilities. The hazard rate curve is calibrated to market CDS spreads by bootstrapping. CDS indices (CDX, iTraxx) are standardized portfolios that trade as single instruments. The Merton model provides a structural foundation linking equity and credit; reduced-form models are the practical choice for CDS pricing. Credit derivatives are the building blocks for the structured credit market covered in §12.

## 11.9 CDS Valuation Adjustments and xVA

### 11.9.1 CVA on CDS

A CDS itself has counterparty risk — the protection buyer may default before the protection seller pays, or the protection seller may default before receiving premiums. The CVA on a CDS is the expected loss from counterparty default, computed using the same exposure modeling as for other derivatives.

### 11.9.2 Wrong-way risk

Wrong-way risk occurs when the counterparty's credit quality is correlated with the CDS value — e.g., a bank buys CDS protection on a counterparty that is also its borrower; if the counterparty's credit deteriorates, both the CDS value and the counterparty's default probability increase — double jeopardy. Wrong-way risk is modeled by correlating the counterparty's default intensity with the CDS value.

### 11.9.3 Funding and collateral

CDS are typically collateralized — the protection buyer posts collateral to the protection seller, reducing the exposure. The collateral reduces CVA but introduces funding costs (the collateral must be funded). The net effect is captured by ColVA and FVA.

## 11.10 Credit Events and Settlement

### 11.10.1 Credit events

The 2003 ISDA Credit Derivatives Definitions define the credit events that trigger CDS payment:

- **Bankruptcy:** the reference entity is declared bankrupt or insolvent.
- **Failure to pay:** the reference entity fails to make a payment on its debt.
- **Restructuring:** the reference entity restructures its debt in a way that is adverse to creditors (for corporates only, and only if the CDS includes restructuring as a credit event).
- **Obligation acceleration:** the reference entity's debt is accelerated (made due immediately).
- **Obligation default:** the reference entity defaults on its debt.
- **Repudiation/moratorium:** the reference entity repudiates its debt or declares a moratorium (for sovereigns).

### 11.10.2 Settlement

CDS can be settled by:

- **Physical settlement:** the protection buyer delivers a defaulted bond to the protection seller and receives par — the most common for corporates.
- **Cash settlement:** the protection seller pays $1 - R$ (the loss given default) — more common for sovereigns and indices.

The settlement method affects the recovery rate — physical settlement typically gives higher recovery (the buyer can choose the cheapest-to-deliver bond) while cash settlement gives a fixed recovery.

### 11.10.3 Auction settlement

Since 2005, CDS auctions determine the recovery rate for cash-settled CDS. The auction is run by ISDA — market participants submit bids for defaulted bonds, and the auction determines the final price (recovery rate). The auction process ensures a fair and liquid settlement.

## 11.11 Credit Modeling: Reduced-Form Models in Detail

### 11.11.1 The intensity model

The reduced-form model treats default as an exogenous Poisson process with intensity $\lambda(t)$. The survival probability is

$$\mathbb{Q}(\tau > t) = \exp\left(-\int_0^t \lambda(u)\,du\right),$$

and the default probability density is $\lambda(t)\mathbb{Q}(\tau > t)$. The hazard rate $\lambda(t)$ is calibrated to market CDS spreads.

### 11.11.2 Hazard rate calibration

The hazard rate curve is calibrated to CDS spreads by bootstrapping:

1. For the shortest maturity (e.g., 1Y), solve for the constant hazard rate $\lambda_1$ that makes the model CDS price match the market spread.
2. For the next maturity (e.g., 3Y), solve for $\lambda_2$ (the hazard rate for years 1–3) that matches the 3Y spread, given $\lambda_1$.
3. Continue for longer maturities — each step solves for the hazard rate in that bucket.

The result is a piecewise-constant or piecewise-linear hazard rate curve — the market-implied default intensity term structure.

### 11.11.3 Recovery rate modeling

The recovery rate $R$ is typically assumed constant but can be modeled stochastically — the recovery rate is random and correlated with default. For CDO pricing, stochastic recovery is important — it affects the tranche losses. The recovery rate is typically modeled as $R = R_0 + \sigma_R Z$ where $Z$ is correlated with the default indicator.

## 11.12 Credit Spreads and Market Dynamics

### 11.12.1 Spread drivers

Credit spreads are driven by:

- **Macroeconomic factors:** GDP growth, unemployment, inflation — affect default probabilities.
- **Industry factors:** sector-specific risks (e.g., energy, financials, technology).
- **Firm-specific factors:** leverage, profitability, liquidity, management quality.
- **Market factors:** risk appetite, liquidity, correlation — affect all spreads.

### 11.12.2 Spread dynamics

Credit spreads are volatile and mean-reverting — they spike during crises and revert to normal levels. The spread dynamics are modeled by mean-reverting processes (Hull–White, CIR) or by regime-switching models (calm vs. crisis regimes).

### 11.12.3 Spread curve dynamics

The CDS spread curve (spreads by maturity) can invert (short spreads > long spreads) for distressed credits — signaling imminent default. The spread curve dynamics are important for CDS options and forward CDS.

## 11.13 Applications in Detail

### 11.13.1 Hedging credit risk

Banks and insurers use CDS to hedge loan portfolios and insurance liabilities. A bank with a loan to a corporate buys CDS protection; if the corporate defaults, the CDS pays off, offsetting the loan loss. The hedge is not perfect — basis risk (the difference between the loan's credit quality and the CDS reference entity) and wrong-way risk remain.

### 11.13.2 Relative value trading

Traders use CDS to express views on credit spreads — buying protection when spreads are tight (expecting widening), selling when spreads are wide (expecting tightening). Index CDS are the most liquid instruments for macro credit views.

### 11.13.3 Structured credit

CDS are the building blocks for CDOs, nth-to-default, and credit-linked notes — the structured credit products that dominate the market. The CDS spread is the "price" of credit risk — the structured products transect this risk into different tranches.

### 11.13.4 Credit risk management

CDS are used for credit risk management — banks use CDS to hedge concentrated exposures, insurers use CDS to hedge catastrophe risk, and corporates use CDS to hedge supplier/customer credit risk.

## 11.14 Credit Derivative Risks

### 11.14.1 Credit risk

Credit derivatives are exposed to credit risk — the risk that the reference entity defaults. This is the primary risk for CDS buyers (protection sellers bear the credit risk).

### 11.14.2 Counterparty risk

CDS are OTC derivatives — the counterparty may default. Counterparty risk is managed by CVA/DVA adjustments, collateral agreements, and netting.

### 11.14.3 Basis risk

CDS have basis risk — the risk that the CDS spread differs from the actual credit risk of the hedged exposure. For example, a bank hedging a loan with CDS on the borrower has basis risk if the loan's credit quality differs from the CDS reference entity.

### 11.14.4 Liquidity risk

CDS are OTC — the market is less liquid than equity or rates derivatives. Exiting a position may be difficult, especially for bespoke structures or distressed credits. Liquidity risk is a key concern for large positions.

## 11.15 CDS Index Mechanics in Detail

### 11.15.1 Index construction

CDS indices are standardized portfolios with fixed composition and fixed maturity dates. The CDX IG index, for example, has 125 investment-grade North American corporates with fixed weights (initially equal, then adjusted for defaults). The index rolls every 6 months — a new series is created with updated constituents.

### 11.15.2 Index vs. single-name CDS

The index trades as a single instrument — the spread is the weighted average of constituent spreads. The index is more liquid than single-name CDS (more counterparties, tighter spreads) but has basis risk — the index spread may differ from the weighted average of constituent spreads due to correlation and liquidity.

### 11.15.3 Index options

Index options (payer/receiver swaptions on the index) are the most liquid credit options. They are priced by a model for the index spread's dynamics — typically a shifted-lognormal or normal model calibrated to index option vols. The index option market is the most liquid credit options market.

### 11.15.4 Index basis

The index basis is the difference between the index spread and the weighted average of constituent spreads — it reflects correlation, liquidity, and the cost of hedging the index. The index basis is typically small (~5–20bp) but can widen during stress.

## 11.16 Credit Derivative Risks in Detail

### 11.16.1 Credit risk

Credit derivatives are exposed to credit risk — the risk that the reference entity defaults. This is the primary risk for CDS buyers (protection sellers bear the credit risk).

### 11.16.2 Counterparty risk

CDS are OTC derivatives — the counterparty may default. Counterparty risk is managed by CVA/DVA adjustments, collateral agreements, and netting.

### 11.16.3 Basis risk

CDS have basis risk — the risk that the CDS spread differs from the actual credit risk of the hedged exposure. For example, a bank hedging a loan with CDS on the borrower has basis risk if the loan's credit quality differs from the CDS reference entity.

### 11.16.4 Liquidity risk

CDS are OTC — the market is less liquid than equity or rates derivatives. Exiting a position may be difficult, especially for bespoke structures or distressed credits. Liquidity risk is a key concern for large positions.

### 11.16.5 Model risk

Credit derivatives are sensitive to model choice — the hazard rate model, the recovery rate assumption, and the correlation model all matter. Model risk is a key concern for CDOs and structured credit.

## 11.17 CDS Pricing in Practice

### 11.17.1 Model selection

The choice of pricing model depends on the product:

- **Single-name CDS:** reduced-form hazard rate model — the standard.
- **CDS indices:** Gaussian copula with base correlation — for index tranches.
- **CDS options:** shifted-lognormal or normal model for the spread — for index options.
- **CDS on CDS (CDS squared):** nested models — for correlation trading.

### 11.17.2 Calibration

CDS are priced off the CDS spread curve — the calibration must fit the spreads for standard maturities (1Y, 3Y, 5Y, 7Y, 10Y). The hazard rate curve is calibrated by bootstrapping — solve for the hazard rate in each maturity bucket to match the market spread.

### 11.17.3 Hedging

CDS are hedged by:

- **Delta hedging:** hedge the CDS's sensitivity to the spread — typically done with index CDS or single-name CDS.
- **Gamma hedging:** hedge the CDS's convexity — typically done with CDS options.
- **Static hedging:** use a portfolio of CDS to replicate the CDS payoff — eliminates hedging error but requires many CDS.

**References:** Hull (2023), Ch. 22; Brigo & Mercurio (2006), *Credit Risk Models*; Lando (2004), *Credit Risk Modeling*; Duffie & Singleton (2003), "Credit risk"; Jarrow, Lando & Turnbull (1997), "A Markov model for the term structure of credit risk spreads"; Merton (1974), "On the pricing of corporate debt: the risk structure of interest rates"; O'Kane (2008), *Modelling Single-name and Multi-name Credit Derivatives*.
