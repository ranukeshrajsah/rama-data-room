---
title: "01. Credit Risk Fundamentals: PD, LGD, EAD, and the Expected-Loss Framework"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/08_CREDIT_RISK/01_pd_lgd_ead_and_expected_loss_framework.md
document_type: document
last_reviewed: 2026-11-30
---
# 01. Credit Risk Fundamentals: PD, LGD, EAD, and the Expected-Loss Framework

## 1.1 Introduction

Credit risk is the risk of loss from a counterparty's failure to meet contractual obligations. Quantitative credit risk management decomposes every exposure into three components: **probability of default (PD)**, **loss given default (LGD)**, and **exposure at default (EAD)**, combined through the **expected loss (EL)** identity and its companion, **unexpected loss (UL)**. This chapter establishes the vocabulary and mathematics shared by structural models (Chapter 08.02), reduced-form models (08.03), portfolio models (08.06–08.07), regulatory capital (08.08), and counterparty XVA (Division 09). The framework applies uniformly to bonds, loans, derivatives, and securitized products; what changes is the estimation method and the correlation structure.

**Canonical references.** Duffie & Singleton, *Credit Risk*; Lando, *Credit Risk Modeling*; Bluhm, Overbeck & Wagner, *Introduction to Credit Risk Modeling*; Basel Committee, *International Convergence of Capital Measurement and Capital Standards* (Basel II/III); Tasche, *Credit Risk Modeling*; Gregory, *The xVA Challenge* (for CCR context).

## 1.2 The Expected-Loss Identity

For an exposure with notional/profile $EAD$, the expected loss over horizon $T$ is

$$EL = PD(T) \times LGD \times EAD,$$

where $PD(T) = \mathbb{Q}(\tau \le T)$ is the risk-neutral (or physical, depending on context) probability that default time $\tau$ falls within $T$, $LGD = 1 - R$ is the loss rate given default with $R$ the recovery rate, and $EAD$ is the exposure at default. This decomposition is exact for a single cash flow; for amortizing or derivative exposures, the correct object is the **expected loss integral**:

$$EL = \int_0^T LGD\cdot \mathbb{E}\bigl[\mathbf{1}_{\{t \le \tau\}}\, dE_t\bigr] + LGD\cdot \mathbb{E}\bigl[\mathbf{1}_{\{\tau\le T\}} E_\tau\bigr],$$

or in the standard approximation used in CCR/XVA (Chapter 09):

$$EL \approx LGD \int_0^T EE(t)\, dPD(t),$$

where $EE(t)$ is expected exposure and $dPD(t)$ the marginal default density. This identity underlies both regulatory capital and CVA pricing.

### 1.2.1 Risk-neutral vs. physical measures

Two PD concepts coexist and must not be conflated:

- **Physical (real-world) PD**: estimated from historical default frequencies, used for provisions (IFRS 9/CECL), stress testing, and portfolio risk measures (Chapter 08.08).
- **Risk-neutral PD**: implied by market prices (CDS spreads, bond spreads), used for derivative valuation, CVA, and arbitrage-free pricing (Chapter 08.03–08.05).

The wedge between them is the **risk premium**: investors demand compensation for default risk, so risk-neutral PDs exceed physical PDs. The ratio $\mathbb{Q}(\tau\le T)/\mathbb{P}(\tau\le T)$ is the credit risk premium, typically 1.5–3× for investment grade and higher for distressed names. IFRS 9 ECL uses physical PDs adjusted for forward-looking information; CVA uses risk-neutral PDs from CDS curves.

### 1.2.2 EL vs. UL vs. ECL

- **Expected loss (EL)**: the mean of the loss distribution; priced into derivatives (CVA) and provisions.
- **Unexpected loss (UL)**: the deviation of losses from EL, measured by standard deviation or VaR: $UL = \sqrt{\mathrm{Var}(L)}$ or $VaR_\alpha(L) - EL$. UL drives regulatory capital (Chapter 08.08).
- **Expected credit loss (ECL)**: IFRS 9's provisioning measure = EL over the life of the instrument, with stage-dependent horizons (12-month for stage 1, lifetime for stages 2–3) and forward-looking macro overlays.

The loss distribution $L$ has mass at zero (no default, probability $1-PD$) and a continuous/severe component at default (probability $PD$). Its shape depends on correlation with systematic factors — addressed in Chapter 08.06.

## 1.3 Probability of Default: Estimation Approaches

### 1.3.1 Historical/default-frequency PDs

The most direct estimate: $PD = \frac{\text{number of defaults}}{\text{number of obligors}}$ over a historical window. Moody's and S&P publish annual default studies by rating, industry, and geography. Issues: sample sizes are small for high grades (AAA defaults are rare — a 0.01% annual PD needs ~10,000 obligor-years for statistical significance); ratings are through-the-cycle, lagging point-in-time risk; and default definitions vary (bankruptcy vs. missed payment vs. restructuring).

### 1.3.2 Rating-based PDs

Rating agencies map ratings to PD term structures (e.g., Moody's idealized cumulative default rates: Aaa ~0.01% 1Y, Ba ~2.5% 1Y, Caa ~30%+). These are through-the-cycle averages used in Basel IRB. Point-in-time PDs adjust for the cycle using leading indicators (credit spreads, equity volatility, macro variables) — the **through-the-cycle vs. point-in-time** distinction is central to Basel III reforms.

### 1.3.3 Market-implied PDs

Extract PDs from traded prices:

- **CDS-implied**: bootstrap hazard rates from CDS spreads (Chapter 08.04); convert to cumulative PDs: $PD(T) = 1 - Q(\tau>T) = 1 - e^{-\int_0^T h(s)ds}$ for deterministic hazard.
- **Bond-implied**: risky yield spread over risk-free approximates $h(1-R)$; solve for $h$ given assumed $R$.
- **Equity-implied**: structural models (Chapter 08.02) map asset volatility and leverage to PD.

Market-implied PDs are forward-looking, point-in-time, and counterparty-specific — superior for pricing but volatile and potentially distorted by liquidity/technical factors.

### 1.3.4 Merton-model PDs

The Merton structural model (Chapter 08.02) gives $PD = \Phi\bigl(-\frac{\ln(V_A/D) + (r - \sigma_A^2/2)T}{\sigma_A\sqrt{T}}\bigr)$ — a function of asset value, volatility, leverage, and horizon. KMV/Moody's EDF uses this with proprietary asset-value estimation; it is the dominant structural PD methodology.

### 1.3.5 Statistical/ML PD models

Logistic regression, survival models (Cox), and machine learning (gradient boosting, neural networks) estimate PD from obligor features (financial ratios, macro variables, market data). IFRS 9 encourages forward-looking statistical models; validation requires calibration tests (binomial, Hosmer–Lemeshow, traffic-light) and backtesting against realized defaults.

## 1.4 Loss Given Default and Recovery

### 1.4.1 Definition and measurement

$LGD = 1 - R$ where $R$ is the recovery rate — the fraction of exposure recovered after default. Recovery is measured as the market value of claims immediately post-default divided by par (for bonds) or discounted workout recoveries (for loans, which take years). Ultimate recovery (post-workout) is lower and more variable than immediate recovery; market practice uses a blend.

### 1.4.2 Drivers of recovery

- **Seniority**: secured > senior unsecured > subordinated > equity. Recovery ordering is strict in bankruptcy (absolute priority, though violated in practice — "priority violations" are common in restructurings).
- **Collateral**: covered bonds, repo, secured loans recover near par minus liquidation costs.
- **Industry**: utilities and staples recover higher (stable cash flows); tech and cyclicals lower.
- **Cycle**: recoveries are procyclical — high in booms (asset prices high, credit markets open), low in recessions (fire sales, restructuring delays). This creates wrong-way risk at the portfolio level: recoveries fall exactly when defaults rise.
- **Time to resolution**: longer workouts → lower PV of recovery → higher effective LGD.

### 1.4.3 Recovery models

- **Historical averages**: Moody's annual recovery studies by seniority/industry; used as priors.
- **Regression models**: LGD as function of collateral coverage, seniority, industry, macro variables.
- **Stochastic recovery**: $R$ modeled as random variable correlated with default (e.g., in CDS pricing, recovery uncertainty widens implied spreads; in portfolio models, recovery–default correlation adds tail risk).
- **Structural recovery**: in Merton-type models, recovery is the residual asset value after debt repayment — endogenous but often unrealistic (implies recovery depends on asset volatility).

### 1.4.4 Worked example: LGD estimation

Senior unsecured corporate bond, $100 face, defaults. Post-default price $35$ → immediate recovery $R=0.35$, $LGD=0.65$. Workout over 18 months recovers $40$ undiscounted; at 10% discount rate PV $= 40/(1.1)^{1.5} = 34.7$ → effective $R=0.347$, $LGD=0.653$. For a $\$10$mm exposure, EL $= PD\times0.653\times10{,}000{,}000$. At $PD=2\%$: EL $= \$130{,}600$.

## 1.5 Exposure at Default

### 1.5.1 For on-balance-sheet instruments

For a loan or bond, $EAD$ is approximately the drawn amount plus accrued interest, adjusted for amortization and any commitment usage. For revolving facilities, $EAD = drawn + CCF\times undrawn$ where CCF (credit conversion factor) estimates drawdown at default — typically 40–75% for committed lines, lower for uncommitted.

### 1.5.2 For derivatives (CCR)

For derivatives, $EAD$ is the **replacement cost** at default — the cost of replacing the contract with a new counterparty. It equals current exposure (positive MTM) plus potential future exposure (PFE) from market moves before closeout. Chapter 09 develops EE/PE/EPE profiles; here the key identity:

$$EAD_{deriv} = \max(V_\tau, 0) + \text{closeout costs},$$

where $V_\tau$ is the portfolio value at default time $\tau$, netted under the ISDA agreement. Netting reduces EAD dramatically: a portfolio of 100 swaps with a single counterparty has EAD of the *net* value, not the sum.

### 1.5.3 Exposure dynamics

$EAD$ is not static: it evolves with market factors (rates, FX, equity, commodity) and time. For CVA (Chapter 09), the relevant object is the expected exposure profile $EE(t) = \mathbb{E}^Q[\max(V_t,0)]$; for capital, the potential future exposure at a horizon (e.g., 1Y 99th percentile). Chapter 09.02 covers simulation methodology.

## 1.6 The Loss Distribution and Unexpected Loss

### 1.6.1 Single-name loss distribution

For one obligor, loss $L$ is:

$$L = \begin{cases} 0 & \text{no default (prob } 1-PD) \\ LGD\times EAD & \text{default (prob } PD) \end{cases}$$

(ignoring partial recoveries and exposure dynamics for exposition). Then $EL = PD\times LGD\times EAD$ and

$$\mathrm{Var}(L) = PD(1-PD)(LGD\times EAD)^2, \quad UL = LGD\times EAD\times\sqrt{PD(1-PD)}.$$

For small $PD$, $UL \approx LGD\times EAD\times\sqrt{PD}$ — unexpected loss scales with $\sqrt{PD}$, not $PD$. This is why capital requirements are much larger than EL for investment-grade exposures.

### 1.6.2 Portfolio loss distribution

For $n$ obligors with defaults correlated through systematic factors, the portfolio loss $L_P = \sum_i L_i$ has a distribution driven by the **asset correlation** $\rho$ (Chapter 08.06). In the asymptotic single-risk-factor (ASRF) model, as $n\to\infty$ with equal weights, portfolio loss converges to a deterministic function of the systematic factor — the basis of Basel IRB capital. For finite portfolios, Monte Carlo simulation (Chapter 08.09) captures idiosyncratic and correlation effects.

### 1.6.3 VaR and expected shortfall for credit

Credit VaR at confidence $\alpha$: $VaR_\alpha = \inf\{x: \Pr(L_P \le x) \ge \alpha\}$. For credit portfolios, the loss distribution is heavily skewed (many small losses, rare large ones), so VaR understates tail risk; **expected shortfall** $ES_\alpha = \mathbb{E}[L | L > VaR_\alpha]$ is preferred (and mandated by Basel FRTB for market risk; credit VaR remains common in IRB). CreditVaR typically uses Monte Carlo with correlated defaults (Chapter 08.09).

## 1.7 The Three Pillars of Credit Risk Measurement

Practitioner taxonomy (Bluhm–Overbeck–Wagner):

1. **Expected loss**: priced into provisions (IFRS 9/CECL) and CVA; the "cost of doing business" in credit.
2. **Unexpected loss / economic capital**: the buffer for tail losses; set by risk appetite, measured by VaR/ES, allocated by marginal contribution.
3. **Regulatory capital**: the minimum capital required by supervisors (Basel IRB, standardized approach); a floor on economic capital, often lower than EC for well-diversified portfolios.

The relationship: $EL$ is a price (in provisions/CVA), $UL$ is a capital charge, $EC \ge UL$ typically. For XVA desks, CVA is the trading-book EL of counterparty credit; KVA charges for the capital supporting that exposure (Chapter 09.04).

## 1.8 Worked Examples

**Example 1 (corporate bond EL).** $\$5$mm senior unsecured bond, 5Y, PD(5Y)=8% (Ba-rated), recovery 40% → LGD 60%. EL $= 0.08\times0.6\times5{,}000{,}000 = \$240{,}000$. Annual EL $= \$48{,}000$ (if PD evenly spread). Unexpected loss: $UL = 0.6\times5{,}000{,}000\times\sqrt{0.08\times0.92} = 3{,}000{,}000\times0.2713 = \$814{,}000$. Capital at 99.9% VaR would be ~$1.5–2$mm depending on correlation — roughly 3–4× EL.

**Example 2 (derivative EAD).** 10Y receiver swap, $\$100$mm notional, current MTM $+\$2$mm, EE profile peaks at $\$8$mm around year 3 then declines. CVA approximates $LGD\times\int EE(t)\,dPD(t)$; with counterparty 5Y CDS-implied PD ~3%, LGD 60%: rough CVA $\approx 0.6\times\int_0^{10} EE(t) h(t) e^{-\int h}dt$. If average EE ~$5$mm over 5Y risky horizon: CVA $\approx 0.6\times5{,}000{,}000\times0.03 = \$90{,}000$ (rough; proper integration in Chapter 09).

**Example 3 (recovery procyclicality).** In a recession, PD doubles (2%→4%) and recovery falls (40%→30%): EL ratio $= (0.04\times0.70)/(0.02\times0.60) = 0.028/0.012 = 2.33×$. EL more than doubles — wrong-way risk at the single-name level if the obligor's distress correlates with recovery drivers.

## 1.9 Common Pitfalls

1. **Confusing physical and risk-neutral PDs**: using historical PDs for CVA overstates/understates depending on risk premium; using CDS-implied PDs for provisions violates IFRS 9's physical-measure requirement.
2. **Static LGD**: assuming fixed recovery ignores procyclicality and collateral dynamics; stress LGDs separately.
3. **Ignoring EAD dynamics**: for derivatives, current MTM is not EAD; future exposure dominates for long-dated trades.
4. **Double-counting EL**: charging both provisions and CVA for the same exposure, or including EL in capital when capital is meant for UL.
5. **Ignoring correlation**: summing single-name ELs ignores portfolio tail risk; UL requires correlation modeling (Chapter 08.06).

## 1.10 Summary

Credit risk decomposes into PD × LGD × EAD, combined through the expected-loss identity and extended to portfolios through loss distributions driven by default correlation. PDs come from historical frequencies, ratings, structural models, or market prices; LGDs depend on seniority, collateral, industry, and cycle; EAD is static for loans but dynamic for derivatives. The EL/UL/regulatory-capital trichotomy organizes the field: EL is priced, UL is capitalized, and the gap between them is the essence of credit risk management. Chapters 08.02–08.05 develop default models and CDS pricing; 08.06–08.09 address portfolio correlation, tranches, capital, and simulation.
