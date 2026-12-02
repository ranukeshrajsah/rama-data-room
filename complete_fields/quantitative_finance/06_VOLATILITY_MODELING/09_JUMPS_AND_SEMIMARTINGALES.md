---
title: "Jumps, Semimartingales, and Volatility"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/06_VOLATILITY_MODELING/09_JUMPS_AND_SEMIMARTINGALES.md
document_type: document
last_reviewed: 2026-11-30
---
# Jumps, Semimartingales, and Volatility

## 1. Introduction

The Brownian-motion-based models of earlier chapters assume continuous price paths. Empirical evidence overwhelmingly rejects this assumption: asset prices jump — discontinuously — at earnings announcements, macroeconomic releases, central bank decisions, and crises. Jumps are not just a nuisance; they are a first-order feature of financial markets that affects option pricing (especially short-dated and deep OTM options), volatility estimation (jumps contaminate realized variance), risk management (jump risk is the dominant tail risk), and hedging (delta hedging fails across jumps). This chapter develops the theory of jumps in financial models: Poisson and compound Poisson processes, Lévy processes, jump-diffusion models, semimartingale theory, and the implications for volatility.

## 2. Poisson and Compound Poisson Processes

### 2.1 The Poisson process

A **Poisson process** $N_t$ with intensity $\lambda$ counts events occurring at rate $\lambda$:

$$
P(N_t = k) = e^{-\lambda t}\frac{(\lambda t)^k}{k!}, \qquad E[N_t] = \lambda t, \qquad \operatorname{Var}(N_t) = \lambda t.

$$

Inter-arrival times are exponential with mean $1/\lambda$. The process has independent increments and is a martingale after subtracting the compensator: $N_t - \lambda t$ is a martingale.

### 2.2 Compound Poisson process

A **compound Poisson process** adds random jump sizes:

$$
J_t = \sum_{i=1}^{N_t} Y_i,
$$

where $Y_i$ are i.i.d. jump sizes with distribution $F_Y$ independent of $N_t$. The characteristic function is

$$
E[e^{iuJ_t}] = \exp\bigl(\lambda t\,(E[e^{iuY}] - 1)\bigr).
$$

The mean is $\lambda t\,E[Y]$ and variance is $\lambda t\,E[Y^2]$. For financial returns, $Y$ is typically negative-skewed (crash jumps) with heavy tails.

### 2.3 Jump-diffusion: Merton's model

Merton (1976) combined Brownian motion with compound Poisson jumps:

$$
\frac{dS_t}{S_{t-}} = (r-q-\lambda k)\,dt + \sigma\,dW_t + (e^Y - 1)\,dN_t,
$$

where $Y \sim N(\mu_J, \sigma_J^2)$ is the log-jump size, $k = E[e^Y - 1] = e^{\mu_J + \sigma_J^2/2} - 1$ is the mean jump compensation, and $\lambda$ is the jump intensity. The price is a **jump-diffusion**: continuous diffusion plus discrete jumps.

### 2.4 Properties of Merton's model

- **Fat tails:** the jump component creates excess kurtosis even with Gaussian diffusion.
- **Skewness:** negative mean jumps create negative skewness.
- **Smile:** Merton's model produces a volatility smile — implied vol is higher for OTM puts (downside jumps) than for ATM options.
- **Characteristic function:** available in closed form, enabling Fourier pricing.

$$
\phi(u) = \exp\bigl(iu(r-q-\lambda k)T - \tfrac12\sigma^2 u^2 T + \lambda T(e^{iu\mu_J - u^2\sigma_J^2/2} - 1)\bigr).
$$

## 3. Lévy Processes

### 3.1 Definition

A **Lévy process** $X_t$ is a stochastic process with stationary independent increments, right-continuous paths with left limits (càdlàg), and $X_0 = 0$. It generalizes Brownian motion and Poisson processes. By the **Lévy–Itô decomposition**, any Lévy process can be written as

$$
X_t = \gamma t + \sigma W_t + \int_0^t\int_{|x|<1} x\,\tilde N(ds,dx) + \int_0^t\int_{|x|\ge1} x\,N(ds,dx),
$$

where $\gamma$ is drift, $\sigma$ is diffusion volatility, $N$ is a Poisson random measure with intensity $dt\,\nu(dx)$, and $\tilde N$ is the compensated measure. The **Lévy measure** $\nu(dx)$ controls jump activity and size distribution.

### 3.2 Key examples

- **Brownian motion:** $\nu = 0$, pure diffusion.
- **Poisson process:** $\nu(dx) = \lambda\delta_1(dx)$, unit jumps at rate $\lambda$.
- **Compound Poisson:** $\nu(dx) = \lambda F_Y(dx)$, finite jump activity.
- **Variance Gamma (VG):** $\nu(dx) = \frac{C}{|x|}e^{-M x}\mathbf{1}_{x>0} + \frac{C}{|x|}e^{G|x|}\mathbf{1}_{x<0}dx$ — infinite activity, finite variation, exponential tails.
- **Normal Inverse Gaussian (NIG):** $\nu(dx) = \frac{C}{|x|}e^{Ax}K_1(B|x|)dx$ — infinite activity, semi-heavy tails.
- **CGMY:** $\nu(dx) = C\frac{e^{-Mx}}{x^{1+Y}}\mathbf{1}_{x>0} + C\frac{e^{-G|x|}}{|x|^{1+Y}}\mathbf{1}_{x<0}dx$ — controls activity ($Y$), tail decay ($M,G$), and jump asymmetry.

### 3.3 Exponential Lévy models

For asset pricing, the relevant class is **exponential Lévy models**: $S_t = S_0 e^{X_t}$ where $X_t$ is a Lévy process. The risk-neutral drift is set so that $E[S_t] = S_0 e^{(r-q)t}$. These models capture fat tails, skewness, and jumps while remaining analytically tractable via the characteristic function.

## 4. Semimartingales and General Jump Models

### 4.1 Semimartingale definition

A **semimartingale** is a process $X_t$ that can be decomposed as $X_t = M_t + A_t$, where $M$ is a local martingale and $A$ is a process of finite variation. All the models discussed — Brownian motion, Poisson processes, Lévy processes, jump-diffusions, stochastic volatility with jumps — are semimartingales. The semimartingale property is essential for Itô calculus and for the existence of stochastic integrals.

### 4.2 Itô's formula for jump processes

For a semimartingale $X_t$ and a $C^2$ function $f$, Itô's formula is

$$
f(X_t) = f(X_0) + \int_0^t f'(X_{s-})\,dX_s + \frac12\int_0^t f''(X_{s-})\,d[X^c]_s + \sum_{s\le t}\bigl[f(X_s) - f(X_{s-}) - f'(X_{s-})\Delta X_s\bigr],
$$

where $[X^c]$ is the quadratic variation of the continuous part and the sum accounts for jumps. The jump term is the key difference from the continuous case: jumps contribute $f(X_s) - f(X_{s-})$ directly, not through a derivative.

### 4.3 Quadratic variation with jumps

For a semimartingale, the quadratic variation $[X]_t$ includes both continuous and jump contributions:

$$
[X]_t = [X^c]_t + \sum_{s\le t}(\Delta X_s)^2.
$$

For a jump-diffusion $dS/S = \mu dt + \sigma dW + (e^Y-1)dN$, the quadratic variation of $\log S$ is

$$
[\log S]_t = \sigma^2 t + \sum_{i=1}^{N_t} Y_i^2,
$$

which is the sum of continuous variance and squared jumps. This is what realized variance estimates — it includes jumps, which is why jump-robust estimators (bipower variation) are needed for the continuous component.

## 5. Jumps and Volatility

### 5.1 Jumps contaminate realized variance

Realized variance $RV_t = \sum_j r_{t,j}^2$ converges to $[\log S]_t$, which includes jump contributions. For volatility forecasting and risk management, we often want the **continuous** variance only. The **bipower variation**

$$
BV_t = \frac{\pi}{2}\sum_{j=2}^m |r_{t,j}||r_{t,j-1}|
$$

estimates the continuous variance, and the jump component is $RJ_t = RV_t - BV_t$. A jump test (e.g., the ratio statistic $RJ_t/RV_t$) can detect whether jumps occurred.

### 5.2 Jumps and implied volatility

Jumps affect implied volatility in two ways:

1. **Smile:** jump risk creates a volatility smile — OTM puts are more expensive because they protect against downside jumps. The smile's curvature is related to jump intensity and size.
2. **Term structure:** short-dated options are more sensitive to jump risk (jumps can happen tomorrow), while long-dated options average over many jumps, so the term structure of IV reflects the jump risk premium.

### 5.3 Jumps and hedging

Delta hedging assumes continuous price movements. When a jump occurs, the hedge is instantly wrong by the jump size times delta. For large jumps, this can be catastrophic. **Gap risk** is the risk of losses due to jumps; it cannot be eliminated by delta hedging and requires either jump-aware models or tail hedges.

### 5.4 Stochastic volatility with jumps

The most realistic models combine stochastic volatility with jumps:

$$
dS_t = (r-q)S_t dt + \sqrt{v_t}S_t dW_t^1 + S_{t-}(e^Y - 1)dN_t,
$$

$$
dv_t = \kappa(\theta - v_t)dt + \xi\sqrt{v_t}dW_t^2,
$$

where $Y$ is the log-jump size (possibly correlated with the diffusion shocks). This **SVJ** (stochastic volatility with jumps) model captures both volatility clustering and jump risk. Calibration is more complex (more parameters) but the fit to the surface is better, especially at short maturities.

## 6. Jump Models in Practice

### 6.1 Merton jump-diffusion

The simplest jump model: constant jump intensity $\lambda$, log-normal jump sizes. Easy to calibrate (4 jump parameters: $\lambda, \mu_J, \sigma_J$) but too rigid — cannot capture time-varying jump intensity or heavy-tailed jump sizes.

### 6.2 Kou's double exponential jump-diffusion

Kou (2002) uses double-exponential jump sizes (asymmetric Laplace distribution), which better captures the skewness of equity jumps. The model has closed-form Laplace transforms for barrier options.

### 6.3 Variance Gamma and CGMY

Pure jump models (no diffusion) where all price movement is from jumps. VG has infinite activity (many small jumps) and finite variation; CGMY generalizes with separate parameters for activity ($Y$), tail decay ($M,G$), and jump asymmetry. These models fit the smile well but can produce unrealistic dynamics for hedging.

### 6.4 Hawkes processes

Self-exciting point processes where jumps cluster: a jump increases the probability of subsequent jumps. This captures the empirical fact that jumps cluster in time (e.g., during crises). Hawkes processes are used for modeling order flow and jump clustering.

## 7. Worked Examples

### 7.1 Merton model option price

For $S_0 = 100$, $K = 100$, $T = 0.25$, $r = 0.05$, $\sigma = 0.2$, $\lambda = 2$ (jumps per year), $\mu_J = -0.05$, $\sigma_J = 0.1$: the ATM call price is approximately $C \approx 4.85$, corresponding to implied vol $\approx 23\%$ — higher than the diffusion vol $20\%$ because jump risk adds to the option value. The 25-delta put has IV $\approx 26\%$ (downside jump protection), while the 25-delta call has IV $\approx 20\%$ — a steep skew from negative jumps.

### 7.2 Jump contribution to realized variance

For a day with $m = 78$ five-minute returns, suppose $RV = 0.0012$ and $BV = 0.0009$. The jump component is $RJ = 0.0003$, which is 25% of total variance — a jump occurred. The continuous vol is $\sqrt{0.0009 \times 252} \approx 47.6\%$, while the total vol is $\sqrt{0.0012 \times 252} \approx 55\%$. The difference reflects the jump risk premium.

### 7.3 Jump risk and VaR

A portfolio with delta-hedged options has small diffusion risk but large jump risk. If a 10% overnight jump occurs, the option value changes by approximately $\Delta \times 10\% + \frac12 \Gamma \times (10\%)^2$. For an ATM option with $\Delta = 0.5$, $\Gamma = 0.02$, the jump P&L is $0.5 \times 10 - 0.5 \times 0.02 \times 100 = 5 - 1 = 4$ per unit — much larger than the daily diffusion P&L. VaR models must include jump risk explicitly.

## 8. Summary

Jumps are a first-order feature of financial markets that cannot be ignored in volatility modeling. Poisson and compound Poisson processes provide the building blocks; Lévy processes generalize to infinite activity; semimartingale theory provides the mathematical framework. Jumps contaminate realized variance (requiring jump-robust estimators), create volatility smiles (especially at short maturities), and dominate tail risk (making delta hedging insufficient). The most realistic models combine stochastic volatility with jumps (SVJ), capturing both volatility clustering and jump risk.

## 9. References

- Applebaum, D. (2009). *Lévy Processes and Stochastic Calculus* (2nd ed.). Cambridge University Press.
- Cont, R., & Tankov, P. (2004). *Financial Modelling with Jump Processes*. Chapman & Hall/CRC.
- Kou, S. G. (2002). "A Jump-Diffusion Model for Option Pricing." *Management Science* 48(8), 1086–1101.
- Merton, R. C. (1976). "Option Pricing When Underlying Stock Returns Are Discontinuous." *Journal of Financial Economics* 3(1–2), 125–144.
- Protter, P. (2005). *Stochastic Integration and Differential Equations* (2nd ed.). Springer.
- Tankov, P., & Cont, R. (2004). "Financial Modelling with Jump Processes." *Applied Mathematical Finance*.
