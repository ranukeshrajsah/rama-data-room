---
domain_id: AA-31-001
title: Astronomical and Physical Constants — Definitions, History, Values, and Use
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-constants
evidence_labels: [DIRECTLY OBSERVED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, CONTESTED, STRONGLY SUPPORTED INCOMPLETE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/31_ASTRONOMICAL_CONSTANTS/CONSTANTS.md
document_type: document
last_reviewed: 2026-11-24
---

# Astronomical and Physical Constants — Definitions, History, Values, and Use









## Abstract

Physical constants are the invariant quantities that connect the mathematics
of physical law to the measurable properties of the universe. In astronomy
they serve three distinct roles: as exact definitional anchors (the speed of
light, Planck's constant, the astronomical unit), as high-precision measured
quantities that carry the fundamental physics of atomic and nuclear systems
(the fine-structure constant, particle masses, the gravitational constant),
and as observational parameters of the cosmos itself (the Hubble constant,
CMB temperature, cosmological density parameters). This treatise reviews each
constant group tabulated in `constants.csv`, explains the definition and
history of measurement, distinguishes exact SI-defined values from measured
quantities with realistic uncertainties, and documents how each is used in
astrophysical work. The 2019 SI redefinition fixed seven constants exactly;
everything else remains an experimental quantity whose best values come from
the CODATA least-squares adjustments (2018 and 2022), IAU resolutions, JPL
ephemerides, and cosmological parameter fits.

**Keywords:** fundamental constants, CODATA, SI 2019, astronomical unit,
parsec, solar constants, cosmological parameters, Hubble tension, critical
density, Planck 2018, IAU resolutions.

## 1. Scope and how to read this treatise

The companion file `constants.csv` is the machine-readable master table; this
treatise explains the *why* behind each row. Sections follow the constant
groups in the CSV:

1. Exact SI-defined constants (§2)
2. Measured fundamental constants of physics (§3)
3. Atomic, nuclear, and particle constants (§4)
4. Length and distance scales of astronomy (§5)
5. Solar and stellar reference values (§6)
6. Planetary constants (§7)
7. Cosmological and CMB parameters (§8), including the Hubble tension

The final sections cover the history of the metrology (§9), a summary table
of which constants are exact versus measured (§10), known tensions and
uncertainties (§11), and the bibliography (§12).

## 2. Exact SI-defined constants (EXACT_DEFINED)

Since the 2019 redefinition of the International System of Units, seven
constants are fixed *by definition* and have zero uncertainty:

| Symbol | Value | Role |
|---|---|---|
| c | 299 792 458 m/s | speed of light in vacuum |
| h | 6.626 070 15 × 10⁻³⁴ J·s | Planck constant |
| ħ = h/2π | 1.054 571 817 × 10⁻³⁴ J·s | reduced Planck constant |
| k_B | 1.380 649 × 10⁻²³ J/K | Boltzmann constant |
| e | 1.602 176 634 × 10⁻¹⁹ C | elementary charge |
| N_A | 6.022 140 76 × 10²³ mol⁻¹ | Avogadro constant |

### Historical development

Before 2019, *all* constants were measured quantities. The speed of light was
fixed as exact much earlier — in 1983 the metre itself was redefined as the
distance light travels in 1/299 792 458 s, fixing c exactly as a consequence
of the definition of the second. The remaining six constants became exact on
20 May 2019 (World Metrology Day), when the SI redefined the kilogram, kelvin,
mole, and ampere in terms of h, k_B, N_A, and e. The defining experiments
had been decades in preparation: the Kibble (watt) balance measured h by
electrical means; the X-ray crystal density (XRCD) method measured N_A by
counting atoms in a silicon crystal; acoustic gas thermometry and
dielectric-constant gas thermometry measured k_B; and the quantum Hall and
single-electron tunnelling experiments measured e.

### Derived exact constants

Several important constants are now *exactly determined* because they are
functions of the SI-defined set:

- **Stefan–Boltzmann constant** σ = 2π⁵k_B⁴/(15h³c²) =
  5.670 374 419 × 10⁻⁸ W m⁻² K⁻⁴ — exact.
- **Wien displacement constant** b = hc/(k_B x_k) =
  2.897 771 955 × 10⁻³ m·K — exact.
- **Molar gas constant** R = k_B N_A = 8.314 462 618 J/(mol·K) — exact.
- **Electronvolt** = e joules = 1.602 176 634 × 10⁻¹⁹ J — exact.
- **Reduced Planck constant** ħ = h/2π — exact (since h is exact and π is
  mathematical).
- **Standard gravity** g₀ = 9.806 65 m/s² — a conventional exact value
  (ISO 80000-3), used as a reference, not a measured local gravity.

### Astronomical units defined exactly

- **Astronomical unit (AU)** = 149 597 870 700 m exactly, fixed by IAU
  Resolution B2 (2012). Historically the AU was the semi-major axis of
  Earth's orbit, measured to ~10⁻¹¹ relative precision by radar ranging and
  planetary ephemerides; it is now a pure definition.
- **Parsec** = 648 000/π AU = 3.085 677 581 × 10¹⁶ m exactly. Defined so
  that 1 pc is the distance at which 1 AU subtends 1 arcsecond
  (206 264.806 arcsec/rad).
- **Light-year** = c × Julian year = 9.460 730 472 580 8 × 10¹⁵ m exactly.
  The Julian year is 365.25 d = 31 557 600 s by convention.

### IAU nominal solar parameters (EXACT_DEFINED, but nominal)

IAU Resolution B3 (2015) fixed *nominal* solar values to remove ambiguity in
published ephemeris and stellar models:

- GM_☉^N = 1.327 124 4 × 10²⁰ m³/s² (nominal solar gravitational parameter)
- R_☉^N = 6.957 × 10⁸ m (nominal solar radius)
- L_☉^N = 3.828 × 10²⁶ W (nominal solar luminosity)

These are exact *by convention* — they are not measurements. The physical
solar mass must still be obtained as M_☉ = GM_☉/G using a measured G, which is
why the measured solar mass carries G's uncertainty.

## 3. Measured fundamental constants

### 3.1 Newton's gravitational constant G

G = 6.674 30(15) × 10⁻¹¹ m³ kg⁻¹ s⁻² (CODATA 2018; relative uncertainty
2.2 × 10⁻⁵).

G is the *least precisely known* constant used in astrophysics — twelve
orders of magnitude worse than α. The difficulty is fundamental: gravity is
~10⁻³⁸ times weaker than the electromagnetic force, so laboratory experiments
must measure the attraction between macroscopic masses at the edge of
torsional sensitivity. The classic Cavendish torsion-balance method, refined
over two centuries through the work of Cavendish (1798), Boys, Heyl, Luther,
and most recently the BIPM watt-balance-style G experiments and cold-atom
atom-interferometry measurements, yields the current value. The CODATA value
is a least-squares combination of ~15 independent determinations.

**Consequences for astronomy:** any quantity derived from a mass *and* G —
such as the solar mass M_☉ = GM_☉/G — inherits a relative uncertainty of
~2 × 10⁻⁵. This is why the astronomical community prefers the *gravitational
parameter* GM (measured to ~10⁻¹⁰ by spacecraft tracking) over mass in kg.

### 3.2 The fine-structure constant α

α = e²/(4πε₀ħc) = 7.297 352 569 3(11) × 10⁻³ (CODATA 2018; relative
uncertainty 1.5 × 10⁻¹⁰).

α governs the strength of the electromagnetic interaction and therefore the
structure of atoms, molecules, and — through atomic physics — essentially all
astronomical spectroscopy. Its measurement history is a story of ever more
exquisite experiments: the electron anomalous magnetic moment (g−2) at
Harvard (Hanneke, Fogwell, Gabrielse) provides the most precise single
determination; the 2018 rubidium recoil measurement (Parker et al.,
*Science* 360, 191) confirmed it independently at comparable precision.
CODATA combines these with Cs/Rb recoil, hydrogen spectroscopy, and
quantum-Hall-based determinations of e.

**Use in astronomy:** atomic transition frequencies scale with powers of α,
so α is measured *in situ* in distant gas clouds by comparing observed
absorption lines to laboratory wavelengths. Searches for α variation across
cosmic time and space (e.g., in quasar absorption systems, Webb et al. 2011,
*Phys. Rev. Lett.* 107, 191101) are tests of fundamental-physics constancy —
currently contested (the claimed dipole has not been confirmed by all
analyses).

### 3.3 Electromagnetic constants

With e exact and α measured, the vacuum permittivity and permeability are no
longer exact:

- ε₀ = 8.854 187 812 8(13) × 10⁻¹² F/m
- μ₀ = 1.256 637 062 12(19) × 10⁻⁶ N/A²

Their product satisfies ε₀μ₀c² = 1 exactly (enforced by the structure of
electromagnetism); the two are measured jointly through α. In the Gaussian-
cgs or Heaviside–Lorentz unit systems these quantities are set to unity and
the factor 4π is carried explicitly — a common source of unit errors in
radiative-transfer and plasma-astrophysics codes.

### 3.4 Strong coupling α_s(M_Z)

α_s(M_Z²) = 0.1180 ± 0.0009 (Particle Data Group 2024). Unlike α, which is
measured directly, α_s is extracted from a global fit combining lattice-QCD
computations, e⁺e⁻ event shapes, deep-inelastic scattering, and top-quark
production. It enters nuclear astrophysics through the rates of the pp-chain
and CNO-cycle reactions, and determines when quark-gluon plasma formed in the
early universe.

## 4. Atomic, nuclear, and particle constants

### 4.1 Lepton and nucleon masses

| Constant | Value | Relative uncertainty |
|---|---|---|
| m_e | 9.109 383 701 5(28) × 10⁻³¹ kg | 3.1 × 10⁻¹⁰ |
| m_p | 1.672 621 923 69(51) × 10⁻²⁷ kg | 3.1 × 10⁻¹⁰ |
| m_n | 1.674 927 498 04(95) × 10⁻²⁷ kg | 4.8 × 10⁻¹⁰ |
| u | 1.660 539 066 60(50) × 10⁻²⁷ kg | 3.0 × 10⁻¹⁰ |

These come almost entirely from Penning-trap mass spectrometry, where the
cyclotron frequency ω = qB/m is measured for single ions in a magnetic
field, combined with the 2018 CODATA adjustment that ties the atomic mass
unit to h and N_A. Rest energies in MeV/eV are obtained by multiplying by
c²/e: m_e c² = 510 998.950 00(15) eV, m_p c² = 938.272 088 16(29) MeV,
m_n c² = 939.565 420 52(54) MeV.

**Use in astronomy:** stellar structure codes take masses in atomic mass
units (e.g., a 1 M_☉ star contains ~1.2 × 10⁵⁷ nucleons); nuclear reaction
networks (e.g., in stellar burning, Big-Bang nucleosynthesis, and r-process
simulations) are keyed to isotopic masses in u and Q-values in MeV.

### 4.2 Mass ratios and the neutron–proton difference

- **m_p/m_e = 1836.152 673 43(11)** — measured directly by Penning traps
  with cyclotron-frequency ratios; fundamental to the structure of hydrogen
  (reduced-mass corrections to the Rydberg series).
- **m_n − m_p = 2.305 574 35 × 10⁻³⁰ kg = 1.293 332 36(39) MeV/c²** — the
  energy released in free-neutron β-decay, n → p + e⁻ + ν̄_e. This Q-value
  (minus the electron mass and recoil) sets the ~782 keV endpoint of the
  β-spectrum and the primordial neutron-to-proton freeze-out ratio in
  Big-Bang nucleosynthesis, which fixes the primordial helium abundance.

### 4.3 Atomic structure constants

- **Rydberg constant** R_∞ = 10 973 731.568 160(21) m⁻¹ — the
  infinite-mass Rydberg wavenumber; measured by hydrogen/deuterium
  spectroscopy.
- **Hartree energy** E_h = 27.211 386 245 988(53) eV and **Rydberg energy**
  Ry = 13.605 693 122 994(26) eV — atomic energy units used throughout
  quantum chemistry and atomic-physics inputs to stellar atmospheres.
- **Bohr radius** a₀ = 5.291 772 109 03(80) × 10⁻¹¹ m — the atomic length
  scale; sets the sizes of atoms and hence the opacity of stellar and
  interstellar gas.
- **Bohr magneton** μ_B = 9.274 010 078 3(28) × 10⁻²⁴ J/T and **nuclear
  magneton** μ_N = 5.050 783 746 1(15) × 10⁻²⁷ J/T — magnetic-moment
  scales for atomic hyperfine structure and nuclear magnetic resonance.
- **Compton wavelengths** λ_C = h/(mc): electron 2.426 310 238 67(73) ×
  10⁻¹² m, proton 1.321 409 855 39(61) × 10⁻¹⁵ m — set the scale at which
  relativistic quantum effects (pair production, Compton scattering) matter.

### 4.4 Nuclear structure

- **Proton rms charge radius** r_p = 8.4075(64) × 10⁻¹⁶ m (CODATA 2022).
  This quantity was the centre of the "proton radius puzzle": muonic-hydrogen
  Lamb-shift measurements (Pohl et al. 2010) gave a value ~4% smaller than
  electron-scattering and ordinary-hydrogen results. By CODATA 2022 the
  spectroscopic and scattering data had converged on the smaller value and
  the puzzle is considered resolved (evidence label: EXPERIMENTALLY
  ESTABLISHED, though the CODATA 2022 adjustment deliberately excluded the
  most recent electron-scattering set because of analysis-method
  disagreement — see Mohr, Newell, Taylor & Tiesinga, *J. Phys. Chem. Ref.
  Data* 54, 033105, 2025).
- **Neutron mean lifetime** τ_n = 879.4 ± 0.6 s (PDG 2024). The "neutron
  lifetime puzzle" — a ~4σ discrepancy between bottle (~877.7 s) and beam
  (~888 s, now improved) measurements — remains unresolved and affects
  precision Big-Bang nucleosynthesis predictions. Label: CONTESTED.

## 5. Distance scales of astronomy

| Constant | Value | Basis |
|---|---|---|
| AU | 149 597 870 700 m | IAU 2012 Resolution B2 — exact definition |
| parsec | 3.085 677 581 × 10¹⁶ m | 1 AU / 1 arcsec, exact |
| light-year | 9.460 730 472 580 8 × 10¹⁵ m | c × Julian year, exact |
| Julian year | 31 557 600 s | 365.25 d, exact convention |

The AU was the last of the classical astronomical units to be "measured out"
of its definitional role: radar ranging to Venus (1960s), Mariner and
Viking range measurements, and finally the DE ephemerides pinned it to
~1 cm before IAU froze it. The parsec was historically measured by stellar
parallax (Bessel's 61 Cygni measurement, 1838); today it is defined purely
geometrically. The light-year is a unit of convenience for popular and
extragalactic work; professional astronomy uses parsecs.

**Use:** virtually all distance-dependent quantities — luminosities,
physical sizes, masses via dynamics, energies — are computed with these
length units. Because AU and pc are exact, parallax distances from Gaia are
limited only by angular measurement, not by the length scale itself.

## 6. Solar and stellar reference values

### 6.1 The Sun as the stellar yardstick

Astronomy is calibrated on the Sun: it is the only star whose radius,
luminosity, spectrum, and interior can be measured directly.

- **GM_☉^N = 1.327 124 4 × 10²⁰ m³/s²** — IAU 2015 nominal value, exact by
  convention. This is the parameter actually used in ephemeris codes
  (JPL DE440) because it is measured ~10⁵ times more precisely than M_☉ in
  kg.
- **M_☉ = 1.988 47 × 10³⁰ kg** — derived as GM_☉/G; relative uncertainty
  ~2 × 10⁻⁵ inherited entirely from G. The nominal GM/G combination gives
  ~1.988 × 10³⁰ kg.
- **R_☉^N = 6.957 × 10⁸ m** — IAU 2015 nominal radius (≈ 109 Earth radii).
  Measured photospheric radius is consistent at the ~0.1% level.
- **L_☉^N = 3.828 × 10²⁶ W** — IAU 2015 nominal luminosity. The measured
  value (Total Solar Irradiance × 4π AU², from TIM/SORCE and SOHO/VIRGO)
  is 3.828 × 10²⁶ W with ~0.03% uncertainty.
- **T_eff,☉ = 5772 K** — conventional reference value (Allen's
  *Astrophysical Quantities*), consistent with
  L_☉ = 4πR_☉²σT⁴ to ~1 K.
- **M_V,☉ = +4.83** — absolute visual magnitude; with the solar apparent
  magnitude m_V = −26.74 and distance modulus, the Sun is a G2V star of
  middling brightness.

**Use:** stellar masses, radii, and luminosities are quoted in solar units
throughout the literature; isochrones, stellar models, and the mass–luminosity
relation are all normalized to these values.

### 6.2 The Hubble constant and cosmological parameters

These are measured, not defined, and currently carry the field's most
famous unresolved tension.

| Parameter | Planck 2018 (CMB) | Local (SH0ES) |
|---|---|---|
| H₀ | 67.36 ± 0.54 km/s/Mpc | 73.04 ± 1.04 km/s/Mpc |
| Ω_m | 0.3153 ± 0.0073 | — |
| Ω_Λ | 0.6847 ± 0.0073 | — |
| Ω_b | 0.0493 ± 0.0003 | — |
| σ₈ | 0.8111 ± 0.0060 | — |
| n_s | 0.9649 ± 0.0042 | — |
| t₀ | 13.797 ± 0.023 Gyr | — |
| T_CMB | 2.72548 ± 0.00057 K | — |

- **H₀** — the present expansion rate. Planck 2018 (TT,TE,EE+lowE+lensing,
  Aghanim et al., *A&A* 641, A6, 2020) gives 67.36 ± 0.54 km/s/Mpc under
  flat ΛCDM. The SH0ES distance-ladder result (Riess et al., *ApJ* 934,
  L7, 2022) gives 73.04 ± 1.04 km/s/Mpc — a ~5σ discrepancy known as the
  **Hubble tension**. It is one of the most significant open problems in
  cosmology (label: STRONGLY SUPPORTED INCOMPLETE — the tension is real but
  its cause is unknown; it may signal new physics or unmodeled systematics
  in either method).
- **Ω_m, Ω_Λ, Ω_b, Ω_c** — present-day density parameters. Planck 2018:
  Ω_m = 0.3153, Ω_Λ = 0.6847, Ω_b h² = 0.02237 → Ω_b = 0.0493,
  Ω_c h² = 0.1200 → Ω_c = 0.2644 (with h = 0.6736). Roughly 5% baryons,
  26% cold dark matter, 69% dark energy, ~0 curvature.
- **σ₈** = 0.8111 ± 0.0060 — amplitude of matter fluctuations on 8 Mpc/h
  scales; constrains structure formation and is mildly in tension with
  weak-lensing results (the S₈ tension).
- **n_s** = 0.9649 ± 0.0042 — tilt of the primordial power spectrum;
  n_s < 1 supports inflationary models with a gently red-tilted spectrum.
- **t₀** = 13.797 ± 0.023 Gyr — the age of the universe, a derived
  parameter of the ΛCDM fit.
- **T_CMB** = 2.72548 ± 0.00057 K — the CMB blackbody temperature, measured
  by FIRAS (Fixsen, *ApJ* 707, 916, 2009) to 20 parts per million; the
  most precisely measured blackbody spectrum in nature. Used to compute the
  radiation density Ω_r h² = 4.15 × 10⁻⁵ and the epoch of matter–radiation
  equality.
- **ρ_c,0** = 3H₀²/(8πG) = 8.53 × 10⁻²⁷ kg/m³ — the critical density
  today (≈ 9 protons per cubic metre). Derived from Planck H₀ and CODATA
  G; its uncertainty is dominated by H₀. The closure density sets the scale
  for interpreting Ω values: ρ_c is the density at which the universe is
  spatially flat.

## 7. Planetary constants

### 7.1 Gravitational parameters GM (preferred over masses)

Spacecraft tracking measures GM directly to ~10⁻¹⁰ relative precision; mass
in kg requires dividing by the poorly known G. The JPL DE440 ephemeris
values used here (m³/s²):

| Body | GM (m³/s²) | Derived mass (kg) |
|---|---|---|
| Mercury | 2.2032 × 10¹³ | 3.3007 × 10²³ |
| Venus | 3.2486 × 10¹⁴ | 4.8672 × 10²⁴ |
| Earth | 3.986004418 × 10¹⁴ | 5.9724 × 10²⁴ |
| Moon | 4.9028001 × 10¹² | 7.3459 × 10²² |
| Mars | 4.282837 × 10¹³ | 6.4165 × 10²³ |
| Jupiter | 1.26686534 × 10¹⁷ | 1.8978 × 10²⁷ |
| Saturn | 3.7931187 × 10¹⁶ | 5.6833 × 10²⁶ |
| Uranus | 5.793939 × 10¹⁵ | 8.6812 × 10²⁵ |
| Neptune | 6.8351 × 10¹⁵ | 1.0241 × 10²⁶ |

The derived masses are computed as GM/G and carry G's ~2 × 10⁻⁵ relative
uncertainty — always quote GM when precision matters (orbital dynamics,
Tisserand parameters, three-body problems).

### 7.2 Radii

- **Earth equatorial radius** = 6 378 137 m — exact, defined by the WGS84
  reference ellipsoid (used for GPS and all geodetic work).
- **Earth mean radius** = 6 371 008.8 m — IUGG conventional value.
- Mean radii for the Moon, Mars, Jupiter, Saturn (and the remaining planets
  in the CSV) come from the IAU Working Group on Cartographic Coordinates
  and Elements (WGCCRE; Archinal et al. 2018) and are ~0.1% precision.
  Gas-giant "radii" are 1-bar pressure levels, not solid surfaces.

## 8. Which constants are exact vs measured — summary

**Exact (zero uncertainty):** c, h, ħ, k_B, e, N_A, σ_SB, R, eV, b_Wien,
g₀ (conventional), AU, parsec, light-year, Julian year, and the three IAU
nominal solar parameters (GM_☉^N, R_☉^N, L_☉^N — exact *by convention*, not
by measurement). Earth equatorial radius is exact by ellipsoid definition.

**Measured:** G (worst, 2 × 10⁻⁵), ε₀, μ₀, α (best, 1.5 × 10⁻¹⁰), all
particle masses and atomic/nuclear constants (10⁻¹⁰–10⁻¹²), solar mass and
luminosity (limited by G), planetary GM values (~10⁻¹⁰), all cosmological
parameters (percent-level, except T_CMB at 2 × 10⁻⁵).

**Contested/uncertain:** H₀ (5σ tension between early- and late-universe
measurements), neutron lifetime (~4σ bottle-vs-beam discrepancy),
α-variation claims in quasar spectra, and the residual interpretation of
the proton-radius puzzle's electron-scattering data.

## 9. Historical development of constant metrology

- **1798–1890s:** Cavendish measures G with a torsion balance; the value
  wanders for a century because the apparatus is extraordinarily sensitive
  to thermal and seismic noise.
- **1890s–1960s:** Michelson–Morley and Kennedy–Thorndike experiments
  establish c as a universal constant; the 1983 metre redefinition fixes it
  exactly.
- **1913–1928:** Bohr's model yields the Rydberg constant; spectroscopy of
  hydrogen becomes the first precision atomic measurement.
- **1948–present:** Lamb shift, g−2, and Penning traps drive α and the
  particle masses to parts-per-billion precision.
- **1960s–2000s:** Radar ranging and spacecraft tracking fix the AU and all
  planetary GM values; Gaia and VLBI push parallax distances to microarcsec.
- **1986–2019:** Kibble balance, XRCD, and gas thermometry enable the SI
  redefinition; h, k_B, N_A, e become exact.
- **1992–present:** COBE/FIRAS fixes T_CMB; WMAP and Planck turn cosmology
  into a precision parameter-estimation science; the Hubble tension emerges
  as the defining anomaly of the ΛCDM era.

## 10. Uncertainties and limitations

1. **G is the bottleneck.** Every mass quoted in kg — stars, planets, dark
   matter halos — inherits a floor of ~2 × 10⁻⁵ relative uncertainty through
   G. This is why GM, not M, is the preferred dynamical quantity.
2. **Nominal ≠ measured.** IAU nominal values (AU, GM_☉^N, R_☉^N, L_☉^N) are
   conventions; using them as if they were measurements introduces
   systematic offsets in derived quantities.
3. **Cosmological parameters are model-dependent.** Ω_m, Ω_Λ, H₀,
   σ₈, n_s are conditional on flat ΛCDM; extensions (w ≠ −1, extra
   relativistic species, modified gravity) shift them within their error
   bars.
4. **The Hubble tension is unresolved.** Neither "systematics" nor "new
   physics" is established; both possibilities remain on the table.
5. **Unit-system traps.** ε₀ and μ₀ are no longer 8.854…×10⁻¹² and
   4π×10⁻⁷ exactly; cgs/Gaussian codes that assume μ₀ = 4π×10⁻⁷ introduce
   ~10⁻¹⁰ relative errors — negligible for most purposes but relevant for
   metrology-level work.
6. **Proton radius and neutron lifetime** have residual analysis-method
   sensitivities despite converging central values.

## 11. Interdisciplinary relationships

- **Metrology** (BIPM, NIST): the CODATA adjustments are the bridge between
  fundamental physics and the SI.
- **Planetary science:** GM values and radii feed orbital mechanics,
  geodesy, and mission design.
- **Stellar astrophysics:** solar constants normalize all stellar models;
  atomic constants set opacities and nuclear rates.
- **Cosmology:** Planck parameters constrain inflation, dark energy, and
  the growth of structure; the Hubble tension links early- and
  late-universe probes.
- **Particle physics:** α_s, neutron lifetime, and nuclear masses connect
  astrophysics to the Standard Model and to Big-Bang nucleosynthesis.

## 16. Measurement methods behind the best values

A short survey of *how* each constant class is actually measured, because
the method determines which systematic errors dominate and which future
techniques might improve it.

### 16.1 The fine-structure constant α

The best modern determinations use atom interferometry (Berkeley): Cs atoms
are launched vertically and two-photon Raman transitions measure the photon
recoil velocity v_r = ħk/m, tying h/m_Cs to α through the Rydberg constant
and the electron mass ratio. Combining v_r with h (measured by the Kibble
balance) and m_e (Penning traps) yields α with relative uncertainty
~1.5 × 10⁻¹⁰ (Parker et al. 2018). Independent checks come from rubidium
and cesium recoil measurements, electron g−2 (Harvard), and helium fine
structure. Quasar absorption-line "α-variation" claims (Webb et al.
dipole) remain CONTESTED — laboratory stability of α is established to
~10⁻¹⁷ yr⁻¹ level, so any cosmological drift would be new physics.

### 16.2 Newton's gravitational constant G

G remains the least-known fundamental constant (CODATA 2022 relative
standard uncertainty ≈ 2.2 × 10⁻⁵). Methods: torsion-balance (Cavendish-type,
now at parts-per-million), time-of-swing pendulums, and atom-interferometry
measurements of g with known masses. CODATA's scatter between experiments
(~10× larger than individual error bars) is treated by an expanded
uncertainty — a reminder that this is a measurement-science problem, not
just statistics.

### 16.3 The Hubble constant H₀

Two measurement paradigms disagree at ≈5σ:

- **Early universe (Planck 2018):** H₀ = 67.36 ± 0.54 km s⁻¹ Mpc⁻¹, derived
  from the angular acoustic scale in CMB power spectra under flat ΛCDM —
  a *model-dependent inference*, not a direct measurement.
- **Late universe (SH0ES):** H₀ = 73.04 ± 1.04 km s⁻¹ Mpc⁻¹ from the
  distance ladder (Gaia parallaxes → Cepheids → SNe Ia) — a *direct
  geometric* measurement chain whose systematics (metallicity, crowding,
  Cepheid period–luminosity calibration) are being audited.

Intermediate probes (lensed quasars/time delays, Tip of the Red Giant
Branch, JWST Cepheid photometry, ACT/SPT CMB lensing, gravitational-wave
standard sirens) currently scatter between the two values. Status:
CONTESTED; neither side is established wrong.

### 16.4 Cosmological density parameters

Ω_m ≈ 0.315, Ω_Λ ≈ 0.685, Ω_b h² ≈ 0.0224, σ₈ ≈ 0.81, n_s ≈ 0.965 (Planck
2018). These come from a joint fit to CMB anisotropies, baryon acoustic
oscillations (SDSS/BOSS/eBOSS, DESI), Type Ia supernovae (Pantheon+), and
weak lensing (DES, KiDS, HSC). Each is conditional on the ΛCDM model;
w(z) ≠ −1, extra relativistic species, or modified gravity relax the
constraints — hence the ~few-percent systematic floor on any single
parameter.

### 16.5 Particle and nuclear constants

m_e, m_p, m_n, and u come from Penning-trap mass spectrometry (relative
uncertainties ~10⁻¹¹–10⁻¹²). The neutron lifetime (~879.4 s) has a residual
~4σ "bottle vs beam" discrepancy — likely an unmodeled systematic in one
method — that matters for Big-Bang nucleosynthesis helium predictions.
α_s(M_Z) = 0.1180 ± 0.0009 is measured in jet shapes, event shapes, and
lattice QCD; it controls stellar fusion rates and the QCD scale.

## 17. Propagating constant uncertainties — worked example

Suppose you compute the luminosity distance to a source at z = 1 using
H₀ = 67.4 vs 73.0 km s⁻¹ Mpc⁻¹, all else fixed. Since D_L ∝ 1/H₀ in the
low-z limit (and approximately so at z ~ 1 when Ω's are fixed by the CMB),
the fractional change is ΔD_L/D_L ≈ ΔH₀/H₀ ≈ (73.0 − 67.4)/70 ≈ 8%. At
z = 1 the difference is closer to 6–7% because the comoving-distance
integral partially compensates. This single example shows why the Hubble
tension propagates into every distance-dependent quantity — absolute
magnitudes, SN Ia absolute calibration, peculiar velocities — and why it
cannot be averaged away in a meta-analysis.

### 17.1 General propagation rule

For a derived quantity Q = f(c₁, c₂, …), the standard propagation is

(σ_Q/Q)² ≈ Σᵢ (∂lnQ/∂lncᵢ)² (σ_ci/cᵢ)²

provided the constant uncertainties are uncorrelated — which is only
approximately true inside a CODATA adjustment (α, h, m_e are correlated
through shared measurements). When constants come from the same least-
squares adjustment, use the full covariance matrix published by CODATA
rather than naive quadrature.

### 17.2 Where uncertainties actually matter

- **Astrometry:** parallax distances from Gaia have *relative* errors set
  by measurement, not by constants — constants enter only through the AU,
  which is exact.
- **Stellar models:** opacity depends on α²m_e/(ħc) combinations and on
  nuclear masses; uncertainties are negligible at stellar-evolution level.
- **BBN:** neutron lifetime (±0.1%) and τ_n/τ_p, weak coupling, and baryon
  density Ω_b h² all enter; the net helium-4 prediction uncertainty is
  ~0.02% in mass fraction — smaller than the observed scatter between
  H II region studies, so BBN is currently a consistency test, not a
  precision probe.
- **G:** limits everything quoted in kg — dynamical masses, dark-matter
  density ρ = Ω_m ρ_c (which inherits G through ρ_c = 3H₀²/8πG), and
  halo mass estimates. Using GM instead of M sidesteps it.

## 12. Bibliography

### Primary references

- Mohr, P. J., Newell, D. B., Taylor, B. N., & Tiesinga, E. (2025).
  *CODATA recommended values of the fundamental physical constants: 2022.*
  J. Phys. Chem. Ref. Data 54, 033105. doi:10.1063/5.0279860
- Tiesinga, E., Mohr, P. J., Newell, D. B., & Taylor, B. N. (2021).
  *CODATA recommended values of the fundamental physical constants: 2018.*
  Rev. Mod. Phys. 93, 025010.
- BIPM. *The International System of Units (SI Brochure), 9th edition, 2019.*
- IAU Resolution B2 (2012): *Nominal values for selected astronomical
  constants.* — fixed the AU.
- IAU Resolution B3 (2015): *Nominal values for selected solar and
  planetary properties.* — fixed GM_☉^N, R_☉^N, L_☉^N.
- Park, R. S., et al. (2021). *The JPL Planetary and Lunar Ephemerides DE440
  and DE441.* Astron. J. 161, 105.
- Archinal, B. A., et al. (2018). *Report of the IAU Working Group on
  Cartographic Coordinates and Rotational Elements: 2015.* Celest. Mech.
  Dyn. Astron. 130, 22.

### Cosmological parameter sources

- Aghanim, N., et al. (Planck Collaboration, 2020). *Planck 2018 results.
  VI. Cosmological parameters.* Astron. Astrophys. 641, A6.
- Fixsen, D. J. (2009). *The Temperature of the Cosmic Microwave
  Background.* Astrophys. J. 707, 916–920.
- Riess, A. G., et al. (2022). *A Comprehensive Measurement of the Local
  Value of the Hubble Constant with 1 km/s/Mpc Uncertainty.* Astrophys.
  J. 934, L7.

### Particle-physics sources

- Particle Data Group (2024). *Review of Particle Physics.* — neutron
  lifetime, α_s(M_Z), quark masses.
- Parker, R. H., Yu, C., Zhong, W., Estey, B., & Müller, H. (2018).
  *Measurement of the fine-structure constant as a test of the Standard
  Model.* Science 360, 191–195.
- Mohr, P. J., Newell, D. B., Taylor, B. N., & Tiesinga, E. (2025).
  CODATA 2022 (see above) — proton charge radius discussion.

### Web resources

- NIST CODATA: https://physics.nist.gov/cuu/Constants/
- IAU resolutions: https://www.iau.org/
- JPL Horizons / DE ephemerides: https://ssd.jpl.nasa.gov/
- Planck Legacy Archive: https://www.cosmos.esa.int/web/planck

## 13. Glossary

- **CODATA** — Committee on Data for Science and Technology; produces the
  internationally recommended values of the fundamental constants.
- **Critical density** — 3H₀²/(8πG); the density needed for a spatially flat
  universe.
- **Gravitational parameter** — GM, measured directly by orbital dynamics;
  preferred over mass because G is poorly known.
- **Nominal value** — an exact conventional value (IAU), not a
  measurement.
- **Ω (density parameter)** — ratio of a component's density to the
  critical density.
- **Hubble tension** — the ~5σ discrepancy between early-universe (CMB)
  and late-universe (distance ladder) measurements of H₀.

## 14. Equation and symbol index

- σ = 2π⁵k_B⁴/(15h³c²) — Stefan–Boltzmann constant
- R = k_B N_A — molar gas constant
- b = hc/(k_B x_k) — Wien displacement constant
- α = e²/(4πε₀ħc) — fine-structure constant
- ρ_c = 3H₀²/(8πG) — critical density
- M_☉ = GM_☉/G — solar mass
- L = 4πR²σT⁴ — Stefan–Boltzmann luminosity relation
- parsec = AU / tan(1″) ≈ AU × 206 264.806
- light-year = c × 365.25 × 86400 s

## 15. Suggested further study

- CODATA least-squares methodology (Mohr & Taylor, *Rev. Mod. Phys.* 77,
  1, 2005) for how the adjustments combine measurements.
- IAU Resolution B3 (2015) for the rationale behind nominal solar
  parameters.
- The Hubble tension literature (Verde, Treu & Riess 2019, *Nature
  Astronomy* 3, 891) for the state of the debate.
- Big-Bang nucleosynthesis codes (e.g., PRIMAT, Pitrou et al. 2018) for how
  particle masses and neutron lifetime enter primordial abundances.

## 18. Cross-references to other corpus directories

- `33_ASTRONOMICAL_CATALOGUES/` — where the *objects* whose parameters are
  normalized by these constants are catalogued (Gaia, SIMBAD, exoplanet
  archives).
- `36_COSMIC_HISTORY/` — the Big-Bang and recombination epochs where
  T_CMB, Ω's, and particle masses were set.
- `42_ACADEMIC_LITERATURE/` — the CODATA, IAU, and Planck papers cited
  above.
- `44_UNSOLVED_PROBLEMS/` — the Hubble tension, dark-energy equation of
  state, and possible time-variation of α treated as open problems.
- `47_DATASETS_AND_OBSERVATIONS/` — the CMB, supernova, and BAO datasets
  that produce the cosmological parameter fits.
