---
domain_id: AA-04-034
title: Differential and Integral Calculus in Astronomy
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: math-dept-agent
keywords: [calculus, differentiation, integration, Newton, Leibniz, flux, area, volume, astronomy applications, stellar structure, luminosity]
evidence_labels: [THEORETICALLY DERIVED, EXPERIMENTALLY ESTABLISHED, MULTI-OBSERVATION SUPPORTED, DIRECTLY OBSERVED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/04_MATHEMATICS/differential_integral_calculus.md
document_type: document
last_reviewed: 2026-11-24
---

# Differential and Integral Calculus in Astronomy

## Abstract

Calculus — the mathematics of change and accumulation — is the
engine of physical astronomy. Kepler's laws, Newton's law of
gravitation, the equations of stellar structure, the virial
theorem, radiative transfer, and the Friedmann equations are all
expressed in derivatives and integrals. This treatise develops
the calculus of one variable with a focus on astronomical
applications: rates of change (orbital velocities, expansion of
the universe), accumulation (luminosity integrals, masses,
energies), and the fundamental theorems that connect them
(Fundamental Theorem of Calculus, integration by parts, Taylor
series, asymptotic expansions). Multivariable calculus is treated
in AA-04-035; differential equations in AA-04-038 and AA-04-039.

## 1. Definition and Scope

Differential calculus studies local rates of change:
derivatives $df/dx$, tangent lines, maxima/minima, linear
approximation. Integral calculus studies accumulation:
$\int_a^b f(x)\,dx$ as area/volume/mass/energy, antiderivatives,
improper integrals. In astronomy: orbital speeds from energy
conservation, luminosity from integrating flux over solid angle,
mass from integrating density, potential from integrating
sources, light curves from integrating emission.

## 2. Historical Origins

Calculus was invented twice, independently:

- **Newton** (1665–1671, published 1687 in *Principia* as
  "method of fluxions"): motivated by celestial mechanics —
  computing areas swept by orbiting bodies, velocities from
  forces, the inverse-square problem.
- **Leibniz** (1675–1684, published 1684/1686): developed the
  notation $dx$, $\int$ (from *summa*), the product and quotient
  rules, and the fundamental theorem of calculus.

The priority dispute (Newton vs. Leibniz) is a famous episode in
mathematical history; the notation we use is Leibniz's. Early
adoption by astronomers was rapid: the *Principia*'s geometric
proofs could be translated into fluxional calculus, and
continental mathematicians (Johann Bernoulli, l'Hôpital, the
Bernoulli family) developed the subject explicitly for orbital
mechanics.

**Key early results**:

- Kepler's second law (equal areas in equal times) = angular
  momentum conservation, expressible as $dA/dt = h/2$ — a
  differential statement provable by calculus.
- Newton's derivation of elliptical orbits from the inverse-square
  law (Proposition 1 of *Principia* Book I) — effectively a
  differential-equation argument.
- The determination of the Earth's shape (oblate spheroid) by
  the Académie des Sciences expedition (1735–1744) — a direct
  experimental test of Newton's prediction $J_2 > 0$, confirming
  the calculus-based theory of rotating self-gravitating bodies.

## 3. Development of Understanding

- **18th century**: Euler, Lagrange, Laplace systematized
  calculus for mechanics; Lagrange's *Mécanique Analytique*
  (1788) recast mechanics variationally.
- **19th century**: Cauchy rigorized limits and continuity;
  Weierstrass, Riemann, Dedekind placed integration on firm
  footing; the theory of special functions (Bessel, Legendre,
  hypergeometric) grew out of physical problems including
  astronomy.
- **20th century**: functional analysis extended calculus to
  infinite-dimensional spaces; distribution theory (Schwartz)
  handled singular sources like point masses; numerical
  analysis (AA-04-043) made calculus operational on computers.

## 4. Fundamental Mathematical Concepts

### 4.1 The derivative

Definition (limit):

$$f'(x) = \lim_{h\to0}\frac{f(x+h)-f(x)}{h}.$$

Rules: $(f+g)' = f'+g'$; $(cf)' = cf'$;
$(fg)' = f'g + fg'$; $(f/g)' = (f'g - fg')/g^2$;
$(f\circ g)' = f'(g(x))g'(x)$; $(f^n)' = nf^{n-1}f'$.

Chain rule is the workhorse of physics: rates compose.

Geometric meaning: slope of tangent line; local linear
approximation $f(x+h)\approx f(x)+hf'(x)$.

### 4.2 Differentiation rules for astronomy

- Derivative of $\sin,\cos,\tan$ — orbital positions.
- Derivative of $r^{-n}$ — gravity and Coulomb forces scale as
  $r^{-2}$, potentials as $r^{-1}$.
- Implicit differentiation — solving $M = E - e\sin E$
  (Kepler's equation) for $dE/dM$.
- Logarithmic differentiation — power laws like $L\propto M^{3.5}$
  (mass–luminosity relation) differentiate cleanly.

### 4.3 The integral

Definition (Riemann sum):

$$\int_a^b f(x)\,dx = \lim_{n\to\infty}\sum_{i=1}^n
f(x_i^*)\,\Delta x.$$

Antiderivatives: if $F' = f$, then $\int f\,dx = F + C$.
Fundamental Theorem of Calculus:

$$\int_a^b f(x)\,dx = F(b) - F(a),\quad F' = f.$$

This theorem is the deepest connection in elementary calculus:
differentiation and integration are inverse operations.

### 4.4 Standard integrals used in astronomy

- $\int x^n dx = x^{n+1}/(n+1)$ ($n\neq-1$).
- $\int dx/x = \ln|x|$ — appears in 1D potential problems.
- $\int dx/(a^2+x^2) = (1/a)\arctan(x/a)$ — gravitational
  potential of a uniform rod; also the Cauchy distribution.
- $\int dx/\sqrt{a^2-x^2} = \arcsin(x/a)$ — geometry of circles.
- $\int_0^{2\pi} d\theta = 2\pi$ — solid angle of full sphere
  is $4\pi$ steradians.
- $\int e^{-x^2}dx = \frac{\sqrt{\pi}}{2}\operatorname{erf}(x)$ —
  Gaussian integrals in statistics and diffraction.
- $\int_0^\infty e^{-x^2}dx = \sqrt{\pi}/2$ — normalization of
  Gaussian.
- Beta and gamma functions: $\Gamma(z) = \int_0^\infty t^{z-1}
  e^{-t}dt$; $B(a,b) = \Gamma(a)\Gamma(b)/\Gamma(a+b)$ — appear
  in stellar structure integrals and statistical mechanics.

### 4.5 Improper integrals

Integrals over infinite domains or with singular integrands.
Convergence criteria: comparison test, limit comparison,
absolute convergence. Astronomical examples:

- Total luminosity of an isothermal sphere diverges logarithmically
  — a real physical issue (isothermal sphere has infinite mass
  in the strict limit; real systems are truncated).
- Gravitational potential of infinite homogeneous universe is
  conditionally convergent — resolved by cosmological boundary
  conditions (Newton's "secular equation" problem, solved by
  Einstein 1917 and modern cosmology).
- $\int_0^\infty$ stellar initial mass function integrals for
  total mass and luminosity — converge only if IMF is steep
  enough at high mass (Salpeter slope $-2.35$ ensures
  convergence — MULTI-OBSERVATION SUPPORTED).

### 4.6 Integration by parts and substitution

$\int u\,dv = uv - \int v\,du$ — used to derive the virial
theorem ($2K + U = 0$ for stationary systems; see below), to
integrate oscillatory functions by parts asymptotically, and in
the derivation of the Euler–Lagrange equation.

$u$-substitution handles composite functions: $\int f(g(x))g'(x)dx
= \int f(u)du$.

### 4.7 Taylor series and asymptotics

Taylor expansion: $f(x+h) = f(x) + hf'(x) + \frac{h^2}{2}f''(x)
+ \dots$ — local polynomial approximation. Convergence depends
on analyticity. Astronomical uses:

- Small-angle approximations ($\sin\theta\approx\theta$,
  $\tan\theta\approx\theta$) — valid for $\theta < 1°$ to ~0.005%
  accuracy.
- Post-Newtonian expansions in $v/c$ and $GM/rc^2$ — the entire
  framework of weak-field gravity tests.
- Asymptotic expansions (divergent but useful series) — e.g.,
  the expansion of $\operatorname{erfc}(x)$ for large $x$,
  Stirling's approximation for factorials.

## 5. Mathematical Mechanisms

### 5.1 Rates and accumulation in physics

Newton's second law $F = ma = m\,dv/dt$ is a differential
equation: force produces change in velocity. Energy conservation
$E = K + U = \text{const}$ integrates the equations of motion.
Power $P = dE/dt = \mathbf{F}\cdot\mathbf{v}$ — instantaneous
energy generation rate; luminosity is its integral over the
source.

### 5.2 Flux and luminosity

Observed flux $F$ (energy per unit area per unit time) from a
source of luminosity $L$ at distance $d$:

$$F = \frac{L}{4\pi d^2} \quad\text{(inverse-square law)},$$

derived by integrating the isotropic emission over a sphere of
radius $d$: total energy crossing sphere per unit time is $L$,
area is $4\pi d^2$, flux = $L/(4\pi d^2)$. This is an integral
calculus result — the solid angle subtended by a sphere is
$4\pi$ steradians.

**Worked example.** Sun's luminosity $L_\odot = 3.828\times10^{26}$
W (IAU 2015 nominal value; MULTI-OBSERVATION SUPPORTED). Flux at
Earth (1 AU = $1.495978707\times10^{11}$ m):

$$F = \frac{3.828\times10^{26}}{4\pi(1.496\times10^{11})^2}
= \frac{3.828\times10^{26}}{2.812\times10^{23}}
\approx 1361\ \mathrm{W\,m^{-2}},$$

the solar constant — consistent with measured $1361\pm1$ W/m²
(DIRECTLY OBSERVED; SORCE/TIM measurements ~1360–1362 W/m²).

### 5.3 Mass and potential integrals

Gravitational potential of a continuous mass distribution:

$$\Phi(\mathbf{r}) = -G\int_V \frac{\rho(\mathbf{r}')}
{|\mathbf{r}-\mathbf{r}'|}\,d^3r',$$

and field $\mathbf{g} = -\nabla\Phi$. For spherical symmetry,
this reduces to a 1D integral:

$$\Phi(r) = -4\pi G\left[\frac{1}{r}\int_0^r \rho(r')r'^2dr'
+ \int_r^\infty \rho(r')r'dr'\right].$$

This is the fundamental equation of stellar and galactic
dynamics (Poisson's equation in spherical form; see AA-04-039).

**Worked example.** Uniform sphere of radius $R$, density $\rho$:
inside, $\Phi(r) = -\frac{2}{3}\pi G\rho(3R^2-r^2)$; outside,
$\Phi(r) = -GM/r$. At surface $r=R$: $\Phi(R) = -GM/R$ where
$M = \frac{4}{3}\pi R^3\rho$. Check: for Earth,
$M=5.972\times10^{24}$ kg, $R=6.371\times10^6$ m,
$\Phi = -6.674\times10^{-11}\times5.972\times10^{24}/
6.371\times10^6 \approx -6.25\times10^7$ J/kg — the surface
gravity potential, consistent with $g = GM/R^2 \approx 9.81$
m/s². $\checkmark$

### 5.4 Luminosity integrals

Stellar luminosity is an integral over the surface:

$$L = \int_S \sigma T_{\rm eff}^4\,dA = 4\pi R^2\sigma T_{\rm eff}^4,$$

for a blackbody star (Stefan–Boltzmann law). More generally,
for non-blackbody atmospheres, $L = 4\pi R^2\int_0^\infty
F_\lambda\,d\lambda$ where $F_\lambda$ is the surface flux.

**Worked example.** Sun: $R_\odot = 6.957\times10^8$ m,
$T_{\rm eff} = 5772$ K, $\sigma = 5.670374419\times10^{-8}$
W m⁻² K⁻⁴ (CODATA 2018). Compute:
$4\pi R^2 = 4\pi(6.957\times10^8)^2 = 6.086\times10^{18}$ m²;
$T^4 = (5772)^4 = 1.109\times10^{15}$ K⁴;
$L = 6.086\times10^{18}\times5.6704\times10^{-8}\times1.109
\times10^{15} = 6.086\times10^{18}\times6.290\times10^7
\approx 3.83\times10^{26}$ W. Matches $L_\odot$. $\checkmark$

### 5.5 Kepler's equation and orbital integrals

Kepler's equation $M = E - e\sin E$ relates mean anomaly $M$
(linear in time) to eccentric anomaly $E$ (angle in auxiliary
circle). Differentiating:

$$\frac{dE}{dM} = \frac{1}{1 - e\cos E},$$

and using $\cos E = (E - M)/e$ implicitly. This derivative
appears in computing orbital velocities and timing. The
solution requires numerical methods (Newton iteration) — see
AA-04-043; a worked example appears in AA-04-038.

### 5.6 The virial theorem via integration by parts

For a gravitationally bound system in equilibrium, the virial
theorem states $2\langle K\rangle + \langle U\rangle = 0$,
i.e., twice the kinetic energy equals minus the potential
energy. Derivation uses $\frac{d}{dt}(\mathbf{r}\cdot\mathbf{p})
= 2K + \mathbf{r}\cdot\mathbf{F}$, integrated over time and
divided by the time interval; for stationary systems the
boundary term vanishes. This is one of the most important
integral-calculus results in astrophysics — it applies to
star clusters, galaxies, and the expanding universe (with
modifications for cosmology).

**Worked example.** For a star cluster with total kinetic
energy $K$ and potential energy $U$, the virial mass is
$M_{\rm vir} = 2K/G\langle 1/r\rangle$-like estimate; in the
simplest form, $M_{\rm vir} \approx 5\sigma_v^2 R/G$ for a
rough estimate (where $\sigma_v$ is line-of-sight velocity
dispersion and $R$ is a characteristic radius). For the
Coma cluster: $\sigma_v \approx 1000$ km/s, $R \approx 3$ Mpc
roughly — gives $M \sim 10^{15} M_\odot$, consistent with
Zwicky's 1933 dark-matter inference (DIRECTLY OBSERVED via
spectroscopy; MULTI-OBSERVATION SUPPORTED).

### 5.7 Cosmological expansion integrals

The Friedmann equation gives the Hubble parameter $H(z)$; the
age of the universe is an integral:

$$t_0 = \int_0^\infty \frac{dz}{(1+z)H(z)}.$$

For a flat $\Lambda$CDM universe with $H(z) = H_0\sqrt{
\Omega_m(1+z)^3+\Omega_\Lambda}$, this integral evaluates
to $t_0 \approx 13.8$ Gyr — consistent with CMB-inferred age
(MULTI-OBSERVATION SUPPORTED; Planck 2018 gives
$t_0 = 13.787\pm0.020$ Gyr).

The luminosity distance is also an integral:

$$d_L = (1+z)\frac{c}{H_0}\int_0^z \frac{dz'}{
\sqrt{\Omega_m(1+z')^3+\Omega_\Lambda}}$$

for flat geometry. This is the basis of supernova cosmology —
the 1998 acceleration discovery (Riess et al., *AJ* 116, 1009;
Perlmutter et al., *ApJ* 517, 565 — DIRECTLY OBSERVED;
Nobel Prize 2011).

## 6. Classification Systems

- **Elementary vs. special functions**: polynomials, exponentials,
  logarithms, trig functions vs. Bessel, Legendre, hypergeometric,
  elliptic integrals — the latter arise from non-trivial potentials
  and geometries (e.g., Legendre functions in spherical harmonics
  and gravitation; Bessel functions in cylindrical symmetry and
  diffraction).
- **Proper vs. improper integrals**: finite intervals vs.
  infinite/singular.
- **Convergent vs. divergent**: the isothermal sphere, infinite
  universe potential, and some IMF integrals test convergence
  analysis.
- **Analytic vs. numerical**: exact closed forms exist for few
  realistic problems; most astronomical integrals are numerical
  (AA-04-043).

## 7. Observational Evidence

- Solar constant measured directly (satellite radiometry:
  VIRGO, TIM, SORCE — DIRECTLY OBSERVED).
- Stellar luminosities from Stefan–Boltzmann + radius +
  temperature (interferometry, eclipsing binaries) —
  MULTI-OBSERVATION SUPPORTED.
- Masses from virial theorem applied to clusters and galaxies
  — MULTI-OBSERVATION SUPPORTED (with systematic uncertainties).
- Cosmic age from integral of Friedmann equation — consistent
  with globular cluster ages, nucleochronology, CMB —
  MULTI-OBSERVATION SUPPORTED.
- Hubble diagram (distance–redshift) constrains the integral
  for $d_L(z)$ — DIRECTLY OBSERVED (supernovae, BAO, CMB).

## 8. Instrumentation and Measurement

- Bolometers/photometers measure flux $F$ → luminosity via
  distance (parallax, standard candles).
- Spectrometers measure flux density $F_\lambda$ → luminosity
  via $\int F_\lambda d\lambda$.
- Interferometers measure visibility amplitudes → source sizes
  via Fourier integrals.
- Calorimeters measure total energy → fluence → luminosity
  for transients (gamma-ray bursts, supernovae).

## 9. Theoretical Models

- Newtonian gravity: potential and field as integrals over
  mass density (Poisson equation).
- Stellar structure: hydrostatic equilibrium $dP/dr = -\rho
  GM(r)/r^2$ — an ODE whose solution is an integral equation.
- Stellar atmospheres: radiative transfer integral.
- Cosmology: Friedmann equations, distance integrals.
- Galactic dynamics: potential from density via Poisson
  equation; action-angle variables via integrals.

## 10. Important Discoveries

- Kepler's laws (1609, 1619): geometric/calculus laws of
  planetary motion — DIRECTLY OBSERVED (from Tycho's data).
- Newton's gravity (1687): inverse-square force → elliptical
  orbits; DIRECTLY OBSERVED + THEORETICALLY DERIVED.
- Oblate Earth shape (1735–1744 expeditions): confirmed
  Newton's rotating-fluid prediction — MULTI-OBSERVATION
  SUPPORTED.
- Stellar parallax distances (1838): geometry + trigonometry.
- Stefan–Boltzmann law (1879/1884): radiation integral.
- Hubble's law (1929): $v = H_0 d$ — distance–velocity
  relation from redshift + distance integrals —
  DIRECTLY OBSERVED.
- Cosmic acceleration (1998): integral of $d_L(z)$ deviates
  from matter-only prediction — DIRECTLY OBSERVED.

## 11. Major Scientific Contributors

Newton, Leibniz, Bernoullis, Euler, Lagrange, Laplace, Legendre,
Cauchy, Riemann, Weierstrass, Boltzmann (radiation), Planck
(blackbody integral), Eddington (stellar structure), Chandrasekhar
(radiative transfer integrals), Peebles (cosmology integrals).

## 12. Important Objects and Systems

Solar system bodies (orbital integrals, ephemerides), stars
(structure equations, luminosity), binary systems (mass functions),
star clusters (virial mass), galaxies (rotation curves, mass
profiles), galaxy clusters (virial masses, X-ray gas), the
extragalactic distance ladder (flux–distance integrals),
cosmology (Hubble parameter integrals).

## 13. Representative Case Studies

**Case 13.1 — The Earth shape problem (1735–1744).** Newton
predicted an oblate spheroid with flattening $f \approx 1/230$
from rotating-fluid theory (calculus). The French expeditions to
Lima (Peru) and Lapland measured meridian arcs; results confirmed
oblate shape, contradicting Cartesian vortex theory — a landmark
calculus-meets-experiment result (MULTI-OBSERVATION SUPPORTED;
modern value $f \approx 1/298.257$ from satellite geodesy —
DIRECTLY OBSERVED).

**Case 13.2 — Supernova cosmology.** Type Ia supernovae are
standardizable candles. The distance modulus $\mu = m - M =
5\log_{10}(d_L/\mathrm{pc}) + 25$ relates apparent magnitude $m$
to luminosity distance. The integral for $d_L(z)$ in $\Lambda$CDM
predicts a specific $m(z)$ relation; observations showed high-$z$
supernovae are fainter than expected → accelerating expansion.
The integral calculus is the mathematical backbone; the 1998
papers (Riess et al.; Perlmutter et al.) — DIRECTLY OBSERVED.

**Case 13.3 — Stellar structure equations.** The four basic
equations of stellar structure (mass continuity, hydrostatic
equilibrium, energy transport, energy generation) are a system
of ODEs. Their solution requires numerical integration — the
integral of mass $M(r) = \int_0^r 4\pi r'^2\rho dr'$ and the
luminosity integral $L(r) = \int_0^r 4\pi r'^2\rho\epsilon dr'$
are the fundamental accumulations.

## 14. Current Research

- High-precision cosmological parameter estimation requires
  evaluating oscillatory integrals (CMB anisotropies, BAO) at
  high accuracy — numerical integration is a bottleneck.
- Radiative transfer in expanding media: integrals over
  retarded time and frequency.
- Stellar population synthesis: integrals over IMF × isochrones.
- N-body dynamics: potential as integral over particles
  (tree codes approximate the integral).

## 15. Competing Theories and Frameworks

- Newtonian vs. post-Newtonian gravity (expansion in $v/c$).
- Standard candles vs. geometric distance indicators (parallax,
  masers, gravitational lens time delays).
- $\Lambda$CDM vs. modified gravity (different $H(z)$ integrals).
- Exact vs. asymptotic methods for special functions.

## 16. Uncertainties and Observational Limitations

- Flux calibration systematics limit distance precision.
- Virial mass estimates have ~20–30% scatter (non-equilibrium,
  substructure, projection effects).
- IMF uncertainties propagate into mass-to-light ratios.
- Distance ladder systematics (Cepheid metallicity, SN Ia
  standardization) dominate Hubble tension discussions.

## 17. Unsolved Problems

- Rigorous convergence analysis for conditionally convergent
  gravitational potentials in infinite systems.
- Turbulent transport: integrals of correlation functions —
  no closed form.
- Quantum field theory in curved spacetime: divergences require
  renormalization (integral subtraction).
- The "secular equation" of Newton for infinite universe —
  resolved phenomenologically, rigorously open in GR.

## 18. Interdisciplinary Relationships

Calculus is universal; its astronomical applications connect to:
thermodynamics (Stefan–Boltzmann, Planck integrals), statistical
mechanics (partition function integrals), fluid dynamics
(Euler equations), electromagnetism (Maxwell's equations),
and general relativity (Einstein equations are PDEs involving
the metric tensor's derivatives — see AA-04-039, AA-04-037).

## 19. Future Research Directions

- Automated theorem proving for integral evaluations in
  physics.
- Quantum algorithms for high-dimensional integrals
  (cosmological likelihoods, N-body potentials).
- Machine-learned surrogate models for expensive integrals
  (e.g., emulators for $H(z)$ constraints).
- Asymptotic methods for extreme regimes (near-black-hole
  orbits, early universe).

## 20. Comprehensive Synthesis

Differential and integral calculus transformed astronomy from
geometric description to dynamical explanation. Every physical
quantity of interest — mass, energy, luminosity, potential,
flux, distance — is an integral; every rate — velocity,
expansion, cooling, accretion — is a derivative. The two are
inverses, and their interplay (FTC) is the deep unity of the
subject. From Newton's fluxions to Planck's cosmological
integrals, calculus has been the indispensable tool.

## 25. Depth-Expansion Addendum: Extended Worked Examples

### 25.1 The fundamental theorem of calculus in stellar structure

The stellar structure equations are ODEs, but their integral
forms are often more transparent. Hydrostatic equilibrium
$\frac{1}{\rho}\frac{dP}{dr} = -\frac{GM(r)}{r^2}$ can be
integrated from the center to radius $r$:

$$P(r) = P_c - \int_0^r \frac{GM(r')\rho(r')}{r'^2}dr',$$

where $P_c$ is the central pressure determined by the surface
boundary condition $P(R) = 0$. Similarly, the mass continuity
equation gives $M(r) = \int_0^r 4\pi r'^2\rho(r')dr'$. These
integral forms make the boundary-value structure explicit:
choose a central density $\rho_c$, integrate outward, and
determine the stellar radius $R$ and mass $M$ where $P$ reaches
zero — the Lane–Emden approach for polytropes. For an $n = 3$
polytrope (appropriate for massive stars and relativistic
degenerate cores), the Lane–Emden equation
$\frac{1}{\xi^2}\frac{d}{d\xi}\left(\xi^2\frac{d\theta}{d\xi}
\right) = -\theta^n$ has the analytical solution
$\theta = (1 + \xi^2/3)^{-1/2}$ — one of the few exact stellar
models, giving $M \propto \rho_c^{1/2}R^3$ and the mass–radius
relation for $n = 3$ polytropes.

### 25.2 Integration by parts in energy estimates

The virial theorem can be derived by integration by parts.
Consider the gravitational potential energy
$U = -\frac{G}{2}\int\int\frac{\rho(\mathbf r)\rho(\mathbf r')}
{|\mathbf r - \mathbf r'|}dVdV'$. For a spherical star, using
the shell theorem, this reduces to
$U = -4\pi G\int_0^R \frac{M(r)\rho(r)}{r}r^2dr$. Integration
by parts with $dM = 4\pi r^2\rho dr$ gives
$U = -\int_0^M \frac{GM}{r}dM = -\int_0^R \frac{GM(r)}{r}
\frac{dM}{dr}dr$ — the standard form used in stellar structure.
The factor of 1/2 in the double integral avoids double-counting
pairs of mass elements. Integration by parts also appears in
the derivation of the pulsar spin-down luminosity: the magnetic
dipole radiation power $L = \frac{2}{3c^3}|\ddot{\mathbf m}|^2$
involves integrating the Poynting flux over a sphere at infinity,
$\int \mathbf S\cdot d\mathbf S = \int (c/4\pi)\mathbf E\times
\mathbf B\cdot d\mathbf S$, where the surface integral of the
cross product requires careful handling of the angular dependences
of the dipole fields.

### 25.3 Series expansions of special functions in astronomy

Many astronomical calculations use Taylor or asymptotic series.
The binomial expansion $(1+x)^n = 1 + nx + n(n-1)x^2/2 + \cdots$
applies for $|x| < 1$; for planetary perturbation theory, the
expansion of $(r'/r)^l$ in Legendre polynomials
$1/|\mathbf r - \mathbf r'| = \sum_l (r'^l/r^{l+1})P_l(\cos\gamma)$
is the multipole expansion fundamental to celestial mechanics.
For $r' < r$ the series converges; for points inside the source
($r < r'$) the expansion is in $r^l/r'^{l+1}$ instead — the two
regions require different expansions, which is why interior and
exterior potentials are treated separately in stellar and
planetary physics.

Asymptotic series (divergent but useful) appear in the theory
of special functions: the incomplete gamma function
$\Gamma(a,x) \sim x^{a-1}e^{-x}\sum_k (-1)^k(a-1)^{\underline k}
x^{-k}$ for large $x$ underlies the asymptotic behavior of
radiative transfer solutions and the exponentially small terms
in WKB approximations. The exponential integral $E_1(x) =
\int_x^\infty e^{-t}/t\,dt$ governs the temperature structure
of optically thin atmospheres and appears in the theory of
Compton scattering and in the analysis of interstellar
extinction curves.

### 25.4 Improper integrals in cosmology

Cosmological distances involve improper integrals over redshift.
The luminosity distance
$d_L = (1+z)\frac{c}{H_0}\int_0^z \frac{dz'}{E(z')}$ with
$E(z) = \sqrt{\Omega_m(1+z)^3 + \Omega_\Lambda}$ is an improper
integral in the sense that the integrand has no closed-form
antiderivative for general $\Omega$'s. For a matter-only universe
($\Omega_\Lambda = 0$), $E(z) = \sqrt{1+z}$ and the integral is
analytic: $\int_0^z dz'/\sqrt{1+z'} = 2(\sqrt{1+z}-1)$, giving
$d_L = (2c/H_0)(1+z)(1-1/\sqrt{1+z})$ — the Mattig formula for
$\Omega = 1$. For $\Omega < 1$ the Mattig formula involves
hyperbolic functions; for $\Omega > 1$ trigonometric functions.
These closed forms, now largely superseded by numerical
integration for $\Lambda$CDM, illustrate how the convergence
properties of the integral determine the geometry: open
universes ($\Omega < 1$) have infinite comoving volume, closed
universes ($\Omega > 1$) finite volume with a maximum redshift,
and flat universes ($\Omega = 1$) the borderline case.

### 25.5 Line integrals and circulation in electromagnetic astronomy

The line integral $\oint \mathbf E\cdot d\mathbf l = -\partial
\Phi_B/\partial t$ (Faraday's law) relates the circulation of the
electric field around a loop to the rate of change of magnetic
flux through it. In pulsar magnetospheres, the electric field
along magnetic field lines is shorted out by the highly
conducting plasma ($\mathbf E\cdot\mathbf B = 0$), but the
electric field perpendicular to $f B$ drives currents that
shape the magnetosphere. The potential drop along open field
lines from the polar cap to the light cylinder accelerates
particles to energies $\gamma \sim 10^7$ — the basis of pulsar
high-energy emission models. The line integral of $\mathbf E$
along a field line gives the voltage $V = \int \mathbf E\cdot
d\mathbf l$; for a rotating magnetic dipole the potential is
$\Phi = (\boldsymbol\Omega\times\mathbf r)\cdot\mathbf B$ in the
corotating frame, and its gradient along field lines determines
the particle acceleration — the "gap" voltage that powers pulsar
gamma-ray emission.

### 25.6 Integration techniques for oscillatory integrals

Astronomical signals are oscillatory, and their Fourier transforms
involve highly oscillatory integrals. The method of stationary
phase evaluates $\int f(x)e^{i\phi(x)}dx$ by noting that the
integral is dominated by points where $\phi'(x) = 0$ (stationary
points), with contribution $\sim f(x_0)e^{i\phi(x_0)}
\sqrt{2\pi/|\phi''(x_0)|}e^{i\pi\,\mathrm{sgn}(\phi''(x_0))/4}$.
This is the mathematical basis of the geometric-optics limit of
wave propagation — the approximation that rays follow geodesics
when wavelength is small compared with curvature scale. In
interferometry, the visibility function $V(u) = \int I(r)J_0
(2\pi ur)rdr$ is an oscillatory integral whose asymptotic
behavior for large $u$ probes the sharp features of the source
brightness distribution; the method of steepest descent converts
it to a sum over stationary points corresponding to the source's
edges and peaks. The same technique underlies the WKB approximation
in quantum mechanics and the ray approximation in general
relativity — all are applications of stationary-phase analysis
to oscillatory integrals.
## 21. Bibliography

Books:

- I. Newton, *Philosophiæ Naturalis Principia Mathematica*
  (1687) — fluxional calculus in geometrical form.
- G. W. Leibniz, *Nova Methodus pro Maximis et Minimis*
  (1684) — first published calculus.
- J. Stewart, *Calculus: Early Transcendentals* (any recent ed.) —
  standard text.
- W. Rudin, *Principles of Mathematical Analysis* (1976) —
  rigorous treatment.
- S. Chandrasekhar, *An Introduction to the Study of Stellar
  Structure* (1939) — stellar structure equations.
- S. Weinberg, *Gravitation and Cosmology* (1972) — cosmological
  integrals.
- D. Maoz, *Astrophysics in a Nutshell* (2016) — applied examples.
- B. Ryden, *Introduction to Cosmology* (2017) — distance
  integrals.

Original papers:

- A. G. Riess et al., "Observational Evidence from Supernovae
  for an Accelerating Universe" (1998), *AJ* 116, 1009.
- S. Perlmutter et al., "Measurements of Ω and Λ from 42 High
  Redshift Supernovae" (1999), *ApJ* 517, 565.
- E. Hubble, "A Relation between Distance and Radial Velocity
  among Extra-Galactic Nebulae" (1929), *PNAS* 15, 168.
- A. Einstein, "Kosmologische Betrachtungen zur allgemeinen
  Relativitätstheorie" (1917), *Sitzungsberichte der
  Preußischen Akademie* — cosmological constant.
- Planck Collaboration, *Planck 2018 results VI* (2018),
  *A&A* 641, A6 — cosmological parameters.

Data references:

- SORCE/TIM solar irradiance; Planck Legacy Archive; Pantheon+
  supernova compilation (Brout et al. 2022, *ApJ* 938, 110).

## 22. Glossary

- **Antiderivative**: function whose derivative is the integrand.
- **Improper integral**: integral over infinite interval or with
  singular integrand.
- **Riemann sum**: finite approximation to an integral.
- **Stefan–Boltzmann law**: $L = 4\pi R^2\sigma T^4$.
- **Taylor series**: local polynomial expansion.
- **Virial theorem**: $2K + U = 0$ for bound systems.

## 23. Equation and Symbol Index

- $f'(x) = \lim_{h\to0}[f(x+h)-f(x)]/h$ — derivative.
- $\int_a^b f = F(b)-F(a)$ — FTC.
- $F = L/(4\pi d^2)$ — inverse-square flux.
- $\Phi(r) = -4\pi G[\frac{1}{r}\int_0^r\rho r'^2dr' +
  \int_r^\infty \rho r'dr']$ — spherical potential.
- $L = 4\pi R^2\sigma T_{\rm eff}^4$ — Stefan–Boltzmann.
- $d_L = (1+z)\frac{c}{H_0}\int_0^z dz'/E(z')$ — luminosity
  distance.
- $t_0 = \int_0^\infty dz/[(1+z)H(z)]$ — cosmic age.
- $2K + U = 0$ — virial theorem.

## 24. Suggested Further Study

- Stewart/Rudin (calculus), Chandrasekhar (stellar structure),
  Weinberg/Ryden (cosmology). Cross-references: AA-04-035
  (multivariable), AA-04-038/039 (ODEs/PDEs), AA-04-043
  (numerics), AA-04-044 (variational), AA-13-* (stellar),
  AA-20-* (cosmology).

