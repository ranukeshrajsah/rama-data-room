---
title: "Equations and Models Registry — Interest Rate Models"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/32_EQUATIONS_MODELS_REGISTRY/02_INTEREST_RATE_MODELS.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
scope: "Short-rate, forward-rate, market, and quasi-Gaussian models for the term structure of interest rates, plus inflation and credit-linked hybrids."
---
# Equations and Models Registry — Interest Rate Models

**Status:** Deep
**Scope:** Short-rate, forward-rate, market, and quasi-Gaussian models for the term structure of interest rates, plus inflation and credit-linked hybrids.

---

## 1. Short-Rate Models (One-Factor)

### 1.1 Vasicek (1977)

$$dr_t = \kappa(\theta - r_t)dt + \sigma_r dW_t$$

Bond price:
$$P(t,T) = A(t,T)e^{-B(t,T)r_t}$$
$$B(t,T) = \frac{1-e^{-\kappa(T-t)}}{\kappa}$$
$$A(t,T) = \exp\left[\left(\theta - \frac{\sigma_r^2}{2\kappa^2}\right)(B(t,T) - (T-t)) - \frac{\sigma_r^2}{4\kappa}B(t,T)^2\right]$$

**Calibration:** $\kappa, \theta, \sigma_r$ from historical yields or OLS on $dr_t$.

**Limitations:** Negative rates possible; constant volatility; cannot fit yield curve exactly without time-dependent $\theta$.

### 1.2 Cox–Ingersoll–Ross (CIR, 1985)

$$dr_t = \kappa(\theta - r_t)dt + \sigma_r\sqrt{r_t}dW_t$$

Non-central chi-square transition density; bond price:
$$P(t,T) = A(t,T)e^{-B(t,T)r_t}$$
$$B(t,T) = \frac{2(e^{\gamma\tau}-1)}{(\gamma+\kappa)(e^{\gamma\tau}-1)+2\gamma}, \quad \gamma = \sqrt{\kappa^2+2\sigma_r^2}$$
$$A(t,T) = \left(\frac{2\gamma e^{(\kappa+\gamma)\tau/2}}{(\gamma+\kappa)(e^{\gamma\tau}-1)+2\gamma}\right)^{2\kappa\theta/\sigma_r^2}$$

**Feller condition:** $2\kappa\theta \geq \sigma_r^2$ ensures $r_t > 0$.

### 1.3 Hull–White / Extended Vasicek

$$dr_t = [\theta(t) - \kappa r_t]dt + \sigma_r dW_t$$

Fit $\theta(t)$ to initial yield curve exactly. Bond price:
$$P(t,T) = \frac{P(0,T)}{P(0,t)} \exp\left[-\frac{1}{2}(V(t,T) - V(0,T-t)) + (B(0,T) - B(0,t))x_t\right]$$

where $x_t$ is the shifted short rate.

### 1.4 Black–Karasinski

$$d\ln r_t = [\theta(t) - \kappa\ln r_t]dt + \sigma_r dW_t$$

Positive rates; mean reversion in log space; tractable bond options.

### 1.5 G1++ / G2++ (Multi-Factor Gaussian)

$$r_t = x_t + y_t + \psi(t)$$
$$dx_t = -a x_t dt + \sigma_x dW^x, \quad dy_t = -b y_t dt + \sigma_y dW^y$$

Two-factor version fits yield curve and swaption vol surface.

### 1.6 Quadratic Gaussian (QG)

$$r_t = \frac{1}{2}(x_t^2 + y_t^2) + \cdots$$

Allows negative rates with tractable bond options; used for inflation derivatives.

---

## 2. Forward-Rate Models

### 2.1 Heath–Jarrow–Morton (HJM)

$$df(t,T) = \sigma(t,T)\int_t^T \sigma(t,s)ds\,dt + \sigma(t,T)dW_t$$

**No-arbitrage condition:** Drift of $f(t,T)$ is determined by volatility $\sigma(t,T)$.

**Limitation:** Infinite-dimensional; calibration to discrete instruments difficult.

### 2.2 Libor Market Model (LMM)

Each forward rate $F_k(t)$ (for period $[T_k, T_{k+1}]$):
$$\frac{dF_k(t)}{F_k(t)} = \sigma_k(t)\sum_{j=\eta(t)}^k \frac{\tau_j \rho_{kj}\sigma_j(t) F_j(t)}{1+\tau_j F_j(t)}dt + \sigma_k(t)dW_k^N(t)$$

under the spot measure; drift is measure-dependent.

**Calibration:** Caplet/floorlet volatilities via SABR per forward rate; swaption vol via correlation matrix.

**When to use:** Exotic rates derivatives; CMS options; Bermudan swaptions.

**Canonical reference:** Brace, Gatarek, Musiela (1997); Jamshidian (1997); Andersen and Piterbarg (2010).

### 2.3 Cheyette Model

State variables: instantaneous forward rates $f(t,T)$.

$$df(t,T) = \sigma(t,T)\int_t^T \sigma(t,s)ds\,dt + \sigma(t,T)dW_t$$

Equivalent to HJM but expressed in terms of forward rates; used for callable bonds and CMS.

---

## 3. Market Models and Quasi-Gaussian

### 3.1 Market Model (Jamshidian 1989; El Karoui–Rochet 1989)

Forward LIBOR rates are lognormal under forward measures:
$$\frac{dF_k(t)}{F_k(t)} = \sigma_k(t)dW_k^{T_{k+1}}(t)$$

**Limitation:** Each rate has its own measure; cross-rate consistency requires drift corrections.

### 3.2 Quasi-Gaussian (QG) Models

Short rate is affine in Gaussian factors plus a deterministic shift:
$$r_t = x_t + \psi(t)$$

allows exact fit to initial yield curve with tractable bond options.

---

## 4. SABR for Interest Rates

See `01_OPTION_PRICING_MODELS.md` §6. Used for caps/floors, swaptions, and CMS options. Market convention for quoting swaption vols.

---

## 5. Inflation Models

### 5.1 Jarrow–Yildirim

$$I_t = I_0 \exp\left(\int_0^t (r_s + x_s)ds\right)$$
where $x_s$ is inflation rate following a mean-reverting process.

**When to use:** Inflation-linked bonds (TIPS, linkers); inflation swaps.

### 5.2 Quadratic Gaussian Inflation

Inflation rate modeled as quadratic in Gaussian factors; allows negative rates and skew.

**Canonical reference:** Jarrow and Yildirim (2003), "Pricing Treasury Inflation Protected Securities and Other Inflation Derivatives"; Mercurio (2005), "Pricing Inflation-Indexed Derivatives."

---

## 6. Credit-Linked Interest Rate Hybrids

### 6.1 Credit Default Swap (CDS) Pricing

Reduced-form intensity model:
$$V_{CDS} = (1-R)\int_0^T D(0,t) \lambda_t Q(\tau>t) dt - s_{CDS}\sum_i \Delta_i D(0,T_i) Q(\tau>T_i)$$

where $D$ is discount factor, $\lambda_t$ hazard rate, $R$ recovery, $s_{CDS}$ spread.

### 6.2 Wrong-Way Risk

Correlation between exposure and counterparty credit quality; modeled via copula or structural link.

---

## 7. Multi-Curve Framework

Post-2008, OIS discounting replaced LIBOR discounting. Modern framework:

- **OIS curve:** Built from overnight index swaps (SOFR, €STR, SONIA).
- **Projection curves:** Separate curves for each index (SOFR term, EURIBOR, etc.).
- **Basis spreads:** Cross-currency and tenor basis adjustments.

**When to use:** All post-crisis derivatives pricing; XVA; collateralized trading.

**Canonical reference:** Andersen and Piterbarg (2010); Henrard (2014), *Interest Rate Modelling in the Multi-Curve Framework*.

---

## 8. Model Comparison

| Model | Fit to Curve | Negative Rates | Vol Smile | Exotic Payoffs | Calibration Speed |
|-------|-------------|----------------|-----------|----------------|-------------------|
| Vasicek | No | Yes | No | Tractable | Fast |
| CIR | No | No | No | Tractable | Fast |
| Hull–White | Exact | Yes | Limited | Tractable | Fast |
| Black–Karasinski | Exact | No | Limited | Tractable | Medium |
| LMM | Approx | No | Yes (SABR) | Monte Carlo | Slow |
| Cheyette | Exact | Yes | Limited | Semi-analytic | Medium |
| QG | Exact | Yes | Yes | Tractable | Medium |
| SABR | Per-expiry | N/A | Yes | Approximate | Fast |

## 9. Implementation Notes

- **Python:** `QuantLib` (`HullWhite`, `Gsr`, `Lfm` models), `finmarketpy` (deprecated), `rateslib` (modern, OIS/multi-curve), `Strata` (Java).
- **Calibration:** Bootstrap OIS curve from swaps; calibrate SABR per swaption expiry; fit correlation for LMM.
- **Validation:** Check positivity of forward rates, no-arbitrage conditions, put–call parity on swaptions.
