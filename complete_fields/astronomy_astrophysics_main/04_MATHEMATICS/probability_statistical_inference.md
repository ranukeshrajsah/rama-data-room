---
domain_id: AA-04-042
title: Probability and Statistical Inference in Astronomy
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: math-dept-agent
keywords: [probability, statistics, Bayesian inference, maximum likelihood, chi-squared, Monte Carlo, MCMC, cosmological parameter estimation, errors]
evidence_labels: [THEORETICALLY DERIVED, EXPERIMENTALLY ESTABLISHED, MULTI-OBSERVATION SUPPORTED, DIRECTLY OBSERVED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/04_MATHEMATICS/probability_statistical_inference.md
document_type: document
last_reviewed: 2026-11-24
---

# Probability and Statistical Inference in Astronomy

## Abstract

Astronomy is an observational science — every measurement has
uncertainty, every conclusion is probabilistic. Probability
theory and statistical inference provide the formal framework
for extracting knowledge from noisy data: error propagation,
least squares, maximum likelihood, Bayesian inference, and
Monte Carlo methods. These tools are essential for every
astronomical analysis: from measuring stellar positions to
estimating cosmological parameters from the CMB. This treatise
develops probability and statistics with continuous astronomical
applications: Gaussian error law, least squares, chi-squared
tests, maximum likelihood estimation, Bayesian parameter
estimation, MCMC sampling, and their use in modern cosmology
and survey astronomy.

## 1. Definition and Scope

**Probability theory**: mathematical framework for uncertainty
— random variables, probability distributions, expectation,
variance, covariance, limit theorems.

**Statistical inference**: methods for drawing conclusions from
data — estimation (point and interval), hypothesis testing,
model selection.

**Key methods**: error propagation, least squares, maximum
likelihood, Bayesian inference, Monte Carlo integration,
MCMC sampling, bootstrap, jackknife.

Astronomical applications: astrometric solutions, photometric
calibration, spectroscopic fitting, orbital parameter
estimation, distance measurements, cosmological parameter
estimation, survey analysis, time-series analysis, and every
form of data analysis in astronomy.

## 2. Historical Origins

Probability theory began with gambling: Pascal and Fermat
(1654 correspondence on the problem of points), Huygens
(1657 *De Ratiociniis*), Bernoulli (1713 *Ars Conjectandi* —
weak law of large numbers). Gauss developed least squares
(1809) for orbit determination — motivated by astronomical
problems (Ceres orbit). Legendre published least squares
independently (1805). Laplace developed probability theory
for celestial mechanics (1812 *Théorie analytique des
probabilités*). Maxwell developed kinetic theory using
statistical methods (1859–1866).

The Gaussian error law was discovered by Gauss (and
independently by Adrien-Marie Legendre) for least-squares
orbit determination — the normal distribution was born in
astronomy. Bessel applied statistical methods to stellar
parallax and stellar magnitudes. Eddington used statistics
for star counts. Modern cosmology (post-1998) relies
heavily on Bayesian inference and MCMC.

## 3. Development of Understanding

- **Pascal/Fermat**: probability foundations (1654).
- **Bernoulli**: law of large numbers (1713).
- **De Moivre**: normal approximation to binomial (1733).
- **Laplace**: central limit theorem (1812), Bayesian
  probability.
- **Gauss**: least squares, normal distribution (1809).
- **Legendre**: least squares method (1805).
- **Bessel**: statistical methods for astronomy (1830s–1840s).
- **Fisher**: maximum likelihood, Fisher information (1920s).
- **Neyman/Pearson**: hypothesis testing (1930s).
- **Bayes/Laplace**: Bayesian inference (1763/1812).
- **Metropolis et al.**: MCMC (1953).
- **Hastings**: Metropolis-Hastings algorithm (1970).
- **Gelfand/Smith**: Gibbs sampling (1990).
- **Modern**: nested sampling (Skilling 2004), Hamiltonian
  Monte Carlo (Neal 2011), variational inference.

## 4. Fundamental Mathematical Concepts

### 4.1 Random variables and distributions

A random variable $X$ takes values according to probability
distribution $p(x)$. Key distributions:

- **Gaussian (normal)**: $p(x) = \frac{1}{\sqrt{2\pi\sigma^2}}
  e^{-(x-\mu)^2/(2\sigma^2)}$ — measurement errors.
- **Poisson**: $p(k) = \lambda^k e^{-\lambda}/k!$ — photon
  counting, rare events.
- **Binomial**: $p(k) = \binom{n}{k}p^k(1-p)^{n-k}$ — yes/no
  measurements.
- **Chi-squared**: $p(x; k) = x^{k/2-1}e^{-x/2}/(2^{k/2}
  \Gamma(k/2))$ — sum of squared Gaussian errors.
- **Student's t**: for small samples with unknown variance.
- **Exponential**: $p(x) = \lambda e^{-\lambda x}$ — waiting
  times, decay.
- **Power law**: $p(x) \propto x^{-\alpha}$ — astrophysical
  distributions (IMF, luminosity function, flux distribution).

### 4.2 Expectation, variance, covariance

$\langle X\rangle = \int x p(x)dx$. Variance $\sigma^2 =
\langle(X-\langle X\rangle)^2\rangle$. Covariance
$\operatorname{Cov}(X,Y) = \langle(X-\mu_X)(Y-\mu_Y)\rangle$.
For Gaussian variables, the covariance matrix fully describes
the joint distribution.

### 4.3 Central limit theorem

For $n$ independent identically distributed random variables
with finite variance, the sample mean is asymptotically
Gaussian:

$$\bar{X}_n \sim N\left(\mu, \frac{\sigma^2}{n}\right).$$

This justifies Gaussian error analysis — the foundation of
most astronomical data reduction.

### 4.4 Error propagation

For $y = f(x_1,\dots,x_n)$ with independent errors:

$$\sigma_y^2 \approx \sum_i \left(\frac{\partial f}
{\partial x_i}\right)^2\sigma_i^2.$$

For correlated errors, include covariance terms. This is the
first-order approximation — adequate for small errors.

### 4.5 Least squares

Minimize $\chi^2 = \sum_i (y_i - f(x_i;\theta))^2/\sigma_i^2$.
The solution satisfies the normal equations. Covariance of
parameters: $(A^{\mathsf T}A)^{-1}$ for unweighted, or
$(A^{\mathsf T}WA)^{-1}$ for weighted.

**Chi-squared statistic**: $\chi^2 = \sum (y_i - f_i)^2/
\sigma_i^2$ follows chi-squared distribution with $n-p$
degrees of freedom (for $n$ data points, $p$ parameters).
Good fit: $\chi^2 \approx n-p$; $\chi^2 \gg n-p$ indicates
poor fit or underestimated errors.

### 4.6 Maximum likelihood estimation

The likelihood $\mathcal{L}(\theta|\{x_i\}) = \prod_i p(x_i|
\theta)$ — probability of data given parameters. MLE finds
$\hat{\theta}$ maximizing $\mathcal{L}$ (or equivalently
minimizing $-2\ln\mathcal{L}$).

**Worked example**: For Gaussian errors, MLE = least squares.
For Poisson data (photon counting), MLE differs — important
for low-count astronomy.

### 4.7 Bayesian inference

Bayes' theorem: $p(\theta|D) \propto p(D|\theta)p(\theta)$ —
posterior = likelihood × prior. This is the modern approach
to astronomical parameter estimation.

**Priors**: encode prior knowledge (e.g., physical constraints,
theoretical expectations). Choice of prior can affect results,
especially for weak constraints.

**Posterior**: full probability distribution of parameters
given data — provides credible intervals, model comparison
(via Bayes factors or evidence).

### 4.8 Monte Carlo methods

- **Monte Carlo integration**: estimate integrals by random
  sampling.
- **MCMC**: Markov Chain Monte Carlo — sample from posterior
  distribution (Metropolis-Hastings, Gibbs sampling).
- **Nested sampling**: compute Bayesian evidence for model
  comparison (Skilling 2004).
- **Hamiltonian Monte Carlo**: gradient-based MCMC — efficient
  for high-dimensional problems (used by Cobaya for cosmology).

## 5. Mathematical Mechanisms

### 5.1 Central limit theorem

Sum of many independent errors → Gaussian distribution.
This justifies Gaussian error analysis even for non-Gaussian
measurement processes.

### 5.2 Fisher information

The Fisher information matrix $F_{ij} = -\langle\partial^2
\ln\mathcal{L}/\partial\theta_i\partial\theta_j\rangle$ bounds
the covariance of any unbiased estimator (Cramér–Rao bound):
$\operatorname{Cov}(\hat{\theta}) \ge F^{-1}$. This is the
fundamental limit on parameter estimation precision.

### 5.3 Bayesian updating

Prior + likelihood → posterior. As data accumulates, posterior
concentrates around true values. This is the formal framework
for learning from astronomical observations.

### 5.4 Model comparison

Bayesian evidence $p(D|M) = \int p(D|\theta,M)p(\theta|M)d\theta$
allows comparison of competing models — essential for testing
cosmological models, stellar models, etc.

## 6. Governing Equations and Worked Examples

### 6.1 Gaussian error propagation

For $y = x_1 + x_2$ with independent errors $\sigma_1,\sigma_2$:

$$\sigma_y = \sqrt{\sigma_1^2 + \sigma_2^2}.$$

For $y = x_1 x_2$: $\sigma_y/y = \sqrt{(\sigma_1/x_1)^2 +
(\sigma_2/x_2)^2}$.

For $y = \ln x$: $\sigma_y = \sigma_x/x$.

### 6.2 Least squares fit

For linear model $y = a + bx$ with equal errors:

$$a = \bar{y} - b\bar{x},\quad b = \frac{\sum(x_i-\bar{x})(y_i-
\bar{y})}{\sum(x_i-\bar{x})^2}.$$

Errors: $\sigma_b = \sigma/\sqrt{\sum(x_i-\bar{x})^2}$,
$\sigma_a = \sigma\sqrt{1/n + \bar{x}^2/\sum(x_i-\bar{x})^2}$.

### 6.3 Chi-squared test

For $n$ measurements with $p$ fitted parameters:

$$\chi^2 = \sum_{i=1}^n \frac{(y_i - f(x_i;\hat{\theta}))^2}
{\sigma_i^2}.$$

If model correct and errors Gaussian, $\chi^2 \sim \chi^2_{n-p}$.
Good fit: $\chi^2/(n-p) \approx 1$. Reduced chi-squared
$\chi^2_\nu = \chi^2/(n-p)$.

**Worked example**: Fit a line to 10 points; $\chi^2 = 12.5$,
$n-p = 8$. $\chi^2_\nu = 1.56$. For 8 dof, $\chi^2 = 12.5$
corresponds to $p$-value ~0.13 — acceptable fit (not rejected
at 5% level).

### 6.4 Maximum likelihood for Poisson data

For photon counting with expected rate $\mu$:

$$P(k|\mu) = \frac{\mu^k e^{-\mu}}{k!}.$$

MLE: $\hat{\mu} = k$ (observed count). Variance: $\sigma_\mu
= \sqrt{\mu}$ (Poisson noise).

**Worked example**: For 100 photons detected in exposure
time $T$, count rate $= 100/T$ with error $\sqrt{100}/T =
10/T$ — 10% uncertainty. For low counts (e.g., 4 photons),
error is 50% — Poisson statistics dominate.

### 6.5 Bayesian parameter estimation

Posterior: $p(\theta|D) \propto \mathcal{L}(\theta)\pi(\theta)$.
For Gaussian likelihood and flat prior:

$$p(\theta|D) \propto e^{-\chi^2/2}.$$

Credible interval: range containing 68% (or 95%) of posterior
probability.

**Worked example**: For a single Gaussian measurement
$x = 10 \pm 2$, flat prior: posterior is Gaussian centered
at 10 with $\sigma = 2$. 68% credible interval: [8,12].

### 6.6 MCMC sampling

Metropolis-Hastings algorithm:

1. Start at $\theta_0$.
2. Propose $\theta' = \theta + \epsilon$ (random step).
3. Accept with probability $\min(1, p(\theta'|D)/p(\theta|D))$.
4. Repeat.

After burn-in, samples approximate posterior distribution.

**Gibbs sampling**: sample each parameter conditional on
others — efficient for high-dimensional problems.

### 6.7 Cosmological parameter estimation

Modern cosmology uses Bayesian inference with MCMC or
nested sampling. The likelihood combines CMB power spectrum,
baryon acoustic oscillations, supernova distances, weak
lensing, etc.

**Worked example**: Planck 2018 results (MULTI-OBSERVATION
SUPPORTED):

- $H_0 = 67.4 \pm 0.5$ km/s/Mpc
- $\Omega_m = 0.315 \pm 0.007$
- $\Omega_b = 0.0493 \pm 0.0006$
- $n_s = 0.9649 \pm 0.0042$
- $\sigma_8 = 0.811 \pm 0.006$

These constraints come from fitting the ΛCDM model to CMB
+ BAO + other data via MCMC — the posterior distributions
are approximately Gaussian with small correlations.

## 7. Physical Mechanisms

- **CLT**: many small errors → Gaussian.
- **Ergodicity**: time average = ensemble average for
  stationary processes.
- **Bayesian updating**: prior + data → posterior.
- **Fisher information**: fundamental limit on precision.
- **Occam's razor**: Bayesian evidence penalizes complexity.

## 8. Classification Systems

- **Frequentist vs. Bayesian**: different interpretations of
  probability.
- **Parametric vs. non-parametric**: model-based vs.
  distribution-free.
- **Point vs. interval estimation**: single value vs.
  credible/confidence intervals.
- **MLE vs. Bayesian**: different philosophies.
- **MCMC vs. nested sampling vs. HMC**: different sampling
  algorithms.
- **Gaussian vs. Poisson vs. other distributions**: different
  noise models.

## 9. Observational Evidence

- **Gaia astrometry**: positions, parallaxes, proper motions
  with full covariance matrices — DIRECTLY OBSERVED.
- **CMB power spectrum**: cosmological parameters with
  uncertainties — MULTI-OBSERVATION SUPPORTED.
- **Supernova cosmology**: distance moduli with errors —
  DIRECTLY OBSERVED.
- **Exoplanet parameters**: orbital elements with uncertainties
  — DIRECTLY OBSERVED.
- **Stellar parameters**: temperatures, metallicities with
  errors — MULTI-OBSERVATION SUPPORTED.
- **Galaxy properties**: masses, sizes, distances with
  uncertainties — MULTI-OBSERVATION SUPPORTED.

## 10. Instrumentation and Measurement

- **Photon counting**: Poisson statistics.
- **CCD/CMOS detectors**: read noise, dark current, photon
  noise.
- **Spectrographs**: wavelength calibration, flux calibration.
- **Photometers**: magnitude system, color indices.
- **Interferometers**: visibility uncertainties.
- **Timing**: arrival time uncertainties.

## 11. Theoretical Models

- **Error models**: Gaussian, Poisson, Student's t.
- **Likelihood functions**: Gaussian, Poisson, binomial.
- **Prior distributions**: uniform, Jeffreys, informative.
- **Cosmological models**: ΛCDM, extensions.
- **Stellar models**: isochrones, spectra.
- **Galaxy models**: luminosity functions, mass functions.

## 12. Important Discoveries

- Least squares (Gauss 1809, Legendre 1805): orbit
  determination — THEORETICALLY DERIVED.
- Normal distribution (Gauss): error law — THEORETICALLY
  DERIVED.
- Stellar parallax (Bessel 1838): first direct distance —
  DIRECTLY OBSERVED.
- Hubble's law (1929): distance-velocity relation —
  DIRECTLY OBSERVED.
- Cosmic microwave background (1965): validates Big Bang —
  DIRECTLY OBSERVED.
- Dark energy (1998): supernova cosmology — DIRECTLY
  OBSERVED.
- Exoplanets (1995+): radial velocity + transit statistics —
  DIRECTLY OBSERVED.
- Hubble tension: $H_0$ discrepancy — CONTESTED (systematics
  vs. new physics).

## 13. Major Scientific Contributors

Pascal, Fermat, Bernoulli, De Moivre, Laplace, Gauss, Legendre,
Bessel, Maxwell, Boltzmann, Fisher, Neyman, Pearson, Bayes,
Jeffreys, Metropolis, Hastings, Gelfand, Smith, Skilling,
Neal, and the astrostatistics community.

## 14. Important Objects and Systems

All astronomical objects — stars, galaxies, clusters, CMB,
exoplanets, pulsars, transients — require statistical analysis.
Specific applications: astrometric catalogs, photometric
surveys, spectroscopic surveys, time-domain surveys, CMB
experiments, GW detections.

## 15. Representative Case Studies

**Case 15.1 — Gaia astrometric solution.** Gaia observes each
star ~70–100 times. The astrometric parameters (position,
parallax, proper motion) are estimated by weighted least
squares with full covariance propagation. The design matrix
is sparse; iterative solvers handle ~10^9 parameters. Result:
positions good to ~20–100 µas, parallaxes to ~20–100 µas —
the most precise astrometric catalog ever (DIRECTLY OBSERVED;
Lindegren et al. 2021, *A&A*).

**Case 15.2 — Cosmological parameter estimation.** Planck
2018 combined CMB temperature and polarization power spectra
with BAO, supernovae, and weak lensing. The likelihood is
computed via Boltzmann codes (CLASS, CAMB); parameters
estimated via MCMC (Cobaya) or nested sampling (PolyChord).
Result: $\Lambda$CDM parameters to ~1% precision — the most
precise cosmological constraints (MULTI-OBSERVATION
SUPPORTED).

**Case 15.3 — Exoplanet occurrence rates.** The frequency of
exoplanets as function of period and radius is estimated from
transit surveys (Kepler, TESS) with completeness corrections
and false-positive rates. Bayesian hierarchical models
account for detection efficiency — giving occurrence rates
with uncertainties (MULTI-OBSERVATION SUPPORTED; e.g.,
Petigura et al. 2013, *PNAS*; Bryson et al. 2021, *AJ*).

## 16. Current Research

- Simulation-based inference (neural posterior estimation)
  for complex likelihoods.
- Hierarchical Bayesian models for survey systematics.
- Gaussian processes for time-series analysis (e.g., stellar
  variability, AGN light curves).
- Approximate Bayesian computation (ABC) for intractable
  likelihoods.
- Machine learning for emulators of expensive simulations.
- Hubble tension: statistical analysis of systematic vs.
  physical explanations.

## 17. Competing Theories and Frameworks

- Frequentist vs. Bayesian approaches.
- Parametric vs. non-parametric methods.
- MLE vs. Bayesian estimation.
- Different prior choices.
- Model selection criteria (AIC, BIC, Bayes factors).
- Gaussian vs. robust statistics.

## 18. Uncertainties and Observational Limitations

- Measurement errors: photon noise, calibration, systematics.
- Model uncertainties: incomplete physics, approximations.
- Selection effects: detection efficiency varies.
- Cosmic variance: finite volume sampling.
- Prior sensitivity: Bayesian results depend on priors.
- Non-Gaussianity: standard methods assume Gaussianity.
- Covariance estimation: often poorly constrained.

## 19. Unsolved Problems

- Hubble tension: $H_0$ discrepancy between early and late
  universe measurements — unresolved (CONTESTED).
- $S_8$ tension: amplitude of matter fluctuations discrepancy.
- Optimal covariance estimation for large-scale structure.
- Machine learning interpretability for astronomical inference.
- Real-time anomaly detection in massive time-series data.
- Quantum algorithms for statistical inference.

## 20. Interdisciplinary Relationships

Statistics connects to: all of astronomy (data analysis),
mathematics (probability theory), physics (statistical
mechanics), computer science (machine learning), and every
field that deals with uncertainty. In astronomy: astrometry,
photometry, spectroscopy, cosmology, time-domain astronomy,
and survey science.

## 21. Future Research Directions

- Next-generation surveys (LSST, Euclid, Roman, SKA) require
  advanced statistical methods.
- Simulation-based inference for complex models.
- Hierarchical models for multi-survey combination.
- Real-time anomaly detection for transient alerts.
- Quantum computing for statistical inference.
- Better treatment of systematic uncertainties.

## 22. Comprehensive Synthesis

Probability and statistics are the language of uncertainty —
and astronomy is a science of uncertainty. Every measurement
has error; every conclusion is probabilistic. From Gauss's
least squares for orbit determination to modern Bayesian
cosmology, statistical inference has been essential. The
tools developed for astronomy (Gaussian error law, chi-squared,
MCMC, nested sampling) are now used across all sciences.
Understanding statistics is understanding how astronomical
knowledge is certified.

## 28. Depth-Expansion Addendum: Extended Derivations and Worked Examples

### 28.1 Full derivation of the Gaussian likelihood and Fisher matrix

For $N$ independent measurements $x_i$ of a parameter $\mu$ with
known Gaussian errors $\sigma_i$, the likelihood is

$$\ln\mathcal L(\mu) = -\frac12\sum_i\frac{(x_i-\mu)^2}{\sigma_i^2}
- \frac12\sum_i\ln(2\pi\sigma_i^2).$$

Differentiating twice:

$$\frac{\partial^2\ln\mathcal L}{\partial\mu^2}
= -\sum_i\frac{1}{\sigma_i^2} = -F,$$

so the Fisher information for a single Gaussian mean is simply the
inverse-variance sum. The Cramér–Rao bound gives
$\sigma_\mu \ge 1/\sqrt{F} = 1/\sqrt{\sum\sigma_i^{-2}}$ — the
familiar inverse-variance combination. For a linear model
$y_i = A_{ij}\theta_j + \epsilon_i$ the Fisher matrix is
$F_{jk} = \sum_i A_{ij}A_{ik}/\sigma_i^2 = (A^{\mathsf
T}WA)_{jk}$ with $W = \operatorname{diag}(1/\sigma_i^2)$, which is
exactly the normal-equations matrix of weighted least squares.
This identity — Fisher information equals the curvature of the
log-likelihood equals the least-squares design matrix — is why
Fisher forecasts (e.g. predicted parameter errors for a proposed
survey) are computed by inverting $A^{\mathsf T}WA$ before any data
exist.

### 28.2 Poisson statistics in photon counting

Photon counts are Poisson: for expected mean $\mu$, the
probability of $k$ counts is $p(k) = \mu^k e^{-\mu}/k!$, with
variance equal to the mean. For large $\mu$ the distribution
approaches Gaussian with $\sigma = \sqrt\mu$. A worked example: a
source detected with 400 source counts plus 100 background counts
in the extraction aperture has $S = 300 \pm \sqrt{400+100} =
300\pm22$ source counts — note the background enters the noise
budget even though it is subtracted from the signal. The
signal-to-noise is $300/\sqrt{500} \approx 13.4$. For faint
sources where $\mu \lesssim 10$ the Gaussian approximation fails
and exact Poisson likelihoods (Cash statistic,
$C = 2\sum_i[m_i - n_i\ln m_i]$) must be used — the standard
approach in X-ray astronomy where counts are low.

### 28.3 Bayesian updating: a worked parallax example

Suppose a star has a parallax measurement $\varpi = 10.0 \pm
0.5\ {\rm mas}$ (Gaussian) and a prior on distance uniform in
volume, $p(d) \propto d^2$ for $d < d_{\max}$. The likelihood in
terms of distance is $p(\varpi|d) = \mathcal N(1/d\cdot1000,
0.5)$. The posterior $p(d|\varpi) \propto d^2
\exp[-(\varpi - 1000/d)^2/(2\sigma^2)]$ peaks near $d = 100\ {\rm
pc}$ but is skewed: the Lutz–Kelker bias means the naive
$1/\varpi$ distance underestimates the true distance on average
when fractional parallax errors exceed ~10%. Bayesian inference
with an explicit prior avoids this bias; this is exactly why Gaia
and other astrometric analyses publish full posteriors rather than
point distances. The prior choice matters: a uniform-in-volume
prior is appropriate for field stars, while a prior matched to a
stellar population (e.g. a Galactic density model) is better for
specific lines of sight.

### 28.4 Model comparison: Bayes factors for exoplanet signals

Comparing a one-planet Keplerian model $M_1$ against a two-planet
model $M_2$ requires the evidence
$p(D|M) = \int p(D|\theta,M)\pi(\theta|M)d\theta$, not just the
best-fit likelihood — the two-planet model always fits better in
sample but is penalized by its larger prior volume (Occam's razor,
implemented mathematically). The Bayes factor
$B_{21} = p(D|M_2)/p(D|M_1)$ exceeding ~150 constitutes "very
strong" evidence on the Kass–Raftery scale. Nested sampling
(Skilling) computes this integral directly by replacing the
likelihood constraint with a sequence of shrinking prior volumes
$X_i = e^{-i/N}$ and summing $\mathcal Z \approx \sum_i
L_i(X_{i-1}-X_i)$. For radial-velocity exoplanet searches this is
the standard tool for deciding whether a periodic signal warrants
a planetary interpretation versus stellar activity.

### 28.5 Frequentist pitfalls relevant to astronomy

Multiple comparisons inflate false positives: searching $10^6$
independent frequencies for periodicity at nominal $3\sigma$
expect ~1.3 false detections per dataset, which is why pulsar and
exoplanet searches demand far higher thresholds (e.g. $5\sigma$ or
false-alarm probabilities $<10^{-6}$ after trial correction).
Look-elsewhere effect applies equally to source detection in
images: a $5\sigma$ fluctuation somewhere in a map of $10^7$
beams is expected by chance. The "prosecutor's fallacy" —
confusing $p(D|H_0)$ with $p(H_0|D)$ — is why p-values alone
cannot establish discoveries; Bayesian model odds or explicit
false-alarm calibration are required. These considerations are not
bookkeeping: they determine which signals astronomers trust.

### 28.6 Worked likelihood: fitting a linear trend with errors in both variables

Consider measuring a period–luminosity relation: $N$ stars with
periods $P_i$ (errors $\sigma_P$) and magnitudes $m_i$ (errors
$\sigma_m$), fitting $m = a + b\log P$. The standard weighted
least squares treats $P$ as error-free; the correct likelihood
accounts for errors in both variables by writing the residual
perpendicular-ish to the model:

$$\chi^2 = \sum_i \frac{(m_i - a - b\log P_i)^2}
{\sigma_{m,i}^2 + b^2\sigma_{\log P,i}^2}.$$

The $b^2\sigma_{\log P}^2$ term in the denominator inflates the
effective variance where the slope is steep — the "effective
variance" method. Iterating: guess $b$, compute $\chi^2$ minimum
over $a,b$ via weighted linear regression, update $b$, converge.
For the Leavitt law of Cepheids the slope is about $-2.7$ in
$V$-band magnitudes per decade of period; errors in period are
usually negligible compared with magnitude errors, but for
eclipsing binaries and astrometric orbits errors in both
coordinates are comparable and the full treatment is mandatory.
This likelihood is also the building block of the
BCES (bivariate correlated errors and scatter) estimator used in
quasar and galaxy scaling-relation studies.

### 28.7 Hierarchical modeling for astronomical populations

Individual objects share hyperparameters describing the
population. A hierarchical model writes
$p(\theta_i|\alpha)\,p(\alpha)$ for object-level parameters
$\theta_i$ and population hyperparameters $\alpha$ (e.g. mean and
scatter of the stellar mass function). The likelihood marginalizes
over $\theta_i$ for each object and over $\alpha$ globally. This
is essential when measurements are noisy and selection effects
matter: a magnitude-limited survey observes preferentially the
bright tail of any population, so fitting individual objects and
then averaging biases the inferred population parameters. The
correct treatment models the selection function $p(\text{detect}
|\theta)$ explicitly in the likelihood,
$p(D_i|\theta_i,S_i) = p(D_i|\theta_i)S_i(\theta_i)/Z_i$ with
normalization $Z_i = \int p(D|\theta)S_i(\theta)d\theta$.
Hierarchical Bayesian models of this form underpin modern
exoplanet population synthesis, the Galactic stellar initial
mass function, and cosmological analyses where the selection
function of a survey couples to the cosmological parameters.

### 28.8 Information criteria: AIC and BIC in practice

When full Bayesian evidence is expensive, information criteria
approximate the Occam penalty. The Akaike information criterion
${\rm AIC} = 2k - 2\ln\mathcal L_{\max}$ penalizes each free
parameter by 2; the Bayesian information criterion
${\rm BIC} = k\ln N - 2\ln\mathcal L_{\max}$ penalizes by
$\ln N$ per parameter, growing harsher with sample size. For
$N = 10^4$ photometric points, BIC penalizes a new parameter by
$\ln(10^4) \approx 9.2$ log-likelihood units — demanding very
strong evidence for extra complexity. These criteria are widely
used in light-curve classification (RR Lyrae vs. Cepheid vs.
eclipsing binary templates) and in deciding whether a transit
signal's odd/even depth differences warrant a blended-eclipsing
binary interpretation. They are approximations: AIC targets
predictive accuracy, BIC targets the true model asymptotically,
and neither fully captures prior information — but both are
computationally trivial compared with nested-sampling evidences
and serve as useful first filters.

### 28.9 The Jeffreys prior and objective Bayesian analysis

When no informative prior exists, the Jeffreys prior
$\pi_J(\theta) \propto \sqrt{\det F(\theta)}$ — the square root of
the Fisher information determinant — provides a reparameterization-
invariant default. For a Poisson rate it gives $\pi(\lambda)
\propto \lambda^{-1/2}$; for a binomial proportion $p$ it gives
the uniform prior $\pi(p) = 1$. Jeffreys priors are "objective" in
the sense that two analysts using different but equivalent
parameterizations obtain the same posterior — a property that
matters when comparing published analyses of the same dataset
(e.g. different choices of spectral-index parametrization in
radio astronomy). They are not universally appropriate: for
parameters with physical boundaries (e.g. $e \ge 0$ for orbital
eccentricity) the Jeffreys prior may place mass in unphysical
regions, and truncated or informed priors are then required.

### 28.10 Worked chi-squared goodness-of-fit test

A spectral fit yields $\chi^2 = 118.4$ for $N = 100$ data points
and $k = 5$ fitted parameters, so $\nu = 95$ degrees of freedom.
The reduced chi-squared is $\chi^2_\nu = 118.4/95 = 1.246$. The
variance of $\chi^2_\nu$ is $2/\nu \approx 0.021$, so the standard
deviation is $\sqrt{2/\nu} \approx 0.145$; the observed 1.246 is
about $1.7\sigma$ high — marginally acceptable. If instead
$\chi^2_\nu = 2.0$, the probability of exceeding it by chance is
$p \approx 10^{-6}$, and the correct response is not to rescale
error bars but to question the model: missing lines, wrong
continuum, or underestimated systematics. This distinction —
goodness of fit tests the model, not the parameter errors — is one
of the most commonly misunderstood points in astronomical data
analysis, and the reason pipelines report both $\chi^2$ and
residual diagnostics.

### 28.11 Worked example: combining parallax measurements

A star observed by two independent surveys yields parallaxes
$\varpi_1 = 5.00 \pm 0.10\ {\rm mas}$ and
$\varpi_2 = 5.18 \pm 0.15\ {\rm mas}$. If the measurements are
independent and unbiased, the combined estimate is the
inverse-variance weighted mean:

$$\varpi = \frac{\varpi_1/\sigma_1^2 + \varpi_2/\sigma_2^2}
{1/\sigma_1^2 + 1/\sigma_2^2}
= \frac{5.00/0.01 + 5.18/0.0225}{100 + 44.44}
= 5.057\ {\rm mas},$$

$$\sigma_\varpi = \frac{1}{\sqrt{1/\sigma_1^2+1/\sigma_2^2}}
= \frac{1}{\sqrt{144.44}} = 0.083\ {\rm mas}.$$

The corresponding distance is $d = 1/\varpi = 197.7\ {\rm pc}$.
The two measurements differ by $(5.18-5.00)/\sqrt{0.10^2+0.15^2}
= 0.18/0.180 = 1.0\sigma$ — perfectly consistent. Had they differed
by $>3\sigma$, the correct response would be to suspect a
systematic (e.g. unmodeled orbital motion or calibration offset)
rather than average blindly. This is the statistical discipline
behind combining Gaia, HST, and ground-based parallax programs:
inverse-variance weighting is optimal only for independent,
Gaussian, unbiased measurements, and every assumption should be
checked before it is applied.

### 28.12 Estimating a distribution from noisy data: the deconvolution problem

Observed distributions are convolutions of the true distribution
with measurement errors. If true values $x$ have density $f(x)$
and errors are Gaussian $\mathcal N(0,\sigma_i^2)$ varying per
object, the observed density is
$g(y) = \int f(x)\,\mathcal N(y;x,\sigma^2)\,dx$ — a Fredholm
integral equation of the first kind. Inverting it (deconvolution)
is ill-posed: high-frequency components of $f$ are amplified by
the Gaussian kernel's exponential damping $\exp(-\sigma^2k^2/2)$.
In practice astronomers use regularization (Tikhonov penalty
$\alpha\int f''^2dx$), maximum entropy, or parametric models with
hierarchical hyperparameters. The classic application is the
stellar initial mass function: observed luminosity functions must
be corrected for Malmquist bias, unresolved binarity, and
photometric errors before the underlying mass function can be
inferred — the same machinery used in gravitational-wave
population inference, where detector selection effects couple
the observed mass distribution to the sensitive volume.

### 28.13 Worked example: posterior for a binomial proportion

Suppose a transit survey observes $k = 7$ transiting planets among
$n = 200$ target stars. The frequentist estimate is
$p = 7/200 = 0.035$. With a uniform prior $\pi(p) = 1$, the
posterior is Beta$(k+1, n-k+1) = $ Beta$(8, 194)$, with mean
$8/202 = 0.0396$ and standard deviation
$\sqrt{8\cdot194/(202^2\cdot203)} \approx 0.0137$. The 95%
credible interval is approximately $[0.015, 0.067]$. A
Beta-binomial hierarchical model would instead place a prior on
the occurrence rate $p$ drawn from the population, sharing
information across stellar types — essential when the true rate
depends on stellar mass, metallicity, and orbital period. The
formalism generalizes to any counting experiment: planet
occurrence rates, supernova rates per unit volume, FRB detection
rates. The key subtlety is that the likelihood must include the
detection probability as a function of signal strength — a
transit of depth $\delta$ on a faint star may fall below the
detection threshold, biasing the raw count.

### 28.14 Cross-validation and predictive checks in model validation

A fitted model should predict data it has not seen. $K$-fold
cross-validation partitions the data into $K$ subsets, fits on
$K-1$ folds, and evaluates prediction error on the held-out fold,
rotating so every point is predicted once. For time-series data
(e.g. light curves) random folds leak information; blocked or
forward-chaining validation respects temporal order. Posterior
predictive checks extend this to Bayesian models: simulate
replicated datasets $D^{\rm rep}$ from the posterior predictive
distribution $p(D^{\rm rep}|D) = \int p(D^{\rm rep}|\theta)
p(\theta|D)d\theta$ and compare test statistics $T(D^{\rm rep})$
against $T(D)$. If the model is adequate, the observed statistic
should lie within the distribution of replicated statistics. A
common failure in astronomy is fitting only the mean relation
while ignoring scatter — e.g. fitting a period–luminosity relation
but not its intrinsic width — which posterior predictive checks
on the residual distribution reveal immediately.
## 24. Bibliography

Books:

- P. R. Bevington & D. K. Robinson, *Data Reduction and Error
  Analysis for the Physical Sciences* (any ed.) — standard
  reference.
- G. Cowan, *Statistical Data Analysis* (1998) — particle
  physics focus but applicable.
- A. Gelman et al., *Bayesian Data Analysis* (any ed.) —
  Bayesian methods.
- S. Gregory, *Bayesian Logical Data Analysis for the
  Physical Sciences* (2005) — astrostatistics focus.
- T. Loredo, "Bayesian Inference in Astrophysics" — review
  (in *Astrophysical Quantities*, 2000).
- J. D. Scargle, "Studies in Astronomical Time Series Analysis"
  — series of papers on period search.
- E. T. Jaynes, *Probability Theory: The Logic of Science*
  (2003) — Bayesian foundations.
- R. A. Fisher, *Statistical Methods for Research Workers*
  (1925).

Original papers:

- C. F. Gauss, *Theoria Motus Corporum Coelestium in Sectionibus
  Conicis Solem Ambientium* (1809) — least squares.
- A. M. Legendre, *Nouvelles méthodes pour la détermination
  des orbites des comètes* (1805) — least squares.
- T. Bayes, "An Essay towards solving a Problem in the
  Doctrine of Chances" (1763), *Phil. Trans. R. Soc.*.
- S. Laplace, *Théorie analytique des probabilités* (1812).
- R. A. Fisher, "On the Mathematical Foundations of Theoretical
  Statistics" (1922), *Phil. Trans. R. Soc.* A 222, 309.
- N. Metropolis et al., "Equation of State Calculations by
  Fast Computing Machines" (1953), *J. Chem. Phys.* 21, 1087.
- J. Skilling, "Nested Sampling" (2004), *AIP Conf. Proc.*
  735, 395.
- R. M. Neal, "MCMC using Hamiltonian dynamics" (2011),
  *Handbook of Markov Chain Monte Carlo*.
- L. Verde et al., "The Cosmic Rosetta Stone" (2013),
  *Astroparticle Physics* 48, 16 — cosmological inference.
- Planck Collaboration, *Planck 2018 results VI* (2018),
  *A&A* 641, A6 — cosmological parameters.

Data references:

- Gaia DR3, Planck 2018, SDSS, DES, Pantheon+ supernovae.

## 25. Glossary

- **Bayesian inference**: posterior = likelihood × prior.
- **Chi-squared**: $\chi^2 = \sum(y_i-f_i)^2/\sigma_i^2$.
- **Credible interval**: Bayesian confidence interval.
- **Fisher information**: $F_{ij} = -\langle\partial^2\ln
  \mathcal{L}/\partial\theta_i\partial\theta_j\rangle$.
- **Likelihood**: $\mathcal{L}(\theta|D) = p(D|\theta)$.
- **MCMC**: Markov Chain Monte Carlo.
- **MLE**: maximum likelihood estimation.
- **Posterior**: $p(\theta|D) \propto \mathcal{L}\pi$.
- **Prior**: $\pi(\theta) = p(\theta)$.
- **p-value**: probability of data given null hypothesis.

## 26. Equation and Symbol Index

- $p(x) = \frac{1}{\sqrt{2\pi\sigma^2}}e^{-(x-\mu)^2/(2\sigma^2)}$
  — Gaussian.
- $p(k) = \mu^ke^{-\mu}/k!$ — Poisson.
- $\chi^2 = \sum(y_i-f_i)^2/\sigma_i^2$ — chi-squared.
- $\sigma_y^2 = \sum(\partial f/\partial x_i)^2\sigma_i^2$ —
  error propagation.
- $\mathcal{L}(\theta|D) = \prod p(x_i|\theta)$ — likelihood.
- $p(\theta|D) \propto \mathcal{L}(\theta)\pi(\theta)$ — Bayes.
- $\operatorname{Cov}(\hat{\theta}) \ge F^{-1}$ — Cramér–Rao.
- $p(D|M) = \int p(D|\theta,M)p(\theta|M)d\theta$ — evidence.

## 27. Suggested Further Study

- Bevington & Robinson (error analysis), Gelman (Bayesian),
  Gregory (astrostatistics), Loredo (Bayesian in astrophysics).
  Cross-references: AA-04-034 (calculus), AA-04-041 (Fourier),
  AA-04-043 (numerics), AA-04-045 (optimization), AA-04-047
  (stochastic processes), AA-07-* (observational), AA-20-*
  (cosmology), AA-30-* (computational).

