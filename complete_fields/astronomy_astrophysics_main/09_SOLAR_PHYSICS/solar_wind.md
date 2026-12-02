---
domain_id: AA-09-138
title: Solar Wind
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: solar-physics-agent
keywords: [solar wind, Parker model, heliosphere, solar wind acceleration, fast slow wind, Alfvén waves]
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/09_SOLAR_PHYSICS/solar_wind.md
document_type: document
last_reviewed: 2026-11-24
---

# Solar Wind

## Abstract

The solar wind is a continuous outflow of plasma and magnetic field
from the Sun's corona into interplanetary space — a supersonic stream
of charged particles that fills the heliosphere and shapes the
interactions between the Sun and the planets. With speeds of
~300–800 km s⁻¹, densities of ~1–10 cm⁻³ at Earth, and temperatures
of ~10⁵ K, it carries the Sun's magnetic field outward and drives
space weather. The solar wind has two components: fast wind
(~750–800 km s⁻¹) from coronal holes and slow wind (~300–500 km s⁻¹)
from streamer boundaries and active regions. This treatise covers
solar wind physics, acceleration mechanisms, structure, and its role
in heliophysics.

## 1. Definition and scope

This domain covers the solar wind: the supersonic outflow of plasma
and magnetic field from the solar corona into interplanetary space,
including its acceleration, structure (fast/slow components), magnetic
field, composition, and interaction with planets. It includes the
coronal connection but treats coronal heating in `solar_corona.md`
and CMEs in `coronal_mass_ejections.md`. The heliospheric context is
in `solar_terrestrial_interactions.md`.

## 2. Historical origins

- **Biermann (1946)**: predicted solar wind from comet tail
  observations; ion tails point away from Sun regardless of comet
  motion.
- **Parker (1958)**: theoretical model of the solar wind; predicted
  supersonic outflow driven by coronal heating.
- **Mariner 2 (1962)**: first direct measurements of solar wind;
  confirmed Parker's predictions (speed ~400–500 km s⁻¹, density
  ~5 cm⁻³).
- **Pioneer 6–11 (1965–1992)**: solar wind measurements at various
  distances.
- **Voyager 1–2 (1977–present)**: solar wind at Jupiter, Saturn,
  and beyond; termination shock crossing.
- **Ulysses (1990–2009)**: high-latitude solar wind measurements;
  revealed latitude dependence.
- **SOHO, ACE, Wind (1995–present)**: L1 monitors of solar wind.
- **Parker Solar Probe (2018–present)**: measurements within ~10 R⊙.
- **Solar Orbiter (2020–present)**: in-situ + remote sensing.

## 3. Development of understanding

The solar wind was initially a theoretical prediction (Parker 1958).
Mariner 2 confirmed its existence. Subsequent missions revealed its
structure: fast/slow components, latitude dependence, magnetic field
structure, and composition variations. The realization that coronal
holes produce fast wind and streamers produce slow wind connected
coronal structure to heliospheric structure. Parker Solar Probe's
measurements within ~10 R⊙ revealed the sub-Alfvénic solar wind region
and the acceleration mechanism.

## 4. Fundamental physical principles

1. **Thermal pressure acceleration.** Coronal heating creates high
   pressure; plasma expands outward; converts thermal energy to
   kinetic energy.
2. **Magnetic field effects.** The coronal magnetic field channels
   the wind; open field lines allow escape; closed loops trap plasma.
3. **Alfvén wave acceleration.** Alfvén waves carry energy and
   momentum; dissipation accelerates the wind.
4. **Critical points.** The solar wind passes through critical
   points (sonic, Alfvénic) where flow speed equals wave speed.
5. **Magnetic field freezing.** The solar magnetic field is frozen
   into the wind; carried outward and forms the interplanetary
   magnetic field (IMF).
6. **Parker spiral.** The IMF forms a spiral pattern due to solar
   rotation; field lines are wound into an Archimedean spiral.

## 5. Mathematical foundations

### 5.1 Parker solar wind model

The momentum equation for isothermal wind:
$$\left(u - \frac{c_s^2}{u}\right)\frac{du}{dr} = \frac{2c_s^2}{r} - \frac{GM_\odot}{r^2}$$
where u is wind speed, c_s is isothermal sound speed.

Critical points: where du/dr → ∞, requiring u = c_s (sonic point)
at r_c = GM/(2c_s²). For T ~ 1–2 MK, c_s ~ 150–200 km s⁻¹, r_c ~
4–5 R⊙.

Solution: transonic wind accelerates from ~10 km s⁻¹ at surface to
~400–800 km s⁻¹ at 1 AU.

### 5.2 Solar wind speed at Earth

Fast wind: ~750–800 km s⁻¹; slow wind: ~300–500 km s⁻¹.
Density: ~1–10 cm⁻³; temperature: ~10⁵ K.

### 5.3 Parker spiral magnetic field

The IMF forms a spiral due to solar rotation:
$$B_r = B_0 \left(\frac{R_\odot}{r}\right)^2$$
$$B_\phi = -B_r \frac{\Omega r}{u} \sin\theta$$
At 1 AU, B_r ~ 5 nT, B_\phi ~ -5 nT (spiral angle ~45°).

### 5.4 Mass flux conservation

$$\dot{M} = 4\pi r^2 \rho u = \text{constant}$$
Solar wind mass loss rate ~2×10⁻¹⁴ M⊙/yr ~ 10⁹ kg/s.

### 5.5 Energy flux

Solar wind carries energy:
$$F_E = \frac{1}{2}\rho u^3 + \frac{5}{2}p u + \frac{B^2}{2\mu_0}u + \text{heat flux}$$
Total solar wind energy flux ~10⁻³–10⁻² W m⁻² at 1 AU.

Worked example — Parker spiral at 1 AU: Ω = 2.7×10⁻⁶ rad s⁻¹
(sidereal rotation), u = 400 km s⁻¹ = 4×10⁵ m s⁻¹, r = 1 AU =
1.5×10¹¹ m. Spiral angle = arctan(Ωr/u) = arctan(2.7×10⁻⁶ ×
1.5×10¹¹ / 4×10⁵) = arctan(4.05×10⁵/4×10⁵) = arctan(1.01) ≈ 45°.
B_φ/B_r = Ωr/u ≈ 1 — consistent with observed IMF spiral angle.

## 6. Physical mechanisms

### 6.1 Fast solar wind

- **Source**: coronal holes (open magnetic field lines).
- **Speed**: ~750–800 km s⁻¹; low density, high temperature.
- **Composition**: low FIP (first ionization potential) elements
  enhanced; high charge states.
- **Latitude dependence**: fast wind from polar coronal holes;
  Ulysses measured latitude variation.

### 6.2 Slow solar wind

- **Source**: streamer boundaries, active region edges, heliospheric
  current sheet.
- **Speed**: ~300–500 km s⁻¹; higher density, lower temperature.
- **Composition**: different from fast wind; more variable.
- **Origin**: may be heated by magnetic reconnection, waves, or
  interchange reconnection.

### 6.3 Solar wind acceleration

- **Thermal pressure**: coronal heating creates high pressure;
  plasma expands.
- **Alfvén wave pressure**: waves carry momentum; accelerate wind.
- **Magnetic forces**: magnetic pressure gradient and tension.
- **Parker Solar Probe**: measured acceleration region within ~10 R⊙.

### 6.4 Solar wind structure

- **Heliospheric current sheet (HCS)**: boundary between outward and
  inward IMF polarities; warped surface.
- **Corotating interaction regions (CIRs)**: fast wind overtakes slow
  wind, forming compression regions.
- **Stream interaction regions**: where fast and slow wind streams
  interact.
- **Sector structure**: IMF polarity sectors; two per solar rotation.

### 6.5 Composition

- Solar wind composition varies with source region.
- Fast wind: low FIP elements (Fe, Si, Mg) enhanced relative to
  photosphere; high charge states.
- Slow wind: more photospheric composition; lower charge states.
- He abundance: ~4–5% by number; varies with wind speed.

## 7. Classification systems

- By speed: fast (>600 km s⁻¹), slow (<400 km s⁻¹), intermediate.
- By source: coronal hole wind, streamer wind, active region wind.
- By latitude: polar fast wind, equatorial slow wind.
- By IMF polarity: toward/away sectors.
- By structure: quiet wind, CIRs, CMEs, shocks.
- By composition: high/low FIP, high/low charge states.

## 8. Observational evidence

- **In-situ measurements**: plasma density, velocity, temperature,
  magnetic field at L1, Parker Solar Probe, Solar Orbiter,
  Ulysses, Voyager. DIRECTLY OBSERVED.
- **Remote sensing**: coronal holes imaged in EUV; connection to
  solar wind speed. DIRECTLY OBSERVED.
- **Radio observations**: type II/III bursts; solar wind
  scattering. DIRECTLY OBSERVED.
- **Comet tails**: ion tails show solar wind direction. DIRECTLY
  OBSERVED.
- **Interplanetary scintillation**: remote sensing of solar wind.
  DIRECTLY OBSERVED.
- **Heliospheric imaging**: STEREO/HI images solar wind structures.
  DIRECTLY OBSERVED.

## 9. Experimental methods

- **In-situ plasma measurements**: density, velocity, temperature.
- **Magnetometry**: magnetic field measurements.
- **Particle detectors**: composition, charge states, energetic
  particles.
- **Remote sensing**: EUV imaging of coronal holes; radio
  scintillation.
- **3D modeling**: MHD simulations of solar wind.
- **Heliospheric imaging**: white-light imaging of solar wind
  structures.

## 10. Instrumentation and measurement

- **ACE**: L1 solar wind monitor; composition, magnetic field.
- **Wind**: L1 solar wind monitor.
- **SOHO**: remote sensing + L1 (CELIAS).
- **Parker Solar Probe**: FIELDS, SWEAP, WISPR; within ~10 R⊙.
- **Solar Orbiter**: SWA, MAG, EUI; in-situ + remote sensing.
- **Ulysses**: high-latitude solar wind measurements.
- **Voyager 1–2**: solar wind at Jupiter, Saturn, beyond.
- **STEREO/HI**: heliospheric imaging of solar wind.
- **Ground-based**: radio scintillation, interplanetary scintillation.

## 11. Theoretical models

- **Parker wind model**: isothermal expansion; predicts transonic
  wind.
- **MHD wind models**: ZEPHYR, AWSoM, ENLIL — include Alfvén wave
  heating and acceleration.
- **Two-fluid models**: separate electron and proton dynamics.
- **Kinetic models**: particle-in-cell simulations of acceleration.
- **Empirical models**: solar wind speed prediction from coronal
  hole properties.

## 12. Important discoveries

- **Solar wind existence**: Mariner 2 (1962) confirmed Parker's
  prediction.
- **Fast/slow wind**: Ulysses revealed latitude dependence; coronal
  holes → fast wind.
- **Parker spiral**: IMF spiral pattern confirmed.
- **Heliospheric current sheet**: boundary between IMF polarities.
- **Termination shock**: Voyager 1 crossed at ~94 AU (2004);
  solar wind slows to subsonic.
- **Sub-Alfvénic solar wind**: Parker Solar Probe measured region
  where wind speed < Alfvén speed.
- **Switchbacks**: magnetic field reversals in solar wind.
- **Solar wind composition**: FIP fractionation patterns.

## 13. Major scientific contributors

Biermann (solar wind prediction), Parker (solar wind theory),
Mariner 2 team (first measurements), Neugebauer (solar wind
measurements), Gosling (solar wind structure), Phillips (solar
wind composition), McComas (solar wind review), Cranmer (wave
heating), Verdini (MHD models), Viall (solar wind variability),
Bale (Parker Solar Probe science), Kasper (solar wind measurements).

## 14. Important objects and systems

- Solar wind: supersonic plasma outflow.
- Coronal holes: sources of fast wind.
- Heliospheric current sheet: IMF polarity boundary.
- Interplanetary magnetic field: Parker spiral.
- Termination shock: where solar wind becomes subsonic.
- Heliosphere: region dominated by solar wind.

## 15. Representative case studies

- **Mariner 2 (1962)**: first direct solar wind measurements;
  confirmed Parker's predictions.
- **Ulysses (1990–2009)**: high-latitude measurements; revealed
  latitude dependence and fast polar wind.
- **Voyager 1 (2004)**: crossed termination shock at ~94 AU;
  solar wind slowed to subsonic.
- **Parker Solar Probe**: measured sub-Alfvénic solar wind within
  ~10–20 R⊙; discovered switchbacks.
- **Solar Orbiter**: in-situ + remote sensing; connection between
  corona and solar wind.
- **CIRs**: corotating interaction regions; fast wind overtakes
  slow wind.

## 16. Current research

- Solar wind acceleration: how does the corona accelerate the wind?
- Fast vs. slow wind: what determines their properties?
- Switchbacks: origin of magnetic field reversals.
- Solar wind composition: FIP fractionation mechanisms.
- Heliospheric structure: termination shock, heliopause, bow wave.
- Space weather: solar wind effects on planets.

## 17. Competing theories / unresolved tensions

- **Acceleration mechanism**: thermal pressure vs. Alfvén wave
  pressure vs. reconnection — which dominates?
- **Slow wind origin**: streamer boundaries vs. active regions vs.
  interchange reconnection.
- **Switchbacks**: origin of magnetic field reversals.
- **Composition**: FIP fractionation mechanism.
- **Termination shock**: location and structure.

## 18. Uncertainties and observational limitations

- Acceleration region within ~10 R⊙ only recently sampled.
- Coronal magnetic field not directly measured.
- Slow wind origin not fully understood.
- Composition varies; mechanisms not fully understood.
- Heliospheric structure beyond ~1 AU limited.
- Switchbacks origin debated.

## 19. Unsolved problems

1. How is the solar wind accelerated to supersonic speeds?
2. What determines fast vs. slow wind properties?
3. What is the origin of switchbacks?
4. How does solar wind composition vary and why?
5. What is the structure of the heliosphere beyond 1 AU?
6. How does solar wind interact with planetary magnetospheres?

## 20. Interdisciplinary relationships

- Plasma physics: MHD, wave-particle interactions.
- Space physics: magnetosphere interactions.
- Heliophysics: solar-terrestrial connections.
- Planetary science: solar wind effects on planets.
- Fluid dynamics: shock formation, plasma dynamics.
- Atomic physics: ionization balance, charge states.

## 21. Future research directions

- Solar Orbiter high-latitude measurements.
- Parker Solar Probe continued encounters.
- Next-generation heliospheric imagers.
- Improved MHD models of solar wind.
- Connection between corona and solar wind.
- Heliospheric structure beyond 1 AU.
- Interstellar medium interaction.

## 22. Comprehensive synthesis

The solar wind is a continuous supersonic outflow of plasma and
magnetic field from the Sun's corona into interplanetary space.
It has fast (~800 km s⁻¹) and slow (~400 km s⁻¹) components from
coronal holes and streamer boundaries respectively. Parker Solar
Probe's measurements within ~10 R⊙ have revealed the sub-Alfvénic
solar wind region and the acceleration mechanism. The solar wind
carries the Sun's magnetic field outward, shapes the heliosphere,
and drives space weather. Modern missions (Parker Solar Probe,
Solar Orbiter, Ulysses, Voyager) provide unprecedented detail,
while MHD simulations are beginning to reproduce solar wind
structure.

## 23. Extended physical treatment

### 23.1 Detailed Parker wind model

The Parker (1958) model treats the solar wind as a steady,
spherically symmetric, isothermal outflow. The momentum equation
for radial flow reduces to:

$$\left(u - \frac{c_s^2}{u}\right)\frac{du}{dr} = \frac{2c_s^2}{r}
- \frac{GM_\odot}{r^2}$$

where u is wind speed, c_s = √(kT/μm_p) is isothermal sound speed.
Critical points occur where the coefficient vanishes (u = c_s,
sonic point) or the right side vanishes (r = r_c = GM/2c_s²).
For T ~ 1–2 MK, c_s ~ 150–200 km s⁻¹ and r_c ~ 4–5 R⊙.

The transonic solution accelerates from ~10 km s⁻¹ at the solar
surface to ~400–800 km s⁻¹ at 1 AU. The model predicts the correct
order of magnitude but requires additional physics (wave heating,
non-isothermal effects) for detailed agreement.

### 23.2 Detailed fast vs. slow wind

**Fast wind (~750–800 km s⁻¹):**
- Source: coronal holes (open field lines)
- Density: ~2–3 cm⁻³ at 1 AU; low
- Temperature: ~2×10⁵ K
- Composition: high charge states; FIP fractionation (low-FIP
  elements enhanced)
- Latitude: polar fast wind from polar coronal holes

**Slow wind (~300–500 km s⁻¹):**
- Source: streamer boundaries, active region edges, HCS
- Density: ~5–10 cm⁻³; higher
- Temperature: ~1×10⁵ K; more variable
- Composition: more photospheric; lower charge states
- Origin: debated; interchange reconnection, waves, or streamer
  boundary processes

### 23.3 Detailed solar wind acceleration

Acceleration mechanisms:

- **Thermal pressure**: coronal heating creates high pressure;
  plasma expands; converts thermal to kinetic energy.
- **Alfvén wave pressure**: waves carry momentum; accelerate wind;
  dissipation heats corona.
- **Magnetic forces**: magnetic pressure gradient, tension.
- **Parker Solar Probe**: measured acceleration region within ~10 R⊙;
  found Alfvénic fluctuations dominate.

### 23.4 Detailed solar wind magnetic field

The IMF forms a Parker spiral due to solar rotation:

$$B_r = B_0\left(\frac{R_\odot}{r}\right)^2,\quad
B_\phi = -B_r\frac{\Omega r}{u}\sin\theta$$

At 1 AU: B_r ~ 5 nT, B_φ ~ −5 nT; spiral angle ~45°.
Heliospheric current sheet (HCS): boundary between inward/outward
field; warped surface; source of slow wind and CIRs.

### 23.5 Detailed solar wind composition

Solar wind composition varies with source:

- **FIP fractionation**: low-FIP elements (Fe, Si, Mg) enhanced
  relative to photosphere; high-FIP (O, Ne, He) less so.
- **Charge states**: high in fast wind (freeze-in temperature
  ~1.5–2 MK); low in slow wind (~1 MK).
- **He abundance**: ~4–5% by number; varies with wind speed.
- **Isotopic ratios**: ³He/⁴He enhanced in impulsive SEPs.

### 23.6 Detailed solar wind structures

- **Corotating interaction regions (CIRs)**: fast wind overtakes
  slow wind; compression regions; recur every solar rotation.
- **Stream interaction regions**: where fast and slow streams
  interact.
- **Magnetic clouds**: CME flux ropes; rotating field.
- **Switchbacks**: magnetic field reversals; Parker Solar Probe
  discovery; origin debated.
- **Heliospheric current sheet**: IMF polarity boundary.

### 23.7 Detailed solar wind observations

- **In-situ**: ACE, Wind, SOHO, Parker Solar Probe, Solar Orbiter,
  Ulysses, Voyager.
- **Remote sensing**: EUV imaging of coronal holes; radio
  scintillation; heliospheric imaging (STEREO/HI).
- **Comet tails**: ion tails show solar wind direction.
- **Interplanetary scintillation**: remote sensing of density.

### 23.8 Detailed solar wind-planetary interaction

Solar wind interacts with planetary magnetospheres:

- **Bow shock**: solar wind slows from super-Alfvénic to
  sub-Alfvénic.
- **Magnetopause**: boundary between solar wind and magnetosphere.
- **Magnetosheath**: shocked solar wind.
- **Magnetosphere**: planetary magnetic field region.
- **Aurorae**: particle precipitation in polar regions.

Unmagnetized planets (Venus, Mars): solar wind directly interacts
with atmosphere/ionosphere; atmospheric escape.

### 23.9 Detailed solar wind evolution

Solar wind properties vary over solar cycle:

- **Solar minimum**: fast polar wind dominant; simple structure.
- **Solar maximum**: complex structure; more CMEs and SEPs.
- **Long-term**: young Sun had stronger solar wind; mass loss
  affected early solar evolution.

### 23.10 Detailed solar wind observations

- **In-situ**: ACE, Wind, SOHO, PSP, Solar Orbiter, Ulysses,
  Voyager — plasma, fields, particles.
- **Remote sensing**: EUV imaging of coronal holes; radio
  scintillation; heliospheric imaging (STEREO/HI).
- **Comet tails**: ion tails show solar wind direction.
- **Interplanetary scintillation**: remote sensing of density.

### 23.11 Detailed solar wind models

- **Parker wind**: isothermal expansion; transonic solution.
- **MHD models**: ZEPHYR, AWSoM, ENLIL; wave heating.
- **Two-fluid**: separate electron/proton dynamics.
- **Kinetic**: particle-in-cell; acceleration physics.
- **Empirical**: solar wind speed prediction from coronal holes.

### 23.12 Detailed solar wind structure

- **Fast wind**: ~750–800 km s⁻¹; coronal holes; low density.
- **Slow wind**: ~300–500 km s⁻¹; streamer boundaries; high density.
- **CIRs**: fast overtakes slow; compression regions.
- **HCS**: IMF polarity boundary; warped surface.
- **Magnetic clouds**: CME flux ropes.
- **Switchbacks**: magnetic field reversals.

### 23.13 Detailed solar wind composition

- **FIP fractionation**: low-FIP elements enhanced.
- **Charge states**: high in fast wind, low in slow.
- **He abundance**: ~4–5% by number.
- **Isotopes**: ³He/⁴He enhanced in impulsive SEPs.

### 23.14 Detailed solar wind evolution

- **Solar cycle**: fast wind dominant at minimum; complex at maximum.
- **Long-term**: young Sun had stronger wind; mass loss affected
  early evolution.
- **Termination shock**: Voyager 1 crossed at ~94 AU.
- **Heliosphere**: region dominated by solar wind.

### 23.15 Detailed solar wind research frontiers

- Acceleration mechanism
- Fast vs. slow wind origin
- Switchbacks origin
- Composition fractionation
- Heliosphere structure
- Planetary interactions

## 27. Wind composition and the FIP effect

The solar wind's composition carries information about its source
region in the corona. The most striking compositional feature is
the **first-ionization-potential (FIP) effect**: elements with low
first ionization potential (FIP < ~10 eV — e.g., Fe, Si, Mg, Ca)
are enhanced in the solar wind by factors of ~2–4 relative to
photospheric abundances, while high-FIP elements (e.g., O, C, Ne)
show photospheric ratios. The FIP effect is interpreted as the
result of preferential fractionation in the chromosphere–corona
transition region, where low-FIP elements are ionized and coupled
to the magnetic field while high-FIP elements remain neutral and
decouple; the exact mechanism — wave-driven fractionation, ponderomotive
forces, or magnetic reconnection — remains debated. The **alpha/O
ratio** (~4% by number, or ~20% by mass) is a measure of the
relative abundance of helium to oxygen and varies with wind type:
fast wind has higher alpha/O than slow wind, reflecting the
coronal source's temperature and magnetic topology. **Charge states**
of heavy ions (e.g., Fe^{10+}, Fe^{16+}) are powerful diagnostics
of coronal temperature and freeze-in distance: high charge states
indicate hot coronal sources (~2–3 MK) while low charge states
indicate cooler sources (~1–1.5 MK); the freeze-in temperature —
the temperature at which the ion's charge state is set — is typically
~1.5–3 MK and varies with ion species, providing a measure of the
coronal heating profile. These compositional diagnostics allow
solar-wind plasma to be traced back to specific coronal structures
— coronal holes, active regions, streamers — even without direct
remote-sensing observations of the source.

## 28. Switchbacks and small-scale structure

Parker Solar Probe (PSP) and Solar Orbiter have revealed that the
solar wind is far more structured at small scales than previously
known. **Switchbacks** — sudden, large-amplitude reversals of the
radial magnetic field direction, often accompanied by velocity
spikes — are ubiquitous in the inner heliosphere (within ~0.3 AU)
and occur on timescales of seconds to minutes; they were first
identified by PSP in 2018 and are now recognized as a fundamental
feature of the solar wind. Their origin is debated: candidates
include interchange reconnection between open and closed magnetic
field lines, coronal jets and spicules, Alfvén wave turbulence,
and the dynamics of the coronal magnetic carpet. Switchbacks carry
significant magnetic and kinetic energy and may play a role in
the solar wind's heating and acceleration; they also complicate
in-situ measurements by introducing large fluctuations in plasma
and field parameters. Other small-scale structures include
**microstreams** — narrow, fast streams embedded in slower wind —
and **coherent structures** — pressure-balanced structures and
magnetic holes that are signatures of turbulent intermittency.
These structures are DIRECTLY OBSERVED and are changing our
understanding of solar-wind turbulence and its role in heating
and acceleration.

## 29. Solar wind acceleration mechanisms

The solar wind accelerates from near-zero velocity at the solar
surface to supersonic speeds (~300–800 km/s) within ~10–20 R_sun;
the mechanism of this acceleration is a central problem in
heliophysics. The **thermal pressure gradient** — the decrease in
gas pressure with height — provides the initial acceleration
but is insufficient alone; the corona must be heated to ~1–2 MK
to drive a Parker-type thermally driven wind, but this mechanism
cannot explain the fast wind's high speed (~700–800 km/s) or its
low density. **Alfvén wave heating** — the dissipation of
Alfvén waves generated by photospheric motions — is a leading
candidate: waves propagate outward, dissipate through
wave–particle interactions and turbulence, and heat the corona
and accelerate the wind; this mechanism naturally explains the
fast/slow wind distinction (fast wind from coronal holes with
open field lines that allow wave propagation, slow wind from
streamers with closed field lines that trap waves). **Magnetic
reconnection** — the release of magnetic energy through
reconnection between open and closed field lines — may also
contribute, particularly in the fast wind from coronal holes.
The **two-fluid effects** — the different behavior of ions and
electrons in the collisionless corona — may be important for
the detailed acceleration profile. Current models (e.g., the
Alfvén-wave-driven models of Cranmer, the wave-turbulence models
of Verdini, and the multi-fluid models of Ofman) reproduce many
observed features but the relative contributions of thermal,
wave, and magnetic mechanisms remain uncertain.

## 30. Corotating interaction regions and stream structure

The solar wind's large-scale structure is organized by **corotating
interaction regions (CIRs)** — compression regions that form when
fast solar-wind streams overtake slow ones as they corotate with
the Sun. CIRs are bounded by forward and reverse shocks (or
compression waves if the speed difference is insufficient for
shock formation) and are major drivers of recurrent geomagnetic
activity; they recur with the solar rotation period (~27 days)
and are the dominant cause of geomagnetic storms during solar
minimum when CMEs are rare. The **solar wind streams** themselves
are associated with coronal structures: fast wind (~600–800 km/s)
originates from coronal holes — regions of open magnetic field
lines that allow efficient wave propagation and heating; slow
wind (~300–500 km/s) originates from streamers — regions of
closed magnetic field lines that trap waves and produce cooler,
denser plasma. The **heliospheric current sheet** — the warped
surface separating outward and inward magnetic polarity — is the
large-scale structure that organizes the streams; its tilt
varies with the solar cycle, being nearly flat at solar minimum
and highly warped at maximum. The **sector structure** — the
alternating inward and outward magnetic polarity observed at
Earth — is a direct consequence of the heliospheric current
sheet's geometry; the number of sectors varies from 2 (one
current sheet crossing per rotation) at minimum to 4 or more
at maximum. These structures are DIRECTLY OBSERVED and are the
basis for understanding the solar wind's large-scale organization.

## 31. In-situ measurements and mission heritage

The solar wind has been measured in-situ by a succession of
spacecraft spanning six decades. **Mariner 2** (1962) made the
first in-situ measurements, confirming the existence of the
solar wind and measuring its speed (~400–500 km/s) and density
(~5–10 cm^{-3}); **Vela** spacecraft (1960s) discovered the
solar wind's high-speed streams and the interplanetary magnetic
field; **IMP** and **ISEE** (1970s) measured the solar wind's
composition and structure; **Helios 1 and 2** (1974–1986)
ventured to ~0.3 AU, measuring the wind's acceleration and
heating close to the Sun; **Ulysses** (1990–2009) flew over
both solar poles, measuring the solar wind's latitudinal
structure and confirming that the fast wind originates from
polar coronal holes; **ACE** and **Wind** (1997–present) at
L1 provide continuous monitoring of the solar wind and IMF;
**STEREO** (2006–present) provides stereoscopic views of the
heliosphere; **Parker Solar Probe** (2018–present) has flown
to within ~0.05 AU, measuring the solar wind's origin region
and discovering switchbacks; and **Solar Orbiter** (2020–present)
combines remote-sensing and in-situ measurements at varying
distances and latitudes. Together, these missions have
transformed our understanding of the solar wind from a simple
radial outflow to a complex, structured, and dynamic plasma.

## 32. Charge exchange and energetic neutral atoms

The solar wind interacts with the interstellar medium and with
planetary exospheres through **charge exchange** — the transfer
of electrons between solar-wind ions and neutral atoms. In the
heliosphere, charge exchange between solar-wind protons and
interstellar neutrals produces **energetic neutral atoms (ENAs)**
that travel ballistically and are detected by instruments like
IBEX, INCA, and TWINS; ENAs provide a remote-sensing method for
mapping the heliosphere's structure, including the heliospheric
current sheet, the bow wave, and the interstellar boundary.
In the planetary context, charge exchange between solar-wind
ions and exospheric neutrals produces ENAs that reveal the
exosphere's structure and the solar wind's interaction with
unmagnetized bodies; ENA imaging has been used to map Mars's
and Venus's exospheres and to study the solar wind's interaction
with the Moon. Charge exchange also affects the solar wind's
composition: pickup ions — interstellar or exospheric neutrals
ionized by solar UV or electron impact — are accelerated by the
solar wind's motional electric field and become part of the
plasma population; these pickup ions are a distinct population
with different velocity distributions and are observed by ACE,
Wind, and other spacecraft. The study of charge exchange and
ENAs has opened a new window into the solar wind's interaction
with its environment, both within the heliosphere and at the
boundaries of the solar system.

## 33. Summary of solar wind physics

The solar wind is the Sun's extended atmosphere, a supersonic,
super-Alfvénic plasma that carries the solar magnetic field into
interplanetary space and shapes the heliosphere. Its composition,
velocity, and magnetic structure reflect the coronal source and
the physical processes of heating and acceleration. It interacts
with planets, comets, and the interstellar medium through
charge exchange, magnetic reconnection, and plasma processes,
and it is the primary driver of space weather at Earth and
throughout the solar system. Its study combines remote sensing
of the Sun with in-situ measurements throughout the heliosphere,
and it remains one of the most active areas of heliophysics
research.

It is the bridge between the Sun and the planets.

And it is essential for understanding our place in the cosmos.

Its study continues to reveal new phenomena.
## 24. Bibliography

### Books
- Stix, M., *The Sun: An Introduction* (Springer, 2nd ed. 2002).
- Parker, E. N., *Interplanetary Processes* (Wiley, 1963).
- Cranmer, S. R., *The Sun's Corona and Solar Wind* (Annual Review,
  2010).
- Schwenn, R., *Space Weather* (Springer, 2006).
- McComas, D. J., et al., "The heliosphere: our place in space,"
  SSRv 207, 73 (2017).

### Review articles
- Cranmer, S. R., "Coronal heating and solar wind acceleration,"
  Living Rev. Sol. Phys. 6, 3 (2009).
- Cranmer, S. R., "Coronal holes and the fast solar wind,"
  in *The Sun* (Cambridge, 2004).
- McComas, D. J., et al., "The heliosphere: our place in space,"
  SSRv 207, 73 (2017).
- Verscharen, D., et al., "The multi-scale nature of the solar
  wind," SSRv 201, 79 (2016).
- Viall, N. M., & Borovsky, J. E., "The origin of high-speed
  solar wind," JGR 125, e2019JA027116 (2020).
- Bale, S. D., et al., "Highly structured slow solar wind emerging
  from an equatorial coronal hole," Nature 576, 237 (2019).
- Kasper, J. C., et al., "Alfvénic velocity spikes and rotational
  flows in the near-Sun solar wind," Nature 576, 228 (2019).

### Original papers
- Biermann, L., "Kometenschweife und magnetische Felder im
  Weltraum," Z. Astrophys. 25, 161 (1947).
- Parker, E. N., "The solar wind," ApJ 128, 664 (1958).
- Neugebauer, M., & Snyder, C. W., "Solar wind flow past Venus,"
  Science 140, 1588 (1963).
- Gosling, J. T., et al., "The interplanetary medium," JGR 72,
  5061 (1967).
- Phillips, J. L., et al., "S/WICS: The solar wind ion composition
  spectrometer on ACE," SSRv 71, 591 (1995).
- McComas, D. J., et al., "The latitudinal distribution of the
  solar wind during solar cycle 23," Geophys. Res. Lett. 28,
  3449 (2001).
- Gurnett, D. A., & Kurth, W. S., "Radio and plasma wave
  observations at the plasma frequency near the heliopause by
  Voyager 1 and 2," GRL 35, L15112 (2008).
- Stone, E. C., et al., "Voyager 1 observes low-energy galactic
  cosmic rays in a region depleted of heliospheric ions," ApJ
  723, 1205 (2010).
- Kasper, J. C., et al., "The Parker Solar Probe integrated
  science investigation — SWEAP," SSRv 216, 131 (2020).

### Mission documents / data releases
- ACE data via NASA/GSFC.
- Wind data via NASA/GSFC.
- Ulysses data archive.
- Voyager data via NASA/JPL.
- Parker Solar Probe data via NASA/SSC.
- Solar Orbiter data via ESA/NASA.
- STEREO/HI data archive.

### Web resources
- Living Reviews in Solar Physics; NASA Heliophysics Science
  Division; ESA Solar Orbiter pages.

## 24. Glossary

- **Solar wind**: supersonic outflow of plasma and magnetic field.
- **Fast wind**: ~750–800 km s⁻¹; from coronal holes.
- **Slow wind**: ~300–500 km s⁻¹; from streamer boundaries.
- **Parker spiral**: IMF spiral pattern due to solar rotation.
- **Heliospheric current sheet**: IMF polarity boundary.
- **CIR**: corotating interaction region; fast wind overtakes slow.
- **Termination shock**: where solar wind becomes subsonic.
- **Heliosphere**: region dominated by solar wind.
- **Alfvén speed**: v_A = B/√(μ₀ρ); speed of Alfvén waves.
- **Sub-Alfvénic**: wind speed < Alfvén speed; near Sun.
- **Switchback**: magnetic field reversal in solar wind.
- **FIP fractionation**: enrichment of low-FIP elements in solar
  wind.

## 25. Equation and symbol index

- (u − c_s²/u)du/dr = 2c_s²/r − GM/r² — Parker wind equation
- B_r = B₀(R⊙/r)² — radial IMF
- B_φ = −B_r Ωr sinθ/u — azimuthal IMF
- Ṁ = 4πr²ρu — mass flux conservation
- F_E = (1/2)ρu³ + (5/2)pu + B²u/(2μ₀) — energy flux
- v_A = B/√(μ₀ρ) — Alfvén speed

Symbols: u (wind speed, m s⁻¹), c_s (sound speed, m s⁻¹), r
(distance, m), GM (solar gravitational parameter), Ω (solar
rotation rate), B (magnetic field, T), ρ (density, kg m⁻³),
μ₀ (permeability), p (pressure), Ṁ (mass loss rate).

## 26. Suggested further study

- Stix (2002) for general solar physics.
- Parker (1963) for interplanetary processes.
- Cranmer (2010) for solar wind review.
- Schwenn (2006) for space weather.
- McComas et al. (2017) for heliosphere review.

