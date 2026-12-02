---
domain_id: AA-39-001
title: Master Astronomical Equations and Models Archive
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: equations_models_specialist
evidence_labels: [THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, EXPERIMENTALLY ESTABLISHED, PRELIMINARY]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/39_EQUATIONS_AND_MODELS/equations.md
document_type: document
last_reviewed: 2026-11-24
---

# Master Astronomical Equations and Models Archive









## Abstract

This archive collects the governing and diagnostic equations used throughout
modern astronomy and astrophysics. It is organized by physical domain rather
than by derivation, so that an observer, modeler, or student can locate the
canonical expression together with its symbols, units, dimensional checks,
assumptions, interpretation, numerical examples, extensions, and limitations.
Each entry is tagged as an exact law, approximation, empirical relation,
phenomenical model, or speculative model where appropriate. The companion
machine-readable index is `equations.csv`.

**Keywords:** astrophysical equations, governing equations, stellar structure,
cosmology, black holes, gravitational waves, plasma physics, radiative
transfer, planetary atmospheres.

## Scope, method, and notation

The archive emphasizes equations that recur across departments. It does not
attempt to reproduce every specialized numerical scheme; instead it records
the closed-form laws, scaling relations, and standard approximations that
underlie simulations and observations. Constants are CODATA/IUGG values where
needed: $G=6.67430\times10^{-11}\,\mathrm{m^3\,kg^{-1}\,s^{-2}}$,
$c=299\,792\,458\,\mathrm{m\,s^{-1}}$,
$h=6.62607015\times10^{-34}\,\mathrm{J\,s}$,
$k_B=1.380649\times10^{-23}\,\mathrm{J\,K^{-1}}$,
$\sigma_{\rm SB}=5.670374419\times10^{-8}\,\mathrm{W\,m^{-2}\,K^{-4}}$,
$M_\odot=1.98847\times10^{30}\,\mathrm{kg}$,
$R_\odot=6.957\times10^8\,\mathrm{m}$,
$L_\odot=3.828\times10^{26}\,\mathrm{W}$,
$1\,\mathrm{AU}=1.495978707\times10^{11}\,\mathrm{m}$,
$1\,\mathrm{yr}=365.25\,\mathrm{d}=3.15576\times10^7\,\mathrm{s}$,
$M_\oplus=5.9722\times10^{24}\,\mathrm{kg}$,
$R_\oplus=6.371\times10^6\,\mathrm{m}$,
$\sigma_T=6.6524587321\times10^{-29}\,\mathrm{m^2}$,
$m_e=9.1093837015\times10^{-31}\,\mathrm{kg}$,
$e=1.602176634\times10^{-19}\,\mathrm{C}$,
$m_p=1.67262192369\times10^{-27}\,\mathrm{kg}$,
and $H_0\simeq70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}
=2.27\times10^{-18}\,\mathrm{s^{-1}}$ for worked examples.

Equation classes used below:

- **EXACT_LAW** — follows directly from a stated physical law or definition.
- **APPROXIMATION** — controlled expansion, thin/slow/weak-field limit, or
  standard perturbative result.
- **EMPIRICAL** — calibrated relation with limited physical derivation.
- **MODEL** — useful idealization whose parameters are fitted or assumed.
- **DEFINITION** — operational definition, estimator, or normalized parameter
  rather than a dynamical law.
- **SPECULATIVE** — proposed relation not yet established as fundamental.

Each entry uses SI units unless another unit is stated. A worked example is
provided for every entry; examples are illustrative calculations, not claims
of new measurements.

## 1. Celestial mechanics

### EQ-CM-001 — Newtonian gravitational acceleration

- **Class/status:** EXACT_LAW (Newtonian point-mass approximation).
- **Expression:**
  \[
  \mathbf a=-\frac{GM}{r^{2}}\hat{\mathbf r}
  \qquad\text{or}\qquad
  \ddot{\mathbf r}=-\frac{\mu}{r^{3}}\mathbf r .
  \]
- **Symbols and units:** $\mathbf a$ acceleration [m s$^{-2}$]; $G$ gravitational constant [m$^3$ kg$^{-1}$ s$^{-2}$]; $M$ attracting mass [kg]; $\mathbf r$ position vector from attractor [m]; $r=|\mathbf r|$ [m]; $\mu=GM$ gravitational parameter [m$^3$ s$^{-2}$].
- **Dimensional analysis:** $GM/r^2$ has units $(\mathrm{m^3\,kg^{-1}\,s^{-2}})(\mathrm{kg})/(\mathrm{m^2})=\mathrm{m\,s^{-2}}$.
- **Assumptions:** spherical or distant point mass, nonrelativistic speeds, instantaneous action, no pressure, radiation, or third-body force in the reduced problem.
- **Derivation sketch:** Newton's inverse-square law gives force magnitude $F=GMm/r^2$; dividing by test mass $m$ gives acceleration. For an extended spherical body, the shell theorem reduces exterior gravity to that of a point mass.
- **Interpretation:** acceleration points toward the mass and falls as $r^{-2}$; it is the seed of orbital mechanics.
- **Validity:** excellent for weak fields, $GM/(rc^2)\ll1$, and $v\ll c$; planetary and most binary-star dynamics.
- **Applications:** orbit determination, spacecraft navigation, planetary ephemerides, galactic dynamics.
- **Worked example:** Earth's surface gravity from the Sun at 1 AU is $GM_\odot/(1\,\mathrm{AU})^2=1.327\times10^{20}/(1.496\times10^{11})^2=5.93\times10^{-3}\,\mathrm{m\,s^{-2}}$, about $6.0\times10^{-4}\,g_\oplus$.
- **Extensions:** post-Newtonian corrections, $N$-body equations, relativistic geodesics.
- **Limitations:** fails near compact objects, for rapidly rotating masses without added potentials, and when non-gravitational forces dominate.
- **References:** Murray & Dermott, *Solar System Dynamics* (1999); Bate, Mueller & White, *Fundamentals of Astrodynamics* (1971).

### EQ-CM-002 — Gravitational parameter

- **Class/status:** EXACT_LAW.
- **Expression:**
  \[
  \mu=GM .
  \]
- **Symbols and units:** $\mu$ gravitational parameter [m$^3$ s$^{-2}$]; $G$ [m$^3$ kg$^{-1}$ s$^{-2}$]; $M$ [kg].
- **Dimensional analysis:** $(\mathrm{m^3\,kg^{-1}\,s^{-2}})(\mathrm{kg})=\mathrm{m^3\,s^{-2}}$.
- **Assumptions:** Newtonian gravity; mass distribution effectively spherical for exterior orbits.
- **Derivation sketch:** defined by factoring mass out of Newton's law so two-body dynamics depend only on $\mu$.
- **Interpretation:** the orbital "strength" of a body; test-particle trajectories cannot distinguish $G$ and $M$ separately.
- **Validity:** same domain as Newtonian gravity.
- **Applications:** ephemerides, orbit fitting, pulsar timing, spacecraft operations.
- **Worked example:** $\mu_\odot=6.67430\times10^{-11}(1.98847\times10^{30})=1.32716\times10^{20}\,\mathrm{m^3\,s^{-2}}$.
- **Extensions:** relativistic parameter $GM/c^2$ defines length scales.
- **Limitations:** for extended or nonspherical bodies, higher multipoles are needed.
- **References:** IAU nominal solar mass parameter; Murray & Dermott (1999).

### EQ-CM-003 — Kepler's third law

- **Class/status:** EXACT_LAW for a two-body Newtonian Kepler orbit.
- **Expression:**
  \[
  P^{2}=\frac{4\pi^{2}a^{3}}{\mu},
  \qquad\text{equivalently}\qquad
  P=2\pi\sqrt{\frac{a^{3}}{GM}} .
  \]
- **Symbols and units:** $P$ orbital period [s]; $a$ semi-major axis [m]; $\mu=G(m_1+m_2)$ [m$^3$ s$^{-2}$].
- **Dimensional analysis:** $a^3/\mu$ has units $\mathrm{m^3}/(\mathrm{m^3\,s^{-2}})=\mathrm{s^2}$.
- **Assumptions:** isolated two-body system, Newtonian inverse-square force, bound Keplerian ellipse.
- **Derivation sketch:** angular momentum conservation plus the orbit equation $r=p/(1+e\cos f)$ gives area swept per unit time constant; integrating one period yields Kepler's second law, and combining with the virial/energy relation gives the third law.
- **Interpretation:** orbital period depends only on the size of the orbit and total mass, not on eccentricity or planet mass.
- **Validity:** weak field, $v\ll c$, negligible perturbations over the period.
- **Applications:** planetary masses, exoplanet periods, binary-star masses, satellite periods.
- **Worked example:** for Earth, $a=1.496\times10^{11}\,\mathrm{m}$ and $\mu_\odot=1.32716\times10^{20}\,\mathrm{m^3\,s^{-2}}$, giving $P=2\pi\sqrt{(1.496\times10^{11})^3/1.32716\times10^{20}}=3.156\times10^7\,\mathrm{s}=1.000\,\mathrm{yr}$.
- **Extensions:** post-Newtonian period corrections, three-body resonances, relativistic binaries.
- **Limitations:** perturbed orbits require osculating-element integration; massive extended bodies need quadrupole terms.
- **References:** Newton, *Principia* (1687); Murray & Dermott (1999).

### EQ-CM-004 — Vis-viva equation

- **Class/status:** EXACT_LAW for Newtonian two-body motion.
- **Expression:**
  \[
  v^{2}=\mu\left(\frac{2}{r}-\frac{1}{a}\right),
  \]
  where $v=|\dot{\mathbf r}|$.
- **Symbols and units:** $v$ speed [m s$^{-1}$]; $r$ instantaneous separation [m]; $a$ semi-major axis [m]; $\mu$ [m$^3$ s$^{-2}$].
- **Dimensional analysis:** $\mu/r$ and $\mu/a$ both have units $(\mathrm{m^3\,s^{-2}})/(\mathrm{m})=\mathrm{m^2\,s^{-2}}=v^2$.
- **Assumptions:** Newtonian gravity, fixed two-body energy, Keplerian orbit.
- **Derivation sketch:** energy conservation $\varepsilon=v^2/2-\mu/r$ combined with $\varepsilon=-\mu/(2a)$ for a bound orbit yields vis-viva. It also applies to hyperbolic orbits with negative energy interpretation handled through $a<0$ conventions.
- **Interpretation:** speed at any radius is fixed by orbit size; it is the workhorse of impulsive maneuvers.
- **Validity:** Newtonian point-mass two-body problem.
- **Applications:** transfer orbits, flyby targeting, escape trajectories, asteroid close approaches.
- **Worked example:** a Hohmann-like ellipse with $a=2.0\times10^{11}\,\mathrm{m}$ around the Sun at perihelion $r=1.5\times10^{11}\,\mathrm{m}$ has $v=\sqrt{1.32716\times10^{20}(2/1.5\times10^{11}-1/2.0\times10^{11})}=4.07\times10^4\,\mathrm{m\,s^{-1}}$.
- **Extensions:** post-Newtonian corrections for compact binaries.
- **Limitations:** invalid for strong gravity or non-Keplerian perturbations without averaging.
- **References:** Bate, Mueller & White (1971); Vallado, *Fundamentals of Astrodynamics and Applications* (2013).

### EQ-CM-005 — Specific orbital energy

- **Class/status:** EXACT_LAW.
- **Expression:**
  \[
  \varepsilon=\frac{v^{2}}{2}-\frac{\mu}{r}=-\frac{\mu}{2a}.
  \]
- **Symbols and units:** $\varepsilon$ specific mechanical energy [J kg$^{-1}$ = m$^2$ s$^{-2}$]; $v$ [m s$^{-1}$]; $r,a$ [m]; $\mu$ [m$^3$ s$^{-2}$].
- **Dimensional analysis:** $v^2$ and $\mu/r$ are both m$^2$ s$^{-2}$.
- **Assumptions:** conservative Newtonian gravity, no non-gravitational work.
- **Derivation sketch:** kinetic plus gravitational potential energy per unit mass is conserved; for a Kepler ellipse the virial theorem fixes $\varepsilon=-\mu/(2a)$.
- **Interpretation:** negative energy means bound orbit; zero energy is parabolic escape; positive energy is hyperbolic.
- **Validity:** Newtonian two-body problem.
- **Applications:** orbit classification, capture/escape criteria, binary energetics.
- **Worked example:** Earth's orbital specific energy is $-1.32716\times10^{20}/(2\times1.496\times10^{11})=-4.434\times10^8\,\mathrm{J\,kg^{-1}}$.
- **Extensions:** relativistic energy includes rest mass and spin/orbital coupling.
- **Limitations:** does not include radiation reaction or tidal dissipation unless modeled.
- **References:** Murray & Dermott (1999); Shapiro & Teukolsky (1983).

### EQ-CM-006 — Specific angular momentum

- **Class/status:** EXACT_LAW.
- **Expression:**
  \[
  \mathbf h=\mathbf r\times\mathbf v,
  \qquad
  h=\sqrt{\mu p}=\sqrt{\mu a(1-e^{2})},
  \]
  where $p=a(1-e^2)$ is the semi-latus rectum.
- **Symbols and units:** $\mathbf h$ specific angular momentum [m$^2$ s$^{-1}$]; $p$ [m]; $e$ dimensionless.
- **Dimensional analysis:** $r\times v$ has units $\mathrm{m\cdot m\,s^{-1}}=\mathrm{m^2\,s^{-1}}$.
- **Assumptions:** central Newtonian force; motion confined to a plane.
- **Derivation sketch:** torque $\mathbf r\times\mathbf F=0$ for a central force, so $d\mathbf h/dt=0$. Combining $h=r^2\dot f$ with the orbit equation gives $h=\sqrt{\mu p}$.
- **Interpretation:** $h$ fixes orbital plane and areal rate; Kepler's second law is $dA/dt=h/2$.
- **Validity:** Newtonian central-force problem.
- **Applications:** orbit geometry, spin-orbit alignment, tidal evolution.
- **Worked example:** Earth's specific orbital angular momentum is $\sqrt{1.32716\times10^{20}(1.496\times10^{11})(1-0.0167^2)}\simeq4.46\times10^{15}\,\mathrm{m^2\,s^{-1}}$.
- **Extensions:** post-Newtonian spin-orbit coupling in compact binaries.
- **Limitations:** non-central forces (oblateness, radiation pressure, tides) change $h$.
- **References:** Murray & Dermott (1999); Poisson & Will, *Gravity* (2014).

### EQ-CM-007 — Eccentricity vector

- **Class/status:** EXACT_LAW.
- **Expression:**
  \[
  \mathbf e=\frac{\mathbf v\times\mathbf h}{\mu}-\hat{\mathbf r},
  \qquad e=|\mathbf e|.
  \]
- **Symbols and units:** $\mathbf e$ eccentricity vector [dimensionless]; $\hat{\mathbf r}$ unit radial vector.
- **Dimensional analysis:** $(v h)/\mu$ has units $(\mathrm{m\,s^{-1}}\cdot\mathrm{m^2\,s^{-1}})/(\mathrm{m^3\,s^{-2}})=1$.
- **Assumptions:** Newtonian Kepler orbit.
- **Derivation sketch:** differentiating $\mathbf e$ shows it is constant because the central inverse-square force preserves both energy and angular momentum; its direction points to periapsis.
- **Interpretation:** a compact vector representation of orbit shape and orientation.
- **Validity:** two-body Newtonian problem.
- **Applications:** orbit determination, perturbation theory, guidance.
- **Worked example:** for a circular orbit $e=0$; Mercury's $e\simeq0.2056$ gives perihelion advance context in GR tests.
- **Extensions:** post-Newtonian osculating eccentricity in compact binaries.
- **Limitations:** eccentricity is osculating and changes under perturbations.
- **References:** Murray & Dermott (1999); Battin, *An Introduction to the Mathematics and Methods of Astrodynamics* (1999).

### EQ-CM-008 — Escape velocity

- **Class/status:** EXACT_LAW within Newtonian mechanics.
- **Expression:**
  \[
  v_{\rm esc}=\sqrt{\frac{2\mu}{r}} .
  \]
- **Symbols and units:** $v_{\rm esc}$ speed [m s$^{-1}$]; $\mu$ [m$^3$ s$^{-2}$]; $r$ distance from center [m].
- **Dimensional analysis:** $\mu/r$ gives $\mathrm{m^2\,s^{-2}}$.
- **Assumptions:** nonrelativistic speed, negligible atmospheric drag, isolated spherical mass.
- **Derivation sketch:** set total specific energy $\varepsilon=0$ in $\varepsilon=v^2/2-\mu/r$; solving for $v$ gives $v_{\rm esc}=\sqrt{2\mu/r}$.
- **Interpretation:** minimum speed at radius $r$ to reach infinity with zero residual speed.
- **Validity:** Newtonian weak field.
- **Applications:** launch vehicles, atmospheric escape, exoplanet retention, supernova ejecta.
- **Worked example:** Earth's surface escape speed is $\sqrt{2(3.986\times10^{14})/(6.371\times10^6)}=1.119\times10^4\,\mathrm{m\,s^{-1}}=11.2\,\mathrm{km\,s^{-1}}$.
- **Extensions:** relativistic escape requires energy-at-infinity arguments; photon escape defines horizons.
- **Limitations:** atmospheric drag and oblateness can change effective escape speed.
- **References:** Bate, Mueller & White (1971); Carroll & Ostlie (2017).

### EQ-CM-009 — Hill radius

- **Class/status:** APPROXIMATION for the restricted three-body problem.
- **Expression:**
  \[
  r_H\simeq a(1-e)\left(\frac{m}{3M}\right)^{1/3},
  \]
  often written $r_H=a(\mu/3)^{1/3}$ for circular orbits.
- **Symbols and units:** $r_H$ Hill radius [m]; $a$ orbital semi-major axis of secondary around primary [m]; $e$ orbital eccentricity; $m$ secondary mass [kg]; $M$ primary mass [kg].
- **Dimensional analysis:** dimensionless mass ratio raised to $1/3$ times a length.
- **Assumptions:** circular or nearly circular orbit, $m\ll M$, restricted approximation, Hill sphere small compared with $a$.
- **Derivation sketch:** balance secondary gravity against the tidal difference of the primary across the Hill sphere; the resulting zero-velocity boundary is approximately spherical with radius $(m/3M)^{1/3}a$.
- **Interpretation:** approximate region where a satellite can remain bound to the secondary rather than the primary.
- **Validity:** low-eccentricity, hierarchical three-body systems; eccentric orbits use the $(1-e)$ correction.
- **Applications:** satellite stability, rings and irregular moons, planetesimal feeding zones, exomoon searches.
- **Worked example:** Earth's Hill radius around the Sun is about $1.496\times10^{11}(5.972\times10^{24}/(3\times1.989\times10^{30}))^{1/3}\simeq1.5\times10^9\,\mathrm{m}\simeq0.010\,\mathrm{AU}$.
- **Extensions:** numerical Hill surfaces for eccentric/inclined orbits.
- **Limitations:** approximate; radiation pressure, oblateness, and strong perturbations shrink stable zones.
- **References:** Murray & Dermott (1999); Domingos et al., Hill-sphere studies in exoplanet dynamics.

### EQ-CM-010 — Roche limit

- **Class/status:** MODEL/APPROXIMATION depending on rigidity and dissipation.
- **Expression:**
  \[
  d_{\rm Roche}\simeq R_M\left(\frac{2\rho_M}{\rho_m}\right)^{1/3}
  \]
  for a rigid satellite of mean density $\rho_m$ orbiting a primary of radius $R_M$ and density $\rho_M$; a fluid variant uses a different coefficient of order unity.
- **Symbols and units:** $d_{\rm Roche}$ center-to-center distance [m]; $R_M$ primary radius [m]; densities [kg m$^{-3}$].
- **Dimensional analysis:** density ratio is dimensionless, so the result is a length.
- **Assumptions:** synchronous rotation, small satellite, neglect material strength for the fluid case, primary much larger than satellite.
- **Derivation sketch:** tidal stretching across the satellite balances self-gravity at the Roche distance; solving for separation gives the density scaling.
- **Interpretation:** inside this distance tides can disrupt or prevent accretion of a self-gravitating body.
- **Validity:** order-of-magnitude for planetary rings and tidal disruption events.
- **Applications:** Saturn's rings, tidal disruption of stars by black holes, formation of satellites.
- **Worked example:** for Earth–Moon densities $\rho_\oplus=5514\,\mathrm{kg\,m^{-3}}$ and $\rho_{\rm Moon}=3344\,\mathrm{kg\,m^{-3}}$, $d_{\rm Roche}\simeq6.371\times10^6(2\times5514/3344)^{1/3}=8.0\times10^6\,\mathrm{m}$, well inside the Moon's orbit.
- **Extensions:** detailed hydrodynamic simulations for stellar TDEs.
- **Limitations:** coefficient depends on internal strength, rotation, and mass ratio.
- **References:** Chandrasekhar, *Ellipsoidal Figures of Equilibrium* (1969); Guillochon et al. on TDEs.

### EQ-CM-011 — Tidal acceleration

- **Class/status:** APPROXIMATION to first order in body radius over separation.
- **Expression:**
  \[
  \Delta \mathbf a_{\rm tide}\simeq
  \frac{GM}{R^3}\left[3(\hat{\mathbf R}\cdot\mathbf s)\hat{\mathbf R}-\mathbf s\right],
  \]
  or for an order-of-magnitude estimate $\Delta a\sim 2GMR/R^3$ across a body of radius $R$ at distance $d$.
- **Symbols and units:** $\Delta a$ differential acceleration [m s$^{-2}$]; $M$ perturber mass [kg]; $d$ separation [m]; $\mathbf s$ vector from body center to surface point [m].
- **Dimensional analysis:** $(GM/d^3)s$ gives $(\mathrm{m^3\,s^{-2}}/\mathrm{m^3})(\mathrm{m})=\mathrm{m\,s^{-2}}$.
- **Assumptions:** rigid or hydrostatic response modeled later, $s\ll d$, Newtonian gravity.
- **Derivation sketch:** expand the perturber's gravitational acceleration across the finite body and subtract the acceleration of the center of mass; the leading term is the tidal tensor.
- **Interpretation:** stretching along the line of centers and compression perpendicular to it.
- **Validity:** $s/d\ll1$; strong tides or relativistic fields require full treatments.
- **Applications:** tidal locking, orbital decay, tidal heating, Love-number inversions.
- **Worked example:** the Moon's tidal acceleration across Earth's diameter at lunar distance $3.844\times10^8\,\mathrm{m}$ is roughly $2(3.986\times10^{14})(6.371\times10^6)/(3.844\times10^8)^3\simeq9.0\times10^{-5}\,\mathrm{m\,s^{-2}}$, about $10^{-5}g$.
- **Extensions:** frequency-dependent Love numbers, dynamical tides, relativistic tides.
- **Limitations:** neglects deformation feedback unless coupled to structural models.
- **References:** Murray & Dermott (1999); Efroimsky & Lainey, ARAA (2007).

### EQ-CM-012 — Restricted three-body equation of motion

- **Class/status:** EXACT_LAW for the circular restricted three-body problem.
- **Expression:**
  \[
  \ddot{\mathbf r}+2\boldsymbol\Omega\times\dot{\mathbf r}
  =-\nabla\Phi,\qquad
  \Phi=-\frac{GM_1}{|\mathbf r-\mathbf r_1|}
       -\frac{GM_2}{|\mathbf r-\mathbf r_2|}
       -\frac12\Omega^2|\mathbf r|^2 ,
  \]
  in the frame rotating with angular velocity $\boldsymbol\Omega$.
- **Symbols and units:** $\mathbf r$ position of test particle in rotating frame [m]; $\mathbf r_i$ primary positions [m]; $\Omega$ orbital angular speed [s$^{-1}$]; $\Phi$ effective potential per unit mass [m$^2$ s$^{-2}$].
- **Dimensional analysis:** each term in $\ddot{\mathbf r}$ has units m s$^{-2}$; $\nabla\Phi$ likewise.
- **Assumptions:** two massive primaries on circular orbits, test particle mass negligible, co-rotating frame.
- **Derivation sketch:** transform Newtonian equations to the rotating frame; Coriolis and centrifugal terms combine into an effective potential.
- **Interpretation:** determines zero-velocity surfaces, Lagrange points, and chaotic regions.
- **Validity:** circular restricted problem; eccentric primaries need elliptic extensions.
- **Applications:** spacecraft libration-point missions, Trojan asteroids, circumbinary planets.
- **Worked example:** for Earth–Moon, $\Omega=2\pi/(27.3216\,\mathrm{d})=2.66\times10^{-6}\,\mathrm{s^{-1}}$ and $a=3.844\times10^8\,\mathrm{m}$.
- **Extensions:** elliptic restricted problem, four-body systems, dissipative effects.
- **Limitations:** test-particle approximation fails for comparable masses or massive debris disks.
- **References:** Szebehely, *Theory of Orbits* (1967); Murray & Dermott (1999).

### EQ-CM-013 — Jacobi constant

- **Class/status:** EXACT_LAW in the circular restricted three-body problem.
- **Expression:**
  \[
  C_J=2U-v^{2},
  \qquad
  U=\frac12\Omega^2(x^2+y^2)+\frac{GM_1}{r_1}+\frac{GM_2}{r_2},
  \]
  with $v^2=\dot x^2+\dot y^2+\dot z^2$.
- **Symbols and units:** $C_J$ Jacobi constant [m$^2$ s$^{-2}$]; $U$ effective potential [m$^2$ s$^{-2}$]; coordinates [m]; $v$ rotating-frame speed [m s$^{-1}$].
- **Dimensional analysis:** $U$ and $v^2$ are both specific energy units.
- **Assumptions:** circular restricted three-body problem, autonomous rotating frame.
- **Derivation sketch:** the equations derive from a Lagrangian with no explicit time dependence in the rotating frame, so Jacobi's integral is conserved.
- **Interpretation:** particle motion is confined to regions where $C_J\le 2U$; changes in $C_J$ reveal forbidden regions.
- **Validity:** circular restricted problem only.
- **Applications:** mission design, stability maps, capture criteria.
- **Worked example:** at Earth–Moon L1 the effective potential can be evaluated numerically; trajectories with $C_J$ below the L1 saddle cannot cross to the far side.
- **Extensions:** no exact analogue in elliptic or dissipative systems.
- **Limitations:** does not imply stability, only energy-like confinement.
- **References:** Szebehely (1967); Koon et al., *Dynamical Systems, the Three-Body Problem and Space Mission Design* (2011).

### EQ-CM-014 — Lagrange-point distance approximation

- **Class/status:** APPROXIMATION for small mass ratio.
- **Expression:**
  \[
  r_{L1,L2}\simeq a\left(\frac{\mu}{3}\right)^{1/3},
  \qquad
  \mu=\frac{m_2}{m_1+m_2},
  \]
  measured from the secondary along and opposite the primary–secondary line.
- **Symbols and units:** $r_{L1,L2}$ distance [m]; $a$ primary–secondary separation [m]; $\mu$ dimensionless mass ratio.
- **Dimensional analysis:** dimensionless cube root times length.
- **Assumptions:** $m_2\ll m_1$, circular orbit, collinear libration points.
- **Derivation sketch:** linearize the restricted three-body equations near the secondary; the balance of secondary gravity and tidal terms gives the Hill-scale distance.
- **Interpretation:** L1 and L2 lie near the edge of the secondary's Hill sphere.
- **Validity:** good to leading order for planetary satellites and star–planet systems; refine numerically for large $\mu$.
- **Applications:** spacecraft parking orbits, telescope placement, exoplanet L1/L2 studies.
- **Worked example:** Earth–Moon $\mu=7.349\times10^{22}/(5.972\times10^{24}+7.349\times10^{22})=0.01215$; $(\mu/3)^{1/3}=0.159$, so $r\simeq6.1\times10^7\,\mathrm{m}$, close to the actual L1/L2 distances.
- **Extensions:** exact numerical roots of the quintic libration-point equations.
- **Limitations:** breaks down for comparable masses and eccentric orbits.
- **References:** Murray & Dermott (1999); Richardson, *Celestial Mechanics* lecture notes on libration points.

### EQ-CM-015 — Gauss variational equation for semi-major axis

- **Class/status:** EXACT_LAW within perturbation theory for osculating elements.
- **Expression:**
  \[
  \frac{da}{dt}=\frac{2}{n\sqrt{1-e^2}}
  \left[e\sin f\,R+\frac{p}{r}T\right],
  \]
  where $R,T$ are radial and transverse perturbing accelerations [m s$^{-2}$], $f$ true anomaly, $p=a(1-e^2)$, and $n=\sqrt{\mu/a^3}$.
- **Symbols and units:** $a$ [m]; $t$ [s]; $n$ [s$^{-1}$]; accelerations [m s$^{-2}$].
- **Dimensional analysis:** $(1/n)a$ has units of length per time after the bracket is divided by acceleration units consistently; the full expression yields m s$^{-1}$.
- **Assumptions:** perturbing acceleration small compared with central gravity, osculating Keplerian elements, Newtonian gravity.
- **Derivation sketch:** differentiate the energy relation and project the perturbing acceleration onto radial and transverse directions; eliminate $dr/dt$ using angular momentum conservation.
- **Interpretation:** only work done by the perturbation changes orbital energy; transverse thrust is most effective near periapsis.
- **Validity:** first-order perturbation theory; can be averaged for long-term evolution.
- **Applications:** low-thrust trajectory design, planetary migration, satellite drag.
- **Worked example:** a constant transverse acceleration $T=10^{-5}\,\mathrm{m\,s^{-2}}$ at circular orbit radius $a$ gives $\dot a\simeq2T/(n\sqrt{1-e^2})$; for LEO $n\simeq1.1\times10^{-3}\,\mathrm{s^{-1}}$, $\dot a\simeq0.018\,\mathrm{m\,s^{-1}}$.
- **Extensions:** full set of Gauss planetary equations for all six elements.
- **Limitations:** singular at $e=1$ and inadequate for resonant or strongly chaotic evolution.
- **References:** Battin (1999); Murray & Dermott (1999).

### EQ-CM-016 — Relativistic perihelion precession

- **Class/status:** APPROXIMATION to first post-Newtonian order.
- **Expression:**
  \[
  \Delta\omega_{\rm GR}=\frac{6\pi GM}{a(1-e^2)c^2}
  \]
  per orbit, or $\dot\omega=3nGM/[a(1-e^2)c^2]$ for small precession per orbit.
- **Symbols and units:** $\Delta\omega$ angle per orbit [rad]; $GM$ [m$^3$ s$^{-2}$]; $a$ [m]; $c$ [m s$^{-1}$].
- **Dimensional analysis:** $GM/(a c^2)$ is dimensionless.
- **Assumptions:** nearly Keplerian orbit, weak field $GM/(ac^2)\ll1$, negligible other perturbations.
- **Derivation sketch:** solve the geodesic equation in Schwarzschild spacetime; the orbit equation contains a small $1/r^3$ correction producing apsidal advance.
- **Interpretation:** Mercury's unexplained perihelion advance was a key early test of general relativity.
- **Validity:** first post-Newtonian order; higher orders needed for pulsars and compact binaries.
- **Applications:** solar-system tests, binary pulsars, exoplanet precession forecasts.
- **Worked example:** Mercury has $a=5.79\times10^{10}\,\mathrm{m}$, $e=0.2056$, $P=88\,\mathrm{d}$; the GR advance is $6\pi(1.327\times10^{20})/(5.79\times10^{10}(1-0.2056^2)c^2)=5.02\times10^{-7}\,\mathrm{rad\,orbit^{-1}}$, or $4.27''$ per century.
- **Extensions:** spin-orbit, quadrupole, and higher-PN terms.
- **Limitations:** assumes spherical nonrotating primary; stellar oblateness can mimic precession.
- **References:** Einstein (1915); Will, *Theory and Experiment in Gravitational Physics* (2018).

## 2. Radiation, photometry, and radiative transfer

### EQ-RAD-001 — Inverse-square law for bolometric flux

- **Class/status:** EXACT_LAW for isotropic emission in Euclidean space.
- **Expression:**
  \[
  F=\frac{L}{4\pi d^{2}} .
  \]
- **Symbols and units:** $F$ observed bolometric flux [W m$^{-2}$]; $L$ source luminosity [W]; $d$ luminosity distance [m].
- **Dimensional analysis:** W/m$^2$.
- **Assumptions:** isotropic emission, no absorption, negligible curvature over the path, steady source.
- **Derivation sketch:** luminosity is emitted into area $4\pi d^2$, so flux is power per unit area.
- **Interpretation:** flux declines as $d^{-2}$; the same law underlies magnitude and distance estimates.
- **Validity:** Euclidean, unabsorbed, isotropic approximation; cosmology replaces $d$ by luminosity distance.
- **Applications:** stellar distances, supernova cosmology, flux calibration.
- **Worked example:** a $L=10^{26}\,\mathrm{W}$ source at $d=1\,\mathrm{pc}=3.086\times10^{16}\,\mathrm{m}$ gives $F=10^{26}/[4\pi(3.086\times10^{16})^2]=8.36\times10^{-9}\,\mathrm{W\,m^{-2}}$.
- **Extensions:** spectral flux $F_\nu$, absorbed flux, gravitational lensing magnification.
- **Limitations:** anisotropic emission, extinction, and cosmological redshift require generalized forms.
- **References:** Carroll & Ostlie (2017); Hogg, *Distance measures in cosmology* (1999).

### EQ-RAD-002 — Spectral flux–luminosity relation

- **Class/status:** EXACT_LAW under the same geometric assumptions.
- **Expression:**
  \[
  F_\nu=\frac{L_\nu}{4\pi d^{2}},
  \qquad
  F_\lambda=\frac{L_\lambda}{4\pi d^{2}} .
  \]
- **Symbols and units:** $F_\nu$ flux density [W m$^{-2}$ Hz$^{-1}$]; $L_\nu$ spectral luminosity [W Hz$^{-1}$]; $F_\lambda,L_\lambda$ per unit wavelength [W m$^{-2}$ m$^{-1}$, W m$^{-1}$].
- **Dimensional analysis:** spectral luminosity divided by area gives spectral flux units.
- **Assumptions:** isotropic emission, no extinction, Euclidean geometry.
- **Derivation sketch:** apply inverse-square dilution to each frequency or wavelength interval.
- **Interpretation:** connects intrinsic spectral energy distribution to observed flux density.
- **Validity:** same as bolometric inverse-square law.
- **Applications:** SED fitting, line fluxes, spectral energy distributions.
- **Worked example:** $L_\nu=10^{13}\,\mathrm{W\,Hz^{-1}}$ at $d=10\,\mathrm{pc}=3.086\times10^{17}\,\mathrm{m}$ gives $F_\nu=10^{13}/[4\pi(3.086\times10^{17})^2]=8.36\times10^{-24}\,\mathrm{W\,m^{-2}\,Hz^{-1}}\simeq836\,\mathrm{Jy}$ since $1\,\mathrm{Jy}=10^{-26}\,\mathrm{W\,m^{-2}\,Hz^{-1}}$.
- **Extensions:** cosmological $(1+z)$ factors in $F_\nu$ and $F_\lambda$.
- **Limitations:** line-of-sight extinction and anisotropy bias inferred luminosities.
- **References:** Rybicki & Lightman, *Radiative Processes in Astrophysics* (1979); Hogg (1999).

### EQ-RAD-003 — Apparent magnitude

- **Class/status:** EMPIRICAL/DEFINITION on a logarithmic flux scale.
- **Expression:**
  \[
  m=-2.5\log_{10}\left(\frac{F}{F_0}\right)
  \quad\text{or}\quad
  m-m_0=-2.5\log_{10}\left(\frac{F}{F_{0}}\right).
  \]
- **Symbols and units:** $m$ apparent magnitude [mag, dimensionless logarithmic unit]; $F$ flux in the same band as reference flux $F_0$.
- **Dimensional analysis:** ratio of fluxes is dimensionless; logarithm is dimensionless.
- **Assumptions:** a defined photometric bandpass and zero point.
- **Derivation sketch:** Pogson's 1856 scale sets a factor of 100 in flux equal to 5 magnitudes, giving the $-2.5$ coefficient.
- **Interpretation:** smaller magnitude means brighter; 5 mag corresponds to a factor 100 in flux.
- **Validity:** calibrated photometric systems; not a physical law of radiation.
- **Applications:** stellar photometry, distance ladders, variability, surveys.
- **Worked example:** if $F/F_0=10^{-4}$, $m-m_0=-2.5\log_{10}(10^{-4})=10.0\,\mathrm{mag}$.
- **Extensions:** AB and Vega systems, color indices, bolometric corrections.
- **Limitations:** bandpass-dependent, extinction-sensitive, and nonlinear for detector saturation.
- **References:** Binney & Merrifield, *Galactic Astronomy* (1998); IAU photometric systems.

### EQ-RAD-004 — Absolute magnitude

- **Class/status:** DEFINITION/derived distance diagnostic.
- **Expression:**
  \[
  M=m-5\log_{10}\left(\frac{d}{10\,\mathrm{pc}}\right)-A,
  \]
  where $A$ is extinction in magnitudes; for negligible extinction $M=m-5\log_{10}(d/10\,\mathrm{pc})$.
- **Symbols and units:** $M$ absolute magnitude [mag]; $m$ apparent magnitude [mag]; $d$ distance [pc]; $A$ extinction [mag].
- **Dimensional analysis:** logarithm of distance ratio is dimensionless.
- **Assumptions:** Euclidean distance, negligible extinction or corrected extinction.
- **Derivation sketch:** combine inverse-square flux dilution with the magnitude definition; at 10 pc the distance term vanishes.
- **Interpretation:** intrinsic brightness a source would have at the standard distance.
- **Validity:** stellar and nearby-galaxy distance estimates; cosmological distances need distance-modulus generalization.
- **Applications:** main-sequence fitting, Cepheid and SN distance ladders.
- **Worked example:** a star with $m=8.0$ at $d=100\,\mathrm{pc}$ has $M=8.0-5\log_{10}(10)=3.0\,\mathrm{mag}$.
- **Extensions:** bolometric absolute magnitude, K-corrections.
- **Limitations:** extinction, metallicity, and population differences affect calibrations.
- **References:** Binney & Merrifield (1998); Hogg (1999).

### EQ-RAD-005 — Distance modulus

- **Class/status:** EXACT_LAW under Euclidean unabsorbed geometry.
- **Expression:**
  \[
  \mu_{\rm DM}=m-M=5\log_{10}\left(\frac{d}{10\,\mathrm{pc}}\right)+A .
  \]
- **Symbols and units:** $\mu_{\rm DM}$ distance modulus [mag]; $d$ [pc]; $A$ extinction [mag].
- **Dimensional analysis:** dimensionless log times 5 mag.
- **Assumptions:** inverse-square law and known intrinsic magnitude.
- **Derivation sketch:** subtract the absolute-magnitude definition from the apparent magnitude.
- **Interpretation:** directly converts observed and intrinsic brightness into distance.
- **Validity:** nearby Euclidean sources; cosmology uses $\mu=5\log_{10}(d_L/\mathrm{Mpc})+25$ approximately.
- **Applications:** Cepheids, tip of red giant branch, SNe Ia.
- **Worked example:** $m-M=12.5\,\mathrm{mag}$ implies $d=10^{(12.5/5)+1}\,\mathrm{pc}=10^{3.5}\,\mathrm{pc}=3162\,\mathrm{pc}$ before extinction correction.
- **Extensions:** cosmological distance modulus with $d_L$.
- **Limitations:** extinction and intrinsic-magnitude scatter dominate errors.
- **References:** Hogg (1999); Freedman & Madore reviews on distance ladder.

### EQ-RAD-006 — Stefan–Boltzmann law

- **Class/status:** EXACT_LAW for a blackbody surface.
- **Expression:**
  \[
  F=\sigma_{\rm SB}T^{4},
  \qquad
  L=4\pi R^{2}\sigma_{\rm SB}T^{4}.
  \]
- **Symbols and units:** $F$ emergent flux [W m$^{-2}$]; $L$ luminosity [W]; $R$ radius [m]; $T$ effective temperature [K]; $\sigma_{\rm SB}=5.670374419\times10^{-8}\,\mathrm{W\,m^{-2}\,K^{-4}}$.
- **Dimensional analysis:** $\sigma T^4$ gives W m$^{-2}$; multiplied by area gives W.
- **Assumptions:** blackbody radiation field, uniform temperature, LTE.
- **Derivation sketch:** integrate Planck's function over all frequencies and solid angle for a blackbody surface.
- **Interpretation:** total emitted power is extremely sensitive to temperature.
- **Validity:** excellent for stellar photospheres to first approximation; fails for non-LTE or strongly beamed emission.
- **Applications:** stellar radii and temperatures, planet equilibrium temperatures, IR emission.
- **Worked example:** a star with $R=R_\odot$ and $T=5800\,\mathrm{K}$ has $L=4\pi(6.957\times10^8)^2(5.6704\times10^{-8})(5800)^4=3.86\times10^{26}\,\mathrm{W}$, close to $L_\odot$.
- **Extensions:** non-gray atmospheres use frequency-integrated opacities.
- **Limitations:** real atmospheres are not perfect blackbodies.
- **References:** Rybicki & Lightman (1979); Carroll & Ostlie (2017).

### EQ-RAD-007 — Wien displacement law

- **Class/status:** EXACT_LAW for a blackbody spectrum.
- **Expression:**
  \[
  \lambda_{\max}T=b,\qquad b=2.897771955\times10^{-3}\,\mathrm{m\,K},
  \]
  or $\nu_{\max}\simeq2.821439\,k_BT/h$ in frequency representation.
- **Symbols and units:** $\lambda_{\max}$ wavelength of maximum spectral radiance [m]; $T$ [K]; $b$ Wien constant.
- **Dimensional analysis:** m K.
- **Assumptions:** Planck spectrum.
- **Derivation sketch:** maximize $B_\lambda$ or $B_\nu$ with respect to wavelength or frequency; maxima differ because of Jacobian factors.
- **Interpretation:** hotter objects peak at shorter wavelengths.
- **Validity:** blackbody approximation; real spectra have lines and non-thermal components.
- **Applications:** color temperatures, dust temperatures, black-hole disk spectra.
- **Worked example:** $T=3000\,\mathrm{K}$ gives $\lambda_{\max}=2.898\times10^{-3}/3000=9.66\times10^{-7}\,\mathrm{m}=966\,\mathrm{nm}$, near infrared.
- **Extensions:** modified blackbodies with emissivity $\propto\nu^\beta$.
- **Limitations:** lines, extinction, and redshift shift the observed peak.
- **References:** Planck (1901); Rybicki & Lightman (1979).

### EQ-RAD-008 — Planck function

- **Class/status:** EXACT_LAW of quantum blackbody radiation.
- **Expression:**
  \[
  B_\nu(T)=\frac{2h\nu^{3}}{c^{2}}\frac{1}{e^{h\nu/k_BT}-1},
  \qquad
  B_\lambda(T)=\frac{2hc^{2}}{\lambda^{5}}\frac{1}{e^{hc/\lambda k_BT}-1}.
  \]
- **Symbols and units:** $B_\nu$ spectral radiance [W m$^{-2}$ Hz$^{-1}$ sr$^{-1}$]; $B_\lambda$ [W m$^{-2}$ m$^{-1}$ sr$^{-1}$]; $h$ [J s]; $\nu$ [Hz]; $\lambda$ [m]; $T$ [K].
- **Dimensional analysis:** numerator and denominator reduce to energy flux per unit frequency/wavelength per steradian.
- **Assumptions:** thermal equilibrium, blackbody cavity radiation.
- **Derivation sketch:** Bose–Einstein occupation of photon modes times mode density and photon energy.
- **Interpretation:** fundamental spectrum from which Stefan–Boltzmann and Wien laws follow.
- **Validity:** exact for ideal blackbody; astrophysical sources require opacity and geometry corrections.
- **Applications:** stellar atmospheres, CMB, dust emission, instrument calibration.
- **Worked example:** at $\nu=1.42\times10^9\,\mathrm{Hz}$ and $T=2.725\,\mathrm{K}$, $h\nu/k_BT\simeq0.025$, so $B_\nu\simeq1.7\times10^{-21}\,\mathrm{W\,m^{-2}\,Hz^{-1}\,sr^{-1}}$.
- **Extensions:** specific intensity $I_\nu=B_\nu(1-e^{-\tau})$ in a slab.
- **Limitations:** real media have scattering, lines, and non-LTE effects.
- **References:** Planck (1901); Rybicki & Lightman (1979).

### EQ-RAD-009 — Rayleigh–Jeans limit

- **Class/status:** APPROXIMATION to Planck's law at low frequency or high temperature.
- **Expression:**
  \[
  B_\nu\simeq\frac{2\nu^{2}k_BT}{c^{2}},
  \qquad h\nu\ll k_BT .
  \]
- **Symbols and units:** $B_\nu$ [W m$^{-2}$ Hz$^{-1}$ sr$^{-1}$]; $\nu$ [Hz]; $k_BT$ [J].
- **Dimensional analysis:** same as Planck function in the limit.
- **Assumptions:** $h\nu/k_BT\ll1$; expansion $e^x-1\simeq x$.
- **Derivation sketch:** expand the Planck denominator for small $h\nu/k_BT$.
- **Interpretation:** classical equipartition spectrum; useful for radio and CMB long wavelengths.
- **Validity:** fails at high frequency where quantum cutoff matters.
- **Applications:** radio astronomy, low-frequency CMB, antenna temperature.
- **Worked example:** at $\nu=1\,\mathrm{GHz}$ and $T=10\,\mathrm{K}$, $B_\nu\simeq2(10^9)^2(1.381\times10^{-23})(10)/(9\times10^{16})=3.1\times10^{-21}\,\mathrm{W\,m^{-2}\,Hz^{-1}\,sr^{-1}}$.
- **Extensions:** brightness temperature definition.
- **Limitations:** ultraviolet catastrophe if extrapolated to high $\nu$.
- **References:** Rybicki & Lightman (1979).

### EQ-RAD-010 — Observed blackbody flux from a resolved star

- **Class/status:** MODEL combining Stefan–Boltzmann and inverse-square laws.
- **Expression:**
  \[
  F=\sigma_{\rm SB}T_{\rm eff}^{4}\left(\frac{R}{d}\right)^{2}.
  \]
- **Symbols and units:** $F$ observed flux [W m$^{-2}$]; $T_{\rm eff}$ effective temperature [K]; $R$ stellar radius [m]; $d$ distance [m].
- **Dimensional analysis:** W m$^{-2}$.
- **Assumptions:** spherical blackbody star, uniform disk or angle-integrated emission, no extinction.
- **Derivation sketch:** surface flux $\sigma T^4$ times projected area $\pi R^2$ divided by $4\pi d^2$.
- **Interpretation:** connects radius and temperature to observed flux; degeneracy between $R$ and $T$ is broken by spectroscopy.
- **Validity:** good first approximation for stellar photospheres.
- **Applications:** interferometry, SED fitting, eclipsing binaries.
- **Worked example:** Sun-like star at $d=10\,\mathrm{pc}$ has $F=\sigma(5800)^4[(6.957\times10^8)/(3.086\times10^{17})]^2=3.2\times10^{-10}\,\mathrm{W\,m^{-2}}$.
- **Extensions:** limb darkening, metallicity-dependent opacities.
- **Limitations:** non-blackbody atmospheres and extinction.
- **References:** Carroll & Ostlie (2017).

### EQ-RAD-011 — Redshift

- **Class/status:** EXACT_LAW as a definition for spectral displacement.
- **Expression:**
  \[
  1+z=\frac{\lambda_{\rm obs}}{\lambda_{\rm emit}}
      =\frac{\nu_{\rm emit}}{\nu_{\rm obs}} .
  \]
- **Symbols and units:** $z$ dimensionless redshift.
- **Dimensional analysis:** ratio of wavelengths or frequencies.
- **Assumptions:** unambiguous line identification; cosmological redshift separate from Doppler.
- **Derivation sketch:** definition adopted from spectroscopy; cosmological interpretation follows from FLRW expansion.
- **Interpretation:** $z>0$ means observed wavelength is stretched relative to emission.
- **Validity:** applies to any wavelength shift once the rest wavelength is known.
- **Applications:** galaxy distances, quasar redshifts, Lyman-alpha forest, GW standard sirens.
- **Worked example:** Lyman-alpha $1215.67\,\mathrm{\AA}$ observed at $4862.68\,\mathrm{\AA}$ gives $z=3.000$.
- **Extensions:** relativistic Doppler formula for peculiar velocities.
- **Limitations:** peculiar velocities and lensing can complicate distance interpretation.
- **References:** Hogg (1999); Dodelson, *Modern Cosmology* (2020).

### EQ-RAD-012 — Classical Doppler formula

- **Class/status:** APPROXIMATION valid for $v\ll c$.
- **Expression:**
  \[
  \frac{\Delta\lambda}{\lambda_0}\simeq\frac{v_r}{c},
  \qquad
  \nu_{\rm obs}\simeq\nu_0\left(1-\frac{v_r}{c}\right),
  \]
  with sign convention positive $v_r$ receding.
- **Symbols and units:** $\Delta\lambda$ wavelength shift [m]; $\lambda_0$ rest wavelength [m]; $v_r$ radial velocity [m s$^{-1}$]; $c$ [m s$^{-1}$].
- **Dimensional analysis:** dimensionless ratios.
- **Assumptions:** nonrelativistic motion, stationary medium, small $v/c$.
- **Derivation sketch:** first-order expansion of the relativistic Doppler formula or classical wavefront argument.
- **Interpretation:** line-of-sight velocity produces fractional wavelength shift.
- **Validity:** $v/c\ll1$; radio astronomy and stellar radial velocities.
- **Applications:** spectroscopic binaries, exoplanet RVs, galactic rotation.
- **Worked example:** $v_r=30\,\mathrm{km\,s^{-1}}$ gives $\Delta\lambda/\lambda_0=3.0\times10^4/3.0\times10^8=1.0\times10^{-4}$, a $0.30\,\mathrm{\AA}$ shift at $3000\,\mathrm{\AA}$.
- **Extensions:** relativistic and transverse Doppler terms.
- **Limitations:** fails for relativistic jets and high-precision exoplanet work unless corrected.
- **References:** Rybicki & Lightman (1979); Wright, *Exoplanet radial velocities* reviews.

### EQ-RAD-013 — Relativistic Doppler factor

- **Class/status:** EXACT_LAW in special relativity.
- **Expression:**
  \[
  \frac{\nu_{\rm obs}}{\nu_{\rm emit}}
  =\frac{\sqrt{1-\beta^{2}}}{1-\beta\cos\theta}
  =\mathcal D ,
  \qquad \beta=v/c .
  \]
- **Symbols and units:** $\nu$ [Hz]; $\theta$ angle between velocity and photon direction in emitter frame; $\mathcal D$ dimensionless Doppler factor.
- **Dimensional analysis:** dimensionless.
- **Assumptions:** inertial frames, vacuum propagation, special relativity.
- **Derivation sketch:** Lorentz transformation of photon four-momentum.
- **Interpretation:** approaching sources are blueshifted and boosted; receding sources redshifted and dimmed.
- **Validity:** all $\beta<1$.
- **Applications:** AGN jets, GRB afterglows, pulsar winds, exoplanet atmospheres.
- **Worked example:** for a jet with $\beta=0.99$ and $\theta=0$, $\mathcal D=\sqrt{1-0.9801}/(1-0.99)=0.1411/0.01=14.1$, boosting observed frequency by $\times14$.
- **Extensions:** general relativistic Doppler near compact objects.
- **Limitations:** requires known angle; beaming couples frequency and flux strongly.
- **References:** Rybicki & Lightman (1979); Dermer & Menon, *High Energy Radiation from Black Holes* (2009).

### EQ-RAD-014 — Cosmological redshift

- **Class/status:** EXACT_LAW within FLRW cosmology.
- **Expression:**
  \[
  1+z=\frac{a(t_0)}{a(t_{\rm em})},
  \]
  where $a$ is the scale factor.
- **Symbols and units:** $z$ dimensionless; $a$ dimensionless.
- **Dimensional analysis:** ratio of scale factors.
- **Assumptions:** homogeneous isotropic expansion, photon wavelength stretches with $a$.
- **Derivation sketch:** null geodesics in FLRW metric give $\lambda\propto a$; comparing emission and observation epochs gives the result.
- **Interpretation:** redshift measures expansion since emission, not a simple Doppler velocity at high $z$.
- **Validity:** FLRW cosmology; local motions add a Doppler correction.
- **Applications:** galaxy surveys, CMB, distance measurements, structure formation.
- **Worked example:** a source emitted when $a=0.5$ and observed today at $a=1$ has $z=1$.
- **Extensions:** redshift-space distortions, lensing magnification.
- **Limitations:** at high $z$ peculiar velocities and nonlinear structure complicate interpretation.
- **References:** Dodelson (2020); Hogg (1999).

### EQ-RAD-015 — Radiative transfer equation

- **Class/status:** EXACT_LAW for specific intensity in a medium.
- **Expression:**
  \[
  \frac{dI_\nu}{ds}=-\alpha_\nu I_\nu+j_\nu ,
  \]
  or along a ray $dI_\nu/d\tau_\nu=I_\nu-S_\nu$.
- **Symbols and units:** $I_\nu$ specific intensity [W m$^{-2}$ Hz$^{-1}$ sr$^{-1}$]; $s$ path length [m]; $\alpha_\nu$ absorption coefficient [m$^{-1}$]; $j_\nu$ emissivity [W m$^{-3}$ Hz$^{-1}$ sr$^{-1}$]; $\tau_\nu$ dimensionless optical depth.
- **Dimensional analysis:** $\alpha I$ and $j$ both have units of intensity per length.
- **Assumptions:** no scattering into/out of the beam except through effective opacity/emissivity, steady-state or time-independent along ray.
- **Derivation sketch:** energy conservation for photons in a pencil beam; extinction removes photons and emissivity adds them.
- **Interpretation:** observed intensity is a weighted integral of source functions along the line of sight.
- **Validity:** when scattering is treated via source function or Monte Carlo.
- **Applications:** stellar atmospheres, ISM, AGN, supernova spectra.
- **Worked example:** a uniform slab with $S_\nu=10^{-5}\,\mathrm{W\,m^{-2}\,Hz^{-1}\,sr^{-1}}$ and $\tau_\nu=2$ emits $I_\nu=S_\nu(1-e^{-2})=8.65\times10^{-6}$ in that unit if no background.
- **Extensions:** scattering phase functions, polarization, time-dependent transfer.
- **Limitations:** full scattering requires integro-differential treatment.
- **References:** Rybicki & Lightman (1979); Mihalas & Mihalas, *Foundations of Radiation Hydrodynamics* (1984).

### EQ-RAD-016 — Optical depth

- **Class/status:** EXACT_LAW as a definition.
- **Expression:**
  \[
  \tau_\nu=\int \alpha_\nu\,ds ,
  \qquad
  I_\nu=I_{\nu,0}e^{-\tau_\nu}+\int_0^\tau S_\nu e^{-(\tau-\tau')}d\tau' .
  \]
- **Symbols and units:** $\tau_\nu$ dimensionless optical depth; $\alpha_\nu$ [m$^{-1}$]; $ds$ [m].
- **Dimensional analysis:** $\alpha\,ds$ dimensionless.
- **Assumptions:** absorption coefficient along the ray.
- **Derivation sketch:** integrate $d\tau=\alpha ds$ and solve the transfer equation.
- **Interpretation:** $\tau=1$ is the effective photosphere; $\tau\ll1$ transparent, $\tau\gg1$ opaque.
- **Validity:** plane-parallel or general ray geometry.
- **Applications:** stellar photospheres, molecular clouds, IGM, GRB afterglows.
- **Worked example:** $\alpha_\nu=10^{-8}\,\mathrm{m^{-1}}$ over $s=10^{18}\,\mathrm{m}$ gives $\tau_\nu=10^{10}$, completely opaque.
- **Extensions:** frequency-dependent and scattering optical depth.
- **Limitations:** does not include scattering redistribution without a source function.
- **References:** Rybicki & Lightman (1979).

### EQ-RAD-017 — Beer–Lambert law

- **Class/status:** EXACT_LAW for pure absorption along a line of sight.
- **Expression:**
  \[
  I_\nu=I_{\nu,0}e^{-\tau_\nu},
  \qquad
  F_\nu=F_{\nu,0}e^{-\tau_\nu}.
  \]
- **Symbols and units:** intensities/fluxes in spectral units; $\tau_\nu$ dimensionless.
- **Dimensional analysis:** exponential of dimensionless quantity.
- **Assumptions:** no emission or scattering into the beam, uniform or integrated absorption.
- **Derivation sketch:** solve $dI/ds=-\alpha I$ with no source term.
- **Interpretation:** absorption removes a fixed fraction per unit optical depth.
- **Validity:** optically thin or thick pure-absorption cases.
- **Applications:** extinction curves, atmospheric transmission, molecular bands.
- **Worked example:** $\tau_V=0.5$ gives transmission $e^{-0.5}=0.607$, a $0.55\,\mathrm{mag}$ extinction since $A=1.086\tau$.
- **Extensions:** multiple scattering and emission require transfer equation.
- **Limitations:** invalid when scattering or emission contributes significantly.
- **References:** Rybicki & Lightman (1979).

### EQ-RAD-018 — Source function

- **Class/status:** DEFINITION central to radiative transfer.
- **Expression:**
  \[
  S_\nu=\frac{j_\nu}{\alpha_\nu}.
  \]
- **Symbols and units:** $S_\nu$ [W m$^{-2}$ Hz$^{-1}$ sr$^{-1}$]; $j_\nu$ [W m$^{-3}$ Hz$^{-1}$ sr$^{-1}$]; $\alpha_\nu$ [m$^{-1}$].
- **Dimensional analysis:** $(\mathrm{W\,m^{-3}})/(\mathrm{m^{-1}})=\mathrm{W\,m^{-2}}$.
- **Assumptions:** absorption coefficient includes true absorption plus scattering extinction when appropriate.
- **Derivation sketch:** ratio of emission to extinction in the transfer equation.
- **Interpretation:** in LTE $S_\nu=B_\nu(T)$; otherwise it encodes non-thermal physics.
- **Validity:** general within transfer theory.
- **Applications:** spectral line formation, masers, non-LTE atmospheres.
- **Worked example:** $j_\nu=10^{-20}\,\mathrm{W\,m^{-3}\,Hz^{-1}\,sr^{-1}}$ and $\alpha_\nu=10^{-8}\,\mathrm{m^{-1}}$ give $S_\nu=10^{-12}\,\mathrm{W\,m^{-2}\,Hz^{-1}\,sr^{-1}}$.
- **Extensions:** polarized source function, scattering source function.
- **Limitations:** $S_\nu$ is not directly observed; must be inferred.
- **References:** Mihalas (1978), *Stellar Atmospheres*.

### EQ-RAD-019 — Emissivity and absorption definitions

- **Class/status:** DEFINITION.
- **Expression:**
  \[
  j_\nu=\frac{dE}{dt\,dV\,d\Omega\,d\nu},
  \qquad
  \alpha_\nu=\frac{d\tau_\nu}{ds}.
  \]
- **Symbols and units:** $j_\nu$ [W m$^{-3}$ Hz$^{-1}$ sr$^{-1}$]; $\alpha_\nu$ [m$^{-1}$].
- **Dimensional analysis:** energy per time per volume per solid angle per frequency.
- **Assumptions:** emission isotropic or angle-resolved as specified.
- **Derivation sketch:** differential energy emitted into a solid angle and frequency interval per unit volume and time.
- **Interpretation:** microscopic source terms that feed the transfer equation.
- **Validity:** general radiative-transfer formalism.
- **Applications:** plasma emission, nebular spectra, line opacities.
- **Worked example:** a cloud emitting $10^{-30}\,\mathrm{W}$ in $10^6\,\mathrm{m^3}$, $10^{-2}\,\mathrm{sr}$, $10^9\,\mathrm{Hz}$ over 1 s has $j_\nu=10^{-30}/(10^6\cdot10^{-2}\cdot10^9)=10^{-33}\,\mathrm{W\,m^{-3}\,Hz^{-1}\,sr^{-1}}$.
- **Extensions:** polarization-dependent emissivity.
- **Limitations:** definitions alone do not determine values; microphysics required.
- **References:** Rybicki & Lightman (1979).

### EQ-RAD-020 — Synchrotron critical frequency

- **Class/status:** APPROXIMATION for ultrarelativistic electrons.
- **Expression:**
  \[
  \nu_c=\frac{3eB\sin\alpha}{4\pi m_e}\gamma^{2},
  \]
  in SI units with $B$ in tesla and pitch angle $\alpha$.
- **Symbols and units:** $\nu_c$ characteristic synchrotron frequency [Hz]; $e$ elementary charge [C]; $B$ magnetic field [T]; $m_e$ electron mass [kg]; $\gamma$ Lorentz factor; $\alpha$ pitch angle.
- **Dimensional analysis:** $eB/m_e$ has units s$^{-1}$ in SI.
- **Assumptions:** ultrarelativistic electron, pitch angle $\alpha$, magnetic field approximately constant over a gyration.
- **Derivation sketch:** relativistic beaming concentrates emission near the orbital frequency multiplied by $\gamma^3$; the characteristic observed frequency scales as $\gamma^2$ times the nonrelativistic cyclotron frequency.
- **Interpretation:** typical frequency radiated by an electron of energy $\gamma m_ec^2$ in field $B$.
- **Validity:** $\gamma\gg1$, $B$ coherent over emission region.
- **Applications:** radio galaxies, supernova remnants, pulsar wind nebulae.
- **Worked example:** $B=10^{-8}\,\mathrm{T}$, $\gamma=10^4$, $\alpha=90^\circ$ gives $\nu_c=3(1.602\times10^{-19})(10^{-8})/(4\pi(9.109\times10^{-31}))(10^8)=4.2\times10^7\,\mathrm{Hz}=42\,\mathrm{MHz}$.
- **Extensions:** exact spectral kernel $F(x)$ with $x=\nu/\nu_c$.
- **Limitations:** breaks down for mildly relativistic electrons or tangled fields.
- **References:** Rybicki & Lightman (1979); Longair, *High Energy Astrophysics* (2011).

### EQ-RAD-021 — Synchrotron power (pitch-angle averaged)

- **Class/status:** EXACT_LAW for a single ultrarelativistic electron under Larmor formula.
- **Expression:**
  \[
  P_{\rm syn}=\frac{4}{3}\sigma_T c\,U_B\,\gamma^{2}\beta^{2},
  \qquad
  U_B=\frac{B^{2}}{2\mu_0},
  \]
  for an isotropic pitch-angle distribution; for fixed pitch angle replace the average by the appropriate $\sin^2\alpha$ factor.
- **Symbols and units:** $P$ power [W]; $\sigma_T$ Thomson cross section [m$^2$]; $U_B$ magnetic energy density [J m$^{-3}$]; $\beta=v/c$.
- **Dimensional analysis:** $\sigma_T c U_B$ gives m$^2$(m/s)(J/m$^3$)=J/s.
- **Assumptions:** ultrarelativistic electron, isotropic pitch angles, nonquantum synchrotron regime.
- **Derivation sketch:** relativistic Larmor formula for circular motion in a magnetic field, averaged over pitch angles.
- **Interpretation:** energy loss rate scales as $\gamma^2B^2$.
- **Validity:** classical synchrotron regime; quantum corrections at extreme $\gamma B$.
- **Applications:** radio-loud AGN, supernova remnants, gamma-ray binaries.
- **Worked example:** $B=10^{-8}\,\mathrm{T}$ gives $U_B=B^2/(2\mu_0)=3.98\times10^{-14}\,\mathrm{J\,m^{-3}}$; for $\gamma=10^4$, $P\simeq(4/3)(6.65\times10^{-29})(3\times10^8)(3.98\times10^{-14})(10^8)=1.06\times10^{-13}\,\mathrm{W}$.
- **Extensions:** exact pitch-angle-resolved power and spectral distribution.
- **Limitations:** self-absorption and cooling alter electron distributions.
- **References:** Rybicki & Lightman (1979); Longair (2011).

### EQ-RAD-022 — Thermal bremsstrahlung emissivity

- **Class/status:** APPROXIMATION with Gaunt-factor uncertainty.
- **Expression:**
  \[
  j_\nu\simeq6.8\times10^{-38}\,Z^{2}n_en_iT^{-1/2}
  e^{-h\nu/k_BT}\,\bar g_{\rm ff}
  \quad[\mathrm{erg\,s^{-1}\,cm^{-3}\,Hz^{-1}}],
  \]
  where $\bar g_{\rm ff}$ is the velocity-averaged free-free Gaunt factor.
- **Symbols and units:** $j_\nu$ cgs emissivity per unit volume per frequency; $n_e,n_i$ [cm$^{-3}$]; $T$ [K]; $Z$ ionic charge.
- **Dimensional analysis:** the coefficient is chosen so the expression has the stated cgs units.
- **Assumptions:** Maxwellian electrons, Coulomb collisions, optically thin thermal plasma.
- **Derivation sketch:** integrate the Born-approximation bremsstrahlung cross section over a Maxwellian electron distribution.
- **Interpretation:** hot diffuse plasma emits a roughly flat spectrum at $h\nu\lesssim k_BT$ with exponential cutoff.
- **Validity:** $k_BT\gg h\nu$, nondegenerate plasma, $Z$ modest.
- **Applications:** H II regions, galaxy clusters, supernova remnants, solar corona.
- **Worked example:** for $n_e=n_i=10^3\,\mathrm{cm^{-3}}$, $T=10^7\,\mathrm{K}$, $Z=1$, $\bar g_{\rm ff}=1$, at $h\nu\ll k_BT$, $j_\nu\simeq6.8\times10^{-38}(10^6)(10^{-3.5})=2.2\times10^{-35}\,\mathrm{erg\,s^{-1}\,cm^{-3}\,Hz^{-1}}$.
- **Extensions:** relativistic and nonthermal bremsstrahlung, exact Gaunt factors.
- **Limitations:** coefficient depends on Gaunt factor and unit convention; use SI-consistent radiative-transfer codes for precision.
- **References:** Rybicki & Lightman (1979); Sarazin reviews of cluster emission.

### EQ-RAD-023 — Thomson scattering opacity

- **Class/status:** EXACT_LAW for low-energy photon scattering by free electrons.
- **Expression:**
  \[
  \alpha_{\rm es}=n_e\sigma_T,
  \qquad
  \kappa_{\rm es}=\frac{\sigma_T n_e}{\rho}=\frac{\sigma_T}{\mu_e m_p},
  \]
  where $\mu_e$ is mean molecular weight per free electron.
- **Symbols and units:** $\alpha_{\rm es}$ extinction coefficient [m$^{-1}$]; $\kappa_{\rm es}$ mass opacity [m$^2$ kg$^{-1}$]; $\rho$ mass density [kg m$^{-3}$].
- **Dimensional analysis:** $n_e\sigma_T$ gives m$^{-1}$; divided by density gives m$^2$ kg$^{-1}$.
- **Assumptions:** photon energy $h\nu\ll m_ec^2$, electrons free and nondegenerate.
- **Derivation sketch:** Thomson cross section times electron number density.
- **Interpretation:** frequency-independent scattering opacity important in stellar envelopes and reionization.
- **Validity:** low-energy photons; Klein–Nishina corrections at high energy.
- **Applications:** Eddington luminosity, CMB polarization, supernova atmospheres.
- **Worked example:** fully ionized hydrogen has $\kappa_{\rm es}=\sigma_T/m_p=6.65\times10^{-29}/1.673\times10^{-27}=0.0397\,\mathrm{m^2\,kg^{-1}}=0.397\,\mathrm{cm^2\,g^{-1}}$.
- **Extensions:** Klein–Nishina cross section, dust scattering.
- **Limitations:** ignores absorption, degeneracy, and magnetic field effects.
- **References:** Rybicki & Lightman (1979); Chandrasekhar (1960).

### EQ-RAD-024 — Compton wavelength shift

- **Class/status:** EXACT_LAW from energy-momentum conservation.
- **Expression:**
  \[
  \Delta\lambda=\lambda'-\lambda=\frac{h}{m_ec}(1-\cos\theta),
  \qquad
  \frac{h}{m_ec}=2.426\times10^{-12}\,\mathrm{m}.
  \]
- **Symbols and units:** $\lambda$ incident photon wavelength [m]; $\theta$ scattering angle; $m_ec$ electron rest energy.
- **Dimensional analysis:** $h/(m_ec)$ has units of length.
- **Assumptions:** single photon scatters elastically off a stationary free electron.
- **Derivation sketch:** conserve energy and momentum for photon–electron scattering.
- **Interpretation:** photons lose energy to electrons; maximum shift at backscatter is two Compton wavelengths.
- **Validity:** low photon energy compared with electron rest mass; Klein–Nishina regime requires cross-section corrections.
- **Applications:** CMB spectral distortions, X-ray scattering, Comptonization.
- **Worked example:** backscatter $\theta=180^\circ$ gives $\Delta\lambda=2(2.426\times10^{-12})=4.85\times10^{-12}\,\mathrm{m}$.
- **Extensions:** Klein–Nishina cross section and electron recoil distribution.
- **Limitations:** assumes stationary electron; thermal motions broaden the shift.
- **References:** Compton (1923); Rybicki & Lightman (1979).

### EQ-RAD-025 — Inverse Compton scattered frequency

- **Class/status:** APPROXIMATION for head-on ultrarelativistic electrons.
- **Expression:**
  \[
  \nu'\simeq\frac{4}{3}\gamma^{2}\nu
  \quad(\text{isotropic photon field, }\gamma\gg1),
  \]
  or $\nu'\simeq\gamma^2\nu(1-\cos\theta_i)$ for a single head-on photon.
- **Symbols and units:** $\nu$ seed photon frequency [Hz]; $\nu'$ scattered frequency [Hz]; $\gamma$ electron Lorentz factor.
- **Dimensional analysis:** frequencies.
- **Assumptions:** ultrarelativistic electron, Thomson regime $h\nu'\ll m_ec^2$, isotropic or specified photon field.
- **Derivation sketch:** Lorentz-transform seed photons into electron rest frame, Thomson scatter, transform back; energy gain scales as $\gamma^2$.
- **Interpretation:** low-energy photons are boosted to X-rays or gamma rays by energetic electrons.
- **Validity:** Thomson regime; extreme energies require Klein–Nishina treatment.
- **Applications:** AGN coronae, galaxy clusters, GRB afterglows, cosmic microwave background distortions.
- **Worked example:** CMB photon $\nu=160\,\mathrm{GHz}$ scattered by $\gamma=10^3$ gives $\nu'\simeq(4/3)(10^6)(160\,\mathrm{GHz})=2.1\times10^{14}\,\mathrm{Hz}$, far-IR.
- **Extensions:** synchrotron self-Compton and external Compton models.
- **Limitations:** Klein–Nishina suppression and electron cooling alter spectra.
- **References:** Blumenthal & Gould (1970); Longair (2011).

### EQ-RAD-026 — Thermal Doppler broadening

- **Class/status:** APPROXIMATION for Maxwellian gas.
- **Expression:**
  \[
  \sigma_\nu=\frac{\nu_0}{c}\sqrt{\frac{k_BT}{m}},
  \qquad
  \mathrm{FWHM}_\nu=2\sqrt{2\ln2}\,\sigma_\nu,
  \]
  or equivalently in wavelength $\sigma_\lambda=(\lambda_0/c)\sqrt{k_BT/m}$.
- **Symbols and units:** $\nu_0$ line center [Hz]; $m$ particle mass [kg]; $T$ [K]; widths [Hz or m].
- **Dimensional analysis:** thermal speed divided by $c$ times frequency.
- **Assumptions:** Maxwellian velocities, optically thin line, no turbulence.
- **Derivation sketch:** line-of-sight velocity distribution is Gaussian with dispersion $\sqrt{k_BT/m}$.
- **Interpretation:** temperature and species mass set the Gaussian core width.
- **Validity:** thermal broadening dominates when turbulence and pressure broadening are small.
- **Applications:** stellar atmospheres, H II regions, exoplanet transmission spectra.
- **Worked example:** hydrogen at $T=10^4\,\mathrm{K}$ has $\sigma_v=\sqrt{k_BT/m_p}=9.1\,\mathrm{km\,s^{-1}}$; for H-alpha $\nu_0=4.57\times10^{14}\,\mathrm{Hz}$, $\sigma_\nu\simeq1.4\times10^{10}\,\mathrm{Hz}=14\,\mathrm{GHz}$.
- **Extensions:** include microturbulence and instrumental broadening in quadrature.
- **Limitations:** real lines often have non-Gaussian wings or unresolved blends.
- **References:** Mihalas (1978); Gray, *The Observation and Analysis of Stellar Photospheres* (2005).

### EQ-RAD-027 — Pressure (collisional) broadening

- **Class/status:** APPROXIMATION for impact/collision broadening.
- **Expression:**
  \[
  \gamma_P\simeq n\,\sigma_{\rm coll}v_{\rm th},
  \qquad
  \Delta\nu_{\rm HWHM}\simeq\frac{\gamma_P}{2\pi},
  \]
  producing approximately Lorentzian wings.
- **Symbols and units:** $\gamma_P$ damping rate [s$^{-1}$]; $n$ perturber density [m$^{-3}$]; $\sigma_{\rm coll}$ collision cross section [m$^2$]; $v_{\rm th}$ relative speed [m s$^{-1}$].
- **Dimensional analysis:** $n\sigma v$ gives s$^{-1}$.
- **Assumptions:** frequent weak collisions, impact approximation, isolated line.
- **Derivation sketch:** each collision interrupts the emitted wave train; random interruptions give exponential damping.
- **Interpretation:** density-sensitive Lorentzian wings constrain atmospheric pressure.
- **Validity:** high-density atmospheres and strong collisions; fails for isolated impact events.
- **Applications:** stellar surface gravity, brown-dwarf atmospheres, exoplanet spectra.
- **Worked example:** $n=10^{23}\,\mathrm{m^{-3}}$, $\sigma_{\rm coll}=10^{-18}\,\mathrm{m^2}$, $v=10^3\,\mathrm{m\,s^{-1}}$ gives $\gamma_P=10^8\,\mathrm{s^{-1}}$ and HWHM $\Delta\nu\simeq1.6\times10^7\,\mathrm{Hz}$.
- **Extensions:** Stark, van der Waals, and resonance broadening.
- **Limitations:** requires detailed collision physics; simple estimate is order-of-magnitude.
- **References:** Griem, *Spectral Line Broadening by Plasmas* (1974); Gray (2005).

### EQ-RAD-028 — Natural linewidth

- **Class/status:** EXACT_LAW/definition from quantum lifetime.
- **Expression:**
  \[
  \Delta\nu_{\rm nat}=\frac{1}{2\pi\tau},
  \qquad
  \Delta E\,\Delta t\sim\hbar .
  \]
- **Symbols and units:** $\tau$ excited-state lifetime [s]; $\Delta\nu$ [Hz]; $\Delta E$ [J]; $\Delta t$ [s].
- **Dimensional analysis:** inverse lifetime gives frequency.
- **Assumptions:** exponential decay of the excited state.
- **Derivation sketch:** Fourier transform of an exponentially decaying oscillator gives a Lorentzian with width set by lifetime.
- **Interpretation:** shortest possible line width absent other broadening.
- **Validity:** isolated transition; hyperfine and isotopic structure can split the line.
- **Applications:** laboratory astrophysics, masers, precision spectroscopy.
- **Worked example:** $\tau=10^{-8}\,\mathrm{s}$ gives $\Delta\nu_{\rm nat}=1/(2\pi\times10^{-8})=1.6\times10^7\,\mathrm{Hz}$.
- **Extensions:** pressure and Doppler broadening usually dominate in stars.
- **Limitations:** real profiles include all broadening mechanisms.
- **References:** Foot, *Atomic Physics* (2005); Rybicki & Lightman (1979).

### EQ-RAD-029 — Zeeman splitting

- **Class/status:** APPROXIMATION for weak magnetic fields.
- **Expression:**
  \[
  \Delta\nu_L=\frac{eB}{4\pi m_e}=1.3996\times10^{10}\,B[\mathrm{T}]\ \mathrm{Hz}
  =1.3996\,B[\mathrm{G}]\ \mathrm{MHz},
  \]
  for normal Zeeman triplet separation.
- **Symbols and units:** $B$ magnetic field [T or G]; $e,m_e$ charge and mass.
- **Dimensional analysis:** cyclotron-frequency scale.
- **Assumptions:** weak field, LS coupling, resolved components.
- **Derivation sketch:** magnetic moment of atomic levels shifts energy levels by $m_l g_L\mu_B B$; converting to frequency gives the Larmor splitting.
- **Interpretation:** magnetic field strength and geometry can be inferred from polarized line splitting.
- **Validity:** weak-field Zeeman regime; Paschen–Back regime at very high fields.
- **Applications:** stellar magnetism, sunspots, Ap stars, protostellar fields.
- **Worked example:** $B=1\,\mathrm{kG}=0.1\,\mathrm{T}$ gives $\Delta\nu_L=1.4\,\mathrm{GHz}$.
- **Extensions:** anomalous Zeeman effect, polarized radiative transfer.
- **Limitations:** requires high spectral resolution and known line Landé factors.
- **References:** Landi Degl'Innocenti & Landolfi (2004); Gray (2005).

## 3. Stellar structure and evolution

### EQ-ST-001 — Mass continuity equation

- **Class/status:** EXACT_LAW in spherical stellar structure.
- **Expression:**
  \[
  \frac{dM_r}{dr}=4\pi r^{2}\rho(r),
  \qquad M_r(r)=\int_0^r4\pi r'^2\rho\,dr' .
  \]
- **Symbols and units:** $M_r$ enclosed mass [kg]; $r$ radius [m]; $\rho$ density [kg m$^{-3}$].
- **Dimensional analysis:** $r^2\rho\,dr$ gives kg.
- **Assumptions:** spherical symmetry, no mass creation/destruction on dynamical timescales.
- **Derivation sketch:** mass in a thin shell is $4\pi r^2\rho\,dr$.
- **Interpretation:** relates density profile to enclosed mass.
- **Validity:** standard stellar-structure equation; convection and rotation add complications.
- **Applications:** stellar models, white dwarfs, neutron stars, galaxies.
- **Worked example:** uniform density $\rho=1000\,\mathrm{kg\,m^{-3}}$ out to $r=10^6\,\mathrm{m}$ gives $M_r=4\pi(10^6)^3(1000)/3=4.19\times10^{18}\,\mathrm{kg}$.
- **Extensions:** general relativistic mass function in TOV.
- **Limitations:** spherical symmetry fails for rapid rotators or mergers.
- **References:** Kippenhahn, Weigert & Weiss, *Stellar Structure and Evolution* (2012); Clayton (1968).

### EQ-ST-002 — Hydrostatic equilibrium

- **Class/status:** EXACT_LAW within stellar-structure assumptions.
- **Expression:**
  \[
  \frac{dP}{dr}=-\frac{GM_r\rho}{r^{2}}
  =-\rho g ,
  \qquad g=\frac{GM_r}{r^2}.
  \]
- **Symbols and units:** $P$ pressure [Pa = kg m$^{-1}$ s$^{-2}$]; $M_r$ [kg]; $\rho$ [kg m$^{-3}$]; $g$ [m s$^{-2}$].
- **Dimensional analysis:** pressure gradient has units Pa/m = kg m$^{-2}$ s$^{-2}$; RHS $\rho g$ same.
- **Assumptions:** hydrostatic balance, spherical symmetry, no acceleration.
- **Derivation sketch:** balance pressure gradient force against gravity in a shell; pressure decreases outward.
- **Interpretation:** pressure supports the star against collapse; central pressure scales as $GM^2/R^4$.
- **Validity:** valid when dynamical time is short compared with evolutionary changes.
- **Applications:** stellar interiors, planetary interiors, galaxy clusters.
- **Worked example:** solar center estimate $P_c\sim GM_\odot^2/(8\pi R_\odot^4)\sim10^{16}\,\mathrm{Pa}$, about $10^{11}\,\mathrm{atm}$.
- **Extensions:** general relativistic TOV equation for compact stars.
- **Limitations:** breaks down in shocks, pulsations, and rapid accretion.
- **References:** Kippenhahn et al. (2012); Shapiro & Teukolsky (1983).

### EQ-ST-003 — Luminosity gradient

- **Class/status:** EXACT_LAW for steady spherical energy generation.
- **Expression:**
  \[
  \frac{dL_r}{dr}=4\pi r^{2}\rho(r)\,\epsilon(r),
  \qquad
  L_r=\int_0^r4\pi r'^2\rho\epsilon\,dr' .
  \]
- **Symbols and units:** $L_r$ luminosity inside radius $r$ [W]; $\epsilon$ energy generation per unit mass [W kg$^{-1}$]; $\rho$ [kg m$^{-3}$].
- **Dimensional analysis:** $r^2\rho\epsilon\,dr$ gives W.
- **Assumptions:** all generated energy transported outward locally, no sinks.
- **Derivation sketch:** energy generated in shell $dr$ equals $4\pi r^2\rho\epsilon\,dr$.
- **Interpretation:** interior luminosity grows where nuclear burning or gravitational contraction occurs.
- **Validity:** standard stellar-structure equation.
- **Applications:** main-sequence and post-main-sequence models.
- **Worked example:** if $\epsilon=10^{-3}\,\mathrm{W\,kg^{-1}}$ throughout a $1\,M_\odot$ star, total $L=\epsilon M=10^{-3}(1.989\times10^{30})=1.99\times10^{27}\,\mathrm{W}$, about $5L_\odot$.
- **Extensions:** neutrino losses, accretion luminosity, time-dependent contraction.
- **Limitations:** energy transport and losses must be included separately.
- **References:** Clayton (1968); Kippenhahn et al. (2012).

### EQ-ST-004 — Radiative temperature gradient

- **Class/status:** EXACT_LAW under diffusion approximation.
- **Expression:**
  \[
  \frac{dT}{dr}=-\frac{3\kappa\rho}{16\sigma_{\rm SB}T^{3}}\frac{L_r}{4\pi r^{2}},
  \]
  where $\kappa$ is opacity [m$^2$ kg$^{-1}$].
- **Symbols and units:** $T$ [K]; $\kappa$ [m$^2$ kg$^{-1}$]; $L_r$ [W]; $r$ [m].
- **Dimensional analysis:** reduces to K/m.
- **Assumptions:** radiative diffusion, LTE, gray or frequency-integrated opacity.
- **Derivation sketch:** radiative flux $F=-(4acT^3/3\kappa\rho)dT/dr$ combined with $L_r=4\pi r^2F$.
- **Interpretation:** steeper temperature gradients occur where opacity is high or flux large.
- **Validity:** optically thick radiative regions; fails in convective zones.
- **Applications:** stellar interiors, massive-star envelopes.
- **Worked example:** for $\kappa=0.1\,\mathrm{m^2\,kg^{-1}}$, $\rho=10^{-4}\,\mathrm{kg\,m^{-3}}$, $T=6000\,\mathrm{K}$, $r=7\times10^8\,\mathrm{m}$, $L_r=4\times10^{24}\,\mathrm{W}$, the formula gives $|dT/dr|\simeq1.0\times10^{-4}\,\mathrm{K\,m^{-1}}$.
- **Extensions:** frequency-dependent opacities and non-gray atmospheres.
- **Limitations:** convection dominates when $\nabla_{\rm rad}>\nabla_{\rm ad}$.
- **References:** Kippenhahn et al. (2012); Rybicki & Lightman (1979).

### EQ-ST-005 — Schwarzschild convection criterion

- **Class/status:** MODEL criterion for convective instability.
- **Expression:**
  \[
  \nabla_{\rm rad}=\left(\frac{d\ln T}{d\ln P}\right)_{\rm rad}
  >\nabla_{\rm ad}=\left(\frac{d\ln T}{d\ln P}\right)_{\rm ad}
  \quad\Rightarrow\quad\text{convection}.
  \]
- **Symbols and units:** $\nabla$ dimensionless logarithmic gradients.
- **Dimensional analysis:** dimensionless.
- **Assumptions:** local stability analysis, efficient convection assumption.
- **Derivation sketch:** if radiative gradient exceeds adiabatic, displaced parcel remains hotter/less dense and rises.
- **Interpretation:** convective regions have nearly adiabatic stratification.
- **Validity:** standard mixing-length theory criterion.
- **Applications:** stellar interiors, giant branches, massive stars.
- **Worked example:** ideal monatomic gas has $\nabla_{\rm ad}=2/5=0.4$; solar convection zone maintains $\nabla\simeq\nabla_{\rm ad}$.
- **Extensions:** Ledoux criterion including composition gradients.
- **Limitations:** criterion alone does not determine convective flux; mixing length needed.
- **References:** Schwarzschild (1906); Kippenhahn et al. (2012).

### EQ-ST-006 — Virial theorem for a star

- **Class/status:** EXACT_LAW for a self-gravitating system in equilibrium.
- **Expression:**
  \[
  2K+W=0,\qquad E=K+W=-K=\frac{W}{2},
  \]
  where $K$ is total kinetic/thermal energy and $W<0$ gravitational potential energy.
- **Symbols and units:** energies [J].
- **Dimensional analysis:** J.
- **Assumptions:** Newtonian gravity, steady state or slow evolution, $1/r$ potential.
- **Derivation sketch:** take $\frac12 d^2I/dt^2$ for moment of inertia $I=\sum m_ir_i^2$ and apply the virial theorem.
- **Interpretation:** half the released gravitational energy becomes thermal energy; the other half is radiated or remains as binding energy.
- **Validity:** Newtonian equilibrium; relativistic stars need GR virial generalizations.
- **Applications:** stellar energy sources, cluster dynamics, stability estimates.
- **Worked example:** for a uniform star $W=-3GM^2/(5R)$; with $M=M_\odot$, $R=R_\odot$, $|W|=3(6.674\times10^{-11})(1.989\times10^{30})^2/[5(6.957\times10^8)]=2.28\times10^{41}\,\mathrm{J}$.
- **Extensions:** tensor virial theorem, rotation and magnetic fields.
- **Limitations:** not a complete stellar model; radiation pressure and degeneracy alter details.
- **References:** Chandrasekhar (1939); Binney & Tremaine (2008).

### EQ-ST-007 — Free-fall time

- **Class/status:** EXACT_LAW for pressureless collapse of uniform sphere.
- **Expression:**
  \[
  t_{\rm ff}=\sqrt{\frac{3\pi}{32G\rho}}
  =\sqrt{\frac{3\pi R^3}{32GM}} .
  \]
- **Symbols and units:** $t_{\rm ff}$ [s]; $\rho$ [kg m$^{-3}$]; $G$ [m$^3$ kg$^{-1}$ s$^{-2}$].
- **Dimensional analysis:** $(G\rho)^{-1/2}$ gives seconds.
- **Assumptions:** uniform density, no pressure, no rotation, Newtonian gravity.
- **Derivation sketch:** solve radial free-fall of a pressureless sphere; collapse time is $\pi/2$ times the free-fall timescale.
- **Interpretation:** minimum collapse timescale for a self-gravitating cloud.
- **Validity:** idealized pressureless collapse; real clouds are turbulent and magnetized.
- **Applications:** star formation, galaxy formation, collapse simulations.
- **Worked example:** $\rho=10^{-19}\,\mathrm{kg\,m^{-3}}$ gives $t_{\rm ff}=\sqrt{3\pi/(32(6.674\times10^{-11})(10^{-19}))}=3.75\times10^{14}\,\mathrm{s}=1.19\times10^7\,\mathrm{yr}$.
- **Extensions:** nonuniform density and magnetic support increase times.
- **Limitations:** pressure and turbulence can delay collapse by orders of magnitude.
- **References:** Shu (1987), *The Physics of Astrophysics I*; Binney & Tremaine (2008).

### EQ-ST-008 — Jeans length

- **Class/status:** APPROXIMATION for gravitational instability of a uniform medium.
- **Expression:**
  \[
  \lambda_J=\frac{c_s}{\sqrt{G\rho}}
  \quad\text{or}\quad
  \lambda_J=c_s\sqrt{\frac{\pi}{G\rho}},
  \]
  depending on convention; the key scaling is $\lambda_J\sim c_s/\sqrt{G\rho}$.
- **Symbols and units:** $\lambda_J$ [m]; $c_s=\sqrt{\gamma P/\rho}$ isothermal/adiabatic sound speed [m s$^{-1}$]; $\rho$ [kg m$^{-3}$].
- **Dimensional analysis:** $c_s/\sqrt{G\rho}$ gives m.
- **Assumptions:** uniform medium, small perturbations, pressure and self-gravity balance.
- **Derivation sketch:** perturbation analysis of continuity, Euler, and Poisson equations yields instability when wavelength exceeds the Jeans scale.
- **Interpretation:** perturbations larger than $\lambda_J$ collapse; smaller ones oscillate as sound waves.
- **Validity:** linear theory, uniform medium; real clouds are clumpy and magnetized.
- **Applications:** molecular clouds, star formation, cosmological structure.
- **Worked example:** $c_s=0.2\,\mathrm{km\,s^{-1}}=200\,\mathrm{m\,s^{-1}}$, $\rho=10^{-19}\,\mathrm{kg\,m^{-3}}$ gives $\lambda_J\sim200/\sqrt{6.674\times10^{-30}}=2.4\times10^{15}\,\mathrm{m}=0.08\,\mathrm{pc}$.
- **Extensions:** non-isothermal, magnetized, rotating Jeans criteria.
- **Limitations:** coefficient depends on geometry and thermodynamics.
- **References:** Jeans (1902); Shu (1992), *The Physics of Astrophysics II*.

### EQ-ST-009 — Jeans mass

- **Class/status:** APPROXIMATION derived from Jeans length.
- **Expression:**
  \[
  M_J=\frac{4\pi}{3}\rho\left(\frac{\lambda_J}{2}\right)^{3}
  \quad\text{or}\quad
  M_J\sim\frac{c_s^{3}}{G^{3/2}\rho^{1/2}} .
  \]
- **Symbols and units:** $M_J$ [kg]; $c_s$ [m s$^{-1}$]; $\rho$ [kg m$^{-3}$].
- **Dimensional analysis:** $(\mathrm{m^3\,s^{-3}})/(\mathrm{m^{9/2}\,kg^{-3/2}\,s^{-3}}\cdot\mathrm{kg^{1/2}\,m^{-3/2}})$ reduces to kg under the standard expression.
- **Assumptions:** same as Jeans length.
- **Derivation sketch:** mass inside a sphere of radius $\lambda_J/2$.
- **Interpretation:** characteristic mass that can collapse under self-gravity.
- **Validity:** linear uniform-medium estimate.
- **Applications:** molecular cloud cores, protostellar masses, cosmological halos.
- **Worked example:** using $\lambda_J=2.4\times10^{15}\,\mathrm{m}$ and $\rho=10^{-19}\,\mathrm{kg\,m^{-3}}$, $M_J=(4\pi/3)(10^{-19})(1.2\times10^{15})^3=7.2\times10^{26}\,\mathrm{kg}=0.36\,M_\odot$.
- **Extensions:** Bonnor-Ebert spheres, turbulent Jeans mass.
- **Limitations:** highly sensitive to temperature and density assumptions.
- **References:** Shu (1992); Binney & Tremaine (2008).

### EQ-ST-010 — Lane–Emden equation

- **Class/status:** EXACT_LAW for polytropic stellar models.
- **Expression:**
  \[
  \frac{1}{\xi^{2}}\frac{d}{d\xi}\left(\xi^{2}\frac{d\theta}{d\xi}\right)=-\theta^{n},
  \qquad
  P=K\rho^{1+1/n},
  \]
  with $\rho=\rho_c\theta^n$, $r=a\xi$, and $a^2=(n+1)K\rho_c^{1/n-1}/(4\pi G)$.
- **Symbols and units:** $\theta$ dimensionless; $\xi$ dimensionless; $n$ polytropic index; $K$ [Pa (m$^3$ kg$^{-1}$)$^{1+1/n}$]; $a$ [m].
- **Dimensional analysis:** dimensionless differential equation.
- **Assumptions:** spherical polytrope, Newtonian gravity, hydrostatic equilibrium.
- **Derivation sketch:** combine continuity, hydrostatic equilibrium, and polytropic EOS; rescale variables to remove constants.
- **Interpretation:** describes density and pressure profiles of simple stellar models.
- **Validity:** $n<5$ for finite radius; real stars have varying EOS.
- **Applications:** white dwarfs ($n=1.5$ or $3$), protostars, neutron-star approximations.
- **Worked example:** for $n=1.5$ and $\rho_c=10^4\,\mathrm{kg\,m^{-3}}$, numerical solution gives $\xi_1\simeq3.65$ and radius $R=a\xi_1$ once $a$ is computed from $K$.
- **Extensions:** rotating and relativistic polytropes.
- **Limitations:** single polytropic index cannot capture realistic stellar evolution.
- **References:** Chandrasekhar (1939); Kippenhahn et al. (2012).

### EQ-ST-011 — Polytropic equation of state

- **Class/status:** MODEL.
- **Expression:**
  \[
  P=K\rho^{1+1/n},
  \qquad
  c_s^2=\left(\frac{dP}{d\rho}\right)_s=\frac{n+1}{n}K\rho^{1/n}.
  \]
- **Symbols and units:** $P$ [Pa]; $\rho$ [kg m$^{-3}$]; $K$ polytropic constant; $n$ dimensionless index.
- **Dimensional analysis:** $K$ units chosen to make pressure units correct.
- **Assumptions:** barotropic relation, adiabatic or isothermal stratification.
- **Derivation sketch:** parameterize pressure–density relation by a single power law.
- **Interpretation:** $n=0$ incompressible, $n=1$ isothermal ideal gas, $n=3/2$ nonrelativistic degeneracy, $n=3$ relativistic degeneracy.
- **Validity:** useful approximation for degenerate and simple stellar interiors.
- **Applications:** white dwarfs, neutron stars, stellar models.
- **Worked example:** nonrelativistic degenerate electron gas has $P\propto\rho^{5/3}$, corresponding to $n=3/2$.
- **Extensions:** piecewise polytropes for composite stars.
- **Limitations:** real EOS includes composition, temperature, and interactions.
- **References:** Chandrasekhar (1939); Shapiro & Teukolsky (1983).

### EQ-ST-012 — Mass–luminosity relation

- **Class/status:** EMPIRICAL.
- **Expression:**
  \[
  \frac{L}{L_\odot}\simeq\left(\frac{M}{M_\odot}\right)^{\alpha},
  \qquad \alpha\simeq3.5\ \text{for }0.4\lesssim M/M_\odot\lesssim20 .
  \]
- **Symbols and units:** dimensionless masses and luminosities.
- **Dimensional analysis:** dimensionless.
- **Assumptions:** main-sequence stars of near-solar composition.
- **Derivation sketch:** fits to stellar models and binary-star masses; luminosity scales steeply with mass through core temperature.
- **Interpretation:** more massive stars are much more luminous; useful for estimating masses.
- **Validity:** main sequence only; breaks down for giants, compact objects, and very low/high masses.
- **Applications:** stellar population synthesis, galaxy modeling, distance estimates.
- **Worked example:** a $2\,M_\odot$ main-sequence star has $L\simeq2^{3.5}=11.3\,L_\odot$.
- **Extensions:** metallicity-dependent calibrations.
- **Limitations:** scatter and regime dependence; not a physical law.
- **References:** Eker et al. (2015) empirical MLR; Kippenhahn et al. (2012).

### EQ-ST-013 — Eddington luminosity

- **Class/status:** EXACT_LAW under electron-scattering opacity.
- **Expression:**
  \[
  L_{\rm Edd}=\frac{4\pi GMm_pc}{\sigma_T},
  \qquad
  \frac{L_{\rm Edd}}{L_\odot}\simeq3.2\times10^4\frac{M}{M_\odot}.
  \]
- **Symbols and units:** $L_{\rm Edd}$ [W]; $M$ [kg]; $m_p$ proton mass [kg]; $\sigma_T$ Thomson cross section [m$^2$].
- **Dimensional analysis:** $GMm_p/\sigma_T$ gives W after multiplying by $c$.
- **Assumptions:** spherical symmetry, electron scattering dominates opacity, steady state.
- **Derivation sketch:** radiation force on electrons $F_{\rm rad}=L\sigma_T/(4\pi r^2c)$ balances gravity $GMm_p/r^2$.
- **Interpretation:** maximum luminosity before radiation pressure unbinds the outer layers.
- **Validity:** Thomson-scattering limit; other opacities change the coefficient.
- **Applications:** massive stars, accreting compact objects, ULXs.
- **Worked example:** for $M=M_\odot$, $L_{\rm Edd}=4\pi(6.674\times10^{-11})(1.989\times10^{30})(1.673\times10^{-27})(3\times10^8)/(6.652\times10^{-29})=1.26\times10^{31}\,\mathrm{W}=3.3\times10^4\,L_\odot$.
- **Extensions:** general relativistic and anisotropic corrections.
- **Limitations:** real opacities and geometry make the limit approximate.
- **References:** Eddington (1926); Shapiro & Teukolsky (1983).

### EQ-ST-014 — Nuclear energy-generation scaling

- **Class/status:** MODEL/EMPIRICAL approximation to reaction networks.
- **Expression:**
  \[
  \epsilon_{\rm nuc}=\epsilon_0\,\rho^\lambda T^\nu ,
  \]
  with $\lambda,\nu$ depending on reaction chain and temperature regime.
- **Symbols and units:** $\epsilon_{\rm nuc}$ energy per unit mass per time [W kg$^{-1}$]; $\rho$ [kg m$^{-3}$]; $T$ [K].
- **Dimensional analysis:** $\epsilon_0$ absorbs units.
- **Assumptions:** power-law approximation over a limited temperature/density range.
- **Derivation sketch:** fit to detailed nuclear reaction networks; pp chains and CNO cycle have different temperature sensitivities.
- **Interpretation:** small temperature changes produce large luminosity changes in massive stars.
- **Validity:** only within calibrated ranges; reaction thresholds cause breaks.
- **Applications:** stellar evolution codes, main-sequence lifetimes.
- **Worked example:** CNO cycle roughly $\epsilon\propto T^{16}$–$T^{20}$; a 10% core temperature increase can raise energy generation by a factor $\sim5$.
- **Extensions:** full reaction networks with screening and weak rates.
- **Limitations:** not a universal law; metallicity and burning stage matter.
- **References:** Clayton (1968); Kippenhahn et al. (2012).

### EQ-ST-015 — pp-chain energy release scaling

- **Class/status:** APPROXIMATION for low-mass main-sequence stars.
- **Expression:**
  \[
  \epsilon_{pp}\propto \rho X^2 T^4
  \quad\text{for }T\lesssim1.8\times10^7\,\mathrm{K},
  \]
  where $X$ is hydrogen mass fraction.
- **Symbols and units:** $X$ dimensionless mass fraction.
- **Dimensional analysis:** scaling relation only.
- **Assumptions:** pp chain dominates, nondegenerate protons, moderate screening.
- **Derivation sketch:** weak-interaction bottleneck makes pp rate only weakly temperature dependent.
- **Interpretation:** low-mass stars have gentle central burning and long lifetimes.
- **Validity:** solar-type and lower-mass main-sequence cores.
- **Applications:** stellar lifetimes, chemical evolution.
- **Worked example:** Sun's pp-chain luminosity is $L_\odot=3.828\times10^{26}\,\mathrm{W}$; lowering core temperature by 5% reduces energy generation by roughly 20%.
- **Extensions:** pep branch, CNO onset at higher mass.
- **Limitations:** ignores screening, neutrino losses, and reaction branches.
- **References:** Bahcall reviews on solar fusion; Clayton (1968).

### EQ-ST-016 — Triple-alpha reaction energy release

- **Class/status:** APPROXIMATION/model for helium ignition.
- **Expression:**
  \[
  Q_{3\alpha}\simeq7.275\,\mathrm{MeV}
  \]
  per helium nucleus formed from three alpha particles, before neutrino and thermal corrections.
- **Symbols and units:** $Q$ energy release [J or MeV].
- **Dimensional analysis:** energy.
- **Assumptions:** $^4$He formation via $^8$Be resonance and $^{12}$C formation.
- **Derivation sketch:** nuclear mass difference between $3\,m_\alpha$ and $m_{^{12}{\rm C}}$ gives $Q$.
- **Interpretation:** helium burning requires high temperature because $^8$Be is unbound.
- **Validity:** order-of-magnitude energy release; detailed rate requires resonances.
- **Applications:** red giants, horizontal branch, supernova progenitors.
- **Worked example:** $7.275\,\mathrm{MeV}=1.165\times10^{-12}\,\mathrm{J}$; burning $1\,M_\odot$ of helium releases $\sim10^{44}\,\mathrm{J}$ before efficiency losses.
- **Extensions:** $^{12}$C($\alpha,\gamma$)$^{16}$O competition sets C/O ratio.
- **Limitations:** rate is strongly temperature-sensitive and uncertain at low T.
- **References:** Rolfs & Rodney, *Cauldrons in the Cosmos* (1988); Kippenhahn et al. (2012).

### EQ-ST-017 — Energy-generation integral

- **Class/status:** EXACT_LAW for steady spherical burning.
- **Expression:**
  \[
  L_r=\int_0^r4\pi r'^2\rho(r')\epsilon(r')\,dr',
  \qquad
  L=L_R=\int_0^R4\pi r'^2\rho\epsilon\,dr' .
  \]
- **Symbols and units:** as EQ-ST-003.
- **Dimensional analysis:** W.
- **Assumptions:** spherical symmetry and steady energy generation.
- **Derivation sketch:** sum shell contributions to luminosity.
- **Interpretation:** total stellar luminosity equals integrated nuclear energy release plus gravitational contraction terms.
- **Validity:** standard stellar-structure equation.
- **Applications:** stellar models, post-main-sequence evolution.
- **Worked example:** uniform $\rho=1410\,\mathrm{kg\,m^{-3}}$ and $\epsilon=2\times10^{-3}\,\mathrm{W\,kg^{-1}}$ over $R=R_\odot$ gives $L=\epsilon M=3.98\times10^{27}\,\mathrm{W}=10.4\,L_\odot$.
- **Extensions:** time-dependent contraction luminosity.
- **Limitations:** energy transport must still be solved separately.
- **References:** Kippenhahn et al. (2012).

### EQ-ST-018 — Ideal gas pressure

- **Class/status:** EXACT_LAW for nondegenerate gas.
- **Expression:**
  \[
  P=\frac{\rho k_BT}{\mu m_u}=n k_BT ,
  \]
  where $\mu$ is mean molecular weight and $m_u$ atomic mass unit.
- **Symbols and units:** $P$ [Pa]; $\rho$ [kg m$^{-3}$]; $k_B$ [J K$^{-1}$]; $T$ [K]; $\mu$ dimensionless.
- **Dimensional analysis:** $(\mathrm{kg\,m^{-3}})(\mathrm{J\,K^{-1}})(\mathrm{K})/(\mathrm{kg})=\mathrm{kg\,m^{-1}\,s^{-2}}=\mathrm{Pa}$.
- **Assumptions:** nondegenerate, nonrelativistic particles, LTE.
- **Derivation sketch:** kinetic theory of gases.
- **Interpretation:** thermal pressure supports stellar envelopes and cores when not degenerate.
- **Validity:** most stellar interiors except degenerate regions.
- **Applications:** stellar structure, atmospheres, convection.
- **Worked example:** solar photosphere $T=5800\,\mathrm{K}$, $\mu=0.6$ gives $P/\rho=k_BT/(\mu m_u)=1.1\times10^5\,\mathrm{J\,kg^{-1}}$; for $\rho=10^{-4}\,\mathrm{kg\,m^{-3}}$, $P=11\,\mathrm{Pa}$.
- **Extensions:** partial ionization changes $\mu$.
- **Limitations:** fails for degenerate electrons or relativistic particles.
- **References:** Kippenhahn et al. (2012).

### EQ-ST-019 — Radiation pressure

- **Class/status:** EXACT_LAW for isotropic blackbody radiation.
- **Expression:**
  \[
  P_{\rm rad}=\frac{aT^{4}}{3}
  =\frac{4\sigma_{\rm SB}}{3c}T^{4},
  \qquad a=\frac{4\sigma_{\rm SB}}{c}=7.566\times10^{-16}\,\mathrm{J\,m^{-3}\,K^{-4}}.
  \]
- **Symbols and units:** $P_{\rm rad}$ [Pa]; $T$ [K].
- **Dimensional analysis:** J m$^{-3}$ = Pa.
- **Assumptions:** isotropic radiation field, blackbody spectrum.
- **Derivation sketch:** integrate momentum flux of Planck spectrum over solid angle.
- **Interpretation:** dominates in massive-star cores and drives Eddington limit.
- **Validity:** LTE radiation field; scattering reduces effective pressure coupling.
- **Applications:** massive stars, accretion disks, stellar pulsations.
- **Worked example:** $T=10^7\,\mathrm{K}$ gives $P_{\rm rad}=aT^4/3=2.52\times10^{12}\,\mathrm{Pa}$, about $25\,Mbar$.
- **Extensions:** frequency-dependent radiation pressure and flux-limited diffusion.
- **Limitations:** anisotropic radiation fields require tensor pressure.
- **References:** Rybicki & Lightman (1979); Kippenhahn et al. (2012).

### EQ-ST-020 — Electron degeneracy pressure

- **Class/status:** EXACT_LAW in limiting regimes; MODEL interpolation between them.
- **Expression:**
  \[
  P_{\rm deg}\simeq
  \begin{cases}
  K_1\rho^{5/3}, & \text{nonrelativistic},\\[2mm]
  K_2\rho^{4/3}, & \text{ultrarelativistic},
  \end{cases}
  \]
  with $K_1=(3\pi^2)^{2/3}\hbar^2/(5m_e)(1/(\mu_e m_u))^{5/3}$ and $K_2=(3\pi^2)^{1/3}\hbar c/4(1/(\mu_e m_u))^{4/3}$ in SI form.
- **Symbols and units:** $P$ [Pa]; $\rho$ [kg m$^{-3}$]; $\mu_e$ electrons per baryon; $\hbar$ [J s].
- **Dimensional analysis:** constants chosen to yield Pa.
- **Assumptions:** degenerate electron gas, zero temperature or low T, uniform density.
- **Derivation sketch:** fill momentum states up to Fermi momentum; pressure is integral of momentum flux.
- **Interpretation:** quantum pressure supports white dwarfs and neutron stars.
- **Validity:** high density, low temperature relative to Fermi energy.
- **Applications:** white dwarfs, neutron stars, brown dwarfs.
- **Worked example:** solar-mass white dwarf has $\rho\sim10^9\,\mathrm{kg\,m^{-3}}$ and $R\sim10^7\,\mathrm{m}$, roughly Earth size.
- **Extensions:** finite temperature, Coulomb corrections, neutron degeneracy.
- **Limitations:** inverse beta decays and nuclear reactions can soften EOS.
- **References:** Chandrasekhar (1939); Shapiro & Teukolsky (1983).

### EQ-ST-021 — Adiabatic sound speed

- **Class/status:** EXACT_LAW for small perturbations.
- **Expression:**
  \[
  c_s^2=\left(\frac{\partial P}{\partial\rho}\right)_s
  =\frac{\gamma P}{\rho},
  \]
  for ideal gas with adiabatic index $\gamma$.
- **Symbols and units:** $c_s$ [m s$^{-1}$]; $\gamma$ dimensionless.
- **Dimensional analysis:** Pa/(kg m$^{-3}$) = m$^2$ s$^{-2}$.
- **Assumptions:** adiabatic perturbations, barotropic EOS.
- **Derivation sketch:** linearize continuity and momentum equations.
- **Interpretation:** speed of pressure waves; enters Jeans mass and pulsations.
- **Validity:** local thermodynamic equilibrium, small amplitudes.
- **Applications:** convection, pulsation theory, stability analysis.
- **Worked example:** ideal monatomic gas $\gamma=5/3$, solar core $P/\rho\sim10^9\,\mathrm{J\,kg^{-1}}$ gives $c_s\sim10^6\,\mathrm{m\,s^{-1}}$.
- **Extensions:** nonadiabatic and relativistic sound speeds.
- **Limitations:** radiation pressure modifies effective $\gamma$.
- **References:** Kippenhahn et al. (2012).

### EQ-ST-022 — Chandrasekhar mass limit

- **Class/status:** EXACT_LAW within ideal degenerate EOS.
- **Expression:**
  \[
  M_{\rm Ch}=\omega_3^0\left(\frac{\hbar c}{G}\right)^{3/2}
  \left(\frac{1}{\mu_e m_u}\right)^2
  \simeq1.456\left(\frac{2}{\mu_e}\right)^2M_\odot ,
  \]
  where $\omega_3^0=2.01824$ for the $n=3$ polytrope.
- **Symbols and units:** $M_{\rm Ch}$ [kg]; $\mu_e$ mean molecular weight per electron.
- **Dimensional analysis:** $(\hbar c/G)^{3/2}$ has units kg.
- **Assumptions:** cold catalyzed matter, relativistic electron degeneracy, no rotation or magnetic support.
- **Derivation sketch:** solve Lane–Emden $n=3$ polytrope; mass is independent of radius at the limiting configuration.
- **Interpretation:** maximum mass of a nonrotating white dwarf supported by electron degeneracy.
- **Validity:** idealized zero-temperature EOS; finite temperature and composition change value slightly.
- **Applications:** Type Ia supernovae, white dwarf stability, neutron-star formation.
- **Worked example:** carbon/oxygen white dwarf $\mu_e=2$ gives $M_{\rm Ch}\simeq1.456\,M_\odot$.
- **Extensions:** rotating and magnetized white dwarfs, accretion-induced collapse.
- **Limitations:** inverse beta decays and pycnonuclear reactions can reduce effective limit.
- **References:** Chandrasekhar (1935, 1939); Shapiro & Teukolsky (1983).

### EQ-ST-023 — Tolman–Oppenheimer–Volkoff equation

- **Class/status:** EXACT_LAW in general relativistic hydrostatic equilibrium.
- **Expression:**
  \[
  \frac{dP}{dr}=-\frac{G\left(m+\frac{4\pi r^3P}{c^2}\right)
  \left(\rho+\frac{P}{c^2}\right)}
  {r^2\left(1-\frac{2Gm}{rc^2}\right)},
  \qquad
  \frac{dm}{dr}=4\pi r^2\rho .
  \]
- **Symbols and units:** $P$ [Pa]; $\rho$ total mass-energy density [kg m$^{-3}$]; $m$ gravitational mass inside $r$ [kg]; $c$ [m s$^{-1}$].
- **Dimensional analysis:** reduces to pressure gradient units.
- **Assumptions:** static spherical spacetime, perfect fluid, isotropic pressure.
- **Derivation sketch:** solve Einstein equations for a static perfect-fluid sphere.
- **Interpretation:** GR corrections strengthen gravity and add pressure-energy terms; determines neutron-star mass–radius relation.
- **Validity:** nonrotating cold neutron stars; rotation requires numerical relativity.
- **Applications:** neutron-star structure, maximum mass, tidal deformability.
- **Worked example:** a $1.4\,M_\odot$ neutron star typically has $R\sim11$–$13\,\mathrm{km}$ for modern EOS, though EOS-dependent.
- **Extensions:** rotating stars, differential rotation, temperature.
- **Limitations:** EOS uncertainty dominates mass–radius predictions.
- **References:** Tolman (1939); Oppenheimer & Volkoff (1939); Shapiro & Teukolsky (1983).

### EQ-ST-024 — Kelvin–Helmholtz time

- **Class/status:** APPROXIMATION/model for gravitational contraction luminosity.
- **Expression:**
  \[
  t_{\rm KH}\sim\frac{GM^2}{RL}
  \quad\text{or}\quad
  t_{\rm KH}\sim\frac{|E|}{L},
  \]
  where $|E|$ is total binding energy.
- **Symbols and units:** $t_{\rm KH}$ [s]; $M,R,L$ stellar mass, radius, luminosity.
- **Dimensional analysis:** $(GM^2/R)/L$ gives seconds.
- **Assumptions:** luminosity powered by gravitational contraction.
- **Derivation sketch:** gravitational potential energy released divided by luminosity.
- **Interpretation:** timescale on which a star could radiate its binding energy.
- **Validity:** order-of-magnitude; degeneracy and nuclear sources alter evolution.
- **Applications:** pre-main-sequence stars, white dwarf cooling, protostars.
- **Worked example:** for Sun-like values, $t_{\rm KH}\sim(6.674\times10^{-11})(1.989\times10^{30})^2/[(6.957\times10^8)(3.828\times10^{26})]=7.9\times10^6\,\mathrm{yr}$ times a factor of order unity.
- **Extensions:** detailed virial theorem with radiation and degeneracy.
- **Limitations:** coefficient depends on density profile and energy source.
- **References:** Kippenhahn et al. (2012).

### EQ-ST-025 — Nuclear timescale

- **Class/status:** MODEL estimate of fuel lifetime.
- **Expression:**
  \[
  t_{\rm nuc}\sim\frac{\epsilon_{\rm nuc}M}{L}
  \quad\text{or}\quad
  t_{\rm nuc}\sim\frac{f\,\eta\,Mc^2}{L},
  \]
  where $f$ is fuel mass fraction and $\eta$ energy conversion efficiency.
- **Symbols and units:** $t_{\rm nuc}$ [s]; $\epsilon_{\rm nuc}$ [W kg$^{-1}$]; $M$ [kg]; $L$ [W].
- **Dimensional analysis:** seconds.
- **Assumptions:** steady burning, fixed fuel fraction.
- **Derivation sketch:** available nuclear energy divided by luminosity.
- **Interpretation:** main-sequence lifetime scales roughly as $M/L$.
- **Validity:** rough estimate; mass loss and mixing change lifetimes.
- **Applications:** stellar populations, chemical evolution, galaxy modeling.
- **Worked example:** hydrogen burning converts $\sim0.7\%$ of rest mass; a $1\,M_\odot$ star burning 10% of its mass has $E\sim0.007(0.1M_\odot)c^2=1.25\times10^{43}\,\mathrm{J}$, giving $t\sim10^{10}\,\mathrm{yr}$ at $L_\odot$.
- **Extensions:** detailed stellar evolution tracks.
- **Limitations:** oversimplified; does not include convective mixing or mass loss.
- **References:** Kippenhahn et al. (2012).

## 4. Plasma and magnetohydrodynamics

### EQ-PL-001 — Plasma frequency

- **Class/status:** EXACT_LAW for cold electron plasma oscillations.
- **Expression:**
  \[
  \omega_{pe}=\sqrt{\frac{n_e e^{2}}{\epsilon_0 m_e}},
  \qquad
  f_{pe}=\frac{\omega_{pe}}{2\pi}
  \simeq8.98\sqrt{n_e[\mathrm{cm^{-3}}]}\ \mathrm{kHz}.
  \]
- **Symbols and units:** $n_e$ electron number density [m$^{-3}$ or cm$^{-3}$]; $e$ [C]; $\epsilon_0$ [F m$^{-1}$]; $m_e$ [kg].
- **Dimensional analysis:** $e^2/\epsilon_0$ has units J m; divided by mass gives s$^{-2}$.
- **Assumptions:** cold, collisionless electron plasma; ions stationary on electron timescales.
- **Derivation sketch:** displace electrons relative to ions; restoring Coulomb force gives harmonic oscillation.
- **Interpretation:** natural frequency below which EM waves cannot propagate.
- **Validity:** electron-scale plasma; include ions for lower-frequency waves.
- **Applications:** radio bursts, pulsar magnetospheres, space plasma.
- **Worked example:** $n_e=10^6\,\mathrm{cm^{-3}}=10^{12}\,\mathrm{m^{-3}}$ gives $f_{pe}\simeq8.98(1000)\,\mathrm{kHz}=8.98\,\mathrm{MHz}$.
- **Extensions:** ion plasma frequency, relativistic and magnetized versions.
- **Limitations:** collisions and temperature modify damping.
- **References:** Boyd & Sanderson, *The Physics of Plasmas* (2003); Gurnett & Bhattacharjee (2005).

### EQ-PL-002 — Debye length

- **Class/status:** EXACT_LAW/definition for thermal shielding scale.
- **Expression:**
  \[
  \lambda_D=\sqrt{\frac{\epsilon_0 k_BT}{n_e e^{2}}}
  \simeq743\sqrt{\frac{T[\mathrm{K}]}{n_e[\mathrm{cm^{-3}}]}}\ \mathrm{cm}.
  \]
- **Symbols and units:** $\lambda_D$ [m]; $T$ [K]; $n_e$ [m$^{-3}$].
- **Dimensional analysis:** thermal energy per charge squared over plasma parameter.
- **Assumptions:** Maxwellian plasma, $\lambda_D$ larger than interparticle spacing.
- **Derivation sketch:** balance thermal kinetic energy against electrostatic potential energy of a charge cloud.
- **Interpretation:** scale over which charge imbalance is screened.
- **Validity:** ideal plasma criterion $n_e\lambda_D^3\gg1$.
- **Applications:** laboratory plasmas, solar wind, magnetospheres.
- **Worked example:** $T=10^4\,\mathrm{K}$, $n_e=10^6\,\mathrm{cm^{-3}}$ gives $\lambda_D=743\sqrt{10^4/10^6}=74.3\,\mathrm{cm}$.
- **Extensions:** multi-species Debye lengths.
- **Limitations:** fails in strongly coupled or relativistic plasmas.
- **References:** Boyd & Sanderson (2003).

### EQ-PL-003 — Electron gyrofrequency

- **Class/status:** EXACT_LAW.
- **Expression:**
  \[
  \Omega_{ce}=\frac{eB}{m_e},
  \qquad
  f_{ce}=\frac{eB}{2\pi m_e}
  =27.992\,B[\mathrm{T}]\ \mathrm{GHz}
  =2.7992\,B[\mathrm{kG}]\ \mathrm{MHz}.
  \]
- **Symbols and units:** $\Omega_{ce}$ angular gyrofrequency [s$^{-1}$ or rad s$^{-1}$]; $f_{ce}$ [Hz]; $B$ [T].
- **Dimensional analysis:** $eB/m_e$ gives s$^{-1}$.
- **Assumptions:** nonrelativistic electron, uniform magnetic field.
- **Derivation sketch:** Lorentz force provides centripetal acceleration for circular gyration.
- **Interpretation:** frequency of electron cyclotron motion and resonance.
- **Validity:** $\gamma$ corrections for relativistic electrons.
- **Applications:** synchrotron emission, cyclotron lines, magnetic field measurements.
- **Worked example:** $B=1\,\mathrm{G}=10^{-4}\,\mathrm{T}$ gives $f_{ce}=2.8\,\mathrm{MHz}$.
- **Extensions:** ion gyrofrequency, relativistic gyrofrequency.
- **Limitations:** pitch-angle and field gradients broaden resonances.
- **References:** Boyd & Sanderson (2003).

### EQ-PL-004 — Alfvén speed

- **Class/status:** EXACT_LAW in ideal MHD.
- **Expression:**
  \[
  v_A=\frac{B}{\sqrt{\mu_0\rho}},
  \qquad
  v_A\simeq2.18\times10^{16}\frac{B[\mathrm{T}]}{\sqrt{n[\mathrm{cm^{-3}}]}}\ \mathrm{cm\,s^{-1}}
  \ \text{for hydrogen plasma}.
  \]
- **Symbols and units:** $v_A$ [m s$^{-1}$]; $B$ [T]; $\mu_0$ [N A$^{-2}$]; $\rho$ mass density [kg m$^{-3}$].
- **Dimensional analysis:** $B/\sqrt{\mu_0\rho}$ gives m/s.
- **Assumptions:** ideal MHD, magnetic field frozen into plasma.
- **Derivation sketch:** transverse magnetic tension restores displaced field lines, giving wave speed.
- **Interpretation:** speed of Alfvén waves and magnetic disturbances.
- **Validity:** low-frequency MHD regime, $v\ll c$.
- **Applications:** solar corona, magnetospheres, accretion disks, jets.
- **Worked example:** solar corona $B=10^{-3}\,\mathrm{T}$, $n=10^8\,\mathrm{cm^{-3}}=10^{14}\,\mathrm{m^{-3}}$, $\rho\simeq1.67\times10^{-13}\,\mathrm{kg\,m^{-3}}$ gives $v_A=10^{-3}/\sqrt{(1.257\times10^{-6})(1.67\times10^{-13})}=6.9\times10^5\,\mathrm{m\,s^{-1}}=690\,\mathrm{km\,s^{-1}}$.
- **Extensions:** relativistic MHD Alfvén speed.
- **Limitations:** neglects pressure and kinetic effects at small scales.
- **References:** Boyd & Sanderson (2003); Kulsrud, *Plasma Physics for Astrophysics* (2005).

### EQ-PL-005 — Magnetosonic/adiabatic sound speed

- **Class/status:** EXACT_LAW for small-amplitude MHD waves.
- **Expression:**
  \[
  c_s^2=\frac{\gamma p}{\rho},
  \qquad
  c_{\rm ms}^2=c_s^2+v_A^2
  \]
  for perpendicular propagation in simple cases.
- **Symbols and units:** $p$ thermal pressure [Pa]; $c_s,c_{\rm ms},v_A$ [m s$^{-1}$].
- **Dimensional analysis:** Pa/(kg m$^{-3}$) = m$^2$ s$^{-2}$.
- **Assumptions:** ideal gas or barotropic EOS, small perturbations.
- **Derivation sketch:** pressure response gives sound speed; magnetic pressure adds to fast magnetosonic speed.
- **Interpretation:** distinguishes sonic and magnetic wave modes.
- **Validity:** MHD approximation; kinetic effects modify high-frequency waves.
- **Applications:** shocks, turbulence, solar wind, ISM.
- **Worked example:** coronal $T=10^6\,\mathrm{K}$ gives $c_s\simeq\sqrt{(5/3)(1.38\times10^{-23})(10^6)/(0.6\times1.67\times10^{-27})}=1.5\times10^5\,\mathrm{m\,s^{-1}}$.
- **Extensions:** full dispersion relation for arbitrary propagation angle.
- **Limitations:** single-fluid MHD fails at ion inertial scales.
- **References:** Boyd & Sanderson (2003).

### EQ-PL-006 — Mach number

- **Class/status:** DEFINITION.
- **Expression:**
  \[
  \mathcal M=\frac{v}{c_s},
  \]
  with analogous Alfvén Mach number $\mathcal M_A=v/v_A$.
- **Symbols and units:** $v$ flow speed [m s$^{-1}$]; $c_s$ or $v_A$ [m s$^{-1}$].
- **Dimensional analysis:** dimensionless.
- **Assumptions:** characteristic wave speed defined.
- **Derivation sketch:** ratio of flow speed to signal speed.
- **Interpretation:** $\mathcal M<1$ subsonic, $\mathcal M>1$ supersonic; shocks when $\mathcal M>1$.
- **Validity:** depends on chosen wave speed.
- **Applications:** stellar winds, jets, shocks, turbulence.
- **Worked example:** solar wind $v=400\,\mathrm{km\,s^{-1}}$, $c_s\simeq50\,\mathrm{km\,s^{-1}}$ gives $\mathcal M=8$, strongly supersonic.
- **Extensions:** fast/slow magnetosonic Mach numbers.
- **Limitations:** multi-component plasmas require mode-specific Mach numbers.
- **References:** Landau & Lifshitz, *Fluid Mechanics* (1987).

### EQ-PL-007 — Magnetic pressure

- **Class/status:** EXACT_LAW in MHD momentum equation.
- **Expression:**
  \[
  P_B=\frac{B^{2}}{2\mu_0},
  \]
  with magnetic energy density $u_B=B^2/(2\mu_0)$.
- **Symbols and units:** $P_B$ [Pa]; $B$ [T]; $\mu_0=4\pi\times10^{-7}\,\mathrm{N\,A^{-2}}$.
- **Dimensional analysis:** $B^2/\mu_0$ gives Pa.
- **Assumptions:** isotropic or perpendicular field pressure contribution.
- **Derivation sketch:** Maxwell stress tensor gives normal stress $B^2/2\mu_0$ for field perpendicular to surface.
- **Interpretation:** magnetic fields can support plasma against gravity or pressure.
- **Validity:** MHD scales much larger than gyroradius.
- **Applications:** molecular clouds, accretion disks, jets, sunspots.
- **Worked example:** $B=1\,\mathrm{G}=10^{-4}\,\mathrm{T}$ gives $P_B=10^{-8}/(2\times1.257\times10^{-6})=3.98\times10^{-3}\,\mathrm{Pa}$, about $4\times10^{-8}\,\mathrm{atm}$.
- **Extensions:** anisotropic Maxwell stress.
- **Limitations:** field geometry changes effective pressure.
- **References:** Boyd & Sanderson (2003); Kulsrud (2005).

### EQ-PL-008 — Magnetic tension force

- **Class/status:** EXACT_LAW in MHD momentum equation.
- **Expression:**
  \[
  \mathbf f_L=-\nabla\left(\frac{B^2}{2\mu_0}\right)
  +\frac{(\mathbf B\cdot\nabla)\mathbf B}{\mu_0},
  \]
  where the second term is the magnetic-tension contribution [N m$^{-3}$].
- **Symbols and units:** $\mathbf f_L$ Lorentz force density [N m$^{-3}$]; $\mathbf B$ [T]; $\nabla$ [m$^{-1}$].
- **Dimensional analysis:** $B^2/(\mu_0 L)$ gives N/m$^3$.
- **Assumptions:** MHD, ideal or resistive plasma.
- **Derivation sketch:** rewrite $\mathbf J\times\mathbf B$ using Ampère's law and vector identities.
- **Interpretation:** field-line curvature produces tension along field lines.
- **Validity:** MHD approximation.
- **Applications:** solar flares, coronal loops, jets, magnetospheres.
- **Worked example:** $B=0.01\,\mathrm{T}$ varying over $L=10^6\,\mathrm{m}$ gives tension scale $B^2/(\mu_0L)=10^{-4}/(1.257\times10^{-6}\times10^6)=8.0\times10^{-5}\,\mathrm{N\,m^{-3}}$.
- **Extensions:** Hall and electron-pressure terms.
- **Limitations:** kinetic effects dominate at small scales.
- **References:** Boyd & Sanderson (2003).

### EQ-PL-009 — Magnetic induction equation

- **Class/status:** EXACT_LAW under MHD assumptions.
- **Expression:**
  \[
  \frac{\partial\mathbf B}{\partial t}
  =\nabla\times(\mathbf v\times\mathbf B)
  +\eta\nabla^2\mathbf B,
  \qquad
  \eta=\frac{1}{\mu_0\sigma}.
  \]
- **Symbols and units:** $\eta$ magnetic diffusivity [m$^2$ s$^{-1}$]; $\sigma$ electrical conductivity [S m$^{-1}$]; $\mathbf v$ [m s$^{-1}$].
- **Dimensional analysis:** induction and diffusion terms both T/s.
- **Assumptions:** single-fluid MHD, Ohm's law with resistivity.
- **Derivation sketch:** combine Faraday's law with generalized Ohm's law.
- **Interpretation:** plasma flow advects magnetic field; resistivity diffuses it.
- **Validity:** MHD scales; Hall and ambipolar terms may matter.
- **Applications:** dynamos, reconnection, star formation, accretion disks.
- **Worked example:** solar convection $v=10^3\,\mathrm{m\,s^{-1}}$, $L=10^8\,\mathrm{m}$, $\eta\sim1\,\mathrm{m^2\,s^{-1}}$ gives $R_m=vL/\eta=10^{11}$, nearly ideal.
- **Extensions:** Hall MHD, ambipolar diffusion, turbulent diffusivity.
- **Limitations:** microscopic resistivity can be enhanced by turbulence.
- **References:** Moffatt, *Magnetic Field Generation in Electrically Conducting Fluids* (1978).

### EQ-PL-010 — Magnetic Reynolds number

- **Class/status:** DEFINITION.
- **Expression:**
  \[
  R_m=\frac{vL}{\eta}
  =\mu_0\sigma vL,
  \]
  comparing advection to magnetic diffusion.
- **Symbols and units:** $R_m$ dimensionless; $v,L$ [m s$^{-1}$, m]; $\eta$ [m$^2$ s$^{-1}$].
- **Dimensional analysis:** dimensionless.
- **Assumptions:** characteristic flow speed and scale.
- **Derivation sketch:** ratio of induction to diffusion terms in induction equation.
- **Interpretation:** large $R_m$ means flux freezing; small $R_m$ means diffusion dominates.
- **Validity:** depends strongly on chosen $L$ and effective diffusivity.
- **Applications:** stellar dynamos, accretion disks, reconnection.
- **Worked example:** interstellar medium $v=10^4\,\mathrm{m\,s^{-1}}$, $L=10^{16}\,\mathrm{m}$, $\eta=10^9\,\mathrm{m^2\,s^{-1}}$ gives $R_m=10^{11}$.
- **Extensions:** turbulent magnetic Reynolds numbers.
- **Limitations:** effective diffusivity is often uncertain.
- **References:** Moffatt (1978); Kulsrud (2005).

### EQ-PL-011 — Plasma beta

- **Class/status:** DEFINITION.
- **Expression:**
  \[
  \beta=\frac{p_{\rm th}}{P_B}=\frac{2\mu_0p_{\rm th}}{B^2}.
  \]
- **Symbols and units:** $p_{\rm th}$ thermal pressure [Pa]; $P_B$ magnetic pressure [Pa].
- **Dimensional analysis:** dimensionless.
- **Assumptions:** single-fluid MHD.
- **Derivation sketch:** ratio of thermal to magnetic pressure.
- **Interpretation:** $\beta\ll1$ magnetically dominated; $\beta\gg1$ gas-pressure dominated.
- **Validity:** MHD description adequate.
- **Applications:** accretion disks, coronae, ISM phases, fusion plasmas.
- **Worked example:** solar corona $p=nk_BT=10^{14}(1.38\times10^{-23})(10^6)=1.38\,\mathrm{Pa}$ and $B=10^{-3}\,\mathrm{T}$ gives $P_B=3.98\times10^{-4}\,\mathrm{Pa}$, so $\beta\simeq3.5\times10^3$, gas-pressure dominated.
- **Extensions:** anisotropic pressure and multi-fluid beta.
- **Limitations:** pressure components can be anisotropic in collisionless plasma.
- **References:** Boyd & Sanderson (2003).

### EQ-PL-012 — Poynting flux

- **Class/status:** EXACT_LAW from electromagnetism.
- **Expression:**
  \[
  \mathbf S=\frac{1}{\mu_0}\mathbf E\times\mathbf B,
  \qquad S=|\mathbf S|\ [\mathrm{W\,m^{-2}}].
  \]
- **Symbols and units:** $\mathbf E$ electric field [V m$^{-1}$]; $\mathbf B$ [T].
- **Dimensional analysis:** $EB/\mu_0$ gives W/m$^2$.
- **Assumptions:** classical electromagnetic fields.
- **Derivation sketch:** energy conservation in Maxwell equations.
- **Interpretation:** directional energy transport by EM fields.
- **Validity:** classical fields; quantum electrodynamics modifies extreme regimes.
- **Applications:** Poynting-flux jets, pulsar winds, solar wind.
- **Worked example:** solar wind $B=5\,\mathrm{nT}$, $v=400\,\mathrm{km\,s^{-1}}$ gives motional electric field $E\simeq vB=2\times10^{-3}\,\mathrm{V\,m^{-1}}$ and $S\simeq EB/\mu_0=8\,\mathrm{W\,m^{-2}}$.
- **Extensions:** relativistic and covariant formulations.
- **Limitations:** in MHD much of the flux is carried by plasma kinetic energy.
- **References:** Jackson, *Classical Electrodynamics* (1999).

### EQ-PL-013 — Generalized Ohm's law

- **Class/status:** MODEL under MHD assumptions.
- **Expression:**
  \[
  \mathbf j=\sigma\left(\mathbf E+\mathbf v\times\mathbf B\right),
  \]
  or in ideal MHD $\mathbf E+\mathbf v\times\mathbf B=0$.
- **Symbols and units:** $\mathbf j$ current density [A m$^{-2}$]; $\sigma$ conductivity [S m$^{-1}$]; $\mathbf E$ [V m$^{-1}$].
- **Dimensional analysis:** $\sigma E$ gives A/m$^2$.
- **Assumptions:** single-fluid plasma, collisions maintain isotropic conductivity.
- **Derivation sketch:** electrons respond to electric field in plasma rest frame; transform to lab frame.
- **Interpretation:** links electric field, plasma motion, and current.
- **Validity:** collisional MHD; Hall and electron inertia matter at small scales.
- **Applications:** dynamo theory, reconnection, solar wind.
- **Worked example:** ideal MHD with $v=100\,\mathrm{km\,s^{-1}}$, $B=10^{-4}\,\mathrm{T}$ gives motional field $E=vB=10\,\mathrm{V\,m^{-1}}$ since $10^5\times10^{-4}=10$.
- **Extensions:** Hall MHD, two-fluid and kinetic models.
- **Limitations:** anomalous resistivity and non-MHD effects important in reconnection.
- **References:** Boyd & Sanderson (2003).

### EQ-PL-014 — Flux-freezing condition

- **Class/status:** APPROXIMATION in ideal MHD.
- **Expression:**
  \[
  \frac{d}{dt}\int_S\mathbf B\cdot d\mathbf A=0,
  \qquad\text{equivalently}\qquad
  \mathbf E+\mathbf v\times\mathbf B=0 .
  \]
- **Symbols and units:** magnetic flux [Wb = T m$^2$].
- **Dimensional analysis:** flux through moving surface conserved.
- **Assumptions:** infinite conductivity, ideal MHD.
- **Derivation sketch:** combine Faraday's law with $\mathbf E=-\mathbf v\times\mathbf B$ and use Lie derivative.
- **Interpretation:** magnetic field lines move with plasma.
- **Validity:** large magnetic Reynolds number and MHD scales.
- **Applications:** solar dynamo, star formation, accretion disks.
- **Worked example:** a flux tube with $B=1\,\mathrm{G}$ through area $10^{20}\,\mathrm{m^2}$ has flux $10^{16}\,\mathrm{Wb}$; if area halves, $B$ doubles in ideal MHD.
- **Extensions:** resistive diffusion breaks freezing.
- **Limitations:** fails in reconnection regions and low-$R_m$ plasmas.
- **References:** Alfvén (1942); Moffatt (1978).

### EQ-PL-015 — Sweet–Parker reconnection rate

- **Class/status:** MODEL for resistive MHD reconnection.
- **Expression:**
  \[
  \frac{v_{\rm in}}{v_A}\sim S^{-1/2},
  \qquad
  S=\frac{v_A L}{\eta},
  \]
  where $S$ is Lundquist number.
- **Symbols and units:** $v_{\rm in}$ inflow speed [m s$^{-1}$]; $v_A$ [m s$^{-1}$]; $L$ current-sheet length [m]; $\eta$ [m$^2$ s$^{-1}$].
- **Dimensional analysis:** dimensionless rate.
- **Assumptions:** steady Sweet–Parker current sheet, resistive MHD.
- **Derivation sketch:** mass conservation in diffusion region plus pressure balance gives square-root scaling.
- **Interpretation:** reconnection is slow in large systems unless anomalous resistivity or turbulence acts.
- **Validity:** laminar resistive MHD current sheets.
- **Applications:** solar flares, magnetospheric substorms, laboratory plasmas.
- **Worked example:** solar corona $v_A=10^6\,\mathrm{m\,s^{-1}}$, $L=10^7\,\mathrm{m}$, $\eta=1\,\mathrm{m^2\,s^{-1}}$ gives $S=10^{13}$ and $v_{\rm in}/v_A\sim3\times10^{-7}$.
- **Extensions:** Petschek mechanism, plasmoid instability, turbulent reconnection.
- **Limitations:** observed fast reconnection requires additional physics.
- **References:** Sweet (1958); Parker (1957); Zweibel & Yamada (2009).

### EQ-PL-016 — MHD mass jump condition

- **Class/status:** EXACT_LAW at a discontinuity.
- **Expression:**
  \[
  \rho_1v_{n1}=\rho_2v_{n2},
  \]
  where $v_n$ is velocity normal to the shock front.
- **Symbols and units:** $\rho$ [kg m$^{-3}$]; $v_n$ [m s$^{-1}$].
- **Dimensional analysis:** mass flux per area conserved.
- **Assumptions:** steady one-dimensional shock, no mass creation.
- **Derivation sketch:** integrate mass conservation across infinitesimal control volume.
- **Interpretation:** compression increases density and decreases normal velocity.
- **Validity:** MHD shock/discontinuity.
- **Applications:** supernova remnants, stellar winds, accretion shocks.
- **Worked example:** pre-shock $\rho_1=10^{-21}\,\mathrm{kg\,m^{-3}}$, $v_{n1}=10^6\,\mathrm{m\,s^{-1}}$; if compression ratio $r=4$, then $v_{n2}=2.5\times10^5\,\mathrm{m\,s^{-1}}$.
- **Extensions:** oblique and radiative shocks.
- **Limitations:** real shocks may be collisionless and non-MHD.
- **References:** Landau & Lifshitz, *Fluid Mechanics* (1987); Priest, *Solar Magnetohydrodynamics* (1984).

### EQ-PL-017 — MHD momentum jump condition

- **Class/status:** EXACT_LAW at a discontinuity.
- **Expression:**
  \[
  \rho_1v_{n1}^{2}+p_1+\frac{B_{t1}^{2}}{2\mu_0}
  =\rho_2v_{n2}^{2}+p_2+\frac{B_{t2}^{2}}{2\mu_0},
  \]
  for field normal component continuous and tangential field contributing magnetic pressure.
- **Symbols and units:** pressures [Pa]; normal/tangential components [T].
- **Dimensional analysis:** Pa.
- **Assumptions:** steady shock, ideal MHD normal-field continuity.
- **Derivation sketch:** integrate momentum equation including Maxwell stress.
- **Interpretation:** ram pressure, thermal pressure, and magnetic pressure balance across shock.
- **Validity:** MHD discontinuity.
- **Applications:** bow shocks, supernova remnants, jets.
- **Worked example:** if ram pressure $\rho_1v_1^2=10^{-9}\,\mathrm{Pa}$ and magnetic pressure is negligible, post-shock thermal pressure must balance the same ram pressure plus downstream ram pressure.
- **Extensions:** oblique shocks, anisotropic pressure.
- **Limitations:** kinetic shocks require more complex jump conditions.
- **References:** Priest (1984); Kulsrud (2005).

### EQ-PL-018 — MHD energy jump condition

- **Class/status:** EXACT_LAW at a discontinuity.
- **Expression:**
  \[
  \left[\rho v_n\left(\frac{v^2}{2}+\frac{\gamma p}{(\gamma-1)\rho}\right)
  +\frac{B^2}{\mu_0}v_n-\frac{(\mathbf B\cdot\mathbf v)B_n}{\mu_0}\right]_1^2=0,
  \]
  the standard ideal-MHD energy flux conservation.
- **Symbols and units:** energy flux per unit area [W m$^{-2}$].
- **Dimensional analysis:** W/m$^2$.
- **Assumptions:** steady shock, ideal MHD, no radiative losses in the jump.
- **Derivation sketch:** integrate energy conservation including magnetic enthalpy and Poynting flux.
- **Interpretation:** kinetic, thermal, and electromagnetic energy fluxes are conserved.
- **Validity:** ideal MHD discontinuity.
- **Applications:** shock heating, cosmic-ray acceleration, cluster mergers.
- **Worked example:** for strong shock $\mathcal M\gg1$, downstream temperature scales as $kT_2\sim(3/16)\mu m_pv_1^2$ for $\gamma=5/3$.
- **Extensions:** radiative and cosmic-ray-modified shocks.
- **Limitations:** particle acceleration and radiation alter effective jump conditions.
- **References:** Landau & Lifshitz (1987); Blandford & Eichler (1987).

## 5. General relativity and black holes

### EQ-GR-001 — Einstein field equations

- **Class/status:** EXACT_LAW of classical general relativity.
- **Expression:**
  \[
  G_{\mu\nu}+\Lambda g_{\mu\nu}=\frac{8\pi G}{c^{4}}T_{\mu\nu},
  \]
  with $G_{\mu\nu}=R_{\mu\nu}-\frac12Rg_{\mu\nu}$.
- **Symbols and units:** $G_{\mu\nu}$ Einstein tensor [m$^{-2}$]; $g_{\mu\nu}$ metric [dimensionless]; $\Lambda$ cosmological constant [m$^{-2}$]; $T_{\mu\nu}$ stress–energy tensor [J m$^{-3}$ = Pa].
- **Dimensional analysis:** curvature terms and $GT/c^4$ both have units m$^{-2}$.
- **Assumptions:** classical spacetime, Lorentzian metric, energy-momentum conservation.
- **Derivation sketch:** Einstein's field equations relate spacetime curvature to stress–energy; Bianchi identities imply conservation.
- **Interpretation:** matter tells spacetime how to curve; curvature tells matter how to move.
- **Validity:** classical GR; quantum gravity and strong-coupling regimes require beyond-Einstein physics.
- **Applications:** cosmology, black holes, gravitational waves, solar-system tests.
- **Worked example:** for vacuum $T_{\mu\nu}=0$, $\Lambda=0$, spherical symmetry gives the Schwarzschild metric.
- **Extensions:** scalar-tensor, $f(R)$, and quantum-gravity corrections are speculative/model dependent.
- **Limitations:** singularities and quantum effects lie outside classical theory.
- **References:** Einstein (1915); Misner, Thorne & Wheeler, *Gravitation* (1973); Carroll (2019).

### EQ-GR-002 — Schwarzschild metric

- **Class/status:** EXACT_LAW: unique spherically symmetric vacuum solution.
- **Expression:**
  \[
  ds^{2}=-\left(1-\frac{2GM}{rc^{2}}\right)c^{2}dt^{2}
  +\left(1-\frac{2GM}{rc^{2}}\right)^{-1}dr^{2}
  +r^{2}(d\theta^{2}+\sin^{2}\theta\,d\phi^{2}).
  \]
- **Symbols and units:** $ds^2$ interval [m$^2$]; $t$ coordinate time [s]; $r$ areal radius [m]; $\theta,\phi$ angles.
- **Dimensional analysis:** each term has units of length squared.
- **Assumptions:** static, spherically symmetric, vacuum exterior.
- **Derivation sketch:** solve Einstein equations with spherical symmetry and asymptotic flatness.
- **Interpretation:** spacetime curvature outside any spherical mass; coordinate singularity at $r=2GM/c^2$ is an event horizon for black holes.
- **Validity:** outside horizon; interior requires Kruskal coordinates and leads to singularity.
- **Applications:** black holes, planetary precession, gravitational redshift.
- **Worked example:** for $M=M_\odot$, $r_s=2GM/c^2=2.95\,\mathrm{km}$.
- **Extensions:** Reissner–Nordström and Kerr metrics add charge and spin.
- **Limitations:** no rotation, charge, or surrounding matter.
- **References:** Schwarzschild (1916); Misner et al. (1973).

### EQ-GR-003 — Schwarzschild radius

- **Class/status:** EXACT_LAW/definition.
- **Expression:**
  \[
  r_s=\frac{2GM}{c^{2}} .
  \]
- **Symbols and units:** $r_s$ [m]; $M$ [kg].
- **Dimensional analysis:** $(GM/c^2)$ is a length.
- **Assumptions:** Schwarzschild geometry.
- **Derivation sketch:** set $g_{tt}=0$ in Schwarzschild metric.
- **Interpretation:** radius of event horizon for a nonrotating black hole; also characteristic compactness scale.
- **Validity:** classical GR.
- **Applications:** black-hole masses, compactness, horizon-scale imaging.
- **Worked example:** $M=10\,M_\odot$ gives $r_s=2(6.674\times10^{-11})(10\times1.989\times10^{30})/(8.988\times10^{16})=2.95\times10^4\,\mathrm{m}=29.5\,\mathrm{km}$.
- **Extensions:** Kerr horizon depends on spin.
- **Limitations:** quantum effects negligible for astrophysical masses.
- **References:** Schwarzschild (1916); Shapiro & Teukolsky (1983).

### EQ-GR-004 — Geodesic equation

- **Class/status:** EXACT_LAW in GR.
- **Expression:**
  \[
  \frac{d^{2}x^{\mu}}{d\lambda^{2}}
  +\Gamma^{\mu}_{\ \nu\rho}\frac{dx^{\nu}}{d\lambda}
  \frac{dx^{\rho}}{d\lambda}=0,
  \qquad
  \Gamma^{\mu}_{\ \nu\rho}=\frac12g^{\mu\sigma}
  \left(\partial_\nu g_{\rho\sigma}+\partial_\rho g_{\nu\sigma}
  -\partial_\sigma g_{\nu\rho}\right).
  \]
- **Symbols and units:** $\lambda$ affine parameter; $\Gamma$ [m$^{-1}$]; $x^\mu$ coordinates.
- **Dimensional analysis:** second derivative plus connection terms yields consistent units.
- **Assumptions:** metric-compatible torsion-free connection.
- **Derivation sketch:** extremize proper time/action for a test particle.
- **Interpretation:** generalization of Newtonian orbit equation to curved spacetime.
- **Validity:** classical GR, test particles and photons.
- **Applications:** orbits, light bending, accretion flows, gravitational waves.
- **Worked example:** in Schwarzschild geometry, circular orbits obey $r>6GM/c^2$ for stability, illustrating geodesic structure.
- **Extensions:** spin-coupled Mathisson–Papapetrou equations.
- **Limitations:** extended bodies require multipole corrections.
- **References:** Misner et al. (1973); Carroll (2019).

### EQ-GR-005 — Schwarzschild effective potential

- **Class/status:** EXACT_LAW within Schwarzschild geodesics.
- **Expression:**
  \[
  \left(\frac{dr}{d\tau}\right)^2
  =c^{2}\left[E^{2}-\left(1-\frac{r_s}{r}\right)
  \left(1+\frac{h^{2}}{r^{2}c^{2}}\right)\right],
  \qquad
  V_{\rm eff}(r)=\left(1-\frac{r_s}{r}\right)
  \left(1+\frac{h^2}{r^2c^2}\right),
  \]
  where $r_s=2GM/c^2$; $E$ is energy per unit rest mass and $h$ is Newtonian specific angular momentum [m$^2$ s$^{-1}$].
- **Symbols and units:** $E$ dimensionless; $L$ [m$^2$ s$^{-1}$ or dimensionless in geometric units]; $\tau$ proper time [s].
- **Dimensional analysis:** $dr/d\tau$ units m/s; potential dimensionless in this normalization.
- **Assumptions:** equatorial Schwarzschild geodesic, timelike particle.
- **Derivation sketch:** use conserved energy and angular momentum to reduce geodesic equation to radial motion.
- **Interpretation:** turning points and circular orbits correspond to roots and extrema of the effective potential.
- **Validity:** Schwarzschild exterior.
- **Applications:** black-hole accretion, orbital precession, stability.
- **Worked example:** for $L=0$, radial infall has $dr/d\tau=-\sqrt{E^2-(1-2GM/rc^2)}$.
- **Extensions:** Kerr effective potential includes spin and Carter constant.
- **Limitations:** normalization conventions vary; use geometric units for compact expressions.
- **References:** Shapiro & Teukolsky (1983); Misner et al. (1973).

### EQ-GR-006 — Circular orbit condition

- **Class/status:** EXACT_LAW within Schwarzschild geometry.
- **Expression:**
  \[
  \frac{dV_{\rm eff}}{dr}=0,
  \qquad
  r_{\rm circ}=\frac{L^2}{2GM}\left[1\pm\sqrt{1-\frac{12G^2M^2}{c^2L^2}}\right]
  \]
  in a common parametrization; stability requires $d^2V_{\rm eff}/dr^2>0$.
- **Symbols and units:** $r_{\rm circ}$ [m]; $L$ angular momentum per unit mass.
- **Dimensional analysis:** m.
- **Assumptions:** equatorial Schwarzschild circular geodesic.
- **Derivation sketch:** extremize effective potential with respect to radius.
- **Interpretation:** stable circular orbits exist only outside ISCO.
- **Validity:** Schwarzschild geometry.
- **Applications:** accretion disks, orbit fitting, strong-field tests.
- **Worked example:** for $L$ corresponding to $r=10GM/c^2$, the orbit is stable because $r>6GM/c^2$.
- **Extensions:** Kerr circular orbits depend on prograde/retrograde spin.
- **Limitations:** real disks are not exactly geodesic due to pressure and magnetic stresses.
- **References:** Shapiro & Teukolsky (1983).

### EQ-GR-007 — Innermost stable circular orbit

- **Class/status:** EXACT_LAW in Schwarzschild geometry.
- **Expression:**
  \[
  r_{\rm ISCO}=\frac{6GM}{c^{2}} .
  \]
- **Symbols and units:** $r_{\rm ISCO}$ [m].
- **Dimensional analysis:** length.
- **Assumptions:** nonrotating black hole, test particle.
- **Derivation sketch:** set marginal stability condition $d^2V_{\rm eff}/dr^2=0$ together with circular-orbit condition.
- **Interpretation:** inner edge of geometrically thin accretion disks around Schwarzschild black holes.
- **Validity:** Schwarzschild, cold test-particle disk.
- **Applications:** X-ray binaries, AGN disks, iron-line modeling.
- **Worked example:** for $M=10\,M_\odot$, $r_{\rm ISCO}=6(2.95\,\mathrm{km})=17.7\,\mathrm{km}$.
- **Extensions:** Kerr ISCO ranges from $GM/c^2$ to $9GM/c^2$ depending on spin and orbital sense.
- **Limitations:** magnetic fields, radiation pressure, and thick disks modify inner edge.
- **References:** Bardeen, Press & Teukolsky (1972); Shapiro & Teukolsky (1983).

### EQ-GR-008 — Photon sphere

- **Class/status:** EXACT_LAW in Schwarzschild geometry.
- **Expression:**
  \[
  r_{\rm ph}=\frac{3GM}{c^{2}} .
  \]
- **Symbols and units:** $r_{\rm ph}$ [m].
- **Dimensional analysis:** length.
- **Assumptions:** null geodesic, spherical symmetry.
- **Derivation sketch:** unstable circular photon orbit from effective potential for massless particles.
- **Interpretation:** photons can orbit temporarily; inside this radius all null geodesics plunge.
- **Validity:** Schwarzschild exterior.
- **Applications:** black-hole shadows, lensing, strong-field tests.
- **Worked example:** solar-mass photon sphere radius is $4.43\,\mathrm{km}$.
- **Extensions:** Kerr photon region is oblate and spin-dependent.
- **Limitations:** unstable orbits are not directly observable except through shadow/lensing signatures.
- **References:** Darwin (1959); Grenzebach et al. reviews.

### EQ-GR-009 — Gravitational redshift

- **Class/status:** EXACT_LAW in static spacetimes.
- **Expression:**
  \[
  \frac{\nu_{\rm obs}}{\nu_{\rm emit}}
  =\sqrt{\frac{g_{00}(r_{\rm emit})}{g_{00}(r_{\rm obs})}}
  =\sqrt{\frac{1-2GM/(r_{\rm emit}c^2)}{1-2GM/(r_{\rm obs}c^2)}} .
  \]
- **Symbols and units:** frequencies [Hz]; $g_{00}$ metric component.
- **Dimensional analysis:** dimensionless ratio.
- **Assumptions:** static emitter and observer, no relative motion.
- **Derivation sketch:** photon frequency measured by static observers scales as $\nu\propto(-g_{00})^{-1/2}$ along null geodesic.
- **Interpretation:** photons climbing out of a gravitational well lose frequency.
- **Validity:** static metrics; motion adds Doppler terms.
- **Applications:** white-dwarf/red-giant spectroscopy, GPS, black-hole spectra.
- **Worked example:** emission at $r=10GM/c^2$ observed at infinity has $\nu_\infty/\nu_{\rm emit}=\sqrt{1-0.2}=0.894$, a 10.6% redshift.
- **Extensions:** Kerr and cosmological redshifts.
- **Limitations:** peculiar velocities and lensing can mimic or add shifts.
- **References:** Einstein (1911, 1915); Will (2018).

### EQ-GR-010 — Gravitational time dilation

- **Class/status:** EXACT_LAW in Schwarzschild geometry.
- **Expression:**
  \[
  d\tau=dt\sqrt{1-\frac{2GM}{rc^{2}}},
  \]
  so a distant observer measures coordinate time intervals longer than proper time by $(1-2GM/rc^2)^{-1/2}$.
- **Symbols and units:** $\tau$ proper time [s]; $t$ coordinate time [s].
- **Dimensional analysis:** dimensionless factor.
- **Assumptions:** static observer at fixed $r$.
- **Derivation sketch:** proper time is the invariant interval along a static worldline.
- **Interpretation:** clocks nearer a mass run slower relative to distant clocks.
- **Validity:** Schwarzschild exterior; generalizes to Kerr with frame dragging.
- **Applications:** GPS satellites, pulsar timing, black-hole accretion variability.
- **Worked example:** at $r=2r_s=4GM/c^2$, $d\tau/dt=\sqrt{1-0.5}=0.707$, so clocks run 29% slow.
- **Extensions:** gravitational redshift and Doppler combined.
- **Limitations:** requires known potential model.
- **References:** Misner et al. (1973); Will (2018).

### EQ-GR-011 — Kerr metric

- **Class/status:** EXACT_LAW: stationary axisymmetric vacuum solution.
- **Expression:**
  \[
  ds^{2}=-\left(1-\frac{2GMr}{\Sigma c^{2}}\right)c^{2}dt^{2}
  -\frac{4GMar\sin^{2}\theta}{\Sigma c}\,dt\,d\phi
  +\frac{\Sigma}{\Delta}dr^{2}
  +\Sigma d\theta^{2}
  +\left(r^{2}+a^{2}+\frac{2GMa^{2}r\sin^{2}\theta}{\Sigma c^{2}}\right)
  \sin^{2}\theta\,d\phi^{2},
  \]
  where $\Sigma=r^2+a^2\cos^2\theta$, $\Delta=r^2-2GMr/c^2+a^2$, and $a=J/(Mc)$.
- **Symbols and units:** $a$ specific angular momentum length scale [m]; $J$ angular momentum [kg m$^2$ s$^{-1}$].
- **Dimensional analysis:** each term length squared.
- **Assumptions:** vacuum, stationary, axisymmetric, asymptotically flat.
- **Derivation sketch:** solve Einstein equations for rotating mass; Boyer–Lindquist coordinates.
- **Interpretation:** describes rotating black holes; frame dragging makes spacetime rotate.
- **Validity:** outside outer horizon; singularities and inner horizons require extensions.
- **Applications:** astrophysical black holes, jets, accretion disks, GW sources.
- **Worked example:** dimensionless spin $a_*=cJ/(GM^2)=0.5$ corresponds to $a=0.5GM/c^2$.
- **Extensions:** Kerr–Newman adds charge; numerical metrics for neutron stars.
- **Limitations:** vacuum solution ignores accretion and external fields.
- **References:** Kerr (1963); Misner et al. (1973); Bardeen et al. (1972).

### EQ-GR-012 — Dimensionless black-hole spin

- **Class/status:** DEFINITION.
- **Expression:**
  \[
  a_*\equiv\frac{cJ}{GM^{2}},
  \qquad 0\le a_*\le1
  \]
  for a Kerr black hole; $a_*=1$ is extremal.
- **Symbols and units:** $J$ angular momentum [kg m$^2$ s$^{-1}$]; $a_*$ dimensionless.
- **Dimensional analysis:** $cJ/(GM^2)$ dimensionless.
- **Assumptions:** Kerr black hole.
- **Derivation sketch:** normalize angular momentum by mass squared in geometric units.
- **Interpretation:** measures rotation; high spin increases efficiency and alters ISCO.
- **Validity:** classical Kerr bound.
- **Applications:** spin measurements from X-ray reflection, jet power, GW events.
- **Worked example:** a $10\,M_\odot$ black hole with $a_*=0.9$ has $J=0.9GM^2/c=0.9(6.674\times10^{-11})(1.989\times10^{31})^2/(3\times10^8)=7.9\times10^{42}\,\mathrm{kg\,m^2\,s^{-1}}$.
- **Extensions:** spin can exceed 1 only for naked singularities, which are not considered physical black holes.
- **Limitations:** measurement requires model-dependent inference.
- **References:** Bardeen et al. (1972); McClintock et al. reviews.

### EQ-GR-013 — Ergosphere radius

- **Class/status:** EXACT_LAW in Kerr geometry.
- **Expression:**
  \[
  r_{\rm ergo}(\theta)=\frac{GM}{c^{2}}
  \left[1+\sqrt{1-a_*^{2}\cos^{2}\theta}\right],
  \]
  touching the horizon at the poles and extending farther at the equator.
- **Symbols and units:** $r_{\rm ergo}$ [m]; $\theta$ polar angle.
- **Dimensional analysis:** length.
- **Assumptions:** Kerr black hole.
- **Derivation sketch:** boundary where $g_{tt}=0$.
- **Interpretation:** region where no static observer can exist; enables Penrose process.
- **Validity:** Kerr exterior.
- **Applications:** energy extraction, jet launching, black-hole spin.
- **Worked example:** for $a_*=0.9$ at equator $r_{\rm ergo}=2GM/c^2$; at pole $r_{\rm ergo}=GM/c^2(1+\sqrt{0.19})=1.44GM/c^2$.
- **Extensions:** numerical ergospheres for deformed compact objects.
- **Limitations:** plasma and magnetic fields complicate energy extraction.
- **References:** Bardeen et al. (1972); Penrose (1969).

### EQ-GR-014 — Weak-field light deflection

- **Class/status:** APPROXIMATION to first post-Newtonian order.
- **Expression:**
  \[
  \alpha=\frac{4GM}{c^{2}b},
  \]
  where $b$ is impact parameter.
- **Symbols and units:** $\alpha$ deflection angle [rad]; $b$ [m].
- **Dimensional analysis:** dimensionless.
- **Assumptions:** weak field, small angles, isolated mass.
- **Derivation sketch:** integrate null geodesic or use post-Newtonian light bending.
- **Interpretation:** light bends twice the Newtonian value, a key GR test.
- **Validity:** $GM/(c^2b)\ll1$.
- **Applications:** gravitational lensing, solar eclipse tests, galaxy clusters.
- **Worked example:** Sun at limb $b=R_\odot$ gives $\alpha=4(6.674\times10^{-11})(1.989\times10^{30})/(9\times10^{16}(6.957\times10^8))=1.75\times10^{-6}\,\mathrm{rad}=0.36''$.
- **Extensions:** strong lensing near black holes.
- **Limitations:** breaks down near photon sphere.
- **References:** Einstein (1916); Will (2018).

### EQ-GR-015 — Einstein radius

- **Class/status:** EXACT_LAW for point-mass lens geometry.
- **Expression:**
  \[
  \theta_E=\sqrt{\frac{4GM}{c^{2}}\frac{D_{LS}}{D_LD_S}},
  \]
  where $D_L,D_S,D_{LS}$ are angular-diameter distances.
- **Symbols and units:** $\theta_E$ angle [rad]; distances [m].
- **Dimensional analysis:** $(GM/c^2)(1/D)$ dimensionless.
- **Assumptions:** thin lens, small angles, point mass.
- **Derivation sketch:** set source, lens, and image geometry so deflection angle matches angular separation.
- **Interpretation:** characteristic angular scale of strong lensing.
- **Validity:** point-mass lens; extended lenses need numerical modeling.
- **Applications:** microlensing, galaxy clusters, dark matter mapping.
- **Worked example:** for a $10^{12}\,M_\odot$ lens at $D_L=1\,\mathrm{Gpc}$, $D_S=2\,\mathrm{Gpc}$, $\theta_E\sim$ milliarcseconds to arcseconds depending on geometry.
- **Extensions:** elliptical and NFW lenses.
- **Limitations:** source size and lens complexity alter images.
- **References:** Schneider, Ehlers & Falco, *Gravitational Lenses* (1992).

### EQ-GR-016 — Shapiro time delay

- **Class/status:** APPROXIMATION in weak field.
- **Expression:**
  \[
  \Delta t=\frac{2GM}{c^{3}}\ln\left(\frac{4r_1r_2}{b^{2}}\right),
  \]
  for a signal passing a mass with impact parameter $b$ between distances $r_1,r_2$.
- **Symbols and units:** $\Delta t$ [s]; $r_1,r_2,b$ [m].
- **Dimensional analysis:** $GM/c^3$ is time; log dimensionless.
- **Assumptions:** weak field, straight-line approximation.
- **Derivation sketch:** integrate $dt/d\ell$ along nearly straight path in Schwarzschild metric.
- **Interpretation:** gravity slows coordinate propagation of light/radio signals.
- **Validity:** solar-system tests and pulsar timing.
- **Applications:** Cassini ranging, pulsar timing, spacecraft navigation.
- **Worked example:** Sun at superior conjunction gives excess delay up to $\sim10^{-4}\,\mathrm{s}$ for Earth–planet paths.
- **Extensions:** strong-field time delays near compact objects.
- **Limitations:** requires precise geometry and plasma corrections.
- **References:** Shapiro (1964); Will (2018).

### EQ-GR-017 — Hawking temperature

- **Class/status:** THEORETICALLY DERIVED semi-classical result.
- **Expression:**
  \[
  T_H=\frac{\hbar c^{3}}{8\pi GMk_B}
  \simeq6.17\times10^{-8}\left(\frac{M}{M_\odot}\right)^{-1}\mathrm{K}.
  \]
- **Symbols and units:** $T_H$ [K]; $\hbar$ [J s]; $k_B$ [J K$^{-1}$].
- **Dimensional analysis:** K.
- **Assumptions:** semi-classical gravity, stationary black hole, neglect backreaction.
- **Derivation sketch:** quantum fields near horizon have thermal spectrum with surface gravity $\kappa=c^4/(4GM)$.
- **Interpretation:** black holes radiate thermally; smaller black holes are hotter.
- **Validity:** semi-classical approximation; full quantum gravity may modify it.
- **Applications:** black-hole thermodynamics, primordial black holes, quantum gravity tests.
- **Worked example:** solar-mass black hole $T_H\simeq6\times10^{-8}\,\mathrm{K}$, far below CMB.
- **Extensions:** charged and rotating black holes have modified temperatures.
- **Limitations:** observationally inaccessible for astrophysical black holes.
- **References:** Hawking (1975); Wald, *Quantum Field Theory in Curved Spacetime* (1994).

### EQ-GR-018 — Bekenstein–Hawking entropy

- **Class/status:** THEORETICALLY DERIVED.
- **Expression:**
  \[
  S_{\rm BH}=\frac{k_Bc^{3}A}{4G\hbar}
  =\frac{k_BA}{4\ell_P^{2}},
  \qquad
  A=16\pi\left(\frac{GM}{c^{2}}\right)^{2}
  \]
  for Schwarzschild black hole.
- **Symbols and units:** $S$ [J K$^{-1}$]; $A$ horizon area [m$^2$]; $\ell_P=\sqrt{\hbar G/c^3}$ [m].
- **Dimensional analysis:** area divided by Planck area times $k_B$.
- **Assumptions:** black-hole horizon, semi-classical thermodynamics.
- **Derivation sketch:** combine Hawking temperature with first law $dM=T_HdS$.
- **Interpretation:** entropy scales with area, suggesting holographic degrees of freedom.
- **Validity:** classical black holes in semi-classical theory.
- **Applications:** quantum gravity, information paradox, black-hole thermodynamics.
- **Worked example:** $M=M_\odot$ gives $A=4\pi r_s^2=1.09\times10^8\,\mathrm{m^2}$ and $S/k_B=A/(4\ell_P^2)\simeq1.05\times10^{77}$.
- **Extensions:** Kerr entropy includes spin-dependent area.
- **Limitations:** microscopic origin remains unresolved.
- **References:** Bekenstein (1973); Hawking (1975).

### EQ-GR-019 — Black-hole first law

- **Class/status:** THEORETICALLY DERIVED in classical GR.
- **Expression:**
  \[
  dM=\frac{\kappa}{8\pi G}dA+\Omega_HdJ+\Phi_HdQ ,
  \]
  where $\kappa$ is surface gravity, $\Omega_H$ horizon angular velocity, and $\Phi_H$ electric potential.
- **Symbols and units:** $M$ mass-energy [J or kg]; $A$ area [m$^2$]; $J$ [kg m$^2$ s$^{-1}$]; $Q$ charge [C].
- **Dimensional analysis:** terms are energies when using consistent units.
- **Assumptions:** stationary black hole, classical perturbations.
- **Derivation sketch:** first law of black-hole mechanics from horizon geometry.
- **Interpretation:** mass changes via area, rotation, and charge.
- **Validity:** stationary axisymmetric black holes.
- **Applications:** thermodynamic analogy, accretion and merger energetics.
- **Worked example:** Schwarzschild $\kappa=c^4/(4GM)$; increasing area increases mass.
- **Extensions:** dynamical horizons and quantum corrections.
- **Limitations:** not a complete statistical mechanics until microstates are understood.
- **References:** Bardeen, Carter & Hawking (1973).

### EQ-GR-020 — Thin accretion-disk temperature

- **Class/status:** MODEL for radiatively efficient thin disks.
- **Expression:**
  \[
  T_{\rm eff}(r)=\left[\frac{3GM\dot M}{8\pi\sigma_{\rm SB}r^{3}}
  \left(1-\sqrt{\frac{r_{\rm in}}{r}}\right)\right]^{1/4},
  \]
  where $\dot M$ is mass accretion rate and $r_{\rm in}\simeq r_{\rm ISCO}$.
- **Symbols and units:** $T_{\rm eff}$ [K]; $\dot M$ [kg s$^{-1}$]; $r$ [m].
- **Dimensional analysis:** yields K.
- **Assumptions:** geometrically thin, optically thick, Keplerian disk, local dissipation.
- **Derivation sketch:** viscous dissipation per unit area $D(r)=3GM\dot M/(8\pi r^3)(1-\sqrt{r_{\rm in}/r})$; set $D=\sigma T_{\rm eff}^4$.
- **Interpretation:** disk temperature peaks near inner edge and falls as $r^{-3/4}$ at large radii.
- **Validity:** standard thin-disk model; fails for thick, advection-dominated, or magnetically arrested disks.
- **Applications:** X-ray binaries, AGN spectra, QPOs.
- **Worked example:** $\dot M=10^{-9}M_\odot\,\mathrm{yr^{-1}}=6.3\times10^{13}\,\mathrm{kg\,s^{-1}}$ around $10M_\odot$ at $r=10GM/c^2$ gives $T_{\rm eff}\sim2\times10^6\,\mathrm{K}$.
- **Extensions:** relativistic disk models, irradiation, winds.
- **Limitations:** viscosity and boundary conditions are uncertain.
- **References:** Shakura & Sunyaev (1973); Novikov & Thorne (1973).

### EQ-GR-021 — Accretion-disk radiative efficiency

- **Class/status:** EXACT_LAW for binding energy at ISCO.
- **Expression:**
  \[
  L_{\rm disk}=\eta\dot Mc^{2},
  \qquad
  \eta=1-E_{\rm ISCO},
  \]
  where $E_{\rm ISCO}$ is specific energy at ISCO; for Schwarzschild $\eta\simeq0.057$.
- **Symbols and units:** $L$ [W]; $\dot M$ [kg s$^{-1}$]; $E_{\rm ISCO}$ dimensionless energy per unit rest mass.
- **Dimensional analysis:** W.
- **Assumptions:** matter circularizes at ISCO and radiates binding energy.
- **Derivation sketch:** energy difference between infinity and ISCO is radiated.
- **Interpretation:** efficiency sets accretion luminosity for given $\dot M$.
- **Validity:** thin-disk model.
- **Applications:** AGN luminosities, black-hole growth, ULXs.
- **Worked example:** $\dot M=10^{-8}M_\odot\,\mathrm{yr^{-1}}=6.3\times10^{14}\,\mathrm{kg\,s^{-1}}$ onto a Schwarzschild black hole gives $L\simeq0.057\dot Mc^2=3.2\times10^{30}\,\mathrm{W}\sim8\times10^3L_\odot$.
- **Extensions:** Kerr efficiency rises to $\sim0.42$ for prograde extremal spin.
- **Limitations:** advection, winds, and jet power reduce radiative efficiency.
- **References:** Bardeen et al. (1972); Shapiro & Teukolsky (1983).

### EQ-GR-022 — Bondi accretion rate

- **Class/status:** MODEL/approximation for spherical accretion.
- **Expression:**
  \[
  \dot M_{\rm Bondi}\simeq4\pi\lambda\frac{(GM)^{2}\rho_\infty}
  {(c_{s\infty}^{2}+v_\infty^{2})^{3/2}},
  \]
  with $\lambda\sim0.25$–$1$ depending on adiabatic index.
- **Symbols and units:** $\dot M$ [kg s$^{-1}$]; $\rho_\infty$ [kg m$^{-3}$]; $c_s,v$ [m s$^{-1}$].
- **Dimensional analysis:** $(GM)^2\rho/c_s^3$ gives kg/s.
- **Assumptions:** spherical symmetry, steady flow, polytropic gas, no angular momentum.
- **Derivation sketch:** solve hydrodynamic equations for transonic spherical accretion; dimensional scaling gives Bondi rate.
- **Interpretation:** characteristic mass capture rate from ambient medium.
- **Validity:** order-of-magnitude; angular momentum and magnetic fields alter rate.
- **Applications:** isolated black holes, galaxy clusters, wind-fed X-ray binaries.
- **Worked example:** $M=10M_\odot$, $\rho_\infty=10^{-21}\,\mathrm{kg\,m^{-3}}$, $c_s=10^5\,\mathrm{m\,s^{-1}}$ gives $\dot M\sim4\pi(0.5)(GM)^2\rho/c_s^3\sim10^{11}\,\mathrm{kg\,s^{-1}}$ before suppression by angular momentum.
- **Extensions:** relativistic Bondi–Hoyle–Lyttleton accretion.
- **Limitations:** real accretion is usually disk-fed, not spherical.
- **References:** Bondi (1952); Edgar (2004) review.

## 6. Cosmology

### EQ-CO-001 — FLRW metric

- **Class/status:** EXACT_LAW within the cosmological principle.
- **Expression:**
  \[
  ds^{2}=-c^{2}dt^{2}+a^{2}(t)\left[\frac{dr^{2}}{1-kr^{2}}
  +r^{2}(d\theta^{2}+\sin^{2}\theta\,d\phi^{2})\right],
  \]
  with $k=0,\pm1$ setting curvature.
- **Symbols and units:** $a(t)$ dimensionless scale factor; $r$ comoving coordinate [dimensionless or Mpc depending convention]; $k$ dimensionless curvature parameter.
- **Dimensional analysis:** each term in $ds^2$ has units m$^2$.
- **Assumptions:** homogeneous, isotropic universe; general relativity.
- **Derivation sketch:** impose cosmological principle on the metric; only scale factor and curvature remain.
- **Interpretation:** all cosmic expansion is encoded in $a(t)$.
- **Validity:** valid on scales where homogeneity and isotropy hold.
- **Applications:** distances, redshift, structure formation, CMB.
- **Worked example:** flat $\Lambda$CDM has $H_0=70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$ and $\Omega_{\Lambda}=0.7$, giving an age $t_0\simeq13.8\,\mathrm{Gyr}$.
- **Extensions:** inhomogeneous models, anisotropic metrics, modified gravity.
- **Limitations:** fails inside gravitationally bound systems and at quantum-gravity scales.
- **References:** Weinberg, *Gravitation and Cosmology* (1972); Dodelson (2020).

### EQ-CO-002 — Scale factor and Hubble parameter

- **Class/status:** EXACT_LAW/definition.
- **Expression:**
  \[
  H(t)\equiv\frac{\dot a}{a},
  \qquad
  v_{\rm rec}=H_0d
  \]
  in the low-redshift limit.
- **Symbols and units:** $H$ [s$^{-1}$ or km s$^{-1}$ Mpc$^{-1}$]; $a$ dimensionless; $d$ [Mpc].
- **Dimensional analysis:** $\dot a/a$ has units s$^{-1}$.
- **Assumptions:** FLRW metric; $v_{\rm rec}=H_0d$ only for nearby galaxies.
- **Derivation sketch:** define expansion rate from scale-factor derivative; Hubble law follows from $dr/dt=Hr$.
- **Interpretation:** measures cosmic expansion rate.
- **Validity:** $v\ll c$ for linear Hubble law; general redshift needs distance integrals.
- **Applications:** cosmic distances, expansion history, dark energy.
- **Worked example:** $d=100\,\mathrm{Mpc}$ and $H_0=70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$ gives $v_{\rm rec}=7000\,\mathrm{km\,s^{-1}}$.
- **Extensions:** $H(z)$ reconstructed from distances.
- **Limitations:** peculiar velocities dominate below $\sim100\,\mathrm{Mpc}$.
- **References:** Hubble (1929); Riess et al. SH0ES reviews.

### EQ-CO-003 — Hubble–Lemaître law

- **Class/status:** APPROXIMATION/observational law.
- **Expression:**
  \[
  v=H_0d,
  \qquad z\simeq\frac{H_0d}{c}
  \]
  for small $z$.
- **Symbols and units:** $v$ recession velocity [km s$^{-1}$]; $d$ [Mpc]; $z$ dimensionless.
- **Dimensional analysis:** velocity.
- **Assumptions:** low redshift, negligible peculiar velocities.
- **Derivation sketch:** first-order expansion of cosmological redshift–distance relation.
- **Interpretation:** nearby galaxies recede in proportion to distance.
- **Validity:** $z\ll1$.
- **Applications:** local distance scale, Hubble constant measurements.
- **Worked example:** $z=0.01$ implies $d\simeq cz/H_0\simeq2998/70\simeq43\,\mathrm{Mpc}$ for $H_0=70$.
- **Extensions:** full $d_L(z)$ relation replaces linear law.
- **Limitations:** breaks down at high $z$ and in clustered environments.
- **References:** Hubble (1929); Lemaître (1927).

### EQ-CO-004 — Cosmological redshift

- **Class/status:** EXACT_LAW within FLRW.
- **Expression:**
  \[
  1+z=\frac{a(t_0)}{a(t_{\rm em})}.
  \]
- **Symbols and units:** $z$ dimensionless; $a$ dimensionless.
- **Dimensional analysis:** ratio of scale factors.
- **Assumptions:** photon wavelength stretches with scale factor.
- **Derivation sketch:** null geodesics in FLRW metric give $\lambda\propto a$.
- **Interpretation:** redshift measures expansion since emission.
- **Validity:** FLRW cosmology.
- **Applications:** galaxy surveys, CMB, distance measures.
- **Worked example:** emission at $a=0.5$ gives $z=1$ today.
- **Extensions:** peculiar velocity corrections.
- **Limitations:** nonlinear structure adds scatter.
- **References:** Hogg (1999); Dodelson (2020).

### EQ-CO-005 — Critical density

- **Class/status:** DEFINITION.
- **Expression:**
  \[
  \rho_c=\frac{3H_0^{2}}{8\pi G}
  \simeq9.20\times10^{-27}\left(\frac{H_0}{70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}}\right)^{2}\mathrm{kg\,m^{-3}}.
  \]
- **Symbols and units:** $\rho_c$ [kg m$^{-3}$]; $H_0$ [s$^{-1}$].
- **Dimensional analysis:** $H_0^2/G$ gives kg m$^{-3}$.
- **Assumptions:** Friedmann equation at present epoch.
- **Derivation sketch:** set curvature term to zero in Friedmann equation.
- **Interpretation:** density needed for spatial flatness.
- **Validity:** depends on $H_0$ convention.
- **Applications:** density parameters, closure tests.
- **Worked example:** $H_0=70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$ gives $\rho_c=9.2\times10^{-27}\,\mathrm{kg\,m^{-3}}$, equivalent to about $5$ hydrogen atoms per cubic meter.
- **Extensions:** critical density evolves as $\rho_c(z)=3H(z)^2/(8\pi G)$.
- **Limitations:** geometric flatness does not imply $\Omega_m=1$.
- **References:** Weinberg (1972); Planck Collaboration (2020).

### EQ-CO-006 — Friedmann first equation

- **Class/status:** EXACT_LAW within GR.
- **Expression:**
  \[
  H^{2}=\left(\frac{\dot a}{a}\right)^{2}
  =\frac{8\pi G}{3}\rho-\frac{kc^{2}}{a^{2}}+\frac{\Lambda c^{2}}{3}.
  \]
- **Symbols and units:** $\rho$ total energy density [kg m$^{-3}$ or J m$^{-3}$ depending convention]; $k$ dimensionless curvature; $\Lambda$ [m$^{-2}$].
- **Dimensional analysis:** each term has units s$^{-2}$.
- **Assumptions:** homogeneous isotropic universe, GR.
- **Derivation sketch:** $G_{00}$ component of Einstein equations for FLRW metric.
- **Interpretation:** expansion rate set by density, curvature, and cosmological constant.
- **Validity:** classical cosmology.
- **Applications:** expansion history, distance measures.
- **Worked example:** flat $\Lambda$CDM with $\Omega_m=0.3$, $\Omega_\Lambda=0.7$ gives $H(z)=H_0\sqrt{0.3(1+z)^3+0.7}$.
- **Extensions:** modified gravity changes effective terms.
- **Limitations:** assumes large-scale homogeneity.
- **References:** Friedmann (1922); Weinberg (1972).

### EQ-CO-007 — Acceleration (second Friedmann) equation

- **Class/status:** EXACT_LAW within GR.
- **Expression:**
  \[
  \frac{\ddot a}{a}=-\frac{4\pi G}{3}\left(\rho+\frac{3p}{c^{2}}\right)
  +\frac{\Lambda c^{2}}{3}.
  \]
- **Symbols and units:** $p$ pressure [Pa or J m$^{-3}$]; $\rho$ density.
- **Dimensional analysis:** s$^{-2}$.
- **Assumptions:** perfect-fluid cosmology.
- **Derivation sketch:** spatial components of Einstein equations.
- **Interpretation:** pressure gravitates; dark energy with $p<0$ accelerates expansion.
- **Validity:** classical cosmology.
- **Applications:** cosmic acceleration, structure growth.
- **Worked example:** matter domination gives $\ddot a/a=-4\pi G\rho/3$.
- **Extensions:** scalar-field dark energy modifies effective $p$.
- **Limitations:** assumes smooth dark energy.
- **References:** Friedmann (1922); Peebles (1980).

### EQ-CO-008 — Continuity equation

- **Class/status:** EXACT_LAW for homogeneous fluid.
- **Expression:**
  \[
  \dot\rho+3H\left(\rho+\frac{p}{c^{2}}\right)=0 .
  \]
- **Symbols and units:** $\rho$ [kg m$^{-3}$]; $p$ [Pa].
- **Dimensional analysis:** density per time.
- **Assumptions:** FLRW, adiabatic expansion.
- **Derivation sketch:** energy conservation $\nabla_\mu T^{\mu0}=0$.
- **Interpretation:** matter dilutes as $a^{-3}$; radiation as $a^{-4}$.
- **Validity:** standard cosmology.
- **Applications:** component evolution, recombination.
- **Worked example:** pressureless matter gives $\rho_m\propto a^{-3}$, so at $z=1$ density is $8$ times present.
- **Extensions:** interacting components violate separate conservation.
- **Limitations:** assumes no energy exchange.
- **References:** Weinberg (1972).

### EQ-CO-009 — Equation of state

- **Class/status:** MODEL parameterization.
- **Expression:**
  \[
  p=w\rho c^{2},
  \]
  with $w=0$ matter, $w=1/3$ radiation, $w=-1$ cosmological constant.
- **Symbols and units:** $w$ dimensionless.
- **Dimensional analysis:** pressure equals energy density times $c^2$.
- **Assumptions:** barotropic fluid.
- **Derivation sketch:** phenomenological relation between pressure and density.
- **Interpretation:** $w<-1/3$ produces acceleration.
- **Validity:** effective description only.
- **Applications:** dark energy, inflation, dark matter models.
- **Worked example:** $w=-1$ gives constant dark-energy density.
- **Extensions:** time-varying $w(a)$.
- **Limitations:** does not specify microphysics.
- **References:** Caldwell et al. (1998); Dodelson (2020).

### EQ-CO-010 — Density parameters

- **Class/status:** DEFINITION.
- **Expression:**
  \[
  \Omega_i\equiv\frac{\rho_i}{\rho_c},
  \qquad
  \Omega_k=-\frac{kc^{2}}{a^{2}H^{2}},
  \qquad
  \sum_i\Omega_i+\Omega_k=1.
  \]
- **Symbols and units:** $\Omega_i$ dimensionless.
- **Dimensional analysis:** dimensionless.
- **Assumptions:** Friedmann equation.
- **Derivation sketch:** divide Friedmann equation by $H^2$.
- **Interpretation:** fractional contributions to expansion.
- **Validity:** standard cosmology.
- **Applications:** parameter estimation.
- **Worked example:** Planck-like values $\Omega_m\simeq0.315$, $\Omega_\Lambda\simeq0.685$, $\Omega_k\simeq0$.
- **Extensions:** time-dependent $\Omega_i(z)$.
- **Limitations:** model-dependent.
- **References:** Planck Collaboration (2020).

### EQ-CO-011 — Comoving distance

- **Class/status:** EXACT_LAW in FLRW.
- **Expression:**
  \[
  \chi(z)=\frac{c}{H_0}\int_0^z\frac{dz'}{E(z')},
  \qquad E(z)=\frac{H(z)}{H_0}.
  \]
- **Symbols and units:** $\chi$ [Mpc]; $z$ dimensionless.
- **Dimensional analysis:** length.
- **Assumptions:** FLRW metric.
- **Derivation sketch:** integrate radial null geodesic.
- **Interpretation:** distance that expands with universe.
- **Validity:** standard cosmology.
- **Applications:** galaxy clustering, weak lensing, BAO.
- **Worked example:** $\Lambda$CDM gives $\chi(z=1)\simeq3.4\,\mathrm{Gpc}$ for $H_0=70$.
- **Extensions:** curved universe uses trigonometric functions.
- **Limitations:** assumes smooth expansion.
- **References:** Hogg (1999).

### EQ-CO-012 — Luminosity distance

- **Class/status:** EXACT_LAW in FLRW.
- **Expression:**
  \[
  d_L=(1+z)\,r(z),
  \]
  where $r(z)$ is comoving angular-diameter distance; for flat universe $r(z)=\chi(z)$.
- **Symbols and units:** $d_L$ [Mpc].
- **Dimensional analysis:** length.
- **Assumptions:** isotropic emission, FLRW.
- **Derivation sketch:** combine redshift dimming and energy loss.
- **Interpretation:** makes inverse-square law work in expanding universe.
- **Validity:** standard cosmology.
- **Applications:** SNe Ia, standard candles.
- **Worked example:** flat $\Lambda$CDM at $z=1$ gives $d_L\simeq6.6\,\mathrm{Gpc}$.
- **Extensions:** lensing magnification modifies observed flux.
- **Limitations:** peculiar velocities add scatter.
- **References:** Hogg (1999); Weinberg (1972).

### EQ-CO-013 — Angular-diameter distance

- **Class/status:** EXACT_LAW in FLRW.
- **Expression:**
  \[
  d_A=\frac{d_L}{(1+z)^{2}} .
  \]
- **Symbols and units:** $d_A$ [Mpc].
- **Dimensional analysis:** length.
- **Assumptions:** FLRW metric.
- **Derivation sketch:** angular size distance relation.
- **Interpretation:** converts angular size to physical size; can decrease at high $z$.
- **Validity:** standard cosmology.
- **Applications:** CMB acoustic scale, galaxy sizes.
- **Worked example:** at $z=1$, $d_A\simeq1.65\,\mathrm{Gpc}$ if $d_L=6.6\,\mathrm{Gpc}$.
- **Extensions:** strong lensing magnification.
- **Limitations:** surface-brightness dimming.
- **References:** Hogg (1999).

### EQ-CO-014 — Lookback time

- **Class/status:** EXACT_LAW in FLRW.
- **Expression:**
  \[
  t_{\rm look}(z)=\int_0^z\frac{dz'}{(1+z')H(z')} .
  \]
- **Symbols and units:** $t_{\rm look}$ [yr or s].
- **Dimensional analysis:** time.
- **Assumptions:** FLRW expansion history.
- **Derivation sketch:** integrate cosmic time corresponding to scale factor.
- **Interpretation:** how long ago light was emitted.
- **Validity:** model-dependent.
- **Applications:** galaxy ages, reionization.
- **Worked example:** $z=1$ gives lookback time $\simeq7.7\,\mathrm{Gyr}$ in $\Lambda$CDM.
- **Extensions:** nonstandard dark energy changes integral.
- **Limitations:** depends on assumed $H(z)$.
- **References:** Hogg (1999).

### EQ-CO-015 — Cosmic age

- **Class/status:** MODEL-dependent integral.
- **Expression:**
  \[
  t_0=\int_0^\infty\frac{dz}{(1+z)H(z)} .
  \]
- **Symbols and units:** $t_0$ [yr].
- **Dimensional analysis:** time.
- **Assumptions:** FLRW from early hot dense state.
- **Derivation sketch:** integrate from infinite redshift to today.
- **Interpretation:** age of universe for a given cosmology.
- **Validity:** depends on early-universe physics.
- **Applications:** consistency with oldest stars, CMB.
- **Worked example:** Planck $\Lambda$CDM gives $t_0=13.8\,\mathrm{Gyr}$.
- **Extensions:** early dark energy or modified gravity.
- **Limitations:** pre-recombination physics uncertain.
- **References:** Planck Collaboration (2020).

### EQ-CO-016 — Linear growth equation

- **Class/status:** EXACT_LAW in linear perturbation theory.
- **Expression:**
  \[
  \ddot\delta_m+2H\dot\delta_m-4\pi G\rho_m\delta_m=0,
  \]
  where $\delta_m=\delta\rho_m/\rho_m$.
- **Symbols and units:** $\delta_m$ dimensionless.
- **Dimensional analysis:** growth rate equation.
- **Assumptions:** sub-horizon scales, linear regime, matter domination.
- **Derivation sketch:** perturb continuity and Euler equations.
- **Interpretation:** gravity amplifies fluctuations; expansion damps them.
- **Validity:** linear theory.
- **Applications:** large-scale structure, CMB.
- **Worked example:** Einstein–de Sitter gives $\delta\propto a$.
- **Extensions:** dark energy suppresses growth.
- **Limitations:** nonlinear regime needs simulations.
- **References:** Peebles (1980); Dodelson (2020).

### EQ-CO-017 — Growth factor

- **Class/status:** MODEL-dependent solution.
- **Expression:**
  \[
  D(a)=\frac{\delta(a)}{\delta(a_0)},
  \]
  normalized to unity today; often $D(a)\propto a$ in matter era.
- **Symbols and units:** $D$ dimensionless.
- **Dimensional analysis:** dimensionless.
- **Assumptions:** linear perturbations.
- **Derivation sketch:** solve growth ODE for chosen cosmology.
- **Interpretation:** quantifies structure growth.
- **Validity:** linear regime.
- **Applications:** redshift-space distortions, weak lensing.
- **Worked example:** $\Lambda$CDM growth from $z=1$ to today is roughly a factor $1.5$.
- **Extensions:** modified gravity, massive neutrinos.
- **Limitations:** normalized solution depends on cosmology.
- **References:** Peebles (1980).

### EQ-CO-018 — Matter power spectrum

- **Class/status:** MODEL-dependent statistical descriptor.
- **Expression:**
  \[
  P(k)=A_s\left(\frac{k}{k_0}\right)^{n_s-1}T^{2}(k)D^{2}(z),
  \]
  where $T(k)$ is transfer function.
- **Symbols and units:** $P(k)$ [Mpc$^3$]; $k$ [Mpc$^{-1}$].
- **Dimensional analysis:** volume.
- **Assumptions:** Gaussian initial conditions, linear theory.
- **Derivation sketch:** primordial power spectrum processed by transfer function.
- **Interpretation:** encodes initial fluctuations and cosmic composition.
- **Validity:** linear regime.
- **Applications:** galaxy surveys, weak lensing.
- **Worked example:** $n_s\simeq0.965$ gives slightly redder spectrum than scale-invariant.
- **Extensions:** primordial non-Gaussianity.
- **Limitations:** baryonic feedback complicates small scales.
- **References:** Eisenstein & Hu (1998); Planck Collaboration (2020).

### EQ-CO-019 — Transfer function approximation

- **Class/status:** APPROXIMATION (BBKS-like).
- **Expression:**
  \[
  T(k)\simeq\frac{\ln(1+2.34q)}{2.34q}
  \left[1+3.89q+(16.1q)^2+(5.46q)^3+(6.71q)^4\right]^{-1/4},
  \]
  where $q=k/(\Gamma h\,\mathrm{Mpc^{-1}})$.
- **Symbols and units:** $k$ [Mpc$^{-1}$]; $\Gamma\simeq\Omega_mh$ shape parameter.
- **Dimensional analysis:** dimensionless.
- **Assumptions:** matter+radiation transfer.
- **Derivation sketch:** fit to numerical Boltzmann solutions.
- **Interpretation:** suppresses small-scale power entering horizon during radiation era.
- **Validity:** approximate; precision requires Boltzmann codes.
- **Applications:** quick power-spectrum estimates.
- **Worked example:** $k=0.1\,\mathrm{Mpc^{-1}}$, $\Gamma=0.2$ gives $T\sim0.8$.
- **Extensions:** massive neutrinos, warm dark matter.
- **Limitations:** inaccurate at percent level for precision cosmology.
- **References:** Bardeen et al. (1986); Eisenstein & Hu (1998).

### EQ-CO-020 — Baryon acoustic oscillation scale

- **Class/status:** MODEL-dependent standard ruler.
- **Expression:**
  \[
  r_d\simeq147\,\mathrm{Mpc},
  \qquad
  \theta_{\rm BAO}=\frac{r_d}{d_A(z)} .
  \]
- **Symbols and units:** $r_d$ comoving sound horizon [Mpc]; $d_A$ [Mpc].
- **Dimensional analysis:** angle dimensionless.
- **Assumptions:** photon–baryon fluid sound horizon frozen at recombination.
- **Derivation sketch:** sound waves in coupled plasma leave overdensity peak at sound horizon.
- **Interpretation:** standard ruler for cosmic distances.
- **Validity:** linear regime; nonlinear damping and reconstruction improve precision.
- **Applications:** BOSS/eBOSS, DESI, Euclid.
- **Worked example:** at $z=0.5$, $d_A\simeq1.3\,\mathrm{Gpc}$ gives $\theta_{\rm BAO}=147/1300\simeq0.11\,\mathrm{rad}\simeq6.5^\circ$ for the transverse separation; surveys more often quote the corresponding radial $\Delta z$ or correlation-function peak.
- **Extensions:** reconstruction and full-shape analyses.
- **Limitations:** nonlinear evolution and galaxy bias.
- **References:** Eisenstein et al. (2005); Anderson et al. (2014).

### EQ-CO-021 — Sound horizon

- **Class/status:** EXACT_LAW in linear cosmology.
- **Expression:**
  \[
  r_s=\int_0^{t_{\rm rec}}c_s(t)\,dt
  =\int_0^{z_{\rm rec}}\frac{c_s(z)}{H(z)}\frac{dz}{1+z},
  \]
  with photon–baryon sound speed $c_s=c/\sqrt{3(1+R)}$, $R=3\rho_b/(4\rho_\gamma)$.
- **Symbols and units:** $r_s$ [m or Mpc]; $c_s$ [m s$^{-1}$].
- **Dimensional analysis:** length.
- **Assumptions:** tight coupling before recombination.
- **Derivation sketch:** sound waves propagate at $c_s$ until photons decouple.
- **Interpretation:** physical scale of BAO and CMB peaks.
- **Validity:** linear theory.
- **Applications:** CMB and BAO distance measurements.
- **Worked example:** standard value $r_s\simeq147\,\mathrm{Mpc}$ comoving.
- **Extensions:** massive neutrinos and early dark energy modify $r_s$.
- **Limitations:** depends on pre-recombination physics.
- **References:** Hu & Dodelson (2002); Planck Collaboration (2020).

### EQ-CO-022 — CMB angular power spectrum

- **Class/status:** MODEL-dependent statistical descriptor.
- **Expression:**
  \[
  C_\ell^{TT}=\frac{1}{2\ell+1}\sum_{m=-\ell}^{\ell}|a_{\ell m}|^{2},
  \qquad
  \frac{\Delta T}{T}(\hat n)=\sum_{\ell m}a_{\ell m}Y_{\ell m}(\hat n).
  \]
- **Symbols and units:** $C_\ell$ [K$^2$ or dimensionless]; $a_{\ell m}$ expansion coefficients.
- **Dimensional analysis:** variance per multipole.
- **Assumptions:** statistically isotropic Gaussian CMB.
- **Derivation sketch:** expand temperature map in spherical harmonics; power spectrum measures variance at angular scale $\ell$.
- **Interpretation:** encodes acoustic peaks, damping tail, and cosmological parameters.
- **Validity:** linear CMB physics; foregrounds and instrumental noise complicate inference.
- **Applications:** Planck, WMAP, CMB-S4 forecasts.
- **Worked example:** first acoustic peak near $\ell\simeq220$ corresponds to $\theta\sim0.8^\circ$.
- **Extensions:** polarization $C_\ell^{EE,BB,TE}$, lensing.
- **Limitations:** non-Gaussianity and foregrounds.
- **References:** Hu & Dodelson (2002); Planck Collaboration (2020).

### EQ-CO-023 — Sachs–Wolfe plateau

- **Class/status:** APPROXIMATION/theoretical prediction.
- **Expression:**
  \[
  \frac{\Delta T}{T}\simeq\frac13\frac{\Delta\phi}{c^{2}}
  \quad\text{or}\quad
  \ell(\ell+1)C_\ell^{TT}\simeq\mathrm{const}
  \]
  on large angular scales in matter-era approximation.
- **Symbols and units:** $\Delta\phi$ gravitational potential [J kg$^{-1}$ = m$^2$ s$^{-2}$].
- **Dimensional analysis:** dimensionless temperature fluctuation.
- **Assumptions:** adiabatic initial conditions, matter domination, large scales.
- **Derivation sketch:** photons climbing out of potential wells at last scattering are redshifted; intrinsic temperature fluctuation adds factor $1/3$.
- **Interpretation:** large-angle CMB plateau probes primordial potential fluctuations.
- **Validity:** large scales, linear theory.
- **Applications:** inflation constraints, primordial non-Gaussianity.
- **Worked example:** potential fluctuation $\Delta\phi/c^2\sim10^{-5}$ gives $\Delta T/T\sim3\times10^{-6}$.
- **Extensions:** late-time ISW and lensing modify low-$\ell$ power.
- **Limitations:** foregrounds and cosmic variance dominate large scales.
- **References:** Sachs & Wolfe (1967); Dodelson (2020).

### EQ-CO-024 — Inflation slow-roll parameter epsilon

- **Class/status:** MODEL parameterization of inflation.
- **Expression:**
  \[
  \epsilon_V=\frac{M_{\rm Pl}^{2}}{2}\left(\frac{V'}{V}\right)^{2},
  \qquad M_{\rm Pl}^{2}=\frac{\hbar c}{8\pi G}
  \]
  in reduced Planck-mass convention; inflation requires $\epsilon_V\ll1$.
- **Symbols and units:** $V$ inflaton potential energy density; $\epsilon_V$ dimensionless.
- **Dimensional analysis:** dimensionless.
- **Assumptions:** single scalar field slowly rolling down potential.
- **Derivation sketch:** slow-roll approximation to Klein–Gordon and Friedmann equations.
- **Interpretation:** measures slope of potential; small $\epsilon$ gives accelerated expansion.
- **Validity:** slow-roll inflation models.
- **Applications:** CMB tensor-to-scalar ratio, inflation model selection.
- **Worked example:** $V'=V/M_{\rm Pl}$ gives $\epsilon_V=1/2$, too large for prolonged inflation.
- **Extensions:** multi-field and non-canonical inflation.
- **Limitations:** does not determine reheating or post-inflation physics.
- **References:** Liddle & Lyth, *Cosmological Inflation and Large-Scale Structure* (2000).

### EQ-CO-025 — Second slow-roll parameter eta

- **Class/status:** MODEL parameterization.
- **Expression:**
  \[
  \eta_V=M_{\rm Pl}^{2}\frac{V''}{V},
  \]
  with $|\eta_V|\ll1$ required for slow roll.
- **Symbols and units:** $\eta_V$ dimensionless; $V''=d^2V/d\phi^2$.
- **Dimensional analysis:** dimensionless.
- **Assumptions:** slow-roll single-field inflation.
- **Derivation sketch:** expansion of Klein–Gordon equation to second order in slow-roll.
- **Interpretation:** measures curvature of potential; controls spectral tilt.
- **Validity:** slow-roll approximation.
- **Applications:** scalar spectral index, running.
- **Worked example:** $V=\frac12m^2\phi^2$ gives $\eta_V=M_{\rm Pl}^2m^2/V$; for large $\phi$ it is small.
- **Extensions:** higher-order slow-roll parameters.
- **Limitations:** model-dependent.
- **References:** Liddle & Lyth (2000).

### EQ-CO-026 — Number of e-folds

- **Class/status:** MODEL-dependent integral.
- **Expression:**
  \[
  N=\int_{t_i}^{t_f}H\,dt
  \simeq\frac{1}{M_{\rm Pl}^{2}}\int_{\phi_f}^{\phi_i}\frac{V}{V'}d\phi ,
  \]
  typically $N\sim50$–$60$ required.
- **Symbols and units:** $N$ dimensionless; $\phi$ inflaton field.
- **Dimensional analysis:** dimensionless.
- **Assumptions:** slow-roll inflation.
- **Derivation sketch:** integrate Hubble expansion during slow roll.
- **Interpretation:** number of exponential expansions needed to solve horizon/flatness problems.
- **Validity:** slow-roll approximation.
- **Applications:** inflation model constraints.
- **Worked example:** $V\propto\phi^2$ with $\phi_i\sim15M_{\rm Pl}$ gives $N\sim50$.
- **Extensions:** exact numerical integration.
- **Limitations:** reheating temperature affects required $N$.
- **References:** Liddle & Lyth (2000).

### EQ-CO-027 — Scalar spectral index

- **Class/status:** MODEL-dependent inflation prediction.
- **Expression:**
  \[
  n_s=1-6\epsilon_V+2\eta_V .
  \]
- **Symbols and units:** $n_s$ dimensionless.
- **Dimensional analysis:** dimensionless.
- **Assumptions:** slow-roll inflation, adiabatic perturbations.
- **Derivation sketch:** relate power spectrum tilt to slow-roll parameters.
- **Interpretation:** deviation from scale invariance tests inflation models.
- **Validity:** slow-roll approximation.
- **Applications:** CMB constraints on inflation.
- **Worked example:** Planck $n_s\simeq0.965$ favors $\epsilon_V,\eta_V$ of order $10^{-2}$.
- **Extensions:** running $dn_s/d\ln k$.
- **Limitations:** alternative early-universe models can mimic $n_s$.
- **References:** Planck Collaboration (2020); Liddle & Lyth (2000).

### EQ-CO-028 — Tensor-to-scalar ratio

- **Class/status:** MODEL-dependent inflation prediction.
- **Expression:**
  \[
  r=16\epsilon_V ,
  \]
  relating primordial tensor and scalar amplitudes.
- **Symbols and units:** $r$ dimensionless.
- **Dimensional analysis:** dimensionless.
- **Assumptions:** slow-roll single-field inflation.
- **Derivation sketch:** tensor amplitude set by Hubble scale during inflation.
- **Interpretation:** measures energy scale of inflation.
- **Validity:** slow-roll approximation.
- **Applications:** B-mode polarization searches, inflation energy scale.
- **Worked example:** $\epsilon_V=0.001$ gives $r=0.016$, near current upper limits.
- **Extensions:** non-standard inflation can violate consistency relation.
- **Limitations:** foregrounds complicate B-mode detection.
- **References:** Liddle & Lyth (2000); Planck Collaboration (2020).

### EQ-CO-029 — Baryon-to-photon ratio

- **Class/status:** OBSERVATIONALLY INFERRED cosmological parameter.
- **Expression:**
  \[
  \eta_b=\frac{n_b}{n_\gamma}\simeq6.1\times10^{-10},
  \]
  where $n_b$ is baryon number density and $n_\gamma$ photon number density.
- **Symbols and units:** $\eta_b$ dimensionless.
- **Dimensional analysis:** number density ratio.
- **Assumptions:** standard recombination and CMB physics.
- **Derivation sketch:** inferred from CMB acoustic peaks and BBN abundances.
- **Interpretation:** key parameter controlling primordial nucleosynthesis.
- **Validity:** standard cosmology.
- **Applications:** BBN predictions, CMB parameter estimation.
- **Worked example:** $\eta_b=6.1\times10^{-10}$ gives baryon density $\Omega_bh^2\simeq0.0224$.
- **Extensions:** nonstandard BBN or dark sectors.
- **Limitations:** depends on assumed physics.
- **References:** Planck Collaboration (2020); Cyburt et al. (2016).

### EQ-CO-030 — Primordial helium abundance

- **Class/status:** MODEL prediction constrained by BBN and observations.
- **Expression:**
  \[
  Y_p\simeq0.247,
  \]
  the primordial helium mass fraction for standard BBN parameters.
- **Symbols and units:** $Y_p$ dimensionless mass fraction.
- **Dimensional analysis:** dimensionless.
- **Assumptions:** standard BBN, $\eta_b\simeq6.1\times10^{-10}$.
- **Derivation sketch:** solve nuclear reaction network during first minutes.
- **Interpretation:** helium produced when weak interactions freeze out and neutrons decay.
- **Validity:** standard BBN; uncertainties at percent level.
- **Applications:** cosmological consistency, stellar populations.
- **Worked example:** $Y_p=0.247$ means about 75% hydrogen and 25% helium by mass primordially.
- **Extensions:** nonstandard neutrino species or lepton asymmetry.
- **Limitations:** observation of H II regions has systematic uncertainties.
- **References:** Cyburt et al. (2016); Planck Collaboration (2020).

### EQ-CO-031 — BBN time–temperature relation

- **Class/status:** APPROXIMATION in radiation era.
- **Expression:**
  \[
  t\simeq1\,\mathrm{s}\left(\frac{T}{1\,\mathrm{MeV}}\right)^{-2},
  \]
  or more precisely $t\simeq(0.738\,\mathrm{s})(T/\mathrm{MeV})^{-2}$ times order-unity factors.
- **Symbols and units:** $t$ [s]; $T$ energy [MeV or K].
- **Dimensional analysis:** time.
- **Assumptions:** radiation-dominated FLRW, $g_*$ approximately constant.
- **Derivation sketch:** Friedmann equation with $\rho\propto T^4$ gives $t\propto T^{-2}$.
- **Interpretation:** sets neutron-to-proton freeze-out and BBN timing.
- **Validity:** radiation era before $e^\pm$ annihilation changes $g_*$.
- **Applications:** primordial nucleosynthesis, neutrino decoupling.
- **Worked example:** $T=1\,\mathrm{MeV}\simeq1.16\times10^{10}\,\mathrm{K}$ corresponds to $t\sim1\,\mathrm{s}$.
- **Extensions:** exact $g_*(T)$ integration.
- **Limitations:** order-unity coefficient depends on relativistic degrees of freedom.
- **References:** Kolb & Turner, *The Early Universe* (1990); Cyburt et al. (2016).

## 7. Planetary science and atmospheres

### EQ-PA-001 — Hydrostatic atmosphere

- **Class/status:** EXACT_LAW for a static atmosphere.
- **Expression:**
  \[
  \frac{dP}{dz}=-\rho g,
  \qquad g=\frac{GM}{r^{2}} .
  \]
- **Symbols and units:** $P$ pressure [Pa]; $z$ altitude [m]; $\rho$ mass density [kg m$^{-3}$]; $g$ [m s$^{-2}$].
- **Dimensional analysis:** Pa/m = kg m$^{-2}$ s$^{-2}$ equals $\rho g$.
- **Assumptions:** hydrostatic balance, negligible vertical acceleration.
- **Derivation sketch:** pressure gradient supports atmosphere against gravity.
- **Interpretation:** pressure decreases outward; scale height emerges for isothermal gas.
- **Validity:** valid below escaping/dynamical regions.
- **Applications:** planetary atmospheres, stellar envelopes, cluster gas.
- **Worked example:** Earth surface $P=1\,\mathrm{atm}=1.013\times10^5\,\mathrm{Pa}$; at $z=8\,\mathrm{km}$ with scale height $8\,\mathrm{km}$, $P\simeq P_0e^{-1}=3.7\times10^4\,\mathrm{Pa}$.
- **Extensions:** nonhydrostatic flows, magnetic support.
- **Limitations:** breaks down in supersonic winds and escape regions.
- **References:** Pierrehumbert, *Principles of Planetary Climate* (2010); Catling & Kasting (2017).

### EQ-PA-002 — Atmospheric scale height

- **Class/status:** APPROXIMATION for isothermal ideal gas.
- **Expression:**
  \[
  H=\frac{k_BT}{\mu m_u g}
  =\frac{RT}{\mu g},
  \qquad P(z)=P_0e^{-z/H}.
  \]
- **Symbols and units:** $H$ [m]; $T$ [K]; $\mu$ mean molecular weight; $g$ [m s$^{-2}$].
- **Dimensional analysis:** energy per unit mass divided by acceleration gives m.
- **Assumptions:** isothermal, ideal gas, constant $g$ and composition.
- **Derivation sketch:** integrate hydrostatic equation with $\rho=P\mu m_u/(k_BT)$.
- **Interpretation:** characteristic altitude over which pressure falls by $e$.
- **Validity:** isothermal approximation; real atmospheres have varying $T$ and $\mu$.
- **Applications:** atmospheric structure, escape, spectroscopy.
- **Worked example:** Earth $T=288\,\mathrm{K}$, $\mu=0.029$, $g=9.8$ gives $H\simeq8.4\,\mathrm{km}$.
- **Extensions:** variable gravity and temperature profiles.
- **Limitations:** breaks down in thermosphere and escaping atmospheres.
- **References:** Catling & Kasting (2017).

### EQ-PA-003 — Dry adiabatic lapse rate

- **Class/status:** APPROXIMATION for adiabatic ideal gas.
- **Expression:**
  \[
  \Gamma_d=\frac{g}{c_p}
  =\frac{g\mu m_u}{c_p},
  \qquad c_p=\frac{\gamma}{\gamma-1}\frac{k_B}{\mu m_u}.
  \]
- **Symbols and units:** $\Gamma_d$ [K m$^{-1}$]; $c_p$ specific heat [J kg$^{-1}$ K$^{-1}$].
- **Dimensional analysis:** (m s$^{-2}$)/(J kg$^{-1}$ K$^{-1}$) = K/m.
- **Assumptions:** dry air, adiabatic displacement, ideal gas.
- **Derivation sketch:** first law of thermodynamics for adiabatic parcel.
- **Interpretation:** maximum convective lapse rate; unstable if actual lapse exceeds it.
- **Validity:** unsaturated, convecting regions.
- **Applications:** planetary atmospheres, convection, weather.
- **Worked example:** Earth dry air $c_p=1004\,\mathrm{J\,kg^{-1}\,K^{-1}}$ gives $\Gamma_d=9.8/1004=9.8\times10^{-3}\,\mathrm{K\,m^{-1}}=9.8\,\mathrm{K\,km^{-1}}$.
- **Extensions:** moist adiabatic lapse rate.
- **Limitations:** condensation and radiation modify real lapse rates.
- **References:** Pierrehumbert (2010).

### EQ-PA-004 — Absorbed stellar flux at orbit

- **Class/status:** EXACT_LAW under geometric assumptions.
- **Expression:**
  \[
  F_{\rm abs}=\frac{L_\star(1-A)}{16\pi a^{2}},
  \]
  for a rapidly rotating planet averaging over sphere; for tidally locked dayside use $L_\star(1-A)/(4\pi a^2)$ at substellar point times geometric factors.
- **Symbols and units:** $F_{\rm abs}$ [W m$^{-2}$]; $a$ orbital radius [m]; $A$ Bond albedo.
- **Dimensional analysis:** W/m$^2$.
- **Assumptions:** isotropic stellar emission, spherical planet, Bond albedo.
- **Derivation sketch:** stellar flux at orbit $L/(4\pi a^2)$ times absorbed fraction $(1-A)$ and global averaging factor $1/4$.
- **Interpretation:** mean absorbed power per unit surface area.
- **Validity:** circular orbit, constant albedo.
- **Applications:** planetary climate, equilibrium temperature.
- **Worked example:** Earth receives solar constant $1361\,\mathrm{W\,m^{-2}}$ at 1 AU; with $A=0.3$, global absorbed flux is $1361(0.7)/4=238\,\mathrm{W\,m^{-2}}$.
- **Extensions:** eccentric orbits, wavelength-dependent albedo.
- **Limitations:** atmospheric dynamics redistribute heat.
- **References:** Pierrehumbert (2010).

### EQ-PA-005 — Planetary equilibrium temperature

- **Class/status:** MODEL for radiative balance.
- **Expression:**
  \[
  T_{\rm eq}=\left[\frac{L_\star(1-A)}{16\pi\sigma_{\rm SB}a^{2}}\right]^{1/4}.
  \]
- **Symbols and units:** $T_{\rm eq}$ [K]; $a$ [m]; $A$ dimensionless.
- **Dimensional analysis:** W m$^{-2}$ under fourth root gives K.
- **Assumptions:** blackbody planet, uniform temperature, no greenhouse.
- **Derivation sketch:** set absorbed flux equal to $\sigma T_{\rm eq}^4$.
- **Interpretation:** baseline temperature without atmospheric greenhouse or tidal heating.
- **Validity:** simple climate model; real planets have nonuniform temperatures.
- **Applications:** habitability, climate models, exoplanet characterization.
- **Worked example:** Earth with $L_\odot=3.828\times10^{26}\,\mathrm{W}$, $a=1.496\times10^{11}\,\mathrm{m}$, $A=0.3$ gives $T_{\rm eq}=255\,\mathrm{K}$.
- **Extensions:** greenhouse factor, heat redistribution, eccentricity.
- **Limitations:** ignores atmospheric dynamics and non-blackbody emission.
- **References:** Pierrehumbert (2010); Kasting et al. (1993).

### EQ-PA-006 — Planetary energy balance

- **Class/status:** EXACT_LAW for radiative equilibrium.
- **Expression:**
  \[
  \frac{L_\star(1-A)}{16\pi a^{2}}=\epsilon\sigma_{\rm SB}T_{\rm surf}^{4},
  \]
  where $\epsilon$ is effective emissivity/absorptivity.
- **Symbols and units:** $T_{\rm surf}$ [K]; $\epsilon$ dimensionless.
- **Dimensional analysis:** W/m$^2$.
- **Assumptions:** global energy balance, constant albedo.
- **Derivation sketch:** absorbed solar power equals emitted thermal power.
- **Interpretation:** determines planetary surface temperature if greenhouse parameterized.
- **Validity:** steady state.
- **Applications:** climate modeling, habitability.
- **Worked example:** Earth effective emissivity $\epsilon\sim0.61$ gives $T_{\rm surf}\sim288\,\mathrm{K}$.
- **Extensions:** wavelength-dependent radiative transfer.
- **Limitations:** $\epsilon$ is not fundamental; depends on atmospheric composition.
- **References:** Pierrehumbert (2010).

### EQ-PA-007 — Bond albedo

- **Class/status:** DEFINITION/observable.
- **Expression:**
  \[
  A=\frac{F_{\rm reflected}}{F_{\rm incident}} ,
  \]
  integrated over all wavelengths and phase angles.
- **Symbols and units:** $A$ dimensionless.
- **Dimensional analysis:** ratio of fluxes.
- **Assumptions:** isotropic or phase-integrated measurement.
- **Derivation sketch:** fraction of incident stellar energy reflected to space.
- **Interpretation:** controls absorbed solar flux.
- **Validity:** depends on phase coverage.
- **Applications:** climate, planetary science.
- **Worked example:** Earth's Bond albedo $A\simeq0.29$–$0.31$.
- **Extensions:** geometric albedo and phase functions.
- **Limitations:** phase coverage and rings complicate measurements.
- **References:** Mallama et al. reviews; Pierrehumbert (2010).

### EQ-PA-008 — Outgoing longwave radiation

- **Class/status:** DEFINITION.
- **Expression:**
  \[
  \mathrm{OLR}=\epsilon\sigma_{\rm SB}T_{\rm surf}^{4}
  \]
  for gray atmosphere; more generally OLR is spectrally resolved.
- **Symbols and units:** OLR [W m$^{-2}$].
- **Dimensional analysis:** W/m$^2$.
- **Assumptions:** gray atmosphere.
- **Derivation sketch:** emitted flux from surface/atmosphere system.
- **Interpretation:** OLR must balance absorbed sunlight at equilibrium.
- **Validity:** gray approximation.
- **Applications:** climate sensitivity, exoplanet thermal emission.
- **Worked example:** Earth OLR $\sim240\,\mathrm{W\,m^{-2}}$.
- **Extensions:** spectral OLR and cloud effects.
- **Limitations:** real OLR is wavelength-dependent.
- **References:** Pierrehumbert (2010).

### EQ-PA-009 — Greenhouse factor

- **Class/status:** MODEL/approximation.
- **Expression:**
  \[
  T_{\rm surf}=T_{\rm eq}\left(1+\frac{3}{4}\tau_{\rm IR}\right)^{1/4}
  \]
  in a gray two-stream approximation, with $\tau_{\rm IR}$ infrared optical depth.
- **Symbols and units:** $\tau_{\rm IR}$ dimensionless.
- **Dimensional analysis:** K.
- **Assumptions:** gray atmosphere, radiative equilibrium.
- **Derivation sketch:** infrared optical depth traps surface emission.
- **Interpretation:** greenhouse gases raise surface temperature above equilibrium.
- **Validity:** crude gray model.
- **Applications:** climate sensitivity, exoplanet habitability.
- **Worked example:** Earth $\tau_{\rm IR}\sim1$ gives surface enhancement factor $(1+0.75)^{1/4}\sim1.15$, not full explanation; real atmosphere has spectral windows.
- **Extensions:** line-by-line radiative transfer.
- **Limitations:** gray model oversimplifies.
- **References:** Pierrehumbert (2010); Goody & Yung (1989).

### EQ-PA-010 — Radiative timescale

- **Class/status:** APPROXIMATION.
- **Expression:**
  \[
  \tau_{\rm rad}\sim\frac{c_pP}{g\sigma_{\rm SB}T^{3}} .
  \]
- **Symbols and units:** $P$ pressure [Pa]; $\tau_{\rm rad}$ [s].
- **Dimensional analysis:** heat capacity per area divided by cooling rate.
- **Assumptions:** gray atmosphere, small perturbations.
- **Derivation sketch:** atmospheric heat capacity $c_pP/g$ divided by radiative cooling $\sigma T^3$ times temperature perturbation.
- **Interpretation:** timescale for atmosphere to radiatively adjust.
- **Validity:** order-of-magnitude.
- **Applications:** climate dynamics, hot Jupiters.
- **Worked example:** Earth $P=10^5\,\mathrm{Pa}$, $T=255\,\mathrm{K}$ gives $\tau_{\rm rad}\sim c_pP/(g\sigma T^3)\sim10^7\,\mathrm{s}\sim$ months.
- **Extensions:** spectral and dynamical timescales.
- **Limitations:** depends on opacity and dynamics.
- **References:** Pierrehumbert (2010).

### EQ-PA-011 — Jeans escape parameter

- **Class/status:** DEFINITION.
- **Expression:**
  \[
  X=\frac{GMm}{Rk_BT}
  =\frac{v_{\rm esc}^{2}}{2}\frac{m}{k_BT},
  \]
  where $m$ is molecular mass.
- **Symbols and units:** $X$ dimensionless; $m$ [kg].
- **Dimensional analysis:** gravitational energy over thermal energy.
- **Assumptions:** Maxwellian atmosphere.
- **Derivation sketch:** ratio of escape energy to thermal energy.
- **Interpretation:** large $X$ retains atmosphere; small $X$ escapes.
- **Validity:** order-of-magnitude retention criterion.
- **Applications:** atmospheric retention, exoplanet habitability.
- **Worked example:** Earth hydrogen $X\sim10$ at $T=300\,\mathrm{K}$, oxygen $X\sim160$, explaining hydrogen escape.
- **Extensions:** hydrodynamic escape and stellar EUV.
- **Limitations:** ignores nonthermal escape and chemistry.
- **References:** Catling & Kasting (2017).

### EQ-PA-012 — Thermal escape flux

- **Class/status:** APPROXIMATION (Jeans escape).
- **Expression:**
  \[
  \Phi_J\sim\frac{n_0v_{\rm th}}{2\sqrt{\pi}}(1+X)e^{-X},
  \]
  where $n_0$ number density at exobase, $v_{\rm th}=\sqrt{2k_BT/m}$.
- **Symbols and units:** $\Phi_J$ flux [m$^{-2}$ s$^{-1}$].
- **Dimensional analysis:** number per area per time.
- **Assumptions:** Maxwellian tail, collisionless exosphere.
- **Derivation sketch:** integrate velocity distribution above escape velocity.
- **Interpretation:** exponentially sensitive to $X$.
- **Validity:** Jeans escape regime.
- **Applications:** planetary atmospheres, early Earth, exoplanets.
- **Worked example:** Earth hydrogen $X\sim10$ gives escape flux suppressed by $e^{-10}\sim4.5\times10^{-5}$ relative to thermal flux.
- **Extensions:** hydrodynamic escape, sputtering, ion escape.
- **Limitations:** fails when atmosphere is fluid or strongly irradiated.
- **References:** Catling & Kasting (2017); Chamberlain & Hunten (1987).

### EQ-PA-013 — Tidal heating power

- **Class/status:** MODEL/APPROXIMATION for eccentric satellites.
- **Expression:**
  \[
  P_{\rm tide}\simeq\frac{21}{2}\frac{k_2}{Q}
  \frac{GM_p\,m_sR_s^{2}n\,e^{2}}{a^{3}}
  =\frac{21}{2}\frac{k_2}{Q}\frac{4\pi}{3}\rho_sR_s^{5}n^{3}e^{2},
  \]
  where $M_p$ is primary mass, $m_s$ satellite mass, $R_s$ satellite radius, $n$ mean motion, $e$ eccentricity, $k_2$ Love number, $Q$ tidal quality factor.
- **Symbols and units:** $P_{\rm tide}$ [W]; $a$ semimajor axis [m].
- **Dimensional analysis:** yields W.
- **Assumptions:** weak eccentricity, synchronous rotation, constant $k_2/Q$.
- **Derivation sketch:** tidal potential flexed by eccentricity dissipates energy at rate proportional to $k_2/Q$.
- **Interpretation:** explains Io's volcanism, Enceladus plumes, and hot exoplanets.
- **Validity:** order-of-magnitude; $k_2/Q$ uncertain.
- **Applications:** icy moons, exoplanet interiors, tidal evolution.
- **Worked example:** for Io with $k_2/Q\sim10^{-4}$, $e=0.0041$, $n=4.11\times10^{-5}\,\mathrm{s^{-1}}$, $\rho_s=3528\,\mathrm{kg\,m^{-3}}$, $R_s=1.82\times10^6\,\mathrm{m}$, the formula gives $P_{\rm tide}\sim10^{14}\,\mathrm{W}$, matching observed heat flow order.
- **Extensions:** frequency-dependent Love numbers, obliquity tides.
- **Limitations:** $k_2/Q$ and eccentricity history uncertain.
- **References:** Peale, Cassen & Reynolds (1979); Henning et al. (2009).

### EQ-PA-014 — Equilibrium tide potential

- **Class/status:** APPROXIMATION.
- **Expression:**
  \[
  U_{\rm tide}\simeq-\frac{GM_pm_s}{a}\left(\frac{R_s}{a}\right)^{2}
  P_2(\cos\psi),
  \]
  where $P_2$ is Legendre polynomial and $\psi$ angle from sub-primary point.
- **Symbols and units:** $U_{\rm tide}$ potential energy [J].
- **Dimensional analysis:** J.
- **Assumptions:** quadrupole tide, $R_s\ll a$.
- **Derivation sketch:** expand primary's gravitational potential across satellite.
- **Interpretation:** produces two tidal bulges aligned/misaligned with primary.
- **Validity:** weak tide approximation.
- **Applications:** tidal locking, orbital evolution, tidal heating.
- **Worked example:** Earth-Moon tide on Earth has $U_{\rm tide}/m\sim10^5\,\mathrm{J\,kg^{-1}}$ at surface scale.
- **Extensions:** higher-order tides and dynamical response.
- **Limitations:** assumes hydrostatic or elastic response.
- **References:** Murray & Dermott (1999).

### EQ-PA-015 — Crater energy scaling

- **Class/status:** MODEL/empirical.
- **Expression:**
  \[
  E_{\rm imp}=\frac12m_iv_i^{2},
  \qquad
  m_i=\frac{4\pi}{3}\rho_i r_i^{3}.
  \]
- **Symbols and units:** $E_{\rm imp}$ [J]; $m_i$ impactor mass [kg]; $v_i$ impact velocity [m s$^{-1}$].
- **Dimensional analysis:** J.
- **Assumptions:** point impactor, negligible atmospheric deceleration.
- **Derivation sketch:** kinetic energy of impactor.
- **Interpretation:** energy available for excavation, melting, vaporization.
- **Validity:** order-of-magnitude.
- **Applications:** crater statistics, impact history.
- **Worked example:** 1 km iron impactor at $20\,\mathrm{km\,s^{-1}}$ has $E\sim10^{19}\,\mathrm{J}$, comparable to large nuclear arsenal.
- **Extensions:** atmospheric entry and oblique impacts.
- **Limitations:** crater formation is complex.
- **References:** Melosh, *Impact Cratering* (1989).

### EQ-PA-016 — Crater diameter scaling (pi-scaling)

- **Class/status:** EMPIRICAL/MODEL.
- **Expression:**
  \[
  D\propto\left(\frac{E}{\rho_tg}\right)^{1/3.4},
  \]
  where $\rho_t$ target density and $g$ surface gravity.
- **Symbols and units:** $D$ [m]; $E$ [J]; $\rho_t$ [kg m$^{-3}$].
- **Dimensional analysis:** empirical scaling.
- **Assumptions:** gravity-dominated crater regime.
- **Derivation sketch:** balance impact energy against gravitational potential of excavated mass.
- **Interpretation:** crater size grows slowly with energy in gravity regime.
- **Validity:** simple and complex craters; strength regime differs.
- **Applications:** crater chronology, planetary surfaces.
- **Worked example:** doubling impact energy increases diameter by only $2^{1/3.4}=1.22$.
- **Extensions:** strength and transition regimes.
- **Limitations:** target properties and impact angle matter.
- **References:** Holsapple & Schmidt (1980); Melosh (1989).

### EQ-PA-017 — Surface gravity

- **Class/status:** EXACT_LAW.
- **Expression:**
  \[
  g=\frac{GM}{R^{2}} .
  \]
- **Symbols and units:** $g$ [m s$^{-2}$].
- **Dimensional analysis:** m/s$^2$.
- **Assumptions:** spherical nonrotating body.
- **Derivation sketch:** Newton's law at surface.
- **Interpretation:** controls atmospheric scale height, escape, and crater morphology.
- **Validity:** spherical approximation.
- **Applications:** planetary science, atmospheres, geophysics.
- **Worked example:** Earth $g=3.986\times10^{14}/(6.371\times10^6)^2=9.82\,\mathrm{m\,s^{-2}}$.
- **Extensions:** rotation and oblateness corrections.
- **Limitations:** non-spherical bodies need multipoles.
- **References:** Murray & Dermott (1999).

### EQ-PA-018 — Moment of inertia factor

- **Class/status:** DEFINITION.
- **Expression:**
  \[
  I=\alpha MR^{2},
  \]
  with $\alpha$ dimensionless moment-of-inertia factor.
- **Symbols and units:** $I$ [kg m$^2$]; $\alpha$ dimensionless.
- **Dimensional analysis:** kg m$^2$.
- **Assumptions:** radial density distribution parameterized by $\alpha$.
- **Derivation sketch:** $I=\int r^2dm$ normalized by $MR^2$.
- **Interpretation:** smaller $\alpha$ means more centrally concentrated.
- **Validity:** depends on internal structure.
- **Applications:** planetary interiors, rotation, tides.
- **Worked example:** uniform sphere $\alpha=0.4$; Earth $\alpha\simeq0.33$.
- **Extensions:** Darwin-Radau relation connects $\alpha$ to flattening.
- **Limitations:** requires gravitational or seismic constraints.
- **References:** Cook (1980); Kaula (1966).

### EQ-PA-019 — Rotational parameter and oblateness

- **Class/status:** APPROXIMATION.
- **Expression:**
  \[
  q=\frac{\omega^{2}R^{3}}{GM},
  \qquad
  f=\frac{a-b}{a}\simeq\frac{3}{2}J_2+\frac{q}{2}
  \]
  to first order for a rotating body.
- **Symbols and units:** $q$ dimensionless; $\omega$ [s$^{-1}$]; $f$ dimensionless flattening.
- **Dimensional analysis:** dimensionless.
- **Assumptions:** slow rotation, hydrostatic equilibrium.
- **Derivation sketch:** centrifugal potential distorts equipotential surfaces.
- **Interpretation:** faster rotation produces more oblate planets.
- **Validity:** weak rotation.
- **Applications:** planetary shapes, gravity fields.
- **Worked example:** Earth $q\simeq3.5\times10^{-3}$ gives $f\sim0.003$.
- **Extensions:** Darwin-Radau relation.
- **Limitations:** internal dynamics can change $J_2$.
- **References:** Cook (1980).

### EQ-PA-020 — Thermal diffusion timescale

- **Class/status:** APPROXIMATION.
- **Expression:**
  \[
  \tau_{\rm th}\sim\frac{\rho c_pR^{2}}{k}
  \quad\text{or}\quad
  \tau_{\rm th}\sim\frac{R^{2}}{\kappa},
  \]
  where $k$ thermal conductivity and $\kappa=k/(\rho c_p)$ thermal diffusivity.
- **Symbols and units:** $\tau_{\rm th}$ [s]; $k$ [W m$^{-1}$ K$^{-1}$].
- **Dimensional analysis:** seconds.
- **Assumptions:** diffusive heat transport.
- **Derivation sketch:** heat diffusion across body radius.
- **Interpretation:** timescale for interior thermal adjustment.
- **Validity:** order-of-magnitude.
- **Applications:** planetary cooling, icy satellites, rocky planets.
- **Worked example:** Earth mantle $\kappa\sim10^{-6}\,\mathrm{m^2\,s^{-1}}$, $R=6.4\times10^6\,\mathrm{m}$ gives $\tau_{\rm th}\sim4\times10^{19}\,\mathrm{s}\sim10^{12}\,\mathrm{yr}$, showing mantle is not fully thermally relaxed.
- **Extensions:** convection dominates in many planets.
- **Limitations:** convection and radiation change transport.
- **References:** Stacey & Davis (2008), *Physics of the Earth*.

## 8. Gravitational waves and high-energy astrophysics

### EQ-GW-001 — Quadrupole formula

- **Class/status:** EXACT_LAW in linearized GR for slow motion.
- **Expression:**
  \[
  h_{ij}(t,r)\simeq\frac{2G}{c^{4}r}\ddot Q_{ij}(t-r/c),
  \qquad
  Q_{ij}=\int\rho\left(x_ix_j-\frac13r^{2}\delta_{ij}\right)d^{3}x .
  \]
- **Symbols and units:** $h_{ij}$ dimensionless strain; $Q_{ij}$ mass quadrupole moment [kg m$^2$]; $r$ distance [m].
- **Dimensional analysis:** $G/c^4$ times second derivative of quadrupole over distance gives dimensionless strain.
- **Assumptions:** weak field, slow motion $v\ll c$, linearized gravity.
- **Derivation sketch:** solve linearized Einstein equations for a localized mass distribution.
- **Interpretation:** time-varying mass quadrupole radiates gravitational waves.
- **Validity:** leading-order quadrupole approximation.
- **Applications:** binary inspirals, supernovae, continuous sources.
- **Worked example:** a $1\,M_\odot$ quadrupole varying on timescale $1\,\mathrm{s}$ at $10\,\mathrm{kpc}$ gives $h\sim10^{-21}$.
- **Extensions:** higher multipoles, nonlinear merger waveforms.
- **Limitations:** fails for strong-field/high-velocity systems without numerical relativity.
- **References:** Einstein (1916, 1918); Maggiore, *Gravitational Waves* (2008).

### EQ-GW-002 — Chirp mass

- **Class/status:** DEFINITION.
- **Expression:**
  \[
  \mathcal M=\frac{(m_1m_2)^{3/5}}{(m_1+m_2)^{1/5}}
  =\mu^{3/5}M^{2/5},
  \]
  where $M=m_1+m_2$ and $\mu=m_1m_2/M$.
- **Symbols and units:** $\mathcal M$ [kg].
- **Dimensional analysis:** kg.
- **Assumptions:** binary inspiral waveform.
- **Derivation sketch:** combination of masses that controls leading-order GW frequency evolution.
- **Interpretation:** measured chirp mass determines inspiral rate.
- **Validity:** quadrupole inspiral.
- **Applications:** GW parameter estimation.
- **Worked example:** two $1.4\,M_\odot$ neutron stars have $\mathcal M=1.22\,M_\odot$.
- **Extensions:** higher-order mass effects break degeneracy.
- **Limitations:** only leading-order mass combination; spin and eccentricity add parameters.
- **References:** Cutler & Flanagan (1994); Maggiore (2008).

### EQ-GW-003 — GW frequency evolution

- **Class/status:** APPROXIMATION to leading PN order.
- **Expression:**
  \[
  \dot f=\frac{96}{5}\pi^{8/3}
  \left(\frac{G\mathcal M}{c^{3}}\right)^{5/3}f^{11/3}.
  \]
- **Symbols and units:** $f$ GW frequency [Hz]; $\dot f$ [Hz s$^{-1}$]; $\mathcal M$ [kg].
- **Dimensional analysis:** s$^{-1}$.
- **Assumptions:** circular inspiral, quadrupole approximation.
- **Derivation sketch:** energy loss via quadrupole formula makes orbit shrink and frequency rise.
- **Interpretation:** characteristic "chirp" used to measure chirp mass.
- **Validity:** early inspiral; merger requires numerical relativity.
- **Applications:** LIGO/Virgo/KAGRA parameter estimation.
- **Worked example:** for $\mathcal M=1.22\,M_\odot$ at $f=100\,\mathrm{Hz}$, $\dot f\sim$ tens of Hz/s near merger.
- **Extensions:** spin, eccentricity, higher PN terms.
- **Limitations:** breaks down near merger.
- **References:** Cutler & Flanagan (1994); Blanchet reviews.

### EQ-GW-004 — Binary coalescence time

- **Class/status:** APPROXIMATION.
- **Expression:**
  \[
  t_c=\frac{5}{256}\left(\frac{G\mathcal M}{c^{3}}\right)^{-5/3}
  (\pi f)^{-8/3}.
  \]
- **Symbols and units:** $t_c$ [s]; $f$ [Hz].
- **Dimensional analysis:** seconds.
- **Assumptions:** circular inspiral from frequency $f$.
- **Derivation sketch:** integrate $dt=df/\dot f$ to infinite frequency.
- **Interpretation:** time remaining before merger at leading order.
- **Validity:** early-to-mid inspiral.
- **Applications:** event rate estimates, search pipelines.
- **Worked example:** $\mathcal M=1.22\,M_\odot$, $f=10\,\mathrm{Hz}$ gives $t_c\sim$ tens of minutes to hours.
- **Extensions:** numerical relativity for final seconds.
- **Limitations:** neglects spin, eccentricity, environment.
- **References:** Maggiore (2008).

### EQ-GW-005 — Characteristic GW strain

- **Class/status:** APPROXIMATION.
- **Expression:**
  \[
  h\sim\frac{4G\mathcal M}{c^{2}d}
  \left(\frac{\pi G\mathcal M f}{c^{3}}\right)^{2/3},
  \]
  for a circular binary at distance $d$.
- **Symbols and units:** $h$ dimensionless; $d$ [m].
- **Dimensional analysis:** dimensionless.
- **Assumptions:** quadrupole inspiral, optimal orientation factors omitted.
- **Derivation sketch:** quadrupole amplitude with chirp mass and frequency.
- **Interpretation:** characteristic strain amplitude for detection.
- **Validity:** leading-order estimate.
- **Applications:** detector sensitivity, event forecasts.
- **Worked example:** neutron-star binary at $d=100\,\mathrm{Mpc}$ and $f=100\,\mathrm{Hz}$ gives $h\sim10^{-22}$–$10^{-21}$ depending on orientation.
- **Extensions:** exact waveform templates.
- **Limitations:** orientation, sky position, and antenna pattern reduce observed strain.
- **References:** Cutler & Flanagan (1994).

### EQ-GW-006 — Gravitational-wave luminosity

- **Class/status:** APPROXIMATION to leading PN order.
- **Expression:**
  \[
  L_{\rm GW}=\frac{32}{5}\frac{c^{5}}{G}
  \left(\frac{G\mathcal M}{c^{3}}\right)^{10/3}
  (\pi f)^{10/3}.
  \]
- **Symbols and units:** $L_{\rm GW}$ [W].
- **Dimensional analysis:** W.
- **Assumptions:** circular inspiral.
- **Derivation sketch:** quadrupole power formula.
- **Interpretation:** energy radiated per unit time; rises steeply with frequency.
- **Validity:** inspiral phase.
- **Applications:** energetics, multimessenger counterparts.
- **Worked example:** at $f=100\,\mathrm{Hz}$ for $\mathcal M=1.22M_\odot$, $L_{\rm GW}\sim10^{49}\,\mathrm{erg\,s^{-1}}\sim10^{42}\,\mathrm{W}$.
- **Extensions:** higher PN and numerical relativity.
- **Limitations:** merger peak luminosity requires simulations.
- **References:** Peters (1964); Maggiore (2008).

### EQ-GW-007 — GW energy flux

- **Class/status:** APPROXIMATION for monochromatic wave.
- **Expression:**
  \[
  F_{\rm GW}\simeq\frac{\pi^{2}c^{3}}{2G}f^{2}
  \left(h_{+}^{2}+h_{\times}^{2}\right).
  \]
- **Symbols and units:** $F_{\rm GW}$ [W m$^{-2}$]; $h_+,h_\times$ dimensionless polarizations.
- **Dimensional analysis:** W/m$^2$.
- **Assumptions:** plane wave, weak strain.
- **Derivation sketch:** Isaacson stress–energy tensor for GWs.
- **Interpretation:** energy carried by passing wave.
- **Validity:** linearized GR.
- **Applications:** detector sensitivity, stochastic backgrounds.
- **Worked example:** $h=10^{-21}$ at $f=100\,\mathrm{Hz}$ gives $F\sim10^{-22}\,\mathrm{W\,m^{-2}}$.
- **Extensions:** broadband and stochastic flux.
- **Limitations:** requires two polarizations and frequency convention.
- **References:** Maggiore (2008).

### EQ-GW-008 — Characteristic strain spectrum

- **Class/status:** DEFINITION used in GW astronomy.
- **Expression:**
  \[
  h_c(f)=\sqrt{f\,S_h(f)}
  \quad\text{or}\quad
  h_c^2(f)=f\,S_h(f),
  \]
  where $S_h(f)$ is one-sided strain power spectral density [Hz$^{-1}$].
- **Symbols and units:** $h_c$ dimensionless; $S_h$ [Hz$^{-1}$].
- **Dimensional analysis:** $fS_h$ dimensionless.
- **Assumptions:** stationary or slowly evolving signal.
- **Derivation sketch:** fold power spectrum into characteristic amplitude per logarithmic frequency.
- **Interpretation:** convenient for comparing sources and detector sensitivity.
- **Validity:** depends on signal duration and detector band.
- **Applications:** LISA forecasts, pulsar timing arrays.
- **Worked example:** $S_h=10^{-48}\,\mathrm{Hz^{-1}}$ at $f=10^{-3}\,\mathrm{Hz}$ gives $h_c=10^{-25.5}\simeq3\times10^{-26}$.
- **Extensions:** time-frequency and chirp-specific strains.
- **Limitations:** not a directly measured instantaneous strain.
- **References:** Moore, Cole & Berry (2015) LISA sensitivity curves.

### EQ-GW-009 — Relativistic gyroradius

- **Class/status:** EXACT_LAW for charged particle in magnetic field.
- **Expression:**
  \[
  r_L=\frac{p}{|q|B}\simeq\frac{E}{|q|B c}\quad(\text{SI, ultrarelativistic}),
  \qquad
  r_L=\frac{\gamma m v_\perp}{|q|B}.
  \]
- **Symbols and units:** $r_L$ [m]; $p$ momentum [kg m s$^{-1}$]; $q$ charge [C]; $B$ [T].
- **Dimensional analysis:** m.
- **Assumptions:** uniform magnetic field, perpendicular motion.
- **Derivation sketch:** Lorentz force supplies centripetal acceleration.
- **Interpretation:** radius of helical motion around field line.
- **Validity:** classical EM; quantum effects at extreme fields.
- **Applications:** cosmic-ray propagation, accretion disks, pulsars.
- **Worked example:** $10\,\mathrm{TeV}$ proton in $3\,\mu\mathrm{G}=3\times10^{-10}\,\mathrm{T}$ has $r_L\sim10^{15}\,\mathrm{m}\sim0.03\,\mathrm{pc}$.
- **Extensions:** pitch-angle dependent radius.
- **Limitations:** field turbulence and scattering dominate transport.
- **References:** Longair (2011); Blasi reviews.

### EQ-GW-010 — Relativistic gyrofrequency

- **Class/status:** EXACT_LAW.
- **Expression:**
  \[
  \Omega_L=\frac{|q|B}{\gamma m},
  \qquad
  \nu_L=\frac{|q|B}{2\pi\gamma m}.
  \]
- **Symbols and units:** $\Omega_L$ [s$^{-1}$]; $\nu_L$ [Hz].
- **Dimensional analysis:** s$^{-1}$.
- **Assumptions:** uniform B, relativistic particle.
- **Derivation sketch:** relativistic cyclotron motion.
- **Interpretation:** decreases with $\gamma$, enabling synchrotron emission.
- **Validity:** classical EM.
- **Applications:** synchrotron spectra, cosmic-ray propagation.
- **Worked example:** electron with $\gamma=10^4$ in $B=10^{-8}\,\mathrm{T}$ has $\nu_L\sim280\,\mathrm{Hz}$.
- **Extensions:** quantum synchrotron in extreme fields.
- **Limitations:** pitch angle and field geometry broaden frequencies.
- **References:** Rybicki & Lightman (1979).

### EQ-GW-011 — Cosmic-ray diffusion length

- **Class/status:** MODEL.
- **Expression:**
  \[
  L_{\rm diff}\sim\sqrt{D\,t},
  \qquad
  D\sim\frac13\lambda c,
  \]
  where $\lambda$ is scattering mean free path.
- **Symbols and units:** $D$ diffusion coefficient [m$^2$ s$^{-1}$]; $L_{\rm diff}$ [m].
- **Dimensional analysis:** m.
- **Assumptions:** isotropic scattering, Markovian diffusion.
- **Derivation sketch:** random walk of scattered particles.
- **Interpretation:** characteristic propagation distance.
- **Validity:** diffusion approximation.
- **Applications:** Galactic cosmic rays, gamma-ray halos.
- **Worked example:** $D=10^{28}\,\mathrm{cm^2\,s^{-1}}=10^{24}\,\mathrm{m^2\,s^{-1}}$ over $t=10^7\,\mathrm{yr}=3\times10^{14}\,\mathrm{s}$ gives $L\sim5\times10^{19}\,\mathrm{m}\sim1.7\,\mathrm{kpc}$.
- **Extensions:** anisotropic and energy-dependent diffusion.
- **Limitations:** coherent magnetic fields and streaming alter transport.
- **References:** Strong, Moskalenko & Ptuskin (2007).

### EQ-GW-012 — Fermi acceleration rate

- **Class/status:** APPROXIMATION for diffusive shock acceleration.
- **Expression:**
  \[
  \left\langle\frac{\Delta E}{E}\right\rangle\sim\frac43\frac{v_{\rm sh}}{c}
  \]
  per shock crossing cycle for nonrelativistic shocks.
- **Symbols and units:** $v_{\rm sh}$ shock speed [m s$^{-1}$].
- **Dimensional analysis:** dimensionless.
- **Assumptions:** particle scatters back and forth across shock.
- **Derivation sketch:** energy gain from converging scattering centers.
- **Interpretation:** repeated crossings produce power-law spectrum.
- **Validity:** test-particle, nonrelativistic shock.
- **Applications:** supernova remnants, AGN jets, GRBs.
- **Worked example:** $v_{\rm sh}=10^4\,\mathrm{km\,s^{-1}}$ gives fractional gain $\sim4\times10^{-4}$ per cycle.
- **Extensions:** relativistic shocks have larger gains.
- **Limitations:** nonlinear feedback and escape alter spectrum.
- **References:** Bell (1978); Blandford & Eichler (1987).

### EQ-GW-013 — Hillas criterion

- **Class/status:** ORDER-OF-MAGNITUDE criterion.
- **Expression:**
  \[
  E_{\max}\sim ZeB L\beta c
  \quad\text{or}\quad
  E_{\max}[\mathrm{GeV}]\sim Z\,B[\mu\mathrm{G}]\,L[\mathrm{pc}]
  \]
  for ultrarelativistic particles.
- **Symbols and units:** $E_{\max}$ [J or eV]; $Z$ charge number; $B$ [T]; $L$ [m].
- **Dimensional analysis:** eV.
- **Assumptions:** particle remains confined within accelerator of size $L$ and field $B$.
- **Derivation sketch:** require gyroradius smaller than system size.
- **Interpretation:** maximum energy set by magnetic confinement.
- **Validity:** order-of-magnitude.
- **Applications:** cosmic-ray sources, UHECR origin.
- **Worked example:** $B=10\,\mu\mathrm{G}$, $L=10\,\mathrm{pc}$ gives $E_{\max}\sim10^{14}\,\mathrm{eV}$ for protons.
- **Extensions:** relativistic and shear acceleration.
- **Limitations:** losses and escape reduce achievable energy.
- **References:** Hillas (1984); Blasi (2013).

### EQ-GW-014 — Shock acceleration spectral index

- **Class/status:** APPROXIMATION for test-particle DSA.
- **Expression:**
  \[
  \frac{dN}{dE}\propto E^{-p},
  \qquad
  p=\frac{r+2}{r-1},
  \]
  where $r$ is compression ratio; strong shock $r=4$ gives $p=2$.
- **Symbols and units:** $p$ dimensionless spectral index.
- **Dimensional analysis:** dimensionless.
- **Assumptions:** isotropic diffusion, planar shock, test particles.
- **Derivation sketch:** balance upstream/downstream residence probabilities.
- **Interpretation:** predicts universal $E^{-2}$ spectrum for strong shocks.
- **Validity:** nonrelativistic strong shocks.
- **Applications:** cosmic rays, gamma-ray emission.
- **Worked example:** $r=4$ gives $p=2$, matching observed CR source spectrum.
- **Extensions:** nonlinear and relativistic shocks modify index.
- **Limitations:** escape and losses steepen observed spectrum.
- **References:** Bell (1978); Blandford & Eichler (1987).

### EQ-GW-015 — Neutrino–nucleon cross section

- **Class/status:** APPROXIMATION/empirical scaling.
- **Expression:**
  \[
  \sigma_{\nu N}\sim10^{-38}\left(\frac{E_\nu}{\mathrm{GeV}}\right)\,\mathrm{cm^{2}}
  \]
  for charged-current interactions at GeV energies.
- **Symbols and units:** $\sigma$ [cm$^2$]; $E_\nu$ [GeV].
- **Dimensional analysis:** area.
- **Assumptions:** deep-inelastic scattering regime.
- **Derivation sketch:** neutrino–quark cross section grows linearly with energy.
- **Interpretation:** tiny cross section requires huge target masses.
- **Validity:** order-of-magnitude; exact values from PDFs.
- **Applications:** IceCube, Super-Kamiokande, neutrino astronomy.
- **Worked example:** $E_\nu=1\,\mathrm{TeV}$ gives $\sigma\sim10^{-35}\,\mathrm{cm^2}$.
- **Extensions:** neutral current, resonances, earth absorption.
- **Limitations:** nuclear effects and energy-dependent corrections.
- **References:** Formaggio & Zeller (2012); IceCube Collaboration papers.

### EQ-GW-016 — Neutrino interaction probability

- **Class/status:** EXACT_LAW for attenuation.
- **Expression:**
  \[
  P_{\rm int}=1-e^{-\tau_\nu},
  \qquad
  \tau_\nu=N_A\sigma_{\nu N}X,
  \]
  where $X$ is column depth [g cm$^{-2}$].
- **Symbols and units:** $\tau_\nu$ dimensionless; $X$ [g cm$^{-2}$].
- **Dimensional analysis:** dimensionless.
- **Assumptions:** uniform column depth, no regeneration.
- **Derivation sketch:** Beer–Lambert attenuation.
- **Interpretation:** probability neutrino interacts before exit.
- **Validity:** thin or thick targets.
- **Applications:** Earth-skimming neutrinos, astrophysical neutrinos.
- **Worked example:** for $\sigma_{\nu N}=10^{-35}\,\mathrm{cm^2}$ at $1\,\mathrm{TeV}$ and an Earth column $X\sim10^{9}\,\mathrm{g\,cm^{-2}}$, $\tau_\nu\sim N_A\sigma X\sim6\times10^{23}(10^{-35})(10^9)=6\times10^{-3}$, so TeV neutrinos mostly traverse Earth; PeV neutrinos with $\sigma\sim10^{-32}\,\mathrm{cm^2}$ are strongly attenuated.
- **Extensions:** tau neutrino regeneration.
- **Limitations:** energy-dependent cross section and Earth density profile.
- **References:** Formaggio & Zeller (2012).

### EQ-GW-017 — Gamma–gamma pair-production threshold

- **Class/status:** EXACT_LAW from kinematics.
- **Expression:**
  \[
  E_\gamma E_{\rm target}\ge\frac{(m_ec^{2})^{2}}{1-\cos\theta},
  \]
  for head-on $\theta=\pi$ threshold is $E_\gamma E_{\rm target}\ge(m_ec^{2})^{2}\simeq(0.511\,\mathrm{MeV})^{2}$.
- **Symbols and units:** energies [eV or J].
- **Dimensional analysis:** energy squared.
- **Assumptions:** photon–photon collision, electron–positron pair production.
- **Derivation sketch:** conserve energy and momentum for $\gamma\gamma\to e^+e^-$.
- **Interpretation:** high-energy gamma rays attenuate on low-energy photon fields.
- **Validity:** exact threshold; cross section peaks near threshold.
- **Applications:** EBL attenuation, AGN spectra, GRB opacity.
- **Worked example:** 1 TeV gamma ray on CMB photon $\epsilon\sim6\times10^{-4}\,\mathrm{eV}$ gives $E_\gamma\epsilon=6\times10^{8}\,\mathrm{eV^2}$, far below $(5.11\times10^5)^2=2.6\times10^{11}\,\mathrm{eV^2}$, so CMB cannot absorb TeV photons; IR photons can.
- **Extensions:** triple-photon and magnetic pair production.
- **Limitations:** requires target photon field.
- **References:** Gould & Schrédér (1967); Longair (2011).

### EQ-GW-018 — Gamma–gamma optical depth

- **Class/status:** EXACT_LAW/definition for attenuation.
- **Expression:**
  \[
  \tau_{\gamma\gamma}(E_\gamma)=\int n(\epsilon)\,
  \sigma_{\gamma\gamma}(E_\gamma,\epsilon,\theta)\,dl\,d\epsilon\,d\Omega,
  \qquad
  I_\gamma=I_\gamma^0e^{-\tau_{\gamma\gamma}}.
  \]
- **Symbols and units:** $\tau$ dimensionless; $n(\epsilon)$ photon number density [m$^{-3}$ eV$^{-1}$].
- **Dimensional analysis:** dimensionless.
- **Assumptions:** isotropic or specified photon field.
- **Derivation sketch:** integrate pair-production cross section over target photons and path.
- **Interpretation:** determines transparency of universe to gamma rays.
- **Validity:** depends on EBL model.
- **Applications:** TeV astronomy, EBL studies.
- **Worked example:** $\tau_{\gamma\gamma}\sim1$ at $E_\gamma\sim10$–$100\,\mathrm{TeV}$ for $z\sim0.1$–$1$.
- **Extensions:** anisotropic EBL and internal source fields.
- **Limitations:** EBL uncertain at high redshift.
- **References:** Franceschini et al. (2008); Finke et al. (2022).

### EQ-GW-019 — Bethe–Bloch stopping power

- **Class/status:** APPROXIMATION for heavy charged particles.
- **Expression:**
  \[
  -\frac{dE}{dx}\propto\frac{Z^{2}}{\beta^{2}}
  \left[\ln\left(\frac{2m_ec^{2}\beta^{2}\gamma^{2}}{I}\right)-\beta^{2}\right],
  \]
  where $I$ is mean excitation energy.
- **Symbols and units:** $-dE/dx$ [J m$^{-1}$ or MeV cm$^{-1}$]; $\beta=v/c$; $Z$ projectile charge.
- **Dimensional analysis:** energy per length.
- **Assumptions:** heavy particle, $\beta$ not too small, material properties known.
- **Derivation sketch:** integrate Coulomb interactions with atomic electrons.
- **Interpretation:** minimum ionizing particles lose energy slowly; stopping rises at low $\beta$.
- **Validity:** standard cosmic-ray and detector physics.
- **Applications:** cosmic-ray propagation, radiation detection.
- **Worked example:** minimum ionizing particle loses $\sim2\,\mathrm{MeV\,cm^{-1}}$ in rock.
- **Extensions:** density-effect corrections, heavy-ion stopping.
- **Limitations:** requires material constants.
- **References:** Leo, *Techniques for Nuclear and Particle Physics Experiments* (1994).

### EQ-GW-020 — Cherenkov angle

- **Class/status:** EXACT_LAW in medium.
- **Expression:**
  \[
  \cos\theta_C=\frac{1}{n\beta},
  \qquad \beta>1/n .
  \]
- **Symbols and units:** $\theta_C$ angle; $n$ refractive index.
- **Dimensional analysis:** dimensionless.
- **Assumptions:** uniform medium, constant $n$.
- **Derivation sketch:** constructive interference of emitted wavefronts.
- **Interpretation:** threshold for Cherenkov radiation; used for particle ID and neutrino detection.
- **Validity:** optical frequencies; dispersion modifies exact angle.
- **Applications:** IceCube, Super-Kamiokande, atmospheric Cherenkov telescopes.
- **Worked example:** $n=1.31$ water gives $\theta_C\sim42^\circ$ for $\beta\approx1$.
- **Extensions:** frequency-dependent $n$.
- **Limitations:** only for charged particles faster than light in medium.
- **References:** Jelley, *Cherenkov Radiation and its Applications* (1958).

### EQ-GW-021 — GZK threshold

- **Class/status:** APPROXIMATION/theoretical cutoff.
- **Expression:**
  \[
  E_{\rm GZK}\sim\frac{(m_pc^{2})(m_\pi c^{2})}{\epsilon_{\rm CMB}}
  \sim10^{20}\,\mathrm{eV}
  \]
  for protons interacting with CMB photons to produce pions.
- **Symbols and units:** $E_{\rm GZK}$ [eV]; $\epsilon_{\rm CMB}$ photon energy [eV].
- **Dimensional analysis:** eV.
- **Assumptions:** isotropic CMB, photopion production threshold.
- **Derivation sketch:** apply gamma-gamma-like threshold with baryon resonance.
- **Interpretation:** ultra-high-energy cosmic rays above $\sim50\,\mathrm{EeV}$ lose energy rapidly.
- **Validity:** approximate; exact threshold depends on photon energy distribution.
- **Applications:** UHECR propagation, Pierre Auger Observatory.
- **Worked example:** CMB photon $\epsilon\sim6\times10^{-4}\,\mathrm{eV}$ gives threshold $E_p\sim m_pc^2m_\pi c^2/\epsilon\sim2\times10^{20}\,\mathrm{eV}\sim200\,\mathrm{EeV}$ for the $\Delta$ resonance.
- **Extensions:** heavy nuclei have lower thresholds per nucleon.
- **Limitations:** source spectrum and propagation details matter.
- **References:** Greisen (1966); Zatsepin & Kuzmin (1966).

### EQ-GW-022 — Inverse Compton energy loss

- **Class/status:** APPROXIMATION in Thomson regime.
- **Expression:**
  \[
  -\frac{dE}{dt}=\frac{4}{3}\sigma_TcU_{\rm rad}\gamma^{2}
  \]
  for isotropic photon field energy density $U_{\rm rad}$.
- **Symbols and units:** $E$ electron energy [J]; $U_{\rm rad}$ [J m$^{-3}$].
- **Dimensional analysis:** W.
- **Assumptions:** ultrarelativistic electron, Thomson regime.
- **Derivation sketch:** relativistic inverse Compton scattering power.
- **Interpretation:** electrons cool rapidly in radiation fields.
- **Validity:** $h\nu'\ll m_ec^2$.
- **Applications:** AGN coronae, galaxy clusters, GRB afterglows.
- **Worked example:** CMB $U_{\rm rad}=4.2\times10^{-14}\,\mathrm{J\,m^{-3}}$, $\gamma=10^3$ gives $-dE/dt\sim10^{-20}\,\mathrm{W}$, cooling time $E/P\sim$ Myr.
- **Extensions:** synchrotron self-Compton and Klein–Nishina regime.
- **Limitations:** breaks down at extreme energies.
- **References:** Blumenthal & Gould (1970).

## 9. Expanded equation coverage

### 9.1 Planetary science and atmospheric extensions

### EQ-PA-021 — Dry static energy

- **Class/status:** DEFINITION/EXACT_LAW for adiabatic parcel motion.
- **Expression:**
  \[
  s=c_pT+gz,
  \qquad
  \frac{Ds}{Dt}=0
  \]
  for an adiabatic hydrostatic parcel.
- **Symbols and units:** $s$ dry static energy per unit mass [J kg$^{-1}$ = m$^2$ s$^{-2}$]; $c_p$ specific heat at constant pressure [J kg$^{-1}$ K$^{-1}$]; $T$ temperature [K]; $g$ gravity [m s$^{-2}$]; $z$ height [m].
- **Dimensional analysis:** $c_pT$ and $gz$ are both m$^2$ s$^{-2}$.
- **Assumptions:** no latent heating, radiation, or friction; parcel follows hydrostatic balance.
- **Derivation sketch:** combine the first law for an ideal gas with hydrostatic equilibrium $dp/dz=-\rho g$.
- **Interpretation:** enthalpy and gravitational potential energy trade off along an adiabat.
- **Validity:** unsaturated adiabatic flow on timescales shorter than radiative or turbulent mixing.
- **Applications:** atmospheric soundings, convection, boundary-layer thermodynamics.
- **Worked example:** for an adiabatic Earth-like parcel with $T_0=288\,\mathrm{K}$ and $g=9.8\,\mathrm{m\,s^{-2}}$, at $z=10\,\mathrm{km}$ the temperature is $T=T_0-gz/c_p\simeq190\,\mathrm{K}$, giving $s=c_pT+gz\simeq2.89\times10^5\,\mathrm{J\,kg^{-1}}$, conserved to rounding.
- **Extensions:** moist static energy adds latent terms; potential-temperature form removes constant-$g$ ambiguity.
- **Limitations:** fails in saturated, radiative, or strongly turbulent regions without source terms.
- **References:** Holton & Hakim, *An Introduction to Dynamic Meteorology* (2012); Catling & Kasting (2017).

### EQ-PA-022 — Moist adiabatic lapse rate

- **Class/status:** APPROXIMATION for reversible saturated ascent.
- **Expression:**
  \[
  \Gamma_m=\frac{g}{c_p}
  \frac{1+L_vr_s/(R_dT)}
  {1+\epsilon L_v^2r_s/(c_pR_dT^2)},
  \qquad \epsilon=R_d/R_v .
  \]
- **Symbols and units:** $\Gamma_m=-dT/dz$ [K m$^{-1}$]; $L_v$ latent heat of vaporization [J kg$^{-1}$]; $r_s$ saturation mixing ratio [kg kg$^{-1}$]; $R_d,R_v$ gas constants [J kg$^{-1}$ K$^{-1}$].
- **Dimensional analysis:** numerator and denominator are dimensionless ratios; $g/c_p$ has units K m$^{-1}$.
- **Assumptions:** saturated reversible ascent, hydrostatic balance, ideal gas, condensate retained or pseudo-adiabatic limit.
- **Derivation sketch:** impose conservation of equivalent potential temperature and saturation adjustment in the first law.
- **Interpretation:** latent heat released by condensation reduces the temperature decrease with height.
- **Validity:** clouds and saturated tropospheres; ice phases require a separate latent heat.
- **Applications:** convective cloud models, planetary climate profiles, moist convection.
- **Worked example:** Earth tropics at $T=300\,\mathrm{K}$, $r_s\simeq0.022\,\mathrm{kg\,kg^{-1}}$ give $\Gamma_m\simeq0.0045\,\mathrm{K\,m^{-1}}$, about half the dry value $g/c_p\simeq0.0098\,\mathrm{K\,m^{-1}}$.
- **Extensions:** ice saturation, entrainment, and kinetic limitations to condensation.
- **Limitations:** pseudoadiabatic and reversible limits differ when condensate loading matters.
- **References:** Emanuel, *Atmospheric Convection* (1994); Pierrehumbert (2010).

### EQ-PA-023 — Convective available potential energy

- **Class/status:** MODEL/diagnostic integral.
- **Expression:**
  \[
  \mathrm{CAPE}=\int_{z_{\rm LFC}}^{z_{\rm EL}}
  g\frac{T_{v,p}-T_{v,e}}{T_{v,e}}\,dz ,
  \]
  where $T_{v,p}$ and $T_{v,e}$ are parcel and environmental virtual temperatures.
- **Symbols and units:** CAPE [J kg$^{-1}$]; $z_{\rm LFC}$ level of free convection [m]; $z_{\rm EL}$ equilibrium level [m].
- **Dimensional analysis:** $g\,dz$ is m$^2$ s$^{-2}$.
- **Assumptions:** parcel ascends reversibly and hydrostatically; positive area denotes instability.
- **Derivation sketch:** integrate buoyant acceleration of a rising parcel between its free-convection and equilibrium levels.
- **Interpretation:** larger CAPE means stronger convective updraft potential.
- **Validity:** useful diagnostic for convective storms, not a prediction of realized updraft speed.
- **Applications:** severe-weather forecasting, exoplanet cloud modeling, giant-planet storms.
- **Worked example:** mean virtual-temperature excess $2\,\mathrm{K}$ over $T_v=280\,\mathrm{K}$ and depth $5\,\mathrm{km}$ gives $\mathrm{CAPE}\simeq9.8(2/280)(5000)=350\,\mathrm{J\,kg^{-1}}$, a moderate value.
- **Extensions:** convective inhibition, entrainment, and kinetic energy of the updraft.
- **Limitations:** parcel choice and entrainment make CAPE sensitive to assumptions.
- **References:** Emanuel (1994); Houze, *Cloud Dynamics* (2014).

### EQ-PA-024 — Clausius–Clapeyron saturation vapor pressure

- **Class/status:** APPROXIMATION for a pure condensable component.
- **Expression:**
  \[
  e_s(T)=e_{s0}\exp\left[-\frac{L_v}{R_v}
  \left(\frac1T-\frac1{T_0}\right)\right] .
  \]
- **Symbols and units:** $e_s$ saturation vapor pressure [Pa]; $e_{s0}$ reference pressure [Pa]; $L_v$ [J kg$^{-1}$]; $R_v$ vapor gas constant [J kg$^{-1}$ K$^{-1}$].
- **Dimensional analysis:** exponent is dimensionless because $L_v/R_v$ has units K.
- **Assumptions:** ideal vapor, constant latent heat over the interval, single condensable species.
- **Derivation sketch:** equate chemical potentials of vapor and condensed phases and integrate $d\ln e_s/dT=L_v/(R_vT^2)$.
- **Interpretation:** saturation vapor pressure rises steeply with temperature, controlling clouds and greenhouse gases.
- **Validity:** below critical point; strong near the critical temperature of the species.
- **Applications:** cloud formation, runaway greenhouse, icy-body atmospheres, exoplanet spectra.
- **Worked example:** water at $T=300\,\mathrm{K}$ has $e_s\simeq3.5\,\mathrm{kPa}$; a 10% temperature increase can raise it by roughly a factor of two because $L_v/(R_vT^2)\sim0.066\,\mathrm{K^{-1}}$.
- **Extensions:** mixture thermodynamics, nonideal gases, and temperature-dependent latent heat.
- **Limitations:** real atmospheres require activity coefficients and multicomponent formulations.
- **References:** Pierrehumbert (2010); Catling & Kasting (2017).

### EQ-PA-025 — Isothermal Parker wind equation

- **Class/status:** MODEL/APPROXIMATION for a transonic hydrodynamic wind.
- **Expression:**
  \[
  \left(v-\frac{c_s^2}{v}\right)\frac{dv}{dr}
  =\frac{2c_s^2}{r}-\frac{GM}{r^2},
  \qquad c_s^2=\frac{k_BT}{\mu m_u}.
  \]
- **Symbols and units:** $v$ radial velocity [m s$^{-1}$]; $c_s$ isothermal sound speed [m s$^{-1}$]; $M$ planet mass [kg]; $\mu$ mean molecular weight.
- **Dimensional analysis:** both sides reduce to acceleration [m s$^{-2}$].
- **Assumptions:** spherical steady isothermal outflow, ideal gas, no rotation or magnetic forces.
- **Derivation sketch:** combine mass continuity, momentum conservation, and an isothermal equation of state.
- **Interpretation:** solutions pass through a sonic point where gravity and pressure gradients balance.
- **Validity:** hydrodynamic escape regimes; collisionless exospheres need kinetic theory.
- **Applications:** atmospheric escape from planets, moons, and exoplanets.
- **Worked example:** Earth-like $c_s\sim1\,\mathrm{km\,s^{-1}}$ and escape speed $\sim11\,\mathrm{km\,s^{-1}}$ place the sonic point near several planetary radii, but molecular escape is usually collisionless rather than a Parker wind.
- **Extensions:** polytropic winds, rotation, magnetic confinement, and radiation pressure.
- **Limitations:** isothermal assumption and spherical symmetry are idealizations.
- **References:** Parker (1958); Lamers & Cassinelli, *Introduction to Stellar Winds* (1999).

### EQ-PA-026 — Magnetopause standoff distance

- **Class/status:** MODEL pressure-balance estimate.
- **Expression:**
  \[
  r_{\rm mp}\simeq
  \left[\frac{B_p^2R_p^6}{2\mu_0P_{\rm dyn}}\right]^{1/6},
  \qquad P_{\rm dyn}=\rho_{\rm sw}v_{\rm sw}^2 .
  \]
- **Symbols and units:** $r_{\rm mp}$ distance from planetary center [m]; $B_p$ equatorial dipole field at $R_p$ [T]; $P_{\rm dyn}$ solar-wind ram pressure [Pa].
- **Dimensional analysis:** $B^2/(\mu_0P)$ is dimensionless, so the prefactor has units of length.
- **Assumptions:** dipolar field, subsolar point, ram pressure dominates thermal and magnetic pressure.
- **Derivation sketch:** equate planetary magnetic pressure at the subsolar point to incident dynamic pressure.
- **Interpretation:** stronger planetary fields and weaker winds move the magnetopause outward.
- **Validity:** order-of-magnitude estimate; real magnetopauses are asymmetric and time-variable.
- **Applications:** planetary magnetospheres, space weather, exoplanet magnetic-field inference.
- **Worked example:** $B_p=3\times10^{-5}\,\mathrm{T}$, $R_p=6.37\times10^6\,\mathrm{m}$, and $P_{\rm dyn}=2\times10^{-9}\,\mathrm{Pa}$ give $r_{\rm mp}\simeq4.8\times10^7\,\mathrm{m}\simeq7.5R_\oplus$, the right order for Earth's dayside magnetopause.
- **Extensions:** obliquity, multipoles, plasma sheet, and corotation effects.
- **Limitations:** ignores reconnection, magnetospheric currents, and detailed IMF geometry.
- **References:** Kivelson & Russell, *Introduction to Space Physics* (1995); Walker, *Magnetohydrodynamics of the Magnetosphere* (2005).

### EQ-PA-027 — Brunt–Väisälä frequency

- **Class/status:** EXACT_LAW/APPROXIMATION for small vertical displacements.
- **Expression:**
  \[
  N^2=\frac{g}{\theta}\frac{d\theta}{dz},
  \qquad \theta=T\left(\frac{p_0}{p}\right)^{R_d/c_p} .
  \]
- **Symbols and units:** $N$ buoyancy frequency [s$^{-1}$]; $\theta$ potential temperature [K].
- **Dimensional analysis:** $(m\,s^{-2}/K)(K/m)=s^{-2}$.
- **Assumptions:** hydrostatic, adiabatic displacement, no latent heating.
- **Derivation sketch:** a displaced parcel restores itself when its density differs from the environment; the restoring acceleration divided by displacement gives $N^2$.
- **Interpretation:** $N^2>0$ stable stratification, $N^2<0$ convective instability.
- **Validity:** unsaturated regions; moisture modifies the effective stability criterion.
- **Applications:** atmospheric gravity waves, planetary boundary layers, interior seismology analogies.
- **Worked example:** Earth tropospheric $d\theta/dz\simeq3\,\mathrm{K\,km^{-1}}$, $\theta=300\,\mathrm{K}$, $g=9.8\,\mathrm{m\,s^{-2}}$ gives $N^2\simeq9.8(3/300000)=9.8\times10^{-5}\,\mathrm{s^{-2}}$ and $N\simeq0.01\,\mathrm{s^{-1}}$ (period $\sim10$ min).
- **Extensions:** moist Brunt frequency and compositional stratification in interiors.
- **Limitations:** finite-amplitude convection and entrainment are outside linear theory.
- **References:** Holton & Hakim (2012); Vallis, *Atmospheric and Oceanic Fluid Dynamics* (2017).

### EQ-PA-028 — Geostrophic and thermal-wind balance

- **Class/status:** APPROXIMATION for large-scale horizontal flow.
- **Expression:**
  \[
  f\,\mathbf k\times\mathbf v_g=-\nabla_h\Phi,
  \qquad
  \frac{\partial\mathbf v_g}{\partial\ln p}
  =-\frac{R_d}{f}\,\mathbf k\times\nabla_hT .
  \]
- **Symbols and units:** $f=2\Omega\sin\phi$ Coriolis parameter [s$^{-1}$]; $\mathbf v_g$ geostrophic velocity [m s$^{-1}$]; $\Phi$ geopotential [m$^2$ s$^{-2}$]; $p$ pressure [Pa].
- **Dimensional analysis:** acceleration balance in the horizontal momentum equation.
- **Assumptions:** steady slowly varying flow, negligible friction, horizontal pressure gradients.
- **Derivation sketch:** neglect acceleration and friction in rotating-frame momentum equations; differentiate with respect to pressure to obtain thermal wind.
- **Interpretation:** horizontal pressure gradients are balanced by Coriolis deflection; vertical wind shear follows horizontal temperature gradients.
- **Validity:** synoptic scales on rapidly rotating planets; fails near equator and in strong convection.
- **Applications:** weather systems, giant-planet jets, exoplanet atmospheric circulation.
- **Worked example:** Earth midlatitude $f\sim10^{-4}\,\mathrm{s^{-1}}$, $\nabla_h\Phi\sim10^{-5}\,\mathrm{m\,s^{-2}}$ gives $v_g\sim10\,\mathrm{m\,s^{-1}}$.
- **Extensions:** ageostrophic flow, friction, and shallow-water potential vorticity.
- **Limitations:** does not describe small-scale or strongly nonlinear storms.
- **References:** Holton & Hakim (2012); Vallis (2017).

### EQ-PA-029 — Virtual temperature

- **Class/status:** APPROXIMATION for moist ideal-gas mixtures.
- **Expression:**
  \[
  T_v=T\left(1+\frac{R_v}{R_d}q_v-\sum_j q_j\right)
  \simeq T\left(1+0.608q_v\right)
  \]
  when only water vapor is retained among condensates.
- **Symbols and units:** $T_v$ virtual temperature [K]; $q_v$ water-vapor specific humidity [kg kg$^{-1}$]; $q_j$ condensate/load mixing ratios [kg kg$^{-1}$].
- **Dimensional analysis:** dimensionless corrections multiply temperature.
- **Assumptions:** ideal gas mixture, trace condensates, hydrostatic approximation.
- **Derivation sketch:** replace the moist mixture density by that of dry air at an adjusted temperature.
- **Interpretation:** humid air is less dense than dry air at the same $T,p$, so buoyancy must use $T_v$.
- **Validity:** standard tropospheric meteorology; nonideal gases need corrections.
- **Applications:** convection, cloud buoyancy, planetary climate models.
- **Worked example:** $T=300\,\mathrm{K}$, $q_v=0.02$ gives $T_v=300(1+0.0122)=303.7\,\mathrm{K}$, a $3.7\,\mathrm{K}$ buoyancy-relevant increase.
- **Extensions:** multiple condensables and nonhydrostatic density calculations.
- **Limitations:** neglects aerosol loading and nonideal equation-of-state effects.
- **References:** Pierrehumbert (2010); Catling & Kasting (2017).

### 9.2 Gravitational-wave waveform and parameter equations

### EQ-GW-023 — GW frequency and binary separation

- **Class/status:** APPROXIMATION for a quasi-circular binary.
- **Expression:**
  \[
  f_{\rm GW}=2f_{\rm orb}=\frac{1}{\pi}
  \sqrt{\frac{GM}{a^3}},
  \qquad
  a=\left(\frac{GM}{(\pi f_{\rm GW})^2}\right)^{1/3}.
  \]
- **Symbols and units:** $f_{\rm GW}$ GW frequency [Hz]; $a$ orbital separation [m]; $M=m_1+m_2$ [kg].
- **Dimensional analysis:** $GM/a^3$ has units s$^{-2}$, so its square root is Hz.
- **Assumptions:** Newtonian circular orbit, dominant quadrupole radiation.
- **Derivation sketch:** Kepler's third law gives orbital frequency; quadrupole radiation is emitted predominantly at twice the orbital frequency.
- **Interpretation:** observed frequency maps to orbital separation and total mass in the Newtonian regime.
- **Validity:** early inspiral; relativistic corrections and eccentricity modify the relation.
- **Applications:** waveform construction, event interpretation, detector band estimates.
- **Worked example:** two $1.4\,M_\odot$ objects at $a=100\,\mathrm{km}$ have $M=2.8\,M_\odot$, giving $f_{\rm GW}\simeq\pi^{-1}\sqrt{GM/a^3}\simeq194\,\mathrm{Hz}$.
- **Extensions:** eccentricity harmonics and post-Newtonian frequency corrections.
- **Limitations:** merger/ringdown require numerical-relativity waveforms.
- **References:** Maggiore (2008); Cutler & Flanagan (1994).

### EQ-GW-024 — Symmetric mass ratio

- **Class/status:** DEFINITION used in waveform expansions.
- **Expression:**
  \[
  \eta=\frac{m_1m_2}{M^2},
  \qquad 0<\eta\le\frac14,
  \]
  with equality for equal masses.
- **Symbols and units:** $\eta$ dimensionless; $m_1,m_2,M$ [kg].
- **Dimensional analysis:** kg$^2$/kg$^2$ is dimensionless.
- **Assumptions:** two-body binary description.
- **Derivation sketch:** normalized product of masses; controls deviation from the equal-mass limit in multipole expansions.
- **Interpretation:** unequal masses introduce stronger higher multipoles and spin-precession signatures.
- **Validity:** general binary parameterization.
- **Applications:** waveform templates, parameter estimation, population studies.
- **Worked example:** $m_1=1.4\,M_\odot$, $m_2=1.2\,M_\odot$ give $\eta=1.68/(2.6)^2=0.248$.
- **Extensions:** spin and eccentricity add independent parameters.
- **Limitations:** does not encode spins, eccentricity, or environmental effects.
- **References:** Blanchet (2014), Living Reviews in Relativity; Maggiore (2008).

### EQ-GW-025 — Effective inspiral spin

- **Class/status:** DEFINITION/leading waveform parameter.
- **Expression:**
  \[
  \chi_{\rm eff}=\frac{m_1\chi_1+m_2\chi_2}{M},
  \qquad
  \chi_i=\frac{c|\mathbf S_i|}{Gm_i^2}.
  \]
- **Symbols and units:** $\chi_{\rm eff},\chi_i$ dimensionless spin parameters; $\mathbf S_i$ angular momentum [kg m$^2$ s$^{-1}$].
- **Dimensional analysis:** $(Gm_i^2)/(c)$ has units of angular momentum.
- **Assumptions:** aligned-spin approximation at leading order; general precession uses a vector effective spin.
- **Derivation sketch:** mass-weighted projection of component spins along orbital angular momentum controls leading spin-orbit phase terms.
- **Interpretation:** positive values correspond to spins aligned with orbital angular momentum.
- **Validity:** dominant aligned-spin parameter; precessing systems require additional parameters.
- **Applications:** compact-binary parameter estimation, neutron-star equation-of-state constraints.
- **Worked example:** $m_1\chi_1=1.4(0.1)=0.14M_\odot$ and $m_2\chi_2=1.2(-0.05)=-0.06M_\odot$ give $\chi_{\rm eff}=0.08/2.6=0.031$.
- **Extensions:** precessing waveform families and higher-order spin terms.
- **Limitations:** one scalar cannot describe generic misaligned spins.
- **References:** Ajith et al. (2011); Blanchet (2014).

### EQ-GW-026 — Dimensionless tidal deformability

- **Class/status:** MODEL-dependent compact-object parameter.
- **Expression:**
  \[
  \Lambda=\frac{2}{3}k_2
  \left(\frac{c^2R}{GM}\right)^5,
  \qquad
  \tilde\Lambda=\frac{16}{13}
  \frac{(m_1+12m_2)m_1^4\Lambda_1+(m_2+12m_1)m_2^4\Lambda_2}
  {(m_1+m_2)^5}.
  \]
- **Symbols and units:** $k_2$ dimensionless Love number; $R$ stellar radius [m]; $\tilde\Lambda$ binary tidal parameter.
- **Dimensional analysis:** compactness to the fifth power times a dimensionless Love number is dimensionless.
- **Assumptions:** adiabatic tidal response and linear perturbation theory.
- **Derivation sketch:** relate quadrupolar deformation to external tidal field and combine component parameters with waveform sensitivity weights.
- **Interpretation:** larger $\Lambda$ means a more deformable star and stronger finite-size phase effects.
- **Validity:** neutron-star inspirals before merger; black holes have $\Lambda=0$ in GR.
- **Applications:** neutron-star equation-of-state inference from GW170817-like events.
- **Worked example:** $k_2=0.1$, $R=12\,\mathrm{km}$, $M=1.4\,M_\odot$ gives compactness $GM/(Rc²)\simeq0.172$ and $\Lambda\simeq(2/3)(0.1)(1/0.172)^5\simeq440$.
- **Extensions:** rotational and dynamical-tide corrections.
- **Limitations:** depends on stellar radius, equation of state, and relativistic Love-number definition.
- **References:** Hinderer (2008); Flanagan & Hinderer (2008); LIGO/Virgo GW170817 results.

### EQ-GW-027 — Post-Newtonian expansion parameter

- **Class/status:** APPROXIMATION defining PN order.
- **Expression:**
  \[
  \epsilon=\frac{v}{c}
  =\left(\frac{\pi GMf_{\rm GW}}{c^3}\right)^{1/3}
  \]
  for a circular binary at GW frequency $f_{\rm GW}$.
- **Symbols and units:** $\epsilon$ dimensionless velocity parameter; $f_{\rm GW}$ [Hz]; $M=m_1+m_2$ total mass [kg].
- **Dimensional analysis:** $GMf/c^3$ is dimensionless.
- **Assumptions:** circular orbit and leading-order Keplerian relation.
- **Derivation sketch:** equate orbital speed from Kepler's law to the GW frequency.
- **Interpretation:** powers of $\epsilon$ organize relativistic waveform corrections.
- **Validity:** early-to-mid inspiral where $\epsilon\ll1$.
- **Applications:** waveform approximants, systematic-error estimates, domain-of-validity checks.
- **Worked example:** for a $2.8\,M_\odot$ equal-mass binary at $f_{\rm GW}=100\,\mathrm{Hz}$, $\epsilon\sim(\pi GMf_{\rm GW}/c^3)^{1/3}\sim0.16$.
- **Extensions:** eccentric and spin-dependent PN orders.
- **Limitations:** breaks down as $\epsilon\to1$ near merger.
- **References:** Blanchet (2014); Maggiore (2008).

### EQ-GW-028 — Leading stationary-phase GW phase

- **Class/status:** APPROXIMATION to leading PN order.
- **Expression:**
  \[
  \Psi(f)=2\pi ft_c-\phi_c-\frac{\pi}{4}
  +\frac{3}{128}\left(\frac{\pi G\mathcal M f}{c^3}\right)^{-5/3}
  \left[1+\mathcal O(\epsilon^2)\right] .
  \]
- **Symbols and units:** $\Psi$ phase [rad]; $t_c,\phi_c$ coalescence time and phase; $\mathcal M$ chirp mass [kg].
- **Dimensional analysis:** dimensionless phase.
- **Assumptions:** stationary-phase approximation, circular inspiral, frequency-domain waveform.
- **Derivation sketch:** Fourier transform the quadrupole waveform; the rapidly chirping phase is dominated by stationary points.
- **Interpretation:** the negative-power term produces the characteristic frequency sweep.
- **Validity:** inspiral frequencies well below merger.
- **Applications:** matched filtering and Bayesian parameter estimation.
- **Worked example:** at $f=30\,\mathrm{Hz}$ and $\mathcal M=1.22\,M_\odot$, the leading phase term is of order $10^4$ radians, setting the template's accumulated phase.
- **Extensions:** higher PN, spin, tidal, and eccentric phase corrections.
- **Limitations:** requires replacement by numerical-relativity templates near merger.
- **References:** Cutler & Flanagan (1994); Sathyaprakash & Schutz (2009).

### EQ-GW-029 — Matched-filter signal-to-noise ratio

- **Class/status:** EXACT_LAW for Gaussian stationary noise.
- **Expression:**
  \[
  \rho^2=4\int_0^\infty
  \frac{|\tilde h(f)|^2}{S_n(f)}\,df,
  \]
  where $\tilde h$ is the Fourier-domain strain and $S_n$ the one-sided noise power spectral density.
- **Symbols and units:** $\rho$ dimensionless SNR; $S_n$ [Hz$^{-1}$] or strain$^2$ Hz$^{-1}$ depending on convention.
- **Dimensional analysis:** $|\tilde h|^2/S_n$ is dimensionless per frequency integrated over Hz.
- **Assumptions:** stationary Gaussian detector noise, known template.
- **Derivation sketch:** likelihood ratio for a known signal in Gaussian noise reduces to an inner product weighted by noise.
- **Interpretation:** larger template amplitude or lower noise increases detectability.
- **Validity:** idealized detector characterization; real searches include nonstationarity and calibration uncertainty.
- **Applications:** detection thresholds, survey forecasts, template-bank design.
- **Worked example:** a template with $|\tilde h|^2/S_n$ integrated over effective bandwidth $10\,\mathrm{Hz}$ at average value $10^{-3}\,\mathrm{Hz^{-1}}$ gives $\rho^2\sim4(10)(10^{-3})=0.04$, too small; realistic events need $\rho\gtrsim8$.
- **Extensions:** multi-detector network SNR and Bayesian evidence.
- **Limitations:** assumes Gaussianity and accurate noise spectra.
- **References:** Cutler & Flanagan (1994); Sathyaprakash & Schutz (2009).

### EQ-GW-030 — Detector antenna response

- **Class/status:** EXACT_LAW for linear interferometric response.
- **Expression:**
  \[
  h_I=F_+h_+ +F_\times h_\times,
  \]
  with sky/polarization-angle-dependent pattern functions $F_+,F_\times$ of order unity.
- **Symbols and units:** $h_I$ measured strain; $h_+,h_\times$ source polarizations; $F_\pm$ dimensionless antenna patterns.
- **Dimensional analysis:** strain is dimensionless.
- **Assumptions:** long-wavelength limit, linear detector response, negligible calibration errors.
- **Derivation sketch:** project the transverse-traceless metric perturbation onto the detector arms.
- **Interpretation:** same source produces different amplitudes in different detectors and sky locations.
- **Validity:** ground/space interferometers below their response roll-off.
- **Applications:** sky localization, amplitude systematics, multi-detector searches.
- **Worked example:** an optimally oriented source can have $F_+^2+F_\times^2\sim1$, while an unfavorable orientation can reduce SNR by factors of several.
- **Extensions:** full time-dependent response for space missions and pulsar timing arrays.
- **Limitations:** antenna patterns are detector-specific and orientation-dependent.
- **References:** Maggiore (2008); Cutler & Flanagan (1994).

### EQ-GW-031 — Ringdown frequency and damping scale

- **Class/status:** APPROXIMATION for the fundamental quasi-normal mode.
- **Expression:**
  \[
  f_{\rm QNM}\sim\frac{1}{2\pi}\frac{c^3}{GM},
  \qquad
  \tau_{\rm QNM}\sim\frac{GM}{c^3},
  \qquad Q\sim f_{\rm QNM}\tau_{\rm QNM}\sim\frac{1}{2\pi}.
  \]
- **Symbols and units:** $f_{\rm QNM}$ [Hz]; $\tau_{\rm QNM}$ [s]; $Q$ quality factor dimensionless.
- **Dimensional analysis:** $c^3/(GM)$ has units s$^{-1}$; $GM/c^3$ is time.
- **Assumptions:** perturbed black hole relaxes through damped normal modes.
- **Derivation sketch:** solve perturbation equations of the final Kerr geometry; coefficients depend weakly on spin.
- **Interpretation:** ringdown frequency and damping measure final mass and spin.
- **Validity:** after merger when a single dominant mode describes the remnant.
- **Applications:** black-hole spectroscopy, consistency tests of GR.
- **Worked example:** a $60\,M_\odot$ remnant gives $GM/c^3\simeq3.0\times10^{-4}\,\mathrm{s}$ and $f_{\rm QNM}\sim500\,\mathrm{Hz}$ before spin corrections.
- **Extensions:** spin-dependent numerical coefficients and overtone analysis.
- **Limitations:** the proportionality constants are mode- and spin-dependent; the scaling alone is not a precision fit.
- **References:** Berti, Cardoso & Starinets (2009); Maggiore (2008).

### EQ-GW-032 — Gravitational-wave polarization amplitudes

- **Class/status:** APPROXIMATION for a circular binary in the quadrupole limit.
- **Expression:**
  \[
  h_+=A\frac{1+\cos^2\iota}{2}\cos\Phi(t),
  \qquad
  h_\times=A\cos\iota\sin\Phi(t),
  \]
  with $A$ an overall strain amplitude and $\iota$ the inclination.
- **Symbols and units:** $h_+,h_\times$ dimensionless strain; $\iota$ inclination angle [rad].
- **Dimensional analysis:** all terms dimensionless.
- **Assumptions:** circular orbit, dominant quadrupole, optimal orientation factors absorbed into $A$.
- **Derivation sketch:** project the two transverse-traceless polarizations of a circular binary onto detector coordinates.
- **Interpretation:** face-on binaries maximize cross polarization; edge-on binaries maximize plus polarization.
- **Validity:** inspiral regime before merger.
- **Applications:** polarization tests, inclination estimation, waveform modeling.
- **Worked example:** $\iota=0$ gives equal-amplitude $h_+$ and $h_\times$ factors $1$ and $1$; $\iota=90^\circ$ gives $h_\times=0$ and half-amplitude $h_+$.
- **Extensions:** precession and higher harmonics modify polarization content.
- **Limitations:** neglects eccentricity, higher modes, and strong-field merger effects.
- **References:** Maggiore (2008); Cutler & Flanagan (1994).

### EQ-GW-033 — Coalescence time from orbital separation

- **Class/status:** APPROXIMATION for a circular inspiral.
- **Expression:**
  \[
  t_c=\frac{5}{256}\frac{c^5a^4}{G^3m_1m_2M},
  \qquad M=m_1+m_2 .
  \]
- **Symbols and units:** $t_c$ [s]; $a$ initial semi-major axis/separation [m].
- **Dimensional analysis:** $c^5a^4/(G^3m_1m_2M)$ has units of time.
- **Assumptions:** Newtonian quadrupole inspiral starting at separation $a$.
- **Derivation sketch:** integrate orbital decay from the quadrupole luminosity and Keplerian dynamics.
- **Interpretation:** equivalent to the frequency-domain coalescence time via Kepler's relation.
- **Validity:** early-to-mid inspiral.
- **Applications:** binary population synthesis, event-rate forecasts.
- **Worked example:** two $1.4\,M_\odot$ neutron stars at $a=3R_\odot\simeq2.1\times10^9\,\mathrm{m}$ merge in about $2\times10^9$ years for a circular orbit; eccentricity and earlier evolution change the answer.
- **Extensions:** eccentricity, environment, and numerical-relativity final phases.
- **Limitations:** neglects spin, tidal effects, and external perturbations.
- **References:** Peters (1964); Maggiore (2008).

### EQ-GW-034 — Redshifted chirp mass

- **Class/status:** DEFINITION for cosmological GW sources.
- **Expression:**
  \[
  \mathcal M_z=(1+z)\mathcal M,
  \qquad
  \mathcal M=\frac{(m_1m_2)^{3/5}}{(m_1+m_2)^{1/5}} .
  \]
- **Symbols and units:** $\mathcal M_z,\mathcal M$ [kg]; $z$ dimensionless redshift.
- **Dimensional analysis:** mass.
- **Assumptions:** source-frame masses are constant; observed frequency and amplitude are cosmologically redshifted.
- **Derivation sketch:** frequency evolution observed at Earth depends on time dilation and redshifted masses.
- **Interpretation:** without independent distance/redshift, the waveform constrains $\mathcal M_z$ rather than source-frame $\mathcal M$.
- **Validity:** standard cosmological propagation for compact binaries.
- **Applications:** GW cosmology, standard-siren analyses, population inference.
- **Worked example:** a source-frame chirp mass $1.2\,M_\odot$ at $z=0.5$ has observed $\mathcal M_z=1.8\,M_\odot$.
- **Extensions:** gravitational-wave lensing and modified propagation could alter inference.
- **Limitations:** mass–distance degeneracy persists without electromagnetic counterparts or population priors.
- **References:** Holz & Hughes (2005); Maggiore (2008).

### 9.3 Galaxy dynamics and dark-matter profiles

### EQ-GD-001 — Circular velocity in a spherical potential

- **Class/status:** EXACT_LAW under spherical symmetry.
- **Expression:**
  \[
  v_c^2(r)=\frac{GM(r)}{r}
  =r\frac{d\Phi}{dr},
  \qquad M(r)=4\pi\int_0^r\rho(r')r'^2dr' .
  \]
- **Symbols and units:** $v_c$ circular speed [m s$^{-1}$]; $\Phi$ gravitational potential [m$^2$ s$^{-2}$]; $\rho$ density [kg m$^{-3}$].
- **Dimensional analysis:** $GM/r$ is m$^2$ s$^{-2}$.
- **Assumptions:** spherical mass distribution, circular orbit.
- **Derivation sketch:** balance centripetal acceleration with radial gravitational acceleration.
- **Interpretation:** rotation curves measure enclosed mass and reveal dark matter.
- **Validity:** spherical systems; disks require flattened-potential corrections.
- **Applications:** galaxy rotation curves, cluster mass profiles, dark-matter mapping.
- **Worked example:** $M(r)=10^{11}M_\odot$ at $r=10\,\mathrm{kpc}$ gives $v_c=\sqrt{GM/r}\simeq210\,\mathrm{km\,s^{-1}}$.
- **Extensions:** axisymmetric potentials and noncircular streaming motions.
- **Limitations:** pressure support and asymmetric drift bias mass estimates.
- **References:** Binney & Tremaine, *Galactic Dynamics* (2008).

### EQ-GD-002 — Epicyclic frequency

- **Class/status:** APPROXIMATION for nearly circular orbits.
- **Expression:**
  \[
  \kappa^2=\frac{1}{r^3}\frac{d(r^4\Omega^2)}{dr}
  =4\Omega^2+2r\Omega\frac{d\Omega}{dr}
  =2\Omega^2\left(1+\frac{d\ln v_c}{d\ln r}\right).
  \]
- **Symbols and units:** $\kappa$ epicyclic frequency [s$^{-1}$]; $\Omega=v_c/r$ angular speed [s$^{-1}$].
- **Dimensional analysis:** $\Omega^2$ has units s$^{-2}$.
- **Assumptions:** axisymmetric potential, small radial perturbations about circular orbit.
- **Derivation sketch:** linearize radial and azimuthal motion in a rotating frame.
- **Interpretation:** measures local stability of nearly circular stellar orbits.
- **Validity:** thin disks and weakly noncircular orbits.
- **Applications:** spiral structure, disk stability, stellar kinematics.
- **Worked example:** flat rotation curve has $\Omega\propto r^{-1}$, so $d\ln\Omega/d\ln r=-1$ and $\kappa=\sqrt{2}\Omega$.
- **Extensions:** nonaxisymmetric perturbations and pressure-supported components.
- **Limitations:** invalid for strongly eccentric or chaotic orbits.
- **References:** Binney & Tremaine (2008).

### EQ-GD-003 — Toomre stability parameter

- **Class/status:** MODEL/diagnostic for disk stability.
- **Expression:**
  \[
  Q=\frac{\kappa\sigma_r}{\pi G\Sigma_g},
  \qquad
  Q<1\Rightarrow\text{local gravitational instability}.
  \]
- **Symbols and units:** $Q$ dimensionless; $\sigma_r$ radial velocity dispersion [m s$^{-1}$]; $\Sigma_g$ gas surface density [kg m$^{-2}$].
- **Dimensional analysis:** $(s^{-1})(m\,s^{-1})/[(m^3\,kg^{-1}\,s^{-2})(kg\,m^{-2})]=1$.
- **Assumptions:** razor-thin gas disk, local axisymmetric perturbations.
- **Derivation sketch:** compare stabilizing pressure/velocity dispersion with self-gravity in the dispersion relation.
- **Interpretation:** low $Q$ disks fragment; high-$Q$ disks resist collapse.
- **Validity:** local linear stability; global modes and gas physics modify thresholds.
- **Applications:** star formation thresholds, spiral galaxies, protoplanetary disks.
- **Worked example:** $\kappa=30\,\mathrm{km\,s^{-1}\,kpc^{-1}}$, $\sigma_r=10\,\mathrm{km\,s^{-1}}$, $\Sigma_g=20\,M_\odot\,\mathrm{pc^{-2}}$ gives $Q\sim1$ after unit conversion.
- **Extensions:** stellar disks use a stellar $Q$ with different dispersion definition.
- **Limitations:** does not determine nonlinear fragmentation or feedback-regulated star formation.
- **References:** Toomre (1964); Binney & Tremaine (2008).

### EQ-GD-004 — Spherical Jeans equation

- **Class/status:** EXACT_LAW under spherical symmetry and steady state.
- **Expression:**
  \[
  \frac{d(\rho\sigma_r^2)}{dr}
  +\frac{2\beta\rho\sigma_r^2}{r}
  =-\rho\frac{GM(r)}{r^2},
  \qquad \beta=1-\frac{\sigma_t^2}{2\sigma_r^2}.
  \]
- **Symbols and units:** $\sigma_r$ radial velocity dispersion [m s$^{-1}$]; $\beta$ velocity-anisotropy parameter dimensionless.
- **Dimensional analysis:** each term has units of pressure gradient [Pa m$^{-1}$ = kg m$^{-2}$ s$^{-2}$].
- **Assumptions:** collisionless tracer population, spherical symmetry, no streaming.
- **Derivation sketch:** take the radial moment of the collisionless Boltzmann equation.
- **Interpretation:** velocity dispersion supports the system against gravity; anisotropy changes the effective support.
- **Validity:** relaxed spherical systems; rotating or triaxial systems need extensions.
- **Applications:** dwarf spheroidals, galaxy clusters, dark-matter mass profiles.
- **Worked example:** isotropic $\beta=0$ reduces the equation to $d(\rho\sigma_r^2)/dr=-\rho GM/r²$, analogous to hydrostatic equilibrium with pressure $P=\rho\sigma_r^2$.
- **Extensions:** Osipkov–Merritt anisotropy and non-spherical Jeans equations.
- **Limitations:** mass-anisotropy degeneracy limits unique mass reconstruction.
- **References:** Binney & Tremaine (2008); Walker et al. reviews of dwarf spheroidals.

### EQ-GD-005 — Oort constants

- **Class/status:** LOCAL approximation for Galactic rotation.
- **Expression:**
  \[
  A=\frac12\left(\frac{v_c}{r}-\frac{dv_c}{dr}\right),
  \qquad
  B=-\frac12\left(\frac{v_c}{r}+\frac{dv_c}{dr}\right),
  \]
  with $\Omega=v_c/r$ and $\kappa^2=-4B(A-B)$.
- **Symbols and units:** $A,B$ [s$^{-1}$]; $v_c$ [m s$^{-1}$].
- **Dimensional analysis:** velocity gradient is s$^{-1}$.
- **Assumptions:** locally flat rotation curve approximation and axisymmetric disk.
- **Derivation sketch:** expand circular velocity near the solar circle and relate shear and vorticity to stellar streaming.
- **Interpretation:** $A$ measures shear; $B$ measures local vorticity.
- **Validity:** local solar-neighborhood approximation.
- **Applications:** Galactic structure, stellar kinematics, rotation-curve inference.
- **Worked example:** $v_c=220\,\mathrm{km\,s^{-1}}$, $r=8\,\mathrm{kpc}$, flat curve gives $A\simeq-B\simeq13.75\,\mathrm{km\,s^{-1}\,kpc^{-1}}$.
- **Extensions:** non-axisymmetric streaming and Gaia-era local dynamics.
- **Limitations:** local approximation breaks away from the solar circle.
- **References:** Binney & Tremaine (2008); Gaia Collaboration results.

### EQ-GD-006 — Navarro–Frenk–White density profile

- **Class/status:** EMPIRICAL/MODEL dark-matter halo profile.
- **Expression:**
  \[
  \rho_{\rm NFW}(r)=\frac{\rho_s}
  {\left(r/r_s\right)\left(1+r/r_s\right)^2}.
  \]
- **Symbols and units:** $\rho_s$ scale density [kg m$^{-3}$]; $r_s$ scale radius [m].
- **Dimensional analysis:** dimensionless denominator multiplies density.
- **Assumptions:** collisionless cold dark matter halo in a relaxed state.
- **Derivation sketch:** fit to cosmological $N$-body halo density profiles; inner $r^{-1}$ cusp and outer $r^{-3}$ falloff.
- **Interpretation:** two parameters $\rho_s,r_s$ or equivalently $M_{200},c_{200}$ describe the halo.
- **Validity:** successful on cluster-to-galaxy halo scales in dissipationless simulations; baryons and feedback can alter inner profiles.
- **Applications:** rotation curves, lensing, halo modeling, abundance matching.
- **Worked example:** at $r=r_s$, $\rho=\rho_s/4$; at $r\ll r_s$, $\rho\propto r^{-1}$.
- **Extensions:** Einasto, Burkert, and baryon-modified profiles.
- **Limitations:** core-vs-cusp tension in dwarf galaxies remains model dependent.
- **References:** Navarro, Frenk & White (1997); Bullock et al. reviews.

### EQ-GD-007 — NFW cumulative mass

- **Class/status:** EXACT_LAW consequence of the NFW profile.
- **Expression:**
  \[
  M_{\rm NFW}(<r)=4\pi\rho_s r_s^3
  \left[\ln(1+x)-\frac{x}{1+x}\right],
  \qquad x=r/r_s .
  \]
- **Symbols and units:** $M$ [kg]; $\rho_s$ [kg m$^{-3}$]; $r_s,x$ [m] and dimensionless.
- **Dimensional analysis:** density times volume is mass.
- **Assumptions:** spherical NFW density profile.
- **Derivation sketch:** integrate $4\pi r^2\rho_{\rm NFW}$ analytically.
- **Interpretation:** enclosed mass grows logarithmically at large radius, producing slowly rising circular velocities.
- **Validity:** same as NFW profile.
- **Applications:** halo mass estimates, lensing masses, abundance matching.
- **Worked example:** $M_{200}=10^{12}M_\odot$ and $c_{200}=10$ imply $r_s=r_{200}/10$; $M(<r_s)=4\pi\rho_s r_s^3[\ln2-0.5]\simeq0.193(4\pi\rho_s r_s^3)$ before matching normalization.
- **Extensions:** truncated or tidally stripped halo profiles.
- **Limitations:** assumes equilibrium and spherical symmetry.
- **References:** Navarro, Frenk & White (1997); Wright & Brainerd reviews.

### EQ-GD-008 — NFW circular velocity

- **Class/status:** MODEL prediction from NFW mass profile.
- **Expression:**
  \[
  v_c^2(r)=\frac{GM_{\rm NFW}(<r)}{r}
  =\frac{4\pi G\rho_s r_s^3}{r}
  \left[\ln(1+x)-\frac{x}{1+x}\right],
  \quad x=r/r_s .
  \]
- **Symbols and units:** $v_c$ [m s$^{-1}$].
- **Dimensional analysis:** $G\rho_s r_s^3/r$ is m$^2$ s$^{-2}$.
- **Assumptions:** spherical NFW halo and circular test-particle orbit.
- **Derivation sketch:** substitute cumulative NFW mass into the circular-velocity equation.
- **Interpretation:** rotation curve rises inside $r_s$ and approaches a broad maximum before declining slowly.
- **Validity:** dissipationless halo model; baryons can steepen or flatten the curve.
- **Applications:** galaxy rotation-curve fitting, dark-matter halo inference.
- **Worked example:** for a Milky-Way-like halo, $v_c$ reaches roughly $200\,\mathrm{km\,s^{-1}}$ near tens of kpc depending on $\rho_s,r_s$.
- **Extensions:** adiabatic contraction, feedback, and halo-to-halo scatter.
- **Limitations:** real galaxies have disks, bulges, and noncircular motions.
- **References:** Navarro, Frenk & White (1997); Binney & Tremaine (2008).

### EQ-GD-009 — Halo concentration–mass relation

- **Class/status:** EMPIRICAL relation from simulations.
- **Expression:**
  \[
  c_{200}\equiv\frac{r_{200}}{r_s}
  =A\left(\frac{M_{200}}{M_{\rm piv}}\right)^{-\alpha},
  \]
  with simulation-calibrated $A,\alpha$ of order unity and $0.1$ respectively.
- **Symbols and units:** $c_{200}$ dimensionless; $r_{200}$ radius enclosing mean density $200\rho_c$ [m]; $M_{200}$ [kg].
- **Dimensional analysis:** dimensionless ratio and mass ratio.
- **Assumptions:** relaxed collisionless halos from a specified cosmology.
- **Derivation sketch:** fit simulated halo concentrations as a function of mass and redshift.
- **Interpretation:** lower-mass halos are typically more concentrated.
- **Validity:** approximate; scatter is substantial and redshift/cosmology dependent.
- **Applications:** halo modeling, lensing, galaxy–halo connection.
- **Worked example:** a $10^{12}M_\odot$ halo with $c_{200}\simeq10$ has $r_s\simeq r_{200}/10$; at $\rho_c\sim9.2\times10^{-27}\,\mathrm{kg\,m^{-3}}$, $r_{200}\sim200\,\mathrm{kpc}$.
- **Extensions:** redshift-dependent fits and baryonic corrections.
- **Limitations:** selection, assembly history, and baryons cause large scatter.
- **References:** Bullock et al. (2001); Dutton & Macciò reviews.

### EQ-GD-010 — Einasto density profile

- **Class/status:** EMPIRICAL/MODEL halo profile.
- **Expression:**
  \[
  \rho_{\rm Ein}(r)=\rho_s\exp\left[-\frac{2}{\alpha}
  \left(\left(\frac rs\right)^\alpha-1\right)\right],
  \qquad \alpha\sim0.15\text{--}0.3.
  \]
- **Symbols and units:** $\rho_s$ density at $r_s$ [kg m$^{-3}$]; $r_s$ scale radius [m]; $\alpha$ shape parameter dimensionless.
- **Dimensional analysis:** exponent dimensionless; result is density.
- **Assumptions:** smooth collisionless halo; $\alpha$ may vary with radius or mass.
- **Derivation sketch:** generalized profile with an exponential rather than power-law outer slope.
- **Interpretation:** often fits simulated halos better than NFW because the logarithmic slope varies continuously.
- **Validity:** empirical description of relaxed halos; not a fundamental law.
- **Applications:** halo fitting, lensing, dynamical modeling.
- **Worked example:** at $r=r_s$, $\rho=\rho_s$ by construction; for $\alpha=0.17$, the density falls faster than NFW at very large radius.
- **Extensions:** radius-dependent Einasto index and baryonic corrections.
- **Limitations:** lacks the simple closed-form mass integral of NFW.
- **References:** Einasto (1965); Merritt et al. comparisons with NFW.

### EQ-GD-011 — Einasto cumulative mass

- **Class/status:** EXACT_LAW consequence of the Einasto profile.
- **Expression:**
  \[
  M_{\rm Ein}(<r)=4\pi\rho_s r_s^3
  \frac{e^{2/\alpha}}{\alpha}
  \left(\frac{\alpha}{2}\right)^{3/\alpha}
  \gamma\left(\frac3\alpha,x\right),
  \quad
  x=\frac{2}{\alpha}\left(\frac rs\right)^\alpha,
  \]
  where $\gamma$ is the lower incomplete gamma function.
- **Symbols and units:** $M$ [kg]; $\gamma$ dimensionless.
- **Dimensional analysis:** density times $r_s^3$ is mass.
- **Assumptions:** spherical Einasto density profile.
- **Derivation sketch:** substitute $u=(2/\alpha)(r'/r_s)^\alpha$ into $\int4\pi r'^2\rho\,dr'$.
- **Interpretation:** enclosed mass approaches a finite total only as $r\to\infty$ through the gamma-function limit.
- **Validity:** same profile assumptions as EQ-GD-010.
- **Applications:** precise halo mass normalization for lensing and dynamics.
- **Worked example:** for $\alpha=0.17$, $(\alpha/2)^{3/\alpha}$ is extremely small but is compensated by the gamma-function argument, requiring numerical evaluation.
- **Extensions:** numerical fitting functions for gamma-function ratios.
- **Limitations:** less intuitive than NFW and sensitive to numerical underflow for small $\alpha$.
- **References:** Einasto (1965); Merritt et al. (2006).

### 9.4 Cosmology, CMB, and power-spectrum extensions

### EQ-CO-032 — Primordial curvature power spectrum

- **Class/status:** MODEL-dependent description of initial conditions.
- **Expression:**
  \[
  \mathcal P_{\mathcal R}(k)=A_s
  \left(\frac{k}{k_*}\right)^{n_s-1}
  \left[1+\frac{\alpha_s}{2}\ln\frac{k}{k_*}+\cdots\right],
  \]
  where $\mathcal P_{\mathcal R}=k^3P_{\mathcal R}/(2\pi^2)$ is dimensionless.
- **Symbols and units:** $A_s$ dimensionless amplitude at pivot $k_*$ [Mpc$^{-1}$]; $n_s$ scalar spectral index; $\alpha_s=dn_s/d\ln k$ running.
- **Dimensional analysis:** dimensionless power per logarithmic interval.
- **Assumptions:** nearly scale-invariant, adiabatic, Gaussian primordial curvature perturbations.
- **Derivation sketch:** parameterize inflation-generated curvature perturbations; transfer functions map them to matter and CMB observables.
- **Interpretation:** $A_s$ sets fluctuation amplitude and $n_s$ sets scale dependence.
- **Validity:** linear primordial regime; deviations indicate nonstandard inflation or defects.
- **Applications:** CMB and large-scale-structure parameter inference.
- **Worked example:** Planck-like values $A_s\simeq2.1\times10^{-9}$ and $n_s\simeq0.965$ at $k_*=0.05\,\mathrm{Mpc^{-1}}$ produce a nearly flat, slightly red spectrum.
- **Extensions:** running, features, isocurvature modes, and primordial non-Gaussianity.
- **Limitations:** parameters are inferred indirectly through transfer functions and degeneracies.
- **References:** Planck Collaboration (2020); Dodelson (2020).

### EQ-CO-033 — CMB temperature variance estimator

- **Class/status:** EXACT_LAW as a statistical identity for a Gaussian isotropic field.
- **Expression:**
  \[
  \left\langle\left(\frac{\Delta T}{T}\right)^2\right\rangle
  =\sum_{\ell=2}^{\infty}\frac{2\ell+1}{4\pi}C_\ell^{TT},
  \qquad
  C_\ell^{TT}=\frac{1}{2\ell+1}\sum_{m=-\ell}^{\ell}|a_{\ell m}|^2 .
  \]
- **Symbols and units:** $C_\ell$ K$^2$ if applied to $\Delta T$, or dimensionless for $\Delta T/T$; $a_{\ell m}$ same.
- **Dimensional analysis:** sum over spherical-harmonic modes gives variance.
- **Assumptions:** statistically isotropic CMB map and complete sky coverage or corrected mask.
- **Derivation sketch:** Parseval's theorem on the sphere relates map variance to harmonic coefficients.
- **Interpretation:** total variance distributes power across angular scales $\theta\sim\pi/\ell$.
- **Validity:** Gaussian isotropic field; foregrounds and masks require treatment.
- **Applications:** CMB map analysis, cosmological parameter estimation.
- **Worked example:** for a single multipole with $\ell(\ell+1)C_\ell/2\pi=1000\,\mu\mathrm{K}^2$ at $\ell=220$, $C_\ell\simeq1000\mu\mathrm{K}^2(2\pi)/(220\cdot221)\simeq0.13\,\mu\mathrm{K}^2$ before converting conventions.
- **Extensions:** polarization and cross-power spectra use the same harmonic decomposition.
- **Limitations:** sample variance and foreground contamination dominate large scales.
- **References:** Dodelson (2020); Hu & Dodelson (2002).

### EQ-CO-034 — Acoustic angular scale

- **Class/status:** MODEL-dependent geometric diagnostic.
- **Expression:**
  \[
  \ell_A=\pi\,\frac{d_A(z_*)}{r_s(z_*)},
  \qquad
  \theta_*\simeq\frac{r_s}{d_A(z_*)} .
  \]
- **Symbols and units:** $\ell_A$ dimensionless multipole; $d_A$ angular-diameter distance [Mpc]; $r_s$ sound horizon [Mpc]; $\theta_*$ angle [rad].
- **Dimensional analysis:** distance ratio is dimensionless.
- **Assumptions:** CMB acoustic peaks originate at the sound horizon at recombination.
- **Derivation sketch:** the characteristic physical scale $r_s$ subtends angle $\theta_*\simeq r_s/d_A$; multipole $\ell\sim\pi/\theta_*$.
- **Interpretation:** acoustic-peak spacing constrains geometry and expansion history.
- **Validity:** linear acoustic physics and standard recombination.
- **Applications:** CMB parameter estimation, distance measurements.
- **Worked example:** $r_s\simeq147\,\mathrm{Mpc}$ and $d_A(z_*\simeq1090)\simeq13\,\mathrm{Gpc}$ give $\theta_*\simeq0.0113\,\mathrm{rad}\simeq0.65^\circ$ and $\ell_A\simeq280$, with exact peak positions shifted by photon-baryon dynamics.
- **Extensions:** polarization peaks and lensing displacement provide independent checks.
- **Limitations:** early-universe physics changes both $r_s$ and peak interpretation.
- **References:** Hu & Dodelson (2002); Planck Collaboration (2020).

### EQ-CO-035 — Photon–baryon sound speed

- **Class/status:** EXACT_LAW in the tight-coupling limit.
- **Expression:**
  \[
  c_s=\frac{c}{\sqrt{3(1+R)}},
  \qquad
  R=\frac{3\rho_b}{4\rho_\gamma}.
  \]
- **Symbols and units:** $c_s$ [m s$^{-1}$]; $\rho_b,\rho_\gamma$ mass/energy densities in consistent units; $R$ dimensionless baryon loading.
- **Dimensional analysis:** $R$ dimensionless; denominator dimensionless.
- **Assumptions:** photons and baryons move as one fluid before recombination.
- **Derivation sketch:** perturbation analysis of coupled photon-baryon fluid gives an effective relativistic sound speed reduced by inertia.
- **Interpretation:** baryon loading lowers sound speed and shifts acoustic peaks.
- **Validity:** before photon decoupling and while tight coupling holds.
- **Applications:** CMB acoustic peaks, BAO scale, recombination physics.
- **Worked example:** $R\simeq0.6$ near recombination gives $c_s\simeq c/\sqrt{4.8}\simeq0.46c$, lower than the pure-photon $c/\sqrt3$.
- **Extensions:** diffusion damping and finite coupling after recombination.
- **Limitations:** breaks down as photons decouple and diffusion grows.
- **References:** Hu & Dodelson (2002); Dodelson (2020).

### EQ-CO-036 — Baryon loading parameter

- **Class/status:** DEFINITION within linear cosmology.
- **Expression:**
  \[
  R(z)=\frac{3\rho_b(z)}{4\rho_\gamma(z)}
  =\frac{3\Omega_b}{4\Omega_\gamma}(1+z)^{-1},
  \]
  with $\Omega_\gamma h^2\simeq2.47\times10^{-5}$ for photons plus negligible neutrino correction in this definition.
- **Symbols and units:** $R$ dimensionless; $\rho$ energy densities [J m$^{-3}$ or equivalent].
- **Dimensional analysis:** density ratio is dimensionless.
- **Assumptions:** adiabatic expansion, $\rho_b\propto a^{-3}$, $\rho_\gamma\propto a^{-4}$.
- **Derivation sketch:** baryon inertia relative to photon pressure determines sound-speed and acoustic-peak modulation.
- **Interpretation:** larger baryon fraction enhances odd/even acoustic-peak asymmetry.
- **Validity:** linear pre-recombination cosmology.
- **Applications:** CMB peak heights, baryon-density inference.
- **Worked example:** $\Omega_bh^2\simeq0.0224$, $\Omega_\gamma h^2\simeq2.47\times10^{-5}$ gives $R(z=1090)\simeq(3/4)(0.0224/2.47\times10^{-5})/(1091)\simeq0.62$.
- **Extensions:** include massive-neutrino and nonstandard radiation effects.
- **Limitations:** assumes standard thermal history and adiabatic initial conditions.
- **References:** Hu & Dodelson (2002); Planck Collaboration (2020).

### EQ-CO-037 — CMB polarization E/B decomposition

- **Class/status:** DEFINITION for spin-2 polarization fields.
- **Expression:**
  \[
  Q+iU=(E+iB)e^{2i\psi},
  \qquad
  E+iB=(Q+iU)e^{-2i\psi},
  \]
  where $\psi$ is the polarization reference angle on the sphere.
- **Symbols and units:** $Q,U,E,B$ dimensionless Stokes parameters or temperature units if calibrated in K.
- **Dimensional analysis:** rotation by $2\psi$ preserves the complex polarization amplitude.
- **Assumptions:** linear polarization described by a spin-2 field; scalar $E$ and pseudoscalar $B$ modes.
- **Derivation sketch:** decompose the polarization tensor into gradient-like and curl-like spherical-harmonic components.
- **Interpretation:** scalar perturbations produce mainly $E$ modes; primordial gravitational waves can source $B$ modes.
- **Validity:** linear CMB polarization; foregrounds and lensing complicate $B$-mode interpretation.
- **Applications:** CMB polarization experiments, inflation searches, lensing reconstruction.
- **Worked example:** a pure $E$ pattern rotated by $\psi=10^\circ$ acquires a local polarization angle shifted by $20^\circ$ in the spin-2 representation.
- **Extensions:** lensing-induced $B$ modes and frequency-dependent foreground cleaning.
- **Limitations:** $B$ modes are much weaker than $E$ modes and vulnerable to systematics.
- **References:** Kamionkowski, Kosowsky & Stebbins (1997); Planck Collaboration results.

### EQ-CO-038 — CMB lensing convergence

- **Class/status:** APPROXIMATION in the weak-lensing limit.
- **Expression:**
  \[
  \kappa(\hat n)=\frac12\nabla^2\left(\psi+\phi\right),
  \qquad
  \Delta T^{\rm lens}(\hat n)\simeq
  \nabla T^{\rm CMB}\cdot\nabla\phi ,
  \]
  where $\psi$ and $\phi$ are lensing potentials.
- **Symbols and units:** $\kappa$ dimensionless convergence; $\nabla^2$ angular Laplacian on the sky.
- **Dimensional analysis:** potential has units of angle squared in the standard convention.
- **Assumptions:** weak gravitational lensing by intervening large-scale structure.
- **Derivation sketch:** remap the unlensed CMB temperature field by the lensing deflection angle.
- **Interpretation:** lensing smooths acoustic peaks and correlates small-scale temperature with large-scale gradients.
- **Validity:** weak-lensing regime; strong clusters require nonlinear treatment.
- **Applications:** CMB lensing reconstruction, neutrino mass, structure growth.
- **Worked example:** a convergence $\kappa\sim0.01$ displaces CMB features by roughly $\kappa\theta$, a few arcminutes for degree-scale peaks.
- **Extensions:** CMB polarization lensing and higher-order lensing effects.
- **Limitations:** requires high-resolution multifrequency maps to separate foregrounds.
- **References:** Hu & Okamoto (2002); Planck lensing papers.

### EQ-CO-039 — Integrated Sachs–Wolfe effect

- **Class/status:** APPROXIMATION in linear cosmology.
- **Expression:**
  \[
  \frac{\Delta T}{T}\bigg|_{\rm ISW}
  =-\frac{2}{c^3}\int_{t_*}^{t_0}\dot\Phi(t,\hat n r)\,dt,
  \]
  with the sign convention depending on metric perturbation definition.
- **Symbols and units:** $\Phi$ gravitational potential [m$^2$ s$^{-2}$]; $\dot\Phi$ [m$^2$ s$^{-3}$]; integral gives dimensionless temperature shift.
- **Dimensional analysis:** time derivative of potential divided by $c^3$ integrated over time is dimensionless.
- **Assumptions:** linear scalar perturbations, photons propagate through evolving potentials.
- **Derivation sketch:** integrate the Sachs–Wolfe redshift contribution along the photon path.
- **Interpretation:** time-varying potentials imprint secondary anisotropies, especially when dark energy makes potentials decay.
- **Validity:** linear regime; nonlinear Rees–Sciama effect adds smaller-scale contributions.
- **Applications:** dark-energy constraints, large-angle CMB cross-correlations.
- **Worked example:** late-time potential decay in a $\Lambda$CDM universe produces temperature shifts of order microkelvin on large angular scales.
- **Extensions:** Rees–Sciama effect and kinetic Sunyaev–Zel'dovich correlations.
- **Limitations:** signal is small and degenerate with other secondary anisotropies.
- **References:** Sachs & Wolfe (1967); Dodelson (2020).

### EQ-CO-040 — Silk damping envelope

- **Class/status:** MODEL/phenomenological approximation.
- **Expression:**
  \[
  C_\ell^{\rm damped}\simeq C_\ell^{\rm undamped}
  \exp\left[-\left(\frac{\ell}{\ell_D}\right)^2\right],
  \qquad \ell_D\sim\frac{\pi d_A(z_*)}{k_D^{-1}},
  \]
  where $k_D$ is the photon-diffusion damping wavenumber.
- **Symbols and units:** $\ell_D$ dimensionless; $k_D$ [Mpc$^{-1}$] or [m$^{-1}$] with consistent distance units.
- **Dimensional analysis:** exponent is dimensionless.
- **Assumptions:** diffusion of photons through baryons erases small-scale acoustic oscillations.
- **Derivation sketch:** photon mean free path sets a diffusion length; modes below that scale are exponentially damped.
- **Interpretation:** damping tail constrains baryon density, helium abundance, and recombination physics.
- **Validity:** approximate envelope; precision requires Boltzmann codes.
- **Applications:** high-$\ell$ CMB analysis, parameter estimation.
- **Worked example:** a characteristic damping scale $k_D\sim0.1\,\mathrm{Mpc^{-1}}$ corresponds to arcminute scales and suppresses power at $\ell\gtrsim1000$.
- **Extensions:** polarization damping, lensing reconstruction, and nonstandard recombination.
- **Limitations:** the Gaussian envelope is schematic; exact damping is mode-dependent.
- **References:** Hu & Dodelson (2002); Planck Collaboration high-$\ell$ analyses.

### 9.5 Time-domain and periodogram equations

### EQ-TD-001 — Lomb–Scargle periodogram

- **Class/status:** DEFINITION/statistical estimator for unevenly sampled data.
- **Expression:**
  \[
  P(\omega)=\frac12\left[
  \frac{\left(\sum_i y_i\cos\omega(t_i-\tau)\right)^2}
       {\sum_i\cos^2\omega(t_i-\tau)}
  +\frac{\left(\sum_i y_i\sin\omega(t_i-\tau)\right)^2}
       {\sum_i\sin^2\omega(t_i-\tau)}\right],
  \]
  with time offset $\tau$ chosen to decorrelate sine and cosine terms.
- **Symbols and units:** $P(\omega)$ has units of $y^2$ times time for a standard normalization; alternative normalizations exist.
- **Dimensional analysis:** each term is a normalized projection of the time series.
- **Assumptions:** stationary periodic signal plus noise; measurements have known or uniform uncertainties.
- **Derivation sketch:** least-squares fit of sinusoid at each trial frequency to irregular samples.
- **Interpretation:** peaks indicate candidate periodicities but require false-alarm assessment.
- **Validity:** linear least-squares periodogram; generalized versions handle heteroscedastic errors and windows.
- **Applications:** exoplanet radial velocities, pulsars, stellar rotation, AGN variability.
- **Worked example:** 100 uneven radial-velocity points with noise $2\,\mathrm{m\,s^{-1}}$ can detect a $5\,\mathrm{m\,s^{-1}}$ sinusoid at SNR several if the period is not aliased.
- **Extensions:** floating-mean, multi-frequency, and Bayesian periodograms.
- **Limitations:** aliases, window leakage, and non-Gaussian noise complicate interpretation.
- **References:** Lomb (1976); Scargle (1982); VanderPlas reviews.

### EQ-TD-002 — Rayleigh frequency resolution

- **Class/status:** DEFINITION/approximate resolution limit.
- **Expression:**
  \[
  \Delta f\simeq\frac{1}{T_{\rm obs}},
  \qquad
  \Delta P\simeq\frac{P^2}{T_{\rm obs}} .
  \]
- **Symbols and units:** $\Delta f$ [Hz]; $T_{\rm obs}$ [s]; $\Delta P$ [s].
- **Dimensional analysis:** inverse time gives frequency.
- **Assumptions:** uninterrupted or uniformly sampled observing window of duration $T_{\rm obs}$.
- **Derivation sketch:** Fourier-transform uncertainty sets the width of the spectral window.
- **Interpretation:** two frequencies closer than $1/T_{\rm obs}$ cannot be distinguished.
- **Validity:** idealized rectangular window; gaps and nonuniform sampling worsen resolution.
- **Applications:** survey design, alias assessment, period refinement.
- **Worked example:** a 30-day campaign has $\Delta f=1/(2.592\times10^6\,\mathrm{s})=3.86\times10^{-7}\,\mathrm{Hz}$, corresponding to period resolution $\sim1\,\mathrm{s}$ near $P=30\,\mathrm{d}$.
- **Extensions:** multitaper and super-resolution methods can exceed Rayleigh only with assumptions.
- **Limitations:** real windows produce sidelobes and correlated frequency estimates.
- **References:** Bracewell, *The Fourier Transform and Its Applications*; VanderPlas (2018).

### EQ-TD-003 — Nyquist frequency

- **Class/status:** EXACT_LAW for regularly sampled signals.
- **Expression:**
  \[
  f_N=\frac{1}{2\Delta t},
  \]
  where $\Delta t$ is the uniform sampling interval.
- **Symbols and units:** $f_N$ [Hz]; $\Delta t$ [s].
- **Dimensional analysis:** inverse time is frequency.
- **Assumptions:** uniform sampling and band-limited signal below $f_N$.
- **Derivation sketch:** discrete samples cannot distinguish frequencies separated by the sampling rate; frequencies above $f_N$ alias.
- **Interpretation:** signals faster than twice the cadence appear at lower frequencies.
- **Validity:** regular sampling; irregular sampling reduces but does not eliminate aliasing.
- **Applications:** survey cadence, CCD time series, radio monitoring.
- **Worked example:** 5-minute cadence gives $f_N=1/(600\,\mathrm{s})=1.67\,\mathrm{mHz}$, or a minimum unambiguous period of 10 minutes.
- **Extensions:** multi-band or randomized cadence can break aliases.
- **Limitations:** does not protect against aliases if true power exists above $f_N$.
- **References:** Shannon sampling theorem; VanderPlas (2018).

### EQ-TD-004 — Epoch-folding chi-square statistic

- **Class/status:** DEFINITION for phase-binned periodicity tests.
- **Expression:**
  \[
  \chi^2=\sum_{j=1}^{N_{\rm bin}}
  \frac{(n_j-\bar n)^2}{\bar n},
  \qquad
  \bar n=\frac{N}{N_{\rm bin}} .
  \]
- **Symbols and units:** $\chi^2$ dimensionless; $n_j$ counts per phase bin; $N$ total counts.
- **Dimensional analysis:** counts minus mean normalized by mean is dimensionless.
- **Assumptions:** Poisson counts and a trial period folds data coherently.
- **Derivation sketch:** Pearson chi-square tests whether folded counts are uniform.
- **Interpretation:** large $\chi^2$ indicates a nonuniform phase profile.
- **Validity:** binned Poisson data; requires enough counts per bin.
- **Applications:** pulsar searches, eclipse searches, X-ray binaries.
- **Worked example:** 1000 counts in 10 bins with expected 100 each; a strong pulse giving counts 300,50,... can produce $\chi^2$ in the hundreds.
- **Extensions:** $Z_n^2$ and $H$-test statistics handle unbinned or harmonic signals.
- **Limitations:** sensitive to bin number, pulse shape, and background.
- **References:** Leahy et al. (1983); Gregory & Loredo reviews.

### EQ-TD-005 — Autocorrelation function

- **Class/status:** DEFINITION/statistical estimator.
- **Expression:**
  \[
  C(\tau)=\frac{1}{N_\tau}\sum_i
  \left[y(t_i)-\bar y\right]
  \left[y(t_i+\tau)-\bar y\right],
  \]
  with normalization variants giving $C(0)=\sigma_y^2$.
- **Symbols and units:** $C(\tau)$ units of $y^2$; $\tau$ [s].
- **Dimensional analysis:** product of data values.
- **Assumptions:** stationary time series and sufficient overlap at lag $\tau$.
- **Derivation sketch:** measure mean squared product of fluctuations separated by lag.
- **Interpretation:** periodic signals produce peaks at the period and harmonics; red noise produces slowly decaying correlation.
- **Validity:** estimator depends on window and sampling; biased normalization is common.
- **Applications:** AGN variability, stellar activity, quasi-periodic oscillations.
- **Worked example:** a sinusoid of amplitude $A$ has autocorrelation $C(\tau)\propto A^2\cos(2\pi\tau/P)/2$, peaking again at $\tau=P$.
- **Extensions:** structure functions and Lomb–Scargle equivalents for uneven sampling.
- **Limitations:** window effects and finite duration bias large lags.
- **References:** Priestley, *Spectral Analysis and Time Series*; Timmer & Koenig reviews.

### EQ-TD-006 — First-order structure function

- **Class/status:** DEFINITION/robust variability diagnostic.
- **Expression:**
  \[
  SF(\tau)=\left\langle\left[y(t+\tau)-y(t)\right]^2\right\rangle^{1/2},
  \]
  often estimated as $\left[N^{-1}\sum_i(y_{i+k}-y_i)^2\right]^{1/2}$.
- **Symbols and units:** $SF$ same units as $y$; $\tau$ [s].
- **Dimensional analysis:** square root of squared data units.
- **Assumptions:** variability is statistically homogeneous over the lag range.
- **Derivation sketch:** mean squared change between pairs separated by $\tau$.
- **Interpretation:** rises with lag for stochastic/red-noise processes and oscillates for periodic signals.
- **Validity:** useful for uneven sampling and non-Gaussian light curves.
- **Applications:** AGN and blazar variability, accretion-disk studies.
- **Worked example:** pure white noise gives a flat structure function equal to $\sqrt2\sigma_y$ at all nonzero lags.
- **Extensions:** higher-order structure functions and damped-random-walk models.
- **Limitations:** aliases, gaps, and nonstationarity complicate interpretation.
- **References:** Simonetti, Cordes & Heeschen (1985); Kelly et al. damped random walk papers.

### EQ-TD-007 — Phase-dispersion minimization statistic

- **Class/status:** DEFINITION/approximate periodicity test.
- **Expression:**
  \[
  \Theta^2(P)=\frac{\sum_i\left[y_i-\bar y_{\rm bin}(P)\right]^2}
  {\sum_i(y_i-\bar y)^2},
  \]
  where $\bar y_{\rm bin}$ is the mean in the phase bin containing point $i$.
- **Symbols and units:** $\Theta^2$ dimensionless; $P$ trial period [s].
- **Dimensional analysis:** variance ratio.
- **Assumptions:** a coherent periodic signal folded at the correct period minimizes within-bin scatter.
- **Derivation sketch:** compare residual scatter after phase folding to total variance.
- **Interpretation:** minima near the true period; often used for non-sinusoidal profiles.
- **Validity:** works for arbitrary pulse shapes but suffers trial-period and binning effects.
- **Applications:** variable stars, eclipsing binaries, pulsar timing.
- **Worked example:** a folded eclipse light curve can reduce within-bin variance enough to give $\Theta^2\ll1$ at the orbital period.
- **Extensions:** conditional entropy and analysis-of-variance periodograms.
- **Limitations:** sensitive to binning, gaps, and evolving periods.
- **References:** Stellingwerf (1978); Lafler & Kinman (1965).

### 9.6 Radiative-transfer extensions

### EQ-RAD-030 — Planck mean opacity

- **Class/status:** DEFINITION weighted by emitted Planck spectrum.
- **Expression:**
  \[
  \kappa_P=\frac{\displaystyle\int_0^\infty\kappa_\nu B_\nu(T)\,d\nu}
  {\displaystyle\int_0^\infty B_\nu(T)\,d\nu}.
  \]
- **Symbols and units:** $\kappa_P$ mass absorption coefficient [m$^2$ kg$^{-1}$]; $\kappa_\nu$ same; $B_\nu$ Planck function.
- **Dimensional analysis:** numerator and denominator have units of opacity times Planck intensity.
- **Assumptions:** thermal emission weighted by a Planck function at temperature $T$.
- **Derivation sketch:** average frequency-dependent opacity over the blackbody emission spectrum.
- **Interpretation:** appropriate for total radiative cooling/emission in LTE.
- **Validity:** LTE gas with known frequency-dependent opacity.
- **Applications:** stellar atmospheres, protostellar collapse, planetary atmospheres.
- **Worked example:** if $\kappa_\nu$ is constant, $\kappa_P=\kappa_\nu$; if low-frequency opacity dominates, weighting by $B_\nu$ suppresses its contribution relative to a flat average.
- **Extensions:** non-LTE source functions and scattering opacities.
- **Limitations:** not appropriate for flux-limited diffusion, for which Rosseland mean is used.
- **References:** Mihalas & Mihalas (1984); Kippenhahn et al. (2012).

### EQ-RAD-031 — Rosseland mean opacity

- **Class/status:** DEFINITION weighted for radiative diffusion.
- **Expression:**
  \[
  \frac{1}{\kappa_R}=
  \frac{\displaystyle\int_0^\infty\kappa_\nu^{-1}
  \frac{\partial B_\nu}{\partial T}\,d\nu}
  {\displaystyle\int_0^\infty\frac{\partial B_\nu}{\partial T}\,d\nu}.
  \]
- **Symbols and units:** $\kappa_R$ [m$^2$ kg$^{-1}$]; derivative weighting emphasizes frequencies carrying the temperature gradient.
- **Dimensional analysis:** reciprocal opacity weighted by Planck derivative.
- **Assumptions:** LTE, small temperature gradients, diffusive transport.
- **Derivation sketch:** expand frequency-dependent flux to first order in $dT/dr$ and define an effective opacity.
- **Interpretation:** optically thin spectral windows dominate transport, so the mean is harmonic-like rather than arithmetic.
- **Validity:** radiative diffusion regime.
- **Applications:** stellar interiors, protostellar disks, supernova transport.
- **Worked example:** a gas transparent at one frequency can have a much smaller $\kappa_R$ than a Planck mean because radiation escapes through that window.
- **Extensions:** non-LTE and scattering-dominated transport require more general moments.
- **Limitations:** fails in optically thin or streaming regimes.
- **References:** Mihalas & Mihalas (1984); Rybicki & Lightman (1979).

### EQ-RAD-032 — Radiative diffusion flux

- **Class/status:** APPROXIMATION for optically thick LTE radiation.
- **Expression:**
  \[
  F_r=-\frac{c}{3\kappa_R\rho}
  \frac{d(aT^4)}{dr},
  \qquad a=\frac{4\sigma_{\rm SB}}{c}.
  \]
- **Symbols and units:** $F_r$ radiative flux [W m$^{-2}$]; $\kappa_R$ [m$^2$ kg$^{-1}$]; $\rho$ [kg m$^{-3}$].
- **Dimensional analysis:** $(m\,s^{-1})(m^2\,kg^{-1})(kg\,m^{-3})^{-1}$ times energy-density gradient gives flux.
- **Assumptions:** optically thick LTE gas, small anisotropy, Rosseland opacity.
- **Derivation sketch:** expand the radiative-transfer equation to first order in intensity anisotropy.
- **Interpretation:** radiation flows down the gradient of $aT^4$ with a diffusion coefficient set by opacity.
- **Validity:** stellar interiors and optically thick envelopes.
- **Applications:** stellar structure, protostellar collapse, supernovae.
- **Worked example:** $\kappa_R\rho=1\,\mathrm{m^{-1}}$, $d(aT^4)/dr=-10^{-5}\,\mathrm{J\,m^{-4}}$, $c/3\sim10^8\,\mathrm{m\,s^{-1}}$ gives $F_r\sim10^3\,\mathrm{W\,m^{-2}}$.
- **Extensions:** flux-limited diffusion and non-LTE corrections.
- **Limitations:** invalid where optical depth is small or radiation streams freely.
- **References:** Mihalas & Mihalas (1984); Kippenhahn et al. (2012).

### EQ-RAD-033 — Eddington closure

- **Class/status:** MODEL/approximation for angle-averaged radiation moments.
- **Expression:**
  \[
  K_{ij}\simeq\frac{J}{3}\delta_{ij},
  \qquad
  J=\frac1{4\pi}\int I\,d\Omega,
  \qquad
  H_i=\frac1{4\pi}\int I\hat n_i\,d\Omega .
  \]
- **Symbols and units:** $J,H,K$ zeroth, first, second angular moments of intensity; $K$ [W m$^{-2}$ Hz$^{-1}$ sr$^{-1}$-equivalent moment units].
- **Dimensional analysis:** second moment of intensity has same intensity units times dimensionless angular factors.
- **Assumptions:** nearly isotropic radiation field or a closure approximation.
- **Derivation sketch:** assume the radiation field is sufficiently isotropic that the quadrupole moment is one-third the trace.
- **Interpretation:** closes the moment hierarchy needed for radiation hydrodynamics.
- **Validity:** optically thick or mildly anisotropic regions; fails in beamed/streaming radiation.
- **Applications:** stellar atmospheres, supernovae, radiation-hydrodynamic simulations.
- **Worked example:** isotropic intensity gives $K=J/3$ exactly; a strongly forward-peaked beam has $K\gg J/3$ along the beam.
- **Extensions:** variable Eddington factor, M1 closure, and Monte Carlo transport.
- **Limitations:** inaccurate for strongly anisotropic radiation fields.
- **References:** Mihalas & Mihalas (1984); Levermore (1984).

### EQ-RAD-034 — LTE Planck source function

- **Class/status:** EXACT_LAW under local thermodynamic equilibrium.
- **Expression:**
  \[
  S_\nu=\frac{j_\nu}{\alpha_\nu}=B_\nu(T)
  \]
  when matter and radiation share a Maxwellian temperature and detailed balance holds.
- **Symbols and units:** $S_\nu=B_\nu(T)$ [W m$^{-2}$ Hz$^{-1}$ sr$^{-1}$].
- **Dimensional analysis:** emissivity divided by absorption gives intensity.
- **Assumptions:** LTE, thermal emission/absorption balance, negligible nonthermal sources.
- **Derivation sketch:** Kirchhoff's law equates emissivity and absorptivity at the local temperature.
- **Interpretation:** optically thick LTE gas radiates like a blackbody at local $T$.
- **Validity:** deep stellar photospheres and dense thermal plasmas; fails in coronae, masers, and nonthermal sources.
- **Applications:** stellar atmospheres, H II regions, planetary emission spectra.
- **Worked example:** at $T=5800\,\mathrm{K}$, $B_\nu$ peaks near visible wavelengths according to Wien's law.
- **Extensions:** non-LTE source functions and scattering-dominated atmospheres.
- **Limitations:** scattering can make $S_\nu$ differ from $B_\nu(T)$ even in a thermal gas.
- **References:** Rybicki & Lightman (1979); Mihalas (1978).

### EQ-RAD-035 — Scattering albedo

- **Class/status:** DEFINITION for extinction partition.
- **Expression:**
  \[
  \omega_\nu=\frac{\kappa_{s,\nu}}{\kappa_{s,\nu}+\kappa_{a,\nu}},
  \qquad
  \kappa_\nu=\kappa_{s,\nu}+\kappa_{a,\nu},
  \]
  where $\kappa_s$ and $\kappa_a$ are scattering and true-absorption opacities.
- **Symbols and units:** $\omega_\nu$ dimensionless; opacities [m$^2$ kg$^{-1}$].
- **Dimensional analysis:** ratio of same-unit opacities.
- **Assumptions:** extinction is partitioned into scattering and absorption.
- **Derivation sketch:** scattering redirects photons without destroying them; absorption removes energy from the beam.
- **Interpretation:** $\omega=1$ is conservative scattering; $\omega=0$ is pure absorption.
- **Validity:** frequency-dependent radiative transfer.
- **Applications:** stellar atmospheres, reflection nebulae, planetary clouds.
- **Worked example:** electron scattering with $\kappa_s=0.1\,\mathrm{m^2\,kg^{-1}}$ and bound-free absorption $\kappa_a=0.02$ gives $\omega=0.833$.
- **Extensions:** angle-dependent phase functions and polarized scattering.
- **Limitations:** does not specify scattering angle or energy redistribution.
- **References:** Mihalas & Mihalas (1984); Rybicki & Lightman (1979).

### 9.7 Nuclear reaction-rate equations

### EQ-NU-001 — Maxwell–Boltzmann energy distribution

- **Class/status:** EXACT_LAW for a nondegenerate thermal gas.
- **Expression:**
  \[
  f(E)=\frac{2}{\sqrt{\pi}}\frac{E^{1/2}}{(k_BT)^{3/2}}
  \exp\left(-\frac{E}{k_BT}\right),
  \qquad \int_0^\infty f(E)\,dE=1 .
  \]
- **Symbols and units:** $f(E)$ probability density per unit energy [J$^{-1}$]; $E$ relative kinetic energy [J].
- **Dimensional analysis:** $E^{1/2}/(kT)^{3/2}$ gives J$^{-1}$.
- **Assumptions:** Maxwellian velocities, nondegenerate particles, classical relative motion.
- **Derivation sketch:** transform the Maxwellian velocity distribution to relative kinetic energy.
- **Interpretation:** most particles have low energy but the tail controls charged-particle reactions.
- **Validity:** thermal stellar and laboratory plasmas; degenerate matter requires quantum statistics.
- **Applications:** nuclear reaction rates, plasma kinetics, nuclear astrophysics.
- **Worked example:** at $k_BT=1\,\mathrm{keV}$, the peak of $E f(E)$ occurs near $E\sim k_BT$, while reactions may sample much higher Gamow energies.
- **Extensions:** Fermi–Dirac/Bose distributions and non-Maxwellian tails.
- **Limitations:** assumes thermal equilibrium and no strong screening or correlations.
- **References:** Iliadis, *Nuclear Physics of Stars* (2015); Rolfs & Rodney (1988).

### EQ-NU-002 — Thermonuclear reaction rate per pair

- **Class/status:** EXACT_LAW once cross section and velocity distribution are known.
- **Expression:**
  \[
  \langle\sigma v\rangle=
  \left(\frac{8}{\pi\mu}\right)^{1/2}
  (k_BT)^{-3/2}
  \int_0^\infty\sigma(E)E
  e^{-E/k_BT}\,dE ,
  \]
  where $\mu$ is the reduced mass.
- **Symbols and units:** $\langle\sigma v\rangle$ [m$^3$ s$^{-1}$]; $\sigma(E)$ [m$^2$].
- **Dimensional analysis:** $\sigma v$ has units m$^3$ s$^{-1}$; the integral representation reproduces that.
- **Assumptions:** isotropic Maxwellian relative velocities, two-body reaction.
- **Derivation sketch:** average $\sigma(v)v$ over the relative-speed distribution.
- **Interpretation:** reaction probability per unit time scales as $n_1n_2\langle\sigma v\rangle$.
- **Validity:** dilute thermal plasma; resonances and screening modify the integral.
- **Applications:** stellar burning, BBN, explosive nucleosynthesis.
- **Worked example:** for a hypothetical constant $\sigma=10^{-30}\,\mathrm{m^2}$ and $v=10^6\,\mathrm{m\,s^{-1}}$, $\langle\sigma v\rangle\sim10^{-24}\,\mathrm{m^3\,s^{-1}}$.
- **Extensions:** electron screening, resonant contributions, and multi-body channels.
- **Limitations:** requires experimentally or theoretically determined cross sections.
- **References:** Iliadis (2015); Rolfs & Rodney (1988).

### EQ-NU-003 — Astrophysical S-factor

- **Class/status:** DEFINITION removing Coulomb barrier energy dependence.
- **Expression:**
  \[
  S(E)=\sigma(E)E\exp(2\pi\eta),
  \qquad
  \eta=\frac{Z_1Z_2e^2}{4\pi\epsilon_0\hbar v}
  =\frac{Z_1Z_2e^2}{4\pi\epsilon_0\hbar}\sqrt{\frac{\mu}{2E}}.
  \]
- **Symbols and units:** $S(E)$ [J m$^2$] or conventionally MeV barn; $\eta$ Sommerfeld parameter dimensionless.
- **Dimensional analysis:** $\sigma E$ is energy times area; exponential is dimensionless.
- **Assumptions:** charged-particle reaction dominated by Coulomb penetration and nuclear matrix element.
- **Derivation sketch:** factor the Coulomb penetrability out of the measured cross section so $S(E)$ varies slowly.
- **Interpretation:** extrapolation to low astrophysical energies is more stable in $S(E)$ than in $\sigma(E)$.
- **Validity:** nonresonant charged-particle reactions away from narrow resonances.
- **Applications:** stellar reaction-rate libraries, extrapolation to Gamow energies.
- **Worked example:** a cross section suppressed by $e^{-2\pi\eta}$ at low energy can still correspond to a nearly constant $S(E)$ if the nuclear matrix element is smooth.
- **Extensions:** resonant S-factors and multi-channel reactions.
- **Limitations:** narrow resonances and threshold effects violate the smoothness assumption.
- **References:** Rolfs & Rodney (1988); Iliadis (2015).

### EQ-NU-004 — Gamow peak energy

- **Class/status:** APPROXIMATION for nonresonant charged-particle burning.
- **Expression:**
  \[
  E_0=\left(\frac{bk_BT}{2}\right)^{2/3},
  \qquad
  \exp(-2\pi\eta)=e^{-b/\sqrt E},
  \]
  where $b$ contains charges, reduced mass, and fundamental constants.
- **Symbols and units:** $E_0$ center-of-Gaussian energy [J]; $b$ [J$^{1/2}$].
- **Dimensional analysis:** product of temperature energy and $b$ gives energy to the $2/3$ power correctly.
- **Assumptions:** Maxwellian tail times Coulomb penetrability approximated as $e^{-b/\sqrt E}$.
- **Derivation sketch:** maximize $E^{1/2}e^{-E/kT}e^{-b/\sqrt E}$ in the reaction-rate integrand.
- **Interpretation:** reactions occur in a narrow energy window well above the thermal peak but below barrier height.
- **Validity:** nonresonant charged-particle reactions; neutron reactions lack the Coulomb factor.
- **Applications:** stellar burning rates, laboratory extrapolations, nova and supernova nucleosynthesis.
- **Worked example:** pp-chain reactions in the Sun sample energies of order tens of keV despite $k_BT\sim1.3\,\mathrm{keV}$ at the core.
- **Extensions:** resonant rates, electron screening, and plasma effects.
- **Limitations:** narrow resonances or thresholds can dominate over the Gamow window.
- **References:** Clayton (1968); Iliadis (2015).

### EQ-NU-005 — Narrow-resonance reaction rate

- **Class/status:** MODEL for an isolated narrow resonance.
- **Expression:**
  \[
  N_A\langle\sigma v\rangle_r
  =N_A\left(\frac{2\pi}{\mu k_BT}\right)^{3/2}
  \hbar^2(\omega\gamma)
  e^{-E_r/k_BT},
  \]
  where $(\omega\gamma)$ is the resonance strength [J].
- **Symbols and units:** rate [cm$^3$ mol$^{-1}$ s$^{-1}$ in nuclear-astrophysics convention, m$^3$ mol$^{-1}$ s$^{-1}$ in SI]; $E_r$ resonance energy [J].
- **Dimensional analysis:** the thermal factor has units velocity times area per particle pair.
- **Assumptions:** isolated narrow resonance, Breit–Wigner cross section integrated over energy.
- **Derivation sketch:** integrate the Breit–Wigner cross section over the Maxwellian tail near $E_r$.
- **Interpretation:** reaction rate is exponentially sensitive to resonance energy and temperature.
- **Validity:** resonance width much smaller than thermal energy spread.
- **Applications:** explosive nucleosynthesis, AGB stars, X-ray bursts.
- **Worked example:** a resonance at $E_r=100\,\mathrm{keV}$ with $\omega\gamma=1\,\mathrm{eV}$ contributes negligibly at $kT\ll E_r$ but can dominate when $kT$ approaches tens of keV.
- **Extensions:** multiple overlapping resonances and direct capture.
- **Limitations:** requires measured resonance energy, spin statistical factor, and partial widths.
- **References:** Iliadis (2015); Rolfs & Rodney (1988).

## 10. Archive index and usage notes

The archive contains 242 equation entries organized into eleven physical
domains. The machine-readable counterpart `equations.csv` gives the same IDs,
canonical names, categories, LaTeX expressions, key symbols, unit summaries,
and equation classes for automated use.

| Category | ID range | Entries | Dominant use |
|----------|----------|---------|--------------|
| Celestial mechanics | EQ-CM-001–016 | 16 | Orbits, restricted three-body problem, perturbations, GR precession |
| Radiation and observation | EQ-RAD-001–035 | 35 | Fluxes, photometry, Planck spectrum, transfer, broadening, opacity means |
| Stellar physics | EQ-ST-001–025 | 25 | Structure, energy transport, EOS, compact remnants |
| Plasma and MHD | EQ-PL-001–018 | 18 | Waves, induction, reconnection, shocks |
| General relativity and black holes | EQ-GR-001–022 | 22 | Metrics, geodesics, lensing, thermodynamics, accretion |
| Cosmology and CMB power spectra | EQ-CO-001–040 | 40 | Expansion, distances, perturbations, CMB, inflation, BBN, polarization, lensing |
| Planetary science and atmospheres | EQ-PA-001–029 | 29 | Climate, escape, tides, impact scaling, interiors, convection, winds |
| Gravitational waves and high-energy astrophysics | EQ-GW-001–034 | 34 | Inspirals, waveform parameters, cosmic rays, neutrinos, gamma-ray attenuation |
| Galaxy dynamics and dark matter | EQ-GD-001–011 | 11 | Rotation curves, disk stability, Jeans equation, NFW/Einasto profiles |
| Time-domain analysis | EQ-TD-001–007 | 7 | Periodograms, sampling limits, folding, autocorrelation, structure functions |
| Nuclear reaction rates and energy release | EQ-NU-001–005 | 5 | Maxwellian rates, S-factors, Gamow peak, narrow resonances |

### Equation-class summary

- **EXACT_LAW:** Newtonian gravity, Kepler laws, vis-viva, energy/angular
  momentum, Planck function, radiative transfer, hydrostatic equilibrium,
  Friedmann equations, geodesics, black-hole metrics, jump conditions.
- **APPROXIMATION:** vis-viva-like limits, Doppler formulas, Jeans criteria,
  Lane–Emden polytropes, slow-roll inflation, thin accretion disks.
- **EMPIRICAL:** magnitude system, mass–luminosity relation, crater scaling,
  transfer-function fits.
- **MODEL:** restricted three-body equilibria, mixing-length-like transport,
  thin disks, Bondi accretion, gray atmospheres, Fermi acceleration, halo
  profiles, periodogram estimators.
- **DEFINITION:** source functions, opacities, albedos, harmonic estimators,
  and normalized binary parameters used as operational quantities.
- **SPECULATIVE:** none promoted to fundamental law in this archive; proposed
  early-universe or quantum-gravity relations should be treated as model
  dependent until independently verified.

### Conventions and cautions

- SI units are used unless stated otherwise. Some radiative-transfer and
  plasma entries quote cgs coefficients because the source literature uses
  them; the stated units must be preserved.
- Worked examples are pedagogical. They use rounded constants and should be
  checked against `31_ASTRONOMICAL_CONSTANTS/` when that archive is finalized.
- Where multiple conventions exist (e.g., strain definitions, source functions,
  polytropic indices), the convention is stated explicitly.
- Cross-references to departments are by topic: celestial mechanics
  (`06_CELESTIAL_MECHANICS`), radiation (`07_OBSERVATIONAL_ASTRONOMY`,
  `13_STELLAR_ASTROPHYSICS`), plasma (`09_SOLAR_PHYSICS`,
  `16_INTERSTELLAR_MEDIUM`), GR (`15_COMPACT_OBJECTS`,
  `21_RELATIVISTIC_ASTROPHYSICS`), cosmology (`20_COSMOLOGY`,
  `22_DARK_MATTER_AND_DARK_ENERGY`), planets (`10_PLANETARY_SCIENCE`,
  `28_PLANETARY_ENVIRONMENTS`), and GW/high-energy (`23_PARTICLE_ASTROPHYSICS`,
  `24_GRAVITATIONAL_WAVES`).

### Consolidated references

- Bate, Mueller & White, *Fundamentals of Astrodynamics* (1971).
- Murray & Dermott, *Solar System Dynamics* (1999).
- Rybicki & Lightman, *Radiative Processes in Astrophysics* (1979).
- Kippenhahn, Weigert & Weiss, *Stellar Structure and Evolution* (2012).
- Clayton, *Principles of Stellar Evolution and Nucleosynthesis* (1968).
- Chandrasekhar, *An Introduction to the Study of Stellar Structure* (1939).
- Shapiro & Teukolsky, *Black Holes, White Dwarfs, and Neutron Stars* (1983).
- Misner, Thorne & Wheeler, *Gravitation* (1973).
- Carroll, *Spacetime and Geometry* (2019).
- Weinberg, *Gravitation and Cosmology* (1972).
- Dodelson, *Modern Cosmology* (2020).
- Peebles, *The Large-Scale Structure of the Universe* (1980).
- Boyd & Sanderson, *The Physics of Plasmas* (2003).
- Kulsrud, *Plasma Physics for Astrophysics* (2005).
- Longair, *High Energy Astrophysics* (2011).
- Maggiore, *Gravitational Waves* (2008).
- Pierrehumbert, *Principles of Planetary Climate* (2010).
- Catling & Kasting, *Atmospheric Evolution on Inhabited and Lifeless Worlds* (2017).
- Holton & Hakim, *An Introduction to Dynamic Meteorology* (2012).
- Binney & Tremaine, *Galactic Dynamics* (2008).
- Iliadis, *Nuclear Physics of Stars* (2015).
- Hinderer (2008); Flanagan & Hinderer (2008); Berti, Cardoso & Starinets (2009).
- Lomb (1976); Scargle (1982); VanderPlas (2018).
- Melosh, *Impact Cratering* (1989).
- Will, *Theory and Experiment in Gravitational Physics* (2018).

---

## Glossary of Symbols

**Important:** symbols are context-dependent. Every equation entry
(EQ-*) defines its own symbols and units in its "Symbols" block; this
glossary gives the *conventional* meaning and typical units of symbols
used across the archive so that a reader can recognize the recurring
notation. Where a symbol carries two standard meanings (e.g., `a` as
semi-major axis and as scale factor), both are listed. A symbol absent
from an entry's local definition is not covered here.

### Latin symbols

| Symbol | Conventional meaning(s) | Typical units |
|--------|------------------------|---------------|
| `a` | Semi-major axis of an orbit (celestial mechanics); scale factor of the universe (cosmology); acceleration | m or au; dimensionless; m s⁻² |
| `A` | Cross-sectional area; wave amplitude; albedo-related amplitude | m²; varies |
| `b` | Impact parameter; semi-minor axis; polytropic index coefficient | m; m; varies |
| `B` | Magnetic field magnitude/vector; Planck function `B_ν`, `B_λ` | T (tesla); W m⁻² sr⁻¹ Hz⁻¹ or per m |
| `c` | Speed of light in vacuum | m s⁻¹ (299,792,458) |
| `C` | Integration constant; specific heat; concentration parameter (halo profiles) | varies; J kg⁻¹ K⁻¹; dimensionless |
| `d` | Distance; differential (`d`, `dx`, `dv` in differentials) | m |
| `D` | Diameter; diffusion coefficient; distance modulus-related term | m; m² s⁻¹ |
| `E` | Energy; electric field; energy density per mode | J; V m⁻¹ |
| `F` | Radiative flux `F_λ`, `F_ν`; force | W m⁻² (per nm or per Hz); N |
| `f` | Fraction; filling factor; distribution function `f(v)`; frequency `f=1/P` | dimensionless; Hz |
| `g` | Surface gravity; gravitational acceleration | m s⁻² |
| `G` | Newtonian gravitational constant | m³ kg⁻¹ s⁻² (6.67430 × 10⁻¹¹) |
| `h` | Planck constant (6.62607015 × 10⁻³⁴ J s); also dimensionless GW strain `h` in the GW category | J s; dimensionless |
| `H` | Hubble parameter `H(t)`; Hamiltonian; absolute magnitude `H` in older photometry | km s⁻¹ Mpc⁻¹ or s⁻¹; J |
| `i` | Orbital inclination; running index of a power spectrum | rad or deg; dimensionless |
| `I` | Specific intensity (radiative transfer); moment of inertia | W m⁻² sr⁻¹ (per frequency/length); kg m² |
| `j` | Specific angular momentum; spherical Bessel function | m² s⁻¹ |
| `J` | Total angular momentum; current | kg m² s⁻¹; A |
| `k` | Wavenumber `k=2π/λ`; Boltzmann constant `k_B` (1.380649 × 10⁻²³ J K⁻¹); epicyclic frequency | m⁻¹; J K⁻¹; s⁻¹ |
| `K` | Kinetic energy; epicyclic/oscillation constant; diffusion coefficient | J |
| `L` | Luminosity; Lagrangian; Lagrange point label | W; dimensionless |
| `m` | Apparent magnitude; also particle mass in nuclear entries — **not** rest-mass `M` | mag; kg |
| `M` | Mass (stellar, planetary, halo, black hole) | kg or M_☉ |
| `n` | Number density; polytropic index; principal quantum number | m⁻³ or cm⁻³; dimensionless |
| `N` | Number of particles/objects; normalization; number of e-folds | dimensionless |
| `p` | Pressure; momentum; pressure power-law index | Pa; kg m s⁻¹; dimensionless |
| `P` | Pressure `P`; orbital period; power spectrum `P(k)` | Pa; s |
| `q` | Charge-to-mass ratio in plasma entries; mass ratio in binary entries; specific charge | C kg⁻¹; dimensionless |
| `Q` | Heat; nuclear energy release `Q`; quality factor | J |
| `r` | Radial coordinate; heliocentric distance | m |
| `R` | Radius; gas constant `R=k_B/(μ m_u)`; also Ricci scalar in GR entries | m; J kg⁻¹ K⁻¹; m⁻² |
| `s` | Specific entropy; impact parameter in scattering; arc length | J kg⁻¹ K⁻¹; m |
| `S` | Source function `S_ν`; action; entropy | W m⁻² sr⁻¹ Hz⁻¹; J K⁻¹ |
| `t` | Time; cosmic time; lookback time | s |
| `T` | Temperature; also period `T` in Fourier/time-domain entries | K |
| `u` | Fluid velocity; specific internal energy `u` | m s⁻¹; J kg⁻¹ |
| `U` | Total energy; gravitational potential energy; internal energy | J |
| `v` | Velocity; also `v` as line-of-sight / peculiar velocity | m s⁻¹ |
| `V` | Volume; potential; volume emissivity `j_ν` context | m³; J kg⁻¹; W m⁻³ Hz⁻¹ sr⁻¹ |
| `w` | Equation-of-state parameter `p=wρc²`; Lambert W-function argument in disk entries | dimensionless |
| `x` | Cartesian coordinate; also `x=t/t_0` dimensionless time in cosmology | m; dimensionless |
| `X` | Mass fraction of species (e.g., `X` hydrogen mass fraction in BBN); random variable in statistics | dimensionless |
| `y` | Cartesian coordinate; helium mass fraction `Y_p` context | m; dimensionless |
| `z` | Redshift `z=Δλ/λ`; also vertical coordinate `z` | dimensionless; m |

### Greek symbols

| Symbol | Conventional meaning(s) | Typical units |
|--------|------------------------|---------------|
| `α` | Fine-structure constant ≈ 1/137.036; Shakura–Sunyaev viscosity parameter `α_SS`; mixing-length parameter `α_MLT` | dimensionless |
| `β` | Plasma beta `β=P_gas/P_mag`; power-law index; Doppler factor `β=v/c` | dimensionless |
| `γ` | Adiabatic index `γ=c_P/c_V` (5/3 monatomic, 4/3 radiation); Lorentz factor; Euler–Mascheroni constant | dimensionless |
| `δ` | Dirac delta / Kronecker delta; density contrast `δρ/ρ`; angle `δ` | varies |
| `Δ` | Laplacian operator; difference `Δx`; also scale `Δ` in some entries | m⁻² or dimensionless |
| `ε` | Energy density `ε`; emissivity; small parameter `ε≪1` in expansions | J m⁻³; W m⁻³ Hz⁻¹ sr⁻¹; dimensionless |
| `η` | Efficiency; conformal time `η` in cosmology; viscosity | dimensionless; s |
| `θ` | Angular coordinate; polar angle; phase `θ=ωt+φ` | rad |
| `λ` | Wavelength; also eigenvalue; also `λ` as a Lagrange multiplier | m |
| `μ` | Reduced mass `μ=m_1m_2/(m_1+m_2)`; mean molecular weight; dynamic viscosity `μ` | kg; dimensionless; Pa·s |
| `ν` | Frequency `ν` (Hz); kinematic viscosity `ν`; also neutrino-related `ν` in weak-interaction entries | Hz; m² s⁻¹ |
| `ξ` | Ionization fraction; comoving coordinate; variable of integration | dimensionless; m |
| `π` | Mathematical constant ≈ 3.14159; also momentum `π` in Hamiltonian formulations | dimensionless; kg m s⁻¹ |
| `ρ` | Mass density; also `ρ_m`, `ρ_r`, `ρ_Λ` density parameters' densities | kg m⁻³ |
| `σ` | Stefan–Boltzmann constant `σ_SB` (5.670374419 × 10⁻⁸ W m⁻² K⁻⁴); cross section; conductivity; velocity dispersion `σ_v` | W m⁻² K⁻⁴; m²; S m⁻¹; m s⁻¹ |
| `τ` | Optical depth; proper time; shear stress `τ` in viscous disks | dimensionless; s; Pa |
| `φ` | Scalar field (inflaton); azimuthal angle; phase `φ` | rad; dimensionless |
| `χ` | Ionization fraction; optical depth `χ`; comoving curvature `χ` in some conventions | dimensionless |
| `ψ` | Gravitational potential `ψ`; stream function; Legendre-related function | J kg⁻¹ |
| `ω` | Argument of periapsis; angular frequency `ω=2πν`; also solid-angle element `dω` | rad; rad s⁻¹; sr |
| `Ω` | Solid angle; orbital angular velocity; cosmological density parameter `Ω_m`, `Ω_Λ`; also vector `\boldsymbol\Omega` | sr; rad s⁻¹; dimensionless |
| `Λ` | Cosmological constant; also `\Lambda`CDM model name | m⁻² |
| `Σ` | Surface density `Σ(R)`; also summation symbol | kg m⁻² |
| `Φ` | Gravitational potential `Φ` (Newtonian); also flux `Φ` in some entries | J kg⁻¹; W m⁻² |
| `Ψ` | Curvature potential `Ψ` in cosmological perturbation theory; also wavefunction `Ψ` in quantum entries | dimensionless; varies |
| `Γ` | Christoffel symbols `\Gamma^\mu_{\nu\rho}`; also adiabatic index alias; also width in profiles | dimensionless |
| `Θ` | Temperature fluctuation `Θ=T/\bar T−1` in CMB; also angular variable | dimensionless |

### Notation conventions used across the archive

- SI units are primary; cgs coefficients appear where source literature
  uses them (see §10 "Conventions and cautions").
- Boldface (`\mathbf r`, `\mathbf v`, `\mathbf B`) denotes vectors;
  hats (`\hat{\mathbf n}`) denote unit vectors.
- Subscripts `0` or `\rm c` mark present-day or critical values;
  `\odot` marks solar values (`M_\odot`, `L_\odot`, `R_\odot`).
- `E = mc^2` uses `c` for light speed; `E_\nu`, `E_\gamma` denote
  neutrino/photon energies in high-energy entries.
- Logarithms are base-10 unless written `\ln`; magnitudes are
  logarithmic by definition (`m = −2.5 log_10 F + const`).
- `O(x)` / `O(\epsilon)` denotes order-of-magnitude scaling; `\sim`
  denotes "of order" rather than equality.
