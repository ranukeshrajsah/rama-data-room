---
domain_id: STAT-19-074
title: Multiple Imputation, Joint Modeling, and Sensitivity Analysis
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p19-21
keywords: [multiple imputation, MI, joint modeling, FCS, MICE, data augmentation, EM algorithm, Rubin's rules, sensitivity analysis, monotone missingness, nonignorable missingness]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/19_MISSING_DATA_MEASUREMENT_QUALITY/CH074_MULTIPLE_IMPUTATION_JOINT_MODELING.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Multiple Imputation, Joint Modeling, and Sensitivity Analysis

## Abstract

This chapter develops the principal algorithmic machinery for inference under the missing-at-random assumption: the EM algorithm for maximum likelihood on the observed-data likelihood, joint modeling of the complete-data distribution, and multiple imputation—including its Bayesian justification via data augmentation, the fully conditional specification (FCS/MICE) approach, and Rubin's combining rules. We derive why imputing once and treating imputed values as real understates uncertainty, prove that proper multiple imputation restores valid frequentist inference, and give worked examples including a bivariate-normal imputation calculation. We then treat sensitivity analysis for nonignorable (MNAR) missingness via pattern-mixture and selection-model tilting, with concrete δ-parameterization methods. The chapter assumes the mechanism taxonomy of Chapter 073.

## Keywords

multiple imputation, MI, joint modeling, FCS, MICE, data augmentation, EM algorithm, Rubin's rules, sensitivity analysis, monotone missingness, nonignorable missingness

## 1. Why Single Imputation Fails

The simplest fix for missing data—fill in a plausible value and analyze as if complete—fails on two counts. First, a single imputed value is treated as if it were observed, so the analysis ignores imputation uncertainty: standard errors are too small, $p$-values too small, and confidence intervals too narrow. Second, even the point estimate can be biased if the imputation model is wrong, because the completed dataset is analyzed under a model inconsistent with how the data were generated. Multiple imputation solves the first problem by drawing several plausible completions and combining the results; correct specification of the imputation model remains essential for the second. [ESTABLISHED]

## 2. Multiple Imputation: Framework and Rubin's Rules

Multiple imputation proceeds in three stages:

1. **Imputation**: draw $M$ ($M \approx 20$–$100$; $M=5$–$10$ suffices for low missingness fractions) completed datasets $Y^{(1)}, \dots, Y^{(M)}$ from the posterior predictive distribution of the missing values given the observed data under an imputation model.
2. **Analysis**: apply the complete-data analysis (regression, $t$-test, survival model) separately to each imputed dataset, obtaining estimates $\hat\theta^{(m)}$ and variance estimates $\hat V^{(m)}$.
3. **Pooling**: combine via **Rubin's rules** (Rubin, 1987).

Rubin's rules: let $\bar\theta = \frac1M\sum_m \hat\theta^{(m)}$ and

$$\bar V = \frac1M\sum_m \hat V^{(m)}, \qquad B = \frac{1}{M-1}\sum_m (\hat\theta^{(m)} - \bar\theta)^2, \qquad T = \bar V + \Bigl(1 + \tfrac1M\Bigr) B.$$

Here $\bar V$ is the average *within-imputation* variance (uncertainty had the data been complete), $B$ is the *between-imputation* variance (uncertainty due to not knowing the missing values), and $T$ is the total variance. Inference uses $\bar\theta$ with variance $T$ and a $t$-distribution reference with degrees of freedom

$$\nu_m = (M-1)\Bigl(1 + \frac{\bar V}{(1+1/M)B}\Bigr)^2,$$

the Barnard–Rubin small-sample refinement further adjusts $\nu_m$ using the complete-data degrees of freedom. When $B \to 0$ (no missing information), $T \to \bar V$ and inference reduces to the complete-data analysis. When $B$ is large, $T$ inflates appropriately. The factor $(1+1/M)$ corrects for using a finite $M$.

**Theorem (validity of proper MI).** If the imputations are drawn from the correct posterior predictive distribution of $Y_{\mathrm{mis}}$ given $Y_{\mathrm{obs}}$ under the assumed model (i.e., the imputation is *proper*: draws incorporate parameter uncertainty and between-imputation variability), then Rubin's rules yield asymptotically valid frequentist inference for the complete-data estimand. [ESTABLISHED; Rubin 1987; Meng 1994 for congeniality conditions]

A subtlety: validity requires **congeniality**—the imputation model and the analysis model must be compatible (either identical or such that the imputation model is at least as rich). Uncongenial imputation can still yield valid point estimates but biased variance estimates; in practice, including all analysis variables and their interactions in the imputation model is the standard safeguard.

## 3. Bayesian Foundation: Data Augmentation

Multiple imputation is most naturally derived as **data augmentation** (Tanner & Wong, 1987): treat missing values as parameters, and iterate

$$Y_{\mathrm{mis}}^{(t+1)} \sim p(Y_{\mathrm{mis}} | Y_{\mathrm{obs}}, \theta^{(t)}), \qquad \theta^{(t+1)} \sim p(\theta | Y_{\mathrm{obs}}, Y_{\mathrm{mis}}^{(t+1)}).$$

This is a Gibbs sampler on the augmented space $(Y_{\mathrm{mis}}, \theta)$. After burn-in, the draws $\{Y_{\mathrm{mis}}^{(t)}\}$ are samples from the posterior predictive distribution of the missing data—exactly what MI requires. The chain's stationary distribution marginalizes to the observed-data posterior $p(\theta | Y_{\mathrm{obs}})$. [ESTABLISHED]

For a joint multivariate-normal model $Y \sim N(\mu, \Sigma)$, the conditional distribution of missing components given observed components is itself normal with closed-form mean and covariance:

$$Y_{\mathrm{mis}} | Y_{\mathrm{obs}} \sim N\bigl(\mu_m + \Sigma_{mo}\Sigma_{oo}^{-1}(Y_{\mathrm{obs}} - \mu_o),\; \Sigma_{mm} - \Sigma_{mo}\Sigma_{oo}^{-1}\Sigma_{om}\bigr),$$

where $m, o$ index missing and observed components. This conditional is the workhorse of joint-model imputation: estimate $(\mu, \Sigma)$ by EM on the observed data (Section 5), draw parameters from their approximate posterior, then draw missing values from this conditional.

### 3.1 Worked example: bivariate-normal imputation

Suppose $(Y_1, Y_2) \sim N\bigl(\begin{pmatrix}0\\0\end{pmatrix}, \begin{pmatrix}1 & \rho\\ \rho & 1\end{pmatrix}\bigr)$ with $\rho = 0.8$, and for a unit we observe $Y_1 = 1$ with $Y_2$ missing. Then

$$Y_2 | Y_1 = 1 \sim N(\rho \cdot 1,\; 1 - \rho^2) = N(0.8,\; 0.36),$$

so imputations are drawn from $N(0.8, 0.6^2)$: the mean is pulled toward $Y_1$ through the correlation, and the residual variance $1-\rho^2$ preserves imputation uncertainty. Drawing $M$ independent values from this conditional (with parameter uncertainty added) and pooling via Rubin's rules gives valid inference on, e.g., $E[Y_2]$ or $\mathrm{Corr}(Y_1,Y_2)$.

## 4. Joint Modeling vs. Fully Conditional Specification

Two algorithmic families implement MI.

**Joint modeling (JM)** specifies one multivariate model for all incomplete variables jointly—classically multivariate normal, or a joint model for mixed types (e.g., the `jomo` approach: multivariate normal for continuous, latent-normal for ordinal, conditional models for binary/count). Imputation draws all missing components from the joint conditional. JM guarantees a coherent joint distribution and is attractive when the number of incomplete variables is moderate. Its limitation is modeling mixed variable types jointly, which becomes cumbersome as the number of variables and types grows.

**Fully conditional specification (FCS)**, implemented by the `mice` algorithm (van Buuren & Groothuis-Oudshoorn, 2011), specifies a separate univariate imputation model for each incomplete variable *conditional on all other variables* (observed and imputed), then cycles through them in a Gibbs-like sequence. For variable $Y_j$, fit e.g. a linear regression on $(Y_{-j}, X)$ using units where $Y_j$ is observed, draw parameters from their approximate posterior, and impute missing $Y_j$ values. FCS handles arbitrary variable types—linear, logistic, polytomous, predictive mean matching, random forests—per variable, and scales to many variables. Its theoretical status is subtler: FCS does not generally correspond to a single joint distribution, and conditions for convergence/existence of an implicit joint are only partially characterized [EMERGING]; in practice it is the dominant implementation because of its flexibility. Predictive mean matching (PMM) is widely recommended for non-normal or bounded variables because it imputes observed values, avoiding impossible draws.

## 5. The EM Algorithm for the Observed-Data Likelihood

When the goal is a single ML estimate rather than multiple imputations, the **EM algorithm** (Dempster, Laird & Rubin, 1977) maximizes $L_1(\theta) = \int f(Y_{\mathrm{obs}}, Y_{\mathrm{mis}}; \theta)\, dY_{\mathrm{mis}}$ directly. Each iteration:

- **E-step**: compute $Q(\theta | \theta^{(t)}) = E_{\theta^{(t)}}[\log f(Y_{\mathrm{obs}}, Y_{\mathrm{mis}}; \theta) | Y_{\mathrm{obs}}]$, the expected complete-data log-likelihood under the current parameters, where the expectation is over the conditional distribution of $Y_{\mathrm{mis}}$ given $Y_{\mathrm{obs}}$ at $\theta^{(t)}$.
- **M-step**: maximize $Q$ over $\theta$ to get $\theta^{(t+1)}$.

EM is guaranteed to increase $L_1$ at each iteration and converges to a stationary point (local maximum under regularity conditions). For the multivariate-normal model the E-step is closed-form (Section 3); M-step updates are the usual complete-data formulas with sufficient statistics replaced by their conditional expectations. EM's weakness is slow linear convergence near the optimum when information is missing; **ECM** (conditional maximization), **MCEM** (Monte Carlo E-step), and direct maximization of $L_1$ via numerical integration (for low-dimensional missingness) are standard accelerations. Louis's formula provides observed-information standard errors from EM output. [ESTABLISHED]

## 6. Sensitivity Analysis for MNAR

Under MNAR, ignorability fails and MAR-based MI is biased in an unknown direction. Because the mechanism is untestable (Chapter 073 §7), the responsible analysis quantifies sensitivity. Two families of methods:

**Selection-model sensitivity.** Introduce a sensitivity parameter $\delta$ governing the dependence of missingness on the unobserved value. For monotone missingness in a univariate outcome, a common form is

$$\mathrm{logit}\, P(R=1 | Y, X) = \alpha_0 + \alpha_1 X + \delta Y,$$

where $\delta = 0$ recovers MAR and $\delta \neq 0$ encodes MNAR. Fit the model for a grid of fixed $\delta$ values (since $\delta$ is not identified from the data, it is varied rather than estimated) and report how the target estimate changes; the analyst then judges which $\delta$ range is substantively plausible. [ESTABLISHED]

**Pattern-mixture sensitivity.** Specify how the distribution of missing outcomes differs from observed outcomes within each pattern via a tilt or shift parameter, e.g., $E[Y_{\mathrm{mis}} | R=0, X] = E[Y | R=1, X] + \Delta$, and vary $\Delta$ over a plausible range. The "delta adjustment" method (Siddiqui & Lipkovich; Carpenter et al.) implements this within MI: after MAR imputation, shift imputed values by $\Delta \cdot \hat\sigma$ in the direction of the hypothesized MNAR mechanism, re-pool, and tabulate results versus $\Delta$. [ESTABLISHED]

Both approaches share the same logic: the data cannot identify the MNAR parameter, so inference is reported as a *function* of the sensitivity parameter, and conclusions are assessed for robustness across the plausible range. Software: `mice` (R) supports `mice::mice` with custom imputation functions for delta-adjustment; SAS `PROC MI` supports pattern-mixture models; the `NADA`, `RSKNN`-adjacent and `sensmv` packages cover specialized settings.

## 7. Practical Guidance

- **Fraction missing**: MI performs well up to roughly 30–40% missing per variable under MAR with a good imputation model; beyond that, results depend heavily on model adequacy.
- **Number of imputations**: $M = 20$ is a safe default; efficiency of the MI point estimator relative to infinite $M$ is approximately $(1 + \gamma/M)^{-1}$ where $\gamma$ is the fraction of missing information.
- **Imputation model**: include the outcome, all predictors, auxiliary variables correlated with missingness, and interactions/nonlinearities; richer imputation models protect congeniality.
- **Diagnostics**: compare observed vs. imputed distributions (strip plots, density overlays); check convergence of the imputation chain; verify $B$ is small relative to $\bar V$.
- **Never**: use mean imputation, regression imputation without noise, or "missing" as a category for continuous outcomes—each understates uncertainty or biases coefficients.
- **MNAR suspicion**: always accompany MAR results with a sensitivity analysis over a defensible $\delta$ or $\Delta$ range.

## 8. Worked Examples: Rubin's Rules and Monte Carlo Error

**Pooling by hand.** Suppose $m = 5$ imputations of a regression coefficient yield estimates $\hat\theta_m = (1.02, 0.98, 1.05, 0.96, 1.01)$ with within-imputation variances $U_m \approx 0.04$ each (nearly constant for simplicity). The pooled point estimate is the mean $\bar\theta = 1.004$. The within-imputation variance is $\bar U = 0.04$. The between-imputation variance is
$$B = \frac{1}{m-1}\sum_{m=1}^{5}(\hat\theta_m - \bar\theta)^2 = \frac{1}{4}\big[(0.016)^2 + (-0.024)^2 + (0.046)^2 + (-0.044)^2 + (0.006)^2\big] \approx 0.00114.$$
The total variance is $T = \bar U + (1 + 1/m)B = 0.04 + 1.2 \times 0.00114 \approx 0.0414$, giving SE $\approx 0.203$. The fraction of missing information is approximately
$$\hat\gamma = \frac{(1+1/m)B}{T} = \frac{0.00137}{0.0414} \approx 0.033,$$
i.e., about 3% of the information about $\theta$ is lost to missingness — small here because $B$ is small relative to $\bar U$. If the between-imputation variance were larger (say $B = 0.02$), $\gamma$ would rise to roughly 37%, and the required number of imputations for 95% efficiency would be $m \geq 1/\gamma \approx 3$ — still modest, but the rule $m \approx 1/\gamma$ derived from relative efficiency $\hat\gamma/m$ shows why high fractions of missing information demand more imputations.

**Monte Carlo error of the MI estimate.** The pooled estimate $\bar\theta$ itself has Monte Carlo error from finite $m$: its variance due to imputation is approximately $B/m$, so the MC standard error is $\sqrt{B/m}$. With $B = 0.00114$ and $m = 5$, MC SE $\approx 0.015$ — negligible relative to the total SE of 0.203. But with high missing information ($B = 0.05$, $m = 5$), MC SE $\approx 0.10$, which is material. The practical rule: increase $m$ until the MC error is a small fraction (say <5%) of the total SE, or report sensitivity of conclusions to $m$. Modern guidance suggests $m = 20$–$100$ for high missing-information settings, and checking that results are stable when $m$ is doubled.

**Degrees of freedom.** Rubin's rules use a $t$-distribution with Barnard–Rubin adjusted degrees of freedom $\nu_m = (m-1)(1 + \bar U/((1+1/m)B))^2$ when $B > 0$ — for small $m$ and large $\gamma$ this can be substantially below the complete-data degrees of freedom, widening intervals appropriately. The older Rubin (1987) approximation $\nu = (m-1)(1 + \bar U/((1+1/m)B))$ is simpler but conservative in some settings; Barnard and Rubin (1999) refined it for small samples. Software (`mice::pool`, `mitools`, Stata `mi estimate`) implements the adjusted version; analysts should confirm which is used when $m$ is small.

**A joint-modeling worked sketch.** For a bivariate-normal outcome $(Y_1, Y_2)$ with monotone missingness in $Y_2$, the observed-data likelihood for subject $i$ with both observed is $f(y_{i1}, y_{i2} \mid \mu, \Sigma)$; for a subject with only $Y_1$ observed it is the marginal $f(y_{i1} \mid \mu_1, \sigma_1^2)$. EM iterates: E-step computes $E[Y_{i2} \mid Y_{i1}]$ and $E[Y_{i2}^2 \mid Y_{i1}]$ for incomplete cases under current parameters; M-step updates $\mu, \Sigma$ using observed values plus these conditional expectations. Data augmentation adds a Gibbs step: draw missing $Y_{i2}$ from its conditional normal distribution given current parameters and observed data, then draw parameters from their complete-data posterior. The two algorithms produce the same ML estimates but different uncertainty quantification — EM gives observed-information-based SEs, DA gives full Bayesian posteriors.

## 9. Software Implementation and Diagnostics

**R ecosystem.** `mice` implements FCS with methods including `pmm` (predictive mean matching — recommended for non-normal continuous data because it preserves distributional shape), `norm`, `norm.nob`, `logreg`, `polyreg`, `polr` for ordinal, `rf` (random forest — handles nonlinearity and interactions but is slower), and `cart`. The `mice()` function returns a `mids` object; `complete()` extracts imputed datasets; `pool()` applies Rubin's rules with Barnard–Rubin df. Diagnostics: `densityplot()` overlays observed and imputed densities per variable; `stripplot()` shows imputed values across $m$; `md.pattern()` displays missingness patterns; convergence is assessed via `plot()` of imputed-value traces across iterations (default 5 iterations; increase if trends persist). `Amelia` uses EM + bootstrap for nonparametric imputation, good for monotone patterns; `pan` fits the joint multivariate-normal model; `jomo` handles multilevel data; `norm` (older package) implements Schafer's NORM algorithm.

**Stata and SAS.** Stata `mi impute chained` (FCS), `mi impute mvn` (joint normal), `mi estimate` (pooling); `mi predict` for completed data. SAS `PROC MI` with `METHOD=FCS` or `METHOD=MCMC`, `PROC MIANALYZE` for pooling; sensitivity via `ADJUST` option on imputed values. Both report fraction of missing information and relative efficiency.

**Convergence and congeniality checks.** For FCS, the chained-equations sampler is not a proper Gibbs sampler unless the conditionals are compatible; `mice` uses a single-pass algorithm that is approximately proper. Check: (1) imputed-value distributions match observed distributions (density plots); (2) between-imputation variance $B$ is small relative to $\bar U$; (3) results are stable when $m$ is doubled and when the imputation model is enriched (add interactions, nonlinear terms). For joint modeling, verify multivariate-normality of the complete data or use robust alternatives; check that the covariance matrix is positive definite and that imputed values are plausible.

**Uncongeniality.** When the imputation model and analysis model differ — e.g., imputation includes auxiliary variables not in the analysis, or vice versa — Rubin's variance formula can be biased. Meng (1994) showed that uncongeniality can inflate or deflate the between-imputation variance unpredictably. The practical fix: make the imputation model *richer* than the analysis model (include all analysis variables plus auxiliary predictors of missingness), which is congenial in the weak sense and generally safe. If the analysis model is complex (e.g., includes interactions or nonlinear terms), the imputation model should include them too — otherwise the imputed data lack the structure the analysis needs.

## 10. Sensitivity Analysis: Delta-Adjustment and Pattern Mixture Models

**Delta-adjustment.** The simplest MNAR sensitivity analysis adds a constant $\delta$ to imputed values on a chosen scale. For a continuous outcome, impute under MAR then add $\delta$ to the imputed (not observed) values; for a binary outcome, adjust on the logit scale. Vary $\delta$ over a plausible range — e.g., $\delta \in [-1, 1]$ standard deviations of the outcome — and report the target estimate as a function of $\delta$. If conclusions are stable across the range, MNAR bias is unlikely to overturn them; if they flip at a small $\delta$, the result is fragile and should be reported as such. The choice of $\delta$ range should be justified substantively: how different would missing subjects have to be from observed subjects to change the conclusion?

**Pattern mixture models.** A more structured approach specifies a different outcome distribution for each missingness pattern. For monotone dropout, the pattern-mixture model factorizes $f(y, r) = f(y \mid r) f(r)$; the observed-data likelihood identifies $f(y \mid r=1)$ (completers) but not $f(y \mid r=0)$ (dropouts) without assumptions. Sensitivity analysis specifies $f(y \mid r=0)$ as a tilt of $f(y \mid r=1)$ — e.g., a location shift $\delta$ or a scale change — and reports the estimand as a function of the tilt parameter. This is more interpretable than delta-adjustment because it explicitly models the distribution of the missing data rather than perturbing point imputations.

**Selection models revisited.** The selection-model factorization $f(y, r) = f(y) f(r \mid y)$ is more natural for some problems (e.g., when the missingness mechanism is of substantive interest) but harder to fit because the missing-data distribution enters the likelihood nonlinearly. Both approaches are valid sensitivity frameworks; the choice should be guided by which factorization matches the scientific question — pattern mixture when the missingness pattern is the conditioning variable of interest, selection when the mechanism itself is the focus.

**Reporting standards.** A complete MNAR sensitivity analysis reports: (1) the MAR primary analysis; (2) the sensitivity parameter(s) and their plausible range with justification; (3) the target estimate across the range, ideally graphically; (4) the tipping point — the value of the sensitivity parameter at which the conclusion changes. Journals increasingly require this for trials with substantial attrition; the CONSORT extension for missing data and the National Research Council (2010) report provide guidance.

## 11. Limitations and Open Problems

**High-dimensional missingness.** When $p$ is large relative to $n$, FCS and joint modeling become unstable: the conditional models have too many predictors, and the multivariate-normal covariance matrix is poorly estimated. Regularized imputation (missForest, softImpute, mice with `rf` or `cart` methods and feature selection) scales better but loses the congeniality guarantees of likelihood-based methods — whether valid inference is preserved is largely unverified. Bayesian nonparametric imputation (Dirichlet process mixtures) offers a middle ground but is computationally expensive.

**Complex dependence structures.** Missingness in clustered, longitudinal, or spatial data requires imputation models that respect the dependence: multilevel imputation (`jomo`, `mice` with cluster indicators), joint modeling of random effects, or fully Bayesian hierarchical models. Treating clustered data as independent in the imputation model can bias both point estimates and standard errors; the analysis model's clustering must be mirrored in the imputation model.

**When imputation is not the answer.** For some estimands — e.g., the survivor average causal effect, or parameters defined only on the observed-data distribution — imputation is unnecessary or inappropriate; inverse-probability weighting or direct likelihood methods may be cleaner. For MNAR mechanisms that cannot be bounded by sensitivity analysis, no method can rescue identification; the honest response is to report the assumption and its consequences, not to impute away the problem.

## 12. Conclusion / Synthesis

Multiple imputation operationalizes likelihood inference under MAR: draw $M$ proper completions from the posterior predictive distribution of the missing data, analyze each, and pool with Rubin's rules, which correctly add between-imputation variance to the within-imputation variance. Joint modeling and FCS/MICE are the two algorithmic workhorses; EM provides direct ML on the observed-data likelihood; data augmentation reveals MI as a by-product of Bayesian Gibbs sampling. Under MNAR, no algorithm can rescue identification—the response is sensitivity analysis over mechanism parameters, reporting the target estimate as a function of an assumed departure from ignorability. Chapter 073 supplied the taxonomy; Chapter 080 supplies the modern semiparametric extensions (AIPW/TMLE) that achieve double robustness for missing-data functionals.

## Cross-References

- Chapter 073 (Missing Data Mechanisms and Likelihood-Based Inference; STAT-19-073)
- Chapter 044 (Targeted Learning, Double Robustness, and Orthogonal Estimation; STAT-11-044)
- Chapter 043 (Semiparametric Models and Estimating Equations; STAT-11-043)
- Chapter 076 (Data Quality and Integrity; STAT-19-076)
- Part XVI Computational Statistics: EM, MCMC, and data augmentation algorithms
- Part XVIII Biostatistics: missing data in clinical trials and longitudinal studies

## References / Further Reading

- Rubin, D. B. (1987). *Multiple Imputation for Nonresponse in Surveys*. Wiley.
- van Buuren, S., & Groothuis-Oudshoorn, K. (2011). `mice`: Multivariate imputation by chained equations in R. *Journal of Statistical Software*, 45(3), 1–67.
- Dempster, A. P., Laird, N. M., & Rubin, D. B. (1977). Maximum likelihood from incomplete data via the EM algorithm. *Journal of the Royal Statistical Society, Series B*, 39(1), 1–38.
- Tanner, M. A., & Wong, W. H. (1987). The calculation of posterior distributions by data augmentation. *Journal of the American Statistical Association*, 82(398), 528–540.
- Meng, X.-L. (1994). Multiple-imputation inferences with uncongenial sources of input. *Statistica Sinica*, 4(2), 341–358.
- Schafer, J. L., & Graham, J. W. (2002). Missing data: our view of the state of the art. *Psychological Methods*, 7(2), 147–177.
- Carpenter, J. R., Kenward, M. G., & Vansteelandt, S. (2007). A comparison of multiple imputation and doubly robust estimation for analyses with missing data. *Journal of the Royal Statistical Society, Series A*, 170(1), 57–73.
- Barnard, J., & Rubin, D. B. (1999). Small-sample degrees of freedom with multiple imputation. *Biometrika*, 86(4), 948–955.
- Roy, J., & Daniels, M. J. (2007). A method to generate sensitivity parameters for the analysis of trial data with potentially nonignorable dropout. *Statistics in Medicine*, 26(24), 4462–4481.
