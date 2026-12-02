---
domain_id: AA-09-130
title: Solar Atmosphere
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: solar-physics-agent
keywords: [solar atmosphere, photosphere, chromosphere, corona, transition region, radiative transfer, solar spectrum]
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/09_SOLAR_PHYSICS/solar_atmosphere.md
document_type: document
last_reviewed: 2026-11-24
---

# Solar Atmosphere

## Abstract

The solar atmosphere is the thin, stratified layer above the convective
envelope where the Sun's energy escapes to space and where its magnetic
field shapes virtually all observed phenomena. It comprises the
photosphere (~500 km thick, T ≈ 5800 K), the chromosphere (~2000 km,
T rising to ~10⁴–10⁵ K), the transition region (~100 km, T jumps to
~10⁶ K), and the corona (extending to several solar radii, T ≈ 1–3×10⁶ K).
The atmosphere is in stark non-thermal equilibrium: the temperature
increases outward despite decreasing density — the "coronal heating
problem" — because magnetic energy dissipation, not the interior flux,
heats the upper layers. This treatise covers the atmospheric structure,
its physical principles (hydrostatic equilibrium, radiative transfer,
non-local thermodynamic equilibrium), its classification, and its role as
the interface between solar interior physics and heliophysics.

## 1. Definition and scope

This domain covers the solar atmosphere as a whole: photosphere,
chromosphere, transition region, and corona, including their thermal
structure, energy balance, radiative transfer, magnetic field
configuration, and observational diagnostics. Individual layers receive
dedicated treatises in this department (`photosphere.md`,
`chromosphere.md`, `solar_corona.md`); this treatise provides the
unified framework.

## 2. Historical origins

- **Kirchhoff & Fraunhofer (1859–1864)**: absorption-line spectra
  established that the Sun's surface is cooler than its interior.
- **Limb darkening observations**: Janssen (1868) and others showed the
  Sun's edge is darker — evidence for a temperature gradient in the
  atmosphere.
- **Eddington (1926)**: radiative equilibrium theory; recognized the
  atmosphere as a boundary layer where radiation escapes.
- **Edlén (1943)**: spectroscopic evidence for a hot corona (T ~ 10⁶ K)
  during eclipses — the "coronal heating problem" was born.
- **Schwarzschild (1906)**: first atmospheric models; recognized
  non-gray opacity effects.
- **Unno & others (1950s–60s)**: polarized radiative transfer theory;
  foundation of spectropolarimetry.
- **Space missions (1960s–present)**: rockets, Skylab, SOHO, Hinode, SDO,
  Solar Orbiter — transformed atmospheric physics from eclipse
  spectroscopy to continuous multi-wavelength imaging and magnetic
  field mapping.

## 3. Development of understanding

The atmospheric picture evolved from eclipse spectroscopy (corona seen
only during totality) to space-based continuous observation. Key
milestones: identification of the chromosphere as a thin layer with
emission lines; discovery of the transition region via UV spectroscopy
(skylab, OSO); recognition that the corona is magnetically structured
(streamers, holes, active regions); and the modern view that magnetic
reconnection, wave heating, and nanoflare heating maintain the corona
at ~10⁶ K against rapid radiative and conductive losses.

## 4. Fundamental physical principles

1. **Hydrostatic equilibrium** (approximately, in the lower atmosphere):
   dp/dr = −ρg − (1/4π)(∇×B)×B ... actually with magnetic forces:
   dp/dr = −ρg − d(B²/8π)/dr − (B·∇)B/4π (in cgs) or the SI equivalent.
   In the low atmosphere β = p_gas/p_mag can be < 1 (magnetic pressure
   dominates).
2. **Radiative transfer.** Specific intensity I_ν obeys:
   dI_ν/ds = −κ_ν ρ I_ν + j_ν
   where κ_ν is absorption coefficient, j_ν emission coefficient.
   The source function S_ν = j_ν/κ_ν; in LTE, S_ν = B_ν(T).
3. **Non-LTE effects.** In the chromosphere and corona, densities are
   low and collisional rates insufficient to maintain LTE; the source
   function and level populations must be solved statistically.
4. **Energy balance.** The corona loses energy by radiation (optically
   thin emission lines) and thermal conduction to the transition region;
   it must be continuously heated by magnetic processes.
5. **Magnetic field dominance.** In the corona, plasma β ≪ 1; the
   magnetic field dictates the structure (loops, streamers, holes).

## 5. Mathematical foundations

### 5.1 Hydrostatic equilibrium with magnetic field

$$\frac{dp}{dr} = -\rho g - \frac{d}{dr}\left(\frac{B^2}{8\pi}\right) - \frac{1}{4\pi}(\mathbf{B}\cdot\nabla)\mathbf{B}\cdot\hat{r}$$

(in cgs-Gaussian units; in SI replace 8π and 4π appropriately).

For a vertical magnetic field B, the magnetic pressure gradient adds to
the effective gravity; magnetic tension adds curvature forces.

### 5.2 Radiative transfer equation

$$\frac{dI_\nu}{ds} = -\kappa_\nu \rho I_\nu + j_\nu = -\kappa_\nu\rho(I_\nu - S_\nu)$$

Solution along a ray:
$$I_\nu(\tau_\nu) = \int_0^{\tau_\nu} S_\nu(\tau') e^{-(\tau_\nu-\tau')} d\tau'$$

where τ_ν = ∫κ_νρ ds is the optical depth.

### 5.3 Emission measure

For optically thin plasma, the line intensity is:
$$I_\lambda = \frac{1}{4\pi}\int G_\lambda(T) n_e n_H ds$$
where G_λ(T) is the contribution function and EM = ∫n_e² ds is the
emission measure.

### 5.4 Thermal conduction

In the corona, heat conducts along magnetic field lines:
$$F_c = -\kappa_0 T^{5/2} \frac{dT}{ds},\quad \kappa_0 \approx 10^{-6}\ \mathrm{W\ m^{-1} K^{-7/2}}$$
(Spitzer conductivity). The T^{5/2} dependence makes conduction
extremely efficient at coronal temperatures.

Worked example — conduction time across a coronal loop of length
L = 10⁹ m, T = 10⁶ K: κ ≈ 10⁻⁶ × (10⁶)^{2.5} = 10⁻⁶ × 10¹⁵ = 10⁹
W m⁻¹ K⁻¹. If ΔT/L ~ 10⁶/10⁹ = 10⁻³ K m⁻¹, F_c ~ 10⁶ W m⁻² —
enormous, showing conduction rapidly redistributes heat along loops.

### 5.5 Energy balance in the corona

$$\nabla\cdot\mathbf{F}_{\rm cond} + n_e n_H \Lambda(T) = H$$

where Λ(T) is the radiative loss function (~10⁻³⁶–10⁻³⁵ W m³ at
coronal temperatures) and H is the heating rate per unit volume
(W m⁻³). The corona requires H ~ 10⁻³–10⁻² W m⁻² (integrated heating
flux) to balance losses.

## 6. Physical mechanisms

### 6.1 Photosphere (r ≈ R⊙, thickness ~500 km)

- T ≈ 5800 K, ρ ≈ 10⁻⁴ kg m⁻³ (photosphere base) to ~10⁻⁷ at top.
- τ_Rosseland ≈ 1 defines the "surface."
- Energy escapes as ~blackbody radiation modified by absorption lines.
- Convection cells (granulation) visible at surface.
- Magnetic field emerges here; sunspots are cool (T ~ 4000 K) magnetic
  concentrations.

### 6.2 Chromosphere (thickness ~2000 km)

- T rises from ~4000 K (minimum, ~500 km above photosphere) to ~10⁴–
  10⁵ K at top.
- Optically thin in continuum but thick in strong lines (Hα, Ca II H&K).
- Dominated by magnetic fields; spicules (jets ~500–10,000 km tall)
  penetrate into corona.
- Heating mechanism not fully understood; wave dissipation and
  reconnection candidates.

### 6.3 Transition region (~100 km thick)

- T jumps from ~10⁵ K to ~10⁶ K over ~100 km — extremely steep.
- Dominated by UV emission lines (e.g., He II 304 Å, O V, etc.).
- Pressure approximately constant across (hydrostatic); density drops
  by factor ~100.
- Key diagnostic of coronal heating and mass flux.

### 6.4 Corona (extends to ~several R⊙)

- T ≈ 1–3×10⁶ K (quiet Sun ~1 MK, active regions ~2–3 MK).
- Optically thin; emits EUV and X-rays.
- Structured by magnetic field: closed loops (active regions, streamers)
  vs. open field lines (coronal holes → solar wind).
- Heating mechanisms: magnetic reconnection, Alfvén wave dissipation,
  nanoflares, MHD turbulence — all candidates; the problem is unsolved.

## 7. Classification systems

- By height/temperature: photosphere, chromosphere, transition region,
  corona.
- By optical depth: photosphere (τ ~ 1), chromosphere (τ < 1 in
  continuum, τ > 1 in lines), corona (τ ≪ 1).
- By magnetic topology: quiet Sun, active regions, coronal holes,
  streamers.
- By energy transport: radiative (photosphere), wave/conduction
  (chromosphere), magnetic heating (corona).

## 8. Observational evidence

- **Photospheric spectrum**: thousands of absorption lines; T_eff ≈
  5778 K. DIRECTLY OBSERVED.
- **Limb darkening**: temperature gradient in photosphere. DIRECTLY
  OBSERVED.
- **Chromospheric lines**: Hα, Ca II H&K emission; spicules imaged.
  DIRECTLY OBSERVED.
- **UV/EUV spectroscopy**: transition region and corona diagnostics
  (SOHO/SUMER, CDS; Hinode/EIS; SDO/AIA). DIRECTLY OBSERVED.
- **Coronal images**: white-light eclipse observations, EUV imaging
  (SDO/AIA 171, 193, 211 Å channels), X-ray (Hinode/XRT, RHESSI,
  NuSTAR). DIRECTLY OBSERVED.
- **Magnetic field maps**: magnetograms (SOHO/MDI, SDO/HMI) show
  photospheric field; coronal field extrapolated. DIRECTLY OBSERVED
  (photosphere) / OBSERVATIONALLY INFERRED (corona).

## 9. Experimental methods

- **Spectroscopy**: absorption (photosphere) and emission (chromosphere,
  corona) line diagnostics.
- **Imaging**: multi-wavelength EUV, X-ray, white-light coronagraphy.
- **Polarimetry**: Zeeman and Hanle effects for magnetic field
  measurement.
- **Eclipse observations**: historical and ongoing (e.g., 2017 total
  eclipse observed by many instruments).
- **In-situ measurements**: Parker Solar Probe and Solar Orbiter sample
  the corona/solar wind directly.

## 10. Instrumentation and measurement

- **SDO/AIA**: 10 EUV/UV channels, 12 s cadence, full-disk imaging.
- **SDO/HMI**: photospheric Doppler and magnetic field.
- **SOHO**: EIT, SUMER, CDS, LASCO coronagraph, MDI.
- **Hinode**: SOT (photosphere), EIS (EUV spectroscopy), XRT (X-ray).
- **IRIS**: UV slit-jaw imaging and spectroscopy of chromosphere/transition
  region.
- **Parker Solar Probe**: in-situ plasma, fields, energetic particles;
  closest approach ~9.86 R⊙.
- **Solar Orbiter**: remote sensing + in-situ; high-latitude orbits.
- **Ground-based**: DST, SST, GREGOR, DKIST (4-m solar telescope).

## 11. Theoretical models

- **1D atmospheric models**: VAL (Vernazza–Avrett–Loeser) C, VAL-F
  models; Fontenla et al. models; non-LTE radiative transfer codes
  (MULTI, RH).
- **3D MHD simulations**: Bifrost, MURaM, CO5BOLD — model the
  chromosphere and corona self-consistently.
- **Coronal heating models**: nanoflare heating (Parker), Alfvén wave
  heating (van Ballegooijen, Cranmer), magnetic reconnection models.
- **Solar wind models**: Parker wind, magnetohydrodynamic wind models.

## 12. Important discoveries

- **The hot corona**: Edlén's 1943 eclipse spectroscopy showed T ~
  10⁶ K — the "coronal heating problem."
- **Coronal holes**: identified as sources of fast solar wind (Ulysses,
  Skylab).
- **Spicules**: chromospheric jets discovered spectroscopically (Secchi
  1877); imaged in detail by space missions.
- **Transition region**: discovered via UV spectroscopy (OSO, Skylab).
- **Coronal heating evidence**: nanoflare heating inferred from EUV
  brightenings; Alfvén waves detected by Hinode and Solar Orbiter.
- **Solar wind acceleration**: Parker Solar Probe measured the solar
  wind acceleration region directly.

## 13. Major scientific contributors

Edlén (corona temperature), Schwarzschild (atmospheric models),
Vernazza, Avrett & Loeser (VAL models), Unno (polarized transfer),
Cranmer (coronal heating models), De Pontieu (IRIS science), Peter
(coronal heating), Cranmer & van Ballegooijen (wave heating),
Parker (solar wind, coronal heating), Antiochos (coronal structure),
Gibson (coronal streamers), Withbroe (transition region).

## 14. Important objects and systems

- The Sun's atmosphere: unique accessible stellar atmosphere.
- Solar active regions: concentrated magnetic flux, bright EUV/X-ray
  emission.
- Coronal holes: dark in EUV, sources of fast solar wind.
- Coronal streamers: helmet streamers at equatorial latitudes.
- Filaments/prominences: cool dense plasma suspended in corona.

## 15. Representative case studies

- **The coronal heating problem**: corona at ~1–3 MK requires heating
  ~10⁵ W m⁻² (integrated); candidate mechanisms all face challenges.
- **Spicules and mass flux**: spicules may carry significant mass to
  the corona; their role in coronal heating debated.
- **Coronal hole solar wind**: fast wind (~800 km s⁻¹) from polar
  coronal holes; slow wind (~400 km s⁻¹) from streamer boundaries.
- **The 2017 total eclipse**: unprecedented ground-based + space
  observations of the corona; DKIST first light science.
- **Parker Solar Probe encounters**: direct measurements of the corona
  within ~10 R⊙, revealing Alfvénic fluctuations and the sub-Alfvénic
  solar wind region.

## 16. Current research

- Coronal heating: which mechanism dominates? Nanoflares, Alfvén waves,
  reconnection — likely a combination.
- Solar wind acceleration: how does the corona accelerate the wind to
  supersonic speeds?
- Spicule formation and role in mass/energy transport.
- Magnetic field topology of the corona and its connection to the
  heliosphere.
- Space weather origins: active region evolution, flare/CME
  productivity.

## 17. Competing theories / unresolved tensions

- **Coronal heating mechanism**: wave heating vs. nanoflare heating vs.
  reconnection — no consensus; likely multiple mechanisms.
- **Solar wind acceleration**: thermal pressure vs. Alfvén wave
  pressure vs. reconnection — which dominates in fast vs. slow wind.
- **Chromospheric heating**: acoustic waves vs. magnetic waves vs.
  reconnection.
- **Transition region structure**: is it a thin layer or a fuzzy
  boundary?

## 18. Uncertainties and observational limitations

- The corona is optically thin; line-of-sight integration complicates
  3D structure reconstruction.
- Magnetic field in the corona is not directly measured (only
  extrapolated from photospheric magnetograms).
- The coronal heating mechanism is inferred, not directly observed.
- Small-scale structure (nanoflares, current sheets) below resolution
  limits.
- The transition region is thin and requires high-resolution UV
  spectroscopy.

## 19. Unsolved problems

1. What heats the corona to ~1–3 MK and maintains it against losses?
2. How is the solar wind accelerated to supersonic speeds?
3. What is the role of spicules and other jets in mass/energy transport?
4. How does the magnetic field connect the interior dynamo to the
   heliosphere?
5. What determines the slow vs. fast solar wind composition and speed?

## 20. Interdisciplinary relationships

- Stellar astrophysics: atmospheres of all stars.
- Plasma physics: MHD, reconnection, wave-particle interactions.
- Fluid dynamics: convection, turbulence.
- Atomic physics: line formation, ionization balance.
- Heliophysics: solar-terrestrial connections.
- Space weather: atmospheric phenomena drive space weather.

## 21. Future research directions

- Solar Orbiter high-latitude observations of the corona.
- Parker Solar Probe continued encounters (down to ~9.86 R⊙).
- DKIST high-resolution photospheric and chromospheric observations.
- Next-generation EUV/X-ray instruments.
- 3D MHD simulations of the full atmosphere.
- Direct coronal magnetic field measurements (e.g., via infrared
  spectropolarimetry or radio).

## 22. Comprehensive synthesis

The solar atmosphere is the Sun's visible face and the site of its most
dramatic phenomena. From the photosphere's 5800 K blackbody-like
emission to the corona's million-degree magnetically structured plasma,
the atmosphere is governed by the interplay of radiation, convection,
and magnetic fields. The central unsolved problem — coronal heating —
represents one of the major open questions in astrophysics. Modern
space missions (SDO, Hinode, Solar Orbiter, Parker Solar Probe) provide
unprecedented observations, while 3D MHD simulations are beginning to
reproduce atmospheric structure self-consistently. The atmosphere is
the interface between the Sun's interior physics and its influence on
the heliosphere and Earth.

## 23. Extended physical treatment

### 23.1 Detailed atmospheric structure

The solar atmosphere is stratified by both temperature and density.
A representative model (e.g., VAL-C or Fontenla et al.) gives:

| Layer | Height range (km) | T range (K) | n_e (m⁻³) | τ_continuum |
|-------|-------------------|-------------|-----------|-------------|
| Photosphere | 0–500 | 4000–7000 | 10²¹–10²³ | ~1 |
| Temperature minimum | ~500 | ~4000 | ~10²⁰ | <1 |
| Chromosphere | 500–2500 | 4000–10⁵ | 10¹⁵–10¹⁹ | <<1 |
| Transition region | ~2500 | 10⁵–10⁶ | 10¹⁴–10¹⁶ | <<1 |
| Corona | >2500 | 10⁶–3×10⁶ | 10⁸–10¹² | <<1 |

The density drops by ~10 orders of magnitude from photosphere to
corona while temperature rises by ~factor 500. This extreme
stratification makes the atmosphere a boundary layer between the
dense interior and the vacuum of space.

### 23.2 Detailed radiative transfer in the atmosphere

In the photosphere, the continuum optical depth reaches unity
(τ_Ross ≈ 1). The emergent intensity I_ν(μ) depends on the source
function S_ν and optical depth τ_ν along the line of sight:

$$I_\nu(\mu) = \int_0^{\infty} S_\nu(\tau_\nu) e^{-\tau_\nu/\mu} \frac{d\tau_\nu}{\mu}$$

The Eddington-Barbier approximation I_ν(μ) ≈ S_ν(τ_ν = μ) explains
limb darkening: at disk center (μ = 1) we see deeper, hotter layers;
at limb (μ → 0) we see shallower, cooler layers.

In the chromosphere and corona, the plasma is optically thin in
continuum but optically thick in strong lines (Hα, Ca II H&K).
Non-LTE effects dominate: level populations are determined by
radiative transitions rather than collisions, requiring statistical
equilibrium solutions.

### 23.3 Detailed magnetic field structure

The atmospheric magnetic field is organized on multiple scales:

- **Small-scale**: flux tubes ~100–1000 km; fields ~1000–3000 G;
  concentrated in intergranular lanes.
- **Network**: chromospheric network of enhanced emission; fields
  ~10–50 G; supergranular boundaries.
- **Plage**: bright chromospheric regions over active regions;
  fields ~100–500 G.
- **Active regions**: complex magnetic field; sunspots ~3000 G;
  flares and CMEs.
- **Coronal field**: large-scale structure; closed loops (active
  regions, streamers) vs. open field (coronal holes, solar wind).

The coronal field is not directly measured; it is extrapolated from
photospheric magnetograms assuming force-free field (∇×B = αB).
Nonlinear force-free field (NLFFF) extrapolations use vector
magnetograms but have uncertainties due to boundary conditions and
the force-free assumption.

### 23.4 Detailed energy balance

The atmosphere has multiple energy sources and sinks:

**Photosphere**: receives energy from below (interior flux); radiates
it away. Net flux ~σT_eff⁴.

**Chromosphere**: receives energy from below (waves, conduction);
loses energy by radiation (strong lines) and conduction to corona.
Requires heating ~10³–10⁴ W m⁻².

**Corona**: receives energy from below (waves, reconnection,
nanoflares); loses energy by radiation (optically thin lines) and
conduction to transition region. Requires heating ~10⁵–10⁶ W m⁻²
(quiet Sun ~10⁵; active regions ~10⁶–10⁷).

The corona's energy budget is the "coronal heating problem": the
required heating exceeds the available mechanical energy flux from
below by ~factor 10–100, requiring efficient magnetic energy
dissipation.

### 23.5 Detailed wave modes

Three MHD wave modes propagate in the solar atmosphere:

- **Alfvén waves**: transverse; propagate along field lines; speed
  v_A = B/√(μ₀ρ) ~ 100–2000 km s⁻¹ in corona; may heat corona and
  accelerate solar wind.
- **Fast magnetosonic waves**: compressional; propagate in all
  directions; speed ~max(v_A, c_s); may form shocks.
- **Slow magnetosonic waves**: compressional; propagate along field
  lines; speed ~min(v_A, c_s); observed in coronal loops.

Wave excitation: turbulent convection (photosphere), magnetic
reconnection (chromosphere/corona), flare-driven shocks.
Wave dissipation: viscous damping, resistive damping, mode
conversion, shock formation.

### 23.6 Detailed reconnection physics

Magnetic reconnection occurs when oppositely directed field lines
meet in a current sheet. The Sweet-Parker model gives reconnection
rate ~v_A/√R_m; Petschek model gives faster reconnection with
slow-mode shocks. Modern models include plasmoid-mediated
reconnection: the current sheet breaks into islands that accelerate
reconnection. Reconnection releases magnetic energy, heats plasma,
and accelerates particles; drives flares and CMEs.

### 23.7 Detailed atmospheric diagnostics

Key spectral lines and their formation heights:

- **Continuum**: photosphere; τ ~ 1; T ~ 5800 K.
- **Hα** (6563 Å): chromosphere; T ~ 10⁴ K; optically thick;
  spicules, prominences.
- **Ca II H&K** (3933/3968 Å): chromosphere; T ~ 10⁴ K; bright
  network emission.
- **He I 10830 Å**: chromosphere/transition region; sensitive to
  magnetic field and coronal illumination.
- **UV lines** (e.g., C II 1335 Å, Si IV 1400 Å): transition
  region; T ~ 10⁵ K.
- **EUV lines** (e.g., Fe IX–Fe XV): corona; T ~ 10⁶ K.
- **X-rays**: corona/flares; T ~ 10⁶–10⁷ K.

### 23.8 Detailed mission contributions

- **SOHO** (1995–present): EIT, SUMER, CDS, LASCO, MDI — continuous
  coronal and chromospheric monitoring.
- **Hinode** (2006–present): SOT (photosphere/chromosphere), EIS
  (EUV spectroscopy), XRT (X-ray) — high-resolution observations.
- **SDO** (2010–present): AIA (10 EUV channels), HMI (magnetic
  field) — full-disk imaging every 12 s.
- **IRIS** (2013–present): UV slit-jaw imaging and spectroscopy —
  chromosphere/transition region dynamics.
- **Parker Solar Probe** (2018–present): in-situ measurements
  within ~10 R⊙; WISPR remote sensing.
- **Solar Orbiter** (2020–present): EUI, PHI, SPICE, METIS —
  remote sensing + in-situ at high latitudes.
- **DKIST** (2020–present): 4-m solar telescope; high-resolution
  photospheric and chromospheric observations.

### 23.9 Detailed unsolved problems

1. What heats the corona to ~1–3 MK?
2. How is the solar wind accelerated?
3. What is the role of spicules in mass/energy transport?
4. How does the magnetic field connect the interior dynamo to
   the heliosphere?
5. What determines the slow vs. fast solar wind?
6. How do small-scale reconnection events contribute to heating?
7. What is the origin of switchbacks in the solar wind?

### 23.10 Detailed atmospheric models

Semi-empirical models fit observed spectra:

- **VAL models** (Vernazza, Avrett & Loeser 1981): VAL-C (quiet
  Sun), VAL-F (active region); fit Hα, Ca II, UV lines.
- **Fontenla models**: Fontenla et al. 1993, 2009, 2015; improve
  on VAL with better transition region.
- **3D simulations**: Bifrost, MURaM, CO5BOLD; model atmosphere
  self-consistently with convection and magnetism.

Models provide T(z), n_e(z), velocity field; used for spectral
synthesis and space weather modeling.

### 23.11 Detailed atmospheric dynamics

The atmosphere is highly dynamic:

- **Granulation**: photospheric convection; ~10 min lifetime.
- **Spicules**: chromospheric jets; ~5–15 min lifetime.
- **Fibrils**: chromospheric structures; wave oscillations.
- **Prominences**: cool plasma; erupt to CMEs.
- **Flares**: impulsive energy release.
- **CMEs**: massive eruptions.
- **Solar wind**: continuous outflow.
- **Coronal loops**: oscillations, heating, cooling.

Dynamics driven by convection (below), waves (throughout),
reconnection (above), and magnetic forces (everywhere).

### 23.12 Detailed atmospheric composition

The atmosphere has different composition than interior:

- **Photosphere**: H, He, metals; partially ionized.
- **Chromosphere**: partially ionized; H mostly neutral below
  ~10⁴ K.
- **Corona**: fully ionized; high charge states; FIP fractionation
  (low-FIP elements enhanced).
- **Solar wind**: coronal composition; FIP fractionation patterns.

Composition diagnostics: EUV line ratios, solar wind charge
states, spectroscopic abundances.

### 23.13 Detailed atmospheric boundary conditions

The atmosphere connects to:

- **Below**: convective envelope; provides energy and magnetic flux.
- **Above**: heliosphere; solar wind escapes.
- **Sideways**: neighboring active regions; magnetic connectivity.

Boundary conditions: photospheric magnetograms (below), solar wind
measurements (above), MHD simulations (everywhere).

### 23.14 Detailed atmospheric timescales

- **Granulation**: ~10 min.
- **Spicules**: ~5–15 min.
- **Flares**: minutes to hours.
- **CMEs**: hours to days.
- **Coronal loops**: cooling times ~hours to days.
- **Solar cycle**: ~11 years.
- **Grand minima**: decades to centuries.

### 23.15 Detailed atmospheric energy transport summary

Energy flows:

1. Core: nuclear fusion → thermal energy.
2. Radiative zone: photon diffusion → outward.
3. Convection zone: bulk motion → outward.
4. Photosphere: radiation → space.
5. Chromosphere: waves, conduction, radiation → upward.
6. Corona: magnetic heating → radiation, conduction, solar wind.
7. Heliosphere: solar wind → interplanetary space.

Each layer has characteristic timescales and transport mechanisms.

## 27. Atmospheric structure: temperature, density, and pressure profiles

The solar atmosphere spans an enormous range of temperatures and
densities, from the photosphere (~6,000 K, ρ ~ 10⁻⁷ g cm⁻³) to the
outer corona (>1 MK, ρ ~ 10⁻¹⁵ g cm⁻³). The temperature profile is
non-monotonic: it decreases from the photosphere to a minimum at
~500 km altitude (~4,200 K), then rises steeply through the
chromosphere and transition region to coronal temperatures.

**Temperature minimum region (TMR):** The layer at ~400–600 km
altitude where the temperature reaches its minimum is a critical
transition zone. It marks the boundary between the photosphere's
radiative equilibrium and the chromosphere's wave-heated regime.
The TMR's exact height and temperature are determined by the balance
of radiative cooling, mechanical heating, and the onset of
chromospheric dynamics — a key diagnostic of atmospheric heating
models (MULTI-OBSERVATION SUPPORTED; DIRECTLY OBSERVED via
spectral line formation heights and eclipse observations).

**Chromosphere:** Extending from ~500 km to ~2,000–2,500 km, the
chromosphere is the coolest layer above the photosphere but is
highly dynamic. Its temperature rises from ~4,200 K at the minimum
to ~10⁴–10⁵ K at the top, with the gradient determined by the
balance of wave heating and radiative cooling. The chromosphere is
partially ionized (ionization fraction ~10⁻⁴ to ~10⁻¹), which
fundamentally alters its MHD behavior — enabling ambipolar
diffusion, changing wave propagation, and making it the site of
unique plasma phenomena (see chromosphere.md for the detailed
treatment).

**Transition region:** A thin layer (~100–200 km thick) where the
temperature rises from ~10⁵ K to ~10⁶ K. Despite its thinness, it
contains a significant fraction of the Sun's mass and is the site
of intense heating and dynamics — explosive events, blinkers,
and the bulk of EUV emission (MULTI-OBSERVATION SUPPORTED;
DIRECTLY OBSERVED by SOHO/SUMER, SDO/AIA, and IRIS).

**Corona:** Extending from ~2,500 km to several solar radii, the
corona is the hottest layer (1–3 MK in quiet regions, up to
10–20 MK in active regions) and the source of the solar wind.
Its density is extremely low (ρ ~ 10⁻¹⁵ g cm⁻³), making it
collisionless and magnetically dominated — the plasma β ≪ 1
throughout most of the corona (DIRECTLY OBSERVED;
MULTI-OBSERVATION SUPPORTED; see solar_corona.md).

## 28. Atmospheric dynamics and mass exchange

The solar atmosphere is not in static equilibrium; it is a dynamic
interface where mass, energy, and momentum are continuously
exchanged between layers.

**Spicules and jets:** The chromosphere launches spicules —
jet-like structures that transport mass and energy from the
chromosphere to the transition region and corona. Type I spicules
(parabolic, 3–10 min lifetime) and Type II spicules (rapid,
30–150 s lifetime) represent different physical mechanisms —
magnetoacoustic shocks vs. rapid heating — and may supply a
significant fraction of the coronal mass (MULTI-OBSERVATION
SUPPORTED; see chromosphere.md §28).

**Coronal rain:** Cool, dense plasma condensations that form in
coronal loops and fall back to the chromosphere along magnetic
field lines. They are observed as dark, elongated features in
EUV and H-alpha, with velocities of ~100 km s⁻¹. Coronal rain
represents a mass cycle — chromosphere → corona → chromosphere —
that may be driven by thermal instability in cooling loops
(MULTI-OBSERVATION SUPPORTED; DIRECTLY OBSERVED by SDO/AIA,
Hinode, and IRIS).

**Solar wind outflow:** The corona loses mass through the solar
wind — a continuous outflow of plasma that carries away
~10⁻¹⁴ M_sun yr⁻¹. The wind is accelerated by thermal pressure,
Alfvén wave pressure, and magnetic forces; its properties vary
with coronal structure (fast wind from coronal holes, slow wind
from streamers) (MULTI-OBSERVATION SUPPORTED; see solar_wind.md).

**Flares and CMEs:** Explosive energy release in the corona
(flares) and large-scale eruptions (CMEs) dramatically perturb
the atmosphere, heating plasma to tens of MK, accelerating
particles to relativistic energies, and driving shock waves
through the corona and heliosphere (see solar_flares.md and
coronal_mass_ejections.md).

## 29. Atmospheric heating: the energy budget

The solar atmosphere requires sustained energy input to maintain
its temperature structure against radiative and conductive losses.
The heating requirements increase with height:

| Layer | Height | Required flux (erg cm⁻² s⁻¹) | Dominant mechanism (candidate) |
|-------|--------|------------------------------|--------------------------------|
| Chromosphere | ~500–2,500 km | ~10⁷ | Acoustic/MHD waves, reconnection |
| Transition region | ~2,500 km | ~10⁵–10⁶ | MHD waves, reconnection |
| Corona (quiet) | >2,500 km | ~10⁵ | Alfvén waves, nanoflares |
| Corona (active) | >2,500 km | ~10⁶–10⁷ | Reconnection, waves |

These requirements are order-of-magnitude estimates; the exact
values depend on the atmospheric model and the assumed filling
factor (MULTI-OBSERVATION SUPPORTED; STRONGLY SUPPORTED INCOMPLETE
for the precise partitioning).

**Wave heating:** Photospheric convection generates acoustic and
MHD waves that propagate upward, steepening into shocks (acoustic)
or dissipating via phase mixing and turbulent cascade (MHD). The
observed non-thermal line widths in chromospheric and coronal
lines are consistent with unresolved wave motions (MULTI-
OBSERVATION SUPPORTED; STRONGLY SUPPORTED INCOMPLETE for the
dissipation mechanism).

**Magnetic reconnection:** Small-scale reconnection in the
chromosphere and corona releases magnetic energy as heat and
particle acceleration. Nanoflares — unresolved small-scale
reconnection events — may supply the bulk of coronal heating
(Parker 1988; STRONGLY SUPPORTED INCOMPLETE; CONTESTED for
whether they alone suffice).

**Thermal conduction:** In the corona, thermal conduction along
magnetic field lines transports heat from hot loops to the
transition region and chromosphere, where it is radiated away.
This "enthalpy flux" or "heat conduction" mechanism couples the
coronal heating to the lower atmosphere's radiative losses
(THEORETICALLY DERIVED; MULTI-OBSERVATION SUPPORTED).

## 30. Atmospheric observations: eclipse, space, and ground

**Eclipse observations:** Total solar eclipses provide the highest
contrast for observing the corona's fine structure — streamers,
plumes, and helmet streamers are visible out to several solar
radii. Modern eclipse expeditions use coronagraphs, spectrographs,
and polarimeters to measure coronal temperature, density, and
magnetic field (DIRECTLY OBSERVED; MULTI-OBSERVATION SUPPORTED).
The 2017 and 2024 North American eclipses provided extensive
ground-based datasets (DIRECTLY OBSERVED).

**Space-based EUV and X-ray:** SOHO/EIT and SDO/AIA provide
continuous full-disk EUV imaging at multiple temperatures,
revealing the corona's dynamic structure — loops, waves, flares,
and CMEs. Hinode/XRT and EIS add soft X-ray imaging and EUV
spectroscopy (DIRECTLY OBSERVED; MULTI-OBSERVATION SUPPORTED).

**Space-based white light:** SOHO/LASCO, STEREO/SECCHI, and
Solar Orbiter/METIS image the corona in white light (Thomson
scattered photospheric light), revealing CMEs and the large-scale
coronal structure (DIRECTLY OBSERVED).

**Ground-based:** MLSO/CoMP provides coronal magnetometry;
DKIST's Cryo-NIRSP and VTF extend coronal diagnostics to the
near-IR; and the new Daniel K. Inouye Solar Telescope's
Diffraction-Limited Near-Infrared Spectropolarimeter (DL-NIRSP)
will provide unprecedented coronal magnetic field measurements
(PRELIMINARY; DIRECTLY OBSERVED for CoMP).

**Radio observations:** Metric and decimetric radio bursts trace
electron beams and shock waves in the corona; type II bursts
indicate CME-driven shocks, type III bursts trace open field
lines, and type IV bursts indicate trapped electrons in closed
structures (DIRECTLY OBSERVED; MULTI-OBSERVATION SUPPORTED).

## 31. Atmospheric models and simulations

**1D models:** Radiative-hydrodynamic codes like RADYN simulate
the chromosphere and transition region in one dimension, including
non-LTE radiative transfer and time-dependent ionization. They
reproduce the mean atmospheric structure and dynamic phenomena
like spicules and shocks but cannot capture the 3D magnetic
topology (STRONGLY SUPPORTED INCOMPLETE).

**3D MHD models:** Codes like Bifrost, MURaM, and the ASH code
simulate the atmosphere from the photosphere to the corona,
coupling radiative transfer, MHD, and thermal conduction. They
reproduce granulation, spicules, coronal loops, and the general
atmospheric structure but remain computationally expensive and
often require parameterized heating (MULTI-OBSERVATION SUPPORTED;
STRONGLY SUPPORTED INCOMPLETE for coronal heating).

**Empirical models:** Models like VAL (Vernazza, Avrett & Loeser)
provide semi-empirical temperature and density structures fitted
to observed spectral lines — useful for radiative transfer
calculations but not predictive of dynamics (MULTI-OBSERVATION
SUPPORTED).

## 32. Open problems in atmospheric physics

1. **The heating problem:** The mechanism(s) that heat the
   chromosphere, transition region, and corona are not uniquely
   identified; the relative contributions of waves, reconnection,
   and turbulence vary with magnetic topology and are not yet
   quantitatively separated (CONTESTED; UNKNOWN for the
   definitive answer).
2. **Atmospheric dynamics:** The coupling between photospheric
   convection, chromospheric waves, coronal heating, and the solar
   wind is not fully understood; the mass and energy fluxes
   between layers are not precisely measured (STRONGLY SUPPORTED
   INCOMPLETE).
3. **Magnetic field measurement:** Direct measurement of the
   coronal magnetic field remains difficult; most coronal field
   inferences rely on extrapolation from photospheric
   magnetograms, which may not capture the true 3D structure
   (STRONGLY SUPPORTED INCOMPLETE; see solar_corona.md §29).
4. **Non-equilibrium effects:** The atmosphere is far from
   local thermodynamic equilibrium; time-dependent ionization,
   non-LTE radiative transfer, and multi-component flows
   complicate spectral interpretation and require sophisticated
   modeling (OBSERVATIONALLY INFERRED; STRONGLY SUPPORTED
   INCOMPLETE).
5. **The transition region's thinness:** Why the transition
   region is so thin (~100–200 km) despite the steep temperature
   gradient is not fully understood; it may reflect the balance
   of heating and cooling or the magnetic field's role in
   channeling energy (CONTESTED).
## 24. Bibliography

### Books
- Stix, M., *The Sun: An Introduction* (Springer, 2nd ed. 2002).
- Priest, E., *Solar Magnetohydrodynamics* (Dordrecht, 1982).
- Aschwanden, M., *Physics of the Solar Corona* (Springer, 2004).
- de la Cruz Rodríguez & van Noort, *The Solar Atmosphere* (Cambridge).

### Review articles
- Cranmer, S. R. & van Ballegooijen, A. A., "Alfvén wave heating of the
  solar corona," ApJ 594, L53 (2003).
- De Pontieu, B., et al., "The mysterious origins of the solar wind
  from the chromosphere to the corona," ApJ 729, 36 (2011).
- Peter, H., "The solar corona," A&ARv 28, 4 (2020).
- Withbroe, G. L., "The temperature structure, mass, and energy flow
  in the corona and inner wind," ApJ 225, 641 (1978).
- Antiochos, S. K., Mikić, Z., & Titov, V. S., "A model for the
  solar corona," ApJ 220, 1254 (1978).

### Original papers
- Edlén, B., "The dark lines in the spectrum of the solar corona,"
  Z. Astrophys. 22, 30 (1943).
- Vernazza, J. E., Avrett, E. H., & Loeser, R., "Structure of the
  solar chromosphere. III.," ApJS 45, 635 (1981).
- Unsöld, A., "The continuous spectrum of the solar photosphere,"
  Z. Astrophys. 21, 1 (1943).
- Parker, E. N., "The solar wind," ApJ 128, 664 (1958).
- Cranmer, S. R., van Ballegooijen, A. A., & Edgar, R. J., "Self-
  consistent coronal heating and solar wind acceleration," ApJS 156,
  265 (2005).

### Mission documents / data releases
- SDO/AIA, HMI data via JSOC.
- SOHO data archive.
- Hinode data via JAXA/NAOJ.
- Parker Solar Probe data via NASA/SSC.
- Solar Orbiter data via ESA/NASA.

### Web resources
- Living Reviews in Solar Physics; NASA Heliophysics Science
  Division; DKIST science pages.

## 24. Glossary

- **Photosphere**: visible surface; τ_Rosseland ≈ 1; T ≈ 5800 K.
- **Chromosphere**: layer above photosphere; T rises to ~10⁴–10⁵ K;
  spicules, Hα emission.
- **Transition region**: thin layer where T jumps to ~10⁶ K.
- **Corona**: outer atmosphere; T ≈ 1–3 MK; EUV/X-ray emission.
- **Spicules**: chromospheric jets ~500–10,000 km tall.
- **Coronal holes**: dark EUV regions; sources of fast solar wind.
- **Emission measure**: EM = ∫n_e² ds; diagnostic of optically thin
  plasma.
- **Non-LTE**: departure from local thermodynamic equilibrium; important
  in chromosphere/corona.
- **Plasma beta (β)**: ratio of gas to magnetic pressure; β ≪ 1 in
  corona.

## 25. Equation and symbol index

- dp/dr = −ρg − ∇(B²/8π) − (B·∇)B/4π — MHD hydrostatic equilibrium
- dI_ν/ds = −κ_νρ(I_ν − S_ν) — radiative transfer
- F_c = −κ₀T^{5/2}dT/ds — Spitzer conduction
- ∇·F_cond + n_en_HΛ(T) = H — coronal energy balance
- I_λ = (1/4π)∫G_λ(T)n_en_H ds — optically thin emission

Symbols: I_ν (specific intensity), κ_ν (opacity), S_ν (source
function), τ_ν (optical depth), n_e (electron density, m⁻³), Λ(T)
(radiative loss function, W m³), H (heating rate, W m⁻³), β
(plasma beta), B (magnetic field, T), g (gravity, m s⁻²).

## 26. Suggested further study

- Stix (2002) for general solar physics.
- Priest (1982) for MHD.
- Aschwanden (2004) for coronal physics.
- Living Reviews in Solar Physics articles on coronal heating and
  solar wind.

