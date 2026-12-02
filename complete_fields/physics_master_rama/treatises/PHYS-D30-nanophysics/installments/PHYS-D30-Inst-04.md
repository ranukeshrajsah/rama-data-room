---
title: "PHYSICS DOMAIN 30 — NANOPHYSICS AND MESOSCOPIC PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D30-nanophysics/installments/PHYS-D30-Inst-04.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D30
department: "VI — Condensed Matter and Materials Physics"
domain_number: 30
domain_title: Nanophysics and Mesoscopic Physics
version: 1.1
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "~7,400 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 4 of 9 planned"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Quantum mechanics (D20), linear algebra and differential equations (D03/D05), statistical mechanics (D07), condensed-matter physics (D26/D27), mathematical foundations of Part 4 (this treatise)"
related_domains: "PHYS-D03, D04, D05, D06, D07, D20, D24, D26, D27, D29, D38, D41, D42, D43, D44, D49, D50"
mathematical_requirements: "Eigenvalue problems, boundary-value problems, Green's functions, master equations, scattering theory, dimensional analysis, unit conversion"
experimental_requirements: "None directly; equations are the interpretation layer for Part 8 measurement techniques"
primary_sources: "Landauer 1957/1970; Büttiker 1983/1986; Fulton–Dolan 1987; Averin–Likharev 1986/1991; Kouwenhoven 1997; Goldhaber-Gordon 1998; Newns 1969; Nitzan–Ratner 2003; Kippenberg–Vahala 2008"
secondary_sources: "Imry 1997; Datta 1995/2005; Nazarov & Blanter 2009; Beenakker 1997; Heinzel 2003; Scheer 2013; Galperin–Ratner–Nitzan 2005"
known_limitations: "Installments 5–9 pending; Parts 6–15 incomplete; Part 3 depth deficit unresolved (see continuity record)"
next_installment: "PHYS-D30-Inst-05.md (Part 6 Theoretical Frameworks + Part 7 Part A — coherent transport through Coulomb blockade)"
---
# PHYSICS DOMAIN 30 — NANOPHYSICS AND MESOSCOPIC PHYSICS

```
DOCUMENT ID:            PHYS-D30
DEPARTMENT:             VI — Condensed Matter and Materials Physics
DOMAIN NUMBER:          30
DOMAIN TITLE:           Nanophysics and Mesoscopic Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.1
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      ~7,400 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 4 of 9 planned
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Quantum mechanics (D20), linear algebra and differential equations (D03/D05), statistical mechanics (D07), condensed-matter physics (D26/D27), mathematical foundations of Part 4 (this treatise)
PRIMARY SUBJECTS:       Fundamental equations of nanophysics: quantum confinement, Landauer–Büttiker transport, Coulomb blockade, quantum-dot spectroscopy, molecular-junction transport, nanomechanical and scanning-probe physics
RELATED DOMAINS:        PHYS-D03, D04, D05, D06, D07, D20, D24, D26, D27, D29, D38, D41, D42, D43, D44, D49, D50
MATHEMATICAL REQUIREMENTS: Eigenvalue problems, boundary-value problems, Green's functions, master equations, scattering theory, dimensional analysis, unit conversion
EXPERIMENTAL REQUIREMENTS: None directly; equations are the interpretation layer for Part 8 measurement techniques
PRIMARY SOURCES:        Landauer 1957/1970; Büttiker 1983/1986; Fulton–Dolan 1987; Averin–Likharev 1986/1991; Kouwenhoven 1997; Goldhaber-Gordon 1998; Newns 1969; Nitzan–Ratner 2003; Kippenberg–Vahala 2008
SECONDARY SOURCES:      Imry 1997; Datta 1995/2005; Nazarov & Blanter 2009; Beenakker 1997; Heinzel 2003; Scheer 2013; Galperin–Ratner–Nitzan 2005
KNOWN LIMITATIONS:      Installments 5–9 pending; Parts 6–15 incomplete; Part 3 depth deficit unresolved (see continuity record)
NEXT INSTALLMENT:       PHYS-D30-Inst-05.md (Part 6 Theoretical Frameworks + Part 7 Part A — coherent transport through Coulomb blockade)
```

**Installment:** 04 · **Parts covered:** Part 5 — Fundamental Laws, Principles & Equations (Ch. 5.1–5.6) · **Evidence classification:** Level A/B claims marked with source tags `[D30-Bnn]` per `plan/BIBLIOGRAPHY.md`; convention-dependent formulas and approximate results flagged Level B/C with explicit notes.

**Inline table of contents:** §5.1 Quantum-confinement equations · §5.2 Mesoscopic-transport equations · §5.3 Single-electron and Coulomb-blockade equations · §5.4 Quantum-dot spectroscopy equations · §5.5 Molecular-junction equations · §5.6 Nanomechanical, probe, and surface equations · SESSION CONTINUITY RECORD.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS

Part 5 is the equation archive of the domain: the compact, convention-explicit statements of the laws that Parts 2–4 described qualitatively and Part 6 will embed in theoretical frameworks. For every equation the treatment follows the corpus standard — name, expression, symbol definitions, SI units, physical meaning, domain of validity, and limiting cases — with derivations deferred to Part 4's mathematical machinery and to Part 6's framework presentations. Two conventions must be flagged at the outset because they generate most of the literature's apparent contradictions. First, the conductance quantum appears as `2e²/h` when spin degeneracy is included and as `e²/h` when it is not; this treatise adopts the spin-inclusive `G_0 = 2e²/h = 7.7481 × 10⁻⁵ S` (Level A; [D30-B11, D30-B46, D30-B50]). Second, charging energy appears as `E_C = e²/(2C_Σ)` in the orthodox single-electron-tunneling convention and as `e²/C_Σ` in parts of the quantum-dot literature; the two differ by a factor of two in the *definition of the capacitance reference point*, not in physics, and every use below states its convention explicitly (Level A/B; [D30-B10, D30-B45, D30-B65, D30-B66]). All other formulas are given in SI units; `ħ` denotes the reduced Planck constant, `k_B` Boltzmann's constant, and `e = 1.602176634 × 10⁻¹⁹ C` the elementary charge (Level A; [D30-B62]).

## 5.1 Quantum confinement equations

### 5.1.1 Particle-in-a-box and transverse-mode quantization `E_n ∝ n²`

The simplest confined system — a particle of effective mass `m*` in an infinite rectangular well of dimensions `L_x × L_y × L_z` — has the separable spectrum

`E_{n_x n_y n_z} = (ħ²π²/2m*) · (n_x²/L_x² + n_y²/L_y² + n_z²/L_z²)`,

with `n_i = 1, 2, 3, …` positive integers and Dirichlet boundary conditions `ψ = 0` on all walls (Level A; [D30-B45, D30-B46]). For a two-dimensional electron gas confined to a quantum well of width `L_z`, only the `z`-quantum number is discrete and the in-plane motion remains free, giving subbands

`E_{n}(k_∥) = E_n^{(z)} + ħ²k_∥²/(2m*)`, `E_n^{(z)} = n²π²ħ²/(2m*L_z²)` (n = 1, 2, …),

while for a wire of cross-section `L_y × L_z` both transverse quantum numbers are discrete and only `k_x` remains continuous (Level A; [D30-B46, D30-B48]). The one-dimensional limit — the carbon nanotube and quantum-point-contact cases — quantizes two directions and leaves a 1D dispersion `E_n(k) = E_n + ħ²k²/(2m*)`; for massless Dirac-like nanotube subbands the linear form `E = ±ħv_F|k|` replaces the parabolic one (Level B; [D30-B22, D30-B23, D30-B24]).

The density-of-states consequences are the measurable signatures: in `d` spatial dimensions the free-particle DOS scales as `D(E) ∝ E^{d/2−1}`, so confinement produces the canonical staircase — a 2DEG has a constant DOS, a quantum wire a `1/√(E − E_n)` singularity at each subband edge (van Hove singularity), a quantum dot a set of δ-functions broadened by coupling and temperature, and a quantum well a stepwise DOS with jumps at each `E_n^{(z)}` (Level A; [D30-B46, D30-B48, D30-B52]). The validity boundary is the effective-mass approximation itself: `E_n^{(z)}` must lie well inside a single band and `L_z` must exceed several lattice constants — below that, atomistic tight-binding or `k·p` methods replace the parabolic formula (Level B; [D30-B31, D30-B32, D30-B52]).

### 5.1.2 Subband dispersion and density of states in reduced dimensions

For a general confined geometry the working quantities are the subband dispersions `E_n(k_∥)` and the corresponding DOS. In a parabolic quantum wire the subband energies are `E_{n_y n_z} = ħω_y(n_y + ½) + ħω_z(n_z + ½)` for harmonic confinement, or the rectangular-box form above for hard walls; each subband contributes a 1D DOS

`D_n(E) = (L_x/π)·√(2m*)/(ħ√(E − E_n))·Θ(E − E_n)`,

with `Θ` the Heaviside step function — the square-root divergence at threshold is the 1D van Hove singularity, smeared experimentally by disorder, temperature, and finite length into a peak of width `~Γ` (Level A; [D30-B46, D30-B48]). In a 2D layer each subband contributes a constant `m*/(πħ²)` per spin per valley (including degeneracy factors `g_s g_v`), so the total DOS is a staircase in carrier density — directly observable as steps in the quantum-Hall-regime or Shubnikov–de Haas oscillation periodicity, and as the origin of the factor-of-two conductance counting in §5.2 (Level A; [D30-B11, D30-B46, D30-B52]).

Degeneracies — spin `g_s = 2`, valley `g_v` (2 for Si(100) 2DEGs, 2 for graphene's K/K′ points, chirality-dependent for nanotubes), and orbital/layer indices — multiply the single-band counting; failure to track them is the most common source of factor-of-two errors in interpreting conductance steps (Level A; [D30-B22, D30-B23, D30-B46]). Interface roughness and alloy disorder broaden the ideal step functions into error-function-like onsets whose width measures the disorder potential — the same broadening physics that produces the UCF and weak-localization corrections of §5.2.5 (Level B; [D30-B8, D30-B46]).

### 5.1.3 Effective-mass Schrödinger equation and envelope approximation

The semiconductor nanostructure's working equation — derived in §4.2.2 — is restated here in its standard operator form for the Part-5 archive:

`[−(ħ²/2) ∇·(1/m*(r)) ∇ + V(r)] F(r) = E F(r)`,

where `F(r)` is the slowly varying envelope function, `m*(r)` the position-dependent effective mass (band-edge curvature), and `V(r)` the band-edge potential including heterojunction offsets `ΔE_c(r)`, `ΔE_v(r)`, external electrostatic potentials `eφ(r)`, strain, and exchange terms where relevant (Level A; [D30-B45, D30-B46, D30-B48]). At an abrupt heterointerface the BenDaniel–Duke matching conditions apply: `F` continuous and `(1/m*)∂F/∂n` continuous, ensuring probability-current conservation across mass discontinuities (Level B; [D30-B46, D30-B78]). The equation is an *effective single-particle* description: it presumes a fixed band structure, neglects electron–electron interactions beyond mean-field potentials (except where a Hartree term is added self-consistently), and treats the lattice only through `m*`, `ε_r`, and band offsets — inputs supplied by bulk band-structure theory (boundary → D26/D27) (Level B; [D30-B46, D30-B52]).

Its regime of validity is quantitative: envelope variation length `≫ a` (lattice constant), energy near a single band extremum, interfaces smooth on the atomic scale but sharp on the envelope scale. Violations — ultrasmall clusters below `~2 nm`, atomically sharp interfaces, strong intervalley or multiband coupling — require atomistic methods, and the effective-mass spectrum then serves only as a Level-C starting point (Level B/C; [D30-B31, D30-B32, D30-B33]).

### 5.1.4 Quantum-dot addition spectrum and Coulomb-blockade condition

For a zero-dimensional dot weakly coupled to leads, the total energy of `N` electrons is written in the constant-interaction model as

`U(N) = Σ_{i=1}^{N} ε_i + (E_C/2) N(N − 1) − e α_g V_g N + const`,

where `ε_i` are the single-particle orbital energies (spin-resolved), `E_C` the charging energy, and `α_g = C_g/C_Σ` the gate lever arm converting gate voltage to energy (Level A; [D30-B16, D30-B45, D30-B65]). The chemical potential for adding the `(N+1)`-th electron — the addition energy — is

`μ(N+1) = U(N+1) − U(N) = ε_{N+1} + E_C N + e·(electrostatic terms)`,

which in the simplest shell-free case reduces to equally spaced peaks separated by `Δμ = E_C`, and in general to `μ(N+1) − μ(N) = E_C + Δε` where `Δε` is the single-particle level spacing (Level A; [D30-B16, D30-B45]). The Coulomb-blockade condition — transport suppressed because adding an electron costs more energy than the leads can supply — is

`E_C ≫ k_B T, Γ` (with `Γ = Γ_L + Γ_R` the total lead-coupling width),

while the complementary requirement for *resolved* blockade spectroscopy is `E_C ≫ Δε` avoided only if shells are resolved — in practice both `E_C` and `Δε` must exceed `max(k_BT, Γ)` for clean addition spectra (Level A; [D30-B10, D30-B45]). The conductance peaks occur when `μ(N)` aligns with the lead Fermi level, at gate spacings `ΔV_g = E_C/(e α_g)`; excited-state lines inside the Coulomb diamonds occur at `eV_sd = Δε` or `E_C` offsets, giving the spectroscopic ruler used throughout §5.4 (Level A; [D30-B16, D30-B45, D30-B66]).

**Figure D30-6 (to be rendered):** *Coulomb-blockade phenomenology in a quantum dot.* Three panels. (a) Linear-response conductance `G(V_g)` at `V_sd → 0` and `T ≪ E_C/k_B`: a periodic series of peaks of height `~e²/h` (single-channel limit) separated by `ΔV_g = E_C/(eα_g)`; peak width `~max(k_BT, Γ)/eα_g`. (b) Differential conductance `dI/dV_sd` as a function of gate voltage `V_g` (horizontal) and source–drain bias `V_sd` (vertical): the characteristic "Coulomb diamond" pattern — diamond-shaped regions of suppressed conductance bounded by lines of slope `±α_g/(1−α_g)`-type lever-arm ratios, with excited-state ridges parallel to the diamond edges at energies `Δε`, `2Δε`, and `E_C` offsets. (c) Energy-level cartoon: dot levels `ε_i` spaced by `Δε`, charging parabolas `U(N)` for successive electron numbers, and the lead electrochemical potentials `μ_L`, `μ_R` separated by `eV_sd`; arrows mark allowed sequential-tunneling transitions inside diamonds versus blocked configurations. This figure is the canonical experimental signature of §5.3 and the spectroscopic basis of §5.4.

## 5.2 Mesoscopic transport equations

### 5.2.1 Landauer formula `G = (2e²/h) Σ_n T_n`

The Landauer formula expresses linear-response conductance as a transmission sum:

`G = (2e²/h) Σ_n T_n`,

where `T_n ∈ [0,1]` are the transmission probabilities of the `n` propagating channels (including spin where not already accounted) and the factor `2e²/h` carries spin degeneracy and the per-channel quantum of conductance (Level A; [D30-B3, D30-B4, D30-B46, D30-B59]). The full energy- and bias-dependent form is

`I = (2e/h) Σ_n ∫ dE T_n(E) [f_L(E) − f_R(E)]`,

with `f_{L,R}(E) = [1 + exp((E − μ_{L,R})/k_BT)]^{-1}` the lead Fermi functions and `μ_L − μ_R = eV_sd` (Level A; [D30-B46, D30-B47]). At zero temperature and small bias this reduces to `G = (2e²/h)Σ_n T_n(E_F)`: conductance is transmission evaluated at the Fermi level. The formula's physical content is the scattering interpretation of resistance — every channel contributes at most one conductance quantum, and resistance arises entirely from imperfect transmission, `R = h/(2e²)·(ΣT_n)^{-1}` plus contact effects absorbed into the definition of the measured two-terminal quantity (Level A; [D30-B3, D30-B4, D30-B46]).

The validity conditions: phase coherence across the conductor (`L ≲ L_φ`), elastic scattering only in the central region (inelastic processes enter through energy-dependent `T_n(E)` or through voltage probes), and noninteracting electrons or an effectively noninteracting mean field — interacting extensions are the NEGF/Meir–Wingreen domain of §4.4.3–4.4.4 and Part 6.1 (Level B; [D30-B46, D30-B69]). The formula applies equally to quantum point contacts, diffusive wires in the Landauer regime, molecular junctions (with `T_n` from §5.5), and chaotic cavities — its universality is why it anchors the entire transport part of this treatise (Level A; [D30-B3, D30-B4, D30-B46]).

### 5.2.2 Büttiker multiprobe conductance formula

For a conductor with `N` leads, Büttiker's formula assigns each lead `i` a voltage `V_i` and current

`I_i = (e²/h) Σ_j [T_{ij} V_i − T_{ji} V_j]`,

where `T_{ij}` is the total transmission probability from lead `j` to lead `i` (summed over channels and including spin convention of §5.2.1) (Level A; [D30-B5, D30-B6, D30-B46, D30-B47]). Current conservation `Σ_i I_i = 0` follows from unitarity of the scattering matrix, `Σ_i T_{ij} = Σ_i T_{ji} = M_j` (number of modes in lead `j`), and the formula reduces to the two-terminal Landauer result when only source and drain carry current (Level A; [D30-B5, D30-B6]).

Two consequences structure the phenomenology. First, *voltage probes*: a weakly coupled lead draws negligible net current (`I_4 = 0` determines `V_4`) while absorbing and re-emitting electrons, so its measured voltage includes inelastic phase-breaking effects — the formal justification for four-terminal resistance measurements in diffusive systems (Level A; [D30-B6, D30-B47]). Second, *magnetotransport symmetries*: Büttiker reciprocity `T_{ij}(B) = T_{ji}(−B)` implies the two-terminal conductance is even in magnetic field while nonlocal and Hall-type quantities need not be; Onsager reciprocity `R_{ij,kl}(B) = R_{kl,ij}(−B)` underlies the symmetry relations tested throughout Part 7 (Level A; [D30-B6, D30-B79]). At finite temperature and bias the energy integrals generalize with Fermi functions as in §5.2.1; the formula remains exact for noninteracting electrons (Level A; [D30-B6, D30-B47]).

### 5.2.3 Quantized conductance `G = N·2e²/h` in point contacts

A quantum point contact formed by split gates on a 2DEG adiabatically pinches the electron gas into a saddle-point constriction whose transverse modes open one at a time as the gate voltage is swept (Level A; [D30-B11, D30-B12, D30-B46]). Each fully transmitted spin-degenerate channel contributes exactly `2e²/h`, so the two-terminal conductance staircase is

`G = N · (2e²/h)`, `N = 0, 1, 2, …`,

with `2e²/h = 7.74809 × 10⁻⁵ S` and the corresponding resistance quantum `h/2e² = 12.906 kΩ` (Level A; [D30-B11, D30-B12, D30-B62]). The quantization is exact in the adiabatic, spin-degenerate, zero-temperature limit because the transmission eigenvalues of an ideal saddle are integers `T_n = Θ(E_F − E_n)` — each subband is either fully open or fully closed; deviations arise from non-adiabatic backscattering at the saddle, impurity scattering within the constriction, finite temperature (`k_BT` smearing over `~k_BT`-scale energies), and lifted spin degeneracy in high fields or strong spin–orbit coupling, which halves the step size to `e²/h` (Level A/B; [D30-B11, D30-B12, D30-B46]).

The saddle-point model makes the result quantitative: a parabolic constriction `V(x,y) = V_0 − ½m*ω_x²x² + ½m*ω_y²y²` transmits mode `n` with probability

`T_n(E) = [1 + exp(−2π(E − E_n)/ħω_x)]^{-1}`,

a logistic function transitioning over an energy width `ħω_x` set by the longitudinal curvature — the smooth rounding of the ideal step and the origin of the observed plateau widths (Level B; [D30-B46, D30-B47]). QPCs are thus simultaneously a metrological device — the conductance quantum is now a resistance standard — and a quantum-optical element: a partially transmitting QPC is a tunable electronic beam splitter, the building block of electron interferometry and, in the fractional quantum Hall regime, anyon braiding (Level B; boundary → D26/D29) (Level B; [D30-B11, D30-B12]).

### 5.2.4 Shot noise `S_I = 2e I F` and the Fano factor

Current through a mesoscopic conductor fluctuates even at zero temperature because electron transmission is probabilistic. The zero-frequency shot-noise spectral density is

`S_I = 2e I F`, `F = Σ_n T_n(1 − T_n) / Σ_n T_n`,

where `F` is the Fano factor: `F = 1` for a Poissonian tunnel junction (`T_n ≪ 1`, uncorrelated electron passage), `F = 0` for perfectly transmitted channels (`T_n = 1`, no partition noise), and intermediate values for partial transmission; in the QPC plateau regime `F ≈ 0` while at the step midpoints `F ≈ 1/4` for a single spin-degenerate channel (Level A; [D30-B46, D30-B47]). At finite temperature Johnson–Nyquist noise adds `S_I^{(th)} = 4k_BT G` in parallel, giving the general form `S_I = 4k_BT G + 2e I F·coth(eV/2k_BT)`-type interpolations used in analysis (Level B; [D30-B46, D30-B47]).

Shot noise is the experimental probe of the *transmission eigenvalue distribution* `P({T_n})` of §4.1.3: measuring `S_I` alongside `G` constrains the bimodal DMPK distribution, detects effective charge `e*` in fractional or superconducting systems, and reveals interaction effects invisible to conductance alone — e.g., the enhanced noise of Luttinger-liquid nanotubes or the doubled charge of Andreev pairs (Level B; boundary → D26, D29) (Level B; [D30-B23, D30-B47, D30-B49, D30-B51]). In single-electron devices the same formula describes charge-quantization noise; in molecular junctions it measures whether transport is coherent (energy-independent `T`) or hopping-like (sequential, Poissonian) (Level B; [D30-B55, D30-B56]).

### 5.2.5 Weak localization, Aharonov–Bohm phase, and coherent corrections

Weak localization (WL) is the quantum correction to classical (Drude) conductivity arising from coherent backscattering: in a disordered conductor, an electron and its time-reversed partner traverse the same impurity path in opposite directions, acquire identical phases, and interfere constructively at the origin — enhancing backscattering and *reducing* conductance by `δG_WL ~ −(e²/h)(L_φ/l)`-type logarithmic terms in 2D and `∝ −1/√B`-type magnetoresistance in quasi-1D geometries (Level A; [D30-B8, D30-B46, D30-B50]). A magnetic field breaks time-reversal symmetry, suppresses the correction, and produces negative magnetoresistance; spin–orbit scattering instead produces weak *anti*localization of opposite sign — the sign of the low-field magnetoresistance distinguishing orthogonal from symplectic symmetry classes (Level B; [D30-B8, D30-B49]).

The Aharonov–Bohm phase

`φ = 2π Φ/Φ_0`, `Φ_0 = h/e = 4.135667696 × 10⁻¹⁵ Wb`,

governs all flux-periodic interference: conductance of a ring oscillates as `G(Φ) ∝ cos(2πΦ/Φ_0 + const)` with period `Φ_0` for normal-metal single-electron interference (and `h/2e` for superconducting pairs — the D29 boundary), and the phase is physically real even though the electron never enters the solenoid — the vector potential alone shifts the quantum phase (Level A; [D30-B2, D30-B7, D30-B46]). Universal conductance fluctuations are the aperiodic, sample-specific magnetofingerprints `δG(B)` of magnitude `~e²/h` arising from the same coherent interference over impurity configurations; their statistics — variance, correlation field `B_c ~ ħ/(eL_φ²)`, and temperature scaling — are the experimental window into `L_φ` and the RMT ensembles of §4.3.5 (Level A/B; [D30-B8, D30-B49]).

## 5.3 Single-electron and Coulomb-blockade equations

### 5.3.1 Charging energy `E_C = e²/(2C)` convention and capacitance networks

In the orthodox single-electron-tunneling theory a tunnel junction of capacitance `C` has charging energy

`E_C = e²/(2C)`,

the work required to place one electron on an initially neutral island against its own electrostatic potential `V = e/C` — the factor `½` distinguishing the charging *work* `∫V dq` from the naive `e²/C` (Level A; [D30-B10, D30-B45, D30-B65, D30-B66]). For a real device the island couples to multiple electrodes through capacitances `C_Σ = C_L + C_R + C_g + C_0` (stray), so `E_C = e²/(2C_Σ)` with `C_Σ` the total capacitance; gate and bias voltages enter through lever arms `α_i = C_i/C_Σ`, converting each voltage to an energy shift `−eα_i V_i` of the island's electrochemical potential (Level A; [D30-B10, D30-B45, D30-B66]).

The capacitance-network generalization for multi-island devices replaces the scalar `C_Σ` by the capacitance matrix `C_{ij}`: the electrostatic energy is `U = ½ Σ_{ij} C_{ij}^{-1} Q_i Q_j`-type quadratic form, and each island's addition energy depends on its row of the inverse matrix — the formal origin of cross-capacitance in quantum-dot arrays and charge-qubit couplings (Level B; [D30-B45, D30-B66]). Typical numbers set the temperature scale: `C_Σ ~ 1 fF` gives `E_C ~ 80 μeV ~ 0.9 K`, while `C_Σ ~ 0.1 fF` (molecular-scale junctions, small nanotube dots) gives `E_C ~ 0.8 meV ~ 9 K`, explaining why room-temperature SETs require molecular or nanotube islands (Level B; [D30-B25, D30-B45]). The `E_C` convention must be tracked against the `e²/C` convention used in some mesoscopic texts: they differ by a factor of two in quoted values for the same device (Level A; [D30-B45, D30-B65]).

### 5.3.2 Tunneling rates `Γ ∝ (1/R_T) exp(−2κd)` and the orthodox model

Two tunneling-rate formulas serve different regimes. The *WKB/structural* form for a tunnel barrier of height `φ` and thickness `d` is

`T(E) ∝ exp(−2κd)`, `κ = √(2m*φ)/ħ`,

with `κ ≈ 0.1 Å⁻¹` for typical `φ ~ 1–5 eV` barriers — the origin of the exponential sensitivity of molecular conductance and STM current to distance (Level A; [D30-B18, D30-B45, D30-B80, D30-B81]). The *orthodox-theory* rate for a single-electron box or SET expresses the same physics through the tunnel resistance `R_T` and the electrostatic energy change `ΔF` of the transition:

`Γ(ΔF) = (1/e²R_T) · ΔF / [1 − exp(−ΔF/k_BT)]`  (forward rate for `ΔF > 0`; detailed balance gives the reverse),

which at `k_BT ≪ |ΔF|` reduces to `Γ ≈ ΔF/(e²R_T)` for energetically allowed transitions and to thermally activated `Γ ∝ exp(−ΔF/k_BT)` suppression for blocked ones; the tunnel resistance relates to the barrier transmission by `R_T = h/(2e² T_0)`-type Landauer expressions, unifying §5.2 and §5.3 (Level A; [D30-B10, D30-B45, D30-B65, D30-B66]).

The orthodox model's postulates — sequential incoherent tunneling, `R_T ≫ h/e² ≈ 25.8 kΩ` (so charge is well-defined on the island), `E_C, Δε ≫ k_BT`, negligible quantum charge fluctuations — define its domain of validity; violation of `R_T ≫ h/e²` produces cotunneling (§5.3.4), and `Γ ≳ k_BT` smears the blockade (Level A; [D30-B10, D30-B45, D30-B66]).

### 5.3.3 Stability condition for Coulomb-blockade diamonds

Transport through an SET is allowed only when some transition `(N, V_g, V_sd) → (N±1)` lowers the total free energy — i.e., when an electrochemical potential of the dot lies within the bias window `[μ_R, μ_L]`. With `μ(N)` the addition energies of §5.1.4 and lever arms `α_g`, `α_s`, `α_d` for gate, source, and drain, the boundary lines of a Coulomb diamond in the `(V_g, V_sd)` plane satisfy

`e V_sd = ±[E_add(N) − e α_g (V_g − V_g^N)]`-type relations,

giving diamonds of half-width `ΔV_g = E_C/(eα_g)` and half-height `V_sd^{max} = E_C/[e(1 − α_s + α_d)]`-type lever-arm expressions — the exact slope depends on which capacitances dominate, but the observable content is universal: diamond edges are lines of constant addition energy, their slopes measure lever arms, and their enclosed areas measure `E_C` (Level A; [D30-B10, D30-B16, D30-B45, D30-B66]). Inside a diamond transport is exponentially suppressed (`I ∝ exp(−E_C/k_BT)` residual or cotunneling leakage); on the edges it is resonantly enhanced — the origin of the Coulomb staircase `I(V_sd)` at fixed `V_g` (Level A; [D30-B10, D30-B45]).

**Worked Example D30-WE-4 — Coulomb-blockade energetics of a realistic quantum dot.** *Given:* a GaAs/AlGaAs lateral dot with total capacitance `C_Σ = 100 aF = 1.0 × 10⁻¹⁶ F`, gate lever arm `α_g = 0.30`, operating at `T = 30 mK`; single-particle level spacing `Δε ≈ 100 μeV` (typical for `~100 nm` dots); tunnel couplings `Γ_L = Γ_R = 5 μeV`, so `Γ = Γ_L + Γ_R = 10 μeV`. *Required:* compute `E_C`, the addition-energy scale, the Coulomb-peak spacing in gate voltage, the maximum blockade bias, and check each against `k_BT` and `Γ`. *Governing relations:* `E_C = e²/(2C_Σ)`; peak spacing `ΔV_g = (E_C + Δε·δ)/(eα_g)` where `δ` accounts for shell structure (take `δ = 0` for the simplest shell); diamond half-height `eV_sd^{max} ≈ E_C − eα_g|ΔV_g|/2` at the degeneracy point reduced to `E_C(1 − α_g)`-type estimate — use the standard result that at the charge-degeneracy point the blockade extends to `eV_sd = E_C` when source/drain coupling is symmetric about the dot (Level B for exact lever-arm form). *Calculation:* `E_C = (1.602176634 × 10⁻¹⁹ C)²/(2 × 1.0 × 10⁻¹⁶ F) = 2.56697 × 10⁻³⁸ C² / 2.0 × 10⁻¹⁶ F = 1.2835 × 10⁻²² J`. Convert to meV: `1.2835 × 10⁻²² J / (1.602176634 × 10⁻²² J/meV) = 0.8010 meV`. `k_BT` at 30 mK: `k_B = 8.617333 × 10⁻⁵ eV/K`, so `k_BT = 8.617333 × 10⁻⁵ × 0.030 = 2.585 × 10⁻⁶ eV = 2.585 μeV`. Ratios: `E_C/k_BT = 801 μeV / 2.585 μeV ≈ 310`; `E_C/Γ = 801/10 ≈ 80`; `Δε/k_BT ≈ 39`. *Derived quantities:* addition energy for the simplest shell `μ(N+1) − μ(N) = E_C + Δε`-combination — for a closed shell the spacing is `E_C + Δε ≈ 0.90 meV`, for mid-shell `E_C ≈ 0.80 meV`; peak spacing `ΔV_g = E_C/(eα_g) = 0.8010 meV/(0.30 × e)` — since `1 meV/e = 1 mV`, `ΔV_g = 0.8010/0.30 ≈ 2.67 mV`. Diamond half-height at degeneracy `eV_sd^{max} ≈ E_C → V_sd^{max} ≈ 0.8010 meV/e ≈ 0.80 mV` (symmetric-coupling estimate, Level B). *Unit checks:* `e²/(2C)`: `C²/F = C²/(C/V) = C·V = J` ✓ (energy); `E_C/(eα_g)`: `J/(C) = J/C = V` ✓ (voltage); `k_BT` in `μeV` consistent with `E_C` in `μeV` for ratios ✓. *Interpretation:* all blockade inequalities are satisfied by factors `≳ 39` — deep Coulomb-blockade regime; `Γ/k_BT ≈ 3.9` means peaks are lifetime-broadened rather than thermally broadened (borderline); the `2.7 mV` peak spacing is directly measurable and the `~0.8 mV` diamond height sets the usable bias window — consistent with typical GaAs-dot data (Level A for arithmetic; Level B for the exact diamond geometry and `Δε` value, which is device-dependent) (Level A/B; [D30-B10, D30-B16, D30-B45, D30-B62, D30-B66]).

### 5.3.4 Cotunneling and quantum charge fluctuations

When `Γ` is not negligible compared to `k_BT` or when bias exceeds the blockade threshold virtually, second-order *cotunneling* — an electron tunnels through the dot via a virtual intermediate state — carries current even inside Coulomb diamonds. The elastic cotunneling conductance at low bias scales as

`G_cot ≈ (ħ/2π) · Γ_L Γ_R / ΔE² · G_0`-type form, i.e., `G_cot/G_0 ~ (Γ_L Γ_R)/(ΔE)²` with `ΔE` the energy denominator to the virtual state — quadratic in `Γ` and suppressed by the blockade energy, giving the characteristic `I ∝ V_sd` leakage inside diamonds that rounds the blockade at finite `Γ` (Level B; [D30-B45, D30-B65, D30-B66]). Inelastic cotunneling — leaving the dot in an excited state — turns on at `eV_sd = Δε` and produces steps in `dI/dV` parallel to diamond edges but inside the blockade region (Level B; [D30-B16, D30-B45]). At even stronger coupling (`Γ ≳ E_C`) the charge on the dot fluctuates quantum-mechanically between `N` and `N+1` — the *charge-Kondo* or mixed-valence regime where the orthodox picture fails entirely and the Anderson-impurity mapping of §5.4.5 applies (Level B; [D30-B17, D30-B45]).

### 5.3.5 Master-equation current and noise in single-electron transistors

Within the orthodox regime the stationary current follows from the Pauli master equation of §4.1.4:

`I = e Σ_N p_N [W^{L}_{N→N+1} − W^{L}_{N+1→N}]`,

with `p_N` the stationary occupation of charge state `N` and `W` the orthodox rates of §5.3.2 evaluated at the instantaneous electrochemical potentials; summing over the exponentially many `N` is trivial for a single island (two relevant states) and the formula reproduces the Coulomb staircase and diamond conductance quantitatively (Level A; [D30-B10, D30-B45, D30-B66]). Current noise follows from the same kinetics: at low frequency the Fano factor interpolates between `F → 1` deep in the blockade (rare Poissonian tunneling events) and `F < 1` on resonance where the two junctions partition the current — shot noise in SETs is thus a direct probe of which junction limits transport (Level B; [D30-B45, D30-B47]). Full counting statistics — the generating function of transferred charge — extends the master equation to all cumulants, connecting SET noise to the fluctuation-theorem experiments of Part 7.10 (Level B; [D30-B40, D30-B41]).

## 5.4 Quantum-dot spectroscopy equations

### 5.4.1 Constant-interaction model and addition energy `μ(N)`

The constant-interaction (CI) model — the workhorse of few-electron-dot spectroscopy — assumes the charging energy `E_C` is independent of `N` and the single-particle levels `ε_i` are fixed by the confinement potential, so the total energy is

`U(N) = Σ_{i=1}^{N} ε_i + E_C·N(N−1)/2 + gate/bias electrostatic terms`,

and the addition spectrum is the sequence `μ(N) = U(N) − U(N−1) = ε_N + E_C(N − 1) + const` — peaks in `G(V_g)` at positions set by `ε_N + E_C N`, with spacings alternating between `E_C + Δε` (within a shell) and `E_C + Δε + δ_shell` (between shells) (Level A; [D30-B15, D30-B16, D30-B45]). The model's assumptions — constant `E_C`, noninteracting `ε_i` renormalized only by mean-field charging, spin-degenerate orbitals filled by Hund's rule — break down for strongly interacting or deformable dots, where configuration interaction mixes determinants and the CI spectrum is a Level-B starting point only (Level B; [D30-B15, D30-B45, D30-B49]). Its power is precisely that deviations from CI — peak-spacing fluctuations beyond RMT predictions, `E_C` renormalization with `N` — are the experimental signatures of interaction and chaos physics (Level B; [D30-B14, D30-B15]).

### 5.4.2 Fock–Darwin and shell-model spectra for parabolic dots

For a parabolic lateral confinement `V(r) = ½m*ω_0²r²` in a perpendicular magnetic field `B`, the exact single-particle spectrum is the Fock–Darwin ladder

`E_{n,m} = ħΩ(n + m + 1) + (ħω_c/2) m`, `Ω = √(ω_0² + ω_c²/4)`, `ω_c = eB/m*`,

with `n` radial and `m` angular-momentum quantum numbers (sign conventions vary; the `m`-dependent Zeeman-like term is the orbital effect) (Level A; [D30-B16, D30-B46]). At `B = 0` the spectrum collapses to `E_{n,m} = ħω_0(n + m + 1)` — degenerate shells with degeneracy `n + m + 1` growing linearly, the "atomic-like" shell structure that makes few-electron dots artificial atoms; the degeneracies produce Hund's-rule ground states with maximum spin within a shell, directly observed in Kouwenhoven et al.'s few-electron spectroscopy [D30-B16] (Level A; [D30-B16, D30-B46]).

At finite `B` the `Ω` term compresses all levels while the `ω_c m/2` term splits them by angular momentum — the Fock–Darwin fan diagram whose crossings and anti-crossings map the dot's symmetry; circular dots show exact crossings at "magic" field values where angular-momentum sectors decouple, while deformation mixes them into avoided crossings — a spectroscopic probe of dot shape (Level B; [D30-B16, D30-B46]). In realistic (nonparabolic) dots the spectrum is obtained numerically (§4.5.1) and compared with RMT predictions for chaotic geometries — the connection between §4.3.5 statistics and §5.4.1 peak spacings (Level B; [D30-B14, D30-B15, D30-B49]).

### 5.4.3 Zeeman and spin–orbit terms

Spin enters through two perturbations added to the orbital Hamiltonian:

`H_Z = g μ_B B·S/ħ`, `H_SO = α_SO [(σ × p)·ẑ + …]` (Rashba/Dresselhaus forms),

where `g` is the effective `g`-factor (material- and confinement-dependent, deviating from the bulk value through confinement and nonparabolicity), `μ_B = eħ/2m_e = 5.788 × 10⁻⁵ eV/T` the Bohr magneton, `S` the spin operator, and `α_SO` the spin–orbit coupling strength — typically `~10–100 μeV·nm` in III–V heterostructures and much smaller in Si, making Si/SiGe dots attractive for long spin coherence (Level A/B; [D30-B16, D30-B46, D30-B52]). In magnetic fields both terms split spin-degenerate levels: the Zeeman term linearly in `B` with slope `g μ_B`, the spin–orbit term through its entanglement of spin with orbital motion — the combination producing the anisotropic `g`-tensor and avoided crossings measured in dot spectroscopy (Level B; [D30-B16]). For two-electron dots the exchange interaction adds a spin-dependent splitting `J` (§5.4.4) — the singlet–triplet gap that is the operating resource of spin-qubit devices (Level B; boundary → D24) (Level B; [D30-B16, D30-B45]).

### 5.4.4 Exchange coupling `J` between dots

For two quantum dots coupled by tunneling `t` with on-site Coulomb repulsion `U`, the low-energy spin physics maps onto the Heisenberg Hamiltonian `H = J S_1·S_2` with exchange coupling

`J ≈ 4t²/U` (Hubbard limit, for `t ≪ U`; more generally `J` is computed from the singlet–triplet splitting of the two-dot spectrum),

positive `J` favoring the singlet — the antiferromagnetic exchange underlying the `√SWAP` gate of spin qubits and the singlet–triplet spectroscopy lines observed in double-dot devices (Level B; [D30-B16, D30-B45]; qubit context → D24). In the Hund's-rule regime of a single multi-orbit dot, direct exchange splits spin states within a shell by `~meV`-scale energies, while in vertically or laterally coupled dot molecules `J` is tuned exponentially by inter-dot barrier width — the `J(ε)` dependence that makes exchange the control knob of coupled spin qubits (Level B; [D30-B16, D30-B45]). Detuning the double dot through the charge-degeneracy point drives `J` through a maximum and produces the characteristic singlet–triplet avoided crossing used for spin-state readout (Level B; [D30-B16]).

### 5.4.5 Kondo temperature and Anderson-impurity mapping at concept level

A quantum dot with odd electron number and strong coupling to leads realizes the Anderson-impurity model: a localized level `ε_d` with Coulomb repulsion `U` hybridized with a conduction band of width `Γ`. In the Kondo regime (`U ≫ Γ`, `ε_d` below `E_F`, `ε_d + U` above) the local moment is screened by conduction electrons, producing the zero-bias conductance anomaly

`G(T) = G_0·f(T/T_K)`, `T_K = √(UΓ/2)·exp[−π|ε_d|(U + ε_d)/(UΓ)]`-type expression,

where `T_K` is the Kondo temperature setting the crossover scale — exponential in the level position, which is why `T_K` is exponentially sensitive to gate voltage and spans `mK` to `K` across devices (Level B; [D30-B17, D30-B45, D30-B77]). The exact prefactor conventions vary between texts (Haldane, poor-man's scaling, NRG fits); the robust content is the exponential dependence on `ε_d/Γ` and the unitary-limit conductance `G → 2e²/h` at `T ≪ T_K` for a symmetric dot — the conductance plateau that Goldhaber-Gordon et al. observed in 1998 [D30-B17] (Level A for the experimental signature; Level B for the formula) (Level A/B; [D30-B17, D30-B45, D30-B77]). The mapping is the conceptual foundation for Kondo physics in all mesoscopic hosts — molecules, nanotubes, and magnetic adatoms — and for quantum-dot spin qubits where the Kondo effect competes with exchange coupling (Level B; [D30-B17, D30-B45]).

## 5.5 Molecular-junction equations

### 5.5.1 Newns–Anderson and Landauer descriptions of molecular conductance

The minimal theory of a single-molecule junction treats the molecule as a set of molecular orbitals `|a⟩` with energies `ε_a` coupled to two macroscopic leads. The Newns–Anderson Hamiltonian (chemistry form) is

`H = Σ_k ε_k c†_k c_k + ε_a d†_a d_a + Σ_k (V_{ak} d†_a c_k + h.c.) + U n_a↑ n_a↓`,

where `d†_a` creates an electron on the molecular level, `c†_k` in the leads, `V_{ak}` the molecule–lead hybridization, and `U` the on-site Coulomb repulsion (usually neglected in coherent transport) (Level A; [D30-B76, D30-B77]). Eliminating the leads produces a self-energy `Σ(E) = Λ(E) − iΓ(E)/2` with `Γ(E) = 2π Σ_k |V_{ak}|² δ(E − ε_k)` the level broadening and `Λ` the level shift — the molecule's orbital is dressed by the electrode continuum (Level A; [D30-B55, D30-B76]).

Transport is then Landauer transmission through the dressed molecular levels: coherent tunneling dominates when `Γ ≫ k_BT` and the molecule retains phase coherence across the junction; hopping/sequential transport dominates when `Γ ≪ k_BT` or when nuclear reorganization makes each hop dissipative — the crossover is the central theoretical division of molecular electronics (Level B; [D30-B54, D30-B55, D30-B56]).

### 5.5.2 Breit–Wigner transmission and level broadening `Γ = Γ_L + Γ_R`

For a single dominant molecular level (the HOMO or LUMO closest to `E_F`), the transmission function is the Breit–Wigner resonance

`T(E) = Γ_L Γ_R / [(E − ε_a − Λ(E))² + (Γ_L + Γ_R)²/4]`,

with `Γ_{L,R}` the partial widths into each lead and `Γ = Γ_L + Γ_R` the total broadening; the peak transmission is `T_max = 4Γ_LΓ_R/(Γ_L+Γ_R)²` — unity for symmetric coupling, reduced for asymmetric contacts (Level A; [D30-B46, D30-B55, D30-B76]). The linear-response conductance at low temperature is then

`G = G_0 ∫ dE T(E) (−∂f/∂E) ≈ G_0 T(E_F)`,

the Landauer formula specialized to the molecular spectral function — conductance measures transmission at the Fermi level, so molecular conductance is controlled by the alignment `|E_F − ε_a|` (HOMO/LUMO level alignment), the broadening `Γ` (contact coupling), and quantum interference between multiple pathways (Level A/B; [D30-B54, D30-B55, D30-B56]).

The distance dependence follows from `Γ ∝ e^{−2κd}`-type overlap decay and `T ∝ e^{−2κd}` through saturated barriers — conductance spanning orders of magnitude over sub-nm changes — while the *contact resistance* problem is that measured two-terminal conductance includes lead–molecule coupling in series, making the intrinsic molecular resistance inseparable without break-junction statistics or theoretical modeling (Level B; [D30-B27, D30-B55, D30-B56]).

### 5.5.3 Thermoelectric coefficients: Seebeck `S`, conductance `G`, thermal conductance `κ`

Molecular junctions convert temperature gradients to voltage — the Seebeck effect — with coefficients derived from the transmission function. The low-temperature Seebeck coefficient (Mott formula) is

`S = −(π²k_B²T/3e) · [∂ ln T(E)/∂E]_{E_F}`,

proportional to the *slope* of `ln T(E)` at the Fermi level: conductance measures `T(E_F)`, thermopower measures its energy derivative — orthogonal information that makes thermoelectric measurements a spectroscopic probe of molecular levels (Level B; [D30-B54, D30-B55]). The thermoelectric figure of merit

`ZT = S² σ T / κ`,

with `σ` electrical and `κ` thermal conductance (electronic `κ_el` via the Wiedemann–Franz law `κ_el = L_0 σ T`, `L_0 = π²k_B²/3e²` the Lorenz number, plus phonon `κ_ph`), sets the efficiency ceiling; molecular junctions achieve `ZT ~ 0.1–1` in favorable cases — respectable for single molecules but far below bulk thermoelectrics — and the phonon contribution `κ_ph` is the dominant loss channel (Level B/C; [D30-B54, D30-B55]). The thermoelectric response is strongly asymmetric between electron- and hole-dominated transport — a signature exploited in molecular rectification and in the Aviram–Ratner concept [D30-B26] (Level B; [D30-B26, D30-B55]).

### 5.5.4 Redox-state transport and electrochemical potential alignment

Molecular junctions containing redox-active groups switch conductance when the molecule changes oxidation state — the mechanism of molecular memories and electrochemical transistors. The physics is level alignment: in the oxidized (empty) state the relevant level sits far from `E_F` and conductance is low; upon reduction (or gate-induced charging) the level moves into the transport window and `T(E_F)` rises by orders of magnitude. The electrochemical potential of the molecule relative to the leads is set by the gate voltage and the redox potential, and conductance switching between states separated by `~eV` in redox energy corresponds to the `ε_a` shift of §5.5.2 — the same Breit–Wigner physics with a gate-tunable resonance (Level B; [D30-B54, D30-B55, D30-B56]). Coulomb blockade within the molecule itself — charging energies `E_C ~ 0.1–1 eV` for nm-scale molecules — can produce single-electron Coulomb staircases in `I(V)` at room temperature, as observed in some molecular junctions and the basis of the room-temperature nanotube SET [D30-B25] (Level B; [D30-B25, D30-B56]).

### 5.5.5 Distance-dependent tunneling and contact-resistance models

The simplest molecular-transport model is nonresonant tunneling through a saturated barrier: `G ∝ exp(−2κd)` with `κ = √(2m*φ)/ħ` — the WKB exponent of §5.3.2 applied to the molecule as an effective barrier of height `φ` (the offset between `E_F` and the nearest molecular level) and length `d` (the molecule plus contact gaps). This gives the characteristic exponential decay of conductance with molecular length for off-resonant transport, and the transition to weaker distance dependence when transport becomes resonant through a molecular level (Level B; [D30-B54, D30-B55]).

Contact resistance is the central experimental problem: two-terminal measurements yield `G_meas = (1/G_mol + 2R_c)^{-1}`-type series combinations where `R_c` is the lead–molecule contact resistance — often dominating `G_meas` and varying stochastically between junction formations. Break-junction statistics (thousands of traces histogrammed into conductance peaks at characteristic values like `G_0/2` or `10⁻⁵ G_0`) and simultaneous `G` + thermopower or `G` + length-dependence measurements are the experimental strategies for separating molecular from contact contributions — a Level-B methodological statement grounded in the measurement literature [D30-B27, D30-B56, D30-B55] (Level B; [D30-B27, D30-B54, D30-B55, D30-B56]).

## 5.6 Nanomechanical, probe, and surface equations

### 5.6.1 Harmonic resonator `ω_0 = √(k/m)`, `Q = ω_0/γ`, thermal noise `S_xx`

A nanomechanical resonator — doubly clamped beam, cantilever, or torsional paddle of effective mass `m`, spring constant `k`, and damping `γ` — obeys the damped harmonic oscillator equation of §4.1.5 with resonance frequency

`ω_0 = √(k/m)`, `Q = ω_0/γ = ω_0 τ`,

where `Q` is the quality factor (number of oscillation cycles per `e`-fold of amplitude decay, `τ = 1/γ` the ringdown time) (Level A; [D30-B35, D30-B36]). The displacement noise spectral density in thermal equilibrium is

`S_xx(ω) = (4 k_B T γ / m) / [(ω_0² − ω²)² + γ²ω²]` (per unit angular frequency, with convention-dependent prefactors),

peaked at `ω_0` with `S_xx(ω_0) ∝ Q/(m ω_0³)` — the thermal noise that sets the displacement sensitivity floor for force/mass sensing, and the same Brownian spectrum derived in §4.1.5 (Level A; [D30-B35, D30-B36]). Force sensitivity follows by `S_F = k² S_xx` at resonance giving the standard quantum limit `S_F^{SQL} = 2ħω_0 m γ`-type expressions approached in cryogenic devices (Level B; [D30-B35, D30-B37]).

### 5.6.2 Optomechanical coupling `g_0`, cooperativity, and quantum backaction

When a nanomechanical resonator couples to an optical or microwave cavity whose resonance frequency `ω_c` depends on displacement `x`, the interaction Hamiltonian is `H_int = ħ g_0 a†a (b + b†)` with single-photon coupling

`g_0 = (∂ω_c/∂x) x_zpf`, `x_zpf = √(ħ/2mω_0)`,

the cavity frequency shift per zero-point fluctuation of the mechanical oscillator; `g_0/2π` ranges from Hz to MHz depending on geometry — small but enhanced by the cavity photon number `n_c` to an effective coupling `g = g_0√n_c` (Level A/B; [D30-B37, D30-B44]). The cooperativity

`C = 4g²/(κ Γ_m) = 4g_0² n_c/(κ Γ_m)`,

with `κ` cavity and `Γ_m = γ` mechanical damping rates, measures the ratio of coherent coupling to total dissipation: `C > 1` enables ground-state cooling, normal-mode splitting, and quantum-state transfer — the regime reached in the Kippenberg–Vahala experiments [D30-B37] (Level A/B; [D30-B37]). Quantum backaction — radiation-pressure shot noise disturbing the mechanical oscillator — imposes the standard quantum limit on continuous position measurement, `S_x^{imp}·S_F^{BA} ≥ ħ²/4`-type relations, the fundamental bound on NEMS sensing (Level B; [D30-B37, D30-B44]).

### 5.6.3 STM tunneling current `I ∝ V ρ_s ρ_t e^{−2κz}`

The scanning tunneling microscope's working equation is Bardeen's tunneling formula in the low-bias limit:

`I(V, z) ∝ V · ρ_s(E_F) · ρ_t(E_F) · T(z)`, `T(z) ∝ e^{−2κz}`, `κ = √(2mφ)/ħ`,

with `ρ_s`, `ρ_t` the local densities of states of sample and tip and `φ` the effective work function (`φ ~ 4–5 eV` for typical metals giving `κ ~ 1 Å⁻¹` and a current decay of `~1 decade per Å` — the extreme distance sensitivity that makes STM atomic-resolution imaging possible) (Level A/B; [D30-B18, D30-B45, D30-B80]). At finite bias the tunneling window probes states in `[E_F, E_F + eV]`, so `dI/dV` maps the sample's LDOS — the basis of scanning tunneling spectroscopy and the quantum-well-state imaging of §5.6.5 (Level A; [D30-B18, D30-B21]). Atomic manipulation [D30-B20] and quantum corrals [D30-B21] exploit the same exponential coupling: moving the tip by one lattice constant changes `I` by an order of magnitude, giving both the imaging contrast and the control knob for atom placement (Level A/B; [D30-B20, D30-B21]).

### 5.6.4 AFM force-gradient and tapping-mode response

The atomic force microscope measures force gradients rather than currents. For a cantilever of spring constant `k` oscillating at its free frequency `ω_0`, an attractive or repulsive tip–sample force `F(z)` shifts the resonance by

`Δf = −(f_0/2k) · ∂F/∂z`,

so frequency-shift (noncontact) AFM images surfaces through the force gradient `∂F/∂z` — van der Waals attraction at large distance, Pauli repulsion at contact, with the crossover defining the imaging regime (Level A/B; [D30-B19, D30-B45]). The three canonical modes — contact (static repulsive), tapping/intermittent contact (amplitude-modulated oscillation), and noncontact/frequency-modulated (small-amplitude oscillation) — correspond to different balances of `∂F/∂z` sensitivity, tip–sample energy dissipation, and spatial resolution; Kelvin-probe force microscopy adds a DC voltage to null the electrostatic force, measuring surface potential `V_{CPD}` through the `∂²C/∂z²·(V − V_{CPD})²` force law (Level A/B; [D30-B19]). Force spectroscopy — recording `F(z)` during approach–retraction — measures single-molecule unbinding forces, folding energies, and polymer elasticity, connecting the AFM force law to the fluctuation-theorem thermodynamics of Part 7.10 (Level B; [D30-B38, D30-B39, D30-B40]).

### 5.6.5 Surface-state dispersion and quantum-well-state quantization

At crystal surfaces and interfaces, broken translational symmetry produces localized electronic states: Shockley and Tamm surface states on clean metals, dangling-bond states on semiconductors, and quantum-well states (QWS) in thin overlayers. The QWS are simply particle-in-a-box states perpendicular to the surface,

`E_n(k_∥) = E_n^{(z)} + ħ²k_∥²/2m*`, `E_n^{(z)} = n²π²ħ²/(2m*L²)`,

quantized by the film thickness `L` and shifted by the surface potential — observed directly as discrete peaks in `dI/dV` STM spectra whose spacing `ΔE ∝ 1/L²` verifies the quantum-well interpretation (Level A/B; [D30-B21, D30-B46]). Surface-state dispersions `E(k_∥)` measured by angle-resolved photoemission and STM quasiparticle interference (scattering off defects producing standing-wave patterns with wavevector `2k_F`) provide the two-dimensional band structure input to nanostructure physics — topological surface states being the celebrated modern example (boundary → D26/D27) (Level B; [D30-B21, D30-B46]). The interface between such states and the nanostructures of §5.1–5.4 is where disorder, roughness, and atomic steps enter as scattering centers producing the localization and fluctuation phenomena of §5.2.5 (Level B; [D30-B8, D30-B46]).

**Figure D30-7 (to be rendered):** *Transmission-function architecture of a molecular junction.* Left: electrode–molecule–electrode schematic with HOMO and LUMO levels drawn as horizontal lines relative to `E_F` (dashed), hybridization widths `Γ_L`, `Γ_R` indicated as Lorentzian broadenings. Center: transmission `T(E)` curve — a Breit–Wigner peak at the HOMO (below `E_F`, hole transport) and a second at the LUMO (above `E_F`, electron transport), with `T(E_F)` marking the linear-response conductance; an arrow indicates the thermal broadening window `~4k_BT` around `E_F` that samples `T(E)`'s slope for thermopower. Right: conductance `G` versus gate voltage showing two Coulomb-blockade peaks corresponding to sequential filling of HOMO and LUMO, connected by a schematic `dI/dV` Coulomb-staircase trace. This figure unifies §5.5's equations with the spectroscopic observables of Part 8.

## SESSION CONTINUITY RECORD

```
CURRENT PART:          Parts 1–5 complete (Part 3 at condensed depth — deficit unresolved)
CURRENT CHAPTER:       Ch. 1–5 (Parts 1–5)
COMPLETED SECTIONS:    Blueprint; D30 reconnaissance; TOC/allocation; bibliography (84 entries);
                       Part 1 complete (§§1.1–1.6); Part 2 complete (§§2.1–2.6); Part 3 complete
                       at condensed depth (§§3.1–3.6); Part 4 complete (§§4.1–4.5, WE-3,
                       Figure D30-5); Part 5 complete (§§5.1–5.6, WE-4, Figures D30-6,
                       D30-7 described)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 6–15 (Part 6 Theoretical Frameworks next; Part 3 expansion
                       installment remains an open scheduling decision — flagged three
                       times, still unresolved)
APPROXIMATE WORD COUNT: ~28,900 cumulative of 75,000 target (~38.5%)
SOURCES CONSULTED:     plan/BIBLIOGRAPHY.md entries used in this installment: B2, B3, B4,
                       B5, B6, B7, B8, B10, B11, B12, B14, B15, B16, B17, B18, B19,
                       B20, B21, B22, B23, B25, B26, B27, B31, B32, B33, B35, B36,
                       B37, B38, B39, B40, B41, B44, B45, B46, B47, B49, B50, B51,
                       B52, B54, B55, B56, B59, B62, B65, B66, B69, B76, B77,
                       B78, B79, B80, B81 (in-text tags [D30-Bnn])
EQUATIONS DOCUMENTED:  Infinite-well E = (ħ²π²/2m*)Σn_i²/L_i²; subband dispersion
                       E_n(k_∥) = E_n + ħ²k_∥²/2m*; 1D DOS D_n ∝ (E−E_n)^{-1/2}Θ(E−E_n);
                       effective-mass [−(ħ²/2)∇·(1/m*∇) + V]F = EF; constant-interaction
                       U(N) = Σε_i + (E_C/2)N(N−1); addition energy μ(N+1) = ε_{N+1} + E_C N;
                       blockade condition E_C ≫ k_BT, Γ; Landauer G = (2e²/h)ΣT_n and
                       I = (2e/h)Σ∫T_n(f_L−f_R); Büttiker I_i = (e²/h)Σ_j[T_ijV_i − T_jiV_j];
                       QPC staircase G = N·2e²/h with saddle T_n(E) logistic; shot noise
                       S_I = 2eIF, F = ΣT_n(1−T_n)/ΣT_n; AB phase φ = 2πΦ/Φ_0, Φ_0 = h/e;
                       charging energy E_C = e²/(2C_Σ) convention; orthodox rate
                       Γ(ΔF) = (1/e²R_T)ΔF/[1−exp(−ΔF/k_BT)]; Coulomb-diamond stability
                       boundaries; cotunneling G_cot ~ Γ_LΓ_R/ΔE²; SET current
                       I = eΣp_N(W^L_{N→N+1} − W^L_{N+1→N}); CI model
                       U(N) = Σε_i + E_CN(N−1)/2; Fock–Darwin E_{n,m} = ħΩ(n+m+1) +
                       (ħω_c/2)m, Ω = √(ω_0²+ω_c²/4); Zeeman H_Z = gμ_BB·S/ħ and
                       spin–orbit H_SO = α_SO(σ×p)·ẑ; exchange J ≈ 4t²/U; Kondo
                       T_K ∝ √(UΓ/2)exp[−π|ε_d|(U+ε_d)/(UΓ)]; Newns–Anderson Hamiltonian
                       and self-energy Σ = Λ − iΓ/2; Breit–Wigner
                       T(E) = Γ_LΓ_R/[(E−ε_a−Λ)²+(Γ_L+Γ_R)²/4]; Seebeck Mott formula
                       S = −(π²k_B²T/3e)∂lnT/∂E; ZT = S²σT/κ; Wiedemann–Franz
                       κ_el = L_0σT; resonator ω_0 = √(k/m), Q = ω_0/γ,
                       S_xx(ω) thermal spectrum; optomechanics g_0 = (∂ω_c/∂x)x_zpf,
                       C = 4g_0²n_c/(κΓ_m); STM I ∝ Vρ_sρ_t e^{−2κz}; AFM
                       Δf = −(f_0/2k)∂F/∂z; QWS E_n(k_∥) = E_n^{(z)} + ħ²k_∥²/2m*
IMPORTANT CONCEPTS ESTABLISHED: conductance quantum conventions (2e²/h spin-inclusive);
                       charging-energy conventions (e²/2C vs e²/C); lever arms α_g;
                       addition spectrum and Coulomb diamonds; orthodox-theory rates;
                       cotunneling regimes; Fock–Darwin spectra; Hund's-rule shell
                       structure; singlet–triplet exchange J; Kondo T_K scaling;
                       Newns–Anderson self-energy; Breit–Wigner molecular transmission;
                       Mott-formula thermoelectricity; ZT figure of merit; redox level
                       alignment; WKB distance dependence; contact resistance;
                       resonator Q and thermal noise; optomechanical cooperativity;
                       quantum backaction/SQL; STM exponential coupling; AFM force
                       gradients; quantum-well states
CROSS-REFERENCES CREATED: D24 (spin qubits/Kondo), D26 (interacting electrons,
                       topological states), D27 (band-structure inputs), D29
                       (superconducting h/2e boundary), D38 (single-molecule
                       biophysics), D42 (numerical methods), D44 (AMO analogs),
                       D49 (semiclassical methods)
UNRESOLVED RESEARCH QUESTIONS: 0.7 anomaly origin (Level C/D); persistent-current
                       magnitude theory (Level B/C); Luttinger-liquid strength in
                       CNTs (Level C/D); molecular contact reproducibility (Level
                       C); Kondo T_K formula prefactor conventions (Level B/C);
                       DFT+NEGF predictive accuracy for molecular conductance
                       (Level C/D); exact Coulomb-diamond lever-arm geometry in
                       asymmetric devices (Level B)
KNOWN ERRORS REQUIRING REVIEW: none in this installment; Part 3 written at ~4,500 words
                       vs 8,500 allocated — depth deficit flagged three times, still
                       unresolved (optional expansion installment remains a scheduling
                       decision, not silently padded)
EXACT NEXT GENERATION TASK: Write PHYS-D30-Inst-05.md — Part 6 Theoretical
                       Frameworks & Models (Ch. 6.1–6.6: transport frameworks,
                       confinement frameworks, single-electron/interacting-dot
                       frameworks, molecular-electronics frameworks, quantum-chaos/
                       disorder frameworks, nanomechanical/probe frameworks) plus
                       Part 7 Part A (Ch. 7.1–7.3: QPCs, coherent corrections,
                       Coulomb blockade/SETs; ~12,000-word combined allocation per
                       TOC_AND_ALLOCATION installment plan)
```
