---
title: "PHYSICS DOMAIN 20 — QUANTUM MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D20-quantum-mechanics/installments/PHYS-D20-Inst-13.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D20
department: "IV — Modern Physics and Relativity"
domain_number: 20
domain_title: Quantum Mechanics
version: 2.2
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "100,000"
actual_word_count: "~3,000 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 13 (multi-volume; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–8 complete: postulates, Hilbert space, spectral"
---
# PHYSICS DOMAIN 20 — QUANTUM MECHANICS

```
DOCUMENT ID:            PHYS-D20
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          20
DOMAIN TITLE:           Quantum Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                2.2
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000
ACTUAL WORD COUNT:      ~3,000 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 13 (multi-volume; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–8 complete: postulates, Hilbert space, spectral
                        theorem, CCR, perturbation theory, variational principle,
                        exactly-solvable systems, scattering, experimental
                        foundations, representations
PRIMARY SUBJECTS:       Quantum mechanics applications, atomic structure,
                        molecular physics, condensed matter, quantum optics,
                        detection and sensing, computation
RELATED DOMAINS:        PHYS-D01–D03, PHYS-D15, PHYS-D16, PHYS-D18–D19,
                        PHYS-D21–D26, PHYS-D44, PHYS-D49
MATHEMATICAL REQUIREMENTS: Central-field approximation, Born–Oppenheimer
                        separation, band theory overview, two-level systems,
                        density functional theory pointer
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES        Schrödinger 1926; Born 1926; Dirac 1926/30; von Neumann 1932;
                        Heisenberg 1925; Born–Jordan 1926; Feynman 1948;
                        Stern–Gerlach 1922; Davisson–Germer 1927; Colella et al. 1975;
                        Pauli 1925; Fermi 1950; Planck 1901; Einstein 1905
SECONDARY SOURCES:      Sakurai–Napolitano; Shankar; Griffiths; Cohen-Tannoudji;
                        Landau–Lifshitz; Merzbacher; Ballentine; Weinberg;
                        French–Taylor; Fox (quantum optics); Stone (many-body)
KNOWN LIMITATIONS:      Installments 14–40 pending; Parts 9–15 incomplete;
                        Part 9 covered here; Part 10 pending;
                        detailed applications deferred to PHYS-D15/D18/D19/
                        D22/D23/D26–D30/D42/D44; interpretation → PHYS-D25;
                        QFT boundary → PHYS-D21
NEXT INSTALLMENT:       PHYS-D20-Inst-14.md
```

**Installment:** 13 · **Parts covered:** Part 9 (Applications & Technology: §9.1 atomic structure intro, §9.2 molecular/chemical intro, §9.3 materials/condensed matter intro, §9.4 lasers & quantum optics intro, §9.5 detection/sensing/computation intro) · **Evidence classification:** Levels A–E marked where relevant.

**Coverage note.** Part 9 is deliberately a *bridge* part: it shows where the formalism of Parts 3–8 leads in practice, without duplicating the detailed treatments that belong to neighboring domains. Each subsection states the connection, gives the key formula or concept, and points to the domain where the full theory lives. The pattern is consistent: quantum mechanics provides the *framework* (states, operators, spectra, perturbation theory), and the applications provide the *content* (specific Hamiltonians, specific spectra, specific technologies). This installment covers all five application areas at the intro level — enough to see the unity of the formalism across atomic, molecular, condensed-matter, optical, and computational physics. One worked example and one figure accompany the text. Part 10 (advanced topics) begins in Installment 14.

---

# PART 9 — APPLICATIONS AND TECHNOLOGY

## 9.1 Atomic Structure Applications (Intro → PHYS-D18)

The central-field approximation of §7.5.3 is the foundation of atomic physics. Each electron in a multi-electron atom moves in an effective central potential \(V_{\mathrm{eff}}(r)\) that includes the nuclear attraction plus the average repulsion from all other electrons. The effective potential is no longer exactly \(1/r\), so the \(l\)-degeneracy of hydrogen is lifted — states with different \(l\) but the same \(n\) have different energies. The quantum numbers \(n,l,m\) remain good (the potential is still central), but the energy now depends on both \(n\) and \(l\) — this is why the periodic table has the shell structure it does (Level B [D20-B27]).

The shell structure follows the **Aufbau principle**: electrons fill orbitals in order of increasing \(n+l\) (the Madelung rule), with lower \(l\) states penetrating closer to the nucleus and therefore less shielded. The capacity of each shell is \(2(2l+1)\) electrons (the factor 2 from spin, \(2l+1\) from orbital degeneracy), giving the magic numbers 2, 8, 18, 32 for closed shells — the stability of noble gases and the periodicity of chemical properties (Level B [D20-B27]; detailed atomic structure → PHYS-D18).

The central-field method's limitations — the neglect of electron correlation — are the subject of the many-body problem. The independent-particle approximation works well for light atoms but fails for heavy atoms and for properties sensitive to correlation (spectra, binding energies). The corrections are treated by configuration interaction, many-body perturbation theory, and coupled-cluster methods (→ PHYS-D26/D42) (Level B [D20-B48]).

## 9.2 Molecular and Chemical Physics (Intro → PHYS-D19)

The Born–Oppenheimer approximation (§5.2.2) separates molecular motion into electronic, vibrational, and rotational parts, with the nuclei treated as fixed because \(m_{\mathrm{nuclei}}\gg m_e
u
times 10^3\). This gives the molecular Hamiltonian
\[
\hat H_{\mathrm{mol}}=\hat T_n+\hat T_e+V_{ne}+V_{ee}+V_{nn},
\]
where the electronic part is solved for fixed nuclear positions, giving potential energy surfaces \(E(\mathbf{R})\) as functions of nuclear coordinates. The nuclear motion then occurs on these surfaces — vibrations around minima (harmonic oscillator → §7.3), rotations (rigid rotor → §7.4), and reactions (transition-state theory) (Level B [D20-B27]; detailed molecular physics → PHYS-D19).

Chemical bonding is a quantum-mechanical effect: the exchange interaction (§7.7.3) lowers the energy when electrons pair in bonding orbitals, and the Pauli exclusion principle determines which orbitals can be occupied. The hydrogen molecule H₂ is the simplest example: two electrons in the bonding \(\sigma_g\) orbital, with the exchange energy providing the binding (Level B [D20-B27]; detailed → PHYS-D19).

## 9.3 Materials and Condensed Matter (Intro → PHYS-D26–D30)

Quantum mechanics is the foundation of condensed-matter physics: the band theory of solids, the BCS theory of superconductivity, the quantum Hall effect, and topological insulators are all applications of the same formalism. The key concept is the **Bloch theorem**: in a periodic potential \(V(\mathbf{r}+\mathbf{R})=V(\mathbf{r})\), the eigenstates are Bloch waves \(\psi_{n\mathbf{k}}(\mathbf{r})=e^{i\mathbf{k}\cdot\mathbf{r}}u_{n\mathbf{k}}(\mathbf{r})\) with \(u_{n\mathbf{k}}\) periodic — the quantum analogue of the free-particle plane wave, with the crystal momentum \(\hbar\mathbf{k}\) playing the role of momentum (Level B [D20-B27]; detailed band theory → PHYS-D26/D30).

The band structure — the allowed energy bands separated by gaps — determines whether a material is a metal (partially filled bands), insulator (full valence band, empty conduction band), or semiconductor (small gap). The quantum Hall effect, observed in two-dimensional electron systems at low temperature and high magnetic field, shows that the Hall conductance is quantized in units of \(e^2/h\) — a direct measurement of the topological properties of the band structure (Level A [D20-B27]; detailed → PHYS-D30).

## 9.4 Lasers and Quantum Optics (Intro → PHYS-D15)

Lasers are the most important application of quantum mechanics to technology. The laser works by **stimulated emission**: an excited atom in a cavity emits a photon in phase with an incident photon, amplifying the light. The condition for laser action is **population inversion** — more atoms in the excited state than the ground state — achieved by pumping (optical, electrical, or chemical) (Level B [D20-B27]; detailed quantum optics → PHYS-D15).

The two-level system of §7.9.3 is the laser's gain medium: the Rabi oscillations describe the coherent exchange of energy between the atom and the field, and the Einstein A/B coefficients determine the spontaneous and stimulated emission rates. The laser's coherence — its monochromaticity and phase stability — comes from the quantum coherence of the stimulated emission process, which is why lasers are the most precise light sources ever made (Level B [D20-B27, B29]).

## 9.5 Detection, Sensing, and Computation (Intro → D22/D23/D24/42)

### 9.5.1 Particle detection

Particle detectors — Geiger counters, cloud chambers, semiconductor detectors, scintillators — all rely on quantum mechanics: the passage of a charged particle ionizes atoms, creating electron-hole pairs that are collected as a signal. The energy resolution of semiconductor detectors (HPGe, Si(Li)) is determined by the quantum statistics of the charge carriers — the Fano factor and the band-gap energy (Level B [D20-B27]; detailed → PHYS-D22/D23/D41).

### 9.5.2 Quantum sensing and metrology

Quantum sensors exploit quantum coherence and entanglement for precision measurements beyond the classical limit. Atomic clocks use the quantum transition frequency between atomic levels as a time standard — the most precise clocks ever made, stable to parts per \(10^{18}\). SQUIDs (superconducting quantum interference devices) measure magnetic fields to \(10^{-15}\) T using quantum interference of Cooper pairs. Atom interferometers measure gravitational acceleration to parts per billion (→ PHYS-D44) (Level B [D20-B27]).

### 9.5.3 Quantum computation

Quantum computers use quantum bits (qubits) — two-level systems that can be in superposition \(|\psi\rangle=\alpha|0\rangle+\beta|1\rangle\) — to perform computations that are exponentially faster than classical computers for certain problems. The physical implementations include superconducting qubits, trapped ions, photonic qubits, and spin qubits in semiconductors. The theoretical foundation is the tensor-product structure of composite quantum systems (§5.1.1 Postulate 5) and the unitary evolution of quantum states (→ PHYS-D24/D42) (Level B [D20-B27]).

**Figure 9.1** (textual description): Five-panel diagram showing the application landscape. Center: "Quantum mechanics formalism" (states, operators, spectra). Five branches: (1) "Atomic structure" → central-field, shell structure, periodic table; (2) "Molecular" → Born–Oppenheimer, bonding, spectroscopy; (3) "Condensed matter" → band theory, superconductivity, quantum Hall; (4) "Quantum optics" → lasers, coherent states, single photons; (5) "Computation/sensing" → qubits, atomic clocks, SQUIDs, interferometers. Each branch labeled with key domain pointer.

**Worked Example 9.1 — Band gap of silicon and its technological significance.** Silicon has a band gap \(E_g=1.12\) eV at room temperature — large enough that intrinsic carriers are rare (concentration \(n_i\sim10^{10}\) cm⁻³ vs \(10^{22}\) atoms/cm³), making it a good semiconductor. The band gap is a quantum-mechanical quantity: it is the energy difference between the valence band (full) and conduction band (empty), determined by the periodic potential of the crystal lattice. Doping with phosphorus (donor, adds electrons to conduction band) or boron (acceptor, adds holes to valence band) controls the conductivity — the basis of all semiconductor electronics. The band gap also determines the optical properties: silicon absorbs light with \(E>1.12\) eV (wavelength \(<1100\) nm), which is why silicon solar cells are inefficient in the infrared. **Unit check:** \(E_g=1.12\) eV = \(1.12\times1.602\times10^{-19}=1.79\times10^{-19}\) J ✓; absorption edge \(\lambda=hc/E_g=6.63\times10^{-34}(3\times10^8)/(1.79\times10^{-19})=1.11\times10^{-6}\) m = 1.11 µm ✓ (matches the known ~1.1 µm cutoff). This example shows how a single quantum-mechanical quantity — the band gap — determines both the electrical and optical properties of the most important material in technology (Level B [D20-B27]; detailed → PHYS-D26/D30).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        20 — Quantum Mechanics
CURRENT DOCUMENT ID:   PHYS-D20
CURRENT PART:          9 COMPLETE; Part 10 IN PROGRESS
CURRENT CHAPTER:       Ch. 9 closed (Part 9 done); Ch. 10 opened
COMPLETED SECTIONS:    Part 9 §9.1–9.5 (atomic structure: central-field,
                       Aufbau principle, Madelung rule, shell capacity
                       2(2l+1), magic numbers →D18; molecular: Born–Oppenheimer
                       separation, potential energy surfaces, H₂ bonding
                       →D19; condensed matter: Bloch theorem, band
                       structure, metal/insulator/semiconductor, quantum
                       Hall e²/h →D26–D30; lasers: stimulated emission,
                       population inversion, two-level gain medium →D15;
                       detection: semiconductor detectors, Fano factor →D22/23;
                       sensing: atomic clocks, SQUIDs, atom interferometers
                       →D44; computation: qubits, tensor-product structure
                       →D24/D42)
IN PROGRESS SECTIONS:  Part 10 §10.1 (group-theoretic formulation, Wigner
                       theorem)
WORD COUNT:            This installment ~3,000; cumulative ~57,923
                       (Inst-01: 4,247; Inst-02: 5,920; Inst-03: 5,397;
                       Inst-04: 7,166; Inst-05: 7,620; Inst-06: 6,017;
                       Inst-07: 4,297; Inst-08: 3,593; Inst-09: 2,981;
                       Inst-10: 2,357; Inst-11: 2,335; Inst-12: 2,992;
                       Inst-13: ~3,000)
WORKED EXAMPLES:       Worked Example 9.1: silicon band gap E_g=1.12 eV,
                       absorption edge λ=1.11 µm, doping control,
                       technological significance
FIGURES:               Fig 9.1 application landscape (5 branches from QM
                       formalism)
IMPORTANT CONCEPTS ESTABLISHED: Part 9 as bridge part — QM provides
                       framework, applications provide content; central-
                       field → periodic table; Born–Oppenheimer → molecular
                       structure; Bloch theorem → band theory; lasers →
                       quantum optics; qubits → quantum computation
CROSS-REFERENCES CREATED: PHYS-D15 (quantum optics/lasers), PHYS-D18/D19
                       (atomic/molecular), PHYS-D21 (QFT), PHYS-D22/D23
                       (nuclear/particle detection), PHYS-D24 (quantum
                       information), PHYS-D26–D30 (condensed matter),
                       PHYS-D42 (computation), PHYS-D44 (metrology),
                       PHYS-D49 (quantum chaos)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none known; numbering divergence continues
                       (TOC planned Part 9 in Inst-21; actual Inst-13)
EXACT NEXT GENERATION TASK: Write PHYS-D20-Inst-14.md — Part 10 §10.1:
                       group-theoretic formulation (Wigner's theorem
                       statement: symmetries → unitary/antiunitary reps;
                       SU(2) double cover of SO(3); induced representations
                       intro; selection rules); then §10.2 path-integral
                       formulation (Feynman postulate, propagator,
                       equivalence with SE sketch, scattering/instantons
                       intro →D21) if scope permits.
```
