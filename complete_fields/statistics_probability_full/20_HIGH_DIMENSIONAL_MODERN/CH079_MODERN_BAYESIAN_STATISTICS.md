---
domain_id: STAT-20-079
title: Modern Bayesian Statistics — Hierarchical Models, Nonparametrics, Gaussian Processes, Probabilistic Programming, and Scalable Inference
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p20-21
keywords: [modern Bayesian statistics, hierarchical models, Gaussian processes, Dirichlet process, BART, Bayesian model averaging, Bayesian neural networks, probabilistic programming, variational inference, scalable inference, posterior predictive checking]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/20_HIGH_DIMENSIONAL_MODERN/CH079_MODERN_BAYESIAN_STATISTICS.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Modern Bayesian Statistics — Hierarchical Models, Nonparametrics, Gaussian Processes, Probabilistic Programming, and Scalable Inference

## Abstract

Bayesian statistics has moved far beyond conjugate analysis. This chapter surveys the modern toolkit: hierarchical/multilevel models that partial-pool information across groups; Bayesian nonparametric priors (Dirichlet processes, Gaussian processes, Pitman–Yor) that let the data determine complexity; ensemble methods like BART; Bayesian model averaging and stacking; Bayesian neural networks; and the probabilistic-programming revolution (Stan, PyMC, Turing.jl) that separates model specification from inference. We treat scalable and distributed inference—Hamiltonian Monte Carlo, variational inference, Laplace approximations, INLA, and amortized neural posterior estimation—plus the modern workflow of prior predictive checking, posterior predictive checking, and simulation-based calibration. The chapter emphasizes that Bayesian computation is now a first-class statistical discipline, and that "Bayesian" no longer implies a single computational path: the choice among exact MCMC, approximate inference, and amortized methods is itself a statistical decision with bias–variance consequences.

## Keywords

modern Bayesian statistics, hierarchical models, Gaussian processes, Dirichlet process, BART, Bayesian model averaging, Bayesian neural networks, probabilistic programming, variational inference, scalable inference, posterior predictive checking

## 1. The Modern Bayesian Workflow

### 1.1 From conjugacy to computation

Classical Bayesian exposition (Chapter on Bayesian foundations, Part VII) emphasized conjugate priors because pre-MCMC computation was infeasible. Modern Bayesian statistics is defined by three developments: (i) generic samplers (Metropolis–Hastings, Gibbs, HMC/NUTS) that handle arbitrary differentiable models; (ii) approximate inference (variational, Laplace, INLA, amortized) that scales to large data; (iii) probabilistic programming languages that let the analyst write the generative model and let software derive the posterior. The Bayesian *workflow*—prior elicitation, prior predictive checking, model fitting, posterior predictive checking, sensitivity analysis—has become as important as the estimator itself (Gelman et al. 2020).

### 1.2 What "Bayesian" buys—and costs

Posterior distributions give coherent uncertainty quantification, natural hierarchical structure, and predictive distributions in one object. The costs: prior sensitivity (especially with weak data), computational burden, and the need for diagnostics (R-hat, ESS, divergences) that frequentist pipelines rarely require. Modern practice treats these as routine, not optional.

## 2. Hierarchical and Multilevel Models

### 2.1 The partial-pooling model

The canonical hierarchical model:

$$y_{ij} \sim N(\theta_j, \sigma^2), \qquad \theta_j \sim N(\mu, \tau^2), \qquad \mu \sim N(0, 10^6), \quad \tau \sim \text{half-Cauchy}(0, 25),$$

for groups $j = 1,\dots,J$ and observations $i = 1,\dots,n_j$. The group effects $\theta_j$ are *partially pooled*: when $\tau$ is small, estimates shrink toward the grand mean $\mu$; when $\tau$ is large, they are nearly independent. The amount of pooling is learned from the data via the marginal likelihood of $\tau$. This is **empirical Bayes in spirit but fully Bayesian** because $\tau$ gets a posterior rather than a point estimate.

### 2.2 Why hierarchical modeling is the modern default

- It handles unbalanced designs, small groups, and missing covariates naturally.
- It propagates uncertainty across levels—group-level uncertainty feeds into population-level inference.
- It subsumes fixed-effects and random-effects models as limiting cases.
- It is the standard for meta-analysis (Chapter on meta-analysis, Part XVIII), small-area estimation (Part V), and multilevel educational/health data.

### 2.3 Non-centered parameterization

When $\tau$ is near zero, the centered parameterization $\theta_j \sim N(\mu, \tau^2)$ creates a funnel geometry that cripples HMC. The **non-centered** reparameterization $\theta_j = \mu + \tau z_j$, $z_j \sim N(0,1)$, removes the funnel and is now standard practice in Stan, PyMC, and Turing.jl.

## 3. Bayesian Nonparametric Priors

### 3.1 Dirichlet process and mixtures

The **Dirichlet process** $DP(\alpha, G_0)$ is a distribution over distributions: draws $G \sim DP(\alpha, G_0)$ are discrete with atoms at $G_0$'s support, and the number of distinct values in $n$ draws grows like $\alpha \log n$. Used as a prior on the mixing distribution in **Dirichlet process mixtures**

$$y_i \sim F, \qquad F \sim DP(\alpha, F_0),$$

it yields a countably infinite mixture model where the effective number of clusters is inferred. Pitman–Yor processes generalize with a discount parameter controlling tail behavior. Applications: clustering with unknown $K$, density estimation, species-sampling problems, and Bayesian nonparametric regression (Lo 1984; Escobar & West 1995).

### 3.2 Gaussian processes

A **Gaussian process** $f \sim GP(m, k)$ is a distribution over functions: any finite set of evaluations $(f(x_1), \dots, f(x_n))$ is jointly Gaussian with mean $m(x_i)$ and covariance $k(x_i, x_j)$. GPs are the Bayesian analog of kernel methods: they give a posterior over functions, closed-form posterior mean/variance for regression (Rasmussen & Williams 2006), and natural uncertainty quantification. Kernel choice encodes smoothness; automatic relevance determination (ARD) kernels learn per-input relevance. GPs scale as $O(n^3)$ naively; sparse/variational approximations (Titsias 2009; Hensman et al. 2013) extend to $n \sim 10^5$–$10^6$.

### 3.3 BART: Bayesian additive regression trees

**Bayesian Additive Regression Trees** (Chipman, George & McCulloch 2010) model

$$f(x) = \sum_{m=1}^M g_m(x), \qquad g_m \text{ a regression tree with leaf parameters } \mu_{m\ell},$$

with a prior favoring small trees and a Metropolis–Hastings sampler over tree structures. BART is a Bayesian ensemble method competitive with gradient boosting for tabular prediction, with coherent uncertainty intervals and automatic interaction detection. It has become a standard tool in causal inference (Bayesian causal forests, Chapter 080) and in applied ML where uncertainty matters.

### 3.4 Other nonparametric priors

- **Bayesian bootstrap** (Rubin 1981; Newton, Polson & Xu 2021): reweights observations via Dirichlet weights, giving a nonparametric posterior over functionals.
- **Dependent Dirichlet processes / stick-breaking:** spatial and temporal extensions.
- **Beta processes / Indian buffet process:** feature allocation.
- **Gaussian process classification and Cox process models:** for non-Gaussian likelihoods, inference typically requires Laplace approximation or sparse GP methods.

## 4. Model Averaging, Shrinkage, and Neural Networks

### 4.1 Bayesian model averaging

When the model itself is uncertain, BMA averages predictions over a set of models $M_1, \dots, M_K$:

$$p(y_{\mathrm{new}} | y) = \sum_k p(y_{\mathrm{new}} | M_k, y)\, p(M_k | y),$$

with posterior model probabilities $p(M_k | y) \propto p(y | M_k) p(M_k)$. The marginal likelihood $p(y | M_k)$ is the key object; it automatically penalizes complexity (Occam's razor). Computation is hard because the model space is huge; practical approaches use MCMC over models (Carlin & Chib 1995), Occam's window, or modern stacking.

### 4.2 Bayesian stacking and model criticism

**Stacking** (Yao, Vehtari & Gelman 2018) replaces BMA's hard model averaging with a convex combination of predictive distributions weighted by leave-one-out predictive performance—a pragmatic, often better-calibrated alternative that avoids trusting marginal likelihoods. **Bayesian model criticism** via posterior predictive checks (Section 7) diagnoses where the model fails.

### 4.3 Bayesian neural networks

Neural networks with priors on weights and a likelihood give a **Bayesian neural network (BNN)**. Exact posterior inference is intractable for deep networks; practical approaches include mean-field variational inference (Blundell et al. 2015), MC dropout (Gal & Ghahramani 2016), deep ensembles (Lakshminarayanan, Pritzel & Blundell 2017) as an approximate Bayesian method, and Laplace approximations. BNNs matter because they provide predictive uncertainty for deep models, though the quality of that uncertainty depends heavily on the prior and the approximation—deep ensembles often outperform true BNN posteriors in practice (Ovadia et al. 2019).

## 5. Probabilistic Programming

### 5.1 The idea

A **probabilistic programming language (PPL)** lets the user write the generative model—priors, likelihood, missing data, latent structure—and the system automatically derives the posterior via symbolic or automatic differentiation, then samples or optimizes. Stan (Carpenter et al. 2017) uses Hamiltonian Monte Carlo with the No-U-Turn Sampler (NUTS, Hoffman & Gelman 2014); PyMC (Salvatier, Wiecki & Fonnesbeck 2016) wraps PyTensor/Aesara with NUTS and ADVI; Turing.jl (Ge, Xu & Ghahramani 2018) provides a Julia PPL with HMC, SMC, and variational inference; NumPyro (Bingham et al. 2019) brings PyMC-style modeling to JAX.

### 5.2 What PPLs change

- Model development time drops from weeks to days; complex hierarchical models are accessible to non-specialists.
- Automatic differentiation removes hand-derived gradients, enabling HMC on arbitrary differentiable models.
- The same model code can be fit with MCMC, ADVI, or MAP, enabling approximation comparisons.
- Diagnostics (divergences, treedepth, R-hat, ESS) are built in.

### 5.3 Limitations

PPLs do not solve statistical problems: misspecified models still give confidently wrong posteriors; HMC fails on discrete-heavy or funnel geometries; ADVI can be badly biased; and model-checking remains the analyst's responsibility. The language is a means, not a guarantee.

## 6. Scalable and Distributed Inference

### 6.1 Hamiltonian Monte Carlo and NUTS

HMC uses gradient information to propose distant, low-rejection moves along level sets of the posterior, avoiding the random-walk behavior of Metropolis. NUTS adaptively sets the trajectory length, making HMC practical for hundreds-to-thousands of parameters. Cost per leapfrog step is one gradient evaluation; total cost scales with posterior geometry, not just dimension.

### 6.2 Variational inference

**Mean-field ADVI** approximates the posterior by a product of simpler distributions (e.g., independent Gaussians) and optimizes the evidence lower bound (ELBO). It is fast but underestimates posterior variance and can miss multimodality. **Normalizing flows** and **structured variational families** improve fidelity at higher cost.

### 6.3 Laplace approximation and INLA

The **Laplace approximation** fits a Gaussian around the posterior mode; cheap and often adequate for weakly non-Gaussian posteriors. **INLA** (Rue, Martino & Chopin 2009) approximates latent Gaussian models (including GPs, spatial models, time series) via nested Laplace approximations—deterministic, fast, and accurate for the large class of models with Gaussian latent fields and non-Gaussian likelihoods.

### 6.4 Amortized and simulation-based inference

**Amortized inference** trains a neural network to map data to posterior parameters once, then reuses it for new datasets—useful when many similar inference problems arise (e.g., simulator-based models). **Neural posterior estimation** (Papamakarios & Murray 2016), **neural likelihood estimation**, and **neural ratio estimation** are modern simulation-based inference methods for models where the likelihood is intractable but simulation is cheap (Chapter on simulation-based inference, Part XXX; see also Chapter 030 frontiers).

## 7. Prior and Posterior Predictive Checking

### 7.1 Prior predictive checking

Before fitting, simulate $y^{\mathrm{rep}} \sim p(y | \theta)$ with $\theta \sim p(\theta)$ and check whether the simulated data resemble plausible real data. This catches absurd priors (e.g., a prior on a variance that generates negative values or absurd scales) before they contaminate the analysis.

### 7.2 Posterior predictive checking

After fitting, draw $\theta^{(s)} \sim p(\theta | y)$ and $y^{\mathrm{rep}(s)} \sim p(y | \theta^{(s)})$, then compare test statistics $T(y^{\mathrm{rep}})$ vs. $T(y)$. A Bayesian $p$-value

$$p_{\mathrm{B}} = \Pr(T(y^{\mathrm{rep}}) \ge T(y) | y)$$

near 0 or 1 signals misfit. Caveats: $p_{\mathrm{B}}$ is not a frequentist $p$-value; it has a tendency toward 0.5 under correct models and can be insensitive to certain alternatives (Gelman, Meng & Stern 1996; Bayarri & Berger 2000). **Simulation-based calibration (SBC)** (Talts, Betancourt & Simpson 2018) checks the entire inference pipeline—if the model and sampler are correct, the rank statistics of true parameters among posterior draws are uniform.

## 8. Diagnostics and Software

### 8.1 Convergence diagnostics

- **$\hat R$ (potential scale reduction factor, Gelman & Rubin 1992):** compares within- vs. between-chain variance; values near 1 indicate convergence. Modern threshold $\hat R < 1.01$.
- **Effective sample size (ESS):** number of independent draws the MCMC sample is worth; should exceed $\sim 400$ for key parameters.
- **Divergences (HMC):** indicate regions of high curvature the integrator cannot traverse; fix via reparameterization, increased `adapt_delta`, or non-centered parameterization.
- **Trace plots, autocorrelation, treedepth saturation:** visual and numerical checks that are cheap and essential.

### 8.2 Software ecosystem

Stan (via CmdStan, rstan, cmdstanpy, pystan), PyMC, NumPyro, Turing.jl, NIMBLE, JAGS, BUGS (legacy), TensorFlow Probability, Pyro, Edward2, NumPyro, and specialized packages for GPs (GPflow, GPyTorch, scikit-learn), BART (bartMachine, BART), and survival (survHE, rstanarm). Chapter 085 surveys these in detail.

## 9. Limitations and Frontiers

- **Prior sensitivity:** with weak data, posterior conclusions can swing wildly with prior choice; sensitivity analysis is mandatory.
- **Computation remains the bottleneck:** exact Bayes is feasible only for moderate models; approximation quality is model-dependent.
- **Model checking is underused:** posterior predictive checks catch gross misfit but miss subtle issues; SBC is more rigorous but expensive.
- **Deep BNN uncertainty is unreliable:** MC dropout and mean-field VI often produce overconfident or poorly calibrated uncertainties; deep ensembles are a pragmatic but not fully Bayesian fix.
- **Scalable exact Bayes is unsolved:** data subsampling breaks detailed balance; divide-and-conquer (Wang & Dunson 2013; Srivastava, Cevher & Duchi 2015) and consensus Monte Carlo are approximations with their own biases.

## 10. Synthesis

Modern Bayesian statistics is a computational and modeling discipline, not a single estimator. Hierarchical models partial-pool information across groups; nonparametric priors (Dirichlet process, Gaussian process, Pitman–Yor, BART) let complexity be learned; model averaging and stacking handle model uncertainty; Bayesian neural networks extend Bayes to deep learning. Probabilistic programming languages have democratized access by separating model specification from inference, while Hamiltonian Monte Carlo, variational inference, Laplace/INLA, and amortized neural methods provide a spectrum of fidelity–speed trade-offs. The workflow—prior predictive checking, fitting with diagnostics, posterior predictive checking, SBC, sensitivity analysis—is as important as the model. The remaining challenges are prior sensitivity, approximation bias, and scaling exact inference to massive data; these are active research frontiers (Chapter 030).

## Cross-References

- Chapter 082 (Sequential, Adaptive, and Online Inference; STAT-20-082) — Bayesian sequential updating and e-processes.
- Chapter 080 (Causal Machine Learning and Modern Causal Inference; STAT-20-080) — Bayesian causal forests, BART for causal inference.
- Chapter 083 (Statistical Programming Languages; STAT-21-083) and Chapter 085 (Probabilistic Programming and Bayesian Software; STAT-21-085) — software implementation.
- Chapter 007 (Paradigms and Decision Theory: Bayesian Statistics; Part VII) — foundations of Bayesian inference.
- Chapter 016 (Computational Statistics; Part XVI) — MCMC, optimization, numerical methods.

## References / Further Reading

- Bingham, E., et al. (2019). Pyro: deep universal probabilistic programming. *Journal of Machine Learning Research*, 20(28), 1–6.
- Blundell, C., Cornebise, J., Kavukcuoglu, K., & Wierstra, D. (2015). Weight uncertainty in neural networks. *ICML*.
- Bühlmann, P., & van de Geer, S. (2011). *Statistics for High-Dimensional Data*. Springer.
- Carpenter, B., et al. (2017). Stan: a probabilistic programming language. *Journal of Statistical Software*, 76(1), 1–32.
- Carlin, B. P., & Chib, S. (1995). Bayesian model choice via Markov chain Monte Carlo methods. *Journal of the Royal Statistical Society, Series B*, 57(3), 473–484.
- Chipman, H. A., George, E. I., & McCulloch, R. E. (2010). BART: Bayesian additive regression trees. *Annals of Applied Statistics*, 4(1), 266–298.
- Escobar, M. D., & West, M. (1995). Bayesian density estimation and inference using mixtures. *Journal of the American Statistical Association*, 90(430), 577–588.
- Gal, Y., & Ghahramani, Z. (2016). Dropout as a Bayesian approximation. *ICML*.
- Gelman, A., & Rubin, D. B. (1992). Inference from iterative simulation using multiple sequences. *Statistical Science*, 7(4), 457–472.
- Gelman, A., Carlin, J. B., Stern, H. S., Dunson, D. B., Vehtari, A., & Rubin, D. B. (2013). *Bayesian Data Analysis* (3rd ed.). CRC Press.
- Gelman, A., Hwang, J., & Vehtari, A. (2014). Understanding predictive information criteria for Bayesian models. *Statistics and Computing*, 24(6), 997–1016.
- Gelman, A., Meng, X.-L., & Stern, H. (1996). Posterior predictive assessment of model fitness via realized discrepancies. *Statistica Sinica*, 6(4), 733–807.
- Hoffman, M. D., & Gelman, A. (2014). The No-U-Turn sampler: adaptively setting path lengths in Hamiltonian Monte Carlo. *Journal of Machine Learning Research*, 15, 1593–1623.
- Lakshminarayanan, B., Pritzel, A., & Blundell, C. (2017). Simple and scalable predictive uncertainty estimation using deep ensembles. *NeurIPS*.
- Lo, A. Y. (1984). On a class of Bayesian nonparametric estimates: I. Density estimation. *Annals of Statistics*, 12(1), 351–357.
- Ovadia, Y., et al. (2019). Can you trust your model's uncertainty? *NeurIPS*.
- Papamakarios, G., & Murray, I. (2016). Fast ε-free inference of simulation models with Bayesian conditional density estimation. *NeurIPS*.
- Rasmussen, C. E., & Williams, C. K. I. (2006). *Gaussian Processes for Machine Learning*. MIT Press.
- Rubin, D. B. (1981). The Bayesian bootstrap. *Annals of Statistics*, 9(1), 130–134.
- Rue, H., Martino, S., & Chopin, N. (2009). Approximate Bayesian inference for latent Gaussian models by using integrated nested Laplace approximations. *Journal of the Royal Statistical Society, Series B*, 71(2), 319–392.
- Salvatier, J., Wiecki, T. V., & Fonnesbeck, C. (2016). Probabilistic programming in Python using PyMC3. *PeerJ Computer Science*, 2, e55.
- Talts, S., Betancourt, M., Simpson, D., Vehtari, A., & Gelman, A. (2018). Validating Bayesian inference algorithms with simulation-based calibration. *arXiv:1804.06788*.
- Titsias, M. K. (2009). Variational learning of inducing variables in sparse Gaussian processes. *AISTATS*.
- Vehtari, A., Gelman, A., & Gabry, J. (2017). Practical Bayesian model evaluation using leave-one-out cross-validation and WAIC. *Statistics and Computing*, 27(5), 1413–1432.
- Yao, Y., Vehtari, A., Simpson, D., & Gelman, A. (2018). Using stacking to average Bayesian predictive distributions. *Bayesian Analysis*, 13(3), 917–1007.
