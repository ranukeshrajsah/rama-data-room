---
title: "PHYSICS DOMAIN 48 — DARK MATTER AND DARK ENERGY PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D48-dark-sector/installments/PHYS-D48-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D48
department: "X — Advanced Frontiers and Emerging Physics"
domain_number: 48
domain_title: Dark Matter and Dark Energy Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "85,000"
actual_word_count: "7,053 (wc -w; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 3 of 10 planned"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Newtonian mechanics and gravitation; basic cosmology (FLRW, distances) at D33 level;"
---
# PHYSICS DOMAIN 48 — DARK MATTER AND DARK ENERGY PHYSICS

```
DOCUMENT ID:            PHYS-D48
DEPARTMENT:             X — Advanced Frontiers and Emerging Physics
DOMAIN NUMBER:          48
DOMAIN TITLE:           Dark Matter and Dark Energy Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      85,000
ACTUAL WORD COUNT:      7,053 (wc -w; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 3 of 10 planned
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Newtonian mechanics and gravitation; basic cosmology (FLRW, distances) at D33 level;
                        particle-physics vocabulary at D22 level; classical field theory at D21 level
PRIMARY SUBJECTS:       Dark-sector concept and terminology foundations; mathematical toolkit
PRIMARY SOURCES:        Zwicky 1933; Lee–Weinberg 1977; Peccei–Quinn 1977/79; Planck 2018; DESI 2024;
                        collaboration papers per plan/BIBLIOGRAPHY.md (entries [D48-B01]–[D48-B249])
SECONDARY SOURCES:      Bertone–Hooper–Silk 2005; Jungman–Kamionkowski–Griest 1995/96; Feng 2010; Profumo 2017;
                        Dodelson–Schmidt 2020; Weinberg 2008; Kolb & Turner 1990; Amendola–Tsujikawa 2010;
                        Clifton et al. 2012; Sanders–McGaugh 2002; Famaey–McGaugh 2012
KNOWN LIMITATIONS:      Installments 04–10 pending; Parts 4 (partial), 5–15 incomplete
NEXT INSTALLMENT:       PHYS-D48-Inst-04.md (remainder of Part 4 Mathematical Foundations Ch. 4.2–4.7,
                        then Part 5 Fundamental Laws, Principles & Equations Ch. 5.1–5.3)
```

**Installment:** 03 · **Parts covered:** Part 3 Fundamental Concepts & Terminology (Ch. 3.1–3.8, complete)
plus Part 4 Mathematical Foundations (Ch. 4.1–4.2 complete; Ch. 4.3–4.7 deferred) ·
**Evidence classification:** Level A–E tags inline per STANDARDS_ADDENDUM S2; citations use `[D48-Bnn]` keys
resolving to `plan/BIBLIOGRAPHY.md`. Terminology in this part is *vocabulary*, not new physics — each
term is tied to the evidence level of the framework that makes it meaningful.

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY

*(Part 3 builds the working vocabulary of the dark sector. Its discipline is threefold: (i) every term is
defined with the conditions under which it applies; (ii) quantities commonly conflated are separated
explicitly (missing mass ≠ dark matter ≠ dark energy; WIMP ≠ WIMPzilla; axion ≠ ALP; Λ ≠ dark energy ≠
quintessence; the H₀ tension ≠ the S₈ tension ≠ the growth tension); (iii) misconceptions are cataloged
rather than silently corrected. Citations point to the sources that establish each term's usage; the
evidential status of the *claims* the terms encode is tagged separately.)*

## 3.1 The dark-sector concept cluster

### 3.1.1 Missing mass vs dark matter vs dark energy — three distinct inferences

The single most important conceptual discipline in this domain is to keep three distinct inferences
separate, because they rest on different observations, different physical mechanisms, and different
evidential statuses:

- **Missing mass** is the *phenomenological* statement that the gravitating mass inferred from dynamics
  (orbits, velocity dispersions, lensing) exceeds the mass directly visible in baryonic tracers. Zwicky's
  1933 Coma virial analysis is the archetype [D48-B01]. Missing mass is a *measurement-level* concept:
  it does not by itself specify what the mass is, whether it is baryonic, or whether Newtonian dynamics
  is even the right framework. It is Level A as a statement about the data within standard dynamics.

- **Dark matter** is the *inferential* conclusion drawn when the missing-mass budget is combined with the
  baryonic exclusions of §3.1.3: the residual mass must be non-luminous, non-baryonic (or at least
  non-Standard-Model in its gravitational clustering), and behaves like cold, collisionless matter on
  cosmological scales. The term "dark matter" thus encodes a *family* of hypotheses — particle candidates,
  modified gravity, or as-yet-unidentified baryonic objects — not a single entity. Its gravitational
  evidence is Level A; its particle-physics identity is Level D–E.

- **Dark energy** is a *separate* inference from a different dataset: the late-time acceleration of the
  expansion, established by Type Ia supernovae [D48-B16, D48-B17, D48-B18], CMB acoustic geometry
  [D48-B19–B21], and BAO [D48-B22–B25]. Dark energy need not be matter-like at all; the name refers to
  whatever smooth component supplies Ω_Λ ≈ 0.685 with negative pressure [Level A for the acceleration and
  the budget; Level C–E for any microphysical model; src: [D48-B21, D48-B57]].

The three must not be conflated: dark matter clusters and drives structure formation; dark energy is
smooth and drives acceleration; missing mass is the umbrella observation from which the dark-matter
inference descends. A statement like "dark matter causes the accelerating expansion" is a category error —
the acceleration requires negative pressure, which collisionless matter cannot supply [Level A; the
equation-of-state argument is developed in §3.4 and Part 5].

### 3.1.2 Baryonic candidates catalog — and their exclusions

Before "dark matter" became synonymous with particle physics, the missing mass could have been ordinary
matter that is simply hard to see. The candidates and their fates:

- **MACHOs** (Massive Compact Halo Objects: brown dwarfs, faint stars, stellar remnants, planets,
  asteroid-mass objects): excluded as the dominant halo component by microlensing surveys toward the
  LMC — MACHO, EROS, OGLE found an optical depth τ ~ 10⁻⁷ implying only ~10–20% of the halo could be in
  compact objects, and no excess at any mass scale [Level A for survey existence; Level B for the
  quantitative limit, with halo-model systematics ~factor 2; §2.6; bibliography keys for the primary
  survey papers are pending Part-15 additions].

- **Hot gas and dust in halos and clusters:** X-ray observations show intracluster gas is hot and
  massive but contributes only a fraction of the virial mass; the gas fraction f_gas ≈ 0.1–0.15 of the
  total gravitating mass in clusters, and its distribution follows the same potential as the galaxies
  [Level B; cluster X-ray methodology defers to D31; the mass-budget role is treated in Part 7].

- **Neutrinos (baryonic-light but non-baryonic):** massive neutrinos are Standard-Model particles and
  were early dark-matter candidates, but they are *hot* dark matter: their free-streaming erases
  small-scale structure, and both CMB+LSS limits and direct kinematic bounds (Σm_ν ≲ 0.1–0.3 eV)
  exclude neutrinos as the dominant component [Level A for the exclusion logic; Part 6.8 and
  Ch. 10.8 develop it]. This is the first important distinction: "non-baryonic" ≠ automatically "cold".

- **Baryonic dark objects of exotic composition** (e.g., strange matter, Q-balls made of SM fields):
  essentially excluded by the same nucleosynthesis and microlensing arguments that constrain MACHOs;
  no viable window remains [Level B; src: [D48-B137]].

### 3.1.3 The non-baryonic requirement logic

The conclusion "the dominant dark component is non-baryonic" rests on three independent pillars, each
Level A–B and mutually reinforcing:

1. **Big-bang nucleosynthesis:** the light-element abundances fix the baryon-to-photon ratio, giving
   Ω_b h² ≈ 0.022, far below Ω_m h² ≈ 0.14 [Level A; src: [D48-B21]]. Baryons alone cannot supply the
   gravitating mass.

2. **Microlensing and star counts:** the compact-baryonic and faint-star windows are observationally
   closed (§3.1.2) [Level B].

3. **CMB + LSS clustering:** the acoustic-peak heights and the matter power spectrum require a
   component that decouples before recombination and clusters like cold matter — baryons alone would
   produce the wrong peak ratios and insufficient small-scale power [Level A for the CMB constraint;
   src: [D48-B21, D48-B22, D48-B23]].

The residual logical possibility — that the missing mass is baryonic but in a form all three probes
miss — has been squeezed to negligible phase space. This is why "non-baryonic dark matter" is a
Level A–B inference, while *which* non-baryonic candidate remains Level D–E. The distinction is the
domain's central epistemic feature and must be preserved in every statement of the field's status.

## 3.2 Candidate-property vocabulary

Every dark-matter candidate is characterized by a small set of properties that determine both its
cosmological role and its detectability. The vocabulary is deliberately model-agnostic:

- **Mass m:** the particle's rest mass. The domain spans ~20 orders of magnitude: from ultralight
  bosons m ~ 10⁻²² eV (fuzzy dark matter, de Broglie wavelength ~kpc) [D48-B50] through WIMPs at the
  GeV–TeV scale [D48-B42], sterile neutrinos at keV [D48-B47], to primordial black holes at 10¹⁵ g and
  above [D48-B51, D48-B52]. Mass sets the clustering scale (free-streaming/Jeans scale) and the recoil
  kinematics of direct detection.

- **Coupling(s):** the interaction strength with Standard-Model particles — annihilation cross section
  ⟨σv⟩, elastic scattering σ_SI/σ_SD (§3.3), decay width Γ, or production coupling (e.g., axion–photon
  g_{aγγ}, sterile-neutrino mixing angle sin²2θ). Couplings determine production, relic abundance,
  and every non-gravitational signature. A candidate with *zero* SM couplings is gravitationally
  identical to CDM but invisible to all particle searches — the "darkest" scenario.

- **Abundance Ω h² (or fraction f):** the cosmological density parameter times h² ≡ (H₀/100)². The
  observed Ω_DM h² ≈ 0.12 [Level A; src: [D48-B21]]. A candidate may be the *entirety* (f = 1) or a
  subcomponent (mixed dark matter); multi-component scenarios are increasingly discussed because no
  single candidate has survived all searches.

- **Production mechanism:** how the relic population was created in the early universe — thermal
  freeze-out (WIMPs [D48-B42]), vacuum misalignment (axions [D48-B43–B46]), non-thermal oscillation
  conversion (sterile neutrinos [D48-B47, D48-B48]), freeze-in, asymmetric production, or gravitational
  collapse (PBHs [D48-B51, D48-B52]). Production sets the phase-space distribution (cold/warm/hot) and
  hence the small-scale structure signature.

- **Self-interaction:** the DM–DM scattering cross section per unit mass, σ/m. Cold collisionless CDM
  has σ/m ≈ 0; SIDM proposals target σ/m ~ 0.5–5 cm²/g [D48-B49], observationally bounded at both ends
  by cluster mergers [D48-B7, D48-B139, D48-B140, D48-B206]. Self-interaction is the only candidate
  property that changes *structure formation itself*, not just detection rates.

- **Decay lifetime τ:** unstable DM decays produce indirect-detection fluxes (γ-rays, X-rays, neutrinos)
  and can alter structure formation if τ ≲ Hubble time. Sterile-neutrino decay ν_s → ν_a γ gives the
  keV X-ray line signature [D48-B47]; decaying-DM scenarios face lifetime constraints ≳ 10²⁶–10²⁸ s
  depending on channel [Level B; src: [D48-B124, D48-B125]].

- **Phase-space density / quantum character:** whether the candidate behaves as a classical particle gas
  or a coherent field. Bosonic ULAs form solitons and interference patterns [D48-B50]; fermionic
  candidates obey the Tremaine–Gunn bound (phase-space density cannot exceed that of a degenerate Fermi
  gas, giving m ≳ keV for dwarf-galaxy cores) [Level B; the Tremaine–Gunn argument is standard in the
  WDM literature — Dodelson & Schmidt 2020 [D48-B66]].

**Figure description (Fig. D48-3.1).** *The dark-matter candidate mass-scale map.* A horizontal
logarithmic axis of particle mass spanning ~10⁻²² eV (left) to ~10¹⁵ g PBH mass expressed in GeV/c²
equivalent (~10⁴⁸ GeV/c², right), with candidate classes plotted as labeled bands: ultralight axion/
fuzzy DM at 10⁻²²–10⁻¹⁸ eV; sterile neutrinos at ~keV; WIMPs/SUSY neutralinos at 10–10³ GeV; SIMPs and
dark-sector states at MeV–GeV; axion-like particles across the sub-eV–keV range; PBHs as a band across
the right side annotated by formation mass windows. Above the axis, three horizontal "detection
channel" lanes indicate which strategy applies: direct recoil (GeV–TeV particles), indirect γ/ν
(annihilating or decaying candidates), and gravitational-only (PBHs, extreme ULAs). Each band is
annotated with its production mechanism (freeze-out, misalignment, freeze-in, oscillation, collapse).
The figure's point is that "dark matter" is not a mass scale but a *set* of disjoint windows separated
by many orders of magnitude — the candidate landscape is sparse, not continuous. (Textual
description; figure to be rendered in Part 13 archive.)

## 3.3 Cross-section and rate vocabulary

Direct and indirect detection are phrased in a compact set of rate quantities:

- **σ_SI (spin-independent WIMP–nucleon cross section):** the canonical direct-detection observable,
  quoted per nucleon. SI couplings add coherently over the nucleus, giving σ_A ∝ A² enhancement; the
  per-nucleon convention makes limits comparable across target elements. Current best limits reach
  σ_SI ~ 10⁻⁴⁸–10⁻⁴⁷ cm² for m_χ ~ 30–100 GeV/c² [Level B; src: [D48-B102, D48-B104]].

- **σ_SD (spin-dependent):** couplings to nuclear spin, dominant in odd-A targets (NaI, CF₃I in PICO);
  no A² coherence, so limits are weaker per unit exposure but probe different operators [Level B; src:
  [D48-B94, D48-B105]].

- **Generalized couplings:** σ_{χN} (χ–nucleus), σ_{χe} (χ–electron, for sub-GeV DM and dark photons
  [D48-B110, D48-B208]), σ_{χp}/σ_{χn} (proton vs neutron, relevant for isospin-violating DM), and the
  momentum-dependent effective operators O₁…O₁₅ of nonrelativistic EFT (Ch. 10.1).

- **Exposure:** detector mass × live time, in kg·yr or tonne·yr. A "1 tonne-year" exposure is the unit of
  the field's sensitivity currency; XENON1T's 1 t·yr [D48-B99] and LZ's first 60 live-days
  [D48-B102] are the benchmark datasets.

- **Rate quantities:** the differential recoil rate dR/dE_R (counts per kg·day·keV), the total rate
  R = ∫(dR/dE_R)dE_R above threshold, the flux Φ (cm⁻² s⁻¹ or cm⁻² s⁻¹ sr⁻¹ for γ-rays/neutrinos), and
  the J-factor J = ∫ρ²dl (annihilation) or ∫ρdl (decay) along the line of sight for indirect detection.

- **Unit conventions:** cross sections in cm² or pb (1 pb = 10⁻³⁶ cm²); masses in GeV/c² (particle
  physics) or M_☉ (astrophysics); velocities in km/s; densities in GeV/cm³ or M_☉/pc³. The
  per-nucleon vs per-nucleus convention and the c² factors in mass-vs-energy units are the two most
  common sources of factor-of-A² or factor-of-c² errors — §3.8 catalogs the pitfalls.

**Worked example — relic-abundance unit check (Lee–Weinberg scaling).** The freeze-out result is
approximately Ω_χ h² ≈ 3 × 10⁻²⁷ cm³ s⁻¹ / ⟨σv⟩, where ⟨σv⟩ is the thermally averaged annihilation cross
section times relative velocity [Level B for the formula's existence; the numerical prefactor is
derived in Part 5; src: [D48-B42, D48-B56, D48-B66]]. For a "WIMP miracle" candidate with
⟨σv⟩ ≈ 3 × 10⁻²⁶ cm³ s⁻¹:

Ω_χ h² ≈ (3 × 10⁻²⁷ cm³ s⁻¹) / (3 × 10⁻²⁶ cm³ s⁻¹) ≈ 0.1.

Unit check: numerator has units cm³·s⁻¹, denominator cm³·s⁻¹ — dimensionless, as Ωh² must be.
Compare with the observed Ω_DM h² ≈ 0.12 [D48-B21]: agreement at the ~20% level, which is why the
"miracle" is a coincidence of scales rather than a derivation — the same formula with
⟨σv⟩ = 3 × 10⁻²⁷ gives Ωh² ≈ 1 (overclosure), and ⟨σv⟩ = 3 × 10⁻²⁵ gives Ωh² ≈ 0.01 (underdensity).
The formula also makes the fine-tuning explicit: Ω is *inversely* proportional to the annihilation
rate, so a cross section within a factor of ~10 of the weak scale yields the right abundance — but a
factor of 100 off yields an observationally excluded universe. This is the quantitative content of
"WIMP miracle" language and of its erosion: direct-detection limits now probe σ_SI far below the
weak-scale expectation, showing that annihilation and scattering cross sections are *not* locked
together in general (e.g., for Majorana vs Dirac, or momentum-dependent couplings), a subtlety
worked examples in Parts 5–6 make precise.

## 3.4 Cosmological vocabulary

- **Ω_i:** the density parameter of component i, Ω_i = ρ_i/ρ_crit with
  ρ_crit = 3H₀²/8πG. Conventions: Ω_m ≡ Ω_b + Ω_DM (total matter), Ω_Λ the dark-energy density,
  Ω_k curvature; flatness requires ΣΩ_i = 1 [Level A; src: [D48-B21, D48-B66, D48-B69]].

- **w ≡ p/ρ:** the dark-energy equation of state. w = −1 is Λ; w < −1 phantom; w > −1 quintessence-like;
  w = 0 matter; w = 1/3 radiation. The acceleration condition is w < −1/3 for a smooth component
  dominating the budget [Level A; src: [D48-B57, D48-B171]].

- **w₀, w_a (CPL parametrization):** w(a) = w₀ + w_a(1 − a), the standard two-parameter
  phenomenological form [D48-B180, D48-B181]; all current data are consistent with w₀ ≈ −1, w_a ≈ 0
  within ~2σ, with DESI 2024 showing a mild w < −1 preference at ~2–3σ that is contested
  [Level B for the fits; Level C–D for any deviation; src: [D48-B26, D48-B212]].

- **H₀ and h:** the Hubble constant and h ≡ H₀/(100 km s⁻¹ Mpc⁻¹). The Hubble tension is the ~5σ
  discrepancy between late-time (SH0ES) H₀ ≈ 73 km/s/Mpc [D48-B31–B33] and early-time (Planck ΛCDM)
  H₀ ≈ 67.4 km/s/Mpc [D48-B21]; the S₈ tension is the separate ~2–3σ discrepancy in the clustering
  amplitude S₈ = σ₈(Ω_m/0.3)^{1/2} ≈ 0.76 (KiDS/HSC/DES) vs ~0.83 (Planck) [D48-B37–B40, D48-B213,
  D48-B217]; the growth tension concerns fσ₈(z) from redshift-space distortions [D48-B213]. Three
  distinct discrepancies with different systematics — conflating them is a §3.8 error.

- **r_s (sound horizon):** the comoving distance sound waves traveled before recombination,
  r_s ≈ 147 Mpc; sets the BAO standard-ruler scale and the CMB peak positions. Early dark energy
  proposals shrink r_s to raise inferred H₀ [Level B; src: [D48-B35, D48-B36]].

- **r_d:** the baryon-drag epoch scale, the BAO ruler measured by galaxy surveys (~147 Mpc); its
  calibration from CMB vs direct measurement is itself a tension diagnostic [Level B; src: [D48-B22,
  D48-B24]].

- **σ₈ and fσ₈:** σ₈ is the rms matter fluctuation in 8 h⁻¹ Mpc spheres today; fσ₈(z) is the
  growth-rate times σ₈ measured from redshift-space distortions, the cleanest low-redshift handle on
  structure growth and modified gravity [Level A for definitions; Level C–D for new-physics readings;
  src: [D48-B213, D48-B214]].

- **A_L (lensing amplitude):** the phenomenological rescaling of the CMB lensing potential; A_L > 1
  hints at excess lensing (Planck reported mild preference, contested by [D48-B218, D48-B219]).

- **N_eff:** the effective number of relativistic species; N_eff ≈ 3.04 in the SM; deviations would
  signal new light species (sterile neutrinos, dark radiation) — a key vocabulary term for Ch. 10.8
  [Level B for the SM value; Level C for constraints; src: [D48-B21, D48-B47]].

## 3.5 Detection-strategy vocabulary

- **Recoil:** the nuclear (or electron) recoil energy E_R deposited by a scattering dark-matter
  particle — keV-scale for WIMPs, eV-scale for sub-GeV. The recoil spectrum dR/dE_R encodes m_χ,
  σ, and the velocity distribution.

- **Annual modulation:** Earth's orbital motion modulates the WIMP wind, producing a ~few-percent
  sinusoidal rate variation peaking ~June 2. DAMA/LIBRA claims ~1% modulation [D48-B94, D48-B95];
  COSINE-100 with the same NaI target found no compatible signal [D48-B96]. The modulation's *phase*
  is a powerful discriminator: instrumental effects do not naturally peak June 2, but neither do
  most backgrounds mimic the full energy-dependent shape.

- **Directionality:** measuring the *direction* of nuclear recoils (DRIFT, MIMAC, NEWAGE) — the recoil
  direction should point toward the Cygnus constellation (the direction of solar motion through the
  halo). A directional signal would be nearly background-free proof of Galactic DM [Level B for
  technology; Level C–D for near-term sensitivity; src: [D48-B107, D48-B109]].

- **Migdal effect:** the atomic electrons' response to a sudden nuclear recoil produces an
  additional ionization/excitation signal, lowering the effective threshold for sub-GeV DM
  [D48-B111, D48-B112]. Vocabulary point: "Migdal" modifies the *detection channel*, not the DM
  candidate.

- **Electron recoils vs nuclear recoils:** ER vs NR discrimination is the core of noble-liquid and
  semiconductor detectors; dark photons and sub-GeV DM scatter off electrons [D48-B110, D48-B208].

- **Neutrino floor:** the irreducible background from coherent neutrino–nucleus scattering
  (solar, atmospheric, diffuse supernova neutrinos) that will eventually cap any direct-detection
  experiment — target- and coupling-dependent, not universal [Level A for the physics; src:
  [D48-B93, D48-B109]].

- **J-factor and D-factor:** the line-of-sight integrals ∫ρ²dl (annihilation) and ∫ρdl (decay)
  weighting the astrophysical DM density for indirect detection; J-factor uncertainties from dwarf-
  spheroidal mass profiles are a leading systematic [Level B; src: [D48-B193, D48-B199]].

- **Fiducial volume/mass:** the inner, background-cleaned detector region; exposure is quoted on the
  fiducial mass. Distinguishing total vs fiducial mass is a common factor-of-two error.

- **Blind analysis:** data-taking and cuts frozen before unblinding; the field's standard against
  the "claimed detections" pathology of §2.14.

## 3.6 Modified-gravity vocabulary

Modified gravity (MG) attempts to explain the dark-sector evidence by changing the law of gravity
rather than adding matter/energy. The vocabulary is a family of screening mechanisms and parametrized
deviations:

- **MOND (Modified Newtonian Dynamics):** Milgrom's 1983 proposal that below an acceleration scale
  a₀ ≈ 1.2 × 10⁻¹⁰ m/s², the effective gravitational force transitions from Newtonian 1/r² to a
  1/r (logarithmic) law, reproducing flat rotation curves without DM [D48-B14; Level B for the
  phenomenological fit on galaxy scales; Level C for its status as a complete theory — it fails
  clusters, CMB, and lensing without additional dark components].

- **TeVeS (Tensor–Vector–Scalar):** Bekenstein's relativistic MOND completion and its
  Zlosnik–Ferreira–Starkman vector-tensor extension [D48-B74, D48-B75] — the standard relativistic
  MOND framework, strongly constrained by Solar-System, binary-pulsar, and GW170817 tests.

- **Screening mechanisms:** the family of effects that let a scalar-tensor theory mimic GR in
  high-density environments (Solar System) while deviating cosmologically —
  - *Chameleon:* the scalar's mass grows with ambient density, suppressing the fifth force locally
    [constraints: Lombriser [D48-B89], Sakstein dwarf-star tests [D48-B90]].
  - *Vainshtein:* nonlinear derivative self-interactions restore GR below a screening radius —
    operative in DGP and Galileon/Horndeski theories [D48-B77–B80].
  - *Symmetron:* a symmetry-breaking scalar whose coupling vanishes in high density.
  - *K-mouflage:* kinetic screening in the scalar's derivative terms.
  - *Disformal coupling:* the metric felt by matter is disformally related to the Einstein metric.
  These are the vocabulary of "how MG hides from local tests" — essential because *unscreened*
  scalar-tensor deviations are excluded by PPN and lunar-laser-ranging at the 10⁻¹³ level
  [Level A for the Solar-System bounds; Level B for the screening mechanisms' existence as
  theoretical constructs].

- **PPN parameters (γ, β, …):** the parametrized-post-Newtonian expansion of metric gravity;
  γ = 1 in GR, constrained to |γ − 1| ≲ 10⁻⁵ by Cassini [Level A; src: [D48-B84, D48-B153] for the
  gravitational-wave analog].

- **c_T (gravitational-wave speed):** GW170817/GRB 170817A bounded |c_T/c − 1| ≲ 10⁻¹⁵, nearly
  fatal for entire classes of modified gravity (most DGP/braneworld and scalar-tensor models that
  modify the tensor sector) [Level A for the bound; Level B for its implications; src: [D48-B153,
  D48-B154]].

- **μ(a,k) and Σ(a,k):** the effective-modification parametrizations of the Poisson equations for
  the Newtonian potential (μ) and the lensing potential (Σ); their ratio Σ/μ ≠ 1 is the smoking gun
  of MG versus particle DM, because particle DM clusters identically for both [Level B for the
  framework; src: [D48-B84, D48-B85, D48-B88]]. This is the cleanest *conceptual* MG vocabulary:
  the μ–Σ split is how surveys test MG without assuming a specific Lagrangian.

- **f(R), DGP, Galileon/Horndeski, massive gravity, nonlocal gravity, emergent gravity
  (Verlinde):** the named model families cataloged in Part 6; vocabulary note — each name denotes a
  *specific Lagrangian class*, not a generic "alternative to GR"; Verlinde's emergent gravity is
  Level D–E as a fundamental theory [src: [D48-B76–B83, D48-B215, D48-B216 for backreaction-adjacent
  ideas]].

## 3.7 Terminology distinction tables

*(Each row separates two terms routinely conflated; the distinction is the point.)*

| Pair | Distinction |
|---|---|
| **WIMP vs WIMPzilla** | WIMP: weak-scale mass (~GeV–TeV), weak-scale couplings, thermal freeze-out [D48-B42]. WIMPzilla: superheavy (~10¹²–10¹⁶ GeV) non-thermal relic from inflationary/reheating production — different production, different detection (essentially gravitational only) [Level C for WIMPzilla as a proposal]. |
| **Axion vs ALP** | Axion: the QCD axion solving the strong-CP problem, mass tied to f_a (DFSZ/KSVZ classes) [D48-B43–B46]. ALP (axion-like particle): generic ultralight pseudoscalar *not* tied to QCD; broader mass/coupling space, no strong-CP motivation required [Level B; PDG [D48-B226]]. |
| **Sterile vs active neutrino DM** | Active neutrinos: SM, hot DM, excluded as dominant component (§3.1.2). Sterile: SM-singlet, keV-scale, produced by oscillation, cold-ish (warm) DM candidate [D48-B47, D48-B48]. |
| **SIDM vs self-interacting** | SIDM is the specific Spergel–Steinhardt proposal of velocity-independent σ/m ~ 1 cm²/g [D48-B49]; "self-interacting DM" is the generic class including velocity-dependent cross sections — modern analyses favor σ(v) models [D48-B139, D48-B206]. |
| **FDM vs ULA vs axion** | FDM (fuzzy DM): the *dynamical* regime of ultralight bosons forming kpc-scale waves/solitons [D48-B50]. ULA: the particle class (ultralight axion-like scalar). The QCD axion is one possible ULA but its mass window is narrower. |
| **PBH vs MACHO** | MACHO: astrophysical compact baryonic objects (stars, remnants, planets). PBH: primordial black holes formed in the early universe — non-baryonic, gravitational candidates spanning 10⁻⁷–10⁵ M_☉ windows [D48-B51, D48-B52, D48-B201–B205]. |
| **Λ vs dark energy vs quintessence** | Λ: the specific w = −1 constant. Dark energy: the generic smooth negative-pressure component inferred from acceleration. Quintessence: a rolling scalar field with w > −1 possibly evolving [D48-B178, D48-B57–B60]. |
| **H₀ tension vs S₈ tension vs growth tension** | Three separate discrepancies (§3.4): distance-ladder vs CMB H₀; weak-lensing vs CMB clustering amplitude; fσ₈ growth-rate vs CMB-inferred growth. Different data, different systematics, possibly different resolutions [D48-B211–B214]. |
| **Missing mass vs dark matter** | Missing mass is the measurement-level observation; dark matter is the inferential conclusion after baryonic exclusions (§3.1.1). |
| **Freeze-out vs freeze-in** | Freeze-out: DM starts in thermal equilibrium and annihilates away until the rate drops below H (WIMPs). Freeze-in: DM never equilibrates; it is slowly produced by decays/scatterings of bath particles (feebly coupled candidates) [Level B; src: [D48-B63, D48-B136]]. |
| **CMB vs BAO standard ruler** | CMB peaks calibrate r_s at recombination; BAO measures r_d at z ~ 0.3–2.3 in galaxy surveys — related but distinct scales with distinct systematics [D48-B21–B26]. |
| **σ_SI per nucleon vs per nucleus** | Per-nucleon convention divides out the A² coherence to give a target-independent number; per-nucleus σ_A = σ_SI × A² (SI) — mixing conventions gives factor-of-A² errors [Level A for the convention; the error is a §3.8 item]. |
| **J-factor vs D-factor** | Annihilation flux ∝ ⟨σv⟩∫ρ²dl (J, squared density — substructure-sensitive); decay flux ∝ Γ∫ρdl/m (D, linear density) [Level B; src: [D48-B193]]. |
| **Level A evidence vs Level A claim** | Evidence level tags the *inferential status*; a Level A phenomenon (e.g., flat rotation curves) can coexist with Level D interpretations (e.g., specific particle identity). Never tag a candidate "Level A" merely because its gravitational motivation is. |

## 3.8 Common misconceptions catalog

*(Twenty-five items; each states the misconception, the correction, and the evidence level of the
correction.)*

1. **"Dark matter is a single hypothesis."** It is a family: particle candidates, modified gravity,
   baryonic remnants, systematics. Correction: present each with its own evidential weight
   [Level A for the multiplicity; reconnaissance §10].
2. **"Ω_DM is the local halo density."** Ω_DM is the cosmological mean (~0.26); the local density is
   ρ_⊙ ≈ 0.3–0.4 GeV/cm³, convention-dependent [D48-B196–B198].
3. **"DAMA/LIBRA proves dark matter."** It claims a modulation; COSINE-100 with the same target found
   no compatible signal; status is contested anomaly [Level C; D48-B94–B96].
4. **"DESI 2024 discovered evolving dark energy."** It is a ~2–3σ hint, sensitive to dataset choices;
   not a discovery [Level C–D; D48-B26].
5. **"Modified gravity is ruled out."** Solar-System and GW170817 constraints are severe but
   screening keeps parts alive; MOND fits rotation curves with one parameter [Level C;
   D48-B14, B72–B75, B84, B153].
6. **"The Bullet Cluster proves all modified gravity wrong."** It rules out dissipationless-baryon-only
   explanations *of that system*; TeVeS-style predictions need careful statement [Level B/C;
   D48-B6, B72].
7. **"WIMP miracle = guaranteed discovery."** Much of the canonical σ_SI–m_χ plane is excluded;
   the miracle was a coincidence of scales, not a prediction of a signal [Level B; D48-B102, B136].
8. **"Axions and ALPs are the same thing."** QCD axion mass is tied to f_a and the strong-CP
   solution; ALPs are a broader class [D48-B43–B46, D48-B226].
9. **"PBHs are excluded as dark matter."** Constraints are mass-window dependent; asteroid-mass and
   other windows remain partially open [Level C; D48-B201–B205].
10. **"Neutrinos are dark matter."** Active neutrinos are hot DM, excluded as dominant component;
    sterile neutrinos are a different candidate [D48-B47, B66].
11. **"Dark energy is a substance like dark matter."** It is defined by w < −1/3 smoothness and
    negative pressure; it need not be particulate at all — Λ is the baseline [D48-B57].
12. **"The H₀ tension proves new physics."** Distance-ladder systematics (Cepheid calibration,
    crowding, SNe Ia standardization) are actively debated [Level C for systematics; D48-B211,
    D48-B212, D48-B214].
13. **"Annual modulation phase is arbitrary."** The expected peak is ~June 2 (Earth's velocity
    maximum); wrong-phase signals are instrumental [Level A for the kinematics].
14. **"The neutrino floor is universal."** It is target-, coupling-, and channel-dependent [D48-B93,
    D48-B109].
15. **"σ_SI limits apply to all candidates."** They assume SI coupling to nucleons; electron-coupled,
    momentum-dependent, or inelastic DM evade standard limits [D48-B110, D48-B136].
16. **"CMB proves dark matter is cold."** CMB+LSS require a clustering component consistent with CDM;
    warm/hot components are bounded but not strictly excluded at all masses [Level B; D48-B21, B47,
    B50].
17. **"Quintessence solves the cosmological-constant problem."** It trades one fine-tuning for
    another (the flatness of the potential); Λ remains the best fit [Level C–D; D48-B60, B175].
18. **"Sterile neutrinos explain LSND/MiniBooNE."** The anomalies are oscillation-physics puzzles;
    their dark-matter interpretation is a separate, constrained hypothesis [Level C–E; no dedicated
    bibliography key — flagged for Part-15].
19. **"All missing mass is one thing."** The dark sector may be multi-component (e.g., axion + WIMP,
    or DM + dark radiation); single-candidate assumption is a simplification [Level D for
    multi-component scenarios].
20. **"Simulation results are observations."** Hydro/N-body sims (EAGLE, FIRE-2, IllustrisTNG)
    reproduce the galaxy population *assuming* CDM; they test consistency, not existence [Level B;
    D48-B141–B144].
21. **"S₈ = σ₈."** S₈ = σ₈(Ω_m/0.3)^{1/2} is the better-constrained combination; quoting σ₈ alone
    mixes parameter degeneracies [D48-B213, D48-B217].
22. **"Freeze-out always gives the right abundance."** It gives the right abundance only for
    ⟨σv⟩ near the weak scale (§3.3 worked example); other mechanisms populate other regions
    [D48-B42, B56].
23. **"Lensing and dynamics measure the same mass."** In modified gravity the lensing potential Σ
    and dynamical potential μ can differ — the μ–Σ split is the MG diagnostic [D48-B84, B88].
24. **"Dark photons are dark matter."** Dark photons are *mediators* of dark-sector interactions;
    they can also be DM candidates via misproduction, but the terms refer to different roles
    [D48-B208, D48-B133].
25. **"The field agrees on what dark matter is."** The community agrees on the *gravitational*
    inference and the *search program*, not on any candidate; presenting a preferred candidate as
    consensus is a category error the treatise's evidence tags exist to prevent.

**Part 3 synthesis.** The vocabulary assembled here is not decorative: every term introduced —
missing mass, σ_SI, exposure, J-factor, w₀wₐ, r_s, S₈, N_eff, screening, μ/Σ — is a coordinate in
the parameter spaces that Parts 5–10 will populate with equations, predictions, and experimental
limits. The distinction tables of §3.7 and the misconception catalog of §3.8 are the treatise's
first line of defense against the domain's characteristic failure mode: reporting a Level C–E
candidate as if it were Level A evidence, or a Level A anomaly (the H₀ discrepancy) as if it were
a Level A discovery of new physics. Part 4 now turns this vocabulary into mathematics.

---

# PART 4 — MATHEMATICAL FOUNDATIONS *(in progress — Ch. 4.1–4.2 complete; Ch. 4.3–4.7 pending Installment 04)*

*(Part 4 assembles the mathematical toolkit the rest of the treatise uses. Prerequisites — Newtonian
dynamics, GR weak field, FLRW, Boltzmann equation, QFT cross sections — are stated at the level of
useful results with citations, per the BLUEPRINT prerequisite rule; derivations that are themselves
the domain's content are given in full. Sections 4.2 (completion)–4.7 continue in Installment 04.)*

## 4.1 Dynamics needed

### 4.1.1 Newtonian orbits and the virial theorem

The dark sector's first mathematical tool is the virial theorem, which converts observed velocities
into masses. For a self-gravitating system in equilibrium, 2K + U = 0 where K is total kinetic energy
and U total gravitational potential energy; for a tracer population with line-of-sight velocity
dispersion σ_los in a roughly isothermal potential, the mass within radius R is

M(<R) ≈ (C/G) σ_los² R,

with C a structure constant of order unity–three depending on geometry and anisotropy (isotropic,
harmonic potential gives C = 3 for a uniform sphere; more realistic halos give C ≈ 2–5) [Level A
for the theorem; Level B for the C-convention systematics; Zwicky's 1933 Coma analysis is the
historical instance [D48-B01]]. The theorem's assumptions — equilibrium, spherical symmetry,
tracer orbits sampling the potential — are the three places real systems fail, and modern mass
estimates use Jeans modeling or lensing instead (which is why "virial mass" and "lensing mass" can
differ by tens of percent).

**Worked example — cluster virial mass (unit-checked).** For a Coma-like cluster with
σ_los ≈ 1000 km s⁻¹ = 10⁶ m s⁻¹ and R ≈ 1 Mpc ≈ 3.086 × 10²² m, taking C = 3:

M ≈ 3 σ² R / G = 3 × (10⁶ m s⁻¹)² × (3.086 × 10²² m) / (6.674 × 10⁻¹¹ m³ kg⁻¹ s⁻²)
  = 3 × 10¹² × 3.086 × 10²² / 6.674 × 10⁻¹¹ kg
  ≈ 1.39 × 10⁴⁶ kg ≈ 7.0 × 10¹⁵ M_☉.

Unit check: σ²R/G has units (m²s⁻²)(m)/(m³kg⁻¹s⁻²) = kg. ✓. This is the classic "missing mass"
scale — the visible galaxy mass is ~10¹³–10¹⁴ M_☉, so the dynamical mass exceeds it by ~two orders
of magnitude [Level A for the arithmetic; Level B for the cluster parameters; Zwicky found a
similar discrepancy with different radius conventions [D48-B01]; modern Coma lensing/X-ray masses
are ~1–2 × 10¹⁵ M_☉ within r₂₀₀, lower than this crude estimate because the isothermal-sphere
extrapolation overestimates — flagged as a convention-dependent illustration, not a measurement].

### 4.1.2 Jeans equations and hydrostatic equilibrium

For a spherical, steady-state, collisionless tracer population the Jeans equation relates the
velocity-dispersion profile σ_r(r) to the gravitational potential Φ:

(1/ρ) d(ρσ_r²)/dr + 2βσ_r²/r = −dΦ/dr,

with anisotropy β = 1 − σ_t²/(2σ_r²). Solving requires assumptions about β(r) — the classic
degeneracy that makes dwarf-galaxy mass profiles uncertain [Level B; methodology cross-ref D31;
dwarf mass profiles: Walker & Peñarrubia [D48-B199]]. For collisional gas (intracluster medium), the
analog is hydrostatic equilibrium dP/dr = −ρ_gas GM(<r)/r², used to infer cluster masses from X-ray
and SZ profiles [Level B; cluster physics → D31; the mass-budget role here; Sarazin [D48-B151],
Voit [D48-B152]].

### 4.1.3 Thin-lens gravitational lensing

The deflection angle for a point mass is α = 4GM/(c²ξ); for an extended lens the convergence κ =
Σ/Σ_crit with critical surface density Σ_crit = c²D_s/(4πG D_l D_ls). Weak lensing measures the
shear γ = κ̄ − κ and the E-mode power spectrum, which probes the *total* matter power spectrum
P(k) — including dark matter — without assuming dynamical equilibrium [Level A for the formalism;
src: Bartelmann & Schneider [D48-B10], Hoekstra & Bartelmann [D48-B9]]. The lensing potential is the
direct observational basis for the μ–Σ MG diagnostic (§3.6).

### 4.1.4 What is stated rather than re-derived

Per the corpus prerequisite rule: the Friedmann equations, the Boltzmann equation in expanding
spacetime, FLRW distance measures, and the linear matter power spectrum P(k) are owned by D33 and
stated here as needed; GR field equations and PPN expansion by D17; QFT cross-section machinery by
D21/D22. Part 4 develops only what the dark sector adds: the specific applications (freeze-out,
recoil spectra, screening potentials) where the generic tools meet the candidate physics.

## 4.2 Particle-physics toolkit as used

### 4.2.1 The Boltzmann equation for relic abundance

The master equation for any thermally produced relic is the Boltzmann equation for the comoving
number density Y = n/s (n = number density, s = entropy density):

sH dY/dx = −(s/x)[⟨σv⟩(Y² − Y_eq²) + decay-source terms],   x ≡ m/T,

where H is the Hubble rate, ⟨σv⟩ the thermally averaged annihilation cross section, and Y_eq the
equilibrium abundance. In the radiation era H ∝ T², so the freeze-out condition
Γ_ann = n⟨σv⟩ ~ H translates to a temperature T_f ~ m/20–m/30 for weak-scale WIMPs, and the
asymptotic abundance is approximately

Ω_χ h² ≈ (3 × 10⁻²⁷ cm³ s⁻¹)/⟨σv⟩   (s-wave, velocity-independent limit),

with corrections for p-wave (⟨σv⟩ ∝ v², suppressed at freeze-out) and resonant/coannihilation
channels [Level B for the framework; derivation completed in Part 5; src: [D48-B42, D48-B56,
D48-B62, D48-B66]]. The equation's structure explains why the abundance is *insensitive* to most
microphysics: it depends on ⟨σv⟩ only through a logarithmic freeze-out integral, which is the
mathematical content of the "WIMP miracle" being robust yet coincidental (§3.3 worked example).

### 4.2.2 Thermal averaging

The quantity entering the Boltzmann equation is not the zero-temperature cross section σ but the
thermal average over the bath's Maxwell–Boltzmann (or quantum-statistical) momentum distribution:

⟨σv⟩ = (1/n_eq²) ∫ d³p₁ d³p₂ f₁ f₂ σ v_rel Møller flux factor,

which for nonrelativistic particles reduces to the familiar expansion
⟨σv⟩ = a + b⟨v²⟩ + … = a + 6b/x_f + …, x_f = m/T_f.

The constant term a (s-wave) dominates for most WIMP models; the v² term (p-wave) is suppressed by
⟨v²⟩ ~ 6T/m ~ 0.2 at freeze-out, changing the abundance by a factor ~5–10 and altering indirect-
detection rates today (where v ~ 10⁻³ c, p-wave signals are ~10⁶ times weaker than at freeze-out).
This velocity dependence is why indirect-detection limits and relic-abundance requirements probe
different combinations of couplings — a point the framework comparison of Part 6 exploits
[Level B; src: [D48-B42, D48-B62, D48-B135]].

### 4.2.3 Freeze-in and misalignment dynamics

**Freeze-in** applies when the DM coupling is so small that the particle never reaches chemical
equilibrium: its Boltzmann equation loses the Y² back-reaction term and becomes a pure source,
dY/dt ∝ ⟨σv⟩_prod n_bath², so the yield grows approximately linearly in time until production shuts
off. The relic abundance is therefore *proportional* to the (tiny) coupling — the opposite of
freeze-out, where abundance is inversely proportional to ⟨σv⟩. Feebly coupled candidates (dark
photons with kinetic mixing ε ≲ 10⁻¹⁰, sterile neutrinos produced by oscillation rather than
scattering) populate this regime [Level B; src: [D48-B63, D48-B136, D48-B208]].

**Misalignment** applies to bosonic fields. A real scalar a with potential V(a) = ½m²a² displaced
to a₀ = f_a θ_i in the early universe obeys the damped oscillator equation in an expanding
background:

ä + 3Hȧ + m²a = 0.

While H ≫ m the field is overdamped and frozen at a₀; when H ~ m it begins oscillating, and the
oscillation energy redshifts as matter (ρ ∝ a⁻³). For the QCD axion the mass turns on at the QCD
phase transition, and matching the oscillation onset to entropy production gives the standard
scaling Ω_a h² ∝ f_a^{7/6} m_a^{−1/2} θ_i² — the 7/6 exponent reflecting the temperature-dependent
axion mass m_a(T) ∝ T^{−3.7} near the transition [Level B; full derivation deferred to Part 5;
src: [D48-B43–B46]]. The same mechanism with a constant mass describes ULAs and fuzzy DM
[D48-B50].

**Non-thermal gravitational production (PBHs)** is not a Boltzmann problem at all: PBHs form by
gravitational collapse of large primordial curvature perturbations (or at phase transitions), so
their abundance is a window function of the primordial power spectrum and formation epoch, not of
a particle cross section [Level B for the framework; src: [D48-B51, B52, B201–B205]].

### 4.2.4 Field-theoretic couplings

The candidate–SM interaction vertices used throughout the treatise, with their detection mapping:

- **Axion–photon:** L ⊃ −(g_{aγγ}/4) a F_{μν}F̃^{μν}; drives Primakoff conversion in haloscopes
  (ADMX, MADMAX), helioscopes (IAXO), and γ-ray signals; g_{aγγ} ∝ 1/f_a is model-dependent
  (KSVZ vs DFSZ differ by ~an order of magnitude) [D48-B43–B46].
- **Axion/ALP–electron and –nucleon:** derivative couplings ∝ ∂_μa ψ̄γ^μγ⁵ψ; drive direct-detection
  electron recoils and stellar-cooling bounds [D48-B110].
- **Dark-photon kinetic mixing:** L ⊃ −(ε/2) F_{μν}F'^{μν}; the dark photon couples to the SM
  EM current with strength εe; produces dark-photon DM via misproduction, dark-photon-mediated
  scattering (σ ∝ ε²α α_D/m_{A'}⁴), and beam-dump signatures (NA64, E137) [D48-B131, B132, B208].
- **Sterile-neutrino mixing:** L ⊃ −(m_D/2)(ν̄_L ν_s + h.c.); produces active–sterile oscillations
  (the Dodelson–Widrow abundance ∝ sin²2θ) and the decay ν_s → ν_a γ with E_γ = m_s/2 [D48-B47,
  B48].
- **WIMP effective operators:** nonrelativistic χ–N operators O₁…O₁₅ (Ch. 10.1), matched to UV
  completions; SI (scalar, A²-coherent), SD (axial-vector, spin-dependent), momentum-dependent, and
  isospin-violating variants each give distinct recoil spectra [Level B; src: [D48-B91–B93]].
- **SIDM mediator exchange:** χχ → χχ via a light (MeV-scale) mediator; σ/m ~ 1 cm²/g requires a
  dark-sector force, not SM couplings [D48-B49, B139, B206].

Each vertex is the dictionary between particle physics and every detection channel treated in
Parts 7–10; the mapping vertex → observable is the domain's central practical result.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    X — Advanced Frontiers and Emerging Physics
CURRENT DOMAIN:        48 — Dark Matter and Dark Energy Physics
CURRENT DOCUMENT ID:   PHYS-D48
CURRENT PART:          Part 1 complete; Part 2 complete; Part 3 complete
CURRENT CHAPTER:       Part 4 in progress — Ch. 4.1 complete; Ch. 4.2 complete (§4.2.1–4.2.4)
COMPLETED SECTIONS:    Part 1 (Ch. 1.1–1.6, Inst-01); Part 2 complete (Inst-01 + Inst-02, Ch. 2.1–2.14);
                       Part 3 complete (Inst-03): §3.1.1–3.1.3 (missing mass vs DM vs DE; baryonic
                       candidates & exclusions; non-baryonic requirement logic), §3.2 (candidate-property
                       vocabulary: mass/coupling/abundance/production/self-interaction/decay lifetime/
                       phase-space), §3.3 (cross-section & rate vocabulary: σ_SI/σ_SD/per-nucleon/exposure/
                       fluxes/J-factor + Lee–Weinberg worked example with unit check), §3.4 (cosmological
                       vocabulary: Ω/w/w₀wₐ/r_s/r_d/σ₈/fσ₈/S₈/A_L/N_eff + H₀ vs S₈ vs growth tension
                       distinction), §3.5 (detection-strategy vocabulary: recoil/modulation/directionality/
                       Migdal/ER-vs-NR/neutrino floor/J-factor/fiducial volume/blind analysis), §3.6
                       (MG vocabulary: MOND/TeVeS/screening chameleon-Vainshtein-symmetron-K-mouflage-
                       disformal/PPN/c_T/μ–Σ), §3.7 (14 terminology distinction tables), §3.8 (25-item
                       misconceptions catalog); Fig. D48-3.1 candidate mass-scale map described
SECTIONS IN PROGRESS:  Part 4 Ch. 4.3–4.7 remaining
REMAINING SECTIONS:    Rest of Part 4 (~5,000–6,000 w): §4.3 direct-detection kinematics (recoil
                       spectrum, SI/SD form factors Helm & spin structure, velocity integrals, annual
                       modulation Fourier, Migdal formalism, electron scattering); §4.4 dark-energy math
                       (FLRW distances, CPL, scalar-field KG in FRW, k-essence sound speed, EFTofDE
                       Horndeski G_i, f(R) scalar-tensor map, screening potentials); §4.5 LSS statistics
                       (P(k), transfer functions, BAO ruler, weak-lensing tomography kernels, Fisher
                       forecasting); §4.6 statistical inference (counts likelihoods, Bayesian evidence,
                       MCMC vs nested sampling, blind protocols, nuisance parameters); §4.7 special
                       functions (Bessel J_l, Legendre, error functions, gamma functions). Part 4
                       then complete. Then Parts 5–15 per TOC_AND_ALLOCATION (~55,000 w remaining)
APPROXIMATE WORD COUNT: 7,053 (wc -w of this installment; cumulative 21,626 of 85,000 target, ~25%)
SOURCES CONSULTED:     plan/RECONNAISSANCE.md; plan/TOC_AND_ALLOCATION.md; plan/BIBLIOGRAPHY.md;
                       MASTER_DIRECTIVE.md; BLUEPRINT.md; standards/STANDARDS_ADDENDUM.md;
                       installments/PHYS-D48-Inst-01.md, PHYS-D48-Inst-02.md
EQUATIONS DOCUMENTED:  verbally/formally stated: virial mass M ≈ Cσ²R/G (worked example: Coma-like
                       cluster σ=1000 km/s, R=1 Mpc, C=3 → M ≈ 7.0×10¹⁵ M_☉, unit-checked);
                       Jeans equation (1/ρ)d(ρσ_r²)/dr + 2βσ_r²/r = −dΦ/dr; hydrostatic equilibrium;
                       thin-lens κ = Σ/Σ_crit, Σ_crit = c²D_s/(4πG D_l D_ls); Boltzmann equation
                       sH dY/dx = −(s/x)⟨σv⟩(Y²−Y_eq²); Ω_χh² ≈ 3×10⁻²⁷/⟨σv⟩ (worked example:
                       ⟨σv⟩=3×10⁻²⁶ cm³/s → Ωh²≈0.1); axion misalignment
                       Ω_a h² ∝ f_a^{7/6} m_a^{−1/2} (stated); w = p/ρ; CPL w(a) = w₀+w_a(1−a);
                       S₈ = σ₈(Ω_m/0.3)^{1/2}; N_eff ≈ 3.04; screening mechanism list; μ/Σ lensing
                       potentials; field-theory vertices (aγγ, dark-photon mixing ε, sterile mixing)
IMPORTANT CONCEPTS ESTABLISHED: missing mass ≠ dark matter ≠ dark energy as three distinct
                       inferences; baryonic-candidate exclusion logic (MACHO microlensing, gas fraction,
                       neutrino hotness); non-baryonic requirement = BBN + microlensing + CMB/LSS;
                       candidate-property vocabulary (mass/coupling/abundance/production/self-interaction/
                       decay/phase-space); σ_SI per-nucleon convention; exposure kg·yr; J vs D factors;
                       H₀ vs S₈ vs growth tensions as distinct; annual-modulation June-2 phase;
                       directionality/Migdal/neutrino-floor concepts; screening mechanisms;
                       μ–Σ MG diagnostic; 14-term distinction tables; 25-item misconceptions catalog
CROSS-REFERENCES CREATED: D33 (owns FLRW/Friedmann/P(k)/distances — stated not re-derived),
                       D17 (GR/PPN), D21/D22 (QFT cross sections, SUSY, neutrino oscillations),
                       D07 (statistical mechanics/Boltzmann ensemble), D31 (cluster/galaxy physics),
                       D34 (PBH physics proper), D35 (GW), D42 (inference methodology), D46/D47
                       (string/axiverse — deferred to Part 10)
UNRESOLVED RESEARCH QUESTIONS: LSND/MiniBooNE anomalies and primary MACHO/EROS/OGLE survey papers
                       (Alcock et al. 2000; Afonso et al. 2003; Wyrzykowski et al. 2011) still lack
                       dedicated bibliography keys — covered textually; add at Part 15. Tremaine–Gunn
                       bound cited via Dodelson & Schmidt [D48-B66] rather than primary source.
KNOWN ERRORS REQUIRING REVIEW: none identified
EXACT NEXT GENERATION TASK: Write PHYS-D48-Inst-04.md — complete Part 4 remainder
                       (§4.3 direct-detection kinematics: recoil spectrum, SI Helm / SD spin form
                       factors, velocity integrals, annual-modulation Fourier, Migdal, electron
                       scattering; §4.4 dark-energy math: FLRW distances, CPL, KG-in-FRW,
                       k-essence sound speed, EFTofDE/Horndeski, f(R) map, screening potentials; §4.5
                       LSS statistics: P(k), transfer functions, BAO, lensing kernels, Fisher; §4.6
                       inference: likelihoods, evidence, MCMC/nested sampling, nuisance params; §4.7
                       special functions) — THEN Part 5 Laws/Equations Ch. 5.1–5.3 (~8,500 w) since
                       Inst-04 owns Parts 4-remainder + Part 5 jointly; Part 6 Frameworks A–C may
                       begin if word budget allows, else defer to Inst-05. Target ~16,000–17,000 w.
```
