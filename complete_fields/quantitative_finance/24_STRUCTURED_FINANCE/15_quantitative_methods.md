---
title: "15. Structured Finance Quantitative Methods: Cash Flow Modeling, Copulas, and Deal Analytics"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/24_STRUCTURED_FINANCE/15_quantitative_methods.md
document_type: document
last_reviewed: 2026-11-30
---
# 15. Structured Finance Quantitative Methods: Cash Flow Modeling, Copulas, and Deal Analytics

## 15.1 Introduction

This chapter develops the quantitative machinery behind structured finance: the cash flow modeling that projects pool performance, the prepayment and default models that drive cash flows, the Gaussian copula and its extensions for tranche pricing, the OC/IC test mechanics for CLOs, and the analytics used to evaluate structured products (yield, duration, OAS, IRR). It is the quantitative companion to the conceptual chapters 02–14.

**Canonical references.. Fabozzi, *The Handbook of Fixed Income Securities*; Li (2000); Hull & White on CDO pricing; O'Kane, *Modelling Single-name and Multi-name Credit Derivatives*; "The Handbook of Mortgage-Backed Securities"; S&P/Moody's presale reports; "The Econometrics of Financial Markets" by Campbell, Lo & MacKinlay.

## 15.1 The Cash Flow Model

### 15.1.1 The pool projection

A structured deal's cash flows are projected by modeling the underlying pool:

1. **Pool characteristics**: number of loans, balances, coupons, maturities, prepayment/default assumptions.
2. **Monthly projection**: for each month, compute scheduled payments, prepayments, defaults, recoveries.
3. **Waterfall allocation**: allocate collections to tranches per the waterfall.
4. **Coverage tests**: check OC/IC tests each period.
5. **Tranche balances**: update tranche balances as principal is paid.

![European call & put payoff at expiry](assets/option_payoff.png) <!-- asset:quantitative_finance-option_payoff.png -->

### 15.1.2 The amortization schedule

For a mortgage pool, each loan amortizes:

$$
\text{payment}_t = P \cdot \frac{r(1+r)^n}{(1+r)^n - 1},
$$

where $P$ = principal, $r$ = monthly rate, $n$ = remaining months. The payment splits into interest ($\text{balance} \times r$) and principal (payment − interest).

### 15.1.3 Prepayment in the model

Prepayments are modeled via SMM/CPR (§09.05):

$$
\text{prepayment}_t = \text{SMM}_t \times (\text{balance}_{t-1} - \text{scheduled principal}_t).
$$

SMM is projected from a prepayment model — rate incentive, seasoning, burnout.

### 15.1.4 Default and recovery in the model

Defaults reduce the pool balance and trigger recoveries:

- **Default**: loan balance × default rate → loss.
- **Recovery**: recovered amount = balance × (1 − LGD) — received after a lag.
- **Loss allocation**: losses hit excess spread → OC → tranche principal.


















## 15.2 Prepayment Modeling Mathematics

### 15.2.1 The prepayment function

A production prepayment model:

$$
\mathrm{CPR}_t = \min\Big(\mathrm{CPR}_{\max},\ \mathrm{CPR}_{\text{base}}(t) + \alpha \cdot \max(0, WAC - r_t) + \beta \cdot \text{turnover}_t\Big),
$$

where:

- $\mathrm{CPR}_{\text{base}}(t)$ = seasoning ramp (rises from ~1% to ~6% over 30 months).
- $WAC - r_t$ = refinancing incentive (pool WAC minus current mortgage rate).
- $\alpha$ = rate sensitivity.
- $\text{turnover}_t$ = housing turnover (moving-related prepayments).
- $\beta$ = turnover sensitivity.

### 15.2.2 Burnout

Pools that have prepaid fast are "burned out" — remaining borrowers are less rate-sensitive. The model tracks burnout: $\text{burnout}_t = 1 - \text{actual CPR} / \text{expected CPR}$ — higher burnout → lower future prepayment sensitivity.

### 15.2.3 The OAS computation

OAS is found by root-finding: find the spread $s$ such that

$$
P_{\text{market}} = \sum_{\text{paths}} w \cdot \sum_t \frac{CF_t(\text{path})}{\prod_{s' \le t}(1 + r_{s'}(\text{path}) + s)},
$$

where $CF_t$ depends on prepayments (which depend on rates). This requires simulating rate paths, computing prepayments at each node, and solving for $s$.

## 15.3 Default Modeling Mathematics

### 15.3.1 The hazard rate

Default is modeled as a hazard rate $\lambda(t)$ — the instantaneous default probability:

$$
\mathbb{P}(\text{survive to } t) = \exp\left(-\int_0^t \lambda(s)\,ds\right).
$$

The hazard rate depends on loan characteristics and macro factors:

$$
\lambda(t) = \lambda_0 \cdot f(\text{FICO}, \text{LTV}, \text{DTI}) \cdot g(\text{unemployment}, \text{house prices}) \cdot h(\text{seasoning}).
$$

![GBM stock price path (μ=8%, σ=20%, daily steps)](assets/gbm.png) <!-- asset:quantitative_finance-gbm.png -->

### 15.3.2 The competing risks

Prepayment and default are competing risks — a borrower can do either. The model must handle both: the probability of prepayment in month $t$ is conditional on not having prepaid or defaulted before.

### 15.3.3 Recovery modeling

Recovery = foreclosure sale price / loan balance. Modeled as:

$$
\text{recovery}_t = \text{property value}_t \times (1 - \text{foreclosure costs}) / \text{loan balance}_t,
$$

where property value depends on house price index and property type.

## 15.4 The Gaussian Copula: Mathematical Details

### 15.4.1 The one-factor model

For $n$ names with asset returns $X_i$:

$$
X_i = \sqrt{\rho}\, Z + \sqrt{1-\rho}\, \epsilon_i,
$$

where $Z, \epsilon_i \sim N(0,1)$ independent. Name $i$ defaults if $X_i < \Phi^{-1}(p_i)$ where $p_i$ is the marginal default probability.

### 15.4.2 Conditional default probability

Given $Z = z$, defaults are independent:

$$
p_i(z) = \mathbb{P}(X_i < \Phi^{-1}(p_i) | Z = z) = \Phi\left(\frac{\Phi^{-1}(p_i) - \sqrt{\rho}\,z}{\sqrt{1-\rho}}\right).
$$

### 15.4.3 The LHP tranche expected loss

For a homogeneous pool of $n \to \infty$ names, the pool loss fraction conditional on $z$ is $p(z)$. The tranche $(A, D)$ expected loss:

$$
\mathrm{EL}_{A,D} = \int_{-\infty}^{\infty} \max\big(\min(p(z), D) - A,\ 0\big)\,\phi(z)\,dz.
$$

This integral is evaluated numerically (Gauss-Hermite quadrature).

### 15.4.4 Base correlation calibration

For each tranche, find $\rho$ such that the model price matches market. The base correlation for tranche $(A,D)$ uses the equity tranche $(0,D)$:

$$
\text{Tranche}(A,D) = \text{Tranche}(0,D) - \text{Tranche}(0,A).
$$

Root-find $\rho$ for each attachment point — produces the correlation smile.

## 15.5 OC/IC Test Mechanics

### 15.5.1 The OC test formula

For a CLO tranche with attachment $A$:

$$
\text{OC}_{\text{required}} = \frac{1}{1 - A} \quad \text{(e.g., senior tranche 90% attachment → OC} \ge 1.11\text{)}.
$$

Wait — the OC test is: portfolio balance / tranche balance ≥ required ratio. For a senior tranche at 10% subordination (90% of capital), the OC test requires portfolio / senior notes ≥ 1/(0.90) ≈ 1.11 — i.e., the portfolio must exceed senior notes by 11%.

### 15.5.2 The IC test formula

$$
\text{IC}_{\text{required}} = \frac{1}{1 - A_{\text{IC}}},
$$

where $A_{\text{IC}}$ is the interest coverage attachment (typically lower than OC attachment). IC = portfolio interest / tranche interest ≥ required.

### 15.5.3 Turbo mechanics

When a test fails:

- **OC fail**: principal that would go to mezzanine/equity is redirected to repay senior faster.
- **IC fail**: principal collections are used to pay interest (principal trapped).

The waterfall changes dynamically — the "turbo" accelerates deleveraging.

## 15.6 Structured Product Analytics

### 15.6.1 Yield and OAS

For MBS, the yield depends on prepayment assumptions — yield is computed at a given PSA/CPR. OAS is the yield spread over the curve accounting for prepayment optionality.

### 15.6.2 Effective duration and convexity

MBS have **negative convexity** — effective duration changes with rates. Compute effective duration by bumping rates ±25bp and re-pricing with the prepayment model.

### 15.6.3 WAL (weighted average life)

WAL = weighted average time to principal repayment — depends on prepayments. Faster prepayment → shorter WAL.

$$
\text{WAL} = \sum_t t \cdot \frac{\text{principal}_t}{\text{total principal}}.
$$

### 15.6.4 IRR for CLO equity

CLO equity IRR = the discount rate that makes the equity cash flows (contributions and distributions) NPV = 0:

$$
\sum_t \frac{CF_t}{(1+\text{IRR})^t} = 0.
$$

Equity cash flows: initial investment (negative), periodic distributions (positive), final distribution at maturity.

## 15.7 Worked Example: Pricing a CLO Equity Tranche

**Setup**: $300$mm CLO, pool of leveraged loans, WARF equivalent default rate ~2%/year, recovery 70%, 7-year life, reinvestment 4Y + amortization 3Y.

**Cash flow projection:**

- Portfolio yield: Libor+450bp → ~$13.5mm/year interest.
- Debt service: senior ($210mm at Libor+150bp) + mezzanine ($30mm at Libor+350bp) → ~$8mm/year.
- Fees: ~$1mm/year.
- Excess spread: ~$4.5mm/year — absorbs losses.
- Equity distribution: residual after debt service — ~$4.5mm/year if no defaults.

**Default scenario:** assume 2% annual default rate → ~$6mm/year defaults. Losses = defaults × LGD (30%) = ~$1.8mm/year — absorbed by excess spread. Equity still gets ~$2.7mm/year.

**Stress scenario:** 5% default rate → ~$15mm defaults, ~$4.5mm losses — exceeds excess spread → OC/IC tests may fail → turbo → equity impaired.

**IRR**: equity gets ~$4.5mm/year for 7Y + residual at maturity → IRR ~15–18% in base case, negative in stress.

## 15.8 Summary

- **Cash flow model**: project pool amortization, prepayments, defaults, recoveries → allocate per waterfall → update tranche balances.
- **Prepayment model**: CPR = base ramp + rate incentive + turnover; burnout reduces sensitivity.
- **Default model**: hazard rate × loan characteristics × macro factors; competing risks with prepayment.
- **Gaussian copula**: one-factor model for joint defaults; LHP approximation for tranche pricing; base correlation for calibration.
- **OC/IC tests**: coverage ratios that trigger turbo; protect rated tranches.
- **Analytics**: OAS for MBS, effective duration/convexity, WAL, IRR for equity.
- The quantitative machinery is complex but follows a consistent framework: model the pool, project cash flows, allocate per waterfall, compute tranche analytics.
