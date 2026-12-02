---
title: "PHYSICS DOMAIN 19 — MOLECULAR PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D19-molecular-physics/installments/PHYS-D19-Inst-10.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D19
department: "IV — Modern Physics and Relativity"
domain_number: 19
domain_title: Molecular Physics
version: 1.9
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000 (treatise); this installment ~7,000–9,000"
actual_word_count: "TBD (wc -w, includes markdown/metadata tokens)"
completion_status: "INSTALLMENTS COMPLETE — AUDIT PENDING (prose finished"
---
# PHYSICS DOMAIN 19 — MOLECULAR PHYSICS

```
DOCUMENT ID:            PHYS-D19
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          19
DOMAIN TITLE:           Molecular Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.9
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000 (treatise); this installment ~7,000–9,000
ACTUAL WORD COUNT:      TBD (wc -w, includes markdown/metadata tokens)
COMPLETION STATUS:      INSTALLMENTS COMPLETE — AUDIT PENDING (prose finished
                        at Installment 10; next stage = independent audit
                        per STANDARDS_ADDENDUM §S4)
ACADEMIC LEVEL:         Graduate / research monograph
PREREQUISITE KNOWLEDGE: All prior installments of this treatise; Parts 1–12
                        (structure, spectra, instruments, applications,
                        advanced topics, comparative analysis, open problems)
PRIMARY SUBJECTS       Part 13 Reference & Technical Archive (glossary,
                        equation/symbol indices, constants & units, benchmark
                        molecular-constants tables, classification systems,
                        historical timeline, database directory); Part 14
                        Critical Scientific Synthesis; Part 15 Bibliography
                        (annotated, tiered, gap-resolved)
RELATED DOMAINS:        PHYS-D18, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D24,
                        PHYS-D26, PHYS-D27, PHYS-D28, PHYS-D29, PHYS-D30,
                        PHYS-D31, PHYS-D36, PHYS-D37, PHYS-D38, PHYS-D39,
                        PHYS-D40, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D48,
                        PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: Term-value algebra (Dunham/Watson expansions);
                        rotational-constant evaluation from molecular
                        constants; unit conversion cm⁻¹ ↔ Hz ↔ eV; symmetry
                        notation for point groups and term symbols; archive
                        table conventions (Level A–E evidence tags)
EXPERIMENTAL REQUIREMENTS: None
PRIMARY SOURCES        CODATA 2022 (B79); Herzberg MSS vols. I–IV (B42–B45);
                        Bernath (B46); plan/BIBLIOGRAPHY.md keys B01–B112
SECONDARY SOURCES      Brown & Carrington (B50); Papousek & Aliev (B52);
                        Bunker & Jensen (B53–B54); Israelachvili (B67);
                        Stone (B68); Szabo & Ostlund (B58); Levine &
                        Bernstein (B62); Steinfeld et al. (B63); Schatz (B64);
                        Shapiro & Brumer (B65); TURRO (B66); HITRAN2020 (B74);
                        HITEMP (B75); CDMS/JPL (B76); CCCBDB (B77); Miller
                        BO review (B78); IUPAC Green Book (B80)
KNOWN LIMITATIONS:      Parts 13–15 are archive/synthesis/back-matter; Parts
                        13.5/13.6 tabulate representative textbook values
                        (Level B) rather than exhaustive evaluations —
                        authoritative values reside in CCCBDB/HITRAN/CDMS
                        and Herzberg MSS IV; residual bibliography gaps
                        recorded in Part 15 §15.3; [D19-B41] Kekulé page-range
                        erratum still pending a dated correction note;
                        molecular-clock 10⁻¹⁸ precision values remain Level C;
                        constant-variation claims remain Level D/
                        controversial
NEXT INSTALLMENT:      NONE — Installment series COMPLETE at 10/10. Next
                        stage per STANDARDS_ADDENDUM §S4: independent audit
                        (standards/AUDIT_PROMPT.md → audit/PHYS-D19_AUDIT.md),
                        then errata/correction installments as required.
CITATION CONVENTION:    [D19-Bnn] keys resolve in plan/BIBLIOGRAPHY.md (112
                        entries incl. B87–B94 historical gap-fill and
                        B95–B112 Part-15 frontier gap-fill); evidence levels
                        A–E per STANDARDS_ADDENDUM §S2
```

**Installment:** 10 (FINAL) · **Parts covered:** Part 13 (§§13.1–13.8), Part 14 (§§14.1–14.5), Part 15 (§§15.1–15.4) · **Evidence classification:** inline tags (Level A–E; src: [D19-Bnn]) throughout.

---

# TABLE OF CONTENTS (this installment)

- **PART 13 — REFERENCE & TECHNICAL ARCHIVE** (§§13.1–13.8): archive conventions; §13.2 glossary (~60 terms in four thematic groups); §13.3 equation index; §13.4 symbol index; §13.5 constants, units, numerical conventions; §13.6 key data tables (benchmark molecular constants, term-value formulas, classification systems); §13.7 historical timeline, scientist table, landmark publications; §13.8 database directory.
- **PART 14 — CRITICAL SCIENTIFIC SYNTHESIS** (§§14.1–14.5): what the field has established; frameworks as controlled approximations; contested and uncertain terrain; the BO hierarchy as organizing principle; assessment of open frontiers.
- **PART 15 — BIBLIOGRAPHY** (§§15.1–15.4): tiered annotated structure; gap-resolution ledger (keys B95–B112); residual gaps formally recorded; citation-key usage conventions.

---

# PART 13 — REFERENCE & TECHNICAL ARCHIVE

Part 13 consolidates the treatise's reference material into a single archive. Its function is retrieval, not exposition: a reader of Parts 1–12 should find here every term of art, every equation with its derivation section, the numerical constants and unit conventions under which all quantitative statements were made, benchmark molecular constants, and the classification systems that organize the field's vocabulary. Nothing in Part 13 introduces new physics; every number or name is a transcription of a keyed source and carries the evidence tag of that source. The governing convention is that fixed in Part 1 §1.6: spectroscopic term values are reported in wavenumbers (cm⁻¹) unless stated otherwise, and "constant" subscripts follow the spectroscopic conventions of §13.6.2 (Level A; src: [D19-B80]).

## 13.1 Archive conventions and scope

**Units and constants.** All numerical work uses SI units internally, with the spectroscopic wavenumber ν̃ = ν/c as the customary energy unit (Level A; src: [D19-B80]). The conversion constants used throughout — c = 299 792 458 m s⁻¹, h = 6.626 070 15 × 10⁻³⁴ J s, ℏ = h/2π, k_B = 1.380 649 × 10⁻²³ J K⁻¹, N_A = 6.022 140 76 × 10²³ mol⁻¹, e = 1.602 176 634 × 10⁻¹⁹ C, u = 1.660 539 066 60 × 10⁻²⁷ kg (all exact), and α⁻¹ = 137.035 999 177(21), m_e = 9.109 383 7139(28) × 10⁻³¹ kg, m_p = 1.672 621 925 95(24) × 10⁻²⁷ kg, μ = m_e/m_p = 5.446 170 × 10⁻⁴ — are the CODATA 2022 recommended values (Level A; src: [D19-B79]).

**Evidence tagging in the archive.** Tabulated molecular constants are transcribed from the Herzberg MSS series and its successors [D19-B42–B45] and cross-checked against modern compilations [D19-B46], [D19-B77]; they are tagged Level B (established data with tabular uncertainty not reproduced here). The archive gives the level of constants needed to reproduce the treatise's worked examples and to seed a literature search — not a substitute for CCCBDB/HITRAN/CDMS queries (Level B; src: [D19-B77], [D19-B76]).

**Worked example — evaluating a rotational constant from first principles.** The rotational constant of a diatomic is B_e = h/(8π²cμr_e²) in cm⁻¹ (Level A; src: [D19-B50], [D19-B79]). For CO, taking r_e = 1.1283 Å and isotopic masses m(¹²C) = 12.000 u, m(¹⁶O) = 15.9949 u, μ = (12.000 × 15.9949)/(12.000 + 15.9949) = 6.85621 u = 1.1382 × 10⁻²⁶ kg: B_e = 6.626 070 15 × 10⁻³⁴ / [8π² × 2.997 924 58 × 10¹⁰ × 1.1382 × 10⁻²⁶ × (1.1283 × 10⁻¹⁰)²] = 1.9314 cm⁻¹, against the spectroscopic value B_e = 1.9313 cm⁻¹ — agreement to 0.005% (Level A; src: [D19-B45]). Two practical points: (i) integer masses (12, 16) shift B_e by ~0.02%, larger than the tabulated precision — isotopic masses are mandatory at the fourth decimal; (ii) replacing r_e by the zero-point-corrected r_0 yields B_0 = 1.9225 cm⁻¹, showing that equilibrium and ground-state constants differ at the ~0.5% level — the reason §13.6.2 insists on the e/0 distinction (Level A; src: [D19-B45], [D19-B50]).

## 13.2 Glossary

The glossary condenses the treatise's recurring vocabulary into ~60 defined terms in four thematic groups. Terms owned by neighboring domains are marked; definitions are retrieval aids — the derivation or phenomenology is in the section cited.

### 13.2.1 Identity, structure, and bonding terms

- **Adiabatic / diabatic representation** — basis choice: nuclear kinetic operator diagonal (diabatic) or carrying derivative couplings (adiabatic); unitarily equivalent (Part 4 §4.4.1; Level A).
- **D_e vs D_0** — well-bottom vs v = 0 dissociation energy; D_0 = D_e − ΣZPE. Confusing them is the most common unit error (Part 3 §3.1.4; Level A).
- **Born–Oppenheimer (BO) approximation** — factorization of the wavefunction into electronic and nuclear parts justified by m_e/M_nucleus; its controlled failures are Parts 5 and 7 (Level A; src: [D19-B27], [D19-B78]).
- **Conformer / tautomer / isomer / isotopologue** — distinct nuclear arrangements sharing a formula; isotopologues differ in isotopic composition (Part 3 §3.1; Level A).
- **Conical intersection (CI)** — degeneracy point of adiabatic surfaces where nonadiabatic coupling diverges; double-cone topology (Part 7 §7.4; Level A).
- **Fluxionality** — rapid intramolecular rearrangement making several geometries equivalent on the measurement timescale (Part 3 §3.1.3; Level B).
- **Franck–Condon principle / Duschinsky rotation** — vertical-transition approximation: intensities are vibrational overlaps; polyatomic normal-mode sets related by rotation J plus displacement K (Part 5 §5.6.2, §4.5.4; Level A).
- **Geometric (Berry) phase** — sign change (phase π) acquired encircling a CI loop (Part 10 §10.1; Level A).
- **Hückel theory** — π-electron tight-binding model giving the 4n+2 aromaticity rule; Level A for π systems, C outside (Part 5 §5.4.3).
- **Hund's cases (a)–(d)** — coupling schemes for molecular angular momenta; case boundaries mark where spectroscopic Hamiltonians change form (Part 6 §6.3.2; Level A).
- **Hydrogen / halogen / van der Waals bond** — interaction taxonomy by strength/directionality: H-bond ~10–40 kJ mol⁻¹, halogen bond weaker σ-hole, vdW ~0.1–5 kJ mol⁻¹ (Part 3 §3.3.2; Level B).
- **Inversion / internal rotation / pseudorotation** — the three canonical large-amplitude motions: umbrella (NH₃), torsion (CH₃), ring permutation (Part 7 §7.3.3; Level A).
- **Isotope effect** — observable change on isotopic substitution; dominated by ZPE mass scaling of vibrational frequencies (Part 7 §7.1.4; Level A).
- **Landau–Zener formula** — diabatic passage probability P = exp(−2π|V₁₂|²/ℏv|ΔF|); used for bond formation and CI hopping (Part 7 §7.2.1; Level A).
- **Local mode vs normal mode** — normal modes are mass-weighted Hessian eigenvectors (delocalized); local modes bond-centered, related by orthogonal transformation (Part 4 §4.2.2; Level A).
- **Morse potential** — V(R) = D_e[1 − e^(−a(R−R_e))]², the three-parameter analytic bond model (Part 5 §5.5.1; Level B).
- **PES** — the BO energy E_e(R₁…R_N) as a function of nuclear coordinates; stationary points classify bound and transition structures (Part 4 §4.3; Level A).
- **QTAIM** — Bader's real-space partition of electron density by zero-flux surfaces; complementary bonding ontology (Part 6 §6.1.3; Level B).
- **Resonance (chemical)** — superposition of Lewis/VB structures; bookkeeping for electron delocalization, not physical oscillation (Part 6 §6.1.1; Level B).
- **Rydberg state / quantum defect** — state converging to an ionic core, T_n = T_∞ − R_M/(n−δ_l)²; δ_l parameterizes core penetration (Part 7 §7.4.3; Level A).
- **Spin multiplicity / term symbol** — ²S⁺¹Λ_Ω (or ²S⁺¹Σ_g^±) encoding S, Λ, Ω, parity; the alphabet of electronic spectroscopy (Part 6 §6.3.2; Level A).
- **Transition state / saddle point** — first-order PES saddle; in floppy systems may be an extended region (Part 4 §4.3.1; Level A).
- **VB / MO** — complementary bonding ontologies: electron-pair sharing vs delocalized orbitals; unitary representations of the same wavefunction (Part 6 §6.1; Level A).
- **ZPE** — zero-point energy Σ(1/2)hν̃ above the well minimum; sets D_0, isotope effects (Part 3 §3.1.4; Level A).

### 13.2.2 Spectroscopic and dynamical terms

- **Branch (P/Q/R)** — the three rotational line families in a vibrational band: ΔJ = −1, 0, +1; band structure is the rotational envelope (Part 7 §7.3.1; Level A).
- **Centrifugal distortion** — B_v = B_e − α_e(v+½) − … and the J(J+1)² correction to rotational energies (Part 5 §5.2.2; Level A).
- **Dunham expansion** — E(v,J)/hc = Σ Y_kl (v+½)^k [J(J+1)]^l parameterizing diatomic rovibrational term values (Part 5 §5.3.2; Level A).
- **Effective Hamiltonian** — fitted-constant matrix Hamiltonian reproducing observed term values within a spectroscopic window; Watson and Bunker–Jensen forms are canonical (Part 6 §6.3.1; Level A as spectroscopy).
- **Einstein A/B coefficients** — spontaneous and stimulated emission/absorption rates, related by detailed balance and to oscillator strength and Hönl–London factors (Part 5 §5.6.1; Level A).
- **Fermi / Darling–Dennison / Coriolis resonances** — off-diagonal effective-Hamiltonian couplings: Fermi couples near-degenerate (v,2v′) levels, Darling–Dennison overtone pairs, Coriolis vibration–rotation (Part 7 §7.3.2; Level A).
- **Hönl–London factor** — the rotational line-strength factor in Hund's-case bands; basis of intensity calculations (Part 5 §5.6.2; Level A).
- **ISC / IC / Kasha's rule** — nonradiative decay channels: internal conversion (electronic→vibrational within a spin manifold), intersystem crossing (multiplicity change); Kasha's rule: emission from the lowest excited state of a multiplicity (Part 7 §7.4.4; Level B).
- **Line shape (Doppler / Lorentz / Voigt)** — Gaussian Doppler from thermal motion, Lorentzian from lifetime/collisions, Voigt their convolution; speed-dependent and line-mixing effects at high resolution (Part 8 §8.7.1; Level A).
- **Λ-doubling / l-type doubling / l-resonance** — small splittings of degenerate Π or bending levels by rotation–electronic or rotation–vibration coupling (Part 7 §7.3.3; Level A).
- **Nuclear-spin statistics (ortho/para)** — Pauli/Bose symmetry constraint on total wavefunction; fixes spin-isomer populations (H₂ ortho:para = 3:1) and intensities (Part 7 §7.3.4; Level A).
- **Oscillator strength / TRK sum rule** — dimensionless integrated absorption strength; Σf = N_e is an exact constraint on computed spectra (Part 5 §5.6.1; Level A).
- **Partial wave / S-matrix / cross section** — angular-momentum decomposition of scattering; S_l = e^(2iδ_l) gives cross sections; glory/rainbow/diffraction are stationary-phase features (Part 6 §6.4.5; Level A).
- **Predissociation / autoionization / Feshbach resonance** — decay/structure mechanisms above the lowest asymptote: bound→continuum on neutral PES, superexcited→ionic continuum, closed-channel bound state embedded in continuum (Part 7 §7.4.2, §7.5.3; Level A).
- **RET/VET** — near-resonant energy transfer; dipole–dipole R⁻⁶ allowed, exchange short-range (Part 7 §7.5.1; Level B).
- **Selection rule** — symmetry/angular-momentum constraint; violations via intensity borrowing are information (Part 5 §5.6.3; Level A).
- **Shape vs Feshbach resonance** — quasibound state behind centrifugal barrier in open channel vs closed-channel bound state degenerate with continuum (Part 7 §7.5.3; Level A).
- **Stark / Zeeman effect (molecular)** — level splitting by external fields; first-order only for symmetric tops; principle of Stark deceleration (Part 5 §5.2, §10.2; Level A).
- **Term / level / state** — term = level set sharing a term symbol; level = eigenstate; state = wavefunction (Part 3 §3.6.2; Level A).
- **Transition dipole / line strength** — ⟨ψ′|μ̂|ψ″⟩ and its M-summed square; the tabulated quantity (Part 5 §5.6.1; Level A).
- **Level hierarchy** — electronic > vibrational > rotational > hyperfine (~10⁴, 10²–10³, 1–10², 10⁻³–10⁻¹ cm⁻¹); coupled via effective Hamiltonian (Part 3 §3.2.1; Level A).
- **Voigt / speed-dependent line shape** — Doppler+collisional convolution; speed-dependent variants resolve velocity–collision correlation (Part 8 §8.7.1; Level B).

### 13.2.3 Experimental, computational, and frontier terms

- **Adiabatic passage / STIRAP** — coherent two-photon transfer to absolute rovibrational ground state without heating (Part 10 §10.2; Level A).
- **Anharmonicity** — deviation of vibrational levels from the harmonic ladder; parameterized by ω_ex_e and higher Dunham coefficients (Part 5 §5.3.2; Level A).
- **Buffer-gas cooling / CBGB** — collisional cooling by helium at ~1–4 K producing internally cold slow beams (Part 8 §8.1.2, §10.2; Level A; apparatus → D44).
- **CARS / SRS / SERS / FSRS** — nonlinear Raman family: coherent anti-Stokes, stimulated, surface-enhanced (→D28), femtosecond stimulated (→D39) (Part 8 §8.2.2; Level B).
- **Surface hopping / wavepacket propagation** — Tully's fewest-switches trajectory hopping vs quantum propagation on coupled surfaces (Part 6 §6.4, §10.1; Level B).
- **Doppler / pressure / self broadening** — the three dominant line-broadening mechanisms (Part 8 §8.7.1; Level A).
- **Feshbach resonance / magnetoassociation / photoassociation** — field- or laser-tuned free-bound association of ultracold atoms into weakly bound molecules (Part 10 §10.2; Level A; apparatus → D44).
- **Franck–Condon breakdown** — failure of the simple FC picture via Duschinsky rotation or Herzberg–Teller borrowing (Part 7 §7.4.1; Level B).
- **LIF / REMPI / ZEKE / MATI / UPS / XPS** — electronic-spectroscopy instruments: fluorescence, multiphoton ionization, threshold ionization, photoelectron spectroscopy (Part 8 §§8.3.1–8.3.2; Level A).
- **Molecular clock / frequency comb** — molecular transition as frequency standard; microwave (NH₃, CH₄) and optical-lattice clocks; combs give absolute-frequency reference (Part 9 §9.3.1; Level B–C at 10⁻¹⁸).
- **Nonadiabatic coupling** — nuclear-kinetic-energy matrix element between electronic states; diverges at CIs; eliminated or retained by adiabatic/diabatic choice (Part 4 §4.4.1; Level A).
- **Optical cycling / dark state / repump** — conditions for molecular laser cooling: closed transitions need vibrational repumps and field/RF remixing of dark states (Part 10 §10.2; Level A).
- **Parity violation (molecular)** — predicted enantiomer energy difference from weak-interaction parity-odd coupling; unobserved, below current resolution (Level D; src: [D19-B110]).
- **Permanent dipole / polarizability / hyperpolarizability** — molecular response hierarchy entering Stark effect and intermolecular potentials (Part 3 §3.3.4; Level A).
- **Roaming dynamics / reaction-path bifurcation** — barrierless large-amplitude wandering before reaction; dynamical branching of the minimum-energy path (Part 10 §10.3.2; Level B–C).
- **S-matrix / T-matrix / cross section** — asymptotic scattering observables; T-matrix elements give state-to-state cross sections (Part 6 §6.4.5; Level A).
- **Sensitivity coefficient K_μ / K_α** — ∂lnν/∂lnμ or ∂lnν/∂lnα; large-|K| transitions probe constant variation (Part 9 §9.4.1; Level B–C).
- **Stark / Zeeman / AG deceleration** — molecular-slowing methods: time-varying electric, magnetic, alternating-gradient fields (Part 8 §8.5.2, §10.2; Level A; apparatus → D44).
- **Supersonic / effusive / seeded beam** — beam-source hierarchy: effusive (thermal), supersonic (translationally cold), seeded (carrier-gas thermalization) (Part 8 §8.1.2; Level A).
- **Vibrational / electronic predissociation** — tunneling through barrier on same state vs coupling to repulsive excited state (Part 7 §7.4.2; Level B).
- **VMI / COLTRIMS** — velocity-map imaging and recoil-ion momentum spectroscopy; complete product kinematics (Part 8 §8.4.1; Level A).

### 13.2.4 Systems and frontier terms

- **Cluster / magic-number cluster / jellium model** — aggregate intermediate between molecule and bulk; magic numbers mark shell-closing sizes; jellium treats delocalized electrons in uniform positive background (Part 7 §7.6.2, §10.6; Level B).
- **Conical intersection / avoided crossing / curve crossing** — degeneracy structures: true CI (coupling diverges), avoided crossing (split, Landau–Zener passage), diabatic crossing (Part 7 §7.2.1, §7.4; Level A).
- **Efimov state / universal few-body physics** — geometric three-body spectrum E_n = E_0exp(−2πn/s_0), s_0 ≈ 1.00624; first observed in ultracold Cs (Level A theory, B experiment; src: [D19-B107]).
- **Hydrated electron / Zundel / Eigen** — proton-defect structures in water: cavity-bound electron, shared-proton H₅O₂⁺, hydronium H₉O₄⁺ (Part 7 §7.2.4, §10.5.3; Level B).
- **Helium nanodroplet / matrix isolation** — superfluid ⁴He droplets at ~0.4 K (non-perturbing) vs inert-gas/para-hydrogen matrices at ~4–10 K (suppressing but perturbing) (Part 10 §10.5.2; Level A).
- **Macrodimer / Rydberg molecule / dipole-bound anion** — exotic bound species: two Rydbergs bound at μm range; atom bound to Rydberg atom; electron bound to polar molecule's field (Part 10 §10.5.1; Level B).
- **Mass-independent spectroscopy / BO breakdown** — effects beyond BO mass scaling: nonadiabatic, relativistic, field corrections producing isotopologue splittings (Part 7 §7.6.4, §10.7.1; Level B–C).
- **Rotational / vibrational / electronic / hyperfine temperature** — separate effective temperatures of beam degrees of freedom; supersonic beams cool translation but not vibration (Part 8 §8.1.2; Level A).
- **Supersolid / dipolar crystal / dipolar gas** — predicted many-body phases of dipolar molecules; the dipolar gas is realized in KRb/NaK/NaRb (Part 10 §10.2, §12.3; Level B–C).

## 13.3 Equation index

The equation index lists the treatise's central equations with derivation section and key variables; algebraic forms are in the cited sections.

| # | Equation / relation | Section | Variables |
|---|--------------------|---------|-----------|
| E1 | Molecular Schrödinger equation; BO factorization Ψ = ψ_e(r;R)χ(R) | §4.4.1 | H, ψ_e, χ, R |
| E2 | Rigid-rotor energies E = BJ(J+1) (+ (A−B)K² symmetric top) | §4.2.1 | B, J, K, A |
| E3 | Rotational constant B = h/(8π²cI) = h/(8π²cμr²) | §4.2.1, §13.1 | h, c, I, μ, r |
| E4 | Kratzer/Dunham F_v(J) = B_vJ(J+1) − D_v[J(J+1)]² + … | §5.2.2 | B_v, D_v, J |
| E5 | Watson effective Hamiltonian (centrifugal distortion) | §5.2.2 | Watson constants |
| E6 | Vibrational G(v) = ω_e(v+½) − ω_ex_e(v+½)² + … | §5.3.2 | ω_e, ω_ex_e, v |
| E7 | Dunham expansion E(v,J)/hc = Σ Y_kl (v+½)^k [J(J+1)]^l | §5.3.2 | Y_kl, v, J |
| E8 | Wilson GF eigenproblem F·L = ΛL | §4.2.2 | F, G, L, Λ |
| E9 | Roothaan–Hall SCF F·C = S·C·ε | §4.4.2 | F, S, C, ε |
| E10 | HF energy; Koopmans' theorem ε_i ≈ −IE_i | §5.4.1 | E_HF, ε_i |
| E11 | Hückel secular determinant |H_ij − εS_ij| = 0 | §5.4.3 | H_ij, S_ij, ε |
| E12 | Lennard-Jones 12-6 V(r) = 4ε[(σ/r)¹² − (σ/r)⁶] | §5.5.1 | ε, σ, r |
| E13 | Morse V(R) = D_e[1 − e^(−a(R−R_e))]² | §5.5.1 | D_e, a, R_e |
| E14 | Dispersion −C₆/r⁶, induction −C₈/r⁸; Casimir–Polder C₆ | §5.5.2 | C₆, C₈, r |
| E15 | Einstein A/B relations + A = 64π⁴ν̃³|μ_fi|²/[3hc³(2J″+1)] | §5.6.1 | A, B, ν̃, μ_fi |
| E16 | Oscillator-strength sum rule Σf = N_e | §5.6.1 | f, N_e |
| E17 | FC factors |⟨χ′|χ″⟩|²; Duschinsky Q′ = JQ″ + K | §4.5.4, §7.4.1 | χ, J, K |
| E18 | Hönl–London rotational line strengths | §5.6.2 | HL factors, J, Λ |
| E19 | Selection rules ΔJ, ΔK, ΔΛ, ΔΣ, parity | §5.6.3 | ΔJ, ΔK, ΔΛ, ΔΣ |
| E20 | Eyring TST k = κ(k_BT/h)(Q‡/Q)e^(−ΔE‡/k_BT) | §5.7.1 | κ, T, Q‡, Q, ΔE‡ |
| E21 | RRKM k(E) = N‡(E−E₀)/hρ(E) | §5.7.2 | N‡, ρ, E |
| E22 | Landau–Teller V–T energy transfer | §5.7.2 | τ_coll, ΔE, T |
| E23 | Detailed balance / Einstein relations | §5.7.3 | B_lu, B_ul, A_ul, g |
| E24 | S-matrix f(θ) = Σ(2l+1)(S_l−1)/(2ik)P_l(cosθ) | §6.4.5 | S_l, l, k, θ |
| E25 | Master equation dp_i/dt = Σ_j(k_ji p_j − k_ij p_i) | §6.4.4 | p_i, k_ij |
| E26 | Wavepacket propagation iℏ∂Ψ/∂t = HΨ | §6.4.2 | Ψ, H, t |
| E27 | Landau–Zener P = exp(−2π|V₁₂|²/ℏv|ΔF|) | §7.2.1 | V₁₂, v, ΔF |
| E28 | Fortrat parabola ν̃(m) = ν̃₀ + (B′+B″)m + (B′−B″)m² | §7.3.1 | ν̃₀, B′, B″, m |
| E29 | Fermi-resonance 2×2 effective-Hamiltonian mixing | §7.3.2 | V_Fermi, ΔE |
| E30 | NH₃ tunneling splitting (WKB double well) | §7.3.3 | ω, μ, V, E |
| E31 | Rydberg series T_n = T_∞ − R_M/(n−δ_l)² | §7.4.3 | T_n, T_∞, R_M, n, δ_l |
| E32 | Displaced-oscillator Poisson FC factors, Huang–Rhys S | §7.4.1 | S, v |
| E33 | Doppler FWHM Δν̃_D = ν̃₀√(8ln2 k_BT/mc²); Voigt | §8.7.1 | ν̃₀, T, m |
| E34 | Stern–Volmer I₀/I = 1 + k_q[Q]τ₀ | §7.5.1 | k_q, [Q], τ₀ |
| E35 | Optical depth τ(ν̃) = ∫k(ν̃)dz; line-by-line RT | §9.1.1 | τ, k, z |
| E36 | CI hopping P = exp(−2π|V₁₂|²/ℏv|ΔF|); Berry phase π | §10.1 | V₁₂, v, ΔF |
| E37 | Efimov E_n = E₀exp(−2πn/s₀), s₀ ≈ 1.00624 | §10.2.3 | E₀, s₀, n |
| E38 | Dipole–dipole V_dd = d²(1−3cos²θ)/(4πε₀R³) | §10.2.2 | d, θ, R |
| E39 | 10⁻¹⁸ clock arithmetic Δν = ν×10⁻¹⁸ (CO worked example) | §10.7.3 | ν, ν̃, c |
| E40 | BO-breakdown sensitivity coefficients K_μ, K_α | §10.7.1 | K_μ, K_α |

## 13.4 Symbol index

| Symbol | Meaning | Section |
|--------|---------|---------|
| A, B, C | Rotational constants (symmetric/asymmetric top); A also Einstein A | §4.2.1, §5.6.1 |
| D_e, D_0, D_v | Dissociation energies; centrifugal distortion | §3.1.4, §5.2.2 |
| E, E_e | Energy / electronic eigenvalue | throughout |
| F, G | Wilson force-constant / kinetic matrices | §4.2.2 |
| H | Hamiltonian; also Hückel matrix | §4.4.1, §5.4.3 |
| J, K, M | Rotational quantum numbers; projections | throughout |
| N, L, S | Angular momenta (excluding spin / orbital / spin) | §5.2 |
| Q | Partition function; also normal coordinate | §5.7.1, §4.5.4 |
| R | Internuclear distance; also gas constant / Rydberg constant | throughout |
| T | Temperature; also term value T = E/hc | throughout |
| V | Potential energy; also transition dipole | §4.4.1, §5.6.1 |
| α | Fine-structure constant; vibration–rotation constant; polarizability | §13.1, §5.2.2, §3.3.4 |
| β, γ | Hyperpolarizability; linewidth parameter | §3.3.4, §8.7.1 |
| δ | Quantum defect; phase shift δ_l | §7.4.3, §6.4.5 |
| ε | Orbital energy; LJ well depth; permittivity | §5.4.1, §5.5.1 |
| θ | Scattering angle; polar angle; Hückel resonance integral | §6.4.5, §5.4.3 |
| κ | TST transmission coefficient; Ray asymmetry parameter | §5.7.1, §4.2.1 |
| λ | Wavelength; eigenvalue; Λ-doubling | throughout |
| μ | Reduced mass; electron–proton mass ratio; transition dipole | §4.2.1, §9.4.1, §5.6.1 |
| ν, ν̃ | Frequency (Hz); wavenumber (cm⁻¹) | throughout |
| ρ | Density of states; radius of curvature; mass density | §5.7.2, §4.2.1 |
| σ | LJ diameter; spin projection Σ; cross section | §5.5.1, §5.6.3, §6.4.5 |
| τ | Lifetime/coherence time; optical depth; torque | §8.7.1, §9.1.1 |
| φ | Dihedral/internal-rotation angle; wavefunction | §4.2.3 |
| χ | Nuclear wavefunction; Pauling electronegativity | §4.4.1, §5.4.2 |
| ψ, Φ | Electronic / total wavefunction | throughout |
| ω | Angular frequency; vibrational constant ω_e | §4.2.2, §5.3.2 |
| Ω | Total angular momentum projection; solid angle | §5.2.3 |
| Λ | Orbital projection quantum number; Wilson Λ matrix | §5.2.3, §4.2.2 |
| Σ | Spin projection; summation symbol | §5.2.3 |
| Δ | Energy gap; Laplacian; isotope shift | throughout |

## 13.5 Constants, units, and numerical conventions

### 13.5.1 CODATA 2022 constants used in this treatise

| Constant | Symbol | Value | Level | Source |
|----------|--------|-------|-------|--------|
| Speed of light | c | 299 792 458 m s⁻¹ | A | B79 |
| Planck / reduced Planck | h / ℏ | 6.626 070 15e-34 J s / 1.054 571 817e-34 J s | A | B79 |
| Boltzmann / Avogadro | k_B / N_A | 1.380 649e-23 J K⁻¹ / 6.022 140 76e23 mol⁻¹ | A | B79 |
| Elementary charge / atomic mass | e / u | 1.602 176 634e-19 C / 1.660 539 066 60e-27 kg | A | B79 |
| Electron / proton mass | m_e / m_p | 9.109 383 7139e-31 / 1.672 621 925 95e-27 kg | A | B79 |
| Electron–proton mass ratio | μ = m_e/m_p | 5.446 170e-4 | A | B79 |
| Fine-structure constant | α | 1/137.035 999 177 | A | B79 |
| Rydberg constant / Bohr radius / Hartree | R_∞ / a₀ / E_h | 10 973 731.568 160 m⁻¹ / 5.291 772 109 03e-11 m / 27.211 386 245 988 eV | A | B79 |
| cm⁻¹ in J / eV / Hz | — | 1.986 445 86e-23 J / 1.239 841 984e-4 eV / 2.997 924 58e10 Hz | A | B79 |
| Debye | 1 D | 3.335 64e-30 C m | A | B80 |

### 13.5.2 Unit-conversion conventions

- **Wavenumber ↔ frequency:** ν̃[cm⁻¹] × c = ν[Hz]; e.g., 2143 cm⁻¹ → 6.42 × 10¹³ Hz (Level A; src: [D19-B79]).
- **Wavenumber ↔ energy:** E[J] = hcν̃ × 100; E[eV] = ν̃ × 1.239 841 984 × 10⁻⁴; e.g., 10 000 cm⁻¹ = 1.240 eV (Level A; src: [D19-B79]).
- **Wavenumber ↔ temperature:** T[K] = 1.438 776 9 × ν̃[cm⁻¹]; e.g., 100 cm⁻¹ ≈ 144 K — used for rotational/vibrational temperatures in beams (Level A; src: [D19-B79]).
- **Wavenumber ↔ wavelength:** λ[μm] = 10⁴/ν̃[cm⁻¹]; e.g., ν̃ = 2170 cm⁻¹ → λ = 4.61 μm, the CO stretch region (Level A; src: [D19-B79]).
- **Rotational constant ↔ bond length:** B_e[cm⁻¹] = h/(8π²cμr_e²), inverted for r_e — the §13.1 worked example (Level A; src: [D19-B50], [D19-B79]).

### 13.5.3 Numerical-precision conventions

Spectroscopic constants are quoted to the precision of the source: equilibrium constants (B_e, ω_e, r_e, D_e) to 4–6 significant figures, ground-state constants (B_0, ν̃₀) to 4–5, derived quantities to propagated precision. Values marked "≈" are representative; authoritative values for specific use are in CCCBDB [D19-B77], HITRAN [D19-B74], or Herzberg MSS IV [D19-B45]. Where a calculation and a tabulated value disagree beyond the tabulated uncertainty, the discrepancy is a physics signal (BO breakdown, Fermi resonance, relativity), not an error — see Part 10 §10.7 (Level B; src: [D19-B46], [D19-B50]).

## 13.6 Key data tables

### 13.6.1 Benchmark molecular constants

Constants for nine benchmark species spanning the treatise's structural classes, transcribed from Herzberg MSS I–IV [D19-B42–B45] and Bernath [D19-B46]; representative, not exhaustive — see §13.5.3.

| Species | Type | Geometry | B_e / cm⁻¹ | ω_e or ν̃_i / cm⁻¹ | D_e / eV | D_0 / eV | Level |
|---------|------|----------|------------|-------------------|----------|----------|-------|
| H₂ | ¹Σ_g⁺ diatomic | r_e 0.74144 Å | 60.853 | ω_e 4401.21 | 4.75 | 4.52 | B |
| HF | ¹Σ⁺ diatomic | r_e 0.9168 Å | 20.956 | ω_e 4138.32 | 6.12 | 5.86 | B |
| CO | ¹Σ⁺ diatomic | r_e 1.1283 Å | 1.9313 | ω_e 2169.81 | 11.23 | 11.09 | B |
| N₂ | ¹Σ_g⁺ diatomic | r_e 1.0975 Å | 1.9982 | ω_e 2358.57 | 9.90 | 9.79 | B |
| O₂ | ³Σ_g⁻ diatomic | r_e 1.2075 Å | 1.4377 | ω_e 1580.19 | 5.21 | 5.12 | B |
| H₂O | C₂ᵥ asym. top | r_OH 0.958 Å, ∠104.5° | A,B,C ≈ 27.9, 14.5, 9.3 | ν̃ 3657, 1595, 3756 | ~10.1 (atomiz.) | — | B |
| CH₄ | T_d spherical top | C–H 1.087 Å | B ≈ 5.24 | ν̃ 2917, 1534, 3019, 1306 | ~18.0 (atomiz.) | — | B |
| NH₃ | C₃ᵥ sym. top | N–H 1.012 Å, ∠107.8° | B ≈ 9.94 | ν̃ 3337, 932.5, 3444, 1627 | ~4.6 (atomiz.) | — | B |
| CO₂ | D∞h linear | r_CO 1.1621 Å | B_e ≈ 0.39 | ν̃₁ 1388 (dyad), ν̃₂ 667, ν̃₃ 2349 | ~16.0 (atomiz.) | — | B |

Notes: (i) for polyatomics the vibrational column gives fundamental band origins including anharmonic shifts; the CO₂ Fermi dyad (ν̃₁ ≈ 1285/1388 cm⁻¹) is the textbook Fermi-resonance example (Part 7 §7.3.2). (ii) D_e for polyatomics is atomization energy from the well bottom; D_0 for diatomics is the spectroscopic dissociation limit. (iii) The NH₃ inversion splitting 0.79 cm⁻¹ (23.87 GHz) is the §7.3.3 worked example, not a rotational constant. (iv) O₂ is a ³Σ_g⁻ ground state with spin structure; B_e is for the lowest spin component.

### 13.6.2 Term-value and spectroscopic formulas

- **Rigid rotor:** F(J) = BJ(J+1) − D[J(J+1)]² + … (linear); symmetric top adds (A−B)K² and K-dependent distortion; asymmetric top requires Watson-Hamiltonian diagonalization (Part 5 §5.2.2; Level A).
- **Vibrational:** G(v) = ω_e(v+½) − ω_ex_e(v+½)² + …; polyatomic G = Σω_i(v_i+½) − ΣΣx_ij(v_i+½)(v_j+½) + … (Part 5 §5.3.2; Level A).
- **Rovibrational:** T(v,J) = G(v) + F_v(J); transition ν̃ = T′ − T″ (Part 5 §§5.2–5.3; Level A).
- **Electronic:** T_e = T_e(origin) + G(v′) + F_v′(J′) − [G(v″) + F_v″(J″)] (Part 7 §7.4.1; Level B).
- **Rydberg:** T_n = T_∞ − R_M/(n−δ_l)² (Part 7 §7.4.3; Level A).
- **Hönl–London:** tabulated rotational line strengths; intensity ∝ ν̃·HL·|μ_e|²·(population) (Part 5 §5.6.2; Level A).
- **Dissociation:** D_0 = D_e − Σ(½ω_i − Σx_ij/4 …) (Part 3 §3.1.4; Level A).

### 13.6.3 Classification systems

- **Point groups** (molecular set): C₁, C_s, C_i, C₂, C₂ᵥ, C₂ₕ, D₂, D₂ₕ, C₃, C₃ᵥ, C₃ₕ, D₃, D₃ₕ, D₃d, C₄, C₄ᵥ, D₄, D₄ₕ, C₅ᵥ, D₅ₕ, C₆ᵥ, D₆ₕ, C∞ᵥ, D∞ₕ, T, T_d, T_h, O, O_h, I, I_h, K_h. Examples: HCl → C∞ᵥ; CO₂ → D∞ₕ; H₂O → C₂ᵥ; NH₃ → C₃ᵥ; CH₄ → T_d; benzene → D₆ₕ; C₆₀ → I_h (Level A; src: [D19-B53], [D19-B54]).
- **Electronic-state labels:** ²S⁺¹Λ_Ω with parity ± and g/u for homonuclear; Λ = 0,1,2,… ↔ Σ,Π,Δ,…; e.g., H₂ X¹Σ_g⁺, O₂ X³Σ_g⁻, NO X²Π, CO A¹Π (Level A; src: [D19-B42], [D19-B44]).
- **Scattering channels:** labeled by asymptotic fragment states (v, J, Λ, Σ, Ω) plus partial wave l and total J; open/closed by energy vs thresholds; shape vs Feshbach by open/closed-channel origin (Part 7 §7.5.3; Level A).
- **Band-system notation:** upper/lower state symmetries plus historical names (CO Fourth Positive A¹Π–X¹Σ⁺; O₂ Schumann–Runge B³Σ_u⁻–X³Σ_g⁻); Herzberg letters label states within a configuration (Part 7 §7.4.1; Level B; src: [D19-B42], [D19-B44]).
- **Vibrational-mode notation:** ν_i fundamentals, ν_i+ν_j combinations, 2ν_i overtones, ν_i+l_i degenerate-mode angular momentum; Fermi pairs denoted explicitly (Part 5 §5.3.2; Level A).
- **Nuclear-spin isomers:** ortho (parallel spins) vs para (antiparallel); H₂ ortho:para = 3:1, NH₃ = 1:1 (Level A; src: [D19-B42]).

## 13.7 Historical timeline, scientist table, and landmark publications

### 13.7.1 Historical timeline (selected milestones)

| Year | Event | Level | Source |
|------|-------|-------|--------|
| 1808 | Dalton atomic theory; Gay-Lussac combining volumes | A | B81, B82 |
| 1811 | Avogadro's hypothesis | A | B01 |
| 1858 | Cannizzaro atomic weights; Kekulé tetravalent carbon | A | B83, B92 |
| 1860 | Kirchhoff–Bunsen spectral analysis | A | B26 |
| 1865 | Kekulé benzene ring | A | B93 |
| 1869 | Andrews' CO₂ isotherms | B | B41 |
| 1873/79 | van der Waals equation of state | A | B02 |
| 1874 | van't Hoff tetrahedral carbon; Le Bel stereochemistry | A | B05, B91 |
| 1884/87 | Arrhenius electrolytic dissociation | A | B06 |
| 1886–88 | Deslandres band-spectra systematics | A | B87 |
| 1894–98 | Ramsay's noble gases | A | B04, B84 |
| 1896–98 | Boltzmann kinetic theory | A | B03 |
| 1916 | Kossel ionic bonding; Lewis electron-pair bonding | A | B90, B07 |
| 1920 | Kratzer rotational expansion | A | B89 |
| 1924 | Stern molecular beams; Lennard-Jones 12-6 | A | B19, B14 |
| 1925 | Pauli exclusion; Hund coupling cases; Uhlenbeck–Goudsmit spin | A | B09, B08 |
| 1926 | Franck–Condon principle; Schrödinger equation | A | B30 |
| 1927 | Born–Oppenheimer; Heitler–London H₂ | A | B27, B10 |
| 1928 | Raman effect; Mulliken MO begins | A | B24, B11 |
| 1930 | London dispersion; LEP PES | A | B15, B16 |
| 1934 | Møller–Plesset perturbation | A | B29 |
| 1935 | Eyring TST | A | B17 |
| 1937–39 | Rabi molecular-beam resonance | A | B20 |
| 1945–79 | Herzberg MSS atlases | A | B42–B45 |
| 1951–58 | Townes MBRE spectrometer; ammonia maser; microwave spectra | A | B21–B23, B39 |
| 1960 | Laser invention; laser spectroscopy begins | A | (D15 scope) |
| 1970 | Miller BO-breakdown review | A | B78 |
| 1985 | Fullerene discovery (Kroto et al.) | A | B95 |
| 1997 | Velocity-map imaging (Eppink–Parker) | A | B33 |
| 2000 | Tully surface hopping; Bethlem Stark deceleration | A | B35, B106 |
| 2003 | Ultracold molecules from Fermi gas (Regal et al.) | A | B97 |
| 2006 | Efimov resonance observed (Kraemer et al.) | A | B107 |
| 2008 | KRb ground-state dipolar molecules (Ni et al.) | A | B98 |
| 2010 | Ospelkaus KRb chemistry; Shuman laser cooling | A | B99, B102 |
| 2014 | Molecular MOT (Barry et al.) | A | B103 |
| 2015 | NaK dipolar Fermi gas (Park et al.) | A | B100 |
| 2018 | NaRb dipolar collisions (Guo et al.) | A | B101 |
| 2020s | Molecular clocks at 10⁻¹⁸; dark-sector searches | C/D | B46, B78, B79 |

### 13.7.2 Scientist table (selected)

| Scientist(s) | Contribution | Years | Key |
|--------------|--------------|-------|-----|
| Avogadro | Atom/molecule distinction | 1811 | B01 |
| Dalton, Gay-Lussac | Atomic theory; combining volumes | 1808–09 | B81, B82 |
| Cannizzaro | Atomic weights | 1858–60 | B83 |
| Kekulé | Structural theory; benzene | 1858–72 | B92–B94 |
| van't Hoff, Le Bel | Tetrahedral carbon; stereochemistry | 1874 | B05, B91 |
| van der Waals | Equation of state | 1873–79 | B02 |
| Boltzmann | Kinetic theory | 1896–98 | B03 |
| Ramsay | Noble gases | 1894–98 | B04, B84 |
| Arrhenius | Electrolytic dissociation | 1884–89 | B06 |
| Kossel, Lewis | Ionic / electron-pair bonding | 1916 | B90, B07 |
| Hund | Coupling cases; term symbols | 1925–27 | B08 |
| Pauli | Exclusion principle | 1925 | B09 |
| Uhlenbeck & Goudsmit | Electron spin | 1925 | (via B46, B50) |
| Heitler & London | H₂ valence-bond calculation | 1927 | B10 |
| Mulliken | Molecular-orbital theory | 1928–32 | B11, B12 |
| Hückel | π-electron theory | 1931–32 | B13 |
| Lennard-Jones | 12-6 potential | 1924 | B14 |
| London (F.) | Dispersion forces | 1930 | B15 |
| London (M.), Eyring, Polanyi | PES S-matrix | 1930 | B16 |
| Eyring | Activated-complex theory | 1935 | B17 |
| Stern | Molecular beams | 1926 | B19 |
| Rabi | Molecular-beam resonance | 1937–39 | B20 |
| Townes | Microwave spectroscopy; maser | 1951–58 | B21–B23, B39 |
| Raman | Raman effect | 1928 | B24, B86 |
| Born & Oppenheimer | BO approximation | 1927 | B27 |
| Roothaan | SCF equations | 1951 | B28 |
| Franck & Condon | Franck–Condon principle | 1926 | B30 |
| Herzberg | MSS atlases | 1945–79 | B42–B45 |
| Eppink & Parker | Velocity-map imaging | 1997 | B33 |
| Tully | Surface-hopping dynamics | 1990 | B35 |
| Zewail | Femtochemistry | 1988–2000 | B38 |
| Bunker & Jensen | Molecular symmetry; effective Hamiltonians | 1998–2005 | B53, B54 |
| Israelachvili, Stone | Intermolecular forces | 2011–13 | B67, B68 |
| Kroto, Curl, Smalley | Fullerene discovery | 1985 | B95 |
| Doyle group | Buffer-gas cooling | 2002–04 | B104, B105 |
| Bethlem, Meijer | Stark deceleration | 1999–2000 | B106 |
| Regal, Jin | Ultracold molecules | 2003 | B97 |
| Ni, Ye | KRb dipolar molecules | 2008–10 | B98, B99 |
| Park, Zwierlein | NaK dipolar gas | 2015 | B100 |
| Guo, Wang | NaRb dipolar collisions | 2018 | B101 |
| Shuman, DeMille | Laser cooling molecules | 2010 | B102 |
| Barry, DeMille | Molecular MOT | 2014 | B103 |
| Kraemer, Grimm | Efimov observation | 2006 | B107 |
| Quack | Molecular parity violation | 2008 | B110 |

*Note:* the table is selective, not exhaustive; entries without a direct key are covered via the textbooks that treat them. It is a retrieval aid, not a claim of priority.

### 13.7.3 Landmark publications

| Publication | Year | Significance | Key |
|-------------|------|--------------|-----|
| Avogadro, "Essai d'une manière…" | 1811 | Atom/molecule distinction | B01 |
| van der Waals thesis/paper | 1873/79 | First intermolecular potential | B02 |
| Boltzmann, *Vorlesungen* | 1896–98 | Kinetic theory | B03 |
| Hund, "Zur Deutung der Molekülspektren" | 1925 | Coupling cases | B08 |
| Heitler & London, H₂ | 1927 | First QM bond | B10 |
| Born & Oppenheimer | 1927 | BO approximation | B27 |
| Lennard-Jones | 1924 | 12-6 potential | B14 |
| London, dispersion | 1930 | Dispersion forces | B15 |
| London, Eyring & Polanyi | 1930 | PES S-matrix | B16 |
| Eyring, activated complex | 1935 | TST | B17 |
| Rabi et al., MBRE | 1937 | Beam resonance | B20 |
| Townes et al., microwave spectra | 1955 | Molecular microwave | B21 |
| Townes, maser | 1958 | Molecular maser | B22 |
| Beckwith, Townes & Swenson, HCN | 1958 | HCN spectrum | B23 |
| Herzberg MSS I–IV | 1945–79 | Codification | B42–B45 |
| Franck & Condon | 1926 | FC principle | B30 |
| Kratzer | 1920 | Rotational expansion | B89 |
| Deslandres | 1886 | Band systematics | B87 |
| Fortrat | 1924 | Fortrat diagram | B88 |
| Kossel | 1916 | Ionic bonding | B90 |
| Le Bel | 1874 | Stereochemistry | B91 |
| Kekulé benzene papers | 1858–72 | Structural theory | B92–B94 |
| Eppink & Parker, VMI | 1997 | VMI invention | B33 |
| Tully | 1990 | Surface hopping | B35 |
| Zewail | 2000 | Femtochemistry | B38 |
| Miller, BO review | 1970 | BO breakdown | B78 |
| Kroto et al., C₆₀ | 1985 | Fullerene | B95 |
| Toennies & Vilesov | 2004 | Nanodroplets | B96 |
| Regal et al. | 2003 | Ultracold molecules | B97 |
| Ni et al. | 2008 | KRb dipolar | B98 |
| Ospelkaus et al. | 2010 | Ultracold chemistry | B99 |
| Park et al. | 2015 | NaK dipolar | B100 |
| Guo et al. | 2018 | NaRb collisions | B101 |
| Shuman et al. | 2010 | Laser cooling | B102 |
| Barry et al. | 2014 | Molecular MOT | B103 |
| van Buuren et al. | 2009 | CBGB source | B104 |
| Bethlem et al. | 2000 | Stark deceleration | B106 |
| Kraemer et al. | 2006 | Efimov | B107 |
| Dyall & Fægri | 2007 | Relativistic QC | B108 |
| Haberland (ed.) | 1994 | Cluster science | B109 |
| Quack, Stohner & Willeke | 2008 | Molecular PV | B110 |

## 13.8 Database and resource directory

The treatise's quantitative claims draw on the following resources; all are freely accessible or institutionally licensed and are the authoritative source for the constants of §13.6.

| Resource | Coverage | Access | Key |
|----------|----------|--------|-----|
| HITRAN2020 | IR/UV/vis line parameters for atmospheric/astrophysical molecules | https://hitran.org | B74 |
| HITEMP | High-temperature extension for combustion/plasma | https://hitran.org/hitemp/ | B75 |
| CDMS / JPL | Rotational catalogs for ISM and atmospheric molecules | cdms.astro.uni-koeln.de ; spec.jpl.nasa.gov | B76 |
| NIST CCCBDB | Experimental/computational molecular data | https://cccbdb.nist.gov | B77 |
| ExoMol | Theoretical line lists for exoplanet/cool-star atmospheres | https://www.exomol.com | (unkeyed; archival-pointer convention) |
| GEISA | French atmospheric spectroscopic database | geisa.univ-lep.fr | (unkeyed; archival-pointer convention) |
| Herzberg MSS vols. I–IV | Diatomic spectra; polyatomic IR/Raman; polyatomic electronic; diatomic constants | Van Nostrand/Krieger | B42–B45 |
| Bernath, *Spectra of Atoms and Molecules* | Modern comprehensive spectra text | OUP 2016 | B46 |
| CODATA 2022 | Fundamental constants | NIST/IAS | B79 |
| IUPAC Green Book | Quantities, units, symbols | RSC 2007 | B80 |

*Note:* ExoMol and GEISA are standard field resources not assigned dedicated keys during planning; they are listed under the archival-pointer convention (B41, B86) and may be keyed in a future erratum if the treatise's remote-sensing sections require direct citation.

---

# PART 14 — CRITICAL SCIENTIFIC SYNTHESIS

Part 14 evaluates what molecular physics has established, where its frameworks are trustworthy, and which frontier claims deserve the epistemic weight assigned them. Five questions organize the assessment.

## 14.1 What molecular physics has established

**(i) The molecular Hamiltonian is known and its approximations are controlled.** The BO separation is a controlled expansion in m_e/M_nucleus with computable error terms (diagonal BO correction, nonadiabatic coupling, relativistic correction). The hierarchy — exact Schrödinger equation → BO electronic structure → rovibrational effective Hamiltonian → spectroscopic constants — has each level's error estimable in principle; the practical frontier is the large-molecule regime, not the formalism (Level A; src: [D19-B27], [D19-B78]).

**(ii) Spectroscopy is a direct readout of molecular structure.** The effective-Hamiltonian formalism (Dunham, Watson, Bunker–Jensen) compresses full rovibrational dynamics into constants determined by geometry, bonding, and coupling; the inverse problem — geometry from term values — is solved routinely to ~10 atoms and underpins all structural chemistry (Level A; src: [D19-B31], [D19-B50], [D19-B52]). Independent measurements (microwave B_e, IR ω_e, electronic T_e) are mutually consistent within fit uncertainties (Level A; src: [D19-B42–B46]).

**(iii) The bonding picture is unified.** VB, MO, and QTAIM are unitary representations of the same wavefunction answering different questions; Heitler–London (1927) and Hückel (1931) are the two endpoints — first-principles bond derivation and one-electron aromaticity prediction — of the same electronic structure (Level A; src: [D19-B10], [D19-B13], [D19-B55], [D19-B56]).

**(iv) Dynamics is understood at the level of mechanisms.** The coherent (wavepacket), statistical (RRKM/master equation), and mixed (surface-hopping) regimes cover the phenomenology; mechanisms (CIs, avoided crossings, roaming, bifurcations) are established, while quantitative branching-ratio prediction for floppy and far-from-equilibrium systems remains open (Level B; src: [D19-B35], [D19-B36], [D19-B62], [D19-B63], [D19-B64]).

**(v) Molecules are precision instruments.** Molecular clocks and frequency-comb spectroscopy probe fundamental constants at 10⁻¹⁷–10⁻¹⁸; laboratory limits on |Δμ/μ| and |Δα/α| are the most precise constancy tests available, while the astrophysical 10⁻⁵-variation claims remain Level D/controversial (Level B–D; src: [D19-B46], [D19-B78], [D19-B79]).

## 14.2 Frameworks as controlled approximations

The treatise's claim that a "framework" is a controlled approximation with estimable error is strongest for the BO hierarchy and weakest for fitted frameworks.

**Effective Hamiltonians** (Watson, Bunker–Jensen, Dunham) are parameterizations, not approximations: their constants are fit to experimental term values and their predictive power is local to the fit window. Extrapolation beyond the fitted J/v range is unreliable; the treatise's use is always local (Level A for method, B for domain; src: [D19-B31], [D19-B50], [D19-B52]).

**Force fields and machine-learned potentials** are intermediate: classical force fields are limited by functional form; MLPs trained on *ab initio* data reach near-CCSD(T) accuracy but inherit training-set errors and extrapolation risk. An MLP is a learned *representation* of the BO surface, not the surface; its error is not systematically estimable as a coupled-cluster error is (Level B; src: [D19-B60], [D19-B61]).

**Statistical theories** (TST, RRKM, master equation) assume separability of the reaction coordinate and energy randomization faster than reaction — justified for thermal high-pressure reactions, failing for mode-specific excitation, nonergodic systems, and the low-pressure limit. The treatise flags the ergodicity assumption and presents roaming/bifurcation as its known failures (Level B; src: [D19-B36], [D19-B62], [D19-B63], [D19-B64]).

## 14.3 Contested and uncertain terrain

**Cluster structure assignment.** Medium clusters (20–200 atoms) resist unambiguous structural assignment; magic numbers are robust for metal/carbon clusters but less predictive elsewhere. The treatise's Level B treatment and the open problem of Part 12 §12.6 are appropriate (Level B; src: [D19-B44], [D19-B46], [D19-B49], [D19-B109]).

**Liquid water structure.** The Zundel/Eigen picture is established for isolated clusters, but bulk-water structure — proton arrangement, dynamics, quantum delocalization — lacks consensus; jointly owned with D39/D38. Correctly treated as open problem §12.5 (Level B; src: [D19-B43], [D19-B46], [D19-B49], [D19-B52]).

**Fundamental-constant variation.** Laboratory clocks constrain variation at 10⁻¹⁷–10⁻¹⁸ with no detection; quasar claims of 10⁻⁵ variation are Level D/controversial with unresolved systematics (calibration, isotopic abundance, velocity structure). The Level D flagging is correct (Level B–D; src: [D19-B46], [D19-B78], [D19-B79]).

**Molecular parity violation.** Predicted enantiomer splittings ~10⁻¹¹–10⁻¹⁴ relative lie below current resolution; searches for differential effects have no confirmed detection. Level D frontier is correct (Level D; src: [D19-B46], [D19-B110]).

**Ultracold chemistry.** State-to-state rates are demonstrated for a handful of systems; the dipolar many-body phase diagram and three-body loss mechanisms are open; supersolid/crystal stabilization against chemical loss is unsolved (Level B–C; src: [D19-B97–B101]).

## 14.4 The Born–Oppenheimer hierarchy as organizing principle

The treatise's deepest structural claim is that molecular physics is organized by the BO hierarchy, and every "new physics" is the content of a correction to it. Three consequences:

**(i) The hierarchy is a perturbation expansion.** Hyperfine structure probes nuclear-spin coupling, fine structure spin–orbit, Λ-doubling electronic–rotational coupling, BO breakdown the mass-ratio expansion itself. Spectroscopy is the spectroscopy of correction terms — the "background" is BO and the signal is its failure (Level A; src: [D19-B27], [D19-B78]).

**(ii) The hierarchy breaks down predictably.** At conical intersections (coupling diverges), light nuclei (tunneling, ZPE), heavy elements (non-perturbative relativity), and low energies (threshold effects). The treatise's organization around these breakdowns — Part 7 phenomena, Part 10 advanced topics, Part 12 open problems — is the correct response (Level A; src: [D19-B46], [D19-B78]).

**(iii) The hierarchy bridges domains.** The same separation-of-scales logic appears in atomic, nuclear, condensed-matter, and field-theoretic hierarchies; molecular physics is the smallest system where all appear simultaneously, making it the corpus's bridge between D18, D20, D26–D28, and D39 (Level B; src: [D19-B46], [D19-B78]).

## 14.5 Assessment of open frontiers

The eight Part-12 problems assessed for tractability and importance:

1. **Exact PES/spectra for medium/large molecules** — tractable for small systems; MLPs are the promising route but lack systematic error control. Importance: high. Level B.
2. **Nonadiabatic dynamics at CIs** — coherent control demonstrated in small molecules; complex-system extension open. Importance: high (photochemistry, vision). Level B.
3. **Ultracold chemistry** — state-to-state control demonstrated for few systems; dipolar many-body phase diagram largely unexplored. Importance: high (quantum simulation, metrology). Level B–C.
4. **Constant variation / molecular PV** — lab limits at 10⁻¹⁷–10⁻¹⁸; astro claims Level D; PV unobserved. Importance: high (fundamental physics). Level B–D.
5. **Liquid water structure** — jointly owned with D39/D38; no consensus. Importance: high (biophysics, climate). Level B.
6. **Cluster structures** — magic-number clusters characterized; medium-size clusters not. Importance: medium (nanoscience). Level B.
7. **Quantum control of reactions** — photochemical control demonstrated; ground-state control unexplored. Importance: medium (catalysis). Level B–C.
8. **New metrology states** — clocks improved by orders of magnitude; 10⁻¹⁹ frontier speculative. Importance: medium (metrology, dark sector). Level B–D.

The synthesis conclusion: molecular physics is a mature field with a well-understood formalism and clearly identified frontier problems; the treatise's contribution is to map them precisely enough to direct the next generation of work.

---

# PART 15 — BIBLIOGRAPHY

## 15.1 Structure and tiers

The bibliography in `plan/BIBLIOGRAPHY.md` is organized into four tiers plus two addenda: **Tier 1** primary sources (B01–B41: Avogadro 1811 through modern dynamics/imaging papers; B41 is an archival pointer); **Tier 2** authoritative textbooks (B42–B73: Herzberg MSS I–IV, Bernath, Lefebvre-Brion & Field, Bunker & Jensen, Pauling, Szabo & Ostlund, Levine & Bernstein, Steinfeld, Schatz, Shapiro & Brumer, Turro, Israelachvili, Stone, and the electron-spectroscopy texts); **Tier 3** reviews/databases/institutional (B74–B80: HITRAN2020, HITEMP, CDMS/JPL, CCCBDB, Miller BO review, CODATA 2022, IUPAC Green Book); **Tier 4** historical/archival (B81–B86: Dalton, Gay-Lussac, Cannizzaro, Ramsay monograph, Bohr collected works, Raman Nobel Lecture); **Addendum 1** historical gap-fill primaries (B87–B94: Deslandres, Fortrat, Kratzer, Kossel, Le Bel, Kekulé I–III); **Addendum 2** Part-15 frontier gap-fill keys (B95–B112). All entries are cited in-text as [D19-Bnn]; entries 41 and 86 are archival pointers, not fabricated citations.

## 15.2 Gap-resolution ledger

| Gap | Flagged in | Resolution | Key(s) | Status |
|-----|-----------|------------|--------|--------|
| Ultracold molecules: KRb/NaK/NaRb creation & dipolar gases | Inst-08/09 | Regal 2003 (KRb precursor), Ni 2008 (KRb ground state), Ospelkaus 2010 (KRb chemistry), Park 2015 (NaK), Guo 2018 (NaRb) | B97–B101 | CLOSED |
| Ultracold methods: buffer-gas/Stark-deceller/laser-cooling | Inst-08/09 | van Buuren 2009 (CBGB), Egorov 2004 (buffer-gas NH), Bethlem 2000 (Stark decel.), Shuman 2010 (laser cooling), Barry 2014 (MOT), Zeppenfeld 2009 (proposed cooling) | B102–B106, B112 | CLOSED (apparatus depth → D44) |
| Efimov experiments | Inst-08/09 | Kraemer 2006 (first Efimov resonance) | B107 | CLOSED (subsequent species unkeyed — §15.3.iv) |
| Fullerene discovery | Inst-08/09 | Kroto et al. 1985 | B95 | CLOSED (follow-on chemistry unkeyed — §15.3.v) |
| Helium nanodroplets | Inst-08/09 | Toennies & Vilesov 2004 review | B96 | CLOSED (droplet primaries unkeyed — acceptable scope) |
| Relativistic/QED molecular | Inst-09 | Dyall & Fægri 2007 methods monograph | B108 | PARTIAL (QED-correction primaries unkeyed — §15.3.i) |
| Cluster spectroscopy | Inst-09 | Haberland 1994 cluster-science volume | B109 | PARTIAL (dedicated spectroscopy reviews unkeyed — §15.3.ii) |
| Molecular parity violation | Inst-09 | Quack, Stohner & Willeke 2008 review | B110 | CLOSED (PV experimentals unkeyed — acceptable Level D) |
| Cs₂ Feshbach molecules | (new) | Herbig 2003 | B111 | CLOSED |
| Historical primaries (Deslandres…Kekulé) | Inst-01 record | B87–B94 (prior audit) | B87–B94 | CLOSED |
| [D19-B41] Kekulé Berichte page range | prior audit | Unverified ("1334–1434" vs ~1305–1307) | — | OPEN (§15.3.viii) |
| Franck 1912/13, Imes IR papers | prior audit | Covered via B30 | — | OPEN (minor) |
| ExoMol, GEISA databases | Inst-10 §13.8 | Listed as resources, unkeyed | — | OPEN (may key in erratum) |

## 15.3 Residual gaps and formal limitations

The remaining gaps are recorded with justification rather than silently omitted:

**(i) QED-correction molecular primaries.** B108 covers the relativistic method hierarchy but dedicated QED-correction papers (Lamb shift, self-energy, vacuum polarization) for molecular levels are unkeyed; corrections are ~10⁻⁴–10⁻² cm⁻¹ — negligible here. **(ii) Dedicated cluster-spectroscopy reviews.** B109 gives field-level coverage; size-selected-cluster spectroscopy reviews (anion PES, IR photodissociation, X-ray scattering) are unkeyed, reflecting the field's immaturity acknowledged in §12.6. **(iii) Ultracold species beyond KRb/NaK/NaRb.** SrF/CaF/YO/SrOH literatures partially covered (B102–B103 for SrF); species-specific apparatus work deferred to D44. **(iv) Subsequent Efimov experiments.** B107 covers the first observation; Efimov in other species unkeyed — apparatus-level detail. **(v) Fullerene follow-on.** B95 covers discovery; functionalization/nanotubes/metallofullerenes deferred to D26/D30. **(vi) Molecular-clock primaries.** Clock implementations (NH₃, CH₄, SF₆, SrF lattice) are apparatus-level, deferred to D41/D44. **(vii) Constant-variation datasets.** Quasar-absorption claims are Level D/controversial with unresolved systematics; keying them would imply unwarranted confidence. **(viii) [D19-B41] Kekulé erratum.** The archival pointer's Berichte page range conflicts with secondary citations (~1305–1307 vs "1334–1434"); flagged for a dated correction note in a future errata installment rather than silently edited.

## 15.4 Citation-key usage conventions

Keys are used in-text as [D19-Bnn]. Conventions established across the series: Tier-1 primaries (B01–B41) for historical claims and original results; Tier-2 textbooks (B42–B73) for established theory, constants, derivations; Tier-3 reviews/databases (B74–B80) for current data and authoritative constants; Tier-4 archival (B81–B86) for pre-1900 developments; Addendum-1 (B87–B94) for Inst-01 gap-fill primaries; Addendum-2 (B95–B112) for Part-15 frontier gap-fill. Every important claim carries both an evidence level (A–E) and a source class per STANDARDS_ADDENDUM §S2. The audit stage (next) will verify that every [D19-Bnn] key used in the installments resolves to a real entry in plan/BIBLIOGRAPHY.md.

---

## SESSION CONTINUITY RECORD

```
INSTALLMENT:     PHYS-D19-Inst-10
VERSION:         1.9
STATUS:          COMPLETE — Installment series COMPLETE at 10/10.
                 Part 13 Reference & Technical Archive (§§13.1–13.8:
                 glossary ~60 terms in 4 groups; equation index E1–E40;
                 symbol index ~28 grouped entries; CODATA 2022 constants;
                 unit conversions; benchmark molecular-constants table
                 for 9 species; term-value formulas; classification
                 systems; timeline 1808–2020s; scientist table ~55;
                 landmark publications ~47; database directory);
                 Part 14 Critical Scientific Synthesis (§§14.1–14.5);
                 Part 15 Bibliography (§§15.1–15.4: tiered structure,
                 gap-resolution ledger, residual gaps, conventions).
                 Treatise prose is now COMPLETE.
COVERAGE:        All 15 parts of the 15-part template covered across
                 Installments 01–10.
WORKED EXAMPLES: §13.1 B_e evaluation for CO — μ = 6.85621 u;
                 B_e = h/(8π²cμr_e²) = 1.9314 cm⁻¹ vs spectroscopic
                 1.9313 cm⁻¹ (0.005% agreement); isotopic-mass
                 sensitivity shown; B_0 = 1.9225 cm⁻¹ demonstrates
                 e/0 distinction at ~0.5%. Level A.
FIGURES:         None new; Part 13 is tabular/archive material.
                 Figure descriptions remain in Inst-08 (Fig 9.1, 10.1)
                 and Inst-09 (Fig 10.2, 10.3).
EVIDENCE LEVELS: A–E inline throughout; Level B for tabulated constants
                 (§13.6.1) and classification systems; Level A for CODATA
                 and derived formulas; Level D preserved for parity
                 violation and constant-variation claims; Level C for
                 molecular-clock 10⁻¹⁸ precision.
CITATIONS USED:  B01–B112 (all verified keys; B95–B112 added at this
                 stage in plan/BIBLIOGRAPHY.md Addendum 2; no fabricated
                 citations; residual gaps in Part 15 §15.3)
CARRIED FLAGS:   ultracold-molecules gap — CLOSED via B97–B106, B112;
                 fullerene-discovery — CLOSED via B95; helium-nanodroplet
                 — CLOSED via B96; relativistic/QED-molecular — PARTIAL
                 via B108 (QED-correction primaries unkeyed); cluster-
                 spectroscopy — PARTIAL via B109 (dedicated reviews
                 unkeyed); molecular-clock 10⁻¹⁸ values Level C;
                 constant-variation Level D/controversial;
                 [D19-B41] Kekulé page-range erratum OPEN;
                 LJ Part I caveat persists (B14 Part I only)
UNRESOLVED RESEARCH QUESTIONS: none blocking completion; Part 15 §15.3
                 formally records 8 residual bibliography gaps
KNOWN ERRORS REQUIRING REVIEW: [D19-B41] Kekulé Berichte page range
                 ("1334–1434" vs ~1305–1307) — flagged for erratum;
                 no other errors identified
EXACT NEXT GENERATION TASK: NONE for installments. NEXT STAGE per
                 STANDARDS_ADDENDUM §S4: run independent audit using
                 standards/AUDIT_PROMPT.md; output →
                 audit/PHYS-D19_AUDIT.md with severity classifications
                 CRITICAL/MAJOR/MODERATE/MINOR and sections A–G.
                 Corrections applied as new installments or errata
                 files (never silent edits). Regenerate corpus-level
                 00_MASTER_INDEX/corpus_index.json to reflect PHYS-D19
                 status = installments_complete_audit_pending.
```
