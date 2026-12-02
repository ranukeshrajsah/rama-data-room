---
title: "Equations and Models Registry — Credit Risk Models"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/32_EQUATIONS_MODELS_REGISTRY/03_CREDIT_RISK_MODELS.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
scope: "Structural, reduced-form, intensity, copula, and portfolio credit models; CDS, CDO, and wrong-way risk."
---
# Equations and Models Registry — Credit Risk Models

**Status:** Deep
**Scope:** Structural, reduced-form, intensity, copula, and portfolio credit models; CDS, CDO, and wrong-way risk.

---

## 1. Structural Models

### 1.1 Merton (1974)

Firm value $V_t$ follows GBM under risk-neutral measure:
$$\frac{dV_t}{V_t} = (r - \delta)dt + \sigma_V dW_t$$

Default occurs if $V_T < D$ (debt face value) at maturity $T$. Equity is a European call on $V_t$:
$$E_t = V_t N(d_1) - De^{-rT}N(d_2)$$
$$d_1 = \frac{\ln(V_t/D) + (r - \delta + \sigma_V^2/2)T}{\sigma_V\sqrt{T}}, \quad d_2 = d_1 - \sigma_V\sqrt{T}$$

Risk-neutral default probability:
$$PD = N\left(-\frac{\ln(V_t/D) + (r - \delta - \sigma_V^2/2)T}{\sigma_V\sqrt{T}}\right)$$

**Limitation:** Only at maturity; no early default; requires market value of assets.

### 1.2 Black–Cox (1976)

Extends Merton with first-passage default: default if $V_t$ hits barrier $H < D$ before $T$. Closed-form for perpetual debt; numerical for finite maturity.

### 1.3 Longstaff–Schwartz (1995)

Stochastic interest rates + stochastic asset volatility; equity as call on firm value.

### 1.4 KMV/Moody's EDF

Expected Default Frequency (EDF) is a proprietary measure mapping distance-to-default to historical default rates. Model:
$$DD = \frac{\ln(V_A/D) + (\mu_A - \sigma_A^2/2)T}{\sigma_A\sqrt{T}}$$
$$EDF = N(-DD)$$

mapped to rating via empirical calibration.

**Canonical reference:** Crosbie and Bohn (2003), *Moody's KMV Model*; Kealhofer (2003).

---

## 2. Reduced-Form Models

### 2.1 Jarrow–Turnbull (1995)

Default time $\tau$ is a stopping time with intensity $\lambda_t$. Survival probability:
$$Q(\tau > T) = E\left[\exp\left(-\int_0^T \lambda_s ds\right)\right]$$

Risky zero-coupon bond:
$$P(t,T) = E_t\left[\exp\left(-\int_t^T (r_s + h_s) ds\right)\right]$$
where $h_s$ is hazard rate.

### 2.2 Lando–Schönbucher / Duffie–Singleton (1999)

Hazard rate $h(t)$ is adapted to default-free filtration; default intensity can be stochastic and correlated with interest rates.

$$PD(t,T) = 1 - E_t\left[\exp\left(-\int_t^T h_s ds\right)\right]$$

### 2.3 Hull–White Credit (2000)

Stochastic hazard rate mean-reverting:
$$dh_t = \kappa_h(\theta_h - h_t)dt + \sigma_h dW_t^h$$

Calibrated to CDS term structure; used for CDO pricing without Monte Carlo.

**Canonical reference:** Jarrow and Turnbull (1995); Lando (1998), *Credit Risk Modeling*; Duffie and Singleton (1999), *Review of Financial Studies* 12(4); Hull and White (2000), *Journal of Derivatives* 8(1).

---

## 3. CDS Pricing

### 3.1 Premium Leg

$$V_{prem} = s \sum_{i=1}^N \Delta_i D(0,T_i) Q(\tau > T_i) + s \cdot \text{accrual on default}$$

### 3.2 Protection Leg

$$V_{prot} = (1-R)\int_0^T D(0,t) dQ(\tau \leq t)$$

### 3.3 Approximation (no discounting, continuous)

$$s_{CDS} \approx \frac{(1-R)\lambda}{1}$$
More precisely, solve for $s$ such that $V_{prem} = V_{prot}$.

### 3.4 Hazard Rate Calibration

Bootstrapping from CDS spreads: for each maturity $T_i$, solve for piecewise-constant $\lambda_i$ such that model CDS spread matches market.

---

## 4. Copula Models

### 4.1 Gaussian Copula (Li 2000)

Joint default times:
$$\tau_i = F_i^{-1}(\Phi(Y_i)), \quad Y_i = \sqrt{\rho_i} M + \sqrt{1-\rho_i}\varepsilon_i$$

where $M$ is systematic factor, $\varepsilon_i$ idiosyncratic, $\rho_i$ asset correlation.

### 4.2 Large Homogeneous Pool (Vasicek)

For infinitely granular portfolio with uniform $PD$ and correlation $\rho$:
$$L = N\left(\frac{N^{-1}(PD) + \sqrt{\rho}N^{-1}(U)}{\sqrt{1-\rho}}\right)$$

where $U$ is uniform on $[0,1]$, $L$ is portfolio loss.

### 4.3 CDO Tranche Pricing

Tranche $[a,b]$ loss: $L_{a,b} = \max(L-b,0) - \max(L-a,0)$.

Expected tranche loss via Vasicek distribution or Monte Carlo.

### 4.4 Student-t Copula

Heavier tails than Gaussian; better crisis correlation modeling.

$$Y_i = \sqrt{\rho_i} M + \sqrt{1-\rho_i}\varepsilon_i, \quad M, \varepsilon_i \sim t_\nu$$

### 4.5 Limitations

- Gaussian copula underestimates tail dependence; contributed to 2008 crisis.
- Single-factor assumption insufficient for heterogeneous portfolios.
- Calibration to tranche prices unstable.

**Canonical reference:** Li (2000), *Journal of Fixed Income* 9(4); Vasicek (1987), KMV Working Paper; Hull and White (2004), "Valuation of a CDO and an nth-to-Default CDS without Monte Carlo Simulation," *Journal of Derivatives* 8(1).

---

## 5. Portfolio Credit Models

### 5.1 CreditMetrics (J.P. Morgan 1997)

- Migrate obligors through rating transition matrix.
- Asset returns mapped to rating changes via thresholds.
- Portfolio VaR via Monte Carlo on rating transitions.

### 5.2 CreditRisk+ (Credit Suisse 1997)

- Defaults are independent Bernoulli with intensity $\lambda_i$.
- Loss distribution via Panjer recursion or FFT.
- No migration risk; only default/non-default.

### 5.3 KMV Portfolio Manager

- EDFs for each obligor.
- Asset correlations via factor model.
- Portfolio loss distribution via Monte Carlo.

---

## 6. Wrong-Way Risk (WWR)

### 6.1 Definition

Exposure and counterparty credit quality are positively correlated (e.g., counterparty defaults when exposure is highest).

### 6.2 Modeling

- **Structural:** Link counterparty default to underlying risk factor.
- **Reduced-form:** Stochastic intensity correlated with exposure drivers.
- **Copula:** Joint simulation of exposure and default.

**Canonical reference:** Gregory (2015), *The xVA Challenge*; Piterbarg (2010), "Funding beyond discounting: collateral agreements and derivatives pricing."

---

## 7. Model Comparison

| Model | Default Timing | Recovery | Calibration | Portfolio Risk | WWR |
|-------|---------------|----------|-------------|----------------|-----|
| Merton | At maturity | Endogenous | Asset value | Via asset corr | Limited |
| Black–Cox | First passage | Endogenous | Asset value | Via asset corr | Limited |
| Jarrow–Turnbull | Any time | Exogenous | CDS spreads | Via intensity | Yes |
| Duffie–Singleton | Any time | Exogenous | CDS spreads | Via intensity | Yes |
| CreditMetrics | Discrete ratings | Rating-based | Rating matrix | Via transition | Limited |
| CreditRisk+ | Bernoulli | Fixed | Intensity | Via intensity | No |
| Gaussian Copula | Via copula | Fixed | Tranche prices | Via factor | Yes |

## 8. Implementation Notes

- **Python:** `QuantLib` (`MidPointCdsEngine`, `IsdaCdsEngine`, `Gaussian1dCopulaEngine`), `creditutils` (OpenGamma), `pyedgar` for CDS data.
- **Calibration:** Bootstrap hazard rates from CDS term structure; calibrate copula to tranche prices.
- **Validation:** Check CDS parity, tranche monotonicity, recovery rate sensitivity.
