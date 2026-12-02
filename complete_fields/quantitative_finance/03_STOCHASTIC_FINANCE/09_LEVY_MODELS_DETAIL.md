---
title: "Lévy Processes in Finance II: Stable, Variance Gamma, CGMY, NIG, and Tempered Stable Processes"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/03_STOCHASTIC_FINANCE/09_LEVY_MODELS_DETAIL.md
document_type: document
last_reviewed: 2026-11-30
---
# Lévy Processes in Finance II: Stable, Variance Gamma, CGMY, NIG, and Tempered Stable Processes

## 1. Introduction

The first Lévy chapter established the general framework — the Lévy–Khintchine representation, the Lévy–Itô decomposition, and the financial motivation. This chapter develops the specific parametric families used in quantitative finance: **stable processes**, **variance gamma (VG)**, **normal inverse Gaussian (NIG)**, **CGMY**, and **tempered stable** processes. For each we give the characteristic function, the Lévy measure, the tail behavior, and the financial interpretation. These models are the workhorses of exponential Lévy asset pricing because they capture fat tails, skewness, and jumps while remaining analytically tractable via Fourier methods.

## 2. Stable Processes

### 2.1 Definition

A **stable process** $X_t$ is a Lévy process whose increments have stable distributions: for any $t$, $X_t$ has a stable law characterized by four parameters $(\alpha, \beta, \gamma, \delta)$:

- $\alpha \in (0,2]$: stability index (tail index); $\alpha = 2$ gives Gaussian, $\alpha < 2$ gives heavy tails.
- $\beta \in [-1,1]$: skewness parameter; $\beta = 0$ symmetric, $\beta < 0$ negative skew (crash risk).
- $\gamma > 0$: scale parameter.
- $\delta \in \mathbb{R}$: location parameter.

The characteristic function is

$$
E[e^{iuX_t}] = \exp\bigl(t\bigl[i\delta u - \gamma^\alpha |u|^\alpha (1 - i\beta\,\operatorname{sgn}(u)\tan(\pi\alpha/2))\bigr]\bigr) \quad (\alpha \ne 1),
$$

with a modified form for $\alpha = 1$.

### 2.2 Properties

- **Heavy tails:** for $\alpha < 2$, the tails decay like $|x|^{-1-\alpha}$ — polynomial, not exponential. This gives infinite variance for $\alpha < 2$ (unless truncated).
- **Self-similarity:** $X_{at} \overset{d}{=} a^{1/\alpha}X_t$ — the process is self-similar with index $1/\alpha$.
- **Infinite activity:** stable processes have infinite jump activity for $\alpha > 0$ — infinitely many small jumps.
- **Infinite variation:** for $\alpha > 1$, paths have infinite variation.

### 2.3 Financial limitations

Stable processes have **infinite variance** for $\alpha < 2$, which is problematic for portfolio theory (mean-variance optimization requires finite variance) and for option pricing (moments may not exist). They are more useful as building blocks (e.g., in tempered stable processes) than as standalone price models.

## 3. Tempered Stable Processes

### 3.1 Definition

**Tempered stable** processes modify stable processes by exponentially damping the large jumps, restoring finite moments while retaining heavy-ish tails. The Lévy measure is

$$
\nu(dx) = \frac{C_+}{x^{1+\alpha}}e^{-\lambda_+ x}\mathbf{1}_{x>0}dx + \frac{C_-}{|x|^{1+\alpha}}e^{-\lambda_-|x|}\mathbf{1}_{x<0}dx,
$$

where $\alpha \in (0,2)$ is the stability index, $\lambda_\pm > 0$ are the tempering parameters (controlling tail decay), and $C_\pm > 0$ control jump asymmetry. For $\lambda_\pm \to 0$, this reduces to a stable process; for $\lambda_\pm > 0$, all moments exist.

### 3.2 Properties

- **Finite moments:** all moments exist because the exponential tempering dominates the polynomial decay.
- **Semi-heavy tails:** tails decay like $x^{-1-\alpha}e^{-\lambda x}$ — heavier than Gaussian but lighter than stable.
- **Flexible:** parameters control tail index ($\alpha$), tail decay ($\lambda_\pm$), and asymmetry ($C_\pm/\lambda_\pm$).

### 3.3 Financial interpretation

Tempered stable processes model returns with fat tails but finite variance — a realistic compromise. They are the foundation of CGMY and related models.

## 4. Variance Gamma (VG)

### 4.1 Definition

The **variance gamma** process (Madan, Carr, Chang 1998) is a Brownian motion subordinated by a gamma process:

$$
X_t = \theta G_t + \sigma W_{G_t},
$$

where $G_t$ is a gamma process with mean rate 1 and variance rate $\nu$, $W$ is standard Brownian motion, $\theta$ is the drift of the subordinated BM, and $\sigma$ is its volatility. The gamma subordinator introduces stochastic time — periods of high activity (many jumps) and low activity.

### 4.2 Characteristic function

$$
E[e^{iuX_t}] = \bigl(1 - iu\theta\nu + \tfrac12\sigma^2\nu u^2\bigr)^{-t/\nu}.
$$

### 4.3 Lévy measure

$$
\nu(dx) = \frac{C}{|x|}e^{-M x}\mathbf{1}_{x>0}dx + \frac{C}{|x|}e^{-G|x|}\mathbf{1}_{x<0}dx,
$$

where $C = 1/\nu$, $M = (\sqrt{\theta^2 + 2\sigma^2/\nu} + \theta)/\sigma^2$, $G = (\sqrt{\theta^2 + 2\sigma^2/\nu} - \theta)/\sigma^2$. VG has **infinite activity** (infinitely many small jumps) but **finite variation** (paths have bounded variation).

### 4.4 Properties

- **Fat tails:** exponential tails, heavier than Gaussian but lighter than stable.
- **Skewness:** controlled by $\theta$ (asymmetric drift).
- **Excess kurtosis:** $\kappa = 3\nu(\theta^4 + 2\theta^2\sigma^2/\nu + 3\sigma^4/\nu^2)/(\sigma^2 + \theta^2\nu)^2$ — always positive.
- **No diffusion component:** pure jump process; all price movement is from jumps.

### 4.5 Financial use

VG was one of the first exponential Lévy models used for equity option pricing (Madan et al. 1998). It fits the smile well but tends to produce smiles that are too flat at short maturities compared to market data.

## 5. Normal Inverse Gaussian (NIG)

### 5.1 Definition

The **NIG** process (Barndorff-Nielsen 1997) is a Brownian motion subordinated by an inverse Gaussian process:

$$
X_t = \theta G_t + \sigma W_{G_t},
$$

where $G_t$ is an inverse Gaussian subordinator with mean $\delta t$ and shape $\lambda t$. The inverse Gaussian subordinator has heavier tails than gamma, producing heavier-tailed returns.

### 5.2 Characteristic function

$$
E[e^{iuX_t}] = \exp\bigl(t\bigl(i\delta u - \lambda\bigl(\sqrt{1 - \frac{2iu\alpha}{\lambda} + \frac{u^2}{\lambda^2}} - 1\bigr)\bigr)\bigr),
$$

where $\alpha = \sqrt{\theta^2 + \sigma^2}$... the standard parameterization uses $(\alpha, \beta, \delta)$.

### 5.3 Lévy measure

$$
\nu(dx) = \frac{C e^{\beta x}}{|x|}K_1(\alpha|x|)dx,
$$

where $K_1$ is the modified Bessel function of the second kind. NIG has **infinite activity** and **infinite variation** (paths are rougher than VG).

### 5.4 Properties

- **Semi-heavy tails:** tails decay like $x^{-3/2}e^{-(\alpha-\beta)x}$ — heavier than VG, lighter than stable.
- **Flexible skewness:** controlled by $\beta$.
- **Better smile fit:** NIG often fits equity smiles better than VG because of its heavier tails.

## 6. CGMY (Carr–Geman–Madan–Yor)

### 6.1 Definition

The **CGMY** process (Carr et al. 2002) is a tempered stable process with Lévy measure

$$
\nu(dx) = C\frac{e^{-M x}}{x^{1+Y}}\mathbf{1}_{x>0}dx + C\frac{e^{-G|x|}}{|x|^{1+Y}}\mathbf{1}_{x<0}dx,

$$

where:

- $C > 0$: overall jump intensity.
- $Y \in (0,2)$: **activity index** — controls the number of small jumps; $Y \to 0$ approaches finite activity, $Y \to 2$ approaches Brownian-like roughness.
- $M, G > 0$: **tail decay** parameters for positive and negative jumps.
- Asymmetry: $M \ne G$ gives skewness.

### 6.2 Characteristic function

$$
\psi(u) = C\Gamma(-Y)\bigl[(M - iu)^Y - M^Y + (G + iu)^Y - G^Y\bigr],
$$

where $\Gamma$ is the Gamma function. The full characteristic function of $X_t$ is $\exp(t\psi(u))$ plus drift and diffusion terms.

### 6.3 Special cases

- $Y = 0$: VG-like (finite activity limit).
- $Y = 1$: related to NIG.
- $Y \to 2$: approaches Brownian motion.
- $M = G$: symmetric jumps.
- $C \to 0$: pure diffusion.

### 6.4 Properties

- **Most flexible:** CGMY nests VG, NIG, and stable as special cases.
- **Activity control:** $Y$ directly controls jump activity — a key advantage over VG/NIG where activity is fixed.
- **Tail control:** $M, G$ control the decay of positive and negative tails separately.
- **Infinite variation for $Y \ge 1$:** paths are rough for high activity.

## 7. Comparison of Lévy Models

| Model | Activity | Variation | Tails | Parameters | Flexibility | Best for |
|---|---|---|---|---|---|---|
| Stable | Infinite | Infinite ($\alpha>1$) | Polynomial | 4 | Low | Theory, building blocks |
| Tempered stable | Infinite | Depends | Semi-heavy | 4+ | Medium | General modeling |
| VG | Infinite | Finite | Exponential | 4 | Medium | Equity options |
| NIG | Infinite | Infinite | Semi-heavy | 4 | Medium | Equity, FX options |
| CGMY | Infinite | Infinite ($Y\ge1$) | Semi-heavy | 5 | High | Equity, FX, general |

**Selection:** CGMY is the most flexible and is the standard choice for exponential Lévy option pricing. VG is simpler and was historically important. NIG offers a middle ground. Stable processes are mainly theoretical.

## 8. Exponential Lévy Asset Pricing

### 8.1 Risk-neutral dynamics

For an asset price $S_t = S_0 e^{X_t}$ where $X_t$ is a Lévy process, the risk-neutral drift is set so that $E^{\mathbb{Q}}[S_t] = S_0 e^{(r-q)t}$. The characteristic exponent $\psi(u) = \log E[e^{iuX_1}]$ determines the drift via the **Lévy–Khintchine** formula.

### 8.2 Option pricing via Fourier

European option prices under exponential Lévy models are computed by Fourier inversion. The Carr–Madan formula gives call prices for a grid of strikes:

$$
C(k) = \frac{e^{-\alpha k}}{\pi}\int_0^\infty e^{-ivk}\psi(v)\,dv,
$$

where $\psi(v)$ involves the characteristic function of $\log S_T$ and $\alpha > 0$ is a damping parameter. The FFT makes this fast for many strikes.

### 8.3 Calibration

Calibration minimizes the squared difference between model and market implied variances (or prices) across strikes and maturities. For CGMY, the 5 parameters $(C, G, M, Y, \sigma)$ plus drift are estimated; typical equity calibrations give $Y \approx 1.0$–$1.5$, $C \approx 0.01$–$0.1$, and asymmetric $G > M$ (more negative jumps than positive).

## 9. Worked Examples

### 9.1 CGMY characteristic function

For $C = 0.05$, $G = 5$, $M = 3$, $Y = 1.2$, $t = 1$, $u = 1$: 

$$
\psi(1) = 0.05\,\Gamma(-1.2)\bigl[(3-i)^1.2 - 3^{1.2} + (5+i)^1.2 - 5^{1.2}\bigr].
$$

This complex-valued exponent determines the characteristic function $E[e^{iuX_1}] = e^{\psi(1)}$. The negative $\Gamma(-1.2)$ (since $\Gamma$ is negative for arguments in $(-2,-1)$) combines with the bracket to give a valid characteristic function.

### 9.2 VG vs NIG tail comparison

VG tails decay like $e^{-G|x|}$ (exponential); NIG tails decay like $x^{-3/2}e^{-(\alpha-\beta)|x|}$ (semi-heavy). For $|x| = 5$ standard deviations, NIG gives higher probability than VG — NIG has fatter tails, which better matches equity return kurtosis.

## 10. Summary

The parametric Lévy families — stable, tempered stable, VG, NIG, CGMY — provide a spectrum of models for asset returns with jumps and fat tails. CGMY is the most flexible and widely used; VG and NIG are important historical and practical models; stable processes are mainly theoretical. All are exponentially Lévy models, tractable via Fourier methods for option pricing. The choice depends on the required flexibility, computational constraints, and the application's sensitivity to tail behavior.

## 11. References

- Barndorff-Nielsen, O. E. (1997). "Normal Inverse Gaussian Distributions and Stochastic Volatility Modeling." *Scandinavian Journal of Statistics* 24(1), 1–13.
- Carr, P., Geman, H., Madan, D. B., & Yor, M. (2002). "The Fine Structure of Asset Returns: An Empirical Investigation." *Journal of Business* 75(2), 305–332.
- Cont, R., & Tankov, P. (2004). *Financial Modelling with Jump Processes*. Chapman & Hall/CRC.
- Madan, D. B., Carr, P., & Chang, E. C. (1998). "The Variance Gamma Process and Option Pricing." *European Finance Review* 2(1), 79–105.
- Rachev, S. T., & Rüschendorf, L. (2005). *Mass Transportation Problems*. Springer.
