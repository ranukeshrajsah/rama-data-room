---
domain_id: AA-09-137
title: Coronal Mass Ejections
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: solar-physics-agent
keywords: [CMEs, coronal mass ejections, solar wind, space weather, heliosphere, flux rope]
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/09_SOLAR_PHYSICS/coronal_mass_ejections.md
document_type: document
last_reviewed: 2026-11-24
---

# Coronal Mass Ejections

## Abstract

Coronal mass ejections (CMEs) are massive eruptions of plasma and
magnetic field from the solar corona — the most energetic events in
the solar system after flares. A CME can eject ~10¹²–10¹³ kg of
plasma at speeds of ~300–3000 km s⁻¹, carrying magnetic flux and
energetic particles into interplanetary space. CMEs are the primary
driver of severe space weather, causing geomagnetic storms, satellite
damage, and power grid failures. This treatise covers CME physics,
initiation mechanisms, propagation through the heliosphere, and their
impact on Earth and technology.

## 1. Definition and scope

This domain covers coronal mass ejections: massive eruptions of
coronal plasma and magnetic field, including their initiation
mechanisms, structure (flux ropes, shocks, sheaths), propagation
through the heliosphere, and space weather impacts. It includes the
relationship with solar flares but treats flares in detail in
`solar_flares.md`. The broader coronal context is in
`solar_corona.md`.

## 2. Historical origins

- **Biermann (1946)**: predicted solar wind from comet tail
  observations; laid groundwork for understanding mass ejection.
- **Tousey (1973)**: first space-based coronagraph observations of
  CMEs (Skylab).
- **Hundhausen et al. (1974)**: cataloged CMEs; established their
  frequency and properties.
- **Gosling et al. (1970s)**: identified CMEs as drivers of geomagnetic
  storms; connected solar and terrestrial phenomena.
- **Sheeley et al. (1976)**: observed CMEs in white light; developed
  classification.
- **SOHO/LASCO (1996–present)**: revolutionized CME observations;
  cataloged thousands of events.
- **STEREO (2006–2014)**: dual-spacecraft 3D CME imaging.
- **SDO (2010–present)**: multi-wavelength CME observations.
- **Parker Solar Probe, Solar Orbiter (2018–present)**: in-situ CME
  measurements.

## 3. Development of understanding

CMEs were initially seen as sporadic coronagraph features. Space
missions transformed them into routinely observed, cataloged events.
Key milestones: recognition that CMEs drive geomagnetic storms;
determination of CME frequency (~1/day at solar maximum, ~1/week at
minimum); identification of flux rope structure; understanding of
CME initiation (magnetic reconnection, flux rope eruption); and
3D reconstruction from multi-spacecraft observations.

## 4. Fundamental physical principles

1. **Magnetic energy release.** CMEs are powered by the release of
   magnetic energy stored in the corona; magnetic reconnection and
   flux rope eruption are the primary mechanisms.
2. **Flux rope eruption.** Many CMEs have a twisted magnetic flux
   rope structure; when the rope becomes unstable (e.g., torus
   instability), it erupts.
3. **Shock formation.** Fast CMEs (>Alfvén speed ~500–1000 km s⁻¹)
   drive shocks that accelerate particles (SEPs).
4. **Magnetic cloud.** CMEs carry a magnetic flux rope with smooth
   rotating magnetic field; observed in situ as magnetic clouds.
5. **CME-solar wind interaction.** CMEs propagate through the solar
   wind; faster CMEs catch up with slower wind, compressing it into
   a sheath.
6. **Space weather impact.** CME magnetic fields and plasma cause
   geomagnetic storms when they interact with Earth's magnetosphere.

## 5. Mathematical foundations

### 5.1 CME energy and momentum

CME kinetic energy:
$$E_k = \frac{1}{2} M v^2$$
For M ~ 10¹³ kg, v ~ 1000 km s⁻¹ = 10⁶ m s⁻¹: E_k = 0.5 × 10¹³ ×
10¹² = 5×10²⁴ J ~ 5×10³¹ erg — comparable to large flare energies.

### 5.2 CME speed distribution

CME speeds range ~300–3000 km s⁻¹; mean ~500 km s⁻¹. Fast CMEs
(>1000 km s⁻¹) drive shocks; slow CMEs may not.

### 5.3 Alfvén speed in corona

$$v_A = \frac{B}{\sqrt{\mu_0\rho}}$$
For typical coronal values B ~ 10–100 G (10⁻³–10⁻² T) and
ρ ~ 10⁻¹³–10⁻¹² kg m⁻³, $v_A \sim 300$–$3000$ km s⁻¹ — comparable
to or exceeding typical CME speeds (~300–3000 km s⁻¹), so most
CMEs are sub- to marginally super-Alfvénic near the Sun and
become super-Alfvénic at larger distances as B and ρ decrease.

### 5.4 Magnetic cloud properties

In situ, CMEs appear as magnetic clouds: enhanced magnetic field,
smoothly rotating field direction, low plasma beta, low temperature.
Typical properties: B ~ 10–50 nT, duration ~1–2 days, velocity
~400–800 km s⁻¹.

### 5.5 CME arrival time prediction

CME propagation time from Sun to Earth (~1 AU = 1.5×10¹¹ m):
$$t = \frac{1.5\times10^{11}}{v}$$
For v = 500 km s⁻¹ = 5×10⁵ m s⁻¹: t = 3×10⁵ s ≈ 3.5 days.
For v = 2000 km s⁻¹: t ≈ 0.9 days.

## 6. Physical mechanisms

### 6.1 CME initiation

- **Flux rope eruption**: twisted magnetic flux rope becomes unstable
  (toroidal instability, kink instability) and erupts.
- **Magnetic reconnection**: reconnection below the flux rope reduces
  the overlying field, allowing eruption.
- **Breakout model**: reconnection at a null point allows the flux
  rope to escape.
- **Torus instability**: when the flux rope's toroidal field is strong
  enough, it becomes unstable and erupts.
- **Ideal MHD instability**: no reconnection needed for eruption;
  purely MHD instability.

### 6.2 CME structure

- **Leading edge**: bright front; may be a shock or pile-up of
  coronal material.
- **Flux rope**: twisted magnetic structure; carries the bulk of
  the mass and magnetic flux.
- **Cavity**: dark region behind leading edge; low density.
- **Core**: bright, dense plasma at the flux rope center.
- **Sheath**: compressed solar wind ahead of CME; contains shock.

### 6.3 CME propagation

- CMEs propagate through the solar wind; faster CMEs catch up with
  slower wind, forming shocks.
- CME speed may change due to solar wind drag and magnetic forces.
- CME-CME interactions can produce complex events.
- CME arrival time at Earth depends on initial speed, solar wind
  conditions, and CME-CME interactions.

### 6.4 Space weather impact

- **Geomagnetic storms**: CME magnetic field southward component
  reconnects with Earth's magnetosphere; drives currents and
  aurorae.
- **Radiation storms**: CME-driven shocks accelerate SEPs.
- **Satellite damage**: energetic particles damage electronics;
  CME plasma causes charging.
- **Power grid failures**: geomagnetically induced currents (GICs)
  damage transformers.
- **Communication disruption**: ionospheric disturbances affect
  radio and GPS.

## 7. Classification systems

- By speed: slow (<500 km s⁻¹), medium (500–1000 km s⁻¹), fast
  (>1000 km s⁻¹).
- By association: flare-associated, filament eruption, stealth CME
  (no clear low-coronal signature).
- By structure: flux rope, non-flux rope, partial halo, full halo.
- By source: active region, quiet Sun, filament channel.
- By impact: Earth-directed (halo), limb, backside.
- By frequency: solar cycle dependent (~1/day at maximum, ~1/week
  at minimum).

## 8. Observational evidence

- **White-light coronagraphy**: LASCO, SECCHI observe CMEs as
  bright features; cataloged extensively. DIRECTLY OBSERVED.
- **EUV imaging**: SDO/AIA shows CME initiation and early evolution.
  DIRECTLY OBSERVED.
- **In-situ measurements**: magnetic clouds observed at L1, Parker
  Solar Probe, Solar Orbiter. DIRECTLY OBSERVED.
- **Radio observations**: type II bursts (shock), type III bursts
  (particles). DIRECTLY OBSERVED.
- **SEP measurements**: energetic particles at multiple spacecraft.
  DIRECTLY OBSERVED.
- **Geomagnetic effects**: magnetic storms, aurorae, GICs.
  DIRECTLY OBSERVED.

## 9. Experimental methods

- **Coronagraphy**: white-light and EUV coronagraphs.
- **EUV/UV imaging**: multi-wavelength imaging of CME initiation.
- **In-situ measurements**: plasma, magnetic field, particles.
- **3D reconstruction**: multi-spacecraft triangulation (STEREO).
- **MHD simulations**: CME initiation, propagation, interaction.
- **Empirical models**: CME arrival time prediction, drag models.

## 10. Instrumentation and measurement

- **SOHO/LASCO**: white-light coronagraph; CME catalog.
- **STEREO/SECCHI**: dual-spacecraft coronagraphs; 3D imaging.
- **SDO/AIA**: EUV imaging of CME initiation.
- **Hinode/XRT**: X-ray imaging of CME-related flares.
- **Parker Solar Probe**: in-situ CME measurements within ~10–20 R⊙.
- **Solar Orbiter**: in-situ + remote sensing CME observations.
- **ACE, Wind**: L1 solar wind and CME measurements.
- **GOES**: soft X-ray flare monitoring.

## 11. Theoretical models

- **Flux rope models**: torus instability, kink instability,
  breakout model.
- **MHD simulations**: 3D simulations of CME initiation and
  propagation.
- **Empirical CME models**: drag-based model, empirical CME
  arrival time prediction.
- **Solar wind models**: Parker wind, MHD wind models.
- **CME-CME interaction models**: CME merging, complex events.

## 12. Important discoveries

- **CMEs identified**: Tousey (1973) first space-based observations.
- **CME frequency**: ~1/day at solar maximum, ~1/week at minimum.
- **CME-solar wind connection**: CMEs are major solar wind
  disturbances.
- **Magnetic clouds**: in-situ signature of CMEs; identified by
  rotating magnetic field.
- **CME-driven shocks**: fast CMEs drive shocks that accelerate
  SEPs.
- **Stealth CMEs**: CMEs without clear low-coronal signatures;
  harder to predict.
- **CME-CME interactions**: complex events when CMEs catch up
  with each other.
- **Switchbacks**: Parker Solar Probe discovered magnetic field
  reversals possibly associated with CMEs.

## 13. Major scientific contributors

Tousey (first observations), Hundhausen (catalog), Gosling
(geomagnetic connection), Sheeley (classification), Dryer
(CME propagation), Vourlidas (CME review), Gopalswamy (CME
catalog), Bothmer (CME statistics), Manchester (MHD simulations),
Török (flux rope models), Aulanier (breakout model), Forbes
(CME initiation), Chen (CME review), Webb (space weather).

## 14. Important objects and systems

- CMEs: massive coronal eruptions.
- Flux ropes: twisted magnetic structures.
- Magnetic clouds: in-situ CME signature.
- CME-driven shocks: particle acceleration.
- Space weather: CME effects on Earth.
- Heliosphere: CME propagation through interplanetary space.

## 15. Representative case studies

- **Halloween storms (2003)**: series of CMEs; caused severe
  geomagnetic storms; affected satellites and power grids.
- **SOL2012-07-23**: extreme CME (~3000 km s⁻¹); fastest on record.
- **2003 Halloween event**: X-class flares + CMEs; largest SEP
  event on record.
- **Carrington event (1859)**: CME-equivalent; caused worldwide
  telegraph disruptions.
- **Stealth CME (2017?)**: CME without clear low-coronal signature;
  arrived at Earth unexpectedly.
- **CME-CME interaction**: complex events when CMEs merge.
- **Parker Solar Probe CME encounters**: in-situ measurements
  within ~20 R⊙.

## 16. Current research

- CME initiation: which mechanism dominates? Flux rope eruption,
  reconnection, breakout?
- CME prediction: can we predict CME occurrence and Earth arrival?
- CME propagation: how do CMEs interact with solar wind?
- Stealth CMEs: how do they form and can we predict them?
- CME magnetic field: how does CME magnetic field affect Earth?
- Space weather forecasting: improving CME arrival time and
  impact predictions.

## 17. Competing theories / unresolved tensions

- **CME initiation**: flux rope eruption vs. reconnection vs.
  breakout — which dominates?
- **CME propagation**: how does CME speed change during propagation?
- **Stealth CMEs**: how do they form without low-coronal signatures?
- **CME magnetic field**: how does it relate to flare and active
  region field?

## 18. Uncertainties and observational limitations

- CME initiation occurs at scales below resolution; we see only
  consequences.
- 3D structure inferred from 2D projections; multi-spacecraft
  helps but limited.
- CME magnetic field not directly measured in corona (only
  in situ at 1 AU).
- CME arrival time prediction has ~10–20% uncertainty.
- Stealth CMEs lack clear low-coronal signatures.
- CME-CME interactions complex.

## 19. Unsolved problems

1. What triggers CME eruption? Which instability dominates?
2. How do CMEs propagate through the heliosphere?
3. Can we predict CME Earth arrival time and impact accurately?
4. What is the origin of stealth CMEs?
5. How do CMEs affect Earth's magnetosphere and technology?
6. How do CME-CME interactions affect space weather?

## 20. Interdisciplinary relationships

- Plasma physics: MHD, reconnection, flux ropes.
- Space physics: magnetosphere interactions, space weather.
- Heliophysics: solar-terrestrial connections.
- Climate science: solar influence on climate.
- Technology: satellite, power grid, communication impacts.
- Fluid dynamics: shock formation, plasma dynamics.

## 21. Future research directions

- Solar Orbiter remote sensing + in-situ CME observations.
- Parker Solar Probe CME encounters.
- Next-generation coronagraphs and EUV imagers.
- Improved 3D MHD simulations of CME initiation and propagation.
- Better CME arrival time prediction methods.
- Connection between CMEs and space weather.
- Multi-spacecraft CME observations (e.g., future missions).

## 22. Comprehensive synthesis

Coronal mass ejections are the most energetic eruptions in the solar
system — massive plasma and magnetic field events that drive severe
space weather. They are initiated by magnetic reconnection and flux
rope instability, propagate through the heliosphere, and interact
with Earth's magnetosphere to cause geomagnetic storms. Modern
observations (SOHO/LASCO, STEREO, SDO, Parker Solar Probe, Solar
Orbiter) provide unprecedented detail, while 3D MHD simulations are
beginning to reproduce CME dynamics. CMEs remain a major challenge
for space weather forecasting and a key to understanding magnetic
energy release in astrophysics.

## 23. Extended physical treatment

### 23.1 Detailed CME energetics and properties

CMEs eject ~10¹²–10¹³ kg of coronal plasma at speeds ~300–3000 km
s⁻¹. The kinetic energy:

$$E_k = \frac{1}{2}Mv^2 \sim 0.5 \times 10^{13} \times (10^6)^2
\sim 5\times10^{24}\ \mathrm{J} \sim 5\times10^{31}\ \mathrm{erg}$$

Comparable to large flare energies. The magnetic energy carried is
comparable or larger; total CME energy ~10³² erg.

Typical CME properties (SOHO/LASCO catalog):
- Mass: ~10¹²–10¹³ kg
- Speed: ~300–3000 km s⁻¹; mean ~500 km s⁻¹
- Width: ~20°–120° (halo CMEs ~360°)
- Frequency: ~1/day at solar maximum; ~1/week at minimum

### 23.2 Detailed CME initiation mechanisms

**Flux rope eruption:**
- Twisted magnetic flux rope becomes unstable
- Torus instability: when hoop force exceeds tension; threshold
  depends on field strength and geometry
- Kink instability: twist exceeds critical value
- Ideal MHD instability: no reconnection needed

**Magnetic reconnection:**
- Reconnection below flux rope reduces overlying field
- Allows rope to escape; "breakout" model at null point
- Reconnection above rope adds twist; may trigger eruption

**Ideal vs. resistive:**
- Ideal MHD: purely MHD instability; fast
- Resistive MHD: reconnection required; slower but more common

### 23.3 Detailed CME structure

A typical CME has:

- **Leading edge**: bright front; compressed coronal material or
  shock.
- **Flux rope**: twisted magnetic structure; carries mass and flux.
- **Cavity**: dark region behind leading edge; low density.
- **Core**: bright, dense plasma; may be prominence material.
- **Sheath**: compressed solar wind ahead; contains shock if fast.
- **Trailing edge**: reconnecting field lines; post-eruption loops.

In situ, CMEs appear as magnetic clouds: enhanced B, smooth rotating
field, low plasma beta, low temperature. Typical magnetic cloud
properties: B ~ 10–50 nT, duration ~1–2 days, speed ~400–800 km s⁻¹.

### 23.4 Detailed CME propagation

CMEs propagate through the solar wind:

- **Fast CMEs** (>Alfvén speed): drive shocks; accelerate SEPs.
- **Slow CMEs**: may not drive shocks; weaker space weather.
- **Drag**: solar wind drag decelerates fast CMEs, accelerates slow.
- **CME-CME interaction**: faster CME catches slower; complex events.
- **Arrival time**: t = 1 AU/v ~ 1–4 days; depends on speed and
  solar wind conditions.

Propagation models: drag-based model (Vršnak), MHD simulations,
empirical models.

### 23.5 Detailed CME space weather

CME effects on Earth:

- **Geomagnetic storms**: IMF southward component reconnects with
  magnetosphere; drives currents; Dst index drops.
- **Radiation storms**: CME-driven shocks accelerate SEPs.
- **Satellite damage**: energetic particles; surface charging.
- **Power grids**: GICs damage transformers.
- **Communication**: ionospheric disturbances.

Severe CMEs (e.g., Halloween 2003, SOL2012-07-23) can cause
extreme space weather; prediction of arrival time has ~10–20%
uncertainty.

### 23.6 Detailed CME observations

- **White-light coronagraphy**: LASCO, SECCHI; cataloged thousands.
- **EUV imaging**: SDO/AIA shows initiation and early evolution.
- **In-situ**: magnetic clouds at L1, Parker Solar Probe, Solar
  Orbiter.
- **Radio**: type II bursts (shock), type III bursts (particles).
- **Heliospheric imaging**: STEREO/HI images propagation.
- **3D reconstruction**: multi-spacecraft triangulation.

### 23.7 Detailed CME prediction

CME prediction challenges:

- **Occurrence**: predict which active regions will produce CMEs.
- **Speed**: initial speed from coronagraph; deceleration uncertain.
- **Arrival time**: ~10–20% uncertainty; improved by MHD models.
- **Impact**: whether CME will hit Earth; halo CMEs most likely.
- **Intensity**: magnetic field strength, speed at arrival.

Machine learning and ensemble modeling are improving predictions.

### 23.8 Detailed CME research frontiers

- **Stealth CMEs**: no low-coronal signature; hard to predict.
- **CME initiation**: which mechanism dominates?
- **CME magnetic field**: how does it relate to active region?
- **Switchbacks**: magnetic field reversals possibly from CMEs.
- **CME-CME interactions**: complex space weather.
- **Far-side CMEs**: detection via helioseismology.

### 23.9 Detailed CME observations

- **White-light coronagraphy**: LASCO, SECCHI; cataloged thousands.
- **EUV imaging**: SDO/AIA; initiation and early evolution.
- **In-situ**: magnetic clouds at L1, PSP, Solar Orbiter.
- **Radio**: type II bursts (shock), type III bursts (particles).
- **Heliospheric imaging**: STEREO/HI; propagation.
- **3D reconstruction**: multi-spacecraft triangulation.

### 23.10 Detailed CME models

- **Flux rope models**: torus instability, kink instability.
- **Breakout model**: reconnection at null point.
- **MHD simulations**: Manchester, Török, Aulanier; initiation.
- **Propagation models**: drag-based, MHD; arrival time.
- **Empirical models**: CME catalog statistics.

### 23.11 Detailed CME energetics

- **Kinetic energy**: ~10³¹–10³² erg.
- **Magnetic energy**: comparable or larger.
- **Total energy**: ~10³² erg; most energetic solar events.
- **Mass**: ~10¹²–10¹³ kg.
- **Speed**: ~300–3000 km s⁻¹.

### 23.12 Detailed CME space weather

- **Geomagnetic storms**: IMF southward reconnects with magnetosphere.
- **Radiation storms**: CME-driven shocks accelerate SEPs.
- **Satellite damage**: energetic particles; charging.
- **Power grids**: GICs damage transformers.
- **Communication**: ionospheric disturbances.

### 23.13 Detailed CME prediction

- **Occurrence**: predict which regions produce CMEs.
- **Speed**: initial speed; deceleration uncertain.
- **Arrival time**: ~10–20% uncertainty.
- **Impact**: Earth-directed likelihood.
- **Intensity**: magnetic field, speed at arrival.

### 23.14 Detailed CME research frontiers

- Initiation mechanism: which instability dominates?
- Stealth CMEs: no low-coronal signature.
- CME-CME interactions: complex events.
- Switchbacks: magnetic field reversals.
- Far-side CMEs: detection via helioseismology.

## 27. CME classification, catalogues, and occurrence statistics

**Morphological classification:** CMEs are commonly classified by
appearance in coronagraph imagery and by source-region properties.
The three-part structure — bright leading edge, dark cavity, bright
core — is the canonical morphology, though many CMEs lack a clear
cavity and appear as simple loop-like or irregular brightenings
(MULTI-OBSERVATION SUPPORTED; the three-part interpretation as flux
rope + cavity + filament material is STRONGLY SUPPORTED INCOMPLETE).

By kinematics, CMEs span speeds from ~10 km s⁻¹ (slow, streamer-blowout
type) to >2,500 km s⁻¹ (extreme events like the 2012 July 23 event
associated with the fastest measured CME, though speeds >2,000 km s⁻¹
are rare). The speed distribution peaks near ~400 km s⁻¹ for the
general population, with a tail extending to extreme events
(MULTI-OBSERVATION SUPPORTED; LASCO and STEREO catalogues).

By angular width: narrow CMEs (<20°) often originate from active
regions; wide CMEs (>60°) and halo CMEs (Earth-directed, appearing as
an expanding ring around the coronagraph occulter) are the most
geoeffective because their probability of Earth intersection is
highest (DIRECTLY OBSERVED; MULTI-OBSERVATION SUPPORTED).

**Occurrence statistics:** CME rates track the solar cycle but with
important nuances. The total CME rate (including faint, small events)
peaks near cycle maximum, but the rate of fast (>900 km s⁻¹) and
halo CMEs shows a different temporal profile — fast halo CMEs can
occur near cycle minimum when active regions are rare but highly
complex (MULTI-OBSERVATION SUPPORTED; e.g., the 2003 October events
near the declining phase). The fraction of CMEs associated with
flares decreases toward cycle minimum, while streamer-blowout and
filament-eruption CMEs become relatively more common (CONTESTED for
the precise cycle dependence of CME source types).

**Major catalogues:**
- **SOHO/LASCO CME catalogue (CDAW):** Maintained by the CDAW team
  at George Mason University; provides manual measurements of speed,
  width, position angle, and mass proxy for LASCO events since 1996 —
  the standard reference catalogue (DIRECTLY OBSERVED).
- **CACTus (Computer Aided CME Tracking):** Automated detection and
  characterization using wavelet-based image processing of LASCO and
  STEREO data (Robbrecht & Berghmans; DIRECTLY OBSERVED as a detection
  method).
- **SEEDS (Solar Eruptive Event Detection System):** Automated
  multi-instrument detection at NASA/GSFC (Howe & Stanger; DIRECTLY
  OBSERVED).
- **STEREO/SECCHI catalogues:** From twin STEREO spacecraft (2006–
  present, though STEREO-B contact lost 2014, re-established 2016 but
  with degraded data; STEREO-A continues) providing stereoscopic CME
  observations and the first 3D CME reconstruction (Mierla et al.;
  DIRECTLY OBSERVED).
- **SOHO/LASCO C2/C3:** The workhorse coronagraphs; C2 (2.2–15 R_sun)
  catches the early acceleration phase, C3 (3.7–30 R_sun) the
  propagation phase (DIRECTLY OBSERVED).
- **Solar Orbiter/METIS and SoloHI:** Coronagraphs on Solar Orbiter
  providing off-ecliptic CME observations; SoloHI images the
  heliosphere from L1-like vantage; METIS covers 1.6–15 R_sun in EUV
  and white light (DIRECTLY OBSERVED; launched 2020).

## 28. In-situ signatures and arrival-time prediction

**Magnetic clouds:** A subset of CMEs, when observed in situ at 1 AU,
show a smooth rotation of the magnetic field vector, low plasma β,
and enhanced magnetic field strength — the classic "magnetic cloud"
(Farrugia et al.; MULTI-OBSERVATION SUPPORTED). The interpretation as
a flux rope is strong but not unique; some clouds lack clear rotation,
and some flux-rope-like structures lack cloud signatures — the
mapping between coronagraph CME and in-situ structure remains
imperfect (STRONGLY SUPPORTED INCOMPLETE).

**Sheath and driver:** The CME-driven shock compresses ambient plasma
into a sheath ahead of the ejecta, producing enhanced density, speed,
and magnetic field turbulence — the region most responsible for
sudden storm commencements and initial geomagnetic disturbance
(DIRECTLY OBSERVED; MULTI-OBSERVATION SUPPORTED). The shock itself is
detected by type II radio bursts and by in-situ plasma measurements
(e.g., ACE, Wind, DSCOVR at L1).

**Arrival-time forecasting:** Predicting CME arrival at Earth is a
major operational challenge. Methods include:
- **Empirical:** The "drag-based model" (DBM; Vršnak et al.) parameterizes
  CME propagation as aerodynamic drag toward the solar-wind speed;
  calibrated on historical events, it gives arrival-time errors of
  ~±10–15 hours for typical events (MULTI-OBSERVATION SUPPORTED).
- **Ensemble modeling:** WSA-Enlil and EUHFORIA run ensembles of
  magnetohydrodynamic simulations varying initial CME parameters to
  produce probabilistic arrival-time and impact-parameter forecasts
  (MULTI-OBSERVATION SUPPORTED; used operationally at NOAA/SWPC and
  ESA).
- **In-situ constraints:** L1 monitors (ACE, Wind, DSCOVR) provide
  ~30–60 minutes warning for the shock and ejecta passage — the only
  reliable short-term predictor (DIRECTLY OBSERVED).

Arrival-time prediction remains the weakest link in space-weather
forecasting: even with modern models, errors of ±6–12 hours are
typical, and the sign of Bz within the ejecta — the key determinant
of geomagnetic storm intensity — is essentially unpredictable beyond
~a day in advance (CONTESTED; KNOWN LIMITATION).

## 29. CME–flare–filament relationships and trigger mechanisms

Not all CMEs are flare-associated, and not all flares produce CMEs.
The relationships:

- **Flare-associated CMEs:** The most energetic CMEs typically occur
  with X-class or strong M-class flares from complex active regions.
  The CME often precedes the flare peak by minutes to tens of minutes,
  suggesting a common driver — magnetic reconnection in a sheared
  arcade or flux rope that simultaneously accelerates the CME and
  powers the flare (MULTI-OBSERVATION SUPPORTED; CONTESTED for the
  causal ordering in individual events).
- **Filament/prominence eruptions:** Many CMEs originate from the
  eruption of a filament (a cool, dense plasma structure in a dipped
  magnetic field). The filament material often becomes the CME core.
  Filament eruptions can occur without flares (quiescent filament
  eruptions) or with only minor flares, and are a major source of
  slow-to-moderate CMEs (DIRECTLY OBSERVED; MULTI-OBSERVATION
  SUPPORTED).
- **Streamer blowouts:** CMEs that erupt from the helmet streamer
  belt without an active-region source, often associated with the
  eruption of a streamer stalk or a pseudostreamer — common near cycle
  minimum (MULTI-OBSERVATION SUPPORTED).
- **Stealth CMEs:** Events with no clear low-coronal signatures —
  no flare, no filament eruption, no EUV wave — that appear only in
  coronagraph data. Their origin (slow flux-rope rise, streamer
  instability, or failed eruption) is debated; they constitute a
  non-negligible fraction of the CME population and are operationally
  challenging because they give little warning (CONTESTED; ~10–20%
  of CMEs are classified as stealth in some catalogues — PRELIMINARY).

**Trigger mechanisms:** The leading models include ideal MHD
instabilities (kink, torus, breakout) and resistive processes
(flaresheet reconnection, tether-cutting). The breakout model —
where reconnection at a null point above a sheared arcade removes
overlying flux and triggers eruption — is well supported for some
events (e.g., the 2006 December 13 event) but is not universal
(STRONGLY SUPPORTED INCOMPLETE; see Forbes 2000 and successors).
Flux-emergence-triggered instabilities and ideal torus/kink
instability of pre-existing flux ropes are also strongly supported
for different event classes (MULTI-OBSERVATION SUPPORTED).

## 30. Extreme events and space-weather impact

**Extreme CME statistics:** The most geoeffective CMEs combine high
speed (>1,000 km s⁻¹), wide angular extent, and Earth-directed
trajectory. The Carrington event of 1859 — inferred from geomagnetic
records and auroral observations — is the benchmark extreme event,
with an estimated CME speed >2,000 km s⁻¹ and extreme geoeffectiveness
(OBSERVATIONALLY INFERRED from historical records; no direct CME
measurement exists for 1859). The 1989 March 13 event caused the
Hydro-Québec blackout; the 2003 October 28–29 events (Halloween
storms) produced the strongest geomagnetic storm since 1859 and
included X-class flares, fast CMEs, and extreme SEP events
(MULTI-OBSERVATION SUPPORTED).

**Solar energetic particles (SEPs):** Fast CMEs drive shocks that
accelerate ions to relativistic energies — the primary space-weather
hazard for astronauts and satellites. CME-driven SEP events peak near
cycle maximum and for fast, wide CMEs; the 2012 July 23 event produced
one of the largest SEP events of the space age, fortunately directed
away from Earth (DIRECTLY OBSERVED; MULTI-OBSERVATION SUPPORTED).
Ground-level enhancements (GLEs) — SEPs energetic enough to be
detected by ground neutron monitors — occur several times per cycle
and are associated with the fastest CMEs and flares (DIRECTLY
OBSERVED).

**Radiation belts and satellite damage:** CME-driven shocks and
sustained southward Bz inject electrons and protons into the Van
Allen belts, producing relativistic electron enhancements that damage
satellites (internal charging) and disrupt communications. The 1994
Anik E1/E2 satellite failures and the 2003 Halloween storm satellite
anomalies are documented cases (MULTI-OBSERVATION SUPPORTED; see
space_weather.md for the full treatment).

## 31. Open problems in CME physics

1. **Initiation mechanism is not unique.** Multiple models (ideal
   instability, resistive, breakout, flux emergence) explain subsets
   of events; no single mechanism accounts for all CMEs, and the
   relative importance of ideal vs. resistive processes is
   unresolved (CONTESTED).
2. **Pre-eruption magnetic configuration is poorly constrained.**
   Whether CMEs require a pre-existing flux rope or can form one
   during eruption is debated; observations of flux ropes in the low
   corona are limited by projection and resolution (CONTESTED;
   STRONGLY SUPPORTED INCOMPLETE for flux-rope prevalence).
3. **Arrival-time and Bz prediction remain unreliable.** The internal
   magnetic structure of the ejecta is essentially unpredictable
   beyond ~1 day; this is the fundamental limitation of geomagnetic
   storm forecasting (KNOWN LIMITATION).
4. **Stealth CME origin.** The mechanism by which CMEs erupt without
   low-coronal signatures is unknown; candidates include slow
   flux-rope ascent below detection threshold and sympathetic eruptions
   triggered by distant activity (UNKNOWN; CONTESTED).
5. **CME mass and energy budget.** CME kinetic energy, magnetic
   energy, and gravitational energy partitioning, and their relation
   to flare energy, are not yet quantitatively understood — CME
   kinetic energies span 10²⁹–10³² erg and correlate only loosely
   with flare class (MULTI-OBSERVATION SUPPORTED; CONTESTED for the
   physical relation).

## 32. Missions and observations for CME science

- **SOHO/LASCO:** The definitive CME coronagraph dataset since 1996;
   C2 and C3 provide the standard white-light CME record (DIRECTLY
   OBSERVED).
- **STEREO/SECCHI:** Twin-spacecraft stereoscopic imaging enabling
   3D CME reconstruction and the first off-ecliptic CME views; STEREO-A
   continues to operate (DIRECTLY OBSERVED).
- **SOHO/EIT and SDO/AUI/EUV:** EUV imaging of CMEs in the low corona,
   including the "three-part" structure and EUV waves associated with
   CME expansion (DIRECTLY OBSERVED).
- **Hinode/XRT:** Soft X-ray imaging of the low corona, sensitive to
   hot CME plasma and flare loops (DIRECTLY OBSERVED).
- **SDO/AIA:** Multi-temperature EUV imaging of CME initiation,
   flare ribbons, and the low-coronal signatures of eruptions
   (DIRECTLY OBSERVED).
- **Solar Orbiter/METIS and SoloHI:** Off-ecliptic CME imaging;
   METIS covers 1.6–15 R_sun in EUV and white light, SoloHI images
   the inner heliosphere (DIRECTLY OBSERVED; launched 2020).
- **Parker Solar Probe/WISPR:** White-light imaging of CMEs and the
   inner heliosphere from perihelia down to ~10 R_sun — unprecedented
   proximity for CME observations (DIRECTLY OBSERVED; launched 2018).
- **PROBA-2/SWAP, PICARD/SODISM:** EUV coronagraphy and irradiance
   context (DIRECTLY OBSERVED).
- **Ground-based:** MLSO/CoMP (coronal magnetometry — first routine
   measurements of the coronal magnetic field via Fe XIII 10747 Å
   forbidden-line polarimetry; STRONGLY SUPPORTED INCOMPLETE for CME
   applications), MLSO/K-Cor and the upgraded CoMP, and the upcoming
   DKIST Cryo-NIRSP coronal observations (DIRECTLY OBSERVED for
   routine coronal magnetometry).

## 24. Bibliography

### Books
- Stix, M., *The Sun: An Introduction* (Springer, 2nd ed. 2002).
- Priest, E., *Solar Magnetohydrodynamics* (Dordrecht, 1982).
- Webb, D. F., et al., *Coronal Mass Ejections: A Primer* (2006).
- Vourlidas, A., et al., "The fast and furious nature of coronal
  mass ejections," ApJ 622, 1216 (2005).
- Chen, J., "Coronal mass ejections," Space Sci. Rev. 150, 133
  (2009).

### Review articles
- Vourlidas, A., et al., "The fast and furious nature of coronal
  mass ejections," ApJ 622, 1216 (2005).
- Chen, J., "Coronal mass ejections," Space Sci. Rev. 150, 133
  (2009).
- Webb, D. F., & Howard, T. A., "Coronal mass ejections: an
  introduction," Living Rev. Sol. Phys. 9, 3 (2012).
- Bothmer, V., & Dagnewsky, N. N., "Coronal mass ejections," Space
  Sci. Rev. 137, 295 (2008).
- Forbes, T. G., "A review on the genesis of coronal mass
ejections," J. Geophys. Res. 105, 23153 (2000).
- Gopalswamy, N., "CME parameters affecting geomagnetic
  storms," in *Space Weather* (2006).

### Original papers
- Tousey, R., "The solar corona," Space Sci. Rev. 13, 278 (1973).
- Hundhausen, A. J., et al., "Coronal transient observations," Solar
  Phys. 59, 195 (1979).
- Gosling, J. T., et al., "The interplanetary disturbance associated
  with the solar wind transient of 7 May 1979," J. Geophys. Res.
  85, 2163 (1980).
- Sheeley, N. R., et al., "Coronal mass ejections: 1. Major
  morphological and internal structures," J. Geophys. Res. 84, 72
  (1979).
- Hundhausen, A. J., "Properties of coronal mass ejections: SOHO
  observations within 30 solar radii," J. Geophys. Res. 103, 16477
  (1998).
- Gopalswamy, N., et al., "The SOHO/LASCO CME catalog," GRL 32,
  L12S03 (2005).
- Manchester, W. B., et al., "Three-dimensional MHD simulations of
  coronal mass ejections," ApJ 622, 1225 (2005).
- Török, T., & Kliem, B., "Confined and eruptive filament eruptions
  and coronal mass ejections," A&A 406, 1043 (2003).
- Forbes, T. G., & Priest, E. R., "Photospheric magnetic field
  changes during filament eruptions and two-ribbon flares,"
  ApJ 446, 377 (1995).

### Mission documents / data releases
- SOHO/LASCO CME catalog (CDAW).
- STEREO/SECCHI data archive.
- SDO/AIA data via JSOC.
- Parker Solar Probe data via NASA/SSC.
- Solar Orbiter data via ESA/NASA.
- ACE, Wind data via NASA/GSFC.

### Web resources
- CDAW CME catalog; NOAA Space Weather Prediction Center; NASA
  Heliophysics Science Division.

## 24. Glossary

- **CME**: coronal mass ejection; massive coronal eruption.
- **Flux rope**: twisted magnetic structure; CME core.
- **Magnetic cloud**: in-situ CME signature; rotating field.
- **Sheath**: compressed solar wind ahead of CME.
- **Halo CME**: CME directed toward Earth; appears as halo.
- **Stealth CME**: CME without clear low-coronal signature.
- **CME-driven shock**: shock driven by fast CME; accelerates
  particles.
- **Geomagnetic storm**: disturbance of Earth's magnetosphere.
- **SEP**: solar energetic particle.
- **GIC**: geomagnetically induced current; affects power grids.
- **Torus instability**: instability of twisted flux rope.
- **Breakout model**: CME initiation via reconnection at null point.

## 25. Equation and symbol index

- E_k = Mv²/2 — CME kinetic energy
- v_A = B/√(μ₀ρ) — Alfvén speed
- t = 1.5×10¹¹/v — CME travel time to Earth
- v_range ~300–3000 km s⁻¹ — CME speed distribution

Symbols: M (CME mass, kg), v (CME speed, m s⁻¹), B (magnetic field,
T), ρ (density, kg m⁻³), μ₀ (permeability), E_k (kinetic energy,
J), t (travel time, s).

## 26. Suggested further study

- Stix (2002) for general solar physics.
- Priest (1982) for MHD.
- Webb et al. (2006) for CME primer.
- Chen (2009) for CME review.
- Forbes (2000) for CME initiation review.

