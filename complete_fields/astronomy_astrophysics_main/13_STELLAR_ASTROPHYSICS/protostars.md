---
domain_id: AA-13-209
title: Protostars
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-stellar
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/13_STELLAR_ASTROPHYSICS/protostars.md
document_type: document
last_reviewed: 2026-11-24
---

# Protostars

## Abstract

Protostars are the youngest stellar objects — stars in the process of
formation, still accreting mass from their parental envelopes and
disks, not yet burning hydrogen steadily. They span the embedded Class
0 and Class I phases, with bolometric luminosities dominated by
accretion rather than nuclear burning. This treatise details the
physical structure of protostars (central embryo, infalling envelope,
circumstellar disk, outflow cavity), the accretion process (disk
formation, magnetospheric accretion, episodic outbursts), the
observational signatures across the spectrum (sub-mm dust continuum,
molecular lines, masers, mid-IR), the evolution from Class 0 to
pre-main-sequence star, and the connection to stellar masses and
multiplicity. Protostars are the link between molecular cloud cores
and young stellar objects.

**Keywords:** Class 0/I protostars, accretion disks, envelopes,
molecular outflows, episodic accretion, FU Orionis, EXor, Herbig-Haro,
mass accretion rate, protostellar evolution

## 1. Definition and Scope

A protostar is a young stellar object still assembling its mass:
central density high enough to have formed a hydrostatic core (the
"first core" / "second core"), but not yet hot enough for sustained
hydrogen burning. Protostars are deeply embedded in their parental
envelopes (A_V ≫ 10 mag), so they are observed mainly at infrared,
sub-millimeter, and radio wavelengths. [DIRECTLY OBSERVED] They evolve from Class 0
(most mass still in envelope, age ~10⁴ yr) through Class I (envelope
partially dispersed, age ~10⁵ yr) to the pre-main-sequence (Class II /
T Tauri) stage. This treatise covers the embedded phases (Class 0 and I)
and the transition to optically visible young stars.

## 2. Historical Origins

- **1950s–1960s** — Herbig–Haro objects identified as shock-excited
  nebulosities; Ambartsumian proposed T Tauri stars as young objects.
- **1970s** — Lada, Wilking, and Myers classified embedded sources by
  IR spectral index; identified Class I and II objects.
- **1980s** — André, Ward-Thompson, and Barsony (1993) introduced the
  Class 0/I/II/III scheme based on SED slope; sub-mm surveys found
  Class 0 sources.
- **1990s–2000s** — Millimeter interferometry resolved disks and
  envelopes; CO outflows mapped; the "luminosity problem" (protostars
  are less luminous than steady-accretion models predict) was
  recognized.
- **2010s–present** — ALMA imaged disks and outflows at au scales;
  JWST probed embedded regions; episodic accretion (FU Ori, EXors)
  recognized as a major process.

## 3. Development of Understanding

The protostar concept evolved from "a young star with a disk" to a
complex system with four components: central protostar (hydrostatic
core), infalling envelope (remnant of the parent core), circumstellar
disk (angular momentum reservoir), and bipolar outflow/cavity. Key
developments:

- Recognition that accretion is episodic, not steady — explaining the
  luminosity problem and chemical signatures (e.g., crystalline silicates
  requiring high past temperatures).
- Disk formation during the embedded phase, with magnetic braking and
  outflows removing angular momentum.
- Multiplicity common even at the protostellar stage.
- Massive protostars follow similar physics but with higher accretion
  rates and shorter timescales.

## 4. Fundamental Physical Principles

- **Gravitational collapse and accretion** — mass flows from envelope
  to disk to star.
- **Angular momentum conservation** — infalling gas forms a disk;
  magnetic braking and outflows remove angular momentum.
- **Radiative transfer** — dust and gas opacity make protostars
  invisible optically; emission peaks in FIR/sub-mm.
- **MHD** — magnetic fields thread the core, launch outflows via
  magnetocentrifugal mechanism, and truncate disks via magnetospheric
  accretion.
- **Thermodynamics** — accretion luminosity L_acc = GMṀ/R dominates
  over nuclear burning during formation.
- **Episodic accretion** — disk instabilities and magnetic reconnection
  cause bursts.

## 5. Mathematical Foundations

### 5.1 Accretion Luminosity

The dominant energy source of a protostar is accretion:

$$L_{acc} = \frac{G M_* \dot{M}}{R_*}$$

where M_* is the protostellar mass, Ṁ the mass accretion rate, and R_*
the stellar radius. For M_* = 0.5 M☉, Ṁ = 10⁻⁶ M☉/yr, R_* = 3 R☉:

L_acc ≈ (6.67e-11 × 1e30 × 6.3e13) / (2e9) ≈ 2.1e33 W ≈ 5,500 L☉.

This dwarfs the protostar's internal luminosity, explaining why
protostars are "accretion-powered".

### 5.2 Free-Fall and Collapse Timescale

The envelope collapses on its local free-fall time:

$$t_{ff} = \sqrt{\frac{3\pi}{32G\rho}}$$

For a dense core (n ~ 10⁵ cm⁻³, ρ ~ 4e-16 kg/m³), t_ff ≈ 1e5 yr —
the characteristic Class 0 timescale. [THEORETICALLY DERIVED]

### 5.3 Disk Accretion (viscous)

Mass accretes through the disk via viscous torques. The accretion rate
through a steady disk is related to the surface density Σ and
viscosity ν:

$$\dot{M} = 3\pi \nu \Sigma$$

for a steady α-disk (Shakura–Sunyaev), ν = αc_sH. Observed accretion
rates in Class I sources are ~10⁻⁷–10⁻⁶ M☉/yr. [DIRECTLY OBSERVED]

### 5.4 Outflow Momentum and Energy

The momentum flux in bipolar outflows is observed to be comparable to
the accretion momentum flux, suggesting outflows remove a significant
fraction of the accreted angular momentum and mass. The mechanical
luminosity L_mech ≈ ½Ṁ_out v_out² is typically ~1–10% of L_acc.
[MULTI-OBSERVATION SUPPORTED]

### 5.5 Protostellar Evolution Timescale

The time to accrete a star of mass M_* at rate Ṁ is:

t_acc = M_*/Ṁ ≈ 1 M☉ / 10⁻⁶ M☉/yr ≈ 1 Myr

— matching the observed duration of the embedded phase and the lifetime
of circumstellar disks.

## 6. Physical Mechanisms

### 6.1 Collapse Sequence

1. **Prestellar core** — gravitationally bound, cold (~10 K), dense
   (n ~ 10⁴–10⁶ cm⁻³), magnetically supported or supercritical.
2. **First core (FHSC)** — when density reaches ~10¹⁰–10¹¹ cm⁻³, H₂
   dissociation absorbs collapse energy, forming a pressure-supported
   first core (~few au, ~few thousand years).
3. **Second core / protostar** — at ~10¹⁶–10¹⁷ cm⁻³, H₂ fully
   dissociates and the second collapse produces a hydrostatic protostar
   (~few R☉). This is the Class 0 object.
4. **Main accretion** — the protostar accretes through the disk while
   the envelope is dispersed by outflows and radiation.

### 6.2 Disk Formation

Infalling gas with angular momentum forms a centrifugal disk at the
radius where rotational support balances gravity:

$$R_{disk} \approx \frac{j^2}{GM_*}$$

For typical core angular momenta (j ~ 10²¹ cm²/s for ~0.1 pc cores at
~1 km/s), R_disk ~ hundreds to thousands of au for young protostars,
shrinking as mass grows. Disks are initially massive and may be
self-gravitating. [THEORETICALLY DERIVED]

### 6.3 Magnetospheric Accretion

Classical T Tauri stars and many protostars have strong magnetic fields
(0.5–3 kG) that truncate the disk at the Alfvén radius: [OBSERVATIONALLY INFERRED]

$$R_A \approx \left(\frac{B^2 R_*^6}{2\dot{M}\sqrt{GM_*}}\right)^{2/7}$$

Gas flows along field lines from the disk truncation radius to the
stellar surface, creating hot accretion spots and emission-line
variability (CTTS). The boundary layer or magnetosphere mediates the
final accretion.

### 6.4 Episodic Accretion

- **FU Orionis outbursts** — accretion rate jumps from ~10⁻⁷ to
  ~10⁻⁴ M☉/yr for decades–centuries; luminosity increases by ~100×;
  likely caused by disk thermal/viscous instability or envelope
  instabilities.
- **EX Lupi-type outbursts** — shorter (months–years), lower amplitude
  events.
- **Episodicity solves the luminosity problem** — most accretion occurs
  in bursts, so time-averaged luminosity is lower than steady-state
  predictions.
- Evidence: crystalline silicates (require T > ~1000 K), chemical
  signatures of past heating, and observed outbursts.

### 6.5 Outflows and Jets

- **Bipolar jets** — collimated, high-velocity (~100–500 km/s) flows
  launched magnetocentrifugally from the disk or star–disk interface.
  [DIRECTLY OBSERVED; THEORETICALLY DERIVED]
- **Wide-angle winds** — slower, less collimated outflows.
- **Herbig–Haro objects** — shock-excited knots where jets impact the
  ambient medium; HH objects trace jet history.
- **Momentum conservation** — outflows carry away angular momentum,
  allowing continued accretion; they also disperse the envelope,
  ending the embedded phase.
- **Cavities** — outflows clear bipolar cavities in the envelope,
  reducing extinction along the poles and making edge-on vs. pole-on
  sources appear very different.

### 6.6 Multiplicity

Most stars form in binaries or higher-order multiples. Protostellar
multiples form by disk fragmentation, turbulent fragmentation of the
core, or capture during cluster formation. The multiplicity fraction is
high (~50–70% for solar-type stars) and may be higher in dense clusters.
[MULTI-OBSERVATION SUPPORTED]

## 7. Classification Systems

### 7.1 Spectral Energy Distribution (SED) Classes

Based on the slope of the SED from near-IR to sub-mm (André et al. 1993;
Lada & Wilking 1984):

| Class | α_IR = dlog(λF_λ)/dlogλ | Envelope mass | Age |
|-------|----------------------|---------------|-----|
| 0 | > 0.3 | M_env > M_* | ~10⁴ yr |
| I | 0.3 > α > −0.3 | M_env ~ M_* | ~10⁵ yr |
| II (flat) | −0.3 > α > −1.6 | disk-dominated | ~10⁶ yr |
| III | α < −1.6 | photosphere | ~10⁷ yr |

Class 0 sources are the youngest, still dominated by the infalling
envelope; Class I have a central protostar + disk + envelope; Class II
are classical T Tauri stars with disks; Class III are weak-line T Tauri
stars with little disk.

### 7.2 Bolometric Temperature / Luminosity

Alternative classification uses bolometric temperature (T_bol) and
luminosity (L_bol), which better track evolutionary state for embedded
sources. T_bol increases as the envelope disperses and the central
object is revealed.

### 7.3 Outburst Types

- **FU Orionis** — large, long-duration accretion bursts.
- **EX Lupi (EXor)** — smaller, recurrent bursts.
- **MNors** — "intermediate" objects.

## 8. Observational Evidence

- **Sub-mm dust continuum** — traces envelope mass and temperature;
  ALMA resolves structure at au scales.
- **Molecular lines** — CO, HCO⁺, N₂H⁺, NH₃ trace density, temperature,
  velocity, and chemistry; infall signatures (inverse P-Cygni) confirm
  collapse. [DIRECTLY OBSERVED]
- **Masers** — H₂O, CH₃OH, OH masers pinpoint the youngest objects and
  trace outflows.
- **Mid/far-IR** — Spitzer, Herschel, JWST detect embedded sources;
  SEDs classify them.
- **Optical/NIR** — scattered light, jets, HH objects; polarimetric
  imaging reveals cavities and disks.
- **Radio continuum** — thermal emission from ionized jets and winds.
- **Variability** — accretion bursts, extinction changes, rotation.

## 9. Experimental Methods and Instrumentation

- **ALMA** — highest-resolution imaging of disks, envelopes, outflows;
  molecular line diagnostics.
- **JWST** — mid-IR spectroscopy and imaging of embedded sources.
- **Herschel/Spitzer** — far-IR photometry and spectroscopy.
- **IRAM/JCMT/APEX** — single-dish mm/sub-mm surveys.
- **VLT/Keck/Gemini** — NIR spectroscopy and adaptive-optics imaging.
- **Sub-mm interferometers** — SMA, NOEMA, ATCA.
- **Polarimetry** — reveals magnetic field morphology via dust
  polarization.
- **Numerical simulations** — FLASH, AREPO, Athena++, ORION, RAMSES
  model collapse, disks, outflows, episodic accretion.

## 10. Theoretical Models

- **Inside-out collapse** (Shu 1977) — singular isothermal sphere
  collapses from inside out; early models, now refined with rotation,
  magnetic fields, and turbulence.
- **Turbulent core models** — cores form at turbulent stagnation points;
  collapse is non-spherical.
- **Disk+envelope models** — combined infalling envelope + viscous disk
  + outflow; used to fit SEDs and line profiles.
- **Episodic accretion models** — disk instabilities (MRI, gravitational
  instability) or envelope instabilities produce bursts.
- **MHD simulations** — launch jets via magnetocentrifugal mechanism;
  magnetic braking regulates angular momentum.
- **Radiation-hydrodynamic models** — include protostellar luminosity
  and feedback; predict episodic accretion and luminosity spread.

## 11. Important Discoveries

- **Class 0/I/II/III classification** — André et al. (1993).
- **The luminosity problem** — observed protostellar luminosities are
  lower than steady-accretion predictions (Kenyon et al. 1990).
- **Episodic accretion** — FU Orionis objects (Herbig 1977); EXors;
  chemical signatures of past heating.
- **Disk formation during embedded phase** — ALMA images of Class 0/I
  disks.
- **Outflow launching mechanism** — magnetocentrifugal (Blandford &
  Payne 1982); X-winds and disk winds.
- **First hydrostatic core** — theoretical prediction confirmed by
  observations of very young sources (e.g., L1451-mm, B335-mm).
- **Multiplicity at birth** — ALMA resolves protostellar multiples.
- **Chemical complexity** — hot corinos, complex organic molecules in
  envelopes and disks.

## 12. Major Scientific Contributors

C.J. Lada, P.C. Myers, P. André, T. Montmerle (embedded sources);
F.H. Shu (collapse theory); C.F. McKee & E.C. Ostriker (reviews);
M.R. Krumholz (theory/simulations); A. Karska, E. Furlan, N. Evans
(observations); M. Dunham, Z. Zhang, J. Tobin (ALMA protostar surveys);
S. Inutsuka, T. Machida (MHD simulations); E. Vorobyov (episodic
accretion); S.T. Megeath (Spitzer surveys).

## 13. Important Objects and Systems

- **L1527 IRS** — nearby Class 0/I protostar with a prominent edge-on
  disk and outflow; benchmark for disk/envelope models.
- **B335** — isolated Class 0 source with infall signature and jet.
- **HH 212** — beautiful bipolar jet from a Class 0 source.
- **IRAS 16293-2422** — nearby Class I binary protostar, rich chemistry.
- **HL Tau** — Class I/II star with a ringed protoplanetary disk.
- **FU Orionis, V1057 Cyg, V1515 Cyg** — prototype outburst sources.
- **EX Lupi** — prototype EXor.
- **Orion BN/KL** — massive protostellar outflow (the "Orion fingers").
- **NGC 1333 IRAS 4A/4B** — multiple protostellar systems.

## 14. Representative Case Studies

1. **L1527** — edge-on disk/envelope system; scattered-light images
   show a dark lane (disk) with bipolar cavities; ALMA resolves the
   disk and outflow; a textbook protostar.
2. **B335** — nearly spherical collapse with a jet; ALMA shows infall
   motions; illustrates inside-out collapse modified by rotation.
3. **FU Orionis outbursts** — historical (1936–37) and recent
   (V1057 Cyg 1969, V1515 Cyg 1970, Gaia 17bpi 2018) events; spectral
   evolution from M-type to F/G-type supergiant-like as the photosphere
   heats.
4. **HH 212** — ALMA images of a rotating disk and collimated jet;
   shows jet launching and disk–jet connection.

## 15. Current Research

- ALMA surveys of embedded protostars (e.g., the "eDisk" and "ALMA
  Protostellar Survey" programs).
- JWST spectroscopy of ices, complex organics, and disk chemistry.
- Magnetic field morphology in cores and disks (ALMA polarization).
- Episodic accretion rates and statistics.
- Multiplicity at the earliest stages.
- Massive protostars — formation mechanism, outflows, disks.
- The transition from protostar to pre-main-sequence star.

## 16. Competing Theories

- **Episodic accretion mechanisms** — disk thermal instability vs.
  gravitational instability vs. envelope-driven bursts.
- **Jet launching** — X-wind (star–disk interface) vs. disk wind
  (magnetocentrifugal from disk).
- **Disk formation** — magnetic braking vs. non-ideal MHD vs.
  turbulent angular momentum transport.
- **Multiplicity origin** — disk fragmentation vs. turbulent
  fragmentation vs. capture.
- **Massive star formation** — disk accretion vs. stellar mergers.

## 17. Uncertainties and Limitations

- Protostellar masses and ages are uncertain due to unknown inclination,
  extinction, and accretion history.
- The luminosity problem's full resolution is debated (episodic accretion
  is strongly supported but quantitative details vary) [STRONGLY SUPPORTED INCOMPLETE].
- Disk masses and disk-to-star mass ratios are uncertain (dust opacity,
  optical depth).
- Magnetic field strengths are poorly constrained (only upper limits
  and indirect tracers).
- The role of multiplicity in accretion and outflow is complex.
- Very young sources (Class 0) are hard to resolve due to high optical
  depth.

## 18. Unsolved Problems

- What triggers episodic accretion bursts, and how often do they occur?
- How do disks form and survive the earliest embedded phase given
  magnetic braking?
- What sets the final stellar mass — disk dispersal, outflow feedback,
  or envelope exhaustion?
- How do jets/winds couple to the disk and star, and what launches
  them?
- The origin of the initial mass function at the protostellar stage.
- The formation mechanism of massive stars.
- Chemical evolution during collapse — when and where do complex
  organics form?

## 19. Interdisciplinary Relationships

Connects to ISM physics (16), star formation theory (17, 208), disk and
planet formation (12, 10), stellar evolution (14), MHD and plasma
physics, radiative transfer, and astrochemistry (26). Protostars are
also the sites where the chemical inventory of planetary systems is
established.

## 20. Future Research Directions

JWST deep spectroscopy of embedded sources; ALMA large programs on
disk properties and magnetic fields; next-generation simulations with
full MHD, radiation, and episodic accretion; high-resolution studies of
outburst mechanisms; links to planet formation signatures in disks.

## 21. Comprehensive Synthesis

Protostars are the embedded, accretion-powered phase of star formation:
a central hydrostatic core grows by accreting through a disk while an
envelope feeds the disk and a bipolar outflow disperses it. Accretion
is episodic, solving the luminosity problem and producing chemical
signatures of past heating. Disks form early and are sites of planet
formation. Multiplicity is common. The transition from Class 0 to
Class II marks the dispersal of the envelope and the emergence of an
optically visible young star. ALMA and JWST are transforming our
understanding of these youngest objects.

## 22. Bibliography

**Books**
- Stahler, S. & Palla, F. (2004), *The Formation of Stars*, Wiley.
  [VERIFIED]
- Shu, F.H. (1992), *The Physics of Astrophysics, Vol. II: Gas Dynamics*.
- Andre, P., Montmerle, T., Feigelson, E.D. (eds., 2000), *Protostars
  and Planets IV* (PPIV), Univ. of Arizona Press.
- Reipurth, B., Jewitt, D., Keil, K. (eds., 2007), *Protostars and
  Planets V* (PPV), Univ. of Arizona Press.

**Review articles**
- Evans, N.J. et al. (2009), "The Spitzer c2d Legacy Survey of Star
  Formation", ApJS 181, 321. [VERIFIED]
- Dunham, M.M. et al. (2014), "The evolution of protostars: insights
  from surveys", in PPVI.
- Tobin, J.J. et al. (2016), "The VLA Nascent Disk and Multiplicity
  Survey", ApJ 818, 73.
- Karska, A. et al. (2018), "Molecular line emission from young
  stellar objects", A&A 617, A9.
- Hennebelle, P. & Inutsuka, S.-i. (2019), "The role of magnetic fields
  in star formation", Science 366, 990.

**Original papers**
- Shu, F.H. (1977), "Self-similar collapse of isothermal spheres",
  ApJ 214, 488.
- André, P., Ward-Thompson, D., Barsony, M. (1993), "Submillimeter
  continuum observations of ρ Ophiuchus protostellar objects", ApJ 406,
  122.
- Lada, C.J. (1987), "Star formation: from OB associations to
  protostars", in *Star Forming Regions*, IAU Symp. 115.
- Herbig, G.H. (1977), "Eruptive phenomena in early stellar evolution",
  ApJ 217, 693.
- Kenyon, S.J., Hartmann, L.W., Strom, K.M., Strom, S.E. (1990),
  "The structure and evolution of young stellar objects", AJ 99, 869.
- Blandford, R.D. & Payne, D.G. (1982), "Hydromagnetic flows from
  accretion disks and the production of radio jets", MNRAS 199, 883.
- Hartmann, L. (2008), "Accretion processes in star formation", Phys.
  Rep. 458, 1. [VERIFIED review]

**Catalogues/data**
- c2d (Spitzer), Gould Belt surveys, ALMA archive, JCMT survey data.

## 23. Glossary

- **Class 0/I/II/III**: evolutionary classes by SED slope.
- **Protostar**: young object still accreting, not yet on MS.
- **Envelope**: infalling remnant of parent core.
- **Circumstellar disk**: rotationally supported disk around protostar.
- **First/second hydrostatic core (FHSC/SHSC)**: transient pressure-
  supported stages during collapse.
- **FU Orionis outburst**: large episodic accretion event.
- **EXor**: smaller recurrent outburst.
- **Herbig–Haro object**: shock-excited jet knot.
- **Hot corino**: warm inner envelope rich in complex organics.
- **T Tauri star**: pre-main-sequence star with disk/accretion.
- **SED class**: classification by infrared spectral index.
- **Bolometric luminosity**: total luminosity integrated over spectrum.
- **Accretion luminosity**: L_acc = GMṀ/R.
- **Magnetospheric accretion**: accretion channeled by stellar magnetic
  field.
- **Jet/outflow**: bipolar mass ejection from protostar.

## 24. Equation and Symbol Index

- L_acc = GM_*Ṁ/R_* — accretion luminosity
- t_ff = √(3π/32Gρ) — free-fall time
- Ṁ = 3πνΣ — steady disk accretion rate
- R_A ≈ (B²R_*⁶/2Ṁ√(GM_*))^{2/7} — Alfvén radius (approximate)
- R_disk ≈ j²/GM_* — centrifugal disk radius
- L_mech ≈ ½Ṁ_out v_out² — mechanical luminosity
- t_acc = M_*/Ṁ — accretion timescale
- α_IR = dlog(λF_λ)/dlogλ — SED class index

Symbols: M_* (kg or M☉), Ṁ (M☉/yr), R_* (R☉), L (W or L☉), ρ (kg/m³),
j (cm²/s), B (G or T), ν (m²/s), Σ (kg/m²), α (dimensionless),
v_out (km/s), t (yr), α_IR (dimensionless).

## 25. Suggested Further Study

1. Derive the accretion luminosity and compare to observed protostellar
   luminosities.
2. Read Stahler & Palla chapters on accretion and disks.
3. Analyze ALMA data of a nearby protostar (e.g., from the ALMA
   archive).
4. Study episodic accretion literature (Vorobyov; Audard et al. 2014).
5. Explore the link to planet formation (Dept 12).
