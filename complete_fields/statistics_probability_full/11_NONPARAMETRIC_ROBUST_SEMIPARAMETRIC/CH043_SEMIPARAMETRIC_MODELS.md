---
domain_id: STAT-11-043
title: Semiparametric Models and Estimating Equations
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p10-12
keywords: [semiparametric model, estimating equations, M-estimation, GEE, profile likelihood, partial likelihood, Cox model, tangent space, efficient score, influence function, asymptotic normality]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/11_NONPARAMETRIC_ROBUST_SEMIPARAMETRIC/CH043_SEMIPARAMETRIC_MODELS.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Semiparametric Models and Estimating Equations

## Abstract

This chapter develops the semiparametric framework that interpolates between fully parametric and fully nonparametric inference. We define semiparametric models, derive M-estimation and Z-estimation as the general class of estimating-equation methods (of which Chapter 042's M-estimators are a special case), establish asymptotic normality through influence functions and sandwich variance estimators, and treat the key semiparametric devices: profile likelihood, partial likelihood (Cox's proportional-hazards model, detailed in Chapter 045–046), generalized estimating equations (GEE) for clustered data, and the efficiency theory based on tangent spaces and efficient scores. The chapter shows how semiparametric methods achieve parametric rates ($\sqrt{n}$) for finite-dimensional parameters while leaving infinite-dimensional nuisance components unspecified.

## Keywords

semiparametric model, estimating equations, M-estimation, Z-estimation, GEE, profile likelihood, partial likelihood, Cox proportional hazards, tangent space, efficient score, influence function, asymptotic normality, sandwich estimator

## 1. What Is a Semiparametric Model?

A **semiparametric model** has the form $\{P_{\theta,\eta} : \theta \in \Theta \subset \mathbb{R}^k, \eta \in \mathcal{H}\}$ where $\theta$ is a finite-dimensional parameter of interest and $\eta$ is an infinite-dimensional nuisance parameter (a function, a distribution, a baseline hazard). Examples:

- **Cox proportional hazards**: hazard $\lambda(t|x) = \lambda_0(t)\exp(\beta'x)$—$\beta$ parametric, baseline hazard $\lambda_0$ nonparametric.
- **Partially linear model**: $Y = X\beta + g(Z) + \varepsilon$—$\beta$ parametric, $g$ nonparametric.
- **Single-index model**: $Y = g(X'\beta) + \varepsilon$—index $\beta$ parametric, link $g$ nonparametric.
- **Missing-data models**: outcome regression or propensity score nonparametric, treatment effect parametric.

The semiparametric program seeks estimators of $\theta$ that are $\sqrt{n}$-consistent and asymptotically normal *without* specifying $\eta$, under correct specification of the parts that matter. Efficiency is measured by the semiparametric Cramér–Rao bound derived from the tangent space (§6).

## 2. Estimating Equations: M- and Z-Estimation

The general framework: an estimator $\hat\theta$ solves an **estimating equation**

$$\sum_{i=1}^n \psi_\theta(X_i; \hat\eta) = 0,$$

where $\psi_\theta$ is a vector of estimating functions with $E[\psi_\theta(X;\eta_0)] = 0$ at the truth. Special cases:

- **Z-estimation**: any $\psi$ with the right expectation; robust and flexible.
- **M-estimation**: $\psi_\theta(x) = \nabla_\theta \rho_\theta(x)$ for a loss $\rho$; includes MLE ($\rho = -\log f$) and Chapter 042's robust estimators.
- **GMM** (generalized method of moments): overidentified systems solved by minimizing a quadratic form in the moment conditions.

Under regularity conditions (differentiability, uniform convergence, nonsingular derivative matrix $A = E[\partial \psi/\partial \theta']$, finite second moments), the estimator is consistent and asymptotically normal:

$$\sqrt{n}(\hat\theta - \theta_0) \xrightarrow{d} N\left(0,\ A^{-1} B (A^{-1})'\right), \quad B = E[\psi\psi'].$$

The **sandwich (Huber–White) variance estimator** $\hat A^{-1} \hat B \hat A^{-1}/n$ is consistent even when the working model is misspecified—the key to robust inference. When the model is correctly specified, $B = A$ reduces to the inverse Fisher information (information equality).

### 2.1 Worked example: mean estimation via estimating equations

For the mean $\mu$ of a possibly asymmetric distribution, the estimating equation $\sum (x_i - \mu) = 0$ gives the sample mean with variance $\hat\sigma^2/n$. For the median, $\sum \mathrm{sign}(x_i - m) = 0$ gives the sample median. Both are $\sqrt{n}$-consistent; the median has larger asymptotic variance under normality ($\pi/2$ times) but smaller under heavy tails—the estimating-equation framework makes the efficiency-robustness trade-off explicit.

## 3. Profile and Partial Likelihood

When the likelihood factorizes into a part depending on $(\theta,\eta)$ and a nuisance-only part, two devices apply:

- **Profile likelihood**: for fixed $\theta$, maximize over $\eta$ to get $\hat\eta(\theta)$; then maximize the profile likelihood $L_p(\theta) = L(\theta, \hat\eta(\theta))$. Inference on $\theta$ uses the profile likelihood ratio, which automatically accounts for nuisance estimation (Wilks-type results hold under conditions).
- **Partial likelihood** (Cox, 1972): when the full likelihood is intractable because the baseline hazard $\lambda_0(t)$ is an infinite-dimensional nuisance, factor the likelihood into a part involving only $\beta$ (the partial likelihood) and a baseline-hazard part. Maximizing the partial likelihood yields consistent, $\sqrt{n}$-asymptotically normal estimates of $\beta$ without ever specifying $\lambda_0$—the semiparametric miracle that made Cox regression the standard survival tool (Chapter 045–046).

Partial likelihood is also used in rank-based and matched case-control models where the conditioning removes the nuisance component.

## 4. Generalized Estimating Equations (GEE)

For **clustered or longitudinal data** (repeated measures on subjects), independence-based estimating equations ignore within-cluster correlation and lose efficiency. **GEE** (Liang & Zeger, 1986) extends estimating equations by specifying a working correlation structure $R(\alpha)$:

$$\sum_{i=1}^n D_i' V_i^{-1} (Y_i - \mu_i) = 0, \quad V_i = A_i^{1/2} R(\alpha) A_i^{1/2},$$

where $D_i = \partial\mu_i/\partial\beta$, $A_i$ the marginal variance, and $\alpha$ a correlation parameter estimated separately. The key property: **GEE is consistent for $\beta$ even if the working correlation is wrong**—only efficiency suffers; the sandwich variance estimator remains valid. Choices for $R$: independence, exchangeable, AR(1), unstructured. GEE is the standard tool for longitudinal/clustered regression when a full mixed-effects model (Part VIII) is too restrictive.

## 5. Semiparametric Efficiency: Tangent Spaces and Efficient Scores

The semiparametric Cramér–Rao bound: the asymptotic variance of any regular estimator of $\theta$ is bounded below by the variance of the **efficient influence function**, derived from the **tangent space** $\dot{\mathcal{P}}$—the closure in $L_2(P)$ of scores of parametric submodels.

- The **efficient score** for $\theta$ is the projection of the parametric score onto the orthogonal complement of the nuisance tangent space; estimators solving efficient-score equations achieve the bound.
- For the Cox model, the efficient score for $\beta$ involves the centered covariate $x - E[\cdot|\text{risk set}]$—this is why the partial likelihood is efficient.
- For the partially linear model, the efficient score involves the residual of $X$ on $Z$ and of $Y$ on $Z$ (the "partialling out" / Frisch–Waugh logic made semiparametric).

This theory (Bickel, Klaassen, Ritov, Wellner; van der Vaart) is the foundation of modern semiparametric inference and underlies the targeted-learning methods of Chapter 044.

## 6. Asymptotic Theory and Robustness

Regularity conditions for $\sqrt{n}$-asymptotic normality of Z/M-estimators: consistency of $\hat\eta$ at sufficient rate, differentiability of $\psi$ in $(\theta,\eta)$, $E[\psi]=0$ identification, nonsingular $A$, and a Donsker or entropy condition controlling the complexity of the nuisance class (this is where modern empirical-process theory enters—van der Vaart & Wellner). When the nuisance is estimated nonparametrically (kernel, sieve), the rates must satisfy $\|\hat\eta-\eta_0\| = o_p(n^{-1/4})$ for the parametric rate to survive—this rate condition is central to Chapter 044's double-robustness results.

## 7. Worked Example: Cox Partial Likelihood Preview

For survival data with hazard $\lambda(t|x) = \lambda_0(t)e^{\beta'x}$, the partial likelihood is

$$L_p(\beta) = \prod_{i: \delta_i=1} \frac{e^{\beta'x_i}}{\sum_{j \in R(t_i)} e^{\beta'x_j}},$$

where $R(t_i)$ is the risk set at event time $t_i$. Each factor is the probability that the observed event came from subject $i$ rather than any other at-risk subject—a conditional likelihood that eliminates $\lambda_0$. The score is $\sum_i \delta_i [x_i - \bar x_{R(t_i)}(\beta)]$ where $\bar x_{R}$ is the risk-set weighted mean covariate. This is an estimating equation of exactly the form above; its solution $\hat\beta$ is $\sqrt{n}$-consistent and asymptotically normal with sandwich-type variance. Full development—including hazard functions, censoring, and the baseline hazard estimator—appears in Chapters 045–046.

## 8. Practical Pitfalls

- **Model-dependence of efficiency**: the efficient score assumes correct specification of the parts that matter; misspecification of the parametric component can bias estimates even with flexible nuisance.
- **Nuisance estimation rate**: slow nonparametric nuisance rates ($\gg n^{-1/4}$) can destroy $\sqrt{n}$ inference unless orthogonalization (Chapter 044) is used.
- **Working correlation in GEE**: efficiency gains from correct $R(\alpha)$ can be large, but wrong $R$ still gives consistent $\beta$—a robustness property worth exploiting.
- **Partial likelihood requires no ties handling care**: discrete-time or tied event times need Breslow/Efron corrections.
- **Sandwich vs. model-based variance**: sandwich is safer under misspecification; model-based is more efficient under correct specification.

## 9. Extended Case Studies: From Estimating Equations to Efficient Estimation

The abstract theory becomes concrete through three canonical semiparametric problems that recur across the corpus.

### 9.1 The Partially Linear Model and Robinson's Partially Linear Estimator

Consider $Y_i = X_i\beta + g(Z_i) + \varepsilon_i$ with $E[\varepsilon_i \mid X_i, Z_i] = 0$, where $\beta$ is a finite-dimensional parameter of interest and $g$ an unknown smooth function of covariates $Z$. Direct estimation is impossible because $g$ is infinite-dimensional. The semiparametric solution is **Robinson's partially linear estimator** (Robinson 1988), which partials out $g$ by nonparametric regression:

1. Regress $Y$ on $Z$ nonparametrically: $\hat m_Y(Z) = E[Y \mid Z]$.
2. Regress $X$ on $Z$ nonparametrically: $\hat m_X(Z) = E[X \mid Z]$.
3. Estimate $\beta$ by OLS of the residualized outcome on residualized covariates:

$$\hat\beta_{PL} = \frac{\sum_i (Y_i - \hat m_Y(Z_i))(X_i - \hat m_X(Z_i))}{\sum_i (X_i - \hat m_X(Z_i))^2}.$$

Because $E[Y - m_Y(Z) \mid Z] = E[X - m_X(Z) \mid Z] = 0$ at the truth, the residuals are orthogonal to any function of $Z$, so the estimator is immune to the unknown $g$ — the same partialling-out logic that makes the efficient score in §5 proportional to the residual of $X$ on $Z$. Under smoothness conditions on $g$ and the regression functions, $\hat\beta_{PL}$ is $\sqrt{n}$-consistent and asymptotically normal *without* specifying $g$, with asymptotic variance equal to the semiparametric efficiency bound when the nonparametric regressions are estimated at rate $o_p(n^{-1/4})$. This estimator is the workhorse of semiparametric policy evaluation (Chapter 044) and of the "double machine learning" partialling-out approach in Chapter 020's high-dimensional setting.

### 9.2 GEE vs. Mixed Models vs. Marginal Models: A Decision Framework

Three frameworks handle clustered/longitudinal data, each making different assumptions:

| Feature | GEE (marginal) | Mixed-effects (conditional) | TMLE/targeted (semiparametric) |
|---------|---------------|------------------------------|--------------------------------|
| Target | Population-averaged effect | Subject-specific effect | Population-averaged causal effect |
| Correlation | Working $R(\alpha)$, misspecification-tolerant | Random effects induce correlation | Cluster-robust EIF |
| Consistency | Consistent under correct mean model regardless of $R$ | Requires correct random-effects distribution | Consistent under double robustness |
| Efficiency | Lower when $R$ wrong | Higher when model correct | Semiparametric bound |
| Missing data | Requires MCAR or weighted GEE | Likelihood-based MAR possible | Double-robust MAR |
| Interpretability | Marginal (population) | Conditional (subject) | Depends on estimand |

The choice is driven by the estimand: marginal effects ("what happens on average if everyone gets treatment") call for GEE or TMLE; subject-specific effects ("how does this patient's outcome change") call for mixed models. The conditional-vs-marginal distinction is nontrivial — for nonlinear link functions the two effects differ in magnitude and even direction, a point Chapter 044 develops for causal inference.

### 9.3 The Cox Model as the Semiparametric Paradigm

The Cox proportional hazards model $\lambda(t \mid x) = \lambda_0(t)e^{\beta'x}$ is the canonical semiparametric success: $\beta$ is a $p$-dimensional parameter of interest, $\lambda_0$ an infinite-dimensional nuisance, and the partial likelihood (§7) yields a $\sqrt{n}$-consistent, asymptotically normal, semiparametrically efficient estimator without ever specifying $\lambda_0$. The Breslow estimator $\hat\Lambda_0(t) = \sum_{t_j \le t} d_j / \sum_{l \in R(t_j)} e^{\hat\beta'x_l}$ then recovers the baseline cumulative hazard nonparametrically — a two-step estimator where the parametric part is efficient and the nonparametric part is consistent but slower. Chapter 046 develops the full machinery including ties, stratification, and time-varying covariates.

### 9.4 Worked example: GEE with exchangeable correlation

Suppose $n = 200$ patients, each with $m = 4$ repeated measurements of a binary outcome $Y_{ij}$ (e.g., hospitalization), modeled by a logistic GEE with logit link and covariates $X_{ij}$. The independence working correlation ($R = I$) gives consistent but inefficient estimates; the exchangeable working correlation

$$R(\alpha) = \begin{pmatrix} 1 & \alpha & \alpha & \alpha \\ \alpha & 1 & \alpha & \alpha \\ \alpha & \alpha & 1 & \alpha \\ \alpha & \alpha & \alpha & 1 \end{pmatrix}$$

with $\hat\alpha$ estimated from the residuals improves efficiency when within-patient correlation is positive — typical for repeated health outcomes. The GEE estimate $\hat\beta$ solves

$$\sum_i D_i' V_i^{-1}(Y_i - \mu_i) = 0, \quad \mu_{ij} = \mathrm{logit}^{-1}(x_{ij}'\beta),$$

where $V_i = A_i^{1/2}R(\hat\alpha)A_i^{1/2}$ with $A_i = \mathrm{diag}(\mu_{ij}(1-\mu_{ij}))$. The sandwich variance uses the empirical cluster covariance $\hat C_i = (Y_i - \hat\mu_i)(Y_i - \hat\mu_i)'$ — adapting to the true correlation structure regardless of the working $R$. If the exchangeable assumption is wrong (e.g., correlation decays over time), an AR(1) or unstructured $R$ may be more efficient, but consistency is preserved either way. This robustness-efficiency trade-off is the defining feature of GEE.

## 10. Failure Modes, Limitations, and Open Problems

Semiparametric methods are powerful but not assumption-free. The principal failure modes:

- **Nuisance rate violation.** If the nuisance estimate converges slower than $o_p(n^{-1/4})$, the parametric rate for $\theta$ can degrade or vanish entirely. This occurs in high-dimensional settings, rough function classes, or when the nuisance is estimated by methods with slow rates (Chapter 044's orthogonalization is the remedy).
- **Model-dependent efficiency.** The semiparametric Cramér–Rao bound presumes the parametric component is correctly specified; misspecifying the link function or the parametric form can bias $\theta$ even with a flexible nuisance. The efficient score is efficient *within* the model, not robust to it.
- **Curse of dimensionality in nuisances.** Nonparametric nuisance estimation in moderate-to-high dimensions is slow; the $o_p(n^{-1/4})$ condition becomes demanding. Double/debiased machine learning (Chapter 044, Part XX) addresses this by combining orthogonalization with cross-fitting.
- **Curse of non-identifiability.** Some semiparametric functionals are not pathwise differentiable — their efficient influence function does not exist, and $\sqrt{n}$-inference is impossible without additional smoothing or shape restrictions (e.g., the nonparametric maximum likelihood estimator in certain missing-data problems is $n^{1/3}$-consistent, not $\sqrt{n}$).
- **Open problems.** Sharp conditions for when the parametric rate survives under estimated nuisances; inference under non-regular (non-differentiable) functionals; semiparametric efficiency under shape constraints; and the interface between semiparametric efficiency and modern deep-learning-based nuisance estimation remain active research areas.

## 11. Derivations, Technical Details, and Further Extensions

### 11.1 Derivation of the Sandwich Variance for Z-Estimators

The asymptotic normality result of §2 deserves a closer look because the sandwich formula is the workhorse of applied semiparametric inference. Let $\hat\theta$ solve $\sum_i \psi_{\hat\theta}(X_i) = 0$ with $E[\psi_{\theta_0}(X)] = 0$ at the truth. A Taylor expansion of the estimating equation around $\theta_0$ gives

$$0 = \frac{1}{\sqrt{n}}\sum_i \psi_{\theta_0}(X_i) + \left(\frac{1}{n}\sum_i \frac{\partial \psi_{\theta_0}}{\partial \theta'}(X_i)\right)\sqrt{n}(\hat\theta - \theta_0) + o_p(1).$$

By the LLN, the middle term converges to $A = E[\partial\psi/\partial\theta']$; by the CLT, the first term is asymptotically $N(0, B)$ with $B = E[\psi\psi']$. Solving for $\sqrt{n}(\hat\theta - \theta_0)$ yields the stated limit with variance $A^{-1}BA^{-1'}$. The **information equality** $B = A$ holds when the model is correctly specified and $\psi$ is the score — in which case the sandwich collapses to the inverse Fisher information. Under misspecification, $B \neq A$ and the sandwich is essential for valid inference.

### 11.2 The Efficient Score for the Cox Model: A Derivation Sketch

For the Cox model, the efficient score for $\beta$ is obtained by projecting the parametric score onto the orthogonal complement of the nuisance tangent space (generated by variations of $\lambda_0$). The result is

$$U_{\mathrm{eff}}(\beta) = \sum_i \delta_i \left\{X_i - \frac{\sum_{j \in R(t_i)} X_j e^{\beta'X_j}}{\sum_{j \in R(t_i)} e^{\beta'X_j}}\right\},$$

which is exactly the partial-likelihood score. The risk-set weighted mean $\bar X_R(\beta)$ is the projection of $X_i$ onto the nuisance tangent space — the same covariate-centering that appears in Chapter 044's AIPW augmentation. This derivation shows why partial likelihood is efficient: it automatically implements the orthogonalization that Chapter 044 makes explicit.

### 11.3 GEE: Working Correlation in Detail

For clustered data with $m_i$ observations per cluster $i$, the GEE is

$$\sum_i D_i' V_i^{-1}(Y_i - \mu_i) = 0, \quad V_i = A_i^{1/2} R_i(\alpha) A_i^{1/2},$$

where $D_i = \partial\mu_i/\partial\beta$, $A_i = \mathrm{diag}(\mathrm{Var}(Y_{ij}))$, and $R_i(\alpha)$ is the working correlation matrix. The sandwich variance estimator is

$$\hat V(\hat\beta) = \left(\sum_i D_i' \hat V_i^{-1} D_i\right)^{-1} \left(\sum_i D_i' \hat V_i^{-1} \hat C_i \hat V_i^{-1} D_i\right) \left(\sum_i D_i' \hat V_i^{-1} D_i\right)^{-1},$$

where $\hat C_i$ is the empirical covariance of cluster $i$'s residuals. The middle term uses the *empirical* cluster covariance, not the working $R_i$ — this is why GEE is consistent under correlation misspecification: the working correlation affects only efficiency, while the sandwich variance adapts to the true correlation.

### 11.4 Extensions: Quantile Regression, M-Quantiles, and Beyond

Semiparametric estimating equations extend far beyond mean regression:

- **Quantile regression** (Koenker–Bassett): minimizes $\sum_i \rho_\tau(y_i - x_i'\beta)$ for the check loss $\rho_\tau(u) = u(\tau - \mathbf{1}\{u<0\})$; the estimating equation is $\sum_i x_i (\tau - \mathbf{1}\{y_i < x_i'\beta\}) = 0$. Asymptotic normality follows from the estimating-equation framework with $A = E[f(0|x)x x']$ involving the conditional density at the quantile.
- **M-quantile regression** generalizes to expectiles and other functionals.
- **Generalized method of moments (GMM)**: overidentified estimating equations solved by minimizing a quadratic form; the efficient GMM weight matrix is the inverse of the moment covariance — the same sandwich logic.
- **Empirical likelihood**: nonparametric likelihood ratio for estimating equations; avoids distributional assumptions entirely.

### 11.5 Sieve Estimation and Series Estimators

When the nuisance function $\eta$ is infinite-dimensional, a **sieve** approximates it by a finite-dimensional space that grows with $n$: $\eta \in \{\sum_{j=1}^{J_n} \alpha_j b_j : \alpha \in \mathbb{R}^{J_n}\}$ for basis functions $b_j$ (splines, wavelets, polynomials). The sieve MLE maximizes the likelihood over $(\theta, \alpha)$ jointly; under conditions on the sieve dimension ($J_n \to \infty$ slowly enough), the estimator achieves the semiparametric efficiency bound. Sieve methods bridge parametric and nonparametric estimation — the basis functions provide the approximation, the likelihood provides the estimation, and the theory provides the rates.

### 11.6 Empirical Likelihood: A Nonparametric Alternative

**Empirical likelihood** (Owen) replaces the parametric likelihood with a nonparametric likelihood over the data: maximize $\prod_i p_i$ subject to $\sum_i p_i = 1$ and the estimating equations $\sum_i p_i \psi(X_i;\theta) = 0$. The resulting estimator is asymptotically equivalent to the Z-estimator but avoids distributional assumptions and provides likelihood-ratio-type inference. Empirical likelihood is particularly useful for semiparametric models where the likelihood is intractable — it works directly with estimating equations.

## 12. Conclusion / Synthesis

Semiparametric models achieve the best of both worlds: parametric rates for the parameters of interest while leaving nuisance structure unspecified. Estimating equations provide the unifying estimation framework; profile and partial likelihood handle nuisance parameters; GEE extends to clustered data with robust consistency; tangent-space theory characterizes efficiency. This framework is the mathematical backbone of modern causal inference (Chapter 044), survival analysis (Chapters 045–046), and missing-data methods (Part XIX). The next chapter applies it to doubly robust estimation and targeted learning.

## Cross-References

- Chapter 041 (Nonparametric Inference; STAT-11-041)
- Chapter 042 (Robust Estimation; STAT-11-042)
- Chapter 044 (Targeted Learning, Double Robustness; STAT-11-044)
- Chapter 045–046 (Survival Analysis; STAT-12-045/046) — Cox partial likelihood in full
- Part VI Statistical Inference: M-estimation and asymptotic theory foundations
- Part XIX Missing/Measurement: semiparametric missing-data methods

## References / Further Reading

- van der Vaart, A. W. (1998). *Asymptotic Statistics*. Cambridge University Press.
- van der Vaart, A. W., & Wellner, J. A. (1996). *Weak Convergence and Empirical Processes*. Springer.
- Bickel, P. J., Klaassen, C. A. J., Ritov, Y., & Wellner, J. A. (1993). *Efficient and Adaptive Estimation for Semiparametric Models*. Johns Hopkins University Press.
- Tsiatis, A. A. (2006). *Semiparametric Theory and Missing Data*. Springer.
- Liang, K.-Y., & Zeger, S. L. (1986). Longitudinal data analysis using generalized linear models. *Biometrika*, 73(1), 13–22.
- Cox, D. R. (1972). Regression models and life-tables. *Journal of the Royal Statistical Society B*, 34(2), 187–220.
- Newey, W. K., & McFadden, D. (1994). Large sample estimation and hypothesis testing. In *Handbook of Econometrics*, Vol. IV.
