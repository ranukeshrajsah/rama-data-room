---
id: regression
title: "Regression: Linear Models, Regularization, and Advanced Methods"
domain: machine_learning
subdomain: supervised
abstract: "A treatise on regression analysis: linear models (OLS, ridge, lasso, elastic net), generalized linear models, nonparametric regression, robust regression, and evaluation metrics for continuous prediction."
keywords: ["regression", "linear regression", "ridge", "lasso", "GLM", "robust regression", "regularization"]
agent: agent_ai_ml
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Hastie, T., Tibshirani, R., & Friedman, J. (2009). The Elements of Statistical Learning, 2nd ed. Springer."
  - "James, G. et al. (2021). An Introduction to Statistical Learning, 2nd ed. Springer."
evidence_class: widely_accepted_practice
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/26_MACHINE_LEARNING/07_regression.md
document_type: document
last_reviewed: 2026-11-25
---

# Regression






## Problem formulation

Regression predicts continuous target `y ∈ ℝ` from input `x`. The goal is to learn `f(x)` minimizing prediction error. Key assumptions vary by method: linearity, independence, homoscedasticity, normality of errors.

### Loss functions

- **Squared error (L2)**: `L = (y - ŷ)²` — standard, leads to conditional mean `E[Y|X]`, sensitive to outliers.
- **Absolute error (L1)**: `L = |y - ŷ|` — leads to conditional median, more robust.
- **Huber loss**: quadratic for small errors, linear for large — robust compromise.
- **Quantile loss**: for predicting quantiles, not just mean/median.

## Linear regression

### Ordinary least squares (OLS)

Minimize `Σ(y_i - w^Tx_i)²`. Closed-form: `ŵ = (X^TX)^{-1}X^Ty`. Assumptions: linearity, independence of errors, homoscedasticity, normally distributed errors (for inference, not prediction). Sensitive to outliers and multicollinearity.

### Ridge regression (L2 regularization)

Adds penalty `λ||w||²`: `min Σ(y_i - w^Tx_i)² + λ||w||²`. Closed-form: `ŵ = (X^TX + λI)^{-1}X^Ty`. Shrinks coefficients toward zero, handles multicollinearity, reduces variance at cost of bias. λ controls bias-variance tradeoff; chosen by cross-validation.

### Lasso regression (L1 regularization)

Adds penalty `λ||w||₁`: produces sparse solutions (some coefficients exactly zero). Feature selection built-in. λ path gives nested models. Computed via coordinate descent or LARS.

### Elastic net

Combines L1 and L2: `λ₁||w||₁ + λ₂||w||²`. Handles correlated features better than lasso (which picks one arbitrarily). Group lasso extends to grouped features.

### Bayesian linear regression

Places prior on weights `w ~ N(0, α^{-1}I)`, likelihood `y ~ N(Xw, β^{-1}I)`. Posterior is Gaussian; provides uncertainty estimates. Equivalent to ridge with specific λ. Evidence approximation for hyperparameter selection.

## Generalized linear models (GLMs)

Extend linear regression to non-Gaussian outcomes via link function:

```
g(E[Y|X]) = w^TX
```

- **Logistic regression**: binomial outcome, logit link — classification.
- **Poisson regression**: count data, log link.
- **Gamma regression**: positive continuous (e.g., insurance claims), log link.
- **Tweedie**: compound Poisson-gamma for zero-inflated continuous.

GLMs handle non-normal errors, heteroscedasticity, and provide interpretable coefficients. Fit by maximum likelihood via IRLS.

## Nonparametric regression

### Local methods

- **Kernel regression**: weighted average of nearby points, weights from kernel function.
- **k-NN regression**: average of k nearest neighbors' targets.
- **Local polynomial regression**: fit polynomial locally, weighted by distance.

### Spline methods

- **Regression splines**: piecewise polynomials with knots; B-spline basis.
- **Smoothing splines**: minimize `Σ(y_i - f(x_i))² + λ∫f''(x)²dx` — balance fit and smoothness.
- **GAMs** (Generalized Additive Models): `g(E[Y]) = β₀ + Σ f_j(x_j)` — additive nonparametric terms; interpretable and flexible.

### Tree-based regression

- **Regression trees**: recursive partitioning minimizing MSE; leaf nodes predict mean.
- **Random forests**: bagged trees with random feature subsets.
- **Gradient boosting**: sequential trees fitting residuals; XGBoost, LightGBM, CatBoost.

### Kernel methods

- **Kernel ridge regression**: `f(x) = Σ α_i K(x, x_i)` where α solves `(K + λI)α = y`. Nonparametric, handles nonlinear via kernel choice.
- **Gaussian process regression**: Bayesian nonparametric; `f ~ GP(μ, k)`; provides predictive mean and variance. Scales poorly (`O(n³)`) but excellent for small datasets with uncertainty needs.

## Robust regression

Standard regression assumes Gaussian errors; outliers can dominate. Robust methods:

- **M-estimators**: minimize `Σρ(y_i - w^Tx_i)` where ρ is robust loss (Huber, Tukey biweight).
- **Least absolute deviations (LAD)**: L1 loss, median regression.
- **RANSAC**: iteratively fit model to random subsets, keep best consensus set — good for gross outliers.
- **Theil-Sen estimator**: median of pairwise slopes — robust for simple regression.

## Evaluation metrics

- **MSE**: `Σ(y_i - ŷ_i)²/n` — standard, sensitive to outliers.
- **RMSE**: `√MSE` — same units as y.
- **MAE**: `Σ|y_i - ŷ_i|/n` — robust, corresponds to median.
- **R²**: `1 - SS_res/SS_tot` — proportion of variance explained; can be negative for poor models.
- **Adjusted R²**: penalizes for number of predictors.
- **MAPE**: mean absolute percentage error — scale-independent but undefined at y=0.
- **Quantile losses**: for interval predictions.

## Diagnostics

- **Residual plots**: check for patterns (nonlinearity, heteroscedasticity, outliers).
- **Q-Q plot**: normality of residuals.
- **Leverage and influence**: identify influential points.
- **VIF** (variance inflation factor): detect multicollinearity.
- **Breusch-Pagan test**: heteroscedasticity detection.

## Practical considerations

### Feature engineering

- Polynomial features for nonlinearity.
- Interaction terms.
- Transformations: log for skewed targets, Box-Cox for normality.
- Categorical encoding: one-hot, ordinal, target encoding.

### Model selection

- Cross-validation for hyperparameter tuning (λ for ridge/lasso).
- AIC/BIC for model complexity tradeoff.
- Compare linear vs. nonparametric based on bias-variance and interpretability needs.

### Interpretability

Linear models provide interpretable coefficients: `∂ŷ/∂x_j = w_j` — change in prediction per unit change in feature. GAMs provide partial dependence plots. Tree ensembles require SHAP/LIME for interpretation.

## References within the treatise

Hastie, Tibshirani & Friedman (2009); James et al. (2021); McCullagh & Nelder (1989) for GLMs; Hoerl & Kennard (1970) ridge; Tibshirani (1996) lasso.

## OLS derivation and normal equations

Ordinary least squares minimizes the residual sum of squares:

```
minimize_w  RSS(w) = Σ_i (y_i − w^T x_i)² = ||y − Xw||²
```

In matrix form, `RSS(w) = (y − Xw)^T(y − Xw)`. Setting the gradient to zero:

```
∇_w RSS = −2X^T(y − Xw) = 0
X^TXw = X^Ty
ŵ = (X^TX)^{−1} X^Ty    ← normal equations
```

The solution exists uniquely iff `X^TX` is invertible, i.e., `X` has full column rank — no feature is an exact linear combination of others. When `p > n` (more features than samples), `X^TX` is singular and infinitely many `w` achieve zero training error; regularization or dimensionality reduction becomes mandatory.

**Geometric view:** OLS finds the orthogonal projection of `y` onto the column space of `X` — `ŷ = Xŵ = Hy` where `H = X(X^TX)^{−1}X^T` is the **hat matrix**. Residuals `e = y − ŷ` are orthogonal to the column space: `X^Te = 0`. This means residuals sum to zero (when intercept included) and are uncorrelated with fitted values on the training data.

## Worked example: simple linear regression by hand

Data: `(x, y) = {(1, 2), (2, 4), (3, 5), (4, 4), (5, 7)}`. Fit `y = a + bx`.

`n = 5`, `Σx = 15`, `Σy = 22`, `Σxy = 1·2 + 2·4 + 3·5 + 4·4 + 5·7 = 2+8+15+16+35 = 76`, `Σx² = 1+4+9+16+25 = 55`.

```
b = (nΣxy − ΣxΣy) / (nΣx² − (Σx)²) = (5·76 − 15·22) / (5·55 − 225) = (380−330)/(275−225) = 50/50 = 1.0
a = (Σy − bΣx)/n = (22 − 15)/5 = 1.4
```

So `ŷ = 1.4 + 1.0·x`. Predictions: `x=1→2.4` (resid −0.4), `x=2→3.4` (resid +0.6), `x=3→4.4` (resid +0.6), `x=4→5.4` (resid −1.4), `x=5→6.4` (resid +0.6). Sum of residuals ≈ 0 ✓ (rounding). `SSE = 0.16+0.36+0.36+1.96+0.36 = 3.2`, `SST = Σ(y − ȳ)² = (2−4.4)²+(4−4.4)²+(5−4.4)²+(4−4.4)²+(7−4.4)² = 5.76+0.16+0.36+0.16+6.76 = 13.2`. `R² = 1 − 3.2/13.2 ≈ 0.758`.

## Ridge and lasso paths

**Ridge** shrinks all coefficients smoothly toward zero; as `λ → ∞`, `ŵ → 0`. The path is continuous and differentiable in `λ`.

**Lasso** performs soft-thresholding: for orthogonal features, the solution is `ŵ_j = sign(z_j)·max(|z_j| − λ, 0)` where `z_j` is the OLS estimate — coefficients below `λ` become exactly zero. This produces sparsity: at some `λ`, feature `j` drops out entirely. The lasso path is piecewise linear with knots where variables enter/exit — computable efficiently via **LARS** (least angle regression).

**Elastic net** interpolates; when features are correlated, lasso tends to pick one arbitrarily while elastic net distributes weight — more stable selection.

## GLM derivation: logistic regression as GLM

GLMs assume `Y ~ ExponentialFamily(μ)` with `g(μ) = w^Tx`. For binary `Y`, the Bernoulli distribution with logit link gives logistic regression. The log-likelihood:

```
ℓ(w) = Σ_i [y_i w^Tx_i − log(1 + e^{w^Tx_i})]
```

Maximized via **IRLS** (iteratively reweighted least squares): each iteration is a weighted least-squares problem with weights `p_i(1−p_i)` — observations near `p=0.5` get high weight (informative), confident predictions get low weight.

**Poisson regression**: `Y ~ Poisson(μ)`, `log μ = w^Tx` — for count data. Variance equals mean (equidispersion); overdispersion requires negative binomial.

**Gamma regression**: `Y ~ Gamma`, `log μ = w^Tx` — for positive continuous data like insurance claims.

## Quantile regression

Instead of predicting the mean, predict the `τ`-th quantile by minimizing the **pinball loss**:

```
L_τ(y, ŷ) = max(τ(y−ŷ), (τ−1)(y−ŷ))
```

For `τ = 0.5` this reduces to absolute error (median regression). Advantages: robust to outliers, provides prediction intervals (fit `τ = 0.05` and `τ = 0.95` for a 90% interval), no distributional assumptions. Computed via linear programming — slower than least squares but tractable.

## Diagnostics and residual analysis

Residual plots reveal model misspecification:

- **vs. fitted values**: funnel shape → heteroscedasticity; curvature → nonlinearity missed.
- **vs. each predictor**: patterns indicate missing nonlinear terms or interactions.
- **Q-Q plot**: heavy tails → outliers or wrong error distribution; skew → transformation needed.
- **Leverage**: `h_ii = x_i^T(X^TX)^{−1}x_i` — points far from centroid in feature space; high leverage + large residual = influential point.
- **Cook's distance**: `D_i = (e_i²/(p·MSE))·(h_ii/(1−h_ii)²)` — combines leverage and residual size; `D_i > 4/n` warrants inspection.

## Exercises

1. **Normal equations.** For `X = [[1,1],[1,2],[1,3]]`, `y = [1,2,2]`, compute `X^TX`, `X^Ty`, and `ŵ` by hand.

2. **Ridge path.** Using the same data, compute `ŵ` for `λ = 1` and `λ = 10`. Describe the shrinkage direction.

3. **R² interpretation.** A model has `R² = 0.3` on test data. Is this good? What additional information do you need to judge?

4. **Quantile regression.** Fit quantile regression at `τ = 0.1, 0.5, 0.9` to a skewed dataset; sketch the three prediction curves and explain how they differ from mean regression.

5. **Diagnostics.** Given residual plots showing (a) funnel shape vs. fitted, (b) U-shape vs. predictor, (c) two extreme outliers — diagnose each and propose a fix.

6. **GLM selection.** For each outcome type choose the GLM: (a) website visit counts per day, (b) hospital stay duration in days, (c) proportion of claims approved out of 100 applications.

## Robust regression in detail

Standard OLS is sensitive to outliers because squared loss grows quadratically — a single point with residual 100 contributes 10,000 to the loss. Robust methods bound the influence of large residuals.

**M-estimators** minimize `Σ ρ(r_i)` where `ρ` is a robust loss:

- **Huber**: `ρ(r) = r²/2` for `|r| ≤ δ`, `δ|r| − δ²/2` otherwise — quadratic near zero (efficient for Gaussian noise), linear for large residuals (bounded influence).
- **Tukey biweight**: `ρ(r) = (c²/6)(1 − (1 − (r/c)²)³)` for `|r| < c`, constant beyond — completely rejects outliers beyond threshold `c`.
- **Cauchy/Lorentzian**: `ρ(r) = (c²/2) log(1 + (r/c)²)` — heavy-tailed, very robust.

Solved by **IRLS**: iteratively reweighted least squares where each observation gets weight `w_i = ψ(r_i)/r_i` with `ψ = ρ'`.

**Breakdown point**: the fraction of outliers an estimator can tolerate before producing arbitrarily bad estimates. OLS has breakdown point 0 (a single outlier can destroy it); median-based estimators (LAD, Theil-Sen) have ~0.5; M-estimators depend on tuning constant.

## Spline regression derivation

Regression splines approximate `f(x)` as a linear combination of basis functions:

```
f(x) = Σ_{j=1}^{K} β_j B_j(x)
```

where `B_j` are **B-spline basis functions** — piecewise polynomials that are locally supported (each `B_j` is nonzero only on a few adjacent intervals between **knots**). This gives:

- **Locality**: changing `β_j` affects `f` only near knot `j` — stable, interpretable.
- **Smoothness**: B-splines are `d−1` times differentiable for degree-`d` pieces.
- **Computational efficiency**: fitting reduces to OLS on the basis matrix `B` — `β̂ = (B^TB)^{−1}B^Ty`.

**Knot placement**: quantile knots (equal data per interval) are robust; more knots = more flexibility = higher variance. Selected by CV or penalized criteria.

**Smoothing splines** take a different approach: minimize

```
Σ_i (y_i − f(x_i))² + λ ∫ (f''(x))² dx
```

The penalty on the second derivative enforces smoothness; `λ` controls the fit-smoothness tradeoff. Solution is a natural cubic spline with knots at every data point — computationally intensive (`O(n)`) but avoids knot placement.

**GAMs** extend to additive models: `g(E[Y]) = β_0 + Σ_j f_j(x_j)` where each `f_j` is a smooth univariate function (typically a spline). Fitted by backfitting: cyclically update each `f_j` holding others fixed. GAMs provide interpretable partial dependence plots while capturing nonlinearities — a middle ground between linear models and black-box methods.

## Kernel ridge regression derivation

Kernel ridge regression finds `f` in an RKHS minimizing:

```
minimize_f  Σ_i (y_i − f(x_i))² + λ ||f||²_H
```

By the representer theorem, the solution has form `f(x) = Σ_i α_i K(x_i, x)`. Substituting and minimizing over `α`:

```
(K + λI)α = y    →    α = (K + λI)^{−1} y
f(x) = k(x)^T (K + λI)^{−1} y
```

where `k(x) = [K(x_1,x), ..., K(x_n,x)]^T`. This is exactly ridge regression in feature space — the kernel trick makes it computable without explicit features. For Gaussian kernel, `f` is a smooth interpolant; for linear kernel, it reduces to ordinary ridge.

**Connection to Gaussian processes**: kernel ridge is the posterior mean of GP regression with Gaussian noise — GP adds the posterior variance `k(x,x) − k(x)^T(K + σ²I)^{−1}k(x)` for uncertainty quantification.

## Bias-variance for regression methods

| Method | Bias | Variance | Data needs | Interpretability |
|---|---|---|---|---|
| OLS | High if nonlinear | Low | Small | High (coefficients) |
| Ridge/Lasso | Medium (shrinkage) | Lower than OLS | Small-medium | Medium (sparse for lasso) |
| Splines/GAM | Low (flexible) | Medium | Medium | Medium (partial plots) |
| k-NN/kernel | Low | High in high-dim | Large | Low |
| Trees/GBM | Low | Medium | Medium-large | Low-medium (SHAP) |
| GP regression | Depends on kernel | Low (Bayesian) | Small | Medium (kernel choice) |

## Practical workflow

1. **Explore**: scatter plots, correlations, distribution of `y` (skewed? heteroscedastic?).
2. **Baseline**: mean/median predictor; simple linear model.
3. **Preprocess**: transform skewed `y` (log), standardize features for penalized methods.
4. **Model**: start linear; add nonlinear terms (splines, interactions) if residual plots demand.
5. **Validate**: CV for hyperparameters (`λ`, knots); check residual diagnostics.
6. **Evaluate**: report RMSE/MAE/R² on held-out test; prediction intervals if needed.

## Exercises (continued)

7. **Hat matrix.** For a simple regression with intercept, show that `H` is symmetric and idempotent (`H² = H`), and interpret `h_ii` as the leverage of point `i`.

8. **Lasso thresholding.** For orthogonal design with OLS estimates `ẑ = (3, 1, −2)` and `λ = 1.5`, compute the lasso solution and identify which features are selected.

9. **GAM backfitting.** Describe one iteration of backfitting for `f(x) = f_1(x_1) + f_2(x_2)` on a small dataset; explain why cyclic updates converge.

10. **Kernel ridge vs. GP.** Explain the relationship between kernel ridge regression and GP regression posterior mean; what does GP add?

11. **Spline knots.** For `n = 1000` data points, how many knots would you place for a cubic regression spline, and how would you choose their locations?

## Model selection criteria

Choosing model complexity involves a bias-variance tradeoff. Three approaches:

**AIC** (Akaike Information Criterion): `AIC = −2·logLik + 2p` where `p` = number of parameters. Rewards fit, penalizes complexity. Asymptotically equivalent to leave-one-out CV for regular models. Tends to select larger models.

**BIC** (Bayesian Information Criterion): `BIC = −2·logLik + p·log(n)`. Stronger complexity penalty; consistent — selects the true model as `n → ∞` if it's in the candidate set.

**Cross-validation**: directly estimates prediction error; more reliable for prediction-focused tasks but doesn't identify "the true model" — it finds the best predictor.

**Adjusted R²**: `1 − (1−R²)(n−1)/(n−p−1)` — penalizes added predictors; only valid for nested linear models with Gaussian errors.

## Prediction intervals

Point predictions `ŷ` are insufficient for decision-making; prediction intervals quantify uncertainty:

```
ŷ ± t_{α/2, n−p} · σ̂ · √(1 + x_0^T(X^TX)^{−1}x_0)
```

where `σ̂² = SSE/(n−p)` estimates error variance, `t` is the t-distribution critical value, and the `x_0^T(X^TX)^{−1}x_0` term accounts for estimation uncertainty (larger for points far from training data centroid). The `1 +` inside the square root distinguishes prediction intervals (new observation) from confidence intervals (mean response).

For heteroscedastic data or nonlinear models, bootstrap prediction intervals or quantile regression provide alternatives.

## Bias-variance derivation for regression

For squared-error loss, the expected prediction error at `x` decomposes:

```
E[(y − f̂(x))²] = (f(x) − E[f̂(x)])² + Var(f̂(x)) + σ²
```

For OLS with `p` predictors and `n` samples under homoscedastic Gaussian errors, the variance term is `σ²·p/n` — each additional predictor adds `σ²/n` to expected variance. This explains why adjusted R² penalizes `p`: adding useless predictors increases variance without reducing bias.

For ridge regression, effective degrees of freedom `df(λ) = Σ_j d_j²/(d_j² + λ)` replaces `p` — regularization reduces effective model complexity, trading a controlled bias increase for variance reduction.

## Common pitfalls

- **Omitted variable bias**: omitting a confounder correlated with both `x` and `y` biases `ŵ` — not a prediction problem but an inference problem.
- **Extrapolation**: linear models predict wildly outside training range; splines/trees behave differently but all fail under true distribution shift.
- **Heteroscedasticity**: OLS remains unbiased but inefficient; use WLS or robust SEs for inference.
- **Transformations**: log-transforming `y` changes the target — predictions are on log scale; back-transform with bias correction (`exp(ŷ + σ²/2)` for lognormal).
- **Multicollinearity**: doesn't bias OLS but inflates variance; ridge or PCA regression stabilizes.
- **Overfitting with many predictors**: `p` approaching `n` makes `X^TX` ill-conditioned; regularization or feature selection is essential.
- **Nonlinear relationships missed**: residual plots are the diagnostic; add polynomial terms, splines, or interactions.
- **Data leakage in preprocessing**: fitting scalers/encoders on all data before splitting inflates validation scores — always fit inside CV folds.
- **Ignoring uncertainty**: reporting only point predictions without intervals understates risk; use prediction intervals or quantile regression for decision-making.
- **Treating R² as the goal**: maximizing R² on test data invites overfitting to the test set; use CV estimates for model selection and reserve test for final unbiased evaluation.
