---
domain_id: AA-09-136
title: Solar Flares
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: solar-physics-agent
keywords: [solar flares, magnetic reconnection, X-ray flares, CME, space weather, flare classification]
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/09_SOLAR_PHYSICS/solar_flares.md
document_type: document
last_reviewed: 2026-11-24
---

# Solar Flares

## Abstract

Solar flares are sudden, intense releases of magnetic energy in the
solar atmosphere — the most energetic events in the solar system,
releasing up to ~10³² erg (10²⁵ J) in minutes to hours. They occur in
active regions where complex magnetic fields undergo reconnection,
heating plasma to ~10–20 MK and accelerating particles to near-light
speeds. Flares are classified by their soft X-ray flux (A, B, C, M,
X classes) and are the primary source of space weather disturbances
along with CMEs. This treatise covers flare physics, magnetic
reconnection, particle acceleration, flare classification, and their
impact on Earth and technology.

## 1. Definition and scope

This domain covers solar flares: sudden energy releases in the solar
atmosphere powered by magnetic reconnection, including flare
classification, energy release mechanisms, particle acceleration,
radiation (X-rays, UV, radio), and space weather impacts. It includes
the relationship between flares and CMEs but treats CMEs in detail
in `coronal_mass_ejections.md`. The broader magnetic field context is
in `solar_magnetic_fields.md`.

## 2. Historical origins

- **Carrington (1859)**: first observed white-light flare; associated
  with the largest geomagnetic storm on record; "the Carrington event."
- **Hale (1920s)**: spectroscopic observations of flares; identified
  emission lines from hot plasma.
- **Ellerman (1917)**: discovered Ellerman bombs — small chromospheric
  brightenings, now recognized as small-scale reconnection events.
- **Svestka (1960s–present)**: developed flare classification and
  physics; cataloged thousands of events.
- **Space missions (1960s–present)**: OSO, Skylab, SMM, GOES, RHESSI,
  SDO, Hinode — transformed flare observations.
- **RHESSI (2002–2018)**: hard X-ray imaging spectroscopy; revealed
  flare energy release sites and particle acceleration.
- **SDO/EVE, AIA (2010–present)**: multi-wavelength flare imaging.
- **Solar Orbiter, Parker Solar Probe (2018–present)**: in-situ
  measurements of flare-accelerated particles.

## 3. Development of understanding

Flares were initially seen as sudden brightenings in Hα. Space
observations revealed their multi-wavelength nature (radio, UV,
X-rays, gamma-rays). The realization that they are powered by magnetic
reconnection came from the observation that flare locations correlate
with strong magnetic field gradients and that the energy release is
impulsive. Modern observations (RHESSI, SDO, IRIS) show flares are
complex events with multiple energy release sites, particle
acceleration, and plasma heating.

## 4. Fundamental physical principles

1. **Magnetic reconnection.** When oppositely directed magnetic field
   lines meet, they reconnect, changing topology and releasing
   magnetic energy. This is the primary flare energy source.
2. **Energy release.** Magnetic energy density u_B = B²/2μ₀; for
   B ~ 1000 G = 0.1 T, u_B ~ 4×10³ J m⁻³. Flare volumes ~10²⁵–10²⁷ m³
   give energies ~10²⁵–10²⁹ J.
3. **Particle acceleration.** Reconnection electric fields and
   shock waves accelerate electrons and ions to relativistic speeds;
   produces hard X-rays (bremsstrahlung), gamma-rays (nuclear lines),
   and energetic particles.
4. **Plasma heating.** Reconnection heats plasma to ~10–20 MK;
   produces soft X-rays and EUV emission.
5. **Radiation.** Flares emit across the spectrum: radio (gyrosynchrotron,
   plasma emission), UV/EUV (lines), soft X-rays (thermal bremsstrahlung),
   hard X-rays (non-thermal bremsstrahlung), gamma-rays (nuclear lines).
6. **CME association.** Large flares are often (not always) associated
   with CMEs; the "flare-CME" relationship is complex.

## 5. Mathematical foundations

### 5.1 Magnetic energy release

The magnetic energy available for release:
$$E_B = \frac{B^2}{2\mu_0} V$$
For B = 1000 G = 0.1 T, V = 10²⁶ m³: E_B = 0.01/(2×1.257×10⁻⁶) ×
10²⁶ = 4×10³ × 10²⁶ = 4×10²⁹ J = 4×10³² erg — consistent with
large flare energies.

### 5.2 Reconnection rate

Sweet-Parker model: reconnection rate ~ v_A/R_m^{1/2}; slow for
solar conditions. Petschek model: faster reconnection with slow-mode
shocks. Modern models include plasmoid-mediated reconnection.

### 5.3 Flare classification

Soft X-ray flux at Earth (1–8 Å band, GOES):
- A class: <10⁻⁷ W m⁻²
- B class: 10⁻⁷–10⁻⁶ W m⁻²
- C class: 10⁻⁶–10⁻⁵ W m⁻²
- M class: 10⁻⁵–10⁻⁴ W m⁻²
- X class: >10⁻⁴ W m⁻²

X-class flares are the most energetic; X10 is 10× X1.

### 5.4 Particle acceleration

Fermi acceleration and direct electric field acceleration in
reconnection regions produce power-law energy distributions:
$$N(E) \propto E^{-\delta}$$
with δ ~ 2–7 depending on acceleration mechanism.

### 5.5 Hard X-ray emission

Non-thermal electrons accelerated in flare produce hard X-rays by
bremsstrahlung:
$$I(\epsilon) \propto \int N(E) \sigma(\epsilon,E) dE$$
The hard X-ray spectrum reveals the electron energy distribution.

Worked example — flare energy: X10 flare releases ~10³² erg in
~10³ s → power ~10²⁹ erg s⁻¹ ~ 10²² W. If 10% goes to accelerated
electrons, that's 10²¹ W in electrons; at ~100 keV per electron,
that's ~10³⁵ electrons/s — comparable to observed electron fluxes.

## 6. Physical mechanisms

### 6.1 Flare phases

- **Precursor phase**: gradual brightening; magnetic field evolves.
- **Impulsive phase**: rapid energy release; hard X-rays, gamma-rays,
  particle acceleration; lasts ~minutes.
- **Gradual phase**: soft X-ray emission; plasma heating and
  evaporation; lasts ~hours.

### 6.2 Magnetic reconnection

- Occurs in current sheets where field gradients are large.
- Sweet-Parker: slow reconnection; Petschek: fast reconnection.
- Plasmoid-mediated reconnection: current sheet breaks into islands;
  fast reconnection.
- Reconnection drives flare energy release and particle acceleration.

### 6.3 Particle acceleration

- **Direct acceleration**: electric fields in reconnection region.
- **Shock acceleration**: flare-driven shocks accelerate particles.
- **Turbulent acceleration**: MHD turbulence accelerates particles.
- Produces electrons (hard X-rays) and ions (gamma-rays, SEPs).

### 6.4 Plasma heating and evaporation

- Reconnection heats plasma to ~10–20 MK.
- Chromospheric evaporation: heated plasma expands upward, filling
  flare loops.
- Soft X-ray emission from hot plasma.

### 6.5 Flare-CME relationship

- Large flares often associated with CMEs; not all flares produce
  CMEs and not all CMEs have flares.
- "Eruptive" flares (with CME) vs. "confined" flares (no CME).
- The relationship depends on magnetic field configuration and
  stability.

## 7. Classification systems

- By soft X-ray flux: A, B, C, M, X classes.
- By location: disk center (Earth-directed), limb (off-limb),
  behind limb.
- By association: eruptive (with CME), confined (no CME).
- By morphology: compact (loop-top), two-ribbon, three-ribbon.
- By duration: impulsive (<1 hr), gradual (>1 hr).
- By energy: microflares, nanoflares, normal flares, giant flares.

## 8. Observational evidence

- **Soft X-rays**: GOES monitors 1–8 Å flux; flare classification.
  DIRECTLY OBSERVED.
- **Hard X-rays**: RHESSI imaging spectroscopy; particle acceleration.
  DIRECTLY OBSERVED.
- **EUV**: SDO/AIA multi-wavelength imaging; plasma heating.
  DIRECTLY OBSERVED.
- **UV**: IRIS spectroscopy; chromospheric response.
  DIRECTLY OBSERVED.
- **Radio**: gyrosynchrotron, plasma emission; particle acceleration.
  DIRECTLY OBSERVED.
- **Gamma-rays**: nuclear lines (e.g., 2.223 MeV neutron capture);
  ion acceleration. DIRECTLY OBSERVED (rare events).
- **In-situ particles**: solar energetic particles (SEPs) at L1,
  Parker Solar Probe, Solar Orbiter. DIRECTLY OBSERVED.

## 9. Experimental methods

- **X-ray spectroscopy**: soft and hard X-ray spectroscopy.
- **EUV/UV imaging**: multi-wavelength imaging of plasma response.
- **Radio spectroscopy**: dynamic spectra of radio bursts.
- **Magnetography**: photospheric magnetic field measurements.
- **In-situ measurements**: solar energetic particles.
- **3D MHD simulations**: reconnection, particle acceleration.

## 10. Instrumentation and measurement

- **GOES/XRS**: soft X-ray flux monitoring; flare classification.
- **SDO/EVE, AIA**: EUV spectroscopy and imaging.
- **RHESSI**: hard X-ray imaging spectroscopy (2002–2018).
- **Hinode/XRT, EIS**: X-ray and EUV spectroscopy.
- **IRIS**: UV spectroscopy of chromospheric response.
- **STEREO**: dual-spacecraft flare observations.
- **Solar Orbiter**: remote sensing + in-situ particle measurements.
- **Parker Solar Probe**: in-situ measurements of flare-accelerated
  particles.
- **Ground-based**: radio telescopes (e.g., Nobeyama, RATAN, LOFAR,
  MWA); Hα telescopes.

## 11. Theoretical models

- **Reconnection models**: Sweet-Parker, Petschek, plasmoid-mediated
  reconnection.
- **Particle acceleration models**: direct acceleration, shock
  acceleration, turbulent acceleration.
- **Flare loop models**: magnetic reconnection in coronal loops;
  chromospheric evaporation.
- **CME-flare models**: flux rope eruption; torus instability;
  breakout model.
- **MHD simulations**: 3D simulations of reconnection and flare
  dynamics.

## 12. Important discoveries

- **Carrington event (1859)**: first white-light flare; largest
  geomagnetic storm on record.
- **Flare classification**: GOES soft X-ray classes (A–X).
- **Hard X-ray emission**: revealed particle acceleration in flares.
- **Gamma-ray lines**: nuclear lines from accelerated ions.
- **CME-flare association**: large flares often associated with
  CMEs.
- **Ellerman bombs**: small chromospheric reconnection events.
- **UV bursts**: IRIS discovered small-scale reconnection events.
- **Super-arcs**: large-scale magnetic reconnection events.

## 13. Major scientific contributors

Carrington (first flare), Hale (spectroscopic observations),
Ellerman (Ellerman bombs), Svestka (flare classification),
Parker (reconnection theory), Sweet (Sweet-Parker model),
Petschek (fast reconnection), Lin (hard X-ray bremsstrahlung),
Hudson (flare physics), Fletcher (flare review), Benz (radio
bursts), Aschwanden (flare models), Shibata (reconnection models),
Takasao (MHD simulations).

## 14. Important objects and systems

- Solar flares: sudden energy releases in active regions.
- Active regions: magnetic flux emergence sites; flare sources.
- Flare loops: magnetic loops heated by reconnection.
- Solar energetic particles (SEPs): accelerated particles.
- Space weather: flare effects on Earth and technology.

## 15. Representative case studies

- **Carrington event (1859)**: X-class flare equivalent; caused
  worldwide telegraph disruptions; aurorae visible at low latitudes.
- **Halloween storms (2003)**: series of X-class flares and CMEs;
  affected satellites and power grids.
- **SOL2012-07-23**: extreme flare + CME; fastest CME on record
  (~3000 km s⁻¹).
- **X1.1 flare (2014)**: typical X-class event; well-observed by
  SDO, RHESSI, IRIS.
- **Microflares/nanoflares**: small-scale reconnection events;
  may contribute to coronal heating.
- **Ellerman bombs**: small chromospheric brightenings; now
  recognized as reconnection events.

## 16. Current research

- Flare energy release mechanism: reconnection vs. turbulence vs.
  wave-particle interactions.
- Particle acceleration: how are particles accelerated to
  relativistic speeds?
- CME-flare relationship: when do flares produce CMEs?
- Small-scale reconnection events (microflares, nanoflares,
  Ellerman bombs, UV bursts).
- Flare prediction: can we predict flare occurrence and magnitude?
- Space weather forecasting: improving flare and SEP predictions.

## 17. Competing theories / unresolved tensions

- **Reconnection rate**: Sweet-Parker vs. Petschek vs. plasmoid-
  mediated — which applies in flares?
- **Particle acceleration**: direct vs. shock vs. turbulent —
  which dominates?
- **CME-flare relationship**: when do flares produce CMEs? What
  determines eruptive vs. confined?
- **Coronal heating**: do nanoflares contribute significantly?

## 18. Uncertainties and observational limitations

- Reconnection occurs at scales below resolution; we see only
  consequences.
- Particle acceleration mechanisms are inferred from radiation,
  not directly observed.
- The magnetic field in the corona is not directly measured
  (only extrapolated).
- Small-scale events below resolution limits.
- The relationship between flares and CMEs is complex and not
  fully understood.
- Flare prediction has limited skill.

## 19. Unsolved problems

1. What is the exact mechanism of magnetic reconnection in flares?
2. How are particles accelerated to relativistic speeds?
3. What determines whether a flare produces a CME?
4. Can we predict flare occurrence and magnitude accurately?
5. What is the role of small-scale reconnection in coronal heating?
6. How do flares affect Earth's atmosphere and technology?

## 20. Interdisciplinary relationships

- Plasma physics: reconnection, MHD, particle acceleration.
- Nuclear physics: gamma-ray lines from accelerated ions.
- Space physics: space weather, magnetosphere interactions.
- Climate science: solar influence via flares and CMEs.
- Technology: satellite, power grid, communication impacts.
- High-energy astrophysics: analogous processes in other systems.

## 21. Future research directions

- Solar Orbiter remote sensing + in-situ flare observations.
- Parker Solar Probe measurements of flare-accelerated particles.
- Next-generation X-ray instruments (e.g., STIX on Solar Orbiter).
- Improved 3D MHD simulations of reconnection.
- Better flare prediction methods.
- Connection between flares and CMEs.
- Space weather forecasting improvements.

## 22. Comprehensive synthesis

Solar flares are the most energetic events in the solar system,
powering by magnetic reconnection in active regions. They heat plasma
to ~10–20 MK, accelerate particles to relativistic speeds, and emit
across the electromagnetic spectrum. Classified by soft X-ray flux
(A–X), flares are the primary source of space weather disturbances.
Modern observations (RHESSI, SDO, IRIS, Solar Orbiter) reveal their
complex physics, while 3D MHD simulations are beginning to reproduce
reconnection and particle acceleration. Flares remain a major
challenge for space weather forecasting and a key to understanding
magnetic energy release in astrophysics.

## 23. Extended physical treatment

### 23.1 Detailed flare energetics and classification

Flares release up to ~10³² erg (10²⁵ J) — equivalent to ~20 million
nuclear warheads or the energy the Sun radiates in ~0.1 s. The
energy comes from the coronal magnetic field, which stores
u_B = B²/2μ₀ ~ 4×10³ J m⁻³ for B ~ 1000 G; over a flare volume
~10²⁵–10²⁷ m³ this gives ~10²⁵–10²⁹ J available.

Soft X-ray classification (GOES 1–8 Å flux at Earth):
- A class: <10⁻⁷ W m⁻² (10⁻⁴ erg cm⁻² s⁻¹); frequent, weak
- B class: 10⁻⁷–10⁻⁶; minor
- C class: 10⁻⁶–10⁻⁵; moderate; may cause radio blackouts
- M class: 10⁻⁵–10⁻⁴; strong; radiation storms, aurorae
- X class: >10⁻⁴; extreme; X10 = 10× X1; severe space weather

The distribution is power-law: many small flares, few large ones.
Microflares (~10²⁷ erg) and nanoflares (~10²⁴ erg) may dominate the
total energy budget and contribute to coronal heating.

### 23.2 Detailed flare phases and morphology

**Precursor phase** (~minutes to hours): gradual brightening; magnetic
field evolves; flux emergence or cancellation.

**Impulsive phase** (~minutes): rapid energy release; hard X-rays,
gamma-rays, particle acceleration; non-thermal emission dominates.

**Gradual phase** (~hours): soft X-rays; thermal emission from hot
plasma; chromospheric evaporation fills flare loops; cooling.

**Morphology:**
- Compact flares: single loop; small scale.
- Two-ribbon flares: classic; ribbons separate as reconnection
  proceeds; most common for large flares.
- Three-ribbon flares: complex; multiple reconnection sites.
- Long-duration events (LDEs): gradual phase >1 hr; often eruptive.

### 23.3 Detailed magnetic reconnection in flares

Reconnection occurs in current sheets where field gradients are
large:

- **Sweet-Parker**: slow; rate ~v_A/√R_m ~ 1–10 m s⁻¹; too slow for
  flare timescales.
- **Petschek**: fast; rate ~v_A ln R_m; requires specific geometry.
- **Plasmoid-mediated**: current sheet breaks into islands; each
  island reconnection is fast; observed in flare simulations and
  possibly in observations.
- **Turbulent reconnection**: MHD turbulence enhances reconnection;
  may explain fast rates.

The reconnection site is typically at the top of flare loops;
energetic particles stream down to chromosphere (hard X-ray
footpoints) and up into corona (loop-top sources).

### 23.4 Detailed particle acceleration

Flares accelerate electrons and ions to relativistic speeds:

- **Direct acceleration**: electric fields in reconnection region;
  produces power-law spectra.
- **Shock acceleration**: flare-driven shocks; Fermi mechanism;
  produces power-law with δ ~ 2–7.
- **Turbulent acceleration**: stochastic acceleration by MHD
  turbulence.
- **Stochastic acceleration**: wave-particle interactions.

Observational signatures:
- **Hard X-rays**: bremsstrahlung from non-thermal electrons;
  reveals electron spectrum.
- **Gamma-rays**: nuclear lines from accelerated ions (e.g.,
  2.223 MeV neutron capture on ¹H; 4.44 MeV ¹²C line).
- **SEPs**: solar energetic particles at 1 AU; delayed arrival.
- **Type III radio bursts**: electron beams along field lines.

### 23.5 Detailed flare-CME relationship

Large flares are often associated with CMEs:

- **Eruptive flares**: with CME; flux rope eruption; most energetic.
- **Confined flares**: no CME; overlying field too strong; energy
  released but plasma trapped.
- **Relationship**: not all flares produce CMEs; not all CMEs have
  flares; depends on magnetic field configuration and stability.
- **"Eruptive" criterion**: flux rope must overcome overlying field;
  torus instability threshold.

### 23.6 Detailed flare diagnostics

- **Soft X-rays**: GOES monitors thermal emission; flare class.
- **Hard X-rays**: RHESSI imaging spectroscopy; particle
  acceleration; non-thermal emission.
- **EUV**: SDO/AIA multi-wavelength; plasma heating; loop dynamics.
- **UV**: IRIS spectroscopy; chromospheric response.
- **Radio**: gyrosynchrotron (electrons), plasma emission,
  type II/III bursts.
- **Gamma-rays**: nuclear lines; ion acceleration.
- **White light**: flare ribbons in Hα.

### 23.7 Detailed flare prediction

Flare prediction remains challenging:

- **Precursor methods**: magnetic field complexity, flux emergence,
  shearing motions.
- **Machine learning**: train on historical data; predict flare
  probability and magnitude.
- **Physical models**: magnetic free energy, current helicity,
  twist.
- **Skill**: moderate for occurrence, poor for exact timing and
  magnitude.

### 23.8 Detailed flare observations

- **Soft X-rays**: GOES 1–8 Å; flare class; thermal emission.
- **Hard X-rays**: RHESSI imaging spectroscopy; particle acceleration.
- **EUV**: SDO/AIA; plasma heating; loop dynamics.
- **UV**: IRIS; chromospheric response; reconnection.
- **Radio**: gyrosynchrotron, plasma emission; type II/III bursts.
- **Gamma-rays**: nuclear lines; ion acceleration.
- **White light**: Hα ribbons; chromospheric emission.

### 23.9 Detailed flare models

- **Reconnection models**: Sweet-Parker, Petschek, plasmoid-mediated.
- **Loop models**: magnetic reconnection in coronal loops;
  chromospheric evaporation.
- **CME-flare models**: flux rope eruption; torus instability;
  breakout model.
- **MHD simulations**: 3D reconnection; particle acceleration.

### 23.10 Detailed flare energetics

- **Total energy**: ~10²⁷–10³² erg; power-law distribution.
- **Electrons**: ~10³⁶–10³⁸ electrons; ~10–100 keV energies.
- **Ions**: ~10³⁵–10³⁷ ions; ~MeV–GeV energies.
- **Plasma**: ~10²⁵–10²⁷ m³; T ~ 10–20 MK.

### 23.11 Detailed flare particle acceleration

- **Direct acceleration**: electric fields in reconnection.
- **Shock acceleration**: flare-driven shocks; Fermi mechanism.
- **Turbulent acceleration**: stochastic; MHD turbulence.
- **Observations**: hard X-rays (electrons), gamma-rays (ions),
  SEPs (escape).

### 23.12 Detailed flare-CME relationship

- **Eruptive flares**: with CME; flux rope eruption.
- **Confined flares**: no CME; overlying field too strong.
- **Relationship**: not all flares produce CMEs; depends on
  magnetic configuration.

### 23.13 Detailed flare space weather

- **Radiation storms**: SEPs from flares.
- **Ionospheric effects**: EUV/X-ray ionization.
- **Radio blackouts**: D-region absorption.
- **Satellite effects**: energetic particles.

### 23.14 Detailed flare prediction

- **Precursor methods**: magnetic complexity, flux emergence.
- **Machine learning**: train on historical data.
- **Physical models**: magnetic free energy, current helicity.
- **Skill**: moderate for occurrence, poor for timing.

### 23.15 Detailed flare research frontiers

- Reconnection mechanism
- Particle acceleration
- CME-flare relationship
- Small-scale events (nanoflares)
- Flare prediction
- Space weather forecasting

## 27. Flare morphology: ribbons, loops, and arcades

Solar flares exhibit a characteristic morphology that reveals their
physical origin in magnetic reconnection. The **two-ribbon flare**
is the canonical morphology: two bright ribbons of emission appear
on opposite sides of the magnetic polarity inversion line (PIL),
separating and moving apart as the flare progresses. The ribbons
mark the footpoints of newly reconnected magnetic field lines that
have been heated and filled with energetic particles; the separation
of the ribbons measures the rate of reconnection — faster
reconnection produces faster ribbon separation. The **post-flare
loop arcade** — a series of hot, bright loops connecting the
ribbons — forms as the reconnected field lines cool and drain;
the arcade's height and temperature decrease with time, and its
morphology reveals the three-dimensional structure of the
reconnected field. **Compact flares** are small, impulsive events
without clear ribbons or arcades, often associated with emerging
flux or small-scale reconnection. **Long-duration events (LDEs)**
are large flares with extended gradual phases lasting hours,
characterized by sustained soft X-ray emission and often associated
with CMEs and eruptive filaments. The **filament eruption** — the
lifting off of a cool, dense prominence — is frequently the trigger
for the largest flares; the filament's magnetic field is destabilized
by reconnection or ideal MHD instability, and its eruption drives
the flare and CME. These morphologies are DIRECTLY OBSERVED and
provide the observational basis for flare classification and
physical modeling.

## 28. Flare energetics and timescales

Solar flares span an enormous range of energies and timescales.
The energy release — primarily magnetic energy converted to
kinetic and thermal energy of particles and plasma — ranges from
~10^20 erg for microflares to ~10^32 erg for the largest events;
the distribution follows a power law with index ~1.5–2, meaning
that smaller events are more frequent but larger events release
more total energy. The **impulsive phase** — the initial burst of
hard X-ray and microwave emission lasting seconds to minutes —
is produced by nonthermal electrons accelerated in the reconnection
region and precipitating into the chromosphere; the **gradual
phase** — the extended soft X-ray emission lasting tens of minutes
to hours — is produced by thermal emission from the heated
coronal plasma as it cools and drains. The **Neupert effect** —
the empirical correlation between the time derivative of the soft
X-ray flux and the hard X-ray flux — is interpreted as evidence
that the same electron beam that produces the hard X-rays also
heats the plasma that produces the soft X-rays; it is one of the
strongest constraints on flare physics. The total energy budget
includes kinetic energy of CMEs (~10^30–10^32 erg for large
events), thermal energy of the heated plasma (~10^29–10^31 erg),
and nonthermal particle energy (~10^28–10^30 erg); the relative
proportions vary with event size and morphology.

## 29. Flare diagnostics across the spectrum

Solar flares are observed across the entire electromagnetic
spectrum, each wavelength probing different aspects of the
physics. **Hard X-rays** (20–300 keV) are produced by nonthermal
bremsstrahlung from energetic electrons colliding with the
dense chromosphere; they trace the electron beam's energy
spectrum and the footpoint locations of the reconnected field
lines. **Soft X-rays** (0.1–10 keV) are produced by thermal
bremsstrahlung from the hot coronal plasma (~10–30 MK); they
trace the heated plasma's temperature and emission measure.
**Extreme ultraviolet (EUV)** emission (10–100 nm) is produced
by spectral lines of highly ionized ions (Fe IX–Fe XXIV) that
are sensitive to temperature and density; it traces the
transition region and corona and is the primary diagnostic of
flaring plasma morphology. **Radio bursts** — from metric
(50–500 MHz) to microwave (1–20 GHz) — are produced by
nonthermal electrons spiraling in magnetic fields (gyroresonance
and synchrotron emission) and by plasma emission processes;
their spectral and temporal characteristics reveal the electron
distribution and the magnetic field strength. **H-alpha**
(6563 Å) emission traces the chromospheric response to the
energy deposition, showing the flare ribbons and the
post-flare loops. **Gamma-rays** (>100 keV) are produced by
the decay of neutral pions created in nuclear interactions of
energetic protons with the chromosphere; they trace the ion
acceleration component that is much smaller than the electron
component but energetically important for the most powerful
events. Each diagnostic provides a complementary view of the
same physical process, and their combination constrains the
flar(e) model.

## 30. Flare heating mechanisms

The mechanism by which flares heat the corona and chromosphere
is a central question in solar physics. The leading candidates
are: (1) **electron beam heating** — nonthermal electrons
accelerated in the reconnection region precipitate along field
lines and deposit their energy in the dense chromosphere,
heating it to ~10^4–10^5 K and driving evaporation that fills
the coronal loops with hot plasma; this is supported by the
Neupert effect and the hard X-ray footpoint sources; (2) **Alfvénic
heating** — Alfvén waves generated by reconnection propagate
along field lines and dissipate their energy through wave–particle
interactions and turbulence, heating the plasma without requiring
particle precipitation; this is supported by observations of
nonthermal broadening and by simulations that reproduce flare
spectra; and (3) **conductive heating** — heat conducted from
the reconnection site along field lines to the chromosphere,
driving evaporation; this is important for the gradual phase
but insufficient for the impulsive phase. The relative
contributions of these mechanisms likely vary with flare
size and morphology, and the answer may be that all three
operate simultaneously with different weights. The **chromospheric
evaporation** — the upward flow of heated plasma driven by the
deposited energy — is observed as blueshifts in EUV lines
and is a key part of the flare's energy transport.

## 31. Stellar analogs: superflares and M-dwarf flares

Solar flares are not unique to the Sun. **Superflares** on
Sun-like stars — events with energies up to ~10^34–10^35 erg,
thousands to millions of times more energetic than the largest
solar flares — have been observed by Kepler and TESS on G and
K dwarfs; their existence challenges the assumption that solar
flares are the upper limit of stellar activity. **M-dwarf
flares** — events on the smallest and most common stars — are
more frequent and more energetic relative to the star's
luminosity, with some events releasing ~10^32–10^33 erg in
minutes; they are driven by the same magnetic reconnection
physics but in stars with stronger magnetic fields and more
rapid rotation. **Stellar flares** on young, rapidly rotating
stars can be orders of magnitude more energetic than solar
flares, and their frequency decreases with age as the star's
rotation slows and its dynamo weakens. The connection between
solar and stellar flares is provided by the same physics —
magnetic reconnection, particle acceleration, and plasma
heating — but the stellar context reveals that the Sun's
activity is actually moderate compared to younger or more
active stars. Understanding stellar flares is essential for
assessing the habitability of exoplanets around active stars
and for understanding the full range of magnetic activity
in the galaxy.

## 32. Flare-CME association and space-weather impact

Not all flares produce CMEs, and not all CMEs produce flares,
but the association is strong for the largest events. The
**flare-CME association rate** increases with flare class: most
X-class flares are associated with CMEs, while smaller M and C
flares rarely are. The physical connection is that both are
driven by the same magnetic free energy in the corona; whether
the energy is released as a flare (reconnection heating and
particle acceleration) or as a CME (large-scale eruption) or
both depends on the magnetic topology and the stability of the
system. Large two-ribbon flares are often accompanied by
filament eruptions and CMEs; compact flares are usually not.
The **CME speed** correlates with the flare's peak soft X-ray
flux and with the magnetic field strength of the source region;
the fastest CMEs (~2000–3000 km/s) are associated with the most
energetic flares. For space weather, the flare's X-ray flux
(GOES class) is a real-time indicator of the radiation-hazard
level, while the CME's speed and direction determine the
geomagnetic-storm potential; the two together define the
space-weather impact of a solar eruption.

## 33. Summary of flare physics

Solar flares are the most energetic events in the solar system,
powering the release of stored magnetic energy through reconnection,
particle acceleration, and plasma heating. They are observed across
the electromagnetic spectrum, from radio bursts to gamma-rays, and
they exhibit a characteristic morphology of two ribbons and a
post-flare loop arcade. Their energetics span orders of magnitude,
from microflares to the largest events that can affect Earth's
space environment. The mechanisms of energy release — electron
beams, Alfvén waves, and conduction — are still being refined,
but the basic picture of magnetic reconnection driving the flare
is well established. Solar flares are not unique to the Sun;
stars throughout the galaxy produce similar or more energetic
events, making flare physics a universal process of stellar
magnetism.

They are the visible manifestation of the Sun's magnetic dynamo
at work, and their study continues to reveal new physics about
plasma, magnetic fields, and stellar activity.

Every flare is a laboratory for extreme plasma physics, and every
observation brings us closer to understanding the magnetic universe.

The Sun's flares are not just local events; they are cosmic
phenomena that connect the star to its heliosphere and to the
planets.

They are the most dramatic expressions of solar activity.

And they remain at the frontier of solar physics research.

Their study is essential for understanding the Sun and its influence.

They continue to challenge and inspire.
## 24. Bibliography

### Books
- Stix, M., *The Sun: An Introduction* (Springer, 2nd ed. 2002).
- Priest, E., *Solar Magnetohydrodynamics* (Dordrecht, 1982).
- Aschwanden, M., *Physics of the Solar Corona* (Springer, 2004).
- Fletcher, L., et al., "An observational overview of solar flares,"
  SSRv 159, 19 (2011).
- Shibata, K., & Magara, T., "Solar flares: magnetohydrodynamic
  processes," Living Rev. Sol. Phys. 8, 6 (2011).

### Review articles
- Fletcher, L., et al., "An observational overview of solar flares,"
  SSRv 159, 19 (2011).
- Shibata, K., & Magara, T., "Solar flares: magnetohydrodynamic
  processes," Living Rev. Sol. Phys. 8, 6 (2011).
- Benz, A. O., "Flare observations," Living Rev. Sol. Phys. 5, 1
  (2008).
- Lin, R. P., "The solar flare hard X-ray burst,"
  SSRv 93, 421 (2000).
- Aschwanden, M. J., "Physics of solar flares," in *The Sun*
  (Cambridge, 2004).
- Hudson, H. S., "Solar flares and coronal mass ejections,"
  ARA&A 49, 19 (2011).

### Original papers
- Carrington, R. C., "Description of a singular appearance seen on
the sun on September 1, 1859," Mon. Not. R. Astron. Soc. 20, 13
  (1859).
- Hale, G. E., "Spectroscopic observations of solar prominences,"
  ApJ 28, 315 (1908).
- Ellerman, F., "Hα and calcium flare," ApJ 46, 298 (1917).
- Svestka, Z., "Solar flares," D. Reidel (1976).
- Sweet, P. A., "The neutral point theory of solar flares,"
  in *Electromagnetic Phenomena in Cosmical Physics* (1958).
- Petschek, H. E., "The mechanism of flares," in *The Physics of
  Solar Flares* (1964).
- Lin, R. P., & Hudson, H. S., "Nonthermal processes in solar
  flares," SSRv 93, 421 (2000).
- Krucker, S., et al., "Hard X-ray emission from partial
  coronal mass ejection events," ApJ 681, 644 (2008).
- Shibata, K., et al., "Observations of plasmoid ejections in the
  solar corona," Nature 438, 500 (2005).

### Mission documents / data releases
- GOES/XRS data via NOAA.
- RHESSI data archive.
- SDO/EVE, AIA data via JSOC.
- Hinode/XRT, EIS data via JAXA/NAOJ.
- IRIS data via NASA/LMSAL.
- Solar Orbiter/STIX data via ESA.
- Parker Solar Probe data via NASA/SSC.

### Web resources
- Living Reviews in Solar Physics; NASA Heliophysics Science
  Division; NOAA Space Weather Prediction Center.

## 24. Glossary

- **Solar flare**: sudden release of magnetic energy in solar
  atmosphere.
- **Reconnection**: change in magnetic field topology releasing
  energy.
- **Impulsive phase**: rapid energy release; hard X-rays, particles.
- **Gradual phase**: soft X-ray emission; plasma heating.
- **GOES class**: soft X-ray flux classification (A, B, C, M, X).
- **Ellerman bomb**: small chromospheric brightening; reconnection.
- **UV burst**: small-scale reconnection event.
- **Solar energetic particles (SEPs)**: accelerated particles.
- **Chromospheric evaporation**: heated plasma expands upward.
- **Two-ribbon flare**: flare with two ribbons of emission.
- **Eruptive flare**: flare associated with CME.
- **Confined flare**: flare without CME.

## 25. Equation and symbol index

- E_B = B²V/(2μ₀) — magnetic energy
- v_A = B/√(μ₀ρ) — Alfvén speed
- N(E) ∝ E^{−δ} — particle energy distribution
- I(ε) ∝ ∫N(E)σ(ε,E)dE — bremsstrahlung spectrum
- GOES class: A <10⁻⁷, B 10⁻⁷–10⁻⁶, C 10⁻⁶–10⁻⁵,
  M 10⁻⁵–10⁻⁴, X >10⁻⁴ W m⁻²

Symbols: B (magnetic field, T), μ₀ (permeability), V (volume),
ρ (density), v_A (Alfvén speed), N(E) (particle number), δ
(spectral index), ε (photon energy), σ (cross-section).

## 26. Suggested further study

- Stix (2002) for general solar physics.
- Priest (1982) for MHD and reconnection.
- Fletcher et al. (2011) for flare review.
- Shibata & Magara (2011) for MHD processes.
- Benz (2008) for radio bursts.

