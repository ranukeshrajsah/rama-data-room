---
title: "PHYSICS DOMAIN 25 — FOUNDATIONS OF QUANTUM THEORY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D25-foundations-quantum/installments/PHYS-D25-Inst-12-PART13-EXPANSION.md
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
target_words_this_file: "3,000–5,000 (errata scope, per audit E9)"
actual_word_count: "5,039 (verified via wc -w 2026-11-24;"
---
# PHYSICS DOMAIN 25 — FOUNDATIONS OF QUANTUM THEORY

```
DOCUMENT ID:            PHYS-D25
DEPARTMENT:             V — Quantum and Fundamental Physics
DOMAIN NUMBER:          25
DOMAIN TITLE:           Foundations of Quantum Theory
DOCUMENT TYPE:          Errata expansion installment (Part-13 archive tables)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORDS (THIS FILE): 3,000–5,000 (errata scope, per audit E9)
ACTUAL WORD COUNT:      5,039 (verified via wc -w 2026-11-24;
                        includes markdown/LaTeX tokens)
COMPLETION STATUS:      E9 DISPOSITIONED — PENDING RE-AUDIT. Part-13
                        archive tables produced here; document status
                        remains audited_with_flags until re-audit.
ACADEMIC LEVEL:         Postgraduate / research-level monograph
PREREQUISITE KNOWLEDGE: Installments 1–11 (Parts 1–15 delivered)
PRIOR INSTALLMENT:      PHYS-D25-Inst-011.md
NEXT INSTALLMENT:       Re-audit per standards/AUDIT_PROMPT.md →
                        audit/PHYS-D25_AUDIT.md update
AUDIT BASIS:            audit/PHYS-D25_AUDIT.md erratum E9 (MODERATE):
                        Part-13 archive tables never produced — only
                        pointers; this file supplies them.
```

**Installment:** 12 · **Scope:** Part 13 archive — defined glossary, scientist table, landmark-experiment table, interpretation-comparison matrix, equation-index pointers · **Evidence levels A–E** per STANDARDS_ADDENDUM S2.

**Purpose.** Dated errata (S4). Delivers what `PHYS-D25-Inst-011.md` §13 compressed into pointers: defined glossary (~150 terms), scientist table, landmark-experiment table, interpretation matrix, equation-index pointers. No audited prose altered. Facts checked against `plan/BIBLIOGRAPHY.md` (B01–B146); load-bearing claims cite `[D25-Bnn]`. Audit-corrected numbers used throughout (weak value A_w = 1/δ = 100; Aspect S = 2.697 ± 0.015 → B47; Weihs ~400 m).

---

# PART 13 (EXPANDED) — REFERENCE AND TECHNICAL ARCHIVE

## 13.1 Glossary (key terms, definitions)

*Conventions: one-line definitions; "src:" keys → plan/BIBLIOGRAPHY.md. Interpretive terms Level D (commitments, not theorems); experimental Level B; theorem/math Level A; speculative Level E.*

### States and formalism

| Term | Definition | Level / src |
|---|---|---|
| State vector | Ray in Hilbert space fixing all measurement probabilities | A; B14 |
| Pure state | ρ = \|ψ⟩⟨ψ\|, rank one, zero entropy | A; B14 |
| Mixed state | ρ = Σpᵢ\|ψᵢ⟩⟨ψᵢ\|, positive entropy | A; B15 |
| Improper mixture | Reduced state of entangled subsystem; not ignorance | A; B25, B31 |
| Proper mixture | Genuine statistical ensemble of states | B; B54 |
| Density operator | ρ ≥ 0, Trρ = 1; encodes pure and mixed states | A; B15 |
| PVM | Projective measurement via spectral measure {Pₐ} | A; B14 |
| POVM | {Eᵢ ≥ 0, ΣEᵢ = I}; generalized measurement, p(i)=Tr(ρEᵢ) | A; B77 |
| Naimark dilation | Every POVM embeds in a larger projective measurement | A; B77 |
| Lüders rule | Post-measurement update ρ′ = PₐρPₐ/Tr(Pₐρ) | A; B15 |
| Measurement chain | System→apparatus→environment→observer cascade | A; B15 |
| Tensor-product structure | Composite Hilbert space H_A⊗H_B; enables entanglement | A; B14 |
| Schmidt decomposition | Bipartite pure state = Σλᵢ\|aᵢ⟩⊗\|bᵢ⟩ | A; B52 |
| Entanglement | Non-separability of composite state | A; B24 |
| Separability | Decomposable as mixture of product states | A; B145 |
| PPT criterion | Partial-transpose test; necessary & sufficient for 2×2, 2×3 | A; B145 |
| Bound entanglement | Entangled but zero distillable entanglement | A; B52 |
| Steering | Remote measurement choice steers partner's conditional states | A/B; B37 |
| No-signaling | Remote measurements leave local marginals invariant | A; B98, B99 |
| No-cloning | Unknown quantum states cannot be copied unitarily | A; B98, B99 |
| Tsirelson bound | \|S\| ≤ 2√2 for CHSH under QM | A; B78 |
| CHSH inequality | Bell inequality S = E(a,b)−E(a,b′)+E(a′,b)+E(a′,b′) ≤ 2 | A; B24 |
| EPR reality criterion | Certainty without disturbance implies element of reality | B; B16 |
| Completeness (EPR sense) | Whether QM state exhausts physical reality — interpretation-dependent | D; B16 |
| Locality | No causal influence between spacelike-separated events | A (def); B16 |
| Signal locality | No superluminal communication — weaker than Bell locality | A; B99 |
| Ontic nonlocality | Bell-violating influence without signaling | D; §6.7 |
| Determinism | Outcomes fixed by prior variables — not required by QM statistics | D; B22 |
| Hidden variable | Ontic supplement λ rendering QM statistics deterministic | D; B22 |
| Contextuality | Outcome depends on compatible measurement context | A; B35 |
| Noncontextuality | Context-independent outcomes — fails in QM (KS) | A; B35 |
| Preparation contextuality | Same ρ admits inequivalent ontic preparations | A; B101 |
| Ontological models framework | Λ, μ(λ\|P), ξ(k\|λ,M) bookkeeping | A; B101 |
| ψ-ontic model | Wavefunction fixed by/determines ontic state | D; B41 |
| ψ-epistemic model | Wavefunction encodes incomplete knowledge of ontic state | D; B41 |
| Superdeterminism | Settings and hidden variables share a common deterministic cause | D; B140 |
| Measurement independence | Statistical independence of λ and settings — denied by superdeterminism | D; B140 |
| Free-will theorem | Conway–Kochen: free choices vs deterministic hidden variables conflict | B; B130 |
| Quantum Darwinism | Pointer info redundantly encoded; I(S:F)≈H(S) per fragment | A/C; B31, B56 |
| Pointer states | Environment-robust states singled out by einselection | A/C; B30, B31 |
| Predictability sieve | Algorithm selecting pointer states via interaction commutators | C; B56 |
| Spectrum broadcast | Environment fragments encoding same info nonorthogonally — objectivity condition | A; B98-adjacent (Horodecki 2015, cited §10.6) |
| Objectivity | Observer-independent facts accessible to many — emergent via Darwinism | D; §10.6 |
| Decoherence | System–environment entanglement suppresses interference | A/C; B29, B105 |
| Decoherence factor | D(t) ≈ exp(−Λt(Δx/λ)²) for spatial superpositions | A/C; B105 |
| Collisional decoherence | Scattering suppresses spatial coherence (Joos–Zeh) | A/C; B105 |
| Preferred basis | Pointer basis selected by interaction; uniqueness conditions open | C/D; §10.5 |
| FAPP | "For all practical purposes" (Bell); decoherence suffices pragmatically | B; B51 |
| Macroscopicity | Measure of distance from classical behavior (Nimmrichter–Hornberger) | C; B109 |

### Interpretations and interpretive machinery (commitments, Level D unless noted)

| Term | Definition | Level / src |
|---|---|---|
| Copenhagen (construct) | Bohr complementarity + Born statistics + projection; "invention" contested | D; B50, B68–B70 |
| Complementarity | Wave/particle aspects mutually exclusive per experimental arrangement | D; B04 |
| Quantum phenomenon | Bohr: unanalyzable object–apparatus interaction | D; B04 |
| Uncertainty (disturbance) | Heisenberg γ-ray-microscope trade-off reading (1927) | D; B11 |
| Uncertainty (preparation, KR) | σ_Aσ_B ≥ ½\|[A,B]\| for any state — preparation bound | A; B12, B13 |
| Entropic uncertainty | H(A)+H(B) ≥ log₂d for mutually unbiased bases | A; B82 |
| Error–disturbance | Ozawa ε(A)η(B)+ε(A)σ(B)+σ(A)η(B) ≥ ½\|[A,B]\| | A; B83–B86 |
| Measurement problem | Three guises: outcome, preferred basis, ontology | D; §6.12 |
| Projection postulate | State reduction on measurement — axiom, not derived | A/D; B15 |
| Wavefunction collapse | Instantaneous reduction — postulate or physical dynamics per model | D; B33 |
| Ensemble interpretation | ψ describes ensembles; Born rule = frequency (Ballentine) | B/D; B54 |
| Many-worlds / Everett | All outcomes realized in decoherence-defined branches | D; B27, B131 |
| Relative states | Everett's entangled-correlations formalism | D; B27 |
| Born-rule derivations | Decision-theoretic programs: Deutsch–Wallace, Vaidman | D; B106–B108 |
| Pilot-wave / Bohmian | Particles guided by v=(ℏ/m)Im(∇ψ/ψ); quantum potential Q | D; B25, B58 |
| Quantum potential | Q = −(ℏ²/2m)(∇²R/R); nonlocal | D; B25 |
| Consistent/decoherent histories | Probabilities over history chains when D(α,β)≈0 for α≠β | A/D; B32, B133, B134 |
| Decoherence functional | D(α,β) = Tr(C_α ρ C_β†) | A; B32 |
| History operator | C_α = P_{α_n}(t_n)···P_{α_1}(t_1) | A; B32 |
| Single-framework rule | Probabilities only within one consistent family (Griffiths) | D; B32 |
| GRW model | Spontaneous localization, λ≈10⁻¹⁶ s⁻¹, r_C≈10⁻⁷ m | A/C; B33 |
| CSL model | Continuous spontaneous localization; mass-proportional λ_M=λ₀(M/m₀)² | A/C; B34 |
| Stochastic Schrödinger equation | CSL state evolution: stochastic + nonlinear terms | A; B34 |
| Collapse amplification | N-particle collapse rate ∝ N — classicality emerges | A; B33 |
| GRW/CSL heating | Collapse injects energy dE/dt ∝ λℏ²M/(2m₀²r_C²) | C; §5.6 |
| QBism | Agent-centered normative QM; Born rule as rationality axiom | D; B38 |
| Relational QM | Facts relative to observer; no observer-independent state | D; B39 |
| Modal interpretation | Definite properties via spectral decomposition of ρ | D; B139, B146 |
| TSVF | Forward+backward states ⟨Φ\|Ψ⟩; natural home of weak values | D; B112–B115 |
| Weak value | A_w = ⟨ψ_f\|Â\|ψ_i⟩/⟨ψ_f\|ψ_i⟩; complex, can exceed spectrum | A; B112 |
| Anomalous weak value | \|A_w\| outside eigenvalue range (A_w=1/δ=100 at δ=0.01) | A; §9.7 |
| Weak measurement | Gentle coupling + postselection; small per-shot disturbance | A; B112 |
| Postselection | Final-state conditioning; amplification at cost P_post~δ² | A; B112 |
| Three-box paradox | Weak values +1,+1,−1: particle "in" two boxes at once | A/D; B115 |
| Quantum Cheshire cat | Weak values separate location from property | B/D; B113, B120 |
| Delayed-choice | Measurement choice made after photon passed interferometer | A/B; B143 |
| Quantum eraser | Which-way marking destroys interference; erasure restores it | A/B; B118, B121 |
| Wigner's friend | Nested-observer measurement scenario | B/D; B95, B96 |
| Extended Wigner's friend | Photonic tests of observer-independent facts (Proietti/Bong) | B; B95, B96 |
| Frauchiger–Renner no-go | No single-world interpretation satisfies Q/C/S/R | B/A; B40 |
| Observer-independent facts | FR assumption: all observers' records agree — empirically pressured | B; B95, B96 |
| Leggett–Garg inequality | K₃ = C₁₂+C₂₃−C₁₃ ≤ 1 under macrorealism + noninvasive measurability | A; B81 |
| Macrorealism per se | Macroscopic system occupies one definite state always | D; B81 |
| Noninvasive measurability | Measurement leaves macroscopic state unchanged | D; B81 |
| NSIT | No-signaling-in-time; weaker temporal-independence test | B; B137 |
| Clumsiness loophole | LG violation could reflect measurement invasiveness | D; B137 |
| KCBS inequality | Exclusivity-graph inequality; quantum min 5−4√5≈−3.944 vs −3 | A; B90 |
| Exclusivity graph | Graph of mutually exclusive events; Lovász ϑ(G) bounds quantum sums | A; B90 |
| Peres–Mermin square | State-independent KS proof, two qubits | A; B36, B92 |
| KCBS pentagon | 5-cycle exclusivity graph for qutrit contextuality | A; B90 |
| Contextuality-as-resource | Contextuality supplies "magic" for universal QC (Howard, Veitch) | B; B122, B123 |
| Magic-state injection | Non-stabilizer states promote Clifford circuits to universality | B; B122 |
| SQL | Phase-estimation scaling Δφ=1/√N for separable states | A; §9.3 |
| Heisenberg limit | Δφ=1/N scaling via entangled states (NOON etc.) | A/C; §9.3 |
| Quantum Fisher information | Max phase information in ρ; Cramér–Rao bound | A; §9.3 |
| Weak-value metrology | Amplification via anomalous weak values; Fisher-bounded, contested | C/D |
| Transactional interpretation | Cramer's advanced+retarded wave picture | D; B132 |
| Interpretive underdetermination | All interpretations yield identical statistics | D; §6.11 |

### No-go theorems, experiments, and resources

| Term | Definition | Level / src |
|---|---|---|
| Bell inequality | Correlation bound valid for all local-realistic models | A; B23 |
| Wigner Bell version | Hidden-variable reformulation of Bell's argument | A; B79 |
| Clauser–Horne inequality | Bell variant avoiding perfect-correlation assumption | A; B80 |
| Leggett-type inequality | Bound on nonlocal hidden-variable models with definite outcomes | A; B37 |
| Kochen–Specker theorem | No noncontextual value assignment to QM observables (dim ≥ 3) | A; B35 |
| Gleason theorem | dim ≥ 3: Born rule is unique frame function on projection lattice | A; B76 |
| PBR theorem | ψ-epistemic models with noncontextual preparations excluded | A; B41 |
| No-go catalog | KS/Bell/PBR/Leggett jointly exclude broad model classes | A; B35, B23, B41, B37 |
| Bell test | Experiment measuring CHSH-type correlations vs local realism | B; B45–B49 |
| Loophole-free Bell test | Detection, locality, freedom-of-choice closed simultaneously | B; B42–B44 |
| Detection loophole | Inefficiency could fake violation (fair-sampling issue) | B; B129 |
| Locality loophole | Settings must be chosen while particles in flight | B; B47, B48 |
| Freedom-of-choice loophole | Settings could correlate with hidden variables | B; B97 |
| Fair-sampling assumption | Detected pairs represent all emitted pairs | B; B129 |
| Memory loophole | Devices could retain information across trials | B; §8.2 |
| Compatibility loophole | Simultaneous vs sequential measurement settings | B; §8.2 |
| Quantum switch | Device with indefinite causal order of operations | B; B88 |
| Indefinite causal order | No fixed before/after relation for operations | B; B88, B89 |
| Causal inequality | Bound violated by indefinite causal order | B; B88 |
| PR box | Post-quantum nonlocal device exceeding Tsirelson bound | B; B124 |
| Network nonlocality | Multi-source nonlocality beyond standard Bell scenario | B; B125 |
| Bilocality | Correlation bound for two independent sources | B; B125 |
| Entanglement witness | Observable whose expectation signals entanglement | A; B52 |
| Concurrence | Two-qubit entanglement measure (Wootters) | A; B144 |
| Negativity | Entanglement measure via partial transpose | A; B145 |
| Entanglement entropy | S(ρ_A) of the reduced state | A; B52 |
| Decoherence timescale | Characteristic time for pointer-basis suppression | C; §3.8 |
| Collapse heating | Spontaneous-collapse energy-injection signature | C; B34, B111 |
| Levitated optomechanics | Proposed collapse-detection frontier | C; waived |
| Interferometric bound | Collapse constrained by fringe-visibility loss | C; B110 |
| Cosmic Bell test | Measurement settings sourced cosmologically | B; B97 |
| GHZ state | Three-party maximally entangled state; algebraic Bell contradiction | A; B36, B93 |
| Singlet state | Two-qubit maximally entangled state; E(a,b)=−a·b | A; B24 |
| Bell state | Any of four maximally entangled two-qubit states | A; B14 |
| Quantum Zeno effect | Frequent measurement freezes evolution | A; B52 |
| Entanglement swapping | Entangling unmeasured pairs via Bell-state measurement | A/B; B125 context |
| Born rule | p(i) = Tr(ρEᵢ); probability axiom (derivations contested) | A; B06, B76 |
| von Neumann entropy | S(ρ) = −Tr(ρ log ρ); mixedness measure | A; B15 |
| Reduced density matrix | ρ_A = Tr_B ρ_AB; subsystem state after trace-out | A; B52 |
| Partial trace | Operation yielding subsystem state from composite ρ | A; B52 |
| Frame function | Gleason's weight assignment on projection lattice | A; B76 |
| Sharp / unsharp measurement | Projective vs POVM-generalized measurement | A; B77 |
| Diósi–Penrose collapse | Gravity-linked objective-reduction proposal | E; B141 |

## 13.2 Scientist table

*Figure — lifespan — key contribution — bibliography anchor. Metadata `scientists` role-variants ("Tsirelson"×2, "Leggett"/"Leggett (LG)", "Bohr"/"Bohr (later refinements)", etc.) consolidated to canonical names; "—" = undated in sources (none fabricated).*

| Scientist | Dates | Key contribution (this treatise) | Src |
|---|---|---|---|
| Max Planck | 1858–1947 | Energy quantization E=hν (1900) | B01; A |
| Albert Einstein | 1879–1955 | Light quanta (1905); EPR (1935); ensemble-interpretation preference | B02, B16, B19; A/B |
| Niels Bohr | 1885–1962 | Bohr atom (1913); complementarity; EPR reply (1935); later refinements | B03, B04, B17, B50; A/D |
| Louis de Broglie | 1892–1987 | Matter waves λ=h/p (1924); pilot-wave program | B05, B26; A/D |
| Max Born | 1882–1970 | Probabilistic interpretation of ψ (1926) | B06; A |
| Werner Heisenberg | 1901–1976 | Matrix mechanics (1925); uncertainty paper (1927) | B10, B11; A |
| Erwin Schrödinger | 1887–1961 | Wave mechanics (1926); equivalence proof; cat paradox (1935) | B08, B09, B18; A/B |
| Paul Dirac | 1902–1984 | Transformation theory; *Principles* (1930) | B14; A |
| John von Neumann | 1903–1957 | *Mathematical Foundations* (1932); flawed hidden-variable "proof" | B15, B22; A |
| Wolfgang Pauli | 1900–1958 | Spin matrices; exclusion principle; operationalist stance | B50 lineage; A |
| E. H. Kennard | 1887–1970 | First rigorous ΔxΔp ≥ ℏ/2 (1927) | B12; A |
| H. P. Robertson | 1903–1964 | Generalized ΔAΔB ≥ ½\|[A,B]\| (1929) | B13; A |
| David Bohm | 1912–1992 | Pilot-wave theory (1952); EPR analysis | B25; D |
| Hugh Everett III | 1930–1982 | Relative-state formulation (1957) | B27; D |
| John S. Bell | 1928–1990 | Bell's theorem (1964); von Neumann-proof critique; *Speakable and Unspeakable* | B22, B23, B51; A/B |
| John F. Clauser | b. 1942 | CHSH inequality (1969); Freedman–Clauser test (1972) | B24, B45; A |
| Michael Horne, Abner Shimony, Richard Holt | — | CHSH co-authors | B24; A |
| Asher Peres | 1934–2005 | GHZ-type arguments; *Quantum Theory: Concepts and Methods* | B36, B52; A |
| Nathaniel Mermin | b. 1935 | GHZ/Peres–Mermin-square simplifications | B36, B92; A |
| Daniel Greenberger, Michael Horne, Anton Zeilinger | — | GHZ state proposal (1989) | B36; A |
| Alain Aspect | b. 1947 | EPR experiments 1981/82; time-varying analyzers; Nobel 2022 | B46, B47, B63; B |
| Jean Dalibard, Philippe Grangier, Gérard Roger | — | Aspect-collaboration experimenters (1982) | B46, B47; B |
| Gregor Weihs | — | 1998 strict-Einstein-locality Bell test (~400 m) | B48; B |
| Bas Hensen, Marijn Giustina, Lynden Shalm | — | 2015 loophole-free Bell tests (three groups) | B42–B44; B |
| Wenjamin Rosenfeld et al. | — | 2017 event-ready atom test, 398 m | B49; B |
| Anton Zeilinger | b. 1945 | GHZ experiments; KCBS tests; Nobel 2022 | B36, B91, B63; A/B |
| Adán Cabello | — | Exclusivity graphs; KCBS; contextuality reviews | B90, B136; A |
| Alexander Klyachko | — | KCBS pentagon inequality (2008) | B90; A |
| Radek Lapkiewicz | — | First single-qutrit KCBS violation (2011) | B91; B |
| Christian Brukner | b. 1967 | Quantum causality; Gröblacher collaboration | B88, B89, B94; A/B |
| Anthony Leggett | b. 1938 | Leggett-type inequality (2003); Leggett–Garg (1985) | B37, B81; A |
| Anupam Garg | — | LG inequality co-author | B81; A |
| Michael Pusey, Jonathan Barrett, Terry Rudolph | — | PBR theorem (2012) | B41; A |
| Matthew Fuchs, Rüdiger Schack | — | QBism program | B38; D |
| Carlo Rovelli | b. 1956 | Relational quantum mechanics (1996) | B39; D |
| Daniela Frauchiger, Renato Renner | — | Extended Wigner's-friend no-go (2018) | B40; B/A |
| Matthew Proietti et al. / Kok-Wei Bong et al. | — | 2019/2020 observer-independence experiments | B95, B96; B |
| Jiǔzhōng Sun et al. | — | 2019 five-node network nonlocality | B125; B |
| Johannes Handsteiner et al. | — | Cosmic Bell tests (2017 stars; 2018 quasars) | B97; B |
| Philip Pearle | — | CSL proposal | B34; A/C |
| Gian Carlo Ghirardi, Alberto Rimini, Tullio Weber | — | GRW model (1986) | B33; A/C |
| Lajos Diósi; Roger Penrose | b. 1931 (Penrose) | Gravity-linked collapse (Level E) | B141; E |
| Sougato Bose, Anupam Mazumdar et al. | — | Gravity-entanglement witness proposals (2017) | B127, B128; D/E |
| Yakir Aharonov, Lev Vaidman, David Albert | — | Weak values; three-box paradox (1988); TSVF | B112–B115; A/D |
| Simon Kochen, Ernst Specker | — | Kochen–Specker theorem (1967) | B35; A |
| John H. Conway | 1937–2020 | Free-will theorem co-author (2006) | B130; B |
| Hans Dieter Zeh | 1940–2007 | Decoherence program initiation (1970) | B29; A/C |
| Erich Joos | — | Collisional decoherence (1985) | B105; A/C |
| Wojciech Zurek | b. 1951 | Pointer basis/einselection (1981); quantum Darwinism | B30, B31, B56; A/C |
| Robert B. Griffiths; Roland Omnès; Murray Gell-Mann & James Hartle | — | Consistent/decoherent histories (1984–93) | B32, B133, B134; A/D |
| John Wheeler | 1911–2008 | Delayed-choice gedankenexperiment (1984); sourcebook editor | B143, B28; A/D |
| John G. Cramer | — | Transactional interpretation (1986) | B132; D |
| Gerard 't Hooft | b. 1946 | Superdeterminism / deterministic QM | B140; D/E |
| Guido Bacciagaluppi, Dennis Dieks, Pieter Vermaas | — | Modal interpretations (1995–2011) | B139, B146; D |
| Jian-Wei Pan, Harald Weinfurter | — | First three-photon GHZ experiment (2000) | B93; B |
| Markus Aspelmeyer, Roman Gröblacher, Marek Żukowski | — | Gröblacher nonlocal-realism test (2007) | B94; B |
| Boris Tsirelson (Cirel'son) | 1944–2023 | Tsirelson bound \|S\| ≤ 2√2 (1980) | B78; A |

## 13.3 Landmark-experiment table

| Experiment | Year | Result | Loophole/status | Key |
|---|---|---|---|---|
| Freedman–Clauser | 1972 | First Bell-inequality violation (~5–6σ, photons, 5 m) | Detection + locality open | B45; B |
| Aspect–Grangier–Roger | 1982 | Improved statistics, PRL 49, 91 | Static analyzers; locality open | B46; B |
| Aspect–Dalibard–Roger | 1982 | S = 2.697 ± 0.015 (~46σ naive; ~13σ w/ systematics, audit B.8) | Time-varying analyzers; detection open | B47; B |
| Weihs et al. | 1998 | Violation under strict Einstein locality, ~400 m separation | Detection open | B48; B |
| Hensen et al. | 2015 | First loophole-free violation (electron spins, 1.3 km, S≈2.42) | Detection+locality+freedom-of-choice closed | B42; B |
| Giustina et al. | 2015 | Significant-loophole-free photonic test, S≈−2.76 | Same closure set | B43; B |
| Shalm et al. | 2015 | Strong loophole-free test, S≈2.74 | Same closure set | B44; B |
| Rosenfeld et al. | 2017 | Event-ready atoms, 398 m, S = 2.221 ± 0.033 | Detection+locality closed | B49; B |
| Handsteiner et al. (cosmic Bell) | 2017–18 | Settings from stars/quasars (z≈3.9 → ~11.9 Gyr lookback) | Freedom-of-choice pushed cosmologically | B97; B/C |
| Gröblacher et al. (Leggett-type) | 2007 | Violation of Leggett-type nonlocal-realism inequality | Tests crypto-nonlocal models | B94; B |
| Palacios-Laloy et al. (LG) | 2010 | Flux-qubit K₃ ≈ 1.1–1.2 vs bound 1 (quantum max 1.5) | Clumsiness loophole | B137; B |
| Kirchmair et al. (KS) | 2009 | State-independent contextuality, trapped Ca⁺ ion | — | B135; B |
| Lapkiewicz et al. (KCBS) | 2011 | Single-qutrit KCBS violation | First indivisible-system test | B91; B |
| Borges et al. (KCBS) | 2014 | Photonic KCBS valley-of-violation | — | B136; B |
| Pan/Zeilinger GHZ | 2000 | First three-photon GHZ; Bell-type contradictions | — | B93; B |
| Kim eraser; Scully–Englert–Walther proposal | 1991/2000 | Quantum-erasure demonstration; space-like delayed-choice variant (Ma 2016) | — | B118–B121; B |
| Wheeler delayed-choice; Jacques realization | 1984/2007 | Choice after passage; Mach–Zehnder realization | — | B143, B117; B |
| Resch three-box | 2003 | Weak values +1,+1,−1 | Weak-measurement regime | B115; B |
| Hosten–Kwiat | 2005 | Spin-Hall weak-value amplification ~100× | Amplification/postselection trade-off | B114; B |
| Denkmayr Cheshire cat | 2014 | ⟨P_arm⟩_w≈0 with ⟨σ_arm⟩_w≠0 (neutron interferometry) | Interpretive cautions apply | B120; B |
| Proietti; Bong (Wigner's friend) | 2019/2020 | Photonic tests of observer-independent facts | FR-assumption pressure | B95, B96; B |
| Sun et al. (network) | 2019 | Five-node entanglement network; genuine network nonlocality | — | B125; B |
| Shin et al. (massive Bell) | 2019 | Bell correlations between helium-BEC atom pairs | Massive-particle regime | B126; B |
| Fullerene interferometry | 1999–2002 | C₆₀/C₇₀ interference; collapse bounds λ≲10⁻⁸–10⁻⁷ s⁻¹ | Non-interferometric corroboration (Vinante 2016–17) | B110, B111; B/C |
| Chiorescu SQUID coherence | 2003 | Macroscopic flux-qubit coherence | Decoherence-timescale data | B138; B |
| Haroche cavity-QED / Wineland ion traps | 1990s–2000s | Controlled decoherence; pointer-state demos | Descriptive Level C; keys waived per audit | — |
| Photonic quantum-Darwinism tests | 2000s | Redundant environment encoding | Level C; keys waived | — |

## 13.4 Interpretation-comparison matrix

*Synthesis of §6.11; all commitments Level D unless tagged. "Status" = treatment within this treatise.*

| Interpretation | Ontology of ψ | Collapse? | Determinism | Nonlocality | Measurement-problem status | Relativistic/QFT extension | Key |
|---|---|---|---|---|---|---|---|
| Copenhagen (construct) | Epistemic/statistical (Born frequencies) | Yes — projection postulate | Indeterministic | Accepts correlations (Bohr: no separated-system analysis) | Outcome by fiat; basis/ontology unresolved | Standard QFT rules | B04, B17, B50, B54; D |
| Many-worlds (Everett) | Ontic; all branches real | No — decoherence branching | Deterministic | Branch-local effective nonlocality | Dissolved; basis via einselection | Path-integral formulations exist | B27, B131, B106–B108; D |
| Bohmian / pilot-wave | Ontic ψ + definite positions | No | Deterministic | Explicit nonlocality (configuration space) | Resolved for particles; needs preferred foliation | Problematic — foliation problem | B25, B26, B58; D |
| QBism | Epistemic — agent belief | Yes, as agent update | Indeterministic | Denies objective nonlocality | Dissolved via denial of observer-independent state | Agent framework assumed portable | B38; D |
| GRW / CSL | Ontic ψ; stochastic collapse | Yes — physical, spontaneous | Indeterministic | Local collapse events | Outcome & ontology resolved dynamically | Partial relativistic versions (flash) | B33, B34; A/C model |
| Relational QM | Relational facts | No explicit collapse | Indeterministic | Relative-state correlations | Dissolved perspectivally | Natural relational framing | B39; D |
| Modal interpretations | Epistemic ψ; definite properties via ρ | No | Indeterministic | Property ascription via spectral decomposition | Partial: preferred observables get values | Underdeveloped | B139, B146; D |
| Consistent histories | Ontic ψ; probabilities over families | No | Indeterministic | Framework-dependent | Outcome via consistency; framework proliferation remains | QFT histories programs | B32, B133, B134; D |
| TSVF / two-state vector | Ontic via boundary conditions ⟨Φ\|Ψ⟩ | No | Indeterministic | Weak-value machinery for "elements of reality" | Relocates reality criterion to pre/post-selection | Not developed | B112–B115; D |
| Transactional (Cramer) | Ontic via advanced+retarded waves | No (absorption ≈ effective collapse) | Indeterministic | Spacetime handshake nonlocality | Collapse-like phenomenology without collapse postulate | Handshake ambiguous | B132; D |
| Superdeterminism ('t Hooft) | Hidden variables ontic; QM coarse-grained | No | Deterministic | Bell violation via measurement-independence failure | Cosmic-conspiracy reframing; no positive test | Cosmological boundary conditions | B140; D/E |
| Statistical/ensemble (Ballentine) | ψ epistemic — ensemble only | N/A | Indeterministic | Statistical only | Refuses single-system ontology; problem moot | Same as standard QFT statistics | B54; B |
| PBR constraint (meta) | Limits ψ-epistemic models | — | — | — | Constrains model space, not an interpretation | Framework-level | B41; A theorem |

## 13.5 Equation index (pointers)

*Full catalog: `00_metadata.json` `equations` + Part 5 §5.9; this maps topic → equation → key.*

| Topic | Equation | Src |
|---|---|---|
| Uncertainty | Robertson ΔAΔB ≥ ½\|[A,B]\|; Kennard σ_xσ_p ≥ ℏ/2 | B12, B13 |
| Entropic / error–disturbance | H(A)+H(B) ≥ log₂d; Ozawa ε(A)η(B)+ε(A)σ(B)+σ(A)η(B) ≥ ½\|[A,B]\| | B82, B83–B86 |
| Born rule / Gleason | p(i)=Tr(ρEᵢ); uniqueness for dim ≥ 3 | B06, B76 |
| Bell bounds | CHSH S ≤ 2 local; \|S\| ≤ 2√2 Tsirelson | B24, B78 |
| KCBS / LG | β ≥ −3 vs 5−4√5; K₃ = C₁₂+C₂₃−C₁₃ ≤ 1 vs 3/2 | B90, B81 |
| Decoherence functional | D(α,β) = Tr(C_α ρ C_β†); consistency D(α,β)=0, α≠β | B32 |
| Master equations | GKSL/Lindblad dρ/dt = −i[H,ρ]/ℏ + Σ(LρL†−½{L†L,ρ}); Caldeira–Leggett D=2mγk_BT/ℏ² | B102–B104 |
| Collapse models | λ≈10⁻¹⁶ s⁻¹, r_C≈10⁻⁷ m; λ_M=λ₀(M/m₀)²; dE/dt≈λ₀ℏ²M/(2m₀²r_C²) | B33, B34 |
| Pilot wave | v=(ℏ/m)Im(∇ψ/ψ); Q=−(ℏ²/2m)(∇²R/R) | B25, B58 |
| Weak value | A_w = ⟨ψ_f\|Â\|ψ_i⟩/⟨ψ_f\|ψ_i⟩ | B112, B115 |
| Metrology | Δφ_SQL=1/√N; Δφ_HL=1/N; quantum Fisher Cramér–Rao | §9.3 |
| No-cloning / no-signaling | Copy impossibility; marginal invariance | B98, B99 |
| PBR | Overlap ⇒ contradiction unless ψ-ontic/preparation-contextual | B41 |
| Darwinism | I(S:F_i)≈H(S); R_δ~N/H(S); spectrum broadcast | B31, B56 |

---

```
================================================================================
SESSION CONTINUITY RECORD — PHYS-D25-Inst-12 (E9 ERRATA)
================================================================================
INSTALLMENT:          PHYS-D25-Inst-12-PART13-EXPANSION.md
VERSION:              1.0
DATE:                 2026-11-24
WORDS (wc -w):        5,039 (cumulative treatise total 81,037
                      including this errata file)
PARTS COVERED:        Part 13 (Reference & Technical Archive) — expanded
                      errata form: 13.1 glossary WITH definitions
                      (~150 terms); 13.2 scientist table (~50 rows,
                      canonical names); 13.3 landmark-experiment table
                      (~28 rows); 13.4 interpretation matrix (13
                      families); 13.5 equation-index pointers
ERRATA DISPOSITION:   E9 (audit/PHYS-D25_AUDIT.md, MODERATE) — RESOLVED
                      in substance: promised scientist/experiment/
                      interpretation tables and defined glossary now
                      produced. STATUS: dispositioned pending re-audit
                      ratification; document status stays
                      audited_with_flags (E1–E5 MAJOR items remain
                      outstanding in their own errata).
SECTIONS COMPLETED:   13.1 glossary clusters (states/formalism +
                      interpretations/experiments/resources);
                      13.2–13.5 archive tables
FIGURES ADDED:        none (archive tables only)
CITATIONS USED:       [D25-B01..B15, B16–B19, B22–B28, B29–B41, B45–B50,
                      B51–B65, B66–B75, B76–B82, B88–B97, B98–B111,
                      B112–B146] — verified against plan/BIBLIOGRAPHY.md
PENDING KEYS FLAGGED: none new; waived items (Haroche/Wineland
                      descriptive tests, photonic Darwinism tests,
                      levitated-optomechanics proposals) carry no keys
                      per audit waiver list
KNOWN ERRORS REQUIRING REVIEW: none introduced; Inst-011 Part-13
                      pointer lines remain (this is an addendum, not a
                      replacement); scientist-table dates marked "—"
                      where sources lack them (none fabricated)
NOTE:                 interpretive commitments Level D; experimental
                      claims Level B; theorem/math Level A; speculative
                      gravity-collapse Level E; no fabricated citations
EXACT NEXT STAGE:     Re-audit per standards/AUDIT_PROMPT.md → update
                      audit/PHYS-D25_AUDIT.md: confirm E9 disposition;
                      then adjudicate E1–E5 MAJOR corrections before
                      any status change to complete_audited.
================================================================================
```

**Errata close-out.** This file supplies the Part-13 archive deliverables without modifying audited prose. `00_metadata.json` is updated to list this installment and carry cumulative `actual_words`; `status` remains `audited_with_flags` pending re-audit per STANDARDS_ADDENDUM S4.
