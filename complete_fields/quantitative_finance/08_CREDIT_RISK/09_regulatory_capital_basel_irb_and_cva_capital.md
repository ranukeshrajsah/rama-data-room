---
title: "09. Regulatory Capital: Basel IRB, Standardized Approach, and CVA Capital"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/08_CREDIT_RISK/09_regulatory_capital_basel_irb_and_cva_capital.md
document_type: document
last_reviewed: 2026-11-30
---
# 09. Regulatory Capital: Basel IRB, Standardized Approach, and CVA Capital

## 9.1 Introduction

Regulatory capital requirements translate credit-risk models into minimum capital holdings. This chapter develops the Basel framework: the standardized approach (rating-based risk weights), the Internal Ratings-Based (IRB) approach (bank-estimated PD/LGD/EAD fed into the ASRF capital formula), the leverage ratio and output floors, CVA capital for counterparty risk, and the evolution from Basel II to Basel III to Basel IV output floors. The chapter connects the portfolio models of Chapters 08.06–08.08 to the regulatory formulas that determine bank capital.

**Canonical references.** Basel Committee on Banking Supervision, *International Convergence of Capital Measurement and Capital Standards* (Basel II, 2006; Basel III, 2010–2017); *Basel III: Finalising post-crisis reforms* (2017); Gordy (2003); BCBS CRE36 (IRB risk-weight functions); Gregory, *The xVA Challenge* (CVA capital).

## 9.2 The Basel Framework Overview

### 9.2.1 Three pillars

- **Pillar 1**: minimum capital requirements — credit risk, market risk, operational risk.
- **Pillar 2**: supervisory review — banks' own capital adequacy assessments (ICAAP), supervisors' evaluations.
- **Pillar 3**: market discipline — disclosure requirements.

Minimum capital = 8% of risk-weighted assets (RWA); Common Equity Tier 1 (CET1) must be ≥4.5% of RWA, Tier 1 ≥6%, total ≥8% (with buffers: conservation buffer 2.5%, countercyclical up to 2.5%, G-SIB surcharge up to 3.5%).

### 9.2.2 Credit RWA under standardized vs. IRB

- **Standardized approach**: risk weights assigned by external rating (or standardized credit assessment) and asset class — e.g., AAA/AA 20%, A 50%, BBB 100%, BB 150%, B 150%+, unrated 100%; sovereigns vary by rating; retail has prescribed weights.
- **IRB approach**: banks estimate PD, LGD, EAD, maturity internally; capital computed via the ASRF formula (Chapter 08.06.3). IRB has two variants: **foundation IRB (F-IRB)** — bank estimates PD and maturity, supervisors prescribe LGD/EAD; **advanced IRB (A-IRB)** — bank estimates all parameters.

## 9.3 The IRB Risk-Weight Function

### 9.3.1 Corporate exposures

For a corporate exposure with PD, LGD, maturity $M$ (capped 1–5Y), the capital requirement per unit exposure is

$$K = \left[LGD\times\Phi\left(\frac{\Phi^{-1}(PD)+\sqrt{\rho}\,\Phi^{-1}(0.999)}{\sqrt{1-\rho}}\right) - PD\times LGD\right]\times MA,$$

with asset correlation

$$\rho = 0.12\times\frac{1-e^{-50PD}}{1-e^{-50}} + 0.24\times\left(1-\frac{1-e^{-50PD}}{1-e^{-50}}\right),$$

and maturity adjustment

$$MA = \frac{1+(M-2.5)\times b(PD)}{1-1.5\times b(PD)}, \quad b(PD) = [0.11852-0.05478\ln(PD)]^2.$$

Risk-weighted asset $= K\times12.5\times EAD$ (the 12.5 converts capital to RWA at 8%).

**Worked example** (computed in Chapter 08.06.3): PD 1%, LGD 45%, M 2.5 → $K≈7.4\%$, RWA $=0.074\times12.5=92.5\%$ of EAD. A $\$100$mm exposure → $\$92.5$mm RWA → capital at 8% = $\$7.4$mm.

### 9.3.2 Asset-class correlations

- **Financial institutions**: $\rho$ multiplied by 1.25 (Basel III).
- **Sovereigns**: same formula as corporates (can use own estimates).
- **Banks**: treated as financial institutions.
- **Retail**: separate formulas — residential mortgages $\rho=0.15$; qualifying revolving retail $\rho=0.04$; other retail $\rho=0.03\frac{1-e^{-35PD}}{1-e^{-35}}+0.16(\cdot)$.
- **Equity**: PD=100% treatment or 190%/370% risk weights depending on approach.

### 9.3.3 PD floors and downturn adjustments

PDs are floored (0.03% for corporates/banks, 0.05% for sovereigns under some jurisdictions) and must reflect **downturn** conditions — through-the-cycle estimates adjusted for adverse scenarios. LGDs are downturn LGDs (higher than average). This builds procyclicality dampeners into IRB.

## 9.4 CVA Capital

### 9.4.1 The CVA charge

Counterparty credit risk on derivatives generates CVA losses; Basel requires capital for CVA risk separately from default risk. Under **Basel III standardized CVA (SA-CVA)** and **basic CVA (BA-CVA)**:

- **BA-CVA** (simpler): capital $= 2.33\times\sqrt{(0.5\times\sum_i w_i\times CVA_i)^2}$ — a formula based on CVA sensitivities.
- **SA-CVA**: full sensitivity-based approach — CVA vega, delta, curvature exposures to risk factors (credit spreads, equity, rates, FX, commodity), aggregated with prescribed correlations.

The CVA capital charge recognizes that CVA is a market-risk-like exposure (sensitivities to spread/vol moves), not just a default-risk charge. For large derivatives books, CVA capital can exceed default-risk capital — a major post-crisis cost.

### 9.4.2 Worked example (BA-CVA, simplified)

Portfolio CVA $= \$50$mm, regulator scalar $\rho=0.5$: BA-CVA capital $\approx 2.33\times\sqrt{\sum (0.5\times CVA_i)^2 + \text{cross terms}}$. For a single counterparty, simplified: $K_{CVA} \approx 2.33\times0.5\times50{,}000{,}000 = \$58{,}250{,}000$?? — this is the formula's scaling; actual BA-CVA uses exposure-level aggregation. The point: CVA capital is a substantial charge on derivatives books.

## 9.5 Leverage Ratio, Output Floor, and Basel IV

### 9.5.1 Leverage ratio

Tier 1 capital / total exposure ≥ 3% (with G-SIB buffer up to 2%). The leverage ratio is model-independent — it catches excessive leverage that risk-weighted measures miss (e.g., low-risk-weight assets like sovereigns or residential mortgages).

### 9.5.2 Output floor (Basel III finalization)

The 2017 reforms introduced a **72.5% output floor**: total RWA under internal models cannot fall below 72.5% of standardized-approach RWA, phasing in to 2028. This limits banks' ability to use internal models to reduce capital below standardized levels — a response to crisis-era arbitrage where banks held low-risk-weight assets that proved risky.

### 9.5.3 Standardized approach constraints

Basel IV constraints: removal of IRB for certain exposures (banks, large corporates must use standardized), PD/LGD input floors, removal of the 1.06 scaling factor. The direction: less model reliance, more standardized conservatism.

## 9.6 Economic Capital vs. Regulatory Capital

Banks maintain both:

- **Regulatory capital**: Basel minimums; determines constraints and disclosure.
- **Economic capital (EC)**: bank's own estimate of capital needed for target solvency (e.g., 99.9% 1Y) — typically exceeds regulatory for well-diversified books, may be lower for concentrated risk.

The gap $EC - RC$ drives strategic decisions: return-on-regulatory-capital (RORC) vs. return-on-economic-capital (ROEC) pricing; capital allocation; business mix. Post-crisis, banks hold capital well above minimums (CET1 ratios ~13–15% vs. 4.5% minimum) due to market expectations, stress-test results, and buffer requirements.

## 9.7 Worked Examples

**Example 1 (IRB vs standardized).** BBB corporate, PD 0.5%, LGD 45%, M 2.5: IRB K ≈ 5.2% → RWA 65%; standardized BBB = 100% RWA → IRB saves 35% capital. For equity, standardized may be cheaper — business-mix arbitrage Basel IV restricts.

**Example 2 (CVA capital impact).** A bank with $10bn derivatives notional and $200mm CVA might face $50–150mm CVA capital charge — comparable to credit-risk capital on the underlying trades. This is why CVA desks hedge CVA and why cleared trades (lower CVA) are favored.

## 9.8 Summary

Regulatory capital operationalizes credit-risk models: standardized approach assigns rating-based risk weights; IRB feeds bank-estimated PD/LGD/EAD into the ASRF formula with prescribed correlations and maturity adjustments; CVA capital charges separately for counterparty valuation adjustments; leverage ratio and output floors constrain model arbitrage. Basel II→III→IV evolution increased conservatism and reduced internal-model discretion. Chapters 08.10–08.11 cover provisioning (IFRS 9/CECL) and the interaction between accounting and regulatory capital.
