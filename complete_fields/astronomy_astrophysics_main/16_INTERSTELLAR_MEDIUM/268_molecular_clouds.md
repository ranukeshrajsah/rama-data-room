---
domain_id: AA-16-268
title: Molecular Clouds — Structure, Physics, and Star Formation Sites
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-ism
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED, OBSERVATIONALLY INFERRED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/16_INTERSTELLAR_MEDIUM/268_molecular_clouds.md
document_type: document
last_reviewed: 2026-11-24
---

# Molecular Clouds — Structure, Physics, and Star Formation Sites

## Abstract

Molecular clouds are the cold, dense, self-gravitating regions of the
interstellar medium where hydrogen exists predominantly as H2 and where
virtually all star formation in galaxies occurs. This treatise examines
the physical properties, internal structure, chemical composition,
dynamics, and evolution of molecular clouds, from diffuse translucent
clouds to dense cores and giant molecular complexes. It covers the
observational tracers used to probe them, the physical processes —
turbulence, gravity, magnetic fields, radiative feedback — that govern
their structure, and their role as the birthplaces of stars and planets.

## Keywords

molecular clouds; H2; CO; dense cores; prestellar cores; turbulence;
Jeans mass; magnetic fields; star formation; filaments; clumps;
photodissociation regions; column density; Larson's relations

## 1. Definition and Scope

A molecular cloud is a region of the ISM where hydrogen is predominantly
in molecular form (H2) and the gas is cold (T ≈ 10–30 K) and dense
(n_H2 ≈ 10^2–10^7 cm^-3). Molecular clouds range from small, quiescent
dark clouds (~1 pc, a few hundred solar masses) to giant molecular cloud
complexes (GMCs; tens to hundreds of parsecs, up to ~10^6 M_sun).

This treatise covers individual molecular clouds and their substructure
(cores, clumps, filaments); GMCs as a distinct population are treated in
domain 269; the star formation process within them is treated in domain 17
(Star Formation). The chemical composition is detailed in domains 274–275.

## 2. Historical Origins

- **1930s**: Trumpler's "dark nebulae" catalogued as regions of
  obscuration; Barnard's catalog of dark nebulae (Barnard 1919) listed
  the dark patches.
- **1950s–60s**: radio and optical studies suggested molecular hydrogen
  in dense clouds; the difficulty of detecting H2 directly led to the
  search for tracer molecules.
- **1970**: Wilson, Jefferys & Penzias detected CO J=1–0 in Orion —
  the breakthrough that made molecular clouds observable. CO quickly
  became the standard tracer.
- **1970s–80s**: extensive CO surveys mapped Galactic molecular clouds;
  NH3, CS, HCN, and other molecules probed denser gas; far-IR and
  sub-mm continuum began mapping dust and column density.
- **1990s–2000s**: near-IR extinction mapping and dust continuum
  (ISO, Spitzer, Herschel) revealed cloud structure independent of CO;
  the "dark gas" problem emerged — molecular gas not traced by CO.
- **2000s–present**: Herschel's Gould Belt survey showed that molecular
  clouds are dominated by filamentary structure; ALMA resolves cores
  and disks at ~100 AU scales; JWST probes embedded sources.

## 3. Physical Properties

### 3.1 Bulk properties

Typical molecular cloud parameters (solar neighborhood):

- Size: L ≈ 1–100 pc (individual clouds ~1–10 pc; complexes larger)
- Mass: M ≈ 10^2–10^6 M_sun
- Mean density: n_H2 ≈ 10^2–10^4 cm^-3 (volume-averaged)
- Column density: N(H2) ≈ 10^21–10^24 cm^-2; visual extinction A_V ≈ 1–50 mag
- Temperature: T ≈ 10–20 K in dense interiors; 20–50 K in diffuse
  envelopes and PDR surfaces
- Velocity dispersion: σ_v ≈ 0.5–5 km s^-1, supersonic (Mach ~5–20)

These are characteristic ranges, not single values; properties vary
environmentally [MULTI-OBSERVATION SUPPORTED].

### 3.2 Composition

By mass, molecular clouds are ~70% H2, ~28% He, ~2% metals. The H2 is
invisible in cold gas; CO traces it with X(CO) = N(CO)/N(H2) ≈ 10^-4.
Hundreds of molecules have been detected, including CO, 13CO, C18O,
CS, NH3, HCN, HCO+, N2H+, H2O, CH3OH, CH3CN, and complex organics
(domains 274–275). Dust constitutes ~1% of the mass and dominates
extinction and cooling.

### 3.3 Internal structure

Molecular clouds are hierarchically structured:

- **Filaments**: elongated, often ~0.1 pc wide, tens of parsecs long;
  the dominant structural element. Herschel showed most cloud mass is in
  filaments [DIRECTLY OBSERVED].
- **Clumps**: dense knots within filaments, ~0.1–1 pc, masses ~1–100 M_sun.
- **Cores**: the densest, ~0.01–0.1 pc, ~0.1–10 M_sun; prestellar cores
  are the direct progenitors of individual stars or small multiples.
- **Sheets and bubbles**: feedback from H II regions and winds creates
  shells and cavities.

## 4. Observational Tracers

### 4.1 Molecular lines

- **CO rotational lines**: J=1–0 (115 GHz) traces bulk molecular gas;
  J=2–1 (230 GHz) and higher-J trace warmer/denser gas. Isotopologues
  13CO and C18O probe optically thinner, denser layers.
- **Dense gas tracers**: HCN, HCO+, CS, N2H+ have higher critical
  densities (n_crit ~ 10^4–10^6 cm^-3) and trace dense cores.
- **Deuterated species**: N2D+, DCO+, D2CO enhance in cold gas;
  trace deuteration and evolutionary state.
- **Complex molecules**: CH3OH, CH3CN, CH3CCH, and organics probe hot
  cores and chemistry.

### 4.2 Dust continuum and extinction

- **Thermal dust emission**: far-IR/sub-mm continuum (Herschel, Planck,
  ground-based arrays) traces column density at high A_V where CO may be
  depleted or photodissociated.
- **Extinction mapping**: near-IR extinction of background stars
  (2MASS, VISTA, Gaia) maps cloud structure.
- **Scattered light**: optical/NIR scattered light reveals cloud surfaces.

### 4.3 Line emission as a thermometer and barometer

- **CO line ratios**: J=2–1/1–0, 3–2/1–0 constrain temperature and
  density (with radiative transfer models).
- **NH3 inversion transitions**: kinetic temperature in dense gas.
- **Dust spectral energy distribution**: dust temperature T_d ≈ 10–20 K.

## 5. Dynamics: Turbulence, Gravity, and Magnetic Fields

### 5.1 Supersonic turbulence

Molecular cloud linewidths greatly exceed thermal widths. The
velocity dispersion follows Larson's relations:

σ_v ≈ 1.1 km s^-1 (L/pc)^0.38   [EMPIRICAL relation, Larson 1981]

and the column density-size relation N ∝ L^~0.7–1. These relations hold
over ~4 orders of magnitude in scale, suggesting a scale-free turbulent
cascade [MULTI-OBSERVATION SUPPORTED]. Turbulence provides support
against collapse on large scales but promotes fragmentation.

### 5.2 Jeans fragmentation

The Jeans length λ_J = c_s sqrt(π/(G ρ)) and Jeans mass
M_J = (π^(5/2)/6) c_s³/(G^(3/2) ρ^(1/2)) set the scale of gravitational
fragmentation. For T = 15 K, n = 10^4 cm^-3: c_s ≈ 0.2 km s^-1,
M_J ≈ 1 M_sun. At lower densities, M_J is larger. Real clouds fragment
hierarchically, with turbulence and magnetic fields modifying the
simple Jeans picture [THEORETICALLY DERIVED; MULTI-OBSERVATION
SUPPORTED].

### 5.3 Magnetic fields

Molecular clouds are magnetized; the field is observed via dust
polarization (aligned grains) and Zeeman splitting of molecular lines
(OH, CN). Typical field strengths are ~10–100 µG, with the mass-to-
flux ratio often near or below critical — implying magnetic fields are
dynamically important but not dominant everywhere [DIRECTLY OBSERVED;
MULTI-OBSERVATION SUPPORTED].

### 5.4 Virial equilibrium

The virial theorem relates kinetic, gravitational, and magnetic energies.
Many clouds are approximately virialized (2K + M ≈ 0), but with large
scatter; star-forming regions are often super-virial or collapsing
[OBSERVATIONALLY INFERRED]. The "virial parameter" α_vir = 5σ²R/(GM)
is ~1–3 for typical clouds [EMPIRICAL].

## 6. Chemistry Within Clouds

The cold, shielded interiors of molecular clouds host a rich chemistry:

- **Gas-phase ion-molecule reactions**: initiated by cosmic-ray
  ionization producing H3+, which drives a network producing CO, HCO+,
  N2H+, and many others.
- **Grain-surface chemistry**: H2 formation and hydrogenation of CO,
  N, O, C to produce H2O, CH3OH, NH3, CH4 ices; these desorb or
  react to form complex organics.
- **Deuterium fractionation**: at T < 30 K, deuterated species are
  enhanced by orders of magnitude over the cosmic D/H ratio.
- **Freeze-out**: at densities ≳ 10^4–10^5 cm^-3 and T ~ 10 K, molecules
  (including CO) freeze onto grains, depleting gas-phase abundances.
- **Complex organics**: glycine (tentative), glycolaldehyde, ethyl
  formate, acetic acid, and many others detected in hot cores and
  star-forming regions (domains 274–275).
- **PAHs**: ubiquitous in cloud surfaces and throughout the ISM;
  produce the mid-IR emission features and contribute to heating.
- **Fullerenes**: C60 and C70 detected in some planetary nebulae and
  possibly the ISM [DIRECTLY OBSERVED in PNe; ISM detection PRELIMINARY].

The chemical inventory is a powerful diagnostic of physical conditions:
molecular abundances depend on temperature, density, radiation field,
cosmic-ray ionization rate, and evolutionary stage. Chemical models
(e.g., UMIST, KIDA databases) track hundreds of species through gas-phase
and grain-surface networks [MULTI-OBSERVATION SUPPORTED].

## 7. Cloud Evolution and Lifecycle

- **Formation**: clouds form from the assembly of atomic gas, possibly
  via colliding flows, spiral-arm compression, or gravitational
  instabilities in the disk [CONTESTED mechanism].
- **Turbulent support and decay**: turbulence decays on a crossing time
  (~10^6 yr), requiring continuous driving (see below) or collapse.
- **Star formation feedback**: once stars form, their radiation, winds,
  and eventual supernovae disrupt the cloud, dispersing it in ~10^7 yr
  [MULTI-OBSERVATION SUPPORTED].
- **Recycling**: cloud material returns to the diffuse ISM, enriched in
  heavy elements and dust.

### 7.1 What drives the turbulence?

Candidate drivers: (a) large-scale galactic shear and spiral shocks;
(b) supernova explosions; (c) stellar winds and H II regions;
(d) magnetorotational instability; (e) accretion flows. The relative
importance is debated [CONTESTED].

## 8. Important Objects

- **Taurus Molecular Cloud**: nearest (~140 pc) low-mass star-forming
  region; quiescent, filamentary, no massive stars.
- **Orion A / Orion B**: nearest GMCs (~400 pc); Orion A hosts the
  Orion Nebula and massive star formation; Orion B hosts NGC 2024 and
  NGC 2068.
- **Perseus Molecular Cloud**: ~300 pc, hosts IC 348 and NGC 1333.
- **Ophiuchus Molecular Cloud**: ~140 pc, dense and active.
- **Pipe Nebula**: nearby dark cloud complex, nearly starless.
- **The Coalsack**: nearby dark cloud, no current star formation.
- **Eagle Nebula (M16)**: H II region + molecular cloud at ~1.7 kpc with
  the Pillars of Creation.
- **Carina Molecular Cloud**: massive complex at ~2.3 kpc forming
  hundreds of stars.
- **G028.37+00.07 ("Brick")**: dense, quiescent cloud near the Galactic
  center.

## 9. Mathematical Foundations

### 9.1 Jeans mass and length

For an isothermal gas at temperature T and density ρ:

λ_J = sqrt(π c_s² / (G ρ)),   c_s = sqrt(k_B T / (μ m_p))

M_J = (4π/3) ρ (λ_J/2)³ ≈ (π^(5/2)/6) c_s³ / (G^(3/2) ρ^(1/2))

**Worked example.** T = 15 K, μ = 2.33 (molecular gas), n_H2 = 10^4 cm^-3,
ρ = n_H2 × 2 m_p ≈ 3.3 × 10^-20 g cm^-3. c_s = sqrt(1.38e-16 × 15 /
(2.33 × 1.67e-24)) ≈ 0.24 km s^-1. λ_J ≈ 0.1 pc; M_J ≈ 1 M_sun —
consistent with the mass scale of prestellar cores [DERIVED].

### 9.2 Virial parameter

α_vir = 5 σ_v² R / (G M) for a uniform sphere (more generally
α_vir = 2E_kin/|E_grav|). α_vir < 2 indicates gravitational boundness;
observed values ~1–3 [EMPIRICAL].

### 9.3 Larson's linewidth–size relation

σ_v ≈ 1.1 km s^-1 (L/pc)^0.38 [EMPIRICAL; Larson 1981]. This
supersonic relation is a cornerstone of cloud turbulence studies.

### 9.4 Column density from dust emission

N(H2) = S_ν d² / (μ_H2 m_p κ_ν B_ν(T_d) Ω_beam), where κ_ν is the dust
opacity per unit mass of gas+dust. Values of κ_ν and T_d dominate the
systematic uncertainty [DERIVED; EMPIRICAL κ_ν].

## 10. Instrumentation and Observational Methods

- **Radio/mm/sub-mm spectroscopy**: CO, isotopologues, dense-gas
  tracers, complex molecules. Facilities: ALMA, NOEMA, IRAM 30-m,
  APEX, GBT, Nobeyama 45-m, TRAO, JCMT.
- **Sub-mm continuum**: Herschel, Planck, SCUBA-2, LABOCA, NIKA2,
  MUSTANG-2, ALMA.
- **Near-IR extinction and imaging**: 2MASS, VISTA/VVV, UKIDSS, JWST.
- **Optical imaging**: HST, ground-based surveys (SDSS, DECaLS, IPHAS).
- **Far-IR spectroscopy**: Herschel/PACS, SOFIA/GREAT, JWST/MIRI.

## 11. Theoretical Models

- **Turbulent fragmentation**: supersonic turbulence creates density
  enhancements that collapse; models (e.g., Padoan & Nordlund; Krumholz)
  predict the core mass function and star formation efficiency.
- **Magnetized collapse**: ambipolar diffusion and magnetic support
  regulate core formation (Mouschovias & Spitzer 1976).
- **PDR models**: Tielens & Hollenbach (1985) describe the layered
  atomic/molecular structure at cloud surfaces.
- **Chemical models**: gas-grain chemical networks (e.g., UMIST, KIDA)
  compute molecular abundances; grain-surface models are increasingly
  sophisticated.
- **Radiation-hydrodynamic simulations**: coupled gas+dust+stellar
  feedback simulations (e.g., STARFORGE, ORION) model cloud evolution.

## 12. Current Research

- ALMA surveys (e.g., ALMA-IMF, CORE) resolve cores and disks in
  massive star-forming regions.
- JWST images embedded protostars and disks in nearby clouds at
  unprecedented detail.
- Herschel Gould Belt legacy mapped filaments in nearby clouds.
- Large CO surveys (SEDIGISM, CHIMPS, FCRAO) extend cloud mapping to
  the outer Galaxy.
- Chemical surveys with ALMA detect complex organics and isotopologues
  in star-forming regions.
- 3D dust maps increasingly resolve cloud distances and structures.

## 13. Uncertainties and Open Problems

- **Star formation efficiency**: only ~1–5% of cloud mass becomes stars;
  the regulation mechanism (turbulence, magnetic fields, feedback) is
  debated [CONTESTED].
- **Turbulence driving and dissipation**: how turbulence is sustained and
  where it dissipates is unresolved.
- **CO-dark gas**: a significant fraction of molecular gas may be
  invisible to CO [OBSERVATIONALLY INFERRED; ~30% estimate].
- **Core mass function origin**: whether it is set by turbulence,
  gravity, or magnetic fields is debated.
- **Initial conditions of star formation**: the relative importance of
  turbulence, magnetic fields, and rotation at the onset of collapse.
- **Cloud formation mechanism**: how molecular clouds assemble from the
  diffuse ISM.

## 14. Interdisciplinary Relationships

Molecular clouds connect to: ISM physics (domains 265–267),
astrochemistry (domains 274–275), star formation (domain 17), galactic
dynamics (domain 18), and planet formation (domain 28). They are the
interface between the diffuse ISM and stellar birth.

## 15. Major Contributors

Charles Lada, Philip Myers (dense core studies), Edwin Bergin (cloud
chemistry), Alyssa Goodman (filamentary structure), Christopher McKee
and Eve Ostriker (turbulent ISM theory), Mark Krumholz (star formation
theory), Alyssa Goodman & Philip Myers (Taurus), John Bally (Orion),
Scott Wolk (star formation), and the many observers who built the CO and
dust surveys.

## 16. Representative Case Studies

### 16.1 The Taurus molecular cloud

At ~140 pc, Taurus is the nearest large molecular cloud complex and the
archetype of quiescent, low-mass star formation. Herschel revealed its
dominance by filaments; ALMA resolves prestellar cores and Class 0/1
protostars. Taurus has low turbulence, no massive stars, and is the
benchmark for understanding the initial conditions of star formation
[DIRECTLY OBSERVED].

### 16.2 The Orion A integral-shaped filament

Orion A (~400 pc) is a ~10-pc-long filament containing the Orion Nebula
and the integral-shaped structure. ALMA resolved its internal filamentary
substructure, cores, and disks. The region hosts both low-mass and
massive star formation, providing a laboratory for triggered and
spontaneous star formation [DIRECTLY OBSERVED].

### 16.3 The "Brick" (G028.37+00.07)

This dense, massive cloud near the Galactic center is remarkably
quiescent despite its ~10^5 M_sun mass and high density — an extreme
test of star formation regulation under strong tidal forces and high
temperatures [DIRECTLY OBSERVED].

## 17. Detailed Cloud Structure and Feedback

### 17.1 Filamentary structure

Herschel observations (André et al. 2010) revealed that molecular clouds
are not uniform but dominated by a network of filaments. The typical
filament width is ~0.1 pc — remarkably uniform across clouds — while
lengths span ~1–100 pc. Filaments fragment into cores, and the
mass-per-unit-length of filaments approaches the critical value for
radial collapse (~16 M_sun/pc for T = 10 K isothermal gas). The
universality of the ~0.1 pc width suggests a preferred scale set by
thermal or magnetosonic physics [DIRECTLY OBSERVED; MULTI-OBSERVATION
SUPPORTED].

### 17.2 Hierarchical fragmentation

Clouds fragment from large scales to small: GMCs (~100 pc) → clumps
(~1 pc) → cores (~0.1 pc) → protostellar disks (~100 AU). Each level
has characteristic densities, temperatures, and dynamical timescales.
The core mass function (CMF) resembles the stellar initial mass
function (IMF), suggesting the IMF is imprinted at the core stage
[OBSERVATIONALLY INFERRED; STRONGLY SUPPORTED INCOMPLETE].

### 17.3 Feedback processes

Once star formation begins, feedback reshapes the cloud:

- **Protostellar outflows**: jets and bipolar outflows inject momentum
  and turbulence, dispersing envelopes.
- **H II regions**: ionizing radiation from massive stars creates
  expanding ionization fronts that compress and erode the cloud.
- **Stellar winds**: O/B star winds carve cavities and drive shocks.
- **Supernovae**: the most energetic feedback, disrupting entire cloud
  complexes and enriching the ISM.
- **Radiation pressure**: on dust grains, important in the densest
  regions around massive stars.

The balance between gravity and feedback determines the star formation
efficiency (SFE), typically ~1–10% per free-fall time and ~few % overall
[MULTI-OBSERVATION SUPPORTED].

### 17.4 Cloud-cloud collisions

Molecular clouds may collide and merge, triggering star formation at
shock-compressed interfaces. Evidence includes complementary velocity
structures and triggered star formation in collision zones [OBSERVATIONALLY
INFERRED; several candidate systems identified].

### 17.5 Magnetic field morphology

Dust polarization maps show magnetic fields in molecular clouds are
often ordered on large scales but tangled on small scales. Fields are
roughly parallel to filaments in some clouds and perpendicular in
others, depending on whether the filament is forming by accretion or
shock compression [MULTI-OBSERVATION SUPPORTED].

## 18. Molecular Inventory and Cloud Chemistry in Detail

### 18.1 Simple molecules and their roles

- **CO**: the most abundant molecule after H2; X(CO) ≈ 10^-4; traces
  bulk molecular gas but freezes out in dense cores and is photodissociated
  at cloud edges.
- **13CO and C18O**: rarer isotopologues, optically thinner; trace
  denser, more shielded gas.
- **CS, HCN, HCO+, N2H+**: high-dipole molecules with high critical
  densities; trace dense cores (n ≳ 10^4–10^5 cm^-3).
- **NH3**: probes kinetic temperature via inversion transitions;
  abundant in dense cores.
- **H2O**: abundant but mostly frozen onto grains in cold gas;
  maser emission from star-forming regions.
- **CH3OH (methanol)**: abundant in hot cores; Class I and II masers;
  a key complex organic.
- **CH3CN (methyl cyanide)**: symmetric top; temperature and density
  diagnostics via K-ladder.
- **SiO**: released from grains in shocks; traces shocked gas.
- **Complex organics**: glycolaldehyde, ethyl formate, acetic acid,
  and many others detected in hot cores (domains 274–275).

### 18.2 Chemical zones within a cloud

A molecular cloud has layered chemistry:

1. **Diffuse outer envelope**: atomic H, some H2; UV-dominated;
   simple molecules (CH, CH+, CN, C2).
2. **PDR surface**: H/H2 transition; C+/C/CO transition; PAH emission.
3. **Shielded molecular interior**: H2 dominant; CO and other
   molecules abundant; ion-molecule chemistry active.
4. **Dense cores**: freeze-out of molecules onto grains; deuteration
   enhanced; complex organics form on grains and desorb in hot cores.
5. **Hot cores / hot corinos**: around forming stars, ices sublimate
   releasing complex organics into the gas phase.

### 18.3 Deuteration

At T < 30 K, the exothermicity of H/D exchange reactions (e.g., H3+ +
HD → H2D+ + H2) enhances deuterated species by orders of magnitude.
N2D+/N2H+, DCO+/HCO+, and D2CO/H2CO ratios are diagnostics of temperature
and evolutionary state [DIRECTLY OBSERVED].

### 18.4 Freeze-out and desorption

At n ≳ 10^4–10^5 cm^-3 and T ~ 10 K, gas-phase molecules (including CO)
freeze onto grains on timescales ~10^5 yr. This depletes gas-phase
abundances and enhances surface chemistry. Desorption occurs via:
thermal evaporation (T ≳ 20–30 K for CO, ≳ 100 K for H2O), cosmic-ray
spot heating, and non-thermal processes (photodesorption, chemical
explosion) [MULTI-OBSERVATION SUPPORTED].

## 19. Cloud Classification and Types

- **Dark clouds**: nearby, quiescent, high extinction; e.g., Taurus,
  Pipe, Coalsack.
- **Giant molecular clouds (GMCs)**: massive complexes; see domain 269.
- **Infrared dark clouds (IRDCs)**: cold, dense clouds seen in silhouette
  against the Galactic mid-IR background; massive star formation sites.
- **Translucent clouds**: intermediate extinction (A_V ~ 1–5); partial
  H/H2.
- **Diffuse molecular clouds**: low extinction; H2 present but CO weak.
- **Hot cores / hot corinos**: warm, dense regions around forming stars.
- **Photon-dominated regions (PDRs)**: cloud surfaces illuminated by UV.

## 20. Observational Surveys and Catalogs

- **CO surveys**: Dame et al. (2001) inner Galaxy; Dame & Thaddeus
  (2022) full survey; SEDIGISM (southern plane); CHIMPS (inner Galaxy);
  FCRAO Outer Galaxy Survey.
- **Dust continuum surveys**: Planck (all-sky), Herschel Gould Belt
  Survey, ATLASGAL (APEX, 870 µm), Bolocam Galactic Plane Survey.
- **Near-IR surveys**: 2MASS, UKIDSS, VISTA/VVV, VPHAS+.
- **Optical surveys**: SDSS, DECaLS, IPHAS, SHASSA (Hα).
- **Molecular line surveys**: IRAM 30-m line surveys (e.g., Orion,
  W51), ALMA spectral surveys of star-forming regions.

## 21. Cloud Thermal Balance and Radiative Transfer

### 21.1 Heating in molecular clouds

The interiors of molecular clouds are heated by:

- **Cosmic-ray ionization**: primary and secondary electrons deposit
  energy; the dominant heat source in shielded interiors where UV is
  attenuated. Rate ~10^-27–10^-26 erg s^-1 per H2.
- **Photoelectric effect on grains**: at cloud edges and in translucent
  gas where FUV penetrates.
- **Turbulent dissipation**: conversion of turbulent kinetic energy to
  heat; important in dense cores.
- **Gravitational contraction**: PdV work during collapse.

The equilibrium temperature is ~10 K in dense cores, rising to ~15–20 K
in envelopes and ~50–100 K in PDR surfaces [MULTI-OBSERVATION
SUPPORTED].

### 21.2 Cooling in molecular clouds

Cooling is dominated by:

- **CO rotational lines**: J=1–0, 2–1, 3–2 at 115, 230, 345 GHz;
  the primary coolant at T ~ 10–50 K and moderate densities.
- **H2 rotational lines**: quadrupole transitions; important at
  T ≳ 100 K or in warm gas.
- **Fine-structure lines**: [C I] 609/370 µm, [O I] 63 µm at cloud
  surfaces; [C II] 158 µm in PDRs.
- **Dust continuum**: at high densities, gas and dust are thermally
  coupled and dust cooling dominates.

At very high densities (n ≳ 10^5–10^6 cm^-3) and low temperatures,
lines become optically thick and cooling becomes inefficient — a
potential bottleneck for continued collapse [THEORETICALLY DERIVED].

### 21.3 Radiative transfer in lines

Molecular line emission is affected by optical depth, excitation, and
velocity gradients. The Large Velocity Gradient (LVG) and escape-
probability approximations are commonly used to infer physical
conditions from line ratios. Full non-LTE radiative transfer codes
(e.g., RADEX, LIME) solve the statistical equilibrium equations
[THEORETICALLY DERIVED].

### 21.4 The CO-to-H2 conversion factor

Because H2 is invisible, X_CO = N(H2)/I_CO(1–0) converts CO intensity
to H2 column. In the Milky Way disk, X_CO ≈ 2 × 10^20 cm^-2
(K km s^-1)^-1 (or α_CO ≈ 4.3 M_sun pc^-2 (K km s^-1)^-1 including He).
X_CO varies with metallicity, radiation field, and cloud properties;
in the Galactic center and in low-metallicity galaxies it can differ by
factors of several [OBSERVATIONALLY INFERRED; CONTESTED in detail].

## 22. Star Formation Within Molecular Clouds

Molecular clouds are the direct sites of star formation. The process:

1. **Turbulent fragmentation** creates dense cores within filaments.
2. **Core collapse**: prestellar cores collapse when gravity overcomes
   thermal, turbulent, and magnetic support.
3. **Protostar formation**: a central object forms, driving outflows
   and heating the envelope.
4. **Disk and envelope evolution**: accretion proceeds through a
   circumstellar disk; outflows remove angular momentum.
5. **Feedback dispersal**: stellar winds, radiation, and eventually
   supernovae disrupt the remaining cloud.

The star formation rate and efficiency are regulated by the
interplay of turbulence, magnetic fields, and feedback — the central
unsolved problem of star formation theory [CONTESTED]. This is treated
in detail in domain 17.

### 22.1 The initial mass function

The IMF — the distribution of stellar masses — appears to be remarkably
universal across environments, from the solar neighborhood to young
clusters to external galaxies. Whether it is set by turbulent
fragmentation, competitive accretion, or radiative feedback is a
major open question [CONTESTED].

## 23. Measuring Cloud Masses and Columns

### 23.1 Methods compared

- **CO intensity**: I_CO = ∫ T_R dv; N(H2) = X_CO I_CO. Fast but
  dependent on X_CO and optical depth.
- **Dust extinction**: N(H) = 1.9e21 A_V cm^-2; works at low columns,
  saturates at high A_V.
- **Dust thermal emission**: S_ν → N(H2) via κ_ν, T_d; works at high
  columns where extinction saturates.
- **Gamma rays**: pion-decay emission traces total gas column including
  CO-dark gas; limited angular resolution.
- **HI self-absorption**: traces cold atomic gas associated with clouds.

### 23.2 Cloud mass functions

The mass distribution of molecular clouds follows a power law dN/dM ∝
M^-α with α ≈ 1.5–2, similar across galaxies. This "cloud mass function"
is analogous to the stellar IMF and may reflect the same turbulent
fragmentation physics [MULTI-OBSERVATION SUPPORTED].

### 23.3 Column density PDFs

The probability distribution function of column densities in molecular
clouds is approximately log-normal at low columns and develops a
power-law tail at high columns (N ≳ 10^22 cm^-2), where self-gravity
dominates. The transition column marks the onset of star formation
[OBSERVATIONALLY INFERRED; MULTI-OBSERVATION SUPPORTED].

## 24. Molecular Clouds in External Galaxies

Molecular clouds are not unique to the Milky Way. CO surveys of nearby
galaxies (e.g., HERACLES, PHANGS-ALMA) resolve giant molecular associations
and show similar scaling relations. Differences arise with metallicity:
in low-metallicity galaxies, CO is less abundant relative to H2
(higher X_CO) and dust shielding is weaker, shifting the H/H2 transition
[OBSERVATIONALLY INFERRED]. The PHANGS survey resolved ~100 pc-scale
clouds across nearby spirals, showing how cloud properties correlate
with galactic environment [DIRECTLY OBSERVED].

## 25. Bibliography

### Books

- Lada, C. J. & Shu, F. H. (1991), "The formation of star clusters,"
  in *The Physics of Star Formation*.
- Stahler, S. & Palla, F. (2004), *The Formation of Stars*, Wiley.
- McKee, C. F. & Ostriker, E. C. (2007), "Theory of star formation,"
  *ARAA* 45, 565.
- Tielens, A. G. G. M. (2005), *The Physics and Chemistry of the
  Interstellar Medium*.

### Review articles

- Bergin, E. A. & Tafalla, M. (2007), "Cold dark clouds," *ARA&A* 45,
  339.
- McKee, C. F. & Ostriker, E. C. (2007), star formation review.
- André, P. et al. (2014), "From filamentary clouds to prestellar
  cores," *Protostars and Planets VI*, 27.
- Krumholz, M. R. (2014), "The big problems in star formation,"
  *Phys. Rep.* 539, 49.
- Hacar, A. et al. (2023), "Molecular cloud formation and early
  evolution," *ARA&A* 61, 417.

### Original papers

- Wilson, R. W., Jefferys, W. H. & Penzias, A. A. (1970), CO discovery.
- Larson, R. B. (1981), linewidth-size relation, *MNRAS* 194, 809.
- Mouschovias, T. Ch. & Spitzer, L. (1976), ambipolar diffusion,
  *ApJ* 210, 326.
- Padoan, P. & Nordlund, A. (2002), turbulent fragmentation,
  *ApJ* 576, 870.
- André, P. et al. (2010), Herschel filaments, *A&A* 518, L102.
- Dame, T. M., Hartmann, D. & Thaddeus, P. (2001), CO survey.
- Krumholz, M. R. et al. (2019), STARFORGE simulations, *MNRAS* 482,
  1442.
- Bergin, E. A. & Langer, W. D. (1997), dense gas tracers, *ApJ* 486,
  316.
- Evans, N. J. et al. (2009), dense core survey, *ApJS* 181, 321.
- Tafalla, M. et al. (2002), prestellar core chemistry, *ApJ* 569, 815.
- Caselli, P. et al. (2002), N2H+ in prestellar cores, *ApJ* 565, 344.
- Jørgensen, J. K. et al. (2016), ALMA complex organics survey,
  *A&A* 595, A117.
- McGuire, B. A. (2018), "2018 census of interstellar molecules,"
  *ApJS* 239, 17.
- Herbst, E. & van Dishoeck, E. F. (2009), astrochemistry review,
  *ARA&A* 47, 427.
- Tielens, A. G. G. M. et al. (1999), PDR chemistry, *ApJ* 510, 789.
- Goldsmith, P. F. & Langer, W. D. (1999), molecular cloud structure,
  *ApJ* 517, 209.
- Goodman, A. A. et al. (1998), Taurus cloud structure, *ApJ* 504, 223.

### Data/catalogues and mission documents

- CO surveys: Dame et al. (2001), Dame & Thaddeus (2022), SEDIGISM,
  CHIMPS.
- Herschel Gould Belt Survey legacy.
- ALMA-IMF, CORE, and other ALMA large programs.
- 2MASS, VISTA/VVV near-IR surveys.

## 26. Glossary

- **Molecular cloud**: cold, dense, self-gravitating ISM region where H
  is predominantly H2.
- **Filament**: elongated dense structure, the dominant cloud morphology.
- **Clump**: dense knot within a filament.
- **Core**: densest cloud substructure; progenitor of stars.
- **Prestellar core**: gravitationally bound core not yet forming a
  protostar.
- **Larson's relations**: linewidth–size and column density–size
  scaling relations.
- **Jeans mass/length**: gravitational fragmentation scale.
- **Virial parameter**: α_vir = 5σ²R/(GM); <2 indicates bound.
- **CO-dark gas**: molecular gas not traced by CO.
- **PDR**: photodissociation region at cloud surfaces.
- **Freeze-out**: depletion of gas-phase molecules onto grains.

## 27. Equation and Symbol Index

- λ_J = sqrt(π c_s²/(Gρ)) — Jeans length.
- M_J = (π^(5/2)/6) c_s³/(G^(3/2) ρ^(1/2)) — Jeans mass.
- c_s = sqrt(k_B T/(μ m_p)) — isothermal sound speed.
- σ_v ≈ 1.1 (L/pc)^0.38 km s^-1 — Larson linewidth-size.
- α_vir = 5σ_v²R/(GM) — virial parameter.
- N(H2) = S_ν d²/(μ_H2 m_p κ_ν B_ν(T_d) Ω) — column density from
  dust emission.
- Symbols: T (K), n (cm^-3), ρ (g cm^-3), σ_v (km s^-1), L/R (pc),
  M (M_sun), κ_ν (cm² g^-1), T_d (K), X(CO) ≈ 1e-4.

## 28. Suggested Further Study

Companion files: interstellar_medium.md, interstellar_gas.md,
interstellar_dust.md, giant_molecular_clouds.md, interstellar_chemistry.md,
h_ii_regions.md. Then Bergin & Tafalla (2007), McKee & Ostriker (2007),
and André et al. (2014) for full development.

## Extended Application — Molecular Cloud Physics in Practice

Molecular clouds are the birthplaces of stars, and their
physics determines the efficiency and timescale of star
formation. The key parameters are density, temperature,
turbulence, and magnetic fields.

**Density structure** follows a log-normal probability
distribution function (PDF) for the column density, with a
power-law tail at high densities. This PDF is a consequence
of supersonic turbulence, which creates a hierarchy of
dense structures from cloud to core scales. The typical
number density ranges from n ~ 10^2–10^3 cm^-3 in diffuse
envelopes to n > 10^5 cm^-3 in dense cores.

**Turbulence** is supersonic (Mach number ~5–10) and
provides support against gravitational collapse. The
virial parameter α_vir = 5σ²R/(GM) measures the balance
between kinetic and gravitational energy; α_vir ~ 1–2 for
most clouds, indicating they are marginally bound. Turbulence
also creates the density fluctuations that seed star formation.

**Magnetic fields** are dynamically important, with
mass-to-flux ratios near critical. They provide support
against collapse and channel gas flows, but ambipolar
diffusion allows neutral gas to slip through ions, enabling
slow collapse in magnetically subcritical cores.

Molecular clouds thus represent a complex interplay of
gravity, turbulence, magnetic fields, and chemistry — a
system that numerical simulations are only beginning to
capture realistically.
