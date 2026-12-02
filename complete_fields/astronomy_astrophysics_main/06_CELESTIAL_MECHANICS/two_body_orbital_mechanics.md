---
domain_id: AA-CM-069
title: Two-Body Orbital Mechanics
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: celestial_mechanics_specialist
evidence_labels: [THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/06_CELESTIAL_MECHANICS/two_body_orbital_mechanics.md
document_type: document
last_reviewed: 2026-11-24
---

# Two-Body Orbital Mechanics

## Abstract

The two-body problem is the foundational model of celestial mechanics: the
motion of two point masses interacting only through Newtonian gravity.
Because the equations of motion reduce exactly to a central-force problem in
a rotating (reduced-mass) frame, all orbits are conic sections — circles,
ellipses, parabolas, and hyperbolas — fully described by six orbital elements.
This treatise develops the reduced-mass formulation, derives the vis-viva
equation, energy and angular momentum integrals, the conic-section solutions,
and their classical applications to planetary motion, spacecraft
trajectories, and binary stars, and works explicit numerical examples for
Earth–Sun, Earth–Moon, and a hyperbolic flyby.

**Keywords:** two-body problem, reduced mass, vis-viva, orbital energy,
angular momentum, Kepler orbits, conic sections, central force.

## 1. Definition and Scope

The two-body problem asks for the motion of masses $m_1$ and $m_2$ subject
to mutual Newtonian attraction and no other forces. It is exact within Newtonian
gravity (point-mass, instantaneous, nonrelativistic approximation). It is the
zeroth-order model for every orbit in the Solar System, for most binary stars,
and for spacecraft trajectories. Its limits: third bodies, tidal forces,
non-spherical mass distributions, and relativistic corrections are treated in
related treatises of this department.

## 2. Historical Origins

Kepler (1609, *Astronomia Nova*) established that planetary orbits are
ellipses with the Sun at one focus, and that orbital period and semi-major
axis obey $P^2\propto a^3$ (his "harmonic law," 1619). Newton (1687,
*Principia*, Book I, Proposition 41 and the scholium to Proposition 13)
showed these laws follow from an inverse-square central force and, by the
binomial theorem, that the orbit is a conic section. The reduced-mass
treatment was given explicitly by Euler (1760s) and Lagrange (*Mécanique
analytique*, 1788). The modern vectorial treatment was completed by
Whittaker (*Analytical Dynamics*, 1904) and by Bate, Mueller & White
(*Fundamentals of Astrodynamics*, 1971).

## 3. Development of Understanding

- **Newtonian synthesis (1687–):** inverse-square law ⇒ conic orbits and
  Kepler's laws; equal areas theorem as angular-momentum conservation.
- **Mathematical mechanics (18th c.):** Lagrange and Hamilton showed the
  problem is integrable by separation of variables; energy and angular
  momentum are conserved.
- **Orbit determination (19th–20th c.):** Gauss, Laplace, and later
  Battin developed methods to determine orbital elements from observations;
  modern practice uses numerical integration plus least-squares refinement
  (see treatise 72).
- **Relativistic generalization:** Einstein (1915) showed Mercury's perihelion
  precession requires general relativity; post-Newtonian expansions recover
  Keplerian motion to $O(c^{-2})$ (see treatise 86).

## 4. Fundamental Physical Principles

1. Newton's law of gravitation: $\mathbf{F} = -G m_1 m_2\,\hat{\mathbf{r}}/r^2$.
2. Newton's second law for each body.
3. Conservation of linear momentum (center of mass moves uniformly).
4. Conservation of angular momentum (central force ⇒ torque-free).
5. Conservation of mechanical energy (time-independent potential).
6. Kepler's three laws as consequences.

## 5. Mathematical Foundations: Reduction to the Relative Coordinate

Let $\mathbf{r} = \mathbf{r}_2 - \mathbf{r}_1$ be the relative position vector
and $\mu = G(m_1+m_2)$ the gravitational parameter. Subtracting the two
acceleration equations and using the center-of-mass frame:

$$\ddot{\mathbf{r}} = -\frac{\mu}{r^3}\,\mathbf{r}, \qquad r=|\mathbf{r}|.$$

This is equivalent to a single body of unit mass moving under the fixed
potential $U = -\mu/r$, or a body of **reduced mass**
$\mu_r = m_1 m_2/(m_1+m_2)$ moving in the potential
$V = -G m_1 m_2/r$.

**Dimensional check.** $G m$ has units m³ s⁻²; $\mu/r^3$ has units s⁻²;
multiplying by $\mathbf{r}$ (m) gives m s⁻² = acceleration. ✓

Individual positions recoverable via
$\mathbf{r}_1 = -(m_2/M)\mathbf{r}$, $\mathbf{r}_2 = (m_1/M)\mathbf{r}$,
$M = m_1+m_2$.

## 6. Governing Equations

### 6.1 Specific angular momentum and energy

For planar motion define specific angular momentum $h = r^2\dot\theta$ and
specific energy $\varepsilon$:

$$h = |\mathbf{r}\times\dot{\mathbf{r}}| \quad [\mathrm{m^2\,s^{-1}}],$$
$$\varepsilon = \tfrac12 v^2 - \frac{\mu}{r} \quad [\mathrm{m^2\,s^{-2}}].$$

### 6.2 The vis-viva equation (exact)

Multiplying $\ddot{\mathbf{r}} = -\mu\mathbf{r}/r^3$ by $\dot{\mathbf{r}}$
and integrating gives energy conservation:

$$\varepsilon = \tfrac12 v^2 - \frac{\mu}{r} = \text{const}.$$

For an ellipse of semi-major axis $a$, $\varepsilon = -\mu/(2a)$, so

$$\boxed{v^2 = \mu\left(\frac{2}{r} - \frac{1}{a}\right)} \quad \text{(vis-viva)}$$

*Derivation:* energy conservation plus the definition of $a$ via the orbit
solution (Section 6.3). *Dimensional check:* $\mu/r$ has units
(m³ s⁻²)(m⁻¹)=m² s⁻². ✓ *Validity:* any Keplerian conic; exact in
Newtonian two-body mechanics. *Applications:* speed at any point of an orbit
from $r$ and $a$ alone; spacecraft burn planning.

**Worked example — Earth at perihelion and aphelion.**
$\mu_\odot = 1.32712440018\times10^{20}$ m³ s⁻². Earth: $a=1.496\times10^{11}$ m,
$e=0.0167$, $r_p = a(1-e)=1.471\times10^{11}$ m, $r_a=a(1+e)=1.521\times10^{11}$ m.

- At perihelion: $v_p^2 = \mu(2/r_p - 1/a) = 1.32712\times10^{20}\times
  (2/1.471\times10^{11} - 1/1.496\times10^{11}) = 1.32712\times10^{20}\times
  (1.3596\times10^{-11} - 6.6845\times10^{-12}) = 1.32712\times10^{20}\times
  6.9115\times10^{-12} = 9.171\times10^8$ m² s⁻², so $v_p \approx 30.3$ km/s.
- At aphelion: $v_a = v_p r_p/r_a \approx 29.3$ km/s (angular-momentum
  conservation $v\,r\,\sin(\text{flight-path angle}) = h$; at apsides the
  flight-path angle is zero, so $v r = h$ exactly). ✓ Consistent with the
  observed ~30.3/29.3 km/s seasonal variation.

### 6.3 Orbit equation and conic sections

Using polar coordinates centered on the focus, define $u=1/r$. The
transverse equation of motion gives Binet's equation:

$$\frac{d^2 u}{d\theta^2} + u = \frac{\mu}{h^2}.$$

Solution: $u = \mu/h^2\,[1 + e\cos(\theta-\omega)]$, i.e.

$$\boxed{r = \frac{p}{1+e\cos\nu}},\qquad p = h^2/\mu = a(1-e^2)}$$

where $\nu$ is the true anomaly measured from periapsis and $p$ the
semi-latus rectum. The constant $e$ (eccentricity, dimensionless) and
orientation angle are fixed by initial conditions.

*Conic classification by energy:* $e<1$ ellipse (bound, $\varepsilon<0$);
$e=1$ parabola ($\varepsilon=0$); $e>1$ hyperbola ($\varepsilon>0$);
$e=0$ circle. Escape speed follows from $\varepsilon=0$:

$$v_\infty\text{-related: } v_{esc} = \sqrt{\frac{2\mu}{r}} \quad \text{at radius } r,$$
and for hyperbolic approach, $v_\infty = \sqrt{\mu/a}$ with $a<0$ for
hyperbolas (using the signed convention).

**Dimensional check:** $p$ and $r$ in m; $e$ dimensionless; $\mu/h^2$ has
units (m³s⁻²)/(m⁴s⁻²)=m⁻¹. ✓

### 6.4 Kepler's laws as theorems

1. *Elliptical orbits:* derived above — a conic with the central mass at a
   focus.
2. *Equal areas:* $dA/dt = \tfrac12 r^2\dot\theta = h/2$ = const, since
   torque vanishes. Speed varies inversely with distance.
3. *Period–semi-major axis law:* integrating $dt = (r^2/h)\,d\theta$ over a
   full orbit gives

$$P^2 = \frac{4\pi^2}{\mu}\,a^3 \qquad \text{(Kepler's third law)}$$

independent of $e$ and of the orbiting body's mass (to Newtonian accuracy).

**Worked example — Earth's period.** $a=1.496\times10^{11}$ m,
$\mu_\odot=1.32712\times10^{20}$ m³ s⁻²:
$P = 2\pi\sqrt{a^3/\mu} = 2\pi\sqrt{(1.496\times10^{11})^3/1.32712\times10^{20}}
= 2\pi\sqrt{3.349\times10^{33}/1.32712\times10^{20}} = 2\pi\sqrt{2.5239\times10^{13}}
= 2\pi\times5.024\times10^6 \approx 3.156\times10^7$ s ≈ 365.3 d. ✓

### 6.5 Apsidal motion and radial motion

The apsides (periapsis/apoapsis) are the points where $\dot r=0$. From
$\dot r = (\mu/h) e\sin\nu$ (derived by differentiating the orbit equation),
$\dot r=0$ at $\nu=0,\pi$, confirming apsides at the major-axis ends.
Radial oscillation frequency equals orbital frequency for Keplerian orbits
(degeneracy), which is why closed ellipses result — a fact that fails for
any deviation from $1/r$ and produces precession (e.g., Mercury's
relativistic perihelion advance, 43″/century, confirmed by Le Verrier's
analysis and Einstein 1915).

## 7. Physical Mechanisms

- **Central-force integrability:** the $1/r$ potential admits two conserved
  vector quantities — angular momentum $\mathbf{h}$ and the Laplace–Runge–Lenz
  vector $\mathbf{e}$ (eccentricity vector):

$$\mathbf{e} = \frac{\dot{\mathbf{r}}\times\mathbf{h}}{\mu} - \hat{\mathbf{r}}$$

pointing from focus to periapsis, $|\mathbf{e}|=e$. Its conservation is the
algebraic root of orbit closure; see treatise 69's extensions and
  treatise 86 for breakdowns.
- **Frame indifference:** the orbit shape depends only on $r$, $v$, and the
  flight-path angle through the energy and angular-momentum integrals; any
  perturbation that changes them slowly produces osculating-element drift.

## 8. Classification Systems

By $(\varepsilon, e)$: bound ($\varepsilon<0$): $e<1$ ellipse, $e=0$ circle;
parabolic $\varepsilon=0,e=1$; hyperbolic $\varepsilon>0,e>1$. By
semi-major axis sign: $a>0$ ellipse, $a\to\pm\infty$ parabola,
$a<0$ hyperbola. By orbit type in celestial mechanics: orbiting body
(moon, planet, comet, spacecraft, star).

## 9. Observational Evidence

Planetary positions fit Keplerian two-body orbits to within perturbation
levels (~arcminutes for Jupiter over a century; see treatise 74). Binary
stars, exoplanets, and asteroid orbits are routinely fit with two-body plus
perturbation models. Spacecraft trajectories (Voyager, New Horizons) are
patched-conic two-body arcs; residuals are perturbation-driven and tiny.
Evidence label: MULTI-OBSERVATION SUPPORTED for the Newtonian model;
relativistic corrections DIRECTLY OBSERVED (Mercury perihelion precession;
Pulsar timing).

## 10. Instrumentation and Measurement

Astrometry (positions over time) → angular elements; Doppler/radial
velocity + astrometry → full three-dimensional orbit (mass function,
inclination); photometry → eclipse timing for eclipsing binaries. Spacecraft
tracking (DSN ranging, Doppler) yields meter-level orbit determination for
interplanetary probes.

## 11. Theoretical Models

- Pure two-body (this treatise).
- Patched conics: sequence of two-body arcs at planetary sphere-of-influence
  boundaries — standard for mission design.
- Osculating vs. mean elements: osculating elements include instantaneous
  perturbations; mean elements are averaged (see treatise 74).

## 12. Important Discoveries

Kepler's laws from Tycho Brahe's data (1609–1619); Newton's derivation
(1687); Halley's comet return prediction (1705, verified 1758); Bessel's
stellar parallax (1838) confirming heliocentric orbital scale; discovery of
binary stars (Herschel, 1800s) proving gravity operates beyond the Sun.

## 13. Major Scientific Contributors

Kepler, Newton, Halley, Euler, Lagrange, Laplace, Gauss, Bessel, Battin,
Szebehely (restricted problem), Bate–Mueller–White (modern astrodynamics).

## 14. Important Objects and Systems

Sun–planets; Sun–Earth–Moon (hierarchical); visual binaries; exoplanet
host–planet pairs; spacecraft–planet flybys; pulsar–white-dwarf binaries
(precursors of relativistic regime).

## 15. Representative Case Studies

1. **Halley's comet (1P/Halley):** $a\approx17.8$ AU, $e\approx0.967$,
   $P\approx75.3$ yr; Newtonian prediction of 1758 return confirmed Kepler
   III applied to a comet.
2. **Voyager gravity assists:** energy transfer computed exactly via
   patched-conic two-body hyperbolic flybys; $\Delta v$ from planet's orbital
   motion via vector addition of planet velocity and hyperbolic excess
   velocity $\mathbf{v}_\infty$.
3. **PSR B1913+16-type binaries:** two-body plus post-Newtonian corrections;
   orbital decay measured via timing (Nobel 1993, Hulse & Taylor).

## 16. Current Research

High-precision orbit determination for Gaia astrometry; TESS/K2 exoplanet
orbit fitting; laser ranging to the Moon/LAGEOS constraining two-body plus
gravitomagnetic terms; orbit determination for Gaia and future Roman Space
Telescope microlensing events.

## 17. Competing Theories

None within Newtonian regime — the two-body problem is exactly solved.
At relativistic strengths, general relativity replaces the $1/r$ potential
(see treatise 86). Modified-gravity proposals (MOND, etc.) are tested
primarily at galactic scales (see treatise 85), not two-body Solar System
scales where GR is confirmed.

## 18. Uncertainties and Limitations

Point-mass assumption fails for extended bodies at close range (tidal and
finite-size terms); instantaneous gravity fails at relativistic speeds;
the Solar System barycenter itself drifts (galactic acceleration,
see treatise 85). Solar oblateness $J_2$ causes measurable nodal regression
and apsidal precession — treated as perturbation (treatise 74).

## 19. Unsolved Problems

None for the isolated two-body problem; open problems concern applying it
consistently within N-body systems (treatise 71) and under radiation or
non-gravitational forces.

## 20. Interdisciplinary Relationships

Celestial mechanics, astrodynamics, orbital determination (astrometry,
geodesy), spacecraft guidance/navigation/control, binary-star astrophysics,
planetary defense (impact prediction requires precise two-body propagation
plus perturbations).

## 21. Future Directions

Relativistic two-body dynamics for LISA extreme-mass-ratio inspirals;
two-body plus effective-one-body waveform models for compact binaries;
precision tests of the equivalence principle via lunar laser ranging.

## 22. Synthesis

The two-body problem is celestial mechanics' solved core: six parameters
($a,e,i,\Omega,\omega,M_0$) specify any Keplerian orbit, and three conserved
quantities (energy, angular momentum, LRL vector) guarantee closed conics.
Every more complex phenomenon — resonances, chaos, migration — is built on
top of small deviations from this integrable base.

## A.1 The three integrals

The two-body problem has three independent conserved quantities beyond
energy:

1. **Angular momentum** $\mathbf h = \mathbf r\times\mathbf v$ — fixes
   the orbital plane and gives Kepler's second law.
2. **Laplace–Runge–Lenz vector** $\mathbf e = (\mathbf v\times\mathbf h)/
   \mu - \hat{\mathbf r}$ — points to periapsis, magnitude = eccentricity.
3. **Energy** $\varepsilon = \frac12v^2 - \mu/r$ — fixes the conic type.

Together with the initial conditions these determine the orbit
completely. The existence of the LRL vector is special to the
inverse-square force — it is the "hidden symmetry" of the Kepler
problem (related to the $SO(4)$ symmetry of the Coulomb problem in
quantum mechanics).

## A.2 Derivation of LRL conservation

Differentiate $\mathbf e$ along the trajectory:

$$\dot{\mathbf e} = \frac{d}{dt}\Bigl[\frac{\mathbf v\times\mathbf h}{\mu}
- \hat{\mathbf r}\Bigr]
= \frac{\dot{\mathbf v}\times\mathbf h}{\mu}
- \frac{d}{dt}\Bigl(\frac{\mathbf r}{r}\Bigr).$$

Using $\dot{\mathbf v} = -\mu\mathbf r/r^3$ and $\mathbf h = \mathbf r
\times \mathbf v$ constant:

$$\frac{\dot{\mathbf v}\times\mathbf h}{\mu}
= \frac{-\mu\mathbf r/r^3 \times (\mathbf r\times\mathbf v)}{\mu}
= -\frac{(\mathbf r\cdot\mathbf v)\mathbf r - r^2\mathbf v}{r^3},$$

and

$$\frac{d}{dt}\Bigl(\frac{\mathbf r}{r}\Bigr)
= \frac{\mathbf v}{r} - \frac{(\mathbf r\cdot\mathbf v)\mathbf r}{r^3}.$$

Subtracting shows $\dot{\mathbf e}=0$ — the LRL vector is conserved.
This is the only central-force problem (besides harmonic oscillator)
with a third conserved vector.

## A.3 Hodograph: velocity space picture

The **hodograph** is the curve traced by the velocity vector tip.
For Keplerian motion, the hodograph is a *circle* centered at
$\mathbf v_c = \hat{\mathbf z}\times\mathbf e_{LRL}v_c$-type offset
from origin — a beautiful geometric fact: all Kepler orbits have
circular hodographs. The circle's radius is $\mu/h$ and its center
distance from origin is $\mu e/h$. This provides an alternative
derivation of orbital mechanics and explains why velocity direction
changes uniformly in a sense.

======================================================================
APPENDIX B — ENERGY CLASSIFICATION AND CONIC PROPERTIES
======================================================================

## B.1 Energy → conic

$\varepsilon = \frac12v^2 - \mu/r$ determines the orbit:

- $\varepsilon < 0$: bound, $a>0$, ellipse ($e<1$), closed orbit.
- $\varepsilon = 0$: parabolic, $a\to\infty$, $e=1$, marginally bound.
- $\varepsilon > 0$: hyperbolic, $a<0$, $e>1$, unbound.

The escape condition $\varepsilon=0$ gives $v_{esc} = \sqrt{2\mu/r}$
— the same as circular speed times $\sqrt{2}$.

## B.2 Conic parameter relations

For all conics, $p = h^2/\mu = a(1-e^2)$ (with signed $a$). The
semi-latus rectum $p$ is the distance from focus to orbit at
$\nu=90°$. For hyperbolas ($e>1$), $p<0$ in the standard convention
but $|p|$ gives the geometric size.

## B.3 Turning points and radial motion

The radial equation $\dot r = \pm\sqrt{2(\varepsilon + \mu/r) - h^2/r^2}$
has turning points where $\dot r=0$: periapsis and apoapsis for
ellipses, only periapsis for parabolas/hyperbolas. The effective
potential $V_{eff} = h^2/(2r^2) - \mu/r$ has a minimum at
$r = h^2/\mu = p$ — circular orbits sit at the potential minimum.

======================================================================
APPENDIX C — WORKED ORBITAL TRANSFERS
======================================================================

## C.1 Hohmann transfer details

For a Hohmann transfer between circular orbits of radii $r_1 < r_2$:

- Transfer ellipse: $a_t = (r_1+r_2)/2$.
- Departure: $\Delta v_1 = v_{t1} - v_{c1}$ where
  $v_{t1} = \sqrt{\mu(2/r_1 - 1/a_t)}$, $v_{c1}=\sqrt{\mu/r_1}$.
- Arrival: $\Delta v_2 = v_{c2} - v_{t2}$ where
  $v_{t2}=\sqrt{\mu(2/r_2-1/a_t)}$, $v_{c2}=\sqrt{\mu/r_2}$.
- Time: $\Delta t = \pi\sqrt{a_t^3/\mu}$ (half period).

**Worked example**: LEO ($r_1=6771$ km) to GEO ($r_2=42,164$ km).
$a_t=24,468$ km. $v_{c1}=7.67$ km/s, $v_{t1}=\sqrt{3.986\times10^5
(2/6771 - 1/24468)}=\sqrt{3.986\times10^5(2.953\times10^{-4} -
4.087\times10^{-5})}=\sqrt{3.986\times10^5\times2.544\times10^{-4}}
=\sqrt{101.4}=10.07$ km/s. $\Delta v_1=2.40$ km/s.
$v_{c2}=3.07$ km/s, $v_{t2}=\sqrt{3.986\times10^5(2/42164 - 1/24468)}
=\sqrt{3.986\times10^5(4.743\times10^{-5}-4.087\times10^{-5})}
=\sqrt{3.986\times10^5\times6.56\times10^{-6}}=\sqrt{2.614}=1.617$
km/s. $\Delta v_2=1.46$ km/s. Total $\Delta v=3.86$ km/s, time
$=\pi\sqrt{24468^3/3.986\times10^5}=\pi\sqrt{1.464\times10^{13}/
3.986\times10^5}=\pi\sqrt{3.672\times10^7}=\pi\times6059=19,034$ s
≈ **5.3 hours** — the standard LEO→GEO transfer time.

## C.2 Bi-elliptic transfer

For very large radius ratios ($r_2/r_1 > 11.94$), a bi-elliptic
transfer can beat Hohmann:

1. Burn 1 at $r_1$ to enter ellipse with apoapsis $r_b \gg r_2$.
2. At apoapsis $r_b$, circularize to orbit of radius $r_b$.
3. Burn at $r_b$ to enter ellipse with periapsis $r_2$.
4. Circularize at $r_2$.

Total $\Delta v$ can be less than Hohmann for $r_2/r_1 > 11.94$,
but trip time is much longer (months to years). The crossover is
theoretically derived by comparing total $\Delta v$ expressions.

## C.3 Patched-conic gravity assist

For planetary encounters, the patched-conic approximation treats
each body-dominated arc as two-body. At a planet's sphere of
influence (SOI), the spacecraft transitions between heliocentric
and planetocentric frames. The gravity assist changes $v_\infty$ by
rotating it through the turning angle $\delta$ without changing
magnitude — the basis of Voyager's Grand Tour.

**Worked example**: Voyager 2 at Jupiter, $v_\infty\approx13$ km/s
(heliocentric), Jupiter $\mu_J=1.267\times10^8$ km³/s². Flyby at
$r_p\approx4R_J=286,000$ km. The turning angle
$\delta = 2\arcsin(1/e)$ with $e = 1 + r_pv_\infty^2/\mu_J$-ish...
for a hyperbolic flyby $e = 1 + b v_\infty^2/\mu$. With $b\approx r_p$
(periapsis ≈ impact parameter for large $e$): $e = 1 + 2.86\times10^5
\times169/1.267\times10^8 = 1 + 0.381 = 1.381$. $\delta = 2\arcsin
(1/1.381) = 2\times46.6° = 93°$ — a ~90° turn redirected Voyager
toward Saturn. This is the classic gravity-assist geometry.

======================================================================
APPENDIX D — RELATIVE MOTION AND THE RESTRICTED PROBLEM
======================================================================

## D.1 Two-body relative motion

For two bodies orbiting a common center, the relative coordinate
$\mathbf r = \mathbf r_1 - \mathbf r_2$ obeys the same two-body
equation with $\mu = G(m_1+m_2)$. This is exact — no approximation.
For formation flying or rendezvous, the relative motion can be
linearized (Clohessy–Wiltshire equations for circular orbits) or
analyzed via the same conic geometry.

## D.2 Clohessy–Wiltshire equations

For a chief spacecraft in circular orbit and a deputy nearby,
linearizing the relative equations gives (in LVLH frame):

$$\ddot x - 2n\dot y - 3n^2x = 0,\quad
\ddot y + 2n\dot x = 0,\quad
\ddot z + n^2z = 0,$$

with solutions: in-plane motion is a combination of drift (along-track),
eccentricity-vector rotation, and a $2\times$ orbital-frequency
oscillation; out-of-plane is simple harmonic at $n$. These equations
underlie formation-flying design (ISS visiting vehicles, satellite
constellations) and are exact only for circular chief orbits.

## D.3 Sphere of influence and patched conics

The SOI radius where a planet's gravity dominates over the Sun's
tidal field is approximately

$$r_{SOI} \approx a_p\Bigl(\frac{m_p}{M_\odot}\Bigr)^{2/5}$$

(for circular planet orbit). For Earth: $r_{SOI}\approx1.5\times10^6$
km (~0.01 AU); for Jupiter ~$5.3\times10^7$ km (~0.35 AU). Within the
SOI, planetocentric two-body applies; outside, heliocentric. Patched
conics join these at SOI crossings — accurate to ~percent for mission
design, refined by full N-body propagation for operations.

======================================================================
APPENDIX E — APPLICATIONS AND EXTENSIONS
======================================================================

## E.1 Orbital mechanics of natural satellites

The Moon's orbit is perturbed by Earth's $J_2$ and solar tides, but
the two-body framework gives the baseline: $a=384,400$ km,
$e=0.0549$, $P=27.32$ d. Tidal evolution (see
`tidal_forces_and_evolution.md`) slowly changes $a$ — the two-body
solution is the zeroth-order approximation.

## E.2 Binary star orbits

Visual binaries follow Keplerian relative orbits; spectroscopic
binaries give $a\sin i$ and mass functions. The two-body reduction
is exact for isolated binaries; perturbations from cluster tides or
third companions modify the elements over time.

## E.3 Spacecraft mission design

Every interplanetary mission uses patched-conic two-body arcs:
launch → Earth escape → heliocentric transfer → planet capture →
surface/atmospheric entry. The two-body problem provides the
mathematical backbone; perturbations and non-gravitational forces
are corrections.

## E.4 Exoplanet dynamics

For single-planet systems, the two-body problem gives the baseline
orbit; additional planets, stellar oblateness, and tidal effects
perturb it. The two-body solution is the reference frame for
exoplanet characterization.

## E.5 Limitations

The two-body problem fails when: (i) third bodies are significant
(asteroid belt, satellite systems); (ii) non-gravitational forces
matter (drag, radiation pressure, thrust); (iii) relativistic effects
are important (compact binaries, Mercury's precession); (iv) the
bodies are extended and tides matter (Earth-Moon, star-planet).
These cases require the perturbation theory, N-body methods, or
relativistic corrections developed in the other treatises.

======================================================================
APPENDIX F — COMPREHENSIVE WORKED EXAMPLES
======================================================================

## F.1 Escape trajectory from Earth

A spacecraft launches from Earth's surface with $v_0 = 12$ km/s at
$45°$ elevation. Energy: $\varepsilon = \frac12v_0^2 - \mu/R
= \frac12(144) - 62.5 = 72 - 62.5 = 9.5$ km²/s² > 0 — hyperbolic.
At infinity, $v_\infty = \sqrt{2\varepsilon} = \sqrt{19} = 4.36$ km/s.
Eccentricity: $h = Rv_0\sin45° = 6371\times12\times0.707 = 54,026$
km²/s; $e = \sqrt{1 + 2\varepsilon h^2/\mu^2} =
\sqrt{1 + 2\times9.5\times(5.4\times10^4)^2/(3.986\times10^5)^2}
=\sqrt{1+19\times2.92\times10^9/1.589\times10^{11}}
=\sqrt{1+0.349}=1.16$.

Turning angle $\delta = 2\arcsin(1/e) = 2\arcsin(0.862) = 2\times59.6°
= 119°$ — the spacecraft's asymptotic direction differs from its
launch direction by ~119°. This illustrates how launch geometry
affects escape direction.

## F.2 Geostationary orbit insertion

GEO insertion requires matching $v_c = \sqrt{\mu/r} = 3.07$ km/s at
$r=42,164$ km. A transfer from LEO via GTO (geostationary transfer
orbit, $e\approx0.73$) arrives at apogee with $v_{t2}=1.62$ km/s;
the circularization burn is $\Delta v = 3.07 - 1.62 = 1.45$ km/s,
typically done with a liquid apogee engine. The total mission $\Delta v$
from LEO: launch to LEO (~9.4 km/s including losses) + transfer burn
(2.4 km/s) + circularization (1.45 km/s) ≈ 13.2 km/s — the budget for
GEO comsats.

## F.3 Lunar orbit insertion

Apollo's translunar injection placed the spacecraft on a lunar
transfer orbit with $v_\infty\approx0.8$ km/s relative to the Moon.
Lunar orbit insertion burn (~0.9 km/s) circularized at ~110 km
altitude. The patched-conic calculation: Earth departure → SOI exit
→ lunar SOI entry → perilune burn. Each arc is a two-body problem;
the $v_\infty$ values connect them.

## F.4 Relative motion for rendezvous

For two spacecraft in nearby orbits, the relative motion can be
analyzed via the Clohessy–Wiltshire equations (Appendix D.2). A
depot at $x=0$ (along-track offset) drifts at rate $-3nx/2$ relative
to chief; to rendezvous, the deputy must cancel this drift with
small maneuvers. The "along-track drift" is the dominant term for
near-circular orbits.

## F.5 Orbital energy as mission currency

The specific orbital energy $\varepsilon = -\mu/(2a)$ is conserved
along a Keplerian arc; impulsive burns change it by $\Delta\varepsilon
= \mathbf v\cdot\Delta\mathbf v + \frac12|\Delta\mathbf v|^2$.
For small burns tangential to velocity, $\Delta\varepsilon\approx
v\Delta v$ — the basis of the "delta-v as fuel" accounting in mission
design. Oberth effect: burns at periapsis are more efficient because
$v$ is higher — a $\Delta v$ at periapsis changes energy more than
the same $\Delta v$ at apoapsis.

======================================================================
APPENDIX G — MATHEMATICAL STRUCTURE AND SPECIAL CASES
======================================================================

## G.1 The eccentricity vector as orbit fingerprint

The LRL vector $\mathbf e$ encodes both magnitude ($e$) and direction
(periapsis). For a given energy and angular momentum, $\mathbf e$ is
the only remaining freedom — its two components (in the orbit plane)
parametrize the orbit's orientation. This is why the Laplace vector
is sometimes called the "eccentricity vector" and is central to
orbit determination.

## G.2 Circular and equatorial limits

- **Circular** ($e=0$): $\mathbf e=0$, periapsis undefined; use
  true longitude or argument of latitude as the angular variable.
  Energy $\varepsilon=-\mu/(2a)$, speed constant $v=\sqrt{\mu/a}$.
- **Equatorial** ($i=0$): node undefined; orbit lies in reference
  plane, simplifying the geometry.
- **Polar** ($i=90°$): node still defined but orbit passes over poles;
  ground tracks are meridional.

## G.3 Radial (degenerate) orbits

For $h=0$ (zero angular momentum), the orbit degenerates to a
straight line: infall for $\varepsilon<0$, escape for $\varepsilon>0$.
The "orbit" is a degenerate ellipse with $e=1$ and $a$ finite —
free-fall trajectories. These are the basis of radial trajectories
in some mission concepts (e.g., Mercury orbiter concepts).

## G.4 Parabolic boundary

The parabolic case $\varepsilon=0$ is the separatrix between bound
and unbound motion. Barker's equation replaces Kepler's for timing.
Comets on near-parabolic orbits ($e=0.999$–$1.001$) are the classic
example — their dynamics are exquisitely sensitive to small
perturbations because they sit near the separatrix.

======================================================================
APPENDIX H — QUICK-REFERENCE TABLES
======================================================================

## H.1 Conic properties

| Property | Ellipse ($e<1$) | Parabola ($e=1$) | Hyperbola ($e>1$) |
|---|---|---|---|
| Energy $\varepsilon$ | $<0$ | $=0$ | $>0$ |
| Semi-major $a$ | $>0$ | $\infty$ | $<0$ |
| Period $P$ | $2\pi\sqrt{a^3/\mu}$ | $\infty$ | — |
| Apogee | $a(1+e)$ | — | — |
| Periapsis | $a(1-e)$ | $p/2$ | $a(1-e)$ |
| Speed at $r$ | $v_{esc}\sqrt{1-r/(2a)}$... | $\sqrt{2\mu/r}$ | $v_{esc}\sqrt{1+r/(2|a|)}$ |
| Fate | bound | marginally unbound | escapes to $v_\infty$ |

## H.2 Useful formulas

- Vis-viva: $v^2 = \mu(2/r - 1/a)$
- Escape: $v_{esc} = \sqrt{2\mu/r}$
- Circular: $v_c = \sqrt{\mu/r}$
- Period: $P = 2\pi\sqrt{a^3/\mu}$
- Angular momentum: $h = 
v\sin\gamma = \sqrt{\mu a(1-e^2)}$
- Energy: $\varepsilon = -\mu/(2a)$
- Eccentricity: $e = \sqrt{1 + 2\varepsilon h^2/\mu^2}$
- Turning angle: $\delta = 2\arcsin(1/e)$ (hyperbolic)

## H.3 Common mission-design formulas

- **Hohmann $\Delta v$**: $\Delta v_1 = \sqrt{\mu/r_1}(\sqrt{2r_2/(r_1+r_2)}-1)$,
  $\Delta v_2 = \sqrt{\mu/r_2}(1-\sqrt{2r_1/(r_1+r_2)})$.
- **Sphere of influence**: $r_{SOI} \approx a_p(m_p/M)^{2/5}$.
- **Gravity-assist turning**: $\delta = 2\arcsin(1/e)$ with
  $e = 1 + b v_\infty^2/\mu_p$.
- **Patched-conic error**: typically ~1–5% of $v_\infty$ for planetary
  encounters; refined by full N-body propagation.
- **Oberth effect**: burn at periapsis gives $\Delta\varepsilon \approx
  v_p\Delta v$ vs. $v_a\Delta v$ at apoapsis — ratio $(1+e)/(1-e)$.

## H.4 Validity and extensions summary

The two-body problem is exact for isolated Newtonian point masses.
Extensions: perturbation theory for third bodies (see
`perturbation_theory.md`), N-body for clusters (see
`n_body_dynamics.md`), restricted three-body for planet+moon+test
particle (see `restricted_three_body_problem.md`), and general
relativity for strong fields (see `relativistic_orbital_dynamics.md`).
The two-body solution is the foundation — every other model is a
correction or generalization.

## H.5 Physical interpretation of the constants

- **$\mu$**: sets the timescale and energy scale; $\mu = G(m_1+m_2)$
  for the relative problem. Larger $\mu$ → faster orbits, deeper
  potential.
- **$a$**: sets the orbit size and period; $P\propto a^{3/2}$.
  Energy $\varepsilon=-\mu/(2a)$ depends only on $a$.
- **$e$**: sets the orbit shape; $e=0$ circle, $e\to1$ near-parabolic,
  $e>1$ hyperbolic.
- **$\mathbf h$ direction**: sets the orbital plane; magnitude $h$
  sets the angular momentum and thus the "width" of the orbit.
- **$\mathbf e$ direction**: sets periapsis location; for $e=0$ this
  direction is undefined.

These six quantities (a, e, i, Ω, ω, M₀ or T₀) are the complete
specification — the same elements used throughout celestial mechanics.
Understanding their physical meaning is the key to intuition about
orbital motion.
## 23. Bibliography

**Books:** Newton, *Principia* (1687); Whittaker, *A Treatise on the
Analytical Dynamics of Particles and Rigid Bodies* (1904/1937); Szebehely,
*Theory of Orbits* (1967); Bate, Mueller & White, *Fundamentals of
Astrodynamics* (1971, Dover); Murray & Dermott, *Solar System Dynamics*
(1999); Roy, *Orbital Motion* (4th ed., 2005).

**Original papers:** Kepler, *Astronomia Nova* (1609) and *Harmonices
Mundi* (1619); Lagrange, *Mécanique Analytique* (1788); Laplace,
*Mécanique Céleste* (1799–1825).

**Reviews/data:** JPL Horizons orbital elements documentation; Gaia DR3
orbital solutions.

## 24. Glossary

- **Vis-viva:** $v^2=\mu(2/r-1/a)$, "the living force" relation.
- **Semi-latus rectum $p$:** $p=a(1-e^2)=h^2/\mu$.
- **LRL vector:** conserved eccentricity vector fixing periapsis direction.
- **Osculating orbit:** instantaneous Keplerian orbit tangent to the true path.
- **Patched conic:** mission-design approximation chaining two-body arcs.

## 25. Equation and Symbol Index

$\ddot{\mathbf r}=-\mu\mathbf r/r^3$; $\varepsilon=\frac12v^2-\mu/r$;
$v^2=\mu(2/r-1/a)$; $r=p/(1+e\cos\nu)$; $P^2=4\pi^2a^3/\mu$;
$v_{esc}=\sqrt{2\mu/r}$; $h=r^2\dot\theta$; $\mu=G(m_1+m_2)$;
$\mathbf e=(\dot{\mathbf r}\times\mathbf h)/\mu-\hat{\mathbf r}$.

## 26. Suggested Further Study

Murray & Dermott ch. 2; Bate–Mueller–White chs. 4–6; Danby, *Fundamentals
of Celestial Mechanics* ch. 2; numerical orbit propagation with REBOUND or
poliastro.

======================================================================
APPENDIX A — CONSERVED QUANTITIES AND THE LRL VECTOR
======================================================================

