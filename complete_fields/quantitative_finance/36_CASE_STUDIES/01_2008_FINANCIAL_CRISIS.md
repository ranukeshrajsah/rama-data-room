---
title: "Case Study — 2008 Global Financial Crisis: Quantitative Anatomy"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/36_CASE_STUDIES/01_2008_FINANCIAL_CRISIS.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
period: "2007–2009"
theme: "Securitization failure, correlation breakdown, liquidity crisis, and the quant models that failed."
---
# Case Study — 2008 Global Financial Crisis: Quantitative Anatomy

**Status:** Deep
**Period:** 2007–2009
**Theme:** Securitization failure, correlation breakdown, liquidity crisis, and the quant models that failed.

---

## 1. Timeline and Scale

| Date | Event | Market Impact |
|------|-------|---------------|
| Aug 2007 | BNP Paribas freezes funds | First sign of subprime stress |
| Sep 2008 | Lehman Brothers bankruptcy | $639B assets; largest US bankruptcy |
| Sep–Oct 2008 | Money market freeze, TARP | AIG $85B bailout; GM/Ford bailouts |
| Mar 2009 | S&P 500 trough | −57% from Oct 2007 peak |
| 2009–2010 | Recovery begins | Quantitative easing |

---

## 2. The Quantitative Failure Chain

### 2.1 Housing Bubble and Securitization

- US home prices peaked ~2006; subprime mortgages ~20% of originations.
- Securitization chain: mortgages → MBS → CDOs → CDO-squared → ABS CDOs.
- Rating agencies assigned AAA to ~80% of CDO tranches despite underlying subprime exposure.

**Quantitative issue:** Models assumed housing prices would not decline nationally simultaneously — a correlation assumption that proved catastrophically wrong.

### 2.2 Gaussian Copula and CDO Pricing

Li (2000) copula model priced CDO tranches using:
- Uniform pairwise correlation $\rho \approx 0.3$–0.4.
- Large homogeneous pool approximation (Vasicek).

**Failure:** The model assumed constant correlation and ignored:
- Tail dependence (joint defaults in crisis).
- Heterogeneity of underlying assets.
- Dynamic correlation (correlation spikes in crises).

**Numbers:** AAA CDO tranches were priced at ~50bp spreads pre-crisis; by 2008, BBB CDOs traded at 2,000bp+. The model's 99.9% VaR was exceeded by actual losses.

### 2.3 VaR Models in Crisis

Banks' VaR models used:
- 1-year historical data windows (missing the housing downturn).
- Gaussian or Student-t copulas with low tail dependence.
- Static correlation matrices.

**Result:** Reported VaR of ~$1–2B for major dealers; actual losses $10B+ for some (e.g., Citigroup $65B total crisis losses).

### 2.4 Liquidity Models

- Assumed orderly markets with continuous prices.
- Ignored fire sales, margin spirals, and correlated liquidity withdrawal.
- Repo haircuts increased from ~2% to ~20%+ for structured products.

---

## 3. Post-Crisis Regulatory Response

| Regulation | Response |
|------------|----------|
| Basel III | Higher capital, leverage ratio, liquidity coverage (LCR), net stable funding (NSFR) |
| Dodd-Frank | Volcker Rule, swap clearing, stress testing (CCAR) |
| FRTB (Basel IV) | Expected Shortfall replaces VaR, standardized approach |
| EMIR/MiFID II | Central clearing, transaction reporting |

---

## 4. Lessons for Quantitative Finance

1. **Correlation is not constant.** Use regime-switching or copula models with tail dependence.
2. **VaR is not enough.** Expected Shortfall captures tail risk; stress testing essential.
3. **Liquidity is endogenous.** Models must account for fire-sale externalities.
4. **Model risk is real.** SR 11-7 requires model validation; Gaussian copula was a model failure.
5. **Leverage amplifies losses.** Archegos (2021) repeated similar dynamics with total return swaps.

---

## 5. Quantitative Indicators of the Crisis

- **ABX index** (subprime CDO): fell from ~100 to ~30 (2007–2008).
- **TED spread** (3m Libor − 3m T-bill): spiked to ~460bp (Oct 2008).
- **VIX:** peaked at 80.86 (Nov 20, 2008).
- **MOVE index** (Treasury vol): peaked ~360 (Dec 2008).
- **Financial CDS:** AIG CDS ~1,000bp; Lehman ~2,000bp pre-default.

---

## 6. References

- Gorton (2010), *Slapped by the Invisible Hand*.
- Lewis (2010), *The Big Short* (popular account).
- FCIC (2011), *Financial Crisis Inquiry Report*.
- Salmon (2009), "Recipe for Disaster: The Formula That Killed Wall Street," *Wired*.
- MacKenzie (2011), *Trading at the Speed of Light* (Gaussian copula critique).
