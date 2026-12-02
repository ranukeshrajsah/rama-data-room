---
title: "08. Credit Portfolio Simulation: CreditVaR, Expected Shortfall, and Wrong-Way Risk"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/08_CREDIT_RISK/08_credit_portfolio_simulation_and_wrong_way_risk.md
document_type: document
last_reviewed: 2026-11-30
---
# 08. Credit Portfolio Simulation: CreditVaR, Expected Shortfall, and Wrong-Way Risk

## 8.1 Introduction

Portfolio credit risk is measured by simulating joint default and migration scenarios to obtain the loss distribution — its mean (expected loss), volatility (unexpected loss), and tail quantiles (VaR, expected shortfall). This chapter develops Monte Carlo methods for credit portfolio risk (CreditMetrics-style and intensity-based), the treatment of wrong-way risk (correlation between exposure and default), credit stress testing, and the practical issues — granularity, correlation uncertainty, and model risk — that dominate production credit risk systems.

**Canonical references.** Bluhm–Overbeck–Wagner, Ch. 6–7; Lando, *Credit Risk Modeling*, Ch. 7–8; Pykhtin & Dev (2002) on wrong-way risk; Gregory, *The xVA Challenge* (CVA/WWR); Tasche, *Credit Risk Modeling*.

## 8.2 Credit Portfolio Monte Carlo

### 8.2.1 The general algorithm

For a portfolio of $n$ obligors with exposures $EAD_i$, PDs, LGDs, and correlations:

1. **Specify marginal default/migration models**: each obligor's rating transition or default-time distribution over the horizon (physical measure for risk, risk-neutral for pricing).
2. **Specify dependence**: correlation matrix $\Sigma$ on asset returns or latent factors driving defaults (Gaussian copula, t-copula, or reduced-form intensities with common factors).
3. **Simulate**: generate $M$ scenarios of correlated factors/defaults.
4. **Revalue**: for each scenario, compute portfolio value — defaults trigger LGD losses, migrations trigger spread revaluation, market moves trigger exposure changes.
5. **Aggregate**: loss distribution $L^{(m)}$ → EL, UL, VaR, ES.

### 8.2.2 Rating-migration simulation (CreditMetrics)

Using transition matrices and asset-return thresholds (Chapter 08.06.2): simulate correlated asset returns → map to rating outcomes → revalue positions via spread-duration approximations or full repricing. The revaluation step is the computational bottleneck: for each obligor in each scenario, compute the price change from rating migration. Practical implementations use:

- **Spread-duration approximation**: $\Delta V \approx -D_{mod}\times V\times\Delta s$ where $\Delta s$ is the spread change for the rating transition (from historical average spreads by rating).
- **Full revaluation**: reprice each bond/swap under simulated spreads — expensive but accurate.

### 8.2.3 Intensity-based simulation (reduced-form)

For derivatives and structured products, simulate default times directly via Cox processes: each obligor's intensity $h_i(t) = h_i^{idio}(t) + h_i^{sys}(t;X_t)$ where $X_t$ is the systematic factor path. Simulate $X_t$ paths, then obligor defaults conditional on $X$. This handles continuous time, stochastic spreads, and wrong-way risk naturally (correlate $X$ with market factors). This is the standard for XVA exposure simulation (Chapter 09.02).

### 8.2.4 Computational considerations

- **Granularity**: small portfolios have idiosyncratic risk the ASRF misses; Monte Carlo captures it. For $n<100$, simulation is essential; for $n>1000$, ASRF approximations suffice for UL.
- **Variance reduction**: antithetic variates (simulate $Z$ and $-Z$), control variates (use ASRF or LHP as control), importance sampling (oversample bad states for tail estimation).
- **Tail estimation**: VaR at 99.9% requires many scenarios — 100k+ for stable estimates; importance sampling or extreme-value theory (fit GPD to tail losses) reduces required scenarios.
- **Correlation uncertainty**: the biggest model risk — correlations are estimated with error, and they rise in crises. Sensitivity analysis: recompute VaR at $\rho\pm$20%; report ranges.








## 8.3 CreditVaR and Expected Shortfall

### 8.3.1 Definitions

For portfolio loss $L$ over horizon $T$:

- **CreditVaR**: $VaR_\alpha = \inf\{x: \Pr(L\le x)\ge\alpha\}$ — the loss not exceeded with probability $\alpha$.
- **Expected shortfall**: $ES_\alpha = \mathbb{E}[L | L > VaR_\alpha]$ — mean loss in the tail; coherent (subadditive) unlike VaR.
- **Unexpected loss**: $UL = ES_{99.9} - EL$ or $\sigma_L$ — the capital-relevant quantity.

### 8.3.2 Worked example: credit VaR

Portfolio: 50 corporates, $\$1$mm each, average PD 1%, LGD 50%, average correlation 0.15. EL $= 50\times0.01\times0.5\times1{,}000{,}000 = \$250{,}000$. 99% CreditVaR via Monte Carlo: simulate correlated defaults; typical result ~$1.5–2.5$mm (6–10× EL). 99.9% VaR ~$3–4$mm. The ratio VaR/EL grows with correlation and concentration.

### 8.3.3 Marginal contribution to risk

For capital allocation, decompose portfolio VaR/ES into obligor contributions:

$$MCTR_i = \frac{\partial VaR}{\partial w_i} \approx \mathbb{E}[L_i | L = VaR] \quad\text{(for ES: } \mathbb{E}[L_i | L > VaR]\text{)},$$

estimated from the same Monte Carlo scenarios (which scenarios are in the tail). This allocates capital by marginal risk contribution — the basis of risk-adjusted pricing (RAROC) and limit setting.

## 8.4 Wrong-Way Risk

### 8.4.1 Definition

**Wrong-way risk (WWR)** is the adverse correlation between exposure and default probability: the exposure is highest exactly when the counterparty is most likely to default. **Right-way risk** is the favorable correlation. WWR arises when:

- The counterparty's credit quality is correlated with the market factors driving exposure (e.g., an oil producer hedging with an oil-company counterparty — oil price falls hurt both the hedge value and the counterparty's credit).
- The counterparty's own obligations reference the same risk factor (e.g., buying CDS protection on a bank from that bank, or a swap with a counterparty whose business is the underlying).
- Collateral or guarantees are posted in assets correlated with the counterparty's credit.

### 8.4.2 Modeling approaches

1. **Explicit correlation**: model the counterparty's intensity $h_t$ as correlated with the market factors driving exposure $V_t$. In reduced-form: $dh_t = \kappa(\theta-X_t)dt + \dots$ where $X_t$ is the same factor driving rates/FX/equity. The CVA integral then has $EE(t)$ and $PD(t)$ positively correlated — CVA increases.
2. **Scenario/stress add-ons**: identify WWR scenarios (e.g., "oil at $40" for an oil hedger), revalue exposure and default jointly, compute CVA under the stressed correlation.
3. **Copula on (exposure, default)**: model the joint distribution of future exposure and default indicator via a copula — Gaussian copula with correlation parameter estimated from historical co-movements.

### 8.4.3 Quantification

WWR is measured by the **WWR add-on**: $CVA_{WWR} = CVA_{correlated} - CVA_{independent}$. For a receiver swap with a counterparty whose credit spreads widen when rates fall (typical for rate-sensitive financials), the exposure (positive when rates fall) correlates with default risk → positive WWR add-on. Empirical WWR add-ons range from a few % of CVA for diversified portfolios to 50%+ for concentrated, factor-aligned exposures.

### 8.4.4 Worked example: oil hedger WWR

A producer sells oil forward via swaps with Counterparty X (an oil major). If oil falls to $40: (i) the swap's mark-to-market to the producer worsens (they sold at higher prices — actually gains; let's flip: producer *bought* forward to hedge purchases — oil fall gains on hedge but X's credit worsens as an oil producer). Construct: hedger buys oil calls/swaps; oil falls → hedge pays off (good) but X's oil revenue falls → X's PD rises. Exposure and PD both rise in the same scenario → WWR. CVA with WWR might be 2× the independent estimate.

## 8.5 Credit Stress Testing

### 8.5.1 Regulatory and internal stress tests

Basel requires stress testing of credit portfolios: severe but plausible scenarios (recession, rate shock, sector collapse). Internal stress tests extend to WWR scenarios and wrong-way concentrations. Methodology:

1. **Scenario definition**: macro shocks (GDP −5%, unemployment +3%, equity −40%, rates +200bp) mapped to PD/LGD/recovery stresses via historical relationships or expert judgment.
2. **Revaluation**: portfolio losses under stressed PDs/LGDs/correlations; for derivatives, joint exposure-default stress.
3. **Reverse stress**: find the scenario that causes insolvency — often more informative than forward stress.
4. **Reporting**: losses vs. capital, limits, and remediation.

### 8.5.2 Stressed PD/LGD calibration

Stressed PDs are typically 2–4× baseline for IG, higher for HY; stressed LGDs can double (recovery falls in crises — procyclicality). Stressed correlations →1 in severe scenarios (diversification fails). These multipliers are judgment-based, validated against historical crisis episodes (2008, 2020).

## 8.6 Model Risk and Validation

Credit portfolio models face severe model risk:

- **Correlation misspecification**: Gaussian copula's zero tail dependence; historical correlations underestimate crisis correlations.
- **PD/LGD estimation error**: through-the-cycle vs. point-in-time; recovery procyclicality.
- **Wrong-way blindness**: models assuming independence miss the dominant tail risk.
- **Granularity**: concentrated portfolios need name-level simulation; index-level approximations fail.

Validation requires: backtesting against realized losses (rare — need decades), benchmarking against alternative models, sensitivity analysis on correlation and PD/LGD, and stress testing against crisis episodes. The 2008 crisis demonstrated that credit portfolio models calibrated to benign periods catastrophically underestimate tail risk — model risk reserves and conservative correlation assumptions are essential.

## 8.7 Summary

Credit portfolio risk is quantified by Monte Carlo simulation of correlated defaults/migrations, producing loss distributions whose tails (VaR, ES) drive capital and risk limits. Wrong-way risk — the correlation between exposure and default — is the dominant tail-risk driver for derivatives and must be modeled explicitly via correlated intensity factors or copulas. Stress testing applies severe PD/LGD/correlation shocks; model validation confronts the fundamental difficulty that credit crises are rare and models calibrated to normal times fail when needed most. Chapters 08.09–08.10 develop regulatory capital formulas and provisioning frameworks that operationalize these measures.
