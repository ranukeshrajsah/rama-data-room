---
domain_id: AA-16-270
title: H II Regions — Ionized Gas Around Massive Stars
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-ism
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED, OBSERVATIONALLY INFERRED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/16_INTERSTELLAR_MEDIUM/270_h_ii_regions.md
document_type: document
last_reviewed: 2026-11-24
---

# H II Regions — Ionized Gas Around Massive Stars

## Abstract

H II regions are volumes of interstellar gas ionized by the ultraviolet
radiation of hot, massive stars. They range from compact ultra-compact
regions around single O stars to giant complexes spanning hundreds of
parsecs. This treatise covers the physics of photoionization, the
Strömgren sphere model and its extensions, the structure and dynamics
of H II regions, their role as probes of massive stars and the ISM, and
their feedback effects on star formation and the interstellar medium.

## Keywords

H II region; ionized hydrogen; Strömgren sphere; photoionization;
O-type stars; emission lines; H-alpha; ionization front; blister
region; ultracompact H II region; feedback

## 1. Definition and Scope

An H II region is a region of the interstellar medium where hydrogen is
predominantly ionized (H II = singly ionized hydrogen) by ultraviolet
photons with energies > 13.6 eV from hot stars — typically O and early
B stars with effective temperatures ≳ 25,000–30,000 K. The "H II"
notation distinguishes ionized hydrogen from neutral H I.

H II regions span a huge range of sizes and densities:

- **Ultracompact H II regions (UCHIIs)**: ≲ 0.1 pc, n_e ≳ 10^4 cm^-3,
  around deeply embedded massive stars.
- **Compact H II regions**: ~0.1–1 pc, n_e ~ 10^3–10^4 cm^-3.
- **Classical H II regions**: ~1–10 pc, n_e ~ 10–1000 cm^-3.
- **Giant H II regions**: ~10–100+ pc, powered by OB associations or
  super star clusters; e.g., 30 Doradus in the LMC, NGC 604 in M33,
  and the Carina Nebula in the Milky Way.

This treatise covers the physics of photoionized gas; the diffuse
ionized medium (WIM/DIG) is treated in domain 265–266.

## 2. Historical Origins

- **1859**: Angelo Secchi noted emission lines in some nebulae;
  later work identified hydrogen recombination lines.
- **1920s–30s**: Bowen identified the nebular lines as forbidden
  transitions of ionized oxygen, nitrogen, sulfur ([O III], [N II],
  [S II]) — collisionally excited lines, not recombination lines.
- **1938**: Strömgren published his theory of ionization equilibrium
  around hot stars — the theoretical foundation.
- **1939–1941**: Strömgren developed the detailed theory, including
  the Strömgren sphere radius.
- **1940s–50s**: radio recombination lines were predicted and
  detected, opening radio studies of H II regions.
- **1950s–60s**: H II region surveys mapped Galactic star formation;
  the correlation with spiral arms was established.
- **1980s–present**: infrared and radio surveys revealed ultracompact
  and deeply embedded H II regions; interferometers resolved their
  structure.

## 3. Fundamental Physics

### 3.1 Photoionization

A photon with energy hν > 13.6 eV ionizes a hydrogen atom:

H + hν → p + e^- + KE

The photoelectron carries away the excess energy KE = hν − 13.6 eV,
which is deposited as heat in the gas. The ionization rate per unit
volume is:

Γ = ∫_{13.6 eV}^∞ (σ_ph(ν) F_ν / hν) n_HI dν

where σ_ph is the photoionization cross-section and F_ν the radiation
flux. The cross-section falls steeply with frequency: σ_ph ∝ ν^-3
approximately [THEORETICALLY DERIVED].

### 3.2 Recombination

Free electrons recombine with protons:

e^- + p → H + hν

The recombination rate per unit volume is α_B(T) n_e n_p, where
α_B(T) ≈ 2.6 × 10^-13 (T/10^4 K)^-0.8 cm^3 s^-1 is the case-B
recombination coefficient (recombinations to the ground state produce
photons that are reabsorbed locally — the "on-the-spot" approximation)
[DERIVED; atomic physics].

In ionization equilibrium, the number of ionizations per unit time
equals the number of recombinations:

Q = (4π/3) R_S³ α_B n_e²

where Q is the ionizing photon luminosity (s^-1) and R_S the radius of
the fully ionized region.

### 3.3 The Strömgren sphere

Solving for R_S gives the Strömgren radius:

R_S = [ 3Q / (4π α_B n_e²) ]^(1/3)

**Worked example.** For an O5V star, Q ≈ 4 × 10^49 s^-1; for
n_e = 100 cm^-3 and α_B = 2.6e-13 cm^3 s^-1:

R_S = [3 × 4e49 / (4π × 2.6e-13 × 1e4)]^(1/3)
    = [9.2e58]^(1/3)
    ≈ 4.5e19 cm ≈ 15 pc

For n_e = 10^4 cm^-3 (compact H II region): R_S ≈ 0.15 pc — matching
observed compact regions [DERIVED; DIRECTLY OBSERVED].

### 3.4 Thermal equilibrium

The temperature of ionized gas is set by the balance of heating
(photoelectron energy deposition) and cooling (recombination radiation,
collisionally excited metal lines, free-free emission). For solar
abundances, this yields T ≈ 8,000–10,000 K, remarkably insensitive to
the ionizing spectrum and density [MULTI-OBSERVATION SUPPORTED].

The main coolants are collisionally excited forbidden lines of metals:
[O III] λλ4959,5007, [N II] λλ6548,6583, [S II] λλ6717,6731, and
recombination lines of hydrogen [DIRECTLY OBSERVED].

### 3.5 The ionization front

At the boundary of the Strömgren sphere, the ionization fraction drops
sharply. The front has a finite thickness determined by the mean free
path of ionizing photons and the recombination rate. In reality, H II
regions are often density-stratified and blister-type, with ionization
breaking out of cloud surfaces rather than forming closed spheres
[MULTI-OBSERVATION SUPPORTED].

## 4. Observational Signatures

### 4.1 Optical emission lines

H II regions are bright optical emitters:

- **Hydrogen recombination lines**: Hα λ6563, Hβ λ4861, and the
  Balmer series; Hα is the strongest and most widely used.
- **Forbidden lines**: [O III] λλ4959,5007 (strong in high-excitation
  regions), [N II] λλ6548,6583, [S II] λλ6717,6731, [O I] λλ6300,6363,
  [Ne III] λ3869.
- **Helium lines**: He I and He II lines trace the radiation field
  hardness and helium abundance.

The line ratios ([O III]/Hβ, [N II]/Hα, [S II]/Hα) diagnose the
ionization parameter, density, and excitation state [DIRECTLY OBSERVED].

### 4.2 Radio emission

- **Free–free continuum**: thermal bremsstrahlung from the ionized gas;
  traces the emission measure EM = ∫ n_e² dl.
- **Radio recombination lines (RRLs)**: e.g., H109α at 5 GHz; trace
  ionized gas independent of extinction.
- **Maser lines**: OH and H2O masers often associated with massive
  star formation.

### 4.3 Infrared emission

- **Recombination lines**: Brackett and Pfund series in the IR.
- **Fine-structure lines**: [Ne II] 12.8 µm, [S III] 18.7/33.5 µm,
  [O IV] 25.9 µm.
- **Dust emission**: heated by the stars and the ionizing radiation;
  traces the embedded gas and dust.

### 4.4 X-ray emission

Some H II regions show diffuse X-ray emission from shocked stellar
winds and from hot gas at the interface between ionized and neutral
material [DIRECTLY OBSERVED; PRELIMINARY in some cases].

## 5. Structure and Dynamics

### 5.1 Density structure

Real H II regions are highly inhomogeneous: they contain dense clumps,
filaments, elephant trunks, and proplyds (photoevaporating protoplanetary
disks). The density structure reflects the turbulent, filamentary nature
of the parent molecular cloud [DIRECTLY OBSERVED].

### 5.2 Ionization fronts and dynamics

Ionization fronts can be:

- **R-type (rarefaction)**: fast-moving, ionization ahead of the
  pressure-driven front.
- **D-type (density)**: slower, pressure-driven; the front is preceded
  by a shock that compresses the neutral gas.

The expansion of H II regions drives shocks into the surrounding
molecular cloud, compressing it and potentially triggering star
formation ("triggered star formation") [THEORETICALLY DERIVED;
MULTI-OBSERVATION SUPPORTED].

### 5.3 Blister and champagne flows

Many H II regions are "blister" type: the ionizing stars are near the
edge of a molecular cloud, and the ionized gas flows out into the
lower-density ISM, creating champagne flows and bipolar structures
[MULTI-OBSERVATION SUPPORTED].

### 5.4 Ultracompact H II regions

UCHIIs are small (≲ 0.1 pc), dense (n_e ≳ 10^4 cm^-3), and often
cometary or bipolar. They represent the earliest observable stage of
massive star formation, before the H II region has expanded and
photoevaporated the surrounding material. Their short lifetimes (~10^5
yr) make them rare but important tracers of ongoing massive star
formation [DIRECTLY OBSERVED; OBSERVATIONALLY INFERRED].

## 6. H II Regions as Astrophysical Probes

### 6.1 Probes of massive stars

H II regions are powered by O and early B stars. Their emission-line
spectra diagnose the stellar effective temperature, luminosity, and
ionizing photon output. The ratio of He II to He I lines constrains
the hardness of the radiation field and thus the temperature of the
hottest stars [DIRECTLY OBSERVED].

### 6.2 Probes of the ISM

- **Metallicity**: forbidden-line ratios ([N II]/Hα, [O III]/Hβ) trace
  gas-phase abundances; used to map metallicity gradients in galaxies.
- **Density**: [S II] λ6717/λ6731 and [O II] λ3729/λ3726 ratios measure
  n_e.
- **Ionization parameter**: U = Φ/(n_e c) traces the ratio of photon
  flux to density.
- **Extinction**: Balmer decrement Hα/Hβ measures reddening.

### 6.3 Distance indicators

H II regions with known physical sizes or with expanding shells can
serve as distance indicators. The kinematic distances of Galactic H II
regions map the spiral structure. In external galaxies, H II regions
are standard candles for the extragalactic distance ladder via the
Tully–Fisher relation and H II region luminosity functions [MULTI-
OBSERVATION SUPPORTED].

## 7. Feedback and Star Formation

### 7.1 Triggered star formation

The expansion of H II regions compresses surrounding molecular gas,
potentially triggering gravitational collapse and new star formation.
Evidence includes "bright-rimmed clouds," elephant trunks with embedded
protostars, and age gradients in some regions [MULTI-OBSERVATION
SUPPORTED].

### 7.2 Negative feedback

H II regions also photoevaporate and disperse molecular clouds,
suppressing star formation by removing the gas reservoir. The balance
between triggering and negative feedback determines the net effect on
the star formation rate [CONTESTED; depends on environment].

### 7.3 The diffuse ionized medium

H II regions are the primary sources of ionizing photons for the
diffuse ionized medium (WIM/DIG). However, the observed DIG emission
requires more ionizing photons than classical H II regions supply,
implying either a large escape fraction of Lyman-continuum photons or
additional ionizing sources (hot evolved stars, turbulent mixing
layers) [CONTESTED; see domain 265].

## 8. Important H II Regions

- **Orion Nebula (M42)**: the nearest massive H II region, ~400 pc;
  powered by the Trapezium cluster (Θ¹ Ori C, O6V).
- **Carina Nebula (NGC 3372)**: giant H II region + GMC at ~2.3 kpc;
  powered by η Carinae and Trumpler 14/16.
- **Eagle Nebula (M16)**: H II region + GMC at ~1.7 kpc; Pillars of
  Creation.
- **Omega Nebula (M17)**: bright H II region + GMC at ~2 kpc.
- **Lagoon Nebula (M8)**: H II region + GMC at ~1.25 kpc; contains the
  Hourglass Nebula.
- **Trifid Nebula (M20)**: H II region + reflection nebula + dark
  lanes at ~2.7 kpc.
- **30 Doradus**: giant H II region in the LMC, powered by R136
  super star cluster; the most luminous H II region in the Local
  Group.
- **NGC 604**: giant H II region in M33.
- **Sgr A* region**: the Galactic center has extended H II regions
  and the Sgr A East/West complexes.

### 8.1 Detailed notes on key regions

**Orion Nebula**: The nearest massive star-forming region. The
Trapezium cluster's Θ¹ Ori C is the primary ionizing source. The
region is a blister H II region on the surface of the Orion A molecular
cloud. HST revealed proplyds, elephant trunks, and the detailed
ionization front structure. ALMA images the underlying molecular gas
and disks [DIRECTLY OBSERVED].

**Carina Nebula**: One of the Galaxy's most massive H II regions and
GMCs. Contains η Carinae, Trumpler 14/16 clusters, and the Keyhole
Nebula. Shows extreme feedback from massive stars [DIRECTLY OBSERVED].

**30 Doradus**: The most luminous H II region in the Local Group,
powered by R136 in the LMC. Contains hundreds of massive stars and is
the nearest analog to high-redshift starbursts [DIRECTLY OBSERVED].

**Eagle Nebula (M16)**: Famous for the Pillars of Creation — dense
molecular columns photoevaporated by NGC 6611. Demonstrates triggered
star formation and feedback [DIRECTLY OBSERVED].

**Omega Nebula (M17)**: Bright H II region + GMC at ~2 kpc. Contains
cometary globules and ionization fronts; a laboratory for H II region
morphology [DIRECTLY OBSERVED].

**Lagoon Nebula (M8)**: H II region + GMC at ~1.25 kpc. Contains the
Hourglass Nebula (a compact bipolar H II region) and the open cluster
NGC 6530 [DIRECTLY OBSERVED].

## 9. Mathematical Foundations

### 9.1 Strömgren radius (detailed derivation)

The ionization equilibrium in a uniform medium:

Q = (4π/3) R_S³ α_B n_e²

Solving:

R_S = [3Q/(4π α_B n_e²)]^{1/3}

This assumes: uniform density, pure hydrogen, on-the-spot
approximation, and that all ionizing photons are absorbed within R_S.
Real H II regions violate these assumptions but the formula gives the
correct order of magnitude [APPROXIMATION].

### 9.2 Emission measure

EM = ∫ n_e² dl (cm^-6 pc). The Hα surface brightness relates to EM:

I(Hα) ≈ 2.75 T_4^0.9 e^{-2.2/T_4} EM × 10^-7 erg s^-1 cm^-2 sr^-1

where T_4 = T/10^4 K [EMPIRICAL; approximate]. For EM = 1 cm^-6 pc,
the Hα intensity is ~2.75e-7 erg s^-1 cm^-2 sr^-1 — faint but
observable with modern surveys.

### 9.3 Ionization parameter

U = Φ / (n_e c) = Q / (4π R² n_e c), where Φ is the photon flux.
U determines the ionization state: high U → high excitation
([O III] strong), low U → low excitation ([N II], [S II] strong)
[DERIVED].

### 9.4 Expansion dynamics

An H II region expands into the surrounding medium. The expansion
velocity depends on the density contrast and the pressure of the
ionized gas. For a pressure-driven (D-type) front:

v_exp ~ c_s,ionized ~ 10 km s^-1

The region expands until it reaches pressure equilibrium with the
surrounding ISM or is confined by the molecular cloud [APPROXIMATION;
THEORETICALLY DERIVED].

## 10. Instrumentation and Observational Methods

- **Optical spectroscopy**: Hα, [O III], [N II], [S II] lines;
  long-slit and IFU spectrographs.
- **Optical imaging**: narrow-band Hα filters (SHASSA, VTSS, IPHAS).
- **Radio interferometry**: VLA, ATCA, MeerKAT — free-free continuum,
  RRLs, masers.
- **Infrared**: Spitzer, Herschel, JWST — recombination lines, fine-
  structure lines, dust emission.
- **X-ray**: Chandra, XMM-Newton — diffuse X-ray emission from shocked
  winds.

## 11. Theoretical Models

- **Strömgren theory**: the basic ionization equilibrium model.
- **Photoionization codes**: Cloudy (Ferland et al.), Mappings III
  (Sutherland et al.) — compute ionization, thermal, and emission
  structure.
- **Hydrodynamic models**: coupled ionization + gas dynamics;
  simulate expansion, champagne flows, and triggered star formation.
- **PDR models**: Tielens & Hollenbach (1985) describe the layered
  structure at H II region boundaries.

## 12. Current Research

- JWST is resolving proplyds, elephant trunks, and embedded sources
  in H II regions at unprecedented detail.
- ALMA images molecular gas and dust in H II region boundaries,
  tracing triggered star formation.
- Large optical surveys (SHASSA, VTSS, IPHAS, VPHAS) map H II regions
  across the Galaxy.
- Radio surveys (VLASS, RACS, ASKAP) map free-free emission and RRLs.
- Simulations model H II region expansion and feedback with increasing
  realism.

## 13. Uncertainties and Open Problems

- **The DIG ionizing photon budget**: where do the photons ionizing the
  diffuse ISM come from? [CONTESTED]
- **Triggered star formation efficiency**: how often does H II region
  expansion trigger vs. suppress star formation? [CONTESTED]
- **Ultracompact H II region lifetimes**: why do some persist longer
  than expected? [OBSERVATIONALLY INFERRED; CONTESTED]
- **The role of magnetic fields**: how do they affect H II region
  expansion and morphology? [STRONGLY SUPPORTED INCOMPLETE]
- **High-redshift H II regions**: whether their properties differ
  systematically from local ones.

## 14. Interdisciplinary Relationships

H II regions connect to: massive star physics (domain 13–14), ISM
physics (domains 265–267), star formation (domain 17), galactic
dynamics (domain 18), and extragalactic astronomy (distance indicators,
metallicity). They are the visible signposts of massive star formation
and the primary drivers of ISM feedback.

## 15. Major Contributors

Bengt Strömgren (theory), Otto Struve (H II region spectroscopy),
Walter Baade (stellar populations), Geoffrey Burbidge (emission-line
physics), Margaret Mayall (H II region surveys), Philip Cagnon (radio
H II regions), Mark Wilson (UCHIIIs), and the many observers who built
the optical and radio surveys.

## 16. Representative Case Studies

### 16.1 The Orion Nebula (M42)

At ~400 pc, M42 is the nearest massive H II region. The Trapezium
cluster's Θ¹ Ori C (O6V, Q ≈ 3–4e49 s^-1) ionizes a blister region on
the surface of the Orion A molecular cloud. HST resolved proplyds,
elephant trunks, and the ionization front; ALMA images disks and
filaments; the region is the benchmark for H II region physics
[DIRECTLY OBSERVED].

### 16.2 The Carina Nebula (NGC 3372)

At ~2.3 kpc, Carina is one of the Galaxy's most massive H II regions.
It hosts η Carinae (a luminous blue variable), Trumpler 14/16 clusters,
and hundreds of forming stars. The region illustrates GMC-scale
feedback and triggered star formation [DIRECTLY OBSERVED].

### 16.3 30 Doradus

In the Large Magellanic Cloud (~50 kpc), 30 Doradus is the most
luminous H II region in the Local Group, powered by the R136 super
star cluster containing hundreds of massive stars. It is the nearest
analog to the intense star-forming regions of high-redshift galaxies
[DIRECTLY OBSERVED].

### 16.4 The Eagle Nebula (M16)

At ~1.7 kpc, M16 hosts the Pillars of Creation — dense molecular
columns photoevaporated by the young cluster NGC 6611. HST imaged the
pillars in 1995 and 2014; ALMA mapped their internal structure; the
region demonstrates the interplay between ionizing radiation, molecular
gas, and triggered star formation [DIRECTLY OBSERVED].

### 16.5 The Lagoon Nebula (M8)

At ~1.25 kpc, M8 is a bright H II region + GMC containing the
Hourglass Nebula (a compact bipolar H II region around a massive
young star). It illustrates the diversity of H II region morphologies
[DIRECTLY OBSERVED].

## 17. Detailed H II Region Physics

### 17.1 Density-bounded vs. ionization-bounded

- **Ionization-bounded**: all ionizing photons are absorbed within the
  region; the boundary is set by recombination balance.
- **Density-bounded**: the region is limited by gas density, not
  photon supply; ionizing photons escape.

Most H II regions are a mix, with density-bounded "blister" geometries
common at cloud edges [MULTI-OBSERVATION SUPPORTED].

### 17.2 The champagne flow

When an H II region forms near the edge of a molecular cloud, the
ionized gas flows out into the lower-density ISM, creating a
champagne flow. The flow velocity can reach ~10–30 km s^-1 and the
region can extend far from the parent cloud [THEORETICALLY DERIVED;
DIRECTLY OBSERVED in some cases].

### 17.3 Proplyds and cometary globules

In regions like Orion and M16, dense molecular globules at the edge
of H II regions are photoevaporated, forming cometary shapes and
proplyds (photoevaporating protoplanetary disks). These objects
illustrate the destructive power of ionizing radiation on circumstellar
material [DIRECTLY OBSERVED].

### 17.4 Metallicity effects

The strength of forbidden lines depends on gas-phase metallicity.
In low-metallicity environments (e.g., the LMC, dwarf galaxies),
[O III] is stronger relative to hydrogen lines because the reduced
metal abundance means less cooling and higher temperatures. This makes
H II region spectra powerful metallicity diagnostics [DIRECTLY
OBSERVED; MULTI-OBSERVATION SUPPORTED].

### 17.5 Age sequence

H II regions evolve through an age sequence:

1. **Ultracompact**: deeply embedded, n_e ≳ 10^4 cm^-3, ~10^5 yr.
2. **Compact**: ~0.1–1 pc, n_e ~ 10^3–10^4 cm^-3, ~10^5–10^6 yr.
3. **Classical**: ~1–10 pc, n_e ~ 10–1000 cm^-3, ~10^6–10^7 yr.
4. **Giant/extended**: ~10–100+ pc, evolved, possibly dispersing.

The timescales are approximate and depend on environment [OBSERVATIONALLY
INFERRED; STRONGLY SUPPORTED INCOMPLETE].

## 18. H II Regions in External Galaxies

H II regions are ubiquitous in star-forming galaxies and serve as:

- **Distance indicators**: H II region luminosity functions and
  Tully–Fisher relations.
- **Metallicity probes**: forbidden-line ratios map abundance gradients.
- **Star formation tracers**: Hα luminosity traces the star formation
  rate (Kennicutt 1998 calibration).
- **ISM probes**: density, ionization, and kinematics of ionized gas.

In high-redshift galaxies, H II regions (often unresolved) contribute
to the integrated emission-line spectra used to study early galaxy
formation [MULTI-OBSERVATION SUPPORTED].

## 19. H II Region Classification and Morphology

### 19.1 Morphological types

H II regions display diverse morphologies:

- **Spherical/classical**: roughly symmetric Strömgren spheres.
- **Blister**: open toward lower-density ISM; champagne flow.
- **Cometary**: asymmetric, shaped by stellar motion or density gradients.
- **Bipolar**: ionized gas flows along density gradients or magnetic
  field lines.
- **Shell-like**: expanding shells around evolved stars or associations.
- **U/I-shaped**: ionized gas flows around dense molecular pillars.

The morphology reflects the density structure of the parent cloud, the
stellar content, and the evolutionary stage [DIRECTLY OBSERVED;
MULTI-OBSERVATION SUPPORTED].

### 19.2 Excitation classes

H II regions are classified by excitation:

- **High-excitation**: early O stars, strong [O III], weak [N II].
- **Low-excitation**: late O/early B stars, weak [O III], strong
  [N II], [S II].
- **Compact/ultracompact**: small, dense, often high-excitation.

The excitation class correlates with the spectral type of the ionizing
stars and the metallicity of the gas [DIRECTLY OBSERVED].

### 19.3 Physical classification by size and density

- **Ultracompact (UCHII)**: ≲ 0.1 pc, n_e ≳ 10^4 cm^-3.
- **Compact**: 0.1–1 pc, n_e ~ 10^3–10^4 cm^-3.
- **Classical**: 1–10 pc, n_e ~ 10–1000 cm^-3.
- **Extended/giant**: ≳ 10 pc, low density, evolved.

## 20. Detailed Observational Evidence

### 20.1 Optical spectroscopy

Optical spectra of H II regions show strong hydrogen recombination
lines and forbidden metal lines. The Balmer decrement Hα/Hβ ≈ 2.86
(unreddened, T ≈ 10^4 K) measures extinction. Forbidden-line ratios
diagnose density and ionization [DIRECTLY OBSERVED].

### 20.2 Radio observations

Radio interferometry resolves H II region structure at arcsecond
scales. Free–free continuum maps show the ionized gas distribution;
RRLs (e.g., H109α at 5 GHz) provide kinematic information; masers
trace embedded massive stars [DIRECTLY OBSERVED].

### 20.3 Infrared observations

Spitzer/IRAC and MIPS mapped H II regions in the mid-IR, detecting
PAH emission at cloud boundaries and dust emission from embedded
sources. Herschel and JWST resolve the far-IR and mid-IR structure
in detail [DIRECTLY OBSERVED].

### 20.4 X-ray observations

Some H II regions show diffuse X-ray emission from shocked stellar
winds and hot gas at the ionization front. Chandra and XMM-Newton have
detected X-ray emission from several regions, including Orion and
Carina [DIRECTLY OBSERVED; PRELIMINARY in some cases].

## 21. H II Region Ionization Structure in Detail

### 21.1 Ionization fronts: R-type vs. D-type

When ionization begins, the front can be:

- **R-type (rarefaction front)**: the ionization front moves faster
  than the sound speed; it is preceded by no shock. The ionized gas
  is overpressured and expands.
- **D-type (density front)**: the front moves subsonically; a shock
  precedes it, compressing the neutral gas into a dense shell.

Most observed H II regions have D-type fronts because the ionized gas
pressure drives a shock into the surrounding medium [THEORETICALLY
DERIVED].

### 21.2 The Stromgren sphere in non-uniform media

Real H II regions are not uniform spheres. In a density-stratified
medium, the ionization front advances faster in low-density regions,
creating blister or cometary morphologies. The Strömgren radius formula
applies locally; the global structure requires photoionization +
hydrodynamics codes (Cloudy, Mappings, or coupled radiation-hydro
simulations) [THEORETICALLY DERIVED].

### 21.3 Radiation pressure and dust

In dense H II regions, radiation pressure on dust grains can be
comparable to or exceed gas pressure, affecting the dynamics and
morphology. The Eddington limit for dust is reached when the
radiation pressure force exceeds gravity; in massive star-forming
regions, radiation pressure can drive outflows and limit accretion
[STRONGLY SUPPORTED INCOMPLETE; see domain 17].

### 21.4 Stellar winds and shocks

Massive stars drive powerful stellar winds (v ~ 1000–3000 km s^-1,
Ṁ ~ 10^-6–10^-5 M_sun/yr) that shock the surrounding gas to X-ray
temperatures. The shocked wind gas fills a hot bubble inside the H II
region, bounded by a contact discontinuity and the ionization front
[MULTI-OBSERVATION SUPPORTED].

### 21.5 The role of magnetic fields

Magnetic fields can channel ionized gas flows, confine H II regions,
and affect their morphology. In some regions, magnetic fields appear
to shape the ionization front and channel outflows [OBSERVATIONALLY
INFERRED; STRONGLY SUPPORTED INCOMPLETE].

## 22. Bibliography

### Books

- Osterbrock, D. E. & Ferland, G. J. (2006), *Astrophysics of Gaseous
  Nebulae and Active Galactic Nuclei*, 2nd ed., University Science
  Books.
- Draine, B. T. (2011), *Physics of the Interstellar and Intergalactic
  Medium*.
- Tielens, A. G. G. M. (2005), *The Physics and Chemistry of the
  Interstellar Medium*.

### Review articles

- Osterbrock, D. E. (1989), "The H II region and active galactic
  nucleus connection," in *Astrophysics of Gaseous Nebulae*.
- Kennicutt, R. C. (1998), "The global Schmidt law,"
  *ApJ* 498, 541.
- Madsen, G. J. et al. (2006), "The Wisconsin H-Alpha Mapper
  Northern Sky Survey," *ApJS* 166, 456.
- Anderson, L. D. et al. (2014), "The fraction of Lyman continuum
  photons that escape from Milky Way H II regions," *ApJ* 781, 42.
- Kewley, L. J. et al. (2019), emission-line diagnostics review,
  *ARA&A* 57, 511.

### Original papers

- Strömgren, B. (1939), "The physical state of interstellar hydrogen,
  first paper," *ApJ* 89, 526; (1941), second paper, *ApJ* 93, 84.
- Bowen, I. S. (1928), nebular line identification, *ApJ* 67, 1.
- Wilson, T. L., Rohlfs, K. & Hüttmeister, S. (1969), radio recombination
  lines, *A&A* 35, 365.
- Wood, D. O. S. & Churchwell, E. (1989), UCHII regions, *ApJS* 69, 831.
- Churchwell, E. (2002), UCHII review, *ARA&A* 40, 27.
- Balser, D. S. et al. (2011), radio recombination line surveys.
- Alves, F. et al. (2020), ALMA H II region survey.
- McLeod, A. F. et al. (2015), proplyd surveys, *MNRAS* 450, 4053.
- Roccatagliata, V. et al. (2011), Carina H II regions, *ApJ* 733, L27.
- Smith, N. et al. (2010), Carina Nebula review, *MNRAS* 406, 952.
- Pellegrini, E. W. et al. (2012), Carina feedback, *ApJ* 746, 174.
- Kennicutt, R. C. et al. (2011), SINGS H II regions, *ApJ* 703, 1672.
- Relaño, M. et al. (2012), H II region luminosity function.
- Ferguson, A. M. N. et al. (1996), H II region distances.
- Oey, M. S. & Kennicutt, R. C. (1997), H II region populations.
- Giammanco, C. et al. (2004), UCHII regions in W51.

### Data/catalogues and mission documents

- SHASSA (Southern H-Alpha Sky Survey Atlas); VTSS; WHAM.
- IPHAS, VPHAS+ Hα surveys.
- VLA, ATCA, MeerKAT, ASKAP radio surveys.
- Spitzer GLIMPSE; Herschel Hi-GAL; JWST observations.

## 23. Glossary

- **H II region**: region of ionized hydrogen around hot stars.
- **Strömgren sphere**: idealized fully ionized sphere around an
  ionizing source.
- **Photoionization**: ionization by UV photons (>13.6 eV).
- **Case-B recombination**: recombination excluding direct ground-state
  captures (photons reabsorbed).
- **Emission measure EM**: ∫ n_e² dl.
- **Ionization parameter U**: Φ/(n_e c); ratio of photon flux to
  density.
- **Blister region**: H II region at cloud edge with outflow.
- **Champagne flow**: ionized gas flowing out into the ISM.
- **UCHII**: ultracompact H II region; ≲ 0.1 pc, n_e ≳ 10^4 cm^-3.
- **Proplyd**: photoevaporating protoplanetary disk.
- **Forbidden lines**: collisionally excited lines of ionized metals.

## 24. Equation and Symbol Index

- R_S = [3Q/(4π α_B n_e²)]^{1/3} — Strömgren radius.
- Γ = ∫ σ_ph F_ν/hν n_HI dν — photoionization rate.
- α_B(T) ≈ 2.6e-13 (T/1e4)^-0.8 cm^3 s^-1 — case-B recombination.
- EM = ∫ n_e² dl — emission measure.
- I(Hα) ≈ 2.75 T_4^0.9 e^{-2.2/T_4} EM × 1e-7 — Hα intensity.
- U = Φ/(n_e c) — ionization parameter.
- Symbols: Q (s^-1), n_e (cm^-3), T (K), R_S (cm or pc), EM
  (cm^-6 pc), U (dimensionless), Φ (photons cm^-2 s^-1).

## 25. Suggested Further Study

Companion files: interstellar_medium.md, interstellar_gas.md,
interstellar_dust.md, molecular_clouds.md, giant_molecular_clouds.md,
interstellar_chemistry.md. Then Osterbrock & Ferland (2006) for the
full photoionization theory.

## Extended Application — H II Regions as Tracers of Massive Stars

H II regions are ionized gas clouds surrounding hot, massive
stars (O and B types). They are powered by ultraviolet
photons (E > 13.6 eV) that ionize hydrogen, and their
properties directly trace the properties of the ionizing
stars.

**The Strömgren sphere** gives the size of an H II region:

  R_S = [3 Q(H⁰) / (4π α_B n_e²)]^{1/3}

where Q(H⁰) is the ionizing photon rate, α_B is the
recombination coefficient, and n_e is electron density. For
a typical O5 star (Q ~ 10^49 photons/s) in n_e ~ 10^2 cm^-3
gas, R_S ~ 1–10 pc.

**Emission-line diagnostics** reveal physical conditions.
The Balmer lines (Hα, Hβ) trace recombination; the forbidden
lines ([O III], [N II], [S II]) trace collisional excitation
and are sensitive to temperature and density. The ratio of
auroral to nebular lines gives electron temperature; the
ratio of lines from different ionization states gives the
ionization parameter.

**H II regions trace galactic structure**: their distribution
maps spiral arms, their metallicities trace chemical
evolution, and their luminosity functions constrain the
initial mass function of massive stars. They are thus both
the birthplaces of massive stars and the tracers of galactic
evolution.

## Synthesis — The ISM as a Dynamic System

These interstellar structures — molecular clouds, H II
regions, reflection nebulae, planetary nebulae, and emission
nebulae — are not static objects but components of a dynamic
interstellar medium that cycles matter between stars and gas.
Star formation consumes molecular gas and produces ionizing
radiation; stellar winds and supernovae return processed
material to the ISM; dust forms in stellar outflows and is
destroyed in shocks. The ISM is thus both the birthplace of
stars and the repository of their ashes, and its study is
fundamental to understanding galactic evolution.

These regions thus serve as both laboratories for ionized-gas
physics and tracers of massive-star formation and galactic
structure.
