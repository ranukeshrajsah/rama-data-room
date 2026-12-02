---
domain_id: STAT-20-080
title: Causal Machine Learning and Modern Causal Inference — Heterogeneous Effects, Double Machine Learning, Discovery, and Transportability
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p20-21
keywords: [causal machine learning, heterogeneous treatment effects, causal forests, double machine learning, orthogonalization, meta-learners, targeted learning, causal discovery, invariant causal prediction, transportability, interference, distribution shift]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/20_HIGH_DIMENSIONAL_MODERN/CH080_CAUSAL_MACHINE_LEARNING.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Causal Machine Learning and Modern Causal Inference — Heterogeneous Effects, Double Machine Learning, Discovery, and Transportability

## Abstract

Classical causal inference (potential outcomes, DAGs, propensity scores, IV, RDD, DiD — see Part IX) provides identification strategies under strong parametric or design-based assumptions. Causal machine learning relaxes the *estimation* side: it uses flexible ML to estimate nuisance functions and treatment-effect surfaces while preserving valid inference via orthogonalization, cross-fitting, and targeted learning. This chapter covers heterogeneous treatment effects (HTE/CATE), causal forests and Bayesian causal forests, double/debiased machine learning (DML), the S/T/X/R meta-learners, targeted minimum loss-based estimation (TMLE), causal discovery from observational data, invariant causal prediction, transportability and generalizability, interference and network effects, and the modern problem of distribution shift between training and deployment. We emphasize that ML flexibility does not replace identification: every estimator still requires an identification assumption (unconfoundedness, exclusion, positivity, SUTVA) — the ML machinery controls the *estimation error* so that the estimator converges to the identified causal quantity at $\sqrt n$ or near-$\sqrt n$ rates.

## Keywords

causal machine learning, heterogeneous treatment effects, causal forests, double machine learning, orthogonalization, meta-learners, targeted learning, causal discovery, invariant causal prediction, transportability, interference, distribution shift

## 1. From Identification to Estimation: The Modern Split

### 1.1 The two problems

Causal inference decomposes into:

- **Identification:** does the observed data distribution identify the causal quantity? This is a question about the data-generating process and the assumptions (unconfoundedness, positivity, consistency, SUTVA). No algorithm fixes a failure of identification.
- **Estimation:** given identification, how do we estimate the causal quantity with minimal bias and valid uncertainty? This is where ML enters.

Classical estimators (IPW, AIPW, g-computation) are consistent but inefficient when nuisance functions are complex. Pure ML (random forests, neural nets trained on $(X, A, Y)$) can capture heterogeneity but gives no valid causal confidence intervals without additional machinery. Causal ML bridges the gap.

### 1.2 The orthogonal score principle

The unifying idea (Chernozhukov et al. 2018; van der Laan & Robins 2003) is **Neyman orthogonality**: construct an estimating equation whose Gateaux derivative with respect to nuisance parameters vanishes at the truth. Then first-order errors in estimating nuisances do not affect the estimator's first-order behavior, and cross-fitting removes overfitting bias. This is what makes $\sqrt n$-inference possible with black-box ML nuisances.

## 2. Heterogeneous Treatment Effects and CATE

### 2.1 Estimands

For binary treatment $A \in \{0,1\}$, covariates $X$, and outcome $Y$, define potential outcomes $Y(1), Y(0)$. The **conditional average treatment effect** (CATE) is

$$\tau(x) = \mathbb{E}[Y(1) - Y(0) | X = x].$$

Related quantities: ATE $= \mathbb{E}[\tau(X)]$, ATT $= \mathbb{E}[\tau(X) | A = 1]$, and the CATT/quantile treatment effects. The fundamental problem of causal inference—$Y(1)$ and $Y(0)$ are never observed for the same unit—means CATE is identified only under unconfoundedness ($Y(a) \perp A | X$), positivity ($0 < e(x) < 1$), and consistency.

### 2.2 Why CATE is hard

CATE estimation is a *two-sample* problem in disguise: the treated and control groups provide information about $\mu_1(x) = \mathbb{E}[Y|A=1,X=x]$ and $\mu_0(x) = \mathbb{E}[Y|A=0,X=x]$ separately, and $\tau(x) = \mu_1(x) - \mu_0(x)$. In regions where one treatment arm is rare (propensity near 0 or 1), the corresponding regression is extrapolating, and CATE estimates are unstable. Honest reporting requires reporting propensity overlap, not just point estimates.

### 2.3 Meta-learners: S, T, X, R

Künzel et al. (2019) organize CATE estimation into four "meta-learners" that wrap any regression algorithm:

- **S-learner:** fit $\hat\mu(x, a)$ on pooled data with $A$ as a feature; $\hat\tau(x) = \hat\mu(x,1) - \hat\mu(x,0)$. Simple but biased toward zero when the learner ignores $A$.
- **T-learner:** fit separate models $\hat\mu_1(x)$ on treated and $\hat\mu_0(x)$ on controls; $\hat\tau(x) = \hat\mu_1(x) - \hat\mu_0(x)$. Flexible but ignores shared structure.
- **X-learner:** impute individual effects $D_i^1 = Y_i - \hat\mu_0(X_i)$ for treated and $D_i^0 = \hat\mu_1(X_i) - Y_i$ for controls, fit $\hat\tau_1(x), \hat\tau_0(x)$ to these, combine with propensity weights $\hat\tau(x) = e(x)\hat\tau_0(x) + (1-e(x))\hat\tau_1(x)$. Works well with imbalanced arms.
- **R-learner:** minimize the Robinson-transformed objective
  $$\hat\tau \in \arg\min_\tau \sum_i \left\{ (Y_i - m(X_i) - (A_i - e(X_i))\tau(X_i))^2 \right\},$$
  where $m(x) = \mathbb{E}[Y|X=x]$ and $e(x) = \mathbb{E}[A|X=x]$ are nuisance functions. The R-learner is the modern default: it directly targets CATE, is robust to nuisance estimation error, and nests many other approaches (Nie & Wager 2021).

### 2.4 Causal forests

**Causal forests** (Wager & Athey 2018; Athey, Tibshirani & Wager 2019) are honest random forests that estimate CATE by solving a local version of the R-loss: within each leaf, the treatment effect is estimated by a weighted ridge/linear fit on the Robinson-transformed outcome. The forest grows trees to maximize heterogeneity in $\tau(x)$ while maintaining honest splitting (using separate subsamples for splitting and estimation). Causal forests provide:

- Point estimates of $\tau(x)$ with variance estimates via infinitesimal jackknife.
- Asymptotically normal confidence intervals for ATE and CATE under unconfoundedness.
- Variable-importance measures for effect modifiers.

They are implemented in `grf` (R) and `econml` (Python), and are the workhorse for applied HTE estimation. **Bayesian causal forests** (BART-based; Hahn, Murray & Carvalho 2020) provide a Bayesian alternative with coherent uncertainty.

### 2.5 Double machine learning (DML)

For the ATE or low-dimensional parametric $\tau(x; \beta)$, **DML** (Chernozhukov et al. 2018) uses Neyman-orthogonal scores and cross-fitting:

1. Split data into $K$ folds.
2. On each fold, estimate nuisances $\hat m, \hat e$ using the other folds.
3. Construct the orthogonal score (e.g., the AIPW score for ATE)
   $$\psi(W; \theta, \eta) = \frac{A(Y - \mu_1(X))}{e(X)} - \frac{(1-A)(Y - \mu_0(X))}{1-e(X)} - \theta,$$
   where $\mu_a(x) = \mathbb{E}[Y | A=a, X=x]$.
4. Solve $\mathbb{E}_n[\psi(W; \hat\theta, \hat\eta)] = 0$.

Because $\psi$ is orthogonal, $\sqrt n(\hat\theta - \theta) \Rightarrow N(0, V)$ with $V$ estimable, even when $\hat m, \hat e$ are random forests, neural nets, or gradient boosting. DML is the theoretical backbone of modern causal ML: it decouples the *rate* at which nuisances are estimated ($o_p(n^{-1/4})$ suffices) from the $\sqrt n$ rate of the causal parameter.

### 2.6 TMLE and targeted learning

**Targeted minimum loss-based estimation** (van der Laan & Rubin 2006; van der Laan & Rose 2011) takes a different route: start with an initial estimate of the outcome regression, then *target* the parameter of interest by adding a clever covariate (the inverse-propensity-weighted residual) and fitting a one-dimensional fluctuation model. TMLE is asymptotically linear, efficient, and respects parameter bounds (e.g., probabilities stay in $[0,1]$). It is the engine of the `tlverse`/`tmle` R packages and the `sl3` super learner framework.

## 3. Causal Discovery from Observational Data

### 3.1 Constraint-based methods

The **PC algorithm** (Spirtes & Glymour 1991) and **FCI** (Spirtes, Meek & Richardson 1995; Zhang 2008) infer the Markov equivalence class of DAGs from conditional independence tests. They are consistent under the causal sufficiency (no latent confounders) and faithfulness assumptions, but scale poorly with dimension and are sensitive to test errors.

### 3.2 Score-based methods

**GES** (Chickering 2002) and **NOTEARS** (Zheng et al. 2018) search DAG space by score (BIC) or continuous optimization (NOTEARS reformulates acyclicity as a smooth constraint $h(W) = \mathrm{tr}(e^{W \circ W}) - d = 0$). NOTEARS enables gradient-based structure learning and scales to $p \sim 10^3$.

### 3.3 Invariant causal prediction

**ICP** (Peters, Bühlmann & Meinshausen 2016) uses data from multiple environments (different interventions, sites, or time periods) to identify causal parents: a set $S$ is causal if the conditional distribution $Y | X_S$ is *invariant* across environments while non-causal sets are not. ICP provides finite-sample guarantees under linear models and is robust to distribution shift between environments. It is the principled basis for **transportability** (Section 5).

### 3.4 Neural and differentiable discovery

**DAG-GNN** (Yu et al. 2019), **NOTEARS-MLP** (Zheng et al. 2020), and **DAGMA** (Bello et al. 2022) use neural networks and differentiable acyclicity constraints for nonlinear causal discovery. These scale better than PC/GES but lack the finite-sample guarantees of constraint-based methods; they are an active research area.

## 4. Interference, Networks, and Spillovers

### 4.1 Violations of SUTVA

Standard causal inference assumes **SUTVA** (stable unit treatment value assumption): no interference (one unit's treatment does not affect another's outcome) and no hidden variations of treatment. In social networks, markets, and spatial settings, interference is the rule.

### 4.2 Partial interference and exposure mappings

Under **partial interference** (units grouped into independent clusters), the cluster is the effective unit and cluster-randomized designs identify cluster-level effects. **Exposure mappings** $E_i = f(A_i, A_{\mathcal{N}(i)})$ reduce the interference structure to a low-dimensional summary; the choice of mapping is a modeling assumption that affects identification. Aronow & Samii (2017) and Hudgens & Halloran (2008) provide the foundations; ML extensions (e.g., causal forests with network features) are emerging.

## 5. Transportability, Generalizability, and Shift

### 5.1 Transportability

**Transportability** asks: when can causal effects estimated in a source population be transported to a target population with different covariate distribution? Pearl & Bareinboim (2014) give graphical criteria (do-calculus) for when transport is possible; Bareinboim & Pearl (2016) extend to selection bias. In practice, transportability requires either (i) the target covariate distribution is known and the effect is transportable given $X$, or (ii) explicit assumptions about how mechanisms differ across populations.

### 5.2 Generalizability and external validity

**Generalizability** (Dahabreh et al. 2020; Steingrimsson et al. 2017) combines trial data with target-population covariates to estimate the effect in the target. The key assumption is that treatment effect heterogeneity is captured by measured covariates; unmeasured effect modifiers break transportability. This is the causal counterpart of **distribution shift** in ML (Chapter on shift, Part XV/XXX).

### 5.3 Distribution shift and robust ML

When $P_{\mathrm{train}}(X, Y, A) \neq P_{\mathrm{deploy}}(X, Y, A)$, causal estimates degrade. Methods include invariant risk minimization (Arjovsky et al. 2019), distributionally robust optimization (DRO; Sagawa et al. 2020), and domain adaptation. For causal inference specifically, **stable learning** (Shen et al. 2020) and **anchor regression** (Rothenhäusler et al. 2021) seek coefficients stable across environments—essentially ICP for regression.

## 6. Software and Practical Workflow

- **Python:** `econml` (Microsoft), `causalml` (Uber), `dowhy` (Microsoft), `causalnex`, `CausalImpact` (R).
- **R:** `grf` (generalized random forests), `tmle`, `sl3`/`sl3sense`, `bartMachine`, `DoubleML`, `causalDAG`, `pcalg`, `bnlearn`.
- **Workflow:** (i) define estimand (ATE/CATE/ATT); (ii) check overlap and positivity; (iii) choose identification strategy; (iv) estimate nuisances with cross-fitting; (v) apply orthogonal/targeted estimator; (vi) report CATE with honest uncertainty; (vii) sensitivity analysis for unmeasured confounding (e.g., E-value, Cinelli & Hazlett 2020; Rosenbaum bounds).

## 7. Limitations and Open Problems

- **Unmeasured confounding remains the central threat:** no ML method fixes it; sensitivity analysis is mandatory.
- **CATE estimation in low-overlap regions** is fundamentally limited by data, not algorithm.
- **Causal discovery is not identification:** PC/GES/NOTEARS assume causal sufficiency and faithfulness; latent confounders and feedback loops violate these.
- **Interference and network effects** lack mature ML tools; exposure mapping choice is often ad hoc.
- **Transportability assumptions are untestable** from source data alone; target-population data or strong domain knowledge is required.
- **Foundation models and causal reasoning:** whether LLMs can perform causal inference reliably is an open question (see Chapter on frontier topics, Part XXX).

## 8. Synthesis

Causal machine learning separates the identification problem (what causal quantity is estimable from observed data?) from the estimation problem (how to estimate it efficiently with valid uncertainty?). Modern tools—meta-learners, causal forests, double/debiased machine learning, TMLE—use flexible ML for nuisance functions while preserving $\sqrt n$-valid inference via Neyman-orthogonal scores and cross-fitting. Causal discovery methods (PC, GES, NOTEARS, ICP) attempt to learn causal structure from observational or multi-environment data, with guarantees under strong assumptions. Interference, transportability, and distribution shift remain frontier challenges. The unifying principle is that ML flexibility is a means to an end: the causal estimand and its identification assumptions are prior to any algorithm.

## Cross-References

- Chapter 077 (High-Dimensional Statistics; STAT-20-077) — high-dimensional covariates in causal adjustment.
- Chapter 078 (High-Dimensional Inference; STAT-20-078) — multiple testing and FDR in heterogeneous effect discovery.
- Chapter 079 (Modern Bayesian Statistics; STAT-20-079) — Bayesian causal forests, BART.
- Chapter 082 (Sequential, Adaptive, and Online Inference; STAT-20-082) — adaptive trials and sequential causal inference.
- Part IX (Experimental Design and Causal Inference) — potential outcomes, DAGs, IV, RDD, DiD foundations.
- Chapter 015 (Statistical Learning; Part XV) — ML foundations: ensembles, cross-validation, regularization.
- Chapter 016 (Computational Statistics; Part XVI) — optimization and scalable computation.

## References / Further Reading

- Athey, S., Tibshirani, J., & Wager, S. (2019). Generalized random forests. *Annals of Statistics*, 47(2), 1148–1178.
- Arjovsky, M., Bottou, L., Gulrajani, I., & Lopez-Paz, D. (2019). Invariant risk minimization. *arXiv:1907.02893*.
- Aronow, P. M., & Samii, C. (2017). Estimating average causal effects under general interference. *Annals of Applied Statistics*, 11(4), 1912–1947.
- Bareinboim, E., & Pearl, J. (2016). Causal inference and the data-fusion problem. *PNAS*, 113(27), 7345–7352.
- Bello, K., et al. (2022). DAGMA: learning DAGs via M-matrices and a log-determinant acyclicity characterizer. *NeurIPS*.
- Chickering, D. M. (2002). Optimal structure identification with greedy search. *Journal of Machine Learning Research*, 3, 507–554.
- Cinelli, C., & Hazlett, C. (2020). Making sense of sensitivity: extending omitted variable bias. *Journal of the Royal Statistical Society, Series B*, 82(1), 39–67.
- Dahabreh, I. J., et al. (2020). Generalizing causal inferences from randomized trials to target populations. *Statistics in Medicine*, 39(14), 1997–2009.
- Hahn, P. R., Murray, J. S., & Carvalho, C. M. (2020). Bayesian regression tree models for causal inference. *Bayesian Analysis*, 15(3), 965–1056.
- Hudgens, M. G., & Halloran, M. E. (2008). Toward causal inference with interference. *Journal of the American Statistical Association*, 103(482), 832–842.
- Künzel, S. R., Sekhon, J. S., Bickel, P. J., & Yu, B. (2019). Metalearners for estimating heterogeneous treatment effects using machine learning. *PNAS*, 116(10), 4156–4165.
- Nie, X., & Wager, S. (2021). Quasi-oracle estimation of heterogeneous treatment effects. *Biometrika*, 108(2), 299–319.
- Pearl, J., & Bareinboim, E. (2014). External validity: from do-calculus to transportability across populations. *Statistical Science*, 29(4), 579–595.
- Peters, J., Bühlmann, P., & Meinshausen, N. (2016). Causal inference by using invariant prediction. *Journal of the Royal Statistical Society, Series B*, 78(5), 947–1012.
- Rothenhäusler, D., Meinshausen, N., Bühlmann, P., & Peters, J. (2021). Anchor regression: heterogeneous data meet causality. *Journal of the Royal Statistical Society, Series B*, 83(2), 215–246.
- Sagawa, S., et al. (2020). Distributionally robust neural networks. *ICLR*.
- Shen, Z., et al. (2020). Stable learning establishes some common ground between causal inference and machine learning. *Nature Machine Intelligence*, 2(6), 334–340.
- Spirtes, P., & Glymour, C. (1991). An algorithm for fast recovery of causal trees from statistical data. *IEEE Transactions on Information Theory*.
- Spirtes, P., Meek, C., & Richardson, T. (1995). Causal inference in the presence of latent variables and selection bias. *Proceedings of UAI*.
- Steingrimsson, J. A., et al. (2017). Assessing the generalizability of randomized trial findings to target populations. *American Journal of Epidemiology*, 186(8), 1020–1028.
- van der Laan, M. J., & Rose, S. (2011). *Targeted Learning: Causal Inference for Observational and Experimental Data*. Springer.
- van der Laan, M. J., & Robins, J. M. (2003). *Unified Methods for Censored Longitudinal Data and Causality*. Springer.
- van der Laan, M. J., & Rubin, D. (2006). Targeted maximum likelihood learning. *International Journal of Biostatistics*, 2(1), 1–40.
- Wager, S., & Athey, S. (2018). Estimation and inference of heterogeneous treatment effects using random forests. *Journal of the American Statistical Association*, 113(523), 1228–1242.
- Yu, Y., et al. (2019). DAG-GNN: DAG structure learning with graph neural networks. *ICML*.
- Zheng, X., Aragam, B., Ravikumar, P., & Xing, E. (2018). DAGs with NO TEARS: continuous optimization for structure learning. *NeurIPS*.
- Zheng, X., Dan, C., Aragam, B., Ravikumar, P., & Xing, E. (2020). Learning sparse nonparametric DAGs. *AISTATS*.
- Zhang, J. (2008). On the completeness of orientation rules for causal discovery in the presence of latent confounders and selection bias. *Artificial Intelligence*, 172(16–17), 1873–1896.
