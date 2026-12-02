---
title: "Credit and Default Models — Deep Registry"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/32_EQUATIONS_MODELS_REGISTRY/12_CREDIT_DEFAULT_MODELS_DEEP.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (expanded)"
scope: "Structural credit models beyond Merton (Leland, fire-sale), reduced-form intensity models, copula-based portfolio credit (Gaussian/Li, t-copula, Clayton), and hybrid structural–reduced-form. Extends `03_CREDIT_RISK_MODELS.md`."
---
# Credit and Default Models — Deep Registry

**Status:** Deep (expanded)
**Scope:** Structural credit models beyond Merton (Leland, fire-sale), reduced-form intensity models, copula-based portfolio credit (Gaussian/Li, t-copula, Clayton), and hybrid structural–reduced-form. Extends `03_CREDIT_RISK_MODELS.md`.

---

## 1. Structural Models of Default

### 1.1 Merton (1974) — Baseline

Recall: firm asset $V_t$ follows

$$\frac{dV_t}{V_t} = (r - \delta)dt + \sigma_V dW_t,$$

with debt face value $D$ maturing at $T$. Equity is a call on assets: $E_t = V_t N(d_1) - D e^{-r(T-t)} N(d_2)$, and default probability $= N(-d_2)$ where

$$d_2 = \frac{\ln(V_t/D) + (r - \delta - \tfrac{1}{2}\sigma_V^2)(T-t)}{\sigma_V\sqrt{T-t}}.$$

**Limitations:** single debt maturity, default only at maturity, no early default, asset value unobservable.

### 1.2 Leland (1994) — Endogenous Default Boundary

Leland extends Merton by letting equity holders choose the default time. With perpetual debt paying coupon $C$ and bankruptcy cost $\alpha$ (fraction of asset value lost), the equity value satisfies the ODE

$$\frac{1}{2}\sigma_V^2 V^2 E''(V) + (r - \delta)V E'(V) - rE(V) + C = 0$$$

for $V > V_B$, with boundary conditions $E(V_B)=0$, $E'(V_B) = -1$ (smooth pasting). The solution gives the endogenous default barrier

$$V_B = \frac{(1-\beta)C}{r}\cdot\frac{A}{A-1}, \quad A = \frac{1}{\sigma_V^2}\left(\sqrt{(r-\delta-\tfrac12\sigma_V^2)^2 + 2r\sigma_V^2} - (r-\delta-\tfrac12\sigma_V^2)\right),$$

and debt value

$$D(V) = \frac{C}{r} + (V - V_B)(1-\alpha)\,\mathbb{P}(\text{hit } V_B \text{ before } \infty) - \ldots$$

standard result: $D(V) = \frac{C}{r}\big[1 + (1-\alpha)(A-1)\big]\big(V/V_B\big)^{-x} + C/r$ with $x = 2(r-\delta)/\sigma_V^2$-type exponent (see Leland 1994 for exact form).

**Key insight:** equity holders default when asset value falls to $V_B < \frac{(1-\beta)C}{r}$ — equity has option value of waiting. The model links leverage, volatility, coupon, and bankruptcy costs to credit spreads **endogenously**.

### 1.3 Leland–Toft (1996) — Finite Maturity

Extends Leland to finite-maturity debt, reconciling with Merton at short horizons. Useful for pricing corporate bonds with coupons.

### 1.4 Fire-Sale / Systemic Structural Models

- **Cont–Fonseca–Toskala (2013):** bank asset fire sales — when banks deleverage, asset prices drop, pushing other banks closer to default; endogenous systemic risk.
- **Gai–Kapadia (2010):** network model of interbank exposures with contagion; default cascades via balance-sheet linkages.

**Limitations of structural family:** asset value unobservable (must be inferred from equity prices via Merton inversion or KMV-style EDF); assumes frictionless default timing; crisis dynamics require fire-sale/network extensions.

**Canonical references:** Merton (1974), *Journal of Finance*; Leland (1994), *Journal of Finance* 49(2); Leland & Toft (1996), *Journal of Finance*; Cont, Fonseca, Toskala (2013), *Econometrica*.

---

## 2. Reduced-Form / Intensity Models

### 2.1 Jarrow–Turnbull (1995)

Default is an exogenous event driven by a hazard rate $\lambda_t$. Risk-neutral default intensity $\lambda_t$ is calibrated to market credit spreads (CDS or bond spreads). Survival probability:

$$Q(\tau > T) = \mathbb{E}\left[\exp\left(-\int_0^T \lambda_s ds\right)\right].$$

Bond price:

$$P(t,T) = \mathbb{E}\left[e^{-\int_t^T r_s ds}\left(\mathbf{1}_{\tau>T} + \mathbf{1}_{\tau\le T}(1-LGD)\right)\right].$$

### 2.2 Duffie–Singleton (1999) — Intensity as State Price Density

Specifies default intensity $\lambda_t$ and recovery $L_t$ directly; the risk-neutral process for $\lambda_t$ is calibrated to CDS term structure. Under reduced-form, $\lambda_t$ is a martingale under the risk-neutral measure — credit risk premium is entirely in the drift/spread calibration.

### 2.3 Credit Triangle Relationship

Approximate spread–hazard–LGD relation (for small spreads, flat curve):

$$s \approx \lambda(1 - LGD).$$

For a CDS curve, bootstrapping hazard rates piecewise-constant per period is standard.

### 2.4 Limitations

- **No economic story for default:** intensity is a statistical object; cannot predict default from fundamentals without auxiliary models.
- **LGD uncertainty:** recovery is assumed exogenous; wrong LGD → wrong spreads even with correct hazard.
- **Wrong-way risk:** needs explicit correlation modeling between exposure and default.

**Canonical references:** Jarrow & Turnbull (1995), *Review of Financial Studies*; Duffie & Singleton (1999), *Econometrica* 67(6); Lando (1998) *Credit Risk Modeling*.

---

## 3. Copula-Based Portfolio Credit Models

### 3.1 Setup

For a portfolio of $n$ obligors with asset returns $X_i = \sqrt{\rho}\, Z + \sqrt{1-\rho}\, \varepsilon_i$ (one-factor Gaussian), default occurs when $X_i < c_i$ where $c_i = \Phi^{-1}(PD_i)$. The joint default probability depends on the copula linking marginal default times.

### 3.2 Gaussian Copula (Li 2000 — "Base Correlation")

Li's Gaussian copula model prices CDO tranches by integrating tranche losses over the systematic factor $Z$:

$$\text{Tranche loss}(Z) = \left[\sum_i w_i \mathbf{1}_{X_i < c_i} - K\right]^+,$$

with conditional independence given $Z$. "Base correlation" quotes the copula correlation implied by each tranche strike, producing the **correlation smile/skew** — a well-known empirical anomaly (correlation decreases with tranche seniority).

**Limitations:** Gaussian copula has **zero tail dependence** — it underprices extreme tranche risk; was implicated in the 2008 crisis mispricing (Salmon 2009, *Wired*; criticized by MacKenzie 2008).

### 3.3 t-Copula and Alternatives

- **t-copula:** adds a second (tail) factor; Student-t with $\nu$ degrees of freedom produces symmetric tail dependence — better crisis behavior.
- **Clayton copula:** asymmetric lower-tail dependence — appropriate for joint defaults.
- **Vasicek limiting distribution:** as $n\to\infty$, the Gaussian one-factor model's loss distribution converges to the Vasicek (2002) distribution — the theoretical basis for the large-portfolio approximation.

### 3.4 Calibration and Limitations

Calibration: base correlations per tranche strike; senior tranches are ill-conditioned (thin market, low expected loss). **Limitations:** copula choice is the dominant model risk; no dynamics for spreads within the tranche pricing framework; requires careful LGD/hazard inputs.

**Canonical references:** Li (2000), "On Default Correlation: A Copula Function Approach," *Journal of Fixed Income*; Vasicek (2002), "Loan Portfolio Value," *Risk*; Hull & White (2004), "Valuation of a CDO and an n-th to Default CDS Without Monte Carlo Simulation"; O'Kane & Turnbull (2003).

---

## 4. Hybrid and Modern Models

- **Structural + reduced-form hybrids:** e.g., "defaultable bond" models where default intensity jumps when asset value crosses a barrier (Duffie–Singleton style intensity conditioned on structural state).
- **CDS-bond basis arbitrage models:** explicitly model the basis between CDS spreads and bond-implied spreads.
- **Wrong-way risk models:** explicit dependence between exposure (e.g., commodity price) and obligor credit quality.
- **Machine-learning reduced-form:** gradient boosting / neural nets for PD term structures (see `15_MACHINE_LEARNING_FINANCE`).

---

## 5. Comparison and When-to-Use

| Model | Default trigger | Calibration data | Best for | Key limitation |
|-------|----------------|------------------|----------|----------------|
| Merton | Asset < debt | Equity, debt | Simple corporates | Single maturity, no early default |
| Leland | Endogenous boundary | Equity, coupons | Levered firms, perpetual | Unobservable assets |
| Jarrow–Turnbull | Hazard rate | CDS/bond spreads | Liquid credit | No fundamentals link |
| Duffie–Singleton | Intensity + recovery | CDS curve | CDS pricing | LGD assumption |
| Gaussian copula | Factor threshold | Tranche quotes | CDO pricing | Zero tail dependence |
| t/Clayton copula | Factor threshold | Tranche quotes | CDO tail | Calibration instability |

**Recommendation:** structural models for single-name equity-linked credit and distance-to-default; reduced-form for liquid CDS/bonds; copula for portfolio/tranche risk; always stress-test LGD and copula choice.

**Canonical references:** Merton (1974); Leland (1994); Jarrow–Turnbull (1995); Duffie–Singleton (1999); Li (2000); Vasicek (2002); Hull–White (2004); Lando (1998).
