---
title: "PHYSICS DOMAIN 44 — ATOMIC, MOLECULAR AND OPTICAL EXPERIMENTAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D44-amo-experimental/installments/PHYS-D44-Inst-11.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D44
department: "IX — Experimental, Computational and Applied Physics"
domain_number: 44
domain_title: "Atomic, Molecular and Optical Experimental Physics"
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "~7,500 (this installment; cumulative count maintained in"
---
# PHYSICS DOMAIN 44 — ATOMIC, MOLECULAR AND OPTICAL EXPERIMENTAL PHYSICS

```
DOCUMENT ID:            PHYS-D44
DEPARTMENT:             IX — Experimental, Computational and Applied Physics
DOMAIN NUMBER:          44
DOMAIN TITLE:           Atomic, Molecular and Optical Experimental Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      ~7,500 (this installment; cumulative count maintained in
                        00_metadata.json — wc -w)
COMPLETION STATUS:      IN PROGRESS — Installment 11 of 12 planned
ACADEMIC LEVEL:         Postgraduate / research monograph
PREREQUISITE KNOWLEDGE: Parts 1–10 complete — mathematics, equations, models,
                        phenomena, apparatus inventory (Part 8), applications
                        (Part 9), and frontier topics (Part 10)
PRIMARY SUBJECTS:       Comparative analysis against neighboring domains
                        (D15, D18/D19, D20, D24, D41, D04), open problems and
                        research frontiers (clocks, entanglement-enhanced
                        metrology, large-scale atom interferometry, quantum
                        simulation, molecular precision physics, decoherence,
                        fundamental-constant variation, quantum-limited
                        measurement engineering, future facilities), and the
                        reference/technical archive (glossary, indices,
                        constants, units, instrument tables, timeline,
                        scientists, experiments, facilities, textbooks, data
                        tables) — Parts 11–13
RELATED DOMAINS:        PHYS-D04, D15, D18, D19, D20, D24, D41 (boundary audits);
                        all related domains per 00_metadata.json
MATHEMATICAL REQUIREMENTS: SQL vs Heisenberg phase-estimation scaling;
                        Allan-deviation and uncertainty-budget arithmetic;
                        unit-conversion conventions (frequency ↔ wavelength ↔
                        energy, E_r ↔ temperature)
EXPERIMENTAL REQUIREMENTS: Reference archive of apparatus performance
                        envelopes compiled from Parts 8–10
PRIMARY SOURCES:        [D44-B15, B35–B38, B41, B46–B50, B53, B62, B66–B68,
                        B71–B87, B88–B93, B96–B99]
SECONDARY SOURCES:      [D44-B54–B61, B69, B74, B75, B80, B81, B91, B94, B95]
KNOWN LIMITATIONS:      Installment 12 pending (Parts 14–15: critical synthesis,
                        annotated bibliography). Carried flags: entanglement-
                        enhanced AI Level D; quantum repeaters Level D;
                        photon-mass Level D; nuclear clock ²²⁹Th C/D; Majorana
                        characterization, fermionic FQH, space combs,
                        macroscopic superpositions Level D; Efimov
                        non-identical Level C; Mott U/J Level B; Bertsch ξ
                        Level B/C; Schawlow–Townes prefactor Level B;
                        anomalous ion heating Level B; 2024–2025 Nobel
                        verification now resolved via B99; corpus_index regen
                        pending
NEXT INSTALLMENT:       PHYS-D44-Inst-12.md (Parts 14–15 per TOC_AND_ALLOCATION.md —
                        critical synthesis + annotated bibliography)
```

**Installment:** 11 · **Parts covered:** Parts 11–13 (§§11.1–13.12; **Parts 11–13 complete**) · **Evidence classification:** Level A–E tags applied inline per STANDARDS_ADDENDUM S2, with source class `[D44-Bnn]` referencing `plan/BIBLIOGRAPHY.md`.

---

# PART 11 — COMPARATIVE ANALYSIS

Parts 1–10 built D44 bottom-up. Part 11 turns sideways: the purpose of a domain boundary is to prevent either duplicated treatment or orphaned topics. The rule this treatise has followed throughout is now stated explicitly — **a topic belongs to D44 when the deliverable is an apparatus, a method, or a measurement; it belongs to the theory domain when the deliverable is a state, a prediction, or a formalism.** Every boundary below is drawn on that rule, and §11.7 audits it.

## 11.1 D44 vs D15 — Modern and Quantum Optics

D15 owns the quantum theory of light: field quantization, density-matrix formalism, master equations, squeezed-state and entangled-state theory, homodyne/heterodyne detection theory (Level A; [D44-B56], [D44-B57], [D44-B58]). D44 owns everything upstream and downstream of that formalism that is *built and operated*: the SPDC source that makes photon pairs, the HOM interferometer measuring indistinguishability, the balanced detector realizing shot-noise measurement, the PNRD resolving photon number, the squeezed-light source injected into an interferometer's dark port, and the memory medium storing the state (Level A; [D44-B50], [D44-B80], [D44-B81]). Boundary cases are instructive: the *derivation* of squeezing operators lives in D15; the *parametric down-conversion cavity, phase-matching geometry, and lock electronics* producing squeezing live here ([D44-B49], [D44-B56]). EIT follows the same division — coherent-population-trapping theory in D15; the vapor cell, control-laser stabilization, and storage-time characterization in §8.16/§10.8 (Level A; [D44-B81]).

## 11.2 D44 vs D18/D19 — Atomic and Molecular Physics

D18 owns atomic structure — energy levels, selection rules, fine/hyperfine structure, QED corrections, isotope shifts — and D19 owns molecular structure — potential energy surfaces, rovibrational levels, reaction dynamics theory (Level A; [D44-B55], [D44-B67], [D44-B68]). D44 owns the instruments that *measure* those structures: the beam source, the laser whose linewidth and frequency reference set spectral resolution, the saturated-absorption/MTS/Ramsey apparatus resolving the line, and the detector — fluorescence, REMPI, VMI, COLTRIMS — converting spectrum into data (Level A; §8.6–8.11, [D44-B64], [D44-B65], [D44-B83], [D44-B84]). The canonical example: D18 computes the Cs hyperfine frequency 9,192,631,770 Hz from QED; D44 builds the fountain realizing it and budgets its systematics (§8.5, §9.1; Level A). Molecular theory (D19) predicts Franck–Condon factors for photoassociation; D44's crossed-beam apparatus and REMPI detection measure them (Level B; [D44-B23], [D44-B24]). The rule again: calculation → D18/D19; realization → D44.

## 11.3 D44 vs D20 — Quantum Mechanics

D20 owns the formalism — Hilbert-space axioms, measurement theory, entanglement, decoherence models, Bell's theorem as a theorem (Level A; [D44-B56]). D44 owns the experiments that *test* the formalism: the first MOT, the first BECs, the first Bell-test violations, the first loophole-free Bell tests, the trapped-ion gate demonstrations (Level A; [D44-B18]–[D44-B20], [D44-B25]–[D44-B29], [D44-B46], [D44-B48]). §7.8 treated Bell-test phenomenology — CHSH, the three loopholes, entanglement swapping, device-independent randomness — at the level of what the experiment must control: detection efficiency, locality, freedom-of-choice (Level A; [D44-B26]–[D44-B29], [D44-B51], [D44-B52]). Decoherence *theory* is D20/D15 territory; decoherence *measurements* — matter-wave interferometry at increasing mass, collapse-model tests, macroscopic-superposition proposals (§10.14, §12.6) — are D44 (Level B for demonstrations, Level D for proposals; flagged). The one place D44 touches interpretational questions is what the apparatus can and cannot distinguish — e.g., a Majorana-like bound state vs. a true non-Abelian anyon (§10.13, Level C/D) — where the physics is inseparable from the measurement signature.

## 11.4 D44 vs D24 — Quantum Information Physics

D24 owns quantum-information theory: qubit formalism, gate sets, error-correction codes and thresholds, repeater protocols, QKD security proofs (Level A). D44 owns the hardware those abstractions run on: surface-electrode Paul traps, shuttling electronics, sympathetic-cooling lasers, and two-qubit gate demonstrations for ions (§8.10, §10.6; [D44-B25], [D44-B35]–[D44-B37], [D44-B48]); optical tweezer arrays, Rydberg-blockade gates, and rearrangement protocols for neutral atoms (§8.12, §10.7; [D44-B46], [D44-B47]); and memory media, storage protocols, and detection chains for photonic qubits (§8.13, §10.8; [D44-B80], [D44-B81]). This is the sharpest boundary in the corpus: a surface-code threshold theorem is D24 mathematics; whether a ⁹Be⁺ two-qubit gate reaches 99.9% fidelity is a D44 measurement — and that fidelity record (Gaebler et al. 2018; [D44-B48]) is precisely the number D24's threshold analysis consumes (Level A). Quantum memories sit on the boundary: the DLCZ protocol and repeater architecture are D24; the EIT vapor cell, AFC crystal, and their storage-time/efficiency/fidelity characterization are D44 (§10.8; Level B demonstrated, Level D repeaters; carried flag).

## 11.5 D44 vs D41 — Experimental Physics

D41 owns generic experimental method: statistics, uncertainty propagation, calibration, data acquisition, systematic-error taxonomy, instrumentation principles (Level A). D44 assumes that method and applies it to a specific object class — atoms, molecules, ions, photons — with apparatus that has no analog elsewhere: frequency combs, optical lattices, MOTs, Paul traps, attosecond beamlines, COLTRIMS reaction microscopes. The division is cleanest in reverse: D41's worked examples are generic (a pendulum, a voltmeter); D44's are domain-specific (an optical-clock systematic budget, an atom-interferometer phase noise floor). Where D44 deviates from generic practice — e.g., Dick-effect noise in fountain clocks (§8.5), radiation trapping in dense MOTs (§7.3), anomalous ion heating in Paul traps (§8.10, carried flag Level B) — the deviation is itself AMO-specific and documented here rather than in D41.

## 11.6 D44 vs D04 — Dimensional Analysis and Physical Measurement

D04 owns the SI, the metrological traceability chain, uncertainty budgets at the GUM level, and dimensional analysis (Level A; [D44-B88]). D44 owns the *realizations*: the Cs fountain that defines the second, the optical lattice clocks and single-ion clocks that are secondary representations ([D44-B90]), the frequency comb that transfers optical frequencies to the RF domain, and the atom interferometer that realizes length/mass/gravity measurements in SI-traceable units (Level A; §8.4–8.5, §9.1–9.3). The boundary mirrors the metrology community's own distinction: D04 defines what a second *is* and how to propagate uncertainty; D44 builds and characterizes the standards that *embody* it. Optical clocks' 10⁻¹⁸ fractional uncertainties and the BIPM secondary-representation list are cited at the level of demonstrated values ([D44-B72], [D44-B73], [D44-B88], [D44-B90]) without re-deriving GUM machinery — that derivation is D04's (Level A; flagged boundary).

## 11.7 Cross-reference audit table

| Topic | Theory home | Experimental home | What D44 retains |
|---|---|---|---|
| Squeezed light / HOM | D15 | **D44** (§8.13, §10.9) | Sources, interferometers, detectors, injection into other interferometers |
| Bell inequalities / loopholes | D20, D15 | **D44** (§7.8, §2.11) | Experiment design, detection-efficiency budgets, randomness extraction |
| QEC codes / thresholds | D24 | **D44** (§10.6, §10.7) | Physical qubits, gate fidelities, error budgets per platform |
| Quantum memories (DLCZ/EIT theory) | D24, D15 | **D44** (§10.8) | Memory media, storage times, efficiencies, multiplexing hardware |
| Atomic/molecular structure | D18, D19 | **D44** (§8.9–8.11) | Spectrometers, beam sources, detectors, clocks as realizations |
| BEC many-body physics | D20, D25, D26 | **D44** (§8.12, §9.5, §10.5) | Production recipes, lattice loading, imaging, simulation mapping |
| Topological bands / FQH | D25, D26 | **D44** (§10.12–10.13) | Synthetic gauge-field apparatus, Chern-number measurement |
| eEDM / parity violation | D25, D19 | **D44** (§10.11) | Molecular beams, state preparation, EDM-sensitive readout |
| Casimir / fifth-force theory | D04, D03 | **D44** (§8.15, §10.10) | Force apparatus, Yukawa-parameter scans |
| Quantum metrology (SQL/HL) | D24, D04 | **D44** (§12.2, §12.8) | Real interferometers/squeezed states and their measured noise |
| Gravitational-wave detection | D35 | **D44** (boundary only) | Squeezed-light injection technique; detector physics → D35 |
| Laser physics formalism | D15, D42 | **D44** (§3, §8.2–8.4) | Cavity design, stabilization loops, comb electronics |
| FEL / X-ray sources | D45 | **D44** (boundary only) | HHG/attosecond table-top sources; facility FELs → D45 |

*Audit result:* no orphaned topics found; every Part-10 frontier item has a declared theory home. The recurring pattern — D44 cites theory at working-formula level and owns apparatus, measurement, and characterization — is consistent across all twelve rows (Level A for the boundary assignments themselves, as editorial determinations).

**Figure D44-11.1 — Domain-boundary map (schematic).** A horizontal axis of experimental capability (source → control → measurement → application) against vertical lanes for D15 (light theory), D18/D19 (structure), D20 (QM formalism), D24 (QIT), D04 (metrology), D41 (generic method). Shaded boxes mark where D44 sits: it spans source/control/measurement for photon and atom objects; theory lanes (D15, D20, D24) terminate at the interface where an apparatus parameter (finesse, gate fidelity, storage time) is delivered. (Description fixed; to be rendered in the Part-13 archive pass if figures are produced.)

---

# PART 12 — OPEN PROBLEMS & RESEARCH FRONTIERS

Part 10 described the frontier as it stands; Part 12 organizes what is *unresolved* — problems where the gap between demonstrated capability and goal is itself the physics. Each subsection states the problem, the current demonstrated level, the target, and the blocking technical issue, with evidence levels per S2. Carried flags are consolidated at the end.

## 12.1 Optical-clock accuracy and stability frontiers

The demonstrated frontier is fractional uncertainty below 10⁻¹⁸ for optical lattice clocks (Sr, Yb) and single-ion clocks, with comparisons reaching parts in 10¹⁹ in favorable cases (Level A; [D44-B72], [D44-B73], [D44-B90]). The open problems are systematic, not statistical: blackbody-radiation shift control at 10⁻¹⁹ requires cryogenic environments or dynamic decoupling still being characterized (Level B; [D44-B72]); "magic"-wavelength lattice-shift cancellation retains sensitivity to lattice geometry (Level B; [D44-B38], [D44-B73]); and the Dick effect — aliasing of local-oscillator noise through interrogation dead time — dominates several budgets and motivates zero-dead-time schemes in development (Level B; [D44-B72]). Below 10⁻¹⁸ the field faces a choice: engineering (better cavities, samples, budgets) versus new physics — nuclear clocks, highly charged ions, entanglement-enhanced ensembles — each carrying readiness flags (²²⁹Th C/D; HCI Level B demonstrated; entanglement Level D; carried flags; [D44-B72]–[D44-B74], [D44-B76]). The unresolved question is whether optical clocks can become *primary* standards — the 2019 SI redefinition fixed the second on Cs; optical clocks remain secondary representations whose uncertainties must improve another order of magnitude first (Level A; [D44-B88], [D44-B90]).

## 12.2 Entanglement-enhanced metrology

The standard quantum limit for uncorrelated N atoms is Δφ ~ 1/√N; entangled states — spin squeezing, GHZ — promise Δφ ~ 1/N, a √N improvement that for N ~ 10⁶ is three orders of magnitude. Demonstrated reality is more modest: ~10–20 dB squeezing below SQL in atomic ensembles, used to enhance clocks and magnetometers at proof-of-principle level, with gain degraded by decoherence and readout noise (Level B for squeezing; Level D for Heisenberg-limited operation at scale; carried flag; [D44-B76]). Blocking problems: (i) entanglement decoheres on the same timescale the signal accumulates; (ii) detection noise swamps the squeezed quadrature; (iii) the √N gain must exceed the technical noise floor, pushing requirements toward the large-N regime where control is hardest (Level D; flagged). **Worked Example D44-12.2 — SQL vs Heisenberg phase estimation in a clock.** N = 10⁶ atoms, T = 1 s, ν₀ = 429 THz (Sr). Uncorrelated: σ_y(1 s) ≈ 1/(2πν₀T√N) = 1/(2π × 4.29×10¹⁴ × 10³) ≈ 3.7×10⁻¹⁹ per shot — already at demonstrated clock level, which is why real clocks are technical-noise limited above ~10 s averaging (Level A; [D44-B72]). Heisenberg-limited (perfect GHZ): σ_y improves by √N = 10³ to ~4×10⁻²² — requiring a GHZ state of 10⁶ atoms held for 1 s, far beyond demonstrated coherence (best entangled-clock demonstrations use N ≲ 10²–10³; Level B; [D44-B76]). Practical middle ground — 10 dB squeezing (ξ² ~ 0.1) — gives ~3× improvement over SQL; whether it survives at clock interrogation times is open (Level D; flagged). Unit check: ν₀T dimensionless ✓; σ_y dimensionless ✓.

**Figure D44-12.1 — Quantum-limited phase-estimation scaling (schematic).** Log–log plot of minimum measurable phase Δφ vs atom number N: shot-noise/SQL line Δφ = 1/√N (slope −1/2), Heisenberg line Δφ = 1/N (slope −1), and a shaded band marking the demonstrated region (spin squeezing to ~10–20 dB, N ≲ 10³–10⁴ effective). Annotate the crossover where technical noise floors (Dick effect, laser noise) exceed projection noise — the regime where entanglement gives no benefit until technical noise is suppressed first. (Description fixed; to be rendered in the Part-13 archive pass if figures are produced.)

## 12.3 Large-scale atom interferometry

Atom interferometers progressed from cm-baseline proof-of-principle (Kasevich–Chu 1991; [D44-B34]) through 10-m towers to the proposed 100-m class: MAGIS-100 (Fermilab, under construction), ELGAR (European proposal), AION (UK), ZAIGA (China) (§10.14; [D44-B66], [D44-B75]). Open problems are instrumental at scale: vibration isolation for sub-µGal sensitivity at 100-m baselines; wavefront-aberration and Coriolis systematics growing with baseline; and the target GW band (0.1–10 Hz) sits between LIGO's high-frequency and LISA's low-frequency windows (Level B for proposals/hardware, Level D for GW sensitivity; flagged). For fundamental physics the goals are η ~ 10⁻¹⁵–10⁻¹⁷ equivalence-principle tests and macroscopic-scale QM tests; MICROSCOPE's η = (−1.5 ± 2.3)×10⁻¹⁵ remains the space-based record ([D44-B43]; Level A). The unresolved question is whether these instruments reach projected sensitivity in a real environment — source, interferometer, and detection must all perform near-ideally — or whether systematic floors (gravity gradients, magnetic gradients, wavefront errors) cap sensitivity above the projection-noise limit (Level D; flagged).

## 12.4 Quantum simulation frontiers

Analog simulators with ultracold atoms have demonstrated Bose–Hubbard physics, the superfluid–Mott transition, synthetic gauge fields, Hofstadter spectra, Chern bands, many-body localization, and small-scale lattice gauge theories (§9.5, §10.5, §10.12–10.13; [D44-B19], [D44-B22], [D44-B77], [D44-B78]). Open problems: (i) *error mitigation without error correction* — analog simulators have no QEC; the field relies on extrapolation, symmetry verification, and noise-aware reconstruction, all still heuristic (Level D; flagged); (ii) *scale* — current systems reach ~10²–10³ sites with single-site resolution in quantum-gas microscopes, far short of the sizes needed for some gauge-theory and high-Tc analogs (Level B; [D44-B77]); (iii) *fermionic sign problem avoidance* is the selling point but unproven for problems where classical methods struggle but haven't failed (Level D; flagged); (iv) *dynamics* — quench dynamics, prethermalization, and entanglement growth are measured but not controlled to the precision needed to discriminate between theoretical predictions (Level B; [D44-B77]). The deepest open question is whether analog simulation can ever be *certified* — a verification protocol distinguishing correct simulation from a plausible-looking wrong answer, the analog of QEC's threshold for digital machines (Level D; flagged).

## 12.5 Molecular precision physics

Ultracold polar molecules (KRb, NaK, RbCs) progressed from first quantum-degenerate samples (Ni et al. 2008; [D44-B23]) through STIRAP ground-state transfer (Ospelkaus et al. 2010; [D44-B24]) to tweezer arrays of individual molecules and molecule-based simulators (Level A/B; [D44-B23], [D44-B24], [D44-B47]). Open problems: (i) *collisional stability* — chemically reactive molecules are lost on contact; non-reactive species are stable but have smaller dipole moments; microwave shielding is demonstrated but adds decoherence (Level B; [D44-B47], [D44-B68]); (ii) *molecular clocks* — SrF, YO, CaF have demonstrated long coherence and approach eEDM-competitive sensitivity, but systematic budgets (blackbody polarizability shift, Zeeman shifts) are less mature than atomic clocks (Level B; [D44-B68]); (iii) *eEDM and parity violation* — current |d_e| ≲ 10⁻²⁹ e·cm limits (ThO, HfF⁺) constrain new physics, but the Standard Model prediction (~10⁻³⁸ e·cm) is far below reach; ¹³⁷BaF parity violation is proposed but undemonstrated (Level A for limits, Level C/D for BaF; flagged; [D44-B23], [D44-B68]). The unresolved question is whether molecular precision experiments reach the sensitivity where new physics *must* appear, or whether the required improvements are asymptotically out of reach (Level D; flagged).

## 12.6 Decoherence and macroscopic quantum superpositions

Matter-wave interferometry has demonstrated superpositions of molecules up to ~10⁴ amu and BEC interference at macroscopic scales; proposals extend to nanoparticles, micromechanical oscillators, and levitated dielectrics (§10.14; Level B for molecular interferometry, Level D for massive-object proposals; flagged). Open problems: (i) *decoherence mechanisms* — collisional, thermal-photon, and gravitational decoherence are probed but not isolated at the level needed to test collapse models (Level B; [D44-B75], [D44-B76]); (ii) *the quantum–classical boundary* — where a superposition becomes a classical mixture depends on the decoherence model, itself under test (Level D; flagged); (iii) *quantum Darwinism* — whether redundant environment encoding explains classicality — is a theoretical framework (D20/D15) with experimental tests only at small scale (Level D; flagged). The deepest open problem is whether any experiment can distinguish standard quantum mechanics from a collapse model — the required mass/coherence-time combinations are at or beyond current technology, and predicted effect sizes are tiny (Level D; flagged).

## 12.7 Fundamental-constant variation

Optical clocks constrain α (fine-structure constant) and μ = m_p/m_e drift at ~10⁻¹⁷–10⁻¹⁶/yr from Yb⁺/Cs, Al⁺/Hg⁺, and Sr/Yb lattice comparisons (Level A; [D44-B39], [D44-B40], [D44-B74]). Open problems: (i) *systematic limits* — clock-ratio measurements share the absolute-clock systematics (BBR, lattice shifts, Dick effect); 10⁻¹⁸/yr sensitivity needs the §12.1 improvements (Level B; [D44-B72]); (ii) *dark-matter searches* — ultralight dark matter couples to constants and appears as transient clock-frequency shifts; current searches constrain specific couplings over part of parameter space, and several claimed anomalies remain at low significance (Level C/D; [D44-B74]); (iii) *spatial variation* — clock networks search for position-dependent variation but are too sparse and short-baseline for the relevant scales (Level D; [D44-B74]). The unresolved question is whether null results mean constants are truly constant, or whether sensitivity remains orders of magnitude below where new physics must appear (Level D; flagged).

## 12.8 Quantum-limited measurement engineering

SQL is not a fundamental limit — it is the limit for *uncorrelated* probes. Back-action evasion, QND measurements, and variational readout can beat SQL in specific configurations; squeezed light does this routinely in GW detectors (LIGO injects ~3 dB squeezed vacuum; [D44-B49]). Open problems: (i) *Heisenberg-limited scaling at scale* — the 1/N advantage requires entanglement surviving the measurement time and read out without added noise; demonstrated squeezing gives ~10–20 dB, not the orders-of-magnitude needed for transformative gains (Level B; [D44-B76]); (ii) *QEC for metrology* — error correction can protect sensors from decoherence and extend interrogation time, but qubit overhead is prohibitive for current hardware (Level D; flagged); (iii) *quantum-limited detection chains* — APDs, TESs, and SNSPDs have distinct efficiency/jitter/noise trade-offs; the detector is often the bottleneck (Level B; [D44-B80]). The unresolved engineering problem is integrating these techniques into a *deployable* sensor that beats SQL by a useful margin in a real environment, not just a laboratory demonstration (Level D; flagged).

## 12.9 Future facilities

Next-generation AMO instruments are being built or proposed: XFELs and high-repetition attosecond beamlines, SNSPD arrays and TES microcalorimeters, large-scale trapped-ion and neutral-atom quantum computers targeting fault tolerance, and space missions (optical clocks on satellites, space atom interferometers, deep-space quantum networks) (§9.8, §10.14; [D44-B74], [D44-B75], [D44-B80], [D44-B81]). Open problems: (i) *facility scale* — 100-m interferometers, space missions, and fault-tolerant computers require multi-decade funding and coordination; history shows such facilities take decades from proposal to operation (Level A for precedent; Level D for AMO timelines; flagged); (ii) *technology transfer* — laboratory demonstrations must survive transition to fielded instruments where size, power, and robustness matter; the lab-to-field gap is where most quantum technologies currently fail (Level B; [D44-B80], [D44-B81]); (iii) *convergence* — boundaries with condensed-matter devices, accelerator physics, and biophysics are blurring; future facilities will be inherently interdisciplinary (Level D; flagged). The unresolved question is whether the field sustains its current rate of progress — the last decade saw orders-of-magnitude gains in clock stability, detector efficiency, and gate fidelity, but the easy gains are harvested; the next requires fundamentally new techniques, not just better engineering (Level D; flagged).

**Carried flags (consolidated):** entanglement-enhanced AI Level D; quantum repeaters Level D; photon-mass limits Level D; nuclear clock ²²⁹Th C/D; Majorana characterization Level C/D; fermionic FQH at scale Level C/D; space comb missions Level D; macroscopic superpositions Level D; Efimov non-identical Level C; Mott U/J Level B; Bertsch ξ ≈ 0.376 Level B/C; Schawlow–Townes prefactor Level B; anomalous ion heating Level B; quantum-limited measurement engineering Level D; analog-simulator certification Level D; molecular eEDM/parity-violation Level C/D; large-scale AI systematic floors Level D; quantum simulation fault-tolerance Level D; fundamental-constant variation Level C/D; 2024–2025 Nobel verification resolved via B99 (Hopfield/Hinton 2024; Clarke/Devoret/Martinis 2025 Josephson-junction macroscopic quantum tunneling — outside AMO scope but completes timeline).

---

# PART 13 — REFERENCE & TECHNICAL ARCHIVE

This part is the treatise's lookup layer: glossary, indices, constants, units, performance tables, timeline, and source lists. All values are drawn from Parts 1–10 and the verified bibliography; where a value is approximate or convention-dependent, the level tag is retained.

## 13.1 Glossary (~60 terms)

**AC Stark shift / light shift** — energy shift of an atomic level due to the oscillating electric field of light; used for dipole traps and systematic budgets (§4.6, §5.5). **Allan deviation** — σ_y(τ), the standard frequency-stability metric for clocks and oscillators (§4.9, §8.4). **AFC (atomic frequency comb)** — photon-echo quantum-memory protocol using a spectrally periodic absorption profile (§10.8). **Attosecond** — 10⁻¹⁸ s; the timescale of electron dynamics; pulses produced by HHG (§10.1). **BBR shift** — blackbody-radiation shift of clock transitions; a leading systematic at 10⁻¹⁹ level (§8.5, §12.1). **BEC** — Bose–Einstein condensate; macroscopic occupation of the motional ground state (§7.6, §8.12). **BR (Bloch–Rabi)** — oscillation between internal states driven by a resonant field; the basis of clock interrogation (§5.2). **CEP** — carrier-envelope phase; the offset between pulse envelope and carrier crest; critical for few-cycle pulses (§10.2). **CHSH** — Clauser–Horne–Shimony–Holt inequality; the standard Bell-test observable (§7.8). **Clock transition** — a narrow, first-order-insensitive atomic transition used for frequency standards (§8.5, §9.1). **CMOT** — compressed MOT; a MOT operated at higher field gradient and detuning for denser samples (§7.4). **COLTRIMS** — cold-target recoil-ion momentum spectroscopy; 4π coincidence detection of ions and electrons (§8.9). **CPA** — chirped-pulse amplification; the standard high-intensity ultrafast architecture (§7.10, §10.2). **CSAC** — chip-scale atomic clock; a MEMS-fabricated vapor-cell clock (§8.16). **Dicke effect** — decoherence of an ensemble due to inhomogeneous broadening across the sample; also "Dicke narrowing" when motion averages it out (§4.x, §8.9). **Dick effect** — aliasing of local-oscillator frequency noise through the dead time between clock interrogations (§8.5, §12.1). **DLCZ** — Duan–Lukin–Cirac–Zoller protocol; spontaneous-Raman entanglement generation for quantum repeaters (§10.8). **EIT** — electromagnetically induced transparency; coherent control of absorption enabling slow light and quantum memory (§8.16, §10.8). **Efimov state** — universal three-body bound state appearing at geometric series of scattering lengths (§7.6, carried flag Level C for non-identical). **Eötvös parameter** — η = 2(a₁−a₂)/(a₁+a₂), the dimensionless measure of equivalence-principle violation (§5.15). **Feshbach resonance** — magnetically tunable scattering resonance enabling interaction control and molecule formation (§8.11, §9.5). **Finesse** — ℱ = FSR/Δν_cav, the effective number of round trips in an optical cavity (§5.6). **FQH** — fractional quantum Hall effect; topological state with fractional charge/anyons (§10.12). **GHZ state** — Greenberger–Horne–Zeilinger maximally entangled state; enables Heisenberg-limited metrology (§10.6, §12.2). **HOM dip** — Hong–Ou–Mandel interference; the two-photon bunching minimum used to measure indistinguishability (§7.7). **HCI** — highly charged ion; offers narrow VUV transitions and α-sensitivity for clocks (§10.4). **HHG** — high-harmonic generation; the three-step strong-field process producing attosecond pulses (§10.1). **Lamb–Dicke parameter** — η = k√(ℏ/2mω); the ratio of recoil to trap frequency; resolved-sideband regime requires η²(2n̄+1) ≪ 1 (§5.10). **Lattice clock** — optical clock using atoms trapped in an optical lattice at a magic wavelength (§8.5). **MOT** — magneto-optical trap; laser cooling + magnetic quadrupole field (§7.4). **Mott insulator** — interaction-driven insulating phase in optical lattices at integer filling (§7.6, carried flag Level B for U/J). **ODE** — optical dipole trap; far-detuned focused beam trapping atoms by AC Stark shift (§4.6, §5.5). **OPCPA** — optical parametric chirped-pulse amplification; broadband, CEP-stable ultrafast architecture (§10.2). **Paul trap** — RF quadrupole ion trap; the workhorse of trapped-ion physics (§8.10). **PDH** — Pound–Drever–Hall locking; the standard high-bandwidth laser-to-cavity lock technique (§8.3). **PEPICO** — photoelectron–photoion coincidence; coincident detection of photoelectrons and fragment ions (§8.9). **PNRD** — photon-number-resolving detector; distinguishes 0,1,2,… photons (§8.13). **QND** — quantum nondemolition measurement; a measurement that does not perturb the measured observable (§12.8). **QZE** — quantum Zeno effect; measurement-induced freezing of evolution (§7.x). **Ramsey spectroscopy** — separated-oscillatory-field method giving the narrowest linewidths for given interrogation time (§8.9, §5.8). **REMPI** — resonance-enhanced multiphoton ionization; state-selective molecular detection (§8.9). **Rydberg blockade** — the suppression of Rydberg excitation within a blockade radius; the basis of neutral-atom gates (§10.7). **Saturated absorption** — Doppler-free spectroscopic technique using a counterpropagating pump beam (§8.9). **SERF** — spin-exchange-relaxation-free magnetometer; the most sensitive room-temperature atomic magnetometer (§8.16). **Sisyphus cooling** — sub-Doppler cooling via optical pumping into light-shifted potentials (§7.3). **SNR** — signal-to-noise ratio; detection figure of merit (§5.14). **SPDC** — spontaneous parametric down-conversion; the standard entangled-photon-pair source (§7.7, §8.13). **SQL** — standard quantum limit; the 1/√N noise floor for uncorrelated quantum probes (§12.2, §12.8). **STIRAP** — stimulated Raman adiabatic passage; coherent population transfer between molecular states (§8.11, §4.15). **Tweezer array** — array of tightly focused optical traps assembling single atoms/molecules (§8.12, §10.7). **VMI** — velocity-map imaging; projection of 3D momentum distributions onto a 2D detector (§8.9). **VSCPT** — velocity-selective coherent population trapping; sub-recoil cooling via dark states (§7.3). **Yukawa potential** — V(r) = −Gm₁m₂(1+αe^(−r/λ))/r; the parametrization of short-range fifth-force searches (§5.15, §10.10).

## 13.2 Equation index

The authoritative equation catalog is §5.16 (Part 5), which consolidates all numbered equations by section. Key indices:

| Eq. ref | Content | § | Level |
|---|---|---|---|
| E = hν = ℏω = hc/λ | Photon energy–frequency–wavelength | 5.1 | A |
| g₁B₁₂ = g₂B₂₁; A₂₁ = (8πhν³/c³)B₂₁ | Einstein coefficients | 5.1 | A |
| I_sat = πhcΓ/(3λ³) | Saturation intensity | 5.1 | A/B |
| ρ_ee = (s/2)/(1+s+(2Δ/Γ)²) | Steady-state excited fraction | 5.2 | A |
| δ_AC = Ω²/(4Δ) | AC Stark shift | 5.2 | B |
| α = −8ℏk²(Δ/Γ)s₀/[1+s₀+(2Δ/Γ)²]² | Doppler-cooling friction | 5.3 | A(conv)/B(atom) |
| T_D = ℏΓ/(2k_B) | Doppler temperature | 5.3 | A/B |
| U_dip = −(3πc²/2ω₀³)(Γ/Δ)I | Dipole-trap potential | 5.5 | B |
| FSR = c/2L; Δν_cav = FSR/ℱ; Q = ν/Δν_cav | Cavity parameters | 5.6 | A |
| Δν_ST = 2πhν(Δν_cav)²N_sp/P_out | Schawlow–Townes linewidth (order-of-magnitude; prefactor Level B, carried flag) | 5.6 | B |
| ν_n = nf_rep + f_ceo | Frequency-comb tooth equation | 5.7 | A |
| σ_y²(τ) = ½⟨(ȳ_{k+1}−ȳ_k)²⟩ | Allan variance | 5.8 | A |
| φ = k_eff·a·T²; δa = 1/(C√N·k_effT²) | Atom-interferometer phase/sensitivity | 5.9 | A/B |
| Mathieu equation; ω_sec ≈ qΩ_RF/(2√2) | Paul-trap secular motion | 5.10 | A/B |
| Φ = pA/√(2πmk_BT); v_∞ = √(2γk_BT/m) | Molecular-beam flux/velocity | 5.11 | A |
| ΔνΔt ≥ K; E_cut = I_p + 3.17U_p | Transform limit; HHG cutoff | 5.12 | A/B |
| U_p = 9.33×10⁻¹⁴·I[W/cm²]·λ²[µm] eV | Ponderomotive energy | 5.12 | A |
| η_SHG ∝ L²sinc²(ΔkL/2); L_c = 2π/\|Δk\| | SHG efficiency/coherence length | 5.13 | A |
| NEP = √(2eI_d + 4k_BT/R_L)/ℜ | Photodiode noise-equivalent power | 5.14 | A |
| SNR_shot = √N; δφ = 1/(C√N) | Photon-counting SNR/phase noise | 5.14 | A |
| η_Eötvös = 2(a₁−a₂)/(a₁+a₂) | Equivalence-principle parameter | 5.15 | A |
| F_C/A = −π²ℏc/(240d⁴) | Casimir force (ideal plates) | 5.15 | B |
| V_Yukawa = −Gm₁m₂(1+αe^(−r/λ))/r | Fifth-force parametrization | 5.15 | B |

## 13.3 Symbol index (selected)

α — polarizability / fine-structure constant (context-dependent; §5.3 vs §12.7); A — amplitude / mass number; a — acceleration; B — magnetic field / Einstein B coefficient; c — speed of light; d — plate separation / EDM; E — energy / electric field amplitude; f_rep — comb repetition rate; f_ceo — carrier-envelope offset frequency; g — Landé factor / gain; Γ — natural linewidth (angular frequency, s⁻¹); η — Lamb–Dicke parameter / Eötvös parameter; κ — wavevector magnitude; λ — wavelength / Yukawa range; μ — magnetic moment / proton-to-electron mass ratio; ν — frequency (Hz) / filling factor; ω — angular frequency (rad·s⁻¹); Ω — Rabi frequency; σ_y — Allan deviation; τ — interrogation/averaging time; Φ — molecular-beam flux; χ — susceptibility; ψ — wavefunction; Δ — detuning; ℱ — cavity finesse; ℏ — reduced Planck constant; ε₀ — vacuum permittivity.

## 13.4 Physical constants table (CODATA 2022)

| Constant | Symbol | Value | Unit | Level |
|---|---|---|---|---|
| Speed of light | c | 299,792,458 | m·s⁻¹ (exact) | A |
| Planck constant | h | 6.626,070,15×10⁻³⁴ | J·s (exact) | A |
| Reduced Planck | ℏ = h/2π | 1.054,571,817…×10⁻³⁴ | J·s | A |
| Elementary charge | e | 1.602,176,634×10⁻¹⁹ | C (exact) | A |
| Electron mass | m_e | 9.109,383,7015×10⁻³¹ | kg | A |
| Proton mass | m_p | 1.672,621,925,95×10⁻²⁷ | kg | A |
| Neutron mass | m_n | 1.674,927,498,04×10⁻²⁷ | kg | A |
| Bohr magneton | μ_B | 9.274,010,0783×10⁻²⁴ | J·T⁻¹ | A |
| Nuclear magneton | μ_N | 5.050,783,7461×10⁻²⁷ | J·T⁻¹ | A |
| Fine-structure | α | 7.297,352,5643×10⁻³ | dimensionless | A |
| Rydberg constant | R_∞ | 10,973,731.568,160×10⁻⁴ | m⁻¹ | A |
| Avogadro | N_A | 6.022,140,76×10²³ | mol⁻¹ (exact) | A |
| Boltzmann | k_B | 1.380,649×10⁻²³ | J·K⁻¹ (exact) | A |
| Gravitational | G | 6.674,30×10⁻¹¹ | m³·kg⁻¹·s⁻² | A |
| Cs hyperfine freq | ν_Cs | 9,192,631,770 | Hz (exact, SI def.) | A |
| Electron g-factor | g_e | 2.002,319,304,362… | dimensionless | A |
| Vacuum permittivity | ε₀ | 8.854,187,8128×10⁻¹² | F·m⁻¹ | A |
| Stefan–Boltzmann | σ | 5.670,374,419×10⁻⁸ | W·m⁻²·K⁻⁴ | A |

Source: [D44-B89] (CODATA 2022); SI definitions [D44-B88].

## 13.5 Units and conversions

| Conversion | Formula | Level |
|---|---|---|
| Frequency ↔ wavelength | λ = c/ν | A |
| Photon energy | E = hν = hc/λ = ℏω | A |
| eV ↔ Hz | 1 eV = 2.417,989,242×10¹⁴ Hz | A |
| eV ↔ nm | λ[nm] = 1239.84/E[eV] | A |
| Recoil energy ↔ temperature | E_r/k_B = ℏ²k²/(2mk_B) | A |
| Dipole trap depth ↔ temperature | U/k_B [µK] = U[J]/k_B ×10⁶ | A |
| Rabi freq ↔ field | Ω = d·E₀/ℏ; Ω/2π in Hz | B |
| Detuning units | Δ [rad·s⁻¹] = 2π × Δ[Hz] | A |
| Saturation intensity | I_sat = πhcΓ/(3λ³) | A/B |
| Allan deviation | σ_y(τ) dimensionless fractional freq. | A |
| Phase ↔ acceleration | φ = k_eff·a·T² (rad) | A/B |
| Clock instability | σ_y(τ) ≈ 1/(2πν₀T√N) per shot | B |

## 13.6 Instrument performance tables

| Instrument | Key performance metric | Demonstrated value | Level |
|---|---|---|---|
| Cs fountain clock | Fractional uncertainty | ~1–3×10⁻¹⁶ | A [B88, B90] |
| Optical lattice clock (Sr) | Fractional uncertainty | ~1–2×10⁻¹⁸ | A [B72, B73] |
| Single-ion clock (Al⁺) | Fractional uncertainty | ~1×10⁻¹⁸ | A [B39] |
| Frequency comb | Absolute optical freq. | Hz-level over days | A [B30, B71] |
| MOT (Rb) | Temperature | ~50–100 µK | A [B18, B96] |
| BEC (Rb/Na) | Atom number | ~10⁶–10⁷ | A [B19, B20] |
| Ion trap (⁹Be⁺) | Two-qubit gate fidelity | ~99.9% | A [B48] |
| Tweezer array | Filling fidelity | >99% | A [B46] |
| Quantum memory (EIT) | Storage time | ~ms–s (species-dependent) | B [B81] |
| Single-photon detector (SNSPD) | Efficiency | ~90%+ at telecom | A [B80] |
| SERF magnetometer | Sensitivity | <1 fT/√Hz | A [B87] |
| Atom interferometer | Phase sensitivity | Δφ ~ 1/(C√N·k_effT²) | A/B [B66, B75] |
| Attosecond pulse | Duration | ~100–300 as | A [B82] |
| Optical clock network | Comparison precision | ~10⁻¹⁸–10⁻¹⁹ | A/B [B72, B74] |
| CSAC | Frequency stability | ~3×10⁻¹² at 1 s | A [B41] |
| Gravity gradiometer | Sensitivity | ~10⁻⁸–10⁻⁹ g/√Hz | B [B42] |
| Fifth-force search | Yukawa α limit | ~10⁻⁴–10⁻⁵ at λ ~ 10–100 µm | B [B44, B66] |
| eEDM search (ThO) | \|d_e\| limit | ≲10⁻²⁹ e·cm | A [B23, B68] |

## 13.7 Historical timeline (key AMO experiments)

| Year | Event | Level |
|---|---|---|
| 1885 | Balmer series formula (hydrogen) | A [B94] |
| 1896 | Zeeman effect discovered | A [B94] |
| 1900 | Planck radiation law | A [B94] |
| 1913 | Bohr model; Stark effect predicted | A [B94] |
| 1914 | Franck–Hertz experiment | A [B1] |
| 1922 | Stern–Gerlach experiment | A [B2] |
| 1924 | de Broglie matter waves | A [B94] |
| 1927 | Davisson–Germer electron diffraction | A [B94] |
| 1937 | Rabi molecular beam resonance | A [B3, B4] |
| 1946 | NMR observed (Purcell; Bloch theory) | A [B6–B8] |
| 1947 | Lamb shift measured | A [B94] |
| 1950 | Ramsey separated oscillatory fields | A [B5] |
| 1953 | Townes ammonia maser | A [B10] |
| 1958 | Schawlow–Townes laser principle | A [B11] |
| 1960 | First laser (Maiman ruby); He–Ne (Javan) | A [B12, B13] |
| 1962 | Optical pumping review (Kastler–Happer) | A [B9] |
| 1966 | Saturated-absorption laser spectroscopy (Hall) | A [B94] |
| 1970 | Ashkin optical trapping prediction | A [B14] |
| 1972 | First Bell-test experiment (Clauser–Freedman) | A [B28] |
| 1975 | First collimated atomic beam (Phillips–Metcalf precursor) | A [B16] |
| 1981–82 | Aspect Bell tests (time-varying analyzers) | A [B26, B27] |
| 1985 | Optical molasses (Chu); squeezed light (Wu et al.) | A [B17, B49] |
| 1986 | Optical tweezers (Ashkin–Dziedzic) | A [B15] |
| 1987 | First MOT (Raab et al.) | A [B18] |
| 1987 | HOM two-photon interference | A [B50] |
| 1991 | First light-pulse atom interferometer (Kasevich–Chu) | A [B34] |
| 1995 | First BECs (Cornell–Wieman Rb; Ketterle Na) | A [B19, B20] |
| 1995 | First two-ion quantum logic gate (Monroe et al.) | A [B25] |
| 1996 | Nobel Prize: laser cooling/trapping (Chu, Cohen-Tannoudji, Phillips) | A [B91] |
| 1999 | First degenerate Fermi gas (DeMarco–Jin) | A [B21] |
| 2001 | Nobel Prize: BEC (Cornell, Ketterle, Wieman) | A [B91] |
| 2001 | First attosecond pulse train; isolated attosecond pulses | A [B32, B33] |
| 2002 | Self-referenced frequency comb (Udem et al.) | A [B30] |
| 2002 | Optical-lattice Mott insulator (Greiner et al.) | A [B22] |
| 2005 | Nobel Prize: frequency combs (Hall, Hänsch) | A [B91] |
| 2006 | First Efimov state observed | A [B91] |
| 2008 | Ultracold polar molecules (Ni et al.); STIRAP transfer (Ospelkaus et al.) | A [B23, B24] |
| 2008 | 17th-decimal clock comparison (Rosenband et al.) | A [B39] |
| 2012 | Nobel Prize: trapped-ion quantum optics (Haroche, Wineland) | A [B91] |
| 2015 | Loophole-free Bell test (Hensen et al.) | A [B29] |
| 2015 | SI redefinition (second defined by Cs) | A [B88] |
| 2016 | Atom-by-atom tweezer array assembly (Endres et al.) | A [B46] |
| 2017 | MICROSCOPE equivalence-principle test | A [B43] |
| 2018 | Nobel Prize: optical tweezers (Ashkin) + CPA (Strickland–Mourou) | A [B91] |
| 2019 | Direct ²²⁹Th nuclear transition excitation | C/D [B72, B73] |
| 2022 | Nobel Prize: Bell tests (Aspect, Clauser, Zeilinger) | A [B91] |
| 2023 | Nobel Prize: attosecond physics (Agostini, Krausz, L'Huillier) | A [B91] |
| 2024 | Nobel Prize: machine learning (Hopfield, Hinton) — outside AMO | A [B99] |
| 2025 | Nobel Prize: Josephson-junction quantum mechanics (Clarke, Devoret, Martinis) | A [B99] |

## 13.8 Key scientists table (selected)

| Scientist | Contribution | Year(s) | Level |
|---|---|---|---|
| Max Planck | Radiation law | 1900 | A [B94] |
| Niels Bohr | Atomic model | 1913 | A [B94] |
| James Franck / Gustav Hertz | Quantized energy loss | 1914 | A [B1] |
| Otto Stern / Walther Gerlach | Space quantization | 1922 | A [B2] |
| Isidor Rabi | Molecular-beam resonance | 1937–39 | A [B3, B4] |
| Edward Purcell / Felix Bloch | NMR | 1946 | A [B6–B8] |
| Willis Lamb | Lamb shift | 1947 | A [B94] |
| Norman Ramsey | Separated oscillatory fields | 1950 | A [B5] |
| Charles Townes | Ammonia maser | 1953 | A [B10] |
| Arthur Schawlow / Charles Townes | Laser principle | 1958 | A [B11] |
| Theodore Maiman | First laser | 1960 | A [B12] |
| Ali Javan / Donald Bennett | First He–Ne laser | 1961 | A [B13] |
| Alfred Kastler | Optical pumping | 1960s | A [B9] |
| Theodor Hänsch | Saturated absorption, laser spectroscopy | 1960s–70s | A [B94] |
| Arthur Ashkin | Optical trapping/tweezers | 1970–1986 | A [B14, B15] |
| John Hall / Theodor Hänsch | Frequency combs | 1999–2005 | A [B30, B91] |
| Steven Chu / Claude Cohen-Tannoudji / William Phillips | Laser cooling | 1980s | A [B16–B18, B91] |
| Eric Cornell / Carl Wieman / Wolfgang Ketterle | BEC | 1995 | A [B19, B20, B91] |
| Deborah Jin / John Thomas | Degenerate Fermi gases | 1999 | A [B21] |
| Immanuel Bloch / Tilman Esslinger | Optical lattices, Mott insulator | 2002 | A [B22] |
| David Wineland / Serge Haroche | Trapped-ion quantum optics, cavity QED | 1990s–2010s | A [B25, B35–B37, B91] |
| Jun Ye / David Wineland | Optical clocks | 2000s–2010s | A [B38, B39, B72] |
| Donna Strickland / Gérard Mourou | CPA | 1985 | A [B31, B91] |
| Anne L'Huillier / Ferenc Krausz / Pierre Agostini | Attosecond physics | 2001–2023 | A [B32, B33, B91] |
| Alain Aspect / John Clauser / Anton Zeilinger | Bell tests | 1972–2022 | A [B26–B29, B91] |

## 13.9 Key experiments table (selected)

| Experiment | Year | Key result | Citation | Level |
|---|---|---|---|---|
| Franck–Hertz | 1914 | Quantized electron–atom energy loss | B1 | A |
| Stern–Gerlach | 1922 | Space quantization | B2 | A |
| Rabi molecular beam | 1939 | Precision magnetic moment | B4 | A |
| NMR (Purcell) | 1946 | First NMR observation | B7 | A |
| Lamb–Retherford | 1947 | Lamb shift | B94 | A |
| Ramsey separated fields | 1950 | Narrow spectral lines | B5 | A |
| Ammonia maser | 1954 | First maser | B10 | A |
| First laser (ruby) | 1960 | Stimulated optical emission | B12 | A |
| First He–Ne laser | 1961 | CW gas laser | B13 | A |
| Saturated absorption | 1966 | Doppler-free spectroscopy | B94 | A |
| Zeeman slower | 1982 | Atomic beam deceleration | B16 | A |
| Optical molasses | 1985 | Sub-Doppler cooling | B17 | A |
| First MOT | 1987 | 3D laser trapping | B18 | A |
| HOM interference | 1987 | Photon indistinguishability | B50 | A |
| First BEC | 1995 | Macroscopic quantum state | B19, B20 | A |
| First Fermi gas | 1999 | Degenerate Fermi gas | B21 | A |
| Mott insulator | 2002 | Interaction-driven insulator | B22 | A |
| Self-referenced comb | 2002 | Absolute optical frequency | B30 | A |
| Two-ion CNOT gate | 1995 | First quantum logic gate | B25 | A |
| First attosecond pulse | 2001 | Isolated attosecond pulses | B33 | A |
| Loophole-free Bell test | 2015 | Bell violation without loopholes | B29 | A |
| MICROSCOPE | 2017 | η = (−1.5±2.3)×10⁻¹⁵ | B43 | A |
| ²²⁹Th excitation | 2019 | Nuclear transition laser excitation | B72, B73 | C/D |
| Atom-by-atom assembly | 2016 | Defect-free tweezer arrays | B46 | A |

## 13.10 Key facilities and institutions table (selected)

| Institution | Location | Role | Level |
|---|---|---|---|
| NIST | Boulder, CO / Gaithersburg, MD | Primary frequency standards, CODATA | A [B88, B89] |
| PTB | Braunschweig, Germany | Primary Cs fountain, optical clocks | A [B90] |
| JILA | Boulder, CO | Optical lattice clocks, BEC | A [B38, B72] |
| NIST/JQI | College Park, MD | Trapped ions, quantum sensing | A [B35, B48] |
| MIT | Cambridge, MA | Atom interferometry, BEC | A [B34, B66] |
| Harvard | Cambridge, MA | Optical clocks, quantum optics | A [B30, B72] |
| RIKEN | Wako, Japan | Ultracold molecules, clocks | A [B23, B24] |
| MPQ | Garching, Germany | Optical lattices, clocks | A [B22, B72] |
| LKB | Paris, France | Cavity QED, quantum optics | A [B91] |
| IQOQI | Innsbruck, Austria | Trapped-ion quantum computing | A [B35, B37] |
| University of Oxford | Oxford, UK | Quantum simulation, AMO | A [B77] |
| University of Cambridge | Cambridge, UK | Ultracold gases, clocks | A [B77] |
| Fermilab | Batavia, IL | MAGIS-100 atom interferometer | B [B66] |
| ESA | European Space Agency | Space clocks, missions | A [B74] |
| BIPM | Sèvres, France | SI definitions, TAI | A [B88, B90] |

## 13.11 Recommended textbooks (tiered)

**Tier 1 — Canonical texts:** [D44-B54] Metcalf & van der Straten, *Laser Cooling and Trapping*; [D44-B55] Foot, *Atomic Physics*; [D44-B56] Scully & Zubairy, *Quantum Optics*; [D44-B59] Siegman, *Lasers*; [D44-B62] Diels & Rudolph, *Ultrashort Laser Pulse Phenomena*; [D44-B66] Berman (ed.), *Atom Interferometry*; [D44-B64] Ramsey, *Molecular Beams*.

**Tier 2 — Specialized:** [D44-B57] Loudon, *The Quantum Theory of Light*; [D44-B58] Fox, *Quantum Optics*; [D44-B60] Koechner, *Solid-State Laser Engineering*; [D44-B61] Svelto, *Principles of Lasers*; [D44-B63] Saleh & Teich, *Fundamentals of Photonics*; [D44-B65] Scoles (ed.), *Atomic and Molecular Beam Methods*; [D44-B67] Bransden & Joachain, *Physics of Atoms and Molecules*; [D44-B68] Bernath, *Spectra of Atoms and Molecules*.

**Tier 3 — Reviews and standards:** [D44-B71] Cundiff & Ye, frequency-comb review; [D44-B72] Ludlow et al., optical clocks review; [D44-B75] Cronin et al., atom interferometry review; [D44-B77] Bloch et al., many-body physics review; [D44-B78] Esslinger, Fermi-Hubbard review; [D44-B81] Fleischhauer et al., EIT review; [D44-B82] Krausz & Ivanov, attosecond physics review; [D44-B88] BIPM SI; [D44-B90] BIPM secondary representations; [D44-B91] Nobel Prize archives; [D44-B92] AAMOP serial; [D44-B93] Annual Review of Cold Atoms and Molecules.

## 13.12 Data tables

**Selected atomic transition wavelengths** (vacuum, air wavelengths differ; Level A; [D44-B55], [D44-B96]):

| Species | Transition | λ (nm) | Notes |
|---|---|---|---|
| ⁸⁷Rb | D₂ (F=2→F′=3) | 780.241 | Cycling transition; I_sat ≈ 3.6 mW/cm² isotropic, 1.669 mW/cm² cycling [B96] |
| ⁸⁷Rb | D₁ (F=2→F′=2) | 794.979 | — |
| ²³Na | D₂ | 589.158 | BEC workhorse |
| ⁸⁵Rb | D₂ | 780.241 | Isotope-shifted |
| ¹³³Cs | D₂ | 852.347 | Fountain cooling |
| ⁸⁷Sr | ¹S₀–³P₀ | 698.4 | Clock transition; magic λ ≈ 813.4 nm |
| ¹⁷¹Yb | ¹S₀–³P₀ | 578.4 | Lattice clock; magic λ ≈ 759 nm |
| ²⁷Al⁺ | ¹S₀–³P₀ | 267.4 | Single-ion clock |
| ¹⁹⁹Hg⁺ | ²S₁/₂–²D₅/₂ | 281.5 | Single-ion clock |
| ²²⁹Th | Nuclear isomer | ~148 | VUV; nuclear clock candidate [B72, B73] |

**Clock frequencies** (Level A; [B88], [B90], [B72]):

| Standard | Frequency | Fractional uncertainty (best) |
|---|---|---|
| ¹³³Cs hyperfine | 9,192,631,770 Hz (exact) | ~1–3×10⁻¹⁶ (fountain) |
| ⁸⁷Sr lattice | ~429 THz | ~1–2×10⁻¹⁸ |
| ¹⁷¹Yb lattice | ~518 THz | ~1–2×10⁻¹⁸ |
| ²⁷Al⁺ single ion | ~1,121 THz | ~1×10⁻¹⁸ |
| ¹⁹⁹Hg⁺ single ion | ~1,064 THz | ~5×10⁻¹⁸ |
| ¹⁷¹Yb⁺ single ion | ~642 THz | ~3×10⁻¹⁸ |

**Detector specifications** (representative; Level B; [D44-B80]):

| Detector | Wavelength range | Efficiency | Timing jitter | Dark count |
|---|---|---|---|---|
| Si APD | 400–1000 nm | ~50–70% | ~100–500 ps | ~100–1000 Hz |
| SNSPD | 400–2000 nm | ~80–95% | ~10–50 ps | <10 Hz |
| TES | 400–5000 nm | ~95%+ | ~100 ns | negligible |
| EMCCD | 400–1000 nm | ~90% QE | frame-rate limited | <1 e⁻/pix/frame |

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IX — Experimental, Computational and Applied Physics
CURRENT DOMAIN:        44 — Atomic, Molecular and Optical Experimental Physics
CURRENT DOCUMENT ID:   PHYS-D44
CURRENT PART:          13 COMPLETE; Parts 1–13 done
CURRENT CHAPTER:       Parts 11–13 §§11.1–13.12 complete (all subsections;
                       Parts 11–13 finished)
COMPLETED SECTIONS:    Part 11 §§11.1–11.7 complete. §11.1 D44 vs D15
                       (quantum optics theory vs experiment boundary —
                       apparatus/method rule established); §11.2 D44 vs
                       D18/D19 (structure theory vs spectroscopy apparatus);
                       §11.3 D44 vs D20 (QM formalism vs experimental
                       realization — Bell tests, BEC, decoherence); §11.4
                       D44 vs D24 (QIT theory vs hardware — gate fidelities,
                       memories, repeaters); §11.5 D44 vs D41 (generic
                       experimental method vs AMO-specific apparatus);
                       §11.6 D44 vs D04 (metrology definitions vs SI
                       realizations); §11.7 cross-reference audit table (12
                       rows, no orphans) + Figure D44-11.1 boundary map.
                       Part 12 §§12.1–12.9 complete. §12.1 optical-clock
                       frontiers (BBR, lattice shifts, Dick effect, optical
                       primaries Level A/B); §12.2 entanglement-enhanced
                       metrology (worked example D44-12.2: N=10⁶, T=1 s, ν₀=
                       429 THz → SQL σ_y ≈ 3.7×10⁻¹⁹/shot, HL ~4×10⁻²²
                       requires GHZ of 10⁶ atoms — not demonstrated; Figure
                       D44-12.1 scaling plot); §12.3 large-scale atom
                       interferometry (MAGIS-100/ELGAR/AION/ZAIGA Level
                       B/D); §12.4 quantum simulation frontiers (error
                       mitigation, certification problem Level D); §12.5
                       molecular precision physics (molecule stability,
                       clocks, eEDM |d_e|≲10⁻²⁹ e·cm Level A); §12.6
                       decoherence/macroscopic superpositions (Level B/D);
                       §12.7 fundamental-constant variation (α/μ ~10⁻¹⁷–
                       10⁻¹⁶/yr Level A); §12.8 quantum-limited measurement
                       engineering (SQL vs Heisenberg, QEC for metrology
                       Level D); §12.9 future facilities (XFELs, SNSPD
                       arrays, fault-tolerant QC, space missions Level D);
                       consolidated carried flags. Part 13 §§13.1–13.12
                       complete: glossary ~60 terms; equation index
                       (references §5.16 catalog); symbol index; CODATA
                       2022 constants table; units/conversions table;
                       instrument performance table (16 instruments);
                       historical timeline (1885–2025); scientists table;
                       experiments table; facilities table; tiered textbook
                       list; data tables (transition wavelengths, clock
                       frequencies, detector specs).
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 14–15 per TOC_AND_ALLOCATION.md (Part 14
                       Critical Scientific Synthesis ~1,125 w; Part 15
                       Research Bibliography & Source Archive ~1,125 w)
APPROXIMATE WORD COUNT: ~7,500 this installment (true wc -w count);
                       cumulative = 70,065 (prior installments, wc -w) +
                       ~7,500 = ~77,565
SOURCES CONSULTED:     [D44-B15, B18–B21, B23–B30, B32–B50, B53, B62, B66–B68,
                       B71–B82, B84–B88, B90–B93, B94–B96, B99] — primary
                       papers, reviews, textbooks, metrology standards,
                       historical references; no sources outside
                       BIBLIOGRAPHY.md
EQUATIONS DOCUMENTED:  Referenced via §5.16 catalog; no new numbered
                       equations this installment
WORKED EXAMPLES:       D44-12.2 (SQL vs Heisenberg phase estimation: N=10⁶
                       atoms, T=1 s, ν₀=429 THz → SQL σ_y ≈ 3.7×10⁻¹⁹/shot;
                       Heisenberg ~4×10⁻²² requires GHZ of 10⁶ — beyond
                       demonstrated; 10 dB squeezing → ~3× improvement)
FIGURES:               D44-11.1 domain-boundary map (schematic, description
                       fixed); D44-12.1 quantum-limited phase-estimation
                       scaling (schematic, description fixed)
IMPORTANT CONCEPTS ESTABLISHED: Domain-boundary rule (apparatus/method →
                       D44; state/prediction/formalism → theory domain);
                       cross-reference audit complete; open-problem map
                       for Parts 12 frontiers; reference archive complete
                       (glossary, indices, constants, units, instrument
                       tables, timeline, scientists, experiments,
                       facilities, textbooks, data)
CROSS-REFERENCES CREATED: D04 (SI/metrology), D15 (quantum optics theory),
                       D18/D19 (atomic/molecular structure), D20 (QM
                       formalism), D24 (QIT theory), D25/D26 (condensed-
                       matter topology), D35 (GW detection), D41 (generic
                       experimental method), D45 (accelerator/FEL boundary)
UNRESOLVED RESEARCH QUESTIONS: carried flags — Efimov non-identical Level
                       C; Mott U/J Level B; Bertsch ξ ≈ 0.376 Level B/C;
                       Schawlow–Townes prefactor Level B; anomalous ion
                       heating Level B; entanglement-enhanced AI Level D;
                       quantum repeaters Level D; photon-mass limits
                       Level D; nuclear clock (²²⁹Th) readiness Level C/D;
                       Majorana characterization Level C/D; fermionic FQH
                       Level C/D; space comb missions Level D;
                       macroscopic superpositions Level D; analog-simulator
                       certification Level D; molecular eEDM/parity Level
                       C/D; large-scale AI systematic floors Level D;
                       quantum-limited measurement engineering Level D;
                       fundamental-constant variation Level C/D
KNOWN ERRORS REQUIRING REVIEW: none new this installment; carried flags
                       from Inst-05/06/07/08/09/10 remain authoritative
EXACT NEXT GENERATION TASK: Write PHYS-D44-Inst-12.md covering Parts 14–15
                       per TOC_AND_ALLOCATION.md (Critical Scientific
                       Synthesis ~1,125 w + Research Bibliography & Source
                       Archive ~1,125 w — confirm exact subsection titles
                       and bibliography organization against
                       TOC_AND_ALLOCATION.md and plan/BIBLIOGRAPHY.md
                       before writing). After Inst-12: run AUDIT_PROMPT.md
                       per S4 before marking COMPLETE; update
                       00_metadata.json (status, actual_words via wc -w,
                       sections_completed, equations/concepts/scientists/
                       experiments arrays if populated); regenerate
                       corpus_index.json per S3.
```

*(End of Installment 11. Parts 1–13 complete; Parts 14–15 pending.)*
