---
domain_id: AA-16-266
title: Interstellar Gas — Atomic, Molecular, and Ionized Components
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-ism
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED, OBSERVATIONALLY INFERRED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/16_INTERSTELLAR_MEDIUM/266_interstellar_gas.md
document_type: document
last_reviewed: 2026-11-24
---

# Interstellar Gas — Atomic, Molecular, and Ionized Components

## Abstract

Interstellar gas is the gaseous constituent of the interstellar medium,
existing in three principal forms: neutral atomic hydrogen (traced by the
21-cm line), molecular hydrogen and heavier molecules (traced by
millimetre/sub-millimetre rotational lines and dust continuum), and
ionized gas (H II regions and the diffuse warm/hot ionized media). This
treatise examines the physical states, tracers, thermodynamics, and
astrophysical roles of each gas component, with emphasis on the hydrogen
chemistry that governs the atomic-to-molecular transition, the
recombination and ionization physics of ionized gas, and the observable
signatures used to map each component across the Galaxy.

## Keywords

neutral hydrogen; H I 21-cm line; molecular hydrogen; H2; ionized gas;
recombination lines; Strömgren sphere; spin temperature; emission
measure; column density; photoelectric heating; cosmic-ray ionization

## 1. Definition and Scope

Interstellar gas comprises hydrogen (by far the dominant species by mass,
~70% of ISM mass) and helium (~28%), with metals contributing ~1–2% of
the mass but dominating the cooling through their line emission. The gas
exists in distinct thermodynamic and chemical states:

- **Neutral atomic gas (H I)**: T ≈ 50–8,000 K, n_H ≈ 0.1–100 cm^-3.
- **Molecular gas (H2 and trace molecules)**: T ≈ 10–50 K in dark clouds,
  up to ~10^3 K in shocked regions; n ≳ 100 cm^-3, up to 10^7 cm^-3 in
  hot cores.
- **Ionized gas (H II, WIM, HIM)**: T ≈ 8,000 K (photoionized) to
  10^6–10^7 K (collisionally ionized hot gas).

The relative proportions vary with environment: the inner Galaxy is
molecular-dominated, the outer Galaxy atomic-dominated, and the halo
ionized/ hot.

## 2. Historical Origins

- **1904**: Hartmann's stationary Ca II absorption lines toward δ Ori
  provided the first evidence for interstellar gas.
- **1919–1922**: Heger and others identified additional interstellar
  lines (Na I D, CH, CN); Merrill (1934) catalogued diffuse interstellar
  bands (DIBs).
- **1945–1951**: van de Hulst predicted the 21-cm hyperfine line;
  Ewen & Purcell (1951) detected it, and Dutch (Oort, Muller, van de
  Hulst) and Australian (Kerr, Hindman) groups mapped it.
- **1956–1960s**: radio recombination lines and free–free continuum
  revealed ionized gas; optical emission-line surveys mapped H II
  regions.
- **1970**: Wilson, Jefferys & Penzias detected CO J=1–0 in Orion,
  opening the molecular-gas era.
- **1970s–present**: extensive molecular-line surveys (CO, 13CO, C18O,
  CS, NH3, H2O masers), far-UV absorption of H2 and deuterated species
  (FUSE, HST), and sub-mm continuum surveys (Herschel, Planck, ground-
  based bolometer arrays) built the modern census.

## 3. Physical Principles

### 3.1 Neutral atomic hydrogen and the 21-cm line

The ground state of H splits into hyperfine levels via the interaction of
the electron and proton magnetic moments. The upper level (spins parallel)
lies 5.9 µeV above the lower level, corresponding to λ = 21.106 cm,
ν = 1420.4058 MHz. The spontaneous emission coefficient is tiny
(A ≈ 2.85 × 10^-15 s^-1), so the line is seen in emission only because of
the enormous column of H I; in absorption it appears against bright
continuum sources (pulsars, H II regions, extragalactic sources).

The observed brightness temperature depends on the **spin temperature**
T_s, the excitation temperature of the hyperfine levels:

T_b = T_s (1 − e^−τ) + T_c e^−τ   (for absorption against continuum T_c)

where τ is the line optical depth. In the optically thin limit,
T_b ≈ τ T_s. The spin temperature is set by collisions (with electrons,
protons, and H atoms) and by Lyman-α scattering; in most of the CNM it
equals the kinetic temperature, while in low-density WNM it can be
pulled toward the radiation temperature (~a few K background + Lyman-α).

The column density of H I is obtained from the integrated optical depth:

N_HI = 1.823 × 10^18 ∫ T_s τ(v) dv   [cm^-2, v in km s^-1]

(DERIVED from the radiative transfer equation; standard relation used by
all H I surveys.)

### 3.2 Molecular hydrogen

H2 is homonuclear: no permanent electric dipole, so rotational transitions
are quadrupole (weak), and the lowest rotational transition J=2→0 lies
at 28 µm (vibrationally excited H2 is seen in the IR). Cold H2 (T < 100 K)
is essentially invisible in emission; its presence is inferred from:

- **CO emission**: CO is the second-most-abundant molecule (X(CO) =
  N(CO)/N(H2) ≈ 10^-4 in Galactic clouds) and has a strong dipole;
  its J=1–0 line at 115.271 GHz is the standard tracer.
- **Dust continuum**: at high column densities (A_V ≳ 3 mag) dust
  emission traces the total gas column.
- **UV absorption**: H2 Lyman and Werner bands in the far-UV toward
  bright stars (FUSE, HST) directly measure N(H2) along pencil-beam
  sightlines [DIRECTLY OBSERVED].

The H/H2 transition occurs where the dust-shielded rate of H2 formation
on grain surfaces balances photodissociation. The characteristic column
density for the transition is A_V ≈ 0.1–0.2 mag for solar-metallicity gas
[THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED].

### 3.3 Ionized gas

Ionization balance is set by the competition between photoionization and
recombination. For a pure hydrogen plasma:

α_B(T) n_e n_p = ∫ (photoionization rate)

where α_B ≈ 2.6 × 10^-13 (T/10^4 K)^-0.8 cm^3 s^-1 is the case-B
recombination coefficient (recombinations directly to the ground state
produce photons that are reabsorbed). The equilibrium temperature of
photoionized gas is set where heating (photoelectron energy deposition)
equals cooling (recombination + collisional excitation of metal lines);
for solar-abundance gas this yields T ≈ 8,000–10,000 K, remarkably
insensitive to conditions [MULTI-OBSERVATION SUPPORTED].

Recombination produces a characteristic spectrum: the Balmer series
(Hα λ6563, Hβ λ4861), Paschen, Brackett lines, and the free–free
(recombination) continuum. Collisionally excited forbidden lines of
metals ([O III] λλ4959,5007; [N II] λλ6548,6583; [S II] λλ6717,6731)
are strong coolants and diagnostics of density and ionization state.

## 4. The Atomic-to-Molecular Transition

The balance between H and H2 is controlled by:

- **Formation**: H2 forms almost exclusively on dust-grain surfaces;
  gas-phase formation via H^- is inefficient at typical ISM conditions.
  The rate per unit volume is R_form ≈ 3 × 10^-17 n_H n(H) cm^-3 s^-1
  for solar-metallicity dust [EMPIRICAL/approximate relation].
- **Photodissociation**: UV photons in the Lyman–Werner bands
  (912–1108 Å) dissociate H2; rate depends on the unshielded radiation
  field and dust extinction.
- **Self-shielding**: at N(H2) ≳ 10^14 cm^-2 (A_V ≳ 0.1), H2 lines become
  optically thick and photodissociation is suppressed.
- **Dust shielding**: continuum extinction by dust further reduces the
  dissociating flux.

The result is a layered structure at cloud surfaces: an outer atomic
layer (PDR), a thin H/H2 transition zone, and a fully molecular interior.
In the solar neighborhood, the transition occurs at visual extinction
A_V ~ 0.5–1 mag; in metal-poor or high-radiation environments it shifts
[THEORETICALLY DERIVED; observations via HI self-absorption and CO maps].

### 4.1 Helium and metals

Helium constitutes ~28% of the ISM mass but is nearly inert chemically;
its ionization state (He I vs. He II) is a diagnostic of the radiation
field hardness in ionized gas. Neutral helium has a metastable 2³S level
that produces the 10830 Å triplet, observed in emission from H II regions
and in absorption toward early-type stars. Metals — C, N, O, Ne, Mg, Si,
S, Fe and the rest — contribute ~1–2% of the mass but dominate the
cooling at all temperatures below ~10^5 K through their fine-structure
and recombination lines. Their gas-phase abundances are depleted onto
dust grains by factors of ~10–100 relative to solar photospheric values;
the depletion pattern is a key diagnostic of grain composition
[DIRECTLY OBSERVED].

### 4.2 Deuterium and isotopologues

Deuterium (D/H ≈ 2.5 × 10^-5 in the local ISM) is destroyed in stellar
nucleosynthesis, so its abundance traces chemical evolution. Deuterated
molecules (HD, DCO+, N2D+, D2CO) are enhanced in cold dense gas by
isotope fractionation at low temperatures; their abundances probe the
evolutionary state and temperature of molecular clouds [DIRECTLY
OBSERVED]. The HD/H2 ratio provides a direct measure of the deuterium
depletion and, in some cases, an independent measure of the H2 column.

## 5. Ionized Gas: H II Regions and the Diffuse Ionized Medium

### 5.1 Classical H II regions

Strömgren (1939) showed that an ionizing source of photon luminosity Q
(s^-1) in uniform gas of density n_e creates a sharply bounded ionized
sphere of radius:

R_S = [ 3 Q / (4π α_B n_e²) ]^(1/3)

**Worked example.** For an O5V star, Q ≈ 4 × 10^49 s^-1; for n_e = 100 cm^-3
and α_B = 2.6e-13 cm^3 s^-1: R_S ≈ [3×4e49 / (4π × 2.6e-13 × 1e4)]^(1/3)
≈ [9.2e58]^(1/3) ≈ 4.5e19 cm ≈ 15 pc. For the Orion Nebula, powered by the
Trapezium's Θ¹ Orionis C (Q ≈ 3–4 × 10^49 s^-1) embedded in denser gas
(n_e ~ 10^3–10^4 cm^-3 in the core), the ionized region is compact
(~few pc) and bright [DIRECTLY OBSERVED].

Inside R_S the gas is nearly fully ionized; outside, neutral. Real H II
regions are density-stratified, clumpy, and often blister-type (ionization
breaking out of a cloud surface), so the sharp-sphere picture is an
idealization [MULTI-OBSERVATION SUPPORTED].

### 5.2 The diffuse ionized gas (DIG) / WIM

Low-density ionized gas fills much of the Galactic disk and extends to
high latitudes. Its Hα emission measures EM = ∫ n_e² dl ~ 1–10 cm^-6 pc
for typical sightlines. The required Lyman-continuum photon budget
exceeds what classical H II regions supply, implying either a large
escape fraction of ionizing photons from H II regions or additional
ionizing sources [CONTESTED; see h_ii_regions.md and domain 265].

### 5.3 Hot ionized gas

Supernova-heated gas at ~10^6 K is fully ionized by collisions. It is
detected via soft X-ray emission and far-UV absorption of highly ionized
metals (O VI, C IV, N V). Its cooling time is long, so it fills much of
the Galactic volume [DIRECTLY OBSERVED].

## 6. Observational Tracers — Detailed

| Component | Tracer | Wavelength/frequency | Notes |
|---|---|---|---|
| H I | 21-cm hyperfine | 1420 MHz | Column density, kinematics, T_s |
| H2 | CO rotational | 115 GHz (J=1–0) | Proxy for H2; X(CO) ≈ 1e-4 |
| H2 (direct) | Lyman/Werner bands | 912–1108 Å (FUV) | N(H2) along sightlines |
| Dust | thermal continuum | FIR/sub-mm | Total gas column at high A_V |
| H II | Hα, radio recombination | 6563 Å; ~5 GHz RRLs | EM, kinematics |
| Forbidden lines | [O III], [N II], [S II], [C II] | optical/IR | Ionization, density, cooling |
| Hot gas | soft X-rays, O VI | 0.1–2 keV; 1032/1038 Å | 10^5–10^7 K gas |
| Molecules | rotational lines | mm/sub-mm | Chemistry, density, temperature |

## 7. Gas Mass Budget of the Milky Way

- Atomic gas (H I): ~4–5 × 10^9 M_sun [MULTI-OBSERVATION SUPPORTED; HI4PI
  and earlier surveys].
- Molecular gas (H2 via CO): ~1–2 × 10^9 M_sun; concentrated in the inner
  Galaxy within ~12 kpc of the center [MULTI-OBSERVATION SUPPORTED; e.g.,
  Dame et al. 2001 CO survey].
- Ionized gas: mass uncertain, ~10^8–10^9 M_sun in the WIM/HIM.
- Total gas ~5–7 × 10^9 M_sun, roughly half the stellar mass (~5 × 10^10
  M_sun in stars+remnants) [OBSERVATIONALLY INFERRED; values are
  survey- and model-dependent].

## 8. Gas Dynamics and Kinematics

- **Differential rotation**: H I 21-cm velocities map the Galactic
  rotation curve; terminal-velocity method gives inner-Galaxy rotation.
- **Spiral structure**: streaming motions and density enhancements trace
  spiral arms in both atomic and molecular gas.
- **High-velocity clouds**: gas at |v_LSR| > ~90 km s^-1, tracing halo
  accretion and the Magellanic Stream [DIRECTLY OBSERVED].
- **Turbulence**: linewidths exceed thermal; the velocity dispersion–size
  relation (σ ∝ L^~0.4–0.5) holds from clouds to the disk [MULTI-OBSERVATION
  SUPPORTED].

## 9. Uncertainties and Open Problems

- The CO-to-H2 conversion factor X_CO varies with environment (factor of
  ~3–10 uncertainty); α_CO in the Galactic center and in low-metallicity
  galaxies is poorly constrained [CONTESTED].
- The fraction of "dark" molecular gas (H2 without CO) is estimated at
  ~30% of the molecular mass from gamma-ray and dust comparisons
  [STRONGLY SUPPORTED INCOMPLETE].
- The origin of the WIM ionizing photon budget is unsettled.
- The 3D distribution of ionized gas, especially the hot phase, is only
  partially mapped.
- The exact spin-temperature coupling in the WNM and the role of Lyman-α
  pumping remain active topics.

## 10. Interdisciplinary Relationships

Gas physics connects to plasma physics (ionized phases), surface physics
(grain-surface H2 formation), quantum mechanics (hyperfine and
rotational transitions), and galactic dynamics (rotation, accretion).
It is the substrate for astrochemistry (domain 274–275) and the fuel for
star formation (domain 17). It also absorbs and reprocesses radiation
from stars, AGN, and the CMB, making it central to observational
cosmology foreground modeling.

## 11. Major Contributors

Hendrik van de Hulst (21-cm prediction), Ewen & Purcell and the Dutch and
Australian groups (detection and early mapping), Jan Oort (Galactic
structure, high-velocity clouds), Donald Penzias, Robert Wilson, Keith
Jefferys (CO discovery), Ed Solomon (CO as H2 tracer, X_CO), Bruce Draine
(H2 formation theory), Eve Ostriker and Chris McKee (turbulent ISM), and
many observers who built the surveys (Dame et al., Dame, Hartmann &
Thaddeus 2001; HI4PI Collaboration 2016).

## 12. Important Objects and Systems

- **Orion Nebula (M42)**: nearest massive H II region, ~400 pc; ionized by
  the Trapezium cluster.
- **Orion A/B molecular clouds**: the nearest giant molecular complexes;
  Orion A hosts the Orion Nebula and integral-shaped filament.
- **Taurus Molecular Cloud**: nearest low-mass star-forming region, ~140 pc.
- **Carina Nebula (NGC 3372)**: giant H II region + molecular complex at
  ~2.3 kpc, powered by η Carinae and the Trumpler 14/16 clusters.
- **Eagle Nebula (M16)**: H II region + molecular cloud at ~1.7 kpc;
  famous for the "Pillars of Creation" imaged by HST.
- **Local Interstellar Cloud**: warm partially ionized gas surrounding
  the Sun, detected in UV absorption.
- **Magellanic Stream**: vast stream of neutral gas being accreted by the
  Milky Way from the Magellanic Clouds.

## 13. Representative Case Studies

### 13.1 The Orion Nebula

At ~400 pc, M42 is the closest region of massive star formation. The
Trapezium's Θ¹ Ori C (O6V, Q ≈ 3–4 × 10^49 s^-1) ionizes a blister H II
region on the near surface of the Orion A molecular cloud. HST resolved
proplyds — photoevaporating protoplanetary disks — and elephant trunks;
ALMA images disks and filaments; the region calibrates photoionization,
PDR physics, and X_CO in a well-studied environment [DIRECTLY OBSERVED].

### 13.2 The Taurus molecular cloud

At ~140 pc, Taurus is the nearest low-mass star-forming region, dominated
by atomic and molecular gas with no massive stars. Its quiescent cores,
filaments, and distributed low-mass star formation make it a benchmark for
turbulent fragmentation and the initial conditions of star formation
[DIRECTLY OBSERVED].

### 13.3 The Carina Nebula

NGC 3372 at ~2.3 kpc is one of the Galaxy's largest H II regions and a
molecular complex forming hundreds of stars, including η Carinae (a
luminous blue variable / candidate future supernova). It illustrates the
feedback of massive stars on their natal cloud [DIRECTLY OBSERVED].

### 13.4 The Eagle Nebula (M16)

At ~1.7 kpc, M16 hosts the famous "Pillars of Creation" — dense
molecular columns photoevaporated by the young cluster NGC 6611. HST
imaged the pillars in 1995 and 2014; ALMA mapped their internal structure
and star formation. M16 demonstrates the interplay between ionizing
radiation, molecular gas, and triggered star formation at a cloud
boundary [DIRECTLY OBSERVED].

### 13.5 The Magellanic Stream

The Magellanic Stream is a ~200°-long stream of neutral hydrogen and
stellar debris extending from the Magellanic Clouds, produced by tidal
and ram-pressure stripping as the Clouds orbit the Milky Way. It is the
most prominent high-velocity cloud complex and a major channel of gas
accretion onto the Galaxy [DIRECTLY OBSERVED; see domain 282].

## 14. Mathematical Foundations

### 14.1 21-cm radiative transfer

For a two-level atom, the brightness temperature observed toward a cloud
with spin temperature T_s, optical depth τ_ν, and background continuum
T_c(ν) is:

T_b(ν) = T_s (1 − e^−τ_ν) + T_c(ν) e^−τ_ν.

In emission against negligible background, T_b → T_s(1−e^−τ); in the
optically thin limit, T_b ≈ τ T_s. The column density follows as
N_HI = 1.823 × 10^18 ∫ T_s τ(v) dv cm^-2. Dimensional check: T_s τ dv has
units K · km s^-1; the constant converts to cm^-2 [DERIVED].

### 14.2 H2 formation and photodissociation balance

In steady state, the H2 abundance is set by

R_form n_H n(H) = R_photodiss × n(H2)

The transition column density where self-shielding becomes effective is
N(H2) ~ 10^14 cm^-2, corresponding to A_V ~ 0.1 mag [THEORETICALLY
DERIVED].

### 14.3 Ionization balance and Strömgren radius

R_S = [3Q/(4π α_B n_e²)]^{1/3}, derived by equating the ionizing photon
rate to the total recombination rate in the sphere (worked example in
§5.1). This is an approximation assuming uniform density, pure hydrogen,
and on-the-spot approximation for recombination photons [approximation].

### 14.4 Emission measure

EM = ∫ n_e² dl (cm^-6 pc). Hα surface brightness relates to EM via
I(Hα) ≈ 2.75 T_4^0.9 e^−2.2/T_4 EM × 10^-7 erg s^-1 cm^-2 sr^-1
(approximate; depends on atomic data) [EMPIRICAL relation]. For EM = 1
cm^-6 pc, the predicted Hα intensity is faint — explaining why the WIM
requires large filling factors to be seen [DERIVED].

## 15. Physical Mechanisms

- **Photoelectric heating** on dust grains: dominant in neutral gas; rate
  depends on the FUV radiation field and grain properties.
- **Photoionization heating**: dominant in ionized gas; photoelectron
  excess energy thermalizes.
- **Cosmic-ray ionization**: primary and secondary ionization heats gas;
  crucial in shielded molecular interiors where UV cannot penetrate.
- **Collisional excitation cooling**: fine-structure lines ([C II], [O I],
  [Si II]) in neutral gas; recombination and collisionally excited lines
  in ionized gas; rotational lines in molecules.
- **Charge exchange and ion-molecule reactions**: couple ionization state
  to chemistry (see domains 274–275).

## 16. Theoretical Models

- **Two-phase neutral ISM** (Field, Goldsmith & Habing 1969; Wolfire et
  al. 1995, 2003): heating/cooling balance yields CNM and WNM branches.
- **Three-phase ISM** (McKee & Ostriker 1977): supernova blast waves
  cycle gas between cold, warm, and hot phases.
- **Photodissociation region models** (Tielens & Hollenbach 1985): layered
  H/H2/CO structure at cloud surfaces.
- **Photoionization codes** (Cloudy — Ferland et al.; Mappings III —
  Sutherland et al.): compute ionization, thermal, and emission
  structure of H II regions and the DIG.
- **Turbulent ISM models** (e.g., Ostriker, McKee & Field 1999; Kim &
  Ostriker 2017): treat the ISM as a turbulent magnetized fluid rather
  than discrete phases.

## 17. Current Research

- ALMA and NOEMA resolve molecular cloud structure and chemistry at
  ~100 AU scales; JWST probes embedded sources and ices.
- Large HI surveys (HI4PI, GASS, EBHIS) and CO surveys ( Dame et al.;
  SEDIGISM, CHIMPS) build 3D maps.
- FUSE/HST/COS far-UV spectroscopy measures H2, HD, and highly ionized
  species along many sightlines.
- eROSITA maps hot gas; Planck maps dust polarization; Fermi-LAT traces
  cosmic-ray–gas interactions.

## 18. Major Discoveries — Summary

| Discovery | Evidence |
|---|---|
| Interstellar absorption lines (Hartmann 1904) | DIRECTLY OBSERVED |
| Interstellar extinction/reddening (Trumpler 1930) | DIRECTLY OBSERVED |
| 21-cm line (Ewen & Purcell 1951) | DIRECTLY OBSERVED |
| CO in space (Wilson et al. 1970) | DIRECTLY OBSERVED |
| Two-phase neutral ISM (Field et al. 1969) | THEORETICALLY DERIVED |
| Three-phase ISM (McKee & Ostriker 1977) | THEORETICALLY DERIVED |
| Hot ionized phase via soft X-rays | DIRECTLY OBSERVED |
| Dark molecular gas fraction | OBSERVATIONALLY INFERRED |
| WIM ionizing photon budget | CONTESTED |

## 19. Detailed Observational Evidence

### 19.1 21-cm surveys and the atomic sky

The HI4PI survey (EBHIS + GASS, 2016) mapped the entire sky in H I at
~16 arcmin resolution. It revealed: (a) the Galactic rotation curve out
to large radii; (b) high-velocity clouds and the Magellanic Stream;
(c) small-scale structure down to arcminute scales via absorption
against compact sources; (d) the vertical distribution of atomic gas with
scale height ~400–700 pc. Earlier surveys (Leiden–Dwingeloo, Hartmann &
Burton 1997) established the basic picture. The Leiden/Argentine/Bonn
(LAB) survey and the Parkes Galactic All-Sky Survey (Gaensler et al.
2008) added southern-sky and faint-gas coverage [DIRECTLY OBSERVED].

### 19.2 Molecular surveys

The CfA/University of Colorado CO survey (Dame, Hartmann & Thaddeus
2001) mapped the inner Galaxy in 12CO J=1–0 at 8.4 arcmin resolution,
establishing the molecular mass distribution and the molecular ring.
The COMPLETE survey added 13CO and C18O. More recent surveys — SEDIGISM
(APEX, southern Galactic plane), CHIMPS (IRAM, inner Galaxy), and the
FCRAO Outer Galaxy Survey — extend coverage to the outer Galaxy and
higher-J lines. ALMA and NOEMA resolve individual clouds at ~0.1 pc and
below [DIRECTLY OBSERVED].

### 19.3 Ionized gas surveys

Optical surveys (SHASSA, WHAM, VTSS, IPHAS/VPHAS) map diffuse Hα across
the sky; the Wisconsin H-Alpha Mapper (WHAM) provides velocity-resolved
spectra revealing the kinematics of the DIG. Radio recombination-line
surveys (e.g., the GBT HRDS) map ionized gas independently of extinction.
FUSE and HST/COS far-UV spectra measure H2, HD, and highly ionized
metals toward hundreds of sightlines [DIRECTLY OBSERVED].

### 19.4 Far-infrared and sub-millimetre

Herschel (PACS/SPIRE) and Planck mapped thermal dust emission across
the Galaxy, providing gas column density maps complementary to CO and
HI. The [C II] 158 µm line (SOFIA/upGREAT, Herschel) traces the cool
neutral and weakly ionized gas at cloud surfaces. Sub-mm continuum from
ground-based arrays (SCUBA-2, LABOCA, ALMA) resolves dense cores
[DIRECTLY OBSERVED].

## 20. Gas in Different Galactic Environments

- **Inner Galaxy (R ≲ 4 kpc)**: molecular-dominated; high densities,
  strong turbulence, elevated cosmic-ray ionization rates, extreme
  conditions in the Central Molecular Zone (CMZ).
- **Solar neighborhood (R ≈ 8 kpc)**: mix of atomic, molecular, and
  ionized gas; the Local ISM is a warm partially ionized cloudlet
  embedded in the Local Hot Bubble.
- **Outer Galaxy (R ≳ 12 kpc)**: atomic-dominated; declining metallicity
  and molecular fraction; still forming stars but at lower efficiency.
- **High-velocity clouds and halo**: low-metallicity infalling gas;
  the Magellanic Stream is the most prominent example.
- **Galactic center region**: extreme densities, temperatures, and
  velocity dispersions; the CMZ contains ~10-20% of the Galaxy's
  molecular mass in a region ~500 pc across [OBSERVATIONALLY INFERRED].

## 21. Gas Thermal Balance in Detail

### 21.1 Heating–cooling equilibrium curves

The thermal state of interstellar gas is determined by the balance of
heating Γ (erg s^-1 cm^-3 or per H atom) and cooling Λ(T) (erg cm^3
s^-1). Plotting pressure P/k_B = n T versus density n produces the
classic two-phase diagram of Wolfire et al. (1995, 2003): at pressures
below ~P_min/k_B ≈ 10^3 K cm^-3 only the warm phase is stable; at higher
pressures both cold (~80 K) and warm (~8000 K) solutions exist, separated
by a thermally unstable branch at intermediate temperatures (~300–5000 K)
[THEORETICALLY DERIVED; MULTI-OBSERVATION SUPPORTED]. The bistability
explains why CNM and WNM coexist at similar pressures.

### 21.2 The unstable branch

Gas on the unstable branch has d(Λ−Γ)/dT < 0 — perturbations grow. The
Field (1965) thermal instability grows on a timescale

t_TI ≈ (γ−1) / (d ln Λ_net/dt)  ~ k_B T / (n Λ_net)

which is shorter than the cooling time; in practice, turbulence and
magnetic fields modify the growth. The instability is believed to drive
the multiphase structure of the diffuse ISM [THEORETICALLY DERIVED].

### 21.3 Cosmic-ray heating and ionization

Cosmic rays penetrate all phases and provide a nearly uniform ionization
rate. The primary ionization rate per H atom is ζ ≈ 2 × 10^-16 s^-1 in
diffuse gas (measured via H3+ absorption toward ζ Per and other sightlines
by Indriolo & McCall 2012) and is higher (~10^-15–10^-14 s^-1) in dense
clouds near massive-star-forming regions [DIRECTLY OBSERVED]. Secondary
electrons from the primary ionization cascade deposit ~20–40 eV per
ionization as heat. In molecular gas where UV is attenuated, cosmic-ray
heating is often the dominant heat source, keeping dense cores at ~10 K
rather than letting them cool to the CMB temperature [MULTI-OBSERVATION
SUPPORTED].

### 21.4 Photoelectric heating efficiency

The photoelectric heating rate per H atom is

Γ_PE ≈ 1.3 × 10^-24 ε G_0 n_H  erg s^-1  (approximate)

where G_0 is the far-UV radiation field in units of the Habing field and
ε the heating efficiency (~0.05 in diffuse gas, lower in dense gas where
grains are more positively charged). This heating dominates the neutral
phases [EMPIRICAL relation; Wolfire et al. 1995].

## 22. Gas Diagnostic Ratios and Physical Diagnostics

- **[S II] λ6717/λ6731**: density diagnostic for ionized gas; ratio
  sensitive to n_e in range ~10–10^4 cm^-3.
- **[O III] λ5007/Hβ, [N II] λ6583/Hα**: ionization-parameter
  diagnostics distinguishing H II regions, planetary nebulae, and AGN.
- **[C II] 158 µm / CO(1–0)**: diagnostic of PDR vs. molecular gas;
  high ratio indicates UV-illuminated surfaces.
- **HI self-absorption (HISA)**: cold H I seen in absorption against
  warmer background emission; traces CNM in front of molecular clouds.
- **H2 UV absorption**: direct N(H2) measurement; rotational level
  populations give excitation temperature.
- **Dust-to-gas ratio**: D/G ≈ 0.01 by mass in the solar neighborhood;
  used to infer total gas column from extinction or FIR emission.

## 23. Bibliography

### Books

- Draine, B. T. (2011), *Physics of the Interstellar and Intergalactic
  Medium*, Princeton University Press.
- Dyson, J. E. & Williams, D. A. (1997), *The Physics of the
  Interstellar Medium*, 2nd ed.
- Tielens, A. G. G. M. (2005), *The Physics and Chemistry of the
  Interstellar Medium*, Cambridge University Press.
- Spitzer, L. (1978), *Physical Processes in the Interstellar Medium*.

### Review articles

- McKee, C. F. & Ostriker, J. P. (1977), *ApJ* 218, 148.
- Wolfire, M. G. et al. (2003), *ApJ* 587, 278 (two-phase model update).
- Cox, D. P. (2005), *ARA&A* 43, 337 (three-phase ISM review).
- Draine, B. T. (2011), *ASSP* 34, 213 (H2 formation review).
- Bolatto, A. D., Wolfire, M. & Leroy, A. K. (2013), "The CO-to-H2
  conversion factor," *ARA&A* 51, 207.

### Original papers

- Hartmann, J. (1904), *ApJ* 19, 268.
- Trumpler, R. J. (1930), *Lick Obs. Bull.* 420.
- van de Hulst, H. C. (1945), *Naturwiss.* 33, 8.
- Ewen, H. I. & Purcell, E. M. (1951), *Nature* 168, 356.
- Wilson, R. W., Jefferys, W. H. & Penzias, A. A. (1970), *ApJ* 161, L43.
- Field, G. B., Goldsmith, D. W. & Habing, H. J. (1969), *ApJ* 155, L149.
- McKee, C. F. & Ostriker, J. P. (1977), *ApJ* 218, 148.
- Strömgren, B. (1939), *ApJ* 89, 526; (1941), *ApJ* 93, 84.
- Dame, T. M., Hartmann, D. & Thaddeus, P. (2001), *ApJ* 547, 792 (CO survey).
- Dame, T. M. & Thaddeus, P. (2022), updated CO survey of the Milky Way.
- HI4PI Collaboration (2016), *A&A* 594, A116.
- Gaensler, B. M. et al. (2008), "The Parkes Galactic All-Sky Survey," *PASA* 25, 184.
- Hartmann, D. & Burton, W. B. (1997), *Atlas of Galactic Neutral Hydrogen*, Cambridge.
- Wolfire, M. G. et al. (1995), *ApJ* 443, 152; (2003), *ApJ* 587, 278.
- Field, G. B. (1965), "Thermal instability," *ApJ* 142, 531.
- Indriolo, N. & McCall, B. J. (2012), cosmic-ray ionization rate via H3+, *ApJ* 745, 91.
- Tielens, A. G. G. M. & Hollenbach, D. (1985), PDR models, *ApJ* 291, 722.
- Ferland, G. J. et al. (2013), Cloudy photoionization code, *RMxAA* 49, 137.
- Sutherland, R. S. & Dopita, M. A. (1993), Mappings III, *ApJS* 88, 253.
- Savage, B. D. et al. (2003), FUSE H2 survey, *ApJS* 146, 125.
- Shull, J. M. et al. (2000), FUSE H2 survey, *ApJ* 538, L73.

### Data/catalogues and mission documents

- HI4PI Collaboration (2016), *A&A* 594, A116.
- Dame, Hartmann & Thaddeus (2001) CO survey; Dame & Thaddeus (2022)
  updated CO survey.
- SEDIGISM, CHIMPS, FCRAO surveys.
- FUSE and HST/COS H2 surveys (e.g., Savage et al. 2003; Shull et al. 2000).
- Planck Collaboration dust maps; WHAM/SHASSA/VTSS Hα surveys.

## 24. Glossary

- **H I / H I 21-cm**: neutral atomic hydrogen and its hyperfine line.
- **Spin temperature T_s**: excitation temperature of the 21-cm levels.
- **Column density N**: number of atoms per unit area along the
  line of sight (cm^-2).
- **Emission measure EM**: ∫ n_e² dl, cm^-6 pc.
- **X_CO / α_CO**: CO-to-H2 conversion factor.
- **PDR**: photodissociation region at cloud surfaces.
- **DIG / WIM**: diffuse ionized gas / warm ionized medium.
- **Strömgren sphere**: idealized ionization boundary around an ionizing
  source.
- **Self-shielding**: suppression of H2 photodissociation by line
  saturation at high column density.

## 25. Equation and Symbol Index

- T_b = T_s(1−e^−τ) + T_c e^−τ — 21-cm brightness temperature.
- N_HI = 1.823e18 ∫ T_s τ(v) dv — H I column density.
- R_S = [3Q/(4π α_B n_e²)]^{1/3} — Strömgren radius.
- EM = ∫ n_e² dl — emission measure.
- α_B(T) ≈ 2.6e-13 (T/1e4)^-0.8 cm^3 s^-1 — case-B recombination
  coefficient (approximate power law).
- X(CO) ≈ 1e-4 — CO-to-H2 abundance ratio (approximate, environment-
  dependent).
- Symbols: n_H, n_e, T_s, τ_ν, T_c, Q, α_B, R_S, N(H2), A_V, EM.

## 26. Suggested Further Study

Companion files: interstellar_medium.md (domain 265), molecular_clouds.md,
giant_molecular_clouds.md, h_ii_regions.md, interstellar_dust.md,
interstellar_chemistry.md, interstellar_magnetic_fields.md,
cosmic_rays_in_the_ism.md. Then Draine (2011) and Tielens (2005) for
full development.
