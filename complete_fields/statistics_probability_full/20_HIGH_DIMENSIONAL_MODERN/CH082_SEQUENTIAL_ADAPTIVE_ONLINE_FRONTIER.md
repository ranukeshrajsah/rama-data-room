---
domain_id: STAT-20-082
title: Sequential, Adaptive, and Online Inference — Anytime-Valid Methods, Bandits, Change-Points, and Statistical Frontiers
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p20-21
keywords: [sequential analysis, SPRT, anytime-valid inference, e-values, confidence sequences, bandits, adaptive trials, streaming data, change-point detection, concept drift, optimal transport, topological data analysis, federated learning, differential privacy, quantum statistics]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/20_HIGH_DIMENSIONAL_MODERN/CH082_SEQUENTIAL_ADAPTIVE_ONLINE_FRONTIER.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Sequential, Adaptive, and Online Inference — Anytime-Valid Methods, Bandits, Change-Points, and Statistical Frontiers

## Abstract

Classical statistical inference assumes a fixed sample collected in advance. Modern data are often sequential, adaptive, or streaming: clinical trials stop early for efficacy, A/B tests peek at results, recommendation systems update continuously, and sensors stream indefinitely. This chapter develops the theory of inference that remains valid under optional stopping and adaptive data collection: the sequential probability ratio test (SPRT), group sequential designs, anytime-valid inference via e-values and e-processes, confidence sequences, always-valid p-values, and the martingale foundations that make them work. We then cover sequential experimentation—multi-armed bandits, adaptive trials, response-adaptive randomization—and streaming/change-point/drift detection. The chapter closes with frontier topics that are reshaping statistics: optimal transport/Wasserstein geometry, topological data analysis, functional data analysis, federated and privacy-preserving inference (differential privacy), quantum statistics, foundation-model evaluation, and open problems. The unifying theme is that validity under adaptivity is not free—it requires martingale structure, e-processes, or explicit anytime-valid constructions—but it is now a mature, practical toolkit.

## Keywords

sequential analysis, SPRT, anytime-valid inference, e-values, confidence sequences, bandits, adaptive trials, streaming data, change-point detection, concept drift, optimal transport, topological data analysis, federated learning, differential privacy, quantum statistics

## 1. Why Classical Inference Breaks Under Optional Stopping

### 1.1 The peeking problem

A fixed-sample $z$-test or $t$-test has type-I error $\alpha$ only if the sample size is fixed in advance. If an analyst inspects the data repeatedly and stops when $p < 0.05$, the actual type-I error can be several times nominal: for a normal mean with known variance, repeated testing at $\alpha = 0.05$ every 10 observations inflates type-I error to $\approx 0.26$ by $n = 100$ (Armitage, McPherson & Rowe 1969). This is the **optional stopping** problem, and it invalidates naive sequential analysis.

### 1.2 The martingale insight

The fix is to replace fixed-sample test statistics with **martingales** or **supermartingales** under the null. If $M_t$ is a nonnegative supermartingale with $M_0 = 1$ under $H_0$, then by Ville's inequality

$$\Pr_{H_0}\left(\sup_{t \ge 0} M_t \ge 1/\alpha\right) \le \alpha,$$

the probability that $M_t$ ever crosses $1/\alpha$ is at most $\alpha$, *regardless of when or how often one looks*. This is the foundation of anytime-valid inference: test by monitoring $M_t$ and reject when $M_t \ge 1/\alpha$; the type-I error is controlled at every time and under any stopping rule.

## 2. Sequential Probability Ratio Test and Group Sequential Designs

### 2.1 SPRT

Wald's **sequential probability ratio test** (Wald 1945) tests $H_0: \theta = \theta_0$ vs. $H_1: \theta = \theta_1$ by accumulating the log-likelihood ratio

$$\Lambda_t = \log \frac{f_1(X_1, \dots, X_t)}{f_0(X_1, \dots, X_t)} = \sum_{i=1}^t \log \frac{f_1(X_i)}{f_0(X_i)}.$$

Continue sampling while $A < \Lambda_t < B$; accept $H_1$ if $\Lambda_t \ge B = \log((1-\beta)/\alpha)$, accept $H_0$ if $\Lambda_t \le A = \log(\beta/(1-\alpha))$. Wald showed the SPRT is **optimal**: among all tests with type-I $\le \alpha$ and type-II $\le \beta$, it minimizes the expected sample size under both hypotheses. The boundaries are approximate; exact boundaries require solving integral equations (Siegmund 1985).

### 2.2 Group sequential designs

In practice, interim analyses are done at a few pre-specified times (e.g., after 25%, 50%, 75% of planned enrollment). **Group sequential tests** adjust the critical values at each look so that the overall type-I error is $\alpha$. The canonical method is **O'Brien–Fleming** (1979): very conservative early, approaching the fixed-sample critical value at the final look; or **Pocock** (1977): constant critical value across looks, less conservative early. The **alpha-spending function** (Lan & DeMets 1983) generalizes this: allocate type-I error over information time $t$ via a spending function $\alpha(t)$, allowing flexible interim schedules. These designs are standard in clinical trials (Chapter on adaptive trials, Part XVIII; see also Chapter 009).

### 2.3 Confidence sequences

A **confidence sequence** (CS) is a sequence of confidence intervals $C_t$ such that

$$\Pr\left(\theta \in C_t \text{ for all } t \ge 1\right) \ge 1 - \alpha,$$

simultaneously over all $t$—not just at a fixed time. CSs are the estimation counterpart of anytime-valid tests. For a Gaussian mean with known variance, the **law of the iterated logarithm (LIL)** gives a CS of width $O(\sqrt{\log\log t / t})$; modern constructions via time-uniform concentration inequalities (Howard et al. 2021) give CSs for means, quantiles, and other functionals. CSs are the practical tool for monitoring experiments without pre-specifying the sample size.

## 3. E-Values, E-Processes, and Anytime-Valid Testing

### 3.1 E-values

An **e-value** $E$ for a null $H_0$ is a nonnegative random variable with $\mathbb{E}_{H_0}[E] \le 1$. E-values are the modern unifying object for anytime-valid inference (Vovk & Wang 2021; Ramdas et al. 2023):

- **Products of e-values are e-values:** if $E_1, \dots, E_t$ are e-values for the same null (possibly dependent), then $\prod E_i$ is an e-value for the joint null. This gives sequential testing: reject when $\prod E_i \ge 1/\alpha$.
- **E-to-p calibration:** $p = 1/E$ is a valid $p$-value but conservative; better calibrations exist (Vovk & Wang 2021).
- **E-BH:** the e-value analog of Benjamini–Hochberg controls FDR under arbitrary dependence (Wang & Ramdas 2022; Chapter 078).

### 3.2 E-processes and test martingales

An **e-process** is a nonnegative supermartingale $(E_t)$ with $E_0 = 1$ under $H_0$—a sequential family of e-values. Test martingales are the special case where $E_t$ is a martingale. The **numéraire e-process** and **growth-rate-optimal (GRO)** e-processes maximize the expected log-growth under alternatives, giving the fastest detection (Ramdas et al. 2023). E-processes subsume SPRT (the likelihood ratio is an e-process), confidence sequences, and anytime-valid $p$-values.

### 3.3 Anytime-valid p-values and confidence sequences

An **anytime-valid p-value** $p_t$ satisfies $\Pr_{H_0}(\inf_t p_t \le \alpha) \le \alpha$—it can be monitored continuously without inflating error. Constructed from e-processes via $p_t = \min(1, 1/E_t)$ or via martingale methods. **Confidence sequences** are the dual: intervals valid simultaneously over all $t$. The modern software (`confseq`, `evalues`, `SafeStats` R packages) makes these practical.

## 4. Sequential Experimentation: Bandits and Adaptive Trials

### 4.1 Multi-armed bandits

A **multi-armed bandit (MAB)** is a sequential decision problem: at each round $t$, choose an arm $A_t \in \{1, \dots, K\}$ and observe reward $Y_t \sim \nu_{A_t}$. The goal is to maximize cumulative reward (or minimize regret)

$$R_T = \sum_{t=1}^T \left( \mu^* - \mu_{A_t} \right), \qquad \mu^* = \max_k \mu_k,$$

where $\mu_k = \mathbb{E}[Y | A = k]$. The explore–exploit trade-off is the central tension: pull the best-known arm (exploit) vs. learn about uncertain arms (explore). Regret lower bounds are $\Omega(\sqrt{KT})$ for stochastic bandits and $\Omega(\sqrt{dT})$ for linear bandits (Lattimore & Szepesvári 2020).

### 4.2 Bandit algorithms

- **$\varepsilon$-greedy:** explore with probability $\varepsilon$, else exploit; simple but suboptimal.
- **Upper confidence bound (UCB):** pull $\arg\max_k \hat\mu_k + c\sqrt{\log t / N_k}$; achieves $O(\sqrt{KT\log T})$ regret.
- **Thompson sampling:** maintain a posterior over arm means, sample from it, pull the best sample; often best in practice, Bayes-optimal for some problems.
- **LinUCB / linear Thompson sampling:** for contextual bandits with $d$-dimensional features, regret $O(d\sqrt{T})$.
- **EXP3 / adversarial bandits:** for non-stochastic rewards, regret $O(\sqrt{KT\log K})$.

Bandits power recommendation systems, clinical trial dose-finding, online advertising, and A/B testing. The statistical challenge is valid inference *after* adaptive data collection—the same optional-stopping problem as Section 1, now with treatment assignment depending on past outcomes.

### 4.3 Adaptive clinical trials

**Response-adaptive randomization (RAR)** adjusts allocation probabilities based on accumulating outcome data—e.g., assign more patients to the better arm. **Bayesian adaptive designs** use posterior probabilities of benefit/harm to stop early or adjust allocation. **Multi-arm multi-stage (MAMS)** trials test several treatments against control with interim dropping of futile arms. These designs are statistically valid when they use proper sequential boundaries (alpha-spending, always-valid p-values) but require careful pre-specification and independent data monitoring committees. The regulatory standard remains conservative: most adaptive designs still use group sequential boundaries rather than pure bandit algorithms.

### 4.4 Always-valid inference in adaptive experiments

When treatment assignment depends on past data, standard confidence intervals are invalid. Solutions: (i) use e-processes/confidence sequences for the treatment effect; (ii) use inverse-propensity-weighted estimators with adaptive weights; (iii) restrict to designs where assignment depends only on past data and use martingale CLTs. The `SafeStats` and `confseq` packages implement anytime-valid confidence intervals for means and quantiles.

## 5. Streaming Data, Change-Points, and Drift

### 5.1 Streaming and online estimation

For data arriving sequentially $X_1, X_2, \dots$, **online estimation** updates parameters incrementally: stochastic gradient descent, online Newton methods, recursive least squares, and exponential forgetting. **Streaming algorithms** (Cormode & Muthukrishnan 2005) maintain approximate statistics (counts, quantiles, heavy hitters) with sublinear memory via sketches (Count-Min, AMS, t-digest). The statistical challenge is that streaming estimators must balance recency (forget old data) vs. stability (use all data), and their uncertainty quantification must account for the adaptive collection.

### 5.2 Change-point detection

A **change-point** is a time $\tau$ where the data-generating distribution changes: $X_t \sim P_0$ for $t \le \tau$, $X_t \sim P_1$ for $t > \tau$. Methods:

- **CUSUM** (cumulative sum): monitor $S_t = \sum_{i \le t} (X_i - \mu_0)$; alarm when $|S_t|$ exceeds a boundary. Optimal for detecting mean shifts in Gaussian data (Lorden 1971; Moustakides 1986).
- **Bayesian online change-point detection (BOCPD):** maintains a posterior over the run length $r_t$ (time since last change point) via a hazard function and predictive likelihoods; handles multiple changes and gives posterior probabilities (Adams & MacKay 2007).
- **E-divisive / energy distance:** nonparametric change-point detection using energy statistics (Matteson & James 2014).
- **Subspace methods:** for high-dimensional data, detect changes in principal subspaces.

### 5.3 Concept drift

**Concept drift** is a specific change-point where $P(Y|X)$ changes while $P(X)$ may stay fixed (real drift) or both change (virtual drift). Detection: monitor predictive performance (rolling error), feature distributions (PSI, MMD), or residuals. Adaptation: retrain on recent data, use online learning, or maintain ensemble of models with drift detection. Drift is the deployed-ML version of nonstationarity in time series (Part X).

## 6. Frontier Topics in Statistical Theory

### 6.1 Optimal transport and Wasserstein geometry

**Optimal transport (OT)** defines a distance between probability distributions as the minimum cost of moving mass: the **Wasserstein distance** $W_p(\mu, \nu) = (\inf_{\pi \in \Pi(\mu,\nu)} \int \|x - y\|^p d\pi)^{1/p}$. OT provides a geometry on the space of distributions, enabling barycenters, geodesics, and distributional regression (Panaretos & Zemel 2019). Applications: domain adaptation (aligning source/target distributions), generative modeling (Wasserstein GANs), single-cell genomics (Wasserstein barycenters for trajectory inference), and causal inference (Wasserstein DRO for robust estimation). The statistical theory of OT—sample complexity, central limit theorems, entropic regularization—is an active area (Hundrieser et al. 2024).

### 6.2 Topological data analysis

**TDA** studies the shape of data via persistent homology: build a filtration of simplicial complexes (e.g., Vietoris–Rips) from a point cloud, track birth/death of topological features (connected components, loops, voids) across scales, and summarize by **persistence diagrams**. Statistical inference on persistence diagrams uses bottleneck/Wasserstein distances and stability theorems (Chazal et al. 2014). Applications: materials science, neuroscience, cosmology, and any domain where shape matters more than coordinates. TDA is complementary to manifold learning and kernel methods.

### 6.3 Functional data analysis

**FDA** treats curves, surfaces, and functions as data: represent them in bases (splines, Fourier, wavelets), model with functional PCA, and perform inference on function-valued parameters (Ramsay & Silverman 2005). FDA is the statistical framework for densely observed time series, spectroscopy, growth curves, and handwriting. Modern extensions include function-on-scalar regression, dynamic functional models, and FDA for sparse/irregular observations.

### 6.4 Federated and privacy-preserving inference

**Federated learning** trains models on decentralized data without centralizing raw observations (McMahan et al. 2017). Statistical challenges: client heterogeneity, communication constraints, privacy. **Differential privacy (DP)** adds calibrated noise to queries or gradients to bound the information leaked about any individual (Dwork & Roth 2014). DP-stats combines DP with valid inference: private confidence intervals, private hypothesis tests, and private empirical risk minimization. The trade-off between privacy ($\epsilon$) and utility is fundamental; recent work on **Gaussian DP** and **concentrated DP** gives tighter composition. Federated + DP is the standard for cross-institutional medical research.

### 6.5 Quantum statistics

**Quantum statistics** studies inference problems where the data are quantum states or measurements: quantum state tomography, quantum hypothesis testing, quantum channel estimation, and quantum metrology (Paris 2009). The quantum Cramér–Rao bound replaces the classical Fisher information; entanglement can improve estimation rates. Quantum statistics is nascent but growing with quantum computing; it connects to quantum information theory and will matter as quantum devices produce data.

### 6.6 Foundation models and generative AI statistics

**Foundation models** (large language models, diffusion models, vision transformers) are statistical objects trained on massive data. Statistical questions: How to evaluate them rigorously (beyond benchmarks)? How to quantify their uncertainty? How to test for bias, leakage, and memorization? How to do valid inference when the "model" is a black box? Emerging methods: conformal prediction for LLM outputs, influence functions for memorization detection, Shapley-value data attribution, and statistical tests for distributional properties of generated text. The statistical theory of foundation models is a major open frontier (Chapter 030).

## 7. Open Problems

- **Always-valid inference for complex estimands:** e-processes are mature for means and simple parameters; extending to high-dimensional, causal, and survival estimands is open.
- **Bandits with interference:** networked bandits (where arms affect each other) lack mature theory.
- **Change-point detection in high dimensions:** most methods are univariate or low-dimensional; HD change-point theory is incomplete.
- **Private inference at scale:** DP + valid uncertainty quantification + federated learning is technically hard and statistically underexplored.
- **Quantum statistics:** the statistical theory of quantum measurement and inference is still being built.
- **Foundation-model statistics:** rigorous statistical evaluation, uncertainty quantification, and inference for LLMs and generative models are wide open.

## 8. Synthesis

Sequential, adaptive, and online inference extends classical statistics to data that arrive over time, are collected adaptively, or stream indefinitely. The core insight is martingale structure: anytime-valid inference requires test statistics that are supermartingales under the null, giving type-I error control under optional stopping via Ville's inequality. E-values and e-processes unify SPRT, confidence sequences, and always-valid p-values; group sequential designs (O'Brien–Fleming, alpha-spending) remain the clinical-trial standard. Bandits and adaptive trials optimize sequential decisions but require careful inference post-adaptation. Change-point detection and drift monitoring handle nonstationarity. Frontier topics—optimal transport, TDA, FDA, federated/DP inference, quantum statistics, foundation-model evaluation—represent where statistical theory is actively expanding. The unifying lesson: validity under adaptivity is achievable but must be built in, not assumed.

## Cross-References

- Chapter 078 (High-Dimensional Inference; STAT-20-078) — e-values, FDR control, knockoffs.
- Chapter 081 (Uncertainty Quantification and Predictive Inference; STAT-20-081) — conformal prediction, online conformal.
- Chapter 080 (Causal Machine Learning; STAT-20-080) — adaptive trials, sequential causal inference.
- Part VI (Statistical Inference) — hypothesis testing, confidence intervals.
- Part X (Time Series) — change-points, nonstationarity, state-space models.
- Part XVIII (Domain Sciences) — clinical trials, adaptive designs, bandits in trials.
- Part XXX (Research Frontiers) — foundation models, quantum stats, open problems.

## References / Further Reading

- Adams, R. P., & MacKay, D. J. C. (2007). Bayesian online changepoint detection. *arXiv:0710.3742*.
- Armitage, P., McPherson, C. K., & Rowe, B. C. (1969). Repeated significance tests on accumulating data. *Journal of the Royal Statistical Society, Series A*, 132(2), 235–244.
- Chazal, F., et al. (2014). The structure and stability of persistence modules. *SpringerBriefs in Mathematics*.
- Cormode, G., & Muthukrishnan, S. (2005). An improved data stream summary: the count-min sketch and its applications. *Journal of Algorithms*, 55(1), 58–75.
- Dwork, C., & Roth, A. (2014). The algorithmic foundations of differential privacy. *Foundations and Trends in Theoretical Computer Science*, 9(3–4), 211–407.
- Howard, S. R., Ramdas, A., McAuliffe, J., & Sekhon, J. (2021). Time-uniform, nonparametric, nonasymptotic confidence sequences. *Annals of Statistics*, 49(2), 1055–1080.
- Hundrieser, S., Staudt, T., & Munk, A. (2024). Limit theorems for entropic optimal transport plans and applications. *Annals of Applied Probability*.
- Lattimore, T., & Szepesvári, C. (2020). *Bandit Algorithms*. Cambridge University Press.
- Lorden, G. (1971). Procedures for reacting to a change in distribution. *Annals of Mathematical Statistics*, 42(6), 1897–1908.
- McMahan, B., et al. (2017). Communication-efficient learning of deep networks from decentralized data. *AISTATS*.
- Moustakides, G. V. (1986). Optimal stopping times for detecting changes in distributions. *Annals of Statistics*, 14(4), 1379–1387.
- O'Brien, P. C., & Fleming, T. R. (1979). A multiple testing procedure for clinical trials. *Biometrics*, 35(3), 549–556.
- Panaretos, V. M., & Zemel, Y. (2019). Statistical aspects of Wasserstein distances. *Annual Review of Statistics and Its Application*, 6, 405–431.
- Paris, M. G. A. (2009). Quantum estimation for quantum technology. *International Journal of Quantum Information*, 7(1), 125–137.
- Pocock, S. J. (1977). Group sequential methods in the design and analysis of clinical trials. *Biometrika*, 64(2), 191–199.
- Ramsay, J. O., & Silverman, B. W. (2005). *Functional Data Analysis* (2nd ed.). Springer.
- Ramdas, A., Grünwald, P., Vovk, V., & Shafer, G. (2023). Game-theoretic statistics and safe anytime-valid inference. *Statistical Science*, 38(4), 576–601.
- Siegmund, D. (1985). *Sequential Analysis: Tests and Confidence Intervals*. Springer.
- Vovk, V., & Wang, R. (2021). E-values: calibration, combination, and applications. *Annals of Statistics*, 49(3), 1736–1754.
- Wald, A. (1945). Sequential tests of statistical hypotheses. *Annals of Mathematical Statistics*, 16(2), 117–186.
- Wang, R., & Ramdas, A. (2022). False discovery rate control with e-values. *Journal of the Royal Statistical Society, Series B*, 84(3), 822–852.
