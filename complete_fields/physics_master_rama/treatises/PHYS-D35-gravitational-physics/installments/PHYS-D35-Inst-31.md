---
title: "PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D35-gravitational-physics/installments/PHYS-D35-Inst-31.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D35
department: "VII — Astrophysics and Cosmology"
domain_number: 35
---
# PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES

```
DOCUMENT ID:            PHYS-D35
DEPARTMENT:             VII — Astrophysics and Cosmology
DOMAIN NUMBER:          35
DOMAIN TITLE            Gravitational Physics and Gravitational Waves
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000
ACTUAL WORD COUNT:      1,594 (this installment per `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 31 of 40 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; comparative-analysis level
PREREQUISITE KNOWLEDGE: Parts 1–10 complete (Inst-01–30); familiarity with
                        neighboring domains' scope
PRIMARY SUBJECTS:       Comparative analysis of gravitational physics vs
                        neighboring domains (D01, D16, D17, D31–D34, D42,
                        D44, D46–D49)
RELATED DOMAINS:        PHYS-D01, PHYS-D16, PHYS-D17, PHYS-D31, PHYS-D32,
                        PHYS-D33, PHYS-D34, PHYS-D42, PHYS-D44, PHYS-D46,
                        PHYS-D47, PHYS-D48, PHYS-D49
MATHEMATICAL REQUIREMENTS: None — comparative essay
EXPERIMENTAL REQUIREMENTS: None
PRIMARY SOURCES:        BLUEPRINT domain descriptions; treatise cross-references
SECONDARY SOURCES:      All cited treatise domains' own bibliographies
KNOWN LIMITATIONS:      Installments 32–40 pending; Parts 12–15 incomplete;
                        comparative analysis is at survey level
NEXT INSTALLMENT:       PHYS-D35-Inst-32.md (Part 12 per TOC: open problems
                        and research frontiers — per continuity record)
```

**Contents of this installment:** Part 11 — Comparative Analysis (§11.1.1–11.1.9).

**Installment:** 31 · **Parts covered:** Part 11 · **Evidence classification:** as Installments 1–30 — **A** measured/observed; **B** strongly supported theory; **C** accepted inference/indirect or textbook-level; **D** model-dependent or partial-evidence; **E** speculative.

---

# PART 11 — COMPARATIVE ANALYSIS

Part 11 situates gravitational physics within the broader physics corpus by comparing it with neighboring domains. The purpose is to clarify boundaries — what gravitational physics owns, what it borrows, and where the interfaces lie — so that researchers know where to look for each piece of physics.

## 11.1 Gravitational physics vs neighboring domains

### 11.1.1 vs D01 (Classical Mechanics)

**D01 Classical Mechanics** treats Newtonian mechanics as a fundamental framework — forces, Lagrangians, Hamiltonians, celestial mechanics. **Gravitational physics** takes Newtonian gravity as the $\varepsilon \to 0$ limit of a deeper theory (GR) and studies the relativistic corrections, gravitational waves, and strong-field phenomena that classical mechanics cannot describe [Level B; B56, B59]. The boundary: D01 owns the Newtonian mechanics formalism (Lagrangian/Hamiltonian methods, orbital mechanics); gravitational physics owns the gravitational field theory (Poisson equation → Einstein equations → PN/GR), gravitational radiation, and the experiments that test them. The overlap is celestial mechanics — D01 teaches the Newtonian two-body problem; gravitational physics teaches its GR corrections (periastron advance, orbital decay, GW emission) [Level B].

### 11.1.2 vs D16 (Special Relativity)

**D16 Special Relativity** treats spacetime as flat Minkowski space with Lorentz invariance — the kinematics of high-velocity motion without gravity. **Gravitational physics** treats gravity as spacetime curvature — the dynamical geometry that SR lacks [Level B; B56, B59]. The boundary: D16 owns the flat-spacetime kinematics (Lorentz transformations, time dilation, length contraction, relativistic dynamics); gravitational physics owns the curved-spacetime dynamics (GR, PN, GWs). The interface is the weak-field limit: linearized GR on a Minkowski background (§4.2) is SR + a small metric perturbation — the wave equation $\Box\bar h_{\mu\nu} = -16\pi GT_{\mu\nu}/c^4$ is a relativistic wave equation on flat space [Level B; B56]. SR is the $G \to 0$ limit of GR; gravitational physics is the $G \neq 0$ extension [Level B].

### 11.1.3 vs D17 (General Relativity)

**D17 General Relativity** is the fundamental theory — the Einstein field equations, the geometric interpretation of gravity, the full nonlinear dynamics. **Gravitational physics** is the *application* of GR to specific problems — the PN expansion, GW theory, detector physics, experimental tests [Level B; B56, B59]. The boundary: D17 owns the formal theory (the Einstein equations, the Bianchi identity, the initial-value problem, the exact solutions — Schwarzschild, Kerr, cosmological); gravitational physics owns the approximation schemes (Newtonian → PN → EOB → NR), the radiation formalism, the detectors, and the tests. D17 is the "why"; gravitational physics is the "how" — how to compute, detect, and test gravitational phenomena [Level B]. The overlap is the weak-field limit: linearized GR (§4.2) is the interface where D17's formalism meets gravitational physics' practical tools [Level B].

### 11.1.4 vs D31–D34 (Astrophysics, Stellar Physics, Cosmology, Black Holes)

**D31 Astrophysics** covers stellar structure, galactic dynamics, and astrophysical phenomena; **D32 Stellar Physics** covers stellar evolution and interiors; **D33 Cosmology** covers the large-scale universe; **D34 Black Holes** covers BH physics (formation, accretion, QNMs, information paradox). **Gravitational physics** owns the *gravitational* aspects of these domains — the GW emission from compact binaries, the tidal forces that disrupt stars, the frame dragging around rotating BHs, the standard-siren cosmology — while the domains own the astrophysical/cosmological/BH context [Level B; B56]. The boundary is clean: D34 owns the BH itself (its properties, QNM spectrum, information paradox); gravitational physics owns the GW signal that the BH produces (the ringdown waveform, the inspiral dynamics). D33 owns the cosmological model; gravitational physics owns the GW probes of it (standard sirens, stochastic backgrounds) [Level B].

### 11.1.5 vs D42 (Computational Physics)

**D42 Computational Physics** covers numerical methods — finite differences, spectral methods, Monte Carlo, PDE solvers. **Gravitational physics** uses NR (§4.13, §10.5) as a computational-physics application — the 3+1 decomposition, constraint damping, wave extraction are NR techniques [Level B; B38, B39]. The boundary: D42 owns the general numerical methods (how to solve PDEs, how to parallelize, how to validate); gravitational physics owns the *application* to Einstein's equations (the specific formulations, gauge choices, constraint handling). NR is a D42 problem applied to a D17 equation; gravitational physics is the interface [Level B].

### 11.1.6 vs D44 (AMO Experimental Physics)

**D44 AMO Experimental Physics** covers atomic/molecular/optical methods — laser cooling, atom interferometry, precision spectroscopy. **Gravitational physics** uses AMO techniques for GW detection — atom-interferometer detectors (§10.16.2), optical clocks for gravitational redshift tests, squeezed light for quantum-noise reduction [Level B; B83–B85]. The boundary: D44 owns the AMO methods (how to manipulate atoms, how to build interferometers); gravitational physics owns the *application* to gravity (using atoms as test masses, using clocks to measure redshift). The atom-interferometer GW detectors are a D44 method applied to a gravitational-physics goal [Level B; B83, B84].

### 11.1.7 vs D46/D47 (Quantum Gravity, String Theory)

**D46 Quantum Gravity** covers the theoretical attempts to quantize gravity — loop quantum gravity, asymptotic safety, causal sets. **D47 String Theory** covers the string-theoretic approach. **Gravitational physics** provides *phenomenological constraints* on these theories — the GW observations that bound modified dispersion, echoes, ringdown deviations, and Lorentz violation [Level B; B56]. The boundary: D46/D47 own the fundamental theories (the quantum-gravity proposals); gravitational physics owns the *experimental constraints* on their classical/semiclassical signatures. GW is unlikely to directly test quantum gravity (the energy scales are too disparate) but can constrain the classical limits of quantum-gravity models [Level B; B56].

### 11.1.8 vs D48 (Dark Sector)

**D48 Dark Sector** covers dark matter and dark energy — the missing mass/energy of the universe. **Gravitational physics** provides *alternative explanations* for some dark-sector phenomena — MOND (§6.7.5) modifies gravity instead of invoking dark matter; modified-gravity cosmologies (§10.11) modify the cosmic expansion [Level B; B70, B48]. The boundary: D48 owns the dark-sector phenomenology (rotation curves, lensing, CMB, structure formation); gravitational physics owns the *gravitational* alternatives (MOND, scalar–tensor, f(R)) and their constraints. The MOND–dark-matter debate is a gravitational-physics question with dark-sector implications [Level B; B70].

### 11.1.9 vs D49 (Nonlinear Dynamics / Chaos)

**D49 Nonlinear Dynamics** covers chaos, dynamical systems, and complexity. **Gravitational physics** has nonlinear aspects — the chaotic scattering of GWs, the nonlinear memory effect (§10.8), the nonlinear self-interaction of gravity [Level B; B56]. The boundary: D49 owns the general nonlinear-dynamics formalism (Lyapunov exponents, strange attractors, bifurcations); gravitational physics owns the *application* to gravitational systems (chaotic GW scattering, nonlinear memory, strong-field chaos near BHs). The connection is at the level of "gravitational systems can be chaotic" — a D49 question applied to gravitational physics [Level B].

## Part 11 — closing synthesis

Part 11 is complete. The comparative analysis clarifies gravitational physics' position in the physics corpus: it is the *field-theory* of gravity — the application of GR to specific problems (PN, GWs, detectors, tests) — and it interfaces with classical mechanics (Newtonian limit), SR (flat-spacetime kinematics), GR (the fundamental theory), astrophysics/cosmology/BH physics (the sources and contexts), computational physics (NR methods), AMO (detector techniques), quantum gravity (phenomenological constraints), dark sector (alternative explanations), and nonlinear dynamics (chaotic gravitational systems). The boundaries are clean but the interfaces are rich — gravitational physics is where these domains meet.

## SESSION CONTINUITY RECORD

**Completed in this installment:** Part 11 §11.1.1–11.1.9 — comparative analysis of gravitational physics vs D01 (classical mechanics), D16 (SR), D17 (GR), D31–D34 (astrophysics/stellar/cosmology/BH), D42 (computational physics), D44 (AMO), D46/D47 (quantum gravity/string theory), D48 (dark sector), D49 (nonlinear dynamics). No worked examples (comparative essay). **Part 11 complete.**

**Exact next scope:** Installment 32 = Part 12 per TOC (open problems and research frontiers):
- §12.1.1 IMBH existence and population; mass-gap objects;
- §12.1.2 PTA background: SMBHB vs new physics; spectral-index tension; individual-source searches;
- §12.1.3 EMRI/IMRI modeling accuracy for LISA; self-force completion;
- §12.1.4 higher-PN waveform completeness; 4PN/5PN status; PM resummation;
- §12.1.5 H0 tension: can GW sirens arbitrate?;
- §12.1.6 quantum-gravity signatures: what would count as evidence?;
- §12.1.7 alternative theories: surviving parameter space;
- §12.1.8 memory detection prospects; stochastic-background cosmology;
- §12.1.9 NS EOS from GWs; nuclear-physics interface;
- §12.1.10 long-term: LISA science case; multi-band; lunar detectors.

**Open flags for next installment:** none new. Carried flags unchanged: B89 avoided; B100/B101/B105/B106 cited; Inst-08 Worked Example 8.1 factor-10 exponent slip still flagged for errata/audit; Inst-09 multipole normalization conventions — Inst-31 adopted comparative-analysis conventions consistent with the treatise's domain boundaries.

**Cumulative word count (this installment):** 1,594 words per `wc -w` · **Cumulative treatise:** 92,991 words of 100,000 target (through Inst-30: 91,397 + this installment).

---
*End of PHYS-D35-Inst-31.md*
