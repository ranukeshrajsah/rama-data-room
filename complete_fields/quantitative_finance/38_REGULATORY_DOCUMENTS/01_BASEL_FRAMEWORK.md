---
title: "Regulatory Documents — Basel Framework"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/38_REGULATORY_DOCUMENTS/01_BASEL_FRAMEWORK.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
scope: "Basel I, II, III, IV/FRTB — structure, key provisions, effective dates, and impact on quantitative models."
---
# Regulatory Documents — Basel Framework

**Status:** Deep
**Scope:** Basel I, II, III, IV/FRTB — structure, key provisions, effective dates, and impact on quantitative models.

---

## 1. Basel Framework Overview

The Basel Accords are international banking regulations developed by the Basel Committee on Banking Supervision (BCBS) to promote financial stability. They set minimum capital requirements, risk management standards, and supervisory review processes for banks.

| Accord | Year | Focus | Status |
|--------|------|-------|--------|
| Basel I | 1988 | Credit risk capital | Superseded |
| Basel II | 2006 | Three pillars, IRB, operational risk | Superseded |
| Basel III | 2010–2017 | Leverage, liquidity, capital buffers | Implementing |
| Basel IV / FRTB | 2016/2019 | Market risk overhaul | Phased implementation |

---

## 2. Basel I (1988)

### 2.1 Key Provisions

- **Minimum capital ratio:** 8% of risk-weighted assets (RWA).
- **Credit risk weights:** 0% (OECD governments), 20% (banks), 50% (residential mortgages), 100% (corporates).
- **Market risk:** 1988 amendment added market risk capital (1996).
- **No operational risk capital.**

### 2.2 Limitations

- Crude risk weights; no differentiation within categories.
- No liquidity requirements.
- No leverage ratio.
- Contributed to undercapitalization of trading books.

### 2.3 Impact on Quant Models

- Simple risk-weighted asset calculations.
- No internal models for credit risk.
- Market risk capital based on standardized approach only.

---

## 3. Basel II (2006)

### 3.1 Three Pillars

1. **Minimum capital requirements:** Credit, market, and operational risk.
2. **Supervisory review:** Banks must have adequate capital assessment processes (ICAAP).
3. **Market discipline:** Disclosure requirements.

### 3.2 Credit Risk Approaches

- **Standardized approach:** External ratings mapped to risk weights.
- **IRB (Internal Ratings-Based):**
  - **Foundation IRB:** Banks estimate PD; supervisors provide LGD, EAD.
  - **Advanced IRB:** Banks estimate PD, LGD, EAD.

### 3.3 Operational Risk

- **Basic Indicator Approach:** 15% of gross income.
- **Standardized Approach:** Business line-specific percentages.
- **Advanced Measurement Approach (AMA):** Internal models (later removed in Basel III).

### 3.4 Market Risk

- **Standardized approach:** Risk weights by asset class.
- **Internal models approach (IMA):** VaR-based capital (later replaced by ES in FRTB).

### 3.5 Impact on Quant Models

- **IRB credit models:** PD, LGD, EAD estimation required.
- **VaR models:** 99% 10-day VaR for market risk capital.
- **Stress testing:** Required but less prescriptive than Basel III.
- **Model validation:** SR 11-7 (Fed) codified model risk management.

---

## 4. Basel III (2010–2017)

### 4.1 Capital Requirements

- **Common Equity Tier 1 (CET1):** 4.5% minimum.
- **Tier 1 capital:** 6% minimum.
- **Total capital:** 8% minimum.
- **Capital conservation buffer:** 2.5% CET1.
- **Countercyclical buffer:** 0–2.5% CET1.
- **G-SIB surcharge:** 1–3.5% additional CET1 for global systemically important banks.

### 4.2 Leverage Ratio

- **Tier 1 leverage ratio:** 3% minimum (4% for G-SIBs proposed).
- **Denominator:** On-balance sheet + off-balance sheet exposures (no risk weights).

### 4.3 Liquidity Requirements

- **Liquidity Coverage Ratio (LCR):** 30-day stressed net cash outflows / high-quality liquid assets ≥ 100%.
- **Net Stable Funding Ratio (NSFR):** Available stable funding / required stable funding ≥ 100%.

### 4.4 Additional Requirements

- **Counterparty credit risk:** CVA capital, stressed VaR for CCR.
- **Large exposures:** Limits on single counterparty exposure.
- **Interest rate risk in banking book (IRRBB):** Standardized framework.

### 4.5 Impact on Quant Models

- **ES replaces VaR:** FRTB mandates Expected Shortfall at 97.5%.
- **Stressed VaR:** Required for market risk capital.
- **Liquidity models:** LCR, NSFR require cash flow projections.
- **CVA models:** Counterparty credit valuation adjustment.
- **Leverage ratio:** Simple exposure calculation; no netting benefits.

---

## 5. Basel IV / FRTB (2016/2019)

### 5.1 Fundamental Review of the Trading Book (FRTB)

**Key changes:**
- **Expected Shortfall (ES)** replaces VaR at 97.5% confidence.
- **Liquidity horizons:** 10, 20, 40, 60, 120 days depending on risk factor.
- **Standardized approach:** More granular risk weights.
- **Internal models approach (IMA):** Stricter eligibility criteria.
- **Non-modellable risk factors (NMRF):** Penalty for illiquid risk factors.
- **P&L attribution test (PLAT):** Model validation via hypothetical P&L.

### 5.2 Standardized Approach (SA)

- **Delta risk:** Sensitivity-based method (risk weights by risk class).
- **Vega risk:** Volatility sensitivity.
- **Curvature risk:** Gamma risk.
- **Default risk:** Jump-to-default risk.

### 5.3 Internal Models Approach (IMA)

- **Expected Shortfall:** Must be calibrated to stressed period.
- **Liquidity horizons:** Must use prescribed horizons.
- **NMRF:** Risk factors not meeting eligibility criteria receive punitive capital.
- **PLAT:** Hypothetical P&L must correlate with risk-theoretical P&L.

### 5.4 Implementation Timeline

| Phase | Date | Requirement |
|-------|------|-------------|
| FRTB SA | Jan 2023 | Standardized approach mandatory |
| FRTB IMA | Jan 2023 | Internal models (with delays in some jurisdictions) |
| Output floor | Jan 2023 | 50% of SA capital as floor (rising to 72.5% by 2028) |

### 5.5 Impact on Quant Models

- **ES models:** Must use coherent risk measure; spectral risk measures acceptable.
- **Stressed calibration:** Must use worst 12-month period in last 7 years.
- **Liquidity horizons:** Must model liquidity risk explicitly.
- **NMRF identification:** Must classify risk factors; punitive treatment for illiquid.
- **PLAT:** Requires accurate P&L attribution; challenging for complex models.
- **Standardized approach:** Many banks will use SA due to IMA complexity.

---

## 6. Key Quantitative Provisions

### 6.1 Risk-Weighted Assets (RWA)

$$RWA = \sum_i w_i \times EAD_i$$

where $w_i$ is risk weight, $EAD_i$ is exposure at default.

### 6.2 Capital Ratio

$$\text{Capital Ratio} = \frac{\text{Capital}}{RWA}$$

### 6.3 Leverage Ratio

$$\text{Leverage Ratio} = \frac{\text{Tier 1 Capital}}{\text{Total Exposure}}$$

### 6.4 LCR

$$LCR = \frac{HQLA}{\text{Net Cash Outflows}_{30d}} \geq 100\%$$

### 6.5 NSFR

$$NSFR = \frac{\text{Available Stable Funding}}{\text{Required Stable Funding}} \geq 100\%$$

### 6.6 Expected Shortfall (FRTB)

$$ES_{97.5\%} = -E[R | R \leq VaR_{97.5\%}]$$

Calculated over prescribed liquidity horizon with stressed calibration.

---

## 7. Model Risk Management (SR 11-7)

**Source:** Federal Reserve Supervisory Guidance on Model Risk Management (2011).

**Key requirements:**
- **Model validation:** Independent validation before use.
- **Ongoing monitoring:** Performance monitoring, benchmarking.
- **Governance:** Model inventory, ownership, approval process.
- **Documentation:** Model methodology, limitations, assumptions.
- **Effective challenge:** Independent challenge to model development.

**Impact on quant models:**
- All models used for capital, pricing, or risk must be validated.
- Documentation must be comprehensive.
- Regular backtesting and benchmarking required.
- Material model changes require re-validation.

---

## 8. Comparison: Basel II vs. Basel III vs. FRTB

| Feature | Basel II | Basel III | FRTB |
|---------|----------|-----------|------|
| Market risk measure | VaR 99% | VaR 99% + stressed VaR | ES 97.5% |
| Credit risk | IRB allowed | IRB with constraints | N/A |
| Leverage ratio | No | Yes (3%) | Yes |
| Liquidity | No | LCR, NSFR | N/A |
| Operational risk | AMA allowed | Standardized | N/A |
| Model validation | SR 11-7 | SR 11-7 | PLAT + SR 11-7 |

---

## 9. Implementation Challenges

1. **Data quality:** FRTB requires granular risk factor data; many banks lack it.
2. **Model complexity:** IMA eligibility criteria are strict; many banks will use SA.
3. **Computational cost:** ES calculation over liquidity horizons is computationally intensive.
4. **NMRF identification:** Classifying risk factors as modellable is challenging.
5. **PLAT:** Requires accurate P&L attribution; complex models may fail.
6. **Output floor:** SA capital floor limits IMA benefits; many banks will see capital increase.

---

## 10. References

- BCBS (1988, 2006, 2010, 2017, 2019), Basel framework documents — bis.org/bcbs/.
- Fed (2011), SR 11-7 Supervisory Guidance on Model Risk Management.
- BCBS (2019), *Minimum Capital Requirements for Market Risk* (FRTB).
- BIS (2023), *Basel III Monitoring Report*.
