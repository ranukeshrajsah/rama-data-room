---
title: "PHYSICS DOMAIN 20 — QUANTUM MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D20-quantum-mechanics/installments/PHYS-D20-Inst-20.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D20
department: "IV — Modern Physics and Relativity"
domain_number: 20
domain_title: Quantum Mechanics
version: 2.9
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "100,000"
actual_word_count: "~2,200 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 20 (multi-volume; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–12 complete"
primary_subjects: "Reference archive — glossary, equation index,"
---
# PHYSICS DOMAIN 20 — QUANTUM MECHANICS

```
DOCUMENT ID:            PHYS-D20
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          20
DOMAIN TITLE:           Quantum Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                2.9
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000
ACTUAL WORD COUNT:      ~2,200 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 20 (multi-volume; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–12 complete
PRIMARY SUBJECTS:       Reference archive — glossary, equation index,
                        symbol index, constants, conversions, identities
RELATED DOMAINS:        All PHYS-D domains (cross-reference pointers)
MATHEMATICAL REQUIREMENTS: None new; archival compilation
EXPERIMENTAL REQUIREMENTS: None assumed
PRIMARY SOURCES        All previous installments' sources
SECONDARY SOURCES      CODATA 2022; NIST constants database
KNOWN LIMITATIONS:      Installments 21–40 pending; Part 13b, Parts 14–15,
                        supplements incomplete
NEXT INSTALLMENT:       PHYS-D20-Inst-21.md
```

**Installment:** 20 · **Parts covered:** Part 13 §13.1–13.6 (glossary, equation index, symbol index, physical constants, unit conversions, mathematical identities) · **Evidence classification:** Reference material; claims Level A unless noted.

**Coverage note.** Part 13 is the reference and technical archive — the lookup material that makes the treatise usable as a handbook. This installment covers §13.1–13.6: the glossary of QM-specific terms, the equation index (every governing equation with symbols/units/validity pointer), the symbol index, the physical constants table, the unit conversions (atomic units, eV↔J↔K), and the mathematical identities index (commutators, ladder algebra, special-function recurrences). §13.7–13.12 (special-function tables, experimental data tables, historical timeline, scientist table, publication table, textbook recommendations) complete Part 13 in Installment 21.

---

# PART 13 — REFERENCE AND TECHNICAL ARCHIVE

## 13.1 Glossary (selected entries; full ~300-term glossary in Part 15 supplement)

**Aharonov–Bohm effect** — Phase shift acquired by a charged particle encircling magnetic flux, even in a field-free region; demonstrates physical reality of the vector potential (§10.4).

**Amplitude** — The complex coefficient \(c_n=\langle n|\psi\rangle\) of a state in a basis expansion; probability is its squared modulus (Born rule).

**Annihilation operator** \(\hat a\) — Ladder operator that lowers oscillator energy by \(\hbar\omega\); \([\hat a,\hat a^\dagger]=1\) (§6.3.2).

**Berry phase** — Geometric phase acquired during adiabatic cyclic evolution, depending only on the path in parameter space (§10.4.3).

**Born rule** — Probability of measurement outcome \(a_n\) is \(|\langle a_n|\psi\rangle|^2\) (§5.1).

**Bra-ket notation** — Dirac's notation: \(|\psi\rangle\) ket (vector), \(\langle\psi|\) bra (dual vector), \(\langle\phi|\psi\rangle\) inner product.

**Canonical commutation relations (CCR)** — \([\hat x_i,\hat p_j]=i\hbar\delta_{ij}\) and \([\hat x_i,\hat x_j]=[\hat p_i,\hat p_j]=0\); the algebraic foundation of QM (§5.3.1).

**Clebsch–Gordan coefficients** — Coupling coefficients for addition of angular momenta (§7.6.2).

**Coherent state** — Minimum-uncertainty oscillator state, eigenstate of \(\hat a\); classical-like quantum state (§7.3.1).

**Compton wavelength** — \(\lambda_C=h/(m_ec)=0.00243\) nm for electron; maximum Compton shift (§8.1.3).

**Continuity equation** — \(\partial_t\rho+\nabla\cdot\mathbf{j}=0\) with \(\rho=|\psi|^2\), \(\mathbf{j}=(\hbar/2mi)(\psi^*\nabla\psi-\psi\nabla\psi^*)\) (§5.2.3).

**Density matrix** — \(\hat\rho=\sum_i p_i|\psi_i\rangle\langle\psi_i|\) for mixed states; \(\hat\rho=|\psi\rangle\langle\psi|\) for pure states (§10.3).

**Dirac equation** — First-order relativistic wave equation for spin-1/2 particles (§6.4.2).

**Dyson series** — Time-ordered perturbation expansion of the evolution operator (§10.5.1).

**Ehrenfest theorem** — \(d\langle x\rangle/dt=\langle p\rangle/m\), \(d\langle p\rangle/dt=-\langle\nabla V\rangle\); bridge to classical mechanics (§5.3.4).

**Eigenvalue/eigenstate** — Solutions of \(\hat A|a\rangle=a|a\rangle\); eigenvalues are possible measurement outcomes (§4.2).

**Expectation value** — \(\langle\hat A\rangle=\langle\psi|\hat A|\psi\rangle\); spectral average (§5.1).

**Fermi's golden rule** — Transition rate \(W=(2\pi/\hbar)|\langle f|\hat V|i\rangle|^2\rho(E_f)\) for continuum final states (§7.9.2).

**Fourier transform** — Unitary map between position and momentum representations, \(\phi(p)=(2\pi\hbar)^{-1/2}\int\psi(x)e^{-ipx/\hbar}dx\) (§4.4.1).

**Gauge invariance** — Invariance under \(\psi\to e^{iq\chi/\hbar c}\psi\), \(\mathbf{A}\to\mathbf{A}+\nabla\chi\); basis of minimal coupling (§10.4).

**Hamiltonian** — \(\hat H=\hat T+\hat V=\hat{\mathbf p}^2/2m+V(\hat{\mathbf x})\); generator of time evolution (§5.2.2).

**Heisenberg equation** — \(d\hat A/dt=(i/\hbar)[\hat H,\hat A]+\partial\hat A/\partial t\) (§5.3.2).

**Hilbert space** — Complete inner-product space of states; the arena of QM (§4.1).

**Klein–Gordon equation** — Relativistic wave equation for spin-0 particles (§6.4.1).

**Ladder operators** — \(\hat a,\hat a^\dagger\) for oscillator; \(\hat L_\pm\) for angular momentum (§5.3.1, §6.3.2).

**Larmor frequency** — \(\omega_L=g_s\mu_BB_0/\hbar\); spin precession frequency in magnetic field (§7.6.1).

**Minimal coupling** — \(\hat{\mathbf p}\to\hat{\mathbf p}-q\hat{\mathbf A}/c\); gauge-invariant electromagnetic coupling (§5.2.2).

**Operator** — Linear map on Hilbert space; observables are self-adjoint operators (§4.2).

**Partial wave** — Angular-momentum component of scattering; phase shifts \(\delta_\ell\) (§7.10.2).

**Pauli exclusion principle** — Two identical fermions cannot occupy the same quantum state (§7.7.2).

**Path integral** — \(K=\int\mathcal{D}xe^{iS/\hbar}\); Feynman's sum-over-histories formulation (§10.2).

**POVM** — Positive operator-valued measure; generalized measurement formalism (§10.11).

**Projection postulate** — After measuring \(a_n\), state collapses to \(|a_n\rangle\) (§5.1).

**Quantum number** — Eigenvalue label (n, l, m, s, ...) characterizing a state (§7.5).

**Ray** — Equivalence class \(\{e^{i\alpha}|\psi\rangle\}\); the physical state (§4.1).

**Scattering amplitude** — \(f(\theta)\); coefficient of outgoing spherical wave; \(d\sigma/d\Omega=|f|^2\) (§7.10.1).

**Self-adjoint operator** — Operator equal to its adjoint on a dense domain; guarantees real eigenvalues (§4.2.4).

**Slater determinant** — Antisymmetric wavefunction for N fermions (§7.7.3).

**Spectral theorem** — Self-adjoint operators decompose as \(\hat A=\sum a_n|n\rangle\langle n|+\int\lambda d\hat E(\lambda)\) (§4.2.6).

**Spin** — Intrinsic angular momentum; \(s=\tfrac12\) for electrons/protons/neutrons; SU(2) representation (§7.6).

**Stationary state** — Energy eigenstate \(|\phi_n\rangle\) with time dependence \(e^{-iE_nt/\hbar}\); probability density time-independent (§5.2.1).

**Stern–Gerlach experiment** — 1922 experiment demonstrating spin space quantization (§8.3).

**Superposition** — Linear combination \(|\psi\rangle=\sum c_n|n\rangle\); source of interference (§4.1).

**Symmetrization postulate** — Bosons symmetric, fermions antisymmetric under particle exchange (§7.7.1).

**Tensor product** — \(\mathcal{H}_{AB}=\mathcal{H}_A\otimes\mathcal{H}_B\); Hilbert space of composite systems (§4.1.3).

**Uncertainty principle** — \(\Delta A\,\Delta B\ge\frac12|\langle[\hat A,\hat B]\rangle|\); Robertson–Schrödinger bound (§5.3.1).

**Unitarity** — \(\hat U^\dagger\hat U=\hat I\); preserves inner products and probability (§4.2.4).

**Variational principle** — \(E[\psi_{\mathrm{trial}}]\ge E_0\); upper bound on ground-state energy (§7.8.2).

**Von Neumann entropy** — \(S=-\mathrm{Tr}\,\hat\rho\ln\hat\rho\); measure of mixedness (§10.3).

**Wave packet** — Normalizable superposition of plane waves; physical particle state (§7.1.2).

**Wigner's theorem** — Symmetries of transition probabilities are represented by unitary/antiunitary operators (§10.1.1).

**WKB approximation** — Semiclassical expansion in \(\hbar\); \(\psi\sim e^{iW/\hbar}\) (§10.8).

**Zeeman effect** — Splitting of energy levels in magnetic field; \(\Delta E=g\mu_BB\) (§7.5.2).

*(Full ~300-term glossary continues in supplement installments; entries above cover the core terminology used throughout Parts 1–12.)*

## 13.2 Equation Index (master list; see also §5.4.1 catalog E1–E21)

| # | Equation | Location | Validity |
|---|----------|----------|----------|
| E1 | \(i\hbar\partial_t\|\psi\rangle=\hat H\|\psi\rangle\) | §5.2.1 | Closed nonrelativistic systems |
| E2 | \(\hat H\|\phi_n\rangle=E_n\|\phi_n\rangle\) | §5.2.1 | Time-independent \(\hat H\) |
| E3 | \(\|\psi(t)\rangle=\hat U(t)\|\psi(0)\rangle=e^{-i\hat Ht/\hbar}\|\psi(0)\rangle\) | §5.2.1 | Time-independent \(\hat H\) |
| E4 | Dyson series for \(\hat U\) | §10.5.1 | Time-dependent perturbation |
| E5 | \(P(a_n)=\|\langle a_n\|\psi\rangle\|^2\) | §5.1 | Born rule |
| E6 | \(\langle\hat A\rangle=\langle\psi\|\hat A\|\psi\rangle\) | §5.1 | Expectation value |
| E7 | \(\Delta A\,\Delta B\ge\frac12\|\langle[\hat A,\hat B]\rangle\|\) | §5.3.1 | Robertson–Schrödinger |
| E8 | \(\partial_t\rho+\nabla\cdot\mathbf{j}=0\) | §5.2.3 | Continuity equation |
| E9 | \([\hat x_i,\hat p_j]=i\hbar\delta_{ij}\) | §5.3.1 | CCR |
| E10 | \([\hat L_i,\hat L_j]=i\hbar\epsilon_{ijk}\hat L_k\) | §5.3.1 | Angular momentum algebra |
| E11 | \(d\hat A/dt=(i/\hbar)[\hat H,\hat A]+\partial\hat A/\partial t\) | §5.3.2 | Heisenberg equation |
| E12 | \(d\langle x\rangle/dt=\langle p\rangle/m\), \(d\langle p\rangle/dt=-\langle\nabla V\rangle\) | §5.3.4 | Ehrenfest theorem |
| E13 | \([\hat H,\hat A]=0\Rightarrow d\langle\hat A\rangle/dt=0\) | §5.4.2 | Conservation theorem |
| E14 | \(W_{i\to f}=(2\pi/\hbar)\|\langle f\|\hat V\|i\rangle\|^2\rho(E_f)\) | §7.9.2 | Fermi golden rule |
| E15 | \(f(\theta)=\sum(2\ell+1)\frac{e^{2i\delta_\ell}-1}{2ik}P_\ell(\cos\theta)\) | §7.10.2 | Partial-wave expansion |
| E16 | \(\sigma_{\mathrm{tot}}=\frac{4\pi}{k}\mathrm{Im}\,f(0)\) | §7.10.2 | Optical theorem |
| E17 | \((\frac{1}{c^2}\partial_t^2-\nabla^2+\frac{m^2c^2}{\hbar^2})\phi=0\) | §6.4.1 | Klein–Gordon |
| E18 | \(i\hbar\partial_t\psi=[c\boldsymbol\alpha\cdot\hat{\mathbf p}+\beta mc^2]\psi\) | §6.4.2 | Dirac equation |
| E19 | \(\hat H=\frac{1}{2m}(\hat{\mathbf p}-q\hat{\mathbf A}/c)^2+q\hat\phi+V\) | §5.2.2 | Minimal coupling |
| E20 | \(\phi(p)=(2\pi\hbar)^{-1/2}\int\psi(x)e^{-ipx/\hbar}dx\) | §4.4.1 | Fourier transform |
| E21 | \(\hat I=\sum_n\|n\rangle\langle n\|=\int\|x\rangle\langle x\|dx\) | §4.1.2 | Resolution of identity |

## 13.3 Symbol Index (selected)

\(\hat A,\hat B\) — generic self-adjoint operators; \(\hat H\) — Hamiltonian; \(\hat U\) — unitary evolution operator; \(|\psi\rangle\) — state vector; \(\langle\psi|\) — dual vector; \(|x\rangle,|p\rangle\) — position/momentum eigenstates; \(|n\rangle,|l,m\rangle\) — discrete basis states; \(\psi(x)\) — position-space wavefunction; \(\phi(p)\) — momentum-space wavefunction; \(\rho\) — probability density or density matrix (context); \(\mathbf{j}\) — probability current; \(E_n\) — energy eigenvalues; \(k\) — wave number; \(p\) — momentum; \(\hbar\) — reduced Planck constant; \(m\) — mass; \(V(x)\) — potential; \(\omega\) — angular frequency; \(\alpha\) — fine-structure constant; \(\mu_B\) — Bohr magneton; \(a_0\) — Bohr radius; \(R_\infty\) — Rydberg constant.

## 13.4 Physical Constants Table (CODATA 2022, exact values where applicable)

| Constant | Symbol | Value | Units |
|----------|--------|-------|-------|
| Planck constant | \(h\) | 6.62607015×10⁻³⁴ | J·s (exact) |
| Reduced Planck constant | \(\hbar=h/2\pi\) | 1.054571817×10⁻³⁴ | J·s |
| Speed of light | \(c\) | 299792458 | m/s (exact) |
| Electron mass | \(m_e\) | 9.1093837015×10⁻³¹ | kg |
| Proton mass | \(m_p\) | 1.67262192595×10⁻²⁷ | kg |
| Neutron mass | \(m_n\) | 1.67492749804×10⁻²⁷ | kg |
| Elementary charge | \(e\) | 1.602176634×10⁻¹⁹ | C (exact) |
| Fine-structure constant | \(\alpha=e^2/4\pi\epsilon_0\hbar c\) | 7.2973525693×10⁻³ | dimensionless |
| Bohr radius | \(a_0=4\pi\epsilon_0\hbar^2/m_ee^2\) | 5.29177210903×10⁻¹¹ | m |
| Rydberg constant | \(R_\infty\) | 1.0973731568160×10⁷ | m⁻¹ |
| Rydberg energy | \(E_R=hcR_\infty\) | 13.605693122994 | eV |
| Bohr magneton | \(\mu_B=e\hbar/2m_e\) | 9.2740100783×10⁻²⁴ | J/T |
| Compton wavelength | \(\lambda_C=h/m_ec\) | 2.42631023867×10⁻¹² | m |
| Electron volt | eV | 1.602176634×10⁻¹⁹ | J (exact) |

## 13.5 Unit Conversions

- **Atomic units (a.u.):** \(\hbar=m_e=e=1\); length unit = Bohr radius \(a_0=0.529\) Å; energy unit = Hartree \(E_h=27.211\) eV; time unit = \(\hbar/E_h=2.419\times10^{-17}\) s.
- **eV ↔ J:** 1 eV = 1.602176634×10⁻¹⁹ J (exact).
- **eV ↔ K:** 1 eV/k_B = 11604.5 K (k_B = 1.380649×10⁻²³ J/K exact).
- **eV ↔ frequency:** 1 eV/h = 2.41799×10¹⁴ Hz; 1 eV/\(\hbar\) = 1.519×10¹⁵ rad/s.
- **Natural units (boundary → PHYS-D21):** \(\hbar=c=1\); mass, energy, momentum, frequency all in same units; used in QFT but NOT in nonrelativistic QM.

## 13.6 Mathematical Identities Index

- **Commutator identities:** \([\hat A,\hat B\hat C]=[\hat A,\hat B]\hat C+\hat B[\hat A,\hat C]\); \([\hat A,\hat B]^\dagger=[\hat B^\dagger,\hat A^\dagger]\); Jacobi identity \([\hat A,[\hat B,\hat C]]+[\hat B,[\hat C,\hat A]]+[\hat C,[\hat A,\hat B]]=0\).
- **Ladder algebra:** \([\hat a,\hat a^\dagger]=1\); \([\hat N,\hat a]=-\hat a\), \([\hat N,\hat a^\dagger]=\hat a^\dagger\); \(\hat N=\hat a^\dagger\hat a\); \(\hat a|n\rangle=\sqrt{n}|n-1\rangle\), \(\hat a^\dagger|n\rangle=\sqrt{n+1}|n+1\rangle\).
- **Angular momentum:** \([\hat L_i,\hat L_j]=i\hbar\epsilon_{ijk}\hat L_k\); \(\hat L^2=\hat L_z^2+\frac12(\hat L_+\hat L_-+\hat L_-\hat L_+)\); \(\hat L_\pm|l,m\rangle=\hbar\sqrt{l(l+1)-m(m\pm1)}|l,m\pm1\rangle\).
- **Special functions:** Hermite polynomials \(H_n\) satisfy \(y''-2xy'+2ny=0\); Legendre \(P_l\) satisfy \((1-x^2)y''-2xy'+l(l+1)y=0\); spherical harmonics \(Y_l^m\) orthonormal on \(S^2\); Laguerre \(L_n^k\) weight \(\rho^ke^{-\rho}\); Bessel \(j_\ell,y_\ell\) satisfy spherical Bessel equation.
- **Gaussian integrals:** \(\int_{-\infty}^{\infty}e^{-ax^2}dx=\sqrt{\pi/a}\); \(\int_{-\infty}^{\infty}x^2e^{-ax^2}dx=\frac{\sqrt{\pi}}{2a^{3/2}}\); used throughout for wave packets and perturbation theory.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        20 — Quantum Mechanics
CURRENT DOCUMENT ID:   PHYS-D20
CURRENT PART:          13 IN PROGRESS
CURRENT CHAPTER:       Ch. 13 (Part 13 — Reference & Technical Archive)
COMPLETED SECTIONS:    Part 13 §13.1–13.6 (glossary ~50 core terms A–Z;
                       equation index E1–E21 master table with validity;
                       symbol index selected; constants table CODATA 2022
                       with exact values; unit conversions atomic/natural
                       units, eV↔J↔K↔Hz; mathematical identities:
                       commutators, ladder algebra, angular momentum,
                       special functions, Gaussian integrals)
IN PROGRESS SECTIONS:  Part 13 §13.7–13.12 (special functions, experiment
                       tables, timeline, scientists, publications,
                       textbooks)
WORD COUNT:            This installment ~2,200; cumulative ~69,422
                       (Inst-01: 4,247; Inst-02: 5,920; Inst-03: 5,397;
                       Inst-04: 7,166; Inst-05: 7,620; Inst-06: 6,017;
                       Inst-07: 4,297; Inst-08: 3,593; Inst-09: 2,981;
                       Inst-10: 2,357; Inst-11: 2,335; Inst-12: 2,992;
                       Inst-13: 1,904; Inst-14: 2,278; Inst-15: 1,952;
                       Inst-16: 1,621; Inst-17: 1,512; Inst-18: 1,700;
                       Inst-19: 1,511; Inst-20: ~2,200)
WORKED EXAMPLES:       none (reference archive part)
FIGURES:               none
IMPORTANT CONCEPTS ESTABLISHED: glossary, equation index, constants,
                       conversions, identities — lookup infrastructure
CROSS-REFERENCES CREATED: all domains (cross-reference pointers)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none known
EXACT NEXT GENERATION TASK: Write PHYS-D20-Inst-21.md — Part 13 §13.7–13.12:
                       special-function reference tables (Hermite,
                       Legendre, spherical harmonics, Bessel, Laguerre);
                       experimental data tables (Rydberg, fine structure,
                       hydrogen levels, particle masses); historical
                       timeline 1899–1935 + modern milestones; scientist
                       table ~60 entries; landmark publication table;
                       textbook/review recommendation table — completes
                       Part 13; then Part 14 synthesis + Part 15
                       bibliography.
```
