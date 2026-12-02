---
title: "02. Basel III and Basel IV: Capital, Liquidity, and Trading Book Reform"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/25_REGULATION_GOVERNANCE/02_basel_iii_iv.md
document_type: document
last_reviewed: 2026-11-30
---
# 02. Basel III and Basel IV: Capital, Liquidity, and Trading Book Reform

## 2.1 Introduction

The Basel Accords are the global standards for bank capital adequacy, set by the Basel Committee on Banking Supervision (BCBS). Basel III (2010–2017) was the post-crisis response — dramatically increasing capital, adding liquidity ratios, and reforming the trading book. Basel IV (2023–2025) is the finalization — refining risk weights, adding the output floor, and completing the FRTB market risk framework. This chapter develops the Basel III/IV framework: capital ratios, the leverage ratio, liquidity ratios (LCR/NSFR), the output floor, and FRTB.

**Canonical references.. BCBS *Basel III: A global regulatory framework*; BCBS *Basel IV: finalising post-crisis reforms*; BCBS *Minimum capital requirements for market risk* (FRTB); BIS Basel framework (bis.org/basel_framework); "The Basel Accords" by Tarullo; BCBS consultative documents.

## 2.2 The Capital Framework

### 2.2.1 The three pillars

Basel's framework has three pillars:

1. **Minimum capital requirements**: the quantitative capital ratios.
2. **Supervisory review**: regulators assess banks' internal capital adequacy.
3. **Market discipline**: disclosure requirements.

### 2.2.2 The capital ratios

Basel III requires banks to hold capital against risk-weighted assets (RWA):

- **CET1 ratio**: Common Equity Tier 1 / RWA ≥ 4.5%.
- **Tier 1 ratio**: Tier 1 capital / RWA ≥ 6%.
- **Total capital ratio**: Total capital / RWA ≥ 8%.
- **CET1 + buffers**: plus capital conservation buffer (2.5%), countercyclical buffer (0–2.5%), and G-SIB surcharge (0–3.5%) → effective CET1 requirement up to ~10.5%.

### 2.2.3 The leverage ratio

The leverage ratio is a non-risk-weighted backstop:

$$
\text{Leverage ratio} = \frac{\text{Tier 1 capital}}{\text{Total exposure}} \ge 3\%.
$$

It captures exposures that the risk-weighted framework might understate — derivatives, off-balance-sheet items, and low-risk-weight assets.

## 2.3 Risk-Weighted Assets (RWA)

### 2.3.1 The standardized approach

RWA = EAD × risk weight × 12.5 (capital = RWA × 8%). Risk weights vary by asset class:

- **Sovereign**: 0% (developed) to 150% (emerging).
- **Bank**: 20%–150% (based on rating).
- **Corporate**: 20%–150% (based on rating).
- **Retail**: 75% (mortgages), 100% (other retail).
- **Equity**: 250%–400%.
- **Securitization**: per SEC-IRBA/SEC-SA.

### 2.3.2 The IRB approach

Banks with approved models use **Internal Ratings-Based (IRB)** approaches:

- **Foundation IRB**: bank estimates PD, uses supervisory LGD/EM.
- **Advanced IRB**: bank estimates PD, LGD, EAD, and maturity.

IRB can reduce RWA for well-managed banks but requires regulatory approval and robust models.

### 2.3.3 The output floor (Basel IV)

Basel IV introduces an **output floor**: a bank's total RWA cannot be less than 72.5% (phased to 75%) of its standardized-approach RWA. This limits the capital benefit of internal models — banks can't get too far below the standardized charge.

## 2.4 Liquidity Ratios

### 2.4.1 Liquidity Coverage Ratio (LCR)

The LCR ensures banks have enough **high-quality liquid assets (HQLA)** to survive a 30-day stress scenario:

$$
\text{LCR} = \frac{\text{HQLA}}{\text{Net cash outflows over 30 days}} \ge 100\%.
$$

HQLA includes central bank reserves, government bonds, and high-quality corporate bonds. The 30-day outflows include deposit run-off, wholesale funding withdrawal, and contingent liabilities.

### 2.4.2 Net Stable Funding Ratio (NSFR)

The NSFR ensures long-term assets are funded by stable funding:

$$
\text{NSFR} = \frac{\text{Available stable funding}}{\text{Required stable funding}} \ge 100\%.
$$

Stable funding includes equity, long-term debt, and stable deposits; required stable funding is based on asset liquidity and maturity.

### 2.4.3 The liquidity framework's purpose

The liquidity ratios prevent the maturity mismatch that caused the 2008 crisis — banks borrowing short to lend long. LCR addresses short-term liquidity; NSFR addresses structural funding.

## 2.5 FRTB: The Trading Book Framework

### 2.5.1 The expected shortfall model

FRTB replaced Value-at-Risk (VaR) with **Expected Shortfall (ES)** — the average loss in the tail beyond VaR. ES is more coherent for fat-tailed distributions.

$$
\text{ES}_\alpha = \mathbb{E}[\text{loss} | \text{loss} > \text{VaR}_\alpha].
$$

### 2.5.2 The standardized approach (SA)

FRTB-SA computes market risk capital from sensitivities to risk factors — delta, vega, curvature — across risk classes (interest rate, equity, FX, commodity, credit). Similar to SA-CCR but for market risk.

### 2.5.3 The internal models approach (IMA)

Banks with approval can use internal models for market risk — but with strict requirements (backtesting, P&L attribution, modellability of risk factors). The IMA is more capital-efficient but harder to qualify for.

### 2.5.4 The boundary issue

FRTB's biggest challenge is the **boundary** between trading book and banking book — where does a position belong? Misclassification can lead to capital arbitrage. The boundary rules are complex and contested.

## 2.6 Basel IV: The Finalization

### 2.6.1 What Basel IV changed

- **Output floor**: 72.5%→75% of standardized RWA.
- **IRB constraints**: removed the 1.06 scaling factor, added input floors (PD, LGD, EAD floors).
- **Standardized approach refinements**: revised risk weights, new asset classes.
- **FRTB finalization**: revised SA and IMA, clarified boundary.
- **Operational risk**: standardized approach (SMA replaced by a new framework).

### 2.6.2 The implementation timeline

Basel IV is being implemented 2023–2025 in most jurisdictions, with the EU implementing via CRR3 (2025) and the US via proposed rules (still pending). The output floor is the most impactful change — it raises capital for banks using internal models.

## 2.7 Worked Example: A Bank's Capital Position

**Setup.** Bank with $100bn RWA (standardized), Tier 1 capital $10bn.

**Basel III requirements:**
- CET1 ≥ 4.5% × $100bn = $4.5bn.
- Tier 1 ≥ 6% × $100bn = $6bn. Bank has $10bn ✓.
- Total ≥ 8% × $100bn = $8bn.
- Plus buffers: 2.5% conservation + 0–2.5% CCyB + G-SIB surcharge.

**Leverage ratio:** Tier 1 / exposure = $10bn / $200bn = 5% ✓ (>3%).

**LCR:** HQLA $20bn / 30-day outflows $15bn = 133% ✓ (>100%).

**NSFR:** stable funding $120bn / required $110bn = 109% ✓.

The bank meets all requirements. Under Basel IV, the output floor might increase RWA if internal models were used — raising the capital requirement.

## 2.8 Summary

- **Basel III/IV** = global bank capital standards: minimum ratios, leverage ratio, liquidity ratios, output floor, FRTB.
- **Capital ratios**: CET1 ≥ 4.5%, Tier 1 ≥ 6%, total ≥ 8%, plus buffers up to ~10.5%.
- **Liquidity**: LCR ≥ 100% (30-day stress), NSFR ≥ 100% (stable funding).
- **FRTB**: expected shortfall replaces VaR; standardized and internal models approaches.
- **Basel IV**: output floor (72.5–75% of standardized), IRB constraints, FRTB finalization.
- Implementation varies by jurisdiction — EU CRR3 (2025), US pending.
