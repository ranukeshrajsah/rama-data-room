---
domain_id: AA-04-047
title: Stochastic Processes in Astronomy
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: math-dept-agent
keywords: [stochastic processes, random processes, Markov chains, Brownian motion, Poisson process, noise, variability, time series, stochastic modeling]
evidence_labels: [THEORETICALLY DERIVED, EXPERIMENTALLY ESTABLISHED, MULTI-OBSERVATION SUPPORTED, DIRECTLY OBSERVED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/04_MATHEMATICS/stochastic_processes.md
document_type: document
last_reviewed: 2026-11-24
---

# Stochastic Processes in Astronomy

## Abstract

Stochastic processes — random processes evolving in time —
are essential for modeling astronomical phenomena that are
inherently random or appear random: photon counting noise,
stochastic variability in accreting systems, cosmic structure
formation, turbulence in the interstellar medium, and the
statistical properties of galaxy distributions. This treatise
develops stochastic process theory — probability distributions,
Markov chains, Poisson processes, Brownian motion, Gaussian
processes, and power spectral densities — with continuous
astronomical applications: photon noise, variability studies,
turbulence, cosmological density fluctuations, and time-series
analysis.

## 1. Definition and Scope

A **stochastic process** is a collection of random variables
indexed by time (or space): $\\{X(t): t \in T\\}$.

Key types:

- **Stationary**: statistics independent of time.
- **Gaussian**: all finite-dimensional distributions Gaussian.
- **Markov**: future depends only on present, not past.
- **Poisson**: counting process with independent increments.
- **Brownian motion**: continuous Gaussian process with
  independent increments.
- **Lévy process**: generalization with jumps.
- **Gaussian process**: any process with Gaussian finite-
  dimensional distributions — characterized by mean and
  covariance functions.

Astronomical applications: photon noise (Poisson), stellar
variability (stochastic), AGN variability (red noise), cosmic
microwave background (Gaussian random field), large-scale
structure (Gaussian initial conditions → non-Gaussian later),
turbulence (stochastic fluid dynamics), pulsar timing noise,
and gravitational wave detector noise.

## 2. Historical Origins

Probability theory began with gambling (Pascal, Fermat 1654);
Brownian motion was observed by Robert Brown (1827) in pollen
grains; Einstein's 1905 paper on Brownian motion provided
evidence for atomic theory; Wiener developed mathematical
theory of Brownian motion (1923); Kolmogorov axiomatized
probability (1933); Markov developed Markov chains (1906);
Doob developed modern stochastic process theory (1950s).

Astronomy's role: photon counting noise is Poisson; stellar
variability requires stochastic models; the CMB is a Gaussian
random field on the sphere; large-scale structure statistics
require stochastic modeling; and GW detector noise is
carefully characterized stochastic process.

## 3. Development of Understanding

- **Markov**: Markov chains (1906).
- **Kolmogorov**: axiomatic probability (1933), stochastic
  processes.
- **Wiener**: Brownian motion, stochastic integration (1923–
  1940s).
- **Doob**: martingales, modern stochastic process theory.
- **Itô**: stochastic calculus (1940s) — Itô integral, Itô
  lemma.
- **Karhunen/Loève**: KL expansion (1940s).
- **Whittle**: spectral analysis of time series (1950s).
- **Box/Jenkins**: ARIMA models (1970s).
- **Modern**: Gaussian processes, Bayesian time series,
  stochastic volatility models.

## 4. Fundamental Mathematical Concepts

### 4.1 Probability distributions and random variables

A stochastic process $X(t)$ is characterized by finite-
dimensional distributions $P(X(t_1) \in A_1, \dots, X(t_n) \in
A_n)$ for all $n$ and all time tuples. These must satisfy
consistency conditions (Kolmogorov extension theorem).

### 4.2 Stationarity and ergodicity

**Stationarity**: statistics independent of time — $P(X(t_1),
\dots,X(t_n)) = P(X(t_1+\tau),\dots,X(t_n+\tau))$.

**Ergodicity**: time average = ensemble average —
$\\lim_{T\to\infty}\\frac{1}{T}\\int_0^T X(t)dt =
\\langle X\\rangle$ with probability 1. Essential for
estimating statistics from single time series.

### 4.3 Autocorrelation and power spectral density

Autocorrelation function: $C(\tau) = \langle X(t)X(t+\tau)
\\rangle - \\langle X\\rangle^2$.

Power spectral density (PSD): $S(\omega) = \\int_{-\\infty}^{\\infty}
C(\tau)e^{-i\omega\tau}d\tau$ — Fourier transform of
correlation. Wiener–Khinchin theorem: $S(\omega) =
\\langle|\\hat{X}(\\omega)|^2\\rangle$.

For red noise (power law $S(\\omega) \\propto \\omega^{-\\alpha}$),
$\alpha $ controls variability timescales.

### 4.4 Markov chains and processes

**Markov property**: $P(X_{n+1}|X_n, X_{n-1}, \\dots) =
P(X_{n+1}|X_n)$ — future depends only on present.

**Transition matrix**: $P_{ij} = P(X_{n+1} = j|X_n = i)$.
Stationary distribution $\\pi$ satisfies $\\pi P = \\pi$.

**Continuous-time Markov chains**: generator matrix $Q$,
$\\dot{p} = Q^{\\mathsf T}p$.

### 4.5 Poisson process

Counting process with independent increments: number of events
in interval $[t, t+dt)$ is Poisson with mean $\\lambda dt$.
Inter-arrival times exponential with mean $1/\\lambda$.

**Compound Poisson**: sum of jumps at Poisson times —
models photon arrivals, cosmic ray hits, flares.

### 4.6 Brownian motion

$B(t)$: continuous Gaussian process with $B(0) = 0$,
independent increments $B(t) - B(s) \\sim N(0, t-s)$.

Properties: continuous but nowhere differentiable;
quadratic variation $[B,B](t) = t$; self-similar.

**Wiener process**: standard Brownian motion.

### 4.7 Gaussian processes

A Gaussian process $GP(t)$ is fully characterized by mean
function $m(t)$ and covariance function $k(t,t')$. Any finite
set of values has joint Gaussian distribution.

**Kernel functions**: squared exponential $k(t,t') =
\\sigma^2 e^{-(t-t')^2/(2\\ell^2)}$; Matérn; periodic;
quasi-periodic.

Applications: stellar variability modeling, AGN light curves,
gravitational wave detector noise, exoplanet transit timing.

### 4.8 Stochastic differential equations (SDEs)

$\\frac{dX}{dt} = a(X,t) + b(X,t)\\xi(t)$ where $\\xi$ is white
noise. Itô calculus provides rigorous framework. Applications:
stellar variability, accretion disk fluctuations, cosmic
structure formation.

## 5. Mathematical Mechanisms

### 5.1 Central limit theorem for processes

Sum of many independent random variables → Gaussian process
(asymptotically). Explains why many astronomical processes
appear Gaussian.

### 5.2 Poisson statistics

Rare independent events → Poisson distribution. Photon
counting, cosmic ray hits, flares, supernova rates.

### 5.3 Brownian scaling

$B(at) \\sim \\sqrt{a}B(t)$ — self-similarity. Explains
$1/f$ noise in many systems.

### 5.4 Spectral representation

Stationary Gaussian processes can be represented as integral
over frequency: $X(t) = \\int e^{i\\omega t}dZ(\\omega)$ where
$Z$ is complex Gaussian random measure with $\\langle|dZ|^2\\rangle
= S(\\omega)d\\omega$.

### 5.5 Ornstein–Uhlenbeck process

$dX = -\\theta X dt + \\sigma dW$ — mean-reverting Gaussian
process. Applications: AGN variability, mean-reverting
stochastic processes in finance and physics.

## 6. Governing Equations and Worked Examples

### 6.1 Photon noise (Poisson statistics)

Photon arrivals follow Poisson process with rate $\\lambda$.
For $N$ photons in time $T$: $\\langle N \\rangle = \\lambda T$,
$\\sigma_N = \\sqrt{\\lambda T}$.

**Worked example**: For a star with flux giving $10^6$ photons
in 1 hour, photon noise is $\\sqrt{10^6} = 1000$ — 0.1%
uncertainty. For faint source with $10^4$ photons, noise is
100 — 1% uncertainty. For very faint ($10^2$ photons), noise
is 10 — 10% uncertainty. Poisson statistics dominate faint-
source photometry (DIRECTLY OBSERVED; fundamental limit).

### 6.2 Gaussian process regression

For time series $y(t)$ with noise, Gaussian process regression
gives posterior predictive distribution:

$$p(f_*|y) = N(K_*^{\\mathsf T}(K + \\sigma_n^2 I)^{-1}y,\\
K_{**} - K_*^{\\mathsf T}(K + \\sigma_n^2 I)^{-1}K_*),$$

where $K$ is covariance matrix of training points, $K_*$
cross-covariance, $K_{**}$ test covariance. Used for
interpolation, detrending, and uncertainty quantification.

**Worked example**: Modeling AGN light curve with GP —
quasi-periodic kernel captures periodic + stochastic
components. Used for period detection and variability
characterization (e.g., Graham et al. 2017, *MNRAS*).

### 6.3 Power spectral density estimation

For stationary process, PSD $S(\\omega)$ estimated via
periodogram (raw FFT squared) or more sophisticated methods
(Welch, multitaper, autoregressive). Red noise ($S \\propto
\\omega^{-\\alpha}$) common in astrophysical variability.

**Worked example**: AGN variability shows $S \\propto
\\omega^{-2}$ (random walk) or $\\omega^{-1}$ (flicker noise)
at low frequencies — indicating stochastic accretion
processes (MULTI-OBSERVATION SUPPORTED; e.g., Markowitz et
al. 2003, *ApJ*).

### 6.4 Cosmic microwave background as Gaussian random field

CMB temperature anisotropies $\\Delta T/T(\\theta,\\phi)$ are
modeled as Gaussian random field on sphere. Spherical
harmonic coefficients $a_{lm}$ are independent Gaussian
random variables with variance $C_l$ (angular power spectrum).

**Worked example**: For scale-invariant spectrum
($C_l \\propto l^{-1}$... actually $C_l \\propto l(l+1)
C_l = \\text{const}$ for Harrison–Zel'dovich), the variance
per logarithmic interval is constant — observed approximately
at low $l$ before acoustic peaks (MULTI-OBSERVATION
SUPPORTED; Planck 2018).

### 6.5 Large-scale structure statistics

Matter density field $\\delta(\\mathbf{x})$ evolves from
Gaussian initial conditions (inflation) to non-Gaussian
later. Statistics: power spectrum $P(k)$, bispectrum $B(k_1,
k_2,k_3)$, correlation function $\\xi(r)$. Gaussian initial
conditions → perturbation theory works early; non-Gaussian
later requires N-body simulations.

**Worked example**: Baryon acoustic oscillation peak in
$P(k)$ at $k \\approx 0.07$ h/Mpc — sound horizon at
recombination imprinted on galaxy distribution (MULTI-
OBSERVATION SUPPORTED; SDSS, 2dFGRS, BOSS, eBOSS).

### 6.6 Stochastic differential equation for accretion

Accretion disk fluctuations modeled as SDE:

$$\\frac{d\\ln L}{dt} = -\\frac{\\ln L - \\ln L_0}{\\tau}
dt + \\sigma dW,$$

where $L$ is luminosity, $\\tau$ relaxation time, $\\sigma$
noise amplitude, $dW$ Wiener increment. Produces red-noise
variability — matching observed AGN/X-ray binary light
curves (MULTI-OBSERVATION SUPPORTED; e.g., Lyubarskii 1997,
*MNRAS*; Arevalo & Uttley 2006).

## 7. Physical Mechanisms

- **Independence**: Poisson process assumes independent
  events.
- **Gaussianity**: many processes become Gaussian by CLT.
- **Stationarity**: statistical properties constant —
  enables PSD analysis.
- **Markov property**: memoryless — simplifies modeling.
- **Ergodicity**: time average = ensemble average —
  enables estimation from single realization.
- **Self-similarity**: scale-invariant processes (flicker
  noise, $1/f$ noise).

## 8. Classification Systems

- **Discrete vs. continuous time**: sampled vs. continuous.
- **Discrete vs. continuous state space**: countable vs.
  continuum states.
- **Stationary vs. non-stationary**: statistics constant
  or not.
- **Gaussian vs. non-Gaussian**: distribution type.
- **Markov vs. non-Markov**: memory property.
- **Poisson vs. other counting processes**: event statistics.
- **Brownian vs. Lévy**: continuous vs. jump processes.
- **Ergodic vs. non-ergodic**: time average property.

## 9. Observational Evidence

- **Photon noise**: Poisson statistics confirmed — DIRECTLY
  OBSERVED.
- **Stellar variability**: stochastic light curves —
  DIRECTLY OBSERVED.
- **AGN variability**: red noise PSD — MULTI-OBSERVATION
  SUPPORTED.
- **X-ray binary variability**: QPOs, red noise — DIRECTLY
  OBSERVED.
- **CMB anisotropies**: Gaussian random field — MULTI-
  OBSERVATION SUPPORTED.
- **Galaxy clustering**: power spectrum, correlation
  function — DIRECTLY OBSERVED.
- **Pulsar timing noise**: stochastic timing residuals —
  DIRECTLY OBSERVED.
- **GW detector noise**: characterized stochastic process —
  DIRECTLY OBSERVED.

## 10. Instrumentation and Measurement

- **Photometers**: measure photon counts → Poisson noise.
- **Spectrometers**: measure flux → noise properties.
- **Timing**: measure arrival times → stochastic residuals.
- **Interferometers**: measure visibilities → noise.
- **GW detectors**: measure strain → detector noise.
- **CMB telescopes**: measure sky maps → Gaussian field.

## 11. Theoretical Models

- **Photon noise**: Poisson process.
- **Stellar variability**: stochastic models (granulation,
  oscillations, flares).
- **AGN variability**: damped random walk, CAR(1) process.
- **Accretion disk**: turbulence, magnetic instabilities.
- **Cosmology**: Gaussian random field → structure formation.
- **Turbulence**: stochastic fluid dynamics.
- **Pulsar timing**: timing noise, glitches.

## 12. Important Discoveries

- Poisson distribution (1837): counting statistics —
  THEORETICALLY DERIVED.
- Brownian motion (1827 observation, 1905 Einstein theory):
  random motion — DIRECTLY OBSERVED.
- Photon noise (quantum theory, 1900+): Poisson statistics —
  EXPERIMENTALLY ESTABLISHED.
- AGN variability (1960s+): stochastic light curves —
  DIRECTLY OBSERVED.
- CMB anisotropies (1992 COBE): Gaussian random field —
  DIRECTLY OBSERVED.
- Galaxy clustering (1980s+): power spectrum — DIRECTLY
  OBSERVED.
- Pulsar timing noise (1970s+): stochastic residuals —
  DIRECTLY OBSERVED.
- GW detector noise (2015+): characterized noise — DIRECTLY
  OBSERVED.

## 13. Major Scientific Contributors

Markov, Kolmogorov, Wiener, Doob, Itô, Karhunen, Loève,
Whittle, Box, Jenkins, Scargle (astronomical time series),
Uttley (AGN variability), Vaughan (stochastic variability),
and the astrostatistics community.

## 14. Important Objects and Systems

Stars (variability, oscillations), galaxies (clustering),
AGN (variability), X-ray binaries (QPOs, variability),
pulsars (timing noise, glitches), CMB (anisotropies),
galaxy clusters (intracluster medium), ISM (turbulence),
GW detectors (noise), exoplanets (transit timing variations).

## 15. Representative Case Studies

**Case 15.1 — AGN variability.** Active galactic nuclei show
stochastic variability on timescales from minutes to years.
The power spectral density is typically red noise ($S \\propto
\\omega^{-\\alpha}$, $\\alpha \\approx 1$–2) with possible
quasi-periodic oscillations. Models: damped random walk
(CAR(1)), stochastic accretion disk fluctuations. The
variability timescale correlates with black hole mass and
luminosity — used for black hole mass estimation (MULTI-
OBSERVATION SUPPORTED; e.g., Kelly et al. 2009, *ApJ*).

**Case 15.2 — Stellar oscillations.** Solar-like stars show
stochastic oscillations excited by convection — granulation
noise drives p-modes. The oscillation spectrum is analyzed
via Fourier transform of light curves — peak frequencies
constrain stellar mass, radius, age (asteroseismology;
DIRECTLY OBSERVED via Kepler, TESS, PLATO).

**Case 15.3 — Galaxy clustering statistics.** The spatial
distribution of galaxies is described by correlation function
$\\xi(r)$ or power spectrum $P(k)$. Initial conditions are
Gaussian (from inflation); gravitational evolution makes
them non-Gaussian. Statistics: two-point, three-point
(bispectrum), higher-order. Used to constrain cosmological
parameters (MULTI-OBSERVATION SUPPORTED; SDSS, 2dFGRS, BOSS,
eBOSS, DESI).

## 16. Current Research

- Gaussian process regression for astronomical time series.
- Stochastic models for accretion disk variability.
- Non-Gaussian statistics for large-scale structure.
- Machine learning for stochastic process classification.
- Bayesian time series analysis.
- Quantum stochastic processes (relevant to quantum optics
  in astronomy).
- Real-time anomaly detection for transients.

## 17. Competing Theories and Frameworks

- Gaussian vs. non-Gaussian models.
- Stationary vs. non-stationary processes.
- Markov vs. non-Markov models.
- Parametric vs. non-parametric methods.
- Frequentist vs. Bayesian time series analysis.
- Deterministic vs. stochastic models.

## 18. Uncertainties and Observational Limitations

- Finite observation time → limited frequency resolution.
- Noise: photon noise, instrumental noise, systematic noise.
- Non-stationarity: signals evolve during observation.
- Aliasing: insufficient sampling.
- Red noise: can mask periodic signals.
- Selection effects: sensitivity varies.
- Model uncertainties: stochastic models are approximate.

## 19. Unsolved Problems

- Origin of AGN variability (physical mechanism).
- Turbulence: stochastic fluid dynamics not fully understood.
- Star formation: stochastic processes in molecular clouds.
- Galaxy formation: role of stochasticity.
- Quantum stochastic processes in astronomical contexts.
- Optimal detection of weak periodic signals in red noise.

## 20. Interdisciplinary Relationships

Stochastic processes connect to: probability theory (AA-04-042),
signal processing (AA-04-041), statistical mechanics,
fluid dynamics (turbulence), financial mathematics
(stochastic volatility), and all fields dealing with
uncertainty and randomness. In astronomy: variability,
clustering, noise, and statistical inference.

## 21. Future Research Directions

- Machine learning for stochastic process classification.
- Real-time anomaly detection for transients.
- Bayesian time series analysis for large surveys.
- Non-Gaussian statistics for large-scale structure.
- Quantum stochastic processes for quantum optics.
- Better stochastic models for accretion and variability.

## 22. Extended Derivations, Worked Examples, and Astronomical Applications

### 22.1 The Ornstein–Uhlenbeck Process: Derivation and Use for Quasar Light Curves

The Ornstein–Uhlenbeck (OU) process is the simplest continuous-time mean-reverting random process and serves as the workhorse model for quasar and AGN optical variability. It is defined by the stochastic differential equation

    dX(t) = -θ [X(t) − μ] dt + σ dW(t),

where θ > 0 is the relaxation (mean-reversion) rate in s⁻¹, μ is the long-term mean flux level, σ is the noise strength in flux·s^(-1/2), and W(t) is standard Wiener (Brownian) motion. The equation is interpreted in the Itô sense; its solution is

    X(t) = μ + [X(0) − μ] e^(-θt) + σ ∫₀ᵗ e^(-θ(t−s)) dW(s).

The stochastic integral is a Gaussian random variable with mean zero and variance σ²(1 − e^(-2θt))/(2θ), so X(t) is Gaussian with stationary mean μ and stationary variance

    Var[X] = σ²/(2θ),

reached on the relaxation timescale τ = 1/θ. The autocovariance function follows by multiplying out the Itô integral and using the Itô isometry ⟨dW(s)dW(s′)⟩ = δ(s−s′)ds ds′:

    C(Δt) = ⟨[X(t+Δt)−μ][X(t)−μ]⟩ = (σ²/2θ) e^(−θ|Δt|) = Var[X] e^(−|Δt|/τ).

Thus the OU process has an exponential autocovariance — the "damped random walk" light-curve model used to fit optical monitoring of quasars. THEORETICALLY DERIVED; widely used as a phenomenological model, MULTI-OBSERVATION SUPPORTED for AGN continuum variability.

**Worked example.** Consider a quasar monitored at 1-day cadence with stationary rms σ_X = 0.15 mag-equivalent flux units and autocorrelation time τ = 100 days. Then θ = 1/(100 d) = 1.157×10⁻⁷ s⁻¹ and Var[X] = σ_X² = 0.0225, so σ² = 2θ Var[X] = 2 × 1.157×10⁻⁷ × 0.0225 = 5.2×10⁻⁹ flux²·s⁻¹. The one-step (Δt = 1 day) autocorrelation is e^(−1/100) ≈ 0.99005, i.e., consecutive daily fluxes retain 99% correlation; the 10-day correlation is e^(−0.1) ≈ 0.905. The process decorrelates essentially fully after ~5τ = 500 days. For a structure-function analysis, SF²(Δt) = 2 Var[X](1 − e^(−Δt/τ)) ≈ 2 Var[X] Δt/τ for Δt ≪ τ — linear in Δt at short lags, saturating at 2 Var[X] = 0.045 at long lags, matching the observed turnover of AGN structure functions near ~1–10 yr timescales.

**Astronomical applications.** (i) DRW/OU fitting of quasar light curves from surveys such as SDSS Stripe 82, Pan-STARRS, and the Vera C. Rubin Observatory LSST: the two-parameter (amplitude, timescale) model is the standard baseline for AGN variability studies, though real AGN show multi-timescale behavior requiring CARMA(p,q) or state-space models. (ii) The same formalism models X-ray variability of accreting black holes, though there the power spectrum is closer to broken power law than Lorentzian. (iii) Stellar photometric variability (starspots rotating in and out of view) is approximately periodic rather than OU, illustrating where the model fails — a useful diagnostic itself.

### 22.2 The Poisson Process and Photon Counting: Derivation of Shot Noise

Astronomical detectors fundamentally count photons. Let N(t) be the number of detected photons in time t from a constant source of true rate λ (photons s⁻¹). The counting process is Poisson:

    P[N(t) = n] = (λt)ⁿ e^(−λt) / n!,    ⟨N⟩ = λt,    Var[N] = λt.

This follows from the axioms of independent, rare, memoryless events: divide t into M equal sub-intervals of length Δt = t/M, assume probability of a photon in each sub-interval is p = λΔt ≪ 1, and take M → ∞, p → 0 with Mp → λt fixed. The binomial distribution B(M,p) then converges to the Poisson distribution above. THEORETICALLY DERIVED.

In the continuum limit the photon arrival process is the derivative of a compound Poisson process; equivalently, define the shot-noise current I(t) = Σᵢ e(t − tᵢ) where tᵢ are arrival times. For a detector impulse response e(t), the mean current is λ⟨energy per photon⟩ and the power spectral density of the shot noise is white:

    S_I(f) = 2 λ |E(f)|²,

where E(f) is the Fourier transform of the single-photon response — the classical Campbell/shot-noise theorem. For an ideal integrating detector E(f) ≈ constant at low f, giving frequency-independent (white) noise, which is why photon noise is called "Poisson noise." MULTI-OBSERVATION SUPPORTED: CCD photometry of bright stars shows variance ∝ flux (plus read noise), the direct signature.

**Worked example.** A V = 10 star observed with a 1-m telescope delivers ~10⁴ detected photons s⁻¹ in V band (throughput ~0.5, effective area ~0.6 m²). In an exposure t = 100 s, ⟨N⟩ = 10⁶ photons, fractional rms = 1/√N = 10⁻³, i.e., σ ≈ 0.0011 mag since Δm ≈ 1.086 (ΔN/N). A V = 15 star gives N = 10³, σ ≈ 0.034 mag. This √N scaling sets the fundamental limit of ground-based photometry and is why differential photometry against nearby reference stars is essential: systematic errors (atmospheric scintillation, ~few mmag on 1-m class telescopes at good sites) dominate once photon noise drops below ~1 mmag.

**Time-dependent rates.** Real sources are not steady: flares, eclipses, pulsations modulate λ(t). The inhomogeneous Poisson process uses λ(t) ≥ 0 arbitrary; the expected count is Λ = ∫ λ(t)dt and Var[N] = Λ still holds, but the waiting-time distribution becomes p(τ) = λ(t+τ) exp(−∫_t^{t+τ} λ du), no longer exponential. Bayesian blocks and change-point detection exploit exactly this: the posterior odds for a rate change at time t* involve the ratio of Poisson likelihoods exp(−ΔΛ)(ΔΛ)^k/k! for segment counts k. This machinery is used in high-energy astronomy (Fermi GBM burst searches, NICER timing) to detect faint variable sources.

### 22.3 Markov Chains and the Master Equation in Statistical Mechanics of Stars

A discrete-state Markov chain satisfies the Chapman–Kolmogorov equation

    P_{ij}(s+t) = Σ_k P_{ik}(s) P_{kj}(t),

meaning the future depends on the present only. For a continuous-time chain with transition rates W_{ij} (i→j per unit time), the master equation for occupation probabilities p_i(t) is

    dp_i/dt = Σ_j [W_{ji} p_j(t) − W_{ij} p_i(t)].

The stationary distribution π satisfies detailed balance W_{ij} π_i = W_{ji} π_j when the chain is reversible, yielding the Boltzmann-like form π_i ∝ exp(−E_i/kT) for energy-level populations. This is the mathematical bridge between stochastic processes and statistical mechanics.

**Astronomical application: line formation and level populations.** Consider a two-level atom with ground state 1 and excited state 2. Collisions and spontaneous emission drive transitions: upward rate C₁₂ (collisions ∝ electron density n_e), downward rates A₂₁ (Einstein A) plus C₂₁. The statistical equilibrium equation is precisely a stationary master equation:

    n₁ C₁₂ = n₂ (A₂₁ + C₂₁),

and the solution n₂/n₁ = C₁₂/(A₂₁ + C₂₁) is the standard two-level-atom result underlying all of stellar spectroscopy. MULTI-OBSERVATION SUPPORTED via measured line ratios in stellar atmospheres. Extending to multi-level atoms gives the full set of coupled linear equations solved by codes like MULTI or RH.

**Worked example.** For the Ca II H&K resonance lines (λ = 396.8, 393.4 nm) in a solar-type atmosphere, A₂₁ ≈ 1.4×10⁸ s⁻¹. At chromospheric densities n_e ~ 10¹⁰ cm⁻³, collisional de-excitation C₂₁ ~ n_e q₂₁ ~ 10⁴–10⁵ s⁻¹ ≪ A₂₁, so the line forms far from LTE and its source function is dominated by scattering — the reason H&K cores show emission peaks from the temperature minimum region. This one calculation explains qualitatively why these lines are chromospheric diagnostics.

### 22.4 Monte Carlo Methods: Transport and Error Propagation

When analytic distributions are unavailable, Monte Carlo simulation samples the underlying stochastic process directly: draw N realizations of the random inputs, propagate each through the deterministic model, and estimate the output distribution empirically. The standard error of a Monte Carlo estimate of a mean decreases as N^(−1/2) regardless of dimension — the reason Monte Carlo beats grid methods in high dimensions.

**Astronomical applications.** (i) Radiative transfer: photon packet Monte Carlo (e.g., MCFOST, RADMC-3D) launches luminosity packets through a dusty envelope, scattering/absorbing/emitting stochastically; images and SEDs emerge as accumulated packet statistics. (ii) Error propagation through nonlinear pipelines: bootstrap resampling of light curves to estimate confidence intervals on fitted parameters. (iii) Cosmological inference: approximate Bayesian computation and forward modeling of survey selection effects. (iv) Nuclear reaction networks in stellar interiors: Monte Carlo sampling of reaction-rate uncertainties (e.g., for the ¹²C(α,γ)¹⁶O rate) propagates to s-process yields.

**Worked example.** Suppose a fitted orbital period P has a Gaussian posterior with σ_P = 0.01 d, and a derived quantity Q = P² depends on P only. Linear error propagation gives σ_Q = |dQ/dP| σ_P = 2P σ_P = 0.02 P (in the small-error limit). If instead the uncertainty is propagated by Monte Carlo with N = 10⁶ draws, the empirical standard deviation converges to the same value with Monte Carlo error σ_Q/√(2N) ~ 10⁻³ relative — confirming that for smooth functions Monte Carlo and analytic propagation agree, while Monte Carlo additionally captures asymmetry and non-Gaussian tails that linear propagation misses.

### 22.5 Fractional Brownian Motion and Long-Memory Noise

Generalizing Brownian motion, fractional Brownian motion B_H(t) has Hurst exponent H ∈ (0,1) controlling memory: increments are positively correlated for H > 1/2 (persistent), negatively for H < 1/2 (anti-persistent). Its covariance is

    ⟨B_H(t) B_H(s)⟩ = (1/2)[|t|^(2H) + |s|^(2H) − |t−s|^(2H)].

The power spectrum scales as S(f) ∝ f^(−(2H+1)), so H = 0.5 recovers white noise times f (i.e., Brownian motion). In astronomy, fBm and related models describe red noise in AGN light curves, pulsar timing noise, and the statistics of cosmic ray arrival times. A power-law PSD S(f) ∝ f^(−β) corresponds to H = (β−1)/2 for 1 < β < 3; quasar optical PSDs typically have β ≈ 2–3, i.e., H ≈ 0.5–1, indicating long-memory behavior not captured by the OU process — a key motivation for CARMA and state-space modeling in time-domain astronomy.

### 22.6 Summary of Stochastic Toolkit for Astronomical Time Series

The practical hierarchy is: (1) test for Gaussianity and stationarity; (2) estimate the PSD/structure function to classify noise color; (3) fit parametric models — OU/DRW for exponential covariance, CARMA(p,q) for rational PSDs, fBm for power-law PSDs; (4) use Bayesian blocks or likelihood-ratio change-point tests for nonstationary rates; (5) propagate uncertainties by bootstrap or forward Monte Carlo. Each step has a well-defined stochastic-process foundation, and the evidence labels throughout this treatise remind the reader which claims are exact mathematical results versus phenomenological fits supported by observation.

## 23. Comprehensive Synthesis

Stochastic processes provide the mathematical framework for
modeling randomness in time — of photon noise, stellar
variability, AGN fluctuations, cosmic structure, and
turbulence. Astronomy is a science of noisy data: every
measurement has uncertainty, every signal has stochastic
components. Understanding stochastic processes is
understanding the statistical nature of astronomical
phenomena.

## 24. Bibliography

Books:

- J. L. Doob, *Stochastic Processes* (1953) — classic.
- S. Karlin & H. M. Taylor, *A First Course in Stochastic
  Processes* (1975) — comprehensive.
- D. R. Cox & H. D. Miller, *The Theory of Stochastic
  Processes* (1965).
- G. E. Box, G. M. Jenkins & G. C. Reinsel, *Time Series
  Analysis: Forecasting and Control* (any ed.).
- J. D. Scargle, "Studies in Astronomical Time Series
  Analysis" — series of papers.

Original papers:

- A. A. Markov, "Extension of the limit theorems of
  probability theory to a sum of variables connected in a
  chain" (1906), *Izv. Fiz.-Mat. Obshch.* 14, 339.
- N. Wiener, "Differential-space" (1923), *J. Math. Phys.*
  2, 131.
- K. Itô, "Stochastic integral" (1944), *Proc. Imp. Acad.
  Tokyo* 20, 519.
- P. Whittle, "On the fitting of time-series models"
  (1953), *Skand. Aktuarietidskr.* 36, 115.
- J. Scargle, "Studies in astronomical time series analysis.
  I. Autocorrelation and power spectrum estimation" (1981),
  *ApJS* 45, 1.
- P. Uttley, I. M. McHardy & S. Vaughan, "Non-linear X-ray
  variability in X-ray binaries and AGN" (2005), *MNRAS*
  359, 345.
- Planck Collaboration, *Planck 2018 results* (2018), *A&A*.
- DESI Collaboration, early data release (2024), *AJ*.

Data references:

- Kepler/TESS light curves, SDSS galaxy catalogs, Planck CMB,
  LIGO/Virgo noise curves.

## 25. Glossary

- **Autocorrelation**: $C(\\tau) = \\langle X(t)X(t+\\tau)\\rangle
  - \\langle X\\rangle^2$.
- **Brownian motion**: continuous Gaussian random walk.
- **Ergodic**: time average = ensemble average.
- **Gaussian process**: process with Gaussian finite-dimensional
  distributions.
- **Markov chain**: memoryless stochastic process.
- **Poisson process**: counting process with independent
  increments.
- **Power spectral density**: $S(\\omega) = \\mathcal{F}[C(\\tau)]$.
- **Stationary**: statistics independent of time.
- **Stochastic process**: random process in time/space.
- **Wiener process**: standard Brownian motion.

## 26. Equation and Symbol Index

- $\\{X(t): t \\in T\\}$ — stochastic process.
- $P(k) = \\lambda^k e^{-\\lambda}/k!$ — Poisson distribution.
- $C(\\tau) = \\langle X(t)X(t+\\tau)\\rangle - \\langle
  X\\rangle^2$ — autocorrelation.
- $S(\\omega) = \\int C(\\tau)e^{-i\\omega\\tau}d\\tau$ — PSD.
- $dX = -\\theta X dt + \\sigma dW$ — OU process.
- $\\langle N \\rangle = \\lambda T$, $\\sigma_N = \\sqrt{\\lambda
  T}$ — Poisson noise.
- $p(f_*|y) = N(\\dots)$ — GP regression.
- $\\Delta T/T = \\sum a_{lm}Y_l^m$ — CMB expansion.

## 27. Suggested Further Study

- Doob (stochastic processes), Karlin & Taylor (comprehensive),
  Box & Jenkins (time series), Scargle (astronomical time
  series). Cross-references: AA-04-041 (Fourier), AA-04-042
  (statistics), AA-04-046 (chaos), AA-04-047 (this treatise),
  AA-25-* (transients), AA-30-* (computational).
