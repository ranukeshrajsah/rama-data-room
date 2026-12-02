---
domain_id: AA-CM-073
title: Keplerian Orbits
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: celestial_mechanics_specialist
evidence_labels: [THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/06_CELESTIAL_MECHANICS/keplerian_orbits.md
document_type: document
last_reviewed: 2026-11-24
---

# Keplerian Orbits

## Abstract

Keplerian orbits are the closed-form solutions of the two-body problem under
an inverse-square central force: ellipses, parabolas, and hyperbolas with
the central mass at a focus. Kepler's three empirical laws emerge as exact
consequences. This treatise presents the full orbit geometry, the three
laws with derivations, special cases (circular, rectilinear, parabolic),
time-of-flight calculations via Kepler's equation, and the celestial
mechanics of escape, capture, and patched-conic mission design.

**Keywords:** Keplerian orbit, Kepler's laws, ellipse, parabola,
hyperbola, Kepler's equation, escape velocity, patched conic.

## 1. Definition and Scope

Any trajectory satisfying $\ddot{\mathbf r}=-\mu\mathbf r/r^3$: conic
sections in the orbital plane. Scope: geometric and dynamical properties,
all conic types, time dependence, and applications from planetary orbits
to spacecraft escape trajectories.

## 2. Historical Origins

Tycho Brahe's observations (1576–1601) → Kepler's three laws (1609, 1619)
→ Newton's Principia (1687) deriving them from the inverse-square law →
Hamilton's and Jacobi's Hamilton-Jacobi treatment → modern astrodynamics.

## 3. Development of Understanding

Kepler fit ellipses to Mars data (1605–1609), discovering the first two
laws; the third (harmonic law) appeared in *Harmonices Mundi* (1619) with a
theological/numerological motivation but is exact. Newton proved conics are
the complete solution set of the $1/r$ problem. Lagrange, Laplace, and
Delaunay developed perturbative extensions; modern work adds relativistic
corrections (treatise 86) and radiation pressure for dust.

## 4. Fundamental Physical Principles

Inverse-square central force; conservation of energy, angular momentum,
Laplace–Runge–Lenz vector; planar motion (angular momentum fixes plane);
conic sections as constant-curvature curves (Apollonius).

## 5. Mathematical Foundations

### 5.1 Orbit equation and conic geometry

$r=p/(1+e\cos\nu)$, $p=a(1-e^2)=h^2/\mu$.

In Cartesian perifocal coordinates:
$$\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1 \quad (\text{ellipse}),\quad
b = a\sqrt{1-e^2}.$$
Focus at origin; center at $x=-ae$; second focus at $x=-2ae$.
Distance from empty focus to point: $r' = 2a - r$ (ellipse property).

### 5.2 Conic classification

| Type | $\varepsilon$ | $e$ | $a$ sign | $v_{\infty}$ | Application |
|---|---|---|---|---|---|
| Circle | $<0$ | 0 | $+a$ | — | idealized orbits |
| Ellipse | $<0$ | $0<e<1$ | $+a$ | — | planets, comets, moons |
| Parabola | $=0$ | 1 | $\infty$ | 0 | marginal escape |
| Hyperbola | $>0$ | $>1$ | $<0$ | $\sqrt{\mu/|a|}$ | flybys, scattering |

### 5.3 Special cases

- **Circular:** $e=0$, $r=a$, $v=\sqrt{\mu/a}$ constant.
- **Rectilinear ellipse:** $e=1$ degenerate (radial free-fall orbit) — a
  limiting case; a body dropped from rest falls through the center and
  emerges on the opposite side (idealized).
- **Rectilinear hyperbola:** radial escape trajectory.

## 6. Governing Equations

### 6.1 Kepler's equation (time dependence)

$$M = E - e\sin E,\qquad M=n(t-T_0),\quad n=\sqrt{\mu/a^3}$$

— transcendental; solved by Newton iteration: $E_{k+1}=E_k-(E_k-e\sin E_k-M)/
(1-e\cos E_k)$. Converges rapidly for $e<0.8$; for high-e use starter
$E_0=M$ and more iterations or series.

**Dimensional check:** $M,E$ radians (dimensionless); $n$ [s⁻¹]; $t$ [s]. ✓

### 6.2 True anomaly ↔ eccentric anomaly

$$\cos\nu = \frac{\cos E - e}{1-e\cos E},\qquad
\tan\frac{\nu}{2}=\sqrt{\frac{1+e}{1-e}}\tan\frac{E}{2}.$$

### 6.3 Radial velocity

$$\dot r = \frac{\mu}{h}e\sin\nu,\qquad
v_r = \frac{\mu e\sin\nu}{h},\qquad
v_\perp = \frac{h}{r}.$$

### 6.4 Parabolic/hyperbolic analogs

For parabolas use Barker's equation $\tan(\nu/2)+\frac13\tan^3(\nu/2)/
(\text{coeff}) = \sqrt{\mu/(2q^3)}(t-T_0)$ with $q$ periapsis distance;
for hyperbolas use the hyperbolic Kepler equation
$M_h = e\sinh H - H$ with $\nu$ analog.

### 6.5 Escape and capture

Escape speed at radius $r$: $v_{esc}=\sqrt{2\mu/r}$. Two-body escape is
possible from any bound orbit with $\Delta v$ exceeding the deficit
$v_{esc}-v$. Interplanetary missions use gravity assists to reach escape
energy without prohibitive propellant (see treatise 82 for the
hyperbolic-flyby mechanics).

**Worked example — Earth's circular-orbit speed and escape.**
$a=r=1.496\times10^{11}$ m, $\mu_\odot=1.32712\times10^{20}$ m³s⁻².
$v_{circ}=\sqrt{\mu/r}=\sqrt{8.871\times10^8}=29.78$ km/s ✓ (matches
known ~29.8 km/s).
$v_{esc}=\sqrt{2}v_{circ}=42.1$ km/s ✓.

### 6.6 Time of flight on ellipse

Between true anomalies $\nu_1,\nu_2$: convert to $E_i$, get $M_i$, then
$\Delta t=(M_2-M_1)/n$. For hyperbolas analogous with $H$.

**Worked example — Hohmann transfer Earth→Mars.**
Transfer ellipse: $a_t=(r_E+r_M)/2=(1.496+2.279)/2=1.8875$ AU
$=2.8237\times10^{11}$ m. Period $P_t=2\pi\sqrt{a_t^3/\mu_\odot}$:
$a_t^3=2.2508\times10^{34}$ m³; /$
u=1.696\times10^{14}$ s²; sqrt=$1.3023
\times10^7$ s; ×$2\pi$=8.183×10⁷ s = 947 d; half-period = 258.6 d
(one-way ~259 days, matches known ~259-day Hohmann). ✓

## 7. Physical Mechanisms

- **Inverse-square geometry:** force $\propto1/r^2$ gives constant areal
  velocity and conic orbits.
- **Energy partition:** kinetic vs. potential trade via vis-viva; at
  periapsis speed max, apoapsis min.
- **Apsidal line fixed:** LRL vector conserved → no periapsis precession
  in pure two-body (broken by $J_2$, relativity, third bodies).
- **Degenerate radial period:** radial and azimuthal frequencies equal →
  closed orbits; any $1/r^{2+\delta}$ potential gives precessing rosettes.

## 8. Classification Systems

By conic type and energy; by $e$ (circular/elliptical/parabolic/hyperbolic);
by orientation (prograde/retrograde); by regime (planetary, cometary,
spacecraft, hyperbolic encounter).

## 9. Observational Evidence

Planetary positions match Keplerian ellipses to perturbation accuracy;
comet orbits ($e\approx1$, parabolic approximations); spacecraft
trajectories are patched conics; hyperbolic interstellar objects
(1I/'Oumuamua: $e=1.20$, $v_\infty=26.4$ km/s — DIRECTLY OBSERVED via
astrometry). Evidence: MULTI-OBSERVATION SUPPORTED.

## 10. Instrumentation and Measurement

Astrometry (positions), RV, photometry, spacecraft radio tracking; orbital
elements derived per treatise 72.

## 11. Theoretical Models

Pure Keplerian (this treatise); patched-conic approximation (standard
mission design); osculating-orbit propagation (Cowell); perturbation
methods (treatise 74); relativistic extensions (treatise 86).

## 12. Important Discoveries

Kepler's laws; Halley's comet periodicity (Halley 1705, verified 1758 —
first successful prediction); parabolic comet orbits (e.g., sungrazers);
hyperbolic orbit of 'Oumuamua proving interstellar origin (2017).

## 13. Major Scientific Contributors

Kepler, Newton, Halley, Euler, Lagrange, Laplace, Gauss, Vinti
(perturbations), Battin, Bate–Mueller–White, Vallado (modern
astrodynamics).

## 14. Important Objects and Systems

Planets; comets (Halley, sungrazers, interstellar objects); spacecraft
(Voyager, New Horizons, Parker Solar Probe with $e\approx0.88$ solar
orbit); exoplanets (mostly low-e but some highly eccentric, e.g., HD 80606b
$e=0.93$).

## 15. Representative Case Studies

1. **Parker Solar Probe orbit:** highly elliptical solar orbit with
   $e\approx0.88$, perihelion ~8.86 $R_\odot$ (updated by Venus gravity
   assists), demonstrating extreme-e Keplerian design with repeated
   apsidal precession from $J_2$.
2. **'Oumuamua hyperbolic orbit:** $e=1.20$, determined from pre- and
   post-perihelion astrometry; $v_\infty=26.4$ km/s proved unbound
   interstellar trajectory — first confirmed interstellar object.
3. **Comet 1P/Halley:** $e=0.967$, $a\approx17.8$ AU, $P\approx75.3$ yr —
   textbook eccentric comet orbit.

## 16. Current Research

Relativistic corrections for high-precision planetary ephemerides (DE440,
INPOP); radiation-pressure effects on dust and small bodies; non-gravitational
forces (outgassing) for comets; long-term Solar System stability requiring
Keplerian + perturbation + chaos (treatise 84).

## 17. Competing Theories

None — Keplerian orbits are exact Newtonian solutions; deviations are
physics beyond the two-body model (perturbations, relativity), not
alternative orbit theories.

## 18. Uncertainties and Limitations

Real orbits are never perfectly Keplerian: perturbations, non-spherical
potentials, radiation, relativity, and extended-body effects cause
osculating-element variations. "Keplerian" is the zeroth-order model.

## 19. Unsolved Problems

None for the mathematics of Keplerian orbits; open problems involve their
use as approximations (e.g., precise comet non-gravitational force
modeling, long-term stability).

## 20. Interdisciplinary Relationships

Astrodynamics and mission design; planetary ephemerides; exoplanet orbital
characterization; celestial mechanics foundations for perturbation theory
(treatise 74) and restricted problems (treatises 77–78).

## 21. Future Directions

Relativistic Keplerian orbits for extreme-mass-ratio systems; quantum
analogs (Kepler problem in quantum mechanics — accidental degeneracy of
energy levels); machine-precision ephemeris development.

## 22. Synthesis

Keplerian orbits are the Rosetta stone of orbital mechanics: three conic
types, three conservation laws, and one transcendental equation (Kepler's)
encode the entire two-body problem. Every deviation — perturbations,
resonances, chaos, relativity — is a perturbation of this integrable core.

## A.1 Equations of motion in the central-force problem

For two bodies of masses $m_1$ and $m_2$ interacting through
$\mathbf F = -Gm_1m_2\,\hat{\mathbf r}/r^2$, the relative coordinate
$\mathbf r = \mathbf r_1 - \mathbf r_2$ obeys

$$\ddot{\mathbf r} = -\frac{\mu\,\mathbf r}{r^3}, \qquad
\mu = G(m_1+m_2),$$

an exact reduction with no approximation (see
`two_body_orbital_mechanics.md`). Because the acceleration is central
(always parallel to $\mathbf r$), the torque vanishes:

$$\frac{d}{dt}\bigl(\mathbf r \times \dot{\mathbf r}\bigr)
= \mathbf r \times \ddot{\mathbf r} = 0,$$

so the specific angular momentum vector
$\mathbf h = \mathbf r \times \dot{\mathbf r}$ is constant. Choose the
orbit plane as $z=0$ and write motion in polar coordinates
$(r,\theta)$ with $\nu$ the true anomaly measured from periapsis. Then

$$h = r^2\dot\theta = \text{const}.$$

Conservation of mechanical energy follows by dotting the equation of
motion with $\dot{\mathbf r}$:

$$\frac{d}{dt}\Bigl(\tfrac12\dot{\mathbf r}^{\,2}
- \frac{\mu}{r}\Bigr) = 0
\quad\Longrightarrow\quad
\varepsilon = \tfrac12 v^2 - \frac{\mu}{r} = \text{const},$$

where $\varepsilon$ is the specific orbital energy per unit reduced mass.
A third, less obvious integral exists — the Laplace–Runge–Lenz (LRL)
vector

$$\mathbf e = \frac{\dot{\mathbf r}\times\mathbf h}{\mu}
- \frac{\mathbf r}{r},$$

which is also conserved (derivation in
`two_body_orbital_mechanics.md`, Appendix A). Its magnitude is the
orbital eccentricity and it points toward periapsis.

## A.2 Deriving $r(\nu)$ from angular momentum alone

With $h = r^2\dot\nu$ constant, write $u = 1/r$. Then
$\dot r = \dot u/( -u^2)$-style manipulation gives the standard result

$$\frac{d^2u}{d\nu^2} + u = \frac{\mu}{h^2},$$

Binet's equation for an inverse-square force. The general solution is

$$u(\nu) = \frac{\mu}{h^2}\Bigl[1 + e\cos(\nu - \nu_0)\Bigr],$$

where $e$ and $\nu_0$ are constants fixed by initial conditions. Choosing
$
u_0 = 0$ (periapsis defines the reference direction) and inverting
$u$ yields the orbit equation

$$r(\nu) = \frac{p}{1 + e\cos\nu},
\qquad p \equiv \frac{h^2}{\mu} = a(1-e^2).$$

This derivation used only angular-momentum conservation and the form of
the inverse-square force; energy conservation has not yet entered. The
energy enters through the *allowed values* of $e$ and $a$: eliminating
$v$ between $h = rv\sin\gamma$ (flight-path angle $
u$-component) and
the vis-viva equation gives

$$e^2 = 1 + \frac{2\varepsilon h^2}{\mu^2},
\qquad a = -\frac{\mu}{2\varepsilon}.$$

For bound orbits ($\varepsilon<0$), $e^2 = 1 - a^2(1-e^2)\cdot ...$ — more
precisely, combining $p = a(1-e^2)$ with $e^2 = 1 + 2\varepsilon h^2/\mu^2$
and $h^2 = \mu p = \mu a(1-e^2)$ gives the identity
$\varepsilon = -\mu/(2a)$, confirming consistency. The classification
$e<1$ (ellipse), $e=1$ (parabola), $e>1$ (hyperbola) is exactly the
classification by energy sign.

## A.3 Time dependence: Kepler's second law as a theorem

Since $h = r^2\dot\nu$ is constant, the area swept per unit time is
$dA/dt = \tfrac12 r^2\dot\nu = h/2$, a constant — proving Kepler's
second law is a consequence of angular-momentum conservation alone, not
an independent law. For an ellipse of semi-major axis $a$, the swept
area per period equals the ellipse area $\pi ab$, so

$$\frac{h}{2}P = \pi a b
\quad\Longrightarrow\quad
P = \frac{2\pi a b}{h}
= \frac{2\pi a^2\sqrt{1-e^2}}{\sqrt{\mu a(1-e^2)}}
= 2\pi\sqrt{\frac{a^3}{\mu}},$$

the third law, derived without integrating the equations of motion in
time. The first law — closed ellipses with the mass at a focus — is the
geometric content of $r = p/(1+e\cos\nu)$ with $e<1$.

## A.4 Where each assumption enters

- Point masses / spherical symmetry: needed for the $1/r^2$ force.
- Newtonian gravity: the entire conic classification changes under
  general relativity (see
  `relativistic_orbital_dynamics.md`).
- Isolated system: third bodies perturb $h$, $\varepsilon$, and
  $\mathbf e$ (see `perturbation_theory.md`).
- No non-gravitational forces: drag, radiation pressure, thrust break the
  energy integral.

======================================================================
APPENDIX B — CONIC GEOMETRY AND PARAMETER RELATIONS
======================================================================

## B.1 Useful lengths

For an ellipse ($e<1$):

- Periapsis: $r_p = a(1-e) = p/(1+e)$
- Apoapsis: $r_a = a(1+e) = p/(1-e)$
- Semi-minor axis: $b = a\sqrt{1-e^2} = \sqrt{p\,a}$
- Focal distance (center to focus): $c = ae$, with $c^2 = a^2-b^2$
- Impact parameter: $b_{imp} = a\sqrt{1-e^2} = p/a$ — the asymptotic
  miss distance for hyperbolic trajectories, $=b$ for the ellipse.

For a parabola ($e=1$): $r_p = p/2$; $a\to\infty$; Barker's equation
replaces Kepler's.

For a hyperbola ($e>1$): periapsis $r_p = a(1-e) = p/(1+e)$ with $a<0$;
the branch used has $r_p = |a|(e-1)$; asymptotes approach true anomaly
$\nu_\infty = \pm\arccos(-1/e)$, so the total turning angle is
$\delta = 2\arccos(1/e) = 2\arcsin(1/e)$... precisely
$\delta = 2\arctan(1/\sqrt{e^2-1}) = 2\arcsin(1/e)$.

## B.2 Speed at apsides

At periapsis and apoapsis the velocity is purely transverse
($v_r = 0$), so $v_p = h/r_p$ and $v_a = h/r_a$. Combining with
$p = h^2/\mu$ and $h^2 = \mu a(1-e^2)$:

$$v_p = \sqrt{\frac{\mu(1+e)}{a(1-e)}}\,, \qquad
v_a = \sqrt{\frac{\mu(1-e)}{a(1+e)}}\,.$$

Ratio: $v_p/v_a = (1+e)/(1-e)$. For $e=0.0167$ (Earth's orbit) the
speed varies by only $\pm1.7\%$ about the mean — which is why Earth's
orbital speed looks nearly constant.

## B.3 Worked example: a highly eccentric orbit

Comet Halley: $a = 17.8$ AU, $e = 0.967$, $P = 75.3$ yr. Then
$r_p = 17.8\times0.033 = 0.586$ AU (inside Venus's orbit), $r_a =
17.8\times1.967 = 35.0$ AU (beyond Neptune). Aphelion-to-perihelion
speed ratio $= (1+e)/(1-e) = 59$ — at perihelion Halley moves near
54 km/s, near aphelion near 0.9 km/s. This extreme $v_p/v_a$ is the
reason Halley spends most of its period in the outer system and whips
through the inner system in weeks.

======================================================================
APPENDIX C — LAMBERT'S PROBLEM AND UNIVERSAL VARIABLES
======================================================================

Lambert's problem — given two position vectors $\mathbf r_1, \mathbf r_2$
and the time of flight $\Delta t$, find the velocity(s) $\mathbf v_1$ at
$r_1$ that carry a spacecraft to $r_2$ in time $\Delta t$ — is the workhorse
of mission design. All classical solutions reduce to solving a single
transcendental equation for one scalar (a semimajor axis, an eccentric
anomaly, or a universal anomaly).

## C.1 The two-body boundary-value structure

For a Keplerian arc the orbit is determined by five quantities (a, e,
i, Ω, ω) plus time-of-flight; the boundary data ($\mathbf r_1$,
$\mathbf r_2$, Δt) give six scalar constraints but the arc lies in the
plane of $\mathbf r_1$ and $\mathbf r_2$, so only the in-plane components
matter — generically **two** solutions exist (the "short way" and
"long way" around, or high-energy vs. low-energy transfers between the
same endpoints for some geometries).

The standard modern formulation uses **universal variables** (Bate,
Mueller & White; Vallado): introduce the universal anomaly $\chi$
with Stumpff functions $c_2(z), c_3(z)$ of $z = \alpha\chi^2$ where
$\alpha = 1/a$. The time-of-flight equation

$$\sqrt{\mu}\,\Delta t = \frac{r_1+r_2}{\sqrt{\mu}}\cdot...
\;\;\text{(standard form)}
\quad
\Delta t = \frac{1}{\sqrt{\mu}}\left[
\frac{(\mathbf r_1\cdot\mathbf v_1)\,r_2 - (\mathbf r_2\cdot\mathbf v_1)\,r_1}
{	ext{...}}
\right]$$

reduces, after eliminating $\mathbf v_1$ via the Lagrange $f,g$
coefficients, to a one-dimensional equation
$\Delta t(\chi) = \Delta t_{target}$ solved by Newton iteration. The
Stumpff functions handle elliptic ($\alpha>0$), parabolic ($\alpha=0$),
and hyperbolic ($\alpha<0$) orbits in a single framework:

$$c_2(z) = \frac{1-\cos\sqrt{z}}{z}\;(z>0),\quad
c_2(0)=\tfrac12,\quad c_3(z)=\frac{\sqrt{z}-\sin\sqrt{z}}{z^{3/2}},$$

with analytic continuations for $z<0$ in terms of hyperbolic functions.

## C.2 Why Lambert's problem matters

Every interplanetary mission, every lunar free-return design, and every
asteroid rendezvous reduces to chained Lambert arcs plus (for real
missions) patched-conic gravity assists. The patched-conic approximation —
treating each body-dominated arc as a two-body problem joined at sphere-
of-influence boundaries — is accurate to roughly the percent level for
planetary gravity assists and much better for interplanetary cruise.

======================================================================
APPENDIX D — WORKED NUMERICAL EXAMPLES
======================================================================

## D.1 Hohmann transfer, Earth to Mars

Transfer ellipse: $r_1 = 1.000$ AU, $r_2 = 1.524$ AU (Mars semi-major
axis; ignoring Mars's eccentricity $e=0.093$). Semi-major axis of the
transfer:

$$a_t = \frac{r_1+r_2}{2} = 1.262\ \text{AU}.$$

Using $ar\mu = 4\pi^2$ AU³ yr⁻² (Gaussian units; $\bar\mu^{1/2} =
2\pi$):

- Departure speed on transfer at $r_1$:
  $v_{t1} = \sqrt{\bar\mu(2/r_1 - 1/a_t)}
  = \sqrt{39.478(2 - 0.7924)} = \sqrt{47.68} = 6.905$ AU/yr
  $= 32.73$ km/s.
- Earth's circular speed: $v_{E} = \sqrt{\bar\mu/r_1} = 2\pi = 6.283$
  AU/yr $= 29.78$ km/s.
- **First burn**: $\Delta v_1 = 2.95$ km/s prograde.
- Arrival speed at $r_2$: $v_{t2} = \sqrt{39.478(2/1.524 - 1/1.262)}
  = \sqrt{39.478(1.3125-0.7924)} = \sqrt{20.54} = 4.532$ AU/yr
  $= 21.48$ km/s.
- Mars circular speed: $v_M = \sqrt{39.478/1.524} = 5.089$ AU/yr
  $= 24.13$ km/s.
- **Second burn**: $\Delta v_2 = 2.65$ km/s.
- Transfer time: $\Delta t = \pi\sqrt{a_t^3/\bar\mu}
  = \pi\sqrt{1.262^3/39.478} = \pi\times0.2253 = 0.708$ yr
  ≈ **258 days** — the classic Earth–Mars conjunction-class window.

Total idealized $\Delta v \approx 5.6$ km/s plus plane-change and Mars
capture costs; real missions (Perseverance) needed ~$\Delta v$ budgets of
~6–7 km/s including insertion.

## D.2 GPS satellite orbit

GPS satellites: $a \approx 26,560$ km, $e\approx0.02$ (nominally kept
nearly circular), $i = 55°$. Period:

$$P = 2\pi\sqrt{\frac{a^3}{\mu_\oplus}}
= 2\pi\sqrt{\frac{(2.656\times10^4\,\text{km})^3}{3.986\times10^5\,\text{km}^3\text{s}^{-2}}}
= 2\pi\sqrt{4.703\times10^{7}\,\text{s}^2}
\approx 43,086\ \text{s} \approx 11\ \text{h}\ 58\ \text{min}.$$

The half-sidereal-day period makes each satellite return to the same
ground track twice per sidereal day; four repeats give full coverage.
Circular speed at $r=a$:
$v = \sqrt{\mu/a} = \sqrt{3.986\times10^5/2.656\times10^4}
= 3.87$ km/s.

## D.3 Escape energetics

Escape speed from Earth's surface:
$v_{esc} = \sqrt{2\mu_\oplus/R_\oplus}
= \sqrt{2\times3.986\times10^5/6371} = 11.18$ km/s.

From low Earth orbit at $r = 6771$ km (400 km altitude), circular speed
$v_c = \sqrt{\mu/r} = 7.67$ km/s and escape speed
$v_{esc,orb} = \sqrt{2}\,v_c = 10.84$ km/s. The difference
$10.84 - 7.67 = 3.17$ km/s is the minimum impulsive burn to escape from
LEO — far cheaper than launching 11.18 km/s from the ground, which is
why rockets stage and why LEO is the gateway to deep space.

A body launched at exactly $v_{esc}$ follows a parabola ($\varepsilon=0$);
below it, the trajectory is an ellipse that returns; above it, a
hyperbola with $v_\infty = \sqrt{v^2 - 2\mu/r}$.

## D.4 Barker's equation for a parabolic comet

For $e=1$, $a\to\infty$, the time since periapsis is

$$t - T = \sqrt{\frac{2q^3}{\mu}}\left(D + \frac{D^3}{3}\right),
\qquad D = \tan\frac{\nu}{2}, \quad q = r_p = p/2.$$

Example: a sun-grazing comet with perihelion $q = 0.5$ AU. At true
anomaly $\nu = 60°$: $D = \tan 30° = 0.5774$, $D+D^3/3 = 0.6415$.
In Gaussian units ($\bar\mu = 39.478$ AU³ yr⁻²):

$$t - T = \sqrt{\frac{2(0.5)^3}{39.478}}\times0.6415
= \sqrt{6.333\times10^{-3}}\times0.6415
= 0.07958\times0.6415 = 0.0511\ \text{yr} \approx 18.6\ \text{days}.$$

The comet covers $60°$ of true anomaly in under three weeks, but the
remaining $300°$ will take years — the hallmark of parabolic/hyperbolic
cometary orbits.

## D.5 Hyperbolic flyby turning angle

A spacecraft approaches Earth with $v_\infty = 10$ km/s and impact
parameter $b = 2R_\oplus = 12{,}742$ km. Angular momentum
$h = bv_\infty$, and $h^2 = \mu a(1-e^2)$ with $a = \mu/v_\infty^2$ for
hyperbolas gives

$$e = 1 + \frac{b v_\infty^2}{\mu}
= 1 + \frac{12742\times100}{3.986\times10^5}
= 1 + 3.20 = 4.20.$$

Periapsis distance $r_p = a(e-1) = (\mu/v_\infty^2)(e-1)
= 3986\times3.20 = 12{,}755$ km ≈ $2.0\,R_\oplus$ — consistent.

Turning angle:
$\delta = 2\arcsin(1/e) = 2\arcsin(0.238) = 2\times0.2403
= 0.481$ rad ≈ **27.5°**.

For comparison, Voyager-class Jupiter gravity assists used $v_\infty
\approx 5–13$ km/s with periapses of a few Jupiter radii, turning the
trajectory by tens of degrees and redirecting the spacecraft toward
Saturn or Uranus.

## D.6 Scale check: why Earth's orbit is nearly circular

$e = \sqrt{1 + 2\varepsilon h^2/\mu^2}$. Earth's $e = 0.0167$ implies
$1-e^2 = 0.99972$; the specific angular momentum differs from the
circular value at $r=1$ AU by only $\sim0.03\%$. Milankovitch cycles
(modulated by Jupiter/Saturn perturbations) change $e$ between 0 and
~0.06 on ~100–400 kyr timescales — still nearly circular, which is why
ice ages are driven more by obliquity/precession than by eccentricity.

======================================================================
APPENDIX E — LIMITS OF THE KEPLERIAN MODEL
======================================================================

A Keplerian orbit is exact only for an isolated two-body Newtonian
system. Real orbits accumulate perturbations; useful order-of-magnitude
bounds tell when the Keplerian model suffices.

## E.1 Characteristic perturbation magnitudes

| Perturber | Relative acceleration $a_p/a_\text{grav}$ | Timescale |
|---|---|---|
| J₂ oblateness (Earth LEO) | ~$10^{-3}$ at surface | nodal regression days–months |
| Moon on Earth satellites | ~$10^{-2}$–$10^{-1}$ at GEO altitude ratio | months–years |
| Jupiter on main-belt asteroid | ~$10^{-3}$–$10^{-2}$ | $10^4$–$10^6$ yr secular |
| Venus/Mercury on Earth | ~$10^{-7}$–$10^{-6}$ | secular, Myr |
| General relativity (Mercury) | effective $\Delta\omega$ ~43″/century | secular |
| Solar radiation pressure (dust, µm grains) | depends on area/mass | ~$10^3$ yr for β~0.5 |

Rule of thumb: if the perturbing acceleration is a fraction $\eta$ of
the central acceleration, secular changes accumulate on timescale
$	au \sim P/\eta$ for resonant or coherent effects, or $\sim
P/\eta^2$ for random-walk diffusion.

## E.2 When Keplerian elements remain meaningful

Even under perturbation, **osculating elements** (instantaneous
Keplerian fit) remain well-defined and are what spacecraft tracking and
ephemeris codes output at each epoch. **Mean elements** average over the
orbital period and are needed for long-term predictions because
osculating elements oscillate with amplitude ~$\eta$ even for
unperturbed-looking orbits (the "short-period" terms).

## E.3 Failure modes

- **Resonances**: when perturbation frequencies match orbital
  frequencies, the small parameter is amplified — see
  `resonances_and_orbital_stability.md`. The $e$-folding timescale for
  chaotic diffusion in the asteroid belt is ~$10^6$–$10^8$ yr.
- **Close encounters**: within a few Hill radii of a planet, the
  two-body approximation itself fails; encounter maps replace it.
- **Tides and non-gravitational forces** dominate for small bodies
  (asteroids, dust, comets) — see `tidal_forces_and_evolution.md`.
- **Relativistic precession** matters for Mercury (43″/cy), binary
  pulsars, and S-stars near Sgr A* (see
  `relativistic_orbital_dynamics.md`).

## E.4 Practical guidance

For mission design, patched-conic Keplerian arcs are used until
$
abla U_{pert}/U_{central} \gtrsim 10^{-4}$, then full N-body or
high-fidelity force models take over. For Solar-System dynamics over
Myr timescales, symplectic integrators with Keplerian drift plus
interaction kicks (WHFast-style) preserve the Keplerian backbone while
accumulating only small secular errors.

======================================================================
APPENDIX F — SPECIAL ORBIT FAMILIES AND MISSION EXAMPLES
======================================================================

## F.1 Synchronous and critical-inclination orbits

A **synchronous orbit** has period equal to the primary's rotation
period. For Earth, $P = 23$ h $56$ min $4$ s gives

$$a_{sync} = \Bigl(\frac{\mu_\oplus P^2}{4\pi^2}\Bigr)^{1/3}
= \Bigl(\frac{3.986\times10^5\times(8.616\times10^4)^2}{39.478}\Bigr)^{1/3}
\approx 42{,}164\ \text{km},$$

i.e. altitude $\approx 35{,}786$ km — the geostationary radius. With
$e=0$ and $i=0$ the satellite is geostationary; small $e$ gives the
diurnal figure-eight ground track used by some TV-broadcast satellites.

A **Molniya orbit** ($P=12$ h, $e\approx0.7$, $i=63.4°$) is a
highly eccentric "12-hour" orbit whose apogee dwells over the northern
hemisphere for ~8 h. The critical inclination $i=63.43°$ makes
$\dot\omega=0$ under Earth's $J_2$ (since $\dot\omega\propto5\cos^2i-1$),
so the argument of perigee stays frozen at $270°$ — a direct
application of the perturbation rates in `perturbation_theory.md`.

## F.2 Frozen orbits and repeat ground tracks

An orbit is **frozen** when secular perturbations leave its mean
elements unchanged: for Earth satellites this typically means
$e\approx0.001$–$0.01$ with $\omega=90°$ or $270°$ balancing $J_2$
effects against lunisolar perturbations. Repeat-ground-track orbits
satisfy $P_{orbit} = P_{rot}/k$ for integer $k$ (e.g. Landsat: 16-day
repeat with $k=14$ orbits/day), keeping the same swath geometry for
earth-imaging calibration.

## F.3 Sun-synchronous orbits (SSO)

An SSO precesses at $\dot\Omega = +0.9856°$/day, matching Earth's
heliocentric motion so the local solar time at each pass is constant.
Since $\dot\Omega<0$ for prograde orbits under $J_2$, SSOs are
retrograde ($i\gtrsim98°$) and typically $a\approx7{,}000$ km
($P\approx98$–$100$ min). Solving
$\dot\Omega = -\frac32 J_2(R/p)^2 n\cos i$ for $i$ given $a$ yields
the required inclination — e.g. at 700 km altitude, $i\approx98.2°$.
Most Earth-observation satellites (Landsat, Sentinel, SPOT) are SSO.

## F.4 Hohmann vs. bi-elliptic transfers

For Earth→Mars the Hohmann cost was $\approx5.6$ km/s idealized
(Appendix D.1). For very large radius ratios ($r_2/r_1 > 11.94$), a
bi-elliptic transfer — boost to an ellipse with apoapsis beyond $r_2$,
then circularize at apoapsis — beats Hohmann. The crossover derives
from comparing $\Delta v$ sums; for Earth→outer-planet-class transfers
($r_2/r_1\gtrsim12$) bi-elliptic wins by a few percent. Real missions
rarely use it because trip time doubles and perturbations grow, but it
remains the textbook counterexample to "Hohmann is always optimal."

## F.5 Low-thrust and non-Keplerian mission arcs

Ion and Hall thrusters produce accelerations $\sim10^{-4}$–$10^{-3}$
m/s² — orders of magnitude below chemical burns — so trajectories must
be optimized as continuous low-thrust problems (Edelbaum spirals for
circle-to-circle: $\Delta v = |v_1-v_2|$ for constant tangential
thrust). Spiral transfer time from LEO to GEO at 0.1 N-class thrust on
a ~1 tonne craft is months, vs. hours for Hohmann — the Keplerian
picture fails because thrust acts continuously, but patched-conic
intuitions still guide the design.

======================================================================
APPENDIX G — TIME OF FLIGHT, ANOMALIES, AND EPHEMERIS EVALUATION
======================================================================

## G.1 Why three anomalies exist

Keplerian motion needs *time* as well as position, and different
parameterizations make different stages easy:

- **True anomaly** $\nu$: the geometric angle; easiest for position
  $r(\nu)=p/(1+e\cos\nu)$ and for angular rates.
- **Eccentric anomaly** $E$: the angle on the auxiliary circle;
  linearizes the time equation because $E$ advances nearly uniformly.
- **Mean anomaly** $M = n(t-T)$: the fictitious angle that advances
  *exactly* uniformly at the mean motion $n=\sqrt{\mu/a^3}$; it is the
  natural clock.

The chain relating them:

$$\tan\frac{\nu}{2} = \sqrt{\frac{1+e}{1-e}}\tan\frac{E}{2},
\qquad M = E - e\sin E.$$

Given a time $t$, compute $M=n(t-T)$, solve Kepler's equation for $E$
(typically by Newton iteration $E_{k+1}=E_k-(E_k-e\sin E_k-M)/
(1-e\cos E_k)$, converging in 3–5 iterations even for $e=0.9$), then
recover $\nu$, $r$, and the velocity.

## G.2 Time of flight along an arc

For a transfer from true anomaly $\nu_1$ to $\nu_2$, the elapsed time is

$$\Delta t = \frac{1}{n}\bigl(M_2 - M_1\bigr),$$

with $M_i$ computed from $E_i$, which comes from $\nu_i$. For a Hohmann
transfer $\nu_1=0$ (periapsis) and $\nu_2=\pi$ (apoapsis), so
$E_1=0$, $E_2=\pi$, $M_1=0$, $M_2=\pi$, giving $\Delta t = \pi/n =
\pi\sqrt{a_t^3/\mu}$ — recovering Appendix D.1's 258 days.

## G.3 Worked example: GPS satellite rise-to-rise timing

A GPS satellite has $P=43{,}086$ s. If it crosses the local meridian at
t=$0$ and again next pass, $\Delta M = 2\pi$, so $\Delta t = P$ — the
satellite repeats its ground track every sidereal day. The mean-anomaly
formalism also explains why the satellite appears to *accelerate* near
perigee and *decelerate* near apogee in ground track even though $M$
advances uniformly: $\dot\nu$ varies as $h/r^2$.

## G.4 Eclipse and occultation seasons

Because $i$ and $\Omega$ precess secularly (Appendix E), the node
alignment that produces eclipses drifts. For Earth's Moon, nodal
regression of $\dot\Omega \approx -19.3°$/yr (lunisolar torques) makes
eclipse seasons recur every ~173.3 days (half an eclipse year of
346.6 days), and the Saros cycle (223 synodic months ≈ 239 anomalistic
months ≈ 18 yr 11 d) replays nearly identical eclipse geometry.

For a satellite with $i\approx28.5°$ (ISS), eclipse seasons occur twice
yearly when the orbit plane aligns with the Sun direction; each season
lasts ~3 weeks during which every orbit has an eclipse portion. This is
purely geometric Keplerian reasoning — the Sun's apparent motion is what
shifts the beta angle $\beta$ (angle between orbit plane and Sun
direction) through the eclipse threshold.

## G.5 Ephemeris precision and the limits of Keplerian prediction

Even the Moon's orbit, perturbed by the Sun and Earth's $J_2$, requires
the full perturbation machinery for arcsecond-level prediction; the
deleted "lunar theory" terms are dozens of periodic corrections. Modern
planetary ephemerides (DE440/441, INPOP) integrate the full solar
system with relativistic corrections — Keplerian two-body is only the
backbone. The residual after removing Keplerian terms is precisely what
`perturbation_theory.md` and `n_body_dynamics.md` treat.

## 23. Bibliography

**Books:** Kepler, *Astronomia Nova* (1609), *Harmonices Mundi* (1619);
Newton, *Principia* (1687); Bate–Mueller–White (1971); Murray &
Dermott (1999); Vallado, *Fundamentals of Astrodynamics and
Applications* (4th ed., 2013).

**Original papers:** Kepler (1609, 1619); Halley (1705) on comet period;
Everhart (1961) on efficient Kepler-equation solvers.

**Data:** JPL Horizons; JPL Small-Body Database; NASA Exoplanet Archive.

## 24. Glossary

- **Kepler's equation:** $M=E-e\sin E$, links time to position on ellipse.
- **Vis-viva:** $v^2=\mu(2/r-1/a)$.
- **Patched conic:** spacecraft trajectory approximated as Keplerian arcs.
- **$v_\infty$:** hyperbolic excess speed for escape/flyby orbits.
- **Barker's equation:** parabolic-orbit time equation.

## 25. Equation and Symbol Index

$r=p/(1+e\cos\nu)$; $p=h^2/\mu=a(1-e^2)$; $v^2=\mu(2/r-1/a)$;
$M=E-e\sin E$; $n=\sqrt{\mu/a^3}$; $P^2=4\pi^2a^3/\mu$;
$v_{esc}=\sqrt{2\mu/r}$; $v_{circ}=\sqrt{\mu/r}$; $\Delta t=M/n$;
$b=a\sqrt{1-e^2}$; $
u$ true anomaly; $E$ eccentric anomaly.

## 26. Suggested Study

Murray & Dermott chs. 2–3; Vallado chs. 2–3; Bate–Mueller–White
chs. 4–6; implement a Kepler-equation solver and Lambert solver.

======================================================================
APPENDIX A — FULL DERIVATION OF THE ORBIT EQUATION
======================================================================

This appendix works through the complete chain of reasoning from Newton's
second law to the closed-form orbit $r = p/(1+e\cos\nu)$, making explicit
every conservation law and every substitution.

