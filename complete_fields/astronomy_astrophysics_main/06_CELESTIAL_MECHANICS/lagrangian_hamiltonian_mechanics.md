---
domain_id: AA-CM-076
title: Lagrangian and Hamiltonian Mechanics of Orbital Motion
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: celestial_mechanics_specialist
evidence_labels: [THEORETICALLY DERIVED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/06_CELESTIAL_MECHANICS/lagrangian_hamiltonian_mechanics.md
document_type: document
last_reviewed: 2026-11-24
---

# Lagrangian and Hamiltonian Mechanics of Orbital Motion

## Abstract

Newton's vectorial equations describe orbital motion, but the variational
formulations of Lagrange and Hamilton reveal its deepest structure: which
quantities are conserved, why certain systems are integrable, how to reduce
the three-body problem, and how resonances and chaos arise. This treatise
develops the Lagrangian and Hamiltonian formulations for gravitating systems —
the action integral, Euler–Lagrange equations, cyclic coordinates and
Noether's theorem, canonical transformations, the Hamilton–Jacobi equation,
Delaunay variables for the Kepler problem, the reduction of the three-body
problem, and the application of these tools to resonant and chaotic dynamics.
Worked examples treat the two-body problem in polar and Delaunay variables,
the rotating-frame (Jacobi) formulation of the restricted three-body problem,
and a Poincaré return-map analysis of chaos.

**Keywords:** Lagrangian mechanics, Hamiltonian mechanics, action,
Euler–Lagrange equations, Noether's theorem, canonical variables,
Hamilton–Jacobi equation, Delaunay variables, integrability, reduction.

## 1. Definition and Scope

This treatise covers the variational (least-action) formulations of
celestial mechanics: the Lagrangian $L = T - V$ and the Hamiltonian
$H = T + V$, their equations of motion, conservation laws, canonical
transformations, and the Hamilton–Jacobi method. Scope includes the
Kepler problem in canonical variables, Jacobi's integral in the rotating
frame, reduction of the N-body problem by symmetries, and the Hamiltonian
machinery underlying resonance theory (treatise 75) and chaos (treatise 84).
It complements treatises 69 (two-body dynamics) and 70/77 (N-body and
restricted problems).

## 2. Historical Origins

The variational principle has ancient roots in Hero of Alexandria and
Fermat's least-time principle (1662), but its mechanical form begins with
Maupertuis (1744–48, "principle of least action") and Euler (1760), who
wrote the first correct equations of variation. Lagrange's *Mécanique
Analytique* (1788) unified mechanics through $d/dt(\partial L/\partial
\dot q)-\partial L/\partial q = Q$ and introduced generalized coordinates —
the foundation of analytical mechanics. Hamilton (1833–35) introduced the
canonical equations $\dot q=\partial H/\partial p$, $\dot p=-\partial H/\partial q$
and the Hamilton–Jacobi equation, showing that mechanics could be reduced
to quadratures. Jacobi contributed the integral for time-independent
systems and the rotating-frame treatment of the three-body problem
(*Vorlesungen über Dynamik*, 1884). In the 20th century, Poincaré
(*Les méthodes nouvelles*, 1892–93) showed non-integrability and chaos;
Kolmogorov–Arnold–Moser theory established conditions for stability of
near-integrable systems; and modern symplectic integration (Wisdom–Holman
1991) exploits the Hamiltonian split $H = H_{Kepler} + H_{interaction}$.

## 3. Development of Understanding

- **1750s–1788:** Euler–Lagrange equations; Maupertuis action principle;
  Lagrange's analytic mechanics.
- **1833–1843:** Hamilton's canonical equations and Hamilton–Jacobi
  equation; Jacobi's last multiplier; action-angle variables.
- **1889–1912:** Poincaré's proof of non-integrability of the three-body
  problem and discovery of homoclinic chaos.
- **1954–1963:** Kolmogorov–Arnold–Moser (KAM) theorem: most tori survive
  small perturbations of integrable systems.
- **1960s–present:** Symplectic integrators, Lie-series methods, and
  KAM-based perturbation theory; canonical perturbation theory (Deprit,
  Hori) powering modern celestial-mechanics software.
- **21st century:** the Hamiltonian viewpoint became computational —
  structure-preserving integrators, automatic differentiation of
  Hamiltonians for variational orbit determination, and machine-learning
  surrogates trained on canonical maps. The same formalism now underpins
  exoplanet TTV inversion, where the resonant Hamiltonian's libration
  frequencies encode planet masses.

## 4. Fundamental Physical Principles

1. **Hamilton's principle (least action):** the physical path extremizes
   $S = \int L\,dt$.
2. **Lagrange's equations:** $\frac{d}{dt}\frac{\partial L}{\partial\dot q_i}
   - \frac{\partial L}{\partial q_i} = Q_i$ for generalized coordinates $q_i$.
3. **Noether's theorem:** every continuous symmetry of the action yields a
   conserved quantity (time translation → energy; rotation → angular
   momentum; translation → linear momentum).
4. **Canonical (symplectic) structure:** Hamiltonian flow preserves phase
   volume ($\sum dp_i\wedge dq_i$); Liouville's theorem.
5. **Integrability:** an $n$-degree-of-freedom system is integrable if $n$
   independent conserved quantities in involution exist; the Kepler
   problem has 5 such integrals in the plane (energy, angular momentum,
   LRL vector components) plus time.

## 5. Mathematical Foundations

### 5.1 Action and Euler–Lagrange equations

For generalized coordinates $q_i$ with kinetic energy $T$ and potential
$V$, the Lagrangian is $L(q,\dot q,t)=T-V$. Hamilton's principle
$\delta S = \delta\int_{t_1}^{t_2}L\,dt = 0$ yields

$$\frac{d}{dt}\frac{\partial L}{\partial \dot q_i}-\frac{\partial L}{\partial q_i}=Q_i,$$

where $Q_i$ are non-conservative generalized forces. For conservative
systems $Q_i=0$.

**Dimensional check.** $L$ has units of energy (J); $\partial L/\partial\dot q_i$
has units of momentum (kg m s⁻¹); its time derivative is force. ✓

### 5.2 Momentum, energy, and cyclic coordinates

Define conjugate momentum $p_i = \partial L/\partial \dot q_i$. If
$\partial L/\partial q_i = 0$ (cyclic coordinate), then $\dot p_i = 0$:
$p_i$ is conserved. For time-independent $L$, the Hamiltonian
$H = \sum_i p_i\dot q_i - L$ is conserved and equals total energy.

### 5.3 Legendre transformation to Hamiltonian form

$$H(q,p,t) = \sum_i p_i\dot q_i(q,p,t) - L(q,\dot q,t),$$

$$\dot q_i = \frac{\partial H}{\partial p_i},\qquad
\dot p_i = -\frac{\partial H}{\partial q_i}.$$

The Hamiltonian generates the flow: its partial derivatives are the
canonical equations. Poisson brackets $\{f,g\} = \sum_i(\partial f/\partial q_i\,
\partial g/\partial p_i - \partial f/\partial p_i\,\partial g/\partial q_i)$
obey $\dot f = \{f,H\}$; conserved quantities commute with $H$.

**Dimensional check:** $p_i$ conjugate to $q_i$ has units of energy×time/
$q_i$; $\partial H/\partial p_i$ has units of $q_i$/time. ✓

### 5.4 Hamilton–Jacobi equation

Seek a generating function $S(q,\alpha,t)$ with $p_i=\partial S/\partial q_i$
such that $H(q,\partial S/\partial q,t)+\partial S/\partial t = 0$. If
$S$ can be separated as $S = W(q,\alpha) - Et$, the problem reduces to
the time-independent Hamilton–Jacobi equation

$$H\!\left(q,\frac{\partial W}{\partial q}\right) = E.$$

For integrable systems this separates into quadratures. Action variables
$J_i = \oint p_i\,dq_i$ (over one period) and their conjugate angle
variables $\theta_i$ linearize the motion: $\dot\theta_i = \partial H/\partial J_i = \nu_i$ = const,
so the solution is $\theta_i = \nu_i t + \theta_i(0)$ — the system is
multi-periodic on tori. This is the mathematical basis of perturbation
theory (treatise 74) and KAM stability (treatise 84).

### 5.5 Delaunay variables for the Kepler problem

The Kepler Hamiltonian in Delaunay canonical variables is

$$H = -\frac{\mu^2}{2L^2},\qquad L = \sqrt{\mu a},$$

with momenta $L$ (related to semimajor axis), $G = L\sqrt{1-e^2}$
(angular momentum), $H_{Del} = G\cos i$ (z-component), and conjugate angles
mean anomaly $M$, argument of periapsis $\omega$, longitude of node
$\Omega$. Because $H$ depends only on $L$, all other momenta are cyclic:
$G, H_{Del}, \omega, \Omega$ are constant and $L$ is constant, so $a, e, i,
\omega, \Omega$ are all fixed — recovering the closed conic orbit. This
is the cleanest proof of Kepler's first law in canonical form.

**Worked example — Earth's orbital elements from Delaunay variables.**
$\mu_\odot = 1.32712440018\times10^{20}$ m³ s⁻², $a = 1.496\times10^{11}$ m.
$L = \sqrt{\mu a} = \sqrt{1.3271\times10^{20}\times1.496\times10^{11}}
= \sqrt{1.9857\times10^{31}} = 4.457\times10^{15}$ m² s⁻¹.
With $e=0.0167$: $G = L\sqrt{1-e^2} \approx 4.4568\times10^{15}$ m² s⁻¹.
These are the conserved momenta; the mean motion is
$n = \partial H/\partial L = \mu^2/L^3 = \mu/a^{3/2} = 1.991\times10^{-7}$
rad s⁻¹, giving $P = 2\pi/n = 3.156\times10^7$ s ≈ 365.3 d. ✓

### 5.6 The rotating frame and Jacobi's integral

In the circular restricted three-body problem (treatise 77), transform to
the frame rotating with angular velocity $\mathbf n$ of the primaries.
The Lagrangian acquires a velocity-dependent term from the rotating
potential; the Hamiltonian in the rotating frame is

$$H_{rot} = \frac12(v_x^2+v_y^2+v_z^2) - \Omega(x,y,z) - n(xv_y - yv_x),$$

with $\Omega = \frac12 n^2(x^2+y^2) + \mu_1/r_1 + \mu_2/r_2$. Since
$H_{rot}$ has no explicit time dependence, it is conserved:

$$\boxed{C = n^2(x^2+y^2) + 2v^2 - 2\Omega = \text{const}}$$

(the Jacobi constant; sign conventions vary). This single integral
delimits the allowed region of motion — the zero-velocity curves that
define the Hill spheres and Lagrange-point stability (treatises 77–78).

**Dimensional check:** each term has units of velocity² (m² s⁻²). ✓

### 5.7 Hamilton–Jacobi solution of the Kepler problem

The Kepler Hamiltonian in polar coordinates $(r,\theta)$ is

$$H = \frac{p_r^2}{2m} + \frac{p_\theta^2}{2mr^2} - \frac{\mu m}{r}.$$

Because $\theta$ is cyclic ($\partial H/\partial\theta=0$), $p_\theta = h$
(specific angular momentum) is conserved. Separation of variables in the
Hamilton–Jacobi equation with $S = W_r(r) + h\theta - Et$ gives

$$\frac{1}{2m}\left(\frac{dW_r}{dr}\right)^2 + \frac{h^2}{2mr^2} - \frac{\mu m}{r} = E,$$

so $p_r = \sqrt{2mE + 2\mu m^2/r - h^2/r^2}$... (for the specific form
with $m=1$ unit mass: $p_r=\sqrt{2\varepsilon + 2\mu/r - h^2/r^2}$).
Integrating $W_r = \int p_r\,dr$ yields the action variable

$$J_r = \frac{1}{2\pi}\oint p_r\,dr = \frac{\mu}{\sqrt{-2\varepsilon}} - |h|,$$

and combining with the angular action $J_\theta = h$ gives
$J_r + J_\theta = \mu/\sqrt{-2\varepsilon} = \sqrt{\mu a}$ — Delaunay's $L$.
The frequencies $\nu_r = \partial H/\partial J_r = n$ and
$\nu_\theta = \partial H/\partial J_\theta = n$ are **equal**: the radial
and azimuthal periods coincide, which is exactly why Keplerian orbits
close. This degeneracy — the equality of two frequencies — is the deep
reason the two-body problem is integrable, and its breaking by
perturbations produces precession and, near resonances, chaos.

**Dimensional check:** $J$ has units of action (kg m² s⁻¹, or m² s⁻¹ for
unit mass); $W_r$ likewise. For unit mass, $\sqrt{\mu a}$ has units
$m^{3/2}s^{-1}\cdot m^{1/2} = m^2 s^{-1}$. ✓

### 5.8 Lie transforms and averaging

Canonical perturbation theory uses a near-identity generating function
$S = S_0 + \epsilon S_1 + \epsilon^2 S_2 + \cdots$ (Lie-series / Deprit
method) to transform to new variables in which the fast angles are
removed order by order. At first order the transformed Hamiltonian is
the **averaged** Hamiltonian $\langle H_1\rangle$, which depends only on
slow variables; the remaining oscillatory terms average to zero over the
fast period. This is the rigorous foundation of secular perturbation
theory (treatise 74): the disturbing function's secular part is the
average of the full disturbing function over mean anomalies, and only
secular terms survive to first order. The method extends to resonant
problems via the pendulum reduction of treatise 75.

**Worked example — secular averaging of Jupiter's perturbation.**
The direct part of the disturbing function for an interior asteroid
contains terms $\cos[j_1\lambda' + j_2\lambda + j_3\varpi + j_4\varpi']$.
Averaging over both mean anomalies $\lambda,\lambda'$ kills all terms
with $j_1+j_2\neq0$; surviving secular terms ($j_1=j_2=0$) involve only
$\varpi,\varpi',\Omega,\Omega'$ and produce the slow precession rates
$g_i, s_i$ of the Laplace–Lagrange solution. The averaged Hamiltonian
$\langle H_{sec}\rangle$ is integrable in the linear approximation —
eigenfrequencies $g_5,g_6$ for Jupiter/Saturn perihelion precession —
but nonlinear terms produce the chaotic diffusion studied by Laskar.

### 5.9 Poisson brackets and integrals in involution

A set of conserved quantities $\{F_i\}$ is **in involution** if
$\{F_i,F_j\}=0$ for all pairs. For the planar Kepler problem the
independent integrals are energy $H$, angular momentum $h$, and the two
LRL-vector components (plus time) — five integrals for two degrees of
freedom, exceeding the required two, which signals superintegrability and
orbit closure. In three dimensions the LRL vector supplies three
components; with energy and angular momentum magnitude this gives the
full set. The involution property ensures the integrals can be used as
canonical momenta simultaneously; it fails for generic N-body systems,
where only energy and angular momentum survive — hence chaos.

## 6. Governing Equations

The master equations of this treatise are:

$$\frac{d}{dt}\frac{\partial L}{\partial\dot q_i}-\frac{\partial L}{\partial q_i}=Q_i$$

$$\dot q_i=\frac{\partial H}{\partial p_i},\quad \dot p_i=-\frac{\partial H}{\partial q_i}$$

$$H(q,\partial S/\partial q)+\partial S/\partial t = 0 \quad (\text{Hamilton–Jacobi})$$

$$\dot\theta_i = \frac{\partial H}{\partial J_i} = \nu_i \quad (\text{action-angle})$$

### 6.1 Worked example — pendulum as a canonical system

The nonlinear pendulum $\ddot\theta = -(g/\ell)\sin\theta$ has
$H = p^2/(2m\ell^2) + mg\ell(1-\cos\theta)$. Its action variable is
$J = (1/2\pi)\oint p\,d\theta = (8\sqrt{2m^3g\ell^3}/\pi)\,E(k)$,
and the libration frequency is
$\nu = \pi\,\omega_0/(2K(k))$ where $K(k)$ is the complete elliptic
integral — the exact demonstration that nonlinear oscillators are
integrable only in special cases and that frequency depends on amplitude
(an-harmonicity), the seed of chaos when coupled (treatise 84).

### 6.2 Reduction of the N-body problem

For $N$ bodies, $H = \sum_i p_i^2/(2m_i) - \sum_{i<j}Gm_im_j/|\mathbf r_i-\mathbf r_j|$.
Because of translation and rotation invariance, 10 integrals exist
(energy, 3 linear momenta, 3 angular momenta, center-of-mass position,
3 orientation angles — 10 for the full $N$-body problem in 3D). Reduction
by these symmetries lowers the effective degrees of freedom: the planar
three-body problem reduces from 6 to 3 effective degrees of freedom
after fixing the center of mass and overall rotation. Poincaré proved
this reduced system is non-integrable — there is no general closed-form
solution (see treatises 70, 84).

### 6.3 Generating functions and canonical transformations

Canonical transformations are generated by a single function of mixed
old/new variables. The four standard types are generated by
$F_1(q,Q,t)$, $F_2(q,P,t)$, $F_3(p,Q,t)$, $F_4(p,P,t)$, with relations
such as $p_i=\partial F_2/\partial q_i$, $Q_i=\partial F_2/\partial P_i$,
$K = H + \partial F_2/\partial t$. Useful examples:

- **Point transformation** $F_2 = \sum_i q_i P_i$: changes coordinates
  without mixing momenta — recovers Lagrangian mechanics from
  Hamiltonian.
- **Gauge transformation** $F_2 = \sum_i q_i P_i + \partial\chi/\partial t$:
  adds a total time derivative to the action, leaving equations of motion
  invariant — the Hamiltonian analogue of gauge freedom.
- **Resonant canonical transformation** (treatise 75): for a
  $(p+q):p$ resonance, $F_2 = \lambda P_1 + \lambda' P_1' +
  (p+q)\lambda'\Psi - p\lambda\Psi - q\varpi\Psi$ generates the
  resonant angle–momentum pair $(\sigma,\Psi)$ that isolates the
  pendulum degree of freedom.

The ability to choose canonical coordinates is what makes celestial
mechanics tractable: Delaunay variables turn the Kepler problem into
trivial quadratures; resonant variables isolate the single active degree
of freedom near a commensurability; and action-angle variables expose the
integrable skeleton of near-integrable systems.

### 6.4 Symplectic structure and Liouville's theorem

Hamiltonian flow preserves the symplectic 2-form
$\omega = \sum_i dq_i\wedge dp_i$; equivalently, phase-space volume is
conserved (Liouville's theorem): $d^{2n}q\,dp = \mathrm{const}$. This has
two consequences: (i) numerical integrators that preserve $\omega$
(symplectic integrators) have bounded energy error over exponentially
long times, unlike generic Runge–Kutta schemes whose energy drifts
linearly; (ii) the impossibility of attracting orbits in Hamiltonian
systems — dissipation (e.g., tidal friction) must be added as an explicit
non-Hamiltonian term, which breaks Liouville conservation and enables
migration (treatise 83).

### 6.5 Routhian reduction and ignorable coordinates

When some coordinates are cyclic, their conjugate momenta are constants
and the system can be reduced by the **Routhian**

$$R(q_{noncyc},p_{noncyc},p_{cyc},t) = H - \sum_{cyc} p_i\dot q_i,$$

which generates correct equations for the remaining degrees of freedom
while treating the cyclic momenta as parameters. This is how the
restricted three-body problem drops from 6 to 4 effective degrees of
freedom (the Jacobi constant supplies one more reduction), and how the
Kozai mechanism reduces to a one-degree-of-freedom Hamiltonian in
$(e,\omega)$ after averaging over both mean anomalies and exploiting the
conserved $z$-angular momentum $\Phi=\sqrt{1-e^2}\cos i$ (treatise 75).

## 7. Physical Mechanisms

- **Conservation via symmetry:** Noether's theorem links each continuous
  symmetry to a conserved current; breaking a symmetry (e.g., time-dependent
  perturbation) destroys the corresponding conservation law and enables
  transport.
- **Integrability and tori:** action-angle variables foliate phase space
  into invariant tori; perturbations destroy tori where resonances overlap
  (Chirikov) — the mechanism connecting this treatise to resonance theory.
- **Canonical perturbation theory:** averaging and Lie transforms (Deprit
  triangle) systematically remove fast angles, producing the secular
  Hamiltonian used in treatise 74; the same machinery underlies
  semianalytic lunar and planetary ephemerides.

## 8. Classification Systems

- By formulation: Lagrangian (second-order ODEs) vs. Hamiltonian
  (first-order, $2n$ equations).
- By integrability: integrable (Kepler, harmonic oscillator, symmetric
  tops), non-integrable (three-body, generic potentials).
- By reduction: full N-body → Jacobi reduction → circular restricted
  problem → Hill's lunar problem.
- By variables: Cartesian, polar, orbital elements, Delaunay, Poincaré,
  modified Delaunay (for resonant problems).

## 9. Observational Evidence

The Hamiltonian formulation is a theoretical framework; its predictions
are tested through the conserved quantities it yields: orbital energy
and angular momentum conservation in spacecraft tracking (DE421/DE440
ephemerides are numerically integrated Hamiltonian systems); the Jacobi
constant's role in mission design (SOHO, JWST halo orbits); and the
empirical success of action-angle perturbation theory in predicting
asteroid secular frequencies (Laplace–Lagrange solution reproduces
observed $g_i, s_i$ to ~arcsec/yr accuracy — MULTI-OBSERVATION SUPPORTED).

## 10. Experimental Methods and Instrumentation

Canonical perturbation theory is exercised numerically: symplectic
integrators (Wisdom–Holman, WHFast, IAS15 in REBOUND; Mercury6) preserve
the symplectic structure exactly, avoiding secular energy drift that
afflicts non-symplectic schemes. Frequency analysis (Laskar's NAFF)
extracts fundamental frequencies from time series to identify resonances
and chaos. Hardware: standard CPU/GPU; no special instrumentation beyond
orbit determination from astrometry (Gaia) and spacecraft tracking (DSN).

## 11. Theoretical Models

- **Exact integrable cases:** Kepler problem, harmonic oscillator, Euler
  top, Lagrange top, Toda lattice.
- **Integrable approximations:** circular restricted three-body problem
  is non-integrable, but Hill's lunar problem admits partial reduction.
- **Perturbative:** Birkhoff normal forms, Lie-series averaging, KAM
  iteration.
- **Numerical:** symplectic maps, variational equations for chaos
  indicators (MEGNO, FTLE, FLI).
- **Statistical:** distribution-function methods (Jeans theorem,
  treatise 85) formulate galactic dynamics as a Hamiltonian problem in
  six-dimensional phase space, with the collisionless Boltzmann equation
  as the Liouville equation for $f(\mathbf{x},\mathbf{v},t)$.

## 12. Important Discoveries

- Lagrange's reduction of the three-body problem to quadratures in
  special cases (1772); Lagrange points.
- Poincaré's discovery (1890) that the three-body problem has no
  single-valued analytic integral — the birth of chaos theory.
- Kolmogorov (1954) sketch of torus survival; Arnold (1963) and Moser
  (1962) completed proofs — KAM theorem.
- Chirikov (1979) resonance-overlap criterion linking Hamiltonian
  structure to global chaos.
- Wisdom & Holman (1991) symplectic integrator enabling billion-year
  Solar System integrations.

## 13. Major Scientific Contributors

Euler, Lagrange, Hamilton, Jacobi, Poincaré, Birkhoff, Kolmogorov, Arnold,
Moser, Chirikov, Henrard, Deprit, Wisdom, Laskar, Morbidelli, Tremaine.

## 14. Important Objects and Systems

The Solar System (as a near-integrable Hamiltonian system); the Earth–Moon
system (Jacobi integral, libration); spacecraft in halo orbits about L1/L2
(Jacobi constant as fuel-saving constraint); exoplanet systems; binary
stars; galactic dynamics (Jeans theorem is a Hamiltonian statement).

## 15. Representative Case Studies

1. **Kepler problem in Delaunay variables:** as shown in §5.5, $H=-\mu^2/2L^2$
   depends only on $L$; all orbital elements except $M$ are constant —
   the cleanest demonstration of integrability and conservation.
2. **Jacobi integral in cislunar space:** the SOHO spacecraft at Sun–Earth
   L1 is constrained to halo orbits of fixed Jacobi constant ~$C\approx3.0008$
   (in canonical units); station-keeping burns counteract only the
   non-gravitational perturbations, not the Hamiltonian structure.
3. **Poincaré return map:** in the restricted three-body problem, the
   surface-of-section map $(x,y)\to(x',y')$ at successive periapsis
   passages reveals island chains around stable periodic orbits and
   chaotic seas — the direct visualization of KAM tori breaking down.
4. **Laplace–Lagrange secular solution:** the linearized secular
   Hamiltonian for the planets has eigenfrequencies $g_i$ ($i=1..8$) and
   $s_i$; these are action-angle frequencies of the secular system,
   computable by canonical perturbation theory. The solution predicts
   perihelion precession rates, e.g., Jupiter's $g_5$ eigenfrequency
   ≈ 4.257″/yr and Saturn's $g_6$ ≈ 28.245″/yr in the Laplace–Lagrange
   solution (Murray & Dermott 1999, Table 7.1); observed values differ
   by ~10% because higher-order and secular-resonant terms matter — a
   reminder that the linear theory is approximate.
5. **Delaunay's lunar theory:** Delaunay (1860) solved the lunar
   problem by canonical perturbation to high order in $e,i,a$ ratios,
   producing the most accurate analytic lunar theory before computers;
   his 984-term solution predicted lunar positions to ~arcseconds and
   won the French Academy prize — a landmark demonstration that
   Hamiltonian perturbation theory could match observation.
6. **Restricted three-body Jacobi constant:** in the Earth–Moon
   system, a spacecraft at the L1/L2 points has Jacobi constant
   $C\approx3.18$ (canonical units); halo orbits exist for $C$ slightly
   above the L1/L2 values, and their families were mapped by
   Breakwell & Brown (1979) and Howell (1984) using the Hamiltonian
   structure — the foundation of all cislunar mission design.

## 16. Current Research

- High-order symplectic integrators and machine-precision ephemerides
  (DE440/441, INPOP).
- Canonical perturbation theory applied to exoplanet resonant chains and
  TTV inversion.
- KAM-based proofs of long-term stability for specific exoplanet
  configurations.
- Geometric numerical integration preserving all first integrals
  (discrete mechanics, variational integrators).

## 17. Competing Theories

None for the underlying formalism — Lagrangian and Hamiltonian mechanics
is exact classical mechanics. Competing approaches are computational:
symplectic vs. high-order non-symplectic integrators trade long-term
energy stability against accuracy; canonical perturbation theory vs.
direct numerical integration trade analytic insight against generality.

## 18. Uncertainties and Limitations

- Canonical perturbation series are asymptotic, not convergent, near
  resonances; resummation (e.g., Birkhoff normal forms, Lindstedt series)
  is approximate.
- Integrability is fragile: any additional perturbation (third body,
  oblateness, radiation pressure) breaks it; the boundary between
  quasi-periodic and chaotic motion is fractal.
- Action-angle variables are global only for integrable systems;
  constructing them for realistic planetary systems is an open problem.

## 19. Unsolved Problems

- Rigorous proof of Solar System stability over Gyr timescales (partially
  addressed by Laskar's frequency analysis and Herman's KAM-type results).
- Efficient numerical determination of invariant tori in high-dimensional
  systems.
- Canonical treatment of dissipative systems (tidal friction, gas drag)
  which break time-reversal symmetry and energy conservation.

## 20. Interdisciplinary Relationships

Perturbation theory (74); resonance and chaos (75, 84); restricted and
N-body problems (70, 71, 77); spacecraft trajectory design (patched conics,
optimal control); statistical mechanics (phase-space volume, Liouville
theorem); quantum mechanics (path-integral formulation shares the action
principle); plasma physics (Hamiltonian guiding-center dynamics).

## 21. Future Directions

- Machine-learned canonical transformations for orbit propagation.
- Variational integrators for long-term N-body integrations.
- KAM-based certification of exoplanet system stability.
- Symplectic treatment of dissipative tidal evolution (stroboscopic
  maps, averaging with friction).

## 22. Synthesis

Lagrangian and Hamiltonian mechanics is the mathematical skeleton of
celestial mechanics: it explains why the two-body problem is integrable,
why the three-body problem is not, and why resonances and chaos are
inevitable in real planetary systems. The action integral unifies the
formalism; Noether's theorem supplies the conserved quantities; canonical
variables reduce the Kepler problem to quadratures; and the failure of
separation of variables in the three-body problem is the origin of all
complexity in orbital dynamics.

The practical payoff is equally large: every modern orbit propagator is a
symplectic integrator, every secular theory is a canonical perturbation
calculation, and every statement about long-term stability is ultimately
a statement about surviving KAM tori. The Hamiltonian formulation is
therefore not merely an alternative to Newton's vector equations — it is
the framework in which celestial mechanics' deepest questions (integrability,
stability, chaos, and capture into resonance) are posed and answered.

## 23. Bibliography

**Books:** Lagrange, *Mécanique Analytique* (1788); Whittaker, *A Treatise
on the Analytical Dynamics of Particles and Rigid Bodies* (1904/1937);
Arnold, *Mathematical Methods of Classical Mechanics* (1978/1989);
Murray & Dermott, *Solar System Dynamics* (1999) ch. 2; Goldstein,
*Classical Mechanics*; Deprit, "Canonical transformations..." (1969);
Morbidelli, *Modern Celestial Mechanics* (2002).

**Original papers:** Hamilton (1833–35) on the equations of motion and
Hamilton–Jacobi equation; Jacobi (1842–43) on the integral for time-
independent systems; Poincaré, *Les méthodes nouvelles* (1892–93); Kolmogorov
(1954) "On conservation of conditionally periodic motions"; Arnold (1963)
"Proof of a theorem of A. N. Kolmogorov"; Moser (1962) "On invariant curves
of area-preserving mappings"; Chirikov (1979); Wisdom & Holman (1991)
"Symplectic maps for the n-body problem"; Henrard (1982) "Capture into
resonance"; Henrard & Lemaitre (1983).

**Reviews:** Laskar (1992) "The stability of the solar system"; Tremaine
(1999) "Demystifying chaotic dynamics"; Morbidelli (2002) ch. 8.

## 24. Glossary

- **Action $S$:** time integral of the Lagrangian; extremized by the
  physical path.
- **Cyclic coordinate:** coordinate absent from $L$; its conjugate momentum
  is conserved.
- **Canonical transformation:** change of variables preserving the
  symplectic form $dq\wedge dp$.
- **Action variable $J_i$:** loop integral of momentum over one period;
  canonically conjugate to angle variable.
- **Angle variable $	heta_i$:** linear in time, $\dot\theta_i=\nu_i$.
- **Delaunay variables:** $(L,G,H,M,g,h)$ — canonical orbital elements.
- **Jacobi integral:** conserved Hamiltonian in the rotating frame;
  defines zero-velocity curves.
- **Integrable system:** $n$ independent conserved quantities in involution;
  motion confined to tori.
- **KAM theorem:** most invariant tori of a near-integrable system survive
  small perturbations.

## 25. Equation and Symbol Index

$L=T-V$; $S=\int L\,dt$; $p_i=\partial L/\partial\dot q_i$;
$d/dt(\partial L/\partial\dot q_i)-\partial L/\partial q_i=Q_i$;
$H=\sum p_i\dot q_i-L$; $\dot q_i=\partial H/\partial p_i$,
$\dot p_i=-\partial H/\partial q_i$; $H(q,\partial S/\partial q)+\partial S/\partial t=0$;
$J_i=\oint p_i\,dq_i$; $\dot\theta_i=\partial H/\partial J_i=\nu_i$;
$H=-\mu^2/2L^2$, $L=\sqrt{\mu a}$, $G=L\sqrt{1-e^2}$;
$C=n^2(x^2+y^2)+2v^2-2\Omega$.

## 26. Suggested Further Study

Arnold (1989) for canonical formalism; Murray & Dermott (1999) for
Delaunay variables and disturbing functions; Morbidelli (2002) for
canonical perturbation theory; Laskar (1992) for Solar System stability;
Henrard & Lemaitre (1983) for resonant Hamiltonians; Wisdom (2006)
"Symplectic maps for global dynamics" for modern integrators; Laskar
(1992) for frequency-map analysis of Solar System stability; and
Chirikov (1979) for the overlap criterion connecting Hamiltonian
structure to chaos.
