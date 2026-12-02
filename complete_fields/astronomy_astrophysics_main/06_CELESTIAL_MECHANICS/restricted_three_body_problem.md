---
domain_id: AA-CM-077
title: The Restricted Three-Body Problem
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: celestial_mechanics_specialist
evidence_labels: [THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/06_CELESTIAL_MECHANICS/restricted_three_body_problem.md
document_type: document
last_reviewed: 2026-11-24
---

# The Restricted Three-Body Problem








## Abstract

The restricted three-body problem (RTBP) is the Newtonian three-body
problem with one mass taken to be a test particle: two massive primaries
move on prescribed Keplerian orbits, and a massless third body moves under
their combined gravity. In the circular case (CR3BP) the primaries rotate
uniformly and the system admits the Jacobi integral; in the elliptic case
(ER3BP) the primaries' separation oscillates and the Jacobi integral is
lost. This treatise develops the equations of motion in canonical units,
the Jacobi constant and zero-velocity curves, the classification of motion
by energy, periodic and quasi-periodic orbits, Hill's lunar problem as the
lunar limit, invariant manifolds of the libration-point orbits, and the
modern applications to spacecraft mission design and exoplanet dynamics.
Worked examples treat the Earth–Moon system, the Sun–Earth L1/L2 halo
orbits used by SOHO and JWST, and the stability of circumbinary planets.

**Keywords:** restricted three-body problem, circular restricted three-body
problem, Jacobi constant, zero-velocity curves, Hill's lunar problem,
canonical units, libration points, invariant manifolds, halo orbits.

## 1. Definition and Scope

The RTBP considers three bodies where $m_1 \gg m_2 \gg m_3\approx0$ (or
$m_3$ small enough that its gravitational effect on the primaries is
negligible). The two primaries execute a two-body Keplerian orbit; the
massless particle moves in their time-dependent potential. Variants:

- **Circular RTBP (CR3BP):** primaries on circular orbits, constant
  separation — autonomous in the rotating frame.
- **Elliptic RTBP (ER3BP):** primaries on Keplerian ellipses — non-
  autonomous, Jacobi integral broken.
- **Hill's lunar problem:** lunar limit $m_2/m_1\to0$ with rescaled
  coordinates — governs satellite motion near a planet.
- **Planar vs. spatial:** 2D or 3D motion of the particle.

This treatise assumes Newtonian gravity; relativistic corrections are in
treatise 86. It complements treatises 69 (two-body), 70 (full three-body),
76 (Hamiltonian formulation), and 78 (Lagrange points in detail).

## 2. Historical Origins

Euler (1760s) and Lagrange (1772) discovered the collinear and equilateral
central configurations — the five Lagrange points. Jacobi (1836) introduced
the integral now bearing his name in the rotating frame, proving the
non-existence of a general analytic solution while providing the key
constraint. Poincaré (1890) analyzed periodic orbits in the planar problem
and discovered the homoclinic intersections that make the problem chaotic.
Strömgren, Wintner, and later Moulton mapped periodic orbits in the 1930s;
Breakwell & Brown (1979) and Howell (1984) revived interest for spacecraft
mission design; Simó, Gómez, and collaborators (1980s–2000s) developed the
invariant-manifold theory of libration-point orbits.

## 3. Development of Understanding

- **1772–1836:** Lagrange's central configurations; Jacobi's integral and
  impossibility of general solution.
- **1890–1912:** Poincaré's periodic orbits, homoclinic chaos, and the
  three-body problem as the archetype of non-integrable Hamiltonian
  systems.
- **1930s–1950s:** Systematic families of periodic orbits (Strömgren,
  Wintner, Moulton); Hill's lunar problem formulation.
- **1960s–1980s:** Spacecraft applications — halo orbits, invariant
  manifolds, low-energy transfers (Conley, McGehee, Farquhar).
- **1980s–present:** Exoplanet applications — circumbinary planets,
  P-type vs. S-type orbits, stability criteria.

## 4. Fundamental Physical Principles

1. Newtonian gravity between all pairs; primaries on fixed Keplerian
   orbits.
2. Test-particle approximation: $m_3\to0$, so back-reaction on primaries
   is zero.
3. Rotating frame: uniform rotation with angular velocity $\mathbf n$ of
   the primaries' relative orbit.
4. Jacobi integral (CR3BP): conserved Hamiltonian in rotating frame.
5. Zero-velocity curves: boundaries where kinetic energy vanishes,
  delimiting allowed motion.
6. Central configurations: configurations where the gravitational
   accelerations are proportional to position vectors — the five
   Lagrange points.

## 5. Mathematical Foundations

### 5.1 Equations of motion

Let the primaries have masses $m_1,m_2$ at positions $\mathbf r_1,\mathbf r_2$
in an inertial frame, with $\mu_1=Gm_1$, $\mu_2=Gm_2$, and mass parameter
$\mu = m_2/(m_1+m_2)$. In the **canonical (synodic) units**: length unit
$a$ (primaries' separation), time unit $1/n$ where $n=\sqrt{G(m_1+m_2)/a^3}$,
mass unit $m_1+m_2$. Place $m_1$ at $(-\mu,0,0)$ and $m_2$ at $(1-\mu,0,0)$
in the rotating frame. The particle's equations are

$$\ddot x - 2\dot y = \frac{\partial\Omega}{\partial x},\quad
\ddot y + 2\dot x = \frac{\partial\Omega}{\partial y},\quad
\ddot z = \frac{\partial\Omega}{\partial z},$$

with the **effective potential**

$$\Omega = \frac12 n^2(x^2+y^2) + \frac{(1-\mu)n^2}{r_1} + \frac{\mu n^2}{r_2},$$

where $r_1 = \sqrt{(x+\mu)^2+y^2+z^2}$, $r_2 = \sqrt{(x-1+\mu)^2+y^2+z^2}$.
The Coriolis terms $\mp2\dot y,\pm2\dot x$ and the centrifugal term in
$\Omega$ are the non-inertial forces. (In canonical units $n=1$.)

**Dimensional check:** with $n=1$, distances in units of $a$, times in
units of $1/n$, velocities in units of $na$: $\ddot x$ and $2\dot y$ have
units of acceleration×(1/n²)/a = dimensionless consistent with
$\partial\Omega/\partial x$ (units of $n^2 a$ = dimensionless). ✓

### 5.2 The Jacobi constant

Multiply the first equation by $\dot x$, the second by $\dot y$, the third
by $\dot z$, and add:

$$\frac{d}{dt}\left[\frac12(\dot x^2+\dot y^2+\dot z^2) - \Omega\right] = 0.$$

Define the **Jacobi constant**

$$C = 2\Omega - v^2 = n^2(x^2+y^2) + \frac{2(1-\mu)n^2}{r_1} + \frac{2\mu n^2}{r_2} - v^2.$$

In canonical units $C = x^2+y^2 + 2(1-\mu)/r_1 + 2\mu/r_2 - v^2$.
Motion is allowed only where $v^2 \ge 0$, i.e. where $2\Omega \ge C$.
The surfaces $2\Omega = C$ are the **zero-velocity curves**; they bound
the Hill regions accessible to the particle. Larger $C$ ⇒ smaller allowed
region; at very large $C$ only motion near the primaries is possible.

### 5.3 Hill's lunar problem

In the limit $\mu\to0$ with appropriate rescaling (Hill 1878), the CR3BP
about the secondary reduces to Hill's equations near the secondary:

$$\ddot\xi - 2\dot\eta = \frac{\partial U}{\partial\xi},\quad
\ddot\eta + 2\dot\xi = \frac{\partial U}{\partial\eta},\quad
U = \frac{\xi^2+\eta^2}{2} + \frac{1}{\sqrt{\xi^2+\eta^2+\zeta^2}} + \frac{3}{2}\xi^2 - \frac12\zeta^2 - \frac32,$$

where distances are scaled by the **Hill radius**
$r_H = a(m_2/3M)^{1/3}$. Hill's problem governs satellite orbits near a
planet perturbed by the Sun — the foundation of lunar theory and of the
analysis of irregular satellites and small-body dynamics.

**Worked example — Moon's Hill radius.** Earth–Moon system:
$a = 3.844\times10^8$ m, $m_{Moon}/m_{Earth} = 1/81.3$. Hill radius of
the Moon:

$$r_H = a\left(\frac{m_M}{3m_E}\right)^{1/3} = 3.844\times10^8\left(\frac{1}{3\times81.3}\right)^{1/3}
= 3.844\times10^8 \times (4.098\times10^{-3})^{1/3} = 3.844\times10^8 \times 0.1600
= 6.15\times10^7\ \text{m} \approx 61{,}500\ \text{km}.$$

The Moon's distance to Earth is $a$; its Hill sphere extends ~60,000 km —
comparable to geostationary distance, explaining why the Moon can retain
satellites only within ~half its Hill radius (see treatise 79 for Roche
limits and treatise 156 for satellite systems). The Sun's tidal perturbation
at the Moon's orbit is what the Hill approximation captures.

### 5.4 Zero-velocity curves and Hill regions

For a given $C$, the zero-velocity surface $2\Omega(x,y,z) = C$ divides
space into forbidden ($v^2<0$) and allowed ($v^2\ge0$) regions. For
$C > C_{L1}$ (the Jacobi constant at L1), the necks around L1 and L2 are
closed and the particle is trapped either near $m_1$ or near $m_2$ —
no transfer between the two Hill spheres is possible. For
$C_{L2} < C < C_{L1}$ one neck opens, allowing transfer from $m_2$'s
sphere to $m_1$'s through the L1 gateway. For $C < C_{L3}$ all necks are
open and the particle can roam the entire system. This is the geometric
basis of low-energy interplanetary transfers (treatise 78, 83).

**Worked example — Earth–Moon Jacobi constants.** Canonical units:
$\mu = 0.01215$ (Moon/Earth mass ratio 1/81.3). The five Lagrange-point
Jacobi constants are approximately $C_{L1}\approx3.188$, $C_{L2}\approx3.172$,
$C_{L3}\approx3.012$, $C_{L4}=C_{L5}=3-\mu\approx2.988$ (Szebehely 1967).
A spacecraft at Earth–Moon L1 with $C\approx3.19$ is confined to a small
region around L1; lowering $C$ to ~3.17 opens the L2 neck. Halo orbits
exist for $C$ slightly above $C_{L1}$ or $C_{L2}$ and bifurcate from the
planar Lyapunov family.

### 5.5 Periodic orbits and the surface of section

Poincaré's surface-of-section technique reduces the 4D phase space to a
2D map: record $(x,\dot x)$ whenever the trajectory crosses $y=0$ with
$\dot y>0$. Fixed points correspond to periodic orbits; closed curves to
quasi-periodic tori; scattered points to chaos. The five libration-point
families (halo, Lyapunov, vertical, distant retrograde, quasi-halo) are
computed as periodic solutions of the CR3BP equations and their invariant
manifolds guide low-energy transfers.

## 6. Governing Equations

The CR3BP equations in canonical units (with $n=1$):

$$\ddot x - 2\dot y = \Omega_x,\qquad \ddot y + 2\dot x = \Omega_y,\qquad
\ddot z = \Omega_z,$$

$$\Omega = \tfrac12(x^2+y^2) + \frac{1-\mu}{r_1} + \frac{\mu}{r_2},$$

$$C = x^2+y^2 + \frac{2(1-\mu)}{r_1} + \frac{2\mu}{r_2} - (\dot x^2+\dot y^2+\dot z^2).$$

Equilibrium points satisfy $\dot x=\dot y=\ddot x=\ddot y=\ddot z=0$ and
$\Omega_x=\Omega_y=\Omega_z=0$, yielding the five Lagrange points.

**Worked example — Sun–Earth L1 location.** $\mu = 3.0404\times10^{-6}$
(Earth/Sun mass ratio). L1 lies between the primaries at distance
$x_{L1} \approx 1 - (\mu/3)^{1/3}a$ from the barycenter... more precisely,
solving $\Omega_x=0$ on the x-axis gives $x_{L1}\approx0.9900$ in
canonical units, i.e. ~1.5 million km sunward of Earth (SOHO orbits
here). L2 is at $x_{L2}\approx1.0100$ (~1.5 million km anti-sunward;
JWST, Planck). These are standard mission-design values (Szebehely 1967;
Howell et al. 1997).

## 7. Physical Mechanisms

- **Coriolis stabilization:** the Coriolis terms $-2\dot y, +2\dot x$ act
  as a velocity-dependent force that stabilizes the triangular Lagrange
  points L4/L5 for $\mu < \mu_R \approx 0.0385$ (Routh's criterion);
  this is why Jupiter's Trojans exist.
- **Hill-sphere capture:** the zero-velocity necks control which bodies
  can approach the secondary — the geometric origin of capture and
  ejection in planet–moon and planet–planet encounters.
- **Invariant manifolds:** the stable/unstable manifolds of libration-
  point orbits form tubes that transport trajectories between distant
  regions — the basis of low-energy transfers (Conley 1968; McGehee 1969).

## 8. Classification Systems

- By primaries' orbit: circular vs. elliptic.
- By particle dimension: planar vs. spatial.
- By energy (Jacobi constant): trapped vs. transit orbits.
- By periodic orbit family: Lyapunov (planar), halo (spatial bifurcation
  of Lyapunov), vertical, distant retrograde, quasi-halo, invariant
  tori.
- By application: spacecraft trajectory design vs. natural dynamics
  (asteroids, moons, exoplanets).

## 9. Observational Evidence

- **Trojan asteroids** at Jupiter's L4/L5: DIRECTLY OBSERVED (~10,000+
  known; Lucy mission targets).
- **Earth Trojans** (2010 TK7 at L4): DIRECTLY OBSERVED.
- **Mars Trojans** (nine known): DIRECTLY OBSERVED.
- **Neptune Trojans** (2020): DIRECTLY OBSERVED.
- **Spacecraft at libration points:** SOHO at Sun–Earth L1 (1995–),
  ACE, DSCOVR, JWST at Sun–Earth L2 (2021–), ARTEMIS at Earth–Moon L1/L2,
  Chang'e relay satellites — DIRECTLY OBSERVED operational orbits.
- **Circumbinary exoplanets:** Kepler-16b, Kepler-34b etc. orbit the
  binary's barycenter within the circumbinary stable zone — DIRECTLY
  OBSERVED transits.
- **Temporary satellite captures:** Earth's "mini-moons" (e.g., 2020 CD3,
  2022 NX1) temporarily captured by Earth's Hill sphere — DIRECTLY
  OBSERVED, interpreted via RTBP.

## 10. Instrumentation and Measurement

Numerical integration of the CR3BP equations (REBOUND, custom
integrators); orbit determination from astrometry (Gaia DR3 for Trojans
and NEAs); spacecraft tracking (DSN ranging/Doppler for halo orbits);
photometric transit surveys (Kepler, TESS) for circumbinary planets;
libration-point halo-orbit determination via radio tracking.

## 11. Theoretical Models

- **CR3BP:** autonomous rotating frame; Jacobi integral; five
  equilibrium points; periodic orbit families; invariant manifolds.
- **ER3BP:** periodically forced system; no Jacobi integral; resonance
  overlap enhanced by eccentricity forcing.
- **Hill's lunar problem:** local approximation near secondary; governs
  irregular satellite stability and planetary-ring dynamics.
- **Patched-conic CR3BP:** mission design chains multiple CR3BP arcs
  with impulsive maneuvers.
- **Elliptic restricted three-body with oblateness:** adds $J_2$ terms;
  used for precision lunar and planetary satellite work.

## 12. Important Discoveries

- Lagrange's five equilibrium points (1772).
- Jacobi's integral and impossibility theorem (1836).
- Poincaré's homoclinic chaos and periodic orbits (1890).
- Hill's lunar problem and the concept of the Hill sphere (1878).
- Breakwell & Brown's halo-orbit families for cislunar missions (1979).
- Conley's discovery of low-energy transfer tubes via invariant manifolds
  (1968); McGehee's analysis (1969).
- Discovery of Earth's Trojan 2010 TK7 (2011, WISE/NEOWISE).
- Kepler-16b circumbinary planet (Doyle et al. 2011).

## 13. Major Scientific Contributors

Euler, Lagrange, Jacobi, Hill, Poincaré, Strömgren, Wintner, Moulton,
Conley, McGehee, Breakwell & Brown, Farquhar, Howell, Szebehely, Simó,
Gómez, Koon, Marsden, Lo, Doedel, Barrabés, Murray.

## 14. Important Objects and Systems

Sun–Earth L1/L2 (SOHO, ACE, JWST, Planck, Gaia); Earth–Moon L1/L2
(ARTEMIS, Chang'e relay); Jupiter Trojans; Earth Trojans; Mars Trojans;
Neptune Trojans; circumbinary exoplanets (Kepler-16, Kepler-34, Kepler-47,
TOI-1338); temporary Earth satellites; the Moon's distant irregular
satellites.

## 15. Representative Case Studies

1. **SOHO at Sun–Earth L1:** halo orbit with $C\approx3.0008$ (canonical);
   station-keeping every ~2 weeks; L1 chosen for continuous solar
   wind monitoring (SOHO's LASCO coronagraph discovered most comets).
2. **JWST at Sun–Earth L2:** halo orbit with $C\approx3.03$; L2 chosen
   for thermal stability (always anti-sunward, cold) and unobstructed
   sky; station-keeping uses ~2–4 m/s/yr.
3. **Earth–Moon L2 gateway:** NASA's Artemis program plans the Lunar
   Gateway in a near-rectilinear halo orbit (NRHO) about Earth–Moon L2;
   NRHOs are highly eccentric halo variants with stability properties
   favorable for lunar access.
4. **Kepler-16b circumbinary planet:** Saturn-mass planet orbiting the
   Kepler-16 binary (two stars) with period ~229 d; the binary's orbit
   is nearly circular, keeping the circumbinary stable zone wide enough
   for the planet.
5. **Temporary capture 2020 CD3:** a ~1–3 m asteroid temporarily
   captured into Earth orbit for ~3 years before escape — a natural
   demonstration of Hill-sphere capture dynamics.

## 16. Current Research

- Design of low-energy transfers using invariant manifolds (JPL's
  Genesis mission used Sun–Earth L1/L2 manifold tubes).
- Stability maps for circumbinary planets as function of binary
  eccentricity and mass ratio (e.g., Doolin & Blundell 2011; Lam &
  Kipping 2013).
- Search for exomoons and Trojan exoplanets via TTV/TDV.
- Irregular satellite dynamics and capture mechanisms (Nesvorný et al.
  2007).
- Three-body problem with radiation pressure and oblateness for
  precision applications.

## 17. Competing Theories

- **Capture mechanisms for irregular satellites:** gas-drag capture vs.
  three-body scattering during planetary migration — both proposed;
  N-body simulations suggest scattering is dominant for most irregulars
  (CONTESTED at the level of individual objects).
- **Stability boundaries for circumbinary planets:** analytic criteria
  (Holman & Wiegert 1999) vs. numerical surveys differ by ~10–20% in
  critical semimajor axis.
- **Temporary capture frequency:** estimated rates of Earth mini-moon
  capture vary by orders of magnitude depending on model assumptions.

## 18. Uncertainties and Limitations

- CR3BP neglects the particle's mass; for massive third bodies the full
  three-body problem is required.
- Circular assumption fails for eccentric binaries; ER3BP is
  non-autonomous and has no Jacobi integral.
- Zero-velocity curves give necessary but not sufficient conditions for
  motion; stability requires linearization about periodic orbits.
- Real spacecraft experience non-gravitational forces (radiation
  pressure, outgassing) not in the model.

## 19. Unsolved Problems

- Complete classification of periodic orbits in the spatial CR3BP.
- Analytic criteria for capture into resonance and temporary satellite
  capture.
- Long-term stability of circumbinary planets in eccentric binary
  systems.
- Role of the RTBP in planet–planet scattering during system formation.

## 20. Interdisciplinary Relationships

Restricted and full three-body problems (70, 77); Lagrange points (78);
resonance and stability (75); chaos and Poincaré maps (84); spacecraft
mission design (departments 11, 29); exoplanet dynamics (department 12);
galactic dynamics (85) via analogous restricted problems in disks.

## 21. Future Directions

- GPU-accelerated surveys of CR3BP periodic orbits and manifolds.
- Machine-learning surrogates for invariant-manifold computation.
- Application to stellar triples and black-hole binaries.
- Precision modeling of cislunar dynamics for Artemis and commercial
  lunar missions.

## 22. Synthesis

The restricted three-body problem is celestial mechanics' workhorse
approximation: it captures the essential geometry of three-body motion —
Lagrange points, zero-velocity curves, periodic orbits, chaos — while
remaining tractable. Its Jacobi integral provides a global constraint;
its invariant manifolds provide pathways for transport; and its periodic
orbits provide the backbone for both natural dynamics (Trojan asteroids,
circumbinary planets) and human exploration (libration-point missions).

## Appendix A — Additional Derivations and Worked Examples

The sections below supply worked material that complements the main text:
unit normalization in a real system, the libration-point quintics solved
explicitly for Earth–Moon, a numerical orbit-construction recipe, and two
worked mission/astrophysics applications.

### A.1 Canonical-unit normalization for Earth–Moon (worked example)

Take the Earth–Moon system with $m_1 = M_\oplus = 5.972\times10^{24}$ kg,
$m_2 = M_{\rm Moon} = 7.3477\times10^{22}$ kg, and semimajor axis
$a = 384{,}400$ km. The mass parameter is

$$
\mu = \frac{m_2}{m_1+m_2} = \frac{1}{81.30059} \approx 0.0121506
\qquad \text{(DIRECTLY OBSERVED)}
$$

The units are: length $L_* = a = 384{,}400$ km; mass $M_* = m_1+m_2$;
time $T_* = 1/n$ where the mean motion

$$
n = \sqrt{\frac{G(m_1+m_2)}{a^3}} = \frac{2\pi}{27.321661\ \mathrm{d}}
\approx 2.6652\times10^{-6}\ \mathrm{s^{-1}},
$$

so $T_* \approx 3.7551\times10^{5}$ s $\approx 4.348$ days, and the velocity
unit is $L_*/T_* \approx 1.023$ km s$^{-1}$ — remarkably close to the
Moon's orbital speed $v_2 = n a \approx 1.022$ km s$^{-1}$, as it must be.

With this normalization the primaries sit at $(x_1,y_1)=(-\mu,0)$ and
$(x_2,y_2)=(1-\mu,0)$, rotate with unit angular velocity, and the equations
of motion are

$$
\ddot{x}-2\dot{y}=\frac{\partial\Omega}{\partial x},\qquad
\ddot{y}+2\dot{x}=\frac{\partial\Omega}{\partial y},\qquad
\ddot{z}=\frac{\partial\Omega}{\partial z},
$$

$$
\Omega=\tfrac12(x^2+y^2)+\frac{1-\mu}{r_1}+\frac{\mu}{r_2},
$$

$$
r_1^2=(x+\mu)^2+y^2+z^2,\qquad
r_2^2=(x-1+\mu)^2+y^2+z^2 .
$$

Dimensional check: $x,y,z$ are dimensionless (units of $L_*$), dots denote
differentiation per unit time (units of $T_*$), and $\Omega$ has units of
$1/T_*^2$ times $L_*^2$ — dimensionally consistent with acceleration
$L_*/T_*^2$ after division by $L_*$.

### A.2 Libration-point locations for Earth–Moon (worked example)

Equilibrium points satisfy $\dot x=\dot y=\dot z=\ddot x=\ddot y=\ddot z=0$.
With $z=0$ and $y=0$, the $y$-equation is automatic and the $x$-equation
gives the quintic for the collinear points. Writing $\gamma$ for the
distance from the secondary along the $x$-axis (positive beyond the
secondary for L2, negative toward the primary for L1), the L1/L2
condition reduces to

$$
\frac{1-\mu}{(1\mp\gamma)^2}-\frac{\mu}{\gamma^2}\pm 1-\mu\mp\gamma=0,
$$

where the upper sign corresponds to L2 and the lower to L1. For
$\mu=0.0121506$ this quintic is solved numerically (Newton iteration from
a first guess $\gamma\approx(\mu/3)^{1/3}$). The results, in canonical
units (multiply by $a=384{,}400$ km for physical distance from Earth):

| Point | $x$ (canonical) | Distance from Earth (km) | Distance from Moon (km) |
|-------|------------------|--------------------------|--------------------------|
| L1    | $\approx 0.8369$ | $\approx 321{,}800$      | $\approx 62{,}600$       |
| L2    | $\approx 1.1557$ | $\approx 444{,}400$      | $\approx 60{,}000$       |
| L3    | $\approx -1.0051$| $\approx -386{,}400$     | opposite side of Earth   |

(The numerical values are approximate, obtained by Newton solution of the
quintics; see Szebehely 1967 for tabulated high-precision values.) The
L4/L5 equilateral points sit at
$(x,y)=(\tfrac12-\mu,\ \pm\sqrt{3}/2)\approx(0.4879,\ \pm0.8660)$ —
$\approx 324{,}000$ km from Earth at the Moon's orbital radius, leading
and trailing by 60°.

**Jacobi constants at the libration points.** The Jacobi integral is

$$
C = 2\Omega - v^2 = x^2+y^2+\frac{2(1-\mu)}{r_1}+\frac{2\mu}{r_2}-v^2 .
$$

At an equilibrium point $v=0$, so $C_i=2\Omega(x_i)$. For Earth–Moon,
numerical evaluation gives approximately

$$
C_1\approx3.1883,\quad C_2\approx3.1722,\quad C_3\approx3.0122,\quad
C_4=C_5=3-\mu+\mu^2\approx2.9879 .
$$

Because $C_1>C_2>C_3>C_4=C_5$, the necks of the zero-velocity curves open
first at L1 as $C$ decreases from large values, then at L2, then L3, and
finally at L4/L5. A spacecraft with $C>C_1$ is confined to a region around
one primary; with $C_2<C<C_1$ it can transit between the primaries' vicinities
through the L1 gateway but not escape; only below $C_3$ can it reach the
exterior. This ordering is the mathematical basis of the "gateway"
picture used in low-energy transfer design.

### A.3 Hill-sphere scaling and the Hill radius (derivation)

The Hill radius is the distance at which the secondary's gravity balances
the tidal shear of the primary. Derivation: a test particle at distance
$r$ from the secondary, displaced along the primary–secondary axis, feels
the secondary's attraction $GM_2/r^2$ inward and the tidal differential of
the primary's field $2GM_1 r/a^3$ outward (the standard tidal expansion:
the primary's gravity gradient across the particle's position is
$\partial^2\Phi/\partial r^2\cdot r = 2GM_1 r/a^3$ for displacement along
the axis). Setting them equal,

$$
\frac{GM_2}{r^2}=\frac{2GM_1 r}{a^3}
\quad\Rightarrow\quad
r_H=a\left(\frac{M_2}{2M_1}\right)^{1/3}.
$$

The more careful treatment (including the centrifugal term in the rotating
frame, which adds a factor) gives the conventional Hill radius

$$
r_H=a\left(\frac{\mu}{3}\right)^{1/3},\qquad \mu=\frac{m_2}{m_1+m_2},
$$

which is smaller by a factor $(2/3)^{1/3}\approx0.874$ than the naive tidal
estimate. For Earth–Moon: $r_H=384{,}400\times(0.0121506/3)^{1/3}
\approx60{,}300$ km — consistent with the Moon's sphere of influence
($\approx66{,}200$ km) and the location of L1/L2 at $\sim60{,}000$ km from
the Moon (the equilibrium points lie approximately at the Hill radius,
which is why the L1/L2 distances in A.2 cluster near $r_H$).

For Sun–Earth ($\mu=3.0035\times10^{-6}$): $r_H=1\ \mathrm{AU}\times
(\mu/3)^{1/3}\approx1.496\times10^8\ \mathrm{km}\times0.0100
\approx1.50\times10^6$ km, again matching the $\sim1.5\times10^6$ km
distance of Sun–Earth L1/L2 from Earth. This coincidence — libration
points at roughly the Hill radius — is why "Hill sphere" and
"sphere of gravitational influence" are used almost interchangeably in
mission design.

### A.4 Numerical construction of a halo orbit (method outline)

Halo orbits are constructed by the differential-correction method:

1. **Linearized seed.** Linearize the equations of motion about the
   libration point. The variational matrix has one pair of real eigenvalues
   $\pm\lambda$ and two pairs of imaginary eigenvalues $\pm i\omega_p$,
   $\pm i\omega_v$ (planar and vertical frequencies). The center manifold
   is 4-dimensional (planar + vertical), and the halo family is a
   nonlinear continuation of the planar Lyapunov family that gains
   vertical amplitude through a bifurcation.

2. **Initial guess.** Take a point displaced from L2 along the unstable
   eigenvector direction by a small amount $\delta\sim10^{-3}$ in canonical
   units, with velocity along the corresponding direction.

3. **Targeting.** Propagate half a period $T/2$ (approximately
   $\pi/\omega_p$, refined iteratively) and require the trajectory to
   return to the same $x$ with opposite $y$-velocity sign symmetry — the
   standard perpendicular-crossing condition: $y(T/2)=0$, $\dot x(T/2)=0$.
   Adjust the initial displacement and period until both conditions hold
   to $<10^{-10}$ in canonical units.

4. **Continuation.** Step the vertical amplitude in small increments,
   re-converging each step (natural-parameter continuation). The family
   extends from small Lissajous-like loops to large halo orbits with
   amplitudes of order $0.1$–$0.3$ in canonical units.

For Sun–Earth L2 with $\mu=3.0035\times10^{-6}$, a typical science halo
has planar amplitude $\sim0.2$–$0.3\times r_H\approx2$–$3\times10^5$ km
and vertical amplitude $\sim0.1\times r_H$, with period $\approx$ half
the Earth–Sun synodic year divided by the libration frequency ratio —
in practice about 6 months for large halos, close to the vertical
frequency. JWST's halo around Sun–Earth L2 (period $\sim6$ months,
maintained by small station-keeping burns of order a few m s$^{-1$ per
year — mission-specific values vary) is the canonical example
(DIRECTLY OBSERVED; see `29_SPACE_MISSIONS/`).

### A.5 Transit and capture trajectories through the necks

When $C$ drops just below $C_1$ or $C_2$, the zero-velocity neck around
L1 or L2 opens and transit trajectories become possible. The neck width
scales as $\Delta C\propto\sqrt{C_i-C}$ near the critical value, so the
cross-section for transit grows rapidly once the neck opens. This is the
mathematical reason low-energy transfers (e.g., Genesis's Sun–Earth L1
mission, or ballistic captures to lunar orbit) exploit $C$ values tuned
just below the libration critical values: the transit is then nearly
grazing, minimizing required $\Delta V$. Conversely, for capture, one
wants $C$ just *above* $C_2$ in the exterior realm so that the spacecraft
is temporarily trapped in the neck region before leaking back out — the
basis of Belbruno's weak-stability-boundary capture theory and of
ballistic lunar capture studied for the Artemis program
(OBSERVATIONALLY INFERRED / THEORETICALLY DERIVED).

### A.6 The elliptic RTBP and lunar halo orbits

In the elliptic restricted three-body problem the primaries' separation
oscillates with the orbital eccentricity $e$, so $\Omega$ becomes
explicitly time-dependent and the Jacobi integral is destroyed. However,
a "quasi-Jacobi" constant can be defined by averaging over the primaries'
orbital period; libration-point orbits persist as perturbed families
provided the forcing frequency (the primaries' mean motion) is far from
the orbit's natural frequencies. For the Earth–Moon system ($e\approx0.055$)
lunar halo orbits (used by the Artemis Gateway concept, NASA's planned
near-rectilinear halo orbit — NRHO — around Moon L2) are stable enough for
long-duration occupation because the eccentricity forcing is small;
NRHO selection specifically exploits the near-commensurability between
the orbit period and the lunar month to minimize station-keeping
(STRONGLY SUPPORTED INCOMPLETE — operational experience is limited to
pre-Gateway demonstrations).

**Summary of Appendix A.** The RTBP reduces a three-body problem to a
single-particle Hamiltonian system in a rotating frame, controlled by the
single parameter $\mu$. Its central structures — Jacobi constant,
zero-velocity curves, libration points at approximately the Hill radius,
halo/Lissajous orbit families, and neck transit regions — provide both
the conceptual vocabulary and the practical toolkit for mission design
and for understanding stability in stellar and planetary triples.

### A.7 Worked example: Jacobi constant along a trajectory

Suppose a spacecraft in the Sun–Earth system ($\mu=3.0035\times10^{-6}$,
canonical units with $a=1$ AU, $T_*=58.13$ days, $v_*=29.78$ km s$^{-1}$)
is at position $(x,y,z)=(0.99,\ 0.10,\ 0.02)$ with velocity
$(\dot x,\dot y,\dot z)=(0.05,\ -0.20,\ 0.01)$ in canonical units. The
required distances are

$$
r_1=\sqrt{(0.99+\mu)^2+0.10^2+0.02^2}\approx0.9907,\qquad
r_2=\sqrt{(0.99-1+\mu)^2+0.10^2+0.02^2}\approx0.1019 .
$$

Then

$$
C = x^2+y^2+\frac{2(1-\mu)}{r_1}+\frac{2\mu}{r_2}-v^2
$$

$$
= 0.99^2+0.10^2+\frac{2(0.999997)}{0.9907}
+\frac{2(3.0035\times10^{-6})}{0.1019}
-(0.05^2+0.20^2+0.01^2)
$$

$$
\approx 0.9801+0.0100+2.0194+0.000059-0.0426
\approx 2.9669 .
$$

For Sun–Earth the libration-point Jacobi constants are approximately
$C_1\approx C_2\approx3.0009$, $C_3\approx3.0000$ (values depend weakly on
$\mu$; see A.2 for the Earth–Moon case where the differences are much
larger because $\mu$ is 4000 times bigger). Since $C=2.9669<C_3$, this
trajectory lies below all three collinear necks: it can in principle
travel between the Sun's and Earth's realms and escape to interplanetary
space, provided it finds the narrow neck corridors. In practice, access
is governed by the stable/unstable manifolds of the L1/L2 orbit families,
which act as dynamical highways — this is exactly how Genesis and ISEE-3
executed low-energy transfers (MULTI-OBSERVATION SUPPORTED for the
mission applications; THEORETICALLY DERIVED for the mechanics).

### A.8 Periodic-orbit families: a practical taxonomy

The periodic orbits of the CR3BP organize into families parameterized by
the Jacobi constant $C$:

- **Lyapunov orbits:** planar, symmetric about the $x$-axis, born from
  the libration points in a pitchfork bifurcation; they exist for a range
  of $C$ below the critical value $C_i$.
- **Vertical orbits:** purely out-of-plane oscillations, born from L1/L2
  at the vertical frequency $\omega_v$.
- **Halo orbits:** 3D orbits born from a bifurcation of the Lyapunov
  family when the in-plane and out-of-plane frequencies approach a
  1:1 or 2:1 resonance; north and south halo families are mirror images.
- **Lissajous orbits:** quasi-periodic generalizations combining planar
  and vertical frequencies incommensurately — used for missions that do
  not require strict periodicity (e.g., SOHO at Sun–Earth L1).
- **Distant retrograde orbits (DROs):** stable retrograde satellite
  orbits around the secondary at distances of several Hill radii —
  relevant to irregular satellite capture and to proposed
  Europa/Ganymede orbiters.
- **Exotic families** (butterfly, dragonfly, swallowtail): high-order
  bifurcations catalogued by Hénon, families of families discovered by
  Simó and collaborators.

The stability of each family is determined by the monodromy matrix
$M=\partial(\mathbf{r},\mathbf{v})/\partial(\mathbf{r}_0,\mathbf{v}_0)$
evaluated over one period: eigenvalues on the unit circle indicate
linear stability, while any eigenvalue off the unit circle signals
instability. Because the system is Hamiltonian, eigenvalues come in
reciprocal pairs $\lambda,1/\lambda$ (and complex-conjugate pairs on
the unit circle); a pair $\lambda=e^{\pm i\theta}$ gives neutral
stability in that direction. This monodromy analysis is the standard
tool for certifying libration-point orbit stability for mission design
(THEORETICALLY DERIVED; applied routinely in mission analysis).

### A.9 Mass-parameter dependence: why Sun–Earth and Earth–Moon differ

The entire RTBP depends on $\mu$ alone. In the limit $\mu\to0$, the
secondary becomes a test mass and the problem reduces to the
"restricted two-body" or Hill problem; the libration points L1/L2
approach the secondary at distance $\to0$ in canonical units but remain
at fixed fractions of the Hill radius. As $\mu$ increases toward
$\sim0.5$, the L1–L2 separation shrinks relative to $a$ and the necks
become wider: for comparable-mass binaries (e.g., the Pluto–Charon
system, $\mu\approx0.11$), the collinear libration points lie much closer
to the barycenter and zero-velocity curves open readily, which is why
circumbinary planets must orbit well outside the instability region.
The equal-mass limit $\mu=0.5$ is degenerate — L1 merges with the
barycenter — and for $\mu>\sim0.5$ one relabels the primaries so that
$\mu\le0.5$ by convention. This single-parameter dependence makes
parameter surveys over $\mu$ (typically $10^{-6}$–$10^{-1}$) the standard
way to map RTBP phenomenology across astrophysical systems, from
star–planet to binary-star triples (THEORETICALLY DERIVED).
## 23. Bibliography

**Books:** Szebehely, *Theory of Orbits: The Restricted Problem of Three
Bodies* (1967); Murray & Dermott, *Solar System Dynamics* (1999) ch. 3;
Roy, *Orbital Motion* (4th ed., 2005) ch. 5; Koon, Lo, Marsden & Ross,
*Dynamical Systems, the Three-Body Problem and Space Mission Design*
(2011); Henrard & Lemaitre (1983) on the elliptic problem.

**Original papers:** Lagrange (1772) "Essai sur le problème des trois
corps"; Jacobi (1836) on the integral; Poincaré, *Les méthodes nouvelles*
(1890–93); Hill (1878) lunar theory; Conley (1968) "Low energy transit"
[Manifolds]; McGehee (1969) "Triple collision in the collinear
three-body problem"; Breakwell & Brown (1979) halo orbits; Howell
(1984) "Three-dimensional periodic halo orbits"; Simó et al. (1980s)
invariant manifolds; Doedel et al. AUTO continuation software.

**Reviews:** Koon et al. (2000) "Dynamical systems, the three-body
problem and space mission design"; Barrabés & Ott (2009) "On the
problem of proper saddle connections..."; Doolin & Blundell (2011)
circumbinary stability; Lam & Kipping (2013) "Transit timing of
circumbinary planets".

## 24. Glossary

- **CR3BP:** circular restricted three-body problem.
- **ER3BP:** elliptic restricted three-body problem.
- **Jacobi constant $C$:** conserved Hamiltonian in rotating frame;
  defines zero-velocity curves.
- **Zero-velocity curve:** surface $v=0$ bounding allowed motion.
- **Canonical units:** length $a$, time $1/n$, mass $m_1+m_2$.
- **Hill radius $r_H$:** $a(m_2/3M)^{1/3}$; approximate sphere of
  influence.
- **Halo orbit:** spatial periodic orbit bifurcating from planar
  Lyapunov family about L1/L2/L3.
- **Invariant manifold:** stable/unstable manifolds of libration-point
  orbits guiding transport.
- **Libration point:** equilibrium in rotating frame (L1–L5).
- **Surface of section:** 2D map of successive trajectory crossings.

## 25. Equation and Symbol Index

$\ddot x-2\dot y=\Omega_x$, $\ddot y+2\dot x=\Omega_y$, $\ddot z=\Omega_z$;
$\Omega=\frac12(x^2+y^2)+(1-\mu)/r_1+\mu/r_2$;
$C=x^2+y^2+2(1-\mu)/r_1+2\mu/r_2-v^2$;
$r_H=a(m_2/3M)^{1/3}$; $\mu=m_2/(m_1+m_2)$; $n=\sqrt{G(m_1+m_2)/a^3}$.

## 26. Suggested Further Study

Szebehely (1967) for the classical theory; Koon et al. (2011) for modern
applications; Murray & Dermott ch. 3 for the perturbative view;
Conley (1968) and McGehee (1969) for invariant manifolds; Howell et al.
for halo-orbit families; Doolin & Blundell (2011) for circumbinary
stability.

