---
domain_id: AA-04-044
title: Variational Methods in Astronomy
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: math-dept-agent
keywords: [variational methods, calculus of variations, Lagrangian, Hamiltonian, action principle, least action, geodesics, optimization, orbits]
evidence_labels: [THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, DIRECTLY OBSERVED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/04_MATHEMATICS/variational_methods.md
document_type: document
last_reviewed: 2026-11-24
---

# Variational Methods in Astronomy

## Abstract

The calculus of variations — finding functions that extremize
integrals — is one of the deepest mathematical frameworks in
physics. It provides the principle of least action, the
geodesic equations of general relativity, the Euler–Lagrange
equations of classical mechanics, and the variational
formulations of field theories. In astronomy it underlies:
orbital mechanics (Lagrange/Hamilton formulations), light
propagation (Fermat's principle → geodesics), stellar
structure (energy minimization), gravitational lensing
(least-time paths), and cosmology (action for gravity +
matter). This treatise develops variational methods with
continuous astronomical applications.

## 1. Definition and Scope

The calculus of variations seeks functions $y(x)$ that
extremize functionals

$$J[y] = \int_a^b L(x, y, y')\,dx,$$

where $L$ is the Lagrangian. The Euler–Lagrange equation:

$$\frac{\partial L}{\partial y} - \frac{d}{dx}\left(
\frac{\partial L}{\partial y'}\right) = 0.$$

Generalizations: multiple dependent variables, higher
derivatives, constraints, isoperimetric problems, optimal
control.

Astronomical applications: classical mechanics (Lagrange,
Hamilton), general relativity (geodesic action, Einstein
field equations from Hilbert action), optics (Fermat's
principle), stellar structure (energy minimization),
gravitational lensing (least-time paths), cosmology
(action principles), and numerical methods (finite element,
spectral methods).

## 2. Historical Origins

The calculus of variations began with the brachistochrone
problem (Johann Bernoulli, 1696): find the curve along which
a particle slides fastest under gravity. Solved by Bernoulli
(brachistochrone = cycloid), Euler (1744 *Methodus inveniendi* —
first systematic treatment), and Lagrange (1760/1788 —
Euler–Lagrange equation). Newton also contributed ( Principia
has variational arguments).

Maupertuis proposed the principle of least action (1744/1746)
— "Nature is thrifty in all her actions." Hamilton developed
the Hamiltonian formalism (1833–1834). Hilbert used variational
principles for general relativity (1915). The modern theory
was developed by Courant, Hilbert (*Methods of Mathematical
Physics*, 1924/1953), Gelfand & Fomin (1963), and many others.

Astronomy's role: orbital mechanics was reformulated
variationally by Lagrange and Hamilton; the principle of
least action underlies all of physics; Fermat's principle
(1657) for light propagation is variational; and Einstein's
equations derive from the Einstein–Hilbert action.

## 3. Development of Understanding

- **Bernoulli**: brachistochrone problem (1696).
- **Euler**: *Methodus inveniendi* (1744) — calculus of
  variations.
- **Lagrange**: Euler–Lagrange equation (1760).
- **Hamilton**: Hamilton's principle, canonical equations
  (1833).
- **Jacobi**: Hamilton–Jacobi theory.
- **Hilbert**: variational principles for GR (1915).
- **Courant/Hilbert**: rigorous foundations.
- **Gelfand/Fomin**: modern treatment.
- **20th century**: optimal control (Pontryagin), calculus of
  variations in infinite dimensions, Γ-convergence, direct
  methods.

## 4. Fundamental Mathematical Concepts

### 4.1 Functionals and variations

A functional $J[y]$ maps functions to numbers. The variation
$\delta y$ is an infinitesimal change in $y$. The first
variation:

$$\delta J = \int_a^b \left(\frac{\partial L}{\partial y}
\delta y + \frac{\partial L}{\partial y'}\delta y'\right)dx.$$

Integrating the second term by parts:

$$\delta J = \int_a^b \left[\frac{\partial L}{\partial y}
- \frac{d}{dx}\left(\frac{\partial L}{\partial y'}\right)\right]
\delta y\,dx + \left[\frac{\partial L}{\partial y'}\delta y
\right]_a^b.$$

For $\delta J = 0$ for all $\delta y$ (with fixed endpoints),
the Euler–Lagrange equation follows.

### 4.2 Euler–Lagrange equation

$$\frac{\partial L}{\partial y} - \frac{d}{dx}\left(
\frac{\partial L}{\partial y'}\right) = 0.$$

This is a second-order ODE for $y(x)$. For multiple dependent
variables $y_i(x)$, one equation per variable.

**Second variation**: determines whether extremum is minimum,
maximum, or saddle. Legendre condition: $\partial^2 L/\partial
(y')^2 \ge 0$ for minimum.

### 4.3 Hamilton's principle

For mechanical systems, the action is

$$S = \int_{t_1}^{t_2} L(q,\dot{q},t)\,dt,$$

where $L = T - V$ (kinetic minus potential energy). Hamilton's
principle: the actual path extremizes $S$. The Euler–Lagrange
equations give Newton's equations.

**Worked example**: For a particle in potential $V(x)$,
$L = \frac{1}{2}m\dot{x}^2 - V(x)$. Euler–Lagrange:
$m\ddot{x} = -dV/dx = F$ — Newton's second law. $\checkmark$

### 4.4 Hamiltonian formalism

Define canonical momenta $p_i = \partial L/\partial\dot{q}_i$.
Hamiltonian $H = \sum p_i\dot{q}_i - L$. Hamilton's equations:

$$\dot{q}_i = \frac{\partial H}{\partial p_i},\quad
\dot{p}_i = -\frac{\partial H}{\partial q_i}.$$

These are first-order ODEs in $2n$ variables — phase space
formulation. Poisson brackets: $\{f,g\} = \sum(\partial f/
\partial q_i \partial g/\partial p_i - \partial f/\partial
p_i \partial g/\partial q_i)$.

### 4.5 Constraints

For systems with constraints $g_i(q,t) = 0$, use Lagrange
multipliers:

$$\frac{d}{dt}\frac{\partial L}{\partial\dot{q}_i} -
\frac{\partial L}{\partial q_i} = \sum_j \lambda_j
\frac{\partial g_j}{\partial q_i}.$$

Applications: rigid body dynamics, constrained orbital
motion, gauge theories.

### 4.6 Isoperimetric problems

Extremize $J[y]$ subject to constraint $\int G(x,y,y')dx = C$.
Solution via augmented Lagrangian $L' = L + \lambda G$.

Applications: maximum entropy (Jaynes), minimum energy
principles, optimal control.

### 4.7 Geodesics as variational principle

The geodesic equation follows from extremizing proper time
(or length):

$$S = \int ds = \int \sqrt{g_{\mu\nu}\dot{x}^\mu\dot{x}^\nu}
d\lambda.$$

For timelike geodesics, extremize proper time $\tau =
\int\sqrt{-g_{\mu\nu}dx^\mu dx^\nu}/c$. The Euler–Lagrange
equations give the geodesic equation.

**Worked example**: For flat space, geodesics are straight
lines. For Schwarzschild, orbits precess — matching
observations (Mercury's perihelion; MULTI-OBSERVATION
SUPPORTED).

### 4.8 Fermat's principle

Light follows path of least time: $t = \int n(\mathbf{r})
ds/v$ where $n$ is refractive index. The Euler–Lagrange
equation gives Snell's law. In GR, light follows null
geodesics — gravitational lensing is a consequence.

## 5. Mathematical Mechanisms

### 5.1 Symmetry and conservation laws

Noether's theorem: each continuous symmetry of the action
corresponds to a conserved quantity. Time-translation →
energy, space-translation → momentum, rotation → angular
momentum.

### 5.2 Duality between Lagrangian and Hamiltonian

Legendre transform connects $L(q,\dot{q})$ and $H(q,p)$ —
two equivalent formulations.

### 5.3 Hamilton–Jacobi theory

The Hamilton–Jacobi equation $\partial S/\partial t +
H(q,\partial S/\partial q) = 0$ transforms mechanics to a
PDE — solution gives complete integral of motion.

### 5.4 Direct methods

Instead of solving Euler–Lagrange, directly minimize the
functional over a finite-dimensional space (e.g., finite
element methods, Rayleigh–Ritz method).

## 6. Governing Equations and Worked Examples

### 6.1 Lagrange equations for orbital mechanics

For two-body problem, Lagrangian in polar coordinates:

$$L = \frac{1}{2}m(\dot{r}^2 + r^2\dot{\theta}^2) +
\frac{GMm}{r}.$$

Euler–Lagrange for $\theta$: $\frac{d}{dt}(mr^2\dot{\theta})
= 0$ → angular momentum conservation.

For $r$: $m\ddot{r} - mr\dot{\theta}^2 = -GMm/r^2$ — radial
equation with centrifugal term.

**Worked example**: For circular orbit, $\dot{\theta} =
\sqrt{GM/r^3}$, period $T = 2\pi\sqrt{r^3/GM}$ — Kepler's
third law. $\checkmark$

### 6.2 Hamilton's principle for light propagation

Fermat's principle: light minimizes travel time
$t = \int n\,ds/c$. In GR, replace with proper distance
along null geodesic. For gravitational lensing, the lens
equation follows from Fermat's principle — images form at
stationary points of the arrival time surface.

**Worked example**: For point mass lens, arrival time:

$$t(\boldsymbol{\theta}) = \frac{D_L D_S}{2cD_{LS}}(\boldsymbol{\theta}
- \boldsymbol{\beta})^2 - \frac{4GM}{c^3}\ln\theta,$$

where $\boldsymbol{\beta}$ source position, $\boldsymbol{\theta}$
image position. Stationary points give lens equation —
multiple images, Einstein ring, time delays (MULTI-OBSERVATION
SUPPORTED).

### 6.3 Einstein–Hilbert action

The action for GR:

$$S = \frac{c^3}{16\pi G}\int R\sqrt{-g}\,d^4x +
S_{\rm matter},$$

where $R$ is scalar curvature, $g$ metric determinant. Varying
$g_{\mu\nu}$ gives Einstein field equations — gravity is
spacetime curvature.

### 6.4 Stellar structure as variational problem

For a star in hydrostatic equilibrium, the structure can be
derived from minimizing total energy (gravitational +
thermal + nuclear). The virial theorem follows from scaling
arguments — a variational result.

### 6.5 Maximum entropy principle

For isolated systems, equilibrium maximizes entropy $S$.
Jaynes showed this is equivalent to maximizing
$S = -\sum p_i\ln p_i$ subject to constraints — gives
Boltzmann distribution. Applications: stellar atmospheres,
galaxy dynamics, cosmology.

## 7. Physical Mechanisms

- **Least action**: nature extremizes action — fundamental
  principle.
- **Symmetry → conservation**: Noether's theorem.
- **Duality**: Lagrangian ↔ Hamiltonian.
- **Geometric interpretation**: mechanics as geometry on
  configuration/phase space.
- **Extremum principles**: equilibrium = extremum of energy/
  entropy/action.

## 8. Classification Systems

- **Holonomic vs. non-holonomic**: integrable vs. non-
  integrable constraints.
- **Conservative vs. dissipative**: Lagrangian exists vs.
  not.
- **Autonomous vs. non-autonomous**: time-dependent Lagrangian
  or not.
- **Regular vs. singular**: Legendre transform invertible or
  not (singular Lagrangians → constrained systems).
- **First-order vs. higher-order**: Lagrangian depends on
  $\dot{q}$ vs. higher derivatives.

## 9. Observational Evidence

- **Orbital mechanics**: Lagrange/Hamilton equations match
  observations — MULTI-OBSERVATION SUPPORTED.
- **Light bending**: Fermat's principle + GR predicts
  deflection — confirmed 1919 — MULTI-OBSERVATION SUPPORTED.
- **Gravitational lensing**: least-time paths produce
  observed image configurations — MULTI-OBSERVATION SUPPORTED.
- **Stellar structure**: energy minimization gives correct
  models — MULTI-OBSERVATION SUPPORTED.
- **Cosmology**: action principles give correct dynamics —
  MULTI-OBSERVATION SUPPORTED.
- **GW waveforms**: extremize action for binary inspiral —
  DIRECTLY OBSERVED.

## 10. Instrumentation and Measurement

Variational methods are used in:

- **Orbit determination**: least-squares fitting (variational
  in parameters).
- **Image reconstruction**: maximum entropy, minimum norm.
- **Spectral fitting**: chi-squared minimization.
- **Parameter estimation**: Bayesian evidence maximization.
- **Optimal control**: spacecraft trajectory optimization.

## 11. Theoretical Models

- **Classical mechanics**: Lagrange, Hamilton formulations.
- **General relativity**: Einstein–Hilbert action.
- **Quantum mechanics**: path integral formulation (Feynman).
- **Field theory**: action principles for all fundamental
  interactions.
- **Statistical mechanics**: maximum entropy principle.
- **Optimal control**: minimum-time, minimum-fuel trajectories.

## 12. Important Discoveries

- Brachistochrone problem (1696): cycloid solution —
  THEORETICALLY DERIVED.
- Euler–Lagrange equation (1760): calculus of variations —
  THEORETICALLY DERIVED.
- Hamilton's principle (1833): least action — THEORETICALLY
  DERIVED.
- Noether's theorem (1918): symmetry → conservation —
  THEORETICALLY DERIVED.
- Einstein field equations (1915): from action — THEORETICALLY
  DERIVED.
- Feynman path integral (1948): quantum mechanics variational
  — THEORETICALLY DERIVED.
- Gravitational lensing (1936 prediction, 1979 first
  detection): Fermat's principle — DIRECTLY OBSERVED.
- GW150914 (2015): action extremization for waveforms —
  DIRECTLY OBSERVED.

## 13. Major Scientific Contributors

Bernoulli, Euler, Lagrange, Hamilton, Jacobi, Noether, Hilbert,
Einstein, Feynman, Pontryagin, Gelfand, Fomin, Courant, and
the mathematical physics community.

## 14. Important Objects and Systems

Planetary orbits, binary stars, exoplanet systems, spacecraft
trajectories, light propagation (lensing), stellar structure,
galaxy dynamics, cosmological models, quantum systems.

## 15. Representative Case Studies

**Case 15.1 — Orbital mechanics via Lagrange.** The Lagrange
equations for the two-body problem give conservation of
energy and angular momentum, reducing the problem to
quadratures. The solution is Kepler's elliptical orbit —
matching observations (MULTI-OBSERVATION SUPPORTED).

**Case 15.2 — Gravitational lensing via Fermat.** Light follows
paths of stationary arrival time. For a point mass lens, the
arrival time surface has multiple stationary points —
producing multiple images, Einstein rings, and time delays.
Observed in thousands of lensed quasars and galaxies —
validating the variational principle (MULTI-OBSERVATION
SUPPORTED; e.g., HST Frontier Fields, DES, LSST).

**Case 15.3 — Cosmological action.** The Einstein–Hilbert
action plus matter action gives the Friedmann equations for
cosmology. The variational principle determines the evolution
of the scale factor — matching CMB, BAO, supernova
observations (MULTI-OBSERVATION SUPPORTED; Planck 2018).

## 16. Current Research

- Path integral methods in quantum gravity.
- Variational methods for numerical relativity.
- Optimal control for spacecraft trajectories.
- Machine learning for variational problems.
- Γ-convergence for multiscale problems.
- Stochastic variational principles.

## 17. Competing Theories and Frameworks

- Lagrangian vs. Hamiltonian formulations.
- Least action vs. other principles (e.g., maximum entropy).
- Classical vs. quantum variational principles.
- Deterministic vs. stochastic action.
- Local vs. non-local action principles.

## 18. Uncertainties and Observational Limitations

- Action principles assume known Lagrangian — often
  approximate.
- Constraints may be non-holonomic (not integrable).
- Singular Lagrangians require special treatment.
- Numerical methods for variational problems can be
  challenging.
- Boundary conditions may be unknown.

## 19. Unsolved Problems

- Quantum gravity: no complete action principle.
- Turbulence: no variational formulation.
- Star formation: multi-scale, multi-physics.
- Dark matter/energy: unknown action.
- Optimal control for complex systems.

## 20. Interdisciplinary Relationships

Variational methods connect to: calculus of variations,
optimization (AA-04-045), differential equations (AA-04-038),
PDEs (AA-04-039), differential geometry (AA-04-036),
statistical mechanics (maximum entropy), quantum mechanics
(path integrals), and optimal control. In astronomy: orbital
mechanics, light propagation, field theories, and
cosmology.

## 21. Future Research Directions

- Variational methods for numerical relativity.
- Machine learning for variational problems.
- Stochastic variational principles for turbulent systems.
- Quantum algorithms for variational problems.
- Applications to exoplanet detection and characterization.
- Optimal control for interstellar missions.

## 22. Comprehensive Synthesis

Variational methods provide the deepest formulation of
physical law — nature extremizes action, entropy, or energy.
From Lagrange's mechanics to Einstein's gravity to Feynman's
quantum mechanics, variational principles unify physics.
In astronomy they underlie orbital mechanics, light
propagation, stellar structure, and cosmology. Understanding
variational methods is understanding why the universe works
the way it does.

## 27. Extended Derivations: Worked Examples

### 27.1 The Two-Body Orbit from the Lagrangian

The treatise already states that the Kepler problem follows from
the least-action principle; here we carry out the derivation in
detail because it is the template for nearly every orbit
calculation in celestial mechanics.

Take two point masses $m_1$, $m_2$ with positions $\mathbf{r}_1$,
$\mathbf{r}_2$ in an inertial frame. The Lagrangian is

$$L = \frac{1}{2}m_1\dot{\mathbf{r}}_1^2 + \frac{1}{2}m_2\dot{\mathbf{r}}_2^2
    + \frac{Gm_1m_2}{|\mathbf{r}_1-\mathbf{r}_2|}.$$

Introduce the center-of-mass coordinate $\mathbf{R} =
(m_1\mathbf{r}_1+m_2\mathbf{r}_2)/M$ and the relative coordinate
$\mathbf{r} = \mathbf{r}_1-\mathbf{r}_2$, with reduced mass
$\mu = m_1m_2/M$. Since $L$ depends only on $\dot{\mathbf{R}}$
through the combination $\frac{1}{2}M\dot{\mathbf{R}}^2$ and on
$\mathbf{r}$ alone through the relative term, the motion separates:
$\mathbf{R}(t)$ moves uniformly and the nontrivial dynamics is

$$L_r = \frac{1}{2}\mu\dot{\mathbf{r}}^2 + \frac{Gm_1m_2}{r},
\qquad r = |\mathbf{r}|.$$

Because $L_r$ is independent of the angular coordinate $\theta$,
the conjugate momentum $p_\theta = \mu r^2\dot{\theta} = \ell$
(specific angular momentum per unit reduced mass) is conserved —
this is Noether's theorem applied to rotational invariance. The
Euler–Lagrange equation for $r(t)$ is

$$\frac{d}{dt}(\mu\dot r) - \mu r\dot\theta^2 + \frac{Gm_1m_2}{r^2} = 0,$$

and eliminating $\dot\theta = \ell/r^2$ gives
$\ddot r = \ell^2/r^3 - G(m_1+m_2)/r^2$. The standard first
integral is energy,

$$E = \frac{1}{2}\mu\dot r^2 + \frac{\mu\ell^2}{2r^2} - \frac{Gm_1m_2}{r},$$

which has the form $E = T_r + V_{\rm eff}$ with effective
potential $V_{\rm eff} = \mu\ell^2/(2r^2) - Gm_1m_2/r$. The
orbit is bounded iff $E<0$; the turning points are the roots of
$E = V_{\rm eff}(r)$. Substituting $u = 1/r$ and $d/dt =
\ell u^2\,d/du$ converts the radial equation into the harmonic
oscillator $u'' + u = Gm_1m_2/\ell^2$, whose solution
$u = (Gm_1m_2/\ell^2)(1+e\cos\nu)$ is the conic-section orbit.

**Worked example.** For the Earth–Moon system,
$G(m_1+m_2) = \mu_{\rm grav} \approx 4.035\times10^{5}$ km$^3$
s$^{-2}$, $a \approx 3.844\times10^5$ km, and the specific angular
momentum $\ell = \sqrt{\mu_{\rm grav}a(1-e^2)}$. With
$e = 0.0549$, $\ell \approx \sqrt{4.035\times10^5 \times
3.844\times10^5 \times (1-0.003)} \approx 3.94\times10^5$ km$^2$ s$^{-1}$.
The periapsis and apoapsis distances are
$r_p = a(1-e) \approx 3.63\times10^5$ km and
$r_a = a(1+e) \approx 4.06\times10^5$ km — matching the measured
perigee/apogee of the lunar orbit. The whole result followed from
three applications of the Euler–Lagrange equations plus energy
conservation; no force law had to be integrated directly.

### 27.2 Maupertuis's Principle and the Jacobi Action

The Hamilton–Jacobi formulation leads to a second variational
principle: Maupertuis's principle states that a particle of fixed
energy $E$ follows the path extremizing the abbreviated action

$$W = \int \mathbf{p}\cdot d\mathbf{q} = \int \sqrt{2m(E-V)}\, ds,$$

where $ds$ is arc length. For the Kepler problem, substituting
$V = -Gm_1m_2/r$ gives
$W = \sqrt{2\mu}\int\sqrt{E + Gm_1m_2/r}\,ds$. In polar
coordinates with $ds^2 = dr^2 + r^2d\theta^2$, the integrand is a
function of $r$ alone — the angular part separates and produces
the orbit equation directly. The Jacobi metric
$g_{ij} = 2m(E-V)\delta_{ij}$ reformulates geodesic motion on a
curved auxiliary space; for the Kepler problem this metric is
conformally flat, which is why the problem is integrable, and it
is this conformal structure that underlies the hidden symmetry
(the Runge–Lenz/Laplace–Lenz–Pauli vector) responsible for orbit
closure.

### 27.3 Fermat's Principle with a Gravitational Index

The standard Snell treatment of Fermat's principle assumes a
medium with index $n(\mathbf{r})$. In general relativity, light
travels along null geodesics $ds^2 = 0$, so in a static metric
$ds^2 = -(1+2\Phi/c^2)c^2dt^2 + d\mathbf{x}^2$ (weak-field
limit), the travel time between two points is

$$t = \frac{1}{c}\int n(\mathbf{r})\,d\ell, \qquad
n(\mathbf{r}) \approx 1 - \frac{2\Phi(\mathbf{r})}{c^2}
\ \ (\text{sign convention: } \Phi<0 \Rightarrow n>1).$$

Light is therefore delayed near masses — gravitational lensing is
a Fermat principle with a gravitational index. For a point mass
$M$, $n(r) = 1 + 2GM/(rc^2)$, and Fermat's principle yields the
deflection angle $\hat\alpha = 4GM/(c^2 b)$ for impact parameter
$b$ — the Einstein deflection angle. This is not merely a
remark: it shows that the same variational machinery (extremize
$\int n\,ds$) that describes refraction in a lens also describes
light bending by gravity, unifying the two as geometric optics
in a curved medium. Gravitational lensing, microlensing
magnification curves, and the "cosmic telescope" technique of
mapping dark matter all rely on this variational formulation.

### 27.4 Lagrange Multipliers: Orbit Transfer as Constrained Optimization

The calculus of variations with constraints appears whenever an
orbit must satisfy auxiliary conditions — for example, a
spacecraft transfer restricted to a fixed arrival velocity, or a
restricted problem where the orbit plane is fixed. Adjoin the
constraint $g(q,\dot q,t)=0$ with multiplier $\lambda(t)$:

$$\delta\int\bigl(L + \lambda g\bigr)dt = 0.$$

The Euler–Lagrange equations then contain $\partial g/\partial
q$ and $d/dt(\partial g/\partial \dot q)$ terms weighted by
$\lambda$. For a holonomic constraint this reduces to adding the
constraint force $\mathbf{F}_c = \lambda\nabla g$; for
nonholonomic constraints (velocity-dependent, e.g. a rolling
wheel) the multiplier must be determined simultaneously with the
motion. In the patched-conic approximation of interplanetary
transfers, the constraint is a sequence of impulsive maneuvers —
handled by impulse matching rather than Lagrange multipliers —
but continuous low-thrust transfers (solar sailing, electric
propulsion) are genuinely constrained variational problems and
are solved by direct optimization or indirect methods (Pontryagin's
maximum principle). The Hohmann transfer's optimality among
impulsive two-burn transfers is itself a variational result:
minimizing $\Delta v$ subject to fixed departure and arrival
radius yields a unique Hohmann ellipse, provable by the method of
Lagrange multipliers on the cost functional
$J = |\Delta v_1| + |\Delta v_2|$.

## 28. Field Variational Principles

### 28.1 Einstein–Hilbert Action and the Field Equations

The gravitational field's variational principle is the
Einstein–Hilbert action

$$S[g] = \frac{c^3}{16\pi G}\int R\,\sqrt{-g}\,d^4x
       + S_{\rm matter}[g,\psi],$$

where $R$ is the Ricci scalar, $g = \det(g_{\mu\nu})$, and the
matter fields $\psi$ couple to the metric through
$S_{\rm matter}$. Varying $g^{\mu\nu}$ and requiring
$\delta S = 0$ for arbitrary variations vanishing on the boundary
yields

$$G_{\mu\nu} \equiv R_{\mu\nu} - \tfrac{1}{2}g_{\mu\nu}R
   = \frac{8\pi G}{c^4}T_{\mu\nu},
\qquad
T_{\mu\nu} \equiv -\frac{2}{\sqrt{-g}}
   \frac{\delta S_{\rm matter}}{\delta g^{\mu\nu}}.$$

The steps worth noting: the variation of $\sqrt{-g}$ gives
$\tfrac12\sqrt{-g}\,g_{\mu\nu}\delta g^{\mu\nu}$; the variation of
the Ricci tensor requires commuting covariant derivatives, which
produces boundary terms discarded under the fixed-endpoint
condition; the Palatini identity
$\delta R_{\mu\nu} = \nabla_\lambda\delta\Gamma^\lambda_{\mu\nu}
- \nabla_\nu\delta\Gamma^\lambda_{\mu\lambda}$ converts the second
variation into a total divergence. The result is that the
Einstein equations are literally the Euler–Lagrange equations of
general relativity — a field theory derived from a variational
principle in exactly the same way Newton's equations come from
least action.

### 28.2 Action–Angle Variables and Adiabatic Invariants

For integrable systems — those with as many conserved actions as
degrees of freedom — canonical transformations reduce the
Hamiltonian to $H(I_1,\dots,I_n)$ depending only on actions $I_k$
(conjugate to angles $\theta_k$). The actions are

$$I_k = \frac{1}{2\pi}\oint p_k\,dq_k,$$

the phase-space area enclosed by the orbit divided by $2\pi$.
For Kepler motion $I_r + I_\theta$ is a function of energy alone
and $I_\theta$ of angular momentum; the orbital period depends
only on $H$, and the frequencies $\omega_k = \partial H/\partial
I_k$ give the radial and azimuthal periods. Their ratio is the
apsidal precession frequency of the ellipse — which vanishes in
the pure Kepler problem and is nonzero only when perturbations
(e.g. $J_2$ oblateness or relativistic corrections) modify $H$.

Action variables are adiabatic invariants: when a system's
parameters change slowly compared with its orbital period, $I_k$
stays constant while $E$ and the orbit's shape adjust. This is the
mathematical basis of the adiabatic invariance of magnetic
moment $\mu = mv_\perp^2/(2B)$ in plasma physics: as a charged
particle drifts into a stronger field, its perpendicular energy
rises while $I_\perp$ is conserved — the mechanism of magnetic
mirroring in Earth's magnetosphere, auroral precipitation, and
the Van Allen belts. For slowly varying Hamiltonians the theorem
holds to exponential accuracy in the ratio of the change timescale
to the dynamical period, which is why it is so powerful in
stellar evolution (adiabatic contraction of a star preserves
$p_\phi$-type actions approximately) and in cosmology (quantum
fluctuations amplified during inflation become classical density
perturbations through the same adiabatic machinery applied to
the Mukhanov variable).

### 28.3 Variational Principles for Density Waves and Stresses

The energy of a self-gravitating configuration can be written as
a functional $E[\rho]$ of its density field, and equilibrium
states extremize it subject to constraints (fixed mass, fixed
angular momentum). This is the basis of the tensor virial theorem
and of the energy principle for stellar and galactic stability:
a rotating bar is stable only if the second variation
$\delta^2E$ is positive for all allowed perturbations, and spiral
structure can be analyzed as extremal density-wave solutions of
the linearized field equations. In stellar structure, the
Lane–Emden equation itself follows from minimizing the total
action (gravitational potential energy plus internal energy plus
a kinetic term for the atmosphere) with respect to the density
profile — variational stellar models (Chandrasekhar's
homology-invariant treatment) derive equilibrium configurations
without solving the full hydrostatic equations explicitly,
though modern work confirms they coincide with direct solutions
in the appropriate limit.

## 29. Scope, Limitations, and Connections

### 29.1 Where Variational Methods Succeed and Fail

Variational principles are exact only when the system admits a
well-defined action that is stationary on the true trajectory.
They fail to give unique solutions when: (i) the action is
reparametrization-invariant, as in general relativity and
relativistic particles, where the Hamiltonian is constrained
($H=0$) and one must add a gauge condition; (ii) dissipation is
present — friction, radiation reaction, and viscosity mean the
system is not Hamiltonian and no standard least-action principle
applies directly (though the Schwinger/Keldysh and
stochastic-action formulations extend the idea); (iii) the
equations of motion are nonlocal (delay-differential equations
arise in relativistic interactions and some feedback models).

### 29.2 Practical Guidance for Astronomical Applications

When applying variational methods computationally: symplectic
integrators (which discretize the action in a way that preserves
the symplectic form) conserve energy far better than generic
Runge–Kutta over long integrations — essential for planetary
stability over billion-year timescales and for long-term
N-body integrations of star clusters; the Störmer–Verlet/leapfrog
scheme is the simplest symplectic method and is second-order
accurate; for field theories, use variational discretizations
(finite-element or finite-volume action principles) that inherit
the conservation properties of the continuum theory — this is why
structure-preserving methods matter in relativistic
hydrodynamics simulations of neutron-star mergers and in
gauge-invariant lattice formulations of gauge theories. The
unifying lesson of this treatise is that the same variational
skeleton — extremize an action, impose constraints, identify
conserved quantities via Noether's theorem — recurs from a
skater's spin to the large-scale structure of the universe, and
mastery of the formalism pays dividends across essentially every
branch of astronomy.

## 23. Bibliography

Books:

- I. M. Gelfand & S. V. Fomin, *Calculus of Variations*
  (1963) — classic.
- R. Courant & D. Hilbert, *Methods of Mathematical Physics*
  (1924/1953) — rigorous foundations.
- L. D. Landau & E. M. Lifshitz, *Mechanics* (1960) —
  Lagrangian/Hamiltonian mechanics.
- H. Goldstein, *Classical Mechanics* (any ed.).
- C. W. Misner, K. S. Thorne & J. A. Wheeler, *Gravitation*
  (1973) — variational principles in GR.
- R. P. Feynman & A. R. Hibbs, *Quantum Mechanics and Path
  Integrals* (1965).
- L. S. Pontryagin et al., *The Mathematical Theory of
  Optimal Processes* (1962).
- J. L. Troutman, *Variational Calculus and Optimal Control*
  (1996).

Original papers:

- J. Bernoulli, "Solutio problematis fiduciarium" (1697),
  *Acta Eruditorum* — brachistochrone.
- L. Euler, *Methodus inveniendi lineas curvas maximi
  minimive proprietate gaudentes* (1744).
- J. L. Lagrange, "Essai d'une nouvelle méthode pour
  déterminer les orbites des comètes" (1761), *Mémoires de
  l'Académie des Sciences* — variational orbital mechanics.
- W. R. Hamilton, "On a General Method in Dynamics" (1834),
  *Phil. Trans. R. Soc.* 124, 247.
- E. Noether, "Invariant Variation Problems" (1918),
  *Nachrichten von der Gesellschaft der Wissenschaften zu
  Göttingen*.
- D. Hilbert, "Die Grundlagen der Physik" (1915), *Nachr.
  Ges. Wiss. Göttingen* — Einstein–Hilbert action.
- R. P. Feynman, "Space-Time Approach to Non-Relativistic
  Quantum Mechanics" (1948), *Rev. Mod. Phys.* 20, 367.
- R. Refsdal, "The gravitational lens effect" (1964),
  *MNRAS* 128, 295 — lensing via Fermat.

Data references:

- JPL Horizons, Gaia DR3, LIGO/Virgo catalogs, Planck 2018.

## 24. Glossary

- **Action**: $S = \int L\,dt$ — integral of Lagrangian.
- **Euler–Lagrange equation**: $\partial L/\partial q -
  d/dt(\partial L/\partial\dot{q}) = 0$.
- **Fermat's principle**: light follows least-time path.
- **Hamiltonian**: $H = \sum p\dot{q} - L$.
- **Lagrange multiplier**: constraint enforcement.
- **Noether's theorem**: symmetry → conservation.
- **Variational principle**: extremize functional.

## 25. Equation and Symbol Index

- $J[y] = \int L(x,y,y')dx$ — functional.
- $\partial L/\partial y - d/dx(\partial L/\partial y') = 0$
  — Euler–Lagrange.
- $S = \int_{t_1}^{t_2}L(q,\dot{q},t)dt$ — action.
- $\dot{q} = \partial H/\partial p$, $\dot{p} = -\partial
  H/\partial q$ — Hamilton's equations.
- $S = \frac{c^3}{16\pi G}\int R\sqrt{-g}d^4x$ — Einstein–Hilbert.
- $t = \int n\,ds/c$ — Fermat's principle.
- $S = \int ds$ — geodesic action.

## 26. Suggested Further Study

- Gelfand & Fomin, Courant & Hilbert, Landau & Lifshitz,
  Goldstein, Misner/Thorne/Wheeler. Cross-references: AA-04-034
  (calculus), AA-04-035 (multivariable), AA-04-036 (differential
  geometry), AA-04-038 (ODEs), AA-04-039 (PDEs), AA-04-045
  (optimization), AA-04-046 (dynamical systems), AA-06-*
  (celestial mechanics), AA-21-* (relativistic astrophysics),
  AA-30-* (computational).

