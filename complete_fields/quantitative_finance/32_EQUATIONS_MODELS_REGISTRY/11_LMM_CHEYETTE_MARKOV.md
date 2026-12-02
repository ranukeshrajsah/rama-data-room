---
title: "Term-Structure Models — LIBOR Market Model, Cheyette Model, and Markov-Functional Approaches"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/32_EQUATIONS_MODELS_REGISTRY/11_LMM_CHEYETTE_MARKOV.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (expanded)"
scope: "The LIBOR Market Model (LMM) with SABR dynamics, the Cheyette (HJM-consistent) Markovian projection model, and Markov-functional/Markov-SV rate models. Extends `02_INTEREST_RATE_MODELS.md`."
---
# Term-Structure Models — LIBOR Market Model, Cheyette Model, and Markov-Functional Approaches

**Status:** Deep (expanded)
**Scope:** The LIBOR Market Model (LMM) with SABR dynamics, the Cheyette (HJM-consistent) Markovian projection model, and Markov-functional/Markov-SV rate models. Extends `02_INTEREST_RATE_MODELS.md`.

---

## 1. LIBOR Market Model (LMM)

### 1.1 Dynamics

Under the terminal (or spot) measure, each forward LIBOR rate $L_k(t) = L(t; T_k, T_{k+1})$ for $T_k \ge t$ follows

$$\frac{dL_k(t)}{L_k(t)} = \sigma_k(t)\, dW_k^Q(t),$$

where $W_k^Q$ is a Brownian motion under the forward measure $Q^{T_{k+1}}$. The drift under the spot LIBOR measure is

$$\mu_k(t) = -\sigma_k(t) \sum_{j=\eta(t)}^{k} \frac{\tau_j \rho_{kj}\sigma_j(t) L_j(t)}{1 + \tau_j L_j(t)},$$

with $\tau_j$ the day-count fraction, $\rho_{kj}$ the instantaneous correlation between forward rates $k,j$, and $\eta(t)$ the index of the next fixing. The model is **Markovian in the vector of forward LIBORs** — dimension equals the number of curve pillars.

### 1.2 Calibration

- **Correlations $\rho_{kj}$:** from historical time series of forward-rate changes or from swaption/basket prices; typically parameterized as $\rho_{kj} = e^{-\theta|T_k - T_j|}$ (exponential decorrelation) plus block structure.
- **Volatilities $\sigma_k(t)$:** piecewise-constant per expiry, calibrated to caplet/swaption volatilities (e.g., via SABR per expiry for the smile, mapped into $\sigma_k$).
- **Smile:** standard LMM has lognormal forward dynamics (no smile). Market-standard extensions:
  - **SABR-LMM:** each forward follows a SABR-type dynamics $dF_k = \alpha_k F_k^{\beta_k} dW_k$, $d\alpha_k = \nu_k \alpha_k dZ_k$ — produces a realistic smile per expiry while retaining LMM drift structure (Rebonato 2009).
  - **Local-vol LMM / Quasi-Gaussian LMM (QG-LMM):** displaced-diffusion or local-vol functions per forward.

### 1.3 When to Use / Limitations

**Best for:** path-dependent exotics — Bermudan swaptions, callable floaters, range accruals, TARNs — where a full curve dynamics is needed. **Limitations:** high dimension ($\sim$10–30 factors) makes calibration heavy; the drift's dependence on $L_j$ creates a coupled nonlinear SDE requiring careful simulation (predictor–corrector or exact one-step schemes); smile dynamics require the SABR extension which adds parameters and calibration cost; post-LIBOR transition to SOFR/ESTR requires reformulating on OIS curves (multi-curve, CSA discounting).

**Canonical reference:** Brace, Gatarek, Musiela (1997), "The Market Model of Interest Rate Dynamics," *Mathematical Finance* 7(2), 127–155; Andersen & Piterbarg (2010) *Interest Rate Modeling* Vol. III; Rebonato (2009) *Interest-Rate Option Models*.

---

## 2. Cheyette Model (HJM with Markovian Projection)

### 2.1 Formulation

The Cheyette model (Cheyette 1992; Hunt–Kennedy 2000 generalization) is an HJM framework where bond prices depend on the state only through a finite set of Markov factors. Writing the instantaneous forward rate as

$$f(t,T) = f^M(0,t,T) + \sum_{i=1}^n x_i(t)\, g_i(t,T),$$

where $f^M$ is the initial forward curve and $x_i(t)$ are Markov factors with dynamics

$$dx_i(t) = \big[\theta_i(t) - \kappa_i x_i(t)\big]dt + \sigma_i(t)\, dW_i(t),$$

the HJM no-arbitrage condition pins down the drift of $f$ and the volatility functions $g_i$ satisfy consistency ODEs. The result: **finite-dimensional Markovian dynamics for the entire yield curve** — the crucial advantage over generic HJM (which is infinite-dimensional).

### 2.2 Properties

- **Bond option prices:** closed-form Gaussian formulas for European options on zero-coupon bonds (and approximately for swaptions).
- **Calibration:** fit factors to the initial curve plus cap/swaption vols; equivalent to a multi-factor Hull–White-type model when $g_i$ are exponential.
- **Flexibility:** choice of $g_i$ (e.g., $g_i(t,T) = e^{-\kappa_i(T-t)}$ gives Hull–White; other shapes give Cheyette's original "flexible" family) controls curve dynamics.

### 2.3 Limitations

- Produces little or no smile in swaption vols (Gaussian factors → normal vols; adding a SABR-like stochastic-vol layer is possible but ad hoc).
- Multi-factor versions need many factors to fit both curve shape changes and decorrelation, eroding tractability.
- Best used as an analytic/HJM-consistent alternative to Hull–White for pricing rate exotics where a Markovian curve model is required.

**Canonical reference:** Cheyette (1992), "Modeling the Bond Market," *Financial Analysts Journal*; Hunt & Kennedy (2000), "The Markov Chain Approximation of the Heath–Jarrow–Morton Model," *Journal of Computational Finance*.

---

## 3. Markov-Functional and Markov-SV Models

### 3.1 Markov-Functional (Rainford–Hunt–Kennedy)

A Markov-functional model maps a low-dimensional Markov state $x_t$ to the yield curve via a calibrated functional $\mathcal{F}$:

$$P(t,T) = \mathcal{F}(x_t; t, T),$$

chosen so that (i) the initial curve is matched and (ii) a set of European swaption/cap prices is approximately matched (calibration is done on a grid, e.g., by an iterative "calibration functional" per expiry). $x_t$ is typically a one-factor Gaussian diffusion or a displaced-diffusion process.

- **Strength:** extremely fast exotic pricing — Bermudan swaptions by Monte Carlo on a 1-D state; widely used historically for callable structures.
- **Weakness:** functional approximation can produce unrealistic intermediate dynamics; smile dynamics are limited; calibration quality depends on the pillar set.

### 3.2 Markov-SV (Andreasen–Huge / Antonov)

Extends Markov-functional by letting the state include a stochastic volatility factor: $x_t = (r_t^{\mathrm{short}}, v_t)$ with $v_t$ a SABR-type or CIR volatility. The functional is then a function of both state variables, fit to swaption smiles. This is essentially a low-dimensional SABR-consistent rate model — a practical alternative to full SABR-LMM for desks that need smile dynamics without LMM's dimensionality.

### 3.3 Comparison

| Model | Dimension | Smile | Exotics | Calibration | Status |
|-------|-----------|-------|---------|-------------|--------|
| LMM | High (10–30) | Via SABR ext. | Best | Heavy | Production standard |
| Cheyette | Low (1–5) | None/limited | Good (European/path) | Light | Analytic niche |
| Markov-functional | 1 | Approximate | Fast | Medium | Desk tool |
| Markov-SV | 2–3 | Good | Fast | Medium | Growing niche |

---

## 4. Modern Context

Post-2008 multi-curve (OIS discounting + multiple forwarding curves), post-LIBOR transition (SOFR/ESTR compounded-in-arrears), and negative-rate environments have reshaped these models: LMM is re-parameterized on OIS discounting with spread curves; Cheyette/Hull–White handle negative rates naturally; SABR extensions handle the shifted-forward issue. For most new exotic rates work, **SABR-LMM** or a **multi-factor Markov-SV model** is the practitioner choice; Cheyette remains the cleanest analytic Markovian-HJM reference.

**Canonical references:** Brace–Gatarek–Musiela (1997); Andersen & Piterbarg (2010); Hunt & Kennedy (2000); Cheyette (1992); Rebonato (2009); Antonov & Spector (2012) for Markov-SV.
