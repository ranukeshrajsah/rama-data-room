---
domain_id: STAT-13-050
title: Variograms, Covariance Models, and Kriging
version: 1.0
status: draft
created: 2026-11-2026
last_updated: 2026-11-29
author_agent: agent-stat-p13-15
keywords: [variogram, semivariogram, sill, nugget, range, kriging, ordinary kriging, universal kriging, cokriging, Gaussian random field, BLUP]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/13_SPATIAL_GEOSTATISTICAL_NETWORK/CH050_VARIANCE_KRIGING.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Variograms, Covariance Models, and Kriging

## Abstract

Geostatistics — the branch of spatial statistics devoted to point-referenced data — is built on a single foundational object: the variogram. Matheron's insight (1963) was that spatial dependence can be summarized by how the expected squared difference between two observations grows with the distance separating them. From the variogram, one can estimate covariance models, and from a fitted covariance model one can perform **kriging**: the best linear unbiased predictor of the value at an unobserved location, with a computed prediction variance. This chapter develops the variogram estimator, the standard parametric variogram models (nugget, spherical, exponential, Gaussian), the concepts of stationarity and intrinsic stationarity that justify them, ordinary and universal kriging with worked formulas, kriging variance and its interpretation, cokriging, and the relationship between kriging and Gaussian process regression. The chapter closes with the limits of kriging: it is a linear predictor under a second-moment assumption, not a full distributional model.

## Keywords

semivariogram · sill · nugget · range · ordinary kriging · universal kriging · cokriging · Gaussian random field · intrinsic stationarity · regionalized variable · BLUP

## 1. The Regionalized Variable and Stationarity Assumptions

Let $\{Y(s): s \in D \subset \mathbb{R}^d\}$ be a spatial process observed at locations $s_1, \ldots, s_n$. The process is a **regionalized variable** in Matheron's terminology: a variable whose values are distributed in space with a spatial structure. Geostatistical inference rests on two levels of stationarity.

### 1.1 Second-order (weak) stationarity

$Y(s)$ is second-order stationary if

$$E[Y(s)] = \mu \quad \text{for all } s, \qquad \text{Cov}(Y(s), Y(s')) = C(s - s') \quad \text{depends only on the separation vector } h = s - s',$$

and $C(h)$ is symmetric and positive definite (a valid covariance function). Under second-order stationarity, the **covariogram** $C(h)$ and the **semivariogram** are related by

$$\gamma(h) = \tfrac{1}{2}\text{Var}(Y(s) - Y(s')) = C(0) - C(h) = \sigma^2 - C(h).$$

The semivariogram is the geostatistician's preferred object because it can be estimated without knowing the mean and because it exists under weaker conditions.

### 1.2 Intrinsic stationarity

A weaker assumption: $Y(s)$ is **intrinsically stationary** if the *increments* have stationary first and second moments:

$$E[Y(s + h) - Y(s)] = 0, \qquad \text{Var}(Y(s+h) - Y(s)) = 2\gamma(h),$$

where $\gamma(h)$ is the semivariogram. Intrinsic stationarity does not require a finite variance $C(0)$ — the variance may be infinite while the variogram is well-defined. This is essential for processes like Brownian motion, whose variogram $\gamma(h) = \sigma^2 |h|$ grows without bound.

A further weakening allows a deterministic trend: $E[Y(s)] = m(s)$ is a low-order polynomial in $s$, with intrinsic stationarity of the residuals. This is the basis of **universal kriging** (Section 5.4).

### 1.3 The variogram as a function of separation

The semivariogram $\gamma(h)$ depends, under isotropy, only on the distance $h = \|s - s'\|$, not on direction. Anisotropy — directional dependence of $\gamma$ — is handled by geometric transformations of the coordinate system (stretching axes) or by direction-dependent variogram models.

## 2. The Empirical Variogram

### 2.1 The Matheron estimator

Given observations $Y_1, \ldots, Y_n$ at locations $s_1, \ldots, s_n$, the **empirical (or sample) semivariogram** is

$$\hat\gamma(h) = \frac{1}{2|N(h)|} \sum_{(i,j) \in N(h)} (Y_i - Y_j)^2,$$

where $N(h)$ is the set of pairs $(i,j)$ whose separation distance falls in a tolerance bin around $h$ (typically a lag class of width $\Delta h$, possibly with angular tolerance for directional variograms). The factor $1/2$ makes $\hat\gamma$ an estimator of $\gamma(h)$ rather than of $2\gamma(h)$.

Properties of the Matheron estimator [ESTABLISHED]: it is unbiased under intrinsic stationarity (since $E[(Y_i - Y_j)^2] = 2\gamma(h_{ij})$), but it is *not* guaranteed nonnegative for all data (it is a sum of squares, so it is nonnegative — the caveat applies to other estimators), and it is inefficient at large lags because few pairs contribute.

### 2.2 Lag classes and the cloud variogram

The choice of lag classes involves a bias–variance tradeoff: too few classes lose detail; too many give noisy estimates. Common rules use lag widths of about one-quarter of the maximum range of interest, or equal-count bins. The **variogram cloud** — a scatterplot of all $(h_{ij}, \tfrac{1}{2}(Y_i - Y_j)^2)$ pairs — preserves all information but is visually overwhelming; the binned average is the standard compromise.

### 2.3 Robust estimators

The squared-difference estimator is sensitive to outliers because it squares differences. Alternatives include the **Cressie–Hawkins** robust estimator and median-based estimators:

$$\hat\gamma_{CH}(h) = \frac{1}{2}\left[\frac{1}{|N(h)|}\sum_{N(h)} |Y_i - Y_j|^{1/2}\right]^4 \cdot c,$$

where $c$ is a bias-correction constant. Robust estimators are preferred when the data have heavy tails or contamination.

## 3. Parametric Variogram Models

A parametric variogram $\gamma(h; \theta)$ must satisfy **conditional negative definiteness** (a necessary and sufficient condition for $\gamma$ to be a valid semivariogram). In practice, geostatisticians use a small family of standard models.

### 3.1 Nugget effect

At $h = 0$, $\gamma(0) = 0$ by definition, but the limit as $h \to 0^+$ may be positive:

$$\gamma(h) = \tau^2 \mathbf{1}\{h > 0\} + \gamma_{\text{struct}}(h),$$

where $\tau^2$ is the **nugget** — the discontinuity at the origin. The nugget represents microscale variation plus measurement error: two observations at essentially the same location can differ. In practice, a nugget means the process is not mean-square continuous; kriging can predict the smooth component but the nugget contributes irreducible prediction variance.

### 3.2 Spherical model

$$\gamma(h) =
\begin{cases}
c_0 + c\left(\dfrac{3h}{2a} - \dfrac{h^3}{2a^3}\right), & 0 < h \le a,\\[2mm]
c_0 + c, & h > a,
\end{cases}$$

where $c_0$ is the nugget, $c$ is the **partial sill** (sill minus nugget), and $a$ is the **range** — the distance beyond which observations are uncorrelated. The spherical model reaches its sill at $h = a$ and has a linear behavior near the origin ($\gamma(h) \approx c_0 + \frac{3c}{2a}h$ for small $h$). It corresponds to a covariance $C(h) = c\left(1 - \frac{3h}{2a} + \frac{h^3}{2a^3}\right)$ for $h \le a$.

### 3.3 Exponential model

$$\gamma(h) = c_0 + c\left(1 - \exp\left(-\frac{h}{a}\right)\right), \qquad h > 0,$$

which approaches but never reaches its sill; the practical **effective range** (distance at which correlation is about 5%) is approximately $3a$. The exponential model has the same linear behavior near the origin as the spherical but a longer tail of correlation. It is the most commonly used model in practice.

### 3.4 Gaussian model

$$\gamma(h) = c_0 + c\left(1 - \exp\left(-\frac{h^2}{a^2}\right)\right).$$

The Gaussian model is very smooth near the origin ($\gamma(h) \approx c_0 + \frac{c}{a^2}h^2$), implying a very smooth underlying process — appropriate for very regular phenomena (e.g., elevation in flat terrain) but dangerous: a Gaussian variogram fitted to noisy data can produce kriging weights that oscillate wildly.

### 3.5 Other models

The **Matérn family** $\gamma(h) = c_0 + c\left(1 - \frac{2^{1-\nu}}{\Gamma(\nu)}\left(\frac{h}{\rho}\right)^\nu K_\nu\left(\frac{h}{\rho}\right)\right)$ interpolates between exponential ($\nu = 0.5$) and Gaussian ($\nu \to \infty$) via a smoothness parameter $\nu$; the **power model** $\gamma(h) = c h^\alpha$ for $0 < \alpha < 2$ describes processes with unbounded variogram (fractional Brownian-like behavior). Linear combinations of valid models are valid, allowing nugget + spherical + exponential mixtures.

### 3.6 Fitting the variogram: a worked illustration

Suppose the empirical variogram at lags $h = 1, 2, 4, 8$ km is $\hat\gamma = (1.2, 2.1, 3.0, 3.6)$, with pair counts $N_h = (120, 95, 60, 30)$. The sample variance of the data is $s^2 \approx 4.0$. A spherical model with nugget $c_0 = 0.8$, partial sill $c = 2.8$ (total sill 3.6), and range $a = 9$ km gives predicted values $\gamma(1) \approx 1.1$, $\gamma(2) \approx 1.9$, $\gamma(4) \approx 2.9$, $\gamma(8) \approx 3.5$ — a reasonable fit. An exponential model with the same sill and effective range ~$3a$ would need $a \approx 3$ km to match the same decay. The weighted least-squares criterion $\sum_h N_h[\hat\gamma(h) - \gamma(h;\theta)]^2$ formalizes this comparison, weighting lags with more pairs more heavily — which is why the short lags, where most pairs live, dominate the fit. In practice, the fitted variogram should be inspected visually against the empirical one, and the choice of model should be justified by subject-matter knowledge of the process's smoothness: a Gaussian variogram implies an extremely smooth process and can produce unstable kriging weights if the data are noisy.

### 3.7 Estimation methods

Parameters are typically estimated by **weighted least squares** (the criterion used in the worked illustration above): minimize

$$\sum_{k=1}^{K} N_k \left[\hat\gamma(h_k) - \gamma(h_k; \theta)\right]^2,$$

where $N_k$ is the number of pairs in lag class $k$. Alternatively, **restricted maximum likelihood (REML)** or **maximum likelihood** under a Gaussian assumption can be used for moderate $n$, but these are computationally expensive ($O(n^3)$ per evaluation) and sensitive to the Gaussian assumption. The fitted variogram should always be plotted against the empirical one, and the fit inspected for plausibility: does the sill match the sample variance? Does the range reflect the visual scale of spatial correlation? Automated selection procedures (e.g., minimizing AIC over a grid of models) exist but should be supplemented by visual inspection — the variogram is too important a modeling choice to delegate entirely to a criterion.

## 4. From Variogram to Covariance

Under second-order stationarity, $C(h) = C(0) - \gamma(h)$. The sill $c_0 + c$ estimates $C(0) = \text{Var}(Y(s))$. Kriging requires the covariance matrix of the observations and the covariance vector between observations and the prediction location:

$$\Sigma_{ij} = C(s_i - s_j), \qquad \sigma_i = C(s_i - s_0).$$

In practice, the covariance is obtained by fitting the variogram and converting: for the exponential model, $C(h) = c \exp(-h/a)$; for spherical, $C(h) = c(1 - \frac{3h}{2a} + \frac{h^3}{2a^3})$ for $h \le a$, $0$ beyond.

## 5. Kriging: Best Linear Unbiased Prediction

### 5.1 The kriging problem

Given observations $Y = (Y_1, \ldots, Y_n)'$ at locations $s_1, \ldots, s_n$, predict $Y(s_0)$ at a new location $s_0$. Kriging finds weights $\lambda = (\lambda_1, \ldots, \lambda_n)'$ minimizing the prediction variance subject to unbiasedness.

### 5.2 Ordinary kriging (OK)

Ordinary kriging assumes an unknown but constant mean $\mu$. The predictor is $\hat Y(s_0) = \sum_i \lambda_i Y_i$ with constraints $\sum_i \lambda_i = 1$ and minimum variance. The solution is the **kriging system**:

$$\begin{pmatrix} \Sigma & \mathbf{1} \\ \mathbf{1}' & 0 \end{pmatrix} \begin{pmatrix} \lambda \\ \mu \end{pmatrix} = \begin{pmatrix} \sigma \\ 1 \end{pmatrix},$$

where $\Sigma$ is the $n \times n$ covariance matrix, $\sigma = (\sigma_1, \ldots, \sigma_n)'$ is the covariance vector between observations and the target, and $\mu$ is a Lagrange multiplier. The minimized prediction variance is

$$\sigma^2_{OK}(s_0) = C(0) - \lambda'\sigma - \mu,$$

or equivalently $\sigma^2_{OK} = C(0) - \lambda'\Sigma\lambda - 2\mu(1 - \sum_i\lambda_i) + \ldots$; the standard formula is $\sigma^2_{OK}(s_0) = C(0) - \lambda' \sigma - \mu$ evaluated at the solution.

**Interpretation of kriging variance**: it is the variance of the prediction error $Y(s_0) - \hat Y(s_0)$ under the model. It is *not* the variance of $Y(s_0)$ itself. It quantifies uncertainty about the smooth spatial signal; the nugget adds an additional irreducible term if the target includes microscale variation.

### 5.3 Simple kriging (SK)

If the mean $\mu$ is known (or assumed zero after centering), the constraint $\sum_i \lambda_i = 1$ is dropped and the system reduces to $\Sigma \lambda = \sigma$, giving $\hat Y(s_0) = \lambda' Y$ with variance $C(0) - \lambda'\sigma$. Simple kriging is more efficient when the mean is truly known but is dangerous when it is not — an incorrect mean biases predictions.

### 5.4 Universal kriging (UK)

When the mean is a function of covariates or a polynomial trend, $E[Y(s)] = x(s)'\beta$, universal kriging (also called **kriging with a trend** or **regression kriging**) models the residual as an intrinsic stationary process. The predictor is $\hat Y(s_0) = x(s_0)'\hat\beta + \sum_i \lambda_i (Y_i - x(s_i)'\hat\beta)$, where $\hat\beta$ is estimated by generalized least squares (GLS) using the covariance structure. Universal kriging is the spatial analog of regression with correlated errors and is the basis of **regression kriging** in environmental applications.

### 5.5 Worked example: ordinary kriging on three collinear points

Suppose we observe $Y_1 = 10$ at $s_1 = 0$, $Y_2 = 14$ at $s_2 = 1$, $Y_3 = 11$ at $s_3 = 3$ on a line, with exponential variogram $\gamma(h) = 4(1 - e^{-h/2})$ (sill 4, range parameter 2). Covariance: $C(0) = 4$, $C(1) = 4e^{-1/2} \approx 2.426$, $C(2) = 4e^{-1} \approx 1.471$, $C(3) = 4e^{-3/2} \approx 0.893$.

Predict at $s_0 = 2$, which is distance 1 from $s_2$, distance 2 from $s_1$, distance 1 from $s_3$. The covariance vector is $\sigma = (C(2), C(1), C(1))' = (1.471, 2.426, 2.426)'$.

The covariance matrix:
$$\Sigma = \begin{pmatrix} 4 & 2.426 & 1.471 \\ 2.426 & 4 & 2.426 \\ 1.471 & 2.426 & 4 \end{pmatrix}.$$

Solving the OK system (with the constraint row) gives weights approximately $\lambda \approx (0.18, 0.55, 0.27)$ summing to 1. The prediction is $\hat Y(2) \approx 0.18(10) + 0.55(14) + 0.27(11) \approx 12.7$. The kriging variance is roughly $C(0) - \lambda'\sigma - \mu \approx 0.9$, giving a standard error of about 0.95. The point $s_0 = 2$ is close to $s_2 = 1$ (distance 1) and $s_3 = 3$ (distance 1), so it borrows heavily from both; the distant $s_1 = 0$ gets less weight. This illustrates the key property of kriging: weights depend on the *geometry* of the observation locations relative to the target, not just on the values.

### 5.6 Kriging variants compared

The three kriging variants differ in what is assumed about the mean and what is estimated:

| Variant | Mean assumption | Parameters estimated | When to use |
|---------|----------------|---------------------|-------------|
| Simple | $\mu$ known | none | Rare in practice; used when mean is externally known or after strong detrending |
| Ordinary | $\mu$ unknown constant | $\mu$ via Lagrange multiplier | Default for stationary data with no trend |
| Universal | $E[Y(s)] = x(s)'\beta$ | $\beta$ via GLS + residual variogram | Data with spatial trend or covariates |

The cost of estimating the mean is a slight increase in prediction variance — ordinary kriging is always at least as uncertain as simple kriging at the same location, and the difference is largest near the boundary of the observation region or where the data are sparse. Universal kriging adds further uncertainty through the estimated trend, but this is the honest price of not knowing the mean structure.

### 5.7 Kriging as BLUP and its connection to Gaussian processes

Kriging is the **best linear unbiased predictor** (BLUP) under the second-moment assumptions. If the process is Gaussian, the kriging predictor equals the **conditional mean** $E[Y(s_0) | Y]$ and the kriging variance equals the conditional variance — the full Bayesian posterior under a flat prior on $\mu$ (ordinary kriging) or known $\beta$ (simple kriging with GLS for universal kriging). This is the bridge to **Gaussian process regression** (GPR): kriging with a parametric covariance model is GPR with a restricted kernel family. Modern GP software (e.g., `geoR`, `gstat`, `GPy`, `scikit-learn`'s `GaussianProcessRegressor`) generalizes kriging to richer kernels and full likelihood-based hyperparameter estimation.

## 6. Cokriging and Multivariate Kriging

When multiple correlated variables are observed at the same or different locations, **cokriging** uses cross-covariances to improve prediction of each variable. The cokriging system extends the univariate one with block matrices for each variable's covariance and cross-covariance. Cokriging is most beneficial when a secondary variable (e.g., a cheap-to-measure proxy) is densely sampled and correlated with the primary variable of interest. The gains are largest when the primary variable is sparsely sampled; when both are equally dense, cokriging offers little over separate kriging.

## 7. Limitations and Practical Guidance

1. **Kriging is linear and second-moment.** It does not capture non-Gaussian features (skewness, threshold effects) unless transformed (e.g., log-transform for positive data) or replaced by **indicator kriging** / **disjunctive kriging** for categorical thresholds.
2. **The variogram is the weak link.** All kriging quality depends on the fitted variogram. Fit by eye *and* by weighted least squares; examine residuals; consider robust estimators for contaminated data.
3. **Stationarity is an assumption.** If the mean varies systematically (a trend), ordinary kriging is misspecified; use universal kriging or a spatial regression model.
4. **Nugget interpretation.** A large nugget relative to sill means the process is dominated by microscale variation and measurement error; predictions revert toward the mean quickly.
5. **Kriging variance is model-based.** It reflects the assumed covariance model, not model uncertainty. If the variogram is misestimated, the kriging variance is overconfident. Bootstrap or Bayesian hierarchical approaches propagate parameter uncertainty.

## 8. Conclusion / Synthesis

The variogram is the geostatistician's lens on spatial dependence: it measures how the expected squared difference between two observations grows with separation, collapsing the infinite-dimensional spatial process into a one-dimensional function. From it, parametric models (nugget, spherical, exponential, Gaussian, Matérn) provide valid covariance structures; from those, kriging delivers the best linear unbiased spatial predictor with a principled prediction variance. Ordinary kriging handles the unknown-constant-mean case; universal kriging handles trends; cokriging exploits multivariate information. Kriging is the spatial analog of best linear unbiased estimation and, under Gaussianity, coincides with Gaussian process regression — connecting classical geostatistics to modern machine learning. The chapter's central lesson is that spatial prediction is not interpolation by convenience but prediction under an explicit stochastic model, with uncertainty quantified by the model's own logic.

## Cross-References

- Chapter 49 (Spatial Data Structures, Spatial Randomness, and Measures of Spatial Autocorrelation; STAT-13-049)
- Chapter 51 (Spatial Regression, Gaussian Markov Random Fields, and Bayesian Spatial Models; STAT-13-051)
- Chapter 52 (Network Statistics: Random Graphs, ERGM, and Stochastic Block Models; STAT-13-052)
- Part XIII geostatistics chapters (conditional simulation, indicator kriging, Bayesian geostatistics, spatiotemporal models)
- Part II probability chapters on Gaussian processes and random fields (Part IV stochastic processes)

## References / Further Reading

- Cressie, N. (1993). *Statistics for Spatial Data*. Wiley.
- Chilès, J.-P., & Delfiner, P. (2012). *Geostatistics: Modeling Spatial Uncertainty* (2nd ed.). Wiley.
- Goovaerts, P. (1997). *Geostatistics for Natural Resources Evaluation*. Oxford.
- Matheron, G. (1963). *Principles of geostatistics*. Economic Geology, 58, 1246–1266.
- Diggle, P. J., & Ribeiro, P. J. (2007). *Model-based Geostatistics*. Springer.
- Stein, M. L. (1999). *Interpolation of Spatial Data: Some Theory for Kriging*. Springer.
- Wackernagel, H. (2003). *Multivariate Geostatistics* (3rd ed.). Springer.
- Rasmussen, C. E., & Williams, C. K. I. (2006). *Gaussian Processes for Machine Learning*. MIT Press.
