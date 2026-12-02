---
title: "Equations and Models Registry — Asset Pricing and Econometric Models"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/32_EQUATIONS_MODELS_REGISTRY/07_ASSET_PRICING_ECONOMETRIC_MODELS.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
scope: "Consumption-based, habit, long-run risk, production-based, and macro-finance models; plus econometric time-series models used in quant finance."
---
# Equations and Models Registry — Asset Pricing and Econometric Models

**Status:** Deep
**Scope:** Consumption-based, habit, long-run risk, production-based, and macro-finance models; plus econometric time-series models used in quant finance.

---

## 1. Consumption-Based Asset Pricing (CCAPM)

### 1.1 Euler Equation

$$E_t\left[\beta \frac{u'(C_{t+1})}{u'(C_t)} R_{i,t+1}\right] = 1$$

**Power utility:** $u(C) = C^{1-\gamma}/(1-\gamma)$.

**Risk-free rate:**
$$R_f = \frac{1}{\beta} E_t\left[\left(\frac{C_{t+1}}{C_t}\right)^{-\gamma}\right]$$

**Equity premium puzzle:** Mehra–Prescott (1985) — with $\beta \approx 0.99$, $\gamma \approx 10$, model cannot generate 6% equity premium without absurd risk aversion.

### 1.2 Habit Formation (Campbell–Cochrane 1999)

$$u(C_t, X_t) = \frac{(C_t - X_t)^{1-\gamma}}{1-\gamma}, \quad X_t = S_t C_t$$

where $S_t$ is habit surplus ratio; surplus follows AR(1) with shrinking volatility.

**Result:** Matches equity premium, risk-free rate, and volatility with plausible parameters.

**Canonical reference:** Campbell and Cochrane (1999), "By Force of Habit: A Consumption-Based Explanation of Aggregate Stock Market Behavior," *Journal of Political Economy* 107(3), 205–251.

### 1.3 Long-Run Risk (Bansal–Yaron 2004)

Consumption growth has permanent and transitory components; volatility of permanent component is priced.

**Result:** Matches equity premium, risk-free rate, and excess volatility.

**Canonical reference:** Bansal and Yaron (2004), "Risks for the Long Run: A Potential Resolution of Asset Pricing Puzzles," *Journal of Finance* 59(4), 1481–1509.

---

## 2. Production-Based Asset Pricing (PBAP)

### 2.1 Cochrane (1991)

$$E_t\left[\beta \frac{U'(C_{t+1})}{U'(C_t)} R_{t+1}\right] = 1$$

Links asset prices to production possibilities via investment Euler equation.

**Canonical reference:** Cochrane (1991), *Journal of Finance* 46(1), 209–234; Cochrane (2005), *Asset Pricing* (book).

### 2.2 Investment CAPM (ICAPM)

Merton (1973): state variables include human capital, consumption, investment opportunities.

---

## 3. Intertemporal and Multi-Period Models

### 3.1 Merton ICAPM

$$E[R_i] - R_f = \beta_i\lambda_m + \sum_s \beta_{is}\lambda_s$$

where $s$ indexes state variables (consumption, human capital, investment opportunities).

### 3.2 Epstein–Zin Preferences

$$U_t = \left[(1-\beta)C_t^{\rho} + \beta \left(E_t U_{t+1}^{1-\gamma}\right)^{\rho/(1-\gamma)}\right]^{1/\rho}$$

Separates elasticity of intertemporal substitution ($\psi = 1/(1-\rho)$) from risk aversion ($\gamma$).

**Canonical reference:** Epstein and Zin (1989), "Substitution, Risk Aversion, and the Temporal Behavior of Consumption and Asset Returns," *Econometrica* 57(4), 937–969.

---

## 4. Behavioral Asset Pricing

### 4.1 Prospect Theory (Kahneman–Tversky 1979)

Value function: $v(x) = x^\alpha$ for gains, $-\lambda(-x)^\beta$ for losses; probability weighting $w(p)$.

### 4.2 Barberis–Huang–Santos (2001)

Prospect theory + narrow framing + probability weighting explains momentum, long-run reversal, disposition effect.

**Canonical reference:** Barberis, Huang, Santos (2001), "Prospect Theory and Asset Prices," *Quarterly Journal of Economics* 116(1), 1–53.

---

## 5. Econometric Time-Series Models

### 5.1 ARIMA(p,d,q)

$$(1-\phi_1 L - \cdots - \phi_p L^p)(1-L)^d X_t = c + (1 + \theta_1 L + \cdots + \theta_q L^q)\varepsilon_t$$

### 5.2 VAR(p)

$$Y_t = c + A_1Y_{t-1} + \cdots + A_pY_{t-p} + \varepsilon_t$$

**Impulse response:** $\Psi_h = \sum_{j=0}^h A_j \Psi_{h-j}$.

**Forecast error variance decomposition:** $\Omega_h = \sum_{j=0}^{h-1} \Psi_j \Sigma \Psi_j^T$.

### 5.3 VECM / Cointegration

$$\Delta Y_t = \alpha\beta'Y_{t-1} + \sum_{i=1}^{p-1}\Gamma_i\Delta Y_{t-i} + \varepsilon_t$$

Johansen test: trace and max-eigenvalue statistics.

### 5.4 State-Space / Kalman Filter

$$\alpha_t = T\alpha_{t-1} + c + R\eta_t, \quad y_t = Z\alpha_t + d + \varepsilon_t$$

Used for dynamic factor models, term structure, regime-switching.

### 5.5 GARCH Family (see `04_VOLATILITY_MODELS.md`)

### 5.6 Markov Switching (Hamilton 1989)

$$y_t | s_t \sim N(\mu_{s_t}, \sigma_{s_t}^2), \quad P(s_t = j|s_{t-1}=i) = p_{ij}$$

Filtered probabilities via Hamilton filter; smoothed via Kim smoother.

### 5.7 ARFIMA

$$(1-L)^d X_t = \phi(L)^{-1}\theta(L)\varepsilon_t, \quad d \in (-0.5, 0.5)$$

Long memory; hyperbolic decay of autocorrelations.

### 5.8 Fractional Cointegration

$$\Delta^d Y_t \sim I(0), \quad d \in (0,1)$$

**Canonical reference:** Hamilton (1994), *Time Series Analysis*; Hayashi (2000), *Econometrics*; Campbell (1996), "Understanding Risk and Return"; Cochrane (2005).

---

## 6. Macro-Finance Models

### 6.1 Consumption CAPM (see §1)

### 6.2 Production Economy (RBC)

Real business cycle models; asset prices from production possibilities.

### 6.3 New Keynesian DSGE

Monetary policy transmission; term premium; yield curve.

### 6.4 Macro-Finance Links

- **Dividend discount:** $P_t = \sum_{s=1}^\infty D_{t+s}/(1+r)^s$.
- **Gordon growth:** $P = D_1/(r-g)$.
- **Fed model:** Earnings yield vs. bond yield.

**Canonical reference:** Cochrane (2009), *Asset Pricing: Revised Edition*; Campbell (1999), *Representation and Predictability of Financial Asset Prices*.

---

## 7. International Asset Pricing

### 7.1 International CAPM

$$E[R_i] = R_f + \beta_i(E[R_m] - R_f) + \beta_{FX,i}(E[R_{FX}] - R_f)$$

### 7.2 Purchasing Power Parity (PPP)

$$S_t = S_0 \frac{P_t^*}{P_t}$$

Long-run equilibrium; short-run deviations.

### 7.3 Interest Rate Parity (IRP)

$$F_t = S_t \frac{(1+r_d)^T}{(1+r_f)^T}$$

Covered interest arbitrage.

### 7.4 Uncovered Interest Parity (UIP)

$$E[S_{t+T}] = S_t \frac{(1+r_d)^T}{(1+r_f)^T}$$

Often violated; carry trade profits.

**Canonical reference:** Fama (1984), "Forward and Spot Exchange Rates," *Journal of Monetary Economics* 14(3), 319–338; Engel (2016), *Exchange Rates, Interest Rates, and the Risks of the World Economy*.

---

## 8. Model Comparison

| Model | Puzzle Addressed | Parameters | Data | Testability |
|-------|------------------|------------|------|-------------|
| CCAPM | Baseline | β, γ | Consumption | High |
| Habit | Equity premium | β, γ, φ, σ | Consumption | Medium |
| LRR | Equity premium, volatility | Many | Consumption | Low |
| EZ | Intertemporal | ψ, γ, β | Consumption | Medium |
| ICAPM | State variables | Many | Returns | Medium |
| Prospect | Behavioral | α, β, λ, γ | Returns | Medium |

## 9. Implementation Notes

- **Python:** `statsmodels` (VAR, VECM, state-space), `arch` (GARCH), `pykalman`, `scipy` for optimization.
- **Estimation:** MLE for state-space; OLS for VAR; Johansen for cointegration.
- **Validation:** Impulse response stability, forecast error variance decomposition, out-of-sample forecast accuracy.
