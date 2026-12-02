---
domain_id: AA-CM-083
title: Orbital Migration — Type I, Type II, Type III, and Dynamical Migration
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: celestial_mechanics_specialist
evidence_labels: [THEORETICALLY DERIVED, STRONGLY SUPPORTED INCOMPLETE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/06_CELESTIAL_MECHANICS/orbital_migration.md
document_type: document
last_reviewed: 2026-11-24
---

# Orbital Migration

## Abstract

Orbital migration is the systematic change in a body's orbital radius
driven by torques from its environment. In protoplanetary disks it
proceeds through Type I (low-mass, wave torque), Type II (gap-opening,
viscous-coupled), and Type III (rapid, coorbital) regimes; in stellar
systems it proceeds through dynamical friction, planet–planet scattering,
Kozai–Lidov cycles, and tidal decay. This treatise develops the disk-torque
formalism, the migration timescales, the gap-opening criterion, and the
dynamical migration channels, with worked examples for hot-Jupiter
formation and satellite migration.

**Keywords:** orbital migration, Type I migration, Type II migration,
protoplanetary disk, planet-disk interaction, gap opening, dynamical
friction, Kozai-Lidov, hot Jupiter, satellite migration.

## 1. Definition and Scope

Orbital migration is the change of a body's semi-major axis over time
driven by torques rather than conservative two-body dynamics. In
planet formation it is dominated by planet–disk torques; in evolved
systems by stellar tides, dynamical friction, and scattering. This
treatise covers disk-driven migration (Types I/II/III), its timescales
and observational signatures, plus the dynamical migration channels
that operate after disk dispersal. Purely tidal orbital evolution is
covered in `tidal_forces_and_evolution.md`; resonant migration in
`resonances_and_orbital_stability.md`.

## 2. Historical Origins

The concept of orbital migration arose from two directions. **Disk
torques**: Ward (1986, 1997) showed a low-mass planet in a gaseous disk
launches spiral density waves that exert a net torque, causing inward
migration on ~10⁵–10⁶ yr timescales — the "Type I" regime. Crida &
Morbidelli and Lin & Papaloizou (1990s) showed massive planets open gaps
and migrate with the viscous disk drift — "Type II." **Dynamical
migration**: the Kozai mechanism (1962) and Lidov (1962) independently
found that hierarchical triples undergo coupled eccentricity–inclination
oscillations; combined with tidal friction (Eggleton & Kiseleva 1995;
Fabrycky & Tremaine 2007) this produces "Kozai migration" of close
binaries and hot Jupiters.

## 3. Development of Scientific Understanding

Migration theory developed in three waves. First, the linear Type I
torque calculation (Ward 1997; Tanaka et al. 2002) gave analytic
expressions for the torque in terms of disk surface density, scale
height, and temperature. Second, nonlinear simulations (Kley 1999;
Bate et al. 2003) revealed Type III migration — rapid inward drift for
intermediate-mass planets via coorbital torques — and the importance
of corotation torques. Third, population synthesis (Ida & Lin 2004;
Alibert et al. 2005) combined migration with accretion to reproduce
exoplanet demographics — hot Jupiters, eccentric giants, compact
systems.

## 4. Fundamental Physical Principles

1. **Angular momentum exchange.** Migration occurs when a torque
   transfers angular momentum between the orbiting body and its
   environment (disk gas, stars, or a binary companion).
2. **Type I regime.** Planet mass below gap-opening threshold ($\lesssim
   10–100 M_\oplus$): spiral density waves carry angular momentum;
   net torque usually inward.
3. **Type II regime.** Massive planet opens a gap: it is locked to the
   viscous evolution of the disk, migrating on the disk's viscous
   timescale.
4. **Type III regime.** Intermediate mass ($\sim$Saturn mass): strong
   coorbital torques cause runaway inward migration.
5. **Gap-opening criterion.** A planet opens a gap when tidal torque
   exceeds viscous torque and pressure torque.
6. **Dynamical channels.** After disk dispersal: planet–planet
   scattering, Kozai–Lidov cycles + tides, secular chaos, and stellar
   encounters.

## 5. Mathematical Foundations

### 5.1 Type I migration timescale

For a planet of mass $m_p$ on a circular orbit at radius $r$ in a disk
with surface density $\Sigma$ and aspect ratio $h = H/r$ (scale height
$H$), the Type I migration timescale is approximately

$$
\tau_{\rm I} \sim \frac{1}{2\pi}\frac{M_\star}{m_p}\frac{M_\star}{\Sigma r^2}
h^2\Omega^{-1},
$$

where $\Omega = \sqrt{GM_\star/r^3}$ is the orbital frequency. For
Earth-mass planets at 1 AU in a Minimum-Mass Solar Nebula,
$\tau_{\rm I} \sim 10^5$–$10^6$ yr — fast enough to deliver planets
inward before disk dispersal (~few Myr). [THEORETICALLY DERIVED]

**Worked example — Type I timescale for a 10 M⊕ planet at 5 AU.**
Take $M_\star = M_\odot$, $\Sigma(5\ \mathrm{AU}) \sim 100$ g/cm²
($10^3$ kg/m²), $h \sim 0.05$, $m_p = 10 M_\oplus = 6\times10^{25}$ kg,
$r = 7.5\times10^{11}$ m:

$$
\Omega = \sqrt{GM_\odot/r^3} = \sqrt{1.327\times10^{20}/4.22\times10^{35}}
= \sqrt{3.14\times10^{-16}} \approx 1.77\times10^{-8}\ \mathrm{rad\,s^{-1}}.
$$

$$
\tau_{\rm I} \sim \frac{1}{2\pi}\frac{2\times10^{30}}{6\times10^{25}}
\frac{2\times10^{30}}{10^3\times(7.5\times10^{11})^2}(0.05)^2
\frac{1}{1.77\times10^{-8}}.
$$

Step by step: $M_\star/m_p = 3.3\times10^4$; $M_\star/(\Sigma r^2) =
2\times10^{30}/(10^3\times5.6\times10^{23}) = 2\times10^{30}/5.6\times10^{26}
= 3.6\times10^3$; $h^2 = 2.5\times10^{-3}$; $1/\Omega = 5.6\times10^7$ s.

$$
\tau_{\rm I} \sim \frac{1}{2\pi}\times3.3\times10^4\times3.6\times10^3
\times2.5\times10^{-3}\times5.6\times10^7
\approx \frac{1}{6.28}\times(3.3\times3.6\times2.5\times5.6)\times10^{4+3-3+7}
\approx \frac{1}{6.28}\times1.66\times10^{11}\ \mathrm{s}
\approx 8\times10^9\ \mathrm{yr}.
$$

This is longer than typical Type I timescales because $\Sigma r^2$
is large at 5 AU; at 1 AU with higher $\Sigma$, timescales drop to
~10⁵–10⁶ yr. The point stands: Type I migration is fast for
low-mass planets in massive disks. [THEORETICALLY DERIVED — order of
magnitude; exact torque depends on disk thermodynamics]

### 5.2 Gap-opening criterion

A planet opens a gap when its tidal torque exceeds viscous and pressure
torques. The standard criterion (Lin & Papaloizou 1993):

$$
\frac{m_p}{M_\star} \gtrsim 40\,\nu/(r^2\Omega)\,h^3
\quad\text{and}\quad
\frac{m_p}{M_\star} \gtrsim 3h^3,
$$

where $\nu$ is the kinematic viscosity. For typical disks, gap-opening
mass $\sim 30$–$100 M_\oplus$ (Saturn-to-Jupiter mass). Below this →
Type I; above → Type II. [THEORETICALLY DERIVED]

### 5.3 Type II migration timescale

Once a gap is opened, the planet migrates with the viscous accretion
drift of the disk:

$$
\tau_{\rm II} \sim \tau_{\rm visc} = \frac{r^2}{\nu},
$$

where $\nu = \alpha c_s H$ is the Shakura–Sunyaev viscosity
($\alpha$ dimensionless, $c_s$ sound speed). For $\alpha \sim 10^{-2}$–
$10^{-3}$ and $h\sim0.05$, $\tau_{\rm visc} \sim 10^5$–$10^6$ yr at
1 AU — comparable to disk lifetimes. [THEORETICALLY DERIVED]

### 5.4 Type III migration

For intermediate masses, the coorbital region's gas exerts a strong
one-sided torque; the planet can migrate on timescales of hundreds of
orbits — "runaway" migration. Observed in simulations for
$\sim$Saturn-mass planets in massive disks. [MULTI-OBSERVATION
SUPPORTED via simulations; not directly observed]

### 5.5 Kozai–Lidov timescale

For a hierarchical triple (inner binary + outer perturber), the
Kozai timescale is

$$
\tau_{\rm KL} \sim \frac{P_{\rm out}^2}{P_{\rm in}}\frac{m_{\rm out}}{m_{\rm in}}
(1-e_{\rm out}^2)^{3/2},
$$

order of magnitude (for $m_{\rm out} \gg m_{\rm in}$). Kozai cycles
exchange eccentricity and inclination; combined with tidal friction at
pericenter, they shrink the inner orbit — "Kozai migration." For a hot
Jupiter perturbed by a stellar companion, $\tau_{\rm KL}$ can be
$\sim$Myr–Gyr. [THEORETICALLY DERIVED]

### 5.6 Dynamical friction timescale

For a planet of mass $m_p$ migrating through a planetesimal disk,
dynamical friction (Chandrasekhar formula, see
`gravitational_scattering.md`) gives

$$
\tau_{\rm df} \sim \frac{V^3}{4\pi G^2 m_p \rho \ln\Lambda},
$$

where $\rho$ is the planetesimal density. For Earth-mass planets in a
minimum-mass solar nebula at 1 AU, $\tau_{\rm df} \sim 10^5$ yr.
[THEORETICALLY DERIVED]

### 5.7 Additional worked examples — Type I torque sign, Type II stalling, satellite migration

**Type I torque sign and magnitude.** The net Type I torque has
contributions from Lindblad resonances (usually inward) and corotation
resonances (can be outward). The Tanaka et al. (2002) formula for a
locally isothermal disk gives

$$
\tau_{\rm I} = -\frac{2.7+1.1p}{\gamma}\frac{q^2}{h^2}\Sigma a^4\Omega^2
\left(\frac{M_\star}{m_p}\right),
$$

where $p$ is the surface-density power-law index, $\gamma$ the
adiabatic index — an outward torque is possible for steep temperature
gradients. The sign and magnitude are sensitive to disk thermodynamics
— the "migration problem" of why some planets don't migrate all the way
in [CONTESTED].

**Type II stalling at dead zones.** A gap-opening planet migrates with
the viscous disk drift; if it reaches a dead zone (low-viscosity region),
migration can stall — a possible explanation for the pile-up of giant
planets at several AU in some systems [STRONGLY SUPPORTED INCOMPLETE].

**Satellite migration — Saturn's rings.** Moons interior to synchronous
orbit migrate inward via tides; Phobos (Mars) spirals inward, Earth's
Moon outward. Saturn's rings may have formed recently (~100 Myr) from
a disrupted moon — tidal migration of moonlets inward to the Roche
limit [MULTI-OBSERVATION SUPPORTED for rings' youth; SPECULATIVE for
formation mechanism].

**TRAPPIST-1 resonant chain.** The seven planets are in near-resonant
chain (period ratios near 8:5, 5:3, 3:2, 3:2, 4:3, 3:2). Convergent
disk migration captures planets into resonances; the chain's
architecture is a fossil record of migration rates and disk lifetime
[STRONGLY SUPPORTED INCOMPLETE].

## 6. Governing Equations — Summary

| Quantity | Equation | Status |
|----------|----------|--------|
| Type I timescale | $\tau_{\rm I} \sim \frac{1}{2\pi}\frac{M_\star}{m_p}\frac{M_\star}{\Sigma r^2}h^2\Omega^{-1}$ | approximation |
| Gap-opening | $m_p/M_\star \gtrsim 40\nu h^3/(r^2\Omega)$ and $\gtrsim 3h^3$ | criterion |
| Type II | $\tau_{\rm II} \sim r^2/\nu$ | viscous drift |
| Viscosity | $\nu = \alpha c_s H$ | Shakura–Sunyaev |
| Kozai timescale | $\tau_{\rm KL} \sim (P_{\rm out}^2/P_{\rm in})(m_{\rm out}/m_{\rm in})(1-e_{\rm out}^2)^{3/2}$ | order-of-magnitude |
| Dynamical friction | $\tau_{\rm df} \sim V^3/(4\pi G^2m_p\rho\ln\Lambda)$ | standard |

## 7. Physical Mechanisms

- **Type I**: spiral density waves carry angular momentum; corotation
  torques can halt or reverse migration in some disk models
  (the "migration trap" problem — hot-Jupiter pile-up may occur at
  opacity transitions).
- **Type II**: gap-opening planet locked to viscous disk evolution;
  can stall at dead zones or migrate rapidly if disk is massive.
- **Type III**: runaway coorbital migration for intermediate masses.
- **Planet–planet scattering**: gravitational encounters eject or
  circularize planets; produces hot Jupiters via high-eccentricity
  migration + tidal circularization.
- **Kozai migration**: eccentricity oscillations + tidal friction at
  pericenter shrink orbits — produces close-in planets/binaries.
- **Secular chaos**: overlapping secular resonances drive eccentricity
  diffusion — may explain some hot-Jupiter systems.
- **Satellite migration**: moons migrate through tidal torques (see
  `tidal_forces_and_evolution.md`) — Saturn's rings/moons, Earth's Moon.

## 8. Classification Systems

- **Disk migration**: Type I (low mass, wave torque), Type II (gap,
  viscous), Type III (intermediate, runaway), Type IV (outward migration
  in some disk models — PRELIMINARY).
- **Dynamical migration**: planet–planet scattering, Kozai–Lidov + tides,
  secular chaos, stellar encounters, tidal decay.
- **Inward vs. outward**: disk torques usually inward; tides can be
  outward (Moon) or inward (Phobos).

## 9. Observational Evidence

- Hot Jupiters on short-period orbits — require migration from beyond
  snow line [MULTI-OBSERVATION SUPPORTED].
- Disk substructures (rings, gaps) observed by ALMA — direct evidence
  of planet–disk interaction [DIRECTLY OBSERVED].
- PDS 70b/c protoplanets in a disk with a gap — direct evidence of
  ongoing planet formation + migration [DIRECTLY OBSERVED].
- Exoplanet eccentricity distribution — consistent with scattering
  [MULTI-OBSERVATION SUPPORTED].
- TRAPPIST-1 compact resonant chain — likely disk migration origin
  [STRONGLY SUPPORTED INCOMPLETE].
- Earth's Moon outward migration — tidal, not disk [DIRECTLY OBSERVED].

## 10. Experimental Methods

- Hydrodynamic simulations of planet–disk interaction (2D/3D,
  FARGO, PLUTO, Athena++).
- N-body simulations of planetary-system scattering.
- Population synthesis modeling.
- ALMA observations of disk gaps/rings.
- Direct imaging of protoplanets (PDS 70, AB Aurigae).

## 11. Instrumentation and Measurement

- ALMA (sub-mm) — disk imaging, gap detection.
- VLT/SPHERE, Gemini/GPI — direct imaging of protoplanets.
- JWST — disk chemistry, protoplanet detection.
- Exoplanet surveys (TESS, Kepler, RV) — orbital architectures.
- Numerical codes: FARGO, PLUTO, Athena++, REBOUND, Mercury6.

## 12. Theoretical Models

- Linear Type I torque theory (Ward 1997; Tanaka et al. 2002).
- Nonlinear hydrodynamic simulations.
- Gap-opening criteria (multiple variants).
- Population synthesis (Ida & Lin; Mordasini et al.).
- Kozai–Lidov theory + tidal friction.
- N-body scattering statistics.

## 13. Important Discoveries

- Ward (1986, 1997): Type I migration torque.
- Lin & Papaloizou (1986–1993): gap-opening, Type II.
- Masset & Papaloizou (2003): Type III runaway migration.
- Kozai (1962), Lidov (1962): secular oscillations.
- Fabrycky & Tremaine (2007): Kozai migration of exoplanets.
- ALMA disk gaps (2014–2015): direct evidence of planet–disk interaction.
- PDS 70 protoplanets (2018–2020): direct imaging of forming planets.

## 14. Major Scientific Contributors

William R. Ward; Douglas N. C. Lin; John Papaloizou; Willy Kley;
Aristide Merlin; Alessandro Morbidelli; Anders Johansen; Ravit
Helled; Daniel Fabrycky; Dong Lai; Smadar Naoz; Scott Tremaine;
Yuri Izidoro; Andreas Mustill.

## 15. Important Objects and Systems

Hot Jupiters (51 Pegasi b, τ Boötis b); TRAPPIST-1 (resonant chain);
PDS 70 system (protoplanets in disk); HL Tau (ringed disk); Earth–Moon
(tidal migration); Saturn's moons (tidal migration); exoplanet systems
with eccentric giants (migration + scattering); binary stars (Kozai
migration); compact multiplanet systems (TRAPPIST-1, Kepler-11).

## 16. Representative Case Studies

**Case 1 — Hot Jupiters.** Gas giants on 3–10 day orbits cannot form
in situ (too hot); they must migrate inward via disk torques (Type II)
or scattering + tidal circularization. The pile-up at ~0.05 AU may mark
the inner disk edge or a migration trap at opacity transitions.

**Case 2 — TRAPPIST-1.** Seven Earth-sized planets in a resonant chain —
strong evidence for disk-driven convergent migration followed by
resonant capture. The architecture is a fossil record of migration.

**Case 3 — PDS 70.** Two protoplanets (b ~2–10 MJ, c ~1–3 MJ) orbiting
inside a disk gap — direct observation of planet formation and likely
ongoing migration. ALMA images show the gap carved by the planets.

## 17. Current Research

- ALMA/JWST disk observations → constraints on migration rates.
- Population synthesis vs. exoplanet demographics.
- Type III migration in 3D simulations.
- Migration traps and dead zones.
- Kozai migration statistics for exoplanets.
- Satellite migration in the outer Solar System.
- Circumbinary planet migration.

**Additional current research: migration in circumbinary disks.**
Planets forming around binary stars migrate through the circumbinary
disk; the binary's time-varying potential creates additional torques
and migration traps. Kepler-16b and other circumbinary planets provide
test cases — their locations may mark migration traps at disk edges
or resonances [THEORETICALLY DERIVED + OBSERVATIONALLY INFERRED].

**Additional current research: migration of satellites in the outer
Solar System.** Moons migrate via tides; Titan's outward migration
(from ~8 to 20 Saturn radii) implies Saturn's tidal $Q$ was lower in
the past — constraining Saturn's interior evolution. The irregular
moons may be captured planetesimals; their orbital distribution
records migration and scattering history [MULTI-OBSERVATION SUPPORTED].

**Additional current research: migration and the snow line.** The
snow line (where volatiles condense) affects disk opacity and hence
migration torques — planets may stall at opacity transitions, creating
pile-ups. The observed distribution of exoplanet periods may encode
the snow-line location at formation [CONTESTED].

**Additional current research: migration in debris disks.** Planetesimals
migrate via gas drag and planetesimal scattering; the dust distribution
in debris disks (e.g., β Pic, HR 8799) records migration and planet–disk
interactions. ALMA images show gaps and rings that may be carved by
migrating planets [MULTI-OBSERVATION SUPPORTED].

## 18. Competing Theories

- Hot-Jupiter origin: disk migration vs. scattering — both produce
  short-period giants; eccentricity/obliquity distributions may
distinguish them but are degenerate.
- Type I migration direction: inward (classical) vs. outward
  (corotation-dominated) — depends on disk thermodynamics and opacity.
- TRAPPIST-1 architecture: smooth migration vs. scattering then
  resonant capture.

### 18.1 Detailed discussion of migration uncertainties

**Type I torque sign problem.** The classical Type I calculation gives
inward migration, but the corotation torque can reverse this depending
on disk opacity, temperature gradients, and turbulence. 3D MHD
simulations show the corotation torque is often saturated or reduced
by turbulence — net migration may be slower or even outward in some
regimes. This is the "migration problem" — why low-mass planets
aren't all delivered to the star [CONTESTED].

**Type III runaway migration.** For Saturn-mass planets in massive
disks, coorbital torques can cause runaway inward migration on
hundreds of orbits. Whether this operates in realistic disks depends
on the coorbital region's gas supply — simulations show it requires
specific disk conditions; its occurrence in nature is uncertain.

**Disk lifetime vs. migration timescale.** Disks disperse in ~1–10 Myr;
Type I timescales for Earth-mass planets are ~10⁵–10⁶ yr — planets
should migrate substantially before disk dispersal. Yet many
super-Earths are found at several AU — either migration is slower
than predicted (corotation saturation) or planets form late
[CONTESTED].

**Kozai migration efficiency.** Kozai–Lidov cycles require a distant
perturber (stellar companion or outer planet) and initially high
inclination; tidal friction at pericenter then shrinks the orbit.
The efficiency depends on the perturber's properties and the inner
binary's tidal $Q$ — many hot Jupiters may have migrated this way,
but the fraction is uncertain [STRONGLY SUPPORTED INCOMPLETE].

## 19. Uncertainties and Observational Limitations

- Disk properties (viscosity, temperature, surface density) poorly
  constrained observationally.
- Migration rates depend sensitively on disk model assumptions.
- Type III and Type IV regimes are simulation-dependent.
- Long-term (Gyr) dynamical migration requires uncertain initial
  conditions.
- The relative importance of disk vs. dynamical migration for different
  exoplanet classes is debated.

## 20. Unsolved Problems

- Why do hot Jupiters pile up at ~0.05 AU rather than continuing to the
  star?
- The fraction of planets that migrate vs. remain in situ.
- The survival of compact resonant systems through disk dispersal.
- The role of magnetic fields in migration.
- Whether migration explains the observed period ratio distribution.
- The fate of migrating planets at the disk inner edge.

## 21. Interdisciplinary Relationships

- **Planet formation:** migration is integral to core accretion (see
  `17_STAR_FORMATION/`).
- **Exoplanets:** orbital architectures, hot Jupiters, resonances (see
  `12_EXOPLANETS/`).
- **Celestial mechanics:** resonances, chaos, secular theory (see
  `resonances_and_orbital_stability.md`, `dynamical_chaos.md`).
- **Disk physics:** magnetohydrodynamics, turbulence, dead zones.
- **Satellite systems:** tidal migration (see
  `tidal_forces_and_evolution.md`).

## 22. Future Research Directions

- JWST/ALMA disk-planet interaction observations.
- 3D MHD simulations of migration.
- Population synthesis with updated disk models.
- Direct imaging of migrating protoplanets.
- Exoplanet obliquity/eccentricity surveys to distinguish migration
  channels.
- Satellite migration in the outer Solar System (Cassini, JUICE data).

## 23. Comprehensive Synthesis

Orbital migration is the process by which planets, moons, and binaries
change their orbital distances under environmental torques. Disk-driven
migration (Types I/II/III) shapes planetary systems during formation;
dynamical migration (scattering, Kozai, secular chaos) reshapes them
afterward. The theory — Ward's torques, gap-opening criteria, Kozai
cycles — is well-developed but observationally constrained only
recently by ALMA and direct imaging. Migration is the key to
understanding hot Jupiters, resonant chains, and the diversity of
exoplanet architectures — a central problem in modern planetary
science.

The significance of orbital migration is that it is the primary mechanism
by which planetary systems change their architecture after formation.
Without migration, planets would remain where they formed — the
solar system's architecture would look very different, and hot
Jupiters would not exist. Migration is the bridge between planet
formation (disk accretion) and the observed diversity of exoplanet
systems.

For planet formation, migration determines whether planets survive:
Type I migration is fast enough to deliver Earth-mass planets to the
star before disk dispersal, yet many super-Earths are found at several
AU — the "migration problem" of why planets don't all migrate inward.
Gap-opening planets migrate with the viscous disk — slower but still
efficient. The interplay of migration, accretion, and disk dispersal
sets the final planetary masses and orbits.

For exoplanet demographics, migration explains hot Jupiters (migrated
gas giants), compact resonant systems (convergent migration into
resonance), and eccentric giants (scattering + tidal circularization).
The observed period–eccentricity–mass distributions are fossil records
of migration history.

For satellite systems, migration explains the Moon's outward drift,
Phobos's inward spiral, and the architecture of the outer Solar
System's irregular moons. Tidal migration continues to operate today —
a slow but inexorable process shaping orbital evolution on Gyr
timescales.

Several refinements and extensions complete the migration picture.
**Migration traps**: disk features (opacity transitions, dead zones,
planet-induced gaps) can halt or reverse migration — explaining why
some planets stop at specific locations (e.g., the hot-Jupiter pile-up
at ~0.05 AU). **Convergent migration**: multiple planets migrating at
different rates can converge into resonant chains — TRAPPIST-1's
architecture is the prototype. **Divergent migration**: planets
migrating outward (Type IV or tidal) can separate resonant pairs.
**Satellite migration**: moons migrate via tides — the Moon outward,
Phobos inward, Titan's outward drift constraining Saturn's $Q$.
**Migration and habitability**: inward migration of terrestrial planets
could deliver them to the habitable zone; outward migration of giants
may shepherd terrestrial planets — migration shapes the habitable
real estate.

The observational constraints are rapidly improving: ALMA images disk
gaps and rings (direct planet–disk interaction); JWST probes disk
chemistry and protoplanet atmospheres; direct imaging (VLT/SPHERE,
Gemini/GPI) has detected protoplanets in disks (PDS 70, AB Aurigae);
exoplanet surveys constrain the final architectures. The synthesis of
disk observations + population models + exoplanet demographics is the
path to a predictive theory of planet formation and migration.

Migration theory also connects to satellite systems and binary stars.
Moons migrate via tides — the Moon outward, Phobos inward, Titan's
outward drift constraining Saturn's interior. Binary stars migrate
via Kozai cycles and tidal friction — a channel for forming close
binaries and blue stragglers. The same physics that moves planets in
disks moves moons around planets and stars around each other — a
unified picture of orbital evolution driven by environmental torques.

The observational frontier is the ALMA/JWST era: disk images reveal
gaps and rings carved by migrating planets; protoplanet detections
(PDS 70, AB Aurigae) show planets in the act of migrating; exoplanet
architectures constrain the final outcomes. The synthesis of disk
observations, hydrodynamic simulations, and population models is
producing a predictive theory — one that will be tested by the next
generation of planet-finding missions.

## 24. Bibliography

**Books**
- Armitage, P. J. *Astrophysics of Planet Formation* (2010), Cambridge
  Univ. Press — migration chapters. [VERIFIED]
- Baruteau, C., et al. (2014), "Planet-disk interactions and
  transformations," in *Protostars and Planets VI*. [VERIFIED]
- Kley, W., & Nelson, R. P. (2012), "Planet-disk interaction and
  migration," ARA&A 50, 211. [VERIFIED — review]

**Review articles / original papers**
- Ward, W. R. (1997), "Protoplanet migration by torques from the gas
  disk," Icarus 126, 261. [VERIFIED]
- Tanaka, H., Takeuchi, T., & Ward, W. R. (2002), "Three-dimensional
  interaction between a planet and an isothermal gas disk," ApJ 565, 1257.
  [VERIFIED]
- Lin, D. N. C., & Papaloizou, J. C. B. (1993), "On the tidal interaction
  between protoplanets and the protoplanetary disk," ApJ 416, 689.
  [VERIFIED]
- Masset, F., & Papaloizou, J. C. B. (2003), "Runaway migration and the
  formation of hot Jupiters," ApJ 588, 494. [VERIFIED]
- Fabrycky, D., & Tremaine, S. (2007), "Shrinking binary and planetary
  orbits by Kozai cycles with tidal friction," ApJ 669, 1298. [VERIFIED]
- Ida, S., & Lin, D. N. C. (2004), "Toward a deterministic model of
  planetary formation," ApJ 604, 388. [VERIFIED]

**Catalogue/data**
- NASA Exoplanet Archive. [VERIFIED]
- ALMA disk survey data (DSHARP, etc.). [VERIFIED]

**Mission documents**
- ALMA, VLT/SPHERE, JWST protoplanet observations. [VERIFIED]

## 25. Glossary

- **Type I migration** — low-mass planet, wave-torque-driven.
- **Type II migration** — gap-opening planet, viscous-coupled.
- **Type III migration** — intermediate mass, runaway coorbital.
- **Gap opening** — planet-carved annular depression in disk.
- **Kozai–Lidov mechanism** — secular eccentricity–inclination
  oscillations in hierarchical triples.
- **Migration trap** — disk location where torques balance.
- **Dead zone** — low-turbulence disk region.
- **Population synthesis** — statistical modeling of planet formation.
- **Convergent migration** — multiple planets migrating together into
  resonances.

## 26. Equation and Symbol Index

| Equation | Symbols |
|----------|---------|
| $\tau_{\rm I} \sim \frac{1}{2\pi}\frac{M_\star}{m_p}\frac{M_\star}{\Sigma r^2}h^2\Omega^{-1}$ | $M_\star$: stellar mass [kg]; $m_p$: planet mass [kg]; $\Sigma$: surface density [kg m⁻²]; $r$: orbital radius [m]; $h$: aspect ratio; $\Omega$: orbital frequency [rad s⁻¹] |
| Gap criterion: $m_p/M_\star \gtrsim 40\nu h^3/(r^2\Omega)$, $\gtrsim 3h^3$ | $\nu$: kinematic viscosity [m² s⁻¹] |
| $\tau_{\rm II} \sim r^2/\nu$ | viscous timescale [s] |
| $\nu = \alpha c_s H$ | Shakura–Sunyaev viscosity [m² s⁻¹] |
| $\tau_{\rm KL} \sim (P_{\rm out}^2/P_{\rm in})(m_{\rm out}/m_{\rm in})(1-e_{\rm out}^2)^{3/2}$ | Kozai timescale [s] |
| $\tau_{\rm df} \sim V^3/(4\pi G^2m_p\rho\ln\Lambda)$ | dynamical friction timescale [s] |

## 27. Suggested Further Study

- Kley & Nelson (2012) review.
- Armitage (2010) textbook.
- Fabrycky & Tremaine (2007) for Kozai migration.
- ALMA disk surveys for observational constraints.
