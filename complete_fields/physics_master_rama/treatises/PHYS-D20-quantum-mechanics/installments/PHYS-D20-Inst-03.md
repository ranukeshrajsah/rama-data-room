---
title: "PHYSICS DOMAIN 20 — QUANTUM MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D20-quantum-mechanics/installments/PHYS-D20-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D20
department: "IV — Modern Physics and Relativity"
domain_number: 20
domain_title: Quantum Mechanics
version: 1.2
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "100,000"
actual_word_count: "~5,400 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 3 (multi-volume; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Linear algebra; complex numbers; differential equations;"
---
# PHYSICS DOMAIN 20 — QUANTUM MECHANICS

```
DOCUMENT ID:            PHYS-D20
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          20
DOMAIN TITLE:           Quantum Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.2
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000
ACTUAL WORD COUNT:      ~5,400 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 3 (multi-volume; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Linear algebra; complex numbers; differential equations;
                        elementary Fourier analysis; classical mechanics (D01);
                        Hamiltonian formalism (D02); special relativity basics (D16)
PRIMARY SUBJECTS:       Quantum mechanics formalism, Hilbert space, operators,
                        exactly solvable systems, scattering, relativistic wave equations
RELATED DOMAINS:        PHYS-D01–D03, PHYS-D16, PHYS-D18–D19, PHYS-D21–D26,
                        PHYS-D44, PHYS-D49
MATHEMATICAL REQUIREMENTS: Functional analysis (Hilbert space, spectral theorem),
                        linear algebra, complex analysis, distributions, group theory (intro)
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Planck 1900/01; Einstein 1905/1907; Bohr 1913; de Broglie 1924/25;
                        Heisenberg 1925; Born–Jordan 1926; Born–Heisenberg–Jordan 1926;
                        Schrödinger 1926; Born 1926; Dirac 1926/28/1930; von Neumann 1932;
                        EPR 1935; Bohr reply 1935; Bell 1964
SECONDARY SOURCES:      Sakurai–Napolitano; Shankar; Griffiths; Cohen-Tannoudji;
                        Landau–Lifshitz; Merzbacher; Jammer; Kragh; Mehra–Rechenberg;
                        Beller; Pais; Kuhn
KNOWN LIMITATIONS:      Installments 4–40 pending; Parts 4–15 incomplete;
                        interpretations and Bell analysis deferred to PHYS-D25;
                        second quantization/QFT deferred to PHYS-D21
NEXT INSTALLMENT:       PHYS-D20-Inst-04.md
```

**Installment:** 03 · **Parts covered:** Part 4 §§4.1–4.2 (Hilbert space foundations; operators, adjoints, unitary and projection operators, spectral theorem at physics level) · **Evidence classification:** Levels A–E marked where relevant.

**Coverage note.** Installments 01–02 delivered the history and the conceptual terminology layer, including the axiomatic skeleton of von Neumann's 1932 formulation [D20-B15] and Dirac's bra-ket calculus [D20-B12, B14]. This installment opens Part 4 by building the mathematics that Part 3 used but did not prove: the complex Hilbert space in which states live, the operator algebra on it, and the spectral theorem that converts operator equations into measurable predictions. §4.1 proceeds from finite-dimensional linear algebra to infinite-dimensional completeness; §4.2 develops adjoints, unitary evolution, projection, and the spectral theorem. Domain subtleties of unbounded operators are previewed and deferred to §4.3; special-function content is deferred to §4.4 and Part 7. All statements are Level A (established mathematics); where a mathematical fact is physically interpreted, the interpretation level is marked separately.

---

# PART 4 — MATHEMATICAL FOUNDATIONS


![PHYS-D20 Quantum Mechanics: Infinite square well eigenfunctions](assets/plots/square_well.png) <!-- asset:PHYS-D20-square_well.png -->
## 4.1 From Linear Algebra to Hilbert Space

### 4.1.1 Vector spaces and the state space

A vector space \(\mathcal{V}\) over the complex field \(\mathbb{C}\) is a set closed under addition and scalar multiplication by complex numbers, equipped with the usual axioms: associativity and commutativity of addition, existence of a zero vector and additive inverses, and distributivity of scalar multiplication [D20-B28, B31]. Quantum mechanics uses two kinds of vector space that must be distinguished carefully.

The first is finite-dimensional. The spin state space of a spin-1/2 particle is \(\mathbb{C}^2\): every state is a linear combination of two basis vectors, conventionally
\[
|\uparrow\rangle = \begin{pmatrix}1\\0\end{pmatrix}, \qquad |\downarrow\rangle = \begin{pmatrix}0\\1\end{pmatrix},
\]
so a general spin state is \(|\chi\rangle = c_\uparrow |\uparrow\rangle + c_\downarrow |\downarrow\rangle\) with \(c_\uparrow,c_\downarrow\in\mathbb{C}\). Finite-dimensional spaces have dimension \(\dim\mathcal{V}=d<\infty\) and every basis is finite. This is exactly the mathematics of spin systems, qubits, and any truncated model space [D20-B27].

The second kind is infinite-dimensional. The Hilbert space of a nonrelativistic particle moving on \(\mathbb{R}^3\) is not \(\mathbb{C}^N\) for any \(N\); it contains wavefunctions that cannot be expanded in finitely many basis functions. The state space \(\mathcal{H}\) must therefore be a vector space with an *inner product that makes it complete* — the defining property that distinguishes Hilbert space from merely infinite-dimensional vector space [D20-B15, B32].

Two structural features of the quantum state space deserve emphasis. First, physical states are *rays*: \(|\psi\rangle\) and \(e^{i\phi}|\psi\rangle\) for any real \(\phi\) describe the same physical state, because all measurable probabilities involve \(|\langle\phi|\psi\rangle|^2\) and are invariant under a common phase. Second, superposition is literal vector addition: if \(|\psi_1\rangle\) and \(|\psi_2\rangle\) are states, so is \(a|\psi_1\rangle+b|\psi_2\rangle\) for \(a,b\in\mathbb{C}\) (after normalization). The linear structure of the state space is the mathematical expression of the superposition principle established in Part 3 [D20-B14, B27].

### 4.1.2 The inner product: norm, orthogonality, and angle

A complex inner product on \(\mathcal{V}\) is a map \(\langle\cdot|\cdot\rangle:\mathcal{V}\times\mathcal{V}\to\mathbb{C}\) satisfying, for all \(|u\rangle,|v\rangle,|w\rangle\in\mathcal{V}\) and \(\alpha,\beta\in\mathbb{C}\) [D20-B28, B45]:
\[
\langle u|v\rangle = \langle v|u\rangle^{*},\qquad
\langle u|\alpha v + \beta w\rangle = \alpha\langle u|v\rangle + \beta\langle u|w\rangle,
\]
\[
\langle v|v\rangle \ge 0,\qquad \langle v|v\rangle = 0 \iff |v\rangle = 0.
\]
Conjugate-linearity in the *first* argument follows from the first axiom: \(\langle \alpha u|v\rangle = \alpha^{*}\langle u|v\rangle\). This convention is Dirac's and is now universal in physics; mathematicians often use the opposite convention, and the two must not be mixed within one calculation.

The norm (length) of a vector is
\[
\||\psi\rangle\| = \sqrt{\langle\psi|\psi\rangle}.
\]
Normalization means \(\langle\psi|\psi\rangle=1\); every nonzero state can be normalized because the space is a vector space. Two vectors are orthogonal when \(\langle u|v\rangle=0\). The inner product also defines an angle between rays: \(\cos\theta_{uv} = |\langle u|v\rangle|/(\|u\|\|v\|)\), which is the quantity that enters transition probabilities — the Born rule of Part 3 becomes, in this language, the statement that the probability of outcome \(b\) in state \(|a\rangle\) is \(|\langle b|a\rangle|^2\) when \(\{|b\rangle\}\) labels orthonormal outcome states [D20-B11, B27].

The Cauchy–Schwarz inequality
\[
|\langle u|v\rangle|^2 \le \langle u|u\rangle\,\langle v|v\rangle
\]
follows directly from positive-definiteness by applying the norm to \(|u\rangle - \lambda|v\rangle\) with \(\lambda=\langle v|u\rangle/\langle v|v\rangle\), and it is the inequality that ultimately bounds every uncertainty relation derived in §4.2.3 [D20-B28].

### 4.1.3 Completeness and the definition of a Hilbert space

The word "complete" has a precise meaning that students routinely underestimate. A sequence of vectors \(\{|v_n\rangle\}\) is *Cauchy* if \(\|v_n-v_m\|\to0\) as \(n,m\to\infty\): successive terms become arbitrarily close. In a complete space every Cauchy sequence converges to a vector *in the space*. The canonical counterexample is the space of square-integrable functions on \([0,1]\) with a finite Fourier truncation: a sequence of partial Fourier sums can converge in norm to a limit function that, while square-integrable, is not itself a finite trigonometric polynomial — but if the space were restricted to trigonometric polynomials, the limit would not exist *inside* the space, and the space would be incomplete. Completing it produces \(L^2([0,1])\), which is a Hilbert space [D20-B32, B45].

**Definition (Hilbert space).** A Hilbert space \(\mathcal{H}\) is a vector space over \(\mathbb{C}\) equipped with an inner product with respect to which it is complete in the induced norm. Finite-dimensional inner-product spaces are automatically complete; infinite-dimensional ones must be checked. The quantum state space is a Hilbert space (or, strictly, its unit sphere of normalized rays) [D20-B15, B36].

Completeness is not a technicality. The spectral theorem of §4.2 — the engine that turns operator equations into allowed energies — holds *because* the space is complete: the eigenvectors of a self-adjoint operator span the space in the sense of convergence of infinite sums, and infinite sums only make sense in a complete space. Similarly, time evolution \(U(t)=e^{-i\hat H t/\hbar}\) is defined by a convergent power series whose limit exists precisely because \(\mathcal{H}\) is complete [D20-B15, B32].

### 4.1.4 Standard examples: \(\ell^2\) and \(L^2\)

Two Hilbert spaces recur throughout the treatise; familiarity with them now will pay dividends in every later chapter.

**\(\ell^2\).** The space of square-summable sequences \(|\psi\rangle = \sum_{n=1}^{\infty} c_n |n\rangle\) with \(\sum_n |c_n|^2 < \infty\), inner product \(\langle\phi|\psi\rangle = \sum_n d_n^{*} c_n\). This is the abstract space of any countable discrete spectrum — harmonic oscillator levels, hydrogen atom bound states, cavity modes. Completeness follows from the fact that \(\mathbb{C}^n\) embeds isometrically and the space of finite sequences is dense.

**\(L^2(\mathbb{R}^3)\).** The space of square-integrable wavefunctions
\[
\psi(\mathbf{x}) \in L^2(\mathbb{R}^3), \qquad \langle\phi|\psi\rangle = \int_{\mathbb{R}^3} \phi^{*}(\mathbf{x})\,\psi(\mathbf{x})\,d^3x < \infty.
\]
Square-integrability is exactly the normalizability condition of wave mechanics: a wavefunction must be in \(L^2\) to represent a physical state. The position and momentum "eigenfunctions" — plane waves \(e^{ipx/\hbar}\) and delta functions — are *not* in \(L^2\); they are generalized eigenfunctions handled rigorously in §4.3 and physically in §4.4 [D20-B32, B45].

### 4.1.5 Bases, completeness relations, and the resolution of identity

A *basis* is a set of vectors whose finite linear combinations are dense in \(\mathcal{H}\). A basis is *orthonormal* if \(\langle e_m|e_n\rangle = \delta_{mn}\). For a countable orthonormal basis, every state expands as
\[
|\psi\rangle = \sum_n c_n |e_n\rangle, \qquad c_n = \langle e_n|\psi\rangle, \qquad \sum_n |c_n|^2 = \|\psi\|^2,
\]
the last equality being Parseval's identity — completeness in action: no component of \(|\psi\rangle\) is missed by the sum [D20-B28]. Convergence is in the norm: the partial sums \(\sum_{n=1}^{N}c_n|e_n\rangle\) approach \(|\psi\rangle\) as \(N\to\infty\), which is why completeness of the space matters — the limit must exist inside \(\mathcal{H}\).

The Fourier basis supplies the canonical example. On \(L^2([0,L])\) with periodic boundary conditions, the functions \(\phi_n(x) = L^{-1/2}e^{2\pi i n x/L}\), \(n\in\mathbb{Z}\), form a countable orthonormal basis; the coefficients \(c_n\) are the Fourier coefficients, and Parseval's identity is the statement that the total "energy" of the function equals the sum of squared Fourier amplitudes. This is precisely the mathematics that makes the position and momentum representations unitarily equivalent in §4.4: the Fourier transform *is* the change-of-basis matrix between these two orthonormal bases [D20-B27, B45].

A basis need not be countable. The position "basis" \(\{|x\rangle\}\) is labeled by a continuous parameter; orthonormality is replaced by delta-function normalization \(\langle x'|x\rangle = \delta(x'-x)\), and expansion coefficients become wavefunctions \(\psi(x) = \langle x|\psi\rangle\). The completeness relation becomes an integral. The rigorous treatment of such generalized bases is §4.3–4.4; the physics-level statement is that position, momentum, and energy representations are all equally valid expansions of the same abstract state.

The *completeness relation* or *resolution of the identity* states that the projector sum reproduces the identity operator:
\[
\hat I = \sum_n |e_n\rangle\langle e_n|.
\]
Applied to a state, \(\hat I|\psi\rangle = \sum_n |e_n\rangle\langle e_n|\psi\rangle = \sum_n c_n|e_n\rangle = |\psi\rangle\). This is the operator form of "any state can be expanded in the basis." For continuous bases, such as position eigenstates, the sum becomes an integral:
\[
\hat I = \int |x\rangle\langle x|\,dx,
\]
with \(|x\rangle\) a generalized eigenstate normalized by \(\langle x'|x\rangle = \delta(x'-x)\). The Dirac delta normalization and the associated completeness integral are the content of §4.3–4.4; the physics-level fact to retain now is that *any* complete set of states — position, momentum, energy eigenstates — provides an equally valid expansion, which is the mathematical content of representation independence [D20-B12, B27].

Degenerate eigenvalues require care: if an energy eigenvalue has multiplicity, the eigenvectors within the degenerate subspace can be chosen orthonormal but are not unique; any orthonormal basis of the degenerate subspace works. Completeness relations must sum over a *full* orthonormal set, not merely over distinct eigenvalues [D20-B31].

### 4.1.6 Tensor products and composite systems

When two quantum systems are considered together, the state space is the *tensor product* \(\mathcal{H}_A\otimes\mathcal{H}_B\), not the direct sum. If \(\{|a_i\rangle\}\) is a basis of \(\mathcal{H}_A\) and \(\{|b_j\rangle\}\) a basis of \(\mathcal{H}_B\), then \(\{|a_i\rangle\otimes|b_j\rangle\}\) is a basis of the composite space, with inner product
\[
\langle a_i b_j | a_k b_l\rangle = \langle a_i|a_k\rangle\,\langle b_j|b_l\rangle.
\]
Dimension multiplies: \(\dim(\mathbb{C}^2\otimes\mathbb{C}^2)=4\). A general composite state is
\[
|\Psi\rangle = \sum_{ij} c_{ij}\,|a_i\rangle|b_j\rangle, \qquad \sum_{ij}|c_{ij}|^2 = 1.
\]
A *product state* has \(c_{ij} = \alpha_i\beta_j\) (rank-one coefficient matrix); a state that cannot be factorized is *entangled*. Entanglement is thus a property of the coefficient tensor in a tensor-product decomposition — a purely linear-algebraic notion that acquires physical significance through locality and measurement, treated in Parts 10 and 12 [D20-B27, B33].

Tensor products extend to operators: if \(\hat A\) acts on \(\mathcal{H}_A\) and \(\hat B\) on \(\mathcal{H}_B\), then \(\hat A\otimes\hat B\) acts on the product space. The Hamiltonian of two noninteracting particles is \(\hat H = \hat H_A\otimes\hat I_B + \hat I_A\otimes\hat H_B\), whose eigenstates are products of eigenstates with additive energies — the origin of the independent-particle approximation used throughout Part 7 [D20-B27].

A concrete check fixes the formalism. For two spin-1/2 particles, \(\mathcal{H} = \mathbb{C}^2\otimes\mathbb{C}^2\) is four-dimensional with basis
\[
|\uparrow\uparrow\rangle,\ |\uparrow\downarrow\rangle,\ |\downarrow\uparrow\rangle,\ |\downarrow\downarrow\rangle.
\]
The singlet state \(|\Psi^-
angle = (|\uparrow\downarrow\rangle - |\downarrow\uparrow\rangle)/\sqrt2\) is normalized: its coefficient vector has two entries of modulus \(1/\sqrt2\), so \(\sum|c_{ij}|^2 = 1/2+1/2 = 1\). It is entangled because no factorization \(|\chi_A\rangle\otimes|\chi_B\rangle\) reproduces the antisymmetric combination — attempting \(c_{ij}=\alpha_i\beta_j\) would require \(\alpha_\uparrow\beta_\downarrow = -\alpha_\downarrow\beta_\uparrow\) with all coefficients nonzero, which forces the product state to be symmetric under exchange rather than antisymmetric. This is the same singlet state that entered the EPR argument of Part 2; here it appears as a vector in a tensor-product Hilbert space, with its entanglement a statement about the coefficient matrix's rank [D20-B22, B27].

For \(N\) particles the construction iterates: \(\mathcal{H} = \bigotimes_{k=1}^N \mathcal{H}_k\), dimension \(d^N\) for identical \(d\)-level constituents. The symmetrization postulate — restricting to symmetric (bosons) or antisymmetric (fermions) subspaces — is a constraint on which tensors are allowed, developed in §7.7; at this level it suffices to note that the tensor-product structure, not the symmetry constraint, is what Part 4 supplies.

### 4.1.7 Where elementary linear algebra stops

Three gaps separate §4.1's finite-dimensional intuition from the physical Hilbert spaces of §4.1.4: (i) position and momentum have no normalizable eigenvectors — their "eigenstates" are distributions; (ii) position and momentum operators are unbounded, so questions of domain and self-adjointness arise that do not exist for finite matrices; (iii) some "bases" are continuous, so sums become integrals against delta functions. These are §4.3–4.4 topics. The physics-level lesson is unchanged: the state space is a Hilbert space, states are rays, observables act as operators, and all predictions come from inner products.

---

## 4.2 Operators and Spectral Theory

### 4.2.1 Linear operators, matrices, and integral kernels

An *operator* \(\hat A:\mathcal{H}\to\mathcal{H}\) is a linear map of the state space to itself: \(\hat A(\alpha|u\rangle+\beta|v\rangle) = \alpha\hat A|u\rangle+\beta\hat A|v\rangle\) [D20-B27, B31]. Every operator becomes a matrix once a basis is chosen: \(A_{mn} = \langle e_m|\hat A|e_n\rangle\), and matrix multiplication is composition of maps. Conversely, in wave mechanics an operator is often an integral kernel: \((\hat A\psi)(x) = \int A(x,x')\psi(x')\,dx'\), with multiplication operators corresponding to kernels \(A(x,x')=a(x)\delta(x-x')\) and differential operators to derivatives acting on the delta kernel. The abstract operator \(\hat A\) is basis-independent; its matrix elements are not — the same distinction Dirac drew between the operator and its representatives [D20-B12].

Operators fall into classes according to their adjoint and spectral properties, and the classification is worth fixing now because every later chapter uses the vocabulary:

- **Self-adjoint** (\(\hat A = \hat A^\dagger\)): observables; real spectrum.
- **Unitary** (\(\hat U^\dagger\hat U = \hat I\)): symmetry operations and time evolution; spectrum on the unit circle.
- **Projection** (\(\hat P^2 = \hat P = \hat P^\dagger\)): measurement operators; eigenvalues 0 and 1.
- **Normal** (\([\hat A,\hat A^\dagger]=0\)): diagonalizable by a unitary transformation; self-adjoint and unitary operators are both normal.
- **Positive** (\(\hat A = \hat B^\dagger\hat B\) for some \(\hat B\)): nonnegative spectrum; density matrices and \(\hat A^\dagger\hat A\) are positive.

Physically, observables are represented by self-adjoint operators, and the Hamiltonian — the generator of time evolution — is one such operator. Operators that are not self-adjoint do not represent ideal observables but may still be useful calculational objects; the Born rule, expectation values, and unitary evolution all presuppose the self-adjoint/unitary structure developed next.

### 4.2.2 The adjoint

Every bounded operator \(\hat A\) on a Hilbert space has a unique *adjoint* \(\hat A^\dagger\) defined by
\[
\langle u|\hat A^\dagger|v\rangle = \langle \hat A u|v\rangle \quad\text{for all } |u\rangle,|v\rangle,
\]
equivalently \(\langle \hat A^\dagger u|v\rangle = \langle u|\hat A v\rangle\). In components, \(\langle e_m|\hat A^\dagger|e_n\rangle = (\langle e_n|\hat A|e_m\rangle)^*\): the adjoint is the conjugate transpose of the matrix. The dagger notation is universal in physics; mathematicians write \(A^*\) or \(A^\dagger\) for the same object [D20-B28, B27].

Adjoints behave as expected: \((\hat A^\dagger)^\dagger = \hat A\), \((\hat A+\hat B)^\dagger = \hat A^\dagger+\hat B^\dagger\), \((\hat A\hat B)^\dagger = \hat B^\dagger\hat A^\dagger\) — the order reversal is the operator form of integration by parts and is the reason commutators appear in uncertainty relations.

### 4.2.3 Hermitian, self-adjoint, and the domain warning

An operator is *Hermitian* (or symmetric) if \(\hat A = \hat A^\dagger\) on its domain; it is *self-adjoint* if, in addition, its domain equals that of its adjoint. For finite-dimensional matrices the two notions coincide, and most physics texts use "Hermitian" and "self-adjoint" interchangeably. For unbounded operators — position \(\hat x\), momentum \(\hat p\), Hamiltonians with singular potentials — they do *not*: an operator can be Hermitian yet fail to be self-adjoint, and different self-adjoint extensions correspond to different physical boundary conditions (e.g., the delta-shell or the particle-on-a-ring with twisted boundary conditions). The rigorous theory of domains and extensions is §4.3 and Installment 33's functional-analysis supplement; the operational rule for this treatise is: **physical observables are represented by self-adjoint operators**, and when we write \(\hat A=\hat A^\dagger\) we assert the stronger condition [D20-B15, B32, B46].

Self-adjointness is what guarantees real eigenvalues and a spectral resolution. A Hermitian-but-not-self-adjoint operator can have complex eigenvalues and incomplete eigenbases; the distinction is not pedantry but the difference between a well-posed spectral problem and an ill-posed one [D20-B46].

### 4.2.4 Unitary operators

An operator \(\hat U\) is *unitary* if \(\hat U^\dagger\hat U = \hat U\hat U^\dagger = \hat I\): it preserves inner products, \(\langle Uu|Uv\rangle = \langle u|v\rangle\), hence norms and angles. Unitary operators implement changes of basis, time evolution, and symmetry transformations. Time evolution is \(\hat U(t) = e^{-i\hat H t/\hbar}\); self-adjointness of \(\hat H\) makes \(\hat U\) unitary, which is the mathematical statement of probability conservation — the norm of the state cannot change under unitary evolution, so total probability remains 1 [D20-B15, B27].

Stone's theorem — every strongly continuous one-parameter unitary group \(\hat U(t)\) has a unique self-adjoint generator \(\hat G\) with \(\hat U(t)=e^{-i\hat G t/\hbar}\) — is the converse direction and is stated here as the bridge between symmetries and conserved quantities; its proof belongs to §4.3 [D20-B15].

The physical content of unitarity deserves one paragraph because it is easy to state and hard to internalize. If \(\hat U\) is unitary, then for any state \(|\psi\rangle\),
\[
\|\hat U|\psi\rangle\|^2 = \langle\psi|\hat U^\dagger\hat U|\psi\rangle = \langle\psi|\psi\rangle = 1,
\]
so a normalized state remains normalized. More strongly, *all* inner products are preserved: transition probabilities \(|\langle\phi|\psi\rangle|^2\) are invariant under simultaneous unitary transformation of both states. This is why unitary operators are the correct language for symmetry: a rotation, translation, or time translation that is a symmetry of the dynamics must map states to states while preserving all measurable probabilities, which is exactly the unitary condition. The connection to conservation laws — a continuous symmetry generated by a self-adjoint operator \(\hat G\) implies \([\hat H,\hat G]=0\) and hence conservation of \(\hat G\)'s eigenvalues — is Noether's theorem in quantum form and is developed when commutators are treated in §5.3 [D20-B27, B28].

### 4.2.5 Projection operators

A *projection operator* (or projector) \(\hat P\) satisfies \(\hat P^2 = \hat P\). An *orthogonal* projector additionally satisfies \(\hat P^\dagger = \hat P\). Every one-dimensional orthogonal projector onto a normalized state \(|n\rangle\) has the form
\[
\hat P_n = |n\rangle\langle n|,
\]
which acts as \(\hat P_n|\psi\rangle = |n\rangle\langle n|\psi\rangle = c_n|n\rangle\): it extracts the component of \(|\psi\rangle\) along \(|n\rangle\). More generally, the projector onto a subspace \(\mathcal{S}\) with orthonormal basis \(\{|s_k\rangle\}\) is \(\hat P_{\mathcal{S}} = \sum_k |s_k\rangle\langle s_k|\). The completeness relation of §4.1.5 is the sum of projectors over a full basis equaling the identity.

Projection operators are the mathematical form of the measurement postulate: an ideal measurement of an observable with spectral decomposition \(\hat A = \sum_n a_n \hat P_n\) yields outcome \(a_n\) with probability \(\langle\psi|\hat P_n|\psi\rangle\) and leaves the state \(\hat P_n|\psi\rangle/\sqrt{\langle\psi|\hat P_n|\psi\rangle}\) — the projection rule of Part 3 made operatorial [D20-B15, B27]. The interpretive status of this rule remains deferred to D25; here it is simply the formalism.

### 4.2.6 The spectral theorem at physics level

The spectral theorem is the deepest result this installment uses, and its statement — not its proof — is what physics needs. For a self-adjoint operator \(\hat A\) on a Hilbert space, there exists a spectral resolution: a family of orthogonal projection operators \(\{\hat E(\lambda)\}\) indexed by the real spectral parameter \(\lambda\), monotonically increasing with \(\hat E(-\infty)=0\), \(\hat E(+\infty)=\hat I\), such that
\[
\hat A = \int_{-\infty}^{\infty} \lambda\, d\hat E(\lambda).
\]
In the discrete case — the case relevant to bound states and finite matrices — this reduces to the eigenvalue expansion
\[
\hat A = \sum_n a_n\, |a_n\rangle\langle a_n|,
\]
where \(a_n\) are the (real) eigenvalues and \(\{|a_n\rangle\}\) a complete orthonormal set of eigenvectors. Every vector \(|\psi\rangle\) decomposes as \(|\psi\rangle = \sum_n c_n |a_n\rangle\), and the spectral measure assigns probability \(|c_n|^2\) to outcome \(a_n\) [D20-B15, B32, B46].

The continuous case replaces sums by integrals: the position operator \(\hat x\) has no normalizable eigenvectors but has a complete generalized eigenbasis \(|x\rangle\) with \(\hat x = \int x\,|x\rangle\langle x|\,dx\); likewise momentum. The unifying object is the spectral measure \(d\hat E(\lambda)\), which is a projection-valued measure — the rigorous version of "probability of finding the eigenvalue in \(d\lambda\)" [D20-B32].

Three consequences organize the rest of the theory. First, **real spectrum**: self-adjointness guarantees \(a_n\in\mathbb{R}\), so measurement outcomes are real numbers — energies in joules, positions in meters. Second, **completeness**: the eigenvectors span \(\mathcal{H}\), so *any* state is a superposition of eigenstates and *any* operator can be diagonalized in its eigenbasis. Third, **functional calculus**: for any reasonable function \(f\), \(f(\hat A) = \sum_n f(a_n)|a_n\rangle\langle a_n|\) is well-defined; this is how \(e^{-i\hat H t/\hbar}\), \(\sqrt{\hat H}\), and probability amplitudes are all computed from one spectral resolution [D20-B27, B31].

The proof of the spectral theorem is a functional-analysis result — for bounded self-adjoint operators it follows from the resolvent construction; for unbounded ones it requires the machinery of §4.3. Graduate texts prove the finite-dimensional version completely and state the general version; we follow that convention [D20-B28, B32, B45].

It is worth stating precisely what the theorem does *not* say, because the gap between the finite and infinite cases generates most of §4.3's subtleties. The spectral theorem does not assert that every self-adjoint operator has a complete set of normalizable eigenvectors: the position operator has none at all, and the Hamiltonian of a free particle has only scattering (non-normalizable) "eigenstates." What it guarantees is the *spectral resolution* — a projection-valued measure \(d\hat E(\lambda)\) — from which eigenprojections, continuous-spectrum integrals, and all functions \(f(\hat A)\) are built. Eigenvector expansions are the special case where the spectral measure is discrete; generalized eigenfunction expansions are the continuous case; and cases with both discrete and continuous spectrum (e.g., hydrogen above threshold, or a finite well) mix the two. This is why §4.3's distributions and §4.4's Fourier machinery are unavoidable rather than decorative: they are the language in which the continuous part of the spectral theorem is actually computed.

### 4.2.7 Expectation values and variances from the spectral resolution

The spectral theorem makes expectation values mechanical. For a self-adjoint \(\hat A\) with spectral decomposition \(\hat A = \sum_n a_n|a_n\rangle\langle a_n|\) (discrete case), expand \(|\psi\rangle = \sum_n c_n|a_n\rangle\). Then
\[
\langle\hat A\rangle = \langle\psi|\hat A|\psi\rangle = \sum_n a_n |c_n|^2,
\]
because the eigenvectors are orthonormal and \(\hat A|a_n\rangle = a_n|a_n\rangle\). The expectation value is the spectral average: each eigenvalue weighted by its Born probability \(|c_n|^2\). The variance follows from \(\hat A^2 = \sum_n a_n^2|a_n\rangle\langle a_n|\):
\[
(\Delta A)^2 = \langle\hat A^2\rangle - \langle\hat A\rangle^2 = \sum_n a_n^2|c_n|^2 - \left(\sum_n a_n|c_n|^2\right)^2 = \sum_n (a_n - \langle\hat A\rangle)^2 |c_n|^2,
\]
the mean-squared deviation of the eigenvalues about their average — exactly the classical variance formula, with probabilities \(|c_n|^2\) replacing the classical distribution. A state has a *definite* value of \(\hat A\) (zero variance) iff it lies entirely within one eigenspace; superpositions across distinct eigenvalues necessarily have nonzero variance. This is the precise sense in which incompatible observables cannot both be definite: noncommuting operators do not share eigenbases, so no state can be an eigenstate of both unless it lies in a common eigenspace [D20-B27, B31].

### 4.2.8 Degeneracy, multiplicity, and complete sets of commuting observables

When several eigenvectors share an eigenvalue, the spectral decomposition still works — the projector \(|a_n\rangle\langle a_n|\) is replaced by the projector onto the degenerate subspace. The *eigenspace* for eigenvalue \(a\) is \(\ker(\hat A - a\hat I)\), and its dimension is the *multiplicity*. Degeneracy is not a pathology but a symmetry signal: degenerate levels indicate conserved quantities that commute with \(\hat A\), and resolving the degeneracy requires adding compatible observables — the complete set of commuting observables (CSCO) of Part 3, now seen as a choice of basis within degenerate eigenspaces [D20-B27, B31].

Two operators \(\hat A,\hat B\) *commute* when \(\hat A\hat B = \hat B\hat A\). Commuting self-adjoint operators share eigenvectors (under generic conditions), so they can be simultaneously diagonalized — this is the precise meaning of "compatible observables." Noncommuting observables cannot share a complete eigenbasis, and their incompatibility is quantified by the commutator, which feeds directly into the uncertainty relations developed in §5.3 (Installment 10) [D20-B27].

---

## Worked Example 4.1 — Spectral decomposition of a two-level Hamiltonian

Consider a spin-1/2 particle in a static field along \(x\), with Hamiltonian
\[
\hat H = \frac{\hbar\omega}{2}\,\hat\sigma_x = \frac{\hbar\omega}{2}
\begin{pmatrix}0&1\\1&0\end{pmatrix},
\]
where \(\hat\sigma_x\) is the Pauli matrix, \(\omega\) a real angular frequency in s⁻¹, and \(\hbar = 1.054\,571\,817\times10^{-34}\ \mathrm{J\,s}\) [D20-B52]. We diagonalize \(\hat H\) by the spectral theorem.

**Step 1: Eigenvalues.** The characteristic equation is \(\det(\hat H - EI) = (\hbar\omega/2)^2 - E^2 = 0\), giving \(E_\pm = \pm\hbar\omega/2\). Both are real, as self-adjointness requires.

**Step 2: Eigenvectors.** Solving \((\hat H - E_\pm)\begin{pmatrix}a\\b\end{pmatrix}=0\) yields the eigenstates of \(\hat\sigma_x\):
\[
|+\rangle = \frac{|\uparrow\rangle + |\downarrow\rangle}{\sqrt2},\qquad
|-\rangle = \frac{|\uparrow\rangle - |\downarrow\rangle}{\sqrt2},
\]
with \(\hat\sigma_x|\pm\rangle = \pm|\pm\rangle\). These are orthonormal: \(\langle +|-\rangle = (1-1)/2 = 0\).

**Step 3: Spectral decomposition.** The spectral theorem gives
\[
\hat H = E_+|+\rangle\langle+| + E_-|-\rangle\langle-| = \frac{\hbar\omega}{2}\big(|+\rangle\langle+| - |-\rangle\langle-|\big).
\]
Check: acting on \(|+\rangle\), \(\hat H|+\rangle = (\hbar\omega/2)|+\rangle\); acting on \(|-\rangle\), \(\hat H|-\rangle = -\hbar\omega/2|-\rangle\). The completeness relation \(|+\rangle\langle+| + |-\rangle\langle-| = \hat I\) is verified by expanding in the \(\{|\uparrow\rangle,|\downarrow\rangle\}\) basis.

**Step 4: Expectation value via spectral weights.** Take the initial state \(|\psi(0)\rangle = |\uparrow\rangle = (|+\rangle+|-\rangle)/\sqrt2\). The spectral weights are \(|\langle+|\psi\rangle|^2 = |\langle-|\psi\rangle|^2 = 1/2\). Therefore
\[
\langle\hat H\rangle = \sum_n E_n |\langle n|\psi\rangle|^2 = \frac{\hbar\omega}{2}\cdot\frac12 + \left(-\frac{\hbar\omega}{2}\right)\cdot\frac12 = 0.
\]
Direct check: \(\langle\uparrow|\hat H|\uparrow\rangle = (\hbar\omega/2)\langle\uparrow|\hat\sigma_x|\uparrow\rangle = (\hbar\omega/2)\cdot0 = 0\), since \(\hat\sigma_x|\uparrow\rangle = |\downarrow\rangle\) is orthogonal to \(|\uparrow\rangle\). Consistent. The energy is *not* definite: the state is an equal superposition of both energy eigenstates, so a measurement yields \(\pm\hbar\omega/2\) with equal probability — a two-outcome spectrum made completely explicit by the spectral decomposition. This example is the two-level archetype of every spectral calculation in the treatise: expand in eigenstates, weight by \(|c_n|^2\), sum.

**Step 5: Variance and time evolution.** The second moment is \(\langle\hat H^2\rangle = \sum_n E_n^2|\langle n|\psi\rangle|^2 = (\hbar\omega/2)^2\), so \((\Delta E)^2 = \langle\hat H^2\rangle - \langle\hat H\rangle^2 = (\hbar\omega/2)^2\) and \(\Delta E = \hbar\omega/2\). The energy is maximally uncertain — the state is an equal superposition of the two eigenvalues, exactly saturating the two-level bound. Under time evolution, \(\hat U(t) = e^{-i\hat H t/\hbar}\) acts diagonally in the energy basis: \(|\psi(t)\rangle = (e^{-i\omega t/2}|+\rangle + e^{+i\omega t/2}|-\rangle)/\sqrt2\). The relative phase \(e^{-i\omega t}\) between the two components drives Rabi oscillations of \(\langle\hat\sigma_x\rangle\) — the same spectral machinery, now generating dynamics. This is the template for every exactly solvable system in Part 7: find the spectral decomposition once, and both probabilities and time evolution follow.

---

## Figure 4.1 — The completeness relation as a sum of projectors

```
        H (state space)
   ┌─────────────────────────────┐
   │                             │
   │   |e1⟩──projector P1────┐   │
   │                         │   │
   │   |e2⟩──projector P2──┐ │   │
   │                       │ │   │
   │   |e3⟩──projector P3─┐│ │   │
   │                     ││ │   │
   │   ⋮                  ▼▼ ▼   │
   │   Î = Σ |en⟩⟨en|  =  I      │
   │   (resolution of      │      │
   │    identity)          ▼      │
   │                  |ψ⟩ recovered│
   └─────────────────────────────┘
```

*Schematic.* Each basis vector \(|e_n\rangle\) contributes a rank-one projector \(|e_n\rangle\langle e_n|\) that extracts the \(n\)-th component of any state. The sum of all projectors is the identity: no component is lost. For a continuous basis the sum becomes \(\int|x\rangle\langle x|dx = \hat I\). This is the operator content of "any state can be expanded in any complete basis" — representation independence made visible.

## Figure 4.2 — Spectral decomposition of a self-adjoint operator

```
   eigenvalues a_n          eigenvectors |a_n⟩         operator Â
   (real axis)               (orthonormal basis)         reconstruction

      a3 ●───────────────→  |a3⟩ ──┐
                             ⟨a3|  │  a3 |a3⟩⟨a3|
      a2 ●───────────────→  |a2⟩ ──┤
                             ⟨a2|  │  a2 |a2⟩⟨a2|
      a1 ●───────────────→  |a1⟩ ──┤
                             ⟨a1|  │  a1 |a1⟩⟨a1|
                             ⟨a0|  ▼
      a0 ●───────────────→  |a0⟩ ──┘   Â = Σ a_n |a_n⟩⟨a_n|
```

*Schematic.* A self-adjoint operator is completely specified by its real eigenvalues and its orthonormal eigenbasis. Each eigenvalue multiplies the projector onto its eigenvector; summing reconstructs the operator. The spectrum (the set of \(a_n\)) is basis-independent; the eigenvectors depend on the operator. Continuous spectra replace the sum by an integral over a projection-valued measure.

---

## Boundary statements and deferrals

- **Unbounded operators and domains.** Position, momentum, and most Hamiltonians are unbounded; their domains, adjoints, and self-adjoint extensions require §4.3 and Installment 33. The physics-level statements here (self-adjointness → real spectrum → spectral resolution) are correct as stated; the domain hypotheses are suppressed for readability [D20-B32, B46].
- **Continuous spectra.** The position/momentum generalized eigenbases and delta-function normalization are deferred to §4.3–4.4; the completeness integral \(\int|x\rangle\langle x|dx = \hat I\) is used freely but justified later.
- **Commutators and uncertainty.** The derivation of \(\Delta A\Delta B \ge \tfrac12|\langle[A,B]\rangle|\) from Cauchy–Schwarz is §5.3 material (Installment 10); the commutator \([\hat A,\hat B] = \hat A\hat B - \hat B\hat A\) is defined here.
- **Representation independence.** The claim that position, momentum, and energy representations are unitarily equivalent is a consequence of the spectral theorem + Fourier transform, developed in §4.4 and Part 6.
- **Entanglement.** §4.1.6 defines entanglement as non-factorizability of the coefficient tensor; its information-theoretic and interpretive significance is deferred to D24/D25.

---

*Installment 3 ends with the operator machinery complete. Installment 4 continues §4.3 (unbounded operators, domains, Stone's theorem, distributions) and §4.4 (Fourier transform as unitary map, special functions, Sturm–Liouville theory), after which Part 5 states the postulates and Schrödinger equation on this foundation.*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        20 — Quantum Mechanics
CURRENT DOCUMENT ID:   PHYS-D20
CURRENT PART:          4 (begun; §§4.1–4.2 complete)
CURRENT CHAPTER:       Ch. 4 (Part 4 — Mathematical Foundations)
COMPLETED SECTIONS:    Part 4 §4.1 (vector spaces, inner product, completeness,
                       Hilbert space definition, ℓ² and L² examples, orthonormal
                       bases, completeness relation/resolution of identity, tensor
                       products, composite systems, entanglement formal intro,
                       limits of finite-dimensional intuition);
                       Part 4 §4.2 (linear operators, matrices/kernels, adjoint,
                       Hermitian vs self-adjoint distinction, unitary operators,
                       Stone's theorem preview, projection operators, spectral
                       theorem at physics level including continuous-spectrum
                       statement, degeneracy/multiplicity/CSCOs)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 4 §§4.3–4.4 (unbounded operators/domains, Stone's
                       theorem proof-level statement, distributions/delta functions,
                       Fourier transform as unitary map, special functions,
                       Sturm–Liouville); Parts 5–15 and supplements
                       (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~16,300 cumulative of 100,000 target (~16%); this file
                       wc -w 5,398 recorded in metadata
SOURCES CONSULTED:     plan/TOC_AND_ALLOCATION.md; plan/RECONNAISSANCE.md;
                       plan/BIBLIOGRAPHY.md; MASTER_DIRECTIVE.md §5–§7;
                       PHYS-D20-Inst-02.md continuity record
EQUATIONS DOCUMENTED:  inner-product axioms; norm; Cauchy–Schwarz;
                       completeness/Cauchy sequences; orthonormal expansion +
                       Parseval; Î=Σ|en⟩⟨en| and ∫|x⟩⟨x|dx=Î;
                       tensor-product inner product; ⟨u|Â†|v⟩=⟨Âu|v⟩;
                       ÂB†=B†Â†; Â=Â† self-adjointness; Û†Û=Î;
                       U(t)=e^{−iHt/ħ}; P²=P, P†=P; Pn=|n⟩⟨n|;
                       Â=Σan|an⟩⟨an| discrete spectral decomposition;
                       Â=∫λdÊ(λ) projection-valued measure;
                       f(Â)=Σf(an)|an⟩⟨an| functional calculus;
                       degeneracy eigenspace ker(Â−aÎ)
WORKED EXAMPLES:       Worked Example 4.1: spectral decomposition of
                       Ĥ=(ħω/2)σx — eigenvalues ±ħω/2, eigenstates
                       |±⟩=(|↑⟩±|↓⟩)/√2, expectation ⟨Ĥ⟩=0 for |↑⟩ via
                       spectral weights |⟨±|↑⟩|²=1/2
FIGURES:               Fig 4.1 completeness relation as sum of projectors;
                       Fig 4.2 spectral decomposition Â=Σan|an⟩⟨an|
IMPORTANT CONCEPTS ESTABLISHED: Hilbert space = complete inner-product space;
                       states are rays; orthonormal bases; Parseval;
                       resolution of identity; tensor product C²⊗C²=4-dim;
                       product vs entangled states; operator adjoint;
                       Hermitian≠self-adjoint for unbounded ops;
                       unitary = inner-product preserving; U(t)=e^{−iHt/ħ};
                       projectors P=|n⟩⟨n|; spectral theorem discrete +
                       continuous (projection-valued measure); functional
                       calculus; degeneracy/multiplicity; CSCOs;
                       commutator [A,B]=AB−BA defined
CROSS-REFERENCES CREATED: PHYS-D01–D03, PHYS-D15, PHYS-D16, PHYS-D21,
                       PHYS-D24, PHYS-D25, PHYS-D26, PHYS-D42, PHYS-D49
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: TOC scheduled §4.1–4.2 across Inst-07/08 but
                       Part 4 was advanced early per Inst-02 continuity record;
                       installment numbering vs TOC table will diverge — flagged
                       for Stage-2 review, consistent with prior compression
EXACT NEXT GENERATION TASK: Write PHYS-D20-Inst-04.md — Part 4 §4.3–4.4:
                       unbounded operators and domains (position/momentum
                       unboundedness, self-adjoint extensions intro, Stone's
                       theorem statement), distributions and delta functions
                       (⟨x|p⟩=e^{ipx/ħ}/√(2πħ)); then §4.4 Fourier transform
                       as unitary map between representations, special functions
                       needed (Hermite, Legendre, spherical harmonics, Laguerre,
                       Bessel) introduced in situ, Sturm–Liouville eigenvalue
                       problems and boundary conditions.
```
