---
title: "03. Reduced-Form Credit Models: Hazard Rates, Intensity, and Default-Time Distributions"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/08_CREDIT_RISK/03_reduced_form_models_and_default_intensity.md
document_type: document
last_reviewed: 2026-11-30
---
# 03. Reduced-Form Credit Models: Hazard Rates, Intensity, and Default-Time Distributions

## 3.1 Introduction

Reduced-form (intensity-based) models treat default as an exogenous event driven by a stochastic intensity process — the mathematical dual of structural models, which derive default from asset-value dynamics. Reduced-form models dominate derivatives pricing (CDS, credit exotics, XVA) because they (i) fit market credit curves exactly, (ii) allow stochastic, mean-reverting spreads consistent with observed volatility, and (iii) embed naturally in the no-arbitrage valuation framework. This chapter develops the hazard-rate formalism, the Cox-process default-time construction, the Jarrow–Turnbull, Madan–Unal, Lando, Duffie–Singleton, and doubly-stochastic intensity models, recovery specifications, and calibration to CDS curves.

**Canonical references.** Duffie & Singleton (1999), "Modeling Term Structures of Defaultable Bonds"; Lando (1998), "On Cox Processes and Term Structure Models"; Jarrow & Turnbull (1995); Madan & Unal (1996); Brigo & Mercurio, Ch. 11–13; Lando, *Credit Risk Modeling*; Schönbucher, *Credit Derivatives Pricing Models*.

## 3.2 The Hazard-Rate Formalism

### 3.2.1 Definitions

Let $\tau$ be the default time and $Q(t,T) = \mathbb{Q}(\tau > T | \mathcal{F}_t)$ the survival probability. The **hazard rate** (default intensity) is

$$h(t) = \lim_{\Delta t \to 0} \frac{\mathbb{Q}(t < \tau \le t+\Delta t | \mathcal{F}_t, \tau > t)}{\Delta t} = -\frac{\partial}{\partial T}\ln Q(t,T)\Big|_{T=t}.$$

The survival probability is $Q(t,T) = \exp\bigl(-\int_t^T h(s)\,ds\bigr)$ for deterministic hazard, or $Q(t,T) = \mathbb{E}_t\bigl[e^{-\int_t^T h_s ds}\bigr]$ for stochastic intensity.

The **default density** is $f(t,T) = -\partial_T Q(t,T) = h(T)Q(t,T)$ (deterministic case). The cumulative PD is $PD(t,T) = 1 - Q(t,T)$.

### 3.2.2 Pricing defaultable claims

A defaultable zero-coupon bond paying 1 at $T$ if no default, and recovery $R$ (fraction of par) at default time $\tau$, has price

$$V(t,T) = \mathbb{E}^Q_t\left[\int_t^T R\, d(-Q)(s)\, D(t,s) + Q(t,T)D(t,T)\right],$$

where $D(t,s)$ is the risk-free discount factor and the integral is over the default density. For **recovery of par (RP)** — recovery paid as fraction of par at default — and **recovery of market value (RMV)** — recovery as fraction of pre-default bond value — the formulas differ; RMV (Duffie–Singleton) is more common in practice because it preserves tractability: under RMV, the risky discount rate is $r + h(1-R)$, and

$$V(t,T) = \mathbb{E}^Q_t\left[e^{-\int_t^T (r_s + h_s(1-R))ds}\right].$$

Under deterministic hazard and flat rates, $V = e^{-(r+h(1-R))T}$ — the risky yield is $r + h(1-R)$, giving the fundamental relation **credit spread ≈ hazard × (1 − recovery)**.

### 3.2.3 The doubly-stochastic (Cox) construction

Let $\Lambda_t = \int_0^t h_s ds$ be the cumulative intensity. Conditional on the intensity path, default time is exponential: $\tau = \inf\{t: \Lambda_t > E\}$ where $E\sim\text{Exp}(1)$. Equivalently, $\Pr(\tau > T | \mathcal{H}) = e^{-\Lambda_T}$ where $\mathcal{H}$ is the intensity filtration. This **Cox process** construction generates correlated defaults when intensities share systematic factors — the basis of portfolio credit models (Chapter 08.06).

## 3.3 The Jarrow–Turnbull Model (1995)

The original reduced-form model specifies risk-neutral default as a discrete-time (or continuous) jump process with time-dependent probabilities $p_i(t)$ for default in period $i$. Forward probabilities are calibrated to zero-coupon bond prices: the risky discount factor is

$$D_{risky}(0,T) = D(0,T)\prod_{i}(1 - p_i(0)\times LGD_i),$$

with $p_i$ bootstrapped from observed spreads. Jarrow–Turnbull demonstrated that credit spreads can be negative in arbitrage-free models when recovery expectations vary — a feature, not a bug, reflecting recovery-risk premia.

## 3.4 The Madan–Unal Model (1996)

Madan–Unal introduced **stochastic recovery**: recovery $R$ is uncertain at default, itself modeled as a random variable. The price of a defaultable claim involves the expected recovery $\bar R$ and its variance; credit spreads widen to compensate for recovery risk. This addressed the critique that deterministic-recovery models underprice risky debt when recovery is uncertain — empirically, recovery volatility is significant (LGD std ~15–25% for corporates).

## 3.5 The Lando Model (1998)

Lando modeled the hazard rate itself as a Cox process driven by observable covariates (stock returns, interest rates, financial ratios) plus frailty:

$$h_t = \exp(\beta' X_t + \epsilon_t),$$

where $X_t$ are covariates and $\epsilon_t$ a latent frailty process capturing unobserved heterogeneity. Lando's framework connects reduced-form intensities to observable firm characteristics — the statistical bridge between hazard models and econometric default prediction. Calibration uses maximum likelihood on default-time data (the "duration" or survival-analysis approach):

$$\mathcal{L} = \prod_{i:\,\tau_i\le T} h_i(\tau_i) e^{-\int_0^{\tau_i} h_i(s)ds} \prod_{j:\,\tau_j>T} e^{-\int_0^{T} h_j(s)ds}.$$

This is the standard survival-analysis likelihood; it handles censoring (obligors that don't default in the window) naturally.

## 3.6 The Duffie–Singleton Model (1999)

Duffie–Singleton (DS) is the canonical reduced-form model for pricing credit derivatives. Key features:

- Default intensity $\lambda_t$ follows a mean-reverting process (CIR or Vasicek-type) correlated with interest rates.
- **Recovery of market value (RMV)**: at default, the bond trades at fraction $R$ of its pre-default value — making the risky bond price $V = \mathbb{E}[e^{-\int(r + \lambda(1-R))}]$, a clean exponential-affine form.
- **Fractional recovery of par (FRP)** alternative: recovery is fraction of par, requiring more complex formulas.

Under RMV with CIR intensity $d\lambda = \kappa(\theta - \lambda)dt + \sigma\sqrt{\lambda}dW$ and short rate $dr = a(b-r)dt + \sigma_r dW_r$ correlated ($\rho$), defaultable bond prices are exponential-affine:

$$V(t,T) = e^{A(t,T) - B(t,T)r_t - C(t,T)\lambda_t},$$

with $A,B,C$ solving Riccati ODEs. This nests the risk-free bond ($\lambda=0$) and gives closed-form CDS prices, bond options, and credit-equity hybrids. The RMV assumption is theoretically convenient (preserves the martingale structure) but implies recovery depends on pre-default price — for deep-distressed names this is unrealistic; practitioners often blend RMV pricing with fixed-LGD CDS calibration.

### 3.6.1 CDS pricing under Duffie–Singleton

A CDS with premium leg $s$ (spread) paid quarterly on notional $N$, protection leg paying $LGD$ at default, maturity $T$:

$$V_{CDS} = N\left[s\sum_i \alpha_i Q(t,T_i)D(t,T_i) - LGD\int_t^T D(t,u)(-dQ)(u)\right],$$

where $Q$ is survival probability under the risk-neutral measure and $-dQ(u) = h_u Q(u)du$ the default density. Fair spread $s^*$ sets $V_{CDS}=0$:

$$s^* = \frac{LGD\int_t^T D(t,u)h_u Q(t,u)du}{\sum_i \alpha_i Q(t,T_i)D(t,T_i)}.$$

With deterministic hazard bootstrapped from market CDS, this reduces to Chapter 08.04's formula; with stochastic intensity (Duffie–Singleton), the expectation over intensity paths adds convexity — CDS options and wrong-way-risk adjustments require the full stochastic treatment.

## 3.7 Other Reduced-Form Specifications

- **Schönbucher (2000)**: doubly-stochastic framework with explicit rating-transition dynamics; default intensity depends on rating state.
- **Lando (2004) doubly stochastic**: intensity driven by macro factors; used for portfolio credit and stress testing.
- **Eberlein & Özkan / credit triangle**: reduced-form with jumps in intensity.
- **Bielecki–Rutkowski**: hazard-rate approach with explicit filtration enlargement; rigorous treatment of default times as stopping times.
- **Andersen–Sidenius**: essentially-affine term-structure models for credit spreads — flexible fit to CDS curves with affine tractability.

## 3.8 Calibration to CDS Curves

The market quotes CDS spreads by maturity (1Y, 3Y, 5Y, 7Y, 10Y). Calibration extracts the hazard-rate curve $h(T)$ (or intensity process parameters) such that model CDS prices match market. Standard approach — **bootstrap the hazard curve**:

1. Assume piecewise-constant hazard $h_i$ on intervals $[T_{i-1}, T_i]$ matching CDS maturities.
2. For the shortest CDS, solve $h_1$ from its spread: $s_1 = \frac{LGD\cdot h_1\int_0^{T_1}D Q du}{\sum \alpha Q D}$ — with flat curve and small spread, $h_1 \approx s_1/(LGD\times\text{RPV01})$.
3. Recursively solve $h_i$ for each longer maturity given earlier hazards.

For stochastic intensity models (Duffie–Singleton), calibrate $(\kappa,\theta,\sigma,\rho)$ to the CDS term structure *and* CDS option vols or bond spreads. The calibration must preserve the initial CDS curve exactly (like Hull–White's $\theta(t)$) — typically via a deterministic shift in intensity.

### 3.8.1 Worked example: bootstrap hazard from CDS

5Y CDS spread 100bp, LGD 60%, quarterly premiums, flat 3% discount. Approximation: $h \approx s/(LGD) = 0.01/0.6 = 1.67\%$ hazard → 5Y survival $e^{-0.0833}=0.920$, PD(5Y)=8%. More precisely with annuity: RPV01 ≈ 4.4; protection leg ≈ $LGD\times h\times\int DQ ≈ 0.6\times h\times4.3$; fair spread $= 0.6h\times4.3/4.4 = 0.586h$ → $h = 0.01/0.586 = 1.71\%$. Survival(5Y) $=e^{-0.0855}=0.918$, PD=8.2%.

### 3.8.2 Hazard curve shapes

Observed hazard curves are typically upward-sloping for investment grade (credit risk grows with horizon) and humped/inverted for distressed (near-term default risk dominates). The shape reflects the market's view of the default-time distribution; bootstrapped hazards are the raw material for CVA exposure profiles (Chapter 09).

## 3.9 Reduced-Form vs. Structural: When to Use Which

| Feature | Structural | Reduced-form |
|---|---|---|
| Default driver | Asset value < debt | Exogenous intensity |
| Calibration | Equity → asset value | CDS/bond spreads |
| Curve fit | Approximate | Exact |
| Stochastic spreads | Limited | Natural |
| Early default | Needs barrier | Natural |
| Best for | PD estimation, intuition, portfolio correlation | Derivatives pricing, XVA, exotics |

In practice, the two are complementary: structural models inform PD priors and correlation; reduced-form models price. XVA desks use reduced-form intensity models calibrated to CDS curves for CVA/DVA, with wrong-way-risk adjustments for exposure-default correlation (Chapter 09.07).

## 3.10 Summary

Reduced-form models specify default as a Cox process driven by stochastic intensity, with survival probabilities $Q(t,T)=\mathbb{E}[e^{-\int h}]$ and risky bond prices under recovery-of-market-value giving the clean relation spread ≈ hazard×LGD. Jarrow–Turnbull established no-arbitrage credit pricing; Madan–Unal added recovery risk; Lando connected intensities to covariates via survival analysis; Duffie–Singleton delivered the canonical affine intensity model with RMV recovery. Calibration bootstraps hazard curves from CDS spreads. These models are the pricing engine for credit derivatives and XVA; Chapters 08.04–08.05 develop CDS pricing and credit curves, while portfolio applications (08.06–08.09) use the doubly-stochastic structure for correlated defaults.
