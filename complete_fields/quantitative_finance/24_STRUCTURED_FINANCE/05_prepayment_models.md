---
title: "05. Prepayment Models: PSA, CPR, SMM and the Modeling Challenge"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/24_STRUCTURED_FINANCE/05_prepayment_models.md
document_type: document
last_reviewed: 2026-11-30
---
# 05. Prepayment Models: PSA, CPR, SMM and the Modeling Challenge

## 5.1 Introduction

Prepayment — borrowers paying off their mortgages early — is the defining risk of mortgage-backed securities. It determines the timing of cash flows, the exposure to interest rate risk, and the realized yield on MBS. Modeling prepayment is one of the hardest problems in fixed income: it depends on interest rates, housing prices, borrower behavior, and macroeconomic conditions in ways that are difficult to capture. This chapter develops the standard prepayment metrics (PSA, CPR, SMM), the option-adjusted spread (OAS) framework that uses them, and the practical models used on desks.

**Canonical references.. Fabozzi, *The Handbook of Mortgage-Backed Securities*; Fabozzi on prepayment models; Schwartz & Torous on prepayment; Richard & Roll on OAS; "Prepayment Risk" literature; Bloomberg/IAS prepayment models.

## 5.2 The Prepayment Metrics

### 5.2.1 Single Monthly Mortality (SMM)

SMM is the monthly prepayment rate — the fraction of the *scheduled* balance that prepays in a month:

$$
\mathrm{SMM}_t = \frac{\text{prepayments in month } t}{\text{scheduled balance at start of month } t}.
$$

SMM is the fundamental unit — all other metrics derive from it.

### 5.2.2 Conditional Prepayment Rate (CPR)

CPR is the annualized prepayment rate:

$$
\mathrm{CPR} = 1 - (1 - \mathrm{SMM})^{12}.
$$

CPR is more intuitive — a CPR of 6% means ~6% of the pool prepays per year. Most MBS analytics quote CPR.

### 5.2.3 Prepayment Speed Assumption (PSA)

PSA is a standardized prepayment *ramp* used as a benchmark:

- **100% PSA**: prepayments start at 0.2% CPR in month 1, increase by 0.2% CPR each month until reaching 6% CPR at month 30, then stay at 6%.
- **50% PSA**: half the 100% PSA ramp.
- **150% PSA**: 1.5× the ramp.

PSA is a *benchmark*, not a model — it doesn't respond to rates or other factors. It's used for pricing comparisons and as a baseline.

### 5.2.4 The CPR/SMM relationship in cash flows

For a pool with scheduled balance $B_t$ at month $t$:

$$
\text{principal}_t = \text{scheduled principal}_t + \text{prepayment}_t = \text{scheduled principal}_t + \text{SMM}_t \times (B_{t-1} - \text{sched principal}_t).
$$

Prepayments accelerate principal return — the investor gets cash sooner but loses future interest.

## 5.3 Why Prepayment Matters

### 5.3.1 The prepayment option

The borrower holds a free option to prepay — typically by refinancing when rates fall. This option is valuable to the borrower and costly to the MBS investor: when rates fall, prepayments surge, the investor gets principal back and must reinvest at lower rates (contraction risk). When rates rise, prepayments slow, the investor is stuck with a below-market coupon (extension risk).

### 5.3.2 Negative convexity

MBS exhibit **negative convexity**: when rates fall, price rises less than a non-prepayable bond (prepayments cap the upside); when rates rise, price falls more (prepayments slow, extension). This makes MBS harder to hedge and value — the OAS framework (below) is the standard solution.

### 5.3.3 Prepayment and yield

For a premium-priced MBS (coupon > current rates), faster prepayment *reduces* yield (principal returned at par, losing the premium); for a discount MBS, faster prepayment *increases* yield (principal returned at par, above the discounted price). The yield-prepayment relationship is non-monotonic — the key insight for MBS valuation.

## 5.4 The Option-Adjusted Spread (OAS)

### 5.4.1 Definition

OAS is the spread over the risk-free (or swap) curve that, when added to the short rate in the pricing model, makes the model price equal to the market price. It accounts for the prepayment option by modeling prepayments as a function of rates.

$$
P_{\text{market}} = \mathbb{E}\left[\sum_t \frac{CF_t}{\prod_{s \le t}(1 + r_s + \text{OAS})}\right]
$$

where $r_s$ is the short rate path and prepayments depend on $r_s$.

### 5.4.2 OAS vs. Z-spread

Z-spread is a static spread assuming no prepayment optionality; OAS is the *option-adjusted* spread that accounts for the prepayment option's value. OAS < Z-spread typically, because the prepayment option has value to the borrower (cost to the investor).

### 5.4.3 OAS and the prepayment model

OAS depends critically on the prepayment model — different models give different OAS for the same MBS. This is why prepayment modeling is the key input to MBS valuation.

## 5.5 Prepayment Models

### 5.5.1 The PSA ramp (benchmark)

The simplest "model" — a fixed ramp. Useful for benchmarking but not for valuation.

### 5.5.2 Rate-dependent models

The standard approach models prepayment as a function of the **refinancing incentive** — the difference between the borrower's current mortgage rate and the prevailing rate for new mortgages:

$$
\text{prepayment}_t = f(\text{refi incentive}, \text{seasoning}, \text{burnout}, \text{macro factors}).
$$

Key components:

- **Refinancing incentive**: $\text{coupon} - \text{current mortgage rate}$. When positive (rates fell), prepayments surge.
- **Seasoning**: prepayments ramp up as the loan seasons (borrowers can't/don't refinance immediately).
- **Burnout**: pools that have already prepaid fast are "burned out" — remaining borrowers are less rate-sensitive.
- **Macro factors**: housing prices, unemployment, turnover.

### 5.5.3 The prepayment function

A typical prepayment model:

$$
\mathrm{CPR}_t = \min\left(\mathrm{CPR}_{\max},\ \mathrm{CPR}_{\text{base}}(t) + \alpha \cdot \max(0, r_{\text{mortgage}} - r_t)\right),
$$

where $\mathrm{CPR}_{\text{base}}(t)$ is the seasoning ramp, $r_{\text{mortgage}}$ the pool's weighted average coupon, $r_t$ the current mortgage rate, and $\alpha$ the rate sensitivity. More sophisticated models use logistic functions and multiple factors.

### 5.5.4 Vector models

Advanced models (e.g., the Bloomberg prepayment model, the "PSA vector") model prepayments as a function of multiple factors: rate incentive, burnout, housing turnover, and macro variables. These are the production standard for agency MBS.

## 5.6 Worked Example: Prepayment Impact on MBS Yield

**Setup.** $100$mm 30Y MBS, coupon 5%, priced at par ($100$). Pool WAC 5%, current mortgage rate 5% (no refi incentive).

**Scenario A: rates fall to 4%.**
- Refi incentive = 1% → prepayments surge to CPR ~20%.
- Investor receives principal at par ($100$) but loses the 5% coupon on prepaid balance — must reinvest at ~4%.
- Yield on the MBS ≈ 4.5% (below the 5% coupon) — the prepayment option cost the investor ~50bp.

**Scenario B: rates rise to 6%.**
- Refi incentive = −1% → prepayments slow to CPR ~2%.
- Investor is stuck with 5% coupon when market is 6% — price falls, yield ≈ 5.5%.
- Extension risk: the MBS duration lengthens as prepayments slow.

**Scenario C: rates stay at 5%.**
- Prepayments at baseline ~6% CPR.
- Yield ≈ 5% (par).

The negative convexity is clear: the MBS underperforms a non-prepayable bond in both rate scenarios.

## 5.7 Prepayment in Different MBS Types

### 5.7.1 Agency vs. private-label

- **Agency (Fannie/Freddie/Ginnie)**: borrowers can refinance into new agency loans — high prepayment sensitivity to rates. Also subject to buyouts (servicers can buy out delinquent loans — a "curtailment" event).
- **Private-label (jumbo, subprime)**: less liquid refinancing market, but still rate-sensitive. Subprime prepayment was driven more by credit (defaults) than rates.

### 5.7.2 ARMs vs. fixed-rate

ARMs have different prepayment dynamics: borrowers refinance when the ARM resets to a higher rate (payment shock) or when rates fall enough to justify refinancing costs. The "rate incentive" is measured differently for ARMs.

### 5.7.3 CMBS

Commercial mortgages prepay differently: defeasance (replacing loan with bonds), refinancing at maturity, and property sale. CMBS prepayment is less rate-sensitive but more event-driven — modeled separately from residential.

## 5.8 Practical Considerations

### 5.8.1 Model calibration

Prepayment models are calibrated to historical prepayment data — the model must fit past CPRs across rate environments. Calibration is ongoing: models are re-estimated as behavior changes (e.g., post-2008 refinancing friction increased).

### 5.8.2 Model risk

Prepayment models are a major source of model risk — a 10% error in prepayment forecast can move MBS value by 1–3%. SR 11-7 model governance applies. Banks must validate prepayment models against realized data.

### 5.8.3 The OAS in practice

OAS is computed by:

1. Choose a prepayment model.
2. Simulate interest rate paths (Hull-White or similar).
3. For each path, compute prepayments and cash flows.
4. Find the OAS that makes the discounted cash flows equal the market price.

This is computationally intensive — the prepayment model is called at every node of the rate tree.

## 5.9 Summary

- **SMM** = monthly prepayment rate; **CPR** = annualized; **PSA** = standardized ramp benchmark.
- Prepayment is the borrower's free option — the key MBS risk.
- **Negative convexity**: MBS underperform in both rate directions due to prepayment asymmetry.
- **OAS** accounts for the prepayment option by modeling prepayments as rate-dependent.
- Prepayment models use refinancing incentive, seasoning, burnout, and macro factors.
- Prepayment modeling is a major source of model risk — critical for MBS valuation and hedging.
