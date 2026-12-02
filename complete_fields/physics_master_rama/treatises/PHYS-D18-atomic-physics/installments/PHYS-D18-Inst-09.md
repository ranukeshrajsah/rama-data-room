---
title: "PHYSICS DOMAIN 18 — ATOMIC PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D18-atomic-physics/installments/PHYS-D18-Inst-09.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D18
department: "IV — Modern Physics and Relativity"
domain_number: 18
domain_title: Atomic Physics
version: 1.0
installment: "09 of 10 planned (see plan/TOC_AND_ALLOCATION.md)"
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000 (treatise cumulative)"
actual_word_count: "see SESSION CONTINUITY RECORD (wc -w)"
completion_status: "IN PROGRESS — Installment 9 (Parts 11–12)"
academic_level: "Postgraduate/research monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–10 of this treatise; nonrelativistic and relativistic QM;"
---
# PHYSICS DOMAIN 18 — ATOMIC PHYSICS

```
DOCUMENT ID:            PHYS-D18
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          18
DOMAIN TITLE:           Atomic Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
INSTALLMENT:            09 of 10 planned (see plan/TOC_AND_ALLOCATION.md)
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000 (treatise cumulative)
ACTUAL WORD COUNT:      see SESSION CONTINUITY RECORD (wc -w)
COMPLETION STATUS:      IN PROGRESS — Installment 9 (Parts 11–12)
ACADEMIC LEVEL:         Postgraduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–10 of this treatise; nonrelativistic and relativistic QM;
                        many-body perturbation theory and coupled-cluster theory at
                        introduction level; scattering theory; metrology and CODATA
                        conventions
PRIMARY SUBJECTS:       Part 11 — comparative analysis of atomic physics against
                        quantum mechanics (D20), molecular physics (D19), QFT/QED
                        (D21), AMO experimental physics (D44), plasma physics (D36),
                        condensed matter (D26/D27), chemical physics (D39), and the
                        particle/information domains (D22/D23/D24); Part 12 — open
                        problems and research frontiers: proton and deuteron charge
                        radii, electron and muon g−2, the 229Th nuclear clock,
                        antihydrogen and CPT, strongly correlated many-electron atoms
                        and superheavy elements, α-variation/fifth-force/dark-sector
                        probes
RELATED DOMAINS:        PHYS-D15, PHYS-D19, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D23,
                        PHYS-D24, PHYS-D26, PHYS-D27, PHYS-D30, PHYS-D31, PHYS-D32,
                        PHYS-D36, PHYS-D39, PHYS-D42, PHYS-D44, PHYS-D50
MATHEMATICAL REQUIREMENTS: Comparative methodology for disciplines (shared formalism
                        vs shared mathematics vs shared methods); finite-size energy
                        shift formula ΔE_FS = (2/3)(Zα)⁴m_r³/(n³)·(r/λ̄)²·δ_l0;
                        Lamb-shift decomposition ΔE = const − C·r_p²; sensitivity
                        propagation δr_p from frequency uncertainties; evidence-level
                        classification of frontier claims
EXPERIMENTAL REQUIREMENTS: Muonic-atom Lamb-shift spectroscopy (CREMA/PSI/RIKEN);
                        electron g−2 Penning-trap measurements; muon g−2 storage rings
                        (BNL/FNAL); 229Th isomer laser spectroscopy; antihydrogen
                        trapping and spectroscopy (ALPHA, ASACUSA, BASE, GBAR);
                        optical-clock networks for α-variation and dark-matter searches
PRIMARY SOURCES:        CODATA 2022; NIST ASD; PDG; CREMA/PSI publications; ALPHA,
                        ASACUSA, BASE collaboration results; Nobel records [D18-B27]
SECONDARY SOURCES:      Foot 2005; Foot & Foley 2016; Sobelman 1979; Bransden &
                        Joachain 2003; Lindgren & Morrison 1986; Cowan 1981; Drake
                        1996; Gallagher 1994; Foot/Fox/Holmgren 2020; PDG [D18-B48]
KNOWN LIMITATIONS:      Parts 11–12 complete after this installment; Parts 13–15 remain
                        (reference archive, synthesis, bibliography); frontier claims
                        flagged Level D where experimental/theoretical status is
                        unsettled; all Inst-05/06/07/08 carried flags remain open and
                        are consolidated in the SESSION CONTINUITY RECORD
NEXT INSTALLMENT:       PHYS-D18-Inst-10.md (Parts 13–15: Reference & Technical
                        Archive, Critical Scientific Synthesis, Research Bibliography)
```

**Installment:** 09 · **Parts covered:** Part 11 (§§11.1–11.10) Comparative Analysis and Scientific Relationships; Part 12 (§§12.1–12.7) Open Problems and Research Frontiers · **Evidence classification:** Levels A–E marked inline per STANDARDS_ADDENDUM S2; citations use keys `[D18-Bnn]` defined in `plan/BIBLIOGRAPHY.md`.

---

## Contents of this installment

**PART 11** — §11.1 Method and purpose · §11.2 vs quantum mechanics (D20) · §11.3 vs molecular physics (D19) · §11.4 vs QFT/QED (D21) · §11.5 vs AMO experimental physics (D44) · §11.6 vs plasma physics (D36) · §11.7 vs condensed matter (D26/D27) · §11.8 vs chemical physics (D39) · §11.9 Secondary relationships (D15/D22/D23/D24/D42/D31–32/D50) · §11.10 Synthesis table.

**PART 12** — §12.1 Proton and deuteron charge radii · §12.2 g−2: electron and muon · §12.3 The ²²⁹Th nuclear clock · §12.4 Antihydrogen and CPT · §12.5 Strongly correlated atoms and superheavy elements · §12.6 α-variation, fifth forces, dark-sector probes · §12.7 Assessment of the frontier.

---

# PART 11 — COMPARATIVE ANALYSIS AND SCIENTIFIC RELATIONSHIPS

*(Parts 1–10 have built atomic physics as a self-contained discipline: its history, concepts, mathematics, equations, theories, phenomena, experiments, applications, and specialized topics. Part 11 now does what no single-domain treatise can do internally — it locates atomic physics in the network of neighboring disciplines and asks, precisely, what it *is* by contrast. The comparison is not decorative. The corpus's authoritative-home rule (BLUEPRINT §4.1) requires every shared topic to live in exactly one treatise, and the boundary decisions made here propagate to D19, D20, D21, D26, D36, D39, and D44. The guiding distinction throughout is between four kinds of relationship: **shared formalism** (the same mathematics, e.g., angular-momentum algebra), **shared physics** (the same Hamiltonian, e.g., the Coulomb problem), **shared methods** (the same experimental technique, e.g., laser spectroscopy), and **boundary objects** (systems that sit on the seam, e.g., Rydberg molecules, impurity atoms, muonic atoms). Mistaking one kind for another is the standard error of comparative analysis; this section is organized to avoid it.)*

## 11.1 Method and purpose of the comparison

A comparative analysis in this treatise answers three questions for each neighboring domain: (i) which objects of study belong to which discipline; (ii) which mathematical or theoretical machinery is shared versus owned; (iii) which questions are posed by one discipline and answered by another. The answers are summarized in Table 11.1 (§11.10) and developed in prose below. Two cautions frame everything that follows.

First, **analogy is not equivalence**. The fact that a quantum dot has "shell structure" like an atom does not make it an atom; it makes it a system to which the same *formalism* (Fock-space diagonalization of a few-body Hamiltonian) applies. The corpus rule that analogies supplement rather than replace technical explanation (MASTER_DIRECTIVE §6.E) applies with full force here, because atomic physics is unusually rich in seductive analogies — artificial atoms, atomic clocks as "pendulums," atoms as "hydrogen-like" impurities.

Second, **the boundaries are pragmatic, not natural**. Nature does not respect department boundaries: a Rydberg atom in an ultracold gas is simultaneously an atomic, molecular, plasma, and quantum-information object. The treatise boundaries drawn here are statements about where the *authoritative treatment* lives — which domain owns the deepest account of each phenomenon — not claims that the phenomena themselves are separable.

## 11.2 Atomic physics and quantum mechanics (D20)

The relationship between D18 and D20 is the closest and most asymmetric in the corpus. Quantum mechanics (D20) owns the *formalism*: Hilbert space, operators, the Schrödinger and Heisenberg pictures, spin, identical particles, the scattering-theory apparatus, and the interpretational questions deferred to D25. Atomic physics is the discipline that *uses* that formalism to solve a specific, physically realized problem — the Coulomb many-body bound state — and it did so historically in the other direction: atomic spectra were the experimental pressure that forced quantum mechanics into existence (Levels A–B; src: [D18-B12], [D18-B21], [D18-B51], [D18-B52]).

The division of labor is clean at the level of objects. D20's canonical examples are deliberately minimal — the free particle, the particle in a box, the harmonic oscillator, the single-particle hydrogen atom as a *textbook illustration* of separation of variables and angular momentum. D18 takes the hydrogen atom seriously as a physical system: it computes the spectrum to parts in 10¹², treats the many-electron problem that D20 explicitly leaves aside, studies collisions between composite neutral objects, and connects every level to a measured frequency. The rule adopted by both treatises: **D20 states the formalism; D18 owns the atomic realization** (Level B; src: [D18-B29], [D18-B35]).

Three specific entanglements deserve note. (i) *Angular momentum*: the 3j/6j/Wigner–Eckart machinery of Part 4 §4.2 is presented in D20 as general theory and in D18 as the working tool of line-strength and term calculations — the treatise here assumes it rather than re-deriving it. (ii) *Scattering*: D20 owns the formal Lippmann–Schwinger/Born apparatus; D18 owns its application to electron–atom and atom–atom collisions, where the long-range Coulomb tail makes the "simple" scattering problem anything but (Part 4 §4.6, Part 7 §7.4). (iii) *Identical particles*: the Pauli principle is a QM axiom, but its *consequences* — the entire periodic table, Hund's rules, exchange splitting, Fermi statistics of atomic gases — are atomic physics content and are treated here (Parts 6–7). Conversely, foundational questions — what the wavefunction means, whether collapse is real — belong to D25 and are deliberately absent from this treatise.

The asymmetry has a practical consequence: D20 can be written without atomic physics beyond hydrogen, but D18 cannot be written without D20. This treatise therefore cites QM results by statement and number, and every place where atomic physics *tests* QM (Lamb shift, g−2, Bell-type tests with atoms, quantum simulation) is flagged as a boundary object in §11.9.

## 11.3 Atomic physics and molecular physics (D19)

The atom–molecule boundary is the cleanest physical boundary in this treatise, and it is defined by the **Born–Oppenheimer problem**: a molecule is a system in which two or more Coulomb centers are close enough that the electrons cannot be assigned to a single center, and the nuclear motion couples to the electronic state through nonadiabatic terms. Atomic physics ends where the single-center, single-nucleus problem ends.

The boundary objects are instructive. *Rydberg molecules* — a ground-state atom bound to a Rydberg atom by the Rydberg electron's giant polarizability — are molecules by binding but atomic by structure; they are treated in D18 for their Rydberg physics (Part 10 §10.3) with D19 owning the molecular-orbital description. *Excimers and exciplexes* formed from excited atoms are molecular systems even though every constituent is an atom. *Van der Waals interactions* between atoms are atomic-physics outputs (polarizabilities, C₆ coefficients computed from atomic structure) that become molecular-physics inputs: the same coefficient that D18 tabulates as an atomic property enters D19 as a bond-energy parameter. The *Franck–Condon principle* — vertical electronic transitions with frozen nuclei — is the doorway concept: it belongs to D19/D39, but its atomic version (photoexcitation of an atom producing no nuclear rearrangement because there are no nuclei to rearrange) is the null case that makes the molecular principle intelligible.

A subtler point concerns **what counts as "the atom" in a molecule**. The hyperfine structure of a nucleus embedded in a molecule (NMR chemical shifts, Mössbauer isomer shifts) is the same Fermi-contact physics as §7.2.2, perturbed by the molecular environment; the atomic contribution is computed by the methods of Part 10 §10.1 and the environmental correction by D19. This treatise therefore treats *free atoms and weakly bound atomic systems* (including van der Waals dimers at the threshold of binding), and explicitly cedes bound multi-center systems to D19 (Level B; src: [D18-B30], [D18-B32]).

## 11.4 Atomic physics and quantum field theory (D21)

This is the deepest theoretical relationship in the treatise, because atomic physics is where quantum field theory is *least* optional and *most* successful. The Lamb shift (Part 6 §6.6, Part 7 §7.2) is the historical proof: a discrepancy between Dirac theory and experiment that could only be resolved by the electron's self-energy and vacuum polarization — i.e., by QED (Level A; src: [D18-B21], [D18-B33]). Three distinct layers must be kept separate.

**Layer 1 — bound-state QED as computation.** For hydrogen and helium-like ions, the energy levels can be computed from the QED Lagrangian essentially exactly: self-energy, vacuum polarization, recoil, and nuclear-structure terms are evaluated as perturbative insertions on the Dirac–Coulomb solution, and the result agrees with experiment at the 10⁻¹²–10⁻¹⁵ level for the best cases (hydrogen Lamb shift ~10⁻³ relative; HCI fine structure better) (Level A/B; src: [D18-B33], [D18-B39]). This is "QED applied," not "QED formalism."

**Layer 2 — QED as formalism.** The machinery that produces those numbers — renormalization, the LSZ reduction, Feynman diagrams summed to all orders, the running coupling — is D21's subject. D18 uses its outputs (the Uehling potential, the self-energy operator) as effective interactions; it does not re-derive them. The boundary is explicit: Part 10 §10.1.4 gives bound-state QED at the level of *what is inserted into the atomic calculation*, with the field-theoretic derivation deferred.

**Layer 3 — QED as precision metrology.** Because atomic transition frequencies are the most precisely calculable *and* most precisely measurable quantities in physics, they invert the usual logic: instead of testing QED, atomic physics uses QED to *measure constants* — α from fine-structure intervals and g−2, the electron mass ratio, nuclear charge radii from isotope shifts. This makes atomic physics the primary *consumer* of QED's precision and the primary *producer* of the constants that D21's formalism needs as inputs (Level B; src: [D18-B46], [D18-B39]). The mutual dependence is the reason the Lamb shift belongs historically to both disciplines and authoritatively to this one: D18 owns the measured/calculated atomic levels; D21 owns the field theory that predicts them.

## 11.5 Atomic physics and AMO experimental physics (D44)

The theory–apparatus boundary is the most practically important in the corpus, because the same physical system is studied by both disciplines with different questions. **D44 owns the machine; D18 owns the atom in the machine.** The laser cooling and trapping apparatus (D44) exists to prepare, hold, and read out atomic states; atomic physics supplies the level structure, transition strengths, polarizabilities, and coherence properties that make the apparatus work. An optical lattice clock is the canonical shared object: D18 owns the clock *transition* (its frequency, its sensitivity to α and gravity, its systematic shifts from atomic structure), while D44 owns the clock *as an instrument* — the lattice, the interrogation scheme, the servo, the uncertainty budget of the apparatus (Level B; src: [D18-B44], [D18-B30]).

The division follows the Part 8 treatment: Part 8 §8.4 introduced traps and cooling as *concepts* needed to understand atomic spectroscopy; the full engineering — MOT dynamics, evaporative cooling, tweezer arrays, clock laser stabilization — is D44. Similarly, the full quantum-information formalism of trapped ions and Rydberg arrays (gate fidelities, error correction, algorithms) is D24/D44; D18 owns the atomic level structure, interactions (blockade, dipole–dipole), and coherence that those protocols exploit (Part 10 §10.3.5, §10.8). The same applies to strong-field physics: D18 owns the bound-state structure probed by rescattering electrons (Part 10 §10.4), while the laser-plasma and attosecond apparatus belongs to D15/D44.

A useful way to state the rule: **if the question is "what is the atom doing?" it is D18; if the question is "how do we make the atom do it and read the result?" it is D44** — with the caveat that the two questions are never fully separable in precision experiments, where the apparatus systematic is often the limiting factor on the atomic measurement (Level B; src: [D18-B44], [D18-B45]).

## 11.6 Atomic physics and plasma physics (D36)

The atom–plasma boundary is set by **density and temperature**, not by composition. An isolated atom has discrete levels; a plasma is an ionized ensemble whose constituents interact collectively. The bridge is the LTE framework of Part 7 §5: the Saha and Boltzmann distributions describe when an ensemble of atoms can still be treated as a collection of atoms with statistical populations, and the opacity formalism (Part 7 §7.5) describes when atomic line processes dominate the radiation transport (Level B; src: [D18-B31], [D18-B32]).

The boundary objects are sharp. *Pressure ionization* and *continuum lowering* mark where discrete atomic levels dissolve into the continuum as density rises — an atom stops being an atom when its outer electrons can no longer be assigned to bound states, and the transition is described by plasma physics (D36) using atomic inputs (ionization potentials, polarizabilities) computed by D18. *Autoionizing states* and *dielectronic recombination* sit exactly on the seam: they are atomic processes (Part 7 §7.1.3) whose rates are plasma diagnostics (D36). *Opacity* is atomic line physics (D18: line strengths, profiles) embedded in radiative-transfer theory (D36/D32). The atomic data that plasma models consume — energy levels, oscillator strengths, collision rates — are precisely the quantities this treatise has tabulated and computed (Parts 4–7); D36 owns the collective behavior, D18 owns the single-atom inputs (Level B; src: [D18-B40], [D18-B47]).

The astrophysical consequence is direct: stellar atmospheres are plasmas whose spectra are atomic spectra (Part 9 §9.3), and the atomic data infrastructure (NIST ASD, Kurucz-style line lists) is the shared resource. This treatise treats atoms in the low-density limit where the independent-atom approximation is controlled; the dense-plasma and strongly-coupled regimes are D36, and the stellar-atmosphere application is D32 (Level B).

## 11.7 Atomic physics and condensed matter (D26, D27)

The free-atom–solid-state boundary is marked by the **band formation** transition: when atoms are packed closely enough that their outer orbitals overlap, discrete levels broaden into bands and the atom loses its identity as a spectroscopic object. Below that density — impurities in insulators, donors in semiconductors, atoms in optical lattices at low filling — the atomic picture survives with perturbations (crystal fields, phonon coupling, hyperfine coupling to lattice nuclei); above it, band theory (D27) and many-body condensed-matter theory (D26) take over (Level B; src: [D18-B40]).

The shared physics is real and deep. *Hyperfine structure* is the same Fermi-contact interaction in a nucleus whether the atom is free or substitutional: NMR (Part 2 §2.B.7) is hyperfine spectroscopy of nuclei in molecules and solids, and the chemical shift is the atomic hyperfine interaction perturbed by the electronic environment — the environmental correction belongs to D19/D26, the atomic part to D18. *Mössbauer spectroscopy* is recoilless gamma emission from nuclei embedded in solids — nuclear physics probed through the atomic environment. *Impurity levels* in semiconductors are hydrogenic donors — literally the Coulomb problem of Part 6 with an effective mass and dielectric constant replacing m_e and ε₀, a mapping so exact that semiconductor physics textbooks derive donor binding energies from the hydrogenic formula (Level B; src: [D18-B29], [D18-B40]).

The *artificial atom* correspondence (§10.8) is the boundary object par excellence: quantum dots, superconducting qubits, and trapped ions all realize few-level quantum systems whose mathematics is atomic many-body theory, but whose physics is condensed matter or AMO engineering. This treatise claims the *formalism* (Slater determinants, exchange, correlation, few-body diagonalization) and explicitly cedes the *systems* to D26/D27/D30/D44. The unifying statement is that atomic physics supplies the *template* — the solvable few-body Coulomb problem — against which all engineered quantum systems are compared (Level B; src: [D18-B40], cross-ref D26/D27/D30).

## 11.8 Atomic physics and chemical physics (D39)

The spectroscopist–reaction-dynamicist boundary is the boundary between **structure and dynamics**. Chemical physics asks how atoms and molecules rearrange in collisions and reactions — potential-energy surfaces, transition states, reaction rates, photochemical pathways. Atomic physics asks what the energy levels are and how they are populated and probed. The shared territory is *collisional energy transfer*: the same cross sections that D18 computes for electron–atom and atom–atom scattering (Part 7 §7.4) become chemical-physics inputs for energy pooling, quenching, and sensitized fluorescence (Level B; src: [D18-B32]).

The cleanest boundary objects are *photoionization and photodissociation*: a photon ejects an electron from an atom (D18) or breaks a molecule into fragments (D39), and the distinction is precisely the Born–Oppenheimer one of §11.3. *Resonant energy transfer* (Förster mechanism, Part 7 §7.4.4) is atomic physics in mechanism (dipole–dipole coupling of transition moments) and chemical/biological physics in application (FRET in proteins → D38/D39). The *spectroscopy* that identifies reaction intermediates is shared method; the *dynamics* that produces them is D39. This treatise therefore owns atomic structure and the collision physics of isolated atoms, and cedes reaction dynamics, potential-energy surfaces, and photochemistry to D19/D39 (Level B; src: [D18-B30], [D18-B32]).

## 11.9 Secondary relationships

Several shorter relationships complete the map, each following the same formalism/physics/methods discipline.

**D15 (Modern & Quantum Optics):** D18 owns the atomic response to light — transition moments, polarizabilities, AC Stark shifts (Part 6 §6.5.3) — that laser physics exploits; D15 owns the laser itself, nonlinear optics, and strong-field regimes beyond the SFA level of §10.4. The boundary is the *source* of the field vs the *atom's response* to it.

**D22 (Particle Physics):** antihydrogen and exotic-atom spectroscopy are CPT tests whose *interpretation* (what a measured difference would imply for the Standard Model) is particle physics; the atomic spectroscopy itself is D18 (§10.2.3). Muonic and pionic atoms similarly straddle D18/D23.

**D23 (Nuclear Physics):** hyperfine and isotope shifts are nuclear-structure probes (§10.7); the nuclear moments, charge radii, and halo structure they reveal are nuclear physics. D18 owns the atomic measurement; D23 owns the nuclear interpretation.

**D24/D42 (Quantum Information / Computational Physics):** Rydberg simulators and artificial atoms (§10.8) are quantum-information platforms; the atomic level structure and interactions are D18, the algorithms and error correction are D24, the numerical many-body methods are D42.

**D31/D32 (Astrophysics / Stellar Physics):** atomic data (levels, oscillator strengths, collision rates) are the input to stellar-atmosphere and ISM models; D18 owns the data, D31/D32 own the astrophysical systems (§9.3). The Pickering–Fowler story (§2.B, [D18-B62]) is the historical prototype of this relationship.

**D50 (Emergent Physics):** Rydberg arrays and optical-lattice simulators (§10.3.5, §10.8.3) are quantum simulators of emergent many-body phenomena; the atomic platform is D18/D44, the emergent phenomena are D50/D26.

## 11.10 Synthesis: the comparative table and what is uniquely atomic

Table 11.1 condenses the relationships. Reading down the "owned" column reveals what atomic physics uniquely contributes to the corpus: **the exactly solvable many-body Coulomb problem, its spectrum to parts in 10¹², its response to every probe (light, fields, particles, gravity), and its role as the precision metrology substrate of fundamental physics**.

**Table 11.1 — Atomic physics's authoritative relationships to neighboring domains.**

| Neighbor | Shared | Owned by D18 | Owned by neighbor | Boundary object |
|---|---|---|---|---|
| D20 QM | Hilbert space, operators, angular momentum | Many-electron Coulomb bound states; atomic spectra; atom–atom collisions | Formalism; single-particle QM; scattering theory; interpretation (→D25) | Hydrogen as both QM example and atomic system |
| D19 Mol. Phys. | Born–Oppenheimer concept; van der Waals coefficients | Free atoms; atomic polarizabilities; Rydberg-atom physics | Multi-center bound systems; molecular orbitals; nonadiabatic dynamics | Rydberg molecules; excimers |
| D21 QFT/QED | Bound-state QED insertions; Uehling potential | Atomic levels computed with QED; Lamb shift as measured quantity; precision constants extraction | Renormalization; Feynman-diagram formalism; running couplings | Lamb shift (shared history, D18-owned data) |
| D44 AMO Exp. | Laser spectroscopy; traps; clocks | Atomic level structure; transition strengths; coherence; clock-transition physics | Apparatus; laser cooling engineering; clock as instrument; quantum-info protocols | Optical lattice clock (atom vs machine) |
| D36 Plasma | LTE/Saha; opacity; line broadening | Atomic levels, oscillator strengths, collision rates; low-density limit | Collective plasma behavior; dense/strongly-coupled regimes | Autoionizing states; dielectronic recombination; pressure ionization |
| D26/D27 Cond. Matter | Hyperfine contact interaction; hydrogenic impurity states | Free-atom hyperfine; hydrogenic donor formula; artificial-atom formalism | Bands; impurities in situ; device physics; many-body solid-state theory | Quantum dots; superconducting qubits; NMR/Mössbauer |
| D39 Chem. Phys. | Collisional energy transfer; FRET mechanism | Atomic structure; isolated-atom collisions; photoionization | Potential-energy surfaces; reaction dynamics; photochemistry | Resonant energy transfer; photodissociation vs photoionization |
| D22/D23/D24 | Spectroscopic precision; few-body methods | The atomic spectroscopy itself | Particle/nuclear interpretation; quantum-info architecture | Antihydrogen; muonic/pionic atoms; Rydberg simulators |

The table makes the corpus's boundary logic visible: **D18 sits at the center of a web of disciplines that either supply its formalism (D20), consume its outputs (D36, D31/D32), share its boundary objects (D19, D26, D39), or exploit its precision (D44, D21)**. No other domain has this many simultaneous relationships, which is why atomic physics functions as the corpus's precision anchor — the place where the most abstract formalism meets the most concrete measurement.

Figure 11.1 (described): **Domain-relation map for atomic physics.** A central node labeled "PHYS-D18 Atomic Physics" with eight spokes to neighboring domains arranged radially. Each spoke is labeled with the relationship type: "formalism supplied by" → D20 (Quantum Mechanics); "formalism supplied by / precision consumed by" → D21 (QFT/QED); "boundary: Born–Oppenheimer" → D19 (Molecular Physics); "machine vs atom" → D44 (AMO Experimental); "ensemble vs isolated" → D36 (Plasma); "free vs bound/condensed" → D26/D27 (Condensed Matter/Solid State); "structure vs dynamics" → D39 (Chemical Physics); "interpretation" → D22/D23/D24 (Particle/Nuclear/Quantum Information). The spoke thickness schematically indicates the strength of the coupling (thickest to D20, D21, D44). A surrounding dashed ellipse labeled "corpus boundary objects" encloses the shared systems: Lamb shift, optical clock, Rydberg molecule, muonic atom, quantum dot, autoionizing state — each annotated with its owning domain. The figure's point: atomic physics is defined less by its objects than by its position as the precision hub connecting formalism to measurement (Level B; src: [D18-B29], [D18-B40], [D18-B44]).

---

# PART 12 — OPEN PROBLEMS AND RESEARCH FRONTIERS

*(Part 12 documents what remains genuinely unresolved in atomic physics — not the routine work of computing better wavefunctions, but the questions whose answers would change physics. Each subsection follows the directive's protocol: state the problem precisely, establish what is known, identify the unresolved aspect, note competing explanations and experimental constraints, and classify the problem's epistemic status. The frontier items fall into three classes: (i) **precision anomalies** — discrepancies between theory and experiment that persist at the edge of calculability (proton radius, g−2); (ii) **frontier technologies** — systems being built to open new measurement regimes (nuclear clocks, antihydrogen, HCI clocks); and (iii) **search programs** — uses of atomic precision to probe physics beyond the Standard Model (α-variation, fifth forces, dark sector). A consistent theme: atomic physics's open problems are overwhelmingly *metrological* — the question is never "does the theory work?" but "is the discrepancy real, and what does it imply?" This is the signature of a mature, precision-limited discipline.)*

## 12.1 The proton radius puzzle and nuclear charge radii

**The problem.** Two independent determinations of the proton's charge radius disagree. Muonic hydrogen spectroscopy (CREMA/PSI; Part 10 §10.2.1) yields r_p = 0.84087(39) fm; electronic hydrogen spectroscopy and electron–proton scattering historically gave ≈0.8768(69) fm — a ~5–7σ discrepancy that became the "proton radius puzzle" (Level B; src: [D18-B46], [D18-B48]). The deuteron radius shows a parallel tension (the "deuteron radius puzzle"), and the alpha-particle charge radius from muonic helium shows related anomalies (Level D; src: [D18-B40]).

**Why it matters.** The proton radius is an input to every bound-state QED calculation in hydrogen, muonic atoms, and few-nucleon theory. A wrong r_p propagates into the extraction of α, the Rydberg constant, and tests of QED; conversely, the discrepancy itself could signal new physics — a new muon-specific interaction, a two-photon-exchange contribution missed in scattering analyses, or a breakdown of the effective-field-theory treatment of the proton's structure (Level D; src: [D18-B33], [D18-B48]).

**Status.** The puzzle is *substantially resolved in favor of the muonic value* but not fully closed. The decisive developments: (i) the PRad electron–proton scattering experiment (2019) measured r_p = 0.831(7) fm — consistent with the muonic value and inconsistent with the older scattering result, pointing to underestimated systematics in the earlier scattering analyses; (ii) improved electronic-hydrogen measurements (including the 1S–3S transition) moved toward the muonic value; (iii) CODATA 2022 adopted r_p = 0.84075(29) fm, dominated by the muonic determination (Level B/C; src: [D18-B46]). What remains open is *why* the older electronic and scattering values were wrong — whether the discrepancy was a chain of underestimated systematic errors or a real effect now absorbed — and whether the deuteron and alpha-particle puzzles have the same resolution. The muonic-deuterium measurement (r_d ≈ 2.12562(78) fm) deepened rather than resolved the few-nucleon puzzle, since it disagrees with electronic deuterium and with few-nucleon theory at the ~5σ level (Level D; src: [D18-B40], [D18-B48]).

**Research approaches.** Muonic-atom spectroscopy continues (CREMA, muonic He, Li, Be, B, C, N, O, Ca, Zr, Sn, Pb — now the most precise nuclear charge radii); electronic-hydrogen spectroscopy pushes to the 10 Hz level on optical transitions; few-nucleon effective field theory works to reconcile muonic and electronic few-body systems; and the "proton structure" program uses muonic atoms to map the Zemach and magnetic radii independently (Level B/D; src: [D18-B40], [D18-B46]). The worked example below quantifies the sensitivity that makes the puzzle possible.

## 12.2 The anomalous magnetic moment: electron g−2 and the muon g−2 tension

**The problem.** The electron's anomalous magnetic moment a_e = (g−2)/2 is the most precisely measured and most precisely calculated quantity in physics. QED predicts a_e to ~10 significant figures (self-energy, vacuum polarization, and hadronic/electroweak insertions), and the Penning-trap measurements (Harvard 2006/2008; Northwestern 2023) agree with the Standard-Model prediction at the sub-ppb level — the single most stringent test of QED and, by extension, of the entire renormalization program (Level A/B; src: [D18-B33], [D18-B48]).

The *muon* anomalous magnetic moment presents a different picture. The BNL E821 experiment (2001–2006) and the FNAL Muon g−2 experiment (2021–2025) measure a_μ in a storage ring, where the muon's larger mass makes it ~43,000 times more sensitive to virtual hadronic and beyond-Standard-Model contributions than the electron. The measured value exceeds the data-driven Standard-Model prediction by ~4–5σ — the famous muon g−2 tension — though the significance has been reduced by lattice-QCD calculations of the hadronic vacuum polarization (BMW 2020 and follow-ups) that favor a smaller discrepancy (Level B for the experimental precision; Level D for the interpretation; src: [D18-B48]).

**Why it matters.** A real a_μ discrepancy would be the strongest evidence for physics beyond the Standard Model at low energies — new particles in the ~100 GeV–TeV range contributing to the muon's magnetic moment. The electron g−2 agreement simultaneously constrains any such explanation: whatever new physics affects the muon must be suppressed for the electron, favoring mass-dependent (e.g., supersymmetric smuon–neutralino, leptoquark) explanations (Level D; src: [D18-B48]).

**Status and approaches.** The FNAL experiment completed its data-taking with a final result consistent with BNL; the theory side is contested between data-driven dispersive calculations of hadronic vacuum polarization (which give the larger tension) and lattice-QCD calculations (which reduce it). The resolution requires either a confirmed lattice-vs-dispersion discrepancy in HVP or new experimental inputs (e.g., improved e⁺e⁻→hadrons cross sections, the Muon g−2 Theory Initiative's ongoing work) (Level D; src: [D18-B48]). The atomic-physics connection is methodological: both a_e and a_μ are measured with the same Penning-trap/storage-ring magnetic-resonance techniques developed for atomic spectroscopy (Dehmelt, Ramsey; [D18-B27], [D18-B28]), and the bound-state-QED machinery of §10.1 is the computational ancestor of the SM prediction. The detailed particle-physics interpretation is deferred to D22.

## 12.3 The thorium-229 nuclear clock

**The problem.** The ²²⁹Th nucleus possesses a uniquely low-lying isomeric state — the 3/2⁺ first excited state at ≈8.4 eV above the 5/2⁺ ground state — the only known nuclear transition accessible by *optical* photons (UV, ~150 nm) rather than gamma rays. This makes it a candidate for a **nuclear clock**: a frequency standard whose reference transition is inside the nucleus, offering sensitivity to variations of fundamental constants (α, the strong force, quark masses) orders of magnitude beyond electronic atomic clocks, because nuclear transition frequencies depend on the strong interaction in ways electronic transitions do not (Level D for the clock concept; Level B for the level scheme; src: [D18-B48], cross-ref D23).

**Status.** For decades the isomer energy was known only to ~1 eV precision, preventing laser excitation. In 2024 the transition was directly laser-excited and its energy measured at ≈8.355(9) eV — a breakthrough reported in *Nature* — converting the nuclear clock from a decades-old proposal into a demonstrated excitation scheme (Level B for the 2024 demonstration; Level D for clock performance; src: [D18-B48]). The Thorium Nuclear Clock (nuClock) collaboration and others are now building the spectroscopy and lattice-trapping program.

**Why it matters and what is open.** A nuclear clock would probe α-variation with sensitivity ~10⁴–10⁵ times that of optical clocks (because the transition involves the strong force), test whether fundamental constants vary in time or space, and provide a compact secondary frequency standard. The open problems are experimental: the isomer's radiative lifetime is ~10⁴ s (making excitation and readout slow), the transition is extremely narrow but weak, and a lattice or trap that holds Th atoms without perturbing the nuclear transition must be developed. The atomic-physics content is the Th atom's electronic structure — the laser must address the nucleus through the electronic shell, and the electronic hyperfine/isotope-shift machinery of §10.7 provides the coupling and the readout (Level D; src: [D18-B48], cross-ref D44).

## 12.4 Antihydrogen and CPT tests

**The problem.** CPT symmetry — the combined charge-conjugation, parity, and time-reversal symmetry of local quantum field theory — is exact in the Standard Model and violated only by nonperturbative QCD effects far below experimental reach. Antihydrogen (H̄), the antimatter counterpart of hydrogen, offers the cleanest possible test: if CPT holds, the H̄ spectrum must equal the H spectrum *exactly*, because the same QED bound-state calculation applies to both (Level B for the prediction; Level D for current precision; src: [D18-B48], [D18-B30]).

**Status.** The ALPHA collaboration at CERN has trapped antihydrogen atoms and measured the 1S–2S transition at ~243 nm, finding agreement with hydrogen at the ~0.1% level (2016–2018); ASACUSA has measured the ground-state hyperfine splitting via a beam method; the BASE collaboration compares the antiproton and proton magnetic moments directly (agreement to ~0.5 ppb). The antihydrogen program is a precision atomic-spectroscopy program pointed at antimatter — the same laser-cooling, trapping, and frequency-comb techniques of Parts 8–9 applied to a system produced at a few atoms per second (Level D for precision values; src: [D18-B48], [D18-B44]).

**What is open.** The frontier is *precision*: the 1S–2S measurement must improve from ~0.1% toward the 10⁻⁶–10⁻⁹ level where CPT-violating new physics could appear; the hyperfine splitting (a direct CPT test complementary to the optical one) is being pursued; and the gravitational behavior of antimatter — does H̄ fall up? — remains experimentally open, with ALPHA-g having released first measurements consistent with ordinary gravity at limited precision (Level D; src: [D18-B48]). The atomic-physics content is the spectroscopy itself; the particle-physics interpretation of any discrepancy is D22. The experimental difficulty is instructive: antihydrogen atoms live ~1000 s in the best traps, are manipulated one at a time, and require production rates improved by orders of magnitude to reach the precision frontier — making this one of the most demanding precision experiments in physics (Level D).

## 12.5 Strongly correlated many-electron atoms and superheavy elements

**The problem.** The independent-particle and mean-field methods of Parts 6 and 10 §10.1 work beautifully for atoms with closed or nearly closed shells and for the lightest open-shell atoms, but fail qualitatively for systems with many near-degenerate open-shell configurations — the lanthanides, actinides, and superheavy elements. In these systems the "atomic structure" is not a single determinant plus corrections but a genuine many-body problem requiring explicit multideterminant treatments that neither MBPT nor single-reference CC supplies efficiently. The challenge is compounded at the heaviest elements, where relativistic effects are nonperturbative, electron correlation is strong, and the nucleus itself may be unstable or deformed (Level B; src: [D18-B38], [D18-B39]).

**Why it matters.** Superheavy elements (Z > 118, beyond oganesson) probe the limit of nuclear and electronic stability: the Dirac equation for a point nucleus predicts collapse at Zα → 1 (Z ~ 137), and the finite nuclear size is what makes Z = 120–126 atoms exist at all. Their chemistry — whether they behave like relativistic versions of their lighter homologs, whether the "island of stability" produces longer-lived isotopes — is an open experimental and theoretical frontier. The atomic-structure methods developed for these systems (multireference CI, Fock-space CC, density-matrix renormalization for atoms) push the boundary of what "solvable" means for a quantum many-body problem (Level B/D; src: [D18-B38], [D18-B39]).

**Status and approaches.** Experimentally, superheavy-element spectroscopy is at the single-atom, few-atom level: atoms are produced one at a time in fusion-evaporation reactions, live milliseconds to seconds, and must be detected by their decay chains rather than their spectra. Gas-phase spectroscopy of SHE has been demonstrated for a few species (e.g., the noble-gas-like behavior of oganesson probed via adsorption enthalpies), but optical spectroscopy remains at the frontier (Level D; src: [D18-B48]). Theoretically, the frontier is the *complete* treatment of strong correlation plus relativity plus QED in a single framework — a computational grand challenge that connects atomic physics to quantum chemistry (D39) and to the foundations of many-body theory (Level D). The atomic-physics content is the level structure and decay properties; the nuclear-structure underpinning is D23.

## 12.6 Tests of fundamental constants: α variation, fifth forces, dark-sector probes

**The problem.** Atomic physics is the most precise probe of whether the fundamental constants are truly constant. Three distinct search programs exploit this precision: (i) **temporal variation of α** — comparisons of atomic transition frequencies with different α-sensitivities (e.g., Dy/Cs ratios, Yb/Sr/Cs clock networks) constrain α̇/α at the ~10⁻¹⁸/yr level; the Oklo natural nuclear reactor constrains Δα/α ~ 10⁻⁷ over ~2 billion years (Level B/C; src: [D18-B44], [D18-B48]). (ii) **Fifth forces** — composition-dependent forces beyond the Standard Model are constrained by equivalence-principle tests (atom interferometry, δg/g ~ 10⁻¹²; Part 10 §10.6) and by isotope-shift anomalies that would reveal a new Yukawa interaction coupling to neutrons (Level B/D; src: [D18-B44], [D18-B31]). (iii) **Dark-sector probes** — ultralight dark matter (axion-like particles, dark photons) can couple to atomic transitions, producing oscillating or static frequency shifts; atomic clocks and magnetometers are among the most sensitive terrestrial detectors for dark matter in the ~10⁻¹⁵–10⁻¹⁸ eV mass range (Level D; src: [D18-B48], [D18-B44]).

**Why it matters.** These are not "atomic physics problems" in the conventional sense — they use atomic precision to answer questions about cosmology, particle physics, and gravity. But they are *atomic physics* in method: the signal is a shift in an atomic transition frequency, the noise is the atomic coherence time, and the interpretation requires the atomic-structure calculations of §10.1 to convert a frequency shift into a constraint on new physics. The frontier is the push toward 10⁻¹⁸–10⁻¹⁹ fractional frequency stability, where clock networks become dark-matter observatories and where the proton-radius and g−2 anomalies of §12.1–12.2 might find their explanation (Level D; src: [D18-B44], [D18-B48]).

**Status.** No confirmed variation of α or fifth-force signal exists; all current results are null constraints at ever-improving precision. The field is active and expanding, with optical-clock networks, atom interferometers, and nuclear clocks (§12.3) all contributing. The open problem is not whether the constants vary — current evidence says they do not at accessible precision — but whether the next order of magnitude of precision will reveal a signal or push the constraints into the regime where new physics must appear (Level B for null results; Level D for discovery potential).

## 12.7 Assessment of the frontier: what "open" means in atomic physics

The open problems of this treatise share a distinctive structure that distinguishes atomic physics from most of the corpus. In most domains, an open problem is a *theoretical* question — a derivation not yet done, a model not yet built. In atomic physics, the open problems are almost all *metrological*: the theory is known (QED, many-body methods), the measurement is possible in principle, and the question is whether the residual discrepancy is a real signal or an uncontrolled systematic. This is the signature of a discipline that has passed from "understanding" to "precision" — the same transition that Parts 8–10 documented historically.

The frontier is therefore defined by three axes: **precision** (how well can a frequency, a cross section, or a moment be measured?), **calculation** (how well can the corresponding theoretical value be computed?), and **interpretation** (what does a confirmed discrepancy imply?). The proton radius puzzle (§12.1) is a precision–calculation problem resolved by better experiment; the muon g−2 tension (§12.2) is a precision–interpretation problem contested between theory groups; the nuclear clock (§12.3) and antihydrogen (§12.4) are precision–technology problems; the strongly correlated atoms (§12.5) are calculation problems at the edge of feasibility; and the constant-variation searches (§12.6) are precision–discovery problems where the "discrepancy" would be the discovery itself.

What remains genuinely *theoretical* — a question about the atom that is not a question about measuring it better — is surprisingly little. The atomic structure problem is solved in principle for any atom (the Hamiltonian is known); the remaining challenge is computational. The conceptual foundations of quantum mechanics are D25's problem, not D18's. The genuinely atomic open questions are therefore: the complete treatment of strong correlation in heavy atoms, the spectroscopy of superheavy elements, the reconciliation of muonic and electronic few-body systems, and the use of atomic precision to answer questions that belong to every other domain. This is not a sign of exhaustion but of maturity — atomic physics has become the discipline that *tests* the others.

---

## Worked Example 12.1 — Extracting the proton radius from the muonic-hydrogen Lamb shift

**Given:** the CREMA/PSI measurements of the two hyperfine components of the muonic-hydrogen 2S–2P transitions: ν(2S F=1/2 → 2P F=2 3/2) = 49881.88(76) GHz and ν(2S F=0/1/2 → 2P F=1/2 3/2) = 54611.16(1.05) GHz; the theoretical decomposition of the muonic-hydrogen 2S–2P Lamb shift as ΔE_Lamb = 206.0668(25) − 5.2275(10)·r_p² meV, with r_p in fm (Level B; src: [D18-B48], CREMA/PSI publications). **Find:** (i) the finite-size contribution to the 2S level for r_p = 0.8409 fm; (ii) the sensitivity of the extracted radius to the transition-frequency uncertainty; (iii) the corresponding electronic-hydrogen finite-size shift for comparison.

**Step 1 — Finite-size shift for r_p = 0.8409 fm.** ΔE_FS = 5.2275 × (0.8409)² = 5.2275 × 0.7071 = **3.696 meV**. Check: this is ≈1.8% of the total Lamb shift (206.07 meV), consistent with the stated "finite size ~2% of Lamb shift" (Level B). In frequency units: Δν = ΔE/h = 3.696×10⁻³ eV / (4.1357×10⁻¹⁵ eV·s) = **8.94×10¹¹ Hz = 894 GHz** — the finite-size contribution is ~1.8% of the ~50 THz transition, a resolvable perturbation.

**Step 2 — Radius sensitivity to frequency uncertainty.** d(ΔE_FS)/dr_p = 2 × 5.2275 × r_p = 2 × 5.2275 × 0.8409 = 8.79 meV/fm. A frequency uncertainty of 76 MHz corresponds to an energy uncertainty δE = h·δν = 4.1357×10⁻¹⁵ eV·s × 76×10⁶ Hz = 3.14×10⁻⁷ eV = 0.314 µeV = 3.14×10⁻⁴ meV. Propagating: δr_p = δE/(dΔE/dr_p) = 3.14×10⁻⁴ / 8.79 = **3.6×10⁻⁵ fm**. (Check: the statistical contribution to the quoted r_p = 0.84087(39) fm uncertainty is 0.00039 fm; the naive propagation gives 0.000036 fm, meaning the dominant uncertainty is *theoretical* — the QED and hadronic corrections in the 206.0668(25) constant, not the frequency measurement. This is the characteristic feature of precision atomic physics: the experiment is easier than the calculation. ✓ Level B.)

**Step 3 — Electronic-hydrogen counterpart.** The finite-size shift scales as ΔE_FS ∝ m_r³ (reduced mass cubed; Part 10 §10.2.1). The reduced-mass ratio μ_μH/μ_H = 185.75/0.99946 ≈ 185.9, so the ratio of finite-size shifts is 185.9³ ≈ 6.42×10⁶. Electronic H 2S finite-size shift = 3.696 meV / 6.42×10⁶ = 5.76×10⁻¹⁰ eV = **0.576 neV ≈ 139 kHz**. (Independent check via the first-order formula ΔE = (2π/3)(e²/4πε₀)|ψ_2S(0)|²⟨r_p²⟩: |ψ_2S(0)|² = 1/(8πa₀³) = 2.69×10²⁹ m⁻³, ⟨r_p²⟩ = (0.8409e-15)² = 7.07×10⁻³¹ m², giving ΔE = 2.094 × 1.44×10⁻⁹ eV·m × 2.69×10²⁹ m⁻³ × 7.07×10⁻³¹ m² = 5.7×10⁻¹⁰ eV ✓.) The electronic shift is ~10⁴ times smaller in absolute terms and ~10⁷ times smaller relative to the Lamb shift — which is why the puzzle was invisible to electronic spectroscopy until the muonic measurement forced a re-examination (Level B; src: [D18-B46], [D18-B33]).

---

## SESSION CONTINUITY RECORD

```
INSTALLMENT:          PHYS-D18-Inst-09.md
PARTS COMPLETED THIS INSTALLMENT: Parts 11–12, complete
SECTIONS COMPLETED:   Part 11 §11.1–11.10 (comparative method;
                      D18 vs D20/D19/D21/D44/D36/D26-D27/D39;
                      secondary relations D15/D22/D23/D24/D42/
                      D31-D32/D50; synthesis Table 11.1);
                      Part 12 §12.1–12.7 (proton/deuteron radius
                      puzzle; electron & muon g−2; 229Th nuclear
                      clock; antihydrogen/CPT; strongly correlated
                      atoms & superheavy elements; α-variation/
                      fifth-force/dark-sector probes; frontier
                      assessment)
SECTIONS IN PROGRESS: none
REMAINING SECTIONS:   Parts 13–15 (see TOC_AND_ALLOCATION);
                      Part 13 Reference & Technical Archive is next
APPROXIMATE WORD COUNT: see wc -w output; cumulative updated in metadata
SOURCES CONSULTED:    [D18-B27] Nobel records; [D18-B28] Dehmelt;
                      [D18-B29] Foot 2005; [D18-B30] Foot & Foley 2016;
                      [D18-B31] Sobelman 1979; [D18-B32] Bransden &
                      Joachain 2003; [D18-B33] Bethe & Salpeter 1957;
                      [D18-B34] Gallagher 1994; [D18-B38] Cowan 1981;
                      [D18-B39] Lindgren & Morrison 1986; [D18-B40]
                      Drake 1996; [D18-B44] Foot/Fox/Holmgren 2020;
                      [D18-B46] CODATA 2022; [D18-B47] NIST ASD;
                      [D18-B48] PDG; [D18-B50]–[D18-B53] historical
                      scholarship; CREMA/PSI muonic-hydrogen
                      publications (Pohl 2010; Antognini 2013)
                      for worked-example data
EQUATIONS DOCUMENTED: finite-size shift ΔE_FS = (2/3)(Zα)⁴m_r³/n³
                      ·(r/λ̄_C)²·δ_l0; Lamb-shift decomposition
                      ΔE_Lamb = 206.0668(25) − 5.2275(10)·r_p² meV
                      (μH); sensitivity dΔE/dr_p = 2·5.2275·r_p
                      = 8.79 meV/fm; δr_p = h·δν/(dΔE/dr_p);
                      μH/eH finite-size ratio = (m_r ratio)³ =
                      6.42×10⁶; electronic H 2S finite-size shift
                      = 5.76×10⁻¹⁰ eV = 139 kHz; Table 11.1
                      comparative-relation matrix
NEW WORKED EXAMPLES:  12.1 muonic-hydrogen radius extraction
                      (finite-size shift 3.696 meV = 894 GHz for
                      r_p = 0.8409 fm; radius sensitivity
                      δr_p ≈ 3.6×10⁻⁵ fm statistical, dominated by
                      theory; electronic counterpart 0.576 neV =
                      139 kHz, ratio 6.42×10⁶)
NEW FIGURES:          Figure 11.1 — domain-relation map (D18 central
                      node, eight spokes to neighbors labeled by
                      relationship type, boundary objects in dashed
                      ellipse)
FLAGS/UNCERTAINTIES:  Proton radius puzzle substantially resolved
                      toward muonic value but deuteron/alpha-particle
                      puzzles persist (Level B/C); CODATA 2022
                      r_p = 0.84075(29) fm Level B; muon g−2 tension
                      ~4–5σ reduced by lattice HVP, status Level D;
                      electron g−2 SM agreement sub-ppb Level B;
                      229Th isomer energy ≈8.355 eV laser-excited
                      2024 (Level B demonstration / Level D clock
                      prospects); antihydrogen 1S–2S ~0.1% Level D;
                      α-variation/fifth-force/dark-sector null
                      constraints Level B, discovery potential Level D;
                      superheavy-element spectroscopy Level D;
                      Inst-09 length flag: ~7.4k w vs TOC's ~3.5k
                      estimate (Parts 11–12 given fuller treatment
                      consistent with Parts 9–10 depth; cumulative
                      projected ~66k, Inst-10 will complete 75k);
                      ALL carried flags from Inst-05/06/07/08 remain
                      open: Thomas–Fermi prefactor Level C; Slater
                      F_k vs Cowan F^k caveat; RT minimum Level B/C;
                      Kramers ν⁻³ Level B; Auger yields Level B;
                      LTE caveat; instrumentation Level B; Sr clock
                      Level B; antihydrogen Level D; nuclear clock
                      Level D; HCI magic-wavelength clocks Level D
NEXT INSTALLMENT:     PHYS-D18-Inst-10.md — Parts 13–15: Part 13
                      Reference & Technical Archive (glossary,
                      equation/symbol indices, constants tables,
                      spectroscopic notation, NIST ASD usage, level
                      tables, timeline, scientists, publications);
                      Part 14 Critical Scientific Synthesis;
                      Part 15 Research Bibliography & Source Archive
                      (formal annotated bibliography from
                      plan/BIBLIOGRAPHY.md with DOI/ISBN
                      verification; closes treatise at 75k target)
```
