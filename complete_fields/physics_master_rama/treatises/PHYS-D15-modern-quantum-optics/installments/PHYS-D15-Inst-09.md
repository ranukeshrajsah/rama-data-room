---
title: "PHYSICS DOMAIN 15 — MODERN AND QUANTUM OPTICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D15-modern-quantum-optics/installments/PHYS-D15-Inst-09.md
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
actual_word_count: "~3,500 (this installment; wc -w, 2026-11-24)"
completion_status: "IN PROGRESS — Installment 9 (see continuity record)"
academic_level: "Postgraduate / research monograph; comparative analysis and open-problem survey"
prerequisite_knowledge: "Parts 1–10 of this treatise; all quantum optics, laser physics, nonlinear optics, ultrafast physics"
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
ACTUAL WORD COUNT:      ~3,500 (this installment; wc -w, 2026-11-24)
COMPLETION STATUS:      IN PROGRESS — Installment 9 (see continuity record)
ACADEMIC LEVEL:         Postgraduate / research monograph; comparative analysis and open-problem survey
PREREQUISITE KNOWLEDGE: Parts 1–10 of this treatise; all quantum optics, laser physics, nonlinear optics, ultrafast physics
PRIMARY SUBJECTS:       Comparative analysis (D15 vs D14, D20, D21, D24, D44, D45, D49), shared mathematical structures (harmonic oscillator, two-level atom, cavity, resonator), open problems (quantum limits of measurement, attosecond science, cavity QED platforms, single-photon sources, quantum imaging, laser cooling, frequency combs, nonlinear optics, theoretical problems)
RELATED DOMAINS:        PHYS-D03, PHYS-D11, PHYS-D14, PHYS-D18, PHYS-D20, PHYS-D21, PHYS-D24, PHYS-D25, PHYS-D27, PHYS-D35, PHYS-D40, PHYS-D44, PHYS-D49
MATHEMATICAL REQUIREMENTS: None new — comparative analysis draws on Parts 4–6 formalism
EXPERIMENTAL REQUIREMENTS: None assumed; open problems are stated at the level of the underlying physics
PRIMARY SOURCES:        Caves [D15-B23]; Slusher [D15-B24]; Wu–Kimble [D15-B25]; Krausz–Ivanov [D15-B45]; Haroche & Raimond [D15-B69]; Pezzè & Smerzi [D15-B48]; Giovannetti [D15-B49]; Dowling & Doherty [D15-B52]; Senellart [D15-B39]; Degen [D15-B80]
SECONDARY SOURCES:      Siegman [D15-B53]; Milonni & Eberly [D15-B54]; Milonni [D15-B55]; Fox [D15-B56]; Loudon [D15-B57]; Scully & Zubairy [D15-B58]; Gerry & Knight [D15-B59]; Vogel & Welsch [D15-B60]; Mandel & Wolf [D15-B61]; Haken [D15-B62]; Boyd [D15-B63]; Agrawal [D15-B64]; Diels & Rudolph [D15-B65]; Saleh & Teich [D15-B66]; Svelto [D15-B67]; Demtröder [D15-B68]; Haroche & Raimond [D15-B69]; Haus [D15-B71]; Shapiro & Boyd [D15-B72]; Trebino [D15-B73]; Petermann [D15-B75]; Brabec & Krausz [D15-B76]; Delone & Krainov [D15-B77]; Akturk [D15-B78]; Charron [D15-B79]; Degen [D15-B80]; Keiser [D15-B81]; Milonni Atoms and Light [D15-B82]
KNOWN LIMITATIONS:      Installments 10–11 pending; Parts 13–15 incomplete; comparative analysis is necessarily selective — each comparison domain (D14, D20, D21, D24, D44, D45, D49) has its own treatise
NEXT INSTALLMENT:       PHYS-D15-Inst-10.md (Part 13 Reference & Technical Archive §§13.1–13.12)
```

**Installment:** 09 · **Parts covered:** Part 11 (Comparative Analysis §§11.1–11.8) and Part 12 (Open Problems & Frontiers §§12.1–12.9) · **Evidence classification:** Level A for established comparisons; Level B for domain-specific conventions; Level C where open problems are stated.

---

# PART 11 — COMPARATIVE ANALYSIS

*Part 11 situates D15 within the physics corpus by comparing it with adjacent domains. The comparisons are not about precedence but about boundary conditions: where one domain's formalism ends and another's begins.*

## 11.1 D15 vs D14: classical vs quantum/coherent optics

The boundary between classical optics (D14) and modern quantum optics (D15) is the boundary between *wave optics* and *coherent light physics* (Level A; Born & Wolf lineage in Mandel & Wolf [D15-B61], quantum optics in Loudon [D15-B57], Scully & Zubairy [D15-B58]):

- **D14 (classical optics)** covers wave propagation, interference, diffraction, polarization, geometrical optics, and Fourier optics — the physics of classical electromagnetic fields. It treats light as a classical wave; coherence is a statistical property of the field ensemble (van Cittert–Zernike, §6.8).
- **D15 (modern quantum optics)** adds: laser physics (gain, cavities, threshold), nonlinear optics (χ⁽²⁾, χ⁽³⁾, phase matching), ultrafast pulses (GVD, CPA, HHG, attosecond), and quantum optics (field quantization, photon statistics, squeezing, cavity QED, quantum imaging).

The overlap is partial coherence and laser beams — D14 covers the wave-optics propagation of laser beams; D15 covers the *generation* and *quantum properties* of laser light. The boundary rule: if the observable is a classical field quantity (intensity, phase, polarization), D14 suffices; if it involves photon statistics, squeezing, entanglement, or quantum measurement limits, D15 is required (Level A; this is the classical-vs-quantum coherence distinction of §6.8).

## 11.2 D15 vs D20: what D15 adds beyond QM

D20 (quantum mechanics) provides the Hilbert-space formalism — states, operators, commutators — that D15 applies to the electromagnetic field (Level A; Dirac [D15-B06], Loudon [D15-B57]):

- **D20 (QM)** covers single-particle quantum mechanics: wavefunctions, Schrödinger equation, hydrogen atom, spin — the physics of *matter*.
- **D15 (quantum optics)** applies QM to the *field*: quantizes the electromagnetic field into modes (§5.10), treats photons as excitations of these modes, and studies many-photon states (coherent, squeezed, entangled) — the physics of *light*.

What D15 adds beyond D20: (i) field quantization — the harmonic-oscillator modes of §4.8/§5.10 are not in standard QM texts; (ii) many-photon states — Fock, coherent, squeezed states are infinite-dimensional Hilbert-space states beyond the two-level systems of D20; (iii) quantum optics phenomena — antibunching, squeezing, cavity QED are consequences of field quantization, not single-particle QM; (iv) measurement theory — homodyne detection, photon counting, Fisher information are optical measurement techniques (Level A; Loudon [D15-B57], Scully & Zubairy [D15-B58]).

## 11.3 D15 vs D21: QED proper vs quantum optics

D21 (quantum electrodynamics) is the relativistic quantum field theory of light and matter; D15 is the nonrelativistic, few-photon, cavity-based quantum optics (Level A; Dirac [D15-B06], Loudon [D15-B57], Milonni [D15-B55]):

- **D21 (QED)** covers the full relativistic theory: renormalization, Feynman diagrams, Lamb shift, anomalous magnetic moment — the physics of *all* electromagnetic interactions at all energies.
- **D15 (quantum optics)** works in the nonrelativistic, few-photon, cavity regime: atoms are two-level systems, fields are quantized modes, interactions are dipole-coupling — the physics of *controlled* light-matter interaction.

The boundary: D15 uses the quantized-field formalism of §5.10 but restricts to the optical regime (ℏω << m_ec², dipole approximation, rotating-wave approximation); D21 provides the full relativistic theory including pair production, vacuum polarization, and high-energy processes. The two are complementary: D15 is the applied, experimentally accessible subset of QED (Level A; Milonni [D15-B55]).

## 11.4 D15 vs D24: optics as a platform for quantum information

D24 (quantum information) studies quantum computation, communication, and cryptography; D15 provides the physical platform — photons — for many quantum information protocols (Level A; Kwiat [D15-B40], Pittman [D15-B41], Boto [D15-B42], Senellart [D15-B39]):

- **D24 (quantum information)** covers qubits, quantum gates, quantum algorithms, quantum error correction — the *information-theoretic* structure.
- **D15 (quantum optics)** provides the *physical implementation*: single-photon sources, entangled photon pairs, linear-optical gates, photon detectors — the hardware of photonic quantum information.

The boundary: D15 owns the *generation and manipulation* of quantum states of light; D24 owns the *information processing* using those states. Linear-optical quantum computing (Knill–Laflamme–Milburn) uses only linear optics + single-photon sources + detectors — all D15 physics — but the computational theory is D24 (Level A; pointer to PHYS-D24).

## 11.5 D15 vs D44: laser cooling/cavity QED overlap

D44 (atomic physics / laser cooling) and D15 share the physics of light-matter interaction at the quantum level (Level A; Chu [D15-B34], Dalibard [D15-B35], Kasevich [D15-B36], Wineland–Itano [D15-B33], Haroche & Raimond [D15-B69]):

- **D44 (atomic physics)** covers laser cooling (Doppler, Sisyphus, subrecoil), atomic clocks, Bose–Einstein condensation — the physics of *atoms* manipulated by light.
- **D15 (quantum optics)** covers cavity QED, photon statistics, squeezed light — the physics of *light* interacting with atoms.

The overlap: cavity QED experiments (Haroche, Wineland) use atomic physics techniques; laser cooling uses optical forces. The boundary: D44 owns the atomic-physics aspects (cooling mechanisms, atomic structure); D15 owns the optical-physics aspects (cavity QED, photon statistics, squeezed-light generation). The two are complementary: laser cooling enables the ultracold atoms that cavity QED experiments require (Level A; Chu [D15-B34], Haroche & Raimond [D15-B69]).

## 11.6 D15 vs D45: FELs as lasers; synchrotron radiation vs laser coherence

D45 (accelerator physics / free-electron lasers) studies FELs — lasers where the gain medium is a relativistic electron beam, not atoms (Level A; pointer to PHYS-D45):

- **D45 (FEL)** covers the electron-beam physics, undulator radiation, SASE (self-amplified spontaneous emission), seeded FELs — the physics of *relativistic electrons* as the gain medium.
- **D15 (lasers)** covers atomic/molecular/semiconductor gain media, cavities, mode-locking — the physics of *bound-state* emitters.

The boundary: FELs achieve much shorter wavelengths (XUV to hard X-ray) than conventional lasers because the electron beam's relativistic energy provides the frequency upconversion; conventional lasers are limited to optical/IR by atomic transition energies. The physics is analogous — both are stimulated emission in a cavity — but the gain mechanism differs fundamentally (Level A; pointer to PHYS-D45).

## 11.7 D15 vs D49: solitons and chaos in lasers

D49 (nonlinear dynamics) studies solitons, chaos, and complex systems; D15 encounters these in mode-locked lasers and nonlinear fiber optics (Level A; Agrawal [D15-B64], Haken [D15-B62]):

- **D49 (nonlinear dynamics)** covers the NLS equation, soliton theory, bifurcation theory, chaos — the *mathematical* structure.
- **D15 (quantum optics)** encounters solitons in mode-locked lasers (§5.7, §7.7) and chaos in laser dynamics (§10.1) — the *physical* manifestations.

The boundary: D49 owns the general theory of nonlinear waves and chaos; D15 owns the specific optical systems where these phenomena occur. The NLS equation is shared — D15 uses it for pulse propagation in fibers; D49 studies its general solution structure (Level A; Agrawal [D15-B64], Haken [D15-B62]).

## 11.8 Shared mathematical structures: harmonic oscillator ↔ field mode; two-level atom ↔ spin-½; cavity ↔ resonator

The mathematical structures of quantum optics recur across domains (Level A; Dirac [D15-B06], Loudon [D15-B57], Milonni [D15-B55]):

- **Harmonic oscillator ↔ field mode** — each cavity mode is a quantum harmonic oscillator (§4.8, §5.10); the same algebra underlies molecular vibrations (D18), phonons (D12), and any bosonic field.
- **Two-level atom ↔ spin-½** — the two-level atom is mathematically a spin-½ system; the Pauli matrices σ_x, σ_y, σ_z describe both — the basis of NMR (D44), quantum computing (D24), and cavity QED (D15).
- **Cavity ↔ resonator** — the optical cavity is an electromagnetic resonator; the same mode structure appears in microwave cavities (D45), mechanical resonators (D25), and phononic crystals.

These shared structures mean that techniques developed in one domain transfer to others — the harmonic-oscillator algebra of quantum optics is the same as that of quantum field theory (D21) and condensed matter (D27) (Level A; Loudon [D15-B57]).

---

# PART 12 — OPEN PROBLEMS AND FRONTIERS

*Part 12 surveys the unsolved problems of modern quantum optics — the questions where the current theory is incomplete or the current technology is insufficient.*

## 12.1 Quantum limit of optical measurement: can SQL be beaten in practice?

The standard quantum limit (SQL) of §5.13 — Δφ ~ 1/√N for N photons — is beatable in principle by squeezed states and entangled states, but practical implementation faces loss and detection inefficiency (Level A; Caves [D15-B23], Pezzè & Smerzi [D15-B48], Giovannetti [D15-B49], Dowling & Doherty [D15-B52]):

- **Squeezing** — reduces noise in one quadrature below shot noise; deployed in LIGO with ~10 dB squeezing — practical but limited by loss.
- **Entanglement** — NOON states and other entangled states achieve Heisenberg scaling Δφ ~ 1/N but are exponentially fragile to loss — a single lost photon destroys the interference.
- **Quantum error correction** — could protect entangled states from loss, but requires significant overhead — an open problem.

The question: can SQL be beaten *robustly* in practical measurements, or is the Heisenberg limit fundamentally limited by decoherence? (Level A for the bounds; Level C for practical attainability.)

## 12.2 Attosecond science: can we control electron motion in real time?

Attosecond pulses (§7.11) probe electron dynamics on the attosecond timescale, but *controlling* electron motion — steering chemical reactions, switching electronic states — remains an open challenge (Level A; Krausz & Ivanov [D15-B45], Hentschel [D15-B44]):

- **Current capability** — attosecond streaking and transient absorption spectroscopy resolve electron dynamics in atoms, molecules, and solids.
- **Open problem** — coherent control of electron motion requires shaped attosecond pulses and precise timing — the frontier of attosecond science.
- **Ultimate limit** — the attosecond timescale (~10⁻¹⁸ s) is set by the optical period (~10⁻¹⁵ s) divided by the harmonic order (~100) — can we go shorter?

## 12.3 Cavity QED: strong coupling in new platforms; quantum networks

Cavity QED has achieved strong coupling in atomic, superconducting, and semiconductor platforms, but new platforms and quantum networks remain open (Level A; Haroche & Raimond [D15-B69], pointer to PHYS-D24):

- **New platforms** — 2D materials, van der Waals heterostructures, and optomechanical systems offer new cavity-QED regimes.
- **Quantum networks** — distributing entanglement over optical fibers/satellite links for quantum communication — the quantum internet.
- **Many-body cavity QED** — multiple emitters in a single cavity exhibit collective effects beyond Tavis–Cummings — an open theoretical problem.

## 12.4 Single-photon sources: deterministic, high-purity, high-rate

Single-photon sources (§7.8) are essential for quantum technologies, but current sources are probabilistic (PDC) or have limited rate/purity (quantum dots) (Level A; Senellart [D15-B39], Michler [D15-B38]):

- **PDC sources** — probabilistic: photon pairs are generated randomly; heralding detects one photon but the other is not on-demand.
- **Quantum dots** — deterministic but limited by dephasing, spectral diffusion, and extraction efficiency.
- **Open problem** — a deterministic, high-purity, high-rate, room-temperature single-photon source remains elusive.

## 12.5 Quantum imaging: practical quantum advantage over classical imaging?

Quantum imaging (§7.13, §10.8) offers theoretical advantages — sub-shot-noise, super-resolution, ghost imaging — but practical advantage over classical imaging is unproven (Level A for the physics; Level C for the advantage):

- **Sub-shot-noise imaging** — squeezed-light illumination reduces noise below shot noise — demonstrated but not yet practical.
- **Quantum lithography** — N-photon entangled states achieve λ/(2N) resolution — theoretical advantage, practical challenges remain.
- **Ghost imaging** — quantum ghost imaging works, but classical computational ghost imaging achieves similar results without entanglement — the quantum advantage is unclear.

## 12.6 Laser cooling: subrecoil limits, cavity cooling, quantum degenerate gases

Laser cooling (§9.3, pointer to PHYS-D44) has achieved sub-Doppler and subrecoil cooling, but the fundamental limits and new mechanisms remain open (Level A; Chu [D15-B34], Dalibard [D15-B35], Kasevich [D15-B36]):

- **Subrecoil cooling** — Raman cooling achieves temperatures below the photon recoil limit — the current record.
- **Cavity cooling** — cooling via cavity-enhanced spontaneous emission — a new mechanism.
- **Quantum degenerate gases** — Bose–Einstein condensation and degenerate Fermi gases — the endpoint of laser cooling.

## 12.7 Frequency combs: optical clocks at 10⁻¹⁹ instability; fundamental limits

Frequency combs (§8.9) enable optical clocks with instability ~10⁻¹⁸; the fundamental limits and new regimes remain open (Level A; Hall–Ye–Ma [D15-B47]):

- **Current record** — optical lattice clocks achieve instability ~10⁻¹⁸ — the most precise measurements in physics.
- **Open problem** — can we reach 10⁻¹⁹ or better? The limits are set by atomic coherence time, systematic shifts, and frequency-comb stability.
- **New regimes** — nuclear clocks, highly charged ions, and molecular clocks offer new avenues.

## 12.8 Nonlinear optics: quantum frequency conversion, single-photon nonlinear optics, THz gap

Nonlinear optics faces open problems in quantum frequency conversion and the THz gap (Level A; Boyd [D15-B63], Agrawal [D15-B64]):

- **Quantum frequency conversion** — converting single photons between wavelengths without destroying quantum properties — essential for quantum networks.
- **Single-photon nonlinear optics** — achieving nonlinear interactions at the single-photon level — the frontier of quantum nonlinear optics.
- **THz gap** — the 0.1–10 THz range lacks good sources and detectors — an open technology problem.

## 12.9 Open theoretical problems: quantum laser theory, many-body cavity QED, quantum chaos in optical systems

Theoretical open problems remain in quantum laser theory, many-body cavity QED, and quantum chaos (Level A; Haken [D15-B62], Scully & Zubairy [D15-B58], Haroche & Raimond [D15-B69]):

- **Quantum laser theory beyond rate equations** — the full quantum theory of laser noise, photon statistics, and linewidth — partially solved by Fokker–Planck methods (§6.3) but incomplete.
- **Many-body cavity QED** — multiple emitters in a cavity exhibit collective effects, superradiance, and nonequilibrium phase transitions — an active research area.
- **Quantum chaos in optical systems** — quantum signatures of chaos in optical cavities and lasers — the boundary between quantum and classical chaos.

**Figure 12.1 — open problems map.** A schematic diagram organizing the open problems of Part 12: measurement limits (SQL, Heisenberg, squeezing, entanglement) at the top; attosecond science (electron control, pulse duration limits) on the left; cavity QED (new platforms, quantum networks, many-body) in the center; single-photon sources (deterministic, high-rate, high-purity) on the right; quantum imaging (practical advantage, sub-shot-noise, quantum lithography) below; laser cooling (subrecoil, cavity cooling, quantum degenerate gases) at the bottom; frequency combs (10⁻¹⁹, new regimes) and nonlinear optics (quantum frequency conversion, THz gap) on the sides; theoretical problems (quantum laser theory, many-body cavity QED, quantum chaos) in the center-bottom. The figure summarizes the treatise's claim that quantum optics remains a vibrant research field (Level A; this synthesis is the treatise's structural claim).

---

*Installment 9 ends at §12.9. Parts 11–12 are complete (§§11.1–11.8, §§12.1–12.9). Installment 10 continues with Part 13 Reference & Technical Archive (§§13.1–13.12).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    III — Electromagnetism and Optics
CURRENT DOMAIN:        15 — Modern and Quantum Optics
CURRENT DOCUMENT ID:   PHYS-D15
CURRENT PART:          11 complete; Part 12 complete
CURRENT CHAPTER:       Ch. 11–12 (Parts 11–12)
COMPLETED SECTIONS:    Part 11 §§11.1–11.8 (D15 vs D14 classical vs
                       quantum/coherent optics, D15 vs D20 QM vs field
                       quantization, D15 vs D21 QED vs quantum optics,
                       D15 vs D24 optics as quantum information platform,
                       D15 vs D44 laser cooling/cavity QED overlap,
                       D15 vs D45 FELs vs lasers, D15 vs D49 solitons/
                       chaos in lasers, shared mathematical structures
                       harmonic oscillator/two-level atom/cavity/
                       resonator); Part 12 §§12.1–12.9 (quantum limit
                       of optical measurement SQL/Heisenberg/squeezing/
                       entanglement/error correction, attosecond
                       science electron control/pulse duration limits,
                       cavity QED new platforms/quantum networks/
                       many-body, single-photon sources deterministic/
                       high-rate/high-purity, quantum imaging practical
                       advantage/sub-shot-noise/quantum lithography,
                       laser cooling subrecoil/cavity cooling/quantum
                       degenerate gases, frequency combs 10⁻¹⁹/new
                       regimes, nonlinear optics quantum frequency
                       conversion/single-photon nonlinear optics/THz
                       gap, open theoretical problems quantum laser
                       theory/many-body cavity QED/quantum chaos)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 13 §§13.1–13.12; Part 14 §§14.1–14.8;
                       Part 15 §§15.1–15.4 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~3,500 (this installment); ~55,200 of 75,000 cumulative (~74%)
SOURCES CONSULTED:     [D15-B23] Caves; [D15-B33] Wineland–Itano;
                       [D15-B34] Chu; [D15-B35] Dalibard; [D15-B36]
                       Kasevich; [D15-B38] Michler; [D15-B39]
                       Senellart; [D15-B40] Kwiat; [D15-B41] Pittman;
                       [D15-B42] Boto; [D15-B44] Hentschel;
                       [D15-B45] Krausz–Ivanov; [D15-B47] Hall–Ye–Ma;
                       [D15-B48] Pezzè–Smerzi; [D15-B49] Giovannetti;
                       [D15-B50] Lugiato–Gatti (flagged [verify] —
                       cited for review-level framework only);
                       [D15-B52] Dowling–Doherty; [D15-B53] Siegman;
                       [D15-B54] Milonni–Eberly; [D15-B55] Milonni;
                       [D15-B56] Fox; [D15-B57] Loudon; [D15-B58]
                       Scully–Zubairy; [D15-B59] Gerry–Knight;
                       [D15-B60] Vogel–Welsch; [D15-B61] Mandel–Wolf;
                       [D15-B62] Haken; [D15-B63] Boyd; [D15-B64]
                       Agrawal; [D15-B65] Diels–Rudolph; [D15-B66]
                       Saleh–Teich; [D15-B67] Svelto; [D15-B68]
                       Demtröder; [D15-B69] Haroche–Raimond; [D15-B71]
                       Haus; [D15-B72] Shapiro–Boyd; [D15-B73] Trebino;
                       [D15-B75] Petermann; [D15-B76] Brabec–Krausz;
                       [D15-B77] Delone–Krainov; [D15-B78] Akturk;
                       [D15-B79] Charron; [D15-B80] Degen; [D15-B81]
                       Keiser; [D15-B82] Milonni Atoms and Light;
                       [D15-B06] Dirac
EQUATIONS DOCUMENTED:  none new — comparative analysis and open
                       problems draw on Parts 4–10 formalism (SQL vs
                       HL, squeezing, Purcell, frequency comb stability,
                       attosecond timescale ~10⁻¹⁸ s)
IMPORTANT CONCEPTS ESTABLISHED: D15 vs D14 boundary (classical wave
                       optics vs coherent light physics); D15 vs D20
                       (QM matter vs field quantization); D15 vs D21
                       (nonrelativistic quantum optics vs relativistic
                       QED); D15 vs D24 (optics as quantum information
                       platform); D15 vs D44 (laser cooling/cavity QED
                       overlap); D15 vs D45 (FELs vs conventional
                       lasers); D15 vs D49 (solitons/chaos in lasers);
                       shared mathematical structures harmonic
                       oscillator/two-level atom/cavity/resonator;
                       open problems quantum limits of measurement,
                       attosecond science, cavity QED platforms, single-
                       photon sources, quantum imaging, laser cooling,
                       frequency combs, nonlinear optics, theoretical
                       problems
WORKED EXAMPLES:        none new — Part 11–12 are comparative analysis
                       and open-problem survey; quantitative anchors are
                       the physics of Parts 5–10 (e.g., SQL Δφ~1/√N,
                       HL Δφ~1/N, squeezing >10 dB, attosecond ~100 as,
                       optical clocks ~10⁻¹⁸)
FIGURES DOCUMENTED:    Figure 12.1 — open problems map (measurement
                       limits / attosecond science / cavity QED /
                       single-photon sources / quantum imaging / laser
                       cooling / frequency combs / nonlinear optics /
                       theoretical problems) [D15-B23, B45, B48, B49,
                       B52, B69, B80]
CROSS-REFERENCES CREATED: PHYS-D14 (classical optics boundary),
                       PHYS-D20 (QM prerequisites), PHYS-D21 (QED
                       proper), PHYS-D24 (quantum information),
                       PHYS-D25 (open quantum systems), PHYS-D27
                       (semiconductor lasers), PHYS-D35 (FELs,
                       gravitational-wave detectors), PHYS-D40
                       (materials processing, medical imaging),
                       PHYS-D44 (atomic physics, laser cooling,
                       optical clocks), PHYS-D49 (nonlinear dynamics,
                       solitons, chaos)
UNRESOLVED RESEARCH QUESTIONS: quantum limit of optical measurement
                       (SQL beaten robustly?); attosecond electron
                       control; cavity QED new platforms; deterministic
                       single-photon sources; quantum imaging practical
                       advantage; laser cooling subrecoil limits;
                       frequency combs 10⁻¹⁹; quantum frequency
                       conversion; THz gap; quantum laser theory beyond
                       rate equations; many-body cavity QED; quantum
                       chaos in optical systems
KNOWN ERRORS REQUIRING REVIEW: none new; flagged bibliography keys
                       B28/B46/B50/B79/B90/B95 remain deliberately
                       uncited pending Stage-2 verification (B50 cited
                       with explicit [verify] caveat for review-level
                       framework only)
EXACT NEXT GENERATION TASK: Write PHYS-D15-Inst-10.md — Part 13
                       Reference & Technical Archive (§§13.1–13.12:
                       glossary ~250 terms, equation index, symbol
                       index, physical constants, SI units/conversion
                       tables, mathematical identities, experimental
                       reference tables, classification systems,
                       historical timeline, important scientists table,
                       landmark publications table, technical
                       terminology cross-references to D14/D20/D21)
```
