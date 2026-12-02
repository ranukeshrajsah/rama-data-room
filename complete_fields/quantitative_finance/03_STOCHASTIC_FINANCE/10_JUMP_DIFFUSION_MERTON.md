---
title: "Jump-Diffusion and Exponential Lévy Models: Merton, Kou, and Applications"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/03_STOCHASTIC_FINANCE/10_JUMP_DIFFUSION_MERTON.md
document_type: document
last_reviewed: 2026-11-30
---
# Jump-Diffusion and Exponential Lévy Models: Merton, Kou, and Applications

## 1. Introduction

Jump-diffusion models combine continuous diffusion (Brownian motion) with discrete jumps (Poisson or compound Poisson), providing a realistic description of asset returns that captures both the continuous fluctuations and the discontinuous moves observed in markets. This chapter develops the Merton jump-diffusion model in depth, the Kou double-exponential extension, exponential Lévy models generally, and their applications to option pricing, risk management, and volatility modeling.

## 2. The Merton Jump-Diffusion Model

### 2.1 Model definition

Merton (1976) proposed the jump-diffusion model for stock prices:

$$
\frac{dS_t}{S_{t-}} = (r - q - \lambda k)\,dt + \sigma\,dW_t + (e^{Y} - 1)\,dN_t,
$$

where:

- $S_{t-}$ is the pre-jump price (left limit).
- $r$ is the risk-free rate, $q$ the dividend yield.
- $\lambda$ is the jump intensity (expected jumps per year).
- $k = E[e^Y - 1] = e^{\mu_J + \sigma_J^2/2} - 1$ is the mean jump compensation.
- $\sigma$ is the diffusion volatility.
- $W_t$ is standard Brownian motion.
- $N_t$ is a Poisson process with intensity $\lambda$.
- $Y \sim N(\mu_J, \sigma_J^2)$ is the log-jump size.

The drift adjustment $-\lambda k$ ensures $E[S_t] = S_0 e^{(r-q)t}$ under the risk-neutral measure.

### 2.2 Solution and distribution

The solution is

$$
S_T = S_0 \exp\Bigl((r-q-\lambda k - \tfrac12\sigma^2)T + \sigma W_T + \sum_{i=1}^{N_T} Y_i\Bigr),
$$

where $N_T \sim \text{Poisson}(\lambda T)$ and $Y_i \sim N(\mu_J, \sigma_J^2)$. Conditional on $N_T = n$, $\log S_T$ is Gaussian with mean $(r-q-\lambda k - \sigma^2/2)T + n\mu_J$ and variance $\sigma^2 T + n\sigma_J^2$. The unconditional distribution is a **Poisson mixture of lognormals** — fat-tailed and skewed.

### 2.3 Characteristic function

$$
\phi(u) = E[e^{iu\log S_T}] = \exp\bigl(iu(\log S_0 + (r-q-\lambda k - \sigma^2/2)T) - \tfrac12\sigma^2 u^2 T + \lambda T(e^{iu\mu_J - u^2\sigma_J^2/2} - 1)\bigr).
$$

This closed form enables Fourier pricing of options.

### 2.4 Option pricing

European options are priced by Fourier inversion. The call price is

$$
C = S_0 e^{-qT} \Pi_1 - K e^{-rT} \Pi_2,
$$

where $\Pi_1$ and $\Pi_2$ are computed by numerical integration of the characteristic function. Alternatively, the **series expansion** (Merton 1976) expresses the price as a weighted sum of Black–Scholes prices:

$$
C = \sum_{n=0}^\infty \frac{e^{-\lambda' T}(\lambda' T)^n}{n!} C_{BS}(S_0, K, T, r_n, \sigma_n),
$$

where $\lambda' = \lambda(1+k)$, $r_n = r - \lambda k + n\mu_J/T$, $\sigma_n^2 = \sigma^2 + n\sigma_J^2/T$. The series converges rapidly for small $\lambda T$.

## 3. The Kou Double-Exponential Jump-Diffusion

### 3.1 Model definition

Kou (2002) replaced the Gaussian jump sizes with **double-exponential** (asymmetric Laplace) jump sizes:

$$
Y \sim \begin{cases} +\text{Exp}(\eta_1) & \text{with prob. } p, \\ -\text{Exp}(\eta_2) & \text{with prob. } 1-p, \end{cases}
$$

where $\eta_1, \eta_2 > 0$ are the rate parameters for positive and negative jumps, and $p \in (0,1)$ is the probability of an up-jump. The jump density is

$$
f_Y(y) = p\eta_1 e^{-\eta_1 y}\mathbf{1}_{y>0} + (1-p)\eta_2 e^{\eta_2 y}\mathbf{1}_{y<0}.
$$

### 3.2 Properties

- **Asymmetric tails:** positive jumps decay at rate $\eta_1$, negative at rate $\eta_2$. For equities, typically $\eta_2 < \eta_1$ (negative jumps are larger) — capturing crash risk.
- **Finite moments:** all moments exist (exponential tails).
- **Laplace transform:** available in closed form, enabling analytic formulas for barrier and lookback options.

### 3.3 Characteristic function

$$
\phi(u) = \exp\bigl(iu(\log S_0 + (r-q-\lambda k - \sigma^2/2)T) - \tfrac12\sigma^2 u^2 T + \lambda T\bigl(\frac{p\eta_1}{\eta_1 - iu} + \frac{(1-p)\eta_2}{\eta_2 + iu} - 1\bigr)\bigr),
$$

where $k = E[e^Y - 1] = \frac{p\eta_1}{\eta_1 - 1} + \frac{(1-p)\eta_2}{\eta_2 + 1} - 1$ (requires $\eta_1 > 1$).

### 3.4 Financial advantages

Kou's model produces a more realistic skew than Merton's because the asymmetric exponential tails better capture the empirical distribution of jumps. It is particularly good for pricing barrier options (closed-form Laplace transforms) and for modeling assets with frequent small jumps and occasional large crashes.

## 4. Exponential Lévy Models: General Framework

### 4.1 Definition

An **exponential Lévy model** specifies the asset price as $S_t = S_0 e^{X_t}$ where $X_t$ is a Lévy process. The risk-neutral dynamics require

$$
E^{\mathbb{Q}}[S_t] = S_0 e^{(r-q)t} \quad \Longrightarrow \quad X_t \text{ has drift } (r-q)t - \log E[e^{X_t^0}],
$$

where $X_t^0$ is the Lévy process with zero drift. The characteristic exponent $\psi(u) = \log E[e^{iuX_1}]$ determines all pricing formulas.

### 4.2 Fourier pricing

The general Fourier pricing formula for a European call is

$$
C = \frac{e^{-\alpha k}}{\pi}\int_0^\infty e^{-ivk}\,\psi_{CF}(v)\,dv,
$$

where $k = \log K$, $\alpha > 0$ is a damping parameter, and $\psi_{CF}$ involves the characteristic function of $\log S_T$. The FFT (Fast Fourier Transform) computes prices for many strikes simultaneously.

### 4.3 Model comparison

| Model | Jump type | Tails | Skew | Parameters | Best for |
|---|---|---|---|---|---|
| Merton JD | Gaussian | Lognormal mixture | Moderate | 5 | Simple, intuitive |
| Kou DEJD | Double-exponential | Exponential | Strong | 6 | Barrier options, asymmetric jumps |
| VG | Infinite activity | Exponential | Moderate | 4 | Pure jump, no diffusion |
| NIG | Infinite activity | Semi-heavy | Moderate | 4 | Heavier tails than VG |
| CGMY | Infinite activity | Semi-heavy | Flexible | 5 | Most flexible |

## 5. Applications

### 5.1 Option pricing

Jump-diffusion models price options more accurately than Black–Scholes because they capture the volatility smile. The smile arises from jump risk: OTM puts are more expensive because they protect against downside jumps. Merton's model produces a reasonable smile; Kou's produces a better skew; CGMY produces the best fit but with more parameters.

### 5.2 Risk management

Jump risk is the dominant tail risk for many portfolios. Delta-hedged option positions have small diffusion risk but large jump risk. VaR models must include jumps explicitly — a Gaussian VaR will underestimate tail risk by a factor of 2–5.

### 5.3 Volatility modeling

Jumps contaminate realized variance. For volatility forecasting, use jump-robust estimators (bipower variation). For option pricing, jumps are essential — they explain the volatility smile and the variance risk premium.

### 5.4 Credit risk

Jump-diffusion models are used for structural credit risk models where the firm's asset value follows a jump-diffusion. Jumps represent sudden deteriorations in credit quality (downgrades, defaults).

## 6. Calibration

### 6.1 Objective function

Calibration minimizes the weighted sum of squared differences between model and market prices (or implied variances):

$$
\min_\theta \sum_{i,j} w_{ij}\bigl(C^{model}(K_i,T_j;\theta) - C^{mkt}(K_i,T_j)\bigr)^2,
$$

with weights $w_{ij}$ proportional to inverse bid-ask spread or vega.

### 6.2 Parameter identification

- $\sigma$ (diffusion vol): controls ATM vol and short-maturity smile.
- $\lambda$ (jump intensity): controls overall smile level and kurtosis.
- $\mu_J, \sigma_J$ (jump size): control skew and tail shape.
- For Kou: $\eta_1, \eta_2$ control tail decay; $p$ controls asymmetry.

### 6.3 Typical equity calibrations

For SPX options, typical Merton parameters: $\sigma \approx 0.15$, $\lambda \approx 1$–$3$, $\mu_J \approx -0.05$, $\sigma_J \approx 0.08$. For single stocks, $\lambda$ is higher (more idiosyncratic jumps) and $\sigma_J$ is larger.

## 7. Worked Examples

### 7.1 Merton option price

For $S_0 = 100$, $K = 100$, $T = 0.25$, $r = 0.05$, $q = 0$, $\sigma = 0.2$, $\lambda = 2$, $\mu_J = -0.05$, $\sigma_J = 0.1$: 

The mean jump compensation is $k = e^{-0.05 + 0.005} - 1 = e^{-0.045} - 1 \approx -0.044$. The effective drift is $r - \lambda k = 0.05 - 2(-0.044) = 0.05 + 0.088 = 0.138$. The ATM call price is approximately $C \approx 4.85$, corresponding to implied vol $\approx 23\%$ — higher than the diffusion vol $20\%$ because jump risk adds value.

### 7.2 Kou barrier option

For a down-and-out call with barrier $H = 90$, $S_0 = 100$, $K = 100$, $T = 1$, Kou parameters $\lambda = 1$, $p = 0.3$, $\eta_1 = 10$, $\eta_2 = 5$, $\sigma = 0.2$: the closed-form Laplace transform gives the barrier option price directly. The probability of hitting the barrier is higher than in Black–Scholes because negative jumps can push the price below 90 suddenly.

## 8. Summary

Jump-diffusion models combine diffusion and jumps to capture both continuous fluctuations and discontinuous moves. Merton's model is the simplest and most intuitive; Kou's double-exponential extension provides better skew and closed-form barrier option prices. Exponential Lévy models generalize to infinite activity jumps (VG, NIG, CGMY), offering more flexibility at the cost of complexity. All are tractable via Fourier methods and are essential for realistic option pricing and risk management.

## 9. References

- Cont, R., & Tankov, P. (2004). *Financial Modelling with Jump Processes*. Chapman & Hall/CRC.
- Kou, S. G. (2002). "A Jump-Diffusion Model for Option Pricing." *Management Science* 48(8), 1086–1101.
- Madan, D. B., Carr, P., & Chang, E. C. (1998). "The Variance Gamma Process and Option Pricing." *European Finance Review* 2(1), 79–105.
- Merton, R. C. (1976). "Option Pricing When Underlying Stock Returns Are Discontinuous." *Journal of Financial Economics* 3(1–2), 125–144.
