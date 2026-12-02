---
domain_id: STAT-30-118
title: Advanced Statistical Research Frontiers — High-Dimensional Inference, Robustness, Causality, Sequential Methods, and Scalable Bayesian Computation
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p28-30
keywords: [high-dimensional inference, nonregular models, robust estimation, causal inference, distribution shift, scalable Bayesian, uncertainty quantification, sequential analysis, networked data]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/30_RESEARCH_FRONTIERS/CH118_ADVANCED_STATISTICAL_FRONTIERS.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Advanced Statistical Research Frontiers — High-Dimensional Inference, Robustness, Causality, Sequential Methods, and Scalable Bayesian Computation

## Abstract

This chapter catalogs the advanced statistical research frontiers — the areas where current statistical theory is being extended beyond classical asymptotics. The frontiers span: high-dimensional inference when p > n or p/n → c; nonregular models where standard asymptotics fail; robust estimation under model misspecification; causal inference with high-dimensional data, network interference, and distribution shift; sequential and adaptive methods; scalable Bayesian computation; uncertainty quantification for complex systems; and inference for dependent and networked observations. Each frontier represents a place where classical theory (developed for fixed-dimensional, iid, correctly-specified models) is being generalized to the settings that modern data actually present.

## Keywords

High-dimensional inference, nonregular models, robust estimation, causal inference, distribution shift, scalable Bayesian, uncertainty quantification, sequential analysis, networked data.

## 1. High-Dimensional Inference

**The p > n regime.** When the number of parameters exceeds the number of observations, classical likelihood theory fails; regularization (lasso, ridge, elastic net) provides a framework; the restricted eigenvalue and compatibility conditions ensure estimability; oracle inequalities bound estimation error; the phase transition between feasible and infeasible estimation is characterized by minimax rates. Canonical references: Buhlmann & van de Geer (2011); Wainwright (2019); Candès & Tao (2007) on the Dantzig selector.

**High-dimensional testing and confidence intervals.** Testing in high dimensions requires care: the max-type and sum-type tests (higher criticism, Berk–Jones) detect sparse signals; debiased/desparsified estimators (Zhang & Zhang 2014; van de Geer et al. 2014) provide valid confidence intervals for individual coefficients; selective inference handles post-selection uncertainty. Canonical references: Cai, Jeng & Jin (2011) on optimal detection; Javanmard & Montanari (2014) on debiased lasso; Fithian, Sun & Taylor (2014).

**High-dimensional covariance and precision estimation.** Sparse covariance estimation (Bickel & Levina 2008); graphical lasso for sparse precision matrices (Friedman, Hastie & Tibshirani 2008); thresholding and banding estimators; the CLIME estimator (Cai, Liu & Luo 2011); covariance estimation in the p/n → c regime uses random matrix theory (Ledoit & Wolf 2004). Canonical references: Bickel & Levina (2008); Cai, Liu & Luo (2011); Ledoit & Wolf (2004).

**High-dimensional Bayesian inference.** Spike-and-slab priors (Mitchell & Beauchamp 1988); horseshoe prior (Carvalho, Polson & Scott 2010); shrinkage priors for high-dimensional regression; variational inference for scalable posterior approximation; the geometry of high-dimensional posterior distributions is an active area; the horseshoe's global-local shrinkage balances sparsity and shrinkage; the Bayesian lasso (Park & Casella 2008) provides a Bayesian analogue of lasso; spike-and-slab posterior inclusion probabilities provide uncertainty quantification for variable selection. Canonical references: Carvalho, Polson & Scott (2010); Bhattacharya, Pati & Yang (2015) on horseshoe; Park & Casella (2008) on Bayesian lasso.

## 2. Nonregular Models and Nonstandard Asymptotics

**Nonregular estimation.** When regularity conditions fail — support depending on parameters, nondifferentiable likelihoods, mixture models, change-points — the standard √n asymptotics fail; nonstandard rates (n, n^{1/3}, log n) and non-normal limit distributions arise; the cube-root asymptotics of change-point estimation (Kim & Pollard 1990); the nonstandard asymptotics of mixture models (Chen 1995); the boundary problems of variance components. Canonical references: van der Vaart (1998, Ch. 5); Bickel & Doksum (2015) on mathematical statistics.

**Superefficiency and adaptivity.** The Hodges estimator shows superefficiency is possible at isolated points; adaptive estimation achieves minimax rates without knowing smoothness; Lepski's method for adaptive bandwidth selection; the bias–variance trade-off in nonparametric estimation; the connection between adaptivity and oracle inequalities. Canonical references: Donoho, Liu & MacGibbon (1990) on minimax risk over Besov balls; Tsybakov, *Introduction to Nonparametric Estimation* (2009).

**High-dimensional nonparametric inference.** Minimax rates for density estimation, regression, and classification in high dimensions; curse of dimensionality and its mitigation (sparsity, low-dimensional structure, manifold assumptions); adaptive estimation over function classes; the relationship between smoothness and sample complexity; sparse additive models (Ravikumar et al. 2009); single-index models; multi-index models; the effective dimension of high-dimensional data is often much lower than ambient dimension. Canonical references: Stone (1980) on optimal rates; Tsybakov (2009); Ravikumar et al. (2009) on sparse additive models.

## 3. Robustness and Misspecification

**Robust estimation under contamination.** The ε-contamination model (Huber 1964); breakdown points (Donoho & Huber 1983); influence functions; M-estimators, S-estimators, MM-estimators, LTS; the median-of-means estimator (Nemirovsky et al. 1983; Lugosi & Mendelson 2019) achieves sub-Gaussian rates under only finite variance; Catoni's estimator (2012) provides robust mean estimation; the robust mean estimation problem in high dimensions is an active area. Canonical references: Huber (1981); Maronna, Martin & Yohai (2006); Lugosi & Mendelson (2019).

**Robustness to model misspecification.** When the model is wrong, what do estimators converge to? The pseudo-true parameter (KL projection); sandwich estimators for misspecification-robust standard errors; the bootstrap under misspecification; robust Bayes (Berger 1994); the relationship between robustness and efficiency — the price of robustness is efficiency loss. Canonical references: White (1982) on misspecified models; Huber (1967) on the behavior of M-estimators under misspecification; Berger (1994).

**Robust Bayesian inference.** Robust priors that limit the influence of outliers; heavy-tailed likelihoods; the relationship between robustness and Bayesian updating; the use of t-distributions instead of normals for heavy tails; Bayesian robustness to prior misspecification; the use of model averaging over multiple models; the relationship between robustness and Bayesian model criticism. Canonical references: Berger (1994); O'Hagan & Forster (2004); Gelman et al. (2013) on model checking.

## 4. Causal Inference Frontiers

**Causal inference with high-dimensional data.** Double machine learning (Chernozhukov et al. 2018); causal forests (Wager & Athey 2018); R-learner (Nie & Wager 2021); orthogonalization and Neyman orthogonality; the debiased machine learning framework; the theoretical guarantees for causal ML are growing but incomplete. Canonical references: Chernozhukov et al. (2018); Wager & Athey (2018); Nie & Wager (2021).

**Causal discovery and structure learning.** Constraint-based methods (PC algorithm Spirtes & Glymour 1991); score-based methods (GES Chickering 2002); hybrid methods; causal discovery from observational data with latent confounders; the relationship between causal discovery and causal identification is an active area; invariant causal prediction (Peters, Bühlmann & Meinshausen 2016) uses environment invariance; NOTEARS (Zheng et al. 2018) formulates structure learning as continuous optimization; DAG-GNN and other neural methods learn causal graphs; the faithfulness assumption (Spirtes et al. 2000) is a strong assumption that fails in some systems. Canonical references: Spirtes, Glymour & Scheines (2000); Peters, Bühlmann & Meinshausen (2016); Zheng et al. (2018) on NOTEARS.

**Transportability and generalizability.** Transporting causal effects across populations; the selection diagram framework (Bareinboim & Pearl 2016); generalizability of randomized trial results to target populations; the use of covariate shift and domain adaptation for causal inference; the relationship between transportability and distribution shift; the role of surrogate outcomes and principal stratification in transportability. Canonical references: Bareinboim & Pearl (2016); Tipton (2014) on generalizing trial results; Stuart et al. (2011) on transportability.

**Causal inference with network interference.** Spillover effects in social networks; the exposure mapping framework (Aronow & Samii 2017); causal inference under interference; the Horvitz–Thompson estimator for network treatments; the relationship between network structure and causal identification; partial interference assumptions; the use of randomization inference for network experiments. Canonical references: Aronow & Samii (2017); Forastiere, Airoldi & Mealli (2021) on exposure mappings.

## 5. Distribution Shift and Domain Adaptation

**Covariate shift and concept drift.** When the test distribution differs from training, standard inference fails; covariate shift (P(x) changes, P(y|x) stable) vs label shift (P(y) changes) vs concept drift (P(y|x) changes); importance weighting for covariate shift (Shimodaira 2000; Sugiyama et al. 2007); the relationship between distribution shift and causal inference — transportability is a form of covariate shift with causal structure. Canonical references: Shimodaira (2000); Sugiyama, Krauledat & Müller (2007) on covariate shift; Quionero-Candela et al. (2009) on dataset shift.

**Domain adaptation and transfer learning.** Domain-adversarial training; invariant risk minimization (Arjovsky et al. 2019); domain generalization; the use of multiple environments for robust prediction; the relationship between domain adaptation and causal invariance. Canonical references: Quionero-Candela et al. (2009); Arjovsky et al. (2019) on IRM.

**Fairness under distribution shift.** Fairness metrics under covariate shift; the transportability of fairness guarantees; the relationship between fairness and distribution shift in deployed ML systems. Canonical references: Barocas, Hardt & Narayanan (2019); Corbett-Davies & Goel (2018).

## 6. Sequential and Adaptive Methods

**Sequential analysis and anytime-valid inference.** Wald's sequential probability ratio test (1945); group-sequential methods (Jennison & Turnbull 2000); confidence sequences (Howard et al. 2021); e-values and e-processes (Ramdas, Grünwald, Vovk & Shafer 2023); always-valid p-values; the revival of sequential methods for modern A/B testing and clinical trials. Canonical references: Wald (1947); Howard et al. (2021); Ramdas et al. (2023).

**Adaptive experimental design.** Response-adaptive randomization; multi-armed bandits for adaptive experiments; Bayesian adaptive designs for clinical trials; the integration of sequential analysis with machine learning; the ethical and statistical trade-offs of adaptive designs; covariate-adaptive randomization for balance; the use of Bayesian decision theory for adaptive allocation; the relationship between adaptive design and reinforcement learning. Canonical references: Berry et al. (2010); Lattimore & Szepesvári (2020); Rosenberger & Lachin, *Randomization in Clinical Trials* (2016).

**Online learning and streaming.** Online convex optimization; regret bounds; follow-the-leader and exponential weights algorithms; online learning with bandit feedback; the connection to sequential hypothesis testing; the statistical foundations of online learning are growing; the relationship between online learning and stochastic approximation (Robbins & Monro 1951) is classical; modern online learning extends to deep learning (online SGD) and to bandit settings. Canonical references: Cesa-Bianchi & Lugosi, *Prediction, Learning, and Games* (2006); Shalev-Shwartz (2012) on online learning; Robbins & Monro (1951).

## 7. Scalable Bayesian Computation

**Variational inference.** Mean-field and structured variational inference; stochastic variational inference for massive datasets (Hoffman et al. 2013); black-box variational inference (Ranganath et al. 2014); the trade-off between computational efficiency and approximation quality; the geometry of variational posteriors. Canonical references: Blei, Kucukelbir & McAuliffe (2017); Hoffman et al. (2013); Ranganath et al. (2014).

**Approximate inference.** Laplace approximation; INLA (Rue, Martino & Chopin 2009); expectation propagation; integrated nested Laplace approximation for latent Gaussian models; the trade-off between accuracy and scalability. Canonical references: Rue, Martino & Chopin (2009); Rue & Held (2005).

**Neural posterior estimation and simulation-based inference.** Neural posterior estimation (Papamakarios & Murray 2016); neural likelihood estimation (Papamakarios, Sterratt & Murray 2019); neural ratio estimation (Hermans et al. 2020); simulation-based inference for intractable likelihoods; the connection to normalizing flows and amortized inference. Canonical references: Papamakarios & Murray (2016); Lueckmann et al. (2017); Cranmer, Brehmer & Louppe (2020).

**Distributed and federated Bayesian inference.** Distributed MCMC; federated Bayesian learning; privacy-preserving Bayesian inference; the integration of Bayesian methods with distributed computing; the challenge of maintaining calibration in federated settings; the use of secure aggregation for distributed posterior sampling; the relationship between federated learning and differential privacy. Canonical references: Kairouz et al. (2021); McMahan et al. (2017); Dwork & Roth (2014).

## 8. Uncertainty Quantification for Complex Systems

**UQ for scientific models.** Polynomial chaos expansion; surrogate modeling; Bayesian calibration of computer models (Kennedy & O'Hagan 2001); multi-fidelity methods; the propagation of uncertainty through nonlinear systems; verification and validation (V&V) of computational models. Canonical references: Santner, Williams & Notz (2003); O'Hagan (2006); Kennedy & O'Hagan (2001).

**UQ for machine learning.** Conformal prediction for distribution-free uncertainty (Vovk, Gammerman & Shafer 2005; Lei et al. 2018); calibration of probabilistic classifiers; uncertainty in deep learning — Bayesian neural networks, deep ensembles (Lakshminarayanan, Pritzel & Blundell 2017), Monte Carlo dropout (Gal & Ghahramani 2016); the relationship between aleatoric and epistemic uncertainty; the use of proper scoring rules for probabilistic forecast evaluation; the calibration of large language model uncertainty. Canonical references: Lei et al. (2018); Angelopoulos & Bates (2021); Lakshminarayanan et al. (2017); Gal & Ghahramani (2016).

**UQ for decision-making.** Value of information; decision-theoretic UQ; the integration of UQ with decision analysis; the communication of uncertainty to decision-makers; the calibration of probabilistic forecasts for decision support; the use of proper scoring rules for forecast evaluation; the relationship between UQ and risk management. Canonical references: Smith (2013); O'Hagan (2006); Gneiting & Raftery (2007) on scoring rules.

## 9. Inference for Dependent and Networked Data

**Spatial and spatiotemporal statistics.** Gaussian random fields; kriging; SPDE/GMRF representations for scalable spatial models (Lindgren, Rue & Lindström 2011); INLA for latent Gaussian models; spatiotemporal models for environmental data; the connection between spatial statistics and stochastic partial differential equations. Canonical references: Cressie (1993); Rue & Held (2005); Lindgren et al. (2011); Whittle (1954) on SPDE.

**Network statistics.** Exponential random graph models (Wasserman & Pattison 1996); stochastic blockmodels (Holland, Laskey & Leinhardt 1983); latent space models (Hoff, Raftery & Handcock 2002); temporal network models; the inference for network data is computationally challenging; the relationship between network structure and causal identification; the use of graph neural networks for network inference. Canonical references: Kolaczyk (2009); Snijders et al. (2010); Kipf & Welling (2017) on GCNs.

**Longitudinal and panel data.** Mixed-effects models; generalized estimating equations (Liang & Zeger 1986); joint longitudinal–survival models; dynamic panel models; the analysis of intensive longitudinal data (Bolger & Laurenceau 2013); functional data analysis for densely observed curves (Ramsay & Silverman 2005); the relationship between longitudinal models and state-space models. Canonical references: Diggle et al. (2002); Singer & Willett (2003); Ramsay & Silverman (2005).

## 10. Deep Dives: Selected Frontier Methods

**Causal forests and heterogeneous treatment effects.** Wager and Athey's causal forest (2018) extends random forests to estimate conditional average treatment effects (CATE) — the treatment effect as a function of covariates. The method uses "honest" splitting (separating data for tree structure from data for estimation), local centering (partialling out covariate effects), and variance estimation via infinitesimal jackknife. For statistics, causal forests represent a convergence of causal inference (potential outcomes, unconfoundedness) with machine learning (adaptive partitioning, ensemble methods). The open problems are substantial: theoretical guarantees for CATE estimation are incomplete; the method assumes unconfoundedness (untestable); and the interpretability of forest-based CATE estimates is limited — practitioners cannot easily explain *why* a particular subgroup has a different effect. Extensions to instrumental variables, panel data, and network interference are active research areas.

**Neural posterior estimation and simulation-based inference.** When the likelihood is intractable but the model can be simulated, simulation-based inference (SBI) methods learn the posterior directly from simulations: neural posterior estimation (Papamakarios & Murray 2016) trains a neural density estimator on (parameters, summary statistics) pairs; neural likelihood estimation learns the likelihood; neural ratio estimation learns the likelihood ratio for hypothesis testing. For statistics, SBI represents a paradigm shift: instead of deriving likelihoods analytically, we learn them from simulations. The open problems are calibration (does the learned posterior have correct coverage?), summary statistic selection (which features of the data matter?), and the curse of dimensionality (SBI struggles in high-dimensional parameter spaces). The method is particularly impactful in cosmology, neuroscience, and systems biology where simulators are complex but well-understood.

**Conformal prediction beyond exchangeability.** Classical conformal prediction requires exchangeability between calibration and test data — a strong assumption that fails under distribution shift. Recent work extends conformal to covariate shift (weighted conformal using likelihood ratios), label shift (using confusion matrices to reweight), and time series (adaptive conformal with online coverage tracking). The statistical challenge is maintaining coverage guarantees when the exchangeability assumption is violated: weighted conformal provides guarantees under known shift, adaptive conformal provides asymptotic guarantees under arbitrary drift, but finite-sample guarantees under unknown shift remain open. This is critical for deployment in changing environments — medical diagnostics with new patient populations, financial models with regime changes, autonomous systems with novel scenarios.

**Scalable Bayesian computation: from MCMC to variational inference.** Classical MCMC doesn't scale to massive data (each iteration requires a full-data likelihood evaluation) or high dimensions. Variational inference scales but sacrifices accuracy (the variational approximation may be poor). Recent work on *stochastic variational inference* (Hoffman et al. 2013) uses minibatches for massive data; *Hamiltonian variational inference* (HVP) combines HMC's geometry with VI's scalability; *Laplace approximations* and *INLA* provide deterministic alternatives for latent Gaussian models. The open problem is the accuracy-scalability tradeoff: when is VI accurate enough? When is MCMC necessary? The answer depends on the model, the data, and the inferential goals — a statistical judgment that lacks general theory.

## 11. Cross-Cutting Themes and Open Questions

**The role of assumptions.** Every frontier method rests on assumptions — unconfoundedness for causal forests, exchangeability for conformal, correct model specification for SBI. The statistical challenge is making these assumptions explicit and testable, or developing methods that are robust to their violation. The recent emphasis on *sensitivity analysis* and *robust inference* suggests the field is moving toward greater honesty about assumption dependence — but the tools for doing so are still developing.

**The theory-practice gap.** Many frontier methods have strong empirical performance but weak theoretical foundations: deep learning, causal forests, SBI, and conformal prediction all work well in practice but lack complete theory. The open problem is whether this gap can be closed — whether theory can catch up to practice, or whether practice must be constrained by theory. The answer likely depends on the stakes: for high-stakes decisions, theoretical guarantees may be essential; for exploratory research, empirical performance may suffice.

**The role of computation.** Modern statistics is inseparable from computation: algorithms, software, and hardware constrain what is feasible. The open problem is how to develop statistical theory that accounts for computational constraints — e.g., algorithms that are both statistically efficient and computationally tractable, or inference methods that are valid under approximate computation. This is an emerging area with no established framework.

## 12. Emerging Frontiers: Detailed Expositions

**Federated learning with statistical guarantees.** Federated learning trains models on distributed data without centralizing it — motivated by privacy (GDPR), competition, and data sovereignty. The statistical challenge is that local updates are noisy and heterogeneous; the global model must aggregate them without access to raw data. Recent work on *federated averaging* (McMahan et al. 2017) and *differentially private federated learning* provides partial solutions, but the statistical theory is incomplete: convergence guarantees are weak, privacy-utility tradeoffs are poorly understood, and the interaction between federated optimization and statistical inference is largely unexplored. The open problem is whether federated learning can provide the same statistical guarantees as centralized learning — or whether the privacy constraint fundamentally limits what can be learned.

**Neural operators and scientific machine learning.** Neural operators (DeepONet, Fourier Neural Operator) learn mappings between function spaces — e.g., from initial conditions to PDE solutions — enabling fast surrogate models for expensive simulations. For statistics, this connects to Gaussian processes (which also model functions) and to the broader question of how to do inference over infinite-dimensional objects. The statistical challenge is uncertainty quantification: neural operators provide point predictions but not calibrated uncertainty; recent work on *Bayesian neural operators* attempts to address this, but the theory is incomplete. The open problem is whether neural operators can be made statistically principled — providing not just predictions but calibrated uncertainty estimates.

**The statistical foundations of reinforcement learning.** Reinforcement learning (RL) — learning optimal policies through trial and error — is fundamentally a statistical problem: estimating value functions, balancing exploration and exploitation, handling partial observability. The connection to statistics is deep: contextual bandits are sequential decision problems with statistical guarantees; off-policy evaluation requires importance sampling and doubly robust estimation; the exploration-exploitation tradeoff is a bias-variance problem. Recent work on *statistical RL* — providing finite-sample guarantees for RL algorithms — is an active research area, but the theory is less developed than classical statistics.

**Quantum machine learning and quantum statistics.** Quantum computing promises exponential speedups for certain problems, but the statistical foundations are uncertain: quantum algorithms for linear algebra (HHL), optimization (QAOA), and sampling (quantum walks) may or may not provide practical advantages. The statistical question is whether quantum methods can improve statistical inference — e.g., quantum amplitude estimation for Monte Carlo integration, quantum kernel methods for classification. Recent work suggests potential advantages for specific problems, but the statistical theory is nascent and the practical impact is uncertain.

## 13. Synthesis: The Advanced Frontier of Statistics

The advanced frontier of statistics is defined by the convergence of classical rigor and modern flexibility: methods that are both statistically principled and computationally powerful. The open problems are substantial: theoretical foundations for deep learning remain incomplete; uncertainty quantification for complex models is an active research area; and the role of computation in statistical theory — how algorithms constrain what is feasible — is only beginning to be understood. This chapter has mapped the advanced frontiers; the corpus's computational chapters (Part XVI) and learning chapters (Part XV) treat the methods in depth, and Part XXX identifies the open problems that will shape the field's future.

## 14. Practical Guidance: When to Use Frontier Methods

**Use causal forests when:** you have observational data with unconfoundedness plausibly satisfied, you suspect heterogeneous treatment effects, and you need uncertainty estimates for the CATE. Caveats: the method assumes unconfoundedness (untestable), provides no causal guarantees beyond the assumptions, and can be slow for large datasets.

**Use simulation-based inference when:** the likelihood is intractable but the model can be simulated, you have substantial computational resources for simulation, and you can identify informative summary statistics. Caveats: SBI provides approximate posteriors whose calibration must be checked; summary statistic selection is critical; and the method struggles in high-dimensional parameter spaces.

**Use conformal prediction when:** you need distribution-free prediction sets with finite-sample coverage guarantees, your data are exchangeable (or approximately so), and you can afford a calibration set. Caveats: coverage guarantees fail under distribution shift; the method provides prediction sets, not point predictions; and the sets can be conservative (wider than necessary).

**Use scalable Bayesian methods when:** you have massive data or complex models where MCMC is infeasible, you can tolerate approximation error, and you need uncertainty quantification. Caveats: variational inference may be inaccurate for multimodal posteriors; Laplace approximations assume local Gaussianity; and the approximation quality must be checked.

## 15. The Path Forward: Integrating Frontier Methods

The advanced frontier of statistics is not a collection of isolated methods but an integrated framework: causal inference provides the language for questions about cause and effect; machine learning provides the tools for flexible modeling; uncertainty quantification provides the honesty about what we don't know; and computation provides the scale at which modern problems operate. The open problems are substantial — theory for deep learning, UQ for complex models, reproducibility at scale — but the field's history suggests they will be addressed through a combination of theoretical advances, methodological innovation, and cultural change. This chapter has mapped the advanced frontiers; the corpus's frontier chapters (Part XXX) and domain chapters (Part XVIII) treat the applications in depth.

## Conclusion / Synthesis

The advanced statistical research frontiers extend classical theory to the settings that modern data present: high dimensions, misspecification, complex dependence, sequential design, and massive scale. Each frontier represents a place where the classical assumptions — fixed dimension, iid data, correct specification, batch analysis — are being relaxed. The frontiers are interconnected: high-dimensional inference requires scalable computation; causal inference requires robust estimation; uncertainty quantification requires probabilistic models; the synthesis of these frontiers defines the next generation of statistical methodology. The computational frontiers (CH119) provide the algorithmic machinery; the research-intelligence chapter (CH120) maps the community and trends.

## Cross-References

- Chapter 118 (Advanced Statistical Research Frontiers; STAT-30-118)
- Chapter 117 (Foundational Open Problems; STAT-30-117)
- Chapter 119 (Emerging Computational Frontiers; STAT-30-119)
- Chapter 120 (Research Intelligence; STAT-30-120)
- Part XX "High-Dimensional/Modern" (STAT-20-xxx range)
- Part XVI "Computational Statistics" (STAT-16-xxx range)
- Part XV "Statistical Learning" (STAT-15-xxx range)

## References / Further Reading

- Buhlmann, P., van de Geer, S. (2011). *Statistics for High-Dimensional Data*. Springer.
- Wainwright, M. J. (2019). *High-Dimensional Statistics: A Non-Asymptotic Viewpoint*. Cambridge.
- Chernozhukov, V., et al. (2018). Double/debiased machine learning for treatment and structural parameters. *Econometrics Journal* 21, C1–C68.
- Wager, S., Athey, S. (2018). Estimation and inference of heterogeneous treatment effects using random forests. *JASA* 113, 1228–1242.
- Howard, S. R., Ramdas, A., McAuliffe, J., Sekhon, J. (2021). Time-uniform, nonparametric, nonasymptotic confidence sequences. *Annals of Statistics* 49, 1055–1080.
- Ramdas, A., Grünwald, P., Vovk, V., Shafer, G. (2023). Game-theoretic statistics and safe anytime-valid inference. *Statistical Science* 38, 576–601.
- Blei, D. M., Kucukelbir, A., McAuliffe, J. D. (2017). Variational inference: a review for statisticians. *JASA* 112, 859–877.
- Papamakarios, G., et al. (2021). Normalizing flows for probabilistic modeling and inference. *JMLR* 22, 1–64.
- Kennedy, M. C., O'Hagan, A. (2001). Bayesian calibration of computer models. *JRSS-B* 63, 425–464.
- Angelopoulos, A. N., Bates, S. (2021). A gentle introduction to conformal prediction and distribution-free uncertainty quantification. *Foundations and Trends in ML* 16(4), 494–591.
