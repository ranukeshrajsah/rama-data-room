---
domain_id: STAT-08-029
title: Linear Regression Theory
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p7-9
keywords: [linear regression, least squares, normal equations, OLS, Gauss-Markov, residuals, R-squared, multicollinearity, influence diagnostics]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/08_REGRESSION_MULTIVARIATE/CH029_LINEAR_REGRESSION.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Linear Regression Theory

## Abstract

Linear regression is the workhorse of applied statistics: it models a response $Y$ as a linear function of predictors plus error. This chapter develops the theory from first principles — the model specification, the normal equations and their closed-form solution, the Gauss–Markov theorem and its conditions, the sampling distribution of the OLS estimator, hypothesis tests and confidence intervals for coefficients, measures of fit ($R^2$, adjusted $R^2$, residual standard error), and the diagnostic machinery (residual plots, leverage, influence, multicollinearity) that determines whether the fitted model can be trusted. We distinguish carefully between prediction and explanation, between statistical significance and practical importance, and between the model's assumptions and its empirical adequacy.

## Keywords

linear regression; ordinary least squares; normal equations; Gauss-Markov; residual diagnostics; multicollinearity; influence; R-squared

## 1. The Linear Model

### 1.1 Specification [ESTABLISHED]

The simple linear regression model relates a response $Y$ to a single predictor $X$:

$$Y_i = \beta_0 + \beta_1 X_i + \varepsilon_i, \qquad i = 1,\dots,n,$$

with assumptions: (A1) $E[\varepsilon_i] = 0$; (A2) $\mathrm{Var}(\varepsilon_i) = \sigma^2$ constant (homoscedasticity); (A3) errors uncorrelated across observations; (A4) $X_i$ fixed or exogenous (uncorrelated with $\varepsilon_i$); (A5) normality $\varepsilon_i \sim N(0,\sigma^2)$ for finite-sample inference (not needed for OLS point estimates). Multiple regression extends to $Y_i = \beta_0 + \beta_1 X_{i1} + \dots + \beta_p X_{ip} + \varepsilon_i$, written in matrix form:

$$\mathbf{y} = \mathbf{X}\boldsymbol{\beta} + \boldsymbol{\varepsilon}, \qquad E[\boldsymbol{\varepsilon}] = \mathbf{0}, \quad \mathrm{Var}(\boldsymbol{\varepsilon}) = \sigma^2 \mathbf{I}_n,$$

where $\mathbf{X}$ is the $n \times (p+1)$ design matrix with a column of ones for the intercept.

### 1.2 Estimation: ordinary least squares [ESTABLISHED]

The OLS estimator minimizes the residual sum of squares:

$$\hat{\boldsymbol{\beta}} = \arg\min_{\boldsymbol{\beta}} \|\mathbf{y} - \mathbf{X}\boldsymbol{\beta}\|^2.$$

Setting the gradient to zero yields the **normal equations**:

$$\mathbf{X}'\mathbf{X}\,\hat{\boldsymbol{\beta}} = \mathbf{X}'\mathbf{y} \quad\Longrightarrow\quad \hat{\boldsymbol{\beta}} = (\mathbf{X}'\mathbf{X})^{-1}\mathbf{X}'\mathbf{y},$$

provided $\mathbf{X}'\mathbf{X}$ is invertible (i.e., no exact multicollinearity and $n > p+1$). For simple regression this reduces to $\hat\beta_1 = S_{xy}/S_{xx}$, $\hat\beta_0 = \bar y - \hat\beta_1 \bar x$.

The residuals are $\hat{\boldsymbol{\varepsilon}} = \mathbf{y} - \mathbf{X}\hat{\boldsymbol{\beta}}$, and the error variance is estimated by $s^2 = \hat{\boldsymbol{\varepsilon}}'\hat{\boldsymbol{\varepsilon}}/(n-p-1)$.

### 1.3 Geometric interpretation [ESTABLISHED]

OLS projects $\mathbf{y}$ onto the column space of $\mathbf{X}$: $\hat{\mathbf{y}} = \mathbf{X}\hat{\boldsymbol{\beta}} = \mathbf{H}\mathbf{y}$ where $\mathbf{H} = \mathbf{X}(\mathbf{X}'\mathbf{X})^{-1}\mathbf{X}'$ is the **hat matrix** (projection matrix, idempotent and symmetric). The residual $\hat{\boldsymbol{\varepsilon}} = (\mathbf{I} - \mathbf{H})\mathbf{y}$ is orthogonal to the column space. This geometric view — regression as orthogonal projection — unifies least squares, ANOVA (as regression on dummy variables), and principal components.

## 2. Properties of the OLS Estimator

### 2.1 The Gauss–Markov theorem [ESTABLISHED]

Under assumptions A1–A4 (no normality required), OLS is the **best linear unbiased estimator (BLUE)**: among all linear estimators $\mathbf{c}'\mathbf{y}$ that are unbiased for $\mathbf{c}'\boldsymbol{\beta}$, OLS has minimum variance. Formally,

$$\mathrm{Var}(\hat{\boldsymbol{\beta}}) = \sigma^2 (\mathbf{X}'\mathbf{X})^{-1},$$

and for any unbiased linear estimator $\tilde{\boldsymbol{\beta}}$, $\mathrm{Var}(\tilde{\boldsymbol{\beta}}) - \mathrm{Var}(\hat{\boldsymbol{\beta}})$ is positive semidefinite.

### 2.2 Sampling distribution [ESTABLISHED]

Under normality (A5), $\hat{\boldsymbol{\beta}} \sim N(\boldsymbol{\beta}, \sigma^2(\mathbf{X}'\mathbf{X})^{-1})$ and $(n-p-1)s^2/\sigma^2 \sim \chi^2_{n-p-1}$, independent of $\hat{\boldsymbol{\beta}}$. Hence

$$\frac{\hat\beta_j - \beta_j}{s\sqrt{[(\mathbf{X}'\mathbf{X})^{-1}]_{jj}}} \sim t_{n-p-1},$$

giving exact $t$-tests and confidence intervals for individual coefficients. For a linear combination $\mathbf{c}'\boldsymbol{\beta}$, the same $t$-distribution applies. For a set of $q$ linear restrictions $\mathbf{R}\boldsymbol{\beta} = \mathbf{r}$, the $F$-test

$$F = \frac{(\mathbf{R}\hat{\boldsymbol{\beta}} - \mathbf{r})'[\mathbf{R}(\mathbf{X}'\mathbf{X})^{-1}\mathbf{R}']^{-1}(\mathbf{R}\hat{\boldsymbol{\beta}} - \mathbf{r})/q}{s^2} \sim F_{q,\,n-p-1}$$

tests the restrictions.

### 2.3 Worked example [ESTABLISHED]

For the model $\text{weight} = \beta_0 + \beta_1 \cdot \text{height}$ with $n = 50$ observations, suppose $\hat\beta_1 = 0.7$ kg/cm with standard error $0.08$. The 95% CI is $0.7 \pm t_{48,0.975} \cdot 0.08 = 0.7 \pm 0.16 = (0.54, 0.86)$. The $t$-statistic is $0.7/0.08 = 8.75$ with $p < 10^{-11}$ — highly significant. But note: significance here means "the slope is unlikely to be zero," not "height explains most weight variation" — $R^2$ addresses that separately.

## 3. Measures of Fit

### 3.1 $R^2$ and adjusted $R^2$ [ESTABLISHED]

The coefficient of determination

$$R^2 = 1 - \frac{\sum (y_i - \hat y_i)^2}{\sum (y_i - \bar y)^2} = \frac{\text{explained SS}}{\text{total SS}}$$

measures the proportion of variance in $Y$ explained by the model. For simple regression, $R^2 = r^2$ (squared correlation). However, $R^2$ increases mechanically with added predictors even if they are noise. The adjusted version corrects for this:

$$\bar R^2 = 1 - \frac{(1 - R^2)(n-1)}{n - p - 1}.$$

A model with many predictors can have high $R^2$ but low $\bar R^2$; comparing models should use $\bar R^2$ or information criteria.

### 3.2 Residual standard error [ESTABLISHED]

$s = \sqrt{\frac{\sum \hat\varepsilon_i^2}{n-p-1}}$ estimates $\sigma$, the standard deviation of the error term. It is the typical magnitude of a residual — the natural scale for prediction intervals:

$$\hat y_0 \pm t_{n-p-1,1-\alpha/2} \cdot s \sqrt{1 + \mathbf{x}_0'(\mathbf{X}'\mathbf{X})^{-1}\mathbf{x}_0}.$$

Note the "1 +" — prediction intervals account for both parameter uncertainty and the new observation's error, making them wider than confidence intervals for the mean.

## 4. Diagnostics: When the Model Fails

### 4.1 Residual plots [ESTABLISHED]

The four canonical plots: (i) residuals vs fitted — check homoscedasticity (funnel shape = heteroscedasticity) and nonlinearity (curved pattern = missing nonlinear term); (ii) Q–Q plot of residuals — check normality (systematic curvature = non-normal errors); (iii) scale–location — check heteroscedasticity; (iv) residuals vs leverage — check influential points. These are the first diagnostics for every regression.

### 4.2 Leverage and influence [ESTABLISHED]

**Leverage** $h_{ii} = [\mathbf{H}]_{ii}$ measures how far observation $i$ is from the centroid of predictors; high-leverage points can dominate the fit. **Influence** is measured by Cook's distance:

$$D_i = \frac{\sum_{j=1}^n (\hat y_j - \hat y_j^{(i)})^2}{p \cdot s^2} = \frac{e_i^2}{p\,s^2} \cdot \frac{h_{ii}}{(1-h_{ii})^2},$$

where $\hat y_j^{(i)}$ is the fitted value with observation $i$ removed. Large $D_i$ (> 1 or > $4/n$ heuristics) flags observations that materially change the fit. Deletion diagnostics matter because a single influential point can reverse conclusions.

### 4.3 Multicollinearity [ESTABLISHED]

When predictors are highly correlated, $(\mathbf{X}'\mathbf{X})$ is near-singular, inflating standard errors and making coefficient estimates unstable. Diagnostics: variance inflation factor $\mathrm{VIF}_j = 1/(1 - R_j^2)$ where $R_j^2$ is the regression of $X_j$ on the other predictors; condition number of $\mathbf{X}'\mathbf{X}$; correlation matrix inspection. VIF > 10 indicates problematic collinearity. Note: multicollinearity inflates variance but does not bias coefficients — the problem is precision, not correctness.

### 4.4 Assumption violations and remedies [ESTABLISHED]

- **Heteroscedasticity**: weighted least squares, robust standard errors (Huber–White sandwich), or transformation (log, Box–Cox).
- **Nonlinearity**: polynomial terms, splines, GAMs, or transformation.
- **Non-normality**: with large $n$, CLT makes inference robust; for small $n$, use robust methods or bootstrap.
- **Autocorrelation** (time series): GLS, Newey–West standard errors, or time-series models.
- **Outliers/influence**: robust regression (Huber, Tukey bisquare), or careful case analysis.

## 5. Prediction versus Explanation [CONTESTED]

A fitted regression can predict well without explaining causally. A model with high $R^2$ may reflect reverse causation, confounding, or selection. Conversely, a causal model may predict poorly out-of-sample. The distinction — emphasized by Shmueli (2010) and the causal inference literature (see Part IX) — is that regression coefficients estimate associations, not causal effects, unless the model is correctly specified *and* the predictors are exogenous. This chapter treats regression as a tool for association and prediction; causal interpretation requires the identification strategies of Part IX.

## 6. Extensions Within the Linear Framework

### 6.1 Weighted least squares [ESTABLISHED]

When errors have unequal variance $\mathrm{Var}(\varepsilon_i) = \sigma_i^2$ with known weights $w_i = 1/\sigma_i^2$, weighted least squares minimizes $\sum w_i (y_i - \mathbf{x}_i'\boldsymbol\beta)^2$, giving $\hat{\boldsymbol\beta}_{WLS} = (\mathbf{X}'\mathbf{W}\mathbf{X})^{-1}\mathbf{X}'\mathbf{W}\mathbf{y}$. WLS restores efficiency under heteroscedasticity; when variances are unknown, iterative WLS (estimating weights from residuals) or robust standard errors are used. WLS is the foundation of GLM estimation (IRLS is iteratively reweighted least squares).

### 6.2 Transformations and polynomial regression [ESTABLISHED]

Nonlinearity can sometimes be handled within the linear framework by transforming the response or predictors: $\log Y$, $\sqrt{Y}$, Box–Cox transformations stabilize variance and linearize relationships. Polynomial regression adds powers $X, X^2, X^3$ as predictors — still linear in parameters, estimated by OLS, but flexible enough to capture curvature. Splines (piecewise polynomials) extend this further, leading to GAMs (Chapter 31). The key distinction: the model is linear in *parameters*, not necessarily in the original variables.

### 6.3 Errors-in-variables [CONTESTED]

When predictors are measured with error, OLS is biased toward zero (attenuation bias): $\hat\beta$ estimates $\beta \cdot \mathrm{Var}(X)/\mathrm{Var}(X) + \mathrm{Var}(U))$ where $U$ is measurement error. Corrections require knowledge of the measurement error variance or instrumental variables. This is a serious problem in fields like epidemiology and economics where predictors are routinely mismeasured; the chapter on measurement theory (Part XIX) develops it fully.

### 6.4 Missing data and incomplete observations [ESTABLISHED]

OLS requires complete cases; missing data reduce efficiency and can bias estimates if missingness is not random. Modern practice uses multiple imputation or maximum likelihood with missing data (treating missing values as part of the likelihood). The regression framework extends naturally to handle missingness through the EM algorithm or Bayesian data augmentation — see the missing data chapter (Part XIX).

## 7. A Complete Worked Example

### 7.1 Setup [ESTABLISHED]

Consider a study of the relationship between study hours ($X$, hours/week) and exam score ($Y$, 0–100) for $n = 60$ students. The model: $Y = \beta_0 + \beta_1 X + \varepsilon$. Suppose OLS gives $\hat\beta_0 = 45.2$ (SE 3.1), $\hat\beta_1 = 3.8$ (SE 0.4), $s = 8.5$, $R^2 = 0.72$.

### 7.2 Interpretation [ESTABLISHED]

- **Slope**: each additional hour of study is associated with 3.8 points higher score, 95% CI $3.8 \pm 2.0 = (1.8, 5.8)$ — statistically significant ($t = 9.5$, $p < 10^{-12}$) and practically meaningful.
- **Intercept**: a student studying 0 hours is predicted to score 45.2 — but note this is extrapolation if no students studied near 0 hours; the intercept is only meaningful within the observed range of $X$.
- **Fit**: $R^2 = 0.72$ means study hours explain 72% of score variance; the remaining 28% is due to other factors and noise. $s = 8.5$ is the typical prediction error.

### 7.3 Diagnostics [ESTABLISHED]

Residual plots show: (i) residuals vs fitted — no funnel shape, homoscedasticity OK; (ii) Q–Q plot — slight right skew, but with $n = 60$ the $t$-inference is robust; (iii) leverage — two students with very high study hours have high leverage; (iv) Cook's distance — no observations exceed $4/n = 0.067$, so no single point dominates. Multicollinearity is not an issue (single predictor). Conclusion: the model is adequate; the association is real and practically important.

### 7.4 Prediction [ESTABLISHED]

For a student studying 10 hours/week, the predicted score is $45.2 + 3.8 \times 10 = 83.2$. The 95% prediction interval is $83.2 \pm t_{58,0.975} \cdot 8.5 \cdot \sqrt{1 + 1/60 + (10 - \bar x)^2/S_{xx}} \approx 83.2 \pm 17.4 = (65.8, 100.6)$ — wide because it includes the new student's idiosyncratic error. The confidence interval for the *mean* score at 10 hours is much narrower: $83.2 \pm 2.0 \cdot 8.5/\sqrt{60} \cdot \sqrt{1/60 + (10-\bar x)^2/S_{xx}} \approx 83.2 \pm 2.5$. The distinction between prediction and mean estimation is crucial for interpretation.

## 8. Robust Regression and Alternatives to OLS

### 8.1 Why robustness matters [ESTABLISHED]

OLS is sensitive to outliers because it minimizes squared residuals — large residuals are penalized quadratically, so a single extreme observation can dominate the fit. With heavy-tailed errors or contaminated data, OLS can be arbitrarily bad: its breakdown point is $1/n$ — a single point can make the estimate arbitrarily wrong. Robust regression limits the influence of outliers.

### 8.2 M-estimators and robust regression [ESTABLISHED]

M-estimators generalize least squares by replacing the quadratic loss $\rho(r) = r^2$ with a robust loss: Huber's loss $\rho(r) = r^2$ for $|r| \leq c$, $\rho(r) = 2c|r| - c^2$ otherwise (linear tails limit outlier influence); Tukey's bisquare is redescending (completely ignores extreme outliers). Estimation uses iteratively reweighted least squares with weights $w_i = \psi(r_i)/r_i$ where $\psi = \rho'$. Robust regression has breakdown point up to 50% (can tolerate half the data being contaminated) vs OLS's $1/n$.

### 8.3 Quantile regression [ESTABLISHED]

Quantile regression (Koenker & Bassett 1978) models conditional quantiles rather than the mean: $\min_\beta \sum_i \rho_\tau(y_i - \mathbf{x}_i'\boldsymbol\beta)$ where $\rho_\tau$ is the check function. It is robust to outliers in $Y$ (does not assume a distribution for errors), handles heteroscedasticity naturally (different quantiles can have different slopes), and answers different questions — "what affects the 90th percentile of income?" rather than the mean.

### 8.4 When to use alternatives [ESTABLISHED]

- **OLS**: default when assumptions hold and errors are approximately normal.
- **WLS**: known heteroscedasticity.
- **Robust regression**: outliers or heavy tails suspected.
- **Quantile regression**: interest in distributional effects or non-normal errors.
- **GLM**: non-Gaussian response (binary, count, positive).
- **Mixed models**: clustered/longitudinal data.
- **Regularized**: high-dimensional prediction.
- **Bayesian**: prior information or full uncertainty quantification.

## 9. Limitations and Causal Interpretation

### 9.1 What regression can and cannot tell us [CONTESTED]

Regression estimates associations — the coefficient $\beta_1$ measures how $Y$ changes with $X$ *holding other predictors constant*, under the model's assumptions. It does not measure causal effects unless: (i) the model is correctly specified; (ii) $X$ is exogenous (uncorrelated with the error); (iii) there is no omitted variable bias. In observational data, these conditions often fail — regression coefficients are associations, not causes. The causal inference chapters (Part IX) develop methods to estimate causal effects; regression is one tool among many, and its coefficients should be interpreted as associations unless causal identification is established.

### 9.2 The limits of $R^2$ [CONTESTED]

$R^2$ measures variance explained, not causal importance or predictive accuracy. A model can have high $R^2$ but poor causal interpretation (confounding); low $R^2$ but useful predictions (noisy outcome); high $R^2$ but useless extrapolation (overfitting). $R^2$ is a descriptive statistic, not a measure of model quality — adjusted $R^2$, information criteria, cross-validation, and residual diagnostics are better guides.

## 10. Software, Implementation, and Common Pitfalls

### 10.1 Software [ESTABLISHED]

OLS is implemented in every statistical package: R (`lm`, `glm`), Python (`statsmodels`, `scikit-learn`), SAS (`PROC REG`, `PROC GLM`), Stata (`regress`), SPSS (`REGRESSION`). All produce identical point estimates; differences arise in default diagnostics, standard error computations (robust vs classical), and output formatting. For serious analysis, verify that the software computes what you intend — check degrees of freedom, standard errors, and diagnostic plots.

### 10.2 Common pitfalls [ESTABLISHED]

- **Forgetting the intercept**: omitting the intercept forces the line through the origin — almost always wrong.
- **Interpreting $R^2$ as causal**: high $R^2$ does not imply causation or good predictions out-of-sample.
- **Ignoring diagnostics**: residual plots, leverage, and influence checks are not optional.
- **Extrapolation**: predictions outside the observed range of $X$ are unreliable — the linear model may not hold.
- **Multiple testing**: testing many coefficients without correction inflates false positives.
- **Overfitting**: adding too many predictors reduces training error but increases prediction error.

### 10.3 Reporting [ESTABLISHED]

Report: the model equation with coefficient estimates and standard errors; $R^2$ or adjusted $R^2$; residual diagnostics; assumptions checked; and limitations. For prediction, report prediction intervals (not just confidence intervals) and validate on held-out data.

### 10.4 Diagnostics checklist [ESTABLISHED]

Before trusting a fitted regression, verify: (i) linearity — residuals vs fitted shows no pattern; (ii) homoscedasticity — no funnel shape; (iii) normality — Q–Q plot approximately linear; (iv) independence — no autocorrelation in time series; (v) no extreme leverage or influence — Cook's distance and leverage plots; (vi) no multicollinearity — VIF < 10; (vii) adequate sample size — $n > 10p$ for stable estimates; (viii) no extrapolation — predictions within observed range. Violations have known remedies; ignoring them produces unreliable inference.

## 11. Historical Development

### 11.1 The lineage [HISTORICAL]

Regression descends from Galton's work on heredity (1877–1886) — he coined "regression" because the slope of offspring on parent regression toward the mean. Pearson and Yule formalized correlation and regression in the early 1900s; Fisher provided the modern framework (1922 — maximum likelihood; 1925 — analysis of variance; 1935 — experimental design). The Gauss–Markov theorem (Gauss 1809, Markov 1900) established OLS optimality; Student's $t$-test (1908) provided inference for small samples. The modern era includes robust regression (Huber 1964), quantile regression (Koenker & Bassett 1978), and the machine learning extensions (regularization, trees, neural networks) that have expanded regression into predictive modeling.

### 11.2 Regression versus correlation [HISTORICAL]

The distinction between regression (modeling $Y$ on $X$) and correlation (measuring association) was clarified by Yule (1897) and Fisher: correlation is symmetric, regression is directional. The regression coefficient depends on which variable is the response; swapping $X$ and $Y$ gives a different slope unless $r = \pm 1$. This directional asymmetry is the foundation of causal modeling — regression coefficients are meaningful only when the direction is theoretically justified.

## 12. When Assumptions Fail Catastrophically [ESTABLISHED]

In some settings, OLS is fundamentally inappropriate: (i) the relationship is strongly nonlinear and cannot be captured by transformations; (ii) the response is bounded (proportions, counts) — use GLMs; (iii) the data are clustered or longitudinal — use mixed models; (iv) the goal is prediction with many features — use regularization or ML; (v) the errors are severely non-normal with small $n$ — use robust methods. Recognizing when OLS fails is as important as knowing how to use it.

## Conclusion / Synthesis

Linear regression is the foundation of applied statistical modeling: a transparent, computationally trivial, theoretically rich framework for quantifying linear associations. Its strength is interpretability — coefficients have units, standard errors are exact under normality, diagnostics are well understood. Its weakness is rigidity — linearity, homoscedasticity, and exogeneity are strong assumptions that fail in practice, and "significant" does not mean "important." The chapter that follows extends to generalized linear models for non-Gaussian responses; the chapter on regularization handles the $p > n$ regime.

## Cross-References

- Chapter 30 (Generalized Linear Models; STAT-08-030)
- Chapter 31 (Regularization, Mixed Models, and Bayesian Regression; STAT-08-031)
- Chapter 32 (Multivariate Analysis and ANOVA; STAT-08-032)
- Chapters on estimation and inference in Part VI (STAT-06-xxx)
- Chapter 35 (Potential Outcomes and Causal Identification; STAT-09-035)

## References / Further Reading

- Seber, G. A. F., & Lee, A. J. (2003). *Linear Regression Analysis* (2nd ed.). Wiley.
- Draper, N. R., & Smith, H. (1998). *Applied Regression Analysis* (3rd ed.). Wiley.
- Montgomery, D. C., Peck, E. A., & Vining, G. G. (2012). *Introduction to Linear Regression Analysis* (5th ed.). Wiley.
- Cook, R. D., & Weisberg, S. (1982). *Residuals and Influence in Regression*. Chapman & Hall.
- Shmueli, G. (2010). To explain or to predict? *Statistical Science*, 25(3), 289–310.
- Kutner, M. H., Nachtsheim, C. J., Neter, J., & Li, W. (2005). *Applied Linear Statistical Models* (5th ed.). McGraw-Hill.
- Freedman, D. A. (2009). *Statistical Models: Theory and Practice*. Cambridge University Press.
