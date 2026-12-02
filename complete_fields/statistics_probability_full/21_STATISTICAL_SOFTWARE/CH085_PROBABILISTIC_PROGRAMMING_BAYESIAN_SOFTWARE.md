---
domain_id: STAT-21-085
title: Probabilistic Programming and Bayesian Software — Stan, PyMC, NumPyro, Turing.jl, TensorFlow Probability, and PyTorch
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p20-21
keywords: [probabilistic programming, Stan, PyMC, NumPyro, Turing.jl, TensorFlow Probability, PyTorch, Hamiltonian Monte Carlo, NUTS, variational inference, Bayesian inference software]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/21_STATISTICAL_SOFTWARE/CH085_PROBABILISTIC_PROGRAMMING_BAYESIAN_SOFTWARE.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Probabilistic Programming and Bayesian Software — Stan, PyMC, NumPyro, Turing.jl, TensorFlow Probability, and PyTorch

## Abstract

Bayesian inference has been transformed by probabilistic programming languages (PPLs) and deep-learning frameworks that provide automatic differentiation and GPU acceleration. This chapter surveys the major Bayesian software ecosystem: **Stan** (the de facto standard for HMC-based Bayesian inference, with interfaces in R, Python, Julia, and CmdStan), **PyMC** (Python PPL with NUTS and ADVI), **NumPyro** (JAX-based PPL with GPU support), **Turing.jl** (Julia PPL with HMC, SMC, and variational inference), **TensorFlow Probability** (Google's probabilistic programming on TensorFlow), **PyTorch** (deep learning framework with `torch.distributions` and Pyro/NumPyro integrations), **Pyro** (Uber's PPL on PyTorch), and **Edward2** (legacy). For each we cover design philosophy, inference algorithms, API style, strengths, limitations, and typical use cases. We also cover supporting tools: **ArviZ** for diagnostics and visualization, **CmdStanPy**/**CmdStanR** for Stan, **Bambi** for formula-based PyMC, and **numpyro/blackjax** for JAX-based HMC. The chapter argues that PPL choice is a statistical decision: it determines which models are feasible, how diagnostics are surfaced, and whether inference is exact or approximate.

## Keywords

probabilistic programming, Stan, PyMC, NumPyro, Turing.jl, TensorFlow Probability, PyTorch, Hamiltonian Monte Carlo, NUTS, variational inference, Bayesian inference software

## 1. The Probabilistic Programming Landscape

### 1.1 Two paradigms

Bayesian software falls into two paradigms:

- **PPL-first:** Stan, PyMC, NumPyro, Turing.jl, WebPPL—user writes the generative model; the system derives the posterior and runs inference automatically.
- **Deep-learning-first:** PyTorch, TensorFlow, JAX—user builds a model with neural networks or custom computation; Bayesian inference is added via PPL layers (Pyro, NumPyro, TFP) or manual implementation (HMC, VI).

The distinction matters: PPL-first systems prioritize statistical correctness and diagnostics; deep-learning-first systems prioritize flexibility and GPU performance.

### 1.2 Inference algorithms

All modern Bayesian software uses some combination of:

- **Hamiltonian Monte Carlo (HMC):** gradient-based MCMC with momentum; efficient for continuous posteriors.
- **NUTS (No-U-Turn Sampler):** adaptive HMC that sets trajectory length automatically; the default in Stan, PyMC, NumPyro, Turing.jl.
- **Metropolis-Hastings/Gibbs:** older samplers for discrete or non-differentiable models.
- **Variational inference (VI):** approximate posterior via optimization; fast but biased.
- **Laplace approximation:** Gaussian around the mode; cheap and often adequate.
- **Sequential Monte Carlo (SMC):** particle-based; handles multimodality and discrete variables.
- **INLA:** for latent Gaussian models; deterministic and fast (Chapter 079).

## 2. Stan: The HMC Standard

### 2.1 Design

Stan (Carpenter et al. 2017) is a probabilistic programming language and inference engine. Users write a Stan program (data, parameters, model blocks) specifying priors and likelihood; Stan compiles it to C++ and runs NUTS. Stan is not a general-purpose language—it is designed solely for Bayesian inference.

### 2.2 Interfaces

- **CmdStan:** the core C++ implementation; command-line interface.
- **rstan:** R interface; `stan_model()` compiles, `sampling()` runs MCMC.
- **cmdstanpy / pystan:** Python interfaces.
- **Stan.jl:** Julia interface.
- **brms / rstanarm:** R packages that generate Stan code from formulas.
- **Bambi:** Python package that generates PyMC/Stan models from formulas.

### 2.3 Strengths

- **Gold-standard HMC:** Stan's NUTS implementation is the most mature and well-tested.
- **Diagnostics:** built-in divergence detection, treedepth warnings, R-hat, ESS.
- **Reproducibility:** seeded RNG, exact dependency pinning via `renv`/`conda`.
- **Community:** large user base, extensive documentation, `StanCon` proceedings.

### 2.4 Limitations

- **Compilation latency:** Stan models compile to C++; first compilation can take minutes.
- **Discrete variables:** Stan cannot sample discrete parameters directly; must marginalize or use approximations.
- **No GPU:** Stan is CPU-only (as of Stan 2.32); GPU support is experimental.
- **Steep learning curve:** Stan language is separate from R/Python; users must learn its syntax.

## 3. PyMC: Python-Native Bayesian

### 3.1 Design

PyMC (Salvatier et al. 2016) is a Python PPL built on PyTensor (formerly Aesara), a tensor library with automatic differentiation. Users define models using Python objects (`pm.Normal`, `pm.Bernoulli`, `pm.Deterministic`) and inference methods (`pm.sample` for NUTS, `pm.fit` for ADVI, `pm.find_MAP` for optimization).

### 3.2 Strengths

- **Python-native:** models are Python code; integrates with pandas, NumPy, and the Python ecosystem.
- **Flexible inference:** NUTS, ADVI, SMC, and custom samplers.
- **Formula interface:** `Bambi` provides R-style formulas for PyMC.
- **ArviZ integration:** diagnostics and visualization via ArviZ.
- **GPU support:** via PyTensor's JAX backend or experimental CUDA.

### 3.3 Limitations

- **Performance:** PyTensor compilation adds overhead; not as fast as Stan for some models.
- **API instability:** PyMC has undergone major rewrites (PyMC3 → PyMC); older tutorials may not apply.
- **Smaller community than Stan:** fewer books and courses.

## 4. NumPyro: JAX-Based Bayesian

### 4.1 Design

NumPyro (Bingham et al. 2019) is a PPL built on JAX, Google's functional array library with XLA compilation and automatic differentiation. It provides `numpyro.sample` statements, NUTS, and SMC, with GPU/TPU acceleration via JAX.

### 4.2 Strengths

- **GPU acceleration:** JAX compiles to GPU/TPU; NumPyro models can be 10–100× faster than CPU Stan for large models.
- **Functional programming:** `jit`, `vmap`, `grad` compose naturally; NumPyro is highly composable.
- **Modern inference:** NUTS, SMC, and variational inference with `numpyro.infer`.
- **Ecosystem:** integrates with Optax (optimization), Flax (neural networks), and Equinox.

### 4.3 Limitations

- **Smaller ecosystem:** fewer specialized packages than Stan/PyMC.
- **JAX learning curve:** functional programming and JAX's array semantics require adjustment.
- **Younger project:** less mature than Stan/PyMC.

## 5. Turing.jl: Julia's Probabilistic Language

### 5.1 Design

Turing.jl (Ge et al. 2018) is a Julia PPL that leverages Julia's multiple dispatch and type system. Users write `@model` blocks with `x ~ Normal(0, 1)` syntax; Turing.jl provides HMC, NUTS, SMC, and variational inference.

### 5.2 Strengths

- **Julia performance:** JIT compilation gives near-C speed; multiple dispatch enables elegant probabilistic abstractions.
- **Flexible inference:** HMC, NUTS, SMC, ADVI, and custom samplers.
- **Ecosystem:** integrates with `Distributions.jl`, `DynamicHMC.jl`, `AdvancedHMC.jl`, `MCMCChains.jl`, `Makie.jl`.
- **Growing community:** active development, increasing adoption in scientific Julia.

### 5.3 Limitations

- **Smaller ecosystem:** fewer packages than Stan/PyMC.
- **Compilation latency:** Julia's JIT can be slow on first call.
- **Documentation:** good but less extensive than Stan/PyMC.

## 6. TensorFlow Probability and Pyro

### 6.1 TensorFlow Probability (TFP)

TFP (Dillon et al. 2017) is Google's probabilistic programming library on TensorFlow. It provides distributions, bijectors, MCMC (including NUTS), variational inference, and probabilistic layers for deep learning. TFP is powerful but has a steep learning curve and is less actively developed than PyMC/NumPyro.

### 6.2 Pyro

Pyro (Bingham et al. 2018) is Uber's PPL on PyTorch. It uses `pyro.sample` statements and provides NUTS, SMC, and variational inference with deep learning integration. Pyro is strong for deep generative models and probabilistic deep learning but has a smaller user base than PyMC/NumPyro.

### 6.3 Edward2

Edward2 is a successor to Edward, Google's earlier PPL; it is less actively maintained and largely superseded by TFP and NumPyro.

## 7. PyTorch as a Statistical Platform

### 7.1 Distributions and inference

PyTorch (Paszke et al. 2019) is primarily a deep learning framework, but its `torch.distributions` module provides probability distributions, and Pyro/NumPyro provide PPL layers. PyTorch's autograd enables custom likelihoods and gradients; `torch.func` provides functional transformations (grad, vmap, jacrev).

### 7.2 Strengths

- **Deep learning integration:** PyTorch is the dominant framework for neural networks; Bayesian neural networks and deep generative models are natural.
- **GPU acceleration:** PyTorch's CUDA support is mature.
- **Flexibility:** custom models, custom gradients, custom samplers.

### 7.3 Limitations

- **Not a PPL:** PyTorch requires manual specification of priors, likelihoods, and inference; more work than Stan/PyMC.
- **Statistical diagnostics:** less built-in than Stan/PyMC; users must implement R-hat, ESS, etc.

## 8. Diagnostics and Workflow

### 8.1 ArviZ

**ArviZ** (Kumar et al. 2019) is the standard diagnostics and visualization library for Bayesian inference. It provides:

- **Convergence diagnostics:** R-hat, ESS, MCSE, rank plots.
- **Posterior visualization:** trace plots, pair plots, forest plots, HDI intervals.
- **Prior/posterior predictive checks:** `az.plot_ppc`, `az.summary`.
- **Model comparison:** WAIC, LOO-CV, Bayes factors.
- **Sensitivity analysis:** prior/posterior sensitivity plots.

ArviZ works with Stan, PyMC, NumPyro, Turing.jl, and Pyro via a common `InferenceData` format.

### 8.2 Workflow best practices

1. **Prior predictive checking:** simulate data from the prior; check plausibility.
2. **Model fitting:** run MCMC with multiple chains; check divergences.
3. **Convergence diagnostics:** R-hat < 1.01, ESS > 400, no divergences.
4. **Posterior predictive checking:** compare simulated vs. observed data.
5. **Sensitivity analysis:** vary priors; check robustness.
6. **Model comparison:** WAIC/LOO for model selection.
7. **Reporting:** posterior summaries, HDI intervals, predictive checks.

## 9. Choosing a Bayesian Platform

| Criterion | Stan | PyMC | NumPyro | Turing.jl | TFP | Pyro |
|---|---|---|---|---|---|---|
| Inference quality | Excellent | Excellent | Excellent | Good | Good | Good |
| GPU support | No | Partial | Yes | Partial | Yes | Yes |
| Language | Stan/R/Py/Julia | Python | Python/JAX | Julia | Python/TF | Python/PyTorch |
| Ecosystem | Large | Large | Growing | Growing | Moderate | Moderate |
| Learning curve | Steep | Moderate | Moderate | Moderate | Steep | Moderate |
| Best for | General Bayes | Python users | GPU/scale | Julia users | TF users | Deep generative |

**Recommendations:**
- **General Bayesian inference:** Stan (gold standard) or PyMC (Python-native).
- **GPU/large-scale:** NumPyro (JAX) or PyMC with JAX backend.
- **Julia ecosystem:** Turing.jl.
- **Deep generative models:** Pyro or NumPyro.
- **Formula-based modeling:** Bambi (PyMC) or brms/rstanarm (Stan).

## 10. Model Specification Patterns and Worked Examples

### 10.1 The anatomy of a PPL model

Every PPL model has three blocks: **data** (observed variables), **parameters** (unknown quantities with priors), and **model** (the likelihood linking them). In Stan:

```stan
data { int<lower=0> N; vector[N] y; }
parameters { real mu; real<lower=0> sigma; }
model {
  mu ~ normal(0, 10);
  sigma ~ normal(0, 5);
  y ~ normal(mu, sigma);
}
```

The equivalent PyMC model:

```python
with pm.Model() as model:
    mu = pm.Normal("mu", 0, 10)
    sigma = pm.HalfNormal("sigma", 5)
    y_obs = pm.Normal("y_obs", mu, sigma, observed=y)
    trace = pm.sample(2000, tune=1000, chains=4)
```

The same model in NumPyro uses `numpyro.sample` statements; in Turing.jl, an `@model` function. The statistical content is identical; only syntax differs.

### 10.2 Common patterns

- **Hierarchical models:** group-level parameters with hyperpriors; use non-centered parameterization for funnel avoidance (Chapter 079).
- **Missing data:** model missingness explicitly or marginalize; PPLs handle latent variables naturally.
- **Censored/truncated data:** use appropriate likelihoods (`pm.Censored`, `pm.Truncated`).
- **Latent variables:** mixture models, factor models, state-space models; PPLs handle latent structure via marginalization or augmentation.
- **Custom likelihoods:** any differentiable function can be a likelihood; autodiff provides gradients.

### 10.3 Performance tips

- **Vectorize:** use array operations, not Python loops; JAX/NumPyro especially benefit.
- **Reparameterize:** non-centered for hierarchical, log-transform for positive parameters.
- **Initialize sensibly:** `init="jitter+adapt_diag"` or custom initial values.
- **Tune carefully:** `target_accept=0.9` or higher for difficult posteriors; increase `max_treedepth` if saturated.
- **Use approximate inference for exploration:** ADVI/Laplace for quick checks; MCMC for final inference.

## 11. Specialized Bayesian Software

Beyond the major PPLs, specialized tools serve particular needs:

- **BUGS/JAGS/NIMBLE:** older PPLs for graphical models; NIMBLE (de Valpine et al. 2017) is the modern successor with programmable MCMC and R integration. Still used for legacy models and teaching.
- **StanMath:** Stan's math library, usable independently for custom samplers.
- **Pyro/NumPyro:** strong for deep generative models, neural posterior estimation, and amortized inference.
- **BlackJAX:** composable HMC and sampling algorithms in JAX; lower-level than NumPyro.
- **Bean Machine (Uber):** PPL on PyTorch for enterprise Bayesian workflows.
- **emcee:** affine-invariant ensemble sampler for MCMC; popular in astronomy and physics for its simplicity.
- **MultiNest/Dynesty:** nested sampling for Bayesian evidence and multimodal posteriors; standard in cosmology.
- **PyMC-Experimental / nutpie / nutpie:** experimental high-performance samplers (nutpie is a Rust-accelerated NUTS sampler).
- **rstanarm/brms:** formula-based interfaces to Stan for common models (GLMMs, survival, ordinal).
- **BayesFlux/BayesianCNN:** specialized deep learning Bayesian tools.

The proliferation of tools reflects the diversity of Bayesian problems: some need HMC for continuous posteriors, others need SMC for multimodality, others need VI for scale, and others need nested sampling for model comparison. Choosing the right tool requires understanding the model structure, posterior geometry, and inferential goal.

## 12. Interoperability and Model Portability

A practical concern is moving models between platforms. Stan models can be exported to JSON via `stanc` and re-implemented in PyMC/NumPyro/Turing.jl; `brms` can export Stan code; `pymc` models can be inspected via `model_to_graphviz`. However, syntax and semantics differ: Stan's `target +=` corresponds to PyMC's `pm.Potential`; Stan's `lower`/`upper` bounds map to PyMC's truncated distributions; non-centered parameterizations are idiomatic in all platforms but syntax varies. Porting is feasible for standard models but requires care for custom likelihoods and samplers. The `ModelSpec`/`StanCode` exchange formats and community efforts toward a common PPL intermediate representation may ease future portability, but today manual porting remains the norm.

## 13. Limitations and Open Problems

- **Exact inference is expensive:** HMC scales poorly with dimension and data size; approximate methods (VI, Laplace) are faster but biased.
- **Discrete variables:** most PPLs struggle with discrete latent variables; marginalization or augmentation is required.
- **Model misspecification:** Bayesian inference gives confident answers to wrong models; posterior predictive checking is essential.
- **Prior sensitivity:** weak data + strong priors = prior-driven posteriors; sensitivity analysis is mandatory.
- **Scalability:** exact Bayes for $n > 10^6$ or $p > 10^4$ remains challenging; subsampling, variational methods, and amortized inference are approximations.
- **Foundation models:** Bayesian inference for LLMs and generative models is nascent; conformal and scoring-rule methods are emerging (Chapter 081).

## 14. Synthesis

The Bayesian software ecosystem has matured into a diverse, powerful landscape. Stan remains the gold standard for HMC-based inference with excellent diagnostics; PyMC provides Python-native PPL with NUTS and ADVI; NumPyro brings GPU acceleration via JAX; Turing.jl offers Julia's performance and multiple dispatch; TFP and Pyro serve deep-learning-integrated probabilistic modeling. ArviZ provides unified diagnostics and visualization. The choice of platform is a statistical decision: it determines model feasibility, inference quality, diagnostic visibility, and computational cost. The trend is toward composability—using PyTorch/JAX for deep learning, Stan/PyMC/NumPyro for inference, and ArviZ for diagnostics—rather than a single monolithic tool.

## Cross-References

- Chapter 079 (Modern Bayesian Statistics; STAT-20-079) — statistical foundations of Bayesian inference.
- Chapter 083 (Statistical Programming Languages; STAT-21-083) — language-level context.
- Chapter 084 (Scientific Computing Ecosystems; STAT-21-084) — NumPy, SciPy, pandas foundations.
- Chapter 086 (Reproducible Computing; STAT-21-086) — dependency management, containers.
- Chapter 087 (Testing, Verification, and Benchmarking; STAT-21-087) — software quality for Bayesian code.
- Part XVI (Computational Statistics) — MCMC, optimization, numerical methods.

## References / Further Reading

- Bingham, E., et al. (2018). Pyro: deep universal probabilistic programming. *arXiv:1810.09538*.
- Bingham, E., et al. (2019). Pyro: deep universal probabilistic programming. *Journal of Machine Learning Research*, 20(28), 1–6.
- Carpenter, B., et al. (2017). Stan: a probabilistic programming language. *Journal of Statistical Software*, 76(1), 1–32.
- Dillon, J. V., et al. (2017). TensorFlow distributions. *arXiv:1711.10604*.
- Ge, H., Xu, K., & Ghahramani, Z. (2018). Turing: a language for flexible probabilistic inference. *ICML*.
- Kumar, R., et al. (2019). ArviZ: a Python package for exploratory analysis of Bayesian models. *Journal of Open Source Software*, 4(33), 1143.
- Paszke, A., et al. (2019). PyTorch: an imperative style, high-performance deep learning library. *NeurIPS*.
- Salvatier, J., Wiecki, T. V., & Fonnesbeck, C. (2016). Probabilistic programming in Python using PyMC3. *PeerJ Computer Science*, 2, e55.
- Stan Development Team. (2024). *Stan Modeling Language Reference Manual*. mc-stan.org.
- PyMC Developers. (2024). *PyMC: Bayesian Modeling and Probabilistic Programming*. pymc.io.
- NumPyro Developers. (2024). *NumPyro: Probabilistic Programming with NumPy*. numpyro.ai.
- Turing.jl Developers. (2024). *Turing.jl: Probabilistic Programming in Julia*. turing-lang.org.
