---
title: "PHYSICS DOMAIN 20 — QUANTUM MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D20-quantum-mechanics/installments/PHYS-D20-Inst-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D20
department: "IV — Modern Physics and Relativity"
domain_number: 20
domain_title: Quantum Mechanics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "100,000"
actual_word_count: "~4,250 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 1 (multi-volume; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Linear algebra; complex numbers; differential equations;"
---
# PHYSICS DOMAIN 20 — QUANTUM MECHANICS

```
DOCUMENT ID:            PHYS-D20
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          20
DOMAIN TITLE:           Quantum Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000
ACTUAL WORD COUNT:      ~4,250 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 1 (multi-volume; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Linear algebra; complex numbers; differential equations;
                        elementary Fourier analysis; classical mechanics (D01);
                        Hamiltonian formalism (D02); special relativity basics (D16)
PRIMARY SUBJECTS:       Quantum mechanics formalism, Hilbert space, operators,
                        exactly solvable systems, scattering, relativistic wave equations
RELATED DOMAINS:        PHYS-D01–D03, PHYS-D16, PHYS-D18–D19, PHYS-D21–D26,
                        PHYS-D44, PHYS-D49
MATHEMATICAL REQUIREMENTS: Functional analysis (Hilbert space, spectral theorem),
                        linear algebra, complex analysis, distributions, group theory (intro)
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Planck 1900/01; Einstein 1905/1907; Bohr 1913; de Broglie 1924/25;
                        Heisenberg 1925; Born–Jordan 1926; Born–Heisenberg–Jordan 1926;
                        Schrödinger 1926; Born 1926; Dirac 1926/28/1930; von Neumann 1932
SECONDARY SOURCES:      Sakurai–Napolitano; Shankar; Griffiths; Cohen-Tannoudji;
                        Landau–Lifshitz; Merzbacher; Jammer; Kragh; Mehra–Rechenberg
KNOWN LIMITATIONS:      Installments 2–40 pending; Parts 2–15 incomplete;
                        interpretations deferred to PHYS-D25
NEXT INSTALLMENT:       PHYS-D20-Inst-02.md (Part 2 §2.4–2.4.4 continued + Part 3)
```

**Installment:** 01 · **Parts covered:** Part 1 (complete), Part 2 §2.1–2.3 complete + §2.4 partial (through von Neumann 1932; EPR/Bell debates deferred to Installment 02) · **Evidence classification:** Levels A–E marked where relevant.

---

# PART 1 — INTRODUCTION, SCOPE AND DEFINITION


![PHYS-D20 Quantum Mechanics: Infinite square well eigenfunctions](assets/plots/square_well.png) <!-- asset:PHYS-D20-square_well.png -->
## 1.1 Formal definition

**Quantum mechanics** is the fundamental physical theory that describes the states, dynamics, and measurement of nonrelativistic matter and radiation at scales where the action of the system is comparable to or smaller than Planck's constant, ℏ ≈ 1.054571817×10⁻³⁴ J·s. It supersedes classical mechanics (PHYS-D01) in the regime S ≲ ℏ and remains, to date, the most precisely verified theory in physics — predictions of quantum electrodynamics agree with experiment to better than one part in 10¹² in the most favorable cases.

The name is of modern coinage, with a two-stage etymology. *Quantum* comes from the Latin *quantus* ("how much, how great"), which entered physics through Max Planck's 1900 paper *Über das Gesetz der Energieverteilung im Normalspectrum*: facing the blackbody spectrum, Planck divided oscillator energies into finite parcels and named the indivisible unit a *quantum* of action-energy, *E = hν*. *Mechanics* (*Mechanik*, from the Greek *mēkhanē*, "device") was retained deliberately and is significant: quantum mechanics was conceived not as a theory of spectra or of light alone, but as a *mechanics* — a dynamical theory of motion, state, and change, intended to stand in the same relation to atomic physics as Newtonian mechanics stands to celestial mechanics. The compound term "quantum mechanics" (*Quantenmechanik*) crystallized in the title literature of 1925–1927 and was fixed by Dirac's *The Principles of Quantum Mechanics* (1930) [D20-B14].

Two features of the definition deserve emphasis. First, quantum mechanics is **nonrelativistic**: it treats space and time in the Galilean sense, with time as an external parameter rather than a coordinate on equal footing with space. Its relativistic extension is quantum field theory (PHYS-D21); its purely kinematical relativistic precursor — the Dirac equation for a single particle — is treated at boundary level here (Part 6). Second, it is **pre-measurement-theory**: the theory supplies the formal postulates (state, observable, evolution, measurement) as working axioms, while the interpretation of those postulates — what state-vector collapse means, whether the wavefunction represents a physical field or a catalog of knowledge — belongs to PHYS-D25. The Born rule, in particular, is *postulated* in nonrelativistic quantum mechanics; attempts to derive it are interpretational research, not part of the established formalism.

## 1.2 Objects of investigation

The discipline studies four classes of objects:

1. **States** — the complete specification of a quantum system. A state is not a point in phase space but a vector |ψ⟩ in an abstract Hilbert space (a complex vector space with an inner product, complete under its norm). Position-space wavefunctions ψ(x) = ⟨x|ψ⟩ and momentum-space amplitudes φ(p) = ⟨p|ψ⟩ are *representations* of the same abstract state in different bases.
2. **Observables** — measurable quantities (energy, position, momentum, angular momentum, spin). Each observable corresponds to a linear operator Â on Hilbert space, conventionally written with a hat; the possible outcomes of a measurement are the eigenvalues of Â.
3. **Transitions and dynamics** — how states evolve in time. Under a time-independent Hamiltonian Ĥ, evolution is unitary: |ψ(t)⟩ = exp(−iĤt/ℏ)|ψ(0)⟩, generated by the Schrödinger equation iℏ ∂ψ/∂t = Ĥψ.
4. **Measurements** — the interface between formalism and experiment, governed by the projection postulate: a measurement of observable Â yields an eigenvalue a with probability |⟨a|ψ⟩|² and leaves the system in the corresponding eigenstate |a⟩.

Composite systems require tensor-product Hilbert spaces H₁ ⊗ H₂, which is where entanglement — and ultimately quantum information (PHYS-D24) — enters.

Two structural features of these objects are worth stating now, because they generate most of the theory's content. First, states are defined only **up to a global phase**: |ψ⟩ and e^{iθ}|ψ⟩ represent the same physical state, since all probabilities |⟨a|ψ⟩|² are unchanged. *Relative* phases between components of a superposition, by contrast, are physically observable — they are what produce interference. Second, a generic state is a **superposition** of eigenstates of any given observable, so a system need not have a definite value of every observable simultaneously; it has definite values only for observables whose operators commute. These are not philosophical glosses but direct consequences of the linear structure that Part 4 develops rigorously.

## 1.3 Central questions

- **Why is energy quantized?** In bound systems, only discrete eigenvalues of Ĥ occur; the spectral theorem of self-adjoint operators explains discreteness and continuous spectra uniformly.
- **Why superposition?** Linear evolution on a vector space permits |ψ⟩ = c₁|ψ₁⟩ + c₂|ψ₂⟩; interference follows from the Born rule.
- **Why uncertainty?** Noncommuting observables [x̂,p̂] = iℏ cannot share eigenstates; the Robertson–Schrödinger inequality σ_A σ_B ≥ |⟨[Â,B̂]⟩|/2 is a theorem of the formalism, not a statement about clumsy apparatus (Part 3 supplement, Installment 32).
- **Why indistinguishability?** Identical particles are described by (anti)symmetrized states; the symmetrization postulate yields bosonic and fermionic statistics and the Pauli exclusion principle. Its *derivation* from deeper principles (relativistic causality + spin-statistics) is deferred to PHYS-D21/D25; here it is a postulate, flagged as such.
- **How does the classical world emerge?** The correspondence principle was historically a heuristic guide (Bohr's rule that quantum formulas approach classical ones at large quantum numbers); the actual mathematical bridge is Ehrenfest's theorem plus wave-packet analysis (Part 7). Naive "ℏ → 0" limits are pitfalls — the correct statement is that states localized on scales ≫ ℏ/typical momentum evolve classically.
- **How are many particles handled without second quantization?** Nonrelativistic N-body wavefunctions Ψ(x₁,…,x_N) on tensor-product Hilbert space suffice for bound-state and scattering problems; second quantization is required for particle creation/annihilation (→ PHYS-D21) and is the efficient language of condensed matter (→ PHYS-D26).
- **What is the status of the theory itself?** Level A within its domain — the most precisely confirmed theory ever constructed. Its open questions (measurement problem, interpretation, relativistic completion) are explicitly handed to PHYS-D21 and PHYS-D25 rather than silently resolved.

## 1.4 Scope boundaries

The boundary rulings (fixed in the plan) are as follows:

| Neighbor | Boundary ruling |
|---|---|
| PHYS-D18 Atomic Physics | D20 derives the hydrogen atom and central-field methods only; multi-electron structure, fine/hyperfine detail, atomic collisions → D18. |
| PHYS-D19 Molecular Physics | Born–Oppenheimer, vibrational/rotational molecular spectra → D19. |
| PHYS-D21 Quantum Field Theory | Second quantization, Fock space, canonical/path-integral QFT, renormalization, QED → D21. D20 supplies the single-particle Dirac equation, Klein–Gordon statement, and S-matrix *concept* only. |
| PHYS-D24 Quantum Information | Qubits, algorithms, error correction, metrology → D24; D20 supplies Hilbert-space, entanglement, and density-matrix formalism only. |
| PHYS-D25 Foundations | Measurement problem, Bell tests/analysis, decoherence, all interpretations → D25; D20 records EPR (1935) and Bell (1964) as historical facts and states postulates as working axioms. |
| PHYS-D26–D30 Condensed Matter | Band theory, superconductivity, topological phases → D26+; D20 covers identical-particle formalism and an introduction to second quantization only. |
| PHYS-D44 AMO Experiments | Precision AMO experiments (clocks, interferometry, cooling) → D44; D20 covers foundational QM experiments only. |
| PHYS-D49 Chaos | Quantum chaos → D26/D49. |

## 1.5 Why quantum mechanics is the template of modern physics

Quantum mechanics is the **first theory to abandon determinism at the fundamental level**: given a state, only probabilities of outcomes are determined. Yet it is maximally rigid mathematically — unitarity, linearity, and self-adjointness leave no free parameters. Every subsequent quantum theory (QFT, the Standard Model) inherits its skeleton: states in Hilbert (or Fock) space, observables as operators, unitary evolution, and a measurement rule. The path from classical mechanics to quantum mechanics is also the model for theory change in physics: a well-confirmed theory retains its domain while a successor claims the boundary. The same pattern will recur — general relativity extends rather than replaces classical mechanics in most regimes; QFT extends rather than replaces quantum mechanics for single-particle problems.

It is also worth stating plainly what quantum mechanics is *not*, to prevent the most common category errors: it is not a theory of waves *or* particles but of states from which both wave-like and particle-like phenomena emerge depending on the experimental arrangement (double-slit interference vs. photoelectric clicks); it is not a stochastic modification of classical mechanics (the interference terms have no classical analog); and it is not a theory about consciousness or observers — "measurement" is an operational term for any interaction that correlates a system with a macroscopic record, and its interpretation is deferred to PHYS-D25.

## 1.6 Branches and subdisciplines (per plan)

The fifteen-part architecture covers: foundations and history (Parts 1–2); fundamental concepts (Part 3); mathematical foundations — Hilbert space, operators, spectral theorem (Part 4); fundamental equations (Part 5); theoretical frameworks — Schrödinger, Heisenberg, interaction pictures, representations, relativistic boundary (Part 6); physical phenomena — exactly solvable systems, spin, identical particles, perturbation theory, scattering (Part 7); experiments (Part 8); applications (Part 9); advanced topics — symmetry/group theory, path integrals, density matrices, gauge invariance, WKB (Part 10); comparisons (Part 11); open problems (Part 12); reference archive (Part 13); synthesis (Part 14); bibliography (Part 15).

## 1.7 Contemporary relevance

Quantum mechanics is the operating system of modern technology: transistors and all semiconductor electronics (band theory, D26–D28), lasers and optical communications (D15), magnetic resonance imaging (NMR, D40), atomic clocks (timekeeping, D04/D44), superconducting devices (D29), and the entire quantum-technology pipeline now being built under PHYS-D24. Precision tests — electron g−2, Lamb shift, Bell tests — continue to probe the theory's edges.

The discipline also remains philosophically generative. The measurement problem, the interpretation of probability, and the tension between locality and entanglement (EPR 1935 → Bell 1964 → loophole-free tests 2015) are active research programs documented in PHYS-D25; the present treatise's obligation is to state the formalism correctly and flag, never silently adjudicate, these questions.

## 1.8 Notation conventions

Fixed for the entire treatise (plan §5):

- States: Dirac kets |ψ⟩, bras ⟨ψ|, inner product ⟨φ|ψ⟩; wavefunctions ψ(x) = ⟨x|ψ⟩, φ(p) = ⟨p|ψ⟩.
- Operators carry hats: Â; eigenvalue equation Â|a⟩ = a|a⟩; [Â,B̂] = ÂB̂ − B̂Â; {Â,B̂} anticommutator.
- Canonical relations: [x̂,p̂] = iℏ; [x̂_i,p̂_j] = iℏδ_ij; [L̂_i,L̂_j] = iℏε_ijkL̂_k; [Ŝ_i,Ŝ_j] = iℏε_ijkŜ_k.
- Evolution: |ψ(t)⟩ = e^{−iĤt/ℏ}|ψ(0)⟩; iℏ∂ψ/∂t = Ĥψ; Heisenberg picture dÂ/dt = (i/ℏ)[Ĥ,Â] + ∂Â/∂t.
- SI units throughout; ℏ = 1.054571817×10⁻³⁴ J·s and h = 2πℏ exact (CODATA 2022); m_e = 9.1093837015×10⁻³¹ kg; e = 1.602176634×10⁻¹⁹ C exact; c = 299792458 m/s exact; fine-structure constant α = e²/(4πε₀ℏc) ≈ 1/137.035999084.
- Spin: Pauli matrices σ_x, σ_y, σ_z; Ŝ = (ℏ/2)σ. ℏ is retained explicitly except at declared QFT previews.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT

## 2.1 The classical crisis: blackbody radiation and the failure of equipartition

By 1900, classical physics faced three quantitative failures, each pointing at the same missing ingredient.

**Blackbody radiation.** The spectrum of thermal radiation depends only on temperature T. Wien's displacement law (1896) correctly gave the peak frequency's shift with T, and his radiation formula fit short wavelengths; but Rayleigh–Jeans equipartition — each electromagnetic mode carries mean energy k_BT — fit long wavelengths while diverging as ν² at high frequency, the *ultraviolet catastrophe*. The stakes were precise: the disagreement was quantitative and experimentally resolved to a few percent across the spectrum, so this was a theory-selection problem with clean data. Planck's own program was conservative — he sought a thermodynamically consistent derivation of the radiation law, not a revolution.

**Specific heats.** Classical equipartition predicts constant molar heat capacity 3R for solids (Dulong–Petit, ~1840s) and continuous variation for gases — contradicted by low-temperature data. Diamond's heat capacity falls far below 3R below ~100 K; Einstein showed in 1907 that quantizing lattice vibrations in units hν freezes out high-frequency modes as T drops, reproducing the observed curve's shape (quantitatively, after Debye's 1912 refinement).

**Photoelectric effect.** Discovered by Hertz (1887) and studied by Lenard (1902): light ejects electrons from metals with a threshold *frequency* below which no emission occurs regardless of intensity; electron kinetic energy grows linearly with frequency, E_max = hν − φ, with φ a material constant. Wave theory predicts energy ∝ intensity and no threshold — the anomaly was unambiguous and had been measured for over a decade.

**Atomic stability.** Rutherford's nuclear atom (1911) placed electrons in orbit around a positive nucleus; classical electrodynamics predicts an orbiting charge radiates continuously and collapses in ~10⁻¹¹ s. Spectra showed sharp lines at definite frequencies — no classical mechanism could produce either stability or discreteness. Compton scattering (1923) later showed X-rays behave as particles in collisions, adding a third independent anomaly to the same list.

The four failures share a single signature: classical theory predicts continuous spectra, continuous energy exchange, and radiative collapse, while experiment shows discreteness, thresholds, and stability. The resolution — a discrete set of allowed states with transition energies hν between them — was first *guessed* piecemeal (Planck, Einstein, Bohr) and only in 1925–26 rederived as a theorem of a new mathematical structure. Historical scholarship on this episode is unusually rich; see Jammer [D20-B56], Kragh [D20-B58], Kuhn on Planck [D20-B60], Mehra & Rechenberg's six-volume archival history [D20-B59], and Beller on the matrix–wave debates [D20-B62].

## 2.2 Quantum hypothesis to matter waves (summary; full treatment Inst-02)

- **Planck 1900/01** — To fit the blackbody spectrum, Planck (reluctantly, and by his own later account only after trying classical routes) quantized oscillator energies in units E = hν, h = 6.62607015×10⁻³⁴ J·s exact (now defined via h and c). His radiation law was exact; his interpretation was deliberately conservative — he treated quantization as a property of matter oscillators exchanging energy with the field, not yet of radiation itself. *Ann. Phys.* 4 (1901) 553–569 [D20-B01]; see Kuhn's definitive study of the episode [D20-B60].
- **Einstein 1905** — In his annus mirabilis paper on the photoelectric effect, Einstein went further than Planck: light itself consists of localized quanta (photons) of energy hν and momentum hν/c, explaining both the threshold frequency and the instantaneous emission. This was a *particle* hypothesis for light — revolutionary in 1905 and largely ignored for years. Millikan's 1916 measurements verified h to ~0.5% and confirmed the linear law [D20-B02, B19]. Einstein's 1907 paper extended quantization to lattice vibrations, predicting heat-capacity freeze-out at low T [D20-B03]. The quanta hypothesis was not generally accepted until Compton scattering (1923) displayed light quanta in collision kinematics [D20-B21].
- **Bohr 1913** — Combined Rutherford's atom with Planck's quantum: postulated stationary states with angular momentum quantized as mvr = nℏ (n = 1,2,…); transitions between stationary states emit/absorb hν = |E_n − E_m|; and the **correspondence principle** demands that quantum formulas reduce to classical ones at large n. The model reproduced the Balmer/Rydberg series quantitatively (Rydberg constant ≈ 13.6 eV/hc) and predicted the then-unobserved Pickering-series lines. It is a *semi-classical precursor*, not quantum mechanics proper: orbits remain classical, quantization is imposed by fiat, and no wavefunction exists. Label Level C historical model — used here only as scaffolding. Franck–Hertz (1914) later provided direct experimental confirmation of discrete excitation energies: electrons lose fixed quanta in collisions with mercury atoms [D20-B20].
- **de Broglie 1924/25** — The decisive symmetry move: if light waves behave as particles, particles should behave as waves. de Broglie proposed every particle of momentum p carries wavelength λ = h/p — extending wave–particle duality to *matter* for the first time. His thesis *Recherches sur la nature des quanta*, defended in Paris in 1924 and published in *Annales de Physique* (10) 3 (1925) 22–128 [D20-B05], was received skeptically by Einstein initially but championed by him; it supplied the missing bridge between Bohr's quantization condition and a wave picture, since a standing matter wave around a Bohr orbit closes only for integer numbers of wavelengths — a geometric derivation of mvr = nℏ.

## 2.3 The annus mirabilis: matrix mechanics, wave mechanics, probability

- **Heisenberg, September 1925** — While suffering from hay fever on Heligoland, Heisenberg abandoned unobservable electron orbits entirely and recast mechanics in terms of *observable* quantities only — transition frequencies and intensities (spectral line data). Born–Jordan (1926) recognized that the multiplication law of these quantities was matrix multiplication; the resulting **matrix mechanics** gave quantized energy levels as eigenvalues of infinite matrices and made the correspondence principle a precise algebraic rule (take matrix elements in the classical limit). Born–Heisenberg–Jordan (the "Dreimännerarbeit," 1926) extended it to multiparticle systems and sketched field quantization [D20-B06–B08]. Heisenberg's accompanying uncertainty principle (1927) later made precise why simultaneous definite values of incompatible observables are impossible.
- **Schrödinger, January–June 1926** — Announced his wave equation in four papers in *Annalen der Physik* 385 (1926) 437–490, 489–527, 734–796, 809–834 [D20-B09]. The equation was derived by analogy with Hamilton–Jacobi theory and de Broglie's λ = h/p: a matter wave ψ must satisfy a wave equation whose eigenvalue problem reproduces Bohr's energy levels. Schrödinger then proved it was mathematically equivalent to matrix mechanics (*Z. Phys.* 38 (1926) 423–428) [D20-B10] — the two formulations were the same theory in different representations. Crucially, Schrödinger interpreted ψ as a *real matter wave*, a classical-like field whose intensity gave electron density — an interpretation he defended for years but which Born's scattering work undermined.
- **Born, June 1926** — In his analysis of electron scattering (*Z. Phys.* 37 (1926) 863–867) [D20-B11], Born proposed that |ψ|² gives the *probability density* of finding a particle, not a wave intensity. This is the **Born rule**: the link between the formalism and experiment. It is *postulated*, not derived — and it marks the decisive break with classical physics, since probabilities enter at the level of the fundamental law rather than as a measure of ignorance. The same paper introduced the first approximation method for scattering (the Born approximation, still standard in Part 7).
- **Davisson–Germer and G.P. Thomson, 1927** — Matter waves confirmed directly: Davisson and Germer scattered electrons from a nickel crystal and found Bragg-angle maxima at exactly the de Broglie wavelengths (*Phys. Rev.* 30 (1927) 705–740 [D20-B17]); G.P. Thomson independently passed electron beams through thin foils and obtained ring diffraction patterns (*Proc. R. Soc. A* 117 (1927) 600–604 [D20-B18]). Stern–Gerlach (1922) had already revealed space quantization of angular momentum — silver atoms split into exactly two beams in an inhomogeneous magnetic field, the first direct observation of spin-1/2 discreteness [D20-B16].

## 2.4 Axiomatization and early formalization

- **Dirac transformation theory (1926–27)** — Dirac's *Proc. R. Soc. A* 109 (1926) 642–653 introduced the bra-ket formalism: states as abstract vectors |ψ⟩, their duals ⟨ψ|, inner products ⟨φ|ψ⟩, and operators acting between representations. His central theorem showed all representations — position, momentum, energy — are unitarily equivalent views of one abstract theory; this is the mathematical content of the matrix–wave equivalence. Earlier, Dirac's 1925 "q-number" paper had shown quantum variables obey noncommutative algebra, anticipating the canonical commutation relations [x̂,p̂] = iℏ. His *Principles of Quantum Mechanics* (1930, with many later editions) [D20-B14] gave the canonical axiomatic presentation still used today.
- **Relativistic equations** — The Klein–Gordon equation (1926) relativized the Schrödinger equation but suffered negative probabilities and negative energies in its single-particle reading; Dirac's 1928 equation (*Proc. R. Soc. A* 117, 610–624; 118, 351–361 [D20-B13]) cured both by introducing four-component spinors — and in doing so *predicted* electron spin and the correct magnetic moment. Its remaining negative-energy solutions led to hole theory and ultimately to second quantization; the single-particle Dirac equation is treated at statement level in Part 6, with the field-theoretic completion flagged → PHYS-D21.
- **von Neumann, 1932** — *Mathematische Grundlagen der Quantenmechanik* placed the theory on rigorous Hilbert-space footing: states as rays (one-dimensional subspaces) in Hilbert space; observables as self-adjoint operators, whose spectra are the possible measurement outcomes; evolution as a strongly continuous one-parameter unitary group generated by Ĥ; and measurement as projection-valued measures. The book also contains the famous Chapter V analysis of the measurement problem, concluding that within the formalism no fully satisfactory account exists — a judgment history has largely vindicated, and the issue is owned by PHYS-D25 [D20-B15]. Von Neumann's formulation, not the original matrix or wave mechanics, is the framework this treatise adopts.

- **Pauli, Jordan, Dirac** — the algebraic machinery: Pauli's exclusion principle (1925) stated that no two electrons share all quantum numbers; Pauli's 1927 spin matrices gave the two-component representation of spin-1/2; Jordan and Dirac developed transformation theory (1926/27) generalizing the matrix–wave equivalence to arbitrary canonical transformations.

**Boundary of this installment:** the EPR paradox (1935), Bohr's reply, Bell (1964), second quantization's emergence, and modern precision tests are covered in Installment 02 (§2.4.2–2.4.4) per the plan; interpretation debates are documented but not adjudicated anywhere in this treatise (→ PHYS-D25).

## 2.5 Worked example: de Broglie wavelength of an electron

**Problem.** Find the de Broglie wavelength of an electron accelerated from rest through 100 V; compare with atomic dimensions.

**Given:** electron charge e = 1.602176634×10⁻¹⁹ C (exact); m_e = 9.1093837015×10⁻³¹ kg; 1 eV = e joules.

**Solution.** Kinetic energy K = eV = 100 × 1.602176634×10⁻¹⁹ J = 1.602176634×10⁻¹⁷ J. Nonrelativistic check: K/m_ec² ≈ 2×10⁻⁴ ≪ 1 — valid.

Nonrelativistic momentum: p = √(2m_eK) = √(2 × 9.1093837015×10⁻³¹ × 1.602176634×10⁻¹⁷) = √(2.918×10⁻⁴⁷) ≈ 5.40×10⁻²⁴ kg·m/s.

Wavelength: λ = h/p = 6.62607015×10⁻³⁴ / 5.40×10⁻²⁴ ≈ 1.23×10⁻¹⁰ m ≈ 0.123 nm.

**Interpretation.** This is comparable to atomic spacings in crystals (~0.2–0.5 nm) — precisely why electron diffraction by crystals (Davisson–Germer, G.P. Thomson) works, and why the Bohr radius a₀ ≈ 0.0529 nm sets the scale for atomic wavefunctions. The result confirms Level A evidence for matter waves.

**Worked example (preview, full treatment Installment 15):** the infinite square well of width L has energies E_n = n²π²ℏ²/(2mL²), n = 1,2,… — the first quantitative result of quantization in a solvable model, derived in Part 7.

## 2.6 Figure: the quantum genesis timeline

**Figure 2.1 — Timeline of quantum mechanics, 1900–1935.** A horizontal axis from 1900 to 1940 with marked events: Planck's radiation law (1900/01); Einstein's light quanta (1905) and specific heat (1907); Rutherford atom (1911); Bohr model (1913); Franck–Hertz (1914); Millikan photoelectric verification (1916); Compton effect (1923); de Broglie thesis (1924); Heisenberg matrix mechanics (1925); Pauli exclusion (1925); Born–Jordan, BHJ papers, Schrödinger wave mechanics, Born probability rule (1926); Dirac transformation theory and relativistic equation (1926/28); Stern–Gerlach result published (1922, placed chronologically); Davisson–Germer and G.P. Thomson electron diffraction (1927); von Neumann axioms (1932); EPR (1935); Bell (1964, arrow to D25). Color bands mark the three formulations — quantum hypothesis (1900–1913), old quantum theory (1913–1925), and quantum mechanics proper (1925–1935).

---

*Installment 1 ends. Installment 2 continues Part 2 §2.4.2–2.4.4 (EPR/Bell statement, second quantization preview, modern era) and completes Part 3 (Fundamental Concepts and Terminology).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        20 — Quantum Mechanics
CURRENT DOCUMENT ID:   PHYS-D20
CURRENT PART:          2 (historical development, through §2.4.1 / 1932)
CURRENT CHAPTER:       Ch. 1–2 (Parts 1–2)
COMPLETED SECTIONS:    Blueprint; D20 reconnaissance; TOC/allocation (40 installments);
                       bibliography (63 entries, all verified real);
                       Part 1 complete (formal definition, etymology, objects,
                       central questions, scope boundaries, template role,
                       branches, relevance, notation); Part 2 §§2.1–2.4
                       (through von Neumann 1932; EPR/Bell/modern → Inst-02)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 2 §2.4.2–2.4.4; Parts 3–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~4,250 of 100,000 target (~4.3%)
SOURCES CONSULTED:     Plan/TOC/bibliography files; D01 exemplar; MASTER_DIRECTIVE §5–7;
                       Tier-1 primary papers as cited; Tier-4 histories (Jammer,
                       Kragh, Mehra–Rechenberg, Kuhn, Pais, Beller)
EQUATIONS DOCUMENTED:  E = hν (Planck); λ = h/p (de Broglie); ħ notation fixed;
                       canonical commutation relations previewed; Schrödinger
                       equation stated (iℏ∂ψ/∂t = Ĥψ); infinite well energies previewed
WORKED EXAMPLES:       de Broglie wavelength of 100 eV electron (λ ≈ 0.123 nm)
FIGURES:               Fig 2.1 timeline of quantum genesis (described, to be rendered)
IMPORTANT CONCEPTS ESTABLISHED: Hilbert space state |ψ⟩; observables as
                       self-adjoint operators; Born rule (postulated, not derived);
                       Bohr model = semi-classical precursor (Level C), not QM;
                       collapse = formal rule only, interpretation → D25;
                       symmetrization postulate; correspondence principle = heuristic
                       (Ehrenfest theorem is the real bridge)
CROSS-REFERENCES CREATED: PHYS-D01/D02/D03, PHYS-D04, PHYS-D15, PHYS-D16, PHYS-D18,
                       PHYS-D19, PHYS-D21–D26, PHYS-D29, PHYS-D40, PHYS-D42, PHYS-D44,
                       PHYS-D49
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: Part 2 compressed vs TOC plan — Inst-02 must
                       expand §2.2–2.3 at full TOC depth (Einstein quanta detail,
                       Bohr correspondence, de Broglie thesis, matrix/wave
                       equivalence detail, Dirac transformation theory, EPR/Bell
                       statement, second quantization emergence, modern era)
EXACT NEXT GENERATION TASK: Write PHYS-D20-Inst-02.md — Part 2 §2.4.2–2.4.4
                       (EPR 1935, Bohr reply, Bell 1964 statement, second
                       quantization→QFT preview, modern precision era, historical
                       controversies/myths per RECON §10) then Part 3
                       (Fundamental Concepts and Terminology, §3.1–3.6).
```
