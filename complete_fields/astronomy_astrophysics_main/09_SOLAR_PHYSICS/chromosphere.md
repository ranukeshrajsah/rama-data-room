---
domain_id: AA-09-132
title: Chromosphere
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: solar-physics-agent
keywords: [chromosphere, spicules, H-alpha, Ca II H and K, transition region, chromospheric heating, solar atmosphere]
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/09_SOLAR_PHYSICS/chromosphere.md
document_type: document
last_reviewed: 2026-11-24
---

# Chromosphere

## Abstract

The chromosphere is the thin, dynamic layer of the solar atmosphere
sandwiched between the photosphere (~5800 K) and the corona (~10⁶ K),
with a thickness of ~2000 km and temperatures rising from ~4000 K at
its base to ~10⁵ K at its top. It is the site of dramatic phenomena —
spicules, fibrils, prominences, and flares — and plays a crucial role
in connecting the solar interior to the heliosphere. This treatise
covers the chromosphere's structure, its diagnostic spectral lines
(Hα, Ca II H&K, UV lines), its heating mechanisms (still poorly
understood), its magnetic field topology, and its role in solar
activity and space weather.

## 1. Definition and scope

This domain covers the chromosphere: the atmospheric layer above the
photosphere where the temperature rises from ~4000 K to ~10⁵ K over
~2000 km, where the plasma is partially ionized and magnetically
dominated, and where key spectral diagnostics (Hα, Ca II H&K, UV lines)
are formed. It includes spicules, prominences, fibrils, chromospheric
heating, and the transition to the corona. The photosphere and corona
are treated in sibling domains (`photosphere.md`, `solar_corona.md`).

## 2. Historical origins

- **Secchi (1877)**: first spectroscopic observations of spicules —
  chromospheric jets seen during eclipses.
- **Lockyer and others (1868–1870s)**: identified emission lines during
  eclipses as originating in a layer above the photosphere — the
  "chromosphere" (from Greek *chroma*, color, because it appears as a
  colored ring during totality).
- **Edlén (1943)**: spectroscopic evidence for the hot corona;
  chromospheric lines showed intermediate temperatures.
- **Vernazza, Avrett & Loeser (VAL, 1981)**: constructed semi-empirical
  chromospheric models fitting observed line profiles.
- **Skylab and OSO missions (1970s)**: UV spectroscopy revealed the
  transition region and chromospheric dynamics.
- **SOHO/SUMER, CDS (1990s–present)**: continuous UV spectroscopy of
  the chromosphere and transition region.
- **Hinode/SOT, IRIS (2006–present)**: high-resolution chromospheric
  imaging and spectroscopy.
- **DKIST (2020–present)**: 4-m solar telescope for chromospheric
  observations.

## 3. Development of understanding

The chromosphere was initially understood as a simple layer with a
temperature inversion. The discovery of spicules, prominences, and
flares showed it is highly dynamic. The development of UV spectroscopy
revealed the steep temperature rise in the transition region. Modern
observations (IRIS, Hinode, DKIST) show the chromosphere is a
magnetically structured, dynamic medium with waves, shocks, and
reconnection events. The heating mechanism remains one of the major
unsolved problems in solar physics.

## 4. Fundamental physical principles

1. **Temperature inversion.** Unlike the photosphere (where T
   decreases outward), the chromosphere has T increasing from ~4000 K
   to ~10⁵ K. This requires a heating mechanism beyond the interior
   flux — magnetic energy dissipation is the leading candidate.
2. **Partial ionization.** The chromosphere is partially ionized;
   hydrogen is mostly neutral below ~10⁴ K and ionized above.
   This affects the equation of state and energy transport.
3. **Magnetic field dominance.** Plasma β = p_gas/p_mag < 1 in much
   of the chromosphere; the magnetic field dictates the structure
   (fibrils, spicules, loops).
4. **Non-LTE radiative transfer.** Low densities mean collisional
   rates are insufficient for LTE; level populations must be solved
   statistically.
5. **Wave propagation and dissipation.** Magnetohydrodynamic waves
   (Alfvén, acoustic, slow-mode) propagate upward and dissipate,
   heating the plasma.
6. **Optically thin vs. thick lines.** Continuum is optically thin;
   strong lines (Hα, Ca II H&K) are optically thick and form at
   different heights.

## 5. Mathematical foundations

### 5.1 Hydrostatic equilibrium

$$\frac{dp}{dz} = -\rho g - \frac{d}{dz}\left(\frac{B^2}{8\pi}\right) - \frac{1}{4\pi}(\mathbf{B}\cdot\nabla)\mathbf{B}\cdot\hat{z}$$

(in cgs units). In the chromosphere, magnetic forces can be
comparable to or exceed gravity.

### 5.2 Radiative transfer in spectral lines

The line source function S_ν deviates from B_ν(T) in non-LTE.
For strong lines like Hα, the source function is coupled to the
radiation field via scattering:
$$S_\nu = (1-\epsilon)J_\nu + \epsilon B_\nu(T)$$
where ε is the thermalization parameter and J_ν is the mean
intensity.

### 5.3 Spicule dynamics

Spicules are jets with velocities ~20–30 km s⁻¹, heights ~500–10,000 km,
lifetimes ~5–15 min. They may be driven by:
- Acoustic shock waves (de Pontieu et al.)
- Magnetic reconnection
- Alfvén wave pressure

The mass flux in spicules may supply a significant fraction of the
coronal mass.

### 5.4 Energy balance

The chromosphere loses energy by radiation (strong lines) and
conduction to the corona. It must be heated by:
- Wave dissipation (acoustic, Alfvén, slow-mode)
- Magnetic reconnection
- Ambipolar diffusion
- Current dissipation

Required heating rate ~10³–10⁴ W m⁻² (integrated over chromosphere).

Worked example — Hα optical depth: Hα forms at T ~ 10⁴ K where
hydrogen is partially ionized. The line is optically thick
(τ ~ 10⁵–10⁶), so we see only the top layers; the line profile
reflects the chromospheric temperature and velocity structure.

## 6. Physical mechanisms

### 6.1 Structure

- **Base (~500 km above photosphere)**: T ~ 4000 K (temperature
  minimum region).
- **Middle (~1000–1500 km)**: T rises to ~10⁴ K; Hα and Ca II H&K
  form here.
- **Top (~2000 km)**: T ~ 10⁵ K; transition to corona begins.
- **Transition region**: T jumps to ~10⁶ K over ~100 km.

### 6.2 Spicules

- Chromospheric jets ~500–10,000 km tall, ~100–500 km wide.
- Lifetimes ~5–15 min; velocities ~20–30 km s⁻¹.
- Two types: "classical" spicules (on-disk, short-lived) and
  "type II" spicules (faster, ~50–150 km s⁻¹, longer-lived).
- May carry significant mass and energy to the corona.
- Formation mechanism debated: acoustic shocks, reconnection, or
  Alfvén waves.

### 6.3 Prominences and filaments

- Cool (T ~ 10⁴ K), dense plasma suspended in the hot corona by
  magnetic fields.
- Prominences: seen above limb in emission; filaments: seen on disk
  in absorption.
- Can be quiescent (last months) or eruptive (lead to CMEs).
- Supported by magnetic dips in helical flux ropes.

### 6.4 Fibrils

- Elongated chromospheric structures tracing magnetic field lines.
- Visible in Hα as dark/bright strands.
- Show swaying motions (Alfvén waves?) and mass flows.

### 6.5 Magnetic field

- Chromospheric field is weaker than photospheric but more
  organized (fibrils trace field lines).
- Network fields (~10–50 G) and active region fields (~100–500 G).
- Measured by Zeeman effect in lines like He I 10830 Å, Ca II
  8542 Å, and by Hanle effect in some lines.

## 7. Classification systems

- By height/temperature: lower chromosphere (T ~ 4000–8000 K),
  middle (~8000–2×10⁴ K), upper (~2×10⁴–10⁵ K).
- By optical depth: continuum (τ < 1), strong lines (τ > 1).
- By magnetic topology: network, plage, active regions, quiet Sun.
- By phenomena: spicules, fibrils, prominences, flares.
- By diagnostics: Hα, Ca II H&K, UV lines (e.g., C II 1335 Å,
  Si IV 1400 Å, He II 304 Å).

## 8. Observational evidence

- **Hα imaging/spectroscopy**: shows spicules, fibrils, prominences,
  filaments; ubiquitous chromospheric diagnostic. DIRECTLY OBSERVED.
- **Ca II H&K**: bright emission in network and active regions;
  classic chromospheric indicator. DIRECTLY OBSERVED.
- **UV spectroscopy**: SUMER, CDS, EIS, IRIS measure chromospheric
  and transition region lines. DIRECTLY OBSERVED.
- **He I 10830 Å**: chromospheric diagnostic sensitive to magnetic
  field and coronal illumination. DIRECTLY OBSERVED.
- **Magnetic field maps**: Zeeman and Hanle measurements in chromospheric
  lines. DIRECTLY OBSERVED (with caveats).
- **Dynamics**: Doppler shifts show waves, shocks, flows. DIRECTLY
  OBSERVED.

## 9. Experimental methods

- **Spectroscopy**: high-resolution line spectroscopy (Hα, Ca II,
  UV lines); line profile analysis.
- **Imaging**: Hα narrow-band imaging; UV slit-jaw imaging (IRIS).
- **Polarimetry**: Zeeman and Hanle effects for magnetic fields.
- **Spectropolarimetry**: full Stokes vector measurements.
- **3D MHD simulations**: Bifrost, MURaM model chromosphere and
  transition region.
- **Radiative transfer modeling**: non-LTE codes (MULTI, RH, NICOLE).

## 10. Instrumentation and measurement

- **IRIS**: UV slit-jaw imaging and spectroscopy; 0.33 arcsec resolution.
- **Hinode/SOT**: high-resolution Hα imaging and spectropolarimetry.
- **SOHO/SUMER**: UV spectroscopy of chromosphere and transition region.
- **SDO/AIA**: 304 Å (He II) channel shows chromosphere.
- **DKIST**: high-resolution chromospheric observations.
- **Ground-based**: SST, GREGOR, THEMIS, BBSO; Hα telescopes
  (e.g., GONG Hα, Kanzelhöhe).

## 11. Theoretical models

- **Semi-empirical models**: VAL C, VAL-F, Fontenla et al. models;
  fit observed line profiles.
- **3D MHD simulations**: Bifrost (Gudiksen et al.), MURaM — model
  chromosphere self-consistently with magnetism.
- **Wave heating models**: acoustic wave dissipation (Ulmschneider,
  Fleck), Alfvén wave heating.
- **Reconnection models**: magnetic reconnection in current sheets.
- **Spicule models**: shock-driven (de Pontieu), reconnection-driven,
  wave-driven.

## 12. Important discoveries

- **Spicules**: Secchi's 1877 discovery; now understood as chromospheric
  jets with two types (classical and type II).
- **Prominences**: cool plasma suspended in corona; known since
  antiquity (e.g., Chinese records of "red flames").
- **Chromospheric heating problem**: T rises despite decreasing
  density; requires magnetic energy input.
- **Transition region**: discovered via UV spectroscopy; very thin
  (~100 km) with steep T gradient.
- **IRIS discoveries**: small-scale jets, magnetic reconnection events,
  wave activity in transition region.
- **Alfvén waves**: detected in chromosphere; may carry energy to
  corona.

## 13. Major scientific contributors

Secchi (spicules), Lockyer (chromosphere identification), Edlén
(corona temperature), Vernazza, Avrett & Loeser (VAL models),
Ulmschneider & Rammacher (acoustic wave heating), de Pontieu
(spicule models, IRIS science), Carlsson (radiative transfer,
MHD simulations), Gudiksen (Bifrost simulations), Judge (chromospheric
physics), Wedemeyer-Böhm (acoustic waves).

## 14. Important objects and systems

- The chromosphere: unique accessible stellar chromosphere.
- Spicules: ubiquitous chromospheric jets.
- Prominences/filaments: cool plasma in corona; CME precursors.
- Active region fibrils: magnetic field tracers.
- Transition region: interface between chromosphere and corona.

## 15. Representative case studies

- **Spicule formation**: type II spicules observed by IRIS show
  rapid acceleration; may be driven by reconnection or Alfvén waves.
- **Prominence eruption**: filaments that erupt become CMEs; key
  space weather events.
- **Chromospheric heating**: required ~10³–10⁴ W m⁻²; wave vs.
  reconnection heating debated.
- **Alfvén wave detection**: Hinode and IRIS observed transverse
  oscillations in spicules/fibrils consistent with Alfvén waves.
- **UV bursts**: IRIS discovered small-scale reconnection events in
  the chromosphere/transition region.

## 16. Current research

- Chromospheric heating mechanism: wave vs. reconnection vs. mixed.
- Spicule formation and their role in coronal mass/energy supply.
- Magnetic field topology of the chromosphere.
- Connection between chromospheric dynamics and space weather.
- Transition region structure and heating.
- Small-scale reconnection events (UV bursts, Ellerman bombs).

## 17. Competing theories / unresolved tensions

- **Chromospheric heating**: acoustic waves vs. Alfvén waves vs.
  reconnection vs. ambipolar diffusion — no consensus.
- **Spicule formation**: shock-driven vs. reconnection vs. wave-driven.
- **Transition region structure**: thin layer vs. fuzzy boundary.
- **Mass supply to corona**: do spicules supply enough mass?

## 18. Uncertainties and observational limitations

- The chromosphere is optically thick in strong lines; line-of-sight
  integration complicates 3D structure.
- Magnetic field measurements are difficult in the chromosphere
  (weak fields, complex profiles).
- The heating mechanism is inferred, not directly observed.
- Small-scale dynamics below resolution limits.
- Non-LTE effects complicate spectral interpretation.

## 19. Unsolved problems

1. What heats the chromosphere and how is energy transported?
2. How are spicules formed and do they supply mass to the corona?
3. What is the role of magnetic reconnection in chromospheric dynamics?
4. How does the chromosphere connect the interior dynamo to the corona?
5. What determines the transition region's structure and thickness?

## 20. Interdisciplinary relationships

- Stellar astrophysics: chromospheres of other stars.
- Plasma physics: MHD waves, reconnection.
- Atomic physics: line formation, non-LTE effects.
- Fluid dynamics: shocks, turbulence.
- Heliophysics: connection to corona and solar wind.
- Space weather: chromospheric eruptions drive space weather.

## 21. Future research directions

- DKIST high-resolution chromospheric observations.
- Next-generation UV instruments (e.g., Solar-C EUVST).
- 3D MHD simulations of chromosphere and transition region.
- Improved magnetic field measurements (spectropolarimetry).
- Connection between chromospheric dynamics and coronal heating.
- Better understanding of spicules and their role in mass transport.

## 22. Comprehensive synthesis

The chromosphere is the dynamic interface between the photosphere and
the corona, where the Sun's magnetic field shapes the plasma into
spicules, fibrils, and prominences. Its temperature inversion —
rising from 4000 K to 10⁵ K — requires magnetic heating that remains
poorly understood. Modern observations (IRIS, Hinode, DKIST) reveal
a highly dynamic medium with waves, shocks, and reconnection events.
The chromosphere is crucial for understanding solar activity, space
weather, and the connection between the solar interior and
heliosphere.

## 23. Extended physical treatment

### 23.1 Detailed chromospheric structure

The chromosphere spans ~500–2500 km above the photosphere. Its
structure is stratified but highly dynamic:

- **Lower chromosphere** (500–1000 km): T ~ 4000–8000 K; partially
  ionized; Hα and Ca II H&K form here; fibrils and spicules visible.
- **Middle chromosphere** (1000–1500 km): T ~ 8000–2×10⁴ K; Hα
  core forms; dynamic fibrils; wave activity.
- **Upper chromosphere** (1500–2500 km): T ~ 2×10⁴–10⁵ K; UV lines
  form; transition region begins.
- **Transition region** (~100 km thick): T jumps to ~10⁶ K.

The chromosphere is threaded by magnetic fields that organize the
plasma into fibrils, spicules, and loops. The field is weaker than
in the photosphere (~10–500 G vs. ~3000 G) but more organized.

### 23.2 Detailed spicule physics

Spicules are chromospheric jets with two types:

**Classical spicules:**
- Height ~500–10,000 km; width ~100–500 km
- Lifetime ~5–15 min; velocity ~20–30 km s⁻¹
- Driven by acoustic shock waves (de Pontieu et al. 2007)
- Follow ballistic trajectories after launch

**Type II spicules:**
- Height ~5000–15,000 km; faster ~50–150 km s⁻¹
- Lifetime ~10–150 s; rapidly accelerating
- May be driven by magnetic reconnection or Alfvén waves
- Discovered by Hinode/SOT and IRIS

Spicules may supply significant mass to the corona; their role in
coronal heating is debated. The mass flux in spicules is estimated
~10⁻⁹–10⁻⁸ kg m⁻² s⁻¹, potentially comparable to the mass required
to sustain the corona.

### 23.3 Detailed prominence physics

Prominences (filaments on disk) are cool, dense plasma suspended
in the hot corona:

- **Temperature**: ~10⁴ K (vs. corona ~10⁶ K)
- **Density**: ~10¹⁶–10¹⁷ m⁻³ (vs. corona ~10⁹–10¹⁰ m⁻³)
- **Support**: magnetic dips in helical flux ropes
- **Lifetime**: quiescent prominences can last months; eruptive
  ones lead to CMEs
- **Composition**: enhanced He, low ionization; may originate
  from chromosphere or corona

Prominence eruption is a key mechanism for CME initiation; the
magnetic flux rope that supports the prominence becomes unstable
and erupts.

### 23.4 Detailed chromospheric heating

The chromosphere requires heating ~10³–10⁴ W m⁻². Candidate
mechanisms:

- **Acoustic waves**: generated by convection; dissipate in shocks;
  may heat lower chromosphere.
- **Alfvén waves**: transverse MHD waves; propagate along field
  lines; dissipate via mode conversion, turbulence, or resonant
  absorption.
- **Magnetic reconnection**: small-scale reconnection events
  (Ellerman bombs, UV bursts) release energy locally.
- **Ambipolar diffusion**: in partially ionized plasma, neutrals
  and ions decouple; dissipates currents.
- **Current dissipation**: electrical currents in magnetic field
  dissipate via resistivity.

The relative importance of these mechanisms is not well
understood; likely a combination operates.

### 23.5 Detailed spectral diagnostics

Key chromospheric lines and their formation:

- **Hα** (6563 Å): T ~ 10⁴ K; optically thick; shows spicules,
  fibrils, prominences, flares.
- **Ca II H&K** (3933/3968 Å): T ~ 10⁴ K; bright network emission;
  classic chromospheric indicator.
- **Ca II 8542 Å**: T ~ 10⁴ K; near-IR; less saturated than H&K.
- **He I 10830 Å**: T ~ 10⁴–10⁵ K; sensitive to magnetic field
  and coronal illumination.
- **Mg II h&k** (2800 Å): T ~ 10⁴ K; UV; good chromospheric
  diagnostic.
- **C II 1335 Å**: T ~ 2×10⁴ K; transition region.
- **Si IV 1400 Å**: T ~ 8×10⁴ K; transition region.
- **He II 304 Å**: T ~ 8×10⁴ K; transition region; bright in
  EUV images.

### 23.6 Detailed chromospheric dynamics

The chromosphere is highly dynamic:

- **Spicules**: jets; mass and energy transport.
- **Fibrils**: elongated structures; trace magnetic field.
- **Waves**: Alfvén waves, acoustic waves, slow-mode waves;
  observed as oscillations.
- **Shocks**: acoustic shocks in spicules; heating.
- **Reconnection events**: Ellerman bombs, UV bursts; small-scale
  energy release.
- **Mass flows**: upflows in spicules, downflows in fibrils;
  circulation.

### 23.7 Detailed magnetic field in chromosphere

Chromospheric magnetic field is measured by Zeeman and Hanle
effects in lines like He I 10830 Å, Ca II 8542 Å, and Mg I
b lines. Field strengths ~10–500 G; organized into fibrils,
network, and active region structures. The field is weaker than
in the photosphere but more ordered; it connects the photospheric
flux to the coronal field.

### 23.8 Detailed chromospheric role in space weather

Chromospheric phenomena drive space weather:

- **Flares**: energy release in chromosphere/corona; particle
  acceleration; radiation.
- **CMEs**: eruptions of prominence/filament material; driven by
  chromospheric magnetic reconnection.
- **Solar energetic particles**: accelerated in chromospheric
  reconnection events.
- **Ionospheric effects**: chromospheric UV/EUV radiation ionizes
  Earth's ionosphere.

### 23.9 Detailed chromospheric observations

- **Hα imaging**: ground-based telescopes; spicules, fibrils,
  prominences; full-disk monitoring (e.g., GONG Hα, Kanzelhöhe).
- **Spectroscopy**: high-resolution line profiles; velocities,
  temperatures, magnetic fields.
- **UV spectroscopy**: IRIS, SUMER, EIS; transition region and
  chromosphere.
- **Magnetography**: Zeeman, Hanle effects; field strength.
- **DKIST**: high-resolution chromospheric observations.

### 23.10 Detailed chromospheric models

- **Semi-empirical**: VAL C, VAL-F, Fontenla models; fit observed
  line profiles.
- **3D MHD**: Bifrost, MURaM, RAMENS; self-consistent chromosphere
  with convection and magnetism.
- **Radiative transfer**: non-LTE codes (MULTI, RH, NICOLE).

### 23.11 Detailed chromospheric composition

- **Hydrogen**: partially ionized; Hα, Ca II diagnostics.
- **Helium**: He I 10830 Å diagnostic.
- **Metals**: Ca II, Mg II, Fe lines.
- **Ionization**: hydrogen ionization affects energy transport.

### 23.12 Detailed chromospheric timescales

- **Spicules**: ~5–15 min.
- **Fibrils**: ~10–30 min oscillations.
- **Prominences**: days to months (quiescent); hours (eruptive).
- **Flares**: minutes to hours.
- **Waves**: ~3–5 min (acoustic), ~minutes to hours (Alfvén).

### 23.13 Detailed chromospheric role in solar activity

- **Flare ribbons**: chromospheric emission at reconnection footpoints.
- **CME source**: prominence/filament eruption.
- **Solar energetic particles**: accelerated in chromospheric
  reconnection.
- **Ionospheric effects**: UV/EUV radiation ionizes Earth's ionosphere.

### 23.14 Detailed chromospheric heating mechanisms

Candidate mechanisms with estimated energy fluxes:

- **Acoustic waves**: ~10³–10⁴ W m⁻² generated; may heat lower
  chromosphere.
- **Alfvén waves**: ~10³–10⁴ W m⁻²; may heat upper chromosphere
  and corona.
- **Reconnection**: small-scale events; local heating.
- **Ambipolar diffusion**: in partially ionized plasma; dissipates
  currents.
- **Current dissipation**: electrical currents; resistive heating.

### 23.15 Detailed chromospheric unsolved problems

1. What heats the chromosphere?
2. How are spicules formed?
3. What is the role of magnetic reconnection?
4. How does chromosphere connect interior to corona?
5. What determines transition region structure?

## 27. Additional observational diagnostics and instrument coverage

**Status:** DIRECTLY OBSERVED unless otherwise noted.

The chromosphere is the most diagnostically complex layer of the solar
atmosphere because no single spectral line forms throughout it. A
working diagnostic map of the layer requires simultaneous coverage of
several formation heights:

- **Ca II H and K lines (3968/3933 Å):** The classic chromospheric
  diagnostics. The H and K line cores form in the upper chromosphere
  (log T ≈ 4.0–4.3), while their wings sample the lower chromosphere
  and upper photosphere. The Mount Wilson magnetograph program and its
  successors (SOLIS, NSO synoptic program, Synoptic Optical Long-term
  Investigations of the Sun, in operation at Kitt Peak since the late
  1990s — MULTI-OBSERVATION SUPPORTED) produced the longest continuous
  record of chromospheric magnetic proxies, expressed in the
  Ca II K-line index that anchors century-scale activity reconstructions.
  The line core reverses sign relative to the wings in emission — the
  characteristic "K2" emission peaks sandwiching the "K3" absorption
  reversal — and the separation and intensity of K2 relative to K3
  diagnose both thermal structure and wave activity.
- **H-alpha (6563 Å):** The most widely observed chromospheric line,
  accessible to modest instruments, which is why it dominates both
  amateur and professional monitoring. H-alpha forms primarily in the
  upper chromosphere (log T ≈ 3.8–4.2) with contributions across a
  broad range of heights, making it exceptionally sensitive to dynamic
  structure: filaments/prominences appear in absorption on the disk and
  emission at the limb, fibrils trace magnetic field in the network
  and quiet Sun, and Moreton waves — the chromospheric counterpart of
  coronal Moreton–Uchida waves — appear as rapidly expanding
  H-alpha fronts (∼1000 km s⁻¹) following energetic flares
  (DIRECTLY OBSERVED; example events include the 2003 October 28 and
  2003 October 29 X-class flares).
- **He I 10830 Å triplet:** Forms in the upper chromosphere and low
  transition region and is exceptionally sensitive to coronal
  irradiation through photoionization of the 584 Å coronal line.
  Because the metastable lower level is populated by coronal EUV
  photons, He I 10830 Å darkens or brightens in response to flares
  and coronal holes even where the chromosphere itself shows little
  direct disturbance — a diagnostic of coronal-chromospheric coupling
  rather than purely local conditions (STRONGLY SUPPORTED INCOMPLETE).
- **Mg II h and k lines (2796/2803 Å):** The ultraviolet analogues of
  Ca II H and K, observed by SOHO/SUMER and SDO/EVE (via its MEGS
  channels for the Mg II index used in solar irradiance
  reconstruction). Their formation physics mirrors Ca II but with
  stronger height discrimination; they are now the preferred
  chromospheric activity indices in irradiance studies because they
  are less affected by photospheric contamination.
- **Ly-α (1216 Å):** The brightest chromospheric emission line at EUV
  wavelengths and the dominant line in the 110–150 nm band that drives
  upper-atmosphere photochemistry on Earth. Observed by SOHO/SUMER,
  SDO/EVE, and now Solar Orbiter SPICE (with better spatial
  resolution). Ly-α core formation height spans the transition region,
  so its variability couples to both chromospheric and transition
  region dynamics.

**IRIS (Interface Region Imaging Spectrograph, launched 2013)**
transformed chromospheric science by providing sub-arcsecond imaging
spectroscopy of Mg II h&k, C II 1330/1335 Å, and Si IV 1393/1402 Å
simultaneously (DIRECTLY OBSERVED; De Pontieu et al. 2014, *Solar
Physics*). Key IRIS results include the discovery that spicules are
pervasive in the quiet Sun (not confined to network), the ubiquitous
presence of small-scale brightenings interpreted as signatures of
magnetic reconnection in the lower atmosphere ("IRIS bombs" and
"UV bursts" — PRELIMINARY to STRONGLY SUPPORTED INCOMPLETE depending
on interpretation), and the demonstration that the chromosphere is
highly dynamic at all scales, with non-thermal line broadening far
exceeding thermal widths, indicating unresolved wave or turbulent
motions.

Ground-based high-resolution facilities complement space missions:
the Swedish 1-m Solar Telescope (SST) on La Palma with the CRISP and
CHROMIS instruments delivers diffraction-limited Ca II H&K and
H-beta spectropolarimetry at ∼0.1–0.2 arcsecond; the Dunn Solar
Telescope (DST) at Sacramento Peak hosts IBIS (visible imaging
spectrometer) covering H-alpha, Ca II 8542 Å, and the Na D lines;
DKIST (Daniel K. Inouye Solar Telescope, first light 2019/2022) brings
the 4-meter aperture, Cryo-NIRSP, ViSP, and VTF instruments to bear on
chromospheric magnetometry, including the first routine measurements
of the full Stokes vector in the near-infrared He I 10830 Å triplet
(DIRECTLY OBSERVED).

## 28. Spicule taxonomy and formation mechanisms — extended treatment

The term "spicule" originally covered all small jet-like chromospheric
structures, but modern observations (primarily from Hinode/SOT,
SDO/AIA, IRIS, and ground-based CRISP/IBIS) have resolved them into at
least three dynamically distinct populations (MULTI-OBSERVATION
SUPPORTED):

**Type I spicules (classical spicules):** Parabolic-rise
structures with lifetimes of 3–10 minutes, upward velocities of
20–40 km s⁻¹, heights of 3,000–10,000 km, and associated downward
motion at the end of their lives. They occur in quiet Sun, network,
and plage regions, show periodicity consistent with the acoustic
cutoff modified by magnetic inclination, and are generally interpreted
as magnetoacoustic shocks driven by photospheric p-mode leakage
(see §29 on wave heating). Their parabolic trajectories
in time–distance diagrams are the defining signature, established by
ground-based observations since the 1990s and confirmed by Hinode/SOT
(Carlsson & Leenaarts 2007; Rouppe van der Voort et al. 2009).

**Type II spicules:** Faster (50–150 km s⁻¹), shorter-lived
(30–150 s), and narrower (∼200 km) features with no downward phase,
found predominantly in and around active regions and coronal holes.
They are observed in H-alpha blue wings and in transition-region
lines (e.g., SDO/AIA 304 Å Si IV and 171 Å), and their rapid
acceleration and lack of return motion suggest rapid heating to
transition-region or coronal temperatures during ejection —
MULTI-OBSERVATION SUPPORTED as a distinct class, though the heating
mechanism (ambipolar diffusion in partially ionized plasma,
magnetic reconnection in the spicule's magnetic footpoint, or
Alfvénic wave dissipation) remains debated (SPECULATIVE/CONTESTED).

**Rapid blue-shifted excursions (RBEs) and network jets:** Observed
almost exclusively on-disk in quiet-Sun network regions at H-alpha
blue-wing offsets of 5–20 km s⁻¹. IRIS showed they have transition-
region counterparts (Si IV, C II brightenings) and occur at rates of
tens per minute across the quiet Sun disk (De Pontieu et al. 2009;
2014). Their ubiquity and fine scale have made them the leading
candidate for supplying mass and energy to the corona — STRONGLY
SUPPORTED INCOMPLETE pending resolution of their mass flux
contribution relative to the total coronal mass requirement.

**Dynamic fibrils:** Slender, highly inclined H-alpha features over
plage regions showing periodic swaying and longitudinal oscillations
with periods of 2–5 minutes — interpreted as manifestations of
propagating slow magnetoacoustic waves along inclined magnetic fields,
where the acoustic cutoff frequency is reduced by field inclination,
allowing longer-period waves to reach chromospheric heights than in
the vertical-field case (De Pontieu et al. 2004; MULTI-OBSERVATION
SUPPORTED).

## 29. Chromospheric heating — wave and reconnection perspectives

The chromosphere's temperature minimum (~4,200 K) and subsequent
rise to ~10⁴–10⁵ K require sustained energy deposition of order
10⁷ erg cm⁻² s⁻¹ (order of magnitude; exact requirement varies with
height). The dominant candidates remain:

**Acoustic and magnetoacoustic waves:** Photospheric p-modes and
convection generate acoustic and magnetoacoustic waves that steepen
into shocks in the low-density chromosphere. One-dimensional
radiation-MHD models (e.g., Carlsson & Stein 1992, 1997; the RADYN
code lineage) demonstrated that a spectrum of acoustic waves with
photospheric velocity amplitudes of ~1 km s⁻¹ can reproduce the
mean chromospheric temperature structure, the dynamic fibril
periodicities, and shock signatures in Ca II line profiles
(MULTI-OBSERVATION SUPPORTED for the lower chromosphere). However,
the required wave energy flux decreases with height faster than
observations of wave power suggest, and acoustic heating alone is
insufficient above ~1,500 km where the plasma β drops below unity.

**Magnetic wave heating:** Alfvén waves and other MHD waves guided by
magnetic flux concentrations (fibrils, spicules) are invoked for the
upper chromosphere and transition region. Non-thermal line widths
measured in transition-region lines (e.g., IRIS Si IV, historic SUMER
observations of O VI 1032 Å) exceed thermal broadening by factors of
2–3, consistent with unresolved wave turbulence or multi-component
flows (DIRECTLY OBSERVED; STRONGLY SUPPORTED INCOMPLETE for wave
heating as the mechanism). The "magnetic tornado" hypothesis —
torsional Alfvén waves in magnetic tornadoes observed by SST/CRISP
in the photosphere and chromosphere — offers a concrete channel but
remains CONTESTED in its energy budget.

**Magnetic reconnection:** Small-scale reconnection in the
chromosphere—driven by flux emergence, convective buffeting of
intergranular magnetic fields, and braiding of coronal loops—can
produce localized heating and the observed transient brightenings.
IRIS UV bursts and Ellerman bombs (photospheric/chromospheric
reconnection signatures seen in H-alpha and UV) demonstrate that
reconnection operates continuously at chromospheric heights
(STRONGLY SUPPORTED INCOMPLETE as a dominant, rather than
contributory, heating channel). Flux cancellation at network
boundaries and within the quiet Sun is a plausible driver
(THEORETICALLY DERIVED; observationally supported by SST magnetograms).

**Ambipolar diffusion:** In the partially ionized chromosphere, ions
and neutrals can drift relative to each other when magnetic forces
act on ions but not neutrals. Ambipolar diffusion dissipates
magnetic energy directly into heat and has been proposed as an
especially efficient heating mechanism precisely in the chromosphere's
unique partially ionized regime (Khomenko & Collados 2012; THEORETICALLY
DERIVED; STRONGLY SUPPORTED INCOMPLETE). Its observational signature
would be enhanced heating in regions of strong field gradients and
low ionization fraction — a prediction testable with DKIST/ViSP and
Cryo-NIRSP spectropolarimetry.

## 30. Chromospheric fine structure and the network

The chromosphere organizes itself into a network of bright emission
features surrounding supergranular cell boundaries, with dark
inter-network regions. This pattern reflects the magnetic topology:
network fields are strong, nearly vertical flux concentrations that
channel waves and reconnection efficiently, while internetwork fields
are weak, horizontal, and tangled. High-resolution Ca II K imaging
shows the network as a bright reticulated pattern with fibril
structures radiating from network nodes — DIRECTLY OBSERVED.

Within fibrils, fine-structure periodicities of 2–5 minutes (slow
magnetoacoustic) and shorter-period transverse oscillations (Alfvénic)
are routinely measured by CRISP/IBIS and DKIST. Transverse
oscillation amplitudes of tens of km s⁻¹ and periods of tens of
seconds imply energy fluxes potentially sufficient for coronal
heating requirements when extrapolated along flux tubes — though the
extrapolation assumes WKB propagation without dissipation and is
therefore uncertain (STRONGLY SUPPORTED INCOMPLETE).

The transition region (log T ≈ 5.0–5.5) is not a thin shell but a
highly structured, dynamic interface where the chromosphere meets the
corona. IRIS and earlier SUMER observations show it is dominated by
explosive events — small-scale brightenings lasting tens of seconds
with bidirectional flows of ±100 km s⁻¹ — interpreted as signatures
of magnetic reconnection at transition-region temperatures
(MULTI-OBSERVATION SUPPORTED). These events, along with blinkers
and explosive events, appear throughout the quiet Sun and active
regions and may represent the fine-scale reconnection that both heats
the transition region and injects mass upward.

## 31. Open problems in chromospheric physics

1. **The energy budget remains unresolved.** No single mechanism
   accounts for heating across all chromospheric heights; the relative
   contributions of acoustic shocks, MHD waves, and reconnection vary
   with magnetic topology and are not yet quantitatively separated
   (CONTESTED).
2. **Spicule mass and energy flux.** Whether spicules (especially
   Type II spicules and RBEs) supply a significant fraction of the
   coronal mass and energy budget is unknown; current estimates span
   an order of magnitude (UNKNOWN).
3. **Magnetic field measurements are still sparse.** Routine
   full-Stokes chromospheric magnetometry only became possible with
   DKIST; most historical chromospheric field inferences rely on
   photospheric field extrapolation or Zeeman/Hanle proxies rather
   than direct measurement (OBSERVATIONALLY INFERRED).
4. **The role of ambipolar diffusion** in wave propagation, spicule
   formation, and heating requires self-consistent multi-fluid MHD
   models validated against DKIST/IRIS observations — an active
   frontier (THEORETICALLY DERIVED; PRELIMINARY).
5. **Non-equilibrium effects** dominate line formation in the
   chromosphere; 1D non-LTE models (RADYN) capture much of this but
   3D non-LTE radiative transfer including time-dependent ionization
   remains computationally prohibitive for the full chromosphere
   (OBSERVATIONALLY INFERRED limitation).

## 32. Missions and programs relevant to chromospheric science

In addition to those listed in §10, chromospheric research draws on:

- **Hinode/SOT (Solar Optical Telescope):** Broadband filtergrams
  and spectro-polarimeter (SP) in Fe I 6301/6302 Å for photospheric
  context, plus Ca II H broadband imaging that resolved spicule
  dynamics at 0.2 arcsec (Tsuneta et al. 2008).
- **SDO/AIA:** EUV channels at 304 Å (He II, transition region/
  upper chromosphere), 171 Å, and 193 Å provide full-disk context for
  spicules, filaments, and dynamic fibrils at 12-second cadence
  (DIRECTLY OBSERVED).
- **IRIS:** Mg II h&k, C II, Si IV spectroscopy with 0.33–0.4 arcsec
  resolution (De Pontieu et al. 2014).
- **DKIST:** First-light instruments ViSP (visible spectropolarimetry),
  Cryo-NIRSP (near-IR, including He I 10830 Å magnetometry), and VTF
  (visible tunable filter) now provide routine diffraction-limited
  chromospheric observations (DIRECTLY OBSERVED; first light 2022).
- **SOLIS (NSO):** Full-disk vector magnetograms and chromospheric
  diagnostics including the He I 10830 Å triplet and Ca II 8542 Å,
  providing synoptic coverage (MULTI-OBSERVATION SUPPORTED).
- **SST (Swedish Solar Telescope):** CRISP (Ca II H&K,
  H-alpha), CHROMIS (Ca II H&K imaging spectropolarimetry), and the
  newly commissioned MiHi-1/Microlith instruments deliver the highest
  ground-based spatial resolution for chromospheric fine structure
  (DIRECTLY OBSERVED).
- **DST/IBIS:** Interferometric bidimensional spectrometer covering
  H-alpha, Ca II 8542 Å, and photospheric lines with fast cadence,
  enabling wave and shock diagnostics (MULTI-OBSERVATION SUPPORTED).

## 33. Synthesis addendum

The chromosphere is best understood not as a passive layer between
photosphere and corona but as an active waveguide, reconnection site,
and mass-exchange interface. Its fine structure — spicules, fibrils,
network jets, explosive events — reflects the continuous interaction
of convective driving, magnetic topology, and partially ionized
plasma physics. Modern observations have established its dynamic
character beyond doubt (MULTI-OBSERVATION SUPPORTED); what remains
unknown is the quantitative partition of its heating among acoustic,
MHD wave, and reconnection channels, and the fraction of coronal mass
and energy it supplies. DKIST's aperture and IRIS's spectral coverage
make the coming decade the most promising period for resolving these
questions.

## 24. Bibliography

### Books
- Stix, M., *The Sun: An Introduction* (Springer, 2nd ed. 2002).
- de la Cruz Rodríguez & van Noort, *The Solar Atmosphere* (Cambridge).
- Aschwanden, M., *Physics of the Solar Corona* (Springer, 2004).
- Priest, E., *Solar Magnetohydrodynamics* (Dordrecht, 1982).

### Review articles
- de Pontieu, B., et al., "The chromosphere at high spatial
  resolution," SSRv 144, 73 (2009).
- Judge, P. G., "The chromosphere," in *The Sun* (Cambridge, 2004).
- Peter, H., "The solar corona," A&ARv 28, 4 (2020).
- Carlsson, M., "The importance of chromospheric heating," lecture
  notes (2010).

### Original papers
- Secchi, A., "Sole observations," *Astron. Nachr.* 88, 143 (1877).
- Lockyer, J. N., "On the spectroscopic examination of the solar
  atmosphere," Phil. Trans. R. Soc. Lond. 161, 591 (1871).
- Vernazza, J. E., Avrett, E. H., & Loeser, R., "Structure of the
  solar chromosphere. III.," ApJS 45, 635 (1981).
- Ulmschneider, P., Rammacher, W., Schmitz, F., & Klimchuk, J. A.,
  "Does the solar chromosphere harbor shock waves?," ApJ 355, 669
  (1990).
- de Pontieu, B., et al., "Chromospheric heating by spicules?", ApJ
  655, 624 (2007).
- Carlsson, M., & Leenaarts, J., "On the formation of spicules and
  type II spicules," A&A 475, 365 (2007).
- Judge, P. G., & Carlsson, M., "On the mass and energy flux of
  spicules," ApJ 632, 863 (2005).

### Mission documents / data releases
- IRIS data via NASA/LMSAL.
- Hinode/SOT data via JAXA/NAOJ.
- SOHO/SUMER data archive.
- DKIST data via NSO.

### Web resources
- Living Reviews in Solar Physics; IRIS mission pages; NSO DKIST
  science pages.

## 24. Glossary

- **Chromosphere**: atmospheric layer above photosphere; T rises to
  ~10⁵ K.
- **Spicules**: chromospheric jets ~500–10,000 km tall.
- **Fibrils**: elongated chromospheric structures tracing magnetic
  fields.
- **Prominences/filaments**: cool plasma suspended in corona.
- **Transition region**: thin layer where T jumps to ~10⁶ K.
- **Hα**: hydrogen Balmer-alpha line; primary chromospheric diagnostic.
- **Ca II H&K**: calcium lines; bright chromospheric emission.
- **Non-LTE**: departure from local thermodynamic equilibrium.
- **Alfvén wave**: transverse MHD wave; candidate for chromospheric
  heating.
- **UV burst**: small-scale reconnection event in chromosphere.

## 25. Equation and symbol index

- dp/dz = −ρg − ∇(B²/8π) − (B·∇)B/4π — MHD hydrostatic equilibrium
- S_ν = (1−ε)J_ν + εB_ν(T) — non-LTE source function
- dI_ν/ds = −κ_νρ(I_ν − S_ν) — radiative transfer
- F_cond = −κ₀T^{5/2}dT/ds — thermal conduction
- EM = ∫n_e² ds — emission measure

Symbols: p (pressure), ρ (density), g (gravity), B (magnetic field),
T (temperature), κ (opacity), S_ν (source function), J_ν (mean
intensity), ε (thermalization parameter), n_e (electron density),
Λ(T) (radiative loss function).

## 26. Suggested further study

- Stix (2002) for general solar physics.
- de la Cruz Rodríguez & van Noort for solar atmosphere.
- de Pontieu et al. (2009) for chromospheric review.
- Carlsson & Leenaarts (2007) for spicule models.

