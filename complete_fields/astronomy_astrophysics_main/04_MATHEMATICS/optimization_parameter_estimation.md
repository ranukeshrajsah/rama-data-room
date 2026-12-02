---
domain_id: AA-04-045
title: Optimization and Parameter Estimation in Astronomy
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: math-dept-agent
keywords: [optimization, parameter estimation, least squares, maximum likelihood, Bayesian inference, MCMC, gradient descent, global optimization, chi-squared, fitting]
evidence_labels: [THEORETICALLY DERIVED, EXPERIMENTALLY ESTABLISHED, MULTI-OBSERVATION SUPPORTED, DIRECTLY OBSERVED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/04_MATHEMATICS/optimization_parameter_estimation.md
document_type: document
last_reviewed: 2026-11-24
---

# Optimization and Parameter Estimation in Astronomy

## Abstract

Every astronomical measurement is an inverse problem: given
data, infer the physical parameters that produced it. This
requires optimization — finding parameter values that best
fit the data — and parameter estimation — quantifying the
uncertainties. Methods range from linear least squares to
nonlinear optimization to Bayesian inference with MCMC.
This treatise develops optimization theory and its astronomical
applications: fitting orbital elements, stellar parameters,
galaxy properties, cosmological parameters, and the modern
methods (gradient descent, machine learning, simulation-based
inference) transforming astronomical data analysis.

## 1. Definition and Scope

**Optimization**: finding values of variables that minimize
or maximize an objective function $f(x_1,\dots,x_n)$ subject
to constraints.

**Parameter estimation**: inferring model parameters from
data — point estimates (MLE, MAP), interval estimates
(confidence/credible), and uncertainty quantification.

**Key methods**: gradient descent, Newton's method, Levenberg–
Marquardt, simplex (Nelder–Mead), genetic algorithms, MCMC,
nested sampling, Hamiltonian Monte Carlo, variational
inference, machine learning (neural networks, emulators).

Astronomical applications: astrometric solutions, photometric
calibration, spectroscopic fitting, orbital determination,
distance measurements, cosmological parameter estimation,
survey analysis, and every form of data analysis.

## 2. Historical Origins

Optimization has ancient roots: Euclid's algorithm for GCD,
Archimedes' method for pi. Calculus of variations (Euler,
Lagrange) provided extremum principles. Gauss developed
least squares (1809) for orbit determination — the first
major astronomical optimization problem. Legendre published
least squares independently (1805). Fourier analysis provided
tools for periodic signals. The simplex method (Nelder–Mead
1965) and gradient descent (Cauchy 1847) provided general
optimization algorithms. MCMC (Metropolis 1953) enabled
Bayesian inference. Modern methods: machine learning,
simulation-based inference.

Astronomy's role: orbit determination drove least squares;
stellar spectroscopy drove nonlinear fitting; cosmology drove
Bayesian inference; and modern surveys (LSST, Euclid, SKA)
drive machine learning for real-time parameter estimation.

## 3. Development of Understanding

- **Gauss**: least squares, normal equations (1809).
- **Legendre**: least squares method (1805).
- **Cauchy**: gradient descent (1847).
- **Newton**: Newton's method for optimization (1687).
- **Raphson**: Newton–Raphson for systems (1690).
- **Marquardt**: Levenberg–Marquardt algorithm (1963).
- **Nelder–Mead**: simplex method (1965).
- **Metropolis**: MCMC (1953).
- **Hastings**: Metropolis–Hastings (1970).
- **Gelfand/Smith**: Gibbs sampling (1990).
- **Skilling**: nested sampling (2004).
- **Neal**: Hamiltonian Monte Carlo (2011).
- **Modern**: machine learning, simulation-based inference,
  variational inference.

## 4. Fundamental Mathematical Concepts

### 4.1 Unconstrained optimization

Minimize $f(x)$ over $x \in \mathbb{R}^n$. Necessary condition:
$\nabla f = 0$ (critical point). Sufficient: Hessian positive
definite (minimum) or negative definite (maximum).

**Gradient descent**: $x_{k+1} = x_k - \alpha\nabla f(x_k)$ —
first-order method, simple but slow for ill-conditioned
problems.

**Newton's method**: $x_{k+1} = x_k - H^{-1}\nabla f$ —
second-order, quadratic convergence but requires Hessian.

**Gauss–Newton**: for least squares $f = \frac{1}{2}\sum r_i^2$,
approximate Hessian as $J^{\mathsf T}J$ (ignoring second
derivatives of residuals) — robust and efficient.

**Levenberg–Marquardt**: blend Gauss–Newton with gradient
descent: $(J^{\mathsf T}J + \lambda I)\delta = -J^{\mathsf T}r$
— robust for ill-conditioned problems.

### 4.2 Constrained optimization

Constraints $g_i(x) = 0$ or $g_i(x) \le 0$. Lagrange multipliers
for equality constraints; KKT conditions for inequality.

### 4.3 Global optimization

Local methods find local minima; global methods seek global
minimum. Methods: grid search, random search, genetic
algorithms, simulated annealing, particle swarm, Bayesian
optimization.

### 4.4 Least squares

Minimize $\chi^2 = \sum_i (y_i - f(x_i;\theta))^2/\sigma_i^2$.
Linear least squares: closed-form solution. Nonlinear least
squares: iterative methods (Gauss–Newton, LM).

**Worked example**: Fit $y = a + bx$ to data. Normal equations
give closed-form $a, b$. For nonlinear models (e.g., Keplerian
orbit), iterate.

### 4.5 Maximum likelihood estimation

Maximize $\mathcal{L}(\theta|D) = \prod_i p(x_i|\theta)$.
Equivalent to minimizing $-2\ln\mathcal{L}$. For Gaussian
errors, MLE = least squares.

### 4.6 Bayesian inference

Posterior $p(\theta|D) \propto \mathcal{L}(\theta)\pi(\theta)$.
MAP (maximum a posteriori) = maximize posterior. MCMC samples
from posterior. Nested sampling computes evidence for model
comparison.

### 4.7 Machine learning methods

- **Neural networks**: universal function approximators —
  used for emulators, surrogate models.
- **Gaussian processes**: non-parametric regression with
  uncertainty — used for time series, interpolation.
- **Random forests**: ensemble methods for classification/
  regression.
- **Gradient boosting**: sequential ensemble — used for
  galaxy classification, photometric redshifts.
- **Simulation-based inference**: train neural networks on
  simulations to learn posterior — for complex likelihoods.

## 5. Mathematical Mechanisms

### 5.1 Gradient and Hessian

Gradient $\nabla f$ points in direction of steepest ascent;
Hessian $H$ describes curvature. Newton's method uses both
for quadratic convergence.

### 5.2 Conditioning

Condition number $\kappa = \lambda_{\max}/\lambda_{\min}$ of
Hessian determines convergence rate of gradient descent.
Ill-conditioned problems (high $\kappa$) converge slowly —
need preconditioning or second-order methods.

### 5.3 Convergence

Local methods converge to critical points; global methods to
global optimum. Convergence rates: linear (gradient descent),
quadratic (Newton), superlinear (secant).

### 5.4 Regularization

For ill-posed problems, add penalty term:
$\min \|Ax - b\|^2 + \lambda\|x\|^2$ (Tikhonov) or
$\lambda\|x\|_1$ (LASSO). Essential for deconvolution,
inverse problems, and machine learning.

## 6. Governing Equations and Worked Examples

### 6.1 Linear least squares

For $y = A\theta + \epsilon$, minimize $\|y - A\theta\|^2$.
Solution: $\hat{\theta} = (A^{\mathsf T}A)^{-1}A^{\mathsf T}y$.
Covariance: $(A^{\mathsf T}A)^{-1}\sigma^2$.

**Worked example**: Fit $y = a + bx$ to $(1,2),(2,3),(3,5)$.
$A = \begin{pmatrix}1&1\\1&2\\1&3\end{pmatrix}$, $y =
\begin{pmatrix}2\\3\\5\end{pmatrix}$. $A^{\mathsf T}A =
\begin{pmatrix}3&6\\6&14\end{pmatrix}$, $A^{\mathsf T}y =
\begin{pmatrix}10\\23\end{pmatrix}$. Solve: $\theta =
(A^{\mathsf T}A)^{-1}A^{\mathsf T}y$. Det = 42-36 = 6.
Inverse = (1/6)$\begin{pmatrix}14&-6\\-6&3\end{pmatrix}$.
$\theta = (1/6)\begin{pmatrix}14&-6\\-6&3\end{pmatrix}
\begin{pmatrix}10\\23\end{pmatrix} = (1/6)\begin{pmatrix}
140-138\\-60+69\end{pmatrix} = (1/6)\begin{pmatrix}2\\9
\end{pmatrix} = \begin{pmatrix}0.333\\1.5\end{pmatrix}$.
So $a = 0.333$, $b = 1.5$. Check:
$x=1$: $0.333+1.5 = 1.833$ vs 2 (residual 0.167); $x=2$:
$0.333+3 = 3.333$ vs 3 (residual -0.333); $x=3$: $0.333+4.5 =
4.833$ vs 5 (residual 0.167). Reasonable fit. $\chi^2 =
0.167^2 + 0.333^2 + 0.167^2 = 0.167$ for equal weights.

### 6.2 Nonlinear least squares

For model $y = f(x;\theta)$, minimize $\chi^2(\theta) =
\sum(y_i - f_i)^2/\sigma_i^2$. Gauss–Newton iteration:

$$\theta_{k+1} = \theta_k - (J^{\mathsf T}WJ)^{-1}
J^{\mathsf T}W(y - f),$$

where $J_{ij} = \partial f_i/\partial\theta_j$, $W =
\operatorname{diag}(1/\sigma_i^2)$.

**Worked example**: Fit Keplerian orbit to radial velocity
data. Parameters: $K$ (semi-amplitude), $e$ (eccentricity),
$\omega$ (argument of periastron), $P$ (period), $T_0$
(time of periastron). Nonlinear in $e,\omega,T_0$ — use LM.

### 6.3 Maximum likelihood for Poisson data

For photon counting, likelihood $\mathcal{L} = \prod
\mu_i^{n_i}e^{-\mu_i}/n_i!$. MLE for rate $\mu$: $\hat{\mu}
= n$ (observed count). For background-subtracted, use
profile likelihood.

### 6.4 Bayesian inference with MCMC

Posterior $p(\theta|D) \propto \mathcal{L}(\theta)\pi(\theta)$.
MCMC samples from posterior. For cosmology, Cobaya uses MCMC
or nested sampling.

**Worked example**: Planck 2018 ΛCDM parameters (MULTI-
OBSERVATION SUPPORTED): $H_0 = 67.4\pm0.5$ km/s/Mpc,
$\Omega_m = 0.315\pm0.007$, $\Omega_b = 0.0493\pm0.0006$,
$n_s = 0.9649\pm0.0042$, $\sigma_8 = 0.811\pm0.006$.

### 6.5 Gradient descent for machine learning

For neural network training, minimize loss $\mathcal{L}(w)$
over weights $w$. Gradient descent: $w_{k+1} = w_k - \alpha
\nabla\mathcal{L}$. Variants: Adam, RMSProp, SGD with momentum.

**Worked example**: Training a neural network to classify
galaxy morphologies (elliptical vs. spiral) from images —
uses gradient descent on cross-entropy loss. Achieves >95%
accuracy on test set (MULTI-OBSERVATION SUPPORTED; e.g.,
Dieleman et al. 2015, *MNRAS*).

### 6.6 Simulation-based inference

For complex likelihoods (e.g., galaxy formation), train neural
network on simulations to learn posterior $p(\theta|D)$
directly — bypasses explicit likelihood. Used for cosmological
parameter estimation from weak lensing, LSS (e.g., Alsing et
al. 2019, *MNRAS*; Lemos et al. 2023).

## 7. Physical Mechanisms

- **Convexity**: convex problems have unique global minimum.
- **Smoothness**: differentiability enables gradient methods.
- **Curvature**: Hessian determines convergence rate.
- **Regularization**: handles ill-posedness.
- **Bayesian updating**: prior + data → posterior.
- **Ensemble methods**: combine multiple estimators for
  robustness.

## 8. Classification Systems

- **Convex vs. non-convex**: unique vs. multiple minima.
- **Smooth vs. nonsmooth**: differentiable vs. not.
- **Local vs. global**: local vs. global optimum.
- **Deterministic vs. stochastic**: exact vs. random methods.
- **Gradient-based vs. gradient-free**: uses derivatives or
  not.
- **Frequentist vs. Bayesian**: different inference
  philosophies.
- **Parametric vs. non-parametric**: model-based vs.
  distribution-free.

## 9. Observational Evidence

- **Gaia astrometry**: positions, parallaxes, proper motions
  with full covariance — DIRECTLY OBSERVED.
- **Exoplanet parameters**: orbital elements with uncertainties
  — DIRECTLY OBSERVED.
- **Stellar parameters**: temperatures, metallicities, masses
  with errors — MULTI-OBSERVATION SUPPORTED.
- **Galaxy properties**: masses, sizes, distances, redshifts
  with uncertainties — MULTI-OBSERVATION SUPPORTED.
- **Cosmological parameters**: ΛCDM parameters with errors —
  MULTI-OBSERVATION SUPPORTED.
- **Photometric redshifts**: estimated redshifts with
  uncertainties — MULTI-OBSERVATION SUPPORTED.

## 10. Instrumentation and Measurement

- **Spectrographs**: wavelength calibration, flux calibration,
  line fitting.
- **Photometers**: magnitude calibration, color indices.
- **Interferometers**: visibility fitting, image reconstruction.
- **Timing**: period search, phase folding.
- **Astrometry**: position fitting, parallax measurement.
- **Polarimetry**: Stokes parameter fitting.

## 11. Theoretical Models

- **Orbital models**: Keplerian, post-Newtonian.
- **Stellar models**: isochrones, spectra.
- **Galaxy models**: luminosity functions, mass functions.
- **Cosmological models**: ΛCDM, extensions.
- **Atmospheric models**: radiative transfer.
- **Machine learning models**: neural networks, Gaussian
  processes, random forests.

## 12. Important Discoveries

- Least squares (Gauss 1809): orbit determination —
  THEORETICALLY DERIVED.
- Stellar parallax (Bessel 1838): first direct distance —
  DIRECTLY OBSERVED.
- Neptune prediction (1846): perturbation fitting —
  DIRECTLY OBSERVED.
- Hubble's law (1929): distance-velocity fits —
  DIRECTLY OBSERVED.
- Dark matter (Zwicky 1933): virial mass estimates —
  MULTI-OBSERVATION SUPPORTED.
- Dark energy (1998): supernova cosmology — DIRECTLY
  OBSERVED.
- Exoplanets (1995+): radial velocity + transit fitting —
  DIRECTLY OBSERVED.
- GW parameter estimation (2015+): matched filtering +
  Bayesian inference — DIRECTLY OBSERVED.

## 13. Major Scientific Contributors

Gauss, Legendre, Cauchy, Marquardt, Nelder, Mead, Metropolis,
Hastings, Gelfand, Smith, Skilling, Neal, Press, Teukolsky,
Vetterling, Flannery, and the astrostatistics community.

## 14. Important Objects and Systems

All astronomical objects — stars, galaxies, clusters, CMB,
exoplanets, pulsars, transients — require parameter estimation.
Specific applications: astrometric catalogs, photometric
surveys, spectroscopic surveys, time-domain surveys, CMB
experiments, GW detections, cosmological parameter estimation.

## 15. Representative Case Studies

**Case 15.1 — Gaia astrometric solution.** Gaia observes each
star ~70–100 times. The astrometric parameters (~10^9) are
estimated by weighted least squares with full covariance
propagation. The design matrix is sparse; iterative solvers
handle ~10^11 nonzeros. Result: positions good to ~20–100 µas
— the most precise astrometric catalog ever (DIRECTLY
OBSERVED; Lindegren et al. 2021).

**Case 15.2 — Cosmological parameter estimation.** Planck 2018
combined CMB temperature and polarization power spectra with
BAO, supernovae, and weak lensing. Parameters estimated via
MCMC (Cobaya) or nested sampling (PolyChord). Result: ΛCDM
parameters to ~1% precision — the most precise cosmological
constraints (MULTI-OBSERVATION SUPPORTED).

**Case 15.3 — Exoplanet occurrence rates.** The frequency of
exoplanets as function of period and radius is estimated from
transit surveys (Kepler, TESS) with completeness corrections
and false-positive rates. Bayesian hierarchical models account
for detection efficiency — giving occurrence rates with
uncertainties (MULTI-OBSERVATION SUPPORTED; e.g., Petigura
et al. 2013; Bryson et al. 2021).

## 16. Current Research

- Simulation-based inference for complex likelihoods.
- Hierarchical Bayesian models for survey systematics.
- Gaussian processes for time-series analysis.
- Machine learning for emulators and surrogate models.
- Differentiable programming for end-to-end inference.
- Real-time parameter estimation for transient alerts.
- Quantum algorithms for optimization.

## 17. Competing Theories and Frameworks

- Frequentist vs. Bayesian approaches.
- Parametric vs. non-parametric methods.
- MLE vs. Bayesian estimation.
- Different priors.
- Model selection criteria.
- Gradient-based vs. gradient-free optimization.
- Classical vs. machine learning methods.

## 18. Uncertainties and Observational Limitations

- Measurement errors: photon noise, calibration, systematics.
- Model uncertainties: incomplete physics, approximations.
- Selection effects: detection efficiency varies.
- Cosmic variance: finite volume sampling.
- Prior sensitivity: Bayesian results depend on priors.
- Non-convexity: multiple local minima.
- Ill-conditioning: poor numerical behavior.

## 19. Unsolved Problems

- Hubble tension: $H_0$ discrepancy — unresolved.
- $S_8$ tension: amplitude of matter fluctuations.
- Optimal covariance estimation for LSS.
- Machine learning interpretability.
- Real-time anomaly detection.
- Quantum optimization algorithms.

## 20. Interdisciplinary Relationships

Optimization connects to: calculus (AA-04-034), linear algebra
(AA-04-033), statistics (AA-04-042), numerical analysis
(AA-04-043), variational methods (AA-04-044), machine learning
(computer science), and all of physics. In astronomy:
every aspect of data analysis and inference.

## 21. Future Research Directions

- Next-generation surveys (LSST, Euclid, Roman, SKA) require
  advanced optimization methods.
- Simulation-based inference for complex models.
- Machine learning for real-time parameter estimation.
- Quantum computing for optimization.
- Differentiable physics for end-to-end inference.
- Better treatment of systematic uncertainties.

## 22. Comprehensive Synthesis

Optimization and parameter estimation are the practical
mathematics of astronomy — of extracting knowledge from
data. From Gauss's least squares for orbit determination to
modern Bayesian cosmology, these methods have been essential.
The tools developed for astronomy (least squares, MCMC,
nested sampling, machine learning) are now used across all
sciences. Understanding optimization is understanding how
astronomical knowledge is actually obtained.

## 27. Extended Worked Examples

### 27.1 Linear Least Squares: A Complete Derivation

The simplest estimation problem — fitting a straight line
$y = a + bx$ to $N$ data points $(x_i, y_i)$ with known
d uncertainties — illustrates every ingredient of general
least-squares theory. Minimize

$$\chi^2(a,b) = \sum_{i=1}^{N}\frac{(y_i - a - bx_i)^2}{\sigma_i^2}.$$

Setting $\partial\chi^2/\partial a = 0$ and
$\partial\chi^2/\partial b = 0$ gives the normal equations

$$\begin{pmatrix}\sum w_i & \sum w_i x_i\\[2pt]
\sum w_i x_i & \sum w_i x_i^2\end{pmatrix}
\begin{pmatrix}a\\ b\end{pmatrix}
= \begin{pmatrix}\sum w_i y_i\\ \sum w_i x_i y_i\end{pmatrix},
\qquad w_i = 1/\sigma_i^2.$$

The covariance matrix of the estimators is the inverse of the
information matrix $A^{\mathsf T}WA$; its diagonal entries give
$\sigma_a^2$ and $\sigma_b^2$, and the off-diagonal element
gives the correlation
$\rho_{ab} = -\bar{x}_w / \sqrt{\overline{x^2}_w - \bar{x}_w^2}$
where bars denote weighted means. For the special case of
uniform errors and $x_i$ symmetric about $\bar{x}$, the slope and
intercept decouple.

**Worked example.** Suppose a Cepheid's apparent magnitude is
measured at ten phases with $\sigma = 0.05$ mag uniformly, and a
linear approximation is fit (just as a pedagogical device):
$N = 10$, $\sum x_i = 0$ by symmetry, $\sum x_i^2 = 82.5$ (phases
in [−1,1]). Then $b = \sum x_i y_i/\sum x_i^2$, $\sigma_b^2 =
\sigma^2/\sum x_i^2 = 0.0025/82.5 = 3.03\times10^{-5}$, so
$\sigma_b \approx 0.0055$ in mag per phase unit — i.e. the slope
is determined to about 1%. The intercept error is
$\sigma_a = \sigma/\sqrt{N} = 0.0158$ mag. Note that $\chi^2$
for a good fit should be $\approx N-2 = 8$; a much larger value
signals either underestimated errors or a wrong model, and a much
smaller value suggests overestimated errors or correlated data.

### 27.2 The Cramér–Rao Bound in Action: Timing Precision

The Cramér–Rao inequality states that any unbiased estimator
$\hat\theta$ satisfies $\mathrm{Var}(\hat\theta) \ge
[F(\theta)]^{-1}$ where the Fisher information is

$$F(\theta) = -\mathbb{E}\left[\frac{\partial^2\ln\mathcal{L}}
{\partial\theta^2}\right]
= \int \frac{1}{p(x|\theta)}
  \left(\frac{\partial p(x|\theta)}{\partial\theta}\right)^2 dx.$$

For a Gaussian measurement $x \sim \mathcal{N}(\theta,\sigma^2)$,
$F = 1/\sigma^2$, so the bound is attained exactly — Gaussian
errors are the best case. For Poisson counting, $F$ for a rate
$\lambda$ observed over time $T$ is $T/\lambda$, giving the
fundamental photon-noise limit: the fractional uncertainty on a
flux measured from $N$ photons is $1/\sqrt{N}$, regardless of the
instrument. This single inequality explains why a 10-m telescope
cannot beat a photon-counting argument, why stacking $k$ exposures
improves SNR only as $\sqrt{k}$, and why the optimal exposure
time trades photon noise against systematic noise. For pulsar
timing, the Fisher matrix on the timing model parameters
determines the ultimate precision of mass and distance
measurements; the "timing noise" and red noise that limit real
pulsars are model imperfections, not information-theoretic
limits — distinguishing the two is a matter of comparing the
achieved covariance to the Cramér–Rao bound.

### 27.3 Markov Chain Monte Carlo: A Worked Gibbs/Metropolis Example

MCMC samples the posterior $p(\theta|D)\propto\mathcal{L}(\theta)
\pi(\theta)$. The Metropolis–Hastings algorithm proposes
$\theta' \sim q(\theta'|\theta)$ and accepts with probability

$$\alpha = \min\left(1,\ \frac{\mathcal{L}(\theta')\pi(\theta')\,
q(\theta|\theta')}{\mathcal{L}(\theta)\pi(\theta)\,
q(\theta'|\theta)}\right).$$

For a symmetric random-walk proposal ($q$ symmetric), the ratio
simplifies to the posterior ratio. **Worked example.** Suppose
two parameters $(\mu, \sigma)$ with likelihood
$\mathcal{L} \propto \sigma^{-N}\exp(-\sum(x_i-\mu)^2/2\sigma^2)$
and priors $\pi(\mu) = 1$, $\pi(\sigma)\propto 1/\sigma$. Gibbs
sampling alternates: draw $\mu|\sigma,D$ from
$\mathcal{N}(\bar{x},\sigma^2/N)$, then draw $\sigma^2|\mu,D$ from
an inverse-gamma distribution. Each conditional draw is exact, so
the chain mixes rapidly and converges to the joint posterior; the
posterior mean of $\mu$ is $\bar{x}$ and the marginal posterior
of $\sigma$ is the usual chi distribution. Convergence is
checked by running multiple chains (Gelman–Rubin $\hat{R}$
statistic) and inspecting trace plots; autocorrelation means
effective sample size is less than the raw iteration count, and
the standard error of posterior means must be computed from the
effective sample size, not the chain length.

### 27.4 Global Optimization: Differential Evolution for Light-Curve Fitting

Local optimizers (Levenberg–Marquardt, Newton) find only local
minima; eclipse and transit light curves have many local minima
corresponding to alias periods and wrong eclipse geometries.
Differential evolution (DE) is a population-based global method:
maintain a population of $NP$ parameter vectors $\mathbf{x}_i$;
for each target vector, form a mutant
$\mathbf{v} = \mathbf{x}_{r_1} + F(\mathbf{x}_{r_2} -
\mathbf{x}_{r_3})$ with distinct random indices, then trial
$\mathbf{u} = \mathbf{x}_i$ in each coordinate with probability
$CR$ (crossover); replace $\mathbf{x}_i$ by $\mathbf{u}$ if $f(\mathbf{u})
< f(\mathbf{x}_i)$. The difference vectors provide adaptive
direction and scale information, so DE needs no gradient and
handles discontinuous or noisy objectives — ideal for
box-shaped transit posteriors and for scheduling problems.
Standard settings $F \approx 0.8$, $CR \approx 0.9$ work robustly;
convergence is declared when the population's best and worst
objective values agree within tolerance. DE is now standard in
transit-search pipelines and in cosmological parameter estimation
combined with emulators.

## 28. Practical Numerical Considerations

### 28.1 Conditioning and Scaling

The numerical behavior of estimation depends on the conditioning
of the information matrix. If parameters have wildly different
scales (e.g. a period of 365 days vs. an eccentricity of 0.01),
the Hessian is ill-conditioned and iterative solvers converge
slowly. The remedy is to rescale parameters to $O(1)$ before
optimization — use dimensionless or log-scaled parameters — and
to precondition with the diagonal of the Fisher matrix.
Reparameterization also changes the prior: a flat prior on $\log M$
is a log-uniform prior on $M$, which is often more appropriate
for scale parameters in astronomy (masses, distances, sizes
span orders of magnitude). Every publication should state the
prior choices and their physical motivation; "uninformative"
priors are informative in the tails.

### 28.2 Model Comparison: Evidence vs. Information Criteria

Choosing between nested models (e.g. circular vs. eccentric
orbit) is done by comparing evidences or by the likelihood-ratio
test. For non-nested models (e.g. different starspot models),
information criteria provide approximations: the Akaike
Information Criterion $\mathrm{AIC} = 2k - 2\ln\hat{\mathcal{L}}$
and Bayesian Information Criterion
$\mathrm{BIC} = k\ln N - 2\ln\hat{\mathcal{L}}$, where $k$ is the
number of parameters and $N$ the data count. BIC approximates
$-2\ln$ of the Bayes factor for large $N$ and penalizes
complexity more strongly; AIC tends to favor more complex models.
Neither is a substitute for computing the actual evidence when
priors matter — e.g. in cosmology, the Bayesian evidence for
$\Lambda$CDM vs. extensions depends on the prior volume of the
extra parameters, and a factor-of-ten change in prior width
changes the odds by the same factor.

### 28.3 Applications Throughout Astronomy

The machinery above underlies: photometric and spectroscopic
abundance determinations (spectral synthesis with $\chi^2$
minimization); exoplanet parameter estimation (Keplerian orbits
with priors on $e$, $\omega$); light-curve modeling of eclipsing
binaries (Wilson–Devinney-type codes minimizing
$\sum w_i(O-C)_i^2$); astrometric fits for exoplanets and
binaries; cosmological parameter inference (Planck, DESI chains);
galaxy SED fitting (e.g. CIGALE, BAGPIPES); pulsar timing array
analyses (Bayesian searches for the gravitational-wave
background); and machine-learning-based inference (normalizing
flows and neural posterior estimation as amortized parameter
estimators). The recurring pattern is always the same: define
the likelihood from the noise model, choose priors from physical
knowledge, sample or optimize, and validate by posterior
predictive checks and coverage tests.

## 23. Bibliography

Books:

- J. Nocedal & S. J. Wright, *Numerical Optimization*
  (2006, 2nd ed.) — definitive text.
- S. J. Press et al., *Numerical Recipes* (any ed.) —
  practical algorithms.
- R. Fletcher, *Practical Methods of Optimization* (1987).
- P. R. Bevington & D. K. Robinson, *Data Reduction and
  Error Analysis* (any ed.) — error analysis.
- A. Gelman et al., *Bayesian Data Analysis* (any ed.) —
  Bayesian methods.
- S. Gregory, *Bayesian Logical Data Analysis* (2005) —
  astrostatistics.
- T. Hastie, R. Tibshirani & J. Friedman, *The Elements of
  Statistical Learning* (2009) — machine learning.
- C. M. Bishop, *Pattern Recognition and Machine Learning*
  (2006).

Original papers:

- C. F. Gauss, *Theoria Motus Corporum Coelestium* (1809).
- A. M. Legendre, *Nouvelles méthodes pour la détermination
  des orbites* (1805).
- K. Levenberg, "A method for the solution of certain
  non-linear problems in least squares" (1944),
  *Q. Appl. Math.* 2, 164.
- D. W. Marquardt, "An algorithm for least-squares estimation
  of nonlinear parameters" (1963), *J. SIAM* 11, 431.
- J. A. Nelder & R. Mead, "A simplex method for function
  minimization" (1965), *Comput. J.* 7, 308.
- N. Metropolis et al., "Equation of State Calculations by
  Fast Computing Machines" (1953), *J. Chem. Phys.* 21, 1087.
- J. Skilling, "Nested Sampling" (2004), *AIP Conf. Proc.*
  735, 395.
- L. Verde et al., "The Cosmic Rosetta Stone" (2013),
  *Astroparticle Physics* 48, 16.
- Planck Collaboration, *Planck 2018 results VI* (2018),
  *A&A* 641, A6.
- J. Dieleman et al., "Galaxy morphology classification
  with deep convolutional neural networks" (2015),
  *MNRAS* 450, 1441.

Data references:

- Gaia DR3, Planck 2018, SDSS, DES, Pantheon+ supernovae,
  Kepler/TESS exoplanets.

## 24. Glossary

- **Bayesian inference**: posterior = likelihood × prior.
- **Chi-squared**: $\chi^2 = \sum(y_i-f_i)^2/\sigma_i^2$.
- **Gradient descent**: iterative minimization via gradient.
- **Levenberg–Marquardt**: robust nonlinear least squares.
- **Likelihood**: $\mathcal{L}(\theta|D) = p(D|\theta)$.
- **MCMC**: Markov Chain Monte Carlo.
- **MLE**: maximum likelihood estimation.
- **MAP**: maximum a posteriori.
- **Nested sampling**: evidence computation.
- **Regularization**: penalty for ill-posed problems.

## 25. Equation and Symbol Index

- $\hat{\theta} = (A^{\mathsf T}A)^{-1}A^{\mathsf T}y$ —
  linear least squares.
- $\chi^2 = \sum(y_i-f_i)^2/\sigma_i^2$ — chi-squared.
- $x_{k+1} = x_k - \alpha\nabla f$ — gradient descent.
- $x_{k+1} = x_k - H^{-1}\nabla f$ — Newton's method.
- $(J^{\mathsf T}J + \lambda I)\delta = -J^{\mathsf T}r$
  — Levenberg–Marquardt.
- $p(\theta|D) \propto \mathcal{L}(\theta)\pi(\theta)$ — Bayes.
- $p(D|M) = \int p(D|\theta,M)p(\theta|M)d\theta$ — evidence.

## 26. Suggested Further Study

- Nocedal & Wright (optimization), Press et al. (numerical
  recipes), Gelman (Bayesian), Hastie et al. (machine
  learning). Cross-references: AA-04-033 (linear algebra),
  AA-04-034 (calculus), AA-04-041 (Fourier), AA-04-042
  (statistics), AA-04-043 (numerics), AA-04-044 (variational),
  AA-30-* (computational).

