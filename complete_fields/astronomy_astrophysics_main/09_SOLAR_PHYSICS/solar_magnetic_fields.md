---
domain_id: AA-09-135
title: Solar Magnetic Fields
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: solar-physics-agent
keywords: [solar magnetic fields, dynamo, magnetograms, flux tubes, MHD, Hale cycle, Babcock model]
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/09_SOLAR_PHYSICS/solar_magnetic_fields.md
document_type: document
last_reviewed: 2026-11-24
---

# Solar Magnetic Fields

## Abstract

The Sun's magnetic field is the engine of solar activity — driving
sunspots, flares, coronal mass ejections, the solar wind, and space
weather. It ranges from ~1 G in the quiet Sun to ~3000 G in sunspot
umbrae, organized into flux tubes, active regions, and large-scale
patterns that follow the ~11-year solar cycle. The field is generated
by a hydromagnetic dynamo operating at the tachocline (~0.71 R⊙),
where rotational shear stretches and amplifies poloidal field into
toroidal field. This treatise covers the solar magnetic field system:
its generation (dynamo theory), structure (photospheric and
coronal), measurement (magnetograms, spectropolarimetry), evolution
(solar cycle), and its role in solar activity and heliophysics.

## 1. Definition and scope

This domain covers the solar magnetic field: its generation by the
dynamo, its structure from the interior to the heliosphere, its
measurement (magnetograms, spectropolarimetry), its evolution
(solar cycle), and its role in solar activity. It includes the
photospheric field, coronal field extrapolation, and the connection
to the interplanetary magnetic field. Sunspots (`sunspots.md`),
flares (`solar_flares.md`), and CMEs (`coronal_mass_ejections.md`)
are treated in sibling domains.

## 2. Historical origins

- **Hale (1908)**: Zeeman effect in sunspots — first direct evidence
  of strong solar magnetic fields.
- **Hale (1919)**: discovered the 22-year magnetic cycle; sunspot
  pairs have opposite polarities that reverse every ~11 years.
- **Babcock (1947, 1961)**: proposed the solar dynamo model; developed
  the Babcock-Leighton mechanism for poloidal field regeneration.
- **Leighton (1964)**: proposed that turbulent diffusion and flux
  transport regenerate the poloidal field.
- **Parker (1955)**: developed dynamo theory; introduced the
  α-Ω dynamo mechanism.
- **Babcock & Babcock (1955)**: first magnetograms; showed the Sun
  has a general dipole field that reverses each cycle.
- **SOHO/MDI (1995–present)**: continuous full-disk magnetograms;
  revolutionized magnetic field monitoring.
- **SDO/HMI (2010–present)**: higher-resolution magnetograms;
  vector magnetic field measurements.
- **Hinode/SOT (2006–present)**: high-resolution spectropolarimetry;
  small-scale magnetic fields.
- **Solar Orbiter/PHI (2020–present)**: high-latitude magnetic field
  measurements.

## 3. Development of understanding

The solar magnetic field was initially inferred from sunspot Zeeman
splitting. Babcock's magnetograms revealed the global field structure
and its cyclic reversal. Parker's dynamo theory provided the physical
mechanism. Modern observations (space-based magnetograms, helioseismology,
MHD simulations) reveal a complex system: small-scale turbulent fields,
large-scale organized fields, and the dynamo operating at the
tachocline. The field connects the solar interior to the heliosphere
and drives all major solar activity.

## 4. Fundamental physical principles

1. **Flux freezing.** In ideal MHD, magnetic field lines are frozen
   into the plasma; they move with the fluid.
2. **Dynamo action.** Differential rotation (Ω effect) stretches
   poloidal field into toroidal field; helical turbulence (α effect)
   regenerates poloidal field. The α-Ω dynamo operates at the
   tachocline.
3. **Magnetic buoyancy.** Magnetic flux tubes are buoyant relative
   to surrounding plasma; they rise through the convection zone and
   emerge at the photosphere.
4. **Flux emergence.** When flux tubes reach the surface, they form
   bipolar active regions with leading and following spots of
   opposite polarity.
5. **Magnetic reconnection.** When oppositely directed field lines
   meet, they reconnect, releasing magnetic energy; drives flares
   and CMEs.
6. **Flux transport.** Surface flows (meridional circulation,
   differential rotation, supergranulation) transport magnetic flux;
   may contribute to dynamo.

## 5. Mathematical foundations

### 5.1 Induction equation

The magnetic field evolution in MHD:
$$\frac{\partial \mathbf{B}}{\partial t} = \nabla \times (\mathbf{v} \times \mathbf{B}) + \eta \nabla^2 \mathbf{B}$$
where v is plasma velocity, η is magnetic diffusivity. The first term
is the induction term (flux freezing + dynamo); the second is
resistive diffusion.

### 5.2 Dynamo equations (α-Ω dynamo)

For axisymmetric field, decompose into poloidal (B_p) and toroidal
(B_φ) components:
$$\frac{\partial B_\phi}{\partial t} = r\sin\theta (\nabla\times\mathbf{B}_p)\cdot\hat{\phi} \frac{\partial\Omega}{\partial r} + \alpha(\nabla\times\mathbf{B}_p)\cdot\hat{\phi} - \eta\nabla^2 B_\phi$$
$$\frac{\partial B_p}{\partial t} = \alpha B_\phi - \eta\nabla^2 B_p$$

The Ω term (differential rotation) amplifies toroidal field from
poloidal; the α term (helical turbulence) regenerates poloidal from
toroidal.

### 5.3 Magnetic energy density

$$u_B = \frac{B^2}{2\mu_0}$$
For B = 3000 G = 0.3 T: u_B = 0.09/(2×1.257×10⁻⁶) ≈ 3.6×10⁴ J m⁻³.

### 5.4 Alfvén speed

$$v_A = \frac{B}{\sqrt{\mu_0 \rho}}$$
For B = 0.3 T, ρ = 10⁻⁴ kg m⁻³: v_A = 0.3/√(1.257×10⁻⁶ × 10⁻⁴) ≈
0.3/√(1.257×10⁻¹⁰) ≈ 0.3/1.12×10⁻⁵ ≈ 2.7×10⁴ m s⁻¹ = 27 km s⁻¹.

### 5.5 Magnetic Reynolds number

$$R_m = \frac{UL}{\eta}$$
where U is velocity scale, L is length scale, η is diffusivity.
For the Sun, R_m ~ 10⁸–10¹⁰ — very high, so flux freezing is
excellent except in current sheets.

### 5.6 Flux emergence rate

The rate of magnetic flux emergence:
$$\frac{d\Phi}{dt} \sim B v_{\rm rise} A$$
where B is field strength, v_rise ~ 1–2 km s⁻¹, A is tube cross-section.

## 6. Physical mechanisms

### 6.1 Dynamo generation

- **Tachocline dynamo**: at r ~ 0.71 R⊙, rotational shear stretches
  poloidal field into toroidal; helical turbulence regenerates
  poloidal. This is the primary site of the solar dynamo.
- **Babcock-Leighton mechanism**: surface flux transport by meridional
  circulation and supergranulation contributes to poloidal field
  regeneration.
- **Small-scale dynamo**: turbulent convection may generate small-scale
  fields throughout the convection zone.

### 6.2 Flux emergence

- Toroidal field at tachocline becomes buoyant; flux tubes rise.
- Tubes emerge through photosphere as bipolar active regions.
- Leading spot (in rotation direction) is typically larger, closer
  to equator; following spot is smaller, farther poleward.
- Joy's law: tilt of sunspot pairs proportional to latitude.

### 6.3 Flux transport and dispersal

- Surface flows (differential rotation, meridional circulation,
  supergranulation) transport magnetic flux.
- Flux disperses via turbulent diffusion and cancellation with
  opposite polarity.
- Polar fields build up from decayed active region flux; may seed
  next cycle's toroidal field.

### 6.4 Magnetic reconnection

- When oppositely directed field lines meet, they reconnect.
- Releases magnetic energy; drives flares and CMEs.
- Sweet-Parker and Petschek models describe reconnection rates.
- Reconnection also occurs in the corona during CMEs and in the
  heliosphere.

### 6.5 Coronal field

- Photospheric field is measured directly; coronal field is
  extrapolated assuming force-free field (∇×B = αB).
- Nonlinear force-free field (NLFFF) extrapolations use vector
  magnetograms.
- Coronal field topology determines solar wind structure and CME
  propagation.

## 7. Classification systems

- By scale: small-scale (<100 km, turbulent), large-scale (active
  regions, ~100,000 km), global (dipole, ~R⊙).
- By topology: closed loops, open field lines, flux tubes, current
  sheets.
- By location: photosphere, chromosphere, corona, heliosphere.
- By strength: quiet Sun (~1 G), network (~10–50 G), plage
  (~100–500 G), sunspots (~3000 G).
- By cycle phase: minimum (simple dipole), maximum (complex
  multipolar), declining (mixed).

## 8. Observational evidence

- **Magnetograms**: HMI/MDI measure photospheric field; vector
  field from Hinode/SOT and HMI. DIRECTLY OBSERVED.
- **Zeeman effect**: spectral line splitting measures field strength
  and direction. DIRECTLY OBSERVED.
- **Synoptic maps**: full-surface magnetic field maps over solar
  rotation. DIRECTLY OBSERVED.
- **Coronal images**: EUV/X-ray emission traces magnetic field
  topology. DIRECTLY OBSERVED (emission) / OBSERVATIONALLY INFERRED
  (field).
- **Solar wind magnetic field**: in-situ measurements at L1, Parker
  Solar Probe, Solar Orbiter. DIRECTLY OBSERVED.
- **Helioseismology**: probes interior rotation and magnetic field
  effects. OBSERVATIONALLY INFERRED.

## 9. Experimental methods

- **Magnetography**: full-disk and high-resolution magnetic field
  measurements.
- **Spectropolarimetry**: Zeeman and Hanle effects; Stokes vector
  analysis.
- **Helioseismology**: Doppler velocity measurements of acoustic
  waves; magnetic effects on oscillations.
- **Coronal imaging**: EUV, X-ray, white-light coronagraphy.
- **In-situ measurements**: solar wind plasma and magnetic field.
- **3D MHD simulations**: dynamo models, flux emergence simulations.

## 10. Instrumentation and measurement

- **SDO/HMI**: full-disk vector magnetograms; 1 arcsec resolution;
  45 s cadence.
- **SOHO/MDI**: predecessor to HMI; line-of-sight magnetograms.
- **Hinode/SOT**: high-resolution spectropolarimetry; small-scale
  fields.
- **Solar Orbiter/PHI**: high-latitude vector magnetograms.
- **Parker Solar Probe/FIELDS**: in-situ magnetic field measurements.
- **ACE, Wind**: L1 solar wind magnetic field.
- **Ground-based**: GONG, BBSO, Kislovodsk; vector magnetographs.

## 11. Theoretical models

- **α-Ω dynamo**: Parker, Steenbeck, Krause & Rädler; operates at
  tachocline.
- **Babcock-Leighton dynamo**: surface flux transport mechanism;
  Babcock, Leighton, Wang & Sheeley.
- **Flux transport dynamo**: includes meridional circulation and
  turbulent diffusion; predicts cycle period and amplitude.
- **MHD simulations**: 3D simulations of convection zone and dynamo.
- **Flux emergence models**: simulate rise of flux tubes and
  formation of active regions.
- **Coronal field extrapolation**: potential field, linear force-free,
  nonlinear force-free models.

## 12. Important discoveries

- **Zeeman effect in sunspots**: Hale's 1908 discovery of strong
  magnetic fields.
- **Hale cycle**: 22-year magnetic cycle; polarity reverses every
  ~11 years.
- **Babcock's magnetograms**: revealed global dipole field and its
  cyclic reversal.
- **Joy's law**: tilt of sunspot pairs proportional to latitude.
- **Hale's polarity law**: leading spot polarity depends on hemisphere
  and cycle phase.
- **Flux emergence**: bipolar active regions emerge as flux tubes
  rise from interior.
- **Coronal magnetic field**: EUV/X-ray images show field topology;
  coronal holes, streamers, active regions.
- **Solar wind magnetic field**: Parker Solar Probe measured switchbacks
  and Alfvénic fluctuations.
- **Small-scale fields**: Hinode revealed ubiquitous small-scale
  magnetic fields in quiet Sun.

## 13. Major scientific contributors

Hale (Zeeman effect, Hale cycle), Babcock (magnetograms, dynamo),
Leighton (flux transport), Parker (dynamo theory), Steenbeck,
Krause & Rädler (mean-field dynamo), Wang & Sheeley (surface flux
transport), Charbonneau (flux transport dynamo), Dikpati (cycle
prediction), Rempel (MHD simulations), Cheung (flux emergence),
Schrijver (magnetic field review), Parenti (vector magnetograms).

## 14. Important objects and systems

- Solar dynamo: magnetic field generation at tachocline.
- Photospheric magnetic field: measured by magnetograms.
- Coronal magnetic field: extrapolated from photosphere.
- Interplanetary magnetic field: carried by solar wind.
- Active regions: magnetic flux emergence sites.
- Coronal holes: open field regions; fast solar wind sources.
- Solar wind: magnetized plasma outflow.

## 15. Representative case studies

- **Babcock-Leighton dynamo**: surface flux transport mechanism;
  explains cycle period and amplitude.
- **Flux emergence simulations**: 3D MHD simulations reproduce
  emergence of bipolar active regions.
- **Coronal hole formation**: open field regions where field lines
  extend to interplanetary space.
- **CME initiation**: magnetic reconnection and flux rope eruption.
- **Solar cycle prediction**: precursor methods and dynamo models
  predict cycle 25 amplitude (~moderate).
- **Switchbacks**: Parker Solar Probe discovered magnetic field
  reversals in solar wind; origin debated.

## 16. Current research

- Dynamo mechanism: α-Ω vs. Babcock-Leighton vs. small-scale dynamo.
- Flux emergence and active region formation.
- Coronal magnetic field topology and its connection to heliosphere.
- Solar cycle prediction improvements.
- Small-scale magnetic fields and their role in heating.
- Magnetic field measurement techniques (Zeeman, Hanle, scattering).
- Connection between photospheric field and space weather.

## 17. Competing theories / unresolved tensions

- **Dynamo mechanism**: tachocline α-Ω vs. Babcock-Leighton vs.
  distributed dynamo — which dominates?
- **Flux emergence**: how do flux tubes rise and form active regions?
- **Coronal field**: direct measurement vs. extrapolation; how well
  do models reproduce reality?
- **Cycle prediction**: precursor methods vs. dynamo models — which
  is more reliable?
- **Small-scale dynamo**: does turbulent convection generate
  significant small-scale fields?

## 18. Uncertainties and observational limitations

- Coronal magnetic field is not directly measured (only extrapolated).
- Small-scale fields below resolution limits.
- The dynamo mechanism is not fully understood.
- Cycle prediction has limited skill.
- Vector magnetic field measurements have systematic uncertainties
  (e.g., 180° ambiguity in azimuth).
- Helioseismology probes only certain aspects of interior magnetic
  field.

## 19. Unsolved problems

1. What is the exact dynamo mechanism operating in the Sun?
2. How do magnetic flux tubes emerge and form active regions?
3. How does the coronal magnetic field connect the interior dynamo
   to the heliosphere?
4. Can we predict solar cycle amplitude and timing accurately?
5. What is the role of small-scale magnetic fields in coronal
   heating?
6. How do magnetic fields drive flares and CMEs?

## 20. Interdisciplinary relationships

- Stellar astrophysics: magnetic fields in other stars.
- Plasma physics: MHD, reconnection, dynamo theory.
- Fluid dynamics: convection, turbulence.
- Geophysics: Earth's magnetic dynamo.
- Heliophysics: solar-terrestrial connections.
- Space weather: magnetic field drives space weather.
- Fusion energy: magnetic confinement concepts.

## 21. Future research directions

- Solar Orbiter high-latitude magnetic field measurements.
- Next-generation vector magnetographs.
- Improved 3D MHD dynamo simulations.
- Better solar cycle prediction methods.
- Direct coronal magnetic field measurements.
- Connection between photospheric field and space weather.
- Small-scale magnetic field characterization.

## 22. Comprehensive synthesis

The solar magnetic field is the engine of solar activity — generating
sunspots, driving flares and CMEs, shaping the corona, and powering
the solar wind. It is generated by a hydromagnetic dynamo at the
tachocline, transported to the surface by flux emergence, and
extended into the heliosphere by the solar wind. Modern observations
(space-based magnetograms, helioseismology, in-situ measurements)
provide unprecedented detail, while 3D MHD simulations are beginning
to reproduce dynamo action. The magnetic field is the key to
understanding solar variability, space weather, and the Sun's
influence on the heliosphere.

## 23. Extended physical treatment

### 23.1 Detailed dynamo theory

The solar dynamo converts kinetic energy of differential rotation
and convection into magnetic energy. The mean-field dynamo equations
for axisymmetric fields separate into poloidal (B_p, meridional)
and toroidal (B_φ, azimuthal) components:

$$\frac{\partial B_\phi}{\partial t} = s(\mathbf{B}_p\cdot\nabla)\Omega
- \frac{\partial}{\partial s}(\eta\rho\epsilon B_\phi) + \alpha(\nabla\times\mathbf{B}_p)\cdot\hat{\phi}$$

$$\frac{\partial \mathbf{B}_p}{\partial t} = \nabla\times(\alpha\mathbf{B}_\phi - \eta\rho\epsilon(\nabla\times\mathbf{B}_p))$$

where s = r sinθ is the cylindrical radius, Ω is rotation rate, α is
the α-effect (helical turbulence), η is turbulent diffusivity, and
ρε is a density-weighting factor.

**Ω effect**: differential rotation stretches poloidal field into
toroidal; strongest at the tachocline where ∂Ω/∂r is large.

**α effect**: helical turbulence regenerates poloidal from toroidal;
can operate at tachocline (tachocline dynamo) or at surface
(Babcock-Leighton mechanism via tilted sunspot pairs).

**Babcock-Leighton mechanism**: decay of tilted sunspot pairs by
supergranular diffusion produces net poloidal flux; meridional
circulation transports it poleward; this poloidal field seeds the
next cycle's toroidal field.

### 23.2 Detailed flux emergence

Magnetic flux tubes generated at the tachocline become buoyant and
rise through the convection zone:

- **Buoyancy**: magnetic pressure reduces density; tube rises at
  ~1–2 km s⁻¹; rise time ~1–3 months.
- **Coriolis deflection**: rising tubes deflect poleward; produces
  Joy's law tilt.
- **Emergence**: tube breaks through photosphere; forms bipolar
  active region with leading/following spots.
- **Twist**: tube twist may form flux rope; contributes to stability
  and CME potential.

### 23.3 Detailed magnetic field measurements

**Magnetograms**: measure line-of-sight or vector field; full-disk
synoptic maps over solar rotation.

**Spectropolarimetry**: Stokes parameters I, Q, U, V; Zeeman effect
splits lines; measures field strength and inclination.

**Vector magnetograms**: measure all three components; suffer 180°
azimuth ambiguity; resolved by NLFFF extrapolation.

**Coronal field**: not directly measured; extrapolated assuming
force-free field (∇×B = αB); potential field (α=0), linear
force-free (α=const), nonlinear force-free (α varies).

### 23.4 Detailed magnetic field scales

- **Small-scale** (<100 km): turbulent fields; ~100–1000 G; below
  resolution; may contribute to coronal heating.
- **Mesoscale** (100–10,000 km): flux tubes, pores; ~1000–3000 G.
- **Active regions** (~100,000 km): sunspot groups; ~100–3000 G.
- **Large-scale** (>R⊙): dipole, quadrupole; ~1–10 G; global field.
- **Heliospheric**: Parker spiral; ~5 nT at 1 AU.

### 23.5 Detailed magnetic reconnection

Reconnection occurs at current sheets where field gradients are
large:

- **Sweet-Parker**: slow reconnection; rate ~v_A/√R_m; thin current
  sheet.
- **Petschek**: fast reconnection; rate ~v_A ln R_m; with slow-mode
  shocks.
- **Plasmoid-mediated**: current sheet breaks into islands; fast
  reconnection; observed in flares and CMEs.

Reconnection releases magnetic energy, heats plasma, accelerates
particles; drives flares, CMEs, and possibly coronal heating.

### 23.6 Detailed magnetic flux transport

Surface flows transport magnetic flux:

- **Differential rotation**: latitude-dependent rotation; winds up
  field; contributes to toroidal field.
- **Meridional circulation**: poleward flow at surface, equatorward
  at depth; transports flux; affects cycle period.
- **Supergranulation**: ~30,000 km cells; disperses flux;
  contributes to Babcock-Leighton mechanism.
- **Turbulent diffusion**: random motions disperse flux;
  effective diffusivity ~10²–10³ m² s⁻¹.

### 23.7 Detailed magnetic field in corona

Coronal magnetic field organizes plasma into:

- **Closed loops**: active regions, streamers; trap plasma.
- **Open field lines**: coronal holes; solar wind.
- **Current sheets**: separators, null points; reconnection sites.
- **Flux ropes**: twisted structures; CME precursors.

### 23.8 Detailed magnetic field in heliosphere

The solar magnetic field is carried by solar wind:

- **Parker spiral**: field lines wound into spiral by solar rotation.
- **Heliospheric current sheet**: boundary between inward/outward
  field; warped surface.
- **Magnetic clouds**: CME flux ropes; rotating field.
- **Switchbacks**: magnetic field reversals; Parker Solar Probe
  discovery.

### 23.9 Detailed magnetic field observations

- **Magnetograms**: HMI/MDI full-disk; vector field from Hinode/SOT,
  HMI; synoptic maps over rotation.
- **Spectropolarimetry**: Stokes IQUV; Zeeman, Hanle effects.
- **Coronal imaging**: EUV/X-ray; field topology inferred.
- **In-situ**: solar wind magnetic field; Parker Solar Probe,
  Solar Orbiter, ACE, Wind.
- **Helioseismology**: probes interior magnetic effects.

### 23.10 Detailed magnetic field scales

- **Small-scale** (<100 km): turbulent; ~100–1000 G; below resolution.
- **Mesoscale** (100–10,000 km): flux tubes, pores; ~1000–3000 G.
- **Active regions** (~100,000 km): sunspot groups; ~100–3000 G.
- **Large-scale** (>R⊙): dipole, quadrupole; ~1–10 G.
- **Heliospheric**: Parker spiral; ~5 nT at 1 AU.

### 23.11 Detailed magnetic flux emergence

Flux tubes rise from tachocline:

- **Buoyancy**: magnetic pressure reduces density; rises ~1–2 km s⁻¹.
- **Coriolis deflection**: rising tubes deflect poleward; Joy's law.
- **Emergence**: breaks through photosphere; bipolar region.
- **Twist**: tube twist; may form flux rope; CME potential.

### 23.12 Detailed magnetic reconnection

- **Sweet-Parker**: slow; rate ~v_A/√R_m.
- **Petschek**: fast; rate ~v_A ln R_m.
- **Plasmoid-mediated**: current sheet islands; fast reconnection.
- **Turbulent**: MHD turbulence enhances rate.

Reconnection releases magnetic energy; drives flares, CMEs, heating.

### 23.13 Detailed magnetic field in dynamo

- **Tachocline dynamo**: α-Ω at ~0.71 R⊙.
- **Babcock-Leighton**: surface flux transport.
- **Small-scale dynamo**: turbulent convection generates fields.
- **Flux transport**: meridional circulation + diffusion.

### 23.14 Detailed magnetic field in corona

- **Closed loops**: active regions, streamers; trap plasma.
- **Open field**: coronal holes; solar wind.
- **Current sheets**: separators, null points; reconnection.
- **Flux ropes**: twisted structures; CME precursors.

### 23.15 Detailed magnetic field research frontiers

- Dynamo mechanism: which model dominates?
- Flux emergence: how tubes rise and form regions.
- Coronal field: direct measurement vs. extrapolation.
- Cycle prediction: improving forecasts.
- Small-scale fields: role in heating.

## 27. Spectropolarimetric diagnostics in detail

The measurement of solar magnetic fields rests on the Zeeman and Hanle
effects, each with distinct diagnostic windows. This section consolidates
the practical diagnostics used by current instruments.

**Zeeman effect:** The splitting of a spectral line into σ and π
components scales linearly with magnetic field strength B (for normal
Zeeman triplets, Δλ_B = 4.67×10⁻¹³ λ₀² B with λ₀ in Å and B in gauss).
In the weak-field regime, the Stokes V signal (circular polarization)
is proportional to the longitudinal field B_los = B cos γ, where γ is
the angle between field and line of sight, while Stokes Q and U encode
the transverse field's orientation (MULTI-OBSERVATION SUPPORTED).
Because Stokes V is the most sensitive channel and is relatively immune
to 180° ambiguity, the majority of synoptic and space-based magnetograms
measure only line-of-sight (LOS) or radial field via Stokes V —
SDO/HMI, SOHO/MDI, and GONG all produce LOS magnetograms, from which
radial field is approximated by dividing by cos θ (θ = heliocentric
angle) or by potential-field extrapolation (DIRECTLY OBSERVED;
STRONGLY SUPPORTED INCOMPLETE for fields near the limb where projection
effects dominate).

**Zeeman saturation and the Hanle effect:** In strong fields or weak
lines, Zeeman splitting saturates when Δλ_B exceeds the Doppler width —
the "weak-field approximation" fails and the derived field
underestimates the true strength. In the low-field regime
(B ≲ 100 G in the photosphere, lower in the chromosphere), the Hanle
effect — depolarization of scattered light by weak magnetic fields —
becomes the sensitive diagnostic, exploited by SOLIS/IBIS-type
instruments and by ultraviolet Hanle measurements of the Sr II and
Fe I lines, and by the Mg II k line Hanle signal planned for CLASP-type
rocket experiments (THEORETICALLY DERIVED; STRONGLY SUPPORTED
INCOMPLETE). Hanle diagnostics are particularly valuable for the
quiet-Sun internetwork field, where Zeeman signals fall below
photon-noise floors.

**Filling factor problem:** A resolution element contains a mixture of
magnetic and non-magnetic plasma; the observed polarization is diluted
by the magnetic filling factor f. Without independent constraints on f,
field strength B and f are degenerate — the same Stokes signal can
arise from few strong fields or many weak ones (STRONGLY SUPPORTED
INCOMPLETE). This is the central systematic of all photospheric
magnetometry and motivates the higher spatial resolution of DKIST and
the EUV Hanle channels on Solar Orbiter's Polarimetric and Helioseismic
Imager (PHI), which measures the Fe I 6173 Å line from space.

## 28. Synoptic magnetogram programs and their products

Long-baseline synoptic maps underpin dynamo modeling and space-weather
forecasting. The principal programs:

- **Wilcox Solar Observatory (Stanford):** The longest-running modern
  synoptic program (since 1975), producing daily full-disk LOS
  magnetograms with the Babcock magnetograph. It provides the Wilcox
  Solar Polar Fields and the synoptic maps used in many surface-flux
  transport dynamo models (DIRECTLY OBSERVED; MULTI-OBSERVATION
  SUPPORTED for cycle-scale studies).
- **Kitt Peak / NSO (SOLIS and predecessors):** The synoptic program at
  Kitt Peak (McMath-Pierce and SOLIS Vector Spectromagnetograph, VSM)
  produces full-disk vector magnetograms — Stokes IQUV in the Fe I
  6302 Å line — at daily cadence since the early 2000s, plus He I
  10830 Å chromospheric magnetograms (Jones et al.; MULTI-OBSERVATION
  SUPPORTED). These data underpin the NSO synoptic archive and the
  standard meridional-flow measurements of the Hathaway/Ulrich groups.
- **GONG (Global Oscillation Network Group):** Six-site network
  (operated by NSO/AURA) producing full-disk Dopplergrams, magnetograms,
  and H-alpha images for helioseismology and space weather. Its
  magnetic data feed the NASA/NOAA Space Weather Prediction Center's
  coronal field models (PFSS) (DIRECTLY OBSERVED).
- **SOHO/MDI and SDO/HMI:** Space-based continuous coverage. MDI
  (1996–2011) provided the first routine full-disk LOS magnetograms at
  1-minute/96-minute cadence and 4-arcsec resolution; HMI (since 2010)
  improved this to 0.5-arcsec resolution and full Stokes vector
  measurements every 12 minutes (the 720-second vector series) and 45
  seconds for the 4096×4096-pixel filtergrams. HMI's vector pipeline
  resolves the azimuth ambiguity via minimum-energy and nonlinear
  optimization methods (MULTI-OBSERVATION SUPPORTED; Hoeksema et al.
  2014, *Solar Physics*).
- **Hinode/SP (Spectro-Polarimeter):** High-resolution (0.3 arcsec)
  full-Stokes vector magnetograms in Fe I 6301/6302 Å, sensitive to
  quiet-Sun internetwork fields, though coverage is limited to small
  fields of view rather than full disk (DIRECTLY OBSERVED; Lites et
  al. 2013).
- **Solar Orbiter/PHI and Parker Solar Probe/FIELDS:** PHI provides
  full-disk vector magnetograms from an off-ecliptic vantage point —
  crucial for measuring polar fields that Earth-based and L1 observers
  see only near the limb — while FIELDS measures the in-situ magnetic
  field and its turbulence near the Sun (DIRECTLY OBSERVED).

## 29. Large-scale field organization and transport

**Active longitude and hemispheric asymmetry:** Sunspot emergence is
not uniformly distributed in longitude or latitude. Active longitudes —
persistent preferred emergence corridors lasting several rotations —
are DIRECTLY OBSERVED, and hemispheric asymmetry in sunspot area and
polar field reversal timing is common (MULTI-OBSERVATION SUPPORTED).
Whether these patterns reflect deep-seated tachocline asymmetry or
near-surface flux transport remains contested (CONTESTED).

**Meridional circulation:** Poleward surface flow at ~10–20 m s⁻¹
takes magnetic flux from active latitudes to the poles over ~20 years,
building the polar fields that seed the next cycle's dynamo. Direct
measurements come from local correlation tracking of granules and
supergranules in MDI/HMI and GONG Doppler data, and from helioseismic
ring-diagram inversions (Hathaway et al.; MULTI-OBSERVATION SUPPORTED).
The flow is not uniform: it is faster at mid-latitudes and slower near
the equator and poles, and its speed may vary with cycle phase —
feedstock for flux-transport dynamo models (STRONGLY SUPPORTED
INCOMPLETE). Helioseismic measurements show the flow may reverse below
~50 Mm depth, though this result is debated (CONTESTED).

**Turbulent diffusion and flux transport:** Random walk of flux
elements by supergranular convection, plus systematic meridional flow
and differential rotation, transports the surface field. Surface
flux-transport (SFT) models solve the induction equation on the
photosphere with parameterized diffusion (η ~ 10¹²–10¹³ cm² s⁻¹),
meridional flow, and differential rotation, and successfully reproduce
the butterfly diagram, polar field reversal, and the statistical
properties of the cycle (MULTI-OBSERVATION SUPPORTED;
Wang, Sheeley & Nash 1991 and successors). The sensitivity of the
polar field — and hence cycle amplitude prediction — to the treatment
of flux transport is a key uncertainty (CONTESTED).

**Helicity and current helicity:** Active regions carry magnetic
helicity, which is conserved under reconnection and transport and is
therefore a potential cycle-memory tracer. Photospheric vector
magnetograms yield the relative helicity via the Berger–Field
formula, and the hemispheric sign rule (negative helicity in the
northern hemisphere, positive in the south — opposite to solar
internal convention) is well established (DIRECTLY OBSERVED;
MULTI-OBSERVATION SUPPORTED). Whether helicity accumulates over a
cycle and provides predictive information beyond polar fields is an
open question (PRELIMINARY).

## 30. Small-scale and turbulent magnetic fields

The quiet-Sun photosphere is threaded by a pervasive "turbulent"
magnetic field at scales below the resolution of most instruments.
Hinode/SP observations resolved kilogauss fields in intergranular
lanes and weaker horizontal fields in granules (Lites et al. 2008);
DKIST now resolves fields at 20–30 km scales in the photosphere.
The energy density of the small-scale field is comparable to or
exceeds that of the mean active-region field when integrated over
the surface — a key input for coronal heating models that invoke
nanoflares (MULTI-OBSERVATION SUPPORTED).

The horizontal internetwork field (B_h ~ 100 G, filling factor ~20–30%)
is observed to be predominantly horizontal in granules and vertical
in intergranular lanes, consistent with flux expulsion by convection
(THEORETICALLY DERIVED; DIRECTLY OBSERVED with Hinode/SP and
DKIST/ViSP). Its origin — local dynamo action vs. shredding of
larger-scale flux — is debated; local dynamo simulations reproduce
many observed properties (STRONGLY SUPPORTED INCOMPLETE), but
disentangling locally generated from advected flux requires
multi-epoch and multi-height measurements now becoming available.

## 31. Polar fields and their measurement challenges

The polar magnetic fields are among the weakest on the Sun (~1–10 G
in the radial component at minimum, reversing sign near cycle maximum)
but are dynamically crucial: they are the seed of the toroidal field
for the next cycle in most Babcock-Leighton dynamo models. Measuring
them is hard because Earth-based observers see the poles only near
the limb, where projection effects and LOS ambiguity are severe, and
where the Zeeman signal is diluted by the transverse-field geometry
(MULTI-OBSERVATION SUPPORTED; KNOWN LIMITATION).

Mitigations include:
- **Potential-field source-surface (PFSS) extrapolation** from synoptic
  maps, which infers polar field by assuming a current-free corona —
  useful but model-dependent (OBSERVATIONALLY INFERRED).
- **Center-to-limb variation fitting** of Stokes V signals near the
  pole, which constrains the radial field component (STRONGLY
  SUPPORTED INCOMPLETE).
- **Out-of-ecliptic observations:** Solar Orbiter's PHI and the
  planned Polarimeter for Solar-Landmark observations provide the
  first direct polar magnetograms (DIRECTLY OBSERVED for Solar
  Orbiter; the dedicated polar mission remains PRELIMINARY).
- **Seismic constraints:** Helioseismology provides an independent
  measure of the polar field via the effect of the Lorentz force on
  p-mode frequencies — used to estimate polar fields of order a few
  gauss (OBSERVATIONALLY INFERRED; STRONGLY SUPPORTED INCOMPLETE).

Polar field measurements from different instruments and methods show
discrepancies of a factor of ~2–3, which propagates directly into
uncertainty in cycle-amplitude predictions (CONTESTED).

## 32. Mission and instrument coverage summary

This section consolidates the magnetograph inventory relevant to
solar magnetic field science:

| Mission/instrument | Cadence | Resolution | Field of view | Diagnostics |
|--------------------|---------|------------|---------------|-------------|
| Wilcox Babcock | Daily | ~3 arcmin | Full disk | LOS photospheric |
| NSO/SOLIS VSM | Daily | ~1 arcsec | Full disk | Full vector, Fe I 6302 Å; He I 10830 Å |
| GONG | 1 min (Doppler), daily (mag) | ~2.5 arcsec | Full disk | LOS, H-alpha |
| SOHO/MDI | 96 min synoptic, 1 min high-cadence | 4 arcsec | Full disk | LOS |
| SDO/HMI | 45 s filtergram, 12 min vector | 0.5 arcsec | Full disk | LOS + vector Stokes IQUV |
| Hinode/SP | 30–60 s | 0.3 arcsec | FOV-limited | Full vector, Fe I 6301/6302 Å |
| DKIST/ViSP, Cryo-NIRSP, VTF | Seconds–minutes | 0.03–0.1 arcsec | FOV-limited | Vector, multi-line, He I 10830 Å |
| Solar Orbiter/PHI | Minutes | 1 arcsec (disk-integrated) | Full disk from any vantage | Vector Fe I 6173 Å |
| Parker Solar Probe/FIELDS | Continuous | In-situ | Point measurement | IMF vector, turbulence |
| Ulysses | Continuous | In-situ | Point measurement | IMF over full latitude range |

**Future:** The Daniel K. Inouye Solar Telescope's Diffraction-Limited
Near-Infrared Spectropolarimeter (DL-NIRSP) and Cryo-NIRSP will extend
vector magnetometry to the near-IR lines (Fe I 1564/1565 Å,
15648/15652 Å) where Zeeman sensitivity is higher and the scattering
polarization problem is mitigated by the weaker scattering polarization
in the near-IR (STRONGLY SUPPORTED INCOMPLETE). The proposed
Solar Polarimetric and Helioseismic Imager (SPHI) on Solar Orbiter's
successor concepts, and the possible dedicated solar polar mission
(SOLARIS concept), aim to resolve the polar field problem definitively
(PRELIMINARY).
## 24. Bibliography

### Books
- Stix, M., *The Sun: An Introduction* (Springer, 2nd ed. 2002).
- Priest, E., *Solar Magnetohydrodynamics* (Dordrecht, 1982).
- Schrijver, C. J. & Siscoe, G. L., *Heliophysics* (Cambridge, 2010).
- Charbonneau, P., "Dynamo models of the solar cycle," Living Rev.
  Sol. Phys. 7, 3 (2010).

### Review articles
- Charbonneau, P., "Dynamo models of the solar cycle," Living Rev.
  Sol. Phys. 7, 3 (2010).
- Schrijver, C. J., "A characteristic magnetic field pattern
  emerges in the Sun's coronal bright points," ApJ 220, 292 (1978).
- Parenti, S., "Vector magnetograms of the solar photosphere,"
  Living Rev. Sol. Phys. 11, 1 (2014).
- Wang, Y.-M., & Sheeley, N. R., Jr., "Understanding the Sun's
  magnetic cycle," ARA&A 31, 119 (1993).

### Original papers
- Hale, G. E., "On the probable existence of a magnetic field in
  sun-spots," ApJ 28, 315 (1908).
- Hale, G. E., "The magnetic polarity of sun-spots," ApJ 49, 153
  (1919).
- Babcock, H. W., "The topology of the sun's magnetic field, and the
  22-year cycle," ApJ 133, 572 (1961).
- Parker, E. N., "Hydromagnetic dynamo models," ApJ 122, 293 (1955).
- Leighton, R. B., "Transport of magnetic fields on the sun," ApJ
  140, 1547 (1964).
- Wang, Y.-M., & Sheeley, N. R., Jr., "Understanding the sun's
  magnetic cycle," ApJ 375, 761 (1991).
- Charbonneau, P., "Solar dynamo modeling: an update," Space Sci.
  Rev. 94, 237 (2000).
- Dikpati, M., & Charbonneau, P., "A Babcock-Leighton flux transport
  dynamo model with solar-like differential rotation and meridional
  circulation," ApJ 518, 508 (1999).

### Mission documents / data releases
- SDO/HMI data via JSOC.
- SOHO/MDI data archive.
- Hinode/SOT data via JAXA/NAOJ.
- Solar Orbiter/PHI data via ESA.
- Parker Solar Probe/FIELDS data via NASA.

### Web resources
- Living Reviews in Solar Physics; NSO DKIST science pages;
  GONG magnetogram archive.

## 24. Glossary

- **Dynamo**: mechanism generating magnetic field from fluid motion.
- **α-Ω dynamo**: dynamo with α effect (helical turbulence) and Ω
  effect (differential rotation).
- **Babcock-Leighton mechanism**: surface flux transport dynamo.
- **Flux emergence**: rise of magnetic flux tubes to surface.
- **Magnetogram**: map of photospheric magnetic field.
- **Flux freezing**: magnetic field lines frozen into plasma.
- **Alfvén speed**: v_A = B/√(μ₀ρ); speed of Alfvén waves.
- **Magnetic Reynolds number**: R_m = UL/η; ratio of advection to
  diffusion.
- **Tachocline**: shear layer at ~0.71 R⊙; dynamo site.
- **Vector magnetogram**: measures field strength and direction.
- **Force-free field**: ∇×B = αB; coronal field approximation.

## 25. Equation and symbol index

- ∂B/∂t = ∇×(v×B) + η∇²B — induction equation
- ∂B_φ/∂t = ... — dynamo equation (toroidal)
- ∂B_p/∂t = αB_φ − η∇²B_p — dynamo equation (poloidal)
- u_B = B²/(2μ₀) — magnetic energy density
- v_A = B/√(μ₀ρ) — Alfvén speed
- R_m = UL/η — magnetic Reynolds number
- dΦ/dt ~ Bv_rise A — flux emergence rate

Symbols: B (magnetic field, T), v (velocity, m s⁻¹), η (magnetic
diffusivity, m² s⁻¹), α (α effect), Ω (rotation rate), μ₀
(permeability), ρ (density), R_m (magnetic Reynolds number),
Φ (magnetic flux).

## 26. Suggested further study

- Stix (2002) for general solar physics.
- Priest (1982) for MHD.
- Charbonneau (2010) for dynamo review.
- Schrijver & Siscoe (2010) for heliophysics.
- Parenti (2014) for vector magnetograms.

