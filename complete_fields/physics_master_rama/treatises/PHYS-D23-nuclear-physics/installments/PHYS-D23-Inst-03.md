---
title: "PHYSICS DOMAIN 23 — NUCLEAR PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D23-nuclear-physics/installments/PHYS-D23-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D23
department: "V — Quantum and Fundamental Physics"
domain_number: 23
domain_title: Nuclear Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "(updated in continuity record at end of file)"
completion_status: "IN PROGRESS — Installment 3 of 10 planned (see continuity record)"
academic_level: "Graduate/research monograph; prerequisites stated per section"
prerequisite_knowledge: "Quantum mechanics (Hilbert space, angular momentum algebra), statistical mechanics (half-life/decay laws, branching), basic nuclear notation (Z, N, A); Parts 1–2 of this treatise"
primary_subjects: "Nuclear quantities and data conventions, stability and decay modes, structure concepts, reaction concepts, terminology distinctions"
related_domains: "PHYS-D18, PHYS-D19, PHYS-D20, PHYS-D22, PHYS-D31, PHYS-D32, PHYS-D33, PHYS-D40, PHYS-D41, PHYS-D45"
mathematical_requirements: "Mass-energy equivalence; separation-energy arithmetic; Coulomb barrier estimates; S-factor definition; angular-momentum coupling at introductory level"
experimental_requirements: "None assumed; measurement methods documented in Part 8"
primary_sources: "Mayer 1948–49; Jensen et al. 1949; Nilsson 1955; Bohr–Mottelson 1953–55; Gamow 1928; Gurney–Condon 1928; Fermi 1933; Hill–Wheeler 1953"
secondary_sources: "Krane; Wong; Heyde; Bohr–Mottelson; Ring–Schuck; Preston–Bhaduri; Satchler; Vandenbosch–Huizenga; Blatt–Weisskopf; Caurier et al.; Sorlin–Porquet"
known_limitations: "Installments 4–10 pending; Parts 4–15 incomplete; Part 3 coverage split across Inst-03 and Inst-04 remainder (see continuity record)"
next_installment: "PHYS-D23-Inst-04.md (Part 4: Mathematical Foundations, §§4.1–4.7)"
---
# PHYSICS DOMAIN 23 — NUCLEAR PHYSICS

```
DOCUMENT ID:            PHYS-D23
DEPARTMENT:             V — Quantum and Fundamental Physics
DOMAIN NUMBER:          23
DOMAIN TITLE:           Nuclear Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      (updated in continuity record at end of file)
COMPLETION STATUS:      IN PROGRESS — Installment 3 of 10 planned (see continuity record)
ACADEMIC LEVEL:         Graduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Quantum mechanics (Hilbert space, angular momentum algebra), statistical mechanics (half-life/decay laws, branching), basic nuclear notation (Z, N, A); Parts 1–2 of this treatise
PRIMARY SUBJECTS:       Nuclear quantities and data conventions, stability and decay modes, structure concepts, reaction concepts, terminology distinctions
RELATED DOMAINS:        PHYS-D18, PHYS-D19, PHYS-D20, PHYS-D22, PHYS-D31, PHYS-D32, PHYS-D33, PHYS-D40, PHYS-D41, PHYS-D45
MATHEMATICAL REQUIREMENTS: Mass-energy equivalence; separation-energy arithmetic; Coulomb barrier estimates; S-factor definition; angular-momentum coupling at introductory level
EXPERIMENTAL REQUIREMENTS: None assumed; measurement methods documented in Part 8
PRIMARY SOURCES:        Mayer 1948–49; Jensen et al. 1949; Nilsson 1955; Bohr–Mottelson 1953–55; Gamow 1928; Gurney–Condon 1928; Fermi 1933; Hill–Wheeler 1953
SECONDARY SOURCES:      Krane; Wong; Heyde; Bohr–Mottelson; Ring–Schuck; Preston–Bhaduri; Satchler; Vandenbosch–Huizenga; Blatt–Weisskopf; Caurier et al.; Sorlin–Porquet
KNOWN LIMITATIONS:      Installments 4–10 pending; Parts 4–15 incomplete; Part 3 coverage split across Inst-03 and Inst-04 remainder (see continuity record)
NEXT INSTALLMENT:       PHYS-D23-Inst-04.md (Part 4: Mathematical Foundations, §§4.1–4.7)
```

**Installment:** 03 · **Parts covered:** Part 3 (§§3.1–3.6, Fundamental Concepts and Terminology) · **Evidence classification:** Level A–E tags applied inline with source keys [D23-Bnn] per `plan/BIBLIOGRAPHY.md`.

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY

## Installment 3: §§3.1–3.6 — Quantities, stability, structure, reactions, and the vocabulary that separates them

*(Part 2 traced *how* nuclear physics developed; Part 3 establishes *what its objects are* — the precise definitions, quantities, and distinctions on which every subsequent derivation and measurement depends. Nuclear physics is unusually demanding of terminology discipline because the same word — "radius," "binding," "isomer," "barrier" — carries several technically distinct meanings, and because much of the field's quantitative content lives in evaluated data tables whose conventions must be stated exactly.)*

## 3.1 Basic quantities

### 3.1.1 Proton number, neutron number, mass number; nuclide notation

The nucleus of a nuclide is characterized by three integers. The **proton number** *Z* fixes the chemical element and the nuclear charge *Ze*; the **neutron number** *N* is the number of uncharged nucleons; and the **mass number** *A* = *Z* + *N* is the total nucleon count (Level A; src: [D23-B86]; [D23-B87]). By convention *Z* is always written as a subscript and *A* as a superscript on the element symbol: ²³⁸₉₂U denotes uranium with 92 protons, 146 neutrons, and 238 nucleons. The term **nucleon** covers both protons and neutrons and is the correct generic label; "nucleon number" and "mass number" are synonymous in usage, though "mass number" is the older convention inherited from mass spectrometry (Level B; src: [D23-B88]).

Three standard families organize the chart of nuclides. **Isotopes** share *Z* and differ in *N* — same chemistry, different nuclear properties (²³⁸U and ²³⁵U). **Isotones** share *N* and differ in *Z* — nuclei occupying the same neutron shell but different proton shells; isotone chains across a magic *N* exhibit abrupt changes in separation energies exactly as isotope chains across magic *Z* do (Level A; src: [D23-B86]). **Isobars** share *A* and differ in *Z*/*N*; the β-stable member of an isobaric chain sits at the minimum of the mass parabola for fixed *A* (see §3.2.1). Related but less frequently used terms: **mirror nuclei** have (*Z*, *N*) interchanged (e.g., ³H and ³He) and test charge symmetry; **isomers** are distinct nuclear states of the same nuclide separated by a measurable lifetime (§3.5.3); a **nuclide** is any specified nuclear species including excited states, while a **radionuclide** is one that is unstable (Level B; src: [D23-B99]; [D23-B46]).

### 3.1.2 Binding energy, mass defect, mass excess; the AME convention

The **binding energy** *B* is the energy required to disassemble a nucleus completely into its constituent nucleons at rest:

$$B(Z,N) = \bigl[Z\,m(^{1}\mathrm{H}) + N\,m_n - M_{\mathrm{atom}}(Z,A)\bigr]c^{2},$$

where *m*(¹H) is the atomic mass of hydrogen (proton plus electron) and *M*_atom is the neutral atomic mass (Level A; src: [D23-B86]; [D23-B102]). The atomic-mass convention is used universally because in any nuclear reaction the total charge — and hence the total electron count — is conserved, so the electron masses cancel exactly between reactants and products; using neutral atomic masses throughout makes reaction *Q*-values directly computable from tabulated masses with no electron bookkeeping (Level B; src: [D23-B45]; electron binding energies, ~keV, are negligible except in precision work). The **mass defect** Δ*m* is the corresponding mass difference Δ*m* = *Z m*(¹H) + *N m*_n − *M*_atom, related by *B* = Δ*m c*²; for ²³⁸U, Δ*m* ≈ 1.935 u and *B* ≈ 1801.7 MeV, an average of ≈7.57 MeV per nucleon (Level A; src: [D23-B45]).

The quantity actually tabulated in evaluations is the **mass excess**

$$\Delta(Z,A) = \bigl[M_{\mathrm{atom}}(Z,A) - A\,u\bigr]c^{2},$$

expressed in MeV, where *u* is the atomic mass unit (931.49410242 MeV/c² per CODATA 2022) (Level A; src: [D23-B45]; [D23-B102]). Mass excess is positive for most nuclei (the atomic mass exceeds *A* times the mass unit because hydrogen and neutron each exceed 1 u) and negative for the most tightly bound species such as ⁵⁶Fe, ⁶²Ni, and ²⁰⁸Pb, whose masses lie *below* *A·u* once the nucleon rest masses are accounted for. This sign behavior trips up students: a *more negative* mass excess means a *more bound* nucleus. The binding-energy-per-nucleon curve peaks at ≈8.8 MeV near *A* ≈ 56–62 (the iron–nickel region) — the thermodynamic reason that fusion releases energy below the peak and fission above it (§2.7; Level A; src: [D23-B86]; [D23-B30]).

The **AME** — the Atomic Mass Evaluation, currently AME2020 (Audi et al., *Chinese Physics C* 45, 030003) — is the authoritative compilation of measured nuclear masses [D23-B45]. It combines thousands of input "links" — Penning-trap mass measurements [D23-B70], storage-ring mass spectrometry [D23-B71], reaction *Q*-values, and α-decay energies — into a single overdetermined least-squares network, with each evaluated mass carrying a stated uncertainty (often sub-keV for light nuclei, rising to ~keV–100 keV for heavy ones) (Level A; src: [D23-B45]; [D23-B99]). Because downstream quantities (*Q*-values, separation energies, reaction rates) inherit these uncertainties, the AME is the single most consequential data product in nuclear physics after the evaluated decay library NUBASE [D23-B44] and the reaction library ENDF [D23-B47]. Earlier compilations — the Table of Isotopes [D23-B46] and Firestone's 8th edition — remain standard references for non-mass data (Level B; src: [D23-B46]; [D23-B99]).

### 3.1.3 Charge radius, matter radius, neutron skin

Three distinct "size" quantities must never be conflated. The **charge radius** is the rms radius of the nuclear charge distribution, *R*_ch = ⟨*r*²⟩^{1/2}_charge, measured almost exclusively by elastic electron scattering through the Fourier transform of the charge form factor — the Hofstadter method [D23-B29]. The **matter radius** *R*_m is the rms radius of the total nucleon (mass) distribution, probed indirectly via interaction cross sections on light targets (Tanihata's method, §2.8.2) [D23-B50]. The **neutron radius** *R*_n is the rms radius of the neutron distribution alone; it is not directly measurable and is extracted either by combining *R*_m with *R*_ch and an assumed neutron/proton decomposition, or — more robustly — by parity-violating electron scattering, which isolates the neutron weak-charge distribution (PREX, §2.8.2; see also §3.3.6) [D23-B52].

Empirically, charge radii follow the liquid-drop scaling *R*_ch ≈ *r*₀*A*^{1/3} with *r*₀ ≈ 1.2 fm, but the coefficient is convention-dependent: electron scattering yields rms radii, and writing *R* = *r*₀*A*^{1/3} for an rms radius gives *r*₀ ≈ 1.0–1.1 fm, whereas the same data expressed as a sharp-edge equivalent radius give *r*₀ ≈ 1.2 fm. The confusion between rms and equivalent sharp radius is a persistent source of error in the literature (Level B; src: [D23-B51]; [D23-B86]). Deviations from smooth *A*^{1/3} scaling carry physics: charge radii show kinks at magic numbers (the famous isotope-shift anomalies that helped establish shell structure), sudden jumps at shape transitions, and anomalously large *R*_m/*R*_ch ratios in halo nuclei. The **neutron skin** thickness δ_np = *R*_n − *R*_p quantifies the excess neutron distribution; for ²⁰⁸Pb the PREX-II result is δ_np = 0.283 ± 0.071 fm, a value with direct consequences for the density dependence of the nuclear symmetry energy (Level A for the measurement; Level B for interpretation; src: [D23-B52]; [D23-B72]; [D23-B73]). For stable nuclei δ_np is typically ~0.1–0.2 fm; for neutron-rich nuclei it grows as the neutron excess grows.

### 3.1.4 Spins, parities, magnetic moments, quadrupole moments

The ground state of an odd-*A* nucleus has half-integer spin *I* = |*J*_nucleons| determined — in the shell-model regime — by the angular momentum of the unpaired nucleon, while even–even nuclei almost universally have *I* = 0⁺ ground states. **Parity** π = ±1 records behavior under spatial inversion and is a good quantum number for the strong and electromagnetic interactions. Together *I*^π is written as a superscript parity appended to the spin, e.g., ²⁰⁸Pb (0⁺), ¹⁷O (5/2⁺), ²³⁸U (0⁺) (Level A; src: [D23-B99]; [D23-B46]).

The **magnetic dipole moment** is μ = *g*(*I*)·*I*·μ_N, where μ_N = *e*ℏ/2*m*_p is the nuclear magneton (5.051×10⁻²⁷ J/T; note it is ~1836 times smaller than the Bohr magneton) [D23-B102]. Schmidt's single-particle model predicted moments from the free-nucleon *g*-factors (*g*_s^p ≈ 5.586, *g*_s^n ≈ −3.826, orbital *g*_l = 1 for protons, 0 for neutrons); measured moments deviate systematically because of configuration mixing and meson-exchange currents — the deviation itself is a probe of many-body effects (Level B; src: [D23-B86]; [D23-B79]).

The **electric quadrupole moment** *Q* measures the deviation of the charge distribution from spherical symmetry. The *spectroscopic* moment ⟨*I*, *M* = *I*|*Q*₂₀|*I*, *I*⟩ vanishes for *I* = 0 or ½ states and must be de-projected to obtain the *intrinsic* moment of the deformed body; the relation *Q*_spec = *Q*_0·[3*K*² − *I*(*I*+1)]/[(I+1)(2I+3)] for a rotor with projection *K* connects them (Level B; src: [D23-B83]; [D23-B86]). A large intrinsic *Q*₀ is direct evidence of static deformation; zero moment does not prove sphericity (vibration or cancellation can mask it) — one of the subtleties cataloged in §3.6. Moments are conventionally given in barns (1 b = 10⁻²⁸ m²) for quadrupole and μ_N for magnetic (Level B; src: [D23-B99]).

## 3.2 Stability and decay concepts

### 3.2.1 The valley of stability and the drip lines

Of the ~3,300 nuclides observed to date [D23-B53], only ~250–255 are effectively stable on any laboratory or geological timescale; all others decay. The stable nuclides trace a narrow **valley of stability** in the *N*–*Z* plane: light stable nuclei have *N* ≈ *Z* (symmetric matter minimizes the symmetry-energy cost), while heavy ones have *N*/*Z* rising to ≈1.5 near ²⁰⁸Pb because the Coulomb repulsion grows as *Z*² while the symmetry-energy penalty grows only as (*N*−*Z*)²/A [D23-B45]; [D23-B86]. The valley is not a line but a band — for each *A*, the β-stable member is the one minimizing mass, found at the bottom of the isobaric mass parabola (§5.2.2).

The boundaries of the chart are the **drip lines**: the locus where the one-nucleon separation energy falls to zero — the neutron drip line where *S*_n = 0 (adding another neutron no longer binds) and the proton drip line where *S*_p = 0. Beyond the drip lines nuclei are particle-unbound and decay by prompt nucleon emission on timescales ~10⁻²¹ s. Mass-model extrapolations place ~7,000 nuclides within the particle-bound region, of which roughly half are observed (Level B; src: [D23-B53]; [D23-B54]). The neutron drip line is experimentally mapped only for light and selected medium-mass nuclei; its location for heavy systems is an open problem with direct consequences for the r-process path (§2.8.4) (Level C; src: [D23-B53]; [D23-B37]).

**Figure 4** (description): Chart of the nuclides. A two-dimensional plot with proton number *Z* on the horizontal axis (0–120) and neutron number *N* on the vertical axis (0–190); stable and observationally long-lived nuclides form a black band rising from *N* ≈ *Z* at low mass to *N*/*Z* ≈ 1.5 at *Z* ≈ 82. Color coding by half-life (log scale) shows the β-stability valley as the slowest-decaying ridge, with the proton drip line bounding the left edge and the neutron drip line the right. Annotated features: the doubly magic ⁴He, ¹⁶O, ⁴⁰Ca, ⁴⁸Ca, ⁵⁶Ni, ¹⁰⁰Sn, ¹³²Sn, ²⁰⁸Pb; the predicted island of stability near *Z* ≈ 114–126, *N* ≈ 184; and the r-process path threading through *N* ≈ 82 and 126 waiting points.

### 3.2.2 Q-values, separation energies, shell gaps

The **Q-value** of any nuclear transformation is the mass-energy difference between initial and final states:

$$Q = \bigl[\Sigma_i M_i - \Sigma_f M_f\bigr]c^{2} = \Delta_i - \Delta_f \quad\text{(in mass-excess form)}.$$

*Q* > 0 releases energy (shared among products as kinetic energy, excitation energy, and neutrino energy); *Q* < 0 means the process is energetically forbidden at rest and requires incident energy exceeding |*Q*|. For decays, the daughter recoil and γ energy partition the released energy. For reactions, *Q* plus the center-of-mass kinetic energy sets the total available energy.

**Separation energies** are the special *Q*-values for removing nucleons from the ground state. The one-neutron separation energy is

$$S_n(Z,A) = \bigl[M(Z,A-1) + m_n - M(Z,A)\bigr]c^{2} = \Delta(Z,A-1) + \Delta_n - \Delta(Z,A),$$

with Δ_n = +8.0713171 MeV the neutron mass excess; *S*_p uses the hydrogen atom mass and the proton-removal channel analogously. Two-neutron separation *S*_2n removes a neutron pair and is the standard diagnostic of shell structure because it smooths pairing oscillations: a sharp *drop* in *S*_2n across a magic *N* quantifies the shell gap directly. Across N = 126, *S*_n falls from ≈7.37 MeV for ²⁰⁸Pb to ≈3.6 MeV for ²⁰⁹Pb — a gap of ~3.8 MeV that is the experimental definition of the shell closure (Level A; src: [D23-B45]; see worked example below). Analogous drops occur at *S*_2n across N = 50, 82, and *Z* = 50, 82.

**Worked example — one-neutron separation energies across the N = 126 shell gap.** (Level A; masses per AME2020 [D23-B45], Δ_n = 8.0713171 MeV [D23-B102].)

*Given:* atomic mass excesses Δ(²⁰⁸Pb) = −21.748 MeV, Δ(²⁰⁷Pb) = −22.443 MeV, Δ(²⁰⁹Pb) = −17.24 MeV (AME2020). Compute *S*_n on both sides of the closed shell.

*For ²⁰⁸Pb* (removing one neutron leaves the doubly magic ²⁰⁷Pb):

$$S_n = \Delta(^{207}\mathrm{Pb}) + \Delta_n - \Delta(^{208}\mathrm{Pb}) = (-22.443) + 8.071 - (-21.748) = +7.376 \approx 7.37 \text{ MeV}.$$

*For ²⁰⁹Pb* (removing the 127th neutron breaks the shell):

$$S_n = \Delta(^{208}\mathrm{Pb}) + \Delta_n - \Delta(^{209}\mathrm{Pb}) = (-21.748) + 8.071 - (-17.24) = +3.563 \approx 3.56 \text{ MeV}.$$

*Unit check:* mass excesses are energies in MeV; the combination Δ(parent) − Δ(daughter) − Δ(emitted nucleon) has units of energy, and the result is positive as required for a bound final neutron. The shell gap — the difference, ≈3.8 MeV — is the extra binding of the N = 126 configuration, matching the ~3–4 MeV gaps typical of magic numbers and consistent with the high first-excited-state energy and small capture cross section of ²⁰⁸Pb (§2.6.1). Note that *S*_n is *not* the neutron separation of the residual nucleus: it measures the energy to remove a neutron *from* ²⁰⁸Pb, so the large value reflects how strongly the closed shell holds its last neutron.

### 3.2.3 Decay-mode taxonomy

Nuclear transformations divide into **decays** (spontaneous, no external trigger) and **reactions** (require an incident particle or photon, §3.4). The principal decay modes, with their mediating interactions:

- **α decay** — emission of a ⁴He nucleus by quantum tunneling through the Coulomb+centrifugal barrier; dominant for heavy nuclei (Z ≳ 82) and very neutron-deficient medium nuclei. The Geiger–Nuttall systematics — log *T*½ linear in *Z*/√*Q*_α — follow directly from WKB barrier penetration (§5.5.1) [D23-B13]; [D23-B14]; [D23-B91].
- **β⁻ decay** — neutron → proton + e⁻ + ν̄ₑ; occurs on the neutron-rich side of stability. **β⁺ decay** and **electron capture (EC)** are the proton-rich analogs; EC competes with β⁺ and dominates for heavy nuclei where the β⁺ endpoint falls below 2*m*_e*c*². The weak interaction sets the timescale; allowed transitions have *ft* values ~10³–10⁵ s, while forbidden transitions (spin/parity mismatches) are slower by orders of magnitude [D23-B4]; [D23-B86].
- **γ decay / isomeric transition** — de-excitation of an excited state by photon emission (or internal conversion, where the energy goes to an atomic electron instead). Selection rules (E1, M1, E2, …) govern transition probabilities; Weisskopf single-particle estimates give the benchmark widths (§5.5.3) [D23-B82].
- **Spontaneous fission (SF)** — tunneling through the double-humped fission barrier of actinides; competes with α decay and sets the upper-*Z* boundary of the chart (²⁵⁶Fm decays ~100% by SF) [D23-B91].
- **Particle emission** — direct emission of protons, neutrons, or clusters (e.g., ¹⁴C radioactivity in ²²³Ra; two-proton emission in ⁴⁵Fe) from nuclides beyond the drip lines or in long-lived isomeric states [D23-B91]; [D23-B60].
- **Cluster decay** — emission of intermediate clusters between α and fission fragments; systematics show a Geiger–Nuttall-like dependence on cluster charge and mass [D23-B91].

A nuclide may decay by several modes simultaneously; the observed pattern is a fingerprint of its position relative to the drip lines and shell structure. For example, proton-rich nuclides near *Z* ≈ 50 compete between β⁺/EC and proton emission, while very heavy nuclei compete between α and SF [D23-B91].

**Worked example — two-body kinematics of ²³⁸U α decay.** (Level A; Q_α and half-life per NUBASE2012/AME2020 [D23-B44]; [D23-B45].)

*Given:* ²³⁸U undergoes ²³⁸U → ²³⁴Th + α with Q_α = 4.270 MeV; *T*½ = 4.468×10⁹ yr. Compute the α-particle kinetic energy and recoil energy.

*Solution:* For a two-body decay at rest, momentum conservation forces the products to share momentum *p* equally and oppositely, so kinetic energies partition inversely with masses:

$$E_\alpha = Q\,\frac{M_{\mathrm{daughter}}}{M_{\mathrm{daughter}} + M_\alpha} \approx 4.270 \times \frac{234}{238} = 4.199 \approx 4.20 \text{ MeV},$$

$$E_{\mathrm{recoil}} = Q - E_\alpha \approx 4.270 \times \frac{4}{238} = 0.071 \text{ MeV}.$$

*Unit check:* Q is an energy; the mass ratio is dimensionless, so both results carry MeV. The recoil correction to the α energy is ~1.7% — small but essential when comparing with measured line energies to ±keV precision (the ²³⁸U α line is indeed observed at ≈4.196 MeV after accounting for the daughter recoil and atomic relaxation) [D23-B49]; [D23-B46]. The long half-life is the tunneling signature: WKB penetration through a Coulomb barrier of height ~25 MeV at α energies of ~4 MeV gives a Gamow factor exp(−2*G*) with *G* ~ 60–70, translating to *T*½ ~ 10⁹ yr (§5.5.1).

### 3.2.4 Half-lives, branching ratios, delayed emissions

The **decay constant** λ relates activity to population: *A* = λ*N*, *N*(*t*) = *N*₀*e*^(−λ*t*). The **half-life** *T*½ = ln 2/λ ≈ 0.693/λ and the **mean life** τ = 1/λ = *T*½/ln 2 ≈ 1.443*T*½ are the two timescales in use; nuclear data tables conventionally report *T*½ [D23-B44]; [D23-B49]. When several decay modes compete, each has its own partial half-life *T*½/*b*ᵢ where *b*ᵢ is the **branching ratio** (fraction of decays by mode *i*); e.g., ²¹⁰Po decays ~100% by α, while ¹⁴C is a nearly pure β⁻ emitter with *T*½ = 5700 yr [D23-B49].

**Delayed emissions** arise when β decay populates an excited daughter state lying above a particle-emission threshold. **β-delayed neutron emission** — the β daughter has *S*_n < *E*_x, so neutron emission competes with γ de-excitation — is crucial for reactor kinetics (delayed neutrons provide the slow component enabling mechanical control, §2.7.1) and for r-process termination (§7.5.2). **β-delayed protons** and **β-delayed fission** occur near the drip lines and in actinides respectively [D23-B77]; [D23-B91]. In decay chains, parent and daughter half-lives can produce **secular equilibrium** — equal activities after a few daughter half-lives — which underlies radiometric dating (§9.3) [D23-B95].

## 3.3 Structure concepts

### 3.3.1 The independent-particle picture and the mean field

The foundational approximation of nuclear structure theory is that each nucleon moves independently in an average potential generated by all the others — the **mean field**. Because the bare nucleon–nucleon interaction is strong and short-ranged, the mean field is deep (well depth ~50 MeV) and approximately central with a diffuse surface, well represented by the **Woods–Saxon potential**

$$U(r) = -V_0\left[1 + \exp\left(\frac{r - R}{a}\right)\right]^{-1}, \qquad R \approx r_0 A^{1/3},$$

with *V*₀ ≈ 50–55 MeV, *r*₀ ≈ 1.25 fm, and diffuseness *a* ≈ 0.65 fm (Level B; src: [D23-B86]; [D23-B93]). Inside the well the nucleon states are eigenstates of a spherical (or, for deformed nuclei, deformed) Hamiltonian including a strong **spin–orbit term** — the term whose existence was established empirically in §2.6.2 and which is now understood to arise from the tensor and spin–orbit components of the microscopic two- and three-nucleon force, with chiral EFT placing it at NNLO in the nuclear-force hierarchy [D23-B63]; [D23-B64]. The independent-particle picture is justified not because interactions are weak but because Pauli blocking and the short range of the force make the *mean* effect dominate; residual two-body interactions are then treated as perturbations responsible for pairing, configuration mixing, and collectivity (Level B; src: [D23-B79]; [D23-B85]; [D23-B58]).

### 3.3.2 Magic numbers and shell closures

The eigenvalue spectrum of the mean-field Hamiltonian is discrete and organized into major shells separated by energy gaps. When a gap is large enough (~3 MeV or more, comparable to the pairing gap), the nucleus below it has a closed configuration with enhanced binding, high first-excited-state energy, small capture cross section, and spherical shape. The observed closures occur at nucleon numbers 2, 8, 20, 28, 50, 82, 126 — the **magic numbers** — with 184 predicted for the superheavy region (§2.6.2) [D23-B17]; [D23-B18]. Nuclei with both protons and neutrons closed are **doubly magic** (⁴He, ¹⁶O, ⁴⁰Ca, ⁴⁸Ca, ⁵⁶Ni, ¹⁰⁰Sn, ¹³²Sn, ²⁰⁸Pb); they are benchmarks for every nuclear model because their simple structure allows stringent tests of theory (Level B; src: [D23-B53]; [D23-B59]).

"Magic" is a statement about the *spherical* mean field at or near stability; it is not absolute. Far from stability the shell structure evolves: N = 16 and 32 emerge as new magic numbers in very neutron-rich systems, classic magic numbers such as N = 20 and 28 dissolve in the "islands of inversion" where deformation intrudes (²⁸Ne, ³¹Na, ³²Mg), and the spin–orbit splitting itself weakens as the neutron excess grows — **shell quenching** [D23-B59]; [D23-B85]. This is why modern radioactive-beam experiments treat the magic numbers as *local* features of a evolving level scheme rather than fixed constants (Level A; src: [D23-B50]; [D23-B59]).

### 3.3.3 Pairing correlations and seniority

Nucleons are fermions and experience a short-range attractive interaction in the ¹S₀ channel; in a mean-field description this produces a **pairing gap** Δ in the quasiparticle spectrum and a systematic lowering of even–even nuclei relative to odd-*A* neighbors. Empirically the odd–even mass staggering is ≈2Δ ≈ 12/√*A* MeV, i.e., a pairing gap of order 1 MeV for heavy nuclei — comparable to the spacing between single-particle levels near the Fermi surface (Level B; src: [D23-B86]; [D23-B80]).

The **seniority** quantum number *v* counts the number of unpaired nucleons in a partially filled j-shell: states of lowest seniority lie lowest, and in the seniority limit the excitation spectrum is built from breaking pairs. Pairing is responsible for the 0⁺ ground states of all even–even nuclei, for seniority isomers (long-lived states in which the last unpaired pair cannot decay quickly), and for the suppression of moment of inertia in deformed nuclei relative to rigid-rotor values (Level B; src: [D23-B83]; [D23-B85]; [D23-B60]). Microscopically, pairing is treated by the BCS/Bogoliubov transformation — nucleons are replaced by quasiparticles that are linear superpositions of particle and hole — which is the language of Hartree–Fock–Bogoliubov mass models (Level B; src: [D23-B58]; [D23-B57]).

### 3.3.4 Deformation, rotation, vibration; the K quantum number

When the spherical mean field's spectrum near the Fermi surface is dense, the energy gained by occupying down-sloping Nilsson orbitals (§2.6.3) exceeds the surface-energy cost, and the nucleus acquires a static **deformation** — an ellipsoidal charge distribution characterized by quadrupole parameters *β*₂ (axial elongation) and *γ* (triaxiality), plus smaller octupole and hexadecapole components (Level B; src: [D23-B85]; [D23-B83]). Deformed nuclei behave in two complementary ways:

- **Rotation** — a non-spherical charge distribution has a nonzero moment of inertia and a rotational band of states E(*I*) = E₀ + (ℏ²/2ℐ)[*I*(*I*+1) − *K*²] + rotational-vibration terms, where *K* is the projection of angular momentum on the body symmetry axis. For an axially symmetric rotor *K* is a good quantum number and levels with different *K* form separate bands; for triaxial nuclei *K* is not conserved and the pattern is more complex (Level B; src: [D23-B20]; [D23-B83]).
- **Vibration** — the surface oscillates about equilibrium: β- and γ-vibrations (quadrupole shape oscillations), octupole vibrations (pear-shaped), and higher multipoles, each producing a phonon spectrum of excited states (Level B; src: [D23-B83]; [D23-B94]).

The observed spectrum of a deformed nucleus is therefore a *rotor-vibrator* spectrum — sequences of levels grouped into bands built on intrinsic states — and interpreting it requires the Bohr–Mottelson unified picture developed in §2.6.3. The same intrinsic structure also produces strong **E2 transitions** (~100 Weisskopf units, since many nucleons move coherently) and large static quadrupole moments (Level A; src: [D23-B83]). At high spin, the Coriolis force aligns individual nucleon angular momenta with the rotation axis, producing **backbending** — an upbend in the moment of inertia signaling the crossing of a paired ground band with an aligned two-quasiparticle band (Level B; src: [D23-B60]; [D23-B83]).

### 3.3.5 Isospin

Protons and neutrons have nearly identical strong-interaction properties; the differences — Coulomb repulsion, slightly different masses, different weak couplings — are perturbations. The **isospin** formalism treats them as two states of one nucleon: *t* = ½ with *t*_z = −½ for the proton and +½ for the neutron (or the opposite sign convention; the physics is identical). A nucleus of *N* neutrons and *Z* protons has total isospin projection *T*_z = (*N* − *Z*)/2 and, for the lowest states, total isospin *T* ≥ |*T*_z|; the lightest members of an isospin multiplet have *T* = |*T*_z| and the excited analog states of heavier members are its **isobaric analog states** (Level A; src: [D23-B15]; [D23-B16]).

Isospin is an *approximate* symmetry broken mainly by the Coulomb interaction; its quality is best for light nuclei and *N* ≈ *Z*, and it degrades toward heavy neutron-rich systems where the mean field itself becomes isospin-asymmetric (the symmetry energy, §3.1.3). Wigner extended the idea to **SU(4) supermultiplets** — combined spin-isospin symmetry of the nuclear force — which organizes light-nuclei spectra but is badly broken in heavy systems (Level B; src: [D23-B15]; [D23-B16]; [D23-B86]). The isospin concept reappears constantly: in the (*N*−*Z*) asymmetry term of the mass formula, in isospin-dependent terms of energy density functionals, in the symmetry energy constrained by neutron skins and neutron stars [D23-B72]; [D23-B73], and in isospin selection rules for β decay and charge-exchange reactions.

### 3.3.6 Halos, neutron skins, and resonances

Three structure phenomena lie beyond the closed-shell paradigm and define the current frontier of structure physics.

**Halos** are extremely neutron-rich nuclei in which the last one or two neutrons occupy classically forbidden orbits that extend far beyond the core — a quantum tunneling of the wavefunction into the classically forbidden region, enabled because *S*_n is nearly zero at the drip line. The canonical example is ¹¹Li (two halo neutrons, matter radius comparable to ⁴⁸Ca despite having only 11 nucleons) [D23-B50]; others include ¹¹Be, ¹⁹C, and the two-proton halo candidates in the *N* ≈ *Z* region. Halo nuclei have anomalously large interaction cross sections and matter radii, small separation energies, and strong coupling to the continuum — requiring Gamow-shell-model or continuum-coupled descriptions rather than bound-state shell models [D23-B68]; [D23-B69].

**Neutron skins** are the milder, more widespread version: in stable and near-stable neutron-rich nuclei the neutron distribution extends further than the proton distribution by δ_np ~ 0.1–0.3 fm, thickening toward the drip line. The skin is the laboratory manifestation of the symmetry energy — the energy cost of *N* ≠ *Z* — and its thickness across the nuclear chart constrains the equation of state of neutron-rich matter, with implications for neutron-star radii (§2.8.4; [D23-B72]; [D23-B73]).

**Resonances** are collective excitations of the nucleus as a whole. The **giant dipole resonance (GDR)** — the out-of-phase oscillation of protons against neutrons — sits at *E* ≈ 31.2*A*^(−1/3) + 20.6*A*^(−1/3) MeV (≈80*A*^(−1/3) MeV crudely, e.g., ~13–14 MeV for heavy nuclei), carries ~100% of the energy-weighted dipole sum rule, and has a width of several MeV [D23-B62]. Higher multipoles give **giant quadrupole resonances (GQR, ~10 MeV)** and **giant monopole resonances (GMR, ~10–18 MeV, the breathing mode whose energy measures the nuclear incompressibility)** [D23-B62]. In neutron-rich nuclei a **pygmy dipole resonance (PDR)** appears at *E* ~ 7–10 MeV — a softer oscillation of the neutron skin against the symmetric core — whose strength correlates with the neutron-skin thickness and is being measured to constrain the symmetry energy [D23-B61]; [D23-B52]. Giant resonances are the doorway states for most γ-decay cascades and for compound-nucleus formation at moderate excitation [D23-B82].

## 3.4 Reaction concepts

### 3.4.1 Cross sections and angular distributions

A nuclear reaction is quantified by its **cross section** σ — the effective area that, multiplied by the incident flux, gives the reaction rate:

$$\sigma(E) = \frac{N_{\mathrm{events}}}{\Phi}\,, \qquad \frac{d\sigma}{d\Omega} = \frac{1}{N_t}\frac{dN}{d\Omega},$$

in barns (1 b = 10⁻²⁸ m²; typical nuclear cross sections range from millibarns for charged-particle reactions to barns for neutron capture) [D23-B99]; [D23-B102]. Cross sections are classified as **total**, **reaction** (everything except elastic), **elastic**, **inelastic** (to discrete excited states), and partial cross sections for each exit channel. The **differential cross section** dσ/dΩ as a function of angle encodes the reaction mechanism: diffraction oscillations indicate partial-wave (optical-model) scattering, forward-peaked distributions indicate direct reactions, and isotropic distributions indicate compound-nucleus decay [D23-B90]; [D23-B92]. Cross sections are tabulated as functions of incident energy and angle in the EXFOR/ENDF libraries [D23-B47]; [D23-B99].

### 3.4.2 Reaction mechanisms

Nuclear reactions are classified by *timescale* and *degree of equilibration*, which correlate with the observed angular distributions:

- **Elastic scattering** — the projectile and target emerge unchanged. At low energy this is potential scattering described by the optical model; at higher energy it includes diffraction and refraction.
- **Inelastic scattering** — the target is left in an excited state. Coulomb excitation of collective states (rotational/vibrational bands) is the cleanest probe of deformation.
- **Compound-nucleus reactions** — the projectile is captured and its energy is shared among all *A* nucleons; the system "forgets" its entrance channel and decays statistically after a long lifetime (~10⁻¹⁸–10⁻¹⁵ s). Hauser–Feshbach theory predicts the decay branching ratios from transmission coefficients and level densities [D23-B27]; [D23-B26]. Compound cross sections are approximately isotropic in the center-of-mass frame.
- **Direct reactions** — the interaction time (~10⁻²¹ s) is too short for equilibration; a few nucleons participate. Subtypes: inelastic scattering to particle-hole states, **stripping/pickup** (nucleon transfer), **knockout**, **charge exchange**, and **inelastic scattering to giant resonances**. Direct reactions have forward-peaked angular distributions and are described by DWBA/ADWA [D23-B90]; [D23-B92].
- **Semi-direct and multi-step reactions** — intermediate cases where the doorway state couples to both collective and particle degrees of freedom; pre-equilibrium emission occupies the timescale between direct and compound [D23-B26]; [D23-B92].

The mechanism is identified experimentally through angular distributions, excitation functions, and selectivity rules (e.g., transfer reactions populate specific single-particle orbitals and measure spectroscopic factors) [D23-B90]; [D23-B79].

### 3.4.3 The optical model

The **optical model** is the workhorse of low-energy reaction theory. It treats the nucleus as a complex potential

$$U(r) = V(r) + iW(r)$$

in the Schrödinger equation for the relative motion, where the real part *V*(*r*) (usually a Woods–Saxon or folding potential) describes elastic scattering and the imaginary part *W*(*r*) describes absorption into non-elastic channels [D23-B28]; [D23-B93]. The imaginary potential is not a physical potential but a bookkeeping device enforcing unitarity: flux removed from the elastic channel equals flux into reaction channels. For each partial wave *l* the S-matrix element has |*S*_l| < 1, and the **transmission coefficients** *T*_l = 1 − |*S*_l|² determine the compound-nucleus formation probability — the inputs to Hauser–Feshbach decay calculations [D23-B27]; [D23-B28]. Optical-model parameters are fitted globally to elastic-scattering data across the chart (the Koning–Delaroche global potentials are the standard) [D23-B48]; [D23-B93]. The model's success is empirical rather than derivable: the imaginary potential encodes all non-elastic physics without resolving it, which is why microscopic folding and coupled-channels extensions are active research areas [D23-B92].

### 3.4.4 Barrier penetration and astrophysical reaction rates

For charged-particle reactions at low energy, the cross section is dominated by tunneling through the Coulomb barrier. The barrier height for two nuclei is approximately

$$V_b \approx \frac{Z_1 Z_2 e^2}{4\pi\varepsilon_0 (R_1 + R_2)} \approx \frac{1.44\, Z_1 Z_2}{A_1^{1/3} + A_2^{1/3}} \text{ MeV}$$

with *R*_i ≈ 1.2*A*_i^{1/3} fm and e²/4πε₀ = 1.44 MeV·fm [D23-B102]. The penetrability falls exponentially with decreasing energy, making the bare cross section vary over many orders of magnitude — which is why nuclear astrophysics works with the **astrophysical S-factor**,

$$\sigma(E) = \frac{S(E)}{E}\exp(-2\pi\eta), \qquad \eta = \frac{Z_1 Z_2 e^2}{4\pi\varepsilon_0\hbar v},$$

which removes the Coulomb penetrability (the Gamow factor exp(−2πη), with Sommerfeld parameter η ∝ 1/*v*) and exposes the slowly varying nuclear physics [D23-B95]; [D23-B90]. Stellar reaction rates require Maxwellian-averaged cross sections integrated over the Gamow window, and reverse rates follow from detailed balance [D23-B34]; [D23-B95]. The same tunneling physics controls α decay (§3.2.3) and spontaneous fission (§3.4.5) — the three are manifestations of one barrier-penetration formalism with different barrier shapes [D23-B13]; [D23-B91].

### 3.4.5 Fission observables

Fission is a *reaction* (neutron-induced or charged-particle-induced) or a *decay* (spontaneous) depending on trigger, but its observables are the same. The **mass distribution** Y(*A*) is the probability of a fragment mass; for actinides it is strongly asymmetric — twin peaks near *A* ≈ 95 and 140 separated by a symmetric valley — a direct fingerprint of shell effects in the fragments (§2.6.4) [D23-B22]; [D23-B91]. The **total kinetic energy** TKE ≈ 168–170 MeV for thermal-neutron fission of ²³⁵U comes almost entirely from Coulomb repulsion of the fragments at scission. **Prompt neutrons** (~ν̄ ≈ 2.43 per fission for ²³⁵U thermal) are evaporated within ~10⁻¹⁴ s of scission; **delayed neutrons** (~0.65% of the total, grouped into six precursor half-life groups) emerge seconds later from β-unstable fragments [D23-B77]. **Ternary fission** — emission of a light charged particle (α, p, d, t) in addition to two fragments — occurs with probability ~0.3% and carries information about the scission configuration [D23-B91]. Other observables include fragment angular distributions (anisotropy signals transition-state spins), γ-ray multiplicity distributions, and the fragment mass–TKE correlation, which constrains the scission-point configuration [D23-B91]; [D23-B40]. For exotic neutron-rich systems the mass distributions may shift toward symmetric or even multi-fragment outcomes — an active research area tied to the r-process [D23-B39]; [D23-B36].

## 3.5 Terminology distinctions table

The following pairs are the most frequently conflated in the literature; each distinction is a real source of error when reading nuclear-physics papers.

| Term pair | Distinction | Where it matters |
|---|---|---|
| Binding energy vs mass excess vs separation energy | *B* is the total energy to disassemble the nucleus (~GeV); Δ is the tabulated mass offset in MeV used for *Q*-value arithmetic; *S*_n/*S*_p are *removal* energies for one nucleon. A nucleus can be "bound" (*B*>0) yet neutron-unbound (*S*_n ≤ 0) only beyond the drip line; conversely large *B* does not imply large *S*_n. | Mass-model comparisons; drip-line location; r-process path |
| Compound vs direct reaction | Compound: projectile energy shared among all nucleons, long lifetime, statistical decay, isotropic CM distribution. Direct: few-body interaction, ~10⁻²¹ s, forward-peaked angular distribution, spectroscopic selectivity. Semi-direct/pre-equilibrium interpolate. | Mechanism assignment from angular distributions; Hauser–Feshbach vs DWBA applicability |
| Evaporation vs pre-equilibrium emission | Evaporation is statistical decay of a fully equilibrated compound nucleus (Weisskopf widths); pre-equilibrium emission occurs before full equilibration and carries entrance-channel memory. | Exciton/geometry-dependent hybrid models; surrogate-reaction analyses [D23-B40] |
| Isomer vs excited state | An isomer is a metastable excited state with measurable half-life (ns to years); a generic excited state decays promptly. The distinction is lifetime, not energy. K-isomers are trapped by angular-momentum projection conservation; shape isomers by a fission barrier second minimum; seniority isomers by pairing. | Isomer power applications; r-process waiting points |
| Mass model vs mass evaluation vs mass measurement | A mass *model* (HFB, FRDM, Duflo–Zuker, ab initio) predicts masses theoretically with model-dependent uncertainties; an *evaluation* (AME) combines measurements into best values with experimental uncertainties; a *measurement* (Penning trap, storage ring, reaction *Q*) is a single experimental datum. | Uncertainty propagation; r-process calculations; model benchmarking [D23-B57]; [D23-B56] |
| Fission fragment vs fission product vs decay-chain member | Fragment = primary product at scission (before prompt neutron evaporation); product = fragment after prompt-neutron emission; decay-chain member = any nuclide in the subsequent β-decay chain. The mass distribution Y(A) refers to *fragments* (pre-neutron). | Fission-yield evaluations; decay-heat and source-term calculations |
| Charge radius vs matter radius vs neutron radius | Three distinct rms quantities (§3.1.3); charge radius measured by electrons, matter radius by hadronic probes, neutron radius inferred or via parity violation. Mixing them corrupts skin-thickness and halo analyses. | PREX/CREMA analyses; symmetry-energy constraints |
| Valley of stability vs β-stability line | The valley is the band of stable nuclides; the β-stability *line* is the locus of minimum mass for each A (the parabola minimum). They coincide only approximately because pairing and shell effects shift individual nuclei. | Mass-formula derivations; astrophysical reaction networks |
| Neutron vs proton drip line | Drip lines are defined by *S*_n = 0 and *S*_p = 0 respectively; because of Coulomb asymmetry they are at very different distances from stability (proton drip line much closer). | Limits-of-landscape estimates [D23-B53] |

## 3.6 Common misconceptions catalog

1. **"The nucleus is a hard sphere of radius ~1.2*A*^{1/3} fm."** — The nucleus has no sharp edge; the density falls over a diffuseness *a* ≈ 0.65 fm, and the 1.2 fm coefficient applies to equivalent sharp radius, not rms radius. Cross sections and form factors are sensitive to the diffuse surface [D23-B51]; [D23-B86].
2. **"Fission is just splitting an atom in half."** — Fission fragments are asymmetric (peaks ~95/140, not 119/119), the process involves tunneling through a double-humped barrier, and the fragments are highly excited neutron-rich nuclei that undergo prompt neutron emission and long β-decay chains. The "50/50" picture is a liquid-drop caricature [D23-B22]; [D23-B91].
3. **"Magic numbers are absolute constants."** — They are features of the spherical mean field near stability. Far from stability, N = 20 and 28 lose their magicity (islands of inversion) and new closures (N = 16, 32) appear; shell *evolution* is an active research topic [D23-B59].
4. **"Binding energy per nucleon ~8 MeV means each nucleon is bound by 8 MeV."** — *B*/A is an average; actual removal energies *S*_n, *S*_p vary from ~15 MeV (doubly magic) to ~0 at drip lines. The pairing gap and shell gaps produce order-MeV variations on top of the smooth liquid-drop background [D23-B45].
5. **"A nucleus is a quantum many-body problem only in principle."** — For *ab initio* methods it literally is: no-core shell model, coupled cluster, and QMC solve (or approximate) the full *A*-body Schrödinger equation with chiral-EFT forces, and are currently feasible to *A* ≈ 40–100 depending on method — but medium and heavy nuclei still require mean-field or shell-model truncations whose connection to the bare force is under active development [D23-B65]; [D23-B66]; [D23-B67].
6. **"Half-life is the average time a nucleus lives."** — Half-life is the time for *half the population* to decay; the *mean life* τ = *T*½/ln 2 ≈ 1.44*T*½ is the true average. Individual decays are stochastic; no nucleus "knows" when it will decay [D23-B77].
7. **"A bigger cross section always means a stronger reaction."** — Cross sections depend on energy, mechanism, and angular momentum; a millibarn direct-reaction cross section can carry more spectroscopic information than a barn compound cross section. The *mechanism*, not the magnitude, determines what is learned [D23-B90].
8. **"Isospin is an exact symmetry like angular momentum."** — Isospin is broken by the Coulomb interaction and by the neutron–proton mass difference; its multiplets split by several MeV in heavy nuclei. It is a useful *approximate* label, not a conserved quantum number [D23-B16].
9. **"The neutron drip line is where nuclei stop existing."** — It is where *S*_n = 0 for the *ground state*; resonant states beyond the drip line can be particle-bound by a few hundred keV or live long enough to be observed (e.g., two-proton emitters, very neutron-rich resonances). The boundary is a theoretical construct whose precise location is still being mapped [D23-B53]; [D23-B69].
10. **"All nuclear models are interchangeable fits to the same data."** — Models make different physical assumptions (spherical vs deformed, bound vs continuum, phenomenological vs microscopic) and fail in different regimes; the art of nuclear physics is choosing the right model for the right observable. The same nucleus may require a shell model for spectroscopy, an RPA for giant resonances, and an Hauser–Feshbach code for decay branching [D23-B79]; [D23-B62]; [D23-B27].
11. **"Charge radii and matter radii measure the same thing."** — Electrons see only protons (charge); hadronic probes see all nucleons (matter). The difference — the neutron skin — is one of the most actively measured quantities in the field (PREX-II, §3.1.3) [D23-B52].
12. **"The valley of stability is a fixed curve."** — It is defined by the mass surface, which has shell and pairing oscillations; individual nuclei deviate from the smooth parabola by several MeV. The "valley" is a band, not a line [D23-B45]; [D23-B86].

---

*Installment 3 ends at §3.6. Installment 4 continues with Part 4 (Mathematical Foundations, §§4.1–4.7): Hilbert-space tools, angular-momentum algebra, group theory, the nuclear Hamiltonian, shell-model and collective-model mathematics, reaction-theory formalism, decay theory, and the numerical methods of the field.*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    V — Quantum and Fundamental Physics
CURRENT DOMAIN:        23 — Nuclear Physics
CURRENT DOCUMENT ID:   PHYS-D23
CURRENT PART:          3 (fundamental concepts and terminology, complete §§3.1–3.6)
CURRENT CHAPTER:       Part 3 complete through this installment; Part 4 pending
COMPLETED SECTIONS:    Part 1 §§1.1–1.6 (Inst-01); Part 2 §§2.1–2.9 (Inst-01–02);
                       Part 3 §§3.1–3.6 (Inst-03)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 4 §§4.1–4.7; Parts 5–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 7,305 this installment (wc -w); cumulative ~21,417
                       of 80,000 target (~26.8%)
SOURCES CONSULTED:     plan/RECONNAISSANCE.md; plan/TOC_AND_ALLOCATION.md;
                       plan/BIBLIOGRAPHY.md; installments/PHYS-D23-Inst-01.md,
                       PHYS-D23-Inst-02.md (keys cited this installment:
                       B04,B13,B14,B15,B16,B17,B18,B20,B22,B26,B27,B28,B29,B34,
                       B36,B37,B39,B40,B44,B45,B46,B47,B48,B49,B50,B51,B52,B53,
                       B54,B56,B57,B58,B59,B60,B61,B62,B63,B64,B65,B66,B67,B68,
                       B69,B72,B73,B77,B79,B80,B82,B83,B85,B86,B87,B88,B90,B91,
                       B92,B93,B94,B95,B99,B102)
EQUATIONS DOCUMENTED:  Binding energy B = [Z m_H + N m_n − M_atom]c² (§3.1.2);
                       mass excess Δ = (M_atom − A·u)c² (§3.1.2); rms radii and
                       neutron skin δ_np (§3.1.3); spectroscopic vs intrinsic
                       quadrupole moment relation (§3.1.4); Q-value mass-excess
                       form (§3.2.2); S_n = Δ(A−1)+Δ_n−Δ(A) (§3.2.2); decay law
                       A=λN, T½=ln2/λ, τ=T½/ln2 (§3.2.4); Woods–Saxon U(r)
                       (§3.3.1); rotational band E(I)=E₀+ℏ²/2ℐ[I(I+1)−K²]
                       (§3.3.4); GDR energy systematics (§3.3.6); Coulomb barrier
                       V_b ≈ 1.44 Z1Z2/(A1^{1/3}+A2^{1/3}) MeV (§3.4.4);
                       astrophysical S-factor σ=S(E)exp(−2πη)/E (§3.4.4);
                       optical model U=V+iW and T_l=1−|S_l|² (§3.4.3)
IMPORTANT CONCEPTS ESTABLISHED: Z,N,A notation; isotope/isotone/isobar/mirror
                       definitions; atomic-mass convention; mass excess sign
                       convention; AME2020 evaluation; charge/matter/neutron
                       radii and rms conventions; neutron skin; I^π, μ_N,
                       spectroscopic vs intrinsic Q; valley of stability;
                       proton/neutron drip lines; Q-values; S_n,S_p,S_2n;
                       shell-gap quantification; decay-mode taxonomy (α,β±,EC,
                       γ, SF, particle, cluster); half-life vs mean life;
                       branching ratios; delayed emissions; mean-field and
                       Woods–Saxon potential; magic numbers as local features;
                       pairing gap ~12/√A; seniority; deformation β,γ;
                       rotational-vibrational bands; K quantum number;
                       backbending; isospin T,T_z; Wigner supermultiplets;
                       halos; pygmy and giant resonances; cross sections and
                       barns; reaction mechanisms (elastic/inelastic/compound/
                       direct/semi-direct); optical model and transmission
                       coefficients; Coulomb barrier and S-factor; fission
                       observables (mass/TKE distribution, prompt/delayed
                       neutrons, ternary fission)
CROSS-REFERENCES CREATED: D20 (scattering formalism), D22 (QCD/chiral EFT),
                       D32/D31 (sites, r-process), D33 (BBN/reaction rates),
                       D36 (fusion confinement), D40 (medical isotopes),
                       D41 (detectors, measurement), D43 (reactors), D45
                       (accelerators)
UNRESOLVED RESEARCH QUESTIONS: neutron drip-line location; shell evolution
                       far from stability; r-process site completeness;
                       island of stability; continuum effects on halos;
                       microscopic derivation of optical potential
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D23-Inst-04.md — Part 4: Mathematical
                       Foundations (§§4.1–4.7): mathematical toolkit recap
                       (D03); Hilbert spaces and second quantization;
                       angular-momentum algebra (Clebsch–Gordan, 3j/6j,
                       Wigner–Eckart); group theory (SU(2), SU(3) Elliott,
                       seniority, point groups); nuclear Hamiltonian
                       (two-/three-body forces, chiral EFT, effective
                       interactions Skyrme/Gogny/M3Y, HF/HFB structure);
                       shell-model mathematics (model space, m-scheme,
                       BCS/Bogoliubov, Nilsson Hamiltonian, Strutinsky);
                       collective-model mathematics (Bohr–Mottelson,
                       cranking, Thouless–Valatin, GCM/RPA/QRPA);
                       energy density functional theory; reaction theory
                       mathematics (phase shifts, S-matrix, optical model,
                       Hauser–Feshbach, DWBA/ADWA, CDCC, barrier penetration);
                       decay theory (WKB α, β ft values, Weisskopf widths);
                       data/evaluation mathematics (AME least squares, level
                       densities Gilbert–Cameron, reaction-rate integration);
                       numerical methods (shell-model codes, DFT solvers,
                       Monte Carlo Hauser–Feshbach). Target ~9,000 words;
                       if Part 4 exceeds one installment, split §§4.1–4.4
                       into Inst-04 and §§4.5–4.7 into Inst-05.
```
