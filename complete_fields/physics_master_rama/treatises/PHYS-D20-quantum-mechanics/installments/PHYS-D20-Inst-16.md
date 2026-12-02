---
title: "PHYSICS DOMAIN 20 — QUANTUM MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D20-quantum-mechanics/installments/PHYS-D20-Inst-16.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D20
department: "IV — Modern Physics and Relativity"
domain_number: 20
domain_title: Quantum Mechanics
version: 2.5
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "100,000"
actual_word_count: "~2,400 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 16 (multi-volume; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–10 §10.1–10.7: postulates, Hilbert space, spectral"
---
# PHYSICS DOMAIN 20 — QUANTUM MECHANICS

```
DOCUMENT ID:            PHYS-D20
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          20
DOMAIN TITLE:           Quantum Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                2.5
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000
ACTUAL WORD COUNT:      ~2,400 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 16 (multi-volume; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–10 §10.1–10.7: postulates, Hilbert space, spectral
                        theorem, CCR, representations, perturbation theory,
                        scattering, group theory, path integrals, density
                        matrices, gauge invariance, relativistic extensions,
                        second quantization
PRIMARY SUBJECTS:       Quantum mechanics advanced topics, WKB approximation,
                        exactly-solvable model zoo, numerical quantum
                        mechanics, generalized measurements, POVMs
RELATED DOMAINS:        PHYS-D01–D03, PHYS-D15, PHYS-D16, PHYS-D18–D19,
                        PHYS-D21–D26, PHYS-D42, PHYS-D44, PHYS-D49
MATHEMATICAL REQUIREMENTS: WKB method, special potentials, numerical methods,
                        POVM formalism
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES        Schrödinger 1926; Born 1926; Dirac 1926/30; von Neumann 1932;
                        Heisenberg 1925; Born–Jordan 1926; Feynman 1948;
                        Wigner 1931; Aharonov–Bohm 1959; Berry 1984; Dirac 1928;
                        Wentzel–Kramers–Brillouin 1926
SECONDARY SOURCES:      Sakurai–Napolitano; Shankar; Griffiths; Cohen-Tannoudji;
                        Landau–Lifshitz; Merzbacher; Ballentine; Weinberg;
                        Gottfried; Teschl; Reed–Simon; Feynman–Hibbs;
                        Schulman; Stone; Bjorken–Drell; Press et al. (numerical)
KNOWN LIMITATIONS:      Installments 17–40 pending; Parts 10–15 incomplete;
                        §10.8–10.10 covered here; §10.11–10.12 pending;
                        QFT boundary → PHYS-D21; interpretation → PHYS-D25;
                        numerical methods → PHYS-D42
NEXT INSTALLMENT:       PHYS-D20-Inst-17.md
```

**Installment:** 16 · **Parts covered:** Part 10 §10.8 (WKB approximation: derivation, Bohr–Sommerfeld connection, turning points) and §10.9 (exactly-solvable model zoo: Morse, Pöschl–Teller, Kronig–Penney, delta comb, quantum graphs) and §10.10 (numerical QM intro: finite-difference, basis diagonalization, split-operator) · **Evidence classification:** Levels A–E marked where relevant.

**Coverage note.** This installment covers the three remaining technical topics of Part 10: §10.8 the WKB approximation — the semiclassical method that connects quantum mechanics to classical mechanics through an expansion in \(\hbar\); §10.9 the exactly-solvable model zoo — the catalog of potentials solvable in closed form that serve as benchmarks for approximation methods; and §10.10 numerical quantum mechanics — the computational methods that solve problems beyond analytical reach. Each is treated at the level needed for the remaining parts; detailed numerical methods are deferred to PHYS-D42, detailed WKB theory to PHYS-D03/D49. One worked example and one figure accompany the text. §10.11–10.12 (generalized measurements/POVMs, formal open problems) complete Part 10 in Installment 17.

---

# PART 10 — ADVANCED AND SPECIALIZED TOPICS (CONTINUED)

## 10.8 The WKB Approximation

### 10.8.1 Derivation and the semiclassical expansion

The WKB approximation (Wentzel–Kramers–Brillouin, 1926) is the systematic expansion of the Schrödinger equation in powers of \(\hbar\). Writing the wavefunction as \(\psi(x)=e^{iW(x)/\hbar}\), the time-independent Schrödinger equation becomes the **Hamilton–Jacobi equation**
\[
\frac{1}{2m}\left(\frac{dW}{dx}\right)^2+V(x)=E,
\]
the classical equation for the action \(W\). The solution is
\[
W(x)=\int^x p(x')\,dx',\qquad p(x)=\sqrt{2m[E-V(x)]},
\]
giving the WKB wavefunction \(\psi_{\mathrm{WKB}}(x)=\frac{C}{\sqrt{p(x)}}e^{\pm\frac{i}{\hbar}\int p\,dx}\) in classically allowed regions and \(\psi_{\mathrm{WKB}}(x)=\frac{C}{\sqrt{|p(x)|}}e^{\pm\frac{1}{\hbar}\int|p|\,dx}\) in forbidden regions — oscillatory where \(E>V\), exponential where \(E<V\) (Level A [D20-B27]; full theory → PHYS-D03/D49).

The WKB approximation is valid when the de Broglie wavelength \(\lambda=\hbar/p\) varies slowly compared to the potential's scale — the **semiclassical condition** \(\left|\frac{d\lambda}{dx}\right|\ll1\), or equivalently \(p^2\gg\hbar|dp/dx|\). It fails near **turning points** where \(p=0\) (the classical turning points \(E=V(x)\)), requiring Airy-function matching — the connection formulas that link the oscillatory and exponential solutions (Level A [D20-B27]).

### 10.8.2 Bohr–Sommerfeld quantization

The WKB quantization condition — the requirement that the wavefunction be single-valued around a closed classical orbit — gives the **Bohr–Sommerfeld quantization rule**
\[
\oint p\,dx=\left(n+\tfrac12\right)h,\qquad n=0,1,2,\ldots
\]
which reproduces the exact spectra of the harmonic oscillator and infinite well, and approximates the spectra of general potentials. The \(\tfrac12\) is the Maslov correction from the two turning points — a purely quantum correction that makes the WKB quantization exact for the oscillator (Level B [D20-B27]).

The WKB approximation is the bridge between quantum and classical mechanics: it shows that quantum energy levels are determined by the classical action integral, with quantum corrections appearing as powers of \(\hbar\). It is the foundation of semiclassical physics — the study of how quantum systems behave when \(\hbar\) is small but not zero — and it connects to quantum chaos (→ PHYS-D49) through the Gutzwiller trace formula (Level B [D20-B27, B34]).

## 10.9 The Exactly-Solvable Model Zoo

Beyond the six systems of §5.4.3, several other potentials are exactly solvable and serve as benchmarks for approximation methods:

- **Morse potential** \(V(x)=D_e(1-e^{-a(x-x_e)})^2\): models molecular vibrations with anharmonicity; eigenvalues \(E_n=\hbar\omega_e(n+\tfrac12)-\hbar\omega_ex_e(n+\tfrac12)^2\) show the vibrational anharmonicity of real molecules (→ PHYS-D19).

- **Pöschl–Teller potential** \(V(x)=-\frac{\hbar^2\lambda(\lambda+1)}{2m a^2}\mathrm{sech}^2(x/a)\): a solvable potential with a finite number of bound states; used as a model for nuclear and molecular potentials.

- **Kronig–Penney model**: a periodic array of delta-function or square barriers; gives the band structure of solids — the simplest model showing how periodic potentials produce allowed bands and forbidden gaps (→ PHYS-D26/D30).

- **Delta-function comb**: an infinite array of delta potentials; exactly solvable for both bound and scattering states; models superlattices and quantum graphs.

- **Quantum graphs**: networks of one-dimensional wires connected at vertices; exactly solvable for simple topologies; models mesoscopic systems and quantum chaos (→ PHYS-D49).

Each of these models illustrates a different aspect of quantum mechanics — anharmonicity, finite-range potentials, periodicity, singular interactions, and network topology — and each serves as a benchmark for the approximation methods of §7.8 and §10.8 (Level B [D20-B27, B48]).

## 10.10 Numerical Quantum Mechanics

Most quantum systems are not exactly solvable, and perturbation theory fails when the perturbation is not small. Numerical methods provide the practical solution. The three main approaches are:

1. **Finite-difference methods**: discretize space on a grid, replace derivatives with finite differences, and diagonalize the resulting matrix Hamiltonian. Simple and general but limited by grid size (the "curse of dimensionality" — \(N\) grid points per dimension gives \(N^d\) total points for \(d\) dimensions) (Level B [D20-B48]).

2. **Basis-set methods**: expand the wavefunction in a complete basis (plane waves, harmonic-oscillator eigenstates, atomic orbitals) and diagonalize the Hamiltonian matrix in that basis. Efficient for bound states and for systems with known approximate eigenfunctions (Level B [D20-B48]).

3. **Split-operator methods**: for time-dependent problems, split the evolution into kinetic and potential parts that can be applied separately in different representations (position for \(V\), momentum for \(T\)), using the Fourier transform to switch between them. This is the basis of the split-operator Fourier transform method used in quantum dynamics simulations (Level B [D20-B48]; detailed → PHYS-D42).

The numerical methods are not approximations in the perturbative sense — they are exact solutions of the discretized problem, and their accuracy is controlled by the grid spacing or basis size. They are the workhorse of modern quantum mechanics: from atomic structure calculations to quantum dynamics simulations to quantum chemistry (→ PHYS-D42) (Level B [D20-B48]).

**Worked Example 10.3 — WKB quantization for the quartic oscillator.** For \(V(x)=\frac12m\omega^2x^2+\lambda x^4\), the WKB quantization condition gives approximate energy levels. In the limit \(\lambda\to0\), it reproduces the harmonic oscillator spectrum \(E_n=\hbar\omega(n+\tfrac12)\). For small \(\lambda\), first-order perturbation theory gives \(E_n^{(1)}=\lambda\langle n|x^4|n\rangle=\lambda\frac{3\hbar^2}{4m^2\omega^2}(2n^2+2n+1)\) — the anharmonic correction that makes the level spacing decrease with \(n\) (unlike the harmonic oscillator's equal spacing). The WKB approximation captures this behavior qualitatively and quantitatively for large \(n\), where the semiclassical condition is best satisfied. **Unit check:** \(\lambda\) has units J·m⁻⁴ (energy per length⁴); \(\langle x^4\rangle\) in m⁴; product in J ✓; \(E_n^{(1)}\) in J ✓. This example shows how WKB and perturbation theory complement each other: perturbation theory is accurate for low-lying states and small \(\lambda\), WKB is accurate for high-lying states and large \(n\) — together they cover the full spectrum (Level B [D20-B27]).

**Figure 10.3** (textual description): Three-panel diagram. Left "WKB": potential V(x) with energy E, classically allowed region (oscillatory ψ) and forbidden regions (exponential decay); turning points marked; wavefunction amplitude ∝1/√p(x) larger where p small. Middle "Model zoo": five potentials sketched — Morse (anharmonic well), Pöschl–Teller (sech² well), Kronig–Penney (periodic barriers → bands), delta comb (periodic deltas), quantum graph (network of wires). Right "Numerical QM": three methods — finite difference (grid), basis diagonalization (matrix), split-operator (FFT between position/momentum).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        20 — Quantum Mechanics
CURRENT DOCUMENT ID:   PHYS-D20
CURRENT PART:          10 IN PROGRESS
CURRENT CHAPTER:       Ch. 10 (Part 10 — Advanced & Specialized Topics)
COMPLETED SECTIONS:    Part 10 §10.8.1–10.8.2 (WKB: ψ=e^{iW/ħ},
                       Hamilton–Jacobi equation, ψ_WKB=C/√p·e^{±i∫pdx/ħ}
                       allowed, exponential forbidden; turning points,
                       Airy matching, connection formulas; Bohr–Sommerfeld
                       ∮pdx=(n+½)h, Maslov correction, exact for
                       oscillator, semiclassical limit →D49);
                       Part 10 §10.9 (model zoo: Morse, Pöschl–Teller,
                       Kronig–Penney →bands →D26, delta comb, quantum
                       graphs →D49); Part 10 §10.10.1–10.10.3 (numerical
                       QM: finite-difference, basis-set, split-operator;
                       curse of dimensionality; exact for discretized
                       problem →D42)
IN PROGRESS SECTIONS:  Part 10 §10.11 (generalized measurements, POVMs)
WORD COUNT:            This installment ~2,400; cumulative ~63,457
                       (Inst-01: 4,247; Inst-02: 5,920; Inst-03: 5,397;
                       Inst-04: 7,166; Inst-05: 7,620; Inst-06: 6,017;
                       Inst-07: 4,297; Inst-08: 3,593; Inst-09: 2,981;
                       Inst-10: 2,357; Inst-11: 2,335; Inst-12: 2,992;
                       Inst-13: 1,904; Inst-14: 2,278; Inst-15: 1,952;
                       Inst-16: ~2,400)
WORKED EXAMPLES:       Worked Example 10.3: WKB + perturbation for quartic
                       oscillator V=½mω²x²+λx⁴ — E_n^(1)=λ⟨x⁴⟩=λ(3ħ²/4m²ω²)
                       (2n²+2n+1), level spacing decreases with n
FIGURES:               Fig 10.3 WKB + model zoo + numerical methods
IMPORTANT CONCEPTS ESTABLISHED: WKB as ħ-expansion; Bohr–Sommerfeld
                       quantization; turning points and connection
                       formulas; model zoo as benchmarks; numerical QM
                       three methods; curse of dimensionality
CROSS-REFERENCES CREATED: PHYS-D01–D03 (Hamilton-Jacobi, WKB theory),
                       PHYS-D15, PHYS-D18/D19 (molecular vibrations),
                       PHYS-D21 (QFT), PHYS-D26/D30 (bands, Kronig–Penney),
                       PHYS-D42 (computational QM), PHYS-D44, PHYS-D49
                       (quantum chaos, Gutzwiller trace formula)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none known; numbering divergence continues
                       (TOC planned Part 10 in Inst-22–25; actual Inst-14+)
EXACT NEXT GENERATION TASK: Write PHYS-D20-Inst-17.md — Part 10 §10.11:
                       generalized measurements and POVMs (positive
                       operator-valued measures, measurement operators,
                       Kraus operators, quantum operations, →D25 for
                       interpretation); §10.12 formal open problems
                       (spectral problems, mass gap analogies, QM
                       foundations pointers) — completes Part 10; then
                       begin Part 11 §11.1 comparative analysis if scope
                       permits.
```
