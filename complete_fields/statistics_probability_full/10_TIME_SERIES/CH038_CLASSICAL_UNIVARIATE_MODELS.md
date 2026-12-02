---
title: "Classical Univariate Models: AR, MA, ARMA, ARIMA, and Exponential Smoothing"
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/10_TIME_SERIES/CH038_CLASSICAL_UNIVARIATE_MODELS.md
document_type: chapter
last_reviewed: 2026-11-29
domain_id: STAT-10-038
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p10-12
keywords: "[AR model, MA model, ARMA, ARIMA, Box-Jenkins, forecasting, differencing, SARIMA, model identification, conditional sum of squares, maximum likelihood]"
evidence_labels: "[ESTABLISHED]"
---

# Classical Univariate Models: AR, MA, ARMA, ARIMA, and Exponential Smoothing

## Abstract

This chapter develops the classical Box–Jenkins toolkit for modeling and forecasting univariate time series. After reviewing the innovations representation of stationary processes (Chapter 037), we define autoregressive (AR), moving-average (MA), and mixed ARMA models, their autocovariance generating functions, stationarity and invertibility conditions, and the three estimation methods (Yule–Walker, conditional least squares, exact maximum likelihood). We then introduce differencing and the full ARIMA$(p,d,q)$ model, seasonal extensions (SARIMA, multiplicative seasonal ARIMA), extensions with explanatory variables (ARIMAX), model identification via ACF/PACF, information criteria, and the forecast function with its error-accumulation structure. A complete worked example—a simulated ARMA(1,1) series taken through identification, estimation, diagnostics, and multi-step forecasting—illustrates the workflow. Exponential smoothing is treated as the complementary forecast-driven family, with a bridge to state-space models in Chapter 039.

## Keywords

AR model, MA model, ARMA, ARIMA, Box–Jenkins methodology, stationarity, invertibility, forecasting, differencing, SARIMA, exponential smoothing

## 1. From Stationarity to Parametric Models

Chapter 037 established that a purely nondeterministic weakly stationary process admits a Wold (infinite MA) representation $Y_t = \mu + \sum_{j=0}^\infty \psi_j \varepsilon_{t-j}$. ARMA models are finite-dimensional approximations to this representation that are parsimonious enough to estimate. The fundamental building blocks are two finite-order filters applied to white noise.

Let $\varepsilon_t$ denote the innovation (white noise) process with $E[\varepsilon_t]=0$, $\mathrm{Var}(\varepsilon_t)=\sigma^2$, and no serial correlation. Throughout, $B$ denotes the **backshift operator**, $B Y_t = Y_{t-1}$, and $B^k Y_t = Y_{t-k}$.

## 2. Autoregressive Models AR($p$)

An autoregressive model of order $p$ expresses the current value as a linear combination of its own past values plus noise:

$$Y_t = \phi_1 Y_{t-1} + \phi_2 Y_{t-2} + \dots + \phi_p Y_{t-p} + \varepsilon_t,$$

or in operator form $\phi(B) Y_t = \varepsilon_t$ with $\phi(B) = 1 - \phi_1 B - \dots - \phi_p B^p$.

### 2.1 Stationarity condition

The AR($p$) process is weakly stationary iff all roots of the characteristic polynomial $\phi(z) = 1 - \phi_1 z - \dots - \phi_p z^p$ lie **outside** the unit circle (equivalently, roots of $\phi(B)=0$ in $B$ have modulus $>1$). For AR(1), this reduces to $|\phi_1|<1$. Near the boundary $\phi_1 \to 1$ the process approaches a unit root and variance explodes: $\gamma_0 = \sigma^2/(1-\phi_1^2) \to \infty$ for AR(1).

### 2.2 Autocovariance structure

For AR($p$), the autocovariances satisfy the **Yule–Walker equations**:

$$\gamma_h = \phi_1 \gamma_{h-1} + \dots + \phi_p \gamma_{h-p}, \qquad h \ge 1,$$

with $\gamma_0$ determined by the normalization. For AR(1): $\gamma_h = \phi_1^h \gamma_0$ and $\gamma_0 = \sigma^2/(1-\phi_1^2)$. The ACF therefore decays geometrically; the PACF cuts off after lag $p$.

### 2.3 Worked example: AR(2)

Consider $Y_t = 0.6 Y_{t-1} - 0.2 Y_{t-2} + \varepsilon_t$. The characteristic equation $1 - 0.6z + 0.2z^2 = 0$ has roots $z \approx 1.5 \pm 1.94i$ with modulus $\approx 2.46 > 1$: stationary. The ACF satisfies $\rho_h = 0.6\rho_{h-1} - 0.2\rho_{h-2}$, giving $\rho_1 \approx 0.43$, $\rho_2 \approx 0.06$, $\rho_3 \approx -0.10$, then damped oscillation—an ACF that crosses zero is a signature of complex roots (quasi-periodic behavior).

## 3. Moving-Average Models MA($q$)

A moving-average model of order $q$ expresses the current value as a weighted sum of current and past innovations:

$$Y_t = \varepsilon_t + \theta_1 \varepsilon_{t-1} + \dots + \theta_q \varepsilon_{t-q} = \theta(B)\varepsilon_t,$$

with $\theta(B) = 1 + \theta_1 B + \dots + \theta_q B^q$. MA($q$) processes are always stationary (they are finite filters of white noise) but their autocovariance structure is simple:

$$\gamma_h = \sigma^2 \sum_{j=0}^{q-h} \theta_j \theta_{j+h}, \quad 0 \le h \le q; \qquad \gamma_h = 0 \text{ for } h > q,$$

so the ACF **cuts off** after lag $q$ while the PACF decays—complementary to AR behavior. MA models capture short-memory dependence parsimoniously and arise naturally as approximations to measurement-error or aggregation effects.

### 3.1 Invertibility

An MA($q$) is **invertible** if it can be written as an AR($\infty$) in past $Y$'s: equivalently, all roots of $\theta(z)=0$ lie outside the unit circle. Invertibility ensures that the innovations $\varepsilon_t$ can be recovered recursively from the observed series: $\varepsilon_t = Y_t - \theta_1 \varepsilon_{t-1} - \dots$. Without invertibility, different parameter values produce identical autocovariance functions—an identifiability failure. For MA(1), invertibility is $|\theta_1|<1$.

A subtle point: an MA(1) with $\theta_1 = 2$ has the same ACF as one with $\theta_1 = 1/2$ (the "invertible" representative), because $(1+2B)\varepsilon_t$ can be rewritten by redefining the innovation variance. Estimation therefore constrains $|\theta_j|$ appropriately.

## 4. ARMA($p,q$) and ARIMA($p,d,q$)

Combining the two filters gives the ARMA($p,q$) model:

$$\phi(B) Y_t = \theta(B) \varepsilon_t, \quad \phi(B)Y_t = Y_t - \phi_1 Y_{t-1} - \dots - \phi_p Y_{t-p}.$$

Stationarity depends only on the AR polynomial $\phi(B)$; invertibility only on $\theta(B)$. The autocovariance function is determined by the rational spectrum

$$f(\omega) = \frac{\sigma^2}{2\pi} \frac{|\theta(e^{-i\omega})|^2}{|\phi(e^{-i\omega})|^2},$$

which connects the parametric model to the nonparametric spectral view of Chapter 037: AR poles create spectral peaks, MA zeros create spectral dips.

### 4.1 Integration: ARIMA

When the observed series is nonstationary but becomes stationary after $d$ differences, we model

$$\phi(B)(1-B)^d Y_t = \theta(B)\varepsilon_t.$$

The $(1-B)^d$ operator "integrates" the stationary ARMA core, so forecasts of $Y_t$ are built from forecasts of the differenced series and then cumulated—this is why ARIMA forecasts of integrated series have error variance that grows with the forecast horizon (the $\psi$-weight accumulation of §7).

For seasonal data with period $m$, the multiplicative seasonal ARIMA (SARIMA) writes

$$\Phi(B^m)\phi(B)(1-B)^d(1-B^m)^D Y_t = \Theta(B^m)\theta(B)\varepsilon_t,$$

compactly denoted ARIMA$(p,d,q)(P,D,Q)_m$. The $(1-B^m)^D$ operator differences at the seasonal lag; $\Phi$ and $\Theta$ are seasonal AR and MA polynomials in $B^m$. This notation is the workhorse of applied forecasting (e.g., ARIMA$(0,1,1)(0,1,1)_{12}$ for monthly airline passengers, the famous Box–Jenkins example).

### 4.2 ARIMAX: regression with ARIMA errors

ARIMAX extends ARIMA with exogenous regressors:

$$\phi(B)(1-B)^d Y_t = \beta' x_t + \theta(B)\varepsilon_t,$$

where $x_t$ is a vector of observed predictors (possibly including intervention/dummy variables for level shifts). The regression coefficients $\beta$ are estimated jointly with the ARMA parameters; interpretation follows regression logic (Part VIII) while the error structure follows ARIMA logic. Dynamic regression, transfer functions, and regression with ARIMA errors are treated in Chapter 039.

## 5. Estimation

Three estimation strategies dominate:

1. **Yule–Walker / method of moments**: solve sample-moment equations. For AR($p$), regress $y_t$ on $y_{t-1},\dots,y_{t-p}$ using biased sample autocovariances; consistent and fast but inefficient for MA components and poor in small samples.
2. **Conditional least squares (CSS) / conditional sum of squares**: minimize $\sum_t \hat\varepsilon_t^2$ where residuals are computed recursively starting with presample values set to zero or backcast. Consistent, robust to non-Gaussianity, and the default for long series; loses a little efficiency by conditioning on initial values.
3. **Exact maximum likelihood**: for Gaussian innovations, the exact likelihood uses the full covariance matrix of the stationary process (via Kalman-filter innovations or direct covariance evaluation), treating initial values properly. Most efficient under Gaussianity; state-space computation (Chapter 039) makes it feasible for long series. For non-Gaussian data, likelihood can still be used with a chosen innovation distribution (e.g., Student-$t$ innovations for heavy tails).

Model orders $(p,d,q)$ are typically chosen by ACF/PACF inspection followed by information criteria: **AIC** $= -2\log L + 2k$, **BIC** $= -2\log L + k\log n$, where $k$ counts parameters. BIC penalizes complexity more heavily and is consistent for order selection as $n\to\infty$; AIC is asymptotically efficient for prediction. In practice, compare a small set of candidate models (e.g., $p,q \le 3$) and validate on a holdout period.

## 6. Forecasting

Given estimated parameters, ARMA forecasts are computed by iterating the model forward, replacing future innovations by zero (their conditional mean). For ARMA$(p,q)$ the $h$-step forecast $\hat Y_{t+h|t}$ satisfies the recursion

$$\hat Y_{t+h|t} = \sum_{j=1}^{p} \phi_j \hat Y_{t+h-j|t} - \sum_{j=h}^{q} \theta_j \hat\varepsilon_{t+h-j}$$

(for $h\le q$ the known recent residuals enter). Two structural facts follow:

- **AR forecasts decay toward the mean**; MA forecasts revert to zero once $h>q$; ARMA inherits the AR decay.
- **Forecast error variance grows with $h$**: $\mathrm{Var}(Y_{t+h}-\hat Y_{t+h|t}) = \sigma^2 \sum_{j=0}^{h-1} \psi_j^2$ where $\psi_j$ are the Wold weights from Chapter 037. For ARIMA with $d\ge1$ the $\psi_j$ do not decay, so forecast intervals widen without bound—an honest reflection of accumulated uncertainty in integrated series.

For ARIMA$(0,1,1)$ (equivalent to exponential smoothing, §8), $\hat Y_{t+h|t} = \hat Y_{t+1|t}$ for all $h\ge1$: a flat forecast, the random-walk-with-drift-like behavior familiar from naive forecasting.

### 6.1 Prediction intervals

Under Gaussian innovations, $Y_{t+h} - \hat Y_{t+h|t} \sim N(0, \sigma^2 \sum_{j<h}\psi_j^2)$, giving symmetric intervals $\hat Y_{t+h|t} \pm z_{\alpha/2}\, \hat\sigma \sqrt{\sum_{j<h}\hat\psi_j^2}$. These assume correct specification; in practice use bootstrap or simulation-based intervals (Chapter 040) and check empirical coverage on holdout data.

## 7. Worked Example: An ARMA(1,1) End to End

Simulate $Y_t = 0.6 Y_{t-1} + \varepsilon_t + 0.3\varepsilon_{t-1}$ for $t=1,\dots,400$ with $\varepsilon_t \sim N(0,1)$.

- **ACF/PACF**: theoretical autocovariances give $\rho_1 = (\phi_1+\theta_1)(1-\phi_1\theta_1)/(1+2\phi_1\theta_1+\theta_1^2) \approx 0.67$, then geometric decay at rate $\phi_1=0.6$; PACF decays similarly. Sample plots show the same pattern.
- **Identification**: ACF and PACF both decay after lag 1 with no sharp cutoff → low-order ARMA.
- **Estimation**: CSS or exact ML yields $\hat\phi_1 \approx 0.58$, $\hat\theta_1 \approx 0.28$, $\hat\sigma^2 \approx 0.95$—close to truth.
- **Diagnostics**: residuals show no autocorrelation (Ljung–Box $p > 0.1$), approximately normal.
- **Forecasting**: $\hat Y_{T+1|T} = \hat\phi_1 Y_T + \hat\theta_1 \hat\varepsilon_T$; multi-step forecasts converge geometrically to the mean $0$ at rate $0.6$. The 10-step forecast interval is substantially wider than the 1-step interval, per the $\psi$-weight accumulation.

The same workflow applies to real data after stationarity is achieved (differencing if needed, seasonal extension if period $m$ exists).

## 8. Exponential Smoothing as a Complementary Family

Exponential smoothing generates forecasts as weighted averages of past observations with exponentially decaying weights. The three canonical forms:

- **Simple exponential smoothing (SES)**: $\hat Y_{t+1|t} = \alpha Y_t + (1-\alpha)\hat Y_{t|t-1}$, level only; equivalent to ARIMA(0,1,1) with $\theta_1 = \alpha-1$.
- **Holt's linear trend**: adds a slope state $b_t = \beta(Y_t - \ell_{t-1}) + (1-\beta)b_{t-1}$; corresponds to ARIMA(0,1,2) (local linear trend).
- **Holt–Winters**: adds a seasonal state; handles additive or multiplicative seasonality.

Smoothing is forecast-motivated rather than model-motivated: parameters minimize one-step-ahead forecast error (equivalently, maximize likelihood under a state-space formulation). Its advantage is robustness and simplicity; its limitation is opacity about the underlying stochastic process. Chapter 039 shows that all exponential smoothing methods are special cases of linear Gaussian state-space models, which unifies the two families and enables likelihood-based estimation, missing-data handling, and prediction intervals.

## 9. Practical Pitfalls

- **Overdifferencing** induces $\rho_1 \approx -0.5$ and an MA(1) with $\theta_1\approx-1$; check the differenced series' ACF before choosing $d$.
- **Under-differencing** leaves nonstationary residuals that produce spurious forecasts.
- **Identifiability near boundaries**: AR roots near 1 or MA roots near the unit circle produce near-cancellation between $\phi$ and $\theta$ polynomials ("common factor" problem); ACF/PACF patterns become ambiguous and estimates unstable.
- **AIC/BIC on the same data** can select different orders; always validate on a holdout or via rolling-origin evaluation.
- **Gaussian intervals undercover** when innovations are heavy-tailed; use robust or simulation intervals for financial and environmental data.
- **Interventions ignored**: level shifts and outliers distort parameter estimates; intervention variables in ARIMAX or state-space models handle them.

## 10. Seasonal Modeling in Practice

Consider monthly retail sales: the series shows period-12 seasonality, a slow upward trend, and irregular promotions. The diagnostic sequence is:

1. **Test for unit roots in levels and seasonal differences.** If $(1-B)^d(1-B^{12})^D Y_t$ is stationary with small $d,D$, proceed with SARIMA.
2. **Inspect ACF/PACF of the differenced series.** Spikes at lags 12, 24, 36 indicate seasonal ARMA structure; slow decay at low lags indicates nonseasonal integration.
3. **Select a parsimonious candidate set.** The classic airline model ARIMA$(0,1,1)(0,1,1)_{12}$ has only two MA parameters and is remarkably robust: $\nabla\nabla_{12} Y_t = (1+\theta B)(1+\Theta B^{12})\varepsilon_t$. It captures the two dominant facts—short-run noise smoothing and seasonal noise smoothing—without estimating 24 separate monthly effects.
4. **Compare against a regression alternative.** $Y_t = \beta_0 + \beta_1 t + \sum_{j=1}^{11}\gamma_j D_{jt} + u_t$ with ARIMA errors (ARIMAX) is preferable when seasonality is stable and interpretable month effects are wanted; SARIMA is preferable when seasonality evolves.
5. **Validate.** Rolling-origin backtests over several years, checking both point accuracy (RMSE, MAE) and interval coverage; the model with the best one-step performance is not always best at longer horizons.

The multiplicative seasonal structure matters: when the seasonal swing grows with the level (typical for sales), multiplicative decomposition or log-transformation precedes modeling, since additive seasonal ARIMA assumes constant seasonal amplitude.

## 11. Model Selection and Redundancy

Two formal issues deserve emphasis. First, **parameter redundancy**: an ARMA$(p,q)$ where $\phi(B)$ and $\theta(B)$ share a common factor is observationally equivalent to a lower-order model; software may converge to boundary or unidentified estimates. Second, **order-selection uncertainty**: AIC/BIC pick a single model, but the top few candidates often have nearly equal criteria; averaging forecasts across them (Chapter 040) typically beats committing to one. Third, **sample size requirements**: ARMA parameter standard errors shrink like $1/\sqrt{n}$, but high-order models need hundreds of observations per parameter; rule-of-thumb minimums are $n \gtrsim 50$ for ARMA$(1,1)$ and much more for seasonal models with long periods.

Finally, note the difference between **in-sample fit** and **forecast skill**: a model can minimize residual variance yet forecast poorly if it overfits noise or misses structural breaks. The Box–Jenkins tradition insists on residual diagnostics (no remaining autocorrelation, homoskedastic innovations, approximate normality or at least symmetric tails) as a precondition for trusting forecasts.

## 12. Extensions and Refinements of the Classical Framework

The ARIMA framework is a workhorse, not a ceiling. Several important extensions preserve its logic while relaxing assumptions:

- **Fractional integration (ARFIMA).** Replacing the integer differencing operator $(1-B)^d$ with the fractional operator $(1-B)^d$, $0<d<1$, yields stationary-but-long-memory models when $d<0.5$ or stationary-with-hyperbolic-decay when applied to already-stationary series. ARFIMA captures slowly decaying autocorrelations that integer ARIMA approximates only with high-order AR terms. Estimation is more delicate (the differencing parameter must be estimated jointly with ARMA parameters), but the model nests ARIMA as $d \in \{0,1\}$.
- **ARMA with heavy-tailed or GARCH errors.** The classical likelihood assumes Gaussian innovations. Student-$t$ innovations handle heavy tails; GARCH errors (Chapter 040) handle volatility clustering—both are implemented in `rugarch` and `arch`, and both change inference: standard errors widen, and prediction intervals become heteroskedastic.
- **Threshold and nonlinear ARMA.** TAR/SETAR models allow coefficients to change with the level of a lagged variable; they capture asymmetric mean reversion (e.g., interest rates adjust faster upward than downward). Estimation is complicated by the threshold parameter, which is unidentified under the null of linearity (Davies' problem), requiring bootstrap or sup-LR inference.
- **Intervention and outlier models.** Level shifts, temporary changes, and additive outliers can be modeled with intervention variables (in ARIMAX) or via the state-space framework's ability to handle missing/irregular data. Ignoring interventions biases ARMA parameter estimates toward spurious persistence.
- **Subset and periodic ARMA.** For series with long seasonal periods (e.g., weekly data with period 52), full SARIMA is infeasible; subset seasonal models and periodic coefficient models restrict the seasonal polynomials to a few lags.

These extensions share the Box–Jenkins DNA—parsimony, stationarity conditions, residual diagnostics—but each relaxes a specific assumption. The choice among them is driven by the data's features (heavy tails, volatility clustering, asymmetry, structural breaks) rather than by algorithmic preference.

## 13. A Second Worked Example: The Airline Passengers Series

The monthly international airline passengers series (Box & Jenkins' canonical example) illustrates the full seasonal workflow. The series shows a strong upward trend and multiplicative seasonality (summer peaks grow with the level). Steps:

1. **Stabilize variance:** take logs to convert multiplicative seasonality to additive.
2. **Remove trend:** first differences $\nabla \log Y_t$ remove the trend; seasonal differences $\nabla_{12} \log Y_t$ remove seasonality. The twice-differenced series $\nabla \nabla_{12} \log Y_t$ is approximately stationary.
3. **Identify orders:** the ACF of the differenced series shows a spike at lag 1 and lag 12 with slow decay—suggesting MA structure at both nonseasonal and seasonal lags. The PACF cuts off similarly. The classic identification is ARIMA$(0,1,1)(0,1,1)_{12}$:

$$\nabla \nabla_{12} \log Y_t = (1 + \theta B)(1 + \Theta B^{12})\varepsilon_t,$$

with $\hat\theta \approx -0.4$, $\hat\Theta \approx -0.6$. Only two parameters capture the dominant dynamics: short-run noise smoothing and seasonal noise smoothing.
4. **Diagnostics:** residuals show no remaining autocorrelation; Ljung–Box tests pass at conventional levels.
5. **Forecasting:** forecasts are generated by iterating the model on the log scale and exponentiating; the multiplicative structure means forecast intervals widen proportionally with the level.

The example demonstrates the Box–Jenkins philosophy: transform to stationarity, identify a parsimonious model from ACF/PACF, estimate, diagnose, forecast. The same workflow applies to any seasonal series, with the caveat that real data rarely conform as cleanly—the airline model's success reflects its robustness, not its universality.

## 14. Conclusion / Synthesis

Classical univariate models reduce dependence structure to a handful of parameters: AR($p$) models capture persistence through own past values, MA($q$) models capture finite-memory dependence through past innovations, ARMA combines both, and differencing extends the framework to integrated series via ARIMA/SARIMA/ARIMAX. Stationarity and invertibility conditions ensure identifiability; ACF/PACF patterns guide order selection; information criteria and holdout validation guard against overfitting; the forecast function and its error-accumulation formulas quantify predictive uncertainty. Exponential smoothing provides a robust forecast-equivalent alternative. The next chapter embeds these models in the general state-space framework and extends to multivariate and cointegrated systems; Chapter 040 relaxes the constant-variance and linearity assumptions.

## Cross-References

- Chapter 037 (Time Series Foundations; STAT-10-037)
- Chapter 039 (State-Space Models, Exponential Smoothing, and Multivariate Time Series; STAT-10-039)
- Chapter 040 (Volatility Models and Advanced Forecasting; STAT-10-040)
- Part VI Statistical Inference: likelihood and information criteria background
- Part VIII Regression/Multivariate: regression-with-errors extensions (ARIMAX)

## References / Further Reading

- Box, G. E. P., Jenkins, G. M., & Reinsel, G. C. (2015). *Time Series Analysis: Forecasting and Control* (5th ed.). Wiley.
- Brockwell, P. J., & Davis, R. A. (1991). *Time Series: Theory and Methods* (2nd ed.). Springer.
- Hamilton, J. D. (1994). *Time Series Analysis*. Princeton University Press.
- Hyndman, R. J., & Athanasopoulos, G. (2021). *Forecasting: Principles and Practice* (3rd ed.). OTexts.
- Chatfield, C. (2003). *The Analysis of Time Series: An Introduction* (6th ed.). Chapman & Hall/CRC.
- Lutkepohl, H. (2005). *New Introduction to Multiple Time Series Analysis*. Springer.
- Hyndman, R. J., Koehler, A. B., Ord, J. K., & Snyder, R. D. (2008). Forecasting with exponential smoothing: The state space approach. Springer.
