---
title: "Time Series Foundations: Stationarity, Dependence, and Spectral Analysis"
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/10_TIME_SERIES/CH037_TIME_SERIES_FOUNDATIONS.md
document_type: chapter
last_reviewed: 2026-11-29
domain_id: STAT-10-037
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p10-12
keywords: "[time series, stationarity, autocorrelation, white noise, spectral density, ACF, PACF, decomposition, ergodicity, unit root]"
evidence_labels: "[ESTABLISHED]"
---

# Time Series Foundations: Stationarity, Dependence, and Spectral Analysis

## Abstract

This chapter establishes the foundational vocabulary of time series analysis: the indexing of random variables by time, the distinction between trend, seasonality, and cycles, and—most crucially—the formal notions of stationarity that make statistical inference from a single realization possible. We develop weak and strict stationarity, unit roots and differencing, the autocovariance and autocorrelation functions, white noise, partial autocorrelations, the power spectrum, the Wold decomposition, seasonal adjustment, and classical decomposition into trend, seasonal, and irregular components. Worked examples with AR(1), random-walk, and white-noise processes, plus practical diagnostics, illustrate why the dependence structure—not just marginal distributions—drives forecasting. Subsequent chapters build ARMA models (Chapter 038), state-space and multivariate machinery (Chapter 039), and volatility models (Chapter 040) on these foundations.

## Keywords

time series, stationarity, autocorrelation function, partial autocorrelation, white noise, power spectral density, Wold decomposition, ergodicity, trend, seasonality, unit root, differencing

## 1. What Is a Time Series?

A **time series** is a collection of observations ordered in time. Formally, for a discrete-time process indexed by integers $t \in \mathbb{Z}$ (or a subset), we observe $\{Y_t\}$, a sequence of random variables on a common probability space. Time series differ from cross-sectional data in three essential ways:

1. **The index is meaningful.** Order matters: the observation at $t$ is not exchangeable with the observation at $t+1$ in general.
2. **Observations are dependent.** Past values inform future values; dependence is the signal we wish to exploit for prediction and explanation.
3. **We usually have one realization.** We do not get to redraw the future; inference must proceed from a single observed path, plus stationarity assumptions that let us borrow information across time.

The distinction between a **process** $\{Y_t\}$ (the stochastic model) and a **realization** $\{y_t\}$ (the observed numbers) mirrors the population/sample distinction of inferential statistics generally. Time series analysis asks: what process generated this path, and how can its dependence structure be used to predict or explain the future?

Time series arise throughout the corpus's subject matter: prices and returns in econometrics and finance, temperature and precipitation in climate science, vitals in longitudinal health studies, and quality measurements in industrial monitoring. Each application inherits the methods developed here.

## 2. Components of Observed Series

A standard descriptive decomposition writes an observed value as

$$Y_t = T_t + S_t + C_t + I_t,$$

where $T_t$ is the **trend** (long-run level or direction of change), $S_t$ is the **seasonal** component (periodic fluctuation with known or estimated period $m$), $C_t$ is a **cycle** (longer-horizon oscillations around trend, typically economic rather than strictly periodic), and $I_t$ is the **irregular** (residual) component. Multiplicative decompositions use $Y_t = T_t S_t C_t I_t$ when fluctuations scale with the level of the series.

The decomposition is diagnostic rather than uniquely defined—how much of an observed smooth wave is "trend" versus "cycle" depends on modeling choices and bandwidth parameters. What matters statistically is that seasonal components are periodic (the ACF spikes at lags $m, 2m, \dots$) while cycles are not strictly periodic, and that treating a deterministic pattern as random noise—or vice versa—leads to misspecified models and miscalibrated forecasts.

**Structural breaks**—sudden changes in level, variance, or dynamics—violate stationarity and motivate change-point and regime-switching methods (Chapter 040 covers regime-switching models; structural-break testing appears in the time-series diagnostics literature).

## 3. Stationarity

### 3.1 Strict stationarity

$\{Y_t\}$ is **strictly stationary** if for every integer $k$, times $t_1, \dots, t_k$, and shift $h$,

$$(Y_{t_1}, \dots, Y_{t_k}) \stackrel{d}{=} (Y_{t_1+h}, \dots, Y_{t_k+h}).$$

The entire joint distribution is invariant under time shifts. Strict stationarity is clean conceptually but rarely needed; nearly all applied work uses weak stationarity.

### 3.2 Weak (second-order) stationarity

$\{Y_t\}$ is **weakly stationary** (or covariance stationary) if:

- $E[Y_t] = \mu$ for all $t$ (constant mean),
- $\mathrm{Var}(Y_t) = \gamma_0 < \infty$ for all $t$ (constant finite variance),
- $\mathrm{Cov}(Y_t, Y_{t+h}) = \gamma_h$ depends only on the lag $h$, not on $t$.

Weak stationarity concerns only first and second moments; it is sufficient for spectral and ARMA theory and is the working assumption of most classical methods. A strictly stationary process with finite second moments is weakly stationary, but the converse fails: a process can have all second moments time-invariant while its higher-order dependence varies with time. For instance, $Y_t = \varepsilon_t Z$ with $Z$ a random sign shared across time and $\varepsilon_t$ iid noise is weakly stationary but not strictly stationary.

### 3.3 Why stationarity matters

Without stationarity, sample moments like $\bar{y}$ and $s^2$ do not converge to fixed population quantities as the sample grows; forecasting formulas derived under constant $\mu$ and $\gamma_h$ break down; and the notion of "the autocorrelation at lag 1" loses its meaning because it would differ in different time periods. Stationarity licenses the interpretation of a long series as repeated draws from the *same* dependence structure, which is what makes ergodicity (§5) and the law of large numbers possible.

Non-stationary series are handled by **differencing** (replacing $Y_t$ by $\Delta Y_t = Y_t - Y_{t-1}$, or $\nabla^d$ for order $d$), detrending, seasonal adjustment, or explicit trend/state modeling (Chapters 038–040).

### 3.4 Unit roots and differencing

The canonical nonstationary process is the **random walk** (or unit-root process):

$$Y_t = Y_{t-1} + \varepsilon_t, \qquad \varepsilon_t \stackrel{\text{iid}}{\sim} (0, \sigma^2).$$

Here $Y_t = \sum_{s \le t} \varepsilon_s$ (plus initial condition): the variance grows linearly with $t$, so weak stationarity fails. The process can be written $Y_t = \phi Y_{t-1} + \varepsilon_t$ with $\phi = 1$; the "unit root" is $\phi=1$ sitting on the boundary of the stationarity region $|\phi|<1$. For $|\phi|>1$ the process is explosive; for $\phi=1$ it is integrated of order one, denoted $I(1)$; for $|\phi|<1$ it is $I(0)$ (stationary).

Differencing an $I(1)$ series yields $\Delta Y_t = \varepsilon_t$, white noise: one difference achieves stationarity. More generally, an $I(d)$ process requires $d$ differences. ARIMA models (Chapter 038) systematize this by writing $\phi(B)(1-B)^d Y_t = \theta(B)\varepsilon_t$, where $B$ is the backshift operator.

Unit-root testing is a hypothesis-testing problem with nonstandard asymptotics: under $H_0: \phi=1$, the usual $t$-statistic for $\phi$ does not converge to a normal distribution but to the **Dickey–Fuller distribution** (a functional of Brownian motion), because the regressor $Y_{t-1}$ is itself nonstationary. The Dickey–Fuller test and its augmented variant (ADF) are the standard tools; structural-break-aware versions (Zivot–Andrews, Elliott–Rothenberg–Stock) handle level shifts.

Worked example: simulate $Y_t = Y_{t-1} + \varepsilon_t$ for $t=1,\dots,500$ with $\varepsilon_t \sim N(0,1)$. The sample ACF decays very slowly (e.g., $\hat\rho_{50} \approx 0.9$), the differenced series has ACF near zero beyond lag 0, and an ADF test rejects the unit root at conventional levels. Fitting an AR(1) to levels instead yields $\hat\phi \approx 0.99$ with a near-unit root—evidence that differencing, not level modeling, is appropriate.

## 4. Autocovariance and Autocorrelation

For a weakly stationary process define the **autocovariance function**

$$\gamma_h = \mathrm{Cov}(Y_t, Y_{t+h})$$

and the **autocorrelation function (ACF)**

$$\rho_h = \frac{\gamma_h}{\gamma_0}, \qquad \rho_0 = 1.$$

The ACF is dimensionless, bounded in $[-1,1]$, and symmetric ($\rho_{-h}=\rho_h$). Key properties and examples:

- $\rho_h$ is not necessarily nonnegative; negative autocorrelations arise in overdifferenced series and mean-reverting processes.
- For an AR(1) process $Y_t = \phi Y_{t-1} + \varepsilon_t$ with $|\phi|<1$, stationarity requires $|\phi|<1$ and $\rho_h = \phi^h$—geometric decay. Worked example: if $\phi=0.6$, $\rho_1=0.6$, $\rho_2=0.36$, $\rho_3=0.216$; the sample ACF of a generated series of length $n=500$ should track these values, with standard error roughly $1/\sqrt{n} \approx 0.045$ under the white-noise null.
- For MA($q$) processes the ACF cuts off at lag $q$; for AR($p$) it decays (possibly with oscillation); ARMA processes show geometric decay after lag $q-p$. These patterns drive model identification (Chapter 038).
- The sample ACF $\hat\rho_h = \frac{\sum_{t=h+1}^n (y_t-\bar y)(y_{t-h}-\bar y)}{\sum_{t=1}^n (y_t-\bar y)^2}$ is a biased estimator whose bias grows with $h/n$; Bartlett's formula gives approximate standard errors $\pm 1.96/\sqrt{n}$ under the white-noise null.

The **partial autocorrelation function (PACF)**, $\phi_{hh}$, measures the correlation between $Y_t$ and $Y_{t-h}$ after removing the linear effect of the intervening observations $Y_{t-1}, \dots, Y_{t-h+1}$. It is computed efficiently via the Durbin–Levinson recursion or Yule–Walker equations. For AR($p$) processes the PACF cuts off after lag $p$; for MA($q$) it decays; this complementary pattern is the basis of "Box–Jenkins" identification.

## 5. White Noise, Independence, and Ergodicity

A **white noise** process $\{\varepsilon_t\}$ satisfies $E[\varepsilon_t]=0$, $\mathrm{Var}(\varepsilon_t)=\sigma^2$, and $\gamma_h=0$ for $h\neq0$. Two variants matter:

- **Weak white noise**: only second moments are uncorrelated. Products $\varepsilon_t^2$ may be dependent (ARCH effects, Chapter 040); the process need not be Gaussian.
- **Strong white noise (iid noise)**: the $\varepsilon_t$ are independent and identically distributed; equivalently, all joint moments of arbitrary order factorize and are time-invariant. Gaussian weak white noise is automatically strong white noise.

The distinction is operational: ARMA theory needs only weak white noise innovations, but likelihood-based inference, bootstrap procedures, and spectral tests often assume the iid version. Many "white noise" diagnostics (Ljung–Box test) check only lack of autocorrelation and cannot detect nonlinear dependence—an important caveat when validating residuals.

**Ergodicity** is the property that time averages converge to ensemble averages:

$$\frac{1}{n}\sum_{t=1}^n Y_t \xrightarrow{p} \mu, \qquad \frac{1}{n}\sum_{t=1}^n (Y_t-\mu)(Y_{t-h}-\mu) \xrightarrow{p} \gamma_h.$$

Weak stationarity plus a summability condition on the ACF (e.g., $\sum_h |\gamma_h| < \infty$, or $\sum_h |\rho_h| < \infty$) suffices for mean and covariance ergodicity. Ergodicity is what makes one realization informative: without it, different paths of the same process could have different long-run means, and observing a single path could never identify $\mu$. Random walks and other unit-root processes are *not* ergodic in levels—variance grows without bound—so estimation in levels is meaningless; this is precisely why differencing precedes ARMA analysis.

## 6. Spectral Analysis

Stationarity links dependence in time to dependence in frequency. The **power spectral density** of a weakly stationary process is the Fourier transform of the autocovariance function:

$$f(\omega) = \frac{1}{2\pi} \sum_{h=-\infty}^{\infty} \gamma_h e^{-i h \omega}, \qquad -\pi \le \omega \le \pi,$$

with inverse $\gamma_h = \int_{-\pi}^{\pi} f(\omega) e^{i h \omega} d\omega$. Properties:

- $f(\omega) \ge 0$ and $\int_{-\pi}^{\pi} f(\omega)\,d\omega = \gamma_0 = \mathrm{Var}(Y_t)$: total variance is total power across frequencies.
- $f(\omega) = \sigma^2/(2\pi)$ constant for white noise—no frequency is privileged.
- A spectral peak at frequency $\omega_0$ corresponds to a periodic component with period $2\pi/\omega_0$; this is the frequency-domain view of seasonality.
- For an AR(1) with $\phi>0$, power concentrates at low frequencies ($\omega \approx 0$); $\phi<0$ concentrates near $\omega=\pi$ (high-frequency alternation).

The empirical counterpart is the **periodogram**, $I(\omega_j) = \frac{1}{2\pi n}\left|\sum_{t=1}^n y_t e^{-i\omega_j t}\right|^2$ at Fourier frequencies $\omega_j = 2\pi j/n$. Under weak conditions $E[I(\omega_j)] \approx f(\omega_j)$, but the periodogram is inconsistent (its variance does not vanish) and requires smoothing—moving-average, Daniell, or multitaper estimators—to be usable.

The spectral view yields the **Wold decomposition**: any purely nondeterministic weakly stationary process with $\sum_h |\gamma_h| < \infty$ can be written as an infinite moving average of white noise:

$$Y_t = \mu + \sum_{j=0}^{\infty} \psi_j \varepsilon_{t-j}, \qquad \sum_j \psi_j^2 < \infty, \quad \psi_0 = 1.$$

This representation underlies the theoretical justification for ARMA models (Chapter 038): invertible ARMA processes are exactly those whose Wold representation converges. Deterministic components (trigonometric terms, polynomial trends) must be modeled separately and removed before applying Wold-type arguments.

## 7. Seasonal Adjustment and Decomposition Methods

Seasonality is dependence at a fixed lag $m$ and violates weak stationarity unless modeled. Classical approaches include:

- **Classical decomposition**: estimate trend by centered moving averages of length $m$, average detrended values by season to get seasonal indices, subtract (additive) or divide (multiplicative).
- **STL (Seasonal-Trend decomposition using Loess)**: robust local regression that separates trend and seasonal components and handles changing seasonality; the default in modern software.
- **X-13ARIMA-SEATS and TRAMO/SEATS**: official-statistics seasonal adjustment programs used by statistical agencies, combining ARIMA modeling with signal-extraction filters.
- **Regression with seasonal dummies or Fourier terms**: $Y_t = \beta_0 + \sum_{j=1}^{m-1} \beta_j D_{jt} + \varepsilon_t$, or a truncated Fourier series $\sum_k [a_k \cos(2\pi k t/m) + b_k \sin(2\pi k t/m)]$ for long or evolving seasons.
- **Seasonal differencing**: $(1-B^m)Y_t$ removes a fixed seasonal pattern, used in SARIMA models (Chapter 039).

A caution: seasonal adjustment can distort dynamics (the "pretesting" problem of filter selection) and can remove real signal. For forecasting, modeling seasonality explicitly (dummy/Fourier terms, seasonal ARIMA, or exponential smoothing with seasonal states) is often preferable to pre-adjusting the data.

## 8. Deterministic versus Stochastic Trends and Long Memory

A **deterministic trend** is a fixed function of time, e.g., $Y_t = \beta_0 + \beta_1 t + \varepsilon_t$; once estimated, deviations are stationary and forecasts inherit a straight-line extrapolation. A **stochastic trend** is a unit-root or near-unit-root component whose future path cannot be pinned down; the random walk is the canonical example. The distinction matters enormously for forecasting: deterministic-trend models produce narrow, confident long-run forecasts, while stochastic-trend models produce wide, honest ones. Tests such as the KPSS test (stationarity as null) and unit-root tests together help discriminate, though low power against near-unit-root alternatives ($\phi = 0.98$) is a well-known limitation.

At the other extreme, **long-memory** processes have autocorrelations that decay hyperbolically rather than geometrically, $\rho_h \sim c h^{2d-1}$ with $d \in (0, 0.5)$, so $\sum_h |\rho_h| = \infty$ and standard CLTs fail. Fractionally integrated ARIMA (ARFIMA) models formalize this; they are treated among the advanced models of Chapter 040. Long memory is common in hydrology, network traffic, and volatility, and it invalidates the Bartlett $1/\sqrt{n}$ intuition for sample ACFs.

Two further dependence structures deserve mention. **Seasonal dependence** is dependence at a fixed lag $m$, handled by seasonal differencing $(1-B^m)$ or seasonal AR/MA terms in Chapter 039. **Cross-dependence**—dependence between different series—is the subject of multivariate models (Chapter 039): two series may each be stationary while jointly exhibiting lead–lag structure that a univariate analysis misses entirely.

## 9. A Worked Example: Distinguishing Dependence Structures

Consider three simulated series of length $n=300$:

1. **White noise**: $Y_t = \varepsilon_t$, $\varepsilon_t \stackrel{\text{iid}}{\sim} N(0,1)$. Sample ACF values beyond lag 0 should lie within about $\pm 2/\sqrt{n} \approx \pm 0.115$ (Bartlett bands). Ljung–Box statistic should be consistent with white noise.
2. **AR(1), $\phi=0.7$**: $\rho_h = 0.7^h$; ACF decays smoothly, PACF cuts off after lag 1. The sample ACF of a long series closely tracks the theoretical values.
3. **Seasonal**: $Y_t = 10 + 3\sin(2\pi t/12) + \varepsilon_t$ (period 12). ACF shows large spikes at lags 12, 24, 36, … and near-zero elsewhere; no finite ARMA model captures this without seasonal terms, though a seasonal ARIMA or a Fourier regression does.

Diagnostic workflow: (i) plot the series and check for level shifts; (ii) test stationarity (unit-root tests, KPSS test which has stationarity as null); (iii) examine sample ACF/PACF with confidence bands; (iv) inspect the periodogram or smoothed spectrum for peaks; (v) difference if needed and re-examine. Chapter 040 returns to forecast evaluation and interval calibration.

## 10. Practical Pitfalls

- **Spurious regression / spurious correlation**: two independent nonstationary series (e.g., two random walks) can exhibit sample correlations near 1 and apparently significant relationships; this motivates stationarity tests and the cointegration framework of Chapter 039.
- **Overdifferencing**: differencing an already stationary series induces negative autocorrelation at lag 1 ($\rho_1 \approx -0.5$ for an overdifferenced white noise); the ACF is again the diagnostic.
- **Heteroskedasticity vs. dependence**: ARCH-type dependence lives in $\varepsilon_t^2$, invisible to the ACF of $Y_t$; Chapter 040 covers models for it. Similarly, nonlinear dependence (e.g., threshold effects) may be invisible to second moments.
- **Missing and irregular observation times**: the foundations assume equally spaced observations; irregular sampling requires continuous-time state-space methods (Chapter 039).
- **Confusing correlation with causation**: autocorrelation is a property of a single series; explaining *why* $Y_t$ depends on $Y_{t-1}$ (persistence, feedback, omitted variables) is a modeling question, not a statistical one.

## 11. Conclusion / Synthesis

Time series analysis begins by characterizing the dependence structure of a single realization: trend and seasonality are deterministic or low-frequency components; stationarity (weak or strict) enables ergodicity and makes sample autocovariances meaningful; unit roots and differencing formalize nonstationarity; the ACF/PACF and spectral density are dual descriptions of linear dependence; white noise is the innovation process on which ARMA theory is built. The next chapters construct forecasting machinery—classical ARIMA models (Chapter 038), state-space models, exponential smoothing, and vector autoregressions (Chapter 039), and volatility and regime-switching models (Chapter 040)—on these foundations.

## Cross-References

- Chapter 038 (Classical Univariate Models: AR, MA, ARMA, and ARIMA; STAT-10-038)
- Chapter 039 (State-Space Models, Exponential Smoothing, and Multivariate Time Series; STAT-10-039)
- Chapter 040 (Volatility Models and Advanced Forecasting; STAT-10-040)
- Part III Randomness Properties: convergence and central limit theorems (ergodicity background)
- Part V Descriptive/Data: measurement issues affecting time-indexed observations

## References / Further Reading

- Box, G. E. P., Jenkins, G. M., & Reinsel, G. C. (2015). *Time Series Analysis: Forecasting and Control* (5th ed.). Wiley.
- Brockwell, P. J., & Davis, R. A. (1991). *Time Series: Theory and Methods* (2nd ed.). Springer.
- Hamilton, J. D. (1994). *Time Series Analysis*. Princeton University Press.
- Shumway, R. H., & Stoffer, D. S. (2017). *Time Series Analysis and Its Applications* (4th ed.). Springer.
- Hyndman, R. J., & Athanasopoulos, G. (2021). *Forecasting: Principles and Practice* (3rd ed.). OTexts.
- Priestley, M. B. (1981). *Spectral Analysis and Time Series*. Academic Press.
- Dickey, D. A., & Fuller, W. A. (1979). Distribution of the estimators for autoregressive time series with a unit root. *Journal of the American Statistical Association*, 74(366a), 427–431.
- Cleveland, R. B., Cleveland, W. S., McRae, J. E., & Terpenning, I. (1990). STL: A seasonal-trend decomposition procedure based on loess. *Journal of Official Statistics*, 6(1), 3–73.
