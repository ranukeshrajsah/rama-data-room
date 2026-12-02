---
title: "Advanced Volatility Dynamics — Local Vol, Rough Bergomi, and Markov-Functional Models"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/32_EQUATIONS_MODELS_REGISTRY/10_LOCAL_VOL_ROUGH_VOL.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (expanded)"
scope: "Dupire local volatility (full specification and calibration), the rBergomi rough volatility model, and the Markov-functional / Markov-SV approach to term structures. Extends `04_VOLATILITY_MODELS.md`."
---
# Advanced Volatility Dynamics — Local Vol, Rough Bergomi, and Markov-Functional Models

**Status:** Deep (expanded)
**Scope:** Dupire local volatility (full specification and calibration), the rBergomi rough volatility model, and the Markov-functional / Markov-SV approach to term structures. Extends `04_VOLATILITY_MODELS.md`.

---

## 1. Local Volatility (Dupire)

### 1.1 The Dupire Equation

If the risk-neutral spot follows

$$dS_t = (r_t - q_t)S_t\,dt + \sigma_{\mathrm{loc}}(S_t, t)\,S_t\,dW_t,$$

then European call prices $C(K,T)$ satisfy the forward equation

$$\frac{\partial C}{\partial T} = \frac{1}{2}\sigma_{\mathrm{loc}}^2(K,T)K^2 \frac{\partial^2 C}{\partial K^2} - (r_T - q_T)K\frac{\partial C}{\partial K} - q_T C,$$

which inverts to give local variance directly from the call-price surface:

$$\sigma_{\mathrm{loc}}^2(K,T) = \frac{\frac{\partial C}{\partial T} + (r_T - q_T)K\frac{\partial C}{\partial K} + q_T C}{\frac{1}{2}K^2 \frac{\partial^2 C}{\partial K^2}}.$$

### 1.2 Assumptions and Limitations

- **Perfect fit:** by construction, local vol reprices all European options exactly — no calibration error.
- **Sticky-strike dynamics:** the volatility surface moves with spot in a way that implies implied vols are roughly fixed in strike ("sticky strike"), contradicting observed "sticky delta"/"sticky moneyness" behavior.
- **Forward skew failure:** local vol implies forward implied volatilities that mean-revert toward ATM far too quickly (Bergomi 2005), mispricing forward-starting options, cliquets, and forward vol products.
- **Boundary behavior:** local vol can become singular near $S=0$ or at maturity (the "volatility explosion" problem); regularization (e.g., $\sigma_{\mathrm{loc}}^2 + \epsilon$) is standard.
- **Arbitrage:** interpolation schemes for the input surface can inject arbitrage; Gatheral's no-arbitrage conditions must be enforced before Dupire inversion.

### 1.3 Calibration Practice

Inputs: a smooth, arbitrage-free implied-vol surface (often SVI/SSVI-fitted). Compute $\partial_T C$, $\partial_K C$, $\partial_{KK}C$ numerically (finite differences on a dense strike grid, or via FFT). Output is used directly in PDE or Monte Carlo pricers for exotics.

**Canonical reference:** Dupire (1994), "Pricing with a Smile," *Risk* 7(1), 18–20; Gatheral (2006) *The Volatility Surface*, Ch. 2.

---







## 2. Rough Bergomi (rBergomi) Model

### 2.1 Dynamics

Gatheral, Jaisson, Rosenbaum (2018) showed that log-volatility of equity indices behaves like fractional Brownian motion with Hurst $H \approx 0.1$. The rBergomi model specifies

$$\frac{dS_t}{S_t} = \sqrt{v_t}\, dW_t, \qquad v_t = \xi_0(t) \exp\left(\eta W_t^H - \frac{\eta^2}{2} t^{2H}\right), \qquad W_t^H = \sqrt{2H}\int_0^t (t-s)^{H-1/2} dW_s^H,$$

with $d\langle W, W^H\rangle_t = \rho\, dt$ (spot–vol correlation). The variance process $v_t$ is a **lognormal Volterra process** — Gaussian fractional noise exponentiated — with no mean reversion at the $v$ level; mean reversion is encoded through the forward variance curve $\xi_0(t)$.

### 2.2 Key Properties

- **Power-law skew:** ATM skew $\sim T^{H-1/2}$, matching the empirically observed ~$T^{-0.4}$ decay for SPX (Heston gives $T^{-1/2}$).
- **Flat ATM term structure:** with $\xi_0(t)$ constant, ATM implied vol is nearly flat in maturity — matching index options.
- **Vol-of-vol:** $\eta$ controls smile convexity; $H$ controls skew decay; $\rho$ controls skew sign/steepness.
- **Rough paths:** simulation requires the hybrid scheme of Bennedsen–Lunde–Pakkanen or the rBergomi-specific schemes (Horvath–Jacquier–Tankov); cost is higher than Heston but tractable with GPUs.

### 2.3 Calibration

Four parameters $(\xi_0, \eta, H, \rho)$; $\xi_0(t)$ may be made time-dependent ("forward variance curve") to fit the ATM term structure exactly. Calibration typically fixes $H$ near 0.1–0.15 (estimated from realized volatility) and fits $(\eta, \rho, \xi_0)$ to the surface; some desks calibrate $H$ too. No-arbitrage is essentially guaranteed (the model is a continuous martingale with positive vol); residual arbitrage appears only through numerical noise.

### 2.4 When to Use / Limitations

**Best for:** equity index smile (SPX, SX5E), variance swaps, VIX options. **Limitations:** no mean reversion in the traditional sense (vol can drift far from ATM level); computational cost; maturity range $T < 1$yr is most reliable; extensions (e.g., rBergomi with jumps, quadratic rough Heston) address specific weaknesses. Not yet a production standard everywhere but rapidly adopted on index desks.

**Canonical reference:** Gatheral, Jaisson, Rosenbaum (2018), "Volatility Is Rough," *Quantitative Finance* 18(6), 933–949; Bayer, Friz, Gatheral (2016) "Pricing under Rough Volatility"; El Euch, Rosenbaum (2019) "The Characteristic Function of Rough Heston Models" (*Mathematical Finance*).

---

## 3. Markov-Functional Models

### 3.1 Concept

A Markov-functional model (Rainford, Hunt, Kennedy 2000) describes the term structure via a low-dimensional Markov state $x_t$ (usually Gaussian or a short-rate process) and a functional mapping to the yield curve:

$$P(t,T) = \frac{P_{\mathrm{init}}(0,T)}{P_{\mathrm{init}}(0,t)} \cdot \mathcal{M}(x_t, t, T) \cdot \text{calibration factor},$$

where $\mathcal{M}$ is chosen so that the model reprices an initial yield curve and (approximately) a set of European swaption/caplet prices. The state evolves as a one-factor Gaussian diffusion (Hull–White-like) or a displaced-diffusion process.

### 3.2 Assumptions and Calibration

- **Calibration:** fit the functional parameters so model swaption prices match market quotes (often via a pre-computed calibration surface, "calibration grid"). The model is essentially a dynamic interpolation of the swaption smile.
- **Exotic pricing:** Bermudan swaptions, callable bonds, and other path-dependent exotics are priced by Monte Carlo or PDE on the low-dimensional state — fast because the state is Markovian and low-dimensional.

### 3.3 Limitations

- The functional form is an approximation; the implied dynamics between calibration pillars can be unrealistic.
- Calibration quality degrades for strikes/maturities far from quoted swaptions.
- One-factor versions cannot capture decorrelation across the curve; multi-factor extensions exist but lose tractability.
- Largely a historical/desk tool; superseded in many shops by LMM-with-SABR or SABR-LMM hybrids (see `10_LMM_CHEYETTE_MARKOV.md`).

**Canonical reference:** Hunt, Kennedy (2000), "Financial Derivatives in Theory and Practice," *Review of Financial Studies*; Rainford (2004); Piterbarg (2010) for implementation details.

---

## 4. Cross-Model Notes

| Model | Vanilla fit | Dynamics | Exotics | Computation | Status |
|-------|-------------|----------|---------|-------------|--------|
| Local vol | Exact | Wrong (sticky strike) | PDE/MC | Medium | Widely used, known flaws |
| rBergomi | Excellent | Rough, realistic | MC required | High | Rising adoption (index) |
| Markov-functional | Approximate | Parametric | Fast MC | Low–Medium | Niche |
| SLV | Exact + dynamic | Correct | MC | High | Industry standard exotics |

**Canonical references:** Gatheral (2006); Bayer, Friz, Gatheral (2016); Guyon & Henry-Labordère (2013) *Nonlinear Option Pricing* (SLV/rough vol numerics); Glasserman (2004) *Monte Carlo Methods in Financial Engineering*.
