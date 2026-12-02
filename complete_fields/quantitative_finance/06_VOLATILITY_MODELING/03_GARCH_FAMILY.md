---
title: "The GARCH Family: ARCH, GARCH, EGARCH, GJR-GARCH, APARCH, IGARCH, FIGARCH"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/06_VOLATILITY_MODELING/03_GARCH_FAMILY.md
document_type: document
last_reviewed: 2026-11-30
---
# The GARCH Family: ARCH, GARCH, EGARCH, GJR-GARCH, APARCH, IGARCH, FIGARCH

## 1. Introduction

The Autoregressive Conditional Heteroskedasticity (ARCH) model of Engle (1982) and the Generalized ARCH (GARCH) model of Bollerslev (1986) are the workhorse discrete-time models of time-varying volatility. They model the *conditional variance* of returns as a function of past returns and past variances, capturing the two most robust stylized facts of financial returns: **volatility clustering** (large returns tend to be followed by large returns) and **leverage effects** (negative returns are associated with subsequent increases in volatility). This chapter develops the full GARCH family — GARCH(p,q), EGARCH, GJR-GARCH, APARCH, IGARCH, FIGARCH, and component GARCH — with estimation, forecasting, and extensions to multivariate settings.

Throughout, $r_t$ denotes the (demeaned) return at time $t$, $\mathcal{F}_{t-1}$ the information set, $h_t = \operatorname{Var}(r_t \mid \mathcal{F}_{t-1})$ the conditional variance, and $z_t = r_t/\sqrt{h_t}$ the standardized innovation.

## 2. ARCH(p): Engle (1982)

### 2.1 Model definition

The ARCH($p$) model specifies

$$
r_t = \sqrt{h_t}\,z_t, \qquad z_t \overset{\text{iid}}{\sim} (0,1),
$$

$$
h_t = \omega + \sum_{i=1}^{p} \alpha_i r_{t-i}^2 .
$$

The conditional variance is a linear function of the $p$ most recent *squared returns*. ARCH(1) reduces to $h_t = \omega + \alpha_1 r_{t-1}^2$.

### 2.2 Stationarity and persistence

For ARCH(1), $E[h_t] = \omega/(1-\alpha_1)$ exists iff $\alpha_1 < 1$, and the process is covariance-stationary under the same condition. For ARCH($p$), stationarity requires the roots of $1 - \sum_{i=1}^p \alpha_i z^i = 0$ to lie outside the unit circle. Unconditional kurtosis exceeds 3 whenever innovations are Gaussian — an important empirical feature, since financial returns exhibit excess kurtosis.

### 2.3 Weaknesses

ARCH requires a large lag order $p$ to capture the slow decay of volatility autocorrelations observed in data (autocorrelations of $r_t^2$ decay like a power law, not geometrically). This motivates the GARCH generalization.

## 3. GARCH(p,q): Bollerslev (1986)

### 3.1 Model definition

The GARCH($p,q$) model augments ARCH with lagged conditional variances:

$$
h_t = \omega + \sum_{i=1}^{q} \alpha_i r_{t-i}^2 + \sum_{j=1}^{p} \beta_j h_{t-j},
\qquad r_t = \sqrt{h_t}\,z_t .
$$

GARCH(1,1) — by far the most used specification — is

$$
h_t = \omega + \alpha_1 r_{t-1}^2 + \beta_1 h_{t-1},
\qquad \omega>0,\ \alpha_1\ge0,\ \beta_1\ge0.
$$

### 3.2 Persistence and stationarity

Define the **persistence** $P = \sum_i \alpha_i + \sum_j \beta_j$. For GARCH(1,1), $E[h_t] = \omega/(1-\alpha_1-\beta_1)$ exists iff $\alpha_1+\beta_1<1$; the process is strictly stationary under weaker conditions (Nelson 1990) that allow $\alpha_1+\beta_1$ slightly above 1 with compensating constraints on $\omega$ and the innovation distribution. In practice, estimated $\alpha_1+\beta_1$ for equity indices is typically $0.97$–$0.995$, implying a half-life of shocks of $\ln(0.5)/\ln(\alpha_1+\beta_1) \approx 14$–$140$ days.

### 3.3 Volatility clustering and autocorrelations

Writing $r_t^2 = h_t z_t^2$, the squared returns follow an ARMA-type structure: their autocorrelations decay geometrically at rate governed by the GARCH parameters, matching the empirical observation that $\operatorname{corr}(r_t^2, r_{t-k}^2) > 0$ for many lags while $\operatorname{corr}(r_t, r_{t-k}) \approx 0$. GARCH(1,1) captures this parsimoniously with three parameters.

### 3.4 Forecasting

The $s$-step-ahead forecast of conditional variance is obtained by iterating expectations. For GARCH(1,1), since $E[r_{t+k}^2 \mid \mathcal{F}_t] = E[h_{t+k} \mid \mathcal{F}_t]$ (as $E[z^2]=1$),

$$
\hat h_{t+s} = \omega + (\alpha_1+\beta_1)\,\hat h_{t+s-1}, \qquad \hat h_{t+1} = \omega + \alpha_1 r_t^2 + \beta_1 h_t .

$$

Iterating,

$$
\hat h_{t+s} = \bar h + (\alpha_1+\beta_1)^{s-1}\bigl(\hat h_{t+1} - \bar h\bigr),
\qquad \bar h = \frac{\omega}{1-\alpha_1-\beta_1},
$$

so forecasts mean-revert geometrically to the unconditional variance $\bar h$ at rate $\alpha_1+\beta_1$. Multi-step forecasts of *volatility* (not variance) require simulation or approximation, since $E[\sqrt{h}] \ne \sqrt{E[h]}$.

### 3.5 Likelihood and estimation

Conditional on initial values $h_1,\dots,h_q$ (typically set to the sample variance or estimated by backcasting), the Gaussian quasi-maximum likelihood (QML) is

$$
\mathcal{L}(\theta) = -\frac12\sum_{t=1}^{T}\Bigl(\log h_t(\theta) + \frac{r_t^2}{h_t(\theta)}\Bigr),
\qquad \theta = (\omega,\alpha_1,\dots,\alpha_q,\beta_1,\dots,\beta_p).
$$

QML is consistent and asymptotically normal under mild conditions even when $z_t$ is non-Gaussian (Bollerslev and Wooldridge 1992), though standard errors require robust (sandwich) estimation. In practice one maximizes with BFGS or SLSQP subject to positivity and stationarity constraints; the likelihood surface can have flat directions when $\alpha+\beta \approx 1$.

### 3.6 Worked example: GARCH(1,1) fit to daily equity returns

Suppose daily returns (in percent) yield estimates $\hat\omega = 0.00003$, $\hat\alpha_1 = 0.08$, $\hat\beta_1 = 0.90$. Then:

- Persistence $= 0.98$; unconditional variance $\bar h = 0.00003/(1-0.98) = 0.0015$, i.e. daily vol $\approx 3.9\%$, annualized $\approx 61.7\%$ — reasonable for a volatile equity.
- Half-life of a volatility shock: $\ln 0.5/\ln 0.98 \approx 34$ days.
- One-day-ahead forecast after a day with $r_t = -5\%$ and $h_t = 0.002$: $\hat h_{t+1} = 0.00003 + 0.08(0.0025) + 0.90(0.002) = 0.00003+0.0002+0.0018 = 0.00203$, a rise from 0.002 — the leverage-like response is symmetric here; asymmetric models (below) capture the direction.

## 4. EGARCH: Nelson (1991)

### 4.1 Motivation

GARCH is symmetric in the sign of returns: a $+5\%$ day and a $-5\%$ day produce the same next-day variance. Empirically, negative returns increase future volatility more than positive returns of equal magnitude (the **leverage effect**, Black 1976). EGARCH models log-variance, which guarantees positivity without parameter constraints and permits asymmetric response.

### 4.2 Model definition

The EGARCH(1,1) model is

$$
\log h_t = \omega + \beta_1 \log h_{t-1}
+ \alpha_1\bigl(|z_{t-1}| - E|z_{t-1}|\bigr)
+ \gamma_1 z_{t-1},
\qquad r_t = \sqrt{h_t}\,z_t .
$$

Here $z_{t-1} = r_{t-1}/\sqrt{h_{t-1}}$ is the standardized innovation. The term $|z_{t-1}| - E|z_{t-1}|$ captures magnitude effects (large absolute surprises raise vol), while $\gamma_1 z_{t-1}$ captures the sign asymmetry: for $\gamma_1 < 0$, negative innovations raise log-variance more than positive ones. Stationarity requires $|\beta_1| < 1$; persistence is measured by $\beta_1$ alone in the log-variance equation, though the full dynamics involve $\alpha_1$.

### 4.3 Properties

- **Positivity:** automatic, since $h_t = \exp(\cdot) > 0$.
- **Asymmetry:** the response to a negative shock exceeds that to a positive shock of the same size by approximately $2|\gamma_1|\,|z|$ in log-variance.
- **No moment constraints on parameters:** unlike GARCH, EGARCH does not require $\alpha_i,\beta_j \ge 0$; only $|\beta_j|<1$ for stationarity. This flexibility aids estimation.
- **Fat tails:** EGARCH can generate heavy tails in returns even with Gaussian $z_t$, through the stochastic volatility mechanism.

### 4.4 Estimation notes

The likelihood uses $\log h_t$ directly; the model is typically estimated by QML with numerical optimization. The unconditional mean of $\log h_t$ is $\omega/(1-\beta_1)$, and multi-step forecasts iterate the AR structure in log-space, with $E|z|$ and $E[z]$ terms entering the expected log-variance recursion:

$$
E_t[\log h_{t+1}] = \omega + \beta_1 \log h_t
+ \alpha_1\bigl(E_t|z_t| - E|z|\bigr) + \gamma_1 E_t[z_t],
$$

which simplifies since $E_t[z_t]=0$ and $E_t|z_t|$ depends on the assumed innovation distribution.

## 5. GJR-GARCH and Threshold GARCH

### 5.1 GJR-GARCH

Glosten, Jagannathan, and Runkle (1993) introduce an asymmetry term:

$$
h_t = \omega + \alpha_1 r_{t-1}^2 + \gamma_1 r_{t-1}^2 \mathbf{1}_{\{r_{t-1}<0\}}
+ \beta_1 h_{t-1}.
$$

Equivalently, negative shocks enter with coefficient $\alpha_1+\gamma_1$ while positive shocks enter with $\alpha_1$. Stationarity requires $\alpha_1 + \gamma_1/2 + \beta_1 < 1$ (using $E[\mathbf{1}_{r<0}] = 1/2$ under symmetry). Persistence is often quoted as $\alpha_1 + \beta_1 + \gamma_1/2$. GJR is popular for equity returns because the leverage effect is explicit and the model nests GARCH when $\gamma_1 = 0$.

### 5.2 Threshold GARCH (T-GARCH) and CEV-GARCH

Threshold GARCH generalizes by allowing different coefficients in different regimes of past returns or past variance. The **Constant Elapsed Time GARCH** or **CEV-GARCH** of Nelson (1991) replaces $r_{t-i}^2$ by $|r_{t-i}|^\delta$:

$$
h_t = \omega + \sum_i \alpha_i |r_{t-i}|^\delta + \sum_j \beta_j h_{t-j},
$$

with $\delta = 1$ giving absolute-value (T-GARCH-like) dynamics. The exponent $\delta$ controls the response to large versus small shocks and improves fit for some series.

## 6. APARCH: Asymmetric Power ARCH

Ding, Granger, and Engle (1993) proposed the Asymmetric Power ARCH model, which nests nearly all earlier specifications:

$$
\sigma_t^\delta = \omega + \sum_{i=1}^{q}\alpha_i\bigl(|r_{t-i}| - \gamma_i r_{t-i}\bigr)^{\delta}
+ \sum_{j=1}^{p}\beta_j \sigma_{t-j}^{\delta},
\qquad r_t = \sigma_t z_t .
$$

Here $\sigma_t = \sqrt{h_t}$ is the conditional standard deviation and $\delta > 0$ is a power parameter. The asymmetry enters through $(|r| - \gamma r)^\delta$: for $\gamma_i > 0$, negative returns (where $|r|-\gamma r = |r|(1+\gamma)$... wait, for $r<0$, $|r| - \gamma r = |r| + \gamma|r| = |r|(1+\gamma)$, larger than for $r>0$ where $|r|-\gamma r = |r|(1-\gamma)$) produce larger variance contributions. Special cases:

- $\delta = 2$, $\gamma_i = 0$: GARCH.
- $\delta = 1$, $\gamma_i = 0$: absolute-value GARCH.
- $\delta = 2$, $\gamma_i \ne 0$: GJR-like asymmetry.
- $\delta = 1$, $\gamma_i \ne 0$: T-GARCH.

APARCH is flexible but has many parameters ($2p+2q+1$ plus $\delta$), which can make estimation unstable; it is most useful as a benchmark for comparing restricted models.

## 7. IGARCH: Integrated GARCH

### 7.1 Definition

When $\sum_i\alpha_i + \sum_j\beta_j = 1$ exactly, the GARCH process is **integrated** (IGARCH, Engle and Bollerslev 1986): conditional variance follows a unit-root process and has no finite unconditional mean. IGARCH(1,1) is

$$
h_t = \omega + \alpha_1 r_{t-1}^2 + (1-\alpha_1) h_{t-1}.
$$

### 7.2 Interpretation and testing

IGARCH implies shocks to variance are *permanent*: a spike in $h_t$ never fully mean-reverts. This is attractive for long-horizon volatility forecasting (volatility is highly persistent) but problematic for unconditional moments. The unit-root hypothesis is tested by estimating GARCH and testing $\alpha+\beta = 1$ via the Lagrange multiplier (LM) test of Engle and Bollerslev or by noting that many estimated $\hat\alpha+\hat\beta$ values cluster just below 1, consistent with either true IGARCH or very high persistence. Practical consequence: if IGARCH is imposed, multi-step forecasts of $h$ are flat at the current level rather than mean-reverting.

### 7.3 FIGARCH: Fractionally Integrated GARCH

Baillie, Bollerslev, and Mikkelsen (1996) introduced FIGARCH to capture **long memory** in volatility — the empirical fact that autocorrelations of squared returns decay hyperbolically ($\rho_k \sim k^{2d-1}$, $0<d<0.5$) rather than geometrically. The FIGARCH(1,$d$,1) model is

$$
(1-\beta L)(1-L)^d h_t = \omega + \bigl(1-(1-\alpha)L\bigr)(1-L)^d \varepsilon_t^2,
$$

or in expanded form for $d \in (0,1)$:

$$
h_t = \omega + \beta h_{t-1} + \bigl[1-(1-\alpha)L\bigr](1-L)^d\bigl(r_{t-1}^2 - h_{t-1}\bigr) + \dots
$$

A more transparent representation: define $\lambda = d - \sum\beta_j$... The key point is that $(1-L)^d = \sum_{k=0}^\infty \pi_k L^k$ with $\pi_k = \pi_{k-1}(k-1-d)/k$ gives hyperbolically decaying weights on lagged squared residuals, producing slowly decaying autocorrelations of $r_t^2$ while keeping $h_t$ stationary for $d<0.5$. FIGARCH nests IGARCH as $d=1$ and GARCH as $d=0$ (approximately). Estimation is by QML with the fractional differencing computed via the recursion for $\pi_k$.

### 7.4 Component GARCH and long memory

Engle and Lee (1999) propose **Component GARCH**, where conditional variance is a sum of a permanent (random-walk-like) component and a transitory component:

$$
h_t = q_t + s_t, \qquad
q_t = \omega_q + \rho q_{t-1} + \phi(r_{t-1}^2 - h_{t-1}),
$$

$$
s_t = \omega_s + \beta s_{t-1} + (1-\beta-\phi)(r_{t-1}^2 - h_{t-1}),
$$

with $\rho \approx 1$ (permanent component) and $\beta < 1$ (transitory). This mimics long memory with only stationary components and is easier to estimate than FIGARCH. It has become a standard specification for equity index volatility.

## 8. Extensions and Variants

### 8.1 GARCH-M and GARCH-in-mean

Adding lagged variance to the mean equation, $r_t = \mu + \lambda h_t + \sqrt{h_t}z_t$, introduces a risk-return trade-off. Typically $\lambda < 0$ for equities (higher vol → lower returns), though estimates are unstable.

### 8.2 GARCH-X and realized-GARCH

**GARCH-X** augments the variance equation with exogenous variables (e.g., interest rates, VIX). **Realized-GARCH** (Hansen, Huang, Shek 2012) incorporates realized measures:

$$
h_t = \omega + \alpha r_{t-1}^2 + \beta h_{t-1} + \gamma RV_{t-1},
$$

using high-frequency realized variance as an additional regressor, dramatically improving short-horizon forecasts.

### 8.3 Markov-switching GARCH

Allowing GARCH parameters to switch between regimes (e.g., calm vs crisis) via a hidden Markov chain captures structural breaks in volatility dynamics. Estimation uses the Hamilton filter; the model is computationally demanding but flexible.

### 8.4 Distributional assumptions

Gaussian $z_t$ is standard for QML, but Student-$t$ innovations (standardized to unit variance) better capture conditional kurtosis:

$$
z_t = \frac{\tau_t}{\sqrt{\nu/(\nu-2)}} \cdot \frac{1}{\sqrt{h_t}}, \qquad \tau_t \sim t_\nu .
$$

The degrees of freedom $\nu$ is estimated jointly; typical values are $\nu \approx 5$–$10$ for daily equity returns.

## 9. Multivariate GARCH (Preview)

Univariate GARCH extends to portfolios via VECH, BEKK, DCC, and GO-GARCH specifications. The **DCC** model of Engle (2002) separates marginal GARCH dynamics from a dynamic correlation matrix:

$$
R_t = \operatorname{diag}(Q_t)^{-1/2} Q_t \operatorname{diag}(Q_t)^{-1/2},
\qquad Q_t = (1-a-b)\bar R + a\,\tilde z_{t-1}\tilde z_{t-1}' + b Q_{t-1},
$$

where $\tilde z_t$ are standardized residuals and $\bar R$ the unconditional correlation. DCC is the industry standard for portfolio risk because it guarantees a valid correlation matrix and is computationally tractable. Full treatment appears in the chapter on multivariate volatility.

## 10. Model Selection and Diagnostics

Standard practice:

1. **Specification tests:** Ljung-Box on squared residuals $\hat z_t^2$ and on $|\hat z_t|$; Engle's ARCH-LM test on residuals.
2. **Information criteria:** AIC/BIC for lag order selection, though they tend to favor parsimonious GARCH(1,1).
3. **Out-of-sample evaluation:** MSE of variance forecasts against realized variance (from high-frequency data), QLIKE loss $QL = h/\widehat{IV} - \log(h/\widehat{IV}) - 1$, or Mincer-Zarnowitz regressions $RV_{t+1} = a + b\,\hat h_{t+1} + \varepsilon$.
4. **Parameter stability:** rolling-window estimates; instability suggests regime switching or structural breaks.

## 11. Worked Examples

### 11.1 EGARCH asymmetry calculation

With $\hat\omega = -0.05$, $\hat\beta_1 = 0.98$, $\hat\alpha_1 = 0.10$, $\hat\gamma_1 = -0.12$ (equity-like), suppose $\log h_t = -4$ (so $h_t \approx 0.018$) and yesterday's standardized innovation was $z_{t-1} = -2$ (a large negative surprise). Then

$$
\log h_{t+1} = -0.05 + 0.98(-4) + 0.10(|{-2}| - E|z|) + (-0.12)(-2).
$$

With $E|z| \approx 0.8$ for Gaussian: $\log h_{t+1} = -0.05 - 3.92 + 0.10(1.2) + 0.24 = -3.65$, so $h_{t+1} \approx 0.026$ — a 44% increase in variance from the negative shock. A symmetric $+2$ shock would give $\log h_{t+1} = -0.05 - 3.92 + 0.12 - 0.24 = -4.09$, $h_{t+1} \approx 0.017$ — a *decrease*. The leverage asymmetry is stark.

### 11.2 FIGARCH vs GARCH forecast decay

GARCH(1,1) forecasts decay geometrically: $\hat h_{t+s} - \bar h \propto (\alpha+\beta)^{s-1}$. FIGARCH forecasts decay hyperbolically: $\hat h_{t+s} - \bar h \propto s^{d-1}$ for large $s$ (with $0<d<0.5$, so decay like $s^{-0.6}$ for $d=0.4$). After 60 days, a GARCH forecast has largely mean-reverted while FIGARCH still retains a substantial fraction of the shock — matching the empirical persistence of volatility.

## 12. Summary

The GARCH family provides a flexible, computationally tractable framework for discrete-time volatility modeling. GARCH(1,1) captures clustering; EGARCH and GJR add asymmetry; APARCH nests them all; IGARCH and FIGARCH address persistence and long memory; component GARCH offers a stationary alternative to fractionally integrated models. The choice among them is guided by diagnostics, out-of-sample forecast performance, and the intended application (risk management favors robust parsimonious models; pricing requires models consistent with option-implied dynamics).

## 13. References

- Baillie, R. T., Bollerslev, T., & Mikkelsen, H. O. (1996). "Fractionally Integrated Generalized Autoregressive Conditional Heteroskedasticity." *Journal of Econometrics* 74(1), 3–30.
- Bollerslev, T. (1986). "Generalized Autoregressive Conditional Heteroskedasticity." *Journal of Econometrics* 31(3), 307–327.
- Bollerslev, T., & Wooldridge, J. M. (1992). "Quasi-Maximum Likelihood Estimation and Inference in Dynamic Models with Time-Varying Covariances." *Econometric Reviews* 11(2), 143–172.
- Ding, Z., Granger, C. W. J., & Engle, R. F. (1993). "A Long Memory Property of Stock Market Returns and a New Model." *Journal of Empirical Finance* 1(1), 83–106.
- Engle, R. F. (1982). "Autoregressive Conditional Heteroskedasticity..." *Econometrica* 50(4), 987–1007.
- Engle, R. F., & Bollerslev, T. (1986). "Modelling the Persistence of Conditional Variances." *Econometric Reviews* 5(1), 1–50.
- Engle, R. F., & Lee, G. J. (1999). "A Long-Run and Short-Run Component Model of Stock Return Volatility." In *Cointegration, Causality, and Forecasting*.
- Engle, R. F. (2002). "Dynamic Conditional Correlation..." *Journal of Business & Economic Statistics* 20(3), 339–350.
- Glosten, L. R., Jagannathan, R., & Runkle, D. E. (1993). "On the Relation between the Expected Value and the Volatility of the Nominal Excess Return on Stocks." *Journal of Finance* 48(5), 1779–1801.
- Hansen, P. R., Huang, Z., & Shek, H. H. (2012). "Realized GARCH: A Joint Model for Returns and Realized Measures of Volatility." *Journal of Applied Econometrics* 27(6), 877–906.
- Nelson, D. B. (1990). "Stationarity and Persistence in the GARCH(1,1) Model." *Econometric Theory* 6(3), 318–334.
- Nelson, D. B. (1991). "Conditional Heteroskedasticity in Asset Returns: A New Approach." *Econometrica* 59(2), 347–370.
