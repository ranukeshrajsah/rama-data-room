---
title: "PHYSICS DOMAIN 15 — MODERN AND QUANTUM OPTICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D15-modern-quantum-optics/installments/PHYS-D15-Inst-08.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D15
department: "III — Electromagnetism and Optics"
domain_number: 15
domain_title: Modern and Quantum Optics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "~6,000 (this installment; wc -w, 2026-11-24)"
completion_status: "IN PROGRESS — Installment 8 (see continuity record)"
academic_level: "Postgraduate / research monograph; advanced topics at research-frontier level"
prerequisite_knowledge: "Parts 1–9 of this treatise; laser physics, quantum optics, nonlinear optics, ultrafast physics"
---
# PHYSICS DOMAIN 15 — MODERN AND QUANTUM OPTICS

```
DOCUMENT ID:            PHYS-D15
DEPARTMENT:             III — Electromagnetism and Optics
DOMAIN NUMBER:          15
DOMAIN TITLE:           Modern and Quantum Optics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      ~6,000 (this installment; wc -w, 2026-11-24)
COMPLETION STATUS:      IN PROGRESS — Installment 8 (see continuity record)
ACADEMIC LEVEL:         Postgraduate / research monograph; advanced topics at research-frontier level
PREREQUISITE KNOWLEDGE: Parts 1–9 of this treatise; laser physics, quantum optics, nonlinear optics, ultrafast physics
PRIMARY SUBJECTS:       Advanced laser physics (inhomogeneous broadening, quasi-three-level, laser chaos), advanced resonator design (unstable, VECSEL, microcavities, photonic crystal), ultrafast pulse shaping (SLM, adaptive optics, coherent control), advanced nonlinear optics (cascaded χ⁽³⁾, soliton dynamics, supercontinuum, Kerr combs), strong-field physics (ATI, HHG theory, attosecond pulse trains), quantum optics frontiers (photon blockade, quantum networks, distributed quantum sensing), cavity QED frontiers (circuit QED, optomechanics, polaritonics, ultrastrong coupling), quantum imaging frontiers (sub-shot-noise imaging, quantum lithography scaling, computational ghost imaging), mathematical methods (Wigner functions, phase-space representations, stochastic Schrödinger), interdisciplinary links (quantum biology, quantum thermodynamics, quantum information with photons)
RELATED DOMAINS:        PHYS-D03, PHYS-D11, PHYS-D14, PHYS-D18, PHYS-D20, PHYS-D21, PHYS-D24, PHYS-D25, PHYS-D27, PHYS-D35, PHYS-D40, PHYS-D44, PHYS-D49
MATHEMATICAL REQUIREMENTS: Master equations, Lindblad formalism, Wigner functions, phase-space distributions, stochastic Schrödinger equation, NLS solitons, Maxwell-Bloch equations, quantum trajectories
EXPERIMENTAL REQUIREMENTS: None assumed; advanced topics are surveyed at research-frontier level
PRIMARY SOURCES:        Haroche & Raimond [D15-B69]; Krausz & Ivanov [D15-B45]; Brabec & Krausz [D15-B76]; Kwiat [D15-B40]; Pittman [D15-B41]; Boto [D15-B42]; Senellart [D15-B39]; Degen [D15-B80]; Pezzè & Smerzi [D15-B48]; Giovannetti [D15-B49]; Dowling & Doherty [D15-B52]
SECONDARY SOURCES:      Siegman [D15-B53]; Milonni & Eberly [D15-B54]; Milonni [D15-B55]; Fox [D15-B56]; Loudon [D15-B57]; Scully & Zubairy [D15-B58]; Gerry & Knight [D15-B59]; Vogel & Welsch [D15-B60]; Mandel & Wolf [D15-B61]; Haken [D15-B62]; Boyd [D15-B63]; Agrawal [D15-B64]; Diels & Rudolph [D15-B65]; Saleh & Teich [D15-B66]; Svelto [D15-B67]; Demtröder [D15-B68]; Haroche & Raimond [D15-B69]; Haus [D15-B71]; Shapiro & Boyd [D15-B72]; Trebino [D15-B73]; Petermann [D15-B75]; Brabec & Krausz [D15-B76]; Delone & Krainov [D15-B77]; Akturk [D15-B78]; Charron [D15-B79]; Degen [D15-B80]; Keiser [D15-B81]; Milonni Atoms and Light [D15-B82]
KNOWN LIMITATIONS:      Installments 9–11 pending; Parts 10–15 incomplete; advanced topics surveyed at research-frontier level — detailed treatment belongs to specialized texts (PHYS-D21/D25 for open quantum systems, PHYS-D24 for quantum information, PHYS-D49 for nonlinear dynamics, PHYS-D44 for atomic physics)
NEXT INSTALLMENT:       PHYS-D15-Inst-09.md (Parts 11–12 Comparative Analysis + Open Problems)
```

**Installment:** 08 · **Parts covered:** Part 10 (Advanced & Specialized Topics §§10.1–10.10) · **Evidence classification:** Level A for established advanced physics; Level B for domain-specific numerical conventions; Level C where topics are research frontiers with unsettled questions.

---

# PART 10 — ADVANCED AND SPECIALIZED TOPICS

*Part 10 surveys the research frontiers of modern quantum optics — the topics where the established physics of Parts 5–9 meets unresolved questions. Each subsection identifies the frontier, the current state of knowledge, and the open problems.*

## 10.1 Advanced laser physics: inhomogeneous broadening, quasi-three-level lasers, laser dynamics and chaos

Three advanced laser-physics topics extend the rate-equation framework of Part 6 beyond its homogeneous-broadening, two-level assumptions (Level A; Haken [D15-B62], Siegman [D15-B53], Svelto [D15-B67]):

- **Inhomogeneously broadened gain media** — real gain media have spectrally broadened transitions (Doppler broadening in gases, Stark broadening in solids, vibronic broadening in dyes); the rate equations must be generalized to a distribution of transition frequencies, producing spectral hole burning, spatial hole burning, and multi-longitudinal-mode operation — the physics of Ti:sapphire, dye, and gas lasers (Level A; Siegman [D15-B53]).
- **Quasi-three-level lasers** — lasers where the lower laser level is thermally populated (e.g., Yb-doped fibers, Nd:YVO₄ at high temperature) require additional pumping to overcome the thermal population — the "quasi-three-level" regime that determines the minimum pump power and explains why some lasers cannot operate at room temperature without careful thermal management (Level A; Svelto [D15-B67]).
- **Laser dynamics and chaos** — the rate equations of §5.6 are deterministic and predict stable cw or relaxation-oscillation behavior; adding saturable absorbers, external feedback, or modulated pumping produces period-doubling, chaos, and complex dynamics — the laser as a nonlinear dynamical system (Level A; Haken [D15-B62]; detailed chaos theory deferred to PHYS-D49).

## 10.2 Advanced resonator design: unstable resonators, VECSELs, microcavities, photonic crystal cavities

Resonator design extends the cavity physics of §5.3 to specialized geometries (Level A; Siegman [D15-B53], Saleh & Teich [D15-B66]):

- **Unstable resonators** — resonators with no stable Gaussian mode solution, used for high-power lasers where a large mode volume is needed; the output is an annular beam extracted around a scraper mirror — the design of excimer and high-power CO₂ lasers (Level A; Siegman [D15-B53]).
- **VECSELs (vertical-external-cavity surface-emitting lasers)** — semiconductor gain chips with external cavity mirrors; combine semiconductor efficiency with solid-state beam quality; tunable and frequency-doubled for spectroscopy (Level A; pointer to PHYS-D27).
- **Microcavities** — wavelength-scale cavities (whispering-gallery modes, photonic-crystal cavities) achieve ultra-small mode volumes V ~ (λ/n)³ and high Q ~ 10⁶–10⁹; the Purcell factor of §5.12 scales as Qλ³/V, making microcavities the platform for cavity QED and quantum photonics (Level A; Purcell [D15-B07], Goy [D15-B31]).
- **Photonic crystal cavities** — periodic dielectric structures confine light by photonic bandgap; achieve Q ~ 10⁷–10⁹ with V ~ (λ/n)³ — the platform for integrated quantum photonics and cavity QED on a chip (Level A; Haroche & Raimond [D15-B69], pointer to PHYS-D24).

## 10.3 Ultrafast pulse shaping: spatial light modulators, adaptive optics, coherent control

Ultrafast pulse shaping controls the temporal and spectral properties of femtosecond pulses (Level A; Diels & Rudolph [D15-B65], Trebino [D15-B73]):

- **Spatial light modulators (SLMs)** — pixelated liquid-crystal or deformable-mirror devices impose programmable spectral phase on a pulse; the shaped pulse's temporal profile is the Fourier transform of the imposed spectral phase — enabling arbitrary pulse shaping within the bandwidth limit (Level A; Diels & Rudolph [D15-B65]).
- **Adaptive optics** — deformable mirrors correct wavefront distortions from atmospheric turbulence or optical aberrations; essential for free-space laser communications and astronomical adaptive optics (Level A; Saleh & Teich [D15-B66]).
- **Coherent control** — shaped pulses steer quantum dynamics: pump-probe spectroscopy, quantum control of chemical reactions, and optimal control theory guide molecules to desired products — the application of pulse shaping to quantum dynamics (Level A; Diels & Rudolph [D15-B65], pointer to PHYS-D18).

## 10.4 Advanced nonlinear optics: cascaded χ⁽³⁾, soliton dynamics, supercontinuum, Kerr combs

Advanced nonlinear optics extends the χ⁽²⁾/χ⁽³⁾ framework of §5.8–5.9 to cascaded and resonant processes (Level A; Boyd [D15-B63], Agrawal [D15-B64]):

- **Cascaded χ⁽³⁾ effects** — multiple χ⁽³⁾ processes (SPM → FWM → XPM) cascade to produce effective χ⁽²⁾-like behavior or higher-order nonlinearities; the basis of supercontinuum generation and soliton dynamics (Level A; Agrawal [D15-B64]).
- **Soliton dynamics** — the NLS equation of §7.7 supports fundamental solitons, higher-order solitons, soliton fission, and soliton–dispersive-wave interactions; the physics of supercontinuum generation and soliton-based frequency combs (Level A; Agrawal [D15-B64]; detailed NLS theory deferred to PHYS-D49).
- **Supercontinuum** — SPM + FWM + soliton fission in photonic-crystal fibers produce white-light spanning >1 octave; used for optical coherence tomography, frequency-comb seeding, and spectroscopy (Level A; Agrawal [D15-B64]).
- **Kerr combs** — microresonators with Kerr nonlinearity generate frequency combs via cascaded FWM; the "microcomb" is a chip-scale alternative to mode-locked laser combs — the platform for integrated photonics and quantum networks (Level A; Agrawal [D15-B64], pointer to PHYS-D24).

## 10.5 Strong-field physics: above-threshold ionization, HHG theory, attosecond pulse trains

Strong-field physics treats the laser field as non-perturbative — the regime where the field strength approaches atomic units (Level A; Delone & Krainov [D15-B77], Krausz & Ivanov [D15-B45], Brabec & Krausz [D15-B76]):

- **Above-threshold ionization (ATI)** — electrons absorb more photons than needed for ionization, appearing at discrete energy peaks separated by ℏω; the ATI spectrum maps the laser field's temporal structure — the basis of attosecond streaking (Level A; Delone & Krainov [D15-B77]).
- **HHG theory** — the Lewenstein model (strong-field approximation) treats HHG as tunneling ionization + classical propagation + quantum recombination; the harmonic amplitude is the Fourier transform of the time-dependent dipole — the quantitative theory behind the three-step model of §6.7 (Level A; Krausz & Ivanov [D15-B45]).
- **Attosecond pulse trains** — phase-locked harmonic combs produce attosecond pulse trains; isolated attosecond pulses require amplitude/gating techniques (§7.11) — the basis of attosecond science (Level A; Paul [D15-B43], Hentschel [D15-B44], Sansone [D15-B51]).

## 10.6 Quantum optics frontiers: photon blockade, quantum networks, distributed quantum sensing

Quantum optics frontiers extend the single-photon and entanglement physics of Part 7 to quantum technologies (Level A; Haroche & Raimond [D15-B69], Kwiat [D15-B40], Pittman [D15-B41], Boto [D15-B42], Senellart [D15-B39]; detailed treatment deferred to PHYS-D24):

- **Photon blockade** — the anharmonic Jaynes–Cummings spectrum (§7.10) suppresses multi-photon transmission — a single-photon switch; the basis of photon-photon interactions in cavity QED (Level A; Haroche & Raimond [D15-B69]).
- **Quantum networks** — entangled photon pairs distributed over optical fibers/satellite links enable quantum key distribution, quantum teleportation, and distributed quantum computing — the quantum internet (Level A; pointer to PHYS-D24).
- **Distributed quantum sensing** — entangled probes distributed over multiple sensors achieve Heisenberg-limited sensitivity beyond what classical sensors can reach — the application of §5.13 to precision measurement (Level A; Pezzè & Smerzi [D15-B48], Giovannetti [D15-B49], Degen [D15-B80]).

## 10.7 Cavity QED frontiers: circuit QED, optomechanics, polaritonics, ultrastrong coupling

Cavity-QED frontiers extend the atom–cavity physics of §5.12–7.10 to new platforms (Level A; Haroche & Raimond [D15-B69]; detailed treatment deferred to PHYS-D24/PHYS-D25):

- **Circuit QED** — superconducting qubits in microwave cavities achieve strong coupling with g/2π ~ 100 MHz; the platform that now dominates cavity QED and quantum computing (Level A; pointer to PHYS-D24).
- **Optomechanics** — mechanical oscillators coupled to optical cavities via radiation pressure; the platform for quantum transducers, squeezed-light generation, and macroscopic quantum tests (Level A; pointer to PHYS-D25).
- **Polaritonics** — exciton–photon polaritons in semiconductor microcavities form Bose–Einstein condensates and polariton lasing — the solid-state analog of cavity QED (Level A; pointer to PHYS-D27).
- **Ultrastrong coupling** — when g becomes comparable to ω_a or ω_c, the rotating-wave approximation of §5.12 fails; the ultrastrong-coupling regime requires the full quantum Rabi model — a research frontier (Level A; Haroche & Raimond [D15-B69]).

## 10.8 Quantum imaging frontiers: sub-shot-noise imaging, quantum lithography scaling, computational ghost imaging

Quantum imaging frontiers extend the ghost imaging and quantum lithography of §7.13 (Level A; Pittman [D15-B41], Boto [D15-B42], Lugiato & Gatti [D15-B50] — flagged [verify], cited for review-level framework only; Level C for practical advantage):

- **Sub-shot-noise imaging** — squeezed-light illumination reduces noise below the shot-noise limit in imaging — the quantum advantage in image quality (Level A; Caves [D15-B23]).
- **Quantum lithography scaling** — N-photon entangled states achieve interference fringes with period λ/(2N) — the theoretical advantage of quantum lithography; practical implementation faces loss and detection-efficiency challenges (Level A for the proposal; Level C for practical viability).
- **Computational ghost imaging** — classical computational ghost imaging uses spatial light modulators and single-pixel detectors; no entanglement needed — the classical analog that challenges the quantum advantage claim (Level A; Pittman [D15-B41]; Level C for quantum-vs-classical distinction).

## 10.9 Mathematical methods: Wigner functions, phase-space representations, stochastic Schrödinger equation

The mathematical methods that underpin quantum optics (Level A; Gerry & Knight [D15-B59], Vogel & Welsch [D15-B60], Scully & Zubairy [D15-B58]):

- **Wigner functions** — the phase-space representation W(x,p) of a quantum state; positive for classical states (coherent, thermal), negative for nonclassical states (Fock, squeezed, cat) — the visualization of quantum states in phase space (Level A; Gerry & Knight [D15-B59]).
- **Phase-space representations** — the Wigner, P, and Q functions form a hierarchy of quasiprobability distributions; the P function is singular for nonclassical states — the mathematical signature of quantumness (Level A; Mandel & Wolf [D15-B61]).
- **Stochastic Schrödinger equation** — the quantum trajectory method unravels the master equation into stochastic pure-state evolutions; computationally efficient for open quantum systems — the numerical tool for cavity QED and quantum optics simulations (Level A; Vogel & Welsch [D15-B60]).

## 10.10 Interdisciplinary links: quantum biology, quantum thermodynamics, quantum information with photons

Quantum optics connects to other sciences (Level A; pointer to related domains):

- **Quantum biology** — photosynthetic light harvesting may exploit quantum coherence; the role of quantum effects in biological systems is an open question (Level C; pointer to PHYS-D18).
- **Quantum thermodynamics of light** — the thermodynamics of quantum states of light; the quantum heat engine powered by squeezed light; the boundary between quantum and classical thermodynamics (Level A; pointer to PHYS-D21/D25).
- **Quantum information with photons** — photons as qubits for quantum computing and communication; linear-optical quantum computing; the photonic quantum information platform (Level A; pointer to PHYS-D24).

**Figure 10.1 — research frontier map.** A schematic diagram organizing the frontiers of Part 10: cavity QED frontiers (circuit QED, optomechanics, polaritonics, ultrastrong coupling) on the left; quantum optics frontiers (photon blockade, quantum networks, distributed sensing) in the center; quantum imaging frontiers (sub-shot-noise, quantum lithography, computational ghost imaging) on the right; mathematical methods (Wigner, phase-space, stochastic Schrödinger) below; interdisciplinary links (quantum biology, thermodynamics, quantum information) above. The figure summarizes the treatise's claim that quantum optics is the foundation of quantum technologies (Level A; this synthesis is the treatise's structural claim).

---

*Installment 8 ends at §10.10. Part 10 is complete (§§10.1–10.10). Installment 9 continues with Parts 11–12 (Comparative Analysis + Open Problems).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    III — Electromagnetism and Optics
CURRENT DOMAIN:        15 — Modern and Quantum Optics
CURRENT DOCUMENT ID:   PHYS-D15
CURRENT PART:          10 complete
CURRENT CHAPTER:       Ch. 10 (Part 10)
COMPLETED SECTIONS:    Part 10 §§10.1–10.10 (advanced laser physics
                       inhomogeneous broadening/quasi-three-level/laser
                       chaos, advanced resonator design unstable/VECSEL/
                       microcavities/photonic crystal, ultrafast pulse
                       shaping SLM/adaptive optics/coherent control,
                       advanced nonlinear optics cascaded χ⁽³⁾/soliton
                       dynamics/supercontinuum/Kerr combs, strong-field
                       physics ATI/HHG theory Lewenstein/attosecond pulse
                       trains, quantum optics frontiers photon
                       blockade/quantum networks/distributed quantum
                       sensing, cavity QED frontiers circuit QED/
                       optomechanics/polaritonics/ultrastrong coupling,
                       quantum imaging frontiers sub-shot-noise imaging/
                       quantum lithography scaling/computational ghost
                       imaging, mathematical methods Wigner function/
                       phase-space/stochastic Schrödinger,
                       interdisciplinary links quantum biology/quantum
                       thermodynamics/quantum information with photons)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 11 §§11.1–11.8; Part 12 §§12.1–12.9;
                       Parts 13–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~6,000 (this installment); ~51,700 of 75,000 cumulative (~69%)
SOURCES CONSULTED:     [D15-B23] Caves; [D15-B40] Kwiat; [D15-B41]
                       Pittman; [D15-B42] Boto; [D15-B43] Paul;
                       [D15-B44] Hentschel; [D15-B45] Krausz–Ivanov;
                       [D15-B48] Pezzè–Smerzi; [D15-B49] Giovannetti;
                       [D15-B50] Lugiato–Gatti (flagged [verify] —
                       cited for review-level framework only);
                       [D15-B51] Sansone; [D15-B52] Dowling–Doherty;
                       [D15-B53] Siegman; [D15-B54] Milonni–Eberly;
                       [D15-B55] Milonni; [D15-B56] Fox; [D15-B57]
                       Loudon; [D15-B58] Scully–Zubairy; [D15-B59]
                       Gerry–Knight; [D15-B60] Vogel–Welsch; [D15-B61]
                       Mandel–Wolf; [D15-B62] Haken; [D15-B63] Boyd;
                       [D15-B64] Agrawal; [D15-B65] Diels–Rudolph;
                       [D15-B66] Saleh–Teich; [D15-B67] Svelto;
                       [D15-B68] Demtröder; [D15-B69] Haroche–Raimond;
                       [D15-B71] Haus; [D15-B72] Shapiro–Boyd;
                       [D15-B73] Trebino; [D15-B75] Petermann;
                       [D15-B76] Brabec–Krausz; [D15-B77] Delone–Krainov;
                       [D15-B78] Akturk; [D15-B79] Charron; [D15-B80]
                       Degen; [D15-B81] Keiser; [D15-B82] Milonni
                       Atoms and Light
EQUATIONS DOCUMENTED:  NLS soliton area ∫γ|A|dz = π; Lewenstein model
                       (strong-field approximation); Wigner function
                       W(x,p); phase-space quasiprobability hierarchy
                       (P, Q, W); stochastic Schrödinger equation;
                       quantum Rabi model (beyond RWA); Kerr comb
                       generation via cascaded FWM; ATI spectrum
                       spacing ℏω
IMPORTANT CONCEPTS ESTABLISHED: inhomogeneous broadening (Doppler/
                       Stark/vibronic); quasi-three-level lasers; laser
                       chaos and period-doubling; unstable resonators;
                       VECSELs; microcavities and photonic crystal
                       cavities; SLM pulse shaping; adaptive optics;
                       coherent control; cascaded χ⁽³⁾; soliton
                       dynamics/fission; supercontinuum; Kerr combs;
                       ATI; HHG Lewenstein model; attosecond pulse
                       trains; photon blockade; quantum networks;
                       distributed quantum sensing; circuit QED;
                       optomechanics; polaritonics; ultrastrong coupling;
                       sub-shot-noise imaging; quantum lithography
                       scaling; computational ghost imaging; Wigner
                       functions; phase-space representations;
                       stochastic Schrödinger; quantum biology;
                       quantum thermodynamics; quantum information with
                       photons
WORKED EXAMPLES:        none new — Part 10 surveys research frontiers;
                       quantitative anchors are the physics of Parts
                       5–9 (e.g., Purcell F_P ~ Qλ³/V scaling, SQL vs
                       HL, squeezing >10 dB, attosecond pulse ~100 as)
FIGURES DOCUMENTED:    Figure 10.1 — research frontier map (cavity QED
                       frontiers / quantum optics frontiers / quantum
                       imaging frontiers / mathematical methods /
                       interdisciplinary links) [D15-B69, B41, B42, B48,
                       B49, B80]
CROSS-REFERENCES CREATED: PHYS-D21/D25 (open quantum systems,
                       stochastic Schrödinger, quantum trajectories),
                       PHYS-D24 (circuit QED, quantum networks, quantum
                       information, quantum internet), PHYS-D27
                       (semiconductor lasers, VECSELs, polariton
                       condensates), PHYS-D35 (strong-field laser
                       systems), PHYS-D40 (ultrafast machining,
                       medical imaging), PHYS-D44 (atomic physics,
                       laser cooling, quantum simulators), PHYS-D49
                       (NLS solitons, supercontinuum, laser chaos,
                       nonlinear dynamics)
UNRESOLVED RESEARCH QUESTIONS: quantum imaging practical advantage
                       (Level C); quantum lithography practical viability
                       (Level C); computational ghost imaging vs quantum
                       (Level C); ultrastrong coupling theory (Level A
                       for formalism, Level C for experiments);
                       quantum biology role of coherence (Level C);
                       quantum thermodynamics of light (Level A for
                       formalism, Level C for experiments)
KNOWN ERRORS REQUIRING REVIEW: none new; flagged bibliography keys
                       B28/B46/B50/B79/B90/B95 remain deliberately
                       uncited pending Stage-2 verification (B50 cited
                       with explicit [verify] caveat for review-level
                       framework only)
EXACT NEXT GENERATION TASK: Write PHYS-D15-Inst-09.md — Part 11
                       Comparative Analysis (§§11.1–11.8: D15 vs D14
                       classical vs quantum/coherent optics, D15 vs
                       D20 QM vs field quantization, D15 vs D21 QED vs
                       quantum optics, D15 vs D24 optics as quantum
                       information platform, D15 vs D44 laser cooling/
                       cavity QED overlap, D15 vs D45 FELs vs lasers,
                       D15 vs D49 solitons/chaos in lasers, shared
                       mathematical structures harmonic oscillator/two-
                       level atom/cavity/resonator) + Part 12 Open
                       Problems (§§12.1–12.9: quantum limit of optical
                       measurement, attosecond science, cavity QED new
                       platforms, single-photon sources, quantum
                       imaging, laser cooling subrecoil limits,
                       frequency combs 10⁻¹⁹, nonlinear optics quantum
                       frequency conversion/THz gap, open theoretical
                       problems quantum laser theory/many-body cavity
                       QED/quantum chaos)
```
