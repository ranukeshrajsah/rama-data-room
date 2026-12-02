---
domain_id: AA-09-133
title: Solar Corona
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: solar-physics-agent
keywords: [solar corona, coronal heating, coronal holes, solar wind, CME, Parker Solar Probe, Solar Orbiter]
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/09_SOLAR_PHYSICS/solar_corona.md
document_type: document
last_reviewed: 2026-11-24
---

# Solar Corona


## Abstract

The solar corona is the outermost layer of the Sun's atmosphere — a
hot (1–3×10⁶ K), tenuous, magnetically structured plasma extending
from the transition region (~2000 km above the photosphere) to several
solar radii and beyond. It is the site of the most energetic solar
phenomena: flares, coronal mass ejections, solar wind acceleration,
and the source of space weather. The corona presents the Sun's most
famous unsolved problem — why it is hundreds of times hotter than the
photosphere despite being farther from the energy source. This treatise
covers the corona's structure, heating mechanisms (still uncertain),
magnetic topology, solar wind connection, and its role in heliophysics.

## 1. Definition and scope

This domain covers the solar corona: the region above the transition
region where T ≈ 1–3×10⁶ K, density drops to ~10⁸–10⁹ m⁻³ (quiet Sun)
to ~10¹⁰–10¹¹ m⁻³ (active regions), and the plasma is dominated by
magnetic fields (β ≪ 1). It includes coronal structure (loops,
streamers, holes), heating mechanisms, solar wind acceleration, and
the connection to the heliosphere. The chromosphere and transition
region are treated in `chromosphere.md`; solar wind details in
`solar_wind.md`; CMEs in `coronal_mass_ejections.md`.

## 2. Historical origins

- **Edlén (1943)**: identified highly ionized emission lines (Fe X,
  Fe XIV, Ni XII) during eclipses, proving T ~ 10⁶ K — the "coronal
  heating problem" was born.
- **Grotrian, Unsöld (1940s)**: independent confirmation of hot corona.
- **Biermann (1946)**: predicted the solar wind from comet tail
  observations (ion tails point away from Sun regardless of comet
  motion).
- **Parker (1958)**: theoretical model of the solar wind; predicted
  supersonic outflow driven by coronal heating.
- **Skylab (1973–74)**: X-ray and EUV observations revealed coronal
  holes and structure.
- **SOHO (1995–present)**: LASCO coronagraph, EIT, SUMER, CDS —
  continuous coronal monitoring.
- **Hinode (2006–present)**: XRT X-ray imaging, EIS spectroscopy.
- **SDO (2010–present)**: AIA multi-wavelength EUV imaging.
- **STEREO (2006–2014)**: dual-spacecraft 3D coronal imaging.
- **Parker Solar Probe (2018–present)**: in-situ measurements within
  ~10 R⊙.
- **Solar Orbiter (2020–present)**: remote sensing + in-situ at high
  latitudes.

## 3. Development of understanding

The corona was initially seen only during eclipses. Space missions
transformed it into a continuously observed, multi-wavelength
phenomenon. Key milestones: identification of coronal holes as
fast solar wind sources (Ulysses); recognition that the corona is
magnetically structured (loops, streamers); discovery of nanoflares
and Alfvén waves as heating candidates; Parker Solar Probe's direct
measurements of the sub-Alfvénic solar wind and coronal plasma.

## 4. Fundamental physical principles

1. **Magnetic field dominance.** In the corona, plasma β = p_gas/p_mag
   ≪ 1 (typically 0.01–0.1); the magnetic field dictates the plasma
   structure. Field lines form closed loops (active regions,
   streamers) or extend open to interplanetary space (coronal holes,
   solar wind).
2. **Optically thin emission.** The corona is optically thin in
   continuum and most lines; emission measure EM = ∫n_e² ds is the
   key diagnostic.
3. **Energy balance.** The corona loses energy by radiation (optically
   thin lines) and thermal conduction to the transition region; it
   must be heated continuously by magnetic processes.
4. **MHD waves.** Alfvén waves, slow-mode waves, and fast-mode waves
   propagate in the corona; dissipation may heat the plasma.
5. **Magnetic reconnection.** Reconnection of magnetic field lines
   releases energy; may heat the corona and drive flares/CMEs.
6. **Solar wind acceleration.** The corona's thermal pressure and
   wave pressure accelerate the solar wind to supersonic speeds.

## 5. Mathematical foundations

### 5.1 Hydrostatic equilibrium with magnetic field

$$\frac{dp}{dr} = -\rho g - \frac{d}{dr}\left(\frac{B^2}{8\pi}\right) - \frac{1}{4\pi}(\mathbf{B}\cdot\nabla)\mathbf{B}\cdot\hat{r}$$

(cgs units). In the corona, magnetic terms often dominate over gravity.

### 5.2 Emission measure

For optically thin plasma, the line intensity:
$$I_\lambda = \frac{1}{4\pi}\int G_\lambda(T) n_e n_H ds$$
where G_λ(T) is the contribution function and EM = ∫n_e² ds.

### 5.3 Radiative losses

The coronal radiative loss function Λ(T) ~ 10⁻³⁶–10⁻³⁵ W m³ at
coronal temperatures (peaks around T ~ 10⁵ K for transition region,
~10⁶–10⁷ K for corona). Energy loss per unit volume:
$$Q_{\rm rad} = n_e n_H \Lambda(T)$$

### 5.4 Thermal conduction

Spitzer conductivity along field lines:
$$F_c = -\kappa_0 T^{5/2} \frac{dT}{ds},\quad \kappa_0 \approx 10^{-6}\ \mathrm{W\ m^{-1} K^{-7/2}}$$

The T^{5/2} dependence makes conduction extremely efficient at
coronal temperatures; heat is rapidly redistributed along loops.

### 5.5 Alfvén wave heating

Alfvén waves carry energy flux:
$$F_A = \frac{1}{2}\rho v_A \delta v^2$$
where v_A = B/√(μ₀ρ) is the Alfvén speed and δv is the wave
velocity amplitude. Dissipation of Alfvén waves may heat the corona.

Worked example — coronal heating requirement: quiet Sun corona
requires ~10⁵ W m⁻² (integrated heating flux) to balance radiative
and conductive losses. Active regions require ~10⁶–10⁷ W m⁻².
Alfvén waves with δv ~ 10 km s⁻¹ and v_A ~ 1000 km s⁻¹ in a
corona with ρ ~ 10⁻¹² kg m⁻³ carry F_A ~ 0.5 × 10⁻¹² × 10⁶ ×
(10⁴)² ~ 5×10⁴ W m⁻² — comparable to requirements.

### 5.6 Solar wind acceleration (Parker model)

The Parker solar wind model gives the radial velocity u(r) from:
$$\left(u - \frac{c_s^2}{u}\right)\frac{du}{dr} = \frac{2c_s^2}{r} - \frac{GM_\odot}{r^2}$$
where c_s is the isothermal sound speed. The critical point (sonic
point) is at r_c = GM/(2c_s²) ~ 4–5 R⊙ for T ~ 1–2 MK.

## 6. Physical mechanisms

### 6.1 Coronal structure

- **Quiet Sun corona**: T ~ 1 MK, n_e ~ 10⁸–10⁹ m⁻³, faint EUV
  emission; dominated by network magnetic fields.
- **Active region corona**: T ~ 2–3 MK, n_e ~ 10¹⁰–10¹¹ m⁻³, bright
  EUV/X-ray emission; closed magnetic loops.
- **Coronal holes**: dark in EUV, low density, open magnetic field;
  sources of fast solar wind (~800 km s⁻¹).
- **Streamers**: helmet-shaped structures at streamer boundaries;
  sources of slow solar wind (~400 km s⁻¹).
- **Prominences/filaments**: cool plasma suspended in corona.

### 6.2 Magnetic loops

- Closed field lines connect opposite magnetic polarities; plasma
  confined in loops.
- Loop lengths ~10⁴–10⁵ km; temperatures ~1–3 MK.
- EUV emission from loops traces magnetic field topology.
- Loop heating: nanoflares, wave dissipation, reconnection.

### 6.3 Coronal heating mechanisms (candidates)

- **Nanoflare heating** (Parker 1988): small, impulsive magnetic
  reconnection events; each releases ~10²⁴–10²⁵ J; frequency
  distribution determines heating.
- **Alfvén wave heating**: waves propagate from photosphere/chromosphere
  and dissipate in corona; observed by Hinode and Solar Orbiter.
- **Magnetic reconnection**: large-scale reconnection at current
  sheets; drives flares and CMEs but may also contribute to steady
  heating.
- **MHD turbulence**: turbulent cascade dissipates magnetic energy.
- **Ambipolar diffusion**: in partially ionized plasma, neutrals and
  ions decouple, dissipating currents.

### 6.4 Solar wind connection

- **Coronal holes**: open field lines → fast solar wind (~800 km s⁻¹,
  low density, high temperature).
- **Streamer boundaries**: slower, denser wind (~400 km s⁻¹).
- **Active region outflows**: slow wind from active region edges.
- **Parker Solar Probe**: measured the sub-Alfvénic solar wind region
  and the transition to super-Alfvénic flow.

## 7. Classification systems

- By temperature: quiet Sun (~1 MK), active regions (~2–3 MK),
  flares (~10–20 MK), CMEs (~10⁶ K but much denser).
- By magnetic topology: closed loops, open field lines, streamers,
  coronal holes.
- By emission: EUV lines (Fe IX–Fe XV), X-rays (thermal bremsstrahlung,
  lines), white-light (Thomson scattering).
- By region: quiet Sun, active regions, coronal holes, streamers.
- By dynamics: static loops, oscillating loops, erupting structures.

## 8. Observational evidence

- **EUV imaging**: SDO/AIA 171, 193, 211, 304 Å channels show corona
  structure; Hinode/XRT X-ray images; SOHO/EIT. DIRECTLY OBSERVED.
- **White-light coronagraphy**: LASCO, SECCHI show streamers and CMEs.
  DIRECTLY OBSERVED.
- **Spectroscopy**: SUMER, CDS, EIS measure coronal lines; temperature
  and density diagnostics. DIRECTLY OBSERVED.
- **Magnetic field**: photospheric magnetograms (HMI) extrapolated to
  corona; coronal field not directly measured. DIRECTLY OBSERVED
  (photosphere) / OBSERVATIONALLY INFERRED (corona).
- **In-situ measurements**: Parker Solar Probe, Solar Orbiter, ACE,
  Wind measure solar wind plasma and fields. DIRECTLY OBSERVED.
- **Radio observations**: type II/III bursts, gyroresonance emission.
  DIRECTLY OBSERVED.

## 9. Experimental methods

- **EUV/X-ray imaging**: multi-wavelength imaging of coronal structure.
- **Spectroscopy**: line intensity, width, Doppler shift diagnostics.
- **Polarimetry**: EUV/X-ray polarization (limited); radio polarization.
- **Coronagraphy**: white-light and EUV coronagraphs.
- **In-situ measurements**: plasma, fields, particles (Parker Solar
  Probe, Solar Orbiter, ACE, Wind).
- **3D MHD simulations**: Bifrost, MURaM, MAS (Magnetohydrodynamic
  Algorithm outside a Sphere) model corona.
- **Magnetic field extrapolation**: potential field, nonlinear force-free
  field models.

## 10. Instrumentation and measurement

- **SDO/AIA**: 10 EUV/UV channels, 12 s cadence, full-disk.
- **Hinode/XRT**: X-ray telescope; coronal imaging.
- **SOHO/LASCO**: white-light coronagraph; CME detection.
- **STEREO/SECCHI**: dual-spacecraft coronagraphs; 3D CME imaging.
- **Parker Solar Probe**: FIELDS, SWEAP, WISPR instruments; in-situ
  + remote sensing.
- **Solar Orbiter**: EUI, PHI, SPICE, METIS; remote sensing + in-situ.
- **ACE, Wind**: L1 monitors of solar wind.
- **Radio**: Nobeyama, RATAN, LOFAR, MWA.

## 11. Theoretical models

- **Magnetohydrodynamic models**: MAS, Bifrost, MURaM — model corona
  with magnetic fields.
- **Solar wind models**: Parker wind, MHD wind models (e.g., ZEPHYR,
  AWSoM).
- **Coronal heating models**: nanoflare heating, Alfvén wave heating,
  reconnection models.
- **Magnetic field extrapolation**: potential field source surface
  (PFSS), nonlinear force-free field (NLFFF).
- **CME models**: flux rope models, MHD simulations of eruptions.

## 12. Important discoveries

- **Hot corona**: Edlén's 1943 discovery; T ~ 10⁶ K.
- **Coronal holes**: identified as fast solar wind sources (Skylab,
  Ulysses).
- **Solar wind**: Parker's 1958 prediction; confirmed by Mariner 2
  (1962).
- **CMEs**: identified in coronagraph images; linked to flares and
  space weather.
- **Nanoflares**: small impulsive heating events; inferred from EUV
  brightenings.
- **Alfvén waves**: detected in corona; may heat the plasma.
- **Sub-Alfvénic solar wind**: Parker Solar Probe measured the region
  where solar wind speed < Alfvén speed (~10–20 R⊙).
- **Switchbacks**: Parker Solar Probe discovered magnetic field
  reversals in the solar wind; origin debated.

## 13. Major scientific contributors

Edlén (corona temperature), Biermann (solar wind prediction),
Parker (solar wind theory, coronal heating), Antiochos (coronal
structure), Withbroe (transition region), Cranmer (wave heating),
van Ballegooijen (Alfvén waves), De Pontieu (IRIS science),
McIntosh (coronal heating), Antiochos & Linker (solar wind models),
Vourlidas (CMEs), Guhathakurta (solar wind).

## 14. Important objects and systems

- The solar corona: unique accessible stellar corona.
- Coronal holes: sources of fast solar wind.
- Active regions: bright, magnetically complex regions.
- Streamers: helmet-shaped structures at streamer boundaries.
- Solar wind: supersonic outflow from corona.
- CMEs: massive eruptions of coronal plasma and magnetic field.

## 15. Representative case studies

- **Coronal heating problem**: corona at ~1–3 MK requires heating
  ~10⁵–10⁶ W m⁻²; mechanism still uncertain.
- **Coronal hole solar wind**: fast wind (~800 km s⁻¹) from polar
  coronal holes; slow wind (~400 km s⁻¹) from streamer boundaries.
- **Parker Solar Probe encounters**: measured the sub-Alfvénic solar
  wind, Alfvénic fluctuations, and switchbacks within ~10–20 R⊙.
- **Solar Orbiter high-latitude**: images of polar corona; connection
  between polar and equatorial structure.
- **STEREO 3D CME observations**: reconstructed CME propagation and
  geometry.
- **Nanoflare heating evidence**: EUV brightenings consistent with
  impulsive heating.

## 16. Current research

- Coronal heating: which mechanism dominates? Nanoflares, Alfvén waves,
  reconnection — likely a combination.
- Solar wind acceleration: how does the corona accelerate the wind?
- Switchback origin: magnetic field reversals in solar wind.
- CME initiation and propagation.
- Coronal magnetic field topology and its connection to heliosphere.
- Space weather origins: active region evolution, flare/CME productivity.

## 17. Competing theories / unresolved tensions

- **Coronal heating**: wave heating vs. nanoflare heating vs.
  reconnection — no consensus; likely multiple mechanisms.
- **Solar wind acceleration**: thermal pressure vs. Alfvén wave
  pressure vs. reconnection — which dominates in fast vs. slow wind.
- **Switchbacks**: origin of magnetic field reversals; may be
  generated in corona or evolve during propagation.
- **Coronal magnetic field**: direct measurement vs. extrapolation;
  how well do models reproduce reality?

## 18. Uncertainties and observational limitations

- The corona is optically thin; line-of-sight integration complicates
  3D structure.
- Coronal magnetic field is not directly measured (only extrapolated
  from photosphere).
- The heating mechanism is inferred, not directly observed.
- Small-scale structure (nanoflares, current sheets) below resolution.
- In-situ measurements are limited to specific locations (L1, Parker
  Solar Probe, Solar Orbiter).
- The transition region is thin and requires high-resolution UV
  spectroscopy.

## 19. Unsolved problems

1. What heats the corona to ~1–3 MK and maintains it against losses?
2. How is the solar wind accelerated to supersonic speeds?
3. What is the origin of switchbacks in the solar wind?
4. How do CMEs initiate and propagate through the corona?
5. How does the coronal magnetic field connect the interior dynamo to
   the heliosphere?
6. What determines the slow vs. fast solar wind composition and speed?

## 20. Interdisciplinary relationships

- Stellar astrophysics: coronae of other stars.
- Plasma physics: MHD, reconnection, wave-particle interactions.
- Fluid dynamics: convection, turbulence.
- Atomic physics: line formation, ionization balance.
- Heliophysics: solar-terrestrial connections.
- Space weather: coronal phenomena drive space weather.
- Plasma astrophysics: coronae of other stars, accretion discs.

## 21. Future research directions

- Solar Orbiter high-latitude observations of the corona.
- Parker Solar Probe continued encounters (down to ~9.86 R⊙).
- Next-generation EUV/X-ray instruments (e.g., Solar-C EUVST).
- 3D MHD simulations of the full corona.
- Direct coronal magnetic field measurements.
- Better understanding of CME initiation and propagation.
- Connection between coronal dynamics and space weather.

## 22. Comprehensive synthesis

The solar corona is the Sun's outer atmosphere — a hot, tenuous,
magnetically structured plasma where the most energetic solar phenomena
occur. It presents the famous coronal heating problem: why is the corona
hundreds of times hotter than the photosphere? Candidate mechanisms —
nanoflares, Alfvén waves, reconnection — are all plausible but none is
confirmed as dominant. Modern space missions (SDO, Hinode, Solar Orbiter,
Parker Solar Probe) provide unprecedented observations, including direct
measurements of the sub-Alfvénic solar wind. The corona is the interface
between the Sun and the heliosphere, driving space weather and shaping
the solar system's plasma environment.

## 23. Extended physical treatment

### 23.1 Detailed coronal structure

The corona extends from the transition region (~2000 km above
photosphere) to several solar radii. Its structure is dominated
by the magnetic field:

**Quiet Sun corona:**
- T ~ 1 MK; n_e ~ 10⁸–10⁹ m⁻³
- Diffuse EUV emission; network brightening
- Open and closed field mix

**Active region corona:**
- T ~ 2–3 MK; n_e ~ 10¹⁰–10¹¹ m⁻³
- Bright EUV/X-ray emission; closed magnetic loops
- Flare and CME sources

**Coronal holes:**
- Dark in EUV; low density; open magnetic field
- Sources of fast solar wind (~800 km s⁻¹)
- Polar holes during solar minimum; equatorial holes at maximum

**Streamers:**
- Helmet-shaped structures at streamer boundaries
- Sources of slow solar wind (~400 km s⁻¹)
- Helmet streamer belt near equator

**Prominences/filaments:**
- Cool plasma suspended in corona; erupt to become CMEs

### 23.2 Detailed coronal heating problem

The corona requires heating ~10⁵–10⁶ W m⁻² (integrated flux) to
balance radiative and conductive losses. The photospheric energy
flux is only ~10⁻³ of this — the corona must be heated by magnetic
energy dissipation. Candidate mechanisms:

**Nanoflare heating (Parker 1988):**
- Small impulsive reconnection events; each ~10²⁴–10²⁵ J
- Frequency distribution determines heating rate
- Predicts EUV brightenings; may explain coronal emission
- Problem: nanoflares not directly observed at required frequency

**Alfvén wave heating:**
- Waves propagate from photosphere/chromosphere; dissipate in corona
- Energy flux ~10³–10⁴ W m⁻²; may be sufficient
- Observed by Hinode, Solar Orbiter; dissipation mechanism unclear

**Magnetic reconnection:**
- Large-scale reconnection at current sheets; drives flares/CMEs
- May contribute to steady heating via small-scale reconnection
- Problem: reconnection sites not directly observed

**MHD turbulence:**
- Turbulent cascade dissipates magnetic energy
- May explain coronal heating in active regions
- Requires sufficient turbulence injection

The coronal heating problem remains one of the major unsolved
problems in solar physics; likely a combination of mechanisms
operates.

### 23.3 Detailed coronal diagnostics

Key coronal emission lines and diagnostics:

- **EUV lines**: Fe IX–Fe XV (e.g., Fe IX 171 Å, Fe XII 193 Å,
  Fe XV 284 Å); temperature-sensitive; density diagnostics.
- **X-rays**: thermal bremsstrahlung; T ~ 10⁶–10⁷ K; active regions.
- **White-light**: Thomson scattering; density diagnostics.
- **Radio**: gyrosynchrotron emission from energetic electrons;
  plasma emission at plasma frequency.

Emission measure EM = ∫n_e² ds is the key diagnostic; relates to
line intensity via contribution function G_λ(T).

### 23.4 Detailed solar wind connection

The corona is the source of the solar wind:

- **Coronal holes**: open field lines → fast wind (~800 km s⁻¹)
- **Streamer boundaries**: slow wind (~400 km s⁻¹)
- **Active regions**: outflows at edges; slow wind
- **Parker Solar Probe**: measured acceleration region within ~10 R⊙

The transition from closed to open field determines whether plasma
escapes or is trapped; this is controlled by the magnetic field
topology.

### 23.5 Detailed coronal magnetic field

The coronal magnetic field is not directly measured; it is
extrapolated from photospheric magnetograms:

- **Potential field source surface (PFSS)**: assumes field is
  potential (current-free) below source surface (~2.5 R⊙); simple
  but useful for large-scale structure.
- **Linear force-free field (LFFF)**: assumes ∇×B = αB with constant
  α; better for active regions.
- **Nonlinear force-free field (NLFFF)**: assumes ∇×B = α(r)B with
  varying α; most realistic but computationally expensive.

The accuracy of extrapolations is limited by boundary conditions
(photospheric field measurements) and the force-free assumption.

### 23.6 Detailed coronal dynamics

The corona is highly dynamic:

- **Coronal loops**: closed magnetic structures; oscillations,
  heating, cooling.
- **Eruptions**: flares, CMEs, prominence eruptions.
- **Waves**: Alfvén waves, slow-mode waves, fast-mode waves.
- **Reconnection**: current sheets, null points, separators.
- **Flows**: upflows in active regions, downflows in loops.

### 23.7 Detailed coronal mass loss

The solar wind carries mass from the corona:

- **Mass loss rate**: ~2×10⁻¹⁴ M⊙/yr ~ 10⁹ kg/s
- **Composition**: H, He, trace elements; FIP fractionation
- **Charge states**: high in fast wind, low in slow wind
- **Magnetic field**: carried outward; forms Parker spiral

### 23.8 Detailed coronal space weather

The corona is the source of space weather:

- **Flares**: energy release in active region corona.
- **CMEs**: massive eruptions of coronal plasma and field.
- **Solar energetic particles**: accelerated in flares and CME
  shocks.
- **Solar wind**: continuous outflow; CMEs are transient disturbances.

### 23.9 Detailed coronal observations

- **EUV imaging**: SDO/AIA 171, 193, 211, 304 Å; Hinode/XRT;
  SOHO/EIT — multi-wavelength coronal structure.
- **White-light**: LASCO, SECCHI coronagraphs; streamers, CMEs.
- **X-rays**: Hinode/XRT, RHESSI, NuSTAR; hot plasma.
- **Spectroscopy**: SUMER, CDS, EIS; temperature, density, velocity.
- **Radio**: gyrosynchrotron, plasma emission; magnetic field.
- **In-situ**: Parker Solar Probe, Solar Orbiter; plasma, fields.

### 23.10 Detailed coronal models

- **MHD simulations**: MAS, Bifrost, MURaM; self-consistent corona.
- **Magnetic extrapolation**: PFSS, LFFF, NLFFF; field topology.
- **Heating models**: nanoflare, Alfvén wave, reconnection.
- **Wind models**: Parker wind, ZEPHYR, AWSoM; acceleration.

### 23.11 Detailed coronal composition

- **Elements**: H, He, C, N, O, Ne, Mg, Si, S, Ar, Ca, Fe.
- **Ionization**: fully ionized; high charge states.
- **FIP fractionation**: low-FIP elements enhanced; high-FIP depleted.
- **Diagnostics**: EUV line ratios; solar wind charge states.

### 23.12 Detailed coronal timescales

- **Radiative cooling**: ~hours to days for loops.
- **Conductive cooling**: ~minutes to hours.
- **Alfvén crossing**: ~minutes for loops.
- **Reconnection**: ~seconds to minutes.
- **Solar cycle**: ~11 years.

### 23.13 Detailed coronal heating requirements

Energy balance: corona loses energy by radiation (optically thin
lines) and conduction to transition region. Required heating:

- **Quiet Sun**: ~10⁵ W m⁻² integrated.
- **Active regions**: ~10⁶–10⁷ W m⁻².
- **Flares**: ~10⁸–10⁹ W m⁻² transient.

Mechanisms must supply this continuously; magnetic energy is the
only viable source.

### 23.14 Detailed coronal space weather

Corona drives space weather:

- **Flares**: energy release in active region corona.
- **CMEs**: massive eruptions of coronal plasma.
- **Solar wind**: continuous outflow; fast/slow components.
- **SEPs**: accelerated in flares and CME shocks.
- **Switchbacks**: magnetic field reversals in solar wind.

### 23.15 Detailed coronal unsolved problems

1. What heats the corona?
2. How is the solar wind accelerated?
3. What is the origin of switchbacks?
4. How do CMEs initiate?
5. How does coronal field connect to heliosphere?

## 27. Coronal structures and their magnetic topology

The corona is organized into distinct magnetic structures, each with
characteristic plasma properties and dynamics.

**Helmet streamers:** The large, bright, helmet-shaped structures
visible in white-light coronagraphs during solar minimum. They are
closed magnetic loops anchored at the photosphere, extending to
~2–3 R_sun, with a dense, cool streamer stalk at their center.
They mark the boundary between open field regions of opposite
polarity — the heliospheric current sheet originates from the
streamer belt (DIRECTLY OBSERVED; MULTI-OBSERVATION SUPPORTED).
Streamer plasma sheet properties (slow wind, high density) make
them a major source of slow solar wind (see solar_wind.md).

**Coronal holes:** Dark regions in EUV and X-ray images where the
magnetic field is open and unipolar, allowing fast solar wind to
escape. They are largest at the poles during solar minimum and
migrate to lower latitudes near cycle maximum. Coronal holes are
the source of the fast solar wind (~700–800 km s⁻¹) and high-speed
streams that drive recurrent geomagnetic activity (DIRECTLY
OBSERVED; MULTI-OBSERVATION SUPPORTED; see solar_wind.md).

**Active region loops:** Bright, hot loops over sunspot groups,
visible in EUV and X-ray. They are closed magnetic structures
with temperatures of 1–10 MK, often showing multi-thermal
structure. Loop oscillations (kink, sausage modes) are observed
and used for coronal seismology — inferring magnetic field strength
and plasma parameters from oscillation periods and damping
(MULTI-OBSERVATION SUPPORTED; DIRECTLY OBSERVED; see
solar_magnetohydrodynamics.md for the MHD wave physics).

**Pseudostreamers:** Similar in appearance to helmet streamers but
with a different magnetic topology — they separate open field
regions of the *same* polarity and do not produce a heliospheric
current sheet. They are distinguished from helmet streamers by
coronal magnetic field extrapolation and by their plasma
composition (MULTI-OBSERVATION SUPPORTED; Wang et al.).

**Polar plumes:** Narrow, ray-like structures rooted in polar
coronal holes, visible in white light and EUV. They are dense,
cooler plasma enhancements within the fast wind, possibly
associated with small-scale magnetic reconnection at their
footpoints or with supergranular network boundaries (MULTI-
OBSERVATION SUPPORTED; mechanism CONTESTED).

**Coronal bright points:** Small, bright EUV/X-ray features in the
quiet Sun, associated with small bipolar magnetic regions. They
are the smallest closed magnetic structures in the corona and
may contribute to coronal heating through nanoflare-like
processes (DIRECTLY OBSERVED; STRONGLY SUPPORTED INCOMPLETE for
their heating contribution).

## 28. Coronal heating mechanisms — quantitative assessment

The coronal heating problem requires an energy flux of order
10⁵–10⁶ erg cm⁻² s⁻¹ (quiet Sun to active region) to balance
radiative and conductive losses. The leading candidates:

**Magnetic reconnection / nanoflares:** Parker's nanoflare
hypothesis — that the corona is heated by a storm of small,
unresolved reconnection events — remains viable. Evidence
includes the observed power-law distribution of flare energies
extending to unresolved small scales, the ubiquitous transient
brightenings observed by IRIS and SDO/AIA, and the correlation
between magnetic field complexity and coronal heating (STRONGLY
SUPPORTED INCOMPLETE; CONTESTED for whether nanoflares alone
supply the required flux).

**Alfvén wave heating:** Alfvén waves generated by photospheric
convection propagate along magnetic field lines and dissipate
via phase mixing, resonant absorption, or turbulent cascade.
Observations of non-thermal line widths in coronal lines
(e.g., SDO/AIA 171/193 Å, Hinode/EIS) show excess broadening
consistent with unresolved waves; Solar Orbiter/SPICE and
Parker Solar Probe have detected Alfvénic fluctuations in the
solar wind (MULTI-OBSERVATION SUPPORTED; STRONGLY SUPPORTED
INCOMPLETE for the dissipation mechanism).

**MHD turbulence:** The corona may be heated by a turbulent
cascade of MHD fluctuations, analogous to solar wind turbulence.
The observed non-thermal velocities and the scaling of
non-thermal line widths with temperature support this picture
(STRONGLY SUPPORTED INCOMPLETE; CONTESTED for the energy
cascade rate).

**Magnetic braiding:** The random walk of photospheric footpoints
by supergranular convection braids coronal field lines, building
free magnetic energy that is released by reconnection — the
"Parker braiding" or "nanoflare" scenario in its modern form
(MULTI-OBSERVATION SUPPORTED; STRONGLY SUPPORTED INCOMPLETE).

The relative contributions of these mechanisms likely vary with
magnetic topology: wave heating may dominate in open-field
regions (coronal holes, plumes) while reconnection dominates in
closed-field active regions (CONTESTED; STRONGLY SUPPORTED
INCOMPLETE).

## 29. Coronal magnetometry and magnetic field extrapolation

Direct coronal magnetic field measurements are extremely difficult
because the corona is optically thin and the Zeeman effect is
weak. The primary methods:

**Coronal emission line polarimetry:** The forbidden Fe XIII
10747 Å line (and Fe XIV 5303 Å) emits polarized light due to
the Hanle and Zeeman effects. The Mauna Loa Solar Observatory
Coronal Multichannel Polarimeter (CoMP) has produced routine
full-disk coronal magnetograms since ~2012, measuring the plane-
of-sky magnetic field component with ~0.1 G sensitivity
(MULTI-OBSERVATION SUPPORTED; DIRECTLY OBSERVED; see
coronal_mass_ejections.md §32). These measurements validate
magnetic extrapolations and reveal the coronal field's large-
scale structure.

**Magnetic field extrapolation:** Since direct measurements are
limited, the coronal field is routinely inferred by extrapolating
photospheric magnetograms. Potential-field source-surface (PFSS)
models assume a current-free corona out to a spherical source
surface (~2.5 R_sun) where field lines open — simple but ignores
currents. Nonlinear force-free field (NLFFF) extrapolations
incorporate coronal currents and better represent active-region
structure, but are sensitive to boundary conditions and noise
(MULTI-OBSERVATION SUPPORTED; STRONGLY SUPPORTED INCOMPLETE for
the accuracy of either method in dynamic regions).

**Faraday rotation:** Radio observations of polarized sources
(pulsars, spacecraft beacons) passing through the corona measure
the line-of-sight magnetic field via Faraday rotation — used for
coronal magnetic field diagnostics at large heights (OBSERVATIONALLY
INFERRED; MULTI-OBSERVATION SUPPORTED for streamers and CMEs).

## 30. Coronal waves and seismology

The corona supports a rich spectrum of MHD waves that serve as
diagnostic probes and potential heating agents.

**Kink modes:** Transverse oscillations of coronal loops, first
observed by TRACE in 1999 (Aschwanden et al.), with periods of
2–10 minutes and decay times of a few periods. They are used for
coronal seismology — inferring magnetic field strength from the
oscillation period via B ≈ (2L/P)√(4πρ) for a standing kink mode
(THEORETICALLY DERIVED; MULTI-OBSERVATION SUPPORTED).

**Slow magnetoacoustic waves:** Propagating intensity disturbances
in loops and plumes with periods of 10–30 minutes, interpreted as
slow-mode waves guided by magnetic field lines. They are visible
in EUV intensity and Doppler shift and are used to measure coronal
temperature and density (MULTI-OBSERVATION SUPPORTED; DIRECTLY
OBSERVED).

**Alfvén waves:** Transverse waves that do not compress the plasma,
difficult to observe directly but inferred from non-thermal line
widths and from their signatures in the solar wind. Solar Orbiter
and Parker Solar Probe have measured Alfvénic fluctuations in the
inner heliosphere, confirming that Alfvén waves carry significant
energy flux outward (MULTI-OBSERVATION SUPPORTED; DIRECTLY OBSERVED
in the solar wind; STRONGLY SUPPORTED INCOMPLETE for their coronal
role).

**EIT waves / EUV waves:** Large-scale propagating disturbances
observed by SOHO/EIT and SDO/AIA, initially interpreted as fast
magnetoacoustic waves but now understood as a combination of a
fast-mode wave and a slower "pseudo-wave" from CME expansion and
field-line stretching (CONTESTED; MULTI-OBSERVATION SUPPORTED for
the dual nature).

## 31. Open problems in coronal physics

1. **The coronal heating problem remains unsolved.** No single
   mechanism accounts for the observed heating across all coronal
   structures; the relative contributions of waves, reconnection,
   and turbulence are not yet quantified (CONTESTED; UNKNOWN for
   the definitive answer).
2. **Coronal magnetic field strength and topology** are poorly
   constrained in most of the corona; NLFFF extrapolations are
   sensitive to boundary conditions and do not capture dynamic
   processes (STRONGLY SUPPORTED INCOMPLETE).
3. **The origin of the fast solar wind** — whether it is heated by
   Alfvén waves, reconnection, or a combination — is not fully
   understood, though Parker Solar Probe has provided new in-situ
   constraints (STRONGLY SUPPORTED INCOMPLETE; see solar_wind.md).
4. **Coronal element abundance anomalies:** The First Ionization
   Potential (FIP) effect — the enhancement of low-FIP elements in
   the corona relative to the photosphere — is observed but not
   fully explained; proposed mechanisms include ponderomotive
   forces in Alfvén waves and reconnection-driven fractionation
   (MULTI-OBSERVATION SUPPORTED; CONTESTED for the mechanism).
5. **Coronal seismology's accuracy** depends on the validity of
   the thin-tube approximation and the assumption of uniform
   plasma properties; real loops are multi-thermal and
   multi-stranded, complicating inversions (STRONGLY SUPPORTED
   INCOMPLETE).

## 32. Missions and instruments for coronal science

- **SOHO/LASCO:** White-light coronagraphs (C2, C3) for CME
  observation and coronal structure (DIRECTLY OBSERVED).
- **SOHO/EIT and SDO/AIA:** EUV imaging of coronal structures,
  waves, and heating signatures (DIRECTLY OBSERVED).
- **Hinode/XRT and EIS:** Soft X-ray imaging and EUV spectroscopy
  for hot coronal plasma and composition (DIRECTLY OBSERVED).
- **STEREO/SECCHI:** Stereoscopic EUV and white-light imaging from
  two vantage points (DIRECTLY OBSERVED).
- **Solar Orbiter/METIS, EUI, SPICE, PHI:** Off-ecliptic EUV and
  white-light imaging, spectroscopy, and photospheric magnetometry
  for coronal context (DIRECTLY OBSERVED; launched 2020).
- **Parker Solar Probe/WISPR, FIELDS, SWEAP:** White-light imaging,
  magnetic field, and plasma measurements from ~10 R_sun to
  perihelion ~8.5 R_sun (directly sampling the corona and inner
  heliosphere; DIRECTLY OBSERVED; launched 2018).
- **PROBA-2/SWAP:** EUV coronagraphy for coronal structure
  (DIRECTLY OBSERVED).
- **MLSO/CoMP:** Coronal magnetometry via Fe XIII 10747 Å
  polarimetry (DIRECTLY OBSERVED).
- **DKIST:** Cryo-NIRSP and VTF for coronal magnetic field and
  wave diagnostics in the near-IR (PRELIMINARY; first light 2022).
- **MUSE (Multi-slit Solar Explorer):** Proposed mission for high-
  resolution EUV spectroscopy of the corona (PRELIMINARY).
- **Solar-C (EUVST):** JAXA-led mission for high-resolution EUV
  spectroscopy of the chromosphere and corona (PRELIMINARY;
  launch planned mid-2020s).
## 24. Bibliography

### Books
- Stix, M., *The Sun: An Introduction* (Springer, 2nd ed. 2002).
- Priest, E., *Solar Magnetohydrodynamics* (Dordrecht, 1982).
- Aschwanden, M., *Physics of the Solar Corona* (Springer, 2004).
- Cranmer, S. R., & van Ballegooijen, A. A., *The Sun's Corona and
  Solar Wind* (Annual Review, 2010).
- Fox, N. J., et al., *Parker Solar Probe Mission* (Springer, 2020).

### Review articles
- Peter, H., "The solar corona," A&ARv 28, 4 (2020).
- Cranmer, S. R., "Coronal heating by MHD waves," Living Rev. Sol.
  Phys. 6, 3 (2009).
- Cranmer, S. R., & van Ballegooijen, A. A., "Alfvén wave heating of
  the solar corona," ApJ 594, L53 (2003).
- Withbroe, G. L., "The temperature structure, mass, and energy flow
  in the corona and inner wind," ApJ 225, 641 (1978).
- Antiochos, S. K., "The magnetic topology of the solar corona,"
  ApJ 536, 494 (2000).
- Vourlidas, A., et al., "The fast and furious nature of coronal mass
  ejections," ApJ 622, 1216 (2005).

### Original papers
- Edlén, B., "The dark lines in the spectrum of the solar corona,"
  Z. Astrophys. 22, 30 (1943).
- Biermann, L., "Kometenschweife und magnetische Felder im Weltraum,"
  Z. Astrophys. 25, 161 (1947).
- Parker, E. N., "The solar wind," ApJ 128, 664 (1958).
- Parker, E. N., "Nanoflares and the solar X-ray corona," ApJ 330,
  474 (1988).
- Cranmer, S. R., van Ballegooijen, A. A., & Edgar, R. J., "Self-
  consistent coronal heating and solar wind acceleration," ApJS 156,
  265 (2005).
- McIntosh, S. W., et al., "The heating of the solar corona," Nature
  475, 477 (2011).
- Bale, S. D., et al., "Highly structured slow solar wind emerging
  from an equatorial coronal hole," Nature 576, 237 (2019).
- Kasper, J. C., et al., "Alfvénic velocity spikes and rotational
  flows in the near-Sun solar wind," Nature 576, 228 (2019).

### Mission documents / data releases
- SDO/AIA, HMI data via JSOC.
- SOHO data archive.
- Hinode data via JAXA/NAOJ.
- Parker Solar Probe data via NASA/SSC.
- Solar Orbiter data via ESA/NASA.
- STEREO data archive.

### Web resources
- Living Reviews in Solar Physics; NASA Heliophysics Science
  Division; ESA Solar Orbiter pages.

## 24. Glossary

- **Corona**: outer atmosphere; T ~ 1–3 MK; optically thin.
- **Coronal heating problem**: why corona is hotter than photosphere.
- **Coronal hole**: dark EUV region; open field; fast solar wind.
- **Streamer**: helmet-shaped coronal structure; slow solar wind.
- **Magnetic loop**: closed field line; plasma confined.
- **Nanoflare**: small impulsive heating event.
- **Alfvén wave**: transverse MHD wave; heating candidate.
- **Switchback**: magnetic field reversal in solar wind.
- **Sub-Alfvénic**: solar wind speed < Alfvén speed; near Sun.
- **Emission measure**: EM = ∫n_e² ds; optically thin diagnostic.
- **Plasma beta**: ratio of gas to magnetic pressure; β ≪ 1 in corona.

## 25. Equation and symbol index

- dp/dr = −ρg − ∇(B²/8π) − (B·∇)B/4π — MHD hydrostatic equilibrium
- I_λ = (1/4π)∫G_λ(T)n_en_H ds — optically thin emission
- F_c = −κ₀T^{5/2}dT/ds — Spitzer conduction
- F_A = (1/2)ρv_Aδv² — Alfvén wave flux
- (u − c_s²/u)du/dr = 2c_s²/r − GM/r² — Parker wind equation
- Q_rad = n_en_HΛ(T) — radiative losses

Symbols: p (pressure), ρ (density), g (gravity), B (magnetic field),
T (temperature), n_e (electron density), Λ(T) (radiative loss
function), κ₀ (conduction coefficient), v_A (Alfvén speed),
c_s (sound speed), u (solar wind speed), G (gravitational constant),
M_⊙ (solar mass).

## 26. Suggested further study

- Stix (2002) for general solar physics.
- Priest (1982) for MHD.
- Aschwanden (2004) for coronal physics.
- Cranmer (2009) for coronal heating review.
- Fox et al. (2020) for Parker Solar Probe mission.

