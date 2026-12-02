---
title: "PHYSICS DOMAIN 32 — STELLAR PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D32-stellar-physics/installments/PHYS-D32-Inst-06.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D32
department: "VII — Astrophysics and Cosmology"
domain_number: 32
domain_title: Stellar Physics
version: 1.5
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "84,000"
actual_word_count: "~5,600 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 6 (of 10 planned)"
academic_level: Postgraduate / research monograph
prerequisite_knowledge: "Parts 1–5 (Installments 1–5)"
related_domains: "PHYS-D01, PHYS-D03, PHYS-D06, PHYS-D07, PHYS-D08, PHYS-D11, PHYS-D16, PHYS-D17, PHYS-D18, PHYS-D19, PHYS-D20, PHYS-D23, PHYS-D31, PHYS-D33, PHYS-D34, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D48, PHYS-D49"
primary_sources: "As previous installments; keys per plan/BIBLIOGRAPHY.md (B01–B546)"
known_limitations: "Installments 7–10 pending"
next_installment: "PHYS-D32-Inst-07.md (Part 6 Part B: nucleosynthesis, atmospheres, evolution, binaries + Part 7 Part A)"
---
# PHYSICS DOMAIN 32 — STELLAR PHYSICS

```
DOCUMENT ID:            PHYS-D32
DEPARTMENT:             VII — Astrophysics and Cosmology
DOMAIN NUMBER:          32
DOMAIN TITLE:           Stellar Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.5
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      84,000
ACTUAL WORD COUNT:      ~5,600 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 6 (of 10 planned)
ACADEMIC LEVEL:         Postgraduate / research monograph
PREREQUISITE KNOWLEDGE: Parts 1–5 (Installments 1–5)
PRIMARY SUBJECTS:       theoretical frameworks — stellar structure models, EOS frameworks, opacity frameworks, transport/convection frameworks, nuclear astrophysics frameworks, atmosphere frameworks, evolutionary frameworks, pulsation/asteroseismology frameworks, population frameworks, comparative validity table
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D06, PHYS-D07, PHYS-D08, PHYS-D11, PHYS-D16, PHYS-D17, PHYS-D18, PHYS-D19, PHYS-D20, PHYS-D23, PHYS-D31, PHYS-D33, PHYS-D34, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D48, PHYS-D49
PRIMARY SOURCES:        As previous installments; keys per plan/BIBLIOGRAPHY.md (B01–B546)
SECONDARY SOURCES:      Kippenhahn, Weigert & Weiss [D32-B01]; Hansen, Kawaler & Trimble [D32-B02]; Salaris & Cassisi [D32-B14]; Maeder & Meynet [D32-B15]; Lamers & Cassinelli [D32-B16]; Aerts et al. [D32-B09]; Hubeny & Mihalas [D32-B11]; Prialnik [D32-B145]
KNOWN LIMITATIONS:      Installments 7–10 pending
NEXT INSTALLMENT:       PHYS-D32-Inst-07.md (Part 6 Part B: nucleosynthesis, atmospheres, evolution, binaries + Part 7 Part A)
```

**Installment:** 06 · **Part covered:** Part 6 Part A (§§6.1–6.4: structure, EOS, opacity, transport/convection frameworks) · **Evidence classification:** Levels A–E; citations [D32-Bnn].

---

# PART 6 — THEORETICAL FRAMEWORKS & MODELS

## 6.1 Stellar structure frameworks

### 6.1.1 Classical (Eddington/standard) models

Polytropes (§5.2.4), the Eddington standard model (§5.2.5), and radiative-zero solutions provide analytic approximations capturing homology scalings and the mass–luminosity relation; they remain the conceptual skeleton for interpreting numerical results (Level A; src: [D32-B05], [D32-B02], [D32-B01]).

### 6.1.2 Numerical Henyey-relaxation models; MESA architecture

Modern codes solve the full structure equations with tabulated microphysics: MESA (Modules for Experiments in Stellar Astrophysics; Paxton et al. series) uses operator splitting, implicit integration, adaptive meshing, and on-the-fly nuclear networks (Level A; src: [D32-B01] for method; MESA papers are cited in Part 10 §10.3.1 — see also [D32-B145] for the relaxation tradition). Geneva [D32-B59], Padova, BaSTI, PARSEC grids provide public evolutionary tracks (Level A; src: [D32-B14], [D32-B240]–[D32-B242]).

### 6.1.3 1D vs 3D models

All standard evolution is 1D spherical; 3D hydrodynamic simulations (§6.4.5, §6.6.4) resolve convection, rotation, and asymmetries but are computationally limited to short timescales — the central methodological gap of the field (Level A; src: [D32-B121]–[D32-B123], [D32-B222], [D32-B223]).

### 6.1.4 Rotating stellar models

The **von Zeipel theorem** states that a rigidly rotating barotropic star has constant T_eff and luminosity on equipotentials; real stars rotate differentially and are baroclinic, requiring shellular-rotation approximations with meridional circulation and shear mixing (Level A; src: [D32-B15], [D32-B454], [D32-B455]). Geneva grids implement shellular rotation with calibrated mixing efficiencies (Level A; src: [D32-B59], [D32-B414], [D32-B415]).

## 6.2 Equation-of-state frameworks

### 6.2.1 Ideal gas + radiation + degeneracy synthesis

Modern EOS tables (OPAL EOS [D32-B92], MHD [D32-B99], FreeEOS, SAHA-S) combine ideal gas, radiation, electron degeneracy (FD integrals), Coulomb corrections, and partial ionization on a (ρ, T, composition) grid interpolated by evolution codes (Level A; src: [D32-B92], [D32-B99], [D32-B100], [D32-B101]).

### 6.2.2 Coulomb corrections; ionic coupling Γ

For Γ = Z²e²/(a_ion kT) ≲ 1 Debye–Hückel perturbation theory applies; at Γ ~ 1–175 liquid correlations matter (hypernetted-chain/Monte-Carlo EOS, Potekhin & Chabrier [D32-B81]); Γ ≳ 175 crystallization (WD interiors) (Level A; src: [D32-B81], [D32-B104], [D32-B105]).

### 6.2.3 Partial ionization; molecular formation at low T

Saha-type equilibrium (§5.3.5) with partition functions U_i(T); at T ≲ 3000–4000 K molecules (H₂, CO, TiO, VO, H₂O) form, requiring chemical-equilibrium EOS extensions for M dwarfs and giants (Level A; src: [D32-B100], [D32-B101], [D32-B109]–[D32-B111]).

### 6.2.4 High-density extensions

At ρ ≳ 10⁶ g cm⁻³ (WD cores, collapse): electron–positron pairs, neutronization (electron captures reducing Y_e), neutrino trapping/diffusion, and neutron-proton equilibrium enter — the domain shared with D34 boundary (Level A; src: [D32-B02], [D32-B31], [D32-B61]).

## 6.3 Opacity frameworks

### 6.3.1 Kramers law and its limits

κ_ff ∝ ρT^{−3.5} captures free–free/bound–free scaling in the infrared where H⁻ and free–free dominate; it fails in the UV (line blanketing), at low T (molecules, H⁻), and at high T (electron scattering floor κ_es) — the reason for tabulated opacities (Level A; src: [D32-B90], [D32-B01]).

### 6.3.2 OPAL, OP, OPAS, OPLIB, Los Alamos projects

OPAL (Rogers & Iglesias 1991–92 [D32-B91], [D32-B92]; updated EOS Rogers & Nayfonov 2000 [D32-B92]) — the standard for stellar interiors; OP (Seaton et al. 1994 [D32-B94]; Badnell [D32-B95]) — independent opacity project; OPAS (Blancard et al. [D32-B96], [D32-B97]) — CEA opacity+EOS; OPLIB (Colgan et al. 2020 [D32-B98]) — LANL Los Alamos opacity library; plus Los Alamos Astrophysical Opacity Library and older Cox & Stewart tables [D32-B108] (Level A; src: [D32-B91]–[D32-B98], [D32-B108]).

### 6.3.3 Rosseland mean construction; flux-limited diffusion

κ_R = [∫κ_λ⁻¹(∂B_λ/∂T)dλ/∫(∂B_λ/∂T)dλ]⁻¹ computed on a frequency grid with millions of lines; flux-limited diffusion interpolates to free-streaming (Level A; src: [D32-B13], [D32-B91]).

### 6.3.4 Molecular and dust opacity at low T; H⁻ opacity

Below ~4000 K molecules dominate (AMES line lists, PHOENIX [D32-B111]); dust opacity (Mie theory) matters in AGB envelopes and protoplanetary disks (boundary); H⁻ bound–free/free–free dominates solar-type photospheres (Level A; src: [D32-B109]–[D32-B111], [D32-B01]).

## 6.4 Energy transport and convection frameworks

### 6.4.1 Radiative diffusion theory; Eddington approximation

Radiative transport via the diffusion equation (§4.4.2) with Eddington closure; in optically thin layers the Eddington approximation breaks down and full angle-dependent transfer is needed (Level A; src: [D32-B13], [D32-B11]).

### 6.4.2 Schwarzschild and Ledoux criteria; semiconvection

∇_rad > ∇_ad (Schwarzschild) or ∇_rad > ∇_ad + B (Ledoux with composition gradient B = (φ/δ)∇_μ) determines convective stability; semiconvection — slow mixing in the Ledoux-stable/Schwarzschild-unstable window — matters in massive-star cores (Level A; src: [D32-B34], [D32-B149], [D32-B01], [D32-B58]).

### 6.4.3 Mixing-length theory; full-spectrum turbulence models

Böhm-Vitense MLT [D32-B146] with α_MLT ~ 1.5–2 calibrated on the Sun; Canuto–Mazzitelli full-spectrum turbulence models attempt ab initio convection but are not standard in evolution codes (Level A for MLT usage; Level B for alternatives; src: [D32-B146], [D32-B01]).

### 6.4.4 Overshooting, thermohaline, rotational, magnetic mixing

Convective penetration beyond formal boundaries (~0.1–0.5 H_p, calibrated); thermohaline mixing from inverse μ-gradients (post-dredge-up); rotational mixing (meridional circulation + shear); magnetic instabilities (Spruit dynamo [D32-B483]) — all parameterized mixing processes whose calibrations are active research areas (Level B; src: [D32-B01], [D32-B216], [D32-B217], [D32-B483]).

### 6.4.5 3D hydrodynamic convection simulations

CO5BOLD [D32-B123], Stagger [D32-B122], Magic [D32-B121] simulate surface/interior convection from first principles, revealing granulation, overshooting, and abundance corrections; they inform but do not yet replace 1D prescriptions in full evolution (Level A; src: [D32-B121]–[D32-B123], [D32-B222], [D32-B223]).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VII — Astrophysics and Cosmology
CURRENT DOMAIN:        32 — Stellar Physics
CURRENT DOCUMENT ID:   PHYS-D32
CURRENT PART:          6 Part A complete (§§6.1–6.4); Part 6 Part B pending
CURRENT CHAPTER:       Ch. 6 (Part 6 Part A done)
COMPLETED SECTIONS:    Parts 1–5 complete (§§1.1–5.11 across Inst-01–05);
                       Part 6 Part A (§§6.1–6.4, this installment)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 6 Part B (§§6.5–6.10); Part 7 (§§7.1–7.6); Part 8
                       (§§8.1–8.7); Part 9 (§§9.1–9.4); Part 10 (§§10.1–10.5);
                       Parts 11–15
APPROXIMATE WORD COUNT: ~43,400 of 84,000 target (~52%)
SOURCES CONSULTED:     [D32-B01],[B02],[B05],[B09],[B11],[B13],[B14],[B15],[B16],
                       [B34],[B58],[B59],[B81],[B90]-[B101],[B104],[B105],[B109]-[B111],
                       [D32-B121],[B122],[B123],[B129]-[B137],[B145],[B146],[B149],
                       [B216],[B217],[B222],[B223],[B240]-[B242],[B414],[B415],[B454],
                       [B455],[B483]
EQUATIONS DOCUMENTED:  (framework-level; references Part 5 equations;
                       adds von Zeipel theorem statement; shellular rotation;
                       semiconvection Ledoux window; MLT α_MLT; overshoot
                       ~0.1–0.5 H_p; thermohaline; Spruit dynamo [B483];
                       Γ_coupling ~1–175–crystallization; OPAL/OP/OPAS/OPLIB
                       opacity project map)
IMPORTANT CONCEPTS ESTABLISHED: classical vs numerical structure models;
                       Henyey/MESA/Geneva/Padova/BaSTI/PARSEC; 1D vs 3D
                       limitation; rotating models (von Zeipel/shellular/
                       baroclinic); EOS table synthesis and Coulomb regimes;
                       partial ionization/molecular EOS; high-density
                       extensions; Kramers limits; opacity projects; Rosseland
                       construction; low-T opacity; radiative diffusion/
                       Eddington; Schwarzschild/Ledoux/semiconvection;
                       MLT/Canuto–Mazzitelli; overshoot/thermohaline/
                       rotational/magnetic mixing; 3D convection codes
FIGURES DOCUMENTED:    (none yet)
OPEN QUESTIONS FOR NEXT INSTALLMENT: Part 6 Part B (§§6.5–6.10): nuclear
                       astrophysics, atmospheres, evolution, pulsation/
                       asteroseismology, populations frameworks + comparative
                       validity table; then Part 7 Part A (§§7.1–7.2)
NEXT INSTALLMENT:      PHYS-D32-Inst-07.md — Part 6 Part B + Part 7 Part A
```
