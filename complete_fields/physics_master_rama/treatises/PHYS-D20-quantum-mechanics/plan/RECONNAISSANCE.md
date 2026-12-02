---
title: "PHYS-D20 QUANTUM MECHANICS — STAGE 1 DOMAIN RECONNAISSANCE"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D20-quantum-mechanics/plan/RECONNAISSANCE.md
document_type: treatise
last_reviewed: 2026-11-30
document_id: PHYS-D20-RECON
version: "1.0 — 2026-11-24"
target_treatise_length: "100,000 words — maximum-tier domain; **multi-volume plan approved** (BLUEPRINT §13: \"D20 Quantum Mechanics (Part 10 enormous)\"). Expected 2 volumes: Volume I (Parts 1–8 + foundations through Part 10 core) and Volume II (advanced material, Parts 9–15), or installments split at a part boundary once the Stage-2 outline is ratified. All 15 parts remain present; volume split is a packaging decision, not a scope reduction."
---
# PHYS-D20 QUANTUM MECHANICS — STAGE 1 DOMAIN RECONNAISSANCE

**DOCUMENT ID:** PHYS-D20-RECON
**VERSION:** 1.0 — 2026-11-24
**Target treatise length:** 100,000 words — maximum-tier domain; **multi-volume plan approved** (BLUEPRINT §13: "D20 Quantum Mechanics (Part 10 enormous)"). Expected 2 volumes: Volume I (Parts 1–8 + foundations through Part 10 core) and Volume II (advanced material, Parts 9–15), or installments split at a part boundary once the Stage-2 outline is ratified. All 15 parts remain present; volume split is a packaging decision, not a scope reduction.

## 1. Discipline identity

Quantum mechanics is the fundamental theory of nonrelativistic matter and radiation at atomic and subatomic scales. It replaces the classical state (point in phase space) with a state vector in Hilbert space, replaces deterministic trajectories with unitary evolution plus a measurement rule, and makes physical quantities the eigenvalues of self-adjoint operators. Every modern physical science — atomic, molecular, condensed-matter, nuclear, particle — uses QM as its language; D20 owns the theory itself (formalism, derivation of solvable systems, approximation machinery), while applications to specific systems live in D18–D30, formal field-theoretic extensions in D21, and interpretational questions in D25.

## 2. Scope

**In scope:**
- Historical emergence 1899–1935 (Planck → von Neumann → EPR/Bell statement; Bell's *analysis* deferred to D25).
- Mathematical foundations at functional-analysis level: Hilbert space, self-adjoint/unbounded operators, spectral theorem, domains, completeness, tensor products, distributions needed for position/momentum eigenstates.
- The four standard postulates (state, observable, evolution, measurement) stated precisely; measurement *problem* (collapse, decoherence, interpretations) deferred to D25.
- Representation theory: position/momentum (Schrödinger), abstract Dirac notation, matrix mechanics, harmonic-oscillator (ladder) algebra, angular-momentum algebra SU(2)/SO(3), spin-1/2 and spinors.
- Exactly solvable systems: free particle, Gaussian wave packet, infinite/finite square well, harmonic oscillator (1D, intro isotropic 3D), rigid rotor, hydrogen atom (incl. fine-structure statement, Zeeman/Stark at introductory level).
- Identical particles: symmetrization, bosons/fermions, Pauli exclusion, Slater determinants intro.
- Spin-1/2: Stern–Gerlach, spin operators, Pauli matrices, addition of angular momentum, Clebsch–Gordan coefficients (intro level), entangled spin states at formal level.
- Approximation methods: time-independent perturbation theory (nondegenerate, degenerate, first/second order), variational principle (Rayleigh–Ritz), WKB intro (full semiclassical theory → D03/D20-advanced as appropriate).
- Time-dependent perturbation theory: Fermi's golden rule, two-level systems, sudden/adiabatic approximations.
- Scattering theory (nonrelativistic): partial-wave analysis, phase shifts, Born approximation, optical theorem statement, cross-section formalism, S-matrix introduction (full S-matrix/QFT treatment → D21/D22).
- Relativistic QM intro: Klein–Gordon equation and its problems, Dirac equation statement and spin-1/2 origin (no second quantization, no QED).
- Density matrices (intro): mixed states, reduced density matrix concept, von Neumann entropy statement (formalism → D24/D25).
- Path integrals (intro): Feynman formulation statement, connection to Schrödinger equation (full development → D21).

**Out of scope (deferred, with pointers):**
- Atomic-structure *applications* (multi-electron atoms, term symbols detail, atomic spectra analysis, collisions) → **D18**; D20 derives hydrogen and central-field methods only.
- Molecular structure, chemical bonding, molecular spectra → **D19**.
- Quantum field theory: second quantization, canonical quantization of fields, Fock space as primary framework, renormalization, QED → **D21**.
- Particle physics: Standard Model, cross-section phenomenology at high energy → **D22**.
- Nuclear structure and reactions → **D23** (nuclear scattering *concepts* referenced).
- Quantum information: qubits as information objects, algorithms, error correction, metrology → **D24** (D20 supplies entanglement/density-matrix formalism only).
- Interpretations and measurement problem: Copenhagen vs. many-worlds vs. Bohmian vs. QBism, decoherence theory, Bell-inequality *tests and analysis*, quantum Darwinism → **D25**. D20 states EPR (1935) and Bell (1964) historically and notes the problem exists; it does not adjudicate.
- Condensed-matter applications: band theory, superconductivity (BCS), topological phases → **D26–D30**.
- Advanced mathematical physics shared machinery: rigorous distribution theory, Green's-function theory at field level, special functions catalog → **D03** (D20 uses the results).
- Relativistic many-body and QFT-grade scattering (LSZ, Feynman rules) → **D21/D22**.
- Quantum chaos → **D49** (with D26).

## 3. Branch/subdiscipline map

1. Foundations & history (quantum hypothesis → matrix & wave mechanics → axiomatic formulation)
2. Mathematical formalism (Hilbert space, operators, spectral theory)
3. Single-particle dynamics (free particle, wave packets, Ehrenfest theorem)
4. Exactly solvable potentials (well, oscillator, rotor, Coulomb)
5. Angular momentum & spin (SO(3)/SU(2), spinors, addition)
6. Symmetry methods (parity, time reversal, gauge — intro)
7. Identical particles & many-body QM (intro; second quantization → D21/D26)
8. Time-independent perturbation & variational methods
9. Time-dependent perturbation & transition theory
10. Scattering theory (partial waves, Born, optical theorem, S-matrix intro)
11. Relativistic QM (Klein–Gordon, Dirac equation statement)
12. Mixed states, density matrices, decoherence pointer (→ D25)
13. Path-integral formulation (intro → D21)
14. Measurement & interpretation (formal postulate only; problem → D25)
15. Computational QM intro (numerical methods pointer → D42)

## 4. Mathematical prerequisites

Declared prerequisites (BLUEPRINT §5): **D01** (classical mechanics, correspondence limit), **D02** (Hamiltonian formalism, Poisson brackets, action principles — QM is built on them), **D03** (PDEs, Fourier analysis, distributions, special functions, Green's functions), **D16** (special relativity — needed for relativistic QM section and E=mc² context), **D04** (units, ħ conventions, uncertainty of measurement).

Mathematics D20 itself must develop (BLUEPRINT §8: "D20 adds: Hilbert spaces, operator theory, spectral theory"): linear algebra to spectral level; complex Hilbert-space theory; bounded/unbounded self-adjoint operators; spectral theorem (statement and use, proofs at physics level); commutator algebra; tensor products of Hilbert spaces; Fourier transforms as unitary maps; special functions (Hermite, Legendre, spherical harmonics, Bessel, Laguerre — introduced where needed, catalog in D03). D20 may *use* D03 results by citation (existence/uniqueness of ODEs/PDEs, distribution theory details).

## 5. Notation conventions (fixed for this treatise)

- Hilbert-space states |ψ⟩ (Dirac ket), ⟨ψ| bra, ⟨φ|ψ⟩ inner product; position-space wavefunction ψ(x) = ⟨x|ψ⟩; momentum-space φ(p) = ⟨p|ψ⟩.
- Operators Â with hat; eigenvalue equation Â|a⟩ = a|a⟩; commutator [Â,B̂] = ÂB̂ − B̂Â; anticommutator {Â,B̂}.
- Canonical commutation [x̂,p̂] = iħ; [x̂_i,p̂_j] = iħδ_ij; [L̂_i,L̂_j] = iħε_ijk L̂_k; [Ŝ_i,Ŝ_j] = iħε_ijk Ŝ_k; [Ĵ_i,Ĵ_j] = iħε_ijk Ĵ_j.
- Hamiltonian Ĥ; time evolution |ψ(t)⟩ = e^{−iĤt/ħ}|ψ(0)⟩; Schrödinger equation iħ∂ψ/∂t = Ĥψ; Heisenberg-picture operators dÂ/dt = (i/ħ)[Ĥ,Â] + ∂Â/∂t.
- SI units; ħ = 1.054571817×10⁻³⁴ J·s (exact, CODATA 2022); h = 2πħ exact; m_e = 9.1093837015×10⁻³¹ kg; e = 1.602176634×10⁻¹⁹ C (exact); c = 299792458 m/s (exact); α = e²/(4πε₀ħc) ≈ 1/137.035999084.
- Spin: Pauli matrices σ_x, σ_y, σ_z; Ŝ = (ħ/2)σ; ℏ retained explicitly except inside D21-boundary QFT previews.
- Cross-domain stable IDs per BLUEPRINT §10 (PHYS-D20-Cm chapters, §s sections, Eq. D20-m.k).

## 6. Neighboring domains and boundary rulings

| Neighbor | Boundary ruling |
|---|---|
| D02 Analytical Mechanics | D20 *uses* Hamiltonian mechanics, action principles, Poisson brackets as correspondence scaffolding; does not re-derive them. Path-integral intro in D20 Part 10 is the QM statement only; field-theoretic path integrals → D21. |
| D03 Mathematical Physics | D20 develops operator/spectral theory *as used in QM*; proofs of functional-analysis theorems, distribution theory, special-function catalog → D03. |
| D04 Measurement | D20 uses uncertainty-of-measurement formalism; metrology of quantum standards (clocks, Josephson) → D04/D44. |
| D16 Special Relativity | D20 states Klein–Gordon/Dirac equations and notes Lorentz covariance; relativistic dynamics of particles → D16; field theory → D21. |
| D18 Atomic Physics | D20 owns hydrogen atom + central-field scattering formalism; multi-electron structure, fine/hyperfine detail, atomic collisions, Rydberg phenomena → D18. |
| D19 Molecular Physics | Molecular Hamiltonians, Born–Oppenheimer, vibrational/rotational molecular spectra → D19. |
| D21 Quantum Field Theory | Second quantization, Fock space, canonical/path-integral QFT, renormalization, QED → D21. D20 provides single-particle Dirac equation, KG statement, and S-matrix *concept* only. |
| D22 Particle Physics | SM, cross-section phenomenology, decay widths → D22; D20 ends at nonrelativistic scattering + relativistic wave equations. |
| D23 Nuclear Physics | Nuclear structure, reactions, shell model → D23. |
| D24 Quantum Information Physics | Qubits, algorithms, error correction, metrology, quantum Shannon theory → D24. D20 supplies Hilbert-space, entanglement, density-matrix formalism only — no information-theoretic development. |
| D25 Foundations of Quantum Theory | Measurement problem, Bell tests/analysis, decoherence, all interpretations → D25. D20 states postulates as working axioms and records EPR/Bell as historical facts. |
| D26 Condensed Matter Physics | Many-body QM applications, Fermi liquids, band theory → D26+. D20 covers identical-particle formalism and intro second quantization concepts only. |
| D44 AMO Experimental Physics | Precision AMO experiments (clocks, interferometry, cooling) → D44; D20 covers foundational QM experiments only. |
| D49 Nonlinear Dynamics/Chaos | Quantum chaos manifestations → D26/D49. |

## 7. Key figures and canonical contributions (verified)

- Max Planck (1900/1901): energy quantization E = hν; radiation law.
- Albert Einstein (1905): light quanta; photoelectric effect; specific heat of solids (1907); EPR 1935 (with Podolsky, Rosen).
- Niels Bohr (1913): atomic model, correspondence principle; 1927 Como lecture (complementarity); Bohr–Einstein debates.
- Louis de Broglie (1924): matter waves λ = h/p; 1929 Nobel.
- Werner Heisenberg (1925): matrix mechanics; uncertainty principle (1927).
- Erwin Schrödinger (1926): wave mechanics; equation; equivalence with matrix mechanics (EPL? — Schrödinger's 1926 papers in Ann. Phys.; his "equivalence" paper Z. Phys. 38 (1926) 423–428).
- Max Born (1926): probability interpretation; born rule; Born approximation (1926).
- Paul Dirac (1925/26): q-numbers; transformation theory; 1930 Principles; relativistic equation (1928).
- John von Neumann (1932): Hilbert-space axiomatic formulation.
- Wolfgang Pauli (1925): exclusion principle; Pauli matrices (1927).
- Wolfgang Pauli, Pascual Jordan, Max Born: matrix-mechanics papers.
- Pascual Jordan & Paul Dirac: transformation theory (1926/27).
- Otto Stern & Walther Gerlach (1922): space quantization experiment.
- Clinton Davisson & Lester Germer (1927); George Paget Thomson (1927): electron diffraction.
- John Bell (1964): EPR-paradox paper (statement only → D25).
- Hermann Weyl, Eugen Wigner, Emmy Noether (group theory context), David Hilbert (math side).
- Modern: Feynman (path integrals 1948), Bell tests (Aspect 1982 — history only), quantum optics experiments.

## 8. Landmark experiments/evidence

- Blackbody radiation spectrum (Planck 1900 fit; rubidium/cryogenic modern confirmations).
- Photoelectric effect (Millikan 1916 verification; Einstein 1905 theory).
- Compton scattering (1923) — boundary with D12/D18.
- Atomic spectra: Balmer series, Franck–Hertz experiment (1914), Rydberg formula.
- Stern–Gerlach (1922) — spin space quantization.
- Davisson–Germer & G.P. Thomson electron diffraction (1927).
- Neutron interferometry (Colella–Overhauser–Werner 1975) — gravity phase; precise double-slit with molecules (Arndt group).
- Lamb shift (1947) → QED (D21 pointer); anomalous magnetic moment.
- Bell-test experiments (Aspect et al. 1982; loophole-free 2015) — history pointer → D25.
- Precision tests of QM: weak measurements, Leggett–Garg, quantum eraser (Zeilinger) — intro level.

## 9. Research literature (primary anchors)

Tier-1 primary papers listed in BIBLIOGRAPHY.md (~20 entries): Planck 1901, Einstein 1905/1907, Bohr 1913, de Broglie 1924/25, Heisenberg 1925, Born–Jordan 1926, Born–Heisenberg–Jordan 1926, Schrödinger 1926 (I–IV + equivalence), Dirac 1926/1927/1930, von Neumann 1932, Born 1926 (scattering), Stern–Gerlach 1922, Davisson–Germer 1927, G.P. Thomson 1927, EPR 1935, Bell 1964, Feynman path-integral papers 1948.
Tier-2 texts (~30 entries): Sakurai & Napolitano, Shankar, Griffiths, Cohen-Tannoudji (3 vols), Landau–Lifshitz QM, Merzbacher, Ballentine, Weinberg, Messiah (2 vols), Gottfried & Yan, French & Taylor, Feynman & Hibbs, Fox, Tannoudji supplements, Townsend, Schroeder, Zettili, Galindo & Pascual (2 vols), Hall, Teschl, Reed & Simon I, Thirring, Stone, Bjorken & Drell (borderline → D21), Schulman, Wheeler & Zurek.
Tier-3: CODATA 2022, NIST, Particle Data Group (for constants), Nobel Prize archives.
Tier-4 history: Jammer (1966, 1974), Kragh *Quantum Generations*, Pais, Galison, Forman, Whitaker, Beller, Mehra & Rechenberg (6 vols, definitive history), Kuhn *Black-Body Theory*.

## 10. Known pitfalls to avoid

- **"Wavefunction collapse" presented as physical mechanism** — present as the formal rule; interpretation deferred to D25 with explicit pointer.
- **Bohr model presented as QM** — it is semi-classical precursor; label Level C historical model.
- **Uncertainty principle misstated** as "measurement disturbs" only — cover Robertson–Schrödinger and state-preparation readings without adjudicating.
- **Identical-particle overreach** — exchange symmetry is postulated; its *derivation* from relativistic QM/spin-statistics → pointer to D21/D25.
- **Dirac equation presented as solved** — negative-energy problem, hole theory, need for QED flagged → D21.
- **Born rule treated as derived** — it is postulated in nonrelativistic QM (Everett-style derivations → D25).
- **Correspondence principle used as derivation** — it is heuristic; Ehrenfest theorem gives the actual bridge.
- **"Quantum mechanics is complete" assertions** — EPR presented neutrally; verdicts deferred.
- **Phase-space/hbar→0 limits** — classical limit via wave packets, decoherence pointer → D25/D49; avoid naive "ħ→0" claims.
- **Spin "spinning ball" analogy** — flagged as analogy; spin is intrinsic angular momentum with no classical model.
- **S-matrix conflation** — nonrelativistic scattering S-matrix intro must not preempt D21/D22.
- **Hydrogen fine structure overreach** — Dirac-equation fine structure belongs to relativistic QM section only at statement level; Lamb shift → D21 pointer.
- **Units/sign conventions** — fix ħ explicit, e^{−iHt/ħ} convention, σ matrices convention early; angular-momentum commutator sign conventions differ across texts (flag).

## 11. Completion criteria

All 15 parts developed; exactly 100,000 words target (multi-volume packaging permitted); installments numbered `PHYS-D20-Inst-01.md`…; `audit/PHYS-D20_AUDIT.md` signed off before COMPLETE; metadata updated per S3 after each installment.
