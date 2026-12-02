---
title: "05. Potential Future Exposure, Margin Period of Risk, and Gap Risk"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/09_COUNTERPARTY_RISK_XVA/05_potential_future_exposure_and_gap_risk.md
document_type: document
last_reviewed: 2026-11-30
---
# 05. Potential Future Exposure, Margin Period of Risk, and Gap Risk

## 5.1 Introduction

Potential future exposure (PFE) measures the *upper tail* of the exposure distribution — the exposure we could face at a high percentile — as opposed to the mean EE that drives CVA. PFE is the quantity behind counterparty limits, stress capital, and the margin period of risk (MPOR) calculation. This chapter develops PFE formally, the MPOR/gap-risk framework that governs margined exposure, and the collateralized exposure models that determine how much CVA remains after daily margining.

**Canonical references.** Gregory, *Counterparty Credit Risk*; Canabarro et al. (2003); Gregory on MPOR and gap risk; BCBS/IOSCO *Margin requirements for non-centrally cleared derivatives* (2013); Piterbarg on collateralized exposure.

## 5.2 Potential Future Exposure

### 5.2.1 Definition

At time $t$, the potential future exposure at horizon $\Delta$ and confidence $\alpha$ is

$$
\mathrm{PFE}_\alpha(t,\Delta) = \inf\left\{ x : \mathbb{P}\big(E(t+\Delta) - E(t) \le x\big) \ge \alpha \right\},
$$

or more commonly the absolute exposure percentile:

$$
\mathrm{PFE}_\alpha(t) = \mathrm{PE}_\alpha(t) = \inf\{x : \mathbb{P}(E(t)\le x)\ge\alpha\}.
\]

The distinction: PFE often refers to the *increment* of exposure over a short horizon (the MPOR), while PE refers to the level. In CCR literature they are used loosely; we keep them distinct.

### 5.2.2 PFE vs. EE

For a lognormal-ish exposure distribution, $\mathrm{PE}_{99} \approx \mathrm{EE} \times k$ where $k \approx 2.5$–$4$ depending on portfolio diversification and horizon. A concentrated single-name book has fatter tails (higher $k$); a diversified multi-asset book has thinner tails.

**Worked example.** 10Y swap EE at year 5 = $3.8$mm, PE99 ≈ $13$mm, PE99.9 ≈ $18$mm. A counterparty limit of $20$mm at 99% would be breached in ~1% of scenarios — the limit is set at roughly PE99–PE99.5 for investment-grade names.

### 5.2.3 Uses of PFE

- **Counterparty limits**: max PFE per counterparty, per asset class.
- **Stress testing**: PFE under shocked market scenarios.
- **MPOR calculation**: the margin period of risk is calibrated so that VM + IM covers PFE over the close-out period.
- **Wrong-way buffers**: extra IM for wrong-way names.

## 5.3 The Margin Period of Risk (MPOR)

### 5.3.1 Definition

When a counterparty defaults, the bank cannot immediately close out the trade. There is a period — the **margin period of risk** — during which:

1. The default is detected (usually next business day).
2. The close-out is executed in the market.
3. Any collateral already posted is liquidated.

During this period, the trade continues to move against us. The MPOR is the horizon over which exposure must be covered by collateral. For OTC derivatives it is typically **10 business days** (BCBS/IOSCO standard); for cleared trades it can be shorter (CCP rules); for illiquid collateral or wrong-way names it is longer.

### 5.3.2 Why MPOR matters

Without margining, CVA integrates EE over the full trade life. With daily VM, the *current* exposure is collateralized to ~zero each day, but the MPOR exposure — the change in value over ~10 days — remains uncollateralized. This is the dominant residual CCR exposure for margined books.

### 5.3.3 MPOR exposure model

The MPOR exposure at margin date $t_i$ is the change in portfolio value over $[t_i, t_i + \Delta_{\text{MPOR}}]$:

$$
E^{\text{MPOR}}(t_i) = \max\big(V(t_i + \Delta) - V(t_i) - \text{VM posted},\ 0\big),
$$

where VM posted at $t_i$ covers $V(t_i)$. For a margined netting set, the effective exposure for CVA purposes is the **expected MPOR exposure**:

$$
\mathrm{EE}^{\text{MPOR}}(t_i) = \mathbb{E}\left[\max\big(V(t_i+\Delta) - V(t_i) - C(t_i),\ 0\big)\right],
$$

with $C(t_i)$ the collateral held (VM + IM). This is the "gap risk" exposure.

### 5.3.4 Scaling from uncollateralized to margined exposure

A common approximation scales the uncollateralized EE by the square root of time:

$$
\mathrm{EE}^{\text{margined}}(t) \approx \mathrm{EE}^{\text{uncoll}}(t) \times \sqrt{\frac{\Delta_{\text{MPOR}}}{\text{effective horizon}}} \times \text{volatility factor}.
$$

More precisely, for a diffusion, the 10-day exposure scales as $\sigma \sqrt{\Delta}$ — a 10-day MPOR exposure is roughly $\sqrt{10/252} \approx 20\%$ of the annualized exposure for a single factor, but portfolio effects and the remaining maturity complicate this. Production systems simulate the MPOR explicitly: at each margin date, simulate forward $\Delta$ days and compute the PFE.

## 5.4 Gap Risk

### 5.4.1 Definition

**Gap risk** is the risk that the exposure moves by more than the collateral held during the MPOR — i.e., the collateral is insufficient to cover the close-out value. It arises from:

- **Market jumps**: a large rate/FX/equity move in the MPOR window.
- **Illiquid collateral**: collateral that cannot be sold at its marked value.
- **Wrong-way risk**: exposure and collateral value both deteriorate together.
- **Disputes**: collateral valuation disagreements delay close-out.

### 5.4.2 Gap risk capital

Regulators require capital for gap risk beyond VM: the **CCR capital** includes an MPOR-based exposure at a high percentile (typically 99% over 10 days). IMM banks model the full gap-risk distribution; SA-CCR uses a simplified MPOR-scaled exposure (Chapter 09.09).

### 5.4.3 Quantifying gap risk

For a single risk factor with volatility $\sigma$ and MPOR $\Delta$ (in years), the gap-risk exposure is approximately

$$
E^{\text{gap}} \approx \text{Delta} \times \sigma \sqrt{\Delta} \times \text{Notional} \times \Phi^{-1}(0.99) \times \text{LGD},
$$

where Delta is the portfolio sensitivity. For a $100$mm 10Y swap with DV01 ≈ $80$k/bp and 10-day rate vol ≈ 30bp:

$$
E^{\text{gap}} \approx 80{,}000 \times 30 \times 2.33 \times 0.6 \approx 3.4\text{mm}
$$

— the 99% gap-loss over 10 days. This is why IM is sized to cover ~99% MPOR exposure.

## 5.5 Collateralized Exposure in Detail

### 5.5.1 The collateral account

Let $C(t)$ be the collateral balance (positive = we hold their collateral; negative = we posted). VM keeps $C(t) \approx V(t)$ each margin date. IM keeps an additional buffer $I(t)$ posted by the *posting* party. The net exposure to the counterparty is

$$
E^{\text{net}}(t) = \max\big(V(t) - C(t),\ 0\big) \quad \text{(ignoring our own default)}.
$$

At margin dates, $V - C \approx -I$ (if they posted IM) or $\approx +I$ (if we posted) — small. Between dates, $V$ moves while $C$ is fixed → exposure builds.

### 5.5.2 The effective EE for margined books

The CVA for a margined netting set is computed on the **MPOR exposure profile**, not the full-life EE. For each margin date $t_i$, the relevant exposure is the PFE over $[t_i, t_i+\Delta]$:

$$
\mathrm{EE}^{\text{MPOR}}(t_i) = \mathbb{E}\left[\max\big(\Delta V_{[t_i,t_i+\Delta]} - \text{collateral gap},\ 0\big)\right].
$$

This is typically 1–2 orders of magnitude smaller than uncollateralized EE. A $100$mm swap with daily VM might have uncollateralized EE ~$4$mm but MPOR EE ~$0.3$mm — CVA drops from ~$1$mm to ~$75$k.

### 5.5.3 Initial margin and the MPOR

IM is sized to cover the *expected* MPOR exposure at a high percentile (99% over 10 days for uncleared, per BCBS/IOSCO). The IM model (SIMM or SA-CCR) produces the required collateral; the CVA on a fully margined book is then driven by the *residual* gap beyond IM plus wrong-way effects.

## 5.6 Worked Example: MPOR Exposure for a Rates Swap

**Setup.** $100$mm 10Y payer swap, DV01 $= 80$k/bp, daily VM, 10-day MPOR, 99% confidence.

**Uncollateralized EE** at year 5: ~$3.8$mm (Chapter 09.04).

**MPOR exposure:** over 10 days, rate vol ≈ 30bp (annualized ~120bp → 10-day ~30bp). The 99% rate move ≈ $30 \times 2.33 \approx 70$bp. Exposure change ≈ $80{,}000 \times 70 \approx 5.6$mm — but this is the *total* move; the MPOR exposure relevant for CVA is the *uncovered* part after VM. Since VM settles daily, the relevant exposure is the move *between* the last margin call and default detection + close-out — approximately the 10-day move minus any collateral already held for the MTM. For an at-the-money swap with VM, the residual is the *change* in MTM over MPOR, centered near zero:

$$
E^{\text{MPOR}}_{99} \approx 80{,}000 \times 70 \times \Phi(0.99)\ \text{(one-sided)} \approx 5.6\text{mm} \times 0.5 \approx 2.8\text{mm}.
$$

Hmm — this overstates because VM already collateralized the *level*; the MPOR exposure is the *increment* $V(t+\Delta) - V(t)$, which for a swap is approximately $-\text{DV01} \times \Delta r$ plus gamma. The expected positive increment at 99% ≈ $2.8$mm. IM posted by counterparty (if they are the net poster) covers this; if we are the poster, our IM is at risk only if they default *and* the trade moved in our favor — the asymmetry matters.

The key point: **MPOR exposure ≈ DV01 × MPOR vol × notional × confidence**, and it is the number that IM and CVA must cover. For this swap, ~$2$–$3$mm at 99% over 10 days — which is why IM for a $100$mm 10Y swap is typically $2$–$4$mm under SIMM.

## 5.7 Wrong-Way Amplification of PFE

When exposure and counterparty credit are positively correlated (wrong-way, Chapter 09.08), PFE at high confidence is much higher than the independent case: the scenarios where exposure is highest are exactly those where the counterparty is most likely to default. PFE must then be computed on the *joint* distribution, not the marginal exposure distribution. This is the primary reason wrong-way names command higher IM and CVA charges.

## 5.8 Summary

- **PFE/PE** = high-percentile exposure; drives limits, stress, and MPOR calibration.
- **MPOR** = the ~10-business-day close-out window during which margined exposure is uncollateralized; the residual CCR exposure for margined books.
- **Gap risk** = exposure moving beyond collateral during MPOR; capitalized at ~99% over the MPOR.
- **Collateralized EE** = MPOR-scaled exposure, typically 1–2 orders below uncollateralized EE → CVA drops correspondingly.
- **IM** is sized to cover ~99% MPOR exposure; wrong-way risk amplifies PFE and IM requirements.
