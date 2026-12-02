---
domain_id: AA-30-515
title: Bayesian Astronomy
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-comp30
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE, UNKNOWN]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/30_COMPUTATIONAL_ASTROPHYSICS/bayesian_astronomy.md
document_type: document
last_reviewed: 2026-11-24
---

# Bayesian Astronomy

## Abstract

Bayesian astronomy applies Bayesian probability theory to infer model
parameters, compare models, and quantify uncertainties in astronomical
measurements. Where frequentist methods ask "what parameters are most
consistent with the data," Bayesian methods ask "what is the probability
distribution of the parameters given the data and prior knowledge" —
a framework that naturally handles nuisance parameters, non-Gaussian
errors, model selection via Bayes factors, and hierarchical inference
across populations. This treatise covers the foundations (Bayes'
theorem, priors, likelihoods, posteriors, evidence), the practical
workflow (likelihood construction, prior specification, sampling,
diagnostics, model comparison), astronomical applications (exoplanets,
cosmology, gravitational waves, stellar populations, source
classification), the major software ecosystem (emcee, dynesty,
MultiNest, PyMC, Stan, Cobaya, LALInference), and the interpretive
discipline required to avoid common Bayesian pitfalls in astronomy.

**Keywords:** Bayesian inference, posterior, likelihood, prior,
Bayes factor, model selection, hierarchical models, MCMC, nested
sampling, evidence, calibration

## 1. Definition and Scope

Bayesian astronomy treats all uncertain quantities — parameters,
hyperparameters, and even models — as random variables with probability
distributions. The core operation is updating prior beliefs with data:

    p(θ|D) = p(D|θ) p(θ) / p(D)

where θ are parameters, D data, p(θ) the prior, p(D|θ) the likelihood,
p(D) the evidence (normalizing constant). The output is the posterior
p(θ|D), a full probability distribution over parameters rather than a
single best-fit value.

Scope includes: parameter estimation for individual objects (exoplanet
orbits, stellar parameters, AGN properties), population-level inference
(hierarchical models over ensembles), cosmological parameter
constraints, gravitational-wave source characterization, and model
selection (e.g., which equation-of-state for neutron stars, which
extinction law for a galaxy).

## 2. The Bayesian Framework

### 2.1 Components

- **Prior p(θ)**: probability distribution over parameters before
  seeing data. Choices: uniform (uninformative), Jeffreys prior
  (invariant under reparameterization), informative (from previous
  experiments or theory), hierarchical (priors on hyperparameters
  governing the population).
- **Likelihood p(D|θ)**: probability of observing data D given
  parameters θ. For Gaussian noise: p(D|θ) ∝ exp(−χ²/2) where
  χ² = Σ(D_i − m_i(θ))²/σ_i².
- **Posterior p(θ|D)**: updated parameter distribution.
- **Evidence p(D)** = ∫p(D|θ)p(θ)dθ: marginal likelihood; key for
  model comparison.

### 2.2 Prior specification

The prior encodes what is known before the data. Choices matter:

- **Conjugate priors**: for exponential-family likelihoods, certain
  priors yield closed-form posteriors (e.g., Gaussian prior +
  Gaussian likelihood → Gaussian posterior).
- **Jeffreys prior**: p(θ) ∝ √det(I(θ)) where I is the Fisher
  information; invariant under reparameterization.
- **Reference priors**: maximize information from data while being
  uninformative.
- **Hierarchical priors**: hyperparameters governing population-level
  distributions (e.g., the distribution of exoplanet masses is
  itself a parameterized distribution).

**Worked example — transit depth.** For a transiting exoplanet, the
transit depth δ ≈ (R_p/R_*)². A uniform prior on R_p ∈ [0, 2 R_J]
combined with Gaussian photometric noise gives a posterior that
peaks at the true value with width set by photometric precision.
If R_p has a physical lower bound (e.g., >0), a uniform prior on
log R_p vs. linear R_p gives different posteriors for low signal-to-
noise — the "Jeffreys prior" choice matters.

### 2.3 Posterior interpretation

- **Credible intervals**: 68%/95% credible regions contain the true
  parameter with the stated probability (subject to prior correctness).
- **MAP estimate**: maximum a posteriori — the mode of the posterior;
  differs from maximum-likelihood when priors are informative.
- **Posterior predictive checks**: simulate data from the posterior
  and compare to observations.

## 3. Model Comparison and Selection

The evidence p(D) enables Bayesian model comparison via the **Bayes
factor**:

    BF_{12} = p(D|M_1)/p(D|M_2) = ∫p(D|θ_1,M_1)p(θ_1|M_1)dθ_1 /
             ∫p(D|θ_2,M_2)p(θ_2|M_2)dθ_2

Interpretation (Jeffreys scale): BF > 3 "substantial," > 10 "strong,"
> 100 "decisive."

**Astronomical examples:**

- Does a light curve show one planet or two? Compare 1-planet vs.
  2-planet models via evidence.
- Which dust extinction law fits a galaxy SED? Calzetti vs. SMC vs.
  LMC.
- Is the Hubble tension due to new physics or systematics? Compare
  ΛCDM extensions vs. systematic-error models.
- Is a GW event a BBH or NS-NS? Model comparison on waveform
  parameters.

## 4. Hierarchical Models

Hierarchical (multilevel) models share information across a population:

- **Example**: exoplanet occurrence rates. Each planet i has
  parameters θ_i; population-level hyperparameters φ govern the
  distribution of θ_i. The posterior over φ constrains population
  statistics while individual θ_i are marginalized over.

- **Example**: distance-ladder cosmology. Each rung's calibration
  uncertainty is a latent parameter; the hierarchical model
  propagates all uncertainties consistently.

- **Example**: gravitational-wave population inference. The
  distribution of binary-black-hole masses and spins is itself a
  parameterized population model; LVK events are drawn from this
  population.

Hierarchical models are the natural framework for "population
astronomy" — inferring distributions rather than individual objects.

## 5. Practical Workflow

### 5.1 Define the model

- Parameters θ with physical meaning.
- Forward model m(θ) predicting observables.
- Noise model p(D|m(θ)) — Gaussian, Poisson, Student-t, or custom.
- Priors p(θ) — justified and documented.

### 5.2 Sample the posterior

Choose the algorithm:

- **MCMC** (emcee, PyMC, Stan) for posterior-only inference.
- **Nested sampling** (dynesty, MultiNest, ultranest) for evidence +
  posterior; better for multimodal distributions.
- **HMC/NUTS** (Stan, PyMC, NumPyro) for high-dimensional,
  differentiable models.

### 5.3 Diagnose

- MCMC: R̂, effective sample size, trace plots, autocorrelation.
- Nested sampling: evidence uncertainty, posterior predictive checks.
- Prior sensitivity: run with alternative priors.

### 5.4 Interpret

- Report posterior means/medians with credible intervals.
- For model comparison, report Bayes factors with interpretation.
- Propagate systematic uncertainties as additional parameters.

## 6. Astronomical Applications

### 6.1 Exoplanets

- **Transit fitting**: limb-darkened transit models fit to Kepler/
  TESS light curves; posteriors over R_p, P, a, e, i, limb-darkening.
- **Radial velocities**: Keplerian orbit fitting with Gaussian
  process noise models for stellar activity.
- **Dynamical fits**: N-body stability constraints on multi-planet
  systems.
- **Occurrence rates**: hierarchical models over Kepler/TESS
  catalogs to infer planet occurrence as function of period/radius.
- **Atmospheric retrieval**: Bayesian retrieval of atmospheric
  composition from transmission/emission spectra (e.g., CHIMERA,
  TauREx).

### 6.2 Cosmology

- **CMB parameter estimation**: Cobaya, MontePython sample the
  ΛCDM+extensions parameter space from Planck likelihoods.
- **Distance ladders**: SH0ES-style hierarchical models combining
  Cepheids, SNe Ia, and geometric anchors.
- **Large-scale structure**: BAO, RSD, weak lensing likelihoods.
- **Reionization**: CMB τ constraints + astrophysical models.

### 6.3 Gravitational waves

- **Compact-binary parameter estimation**: LALInference samples
  posterior over masses, spins, tidal deformabilities, distance,
  sky location.
- **Tests of GR**: parameterized deviations from GR waveforms;
  Bayes factors comparing GR to alternatives.
- **Population inference**: hierarchical models over the BBH/BNS
  population distribution.

### 6.4 Stellar and galactic astronomy

- **Stellar parameters**: isochrone fitting, asteroseismic
  modeling, spectroscopic analysis.
- **Star formation histories**: spectral synthesis + Bayesian
  inversion.
- **AGN unification**: orientation-dependent SED models.
- **Galaxy cluster masses**: weak-lensing + X-ray + SZ joint
  inference.

## 7. Software Ecosystem

- **emcee**: affine-invariant ensemble MCMC (Foreman-Mackey et al.
  2013); the astronomy standard for small-to-medium problems.
- **dynesty**: dynamic nested sampling (Speagle 2020); robust
  multimodal posteriors + evidence.
- **MultiNest**: original nested sampling (Feroz et al. 2009);
  widely used in cosmology and GW.
- **ultranest**: robust nested sampling with slice sampling
  (Buchner 2021).
- **PyMC**: probabilistic programming with NUTS.
- **Stan**: HMC/NUTS via CmdStan/PyStan/Stan.jl.
- **NumPyro**: JAX-based NUTS.
- **Cobaya**: cosmological parameter sampler (MCMC + nested).
- **MontePython**: cosmological MCMC.
- **LALInference**: GW parameter estimation (LIGO/Virgo).
- **ArviZ**: diagnostics, visualization, model comparison.
- **corner.py**: corner plots for posterior visualization.
- **zeus**: MCMC for high-dimensional problems.
- **bilby**: GW-focused Bayesian inference pipeline.

## 8. Interpretive Discipline and Pitfalls

### 8.1 Common mistakes

- **Prior sensitivity**: reporting posteriors without checking prior
  dependence; especially dangerous for weak data.
- **Likelihood misspecification**: assuming Gaussian noise when
  errors are Poisson, correlated, or non-Gaussian.
- **Overfitting via priors**: informative priors that dominate the
  likelihood are not "Bayesian inference" — they're prior
  assumptions.
- **Model selection abuse**: Bayes factors sensitive to prior volume;
  vague priors penalize complex models.
- **Ignoring systematic uncertainties**: treating calibration errors
  as negligible when they dominate.
- **Non-convergence**: accepting MCMC chains that haven't converged.

### 8.2 Reporting standards

- Always report: posterior summaries (median + credible intervals),
  prior choices, likelihood specification, convergence diagnostics,
  and any model-comparison results.
- For hierarchical models, report hyperparameter posteriors and
  population-level predictions.
- Distinguish statistical from systematic uncertainties.

## 9. Major Scientific Contributors

- **Thomas Bayes** — original formulation (1763).
- **Pierre-Simon Laplace** — independent development, "inverse
  probability."
- **Harold Jeffreys** — Jeffreys priors, Bayesian hypothesis testing.
- **John Skilling** — nested sampling.
- **Andrew Gelman, Donald Rubin** — hierarchical models, BDA.
- **David Foreman-Mackey** — emcee, corner.
- **Joshua Speagle** — dynesty.
- **Roberto Trotta** — Bayesian cosmology.
- **Vivien Bonvin, LADO** — strong-lensing cosmography.
- **Ilya Mandel, Will Farr** — GW population inference.

## 10. Representative Case Studies

- **Hubble tension** [CONTESTED]: SH0ES gives H0 = 73.04 ± 1.04
  km/s/Mpc; Planck CMB gives 67.4 ± 0.5. Bayesian model comparison
  between ΛCDM extensions and systematic-error hypotheses remains
  unresolved [CONTESTED].
- **GW170817 EOS** [MULTI-OBSERVATION SUPPORTED]: nested sampling
  on NR waveforms constrained Λ(1.4 M☉) ≈ 300–800.
- **Kepler occurrence rates** [MULTI-OBSERVATION SUPPORTED]:
  hierarchical Bayesian models give η⊕ ≈ 0.5–1 for Earth-size
  habitable-zone planets.
- **Exoplanet atmospheres** [STRONGLY SUPPORTED INCOMPLETE]:
  retrieval posteriors for transmission spectra are broad; model
  degeneracies remain.
- **Strong lensing H0** [CONTESTED]: time-delay cosmography
  systematically higher than CMB; systematics under investigation.

## 11. Current Research Frontiers

- **Amortized inference**: neural networks trained on simulations
  to perform instant posterior evaluation (e.g., for LSST).
- **Simulation-based inference**: neural posterior estimation for
  likelihood-free problems.
- **Probabilistic ML + astronomy**: Gaussian processes for
  calibration, normalizing flows for complex posteriors.
- **Cross-validation for Bayesian models**: ensuring predictive
  calibration.
- **Real-time inference**: streaming Bayesian updates for transient
  alerts.

## 12. Uncertainties and Limitations

- Bayesian inference is only as good as the prior and likelihood;
  wrong assumptions propagate silently.
- Evidence estimation is computationally expensive and has Monte
  Carlo error; Bayes factors near unity are inconclusive.
- Hierarchical models can be misspecified at the population level.
- Prior choice for bounded parameters (e.g., positive masses) can
  bias results when data are weak.
- Systematic uncertainties are often modeled imperfectly or
  ignored.

## 13. Unsolved Problems

- Scaling Bayesian inference to billion-object catalogs (LSST, Euclid).
- Reliable model comparison when likelihoods are approximate or
  simulation-based.
- Joint inference of cosmology + astrophysics + systematics.
- Uncertainty quantification for deep-learning classifiers.
- Real-time Bayesian alerts for time-domain astronomy.

## A.1 Model and likelihood

The trapezoid model gives flux F(t) = 1 − δ inside transit, with
smooth ingress/egress. The likelihood is

    ln L = −½ Σ_i [(F_i − m(t_i))/σ_i]² + const.

For a more realistic model, use batman or juliet (full transit
model with limb darkening).

## A.2 Priors

    δ ~ Uniform(0, 0.1)          # transit depth
    P ~ Uniform(0.5, 100) days   # period
    T_0 ~ Uniform(t_min, t_max)  # epoch
    b ~ Uniform(0, 1)            # impact parameter
    R_* ~ Gaussian(1.0, 0.1) R_⊙  # stellar radius

For period, a uniform prior in log P is often better (Jeffreys-like).

## A.3 Sampling with emcee

    import numpy as np
    from emcee import EnsembleSampler

    def log_prior(theta):
        delta, P, T0, b, Rstar = theta
        if not (0 < delta < 0.1 and 0.5 < P < 100
                and t_min < T0 < t_max and 0 < b < 1
                and 0.5 < Rstar < 2.0):
            return -np.inf
        return 0.0

    def log_prob(theta):
        lp = log_prior(theta)
        if not np.isfinite(lp):
            return -np.inf
        model = transit_model(theta, t)
        chi2 = np.sum(((flux - model)/sigma)**2)
        return lp - 0.5*chi2

    nwalkers, ndim = 32, 5
    p0 = np.random.rand(nwalkers, ndim) * scales + offsets
    sampler = EnsembleSampler(nwalkers, ndim, log_prob)
    sampler.run_mcmc(p0, 5000)
    samples = sampler.get_chain(discard=1000, flat=True)

## A.4 Diagnostics

- **Autocorrelation time** τ_int: effective sample size = N/τ_int.
  Need N ≳ 50 τ_int for reliable estimates.
- **Gelman–Rubin R̂:** run multiple chains; R̂ < 1.01 indicates
  convergence.
- **Trace plots:** check for trends, stuck walkers, multimodality.
- **Corner plot:** visualize posterior correlations.

## A.5 Model comparison

Compare trapezoid vs full transit model via Bayes factor:

    BF = p(D|M_trap)/p(D|M_full) = exp(lnZ_trap − lnZ_full)

Use nested sampling (dynesty, MultiNest) to compute lnZ. If BF > 10,
strong evidence for the simpler model; if BF < 0.1, strong evidence
for the complex model.

======================================================================
APPENDIX B — NESTED SAMPLING IN DETAIL
======================================================================

Nested sampling (Skilling 2004) computes the evidence Z directly
while producing posterior samples — ideal for model comparison.

## B.1 The algorithm

1. Draw N live points from the prior.
2. Find the point with lowest likelihood L_min.
3. Replace it with a new point drawn from the prior constrained
   to L > L_min.
4. Record the prior mass X_i and likelihood L_i at each step.
5. The evidence is Z = Σ_i L_i ΔX_i.

The key insight: the prior mass enclosed by likelihood L decreases
exponentially with iteration count, so the algorithm efficiently
probes the high-likelihood region.

## B.2 dynesty implementation

    from dynesty import NestedSampler
    import dynesty

    def prior_transform(u):
        # Map unit cube [0,1]^ndim to physical parameter space
        delta = u[0] * 0.1
        P = 0.5 + u[1] * 99.5
        T0 = t_min + u[2] * (t_max - t_min)
        b = u[3]
        Rstar = 0.5 + u[4] * 1.5
        return np.array([delta, P, T0, b, Rstar])

    def loglik(theta):
        model = transit_model(theta, t)
        chi2 = np.sum(((flux - model)/sigma)**2)
        return -0.5*chi2

    sampler = NestedSampler(loglik, prior_transform, ndim=5,
                           nlive=500, bound='multi', sample='rwalk')
    sampler.run_nested(dlogz=0.1)
    results = sampler.results
    logz = results.logz[-1]  # log evidence

## B.3 Advantages over MCMC

- Computes evidence directly (no separate harmonic-mean or
  thermodynamic integration needed).
- Handles multimodal posteriors better than standard MCMC.
- Provides a natural stopping criterion (dlogz).
- Can be parallelized across live points.

## B.4 Disadvantages

- Slower than MCMC for high-dimensional problems (>20 params).
- Requires careful tuning of nlive, bound method, and sampling
  method for complex posteriors.
- The evidence estimate has a systematic uncertainty ~1/√(nlive).

======================================================================
APPENDIX C — HAMILTONIAN MONTE CARLO
======================================================================

HMC uses gradient information to propose large, coherent moves
through parameter space, dramatically reducing autocorrelation
time compared to random-walk MCMC.

## C.1 The algorithm

1. Sample momentum p ~ N(0, M) (mass matrix M).
2. Integrate Hamilton's equations for L steps:
   dq/dt = ∂H/∂p = M^{-1}p
   dp/dt = −∂H/∂q = ∂lnL/∂q
3. Accept/reject with Metropolis criterion.

The leapfrog integrator:

    p_half = p + (ε/2) ∂lnL/∂q
    q_new = q + ε M^{-1} p_half
    p_new = p_half + (ε/2) ∂lnL/∂q_new

## C.2 Advantages

- Proposals are ~independent for well-tuned step size ε.
- Scales better to high dimensions than random-walk MCMC.
- No tuning of proposal covariance needed (HMC is self-tuning).

## C.3 Challenges

- Requires gradients ∂lnL/∂q — must be computed analytically or
  via automatic differentiation (JAX, PyTorch, Stan).
- Step size ε must be tuned to maintain ~65% acceptance rate.
- For multimodal posteriors, HMC can get stuck in one mode —
  tempered HMC or parallel tempering may be needed.

## C.4 Implementation

- **Stan:** automatic differentiation + NUTS (No-U-Turn Sampler,
  an adaptive HMC variant). The standard for complex models.
- **PyMC:** wraps Stan, NumPyro, or PyMC's own NUTS implementation.
- **NumPyro:** JAX-based, GPU-accelerated HMC; excellent for large
  datasets and hierarchical models.
- **bilby:** GW-specific wrapper around PyMC/Stan for LIGO/Virgo
  parameter estimation.

======================================================================
APPENDIX D — PRACTICAL GUIDELINES FOR ASTROPHYSICAL INFERENCE
======================================================================

## D.1 Prior selection

- Use **weakly informative priors** that encode physical
  constraints without dominating the likelihood. E.g., for a
  stellar mass, Uniform(0.1, 100) M_⊙ is reasonable; LogUniform
  if the quantity spans orders of magnitude.
- Avoid **improper priors** unless you can prove the posterior
  is proper. Jeffreys priors are often improper but yield proper
  posteriors for regular models.
- For **hierarchical models**, use hyperpriors that are weakly
  informative (e.g., half-Cauchy for scale parameters).

## D.2 Likelihood construction

- Include **all relevant sources of uncertainty**: measurement
  noise, calibration uncertainties, selection effects, model
  systematics.
- For **upper limits**, use the correct likelihood (e.g.,
  Poisson for photon counts, not Gaussian).
- For **correlated data** (e.g., time series, spectra), use the
  full covariance matrix, not just diagonal errors.

## D.3 Convergence checking

- Run **multiple chains** (≥4) and compute R̂.
- Check **effective sample size** ESS = N/τ_int; aim for ESS > 400
  per parameter.
- Visualize **trace plots** and **rank plots** (Vehtari et al. 2021).
- For nested sampling, check the evidence uncertainty and the
  posterior predictive checks.

## D.4 Model comparison

- Use **Bayes factors** for nested model comparison.
- For non-nested models, use **posterior predictive checks** or
  **cross-validation**.
- Report **odds ratios** with credible intervals, not just point
  estimates.
- Be aware of the **Lindley paradox**: with large datasets, even
  tiny model differences can produce overwhelming Bayes factors;
  use posterior predictive checks to verify the models are
  actually different in practice.

## D.5 Common pitfalls

- **Fitting noise:** with flexible models and weak data, the
  posterior can be dominated by noise. Use regularization or
  simpler models.
- **Prior sensitivity:** if the posterior changes significantly
  with reasonable prior choices, the data are insufficient to
  constrain the parameter — report this explicitly.
- **Model misspecification:** if the model doesn't match the
  data-generating process, the posterior is meaningless. Always
  do posterior predictive checks.
- **Ignoring selection effects:** flux-limited surveys are biased
  toward bright objects; the likelihood must account for the
  selection function.

======================================================================
APPENDIX E — HIERARCHICAL MODELS FOR POPULATION INFERENCE
======================================================================

Astronomy often requires inferring population properties from
individual objects — e.g., the distribution of exoplanet orbital
eccentricities, the galaxy stellar mass function, or the neutron
star mass distribution.

## E.1 The hierarchical structure

Individual object i has parameters θ_i (e.g., planet mass, orbit).
The population has hyperparameters φ (e.g., the mean and scatter
of the eccentricity distribution). The model is

    θ_i ~ p(θ_i | φ)          # population distribution
    D_i ~ p(D_i | θ_i)        # individual likelihood
    φ ~ p(φ)                  # hyperprior

The joint posterior is

    p(θ, φ | D) ∝ ∏_i p(D_i | θ_i) p(θ_i | φ) p(φ)

## E.2 Example: exoplanet eccentricity distribution

Model the eccentricity distribution as a Beta distribution with
parameters (α, β). For each planet i with measured eccentricity
estimate ê_i ± σ_i:

    e_i ~ Beta(α, β)
    ê_i ~ N(e_i, σ_i)

Hyperpriors: α, β ~ Uniform(0.1, 10). The posterior for (α, β)
describes the population eccentricity distribution, accounting
for measurement uncertainties and selection effects.

## E.3 Selection effects in population studies

Flux-limited surveys miss faint objects; the likelihood must
include the selection function S(D | θ) — the probability that an
object with parameters θ would be detected. The corrected
likelihood is

    p(D | θ) ∝ p(D_obs | θ) / S(D_obs | θ)

For exoplanet surveys, S depends on the detection threshold
(SNR, period sensitivity); for galaxy surveys, S depends on the
flux limit and surface brightness.

======================================================================
APPENDIX F — LIKELIHOOD-FREE AND SIMULATION-BASED INFERENCE
======================================================================

When the likelihood is intractable (e.g., for cosmological
simulations or complex instrumental models), simulation-based
inference (SBI) replaces it with a learned surrogate.

## F.1 The basic idea

1. Run N simulations with parameters θ^(i) drawn from the prior.
2. Compute summary statistics s^(i) from each simulation.
3. Train a neural network (or other ML model) to learn the
   mapping θ → s.
4. At inference time, find θ that best reproduces the observed
   summary statistics.

## F.2 Methods

- **Neural posterior estimation (NPE):** train a normalizing
  flow to approximate p(θ | s) directly. Used in CAMELS for
  cosmological parameter inference.
- **Neural likelihood estimation (NLE):** train a flow to
  approximate p(s | θ), then use standard MCMC/nested sampling.
- **Neural ratio estimation (NRE):** learn the likelihood ratio
  p(s | θ) / p(s) directly; more stable than NLE for high-
  dimensional summaries.

## F.3 Advantages and limitations

- **Advantages:** bypasses the need for an explicit likelihood;
  naturally handles complex, non-Gaussian data; can incorporate
  simulation systematics.
- **Limitations:** requires many simulations (10⁴–10⁶ for complex
  problems); the summary statistics must be sufficient (or the
  inference is biased); the neural network approximation adds
  its own uncertainty.

======================================================================
APPENDIX G — WORKED EXAMPLE: GAUSSIAN PROCESS REGRESSION
======================================================================

Gaussian processes (GPs) are non-parametric models for functions
— useful for interpolating sparse data or modeling systematic
uncertainties.

## G.1 The GP model

A GP defines a distribution over functions f(x):

    f(x) ~ GP(m(x), k(x, x'))

where m(x) is the mean function and k(x, x') the covariance
function (kernel). For astronomy, common kernels:

- **Squared exponential:** k(x, x') = σ² exp(−(x−x')²/(2ℓ²))
  — smooth functions.
- **Matérn:** k(x, x') = σ² (1 + √3|x−x'|/ℓ) exp(−√3|x−x'|/ℓ)
  — less smooth, better for noisy data.
- **Periodic:** for quasi-periodic signals (e.g., stellar
  variability).

## G.2 Implementation with George or GPyTorch

    import george
    import numpy as np

    # Data: x = time, y = flux, yerr = uncertainty
    kernel = george.kernels.ExpSquaredKernel(log_constant=np.log(1.0),
                                             log_length=np.log(10.0)) \
           + george.kernels.WhiteKernel(log_constant=np.log(0.01))
    gp = george.GP(kernel)
    gp.compute(x, yerr)
    mu, cov = gp.predict(y_new, x_new, return_cov=True)

## G.3 Applications

- **Light curve modeling:** GP regression for detrending
  systematics before transit fitting.
- **Spectral interpolation:** GP for filling gaps in spectra or
  modeling continuum.
- **Cosmological reconstruction:** GP for reconstructing the
  matter density field from galaxy positions.
- **Systematic error modeling:** GP for correlated noise in
  instrument calibration or survey systematics.

## G.4 Computational cost

GP regression scales as O(N³) in the number of data points N —
impractical for N > ~10⁴ without approximations. Sparse GPs
(inducing points), variational GPs, or FFT-based methods
(celerite for quasi-periodic kernels) extend GP to larger
datasets.

======================================================================
APPENDIX H — INFORMATION-THEORETIC MEASURES
======================================================================

## H.1 Mutual information and experimental design

The mutual information I(θ; D) measures how much information the
data provide about the parameters:

    I(θ; D) = H(θ) − H(θ | D) = ∫ p(D|θ)p(θ) log[p(D|θ)/p(D)] dθ dD

For experiment design, maximize I(θ; D) over the observational
strategy — this is the Bayesian optimal design criterion.

## H.2 Entropy and posterior predictive checks

The posterior entropy H(θ|D) measures the remaining uncertainty.
Posterior predictive checks compare the observed data to data
simulated from the posterior predictive distribution

    p(D_new | D) = ∫ p(D_new | θ) p(θ | D) dθ

Systematic discrepancies indicate model misspecification.

## H.3 Kullback–Leibler divergence

The KL divergence D_KL(p||q) measures the information lost when q
approximates p:

    D_KL(p||q) = ∫ p(θ) log[p(θ)/q(θ)] dθ

Variational inference minimizes D_KL(q||p) (or its reverse) to
approximate the posterior with a tractable family q(θ). The
choice of direction matters: forward KL (q||p) is mode-seeking,
reverse KL (p||q) is mass-covering.

## H.4 Fisher information matrix

The Fisher information I(θ) measures the curvature of the
log-likelihood:

    I_ij(θ) = E[−∂²lnL/∂θ_i∂θ_j]

For large samples, the posterior is approximately Gaussian with
covariance I(θ)^{-1}. The Fisher matrix is used for:
- Forecasting parameter uncertainties before observing.
- Designing optimal surveys (maximize det I(θ) — D-optimality).
- Computing the Cramér–Rao lower bound on parameter errors.

For nonlinear models or small samples, the Fisher approximation
fails; use MCMC or nested sampling instead.

======================================================================
APPENDIX I — REPRODUCIBILITY AND BEST PRACTICES
======================================================================

## I.1 Workflow checklist

1. **Pre-register the analysis:** write down the model, priors,
   and selection criteria before looking at the data.
2. **Version control everything:** code, data, and configuration
   files in git; tag releases.
3. **Use containers:** Docker/Singularity for reproducible
   environments.
4. **Archive outputs:** MCMC chains, nested sampling results,
   and posterior samples in HDF5 or FITS with metadata.
5. **Report diagnostics:** R̂, ESS, acceptance rates, evidence
   uncertainties — not just point estimates.
6. **Posterior predictive checks:** always verify the model
   reproduces the observed data distribution.

## I.2 Software recommendations

- **MCMC:** emcee (ensemble), zeus (slice sampling), PyMC (NUTS).
- **Nested sampling:** dynesty (Python), MultiNest (C/C++),
  ultranest (Python, GPU-accelerated).
- **GW inference:** bilby (LIGO/Virgo), RIFT (rapid).
- **Cosmology:** Cobaya, MontePython, PolyChord.
- **Hierarchical models:** PyMC, NumPyro, Stan.
- **GP regression:** george, GPyTorch, celerite, tinygp.
- **SBI:** sbi (Python package), swyft, lamprey.

## I.3 Common mistakes to avoid

- Using the same data for model selection and parameter estimation
  without accounting for the selection bias.
- Ignoring systematic uncertainties (calibration, selection,
  model misspecification).
- Reporting only the posterior mean without credible intervals.
- Using improper priors without checking posterior propriety.
- Failing to check convergence (R̂, ESS, trace plots).
- Comparing models via likelihood ratio instead of Bayes factor.
- Ignoring the Lindley paradox for large datasets.
- Not accounting for selection effects in population studies.
- Using MCMC when nested sampling is more appropriate (or vice
  versa).
- Failing to validate the likelihood (e.g., checking that the
  posterior predictive matches the data).

## I.4 Quick reference: which sampler for which problem?

| Problem type | Recommended method | Why |
|--------------|-------------------|-----|
| Simple posterior, <10 params | emcee or zeus | Fast, easy to use |
| Complex posterior, >10 params | Stan/NUTS | Efficient, self-tuning |
| Model comparison needed | dynesty or MultiNest | Computes evidence |
| Multimodal posterior | nested sampling or parallel tempering | Explores all modes |
| Hierarchical model | PyMC or NumPyro | Native hierarchical support |
| Intractable likelihood | SBI (sbi, swyft) | Simulation-based |
| Large dataset | minibatch MCMC or variational inference | Scalability |
| Deterministic model, no noise | nested sampling | No likelihood needed |

The choice depends on dimensionality, multimodality, evidence
requirements, and computational budget. For most astrophysical
problems, nested sampling (dynesty) is the safest default — it
handles model comparison, multimodality, and provides diagnostics
out of the box.
## 14. Bibliography

### Books
- Gelman, A., et al. (2013). *Bayesian Data Analysis* (3rd ed.).
  CRC Press.
- Gregory, P. C. (2005). *Bayesian Logical Data Analysis for the
  Physical Sciences*. Cambridge University Press.
- Trotta, R. (2008). *Bayesian Methods in Cosmology*. Adam Hilger.
- Loredo, T. J. (1990). The promise of Bayesian inference for
  astrophysics. *ASP Conf. Ser.*, 6, 59.

### Original papers
- Bayes, T. (1763). An essay towards solving a problem in the
  doctrine of chances. *Phil. Trans. Roy. Soc.*, 53, 370.
- Laplace, P. S. (1774). Mémoire sur la probabilité des causes par
  les événements. *Mém. Math. Phys. Acad. Roy. Sci.*, 6, 621.
- Jeffreys, H. (1946). An invariant form for the prior probability
  in estimation problems. *Proc. Roy. Soc. A*, 186, 453.
- Loredo, T. J. (2004). Bayesian data analysis in astrophysics.
  *AIP Conf. Proc.*, 707, 330.
- Loredo, T. J., & Wasserman, L. (1995). Bayesian synthesis of
  astrophysical data. *ApJS*, 96, 269.
- Marshall, P. J., et al. (2006). Bayesian galaxy photometry.
  *ApJ*, 646, 1269.
- Hogg, D. W., Bovy, J., & Lang, D. (2010). Data analysis recipes:
  Fitting a model to data. *arXiv:1008.4686*.
- Foreman-Mackey, D., et al. (2014). An open-source Bayesian
  cosmology package. *ascl:1403.002*.
- LIGO/Virgo Collaboration (2019). Properties of the binary neutron
  star merger GW170817. *PRX*, 9, 011001.
- Mandel, I., Farr, W. M., & Gair, J. R. (2009). Measuring the
  cosmological parameters with GW standard sirens. *MNRAS*, 393,
  253.

### Web resources
- emcee.readthedocs.io; dynesty.readthedocs.io; cobaya.readthedocs.io;
  bilby.dev; arviz-devs.github.io.

## 15. Glossary

- **Bayes' theorem** — p(θ|D) ∝ p(D|θ)p(θ).
- **Prior** — p(θ) before data.
- **Likelihood** — p(D|θ).
- **Posterior** — p(θ|D) after data.
- **Evidence/marginal likelihood** — p(D) = ∫Lπ dθ.
- **Bayes factor** — ratio of evidences for two models.
- **Credible interval** — posterior probability region.
- **Hierarchical model** — population-level parameter sharing.
- **MCMC** — Markov chain Monte Carlo sampling.
- **Nested sampling** — evidence + posterior via prior-volume
  shrinkage.
- **Conjugate prior** — prior giving closed-form posterior.
- **Jeffreys prior** — reparameterization-invariant prior.

## 16. Equation and Symbol Index

- Bayes' theorem: p(θ|D) = p(D|θ)p(θ)/p(D).
- Evidence: p(D) = ∫p(D|θ)p(θ)dθ.
- Bayes factor: BF_{12} = p(D|M_1)/p(D|M_2).
- Gaussian likelihood: L ∝ exp(−χ²/2), χ² = Σ(D−m)²/σ².
- Jeffreys prior: p(θ) ∝ √det(I(θ)).

## 17. Suggested Further Study

- BDA3 (Gelman et al. 2013) for foundations.
- Trotta (2008) for cosmological applications.
- The emcee/dynesty/bilby documentation for practice.
- Loredo's review articles for astrophysics-specific guidance.

======================================================================
APPENDIX A — WORKED EXAMPLE: FITTING A PLANETARY TRANSIT LIGHT CURVE
======================================================================

Consider fitting a transit light curve with a simple trapezoid model
(depth δ, duration T_dur, period P, epoch T_0, impact parameter b,
stellar radius R_*) and Gaussian noise σ_i.


## Extended Application — Bayesian Methods in Astronomical Inference

Bayesian methods have transformed astronomical inference by
providing a rigorous framework for parameter estimation,
model comparison, and uncertainty quantification. They are
now standard tools in cosmology, exoplanet science,
stellar astrophysics, and galaxy evolution.

**The Bayesian framework** treats parameters as random
variables with prior distributions, and updates them with
data via Bayes' theorem: P(θ|D) ∝ P(D|θ)P(θ). This provides
a full posterior distribution, not just a point estimate.

**The applications** include: (1) exoplanet detection
(transit and radial velocity fitting); (2) cosmological
parameter estimation (CMB, BAO, SNe Ia); (3) stellar
parameter determination (spectral fitting); (4) galaxy
evolution modeling; and (5) source detection and
classification.

**The computational methods** include Markov Chain Monte
Carlo (MCMC), nested sampling, and variational inference.
MCMC is the most common, providing samples from the posterior
distribution; nested sampling provides the Bayesian evidence
for model comparison.

**The challenges** include: (1) choosing appropriate priors;
(2) handling high-dimensional parameter spaces; (3) dealing
with non-Gaussian posteriors; and (4) computational cost for
expensive likelihoods.

Bayesian methods thus provide the statistical foundation
for modern astronomical inference, enabling rigorous
parameter estimation and model comparison.
