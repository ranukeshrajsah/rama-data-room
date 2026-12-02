---
title: "Annotated Bibliography — Volatility and Stochastic Volatility Literature"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/37_ACADEMIC_LITERATURE/07_VOLATILITY_RESEARCH_STOCHASTIC_MODELS.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
scope: "The econometric and mathematical literature on volatility clustering, GARCH-family models, stochastic volatility, realized volatility, rough volatility, and volatility derivatives. Entries emphasize how empirical regularities became implementable pricing and risk models."
---
# Annotated Bibliography — Volatility and Stochastic Volatility Literature

**Status:** Deep  
**Scope:** The econometric and mathematical literature on volatility clustering, GARCH-family models, stochastic volatility, realized volatility, rough volatility, and volatility derivatives. Entries emphasize how empirical regularities became implementable pricing and risk models.

---

## 1. Engle (1982) — Autoregressive Conditional Heteroscedasticity

**Citation:** Engle, R. F. (1982). “Autoregressive Conditional Heteroscedasticity with Estimates of the Variance of United Kingdom Inflation.” *Econometrica* 50(4), 987–1007.

### 1.1 Core contribution

Engle introduced ARCH, the first model that explicitly made conditional variance time-varying and predictable. In ARCH($q$), the conditional variance of a residual is a linear function of lagged squared residuals:

$$
\sigma_t^2=\omega+\sum_{i=1}^q \alpha_i \varepsilon_{t-i}^2.
$$

The model captures volatility clustering: large shocks tend to be followed by large shocks.

### 1.2 Methodology

Engle models inflation in the UK using an ARCH error structure. He estimates parameters by maximum likelihood and tests for ARCH effects. The paper combines time-series econometrics with financial-economic motivation.

### 1.3 Key findings

- Inflation residuals exhibit conditional heteroscedasticity.
- ARCH effects are statistically and economically significant.
- The model improves forecasts of inflation uncertainty.
- Volatility is predictable even when returns are not.

### 1.4 Influence and follow-up work

ARCH earned Engle the 2003 Nobel Prize and launched the GARCH literature. Bollerslev (1986) generalized ARCH to include lagged conditional variances, producing GARCH($p,q$). ARCH/GARCH became standard tools for risk management, option pricing, and econometric forecasting.

**Corpus links:** volatility forecasting, GARCH implementation, and time-series econometrics.

---








## 2. Bollerslev (1986) — Generalized Autoregressive Conditional Heteroskedasticity

**Citation:** Bollerslev, T. (1986). “Generalized Autoregressive Conditional Heteroskedasticity.” *Journal of Econometrics* 31(3), 307–327.

### 2.1 Core contribution

Bollerslev introduced GARCH, which allows conditional variance to depend on both lagged squared residuals and lagged conditional variances:

$$
\sigma_t^2=\omega+\sum_{i=1}^q \alpha_i \varepsilon_{t-i}^2+\sum_{j=1}^p \beta_j \sigma_{t-j}^2.
$$

GARCH($1,1$) is especially widely used because it captures persistent volatility with few parameters.

### 2.2 Methodology

Bollerslev estimates GARCH models for UK inflation and financial returns using maximum likelihood. He compares GARCH to ARCH and ARCH-in-mean models. He also derives conditions for covariance stationarity.

### 2.3 Key findings

- GARCH($1,1$) fits financial return data better than ARCH.
- Volatility is highly persistent; the sum $\alpha+\beta$ is often close to one.
- The model captures volatility clustering and leptokurtosis.
- GARCH forecasts are useful for risk management.

### 2.4 Influence and follow-up work

GARCH became the standard volatility model for two decades. Extensions include EGARCH, GJR-GARCH, APARCH, FIGARCH, and multivariate GARCH. The model also influenced stochastic-volatility models, which replace the observed shock with a latent volatility process.

**Corpus links:** volatility forecasting, risk management, and time-series modeling.

---

## 3. Heston (1993) — A Closed-Form Solution for Options with Stochastic Volatility and Jump-Diffusions

**Citation:** Heston, S. L. (1993). “A Closed-Form Solution for Options with Stochastic Volatility with Applications to Bond and Currency Options.” *Review of Financial Studies* 6(2), 327–343.

### 3.1 Core contribution

Heston introduced the stochastic-volatility model in which variance follows a Cox–Ingersoll–Ross (CIR) process:

$$
dS_t=\mu S_t dt+\sqrt{v_t}S_t dW_t^S,\quad
dv_t=\kappa(\theta-v_t)dt+\xi\sqrt{v_t}dW_t^v.
$$

The model produces a volatility smile and allows for correlation between stock and volatility shocks. Heston derived a closed-form characteristic function for option prices.

### 3.2 Methodology

The paper uses Fourier-transform methods to solve the pricing PDE. It derives the characteristic function of the log-price and uses it to compute European option prices via numerical integration. It also extends the model to bond and currency options.

### 3.3 Key findings

- Stochastic volatility generates a volatility smile.
- Negative correlation between stock and volatility shocks produces the downward-sloping skew observed in equity options.
- The model fits market prices better than Black–Scholes.
- Option prices can be computed efficiently using the characteristic function.

### 3.4 Influence and follow-up work

The Heston model became the benchmark stochastic-volatility model. It influenced SABR, local-volatility models, rough-volatility models, and machine-learning approaches to option pricing. It is still widely used for equity, FX, and interest-rate derivatives.

**Corpus links:** stochastic volatility, option pricing, volatility smile, and Fourier methods.

---

## 4. Gatheral, Jaisson, and Rosenbaum (2014/2018) — Volatility Is Rough

**Citation:** Gatheral, J., Jaisson, T., and Rosenbaum, M. (2014). “Volatility Is Rough.” Working paper; published in *Quantitative Finance* 18(6), 933–949 (2018).

### 4.1 Core contribution

The paper provides empirical evidence that log-volatility behaves like fractional Brownian motion with Hurst exponent $H\approx0.1$, far below the Brownian value $H=0.5$. This “rough volatility” explains the steep short-maturity skew of the volatility surface.

### 4.2 Methodology

They estimate the Hurst exponent from high-frequency realized volatility data using wavelet and variogram methods. They compare the empirical autocorrelation of log-volatility to that implied by standard stochastic-volatility models.

### 4.3 Key findings

- Log-volatility has long memory but rough paths.
- The Hurst exponent is consistently below 0.2 across assets.
- Rough volatility models fit the volatility surface better than Heston.
- The result challenges the assumption that volatility is a smooth diffusion.

### 4.4 Influence and follow-up work

Rough volatility launched a new modeling paradigm. The rough Heston model, rough Bergomi model, and related frameworks use fractional Brownian motion to capture volatility dynamics. The literature connects rough paths, stochastic analysis, and empirical finance.

**Corpus links:** rough volatility, fractional Brownian motion, volatility surface, and high-frequency data.

---

## 5. Andersen and Bollerslev (1998) — Answering the Skeptics: Yes, Standard Volatility Models Do Provide Accurate Forecasts

**Citation:** Andersen, T. G. and Bollerslev, T. (1998). “Answering the Skeptics: Yes, Standard Volatility Models Do Provide Accurate Forecasts.” *International Economic Review* 39(4), 885–905.

### 5.1 Core contribution

The paper defends GARCH-style models against critiques that they fail to forecast volatility. Using high-frequency realized volatility as a benchmark, Andersen and Bollerslev show that daily GARCH models provide accurate forecasts of future volatility.

### 5.2 Methodology

They compare GARCH forecasts to realized volatility computed from intraday returns. They use exchange-rate and equity-index data. They evaluate forecasts using mean squared error and other loss functions.

### 5.3 Key findings

- Daily GARCH models forecast realized volatility accurately.
- The apparent poor performance of GARCH in earlier studies was due to using squared returns as the target.
- Realized volatility is a more reliable benchmark for evaluating forecasts.
- GARCH remains useful despite the rise of realized-volatility methods.

### 5.4 Influence and follow-up work

The paper established realized volatility as the standard benchmark for volatility forecasting. It influenced the use of high-frequency data in risk management and econometrics. Later work developed realized GARCH, HAR models, and machine-learning approaches.

**Corpus links:** realized volatility, volatility forecasting, high-frequency data, and GARCH evaluation.

---

## 6. Andersen, Bollerslev, Diebold, and Labys (2003) — Modeling and Forecasting Realized Volatility

**Citation:** Andersen, T. G., Bollerslev, T., Diebold, F. X., and Labys, P. (2003). “Modeling and Forecasting Realized Volatility.” *Econometrica* 71(2), 579–625.

### 6.1 Core contribution

The paper develops models for realized volatility using daily, weekly, and monthly components. It shows that realized volatility is highly persistent and predictable, and that a heterogeneous autoregressive (HAR) structure captures its dynamics.

### 6.2 Methodology

They compute realized volatility from intraday returns for exchange rates and equity indices. They estimate HAR models and compare them to GARCH and other time-series models. They evaluate forecasts out of sample.

### 6.3 Key findings

- Realized volatility is strongly persistent.
- Daily, weekly, and monthly components all contribute to forecasts.
- HAR models outperform standard GARCH in forecasting realized volatility.
- Realized volatility is a better measure of ex-post volatility than squared returns.

### 6.4 Influence and follow-up work

The paper became foundational for realized-volatility research. It influenced risk management, option pricing, and econometric forecasting. Later work extended HAR to multivariate settings, jumps, and machine learning.

**Corpus links:** realized volatility, HAR models, high-frequency data, and volatility forecasting.

---

## 7. Carr and Wu (2009) — Variance Risk Premiums

**Citation:** Carr, P. and Wu, L. (2009). “Variance Risk Premiums.” *Review of Financial Studies* 22(3), 1311–1341.

### 7.1 Core contribution

The paper measures the variance risk premium (VRP), the difference between expected realized variance and the variance implied by option prices. The VRP is typically negative, meaning option-implied variance exceeds realized variance.

### 7.2 Methodology

They use S&P 500 index options to compute model-free implied variance and compare it to realized variance from high-frequency data. They test whether the VRP predicts future returns and volatility.

### 7.3 Key findings

- The VRP is large and persistent.
- Implied variance exceeds realized variance on average.
- The VRP predicts future stock returns and volatility.
- The VRP is related to risk aversion and market sentiment.

### 7.4 Influence and follow-up work

The VRP became a key measure of volatility risk and risk aversion. It influenced volatility-selling strategies, variance swaps, and the development of volatility-risk premia in asset pricing. Later work extended VRP to individual stocks, currencies, and commodities.

**Corpus links:** variance risk premium, volatility derivatives, risk aversion, and option-implied information.

---

## 8. Bollerslev, Tauchen, and Zhou (2009) — Expected Stock Returns and Variance Risk Premia

**Citation:** Bollerslev, T., Tauchen, G., and Zhou, H. (2009). “Expected Stock Returns and Variance Risk Premia.” *Review of Financial Studies* 22(11), 4463–4492.

### 8.1 Core contribution

The paper links the variance risk premium to expected stock returns. It shows that the VRP predicts future returns and that the relation is consistent with a risk-based explanation.

### 8.2 Methodology

They compute the VRP from option-implied and realized variance. They test whether the VRP predicts future stock returns using time-series regressions and portfolio sorts.

### 8.3 Key findings

- The VRP predicts future stock returns.
- High VRP predicts high future returns.
- The effect is robust to controls for other predictors.
- The VRP is a priced risk factor.

### 8.4 Influence and follow-up work

The paper connected volatility derivatives to asset pricing. It influenced the development of volatility-risk factors and the use of option-implied information in forecasting. Later work examined whether the VRP is a risk premium or a behavioral anomaly.

**Corpus links:** variance risk premium, asset pricing, volatility forecasting, and risk factors.

---

## 9. Cross-cutting themes

Volatility research has evolved from simple ARCH models to sophisticated stochastic, realized, and rough-volatility frameworks. Key themes include:

| Theme | Description | Models |
|---|---|---|
| Volatility clustering | Large shocks followed by large shocks | ARCH, GARCH, stochastic vol |
| Leverage effect | Negative correlation between returns and volatility | Heston, EGARCH, rough vol |
| Volatility smile | Implied volatility varies with strike | Stochastic vol, local vol, SABR |
| Rough volatility | Log-volatility has Hurst $H<0.5$ | Rough Heston, rough Bergomi |
| Realized volatility | High-frequency measure of ex-post variance | HAR, realized GARCH |
| Variance risk premium | Difference between implied and realized variance | VRP, variance swaps |

The corpus should treat volatility as both a risk measure and a priced factor. Modern volatility research increasingly uses high-frequency data, option-implied information, and machine learning.

---

## 10. Supplementary volatility references

The volatility literature is much broader than the core papers above. The following references are essential for understanding GARCH extensions, stochastic-volatility estimation, realized-volatility measures, volatility derivatives, and the link between volatility and asset pricing.

### 10.1 Nelson (1991) — Conditional Heteroskedasticity in Asset Returns: A New Approach

**Citation:** Nelson, D. B. (1991). “Conditional Heteroskedasticity in Asset Returns: A New Approach.” *Econometrica* 59(2), 347–370.

**Contribution:** Nelson introduced EGARCH, which allows the log-variance to depend on the sign and magnitude of lagged shocks. The model captures the leverage effect—the tendency for negative returns to increase future volatility more than positive returns.

**Methodology and findings:** EGARCH models log-variance rather than variance, ensuring positivity without constraints. It is widely used for equity indices and exchange rates because it captures asymmetric volatility responses.

### 10.2 Glosten, Jagannathan, and Runkle (1993) — On the Relation between the Expected Value and the Volatility of the Nominal Excess Return on Stocks

**Citation:** Glosten, L. R., Jagannathan, R., and Runkle, D. E. (1993). “On the Relation between the Expected Value and the Volatility of the Nominal Excess Return on Stocks.” *Journal of Finance* 48(5), 1779–1801.

**Contribution:** The authors developed GJR-GARCH, which adds an asymmetric term to GARCH to capture the leverage effect.

**Methodology and findings:** The model extends GARCH by allowing negative shocks to have a larger effect on future volatility than positive shocks. It is widely used for equity indices and individual stocks.

### 10.3 Ding, Granger, and Engle (1993) — A Long Memory Property of Stock Market Returns and a New Model

**Citation:** Ding, Z., Granger, C. W. J., and Engle, R. F. (1993). “A Long Memory Property of Stock Market Returns and a New Model.” *Journal of Empirical Finance* 1(1), 83–106.

**Contribution:** The paper documented long memory in absolute returns and introduced FIGARCH, a fractionally integrated GARCH model.

**Methodology and findings:** They showed that volatility has long memory and that FIGARCH can capture this property. The result influenced later work on long-memory volatility and realized volatility.

### 10.4 Andersen and Bollerslev (1997) — Intraday Periodicity and Volatility Persistence in Financial Markets

**Citation:** Andersen, T. G. and Bollerslev, T. (1997). “Intraday Periodicity and Volatility Persistence in Financial Markets.” *Journal of Empirical Finance* 4(2–3), 115–158.

**Contribution:** The paper documented intraday periodicity in volatility and developed methods to adjust realized volatility for it.

**Methodology and findings:** They showed that volatility follows a U-shaped pattern over the trading day and that realized-volatility measures must be adjusted for intraday periodicity. The result is essential for high-frequency volatility forecasting.

### 10.5 Barndorff-Nielsen and Shephard (2002) — Econometric Analysis of Realized Volatility and Its Use in Estimating Stochastic Volatility Models

**Citation:** Barndorff-Nielsen, O. E. and Shephard, N. (2002). “Econometric Analysis of Realized Volatility and Its Use in Estimating Stochastic Volatility Models.” *Journal of the Royal Statistical Society: Series B* 64(2), 253–280.

**Contribution:** The paper developed methods for estimating stochastic-volatility models using realized volatility. It bridges the gap between GARCH and continuous-time stochastic volatility.

**Methodology and findings:** They use realized volatility as a proxy for latent volatility and estimate stochastic-volatility models via likelihood or method of moments. The result influenced later work on realized GARCH and high-frequency econometrics.

### 10.6 Broadie, Chernov, and Johannes (2009) — Understanding Index Option Returns

**Citation:** Broadie, M., Chernov, M., and Johannes, M. (2009). “Understanding Index Option Returns.” *Review of Financial Studies* 22(11), 4493–4529.

**Contribution:** The paper analyzes the returns to selling index options and shows that variance risk premia are large and persistent. It links option returns to volatility risk and risk aversion.

**Methodology and findings:** They compute returns to option-writing strategies and compare them to stock returns. They find that option sellers earn high returns but face significant tail risk.

### 10.7 Aït-Sahalia and Kimmel (2007) — Maximum Likelihood Estimation of Stochastic Volatility Models

**Citation:** Aït-Sahalia, Y. and Kimmel, R. (2007). “Maximum Likelihood Estimation of Stochastic Volatility Models.” *Journal of Financial Econometrics* 5(4), 531–595.

**Contribution:** The paper develops maximum-likelihood methods for estimating stochastic-volatility models. It is essential for empirical implementation of models like Heston.

**Methodology and findings:** They use closed-form expansions of the transition density to compute likelihoods. The method is widely used for estimating stochastic-volatility parameters from discrete data.

### 10.8 Reading implications

Volatility research teaches several practical lessons. First, volatility is persistent but not constant. Second, realized volatility is a better benchmark than squared returns. Third, stochastic-volatility models can capture volatility smiles and skewness. Fourth, variance risk premia link volatility derivatives to asset pricing. A robust volatility strategy should therefore combine econometric models, option-implied information, and risk management.

