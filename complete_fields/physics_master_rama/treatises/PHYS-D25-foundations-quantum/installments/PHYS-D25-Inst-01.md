---
title: "PHYSICS DOMAIN 25 — FOUNDATIONS OF QUANTUM THEORY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D25-foundations-quantum/installments/PHYS-D25-Inst-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D25
department: "V — Quantum and Fundamental Physics"
domain_number: 25
domain_title: Foundations of Quantum Theory
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
target_words_this_installment: "7,600"
actual_word_count: "6,768 (this installment; verified via wc -w 2026-11-24;"
---
# PHYSICS DOMAIN 25 — FOUNDATIONS OF QUANTUM THEORY

```
DOCUMENT ID:            PHYS-D25
DEPARTMENT:             V — Quantum and Fundamental Physics
DOMAIN NUMBER:          25
DOMAIN TITLE:           Foundations of Quantum Theory
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
TARGET WORDS (THIS INSTALLMENT): 7,600
ACTUAL WORD COUNT:      6,768 (this installment; verified via wc -w 2026-11-24;
                        cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 1 of 10 (see continuity record)
ACADEMIC LEVEL:         Postgraduate / research-level monograph
PREREQUISITE KNOWLEDGE: Hilbert-space QM formalism (PHYS-D20), density operators,
                        tensor products, basic probability theory (Kolmogorov axioms),
                        classical mechanics (PHYS-D01)
PRIMARY SUBJECTS:       Quantum interpretations, measurement problem, Bell-type
                        theorems, historical development of QM foundations
RELATED DOMAINS:        PHYS-D03, PHYS-D05, PHYS-D15, PHYS-D20, PHYS-D21, PHYS-D24,
                        PHYS-D26, PHYS-D41, PHYS-D42, PHYS-D46, PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: Hilbert spaces, operators, spectral theory (basic),
                        probability theory, tensor products, functional analysis (intro)
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Planck 1901; Bohr 1913/1928; de Broglie 1925; Born 1926;
                        Heisenberg 1925/1927; Schrödinger 1926/1935; Dirac 1930;
                        von Neumann 1932; EPR 1935; Bell 1964/1966; Bohm 1952;
                        Everett 1957; CHSH 1969
SECONDARY SOURCES:      Bell 1987; Peres 1993; Ballentine 1970/2015; Schlosshauer 2007;
                        Norsen 2017; Jammer 1974; Cushing 1994; Beller 1999;
                        Howard 2004; SEP entries; Mehra–Rechenberg 1982
KNOWN LIMITATIONS:      Installments 2–10 pending; Parts 3–15 incomplete; Part 2
                        §2.7 onward pending
NEXT INSTALLMENT:       PHYS-D25-Inst-02.md (Part 2 §§2.7–2.13: experimental era,
                        interpretive diversification, contextuality line, 2000s–2020s,
                        controversies, historiography)
```

**Installment:** 01 · **Parts covered:** Part 1 (complete), Part 2 §§2.1–2.6 (1900–1927 quantum revolution; 1927 turning point; 1930–32 axiomatization; 1935 annus mirabilis; 1935–1950 consolidation; 1950s–60s re-emergence) · **Evidence classification:** Levels A–E marked inline per STANDARDS_ADDENDUM S2.

---

# PART 1 — INTRODUCTION, SCOPE AND DEFINITION


![PHYS-D25 Foundations of Quantum Theory: Double-slit intensity λ=550 nm, d=50 µm](assets/plots/which_way.png) <!-- asset:PHYS-D25-which_way.png -->
## 1.1 What "foundations of quantum theory" denotes

*Foundations* — from the Latin *fundus*, the bottom or base — denotes the questions about a theory that are logically prior to, or structurally independent of, its routine application: what its formalism claims to represent, what its central principles entail, what is genuinely understood versus merely calculable, and which of its interpretive superstructures are forced by the mathematics and which are optional. The etymology is apt: a foundation can be inspected, and when inspected it is found to be load-bearing in ways that are not always obvious from the floor above.

The discipline we call **foundations of quantum theory** (FQT) is, precisely, the study of the meaning, structure, and limits of quantum mechanics as a physical theory. It begins where the calculational formalism ends. Domain PHYS-D20 supplies the Hilbert-space machinery — state vectors, operators, unitary evolution, the Born rule as a working postulate — and treats it as a tool; D25 asks what the tool is doing, whether the postulates are the right postulates, and what the experiments actually establish.

Three terms in the name require untangling, because the historical literature uses them loosely:

- **Quantum** — from *quantus*, "how much." Planck introduced the word for the indivisible parcel of action *h* = 6.62607015×10⁻³⁴ J·s in 1900 [D25-B01]; the modern usage extends to all of quantum theory and its relativistic offspring.
- **Theory** — in physics, a theory is a mathematically specified framework with a specified domain of validity and a specified set of predictions. Quantum theory's domain: systems whose action scale is comparable to or below ℏ ≈ 1.054571817×10⁻³⁴ J·s (CODATA 2022 exact; [D25-B65]).
- **Interpretation** — an interpretive framework (or *interpretation*) is a specification of what the formalism's elements refer to in the world: whether |ψ⟩ is a physical field, a catalog of knowledge, or a branch label; whether the state vector collapses or merely appears to; whether measurement is primitive or emergent. An interpretation adds no new equations; it adds an ontology. This is the central object of study of the present treatise.

The phrase "foundations" also carries a second, methodological meaning: the foundational theorems themselves — Bell's theorem, the Kochen–Specker theorem, Gleason's theorem, the PBR theorem, the no-signaling theorem — are rigorous *results about* the formalism, proved from its axioms plus explicit locality or noncontextuality assumptions. These are not interpretations; they are theorems. Separating theorem from interpretation is the single most important discipline of this treatise.

## 1.2 Objects of study

FQT studies six interlocking objects:

1. **The formalism's structure.** Hilbert-space axiomatization (von Neumann 1932), the tensor-product structure of composite systems, the spectral theory of observables, POVMs, and the probabilistic content of the Born rule. The mathematical skeleton is treated in D03/D20; here we study which structural features are essential to the physical interpretation and which are conventional.
2. **Measurement.** The measurement problem in its three standard guises — the problem of outcomes, the preferred-basis problem, and the ontological status of the state — together with the physical process models that attempt to dissolve or solve them (decoherence, collapse models, pilot-wave trajectories). Measurement theory as *operational statistics* belongs to D20/D24; measurement as a *problem of physical ontology* belongs here.
3. **Nonlocality and contextuality.** Bell-type correlations, the theorems that constrain classical models (Bell 1964; CHSH 1969; Kochen–Specker 1967; Leggett-type inequalities), and the experimental program that tests them (Part 8). The boundary with D24 is precise: D24 uses entanglement as a resource for information processing; D25 studies entanglement as evidence about the structure of physical reality.
4. **Emergence.** How classicality — definite outcomes, objective properties, classical probability — emerges (or is claimed to emerge) from quantum dynamics, via decoherence, einselection, quantum Darwinism, or objective collapse.
5. **Interpretive frameworks.** Copenhagen, statistical/ensemble, consistent histories, many-worlds, de Broglie–Bohm pilot-wave, objective collapse (GRW/CSL), QBism, relational QM, superdeterminism, modal and other proposals. Their comparative evaluation is the spine of Part 6.
6. **The quantum–classical boundary and the quantum–gravity interface.** Where quantum mechanics stops being sufficient (relativistic domains → D21/D46), and what foundational questions survive into quantum gravity (problem of time; preview only — formal treatment in D46).

## 1.3 Central questions

The discipline is organized around a small set of questions that have remained live for nearly a century:

- **What does the wavefunction represent?** A physical field (ψ-ontic), a state of knowledge (ψ-epistemic), or neither? The PBR theorem (2012) sharply constrains the ψ-epistemic option [D25-B41].
- **Is there a measurement problem?** If the Schrödinger equation is universally valid, why do we observe single definite outcomes? Three distinct problems are conflated under this name; each has a different status across interpretations (Part 6.12).
- **What do Bell tests prove?** That no *local hidden-variable* model reproduces quantum predictions — under the assumptions of measurement independence and the specific locality notion. What they do *not* prove, absent additional assumptions, is that "spooky action at a distance" exists in any naive sense. Precision here is the discipline's central craft.
- **Which interpretation, if any, is correct?** Honest answer as of the 2026 cutoff: no experiment distinguishes the major interpretations; the choice is underdetermined by evidence at present (Level C assessment; see Part 12). Some interpretations make different predictions in principle (collapse models, superdeterminism); most differ only in ontology.
- **Can classicality be derived?** Decoherence explains the *appearance* of collapse for most practical purposes; whether it explains it *completely* is contested — the preferred-basis problem and the ontological question remain.

## 1.4 Boundaries of the discipline

FQT must be demarcated from its neighbors with unusual care, because the same equations serve many purposes:

| Neighbor domain | Boundary ruling |
|---|---|
| PHYS-D20 Quantum Mechanics | D20 owns the *formalism*: postulates, exactly solvable systems, scattering, identical particles. D25 owns the *meaning*: interpretation, measurement problem, theorems about the formalism, historical-interpretive development. All formal results are cited, not re-derived. |
| PHYS-D24 Quantum Information Physics | Entanglement/nonlocality *as resources* (gates, algorithms, QKD, metrology engineering) → D24. Entanglement/nonlocality *as evidence about nature* (Bell tests, contextuality, no-go theorems constraining ontologies) → D25 authoritative. |
| PHYS-D05 Foundations & Philosophy | General philosophy of science — realism taxonomy, underdetermination, demarcation — → D05. Quantum-specific interpretations and the measurement problem → D25; D05 cites D25 for quantum cases. |
| PHYS-D46 Quantum Gravity | Problem of time, semiclassical gravity, interpretations in QFT → D46. D25 gives a foundations-level preview only. |
| PHYS-D21 Quantum Field Theory | Haag–Kastler algebraic formulation, QFT measurement theory → D21; interpretive consequences noted, not developed. |
| PHYS-D49 Nonlinear Dynamics & Chaos | Classical chaos → D49; quantum signatures of chaos → D26/D30; D25 notes only the foundations angle. |
| PHYS-D41 Experimental Physics | Generic apparatus/metrology → D41; foundations experiments (Bell tests, contextuality tests, collapse-model bounds) documented in Part 8 at the physics level. |
| PHYS-D15 Modern & Quantum Optics | Laser/cavity-QED technologies → D15; optics-based Bell and contextuality experiments documented here as foundations experiments. |

## 1.5 Why foundations matters

Two honest answers, at different strengths.

**As physics, not just philosophy.** The foundational questions are empirically tractable in principle. Objective collapse models make different physical predictions from unitary QM — spontaneous localization produces testable heating, decoherence-like loss of interference at large mass scales — and are now bounded by matter-wave interferometry and precision measurements to within orders of magnitude of their proposed parameter ranges (Part 8.9; Level B for the bounds, Level D for the models). Superdeterminism makes different statistical predictions about measurement independence, tested (and so far consistent with quantum mechanics) by cosmic Bell tests using quasar light emitted billions of years ago (Level C). Contextuality is not merely interpretive: it is a *resource* for quantum computational advantage, with theorems connecting contextuality to magic-state distillation (Howard et al. 2014, cited at Part 9; boundary with D24). The measurement problem, in its modern form, generates the experimental program of macroscopic superposition tests. Foundations is therefore not a museum of old debates; it is the research program that determines which parts of quantum theory are forced by evidence and which are conventional.

**As clarificatory infrastructure.** The interpretive frameworks differ in what they take as primitive, and this difference propagates into how one formulates problems at the quantum-classical and quantum-gravity boundaries. Whether the wavefunction is ontic or epistemic changes what one expects from a quantum theory of gravity; whether collapse is real changes what counts as an open system. D46 inherits these questions unresolved.

**What does not follow.** Quantum technologies do not, in practice, require choosing an interpretation: device-independent QKD needs only Bell-violation statistics; quantum error correction needs only the formalism. The claim that "interpretations matter for engineering" is mostly false and is addressed honestly in Part 9.5.

## 1.6 Structure of the treatise; epistemic conventions

The treatise follows the corpus-wide 15-part architecture, specialized to this domain:

- **Part 1** (this installment): scope, definitions, boundaries, questions.
- **Part 2:** the complete historical development 1900–2020s — the quantum revolution, the interpretation debates, the experimental program, and the historiography of the field.
- **Part 3:** concepts and terminology — ontology/epistemology taxonomy, state-vector readings, measurement, complementarity, uncertainty, entanglement, nonlocality, contextuality, decoherence, collapse, interpretations taxonomy.
- **Part 4:** mathematical foundations — probability foundations, Gleason, Bell-inequality derivations, decoherence mathematics, collapse-model stochastic equations, interpretation formalisms.
- **Part 5:** fundamental laws/principles/equations — Born rule, uncertainty catalog, Bell/contextuality inequalities, master equations, collapse bounds, no-signaling.
- **Part 6:** theoretical frameworks — the interpretive landscape, one section per interpretation plus comparative matrix.
- **Part 7:** phenomena — entanglement, decoherence mechanism, pointer states, Darwinism, measurement dynamics, Leggett–Garg, weak values, contextuality, delayed choice, Cheshire cat, Wigner's friend, emergence of classicality.
- **Part 8:** experimental foundations — Bell tests, loopholes, contextuality/Leggett–Garg/weak-measurement/delayed-choice/Cheshire-cat/Wigner-friend experiments, collapse bounds, decoherence experiments, method issues.
- **Parts 9–10:** applications (honest demarcation of where foundations matters technologically) and advanced topics (ontological models, causal structures, network nonlocality, higher-dimensional contextuality, Wigner's-friend family, Darwinism theory, collapse frontiers, interpretive comparisons, Bell tests in new regimes, open mathematical problems).
- **Parts 11–15:** comparative analysis, open problems, reference archive, critical synthesis, bibliography.

**Epistemic conventions.** Every significant claim carries (i) a Level A–E tag and (ii) a source class per S2: A = established law / highly confirmed finding; B = strongly supported theory/model with extensive experimental evidence; C = well-supported model with known limitations or restricted domain; D = active research hypothesis with partial evidence; E = speculative proposal/conjecture/unverified interpretation. Interpretive claims are tagged additionally by whether they are *empirically distinguished* (rare — essentially only collapse models and superdeterminism make distinct predictions in principle) or *empirically equivalent* (most interpretations reproduce identical statistics by construction). Citations use `[D25-Bnn]` keys defined in `plan/BIBLIOGRAPHY.md`.

### 1.6.1 The interpretive landscape at a glance

**Figure 1 (conceptual map, described).** A two-axis map of interpretive frameworks: horizontal axis = what the wavefunction is (physical field / epistemic state / neither — branch index), vertical axis = what happens at measurement (primitive collapse / emergent via decoherence / no collapse — branching / hidden trajectories). Positioning: Copenhagen cluster upper-center (state = epistemic-leaning, collapse primitive); statistical/ensemble interpretations upper-left-center; consistent histories and decoherence-based many-worlds center; pilot-wave lower-left (field-like ontology + deterministic trajectories); objective collapse upper-center-right (real stochastic collapse); QBism far-left epistemic pole; relational QM center; superdeterminism right pole (rejects measurement independence). The map is schematic — no experiment places a framework off the "empirically equivalent" baseline except collapse models and superdeterminism, which sit at measurable distance along the dynamical-prediction axis.

### 1.6.2 Methodology: how to compare interpretations

Four criteria are applied throughout Part 6: (i) **empirical content** — does the framework make predictions distinguishable from standard QM, and have they been tested?; (ii) **explanatory scope** — does it dissolve or merely relocate the measurement problem, the preferred-basis problem, and the ontology of the state?; (iii) **parsimony** — how many primitives beyond the formalism does it require (hidden variables, a collapse mechanism, a multiverse, an agent)?; (iv) **mathematical clarity** — is the framework formulated precisely enough to be proved about? No criterion selects a unique winner at present; the honest deliverable is a status-tagged comparison, not a verdict.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT

*(Sections 2.1–2.6 in this installment; §§2.7–2.13 in Installment 02.)*

## 2.1 Classical crisis and early quantum (1900–1925)

### 2.1.1 The crisis

By 1900, classical physics faced two anomalies that would not yield to classical repair. The blackbody spectrum deviated from the Rayleigh–Jeans prediction at short wavelengths (the "ultraviolet catastrophe" — classical equipartition predicted infinite radiated power); and the photoelectric effect showed that light ejects electrons with a threshold frequency, not an intensity threshold, contradicting the wave picture of continuous energy absorption. A third anomaly — atomic stability and discrete spectra — had been sharpened by Rutherford's 1911 nuclear atom, which was classically unstable: an orbiting electron should radiate continuously and spiral into the nucleus in ~10⁻¹¹ s. These were not small corrections; they indicated that the classical concepts of continuous energy exchange and orbital mechanics failed at the atomic scale.

### 2.1.2 Planck's quantum (1900–1901)

Max Planck's resolution of the blackbody problem introduced the constant that gives the field its name. Planck's radiation law (1900) fit the spectrum exactly by assuming that the energy of an oscillator of frequency ν is exchanged with the field in discrete parcels *E = hν*, with *h* = 6.62607015×10⁻³⁴ J·s [D25-B01]. Planck's own interpretation was deliberately minimal and, by his later account, reluctant: he treated quantization as a property of matter oscillators, not of radiation itself, and described the discrete exchange as a formal device. The conceptual step — that energy exchange is granular at the microscopic level — was inescapable once the law was accepted; Planck's conservatism about its meaning is itself a datum for the historiography of interpretation (see Part 2.12).

### 2.1.3 Einstein's light quanta (1905)

Einstein's annus mirabilis paper went further than Planck [D25-B02]. To explain the photoelectric effect he proposed that *light itself* consists of localized quanta — later named photons — each carrying energy *E = hν* and momentum *p = hν/c*. This was a particle hypothesis for light, explicitly wave-particle duality avant la lettre. It explained three otherwise anomalous facts at once: the threshold frequency (each electron needs at least *hν* to escape), the instantaneous emission (energy arrives in a lump, not a wave-train), and the linear *E*–*ν* relation measured by Millikan (1916, ~0.5% precision). The hypothesis was largely ignored for nearly two decades — Einstein's own Nobel citation (1921, awarded 1922) cited the photoelectric law, a tacit acknowledgment that light-quanta were still contested. Compton scattering (1923) supplied the decisive kinematic evidence, displaying light quanta in collision with electrons.

### 2.1.4 Bohr's atom (1913) and its worked check

Niels Bohr's 1913 trilogy [D25-B03] supplied the first quantitatively successful atomic model by combining Rutherford's nuclear atom with Planck's quantum. Three postulates: (i) electrons occupy *stationary states* — classically forbidden orbits — with angular momentum quantized as *mvr = nℏ*, *n* = 1, 2, 3, …; (ii) transitions between stationary states emit or absorb radiation of frequency *hν = |E_n − E_m|*; (iii) the **correspondence principle**: quantum formulas must reduce to classical mechanics at large *n*.

The model yields, by Coulomb-force centripetal balance plus quantization, the energy levels

$$E_n = -\frac{\mu e^4}{2(4\pi\varepsilon_0)^2 \hbar^2}\,\frac{1}{n^2} \equiv -\frac{13.6057\ \mathrm{eV}}{n^2},$$

where *μ* is the electron–proton reduced mass. The Rydberg constant follows: *R* = *μe⁴*/[4π(4πε₀)²ℏ³c] ≈ 1.097×10⁷ m⁻¹.

**Worked example (real numbers, with unit checks).** Lyman-α is the *n* = 2 → *n* = 1 transition of hydrogen. Compute its wavelength two ways.

*Way 1 (energy).* ΔE = 13.6057 eV × (1 − 1/4) = 13.6057 × 0.75 = 10.2043 eV. Convert to joules: 10.2043 eV × 1.602176634×10⁻¹⁹ J/eV = 1.6345×10⁻¹⁸ J. Then λ = *hc*/ΔE = (6.62607015×10⁻³⁴ J·s)(2.99792458×10⁸ m/s)/(1.6345×10⁻¹⁸ J) = 1.98645×10⁻²⁵ J·m / 1.6345×10⁻¹⁸ J = **1.2153×10⁻⁷ m = 121.53 nm**. Units check: J·m/J = m. ✓

*Way 2 (Rydberg). *1/λ = R(1/n₁² − 1/n₂²) = 1.097×10⁷ m⁻¹ × (1 − 1/4) = 8.228×10⁶ m⁻¹, so λ = 1.2154×10⁻⁷ m = **121.54 nm**. The two routes agree to ~0.01%; the residual is rounding in R and the reduced-mass correction. The experimental Lyman-α line is at 121.567 nm — agreement to better than 0.05%. ✓ (Level A; the Bohr model's energy spectrum is exact in the nonrelativistic limit and is recovered as an approximation of the full Schrödinger solution.)

**What the model is and is not.** Bohr's atom is a *semi-classical precursor*, not quantum mechanics: orbits remain classical, quantization is imposed by fiat, and no wavefunction exists. Its success was nonetheless transformative — it made energy quantization quantitative, predicted unobserved spectral series (Pickering), and established that the quantum conditions are *constraints on classical motion*, a structural idea that survives into wave mechanics. The model fails, famously, for multi-electron atoms (no simple quantum rule reproduces helium) and it is silent on transition probabilities, intensities, and line widths — exactly the questions Born's probabilistic interpretation would answer.

### 2.1.5 de Broglie's matter waves (1924–1925)

In 1924, Louis de Broglie's doctoral thesis [D25-B05] made the symmetry move that completed the duality: if light waves behave as particles, particles should behave as waves. Every particle of momentum *p* carries wavelength *λ = h/p*. For an electron in the Bohr ground state, *p* ≈ *mₑv* with *mₑv r = ℏ* gives λ ≈ 2π*r* — the orbit circumference contains exactly one wavelength, a geometric ("standing wave") derivation of the quantization condition. The thesis was received coolly in Paris but championed by Einstein, who recognized that a matter-wave hypothesis was testable: it predicts electron diffraction at wavelengths comparable to crystal spacings, ~0.1 nm for ~100 eV electrons. The experimental confirmation came in 1927 independently by Davisson and Germer (nickel crystal) and by G. P. Thomson (thin foils) — the same year as the Solvay Conference, closing the loop between de Broglie's hypothesis and the new mechanics. de Broglie himself went further: in a 1927 paper [D25-B26] he proposed that the wavefunction guides a real particle along a definite trajectory — the first pilot-wave theory, which he defended against the Copenhagen reading for the rest of his career.

### 2.1.6 The 1925–26 quantum revolution

The theory crystallized in two mathematically equivalent formulations within months of each other:

- **Matrix mechanics** — Heisenberg's Heligoland paper (Sept 1925) [D25-B10] abandoned electron orbits entirely, recasting mechanics in terms of *observable* transition amplitudes (spectral line frequencies and intensities). Born–Jordan and Born–Heisenberg–Jordan (the "Dreimännerarbeit," 1926) recognized the algebra as matrix multiplication [D25-B07]; quantized levels emerged as eigenvalues. The formulation is intrinsically quantum and discrete, but opaque.
- **Wave mechanics** — Schrödinger's four *Annalen der Physik* papers (1926) [D25-B08] posited a continuous matter wave ψ satisfying an eigenvalue equation; it reproduced Bohr's spectrum and, crucially, was *continuous and visualizable* — Schrödinger believed he had rescued classical intuition. He proved the equivalence of the two formulations [D25-B09].

**Born's probabilistic interpretation** closed the conceptual gap. In his 1926 scattering paper [D25-B06], Born showed that |ψ|² cannot be a matter density (it fails normalization under scattering) but must be a *probability density*: the probability of finding a particle in a region is the integral of |ψ|² over that region, and transition probabilities are |matrix element|². This was the first statement of what became the Born rule — the bridge from wave amplitude to measured statistics. It is worth stating plainly what is established here: Born's rule is a *postulate* of the formalism, enormously confirmed statistically but not derived from deeper dynamics; derivations (Gleason-type, decision-theoretic) are interpretational research, deferred to Parts 4–6.

**Dirac's transformation theory** (1926–30) supplied the unifying language: state vectors in an abstract Hilbert space, observables as operators, measurement outcomes as eigenvalues, probabilities as |⟨eigenstate|state⟩|² [D25-B14]. Dirac's notation — |ψ⟩, ⟨ψ|, ⟨a|b⟩ — became the working syntax of the field.

### 2.1.6a The statistical content of the new mechanics

It is worth pausing on what Born's rule actually asserted, because every later interpretive dispute inherits its structure. Born did not say "the particle *is* a wave packet" or "the particle has a probability of being somewhere." He said: the wavefunction assigns *probabilities to measurement outcomes* — specifically, to the results of scattering experiments. The rule has three features that would become permanent fault lines:

1. **Quadratic dependence on ψ.** Probabilities are |⟨final|initial⟩|², not |⟨final|initial⟩|. The squaring is what makes interference possible: amplitudes add before squaring, so two paths to the same outcome interfere. This is the mathematical signature of quantum coherence, and every interpretation must account for it.
2. **Normalization over outcomes, not over space.** |ψ(x)|² integrates to 1 over position space, but this is a *preparation* statement — it says the particle will be found *somewhere*, not that it is spread over space as a classical cloud would be. The distinction between "probability density in space" and "probability amplitude whose square gives detection probabilities" is the first ontological fork.
3. **Context-dependence of the outcome set.** The same state gives different probability distributions for different observables — position probabilities for a position measurement, momentum probabilities for a momentum measurement. There is no single classical phase-space distribution that reproduces all of them (this is made precise by Gleason's theorem and the contextuality program; Part 4).

Born's interpretation was deliberately *operational*: it told physicists what to compute, not what the world is like. That restraint was wise in 1926 and is the reason the statistical reading remains a live option today.

### 2.1.7 The interpretive stakes already visible

By 1927 the ingredients of every later debate were present: (i) ψ is a wave yet probabilities are quadratic in it; (ii) the state determines only *probabilities* of outcomes, not outcomes; (iii) quantization conditions appear as standing-wave closure; (iv) particles show wave behavior and vice versa. What was *not* yet present was any consensus on what ψ *is* — field, probability amplitude, knowledge catalog, or pilot-wave guide. Schrödinger himself read ψ as a real matter wave; Born read it probabilistically; Einstein already doubted that probability was fundamental. The interpretation question was open from the start, and has never closed.

## 2.2 The 1927 turning point: Solvay, complementarity, uncertainty

### 2.2.1 The Fifth Solvay Conference (October 1927)

The 1927 Solvay Conference in Brussels was the first international forum where the new mechanics was debated as a *finished theory with an interpretation problem*. The transcript — preserved in the Mehra–Rechenberg archival history [D25-B72] and Wheeler–Zurek [D25-B28] — shows Bohr, Heisenberg, Born, Schrödinger, Einstein, and Pauli arguing about whether the theory was complete. Einstein's interventions (the photon-box energy–time argument, the single-slit recoil argument) were attempts to find a classical picture underneath; Bohr's replies showed the arguments failed on the quantum theory's own terms — energy–time uncertainty made the box measurement imprecise, and the slit recoil carried the which-way information. The conference did not produce a theorem; it produced the *debate's permanent structure*: every classical rescue attempted by Einstein would meet a Bohrian counterexample, and the exchange would continue for forty years in increasingly precise form (culminating in Bell's theorem).

### 2.2.2 Complementarity

Bohr's response to the crisis of visualization was **complementarity** [D25-B04, B50]. His 1927 Como lecture and 1928 *Nature* essay argued that quantum phenomena cannot be described in classical terms because the classical concepts — wave and particle, position and momentum, causality and conservation — are *complementary*: each is a valid description in a restricted experimental context, and no single classical picture encompasses all phenomena. The famous formulation: "a quantum phenomenon is not an independent reality but a phenomenon *defined by the experimental arrangement* that registers it." This was not mysticism but a methodological claim: the conditions of observation are part of the phenomenon. Whether Bohr's later refinements amounted to "the Copenhagen interpretation" is a historiographic controversy (Howard 2004 [D25-B70]; see §2.12).

### 2.2.3 Uncertainty: Heisenberg vs Kennard

Two different theorems are conflated under "uncertainty principle," and the distinction matters for foundations:

- **Heisenberg (1927)** [D25-B11]: the γ-ray microscope argument. Measuring position with a photon of wavelength λ disturbs momentum by ~ℏ/λ; resolving position to Δx forces Δp ≳ ℏ/Δx. This is a *measurement-disturbance* relation — a claim about what a measurement does to the system.
- **Kennard (1927)** [D25-B12] and **Robertson (1929)** [D25-B13]: the state-based relation. For any state, the *preparation* spreads satisfy ΔA ΔB ≥ ½|⟨[A,B]⟩| — for position–momentum, ΔxΔp ≥ ℏ/2. This is a property of the state alone, independent of any measurement model.

The modern consensus: the Kennard–Robertson relation is the rigorous theorem; Heisenberg's microscope argument is an heuristic that captures the *intuition* but not the proof, and modern measurement-disturbance relations (Ozawa; Part 5) refine rather than confirm the naive disturbance picture. The conflation is a standard pitfall (RECONNAISSANCE §10) and is flagged here as a historiographic correction already needed in Part 2.11.

## 2.3 1930–1932 axiomatization

### 2.3.1 Dirac's synthesis

Dirac's *The Principles of Quantum Mechanics* (1930) [D25-B14] fixed the formalism's canonical form: states as vectors/rays in Hilbert space, observables as self-adjoint operators, evolution via the Schrödinger equation, measurement via the projection of the state onto the eigenspace of the measured eigenvalue. The *transformation theory* made basis-independence explicit: position and momentum representations are unitarily equivalent pictures of the same abstract state.

### 2.3.2 von Neumann's *Mathematische Grundlagen* (1932)

John von Neumann's 1932 monograph [D25-B15] provided the axiomatic foundation the field still uses: (i) states are density operators (or vectors, for pure states); (ii) observables are self-adjoint operators; (iii) evolution is unitary; (iv) measurement is the projection postulate — an instantaneous, discontinuous collapse of the state onto an eigenspace. He also formulated the **measurement chain**: a quantum system entangles with an apparatus, which entangles with a register, which is read by an observer — pushing the collapse question up a regress that never terminates within physics. This regress is the seed of the measurement problem.

### 2.3.3 The hidden-variable "proof" and its flaw

Von Neumann also offered what was long taken as a *proof* that no hidden-variable theory could reproduce quantum mechanics [D25-B20]. The proof assumed that for any observables A, B, the expectation value must satisfy E(A + B) = E(A) + E(B) — additivity on *all* observables, including noncommuting ones — and showed no dispersion-free state (one assigning definite values to all observables) could satisfy it. Bell's 1966 critique [D25-B22] identified the flaw: the additivity assumption is unjustified for noncommuting observables, since A + B need not correspond to any measurable quantity when [A,B] ≠ 0. Von Neumann had proved only that his *axioms* admit no dispersion-free states — not that hidden variables are impossible. The error was not noticed for over thirty years, and it distorted the field's confidence that the interpretive question was settled. This is the first and most instructive case study in the historiography of foundations (Part 2.11).

## 2.4 1935: the annus mirabilis

1935 produced the three documents that define the modern measurement problem and the nonlocality debate.

### 2.4.1 EPR

Einstein, Podolsky, and Rosen asked, in a paper whose title is itself the question — *Can Quantum-Mechanical Description of Physical Reality Be Considered Complete?* [D25-B16] — whether the wavefunction provides a complete description of physical reality. Their criterion: an element of reality is a physical quantity whose value can be predicted with certainty without disturbing the system. For two particles prepared in an entangled state and spatially separated, measuring position on particle 1 predicts position on particle 2 with certainty; measuring momentum on particle 1 predicts momentum on particle 2 with certainty. Since the two measurements cannot both be performed on particle 2 (position and momentum do not commute), and yet both outcomes are elements of reality by EPR's criterion, the wavefunction — which cannot assign definite values to both — must be incomplete. The argument is a *reductio*, not a claim of inconsistency: it aims to show that either QM is incomplete or the reality criterion is wrong.

### 2.4.2 Bohr's reply

Bohr's response [D25-B17], published within months, did not dispute the reality criterion directly but attacked the *assumption of separability*: the EPR setup cannot be described as two independent systems because the quantum state is defined only relative to the whole experimental arrangement. "The impossibility of a sharp distinction between the behavior of atomic objects and the interaction with the measuring instruments" — the measuring context is constitutive of the phenomenon. Whether Bohr's reply *answered* EPR or *dissolved* the question is itself contested (Jammer [D25-B66]; Cushing [D25-B68]; Howard [D25-B70]).

### 2.4.3 Schrödinger's cat and "Discussion of Probability Relations"

In the same year Schrödinger published two papers that sharpened the problem from opposite directions [D25-B18]. The *cat* paper ("Die gegenwärtige Situation in der Quantenmechanik," *Naturwissenschaften* 23, 1935) gave the measurement problem its most famous image: a cat in a box coupled to a radioactive atom is, under unitary evolution alone, in a superposition of alive and dead — the macroscopic indefiniteness that no one observes. The paper was written as a *reductio of the naive application of superposition to macroscopic systems*, not as an endorsement of cat superpositions. The companion essay, "Discussion of Probability Relations between Separated Systems," introduced the term **entanglement** (*Verschränkung*) and analyzed the EPR state in generality — the paper that makes Schrödinger, not EPR, the discoverer of entanglement as a general concept.

### 2.4.4 What 1935 established

The year fixed the agenda for the next ninety years: (i) the measurement problem is real — unitary evolution produces superpositions that are never observed; (ii) entanglement is a non-classical correlation stronger than any local hidden-variable model can reproduce (though this would take thirty years to prove — Bell 1964); (iii) the debate is between *completeness* and *incompleteness* of the wavefunction — the framing Einstein chose and that still structures the field.

It is worth noting the symmetry of the 1935 contributions: EPR argued from *incompleteness* (the wavefunction must be supplemented by hidden variables), Bohr replied from *complementarity* (the question is malformed because the state is defined only relative to the experimental arrangement), and Schrödinger argued from *catastrophic consequence* (if the wavefunction is complete and evolves unitarily, macroscopic superpositions follow — which are absurd). Three incompatible conclusions from the same formalism: this is the measurement problem in embryo.

## 2.5 1935–1950: consolidation and the Copenhagen hegemony

The decade after 1935 saw the Bohr–Heisenberg–v. Neumann–Dirac cluster consolidate into what is loosely called "the Copenhagen interpretation." Three clarifications are needed before using the term:

1. **It was never a single doctrine.** Bohr's complementarity, Heisenberg's positivist-leaning disturbance view, Dirac's axiomatic formalism, and von Neumann's projection postulate are distinct positions that overlapped but did not agree. Howard's 2004 historiographic study [D25-B70] showed that "Copenhagen interpretation" as a unified label is largely a post-hoc construction — the phrase itself was popularized by Heisenberg's 1955 *Physics and Philosophy* and Lee Frank's 1951 coinage. Jammer [D25-B66] and Cushing [D25-B68] document the diversity.
2. **It was never uncontested.** Einstein never accepted it; Schrödinger never accepted it; de Broglie's pilot wave persisted in the French minority tradition; the ensemble/statistical reading (Born's own preference, later Ballentine's [D25-B54]) held that the wavefunction describes *ensembles*, not individual systems — dissolving the measurement problem by denying that it applies to single systems.
3. **It became hegemonic partly by institutional success.** Bohr's Copenhagen Institute, the success of the formalism in atomic and nuclear physics, and the postwar expansion of physics made the "shut up and calculate" folk doctrine dominant — a sociological fact as much as an epistemic one (Cushing [D25-B68]; Beller [D25-B69]).

Pauli's views are worth separate mention: he accepted the formalism but was uneasy about complementarity's vagueness and preferred a more realist reading of the state — a position that places him closer to the statistical/ensemble camp than to strict Bohr positivism (Jammer [D25-B66]; Level C historical assessment).

The Born rule debates continued: Born himself read |ψ|² as a frequency in an ensemble, not a single-system probability — the statistical interpretation that would be formalized by Ballentine in 1970 [D25-B54]. The distinction mattered: if the wavefunction describes an ensemble, the measurement problem largely dissolves — there is no single-system collapse to explain, only the statistics of many runs. Einstein's own preference ran in this direction; he never accepted that the wavefunction described a single system completely, which is precisely the motivation behind EPR. Landau and London's contemporaneous work on the quantum theory of measurement (not treated here; boundary with D20) pursued the same question from the density-matrix side.

A subtle point about the ensemble reading is that it does not eliminate quantum strangeness — it relocates it. If |ψ⟩ describes an ensemble, the ensemble members still exhibit interference, entanglement, and Bell violations. The statistical interpretation explains *why probabilities appear* but not *why the probabilities are nonclassical*. That residual nonclassicality — the fact that no joint probability distribution over all observables exists — is what Gleason's theorem and the contextuality program would later make precise.

## 2.6 1950s–1960s: the re-emergence

The postwar period saw the first serious challenges to the hegemony — challenges that would mature into the modern interpretive landscape.

### 2.6.1 Bohm's pilot wave (1952)

David Bohm's two 1952 papers [D25-B25] revived de Broglie's 1927 pilot-wave theory [D25-B26] and made it fully relativistic-looking: particles have definite positions at all times, guided by a "quantum potential" derived from the wavefunction; the wavefunction itself evolves unitarily and never collapses. The theory reproduces *all* quantum predictions exactly — it is empirically equivalent to standard QM — while restoring determinism and definite outcomes at the cost of explicit nonlocality (the quantum potential acts instantaneously across arbitrary distances) and a preferred role for position. Bohm's motivation was explicitly realist: he believed the Copenhagen refusal to describe what happens between measurements was a failure of imagination, not a necessity. The theory was dismissed by the Copenhagen establishment as "subversive" (Bohm's own word) but survived and was later developed into the modern de Broglie–Bohm theory (Dürr–Goldstein–Teufel [D25-B58]; Goldstein SEP [D25-B59]).

### 2.6.2 Everett's relative states (1957)

Hugh Everett III's 1957 paper [D25-B27] took the measurement problem head-on by *denying the projection postulate*: if the Schrödinger equation is universally valid, then measurement is just entanglement between system and apparatus, and the combined state remains a superposition. The "relative state" formulation showed that each term of the superposition describes a *branch* in which a definite outcome obtains — the seed of the many-worlds interpretation. Everett's paper was nearly ignored for a decade; it was revived by Bryce DeWitt in the 1970s and became the basis of the modern decoherence-based many-worlds program (Part 6.4). Everett's motivation was the same as Bohm's — restore realism — but his solution was more radical: instead of hidden variables, accept the universal validity of unitary evolution and the reality of all branches.

### 2.6.3 Bell's theorem (1964, 1966)

John Bell's 1964 paper [D25-B23] transformed the EPR debate from philosophy into physics. Starting from the EPR reality criterion and a *locality* assumption — that the outcome on particle 2 cannot depend on the setting chosen for particle 1 when the measurements are space-like separated — Bell derived an inequality that any local hidden-variable theory must satisfy but that quantum mechanics violates. The CHSH generalization (1969) [D25-B24] made the inequality experimentally testable with two-outcome measurements. The theorem does not prove nonlocality *exists*; it proves that *local hidden-variable models cannot reproduce quantum predictions*. The loopholes (detection, locality, freedom of choice) and the experimental program they generated are treated in Part 8; the theorem's precise statement and proof are in Part 4.4/5.3.

Two features of Bell's work deserve emphasis for the historical record. First, Bell himself was not an enemy of hidden variables — he had earlier done serious work on pilot-wave theory and was sympathetic to de Broglie–Bohm. His theorem was designed to show that *if* you want hidden variables, you must accept nonlocality; it was not an attack on realism per se. Second, the theorem's assumptions are doing the work: locality (no influence between space-like separated events) and measurement independence (settings are not pre-correlated with the hidden variables). Relaxing either opens logically consistent alternatives — superdeterminism relaxes the second; nonlocal hidden-variable theories like Bohm's relax the first. The experimental program that followed is precisely an attempt to close these assumptions empirically.

### 2.6.4 The significance of 1952–1969

The period established that the interpretive question was *not* settled by the formalism's success: Bohm showed a deterministic hidden-variable theory was possible; Everett showed a no-collapse realist theory was possible; Bell showed that any future hidden-variable theory must be explicitly nonlocal. The "shut up and calculate" era was over; the modern interpretive landscape was born.

### 2.6.5 The mathematical infrastructure of the new debate

The 1950s–60s also saw the mathematical tools sharpen. The density-operator formalism (already implicit in von Neumann and made explicit by Landau, London, and others) gave the measurement problem a precise language: a measurement is a completely positive trace-preserving map on ρ, and the question becomes whether such maps can arise from unitary dynamics alone. The theory of open quantum systems — system-plus-environment Hamiltonians, reduced density matrices, the partial trace — was developed in parallel (Lindblad, Gorini–Kossakowski–Sudarshan in the 1970s; Gorini et al. 1976) and would become the mathematical backbone of the decoherence program. The stage was set for the interpretive diversification of the next three decades.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    V — Quantum and Fundamental Physics
CURRENT DOMAIN:        25 — Foundations of Quantum Theory
CURRENT DOCUMENT ID:   PHYS-D25
CURRENT PART:          2 (through §2.6)
CURRENT CHAPTER:       Parts 1–2
COMPLETED SECTIONS:    plan/BIBLIOGRAPHY.md (75 entries created this session);
                       Part 1 complete (§§1.1–1.6 incl. 1.6.1 map + 1.6.2 methodology);
                       Part 2 §§2.1–2.6 (1900–1969: crisis, 1927, axiomatization,
                       1935, consolidation, re-emergence)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 2 §§2.7–2.13; Parts 3–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 6,768 of 75,000 target (~9%)
SOURCES CONSULTED:     plan/BIBLIOGRAPHY.md keys [D25-B01..B75]; TOC_AND_ALLOCATION;
                       RECONNAISSANCE §§1–10; exemplar PHYS-D01-Inst-01
EQUATIONS DOCUMENTED:  E_n = −13.6057 eV/n²; Rydberg formula; Bohr quantization
                       mvr = nℏ; uncertainty ΔAΔB ≥ ½|⟨[A,B]⟩| (stated, not derived)
IMPORTANT CONCEPTS ESTABLISHED: interpretation vs theorem; measurement problem;
                       complementarity; uncertainty (Heisenberg vs Kennard);
                       projection postulate; measurement chain; entanglement;
                       EPR reality criterion; hidden-variable impossibility proof flaw;
                       pilot wave; relative states; Bell inequality
WORKED EXAMPLE:        Bohr atom Lyman-α wavelength — two independent computations
                       (energy route vs Rydberg route) agreeing to ~0.01%; λ = 121.5 nm
FIGURE:               Figure 1 — interpretive landscape map (two-axis schematic)
CROSS-REFERENCES CREATED: D20 (formalism owner), D24 (entanglement-as-resource),
                       D05 (philosophy), D46 (QG preview), D15/D41 (experiment tech)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none
NOTE:                 plan/BIBLIOGRAPHY.md and 00_metadata.json did not exist at
                       session start — created in this session. Bibliography is
                       Stage-3 quality (~75 entries) but only entries actually
                       cited are load-bearing; Part 15 may extend it.
EXACT NEXT GENERATION TASK: Write PHYS-D25-Inst-02.md — Part 2 §§2.7–2.13
                       (experimental era I: Freedman–Clauser, Aspect, Weihs, Hensen et
                       al.; 1970s–90s interpretive diversification: MWI popularization,
                       decoherence program, consistent histories, modal, GRW; contextuality
                       line: KS 1967, KCBS 2008, experiments 2011–2022; 2000s–2020s:
                       loophole-free tests, Nobel 2022, Wigner's friend, network
                       nonlocality, QBism/RQM, Darwinism, collapse bounds,
                       Frauchiger–Renner; controversies & corrections: von Neumann proof
                       flaw, Heisenberg vs Kennard, "Copenhagen" as myth, EPR wording,
                       Bell's own reading, superdeterminism; historiography:
                       Jammer, Cushing, Beller, Howard, Kojevnikov).
```

---

*Installment 1 ends at §2.6. Installment 2 continues Part 2 (§§2.7–2.13: experimental era, interpretive diversification, contextuality, 2000s–2020s, controversies, historiography).*
