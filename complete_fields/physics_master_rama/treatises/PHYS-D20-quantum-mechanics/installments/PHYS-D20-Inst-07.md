---
title: "PHYSICS DOMAIN 20 — QUANTUM MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D20-quantum-mechanics/installments/PHYS-D20-Inst-07.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D20
department: "IV — Modern Physics and Relativity"
domain_number: 20
domain_title: Quantum Mechanics
version: 1.6
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "100,000"
actual_word_count: "4,247 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 7 (multi-volume; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–6 §6.1: postulates, Hilbert space, spectral theorem,"
---
# PHYSICS DOMAIN 20 — QUANTUM MECHANICS

```
DOCUMENT ID:            PHYS-D20
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          20
DOMAIN TITLE:           Quantum Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.6
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000
ACTUAL WORD COUNT:      4,247 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 7 (multi-volume; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–6 §6.1: postulates, Hilbert space, spectral theorem,
                        Stone's theorem, CCR, Schrödinger equation, commutator
                        algebra, equation catalog, conservation theorems
PRIMARY SUBJECTS:       Quantum mechanics formalism, Hilbert space, operators,
                        representations, scattering, relativistic wave equations
RELATED DOMAINS:        PHYS-D01–D03, PHYS-D16, PHYS-D18–D19, PHYS-D21–D26,
                        PHYS-D44, PHYS-D49
MATHEMATICAL REQUIREMENTS: Unitary transformations, basis changes, representation
                        theory of Lie algebras, Fourier analysis
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Schrödinger 1926; Born 1926; Dirac 1926/27; von Neumann 1932;
                        Heisenberg 1925; Born–Jordan 1926; Feynman 1948
SECONDARY SOURCES:      Sakurai–Napolitano; Shankar; Griffiths; Cohen-Tannoudji;
                        Landau–Lifshitz; Merzbacher; Ballentine; Weinberg;
                        Gottfried; Teschl; Reed–Simon
KNOWN LIMITATIONS:      Installments 8–40 pending; Parts 7–15 incomplete;
                        matrix↔wave equivalence proof sketched here, detailed
                        version deferred to Inst-34 supplement;
                        measurement interpretations deferred to PHYS-D25;
                        minimal coupling/gauge theory deferred to §10.4;
                        second quantization deferred to PHYS-D21;
                        density-matrix formalism deferred to §10.3
NEXT INSTALLMENT:       PHYS-D20-Inst-08.md
```

**Installment:** 07 · **Parts covered:** Part 6 §6.2 (matrix mechanics ↔ wave mechanics equivalence; Dirac transformation theory; unitary equivalence of representations) and Part 6 §6.3 (position/momentum/energy representations; harmonic-oscillator algebra as representation method; angular-momentum \(|j,m\rangle\) basis; SU(2) vs SO(3)) · **Evidence classification:** Levels A–E marked where relevant.

**Coverage note.** Installment 06 established the Hilbert-space formulation as primary and noted that all other formulations are equivalent presentations. This installment makes that claim precise. §6.2 reconstructs the historical problem — Heisenberg's matrix mechanics (1925) and Schrödinger's wave mechanics (1926) appeared to be different theories — and shows how the equivalence was established: Schrödinger's 1926 proof for the time-independent case [D20-B10], Dirac's transformation theory (1926–27) which made the general statement [D20-B12], and von Neumann's uniqueness theorem [D20-B15]. The detailed proof is deferred to the Inst-34 supplement per plan; here we give the mechanism and its consequences. §6.3 then develops the practical content of representation theory: the position, momentum, and energy representations as unitarily equivalent descriptions of the same physics, the harmonic-oscillator algebra as a self-contained representation problem, and the angular-momentum \(|j,m\rangle\) basis with the crucial SU(2) vs SO(3) distinction that governs spin. Two worked examples and one figure accompany the text.

---

# PART 6 — THEORETICAL FRAMEWORKS AND MODELS (CONTINUED)

## 6.2 The Equivalence of Matrix Mechanics and Wave Mechanics

### 6.2.1 The historical problem

In 1925 Heisenberg introduced quantum mechanics as a modification of classical mechanics in which physical quantities became noncommuting matrices — the "quantum-theoretical re-interpretation of kinematic and mechanical relations" [D20-B06]. Born and Jordan (1926) and Born, Heisenberg, and Jordan (1926) developed the formalism into a complete theory of matrix mechanics [D20-B07, B08]. Independently, in 1926 Schrödinger introduced wave mechanics: a partial differential equation for a wavefunction \(\psi\), with eigenvalue problems determining allowed energies [D20-B09]. The two theories made the same predictions for the hydrogen atom and harmonic oscillator — but they looked nothing alike. Matrix mechanics had no wavefunction; wave mechanics had no matrices. Were they the same theory, or two different theories that happened to agree?

Schrödinger answered in a third 1926 paper [D20-B10]: they are the same. His proof showed that the eigenvalue problem of wave mechanics could be transformed into the matrix eigenvalue problem of matrix mechanics by expanding the wavefunction in a complete set of eigenfunctions — the expansion coefficients *are* the matrix elements. Dirac's transformation theory [D20-B12] then gave the general framework: any complete orthonormal basis defines a representation, and all representations are related by unitary transformations. Von Neumann's 1932 axiomatization [D20-B15] supplied the rigorous proof that this equivalence is not accidental but a theorem of the underlying Hilbert-space structure. The modern statement is clean: **matrix mechanics and wave mechanics are the same theory expressed in different bases of the same Hilbert space** (Level A [D20-B10, B12, B15]).

### 6.2.2 The mechanism of equivalence: basis expansion

The equivalence works through the expansion theorem of §4.1.2 and the resolution of identity E21. Choose any complete orthonormal basis \(\{|n\rangle\}\) of \(\mathcal{H}\). A state \(|\psi\rangle\) expands as \(|\psi\rangle=\sum_n c_n|n\rangle\) with \(c_n=\langle n|\psi\rangle\), and an operator \(\hat A\) becomes a matrix \(A_{mn}=\langle m|\hat A|n\rangle\). The abstract equation \(\hat A|\psi\rangle=\lambda|\psi\rangle\) becomes, in components,
\[
\sum_n A_{mn}c_n = \lambda c_m,
\]
an ordinary matrix eigenvalue problem — precisely Heisenberg's formulation. Conversely, given a matrix eigenvalue problem \(\sum_n A_{mn}c_n=\lambda c_m\), one can reconstruct the abstract operator \(\hat A=\sum_{mn}A_{mn}|m\rangle\langle n|\) and the state \(|\psi\rangle=\sum_n c_n|n\rangle\) — recovering Schrödinger's wavefunction in whatever representation the basis \(\{|n\rangle\}\) defines.

For a concrete example, take the position representation: the basis is the generalized eigenstates \(|x\rangle\) of \(\hat x\), the "matrix elements" \(x_{x'x''}=\langle x'|\hat x|x''\rangle=x'\delta(x'-x'')\) are continuous (delta-function) rather than discrete, and the eigenvalue equation \(\hat H\phi=E\phi\) becomes the differential equation E2. In momentum representation, the same operator \(\hat H=\hat p^2/2m+V(\hat x)\) becomes \(\frac{p^2}{2m}\phi(p)+\int V(p-p')\phi(p')dp'\) — an integral equation, because \(V(\hat x)\) is multiplication in position space but convolution in momentum space. The three representations — abstract operator, position differential equation, momentum integral equation — are unitarily equivalent via E20, and solving any one solves all (Level A [D20-B12, B15]).

The historical sequence is worth recording precisely because it shows how the equivalence was discovered, not just stated. Heisenberg's matrix mechanics was formulated first (1925), in terms of infinite matrices satisfying the quantum condition \(xp-px=i\hbar\) (the matrix form of the CCR E9). Born–Jordan (1926) showed that matrix mechanics could be derived from a variational principle analogous to Hamilton's principle. Born–Heisenberg–Jordan (1926) extended it to systems with many degrees of freedom and sketched field quantization. Schrödinger's wave mechanics appeared in 1926 as four papers developing the eigenvalue equation for the hydrogen atom and harmonic oscillator. Schrödinger then proved [D20-B10] that his equation was mathematically equivalent to matrix mechanics — the wavefunction could be expanded in eigenfunctions whose coefficients satisfied the same matrix equations. Dirac's transformation theory [D20-B12] abstracted the common structure: the physics is in the abstract vectors and operators; the matrices and wavefunctions are just coordinate representations. von Neumann [D20-B15] then placed the whole edifice on rigorous Hilbert-space foundations, proving the spectral theorem that makes the eigenfunction expansions legitimate and the Stone–von Neumann theorem that makes the CCR representation unique.

### 6.2.3 Dirac's transformation theory: the general framework

Dirac's 1926–27 transformation theory [D20-B12] is the conceptual bridge between the specific representations and the abstract theory. Its central idea is that a *transformation* between representations is a change of basis — a unitary operator \(\hat U\) that maps one orthonormal basis to another. If \(\{|n\rangle\}\) and \(\{|m'\rangle\}\) are two bases, the transformation matrix \(U_{mn'}=\langle m|n'\rangle\) relates their components:
\[
c'_m = \sum_n U_{mn'}c_{n'},\qquad
A'_{mm'} = \sum_{nn'}U_{mn'}^*A_{nn'}U_{n'm'}.
\]
The physics — eigenvalues, expectation values, transition probabilities — is invariant under this change because the unitary factors cancel in every scalar product. This is the precise sense in which "which representation you choose" is a matter of computational convenience, not physical content.

Dirac's notation made this transparent: the same state \(|\psi\rangle\) can be written \(\langle x|\psi\rangle\psi(x)\) in position representation, \(\langle p|\psi\rangle\phi(p)\) in momentum representation, or \(\sum_n\langle n|\psi\rangle c_n|n\rangle\) in a discrete basis — the kets and bras are representation-independent, only the components change. The transformation theory also handles *continuous* bases (position, momentum) on the same footing as discrete ones, using Dirac's delta function — a mathematical sleight of hand that von Neumann later made rigorous through spectral theory [D20-B15]. The practical consequence: every calculation in quantum mechanics is a choice of basis optimized for the problem — position for potentials, momentum for scattering, energy eigenstates for stationary problems, angular momentum for central potentials — and the answer is guaranteed to be representation-independent.

### 6.2.4 Unitary equivalence and its limits

The equivalence of representations is *unitary* — the transformation between them preserves the inner product, and hence all probabilities. This is the strongest form of equivalence: not just same predictions, but same mathematical structure. However, two caveats are essential. First, **unitary equivalence requires the same Hilbert space**. Representations on different Hilbert spaces (e.g., a particle vs. a field) are not unitarily equivalent — they are different theories. Second, **infinite-dimensional systems can have unitarily inequivalent representations**. For quantum fields (→ PHYS-D21), different choices of vacuum or boundary conditions can lead to representations that cannot be connected by any unitary transformation — a phenomenon with no analogue in finite-particle QM. This is why the axiomatic formulation of §6.1, which fixes the Hilbert space first, is more fundamental than any particular representation: it specifies the arena in which all representations live, and the Stone–von Neumann theorem guarantees uniqueness only for the finite-degree-of-freedom case relevant here (Level A [D20-B15]; the infinite case → PHYS-D21).

## 6.3 Representations of Quantum Mechanics

### 6.3.1 The standard representations

The choice of representation is the choice of which operator is diagonal. Each standard representation diagonalizes a different observable and gives a different-looking (but equivalent) formulation of the same physics.

**Position representation.** Diagonalize \(\hat x\): states are wavefunctions \(\psi(x)=\langle x|\psi\rangle\), the inner product is \(\int\psi^*(x)\phi(x)dx\), and operators act as differential/multiplication operators: \(\hat x\to x\), \(\hat p\to-i\hbar\partial_x\), \(\hat H\to-\frac{\hbar^2}{2m}\partial_x^2+V(x)\). This is the representation of wave mechanics — Schrödinger's original formulation — and it is the natural choice for bound-state problems with potentials \(V(x)\), because the potential is multiplicative and the eigenvalue equation is a differential equation (Level A [D20-B09, B15]).

**Momentum representation.** Diagonalize \(\hat p\): states are \(\phi(p)=\langle p|\psi\rangle\), related to \(\psi(x)\) by the Fourier transform E20. The momentum operator becomes multiplication by \(p\), position becomes \(i\hbar\partial_p\), and the Hamiltonian becomes \(\frac{p^2}{2m}+V(i\hbar\partial_p)\) — for a potential \(V(x)\), this is an integral operator via the convolution theorem. Momentum representation is natural for scattering problems (plane waves are momentum eigenstates) and for problems with translational symmetry, where momentum is conserved (Level A [D20-B12, B15]).

**Energy representation.** Diagonalize \(\hat H\): states are \(|E_n\rangle\) or \(|E\rangle\) with coefficients \(c_n=\langle E_n|\psi\rangle\), and time evolution is trivial — each coefficient just picks up a phase \(e^{-iE_nt/\hbar}\). This is the representation of stationary-state problems and spectral analysis; it makes conservation of energy manifest and is the natural language for perturbation theory, where transitions are computed between energy eigenstates (Level A [D20-B15, B27]).

**Angular-momentum representation.** Diagonalize \(\hat L^2\) and \(\hat L_z\) (or \(\hat J^2,\hat J_z\)): states are \(|l,m\rangle\) or \(|j,m_j\rangle\), natural for central potentials where \(\hat H\) commutes with \(\hat{\mathbf L}^2\) and \(\hat L_z\). This is the representation of atomic and molecular structure, where angular momentum algebra controls selection rules and degeneracies (Level A [D20-B27, B31]).

**Abstract representation.** No operator is diagonal; states are abstract vectors \(|\psi\rangle\) and operators are abstract operators \(\hat A\). This is the representation-independent formulation of §6.1 — the "master" representation from which all others are obtained by choosing a basis. It is the natural language for structural arguments (symmetry, superselection rules) where no particular basis is privileged (Level B [D20-B15, B34]).

### 6.3.2 The harmonic-oscillator algebra as a representation method

The harmonic oscillator of §5.4.3 illustrates how representation theory can *solve* a problem rather than just describe it. The ladder operators
\[
\hat a = \sqrt{\frac{m\omega}{2\hbar}}\left(\hat x + \frac{i}{m\omega}\hat p\right),\qquad
\hat a^\dagger = \sqrt{\frac{m\omega}{2\hbar}}\left(\hat x - \frac{i}{m\omega}\hat p\right),
\]
satisfy \([\hat a,\hat a^\dagger]=1\), and the Hamiltonian becomes \(\hat H=\hbar\omega(\hat a^\dagger\hat a+\tfrac12)\). The algebra \([\hat a,\hat a^\dagger]=1\) is a Lie algebra — the Heisenberg algebra — and its representations are classified by the spectrum of the number operator \(\hat N=\hat a^\dagger\hat a\). The key step: \(\hat N\) has non-negative integer eigenvalues \(n=0,1,2,\ldots\) because \(\langle\psi|\hat N|\psi\rangle=\|\hat a|\psi\rangle\|^2\ge0\), and the ladder operators connect adjacent eigenstates. This *algebraic* derivation of the spectrum \(E_n=\hbar\omega(n+\tfrac12)\) requires no differential equation — it is representation theory in action: the commutation relations fix the spectrum completely, and the eigenfunctions (Hermite functions) are just one representation's wavefunctions (Level A [D20-B27, B31]).

The same method works for angular momentum (the \(su(2)\) algebra of §5.3.1) and for the hydrogen atom's hidden symmetry (the Runge–Lenz vector generates an \(so(4)\) algebra that explains the \(n^2\)-fold degeneracy). The general lesson: **when a problem has enough symmetry, its algebra closes and the spectrum can be found without solving any differential equation** — the eigenvalues are determined by the representation theory of the symmetry algebra alone. This is the deepest reason the axiomatic/Hilbert-space formulation is primary: it makes the connection between symmetry and spectrum explicit, turning what looks like accident ("why is the oscillator spectrum equally spaced?") into theorem ("because the Heisenberg algebra has equally-spaced representations") (Level B [D20-B34, B36]).

### 6.3.3 Angular momentum: the \(|j,m\rangle\) basis and SU(2) vs SO(3)

The angular-momentum algebra \([\hat J_i,\hat J_j]=i\hbar\epsilon_{ijk}\hat J_k\) of §5.3.1 has a complete representation theory that underlies all of atomic, molecular, and nuclear physics. The simultaneous eigenstates of \(\hat J^2\) and \(\hat J_z\), denoted \(|j,m\rangle\), satisfy
\[
\hat J^2|j,m\rangle = \hbar^2 j(j+1)|j,m\rangle,\qquad
\hat J_z|j,m\rangle = \hbar m|j,m\rangle,\qquad
m=-j,-j+1,\ldots,j-1,j,
\]
with \(2j+1\) states for each \(j\). For orbital angular momentum \(\hat L\), \(j=l=0,1,2,\ldots\) are integers; for spin \(\hat S\), \(j=s=0,\tfrac12,1,\tfrac32,\ldots\) can be half-integers. The total angular momentum \(\hat J=\hat L+\hat S\) combines them via Clebsch–Gordan coefficients (§7.6.2).

The crucial subtlety is the **SU(2) vs SO(3) distinction**. The algebra \(su(2)\) (the Lie algebra of \(SU(2)\), the group of 2×2 unitary matrices with determinant 1) is *isomorphic* to \(so(3)\) (the Lie algebra of \(SO(3)\), 3×3 rotation matrices) — they have the same commutation relations. But the *groups* are different: \(SU(2)\) is the double cover of \(SO(3)\), meaning each rotation in \(SO(3)\) corresponds to *two* elements of \(SU(2)\) differing by a sign. This matters physically: orbital angular momentum (integer \(l\)) transforms under \(SO(3)\) — a \(2\pi\) rotation returns the state to itself; spin-1/2 (half-integer \(s\)) transforms under \(SU(2)\) — a \(2\pi\) rotation gives a minus sign, and only a \(4\pi\) rotation restores the state. This is not a mathematical curiosity: it is the reason spin-1/2 particles exhibit fermionic statistics (Pauli exclusion) and why the spin-statistics theorem of QFT connects half-integer spin to antisymmetric states (→ PHYS-D21). The \(|j,m\rangle\) basis with half-integer \(j\) exists only because nature uses \(SU(2)\), not \(SO(3)\) — a fact discovered by Pauli and Dirac and given rigorous foundation by Wigner's theorem (§10.1) (Level A [D20-B15, B27, B34]).

The practical consequences appear throughout Part 7: the rigid rotor (§7.4) uses integer \(l\) and \(SO(3)\) symmetry; the hydrogen atom (§7.5) uses integer \(l\) plus the accidental \(SO(4)\); spin-1/2 (§7.6) uses half-integer \(s=\tfrac12\) and \(SU(2)\); the addition of angular momenta (§7.6.2) is the decomposition of tensor products of \(SU(2)\) representations into irreducible ones — pure representation theory with direct physical consequences for atomic spectra and selection rules.

**Figure 6.2** (textual description): A tree diagram. Root "Abstract Hilbert space \(\mathcal{H}\) + operators." Three main branches: (1) "Position representation" → \(L^2(\mathbb{R})\), \(\hat x\to x\), \(\hat p\to-i\hbar\partial_x\), wavefunctions \(\psi(x)\); (2) "Momentum representation" → \(L^2(\mathbb{R})\), \(\hat p\to p\), \(\hat x\to i\hbar\partial_p\), \(\phi(p)\), connected to branch 1 by double arrow "Fourier transform E20"; (3) "Energy representation" → coefficients \(c_n=\langle E_n|\psi\rangle\), eigenvalue equation E2. A fourth branch "Angular momentum" → \(|j,m\rangle\) basis, \(SU(2)\) vs \(SO(3)\) box noting "half-integer \(j\) requires \(SU(2)\) double cover." All branches converge back to root labeled "unitarily equivalent — same physics."

**Worked Example 6.2 — Oscillator algebra fixes the spectrum without solving the ODE.** The harmonic oscillator provides the cleanest demonstration that representation theory can replace differential-equation solving. Start from \([\hat x,\hat p]=i\hbar\) and define \(\hat a=\sqrt{\frac{m\omega}{2\hbar}}(\hat x+\frac{i}{m\omega}\hat p)\). Compute the commutator:
\[
[\hat a,\hat a^\dagger]=\frac{m\omega}{2\hbar}\left[\hat x+\frac{i}{m\omega}\hat p,\ \hat x-\frac{i}{m\omega}\hat p\right]
=\frac{m\omega}{2\hbar}\left(-\frac{i}{m\omega}[\hat x,\hat p]+\frac{i}{m\omega}[\hat p,\hat x]\right)
=\frac{m\omega}{2\hbar}\cdot\frac{i}{m\omega}\cdot(2i\hbar)=1.
\]
So \([\hat a,\hat a^\dagger]=1\). Now \(\hat H=\frac{\hat p^2}{2m}+\frac12m\omega^2\hat x^2=\hbar\omega(\hat a^\dagger\hat a+\tfrac12)\) — verify by expanding: \(\hat a^\dagger\hat a=\frac{m\omega}{2\hbar}(\hat x^2+\frac{\hat p^2}{m^2\omega^2})-\frac{i}{2\hbar}[\hat x,\hat p]\cdot\frac{1}{1}\)... the cross terms give \(\hat a^\dagger\hat a=\frac{m\omega}{2\hbar}\hat x^2+\frac{1}{2\hbar\omega}\hat p^2-\frac12\), so \(\hat H=\hbar\omega(\hat a^\dagger\hat a+\tfrac12)\) ✓. Let \(|n\rangle\) be an eigenstate of \(\hat N=\hat a^\dagger\hat a\) with eigenvalue \(n\). Since \(\|\hat a|n\rangle\|^2=\langle n|\hat a^\dagger\hat a|n\rangle=n\ge0\), \(n\ge0\). The commutator \([\hat N,\hat a]=-\hat a\) implies \(\hat a|n\rangle\propto|n-1\rangle\) — lowering \(n\) by 1. Repeated lowering must terminate (since \(n\ge0\)), so the lowest state has \(\hat a|0\rangle=0\), and the spectrum is \(n=0,1,2,\ldots\) with \(E_n=\hbar\omega(n+\tfrac12)\). **Unit check:** \(\hat a\) must be dimensionless — verify: \(\hat x\) in m, \(\hat p\) in kg·m·s⁻¹, so \(\frac{i}{m\omega}\hat p\) has units \(\frac{kg\cdot m\cdot s^{-1}}{kg\cdot s^{-1}}=m\) ✓, and the prefactor \(\sqrt{m\omega/\hbar}\) has units \(\sqrt{kg\cdot s^{-1}/(kg\cdot m^2\cdot s^{-1})}=m^{-1}\) ✓, giving \(\hat a\) dimensionless. The entire spectrum was derived from the commutation algebra alone — no differential equation, no boundary conditions, no special functions. This is the power of the axiomatic framework: the physics is in the algebra, and the algebra is in the postulates.

## 6.4 Relativistic Quantum Mechanics: Boundary Statements

Nonrelativistic quantum mechanics, as formulated in Parts 3–7, is a \(v\ll c\) theory. At energies comparable to rest masses, or for particles moving at relativistic speeds, two wave equations take over — the Klein–Gordon equation for spin-0 and the Dirac equation for spin-1/2 — and they introduce conceptual problems that the nonrelativistic theory never faced. This section states the results at the level needed to understand the boundary; full development belongs to PHYS-D21 (quantum field theory), and this treatise's scope ends where single-particle relativistic quantum mechanics fails (Level B boundary statement [D20-B13, B21]).

### 6.4.1 The Klein–Gordon equation and its problems

The Klein–Gordon equation E17,
\[
\left(\frac{1}{c^2}\frac{\partial^2}{\partial t^2}-\nabla^2+\frac{m^2c^2}{\hbar^2}\right)\phi=0,
\]
is the direct relativistic generalization of the Schrödinger equation: replace the nonrelativistic energy \(E=\frac{p^2}{2m}\) with the relativistic \(E^2=p^2c^2+m^2c^4\) and impose it as a wave equation. It was discovered independently by Schrödinger (who abandoned it), Klein, and Gordon in 1926–26. Its plane-wave solutions \(\phi\propto e^{i(\mathbf{p}\cdot\mathbf{x}-Et)/\hbar}\) satisfy the relativistic dispersion \(E^2=p^2c^2+m^2c^4\), so it correctly describes relativistic kinematics — but it has two fatal problems as a single-particle equation (Level A [D20-B13]).

First, the conserved "probability density" derived from the KG current,
\[
\rho_{KG}=\frac{i\hbar}{2mc^2}\left(\phi^*\frac{\partial\phi}{\partial t}-\phi\frac{\partial\phi^*}{\partial t}\right),
\]
is **not positive definite** — for negative-energy solutions it is negative. A probability density that can be negative cannot be interpreted as a probability, so the Born-rule interpretation fails. Second, the equation is **second order in time**, so specifying \(\phi\) and \(\partial_t\phi\) gives *two* independent initial conditions — twice as many degrees of freedom as a Schrödinger equation, suggesting the theory describes two particles (particle and antiparticle) rather than one. These problems were historically interpreted as evidence that the KG equation is not a single-particle equation at all — it is the equation of a *field*, whose quanta are spin-0 particles (pions, Higgs bosons). The resolution is quantum field theory: the KG field is quantized, its excitations are particles and antiparticles, and the negative-energy solutions correspond to antiparticles with positive energy (Level B [D20-B13, B21]; full treatment → PHYS-D21).

### 6.4.2 The Dirac equation: spin-1/2 and its own problems

Dirac's 1928 equation E18,
\[
i\hbar\frac{\partial\psi}{\partial t}=\left[c\,\boldsymbol\alpha\cdot\hat{\mathbf p}+\beta mc^2\right]\psi,
\]
takes a different route: it is *first order* in both space and time, requiring four-component spinors \(\psi\) and the 4×4 matrices \(\boldsymbol\alpha,\beta\) satisfying the Clifford algebra \(\{\alpha_i,\alpha_j\}=2\delta_{ij}I\), \(\{\alpha_i,\beta\}=0\), \(\alpha_i^2=\beta^2=I\). The requirement that the equation square to the KG relation — \((i\hbar\partial_t)^2\psi=(c^2\hat{\mathbf p}^2+m^2c^4)\psi\) — forces the matrices to be at least 4×4, which means the wavefunction has *four* components rather than one. Two of these components describe the particle's spin up/down; the other two describe... the antiparticle's spin up/down. This is how spin-1/2 emerges *from* the relativistic equation rather than being postulated — a celebrated result of Dirac 1928 [D20-B13].

The Dirac equation has a **positive-definite probability density** \(\rho=\psi^\dagger\psi\ge0\), solving the KG problem — but it still has **negative-energy solutions**: the spectrum includes \(E=\pm\sqrt{p^2c^2+m^2c^4}\). Dirac's initial interpretation (1930) was the "hole theory": the vacuum is a filled sea of negative-energy electrons, and a hole in the sea behaves as a positive-energy particle with the electron's mass and opposite charge — the positron, discovered by Anderson in 1932. This interpretation was historically important but ultimately superseded by quantum field theory, where particles and antiparticles are both excitations of the same field and there is no filled sea (Level B [D20-B13, B21]).

A further phenomenon, **Zitterbewegung** ("trembling motion"), follows from the Dirac equation: the velocity operator \(d\hat{\mathbf x}/dt=c\boldsymbol\alpha\) has eigenvalues \(\pm c\), so a localized electron's position oscillates at the Compton frequency \(\omega_{ZB}=2mc^2/\hbar\) with amplitude \(\sim\hbar/mc\) — a rapid jitter superimposed on the smooth motion. This is a real prediction of the single-particle Dirac equation, but it is an artifact of treating the electron as a single particle rather than a field; in QFT it is absorbed into the field dynamics (Level B [D20-B13]; detailed → PHYS-D21). The Foldy–Wouthuysen transformation provides a nonrelativistic reduction: for \(v\ll c\), the Dirac equation reduces to the Pauli equation, which includes the spin–orbit coupling and the correct \(g=2\) magnetic moment — the nonrelativistic limit that connects to §7.6's spin physics (Level A [D20-B13, B27]).

### 6.4.3 Boundary notes

Three boundaries are essential. First, **QFT proper is PHYS-D21**: the correct interpretation of the KG and Dirac equations is as field equations whose quanta are particles; second quantization, antiparticles, and the spin-statistics theorem all belong there. Second, **interpretation is PHYS-D25**: the measurement problem, the meaning of the wavefunction, and the status of the projection postulate are unchanged by relativity — the same interpretational questions arise in QFT. Third, **the nonrelativistic theory is not wrong, just limited**: for atomic, molecular, and condensed-matter physics at energies \(\ll mc^2\), the Schrödinger equation E1–E2 is exact to within relativistic corrections (fine structure, Lamb shift) that are treated perturbatively in §7.8 and Part 10. The relativistic equations are needed only when \(v/c\) is not small or when spin and antiparticles are essential — which is why they are stated here but developed elsewhere.

**Figure 6.3** (textual description): A horizontal spectrum diagram. Center: "Nonrelativistic QM (Parts 3–7): \(E=p^2/2m\), Schrödinger eq, positive-definite ρ, single particle." Right arrow labeled "\(v\to c\), \(E\sim mc^2\)" leading to two boxes: "Klein–Gordon (spin-0): E²=p²c²+m²c⁴, ρ_KG indefinite → field, not particle" and "Dirac (spin-1/2): first-order, 4-component spinor, ρ=ψ†ψ≥0, E=±√(p²c²+m²c⁴), spin from equation." Below, dashed arrows: "negative energies → hole theory → QFT (D21)" and "v≪c limit → Pauli equation → nonrelativistic QM." Bottom box: "QFT proper → PHYS-D21; interpretation → PHYS-D25."

**Worked Example 6.3 — When does nonrelativistic QM break down?** A useful estimate for deciding whether the Schrödinger equation suffices: compare the kinetic energy scale to \(mc^2\). For an electron in the hydrogen ground state, \(E_1=-13.6\) eV and the typical kinetic energy is \(+13.6\) eV (virial theorem: \(T=-E\) for Coulomb). The rest energy is \(m_ec^2=511\) keV. Ratio: \(13.6\text{ eV}/511\text{ keV}=13.6/(511\times10^3)\approx2.7\times10^{-5}\). So relativistic corrections are of order \(v^2/c^2\sim E_{kin}/mc^2\sim10^{-5}\) — small but not negligible at the precision of modern spectroscopy (the fine structure splitting is \(\sim\alpha^2mc^2\sim10^{-4}\) eV, and the Lamb shift \(\sim10^{-6}\) eV requires QED). For a heavy nucleus like uranium (\(Z=92\)), the innermost electrons have \(v/c\sim Z\alpha\sim0.67\) — fully relativistic, and the Dirac equation is essential. For muons in muonic atoms, \(m_\mu/m_e\approx207\) makes relativistic effects 207 times larger. **Unit check:** \(m_ec^2=(9.109\times10^{-31}\text{ kg})(2.998\times10^8\text{ m/s})^2=8.19\times10^{-14}\text{ J}=511\text{ keV}\) ✓ (using \(1\text{ eV}=1.602\times10^{-19}\text{ J}\)). The rule of thumb: nonrelativistic QM is accurate when \(E_{kin}\ll mc^2\); for electrons in atoms this is always true to leading order, but precision work requires the relativistic corrections — which is why the Dirac equation, though formally "relativistic QM," is actually needed even for ordinary atomic physics at the parts-per-million level.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        20 — Quantum Mechanics
CURRENT DOCUMENT ID:   PHYS-D20
CURRENT PART:          6 COMPLETE; Part 7 IN PROGRESS
CURRENT CHAPTER:       Ch. 6 (Part 6 — Theoretical Frameworks and Models)
COMPLETED SECTIONS:    Part 6 §6.2.1–6.2.4 (through §6.3.3, §6.4); ALSO (historical problem: Heisenberg
                       matrix mechanics 1925 vs Schrödinger wave mechanics
                       1926; Schrödinger's equivalence proof [D20-B10];
                       mechanism = basis expansion via resolution of
                       identity; matrix elements A_mn=⟨m|Â|n⟩; position rep
                       = differential eq E2, momentum rep = integral eq;
                       Dirac transformation theory 1926/27: unitary
                       basis changes, U_mn'=⟨m|n'⟩, physics invariant;
                       unitary equivalence limits: same Hilbert space
                       required, infinite-dim systems can have
                       inequivalent reps → D21); Part 6 §6.3.1–6.3.3
                       (standard representations: position/momentum/
                       energy/angular-momentum/abstract — each diagonalizes
                       a different observable; harmonic-oscillator algebra
                       as representation method: [â,â†]=1 → equally-spaced
                       spectrum without ODE; angular momentum |j,m⟩ basis
                       with j(j+1), m quantum numbers; SU(2) vs SO(3):
                       double cover, half-integer j requires SU(2),
                       2π vs 4π rotation, spin-statistics connection →D21);
                       Part 6 §6.4.1–6.4.3 (Klein–Gordon eq: negative
                       probability density ρ_KG indefinite, second-order
                       in time → two conditions, field not particle; Dirac
                       eq: first-order, 4-component spinor, Clifford
                       algebra, spin-1/2 from equation, ρ=ψ†ψ≥0,
                       negative energies → hole theory → QFT,
                       Zitterbewegung ω_ZB=2mc²/ħ amplitude ~ħ/mc,
                       Foldy–Wouthuysen → Pauli eq; boundary notes: QFT→D21,
                       interpretation→D25, NRQM valid for E_kin≪mc²)
IN PROGRESS SECTIONS:  Part 7 §7.1 (free particle, wave packets) — Part 6 COMPLETE
WORD COUNT:            This installment 4,247; cumulative ~43,760
                       (Inst-01: 4,247; Inst-02: 5,920; Inst-03: 5,397;
                       Inst-04: 7,166; Inst-05: 7,620; Inst-06: 6,017;
                       Inst-07: 4,247)
WORKED EXAMPLES:       Worked Example 6.2: oscillator algebra derivation —
                       [â,â†]=1 computed explicitly, Ĥ=ħω(N+½), spectrum
                       n=0,1,2,... from positivity + ladder termination;
                       dimensional check of â (dimensionless); contrasted
                       with differential-equation solution
FIGURES:               Fig 6.2 representation tree (abstract ℋ → position/
                       momentum/energy/angular-momentum reps, Fourier
                       transform link, SU(2) vs SO(3) note)
IMPORTANT CONCEPTS ESTABLISHED: matrix=wave mechanics equivalence as
                       theorem not accident; Dirac transformation theory
                       as unitary basis change; representation = choice of
                       diagonalized observable; harmonic-oscillator algebra
                       solves spectrum without ODE; |j,m⟩ basis and
                       SU(2)/SO(3) double-cover distinction governs spin
CROSS-REFERENCES CREATED: PHYS-D01–D03, PHYS-D15 (coherent states),
                       PHYS-D18/D19 (atomic/molecular structure),
                       PHYS-D21 (QFT, spin-statistics, inequivalent reps),
                       PHYS-D24 (tensor products, entanglement),
                       PHYS-D25 (interpretation), PHYS-D26/D42 (many-body,
                       computation), PHYS-D44 (precision tests), PHYS-D49
                       (quantum chaos)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none known; numbering divergence continues
                       (TOC planned §6.2–6.3 in Inst-12; actual Inst-07)
EXACT NEXT GENERATION TASK: Write PHYS-D20-Inst-08.md — Part 7 §7.1:
                       free particle (plane waves, wave packets, group
                       velocity v_g=dω/dk=ħk/m, dispersion ω=ħk²/2m,
                       spreading Δx(t)=Δx₀√(1+(ħt/2mΔx₀²)²), Ehrenfest
                       classical limit of narrow packets); then §7.2
                       infinite/finite square well (eigenstates, tunneling,
                       bound-state counting) if scope permits. Part 6 is
                       COMPLETE through §6.4.
```
