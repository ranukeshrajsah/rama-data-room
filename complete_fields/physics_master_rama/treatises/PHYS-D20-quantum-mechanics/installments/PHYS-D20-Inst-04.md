---
title: "PHYSICS DOMAIN 20 — QUANTUM MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D20-quantum-mechanics/installments/PHYS-D20-Inst-04.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D20
department: "IV — Modern Physics and Relativity"
domain_number: 20
domain_title: Quantum Mechanics
version: 1.3
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "100,000"
actual_word_count: "~7,170 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 4 (multi-volume; see continuity record)"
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
VERSION:                1.3
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000
ACTUAL WORD COUNT:      ~7,170 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 4 (multi-volume; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Linear algebra; complex numbers; differential equations;
                        elementary Fourier analysis; classical mechanics (D01);
                        Hamiltonian formalism (D02); special relativity basics (D16);
                        Hilbert-space formalism of Installments 3
PRIMARY SUBJECTS:       Quantum mechanics formalism, Hilbert space, operators,
                        exactly solvable systems, scattering, relativistic wave equations
RELATED DOMAINS:        PHYS-D01–D03, PHYS-D16, PHYS-D18–D19, PHYS-D21–D26,
                        PHYS-D44, PHYS-D49
MATHEMATICAL REQUIREMENTS: Functional analysis (Hilbert space, spectral theorem,
                        unbounded operators, Sturm–Liouville theory),
                        distributions, Fourier analysis, special functions
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Planck 1900/01; Einstein 1905/1907; Bohr 1913; de Broglie 1924/25;
                        Heisenberg 1925; Born–Jordan 1926; Born–Heisenberg–Jordan 1926;
                        Schrödinger 1926; Born 1926; Dirac 1926/28/1930; von Neumann 1932;
                        EPR 1935; Bohr reply 1935; Bell 1964
SECONDARY SOURCES:      Sakurai–Napolitano; Shankar; Griffiths; Cohen-Tannoudji;
                        Landau–Lifshitz; Merzbacher; Ballentine; Weinberg; Gottfried;
                        Teschl; Reed–Simon; Jammer; Kragh; Mehra–Rechenberg;
                        Beller; Pais; Kuhn
KNOWN LIMITATIONS:      Installments 5–40 pending; Parts 4–15 incomplete;
                        self-adjoint extension classification deferred to Installment 33;
                        uncertainty derivation deferred to Part 5 (Installment 10);
                        interpretations and Bell analysis deferred to PHYS-D25;
                        second quantization/QFT deferred to PHYS-D21
NEXT INSTALLMENT:       PHYS-D20-Inst-05.md
```

**Installment:** 04 · **Parts covered:** Part 4 §4.3 (unbounded operators, domains, self-adjoint extensions, Stone's theorem, distributions) and §4.4 (Fourier transform as unitary map, position/momentum representations, special functions, Sturm–Liouville theory) — Part 4 complete · **Evidence classification:** Levels A–E marked where relevant.

**Coverage note.** Installment 03 built the operator machinery of §4.2 and flagged three gaps: unbounded operators have no eigenvector expansions in the naive sense, position and momentum "eigenstates" are distributions, and the Fourier transform connects the two representations. This installment closes Part 4 by supplying exactly those pieces. §4.3 treats bounded versus unbounded operators, the domain problem that separates Hermitian from self-adjoint, the canonical example of momentum on a finite interval with twisted boundary conditions, Stone's theorem as the bridge from symmetry groups to conserved quantities, and the delta function and generalized eigenstates in rigorous-enough terms for physics use. §4.4 develops the Fourier transform as the unitary change of basis between position and momentum representations, introduces the special functions (Hermite, Legendre, spherical harmonics, Laguerre, Bessel) in situ where the exactly solvable problems of Part 7 will consume them, and states Sturm–Liouville theory as the general framework for one-dimensional eigenvalue problems. All mathematical statements are Level A (established mathematics); physical interpretations are marked separately. Domain pathology and self-adjoint extension classification are previewed here and deferred in depth to the functional-analysis supplement (Installment 33, B46).

---

# PART 4 — MATHEMATICAL FOUNDATIONS (continued)

## 4.3 Unbounded Operators, Domains, and Distributions

### 4.3.1 Bounded and unbounded operators

The spectral theorem of §4.2 was stated for self-adjoint operators, but the proof machinery differs qualitatively between bounded and unbounded operators, and almost every operator of physical interest is unbounded. An operator \(\hat A\) on \(\mathcal{H}\) is **bounded** if there exists a constant \(M<\infty\) such that
\[
\|\hat A|\psi\rangle\| \le M\|\psi\| \qquad \text{for all } |\psi\rangle \text{ in its domain}.
\]
Every finite-dimensional operator is bounded (take \(M\) to be the largest singular value). The identity, finite-rank projectors, and bounded functions of bounded operators are bounded; multiplication by a bounded function \(a(x)\) with \(|a(x)|\le M\) is bounded on \(L^2\). Unbounded operators — position \(\hat x\), momentum \(\hat p\), the kinetic energy \(\hat p^2/2m\), and essentially every Hamiltonian — have no such \(M\): there exist normalized states on which \(\|\hat A\psi\|\) is arbitrarily large. Physically this reflects the absence of an upper bound on position or momentum: a plane wave with arbitrarily large wave number is still a legitimate (generalized) state [D20-B15, B46].

The technical consequence is severe: an unbounded operator cannot be defined on all of \(\mathcal{H}\). If \(\hat A\) were defined everywhere and linear, the closed graph theorem forces it to be bounded; hence unbounded operators must be restricted to a proper *domain* \(D(\hat A)\subset\mathcal{H}\). For physics we require \(D(\hat A)\) to be *dense* in \(\mathcal{H}\) — every state can be approximated by states on which \(\hat A\) acts — but the operator remains undefined on the complement. Every statement about an unbounded operator silently carries its domain; two operators that agree on a dense domain but differ elsewhere are different operators [D20-B45, B46].

The spectrum of an unbounded self-adjoint operator may be unbounded (e.g., \(\hat p\) has spectrum \(\mathbb{R}\); \(\hat H\) of a free particle has spectrum \([0,\infty)\)) and may contain continuous parts. The spectral theorem of §4.2.6 covers this case through the projection-valued measure \(d\hat E(\lambda)\); the eigenvector expansion is only the discrete special case [D20-B32, B46].

### 4.3.2 Domains: where the operators live

On \(L^2(\mathbb{R})\) the two fundamental operators have explicit maximal domains (Level A; [D20-B45, B46]):

- **Position.** \((\hat x\psi)(x) = x\,\psi(x)\) with domain
\[
D(\hat x) = \{\psi\in L^2(\mathbb{R}) : x\psi(x)\in L^2(\mathbb{R})\},
\]
the set of wavefunctions whose position variance is finite. Multiplication by \(x\) is automatically self-adjoint on this domain — there is no boundary term because no derivative is involved.

- **Momentum.** \((\hat p\psi)(x) = -i\hbar\,\psi'(x)\) with domain
\[
D(\hat p) = H^1(\mathbb{R}) = \{\psi\in L^2(\mathbb{R}) : \psi \text{ is (weakly) differentiable and } \psi'\in L^2(\mathbb{R})\},
\]
the Sobolev space of square-integrable functions with square-integrable first derivative. Functions in \(H^1(\mathbb{R})\) are continuous and vanish at \(\pm\infty\) in the mean sense relevant to integration by parts.

Why does differentiation demand more than square-integrability? Because integration by parts produces a boundary term. For \(\psi,\phi\in H^1(\mathbb{R})\),
\[
\langle\phi|\hat p|\psi\rangle = \int_{-\infty}^{\infty}\phi^{*}(x)\,\big(-i\hbar\psi'(x)\big)\,dx
= -i\hbar\big[\phi^{*}(x)\psi(x)\big]_{-\infty}^{\infty} + \int_{-\infty}^{\infty}\big(-i\hbar\phi'(x)\big)^{*}\psi(x)\,dx.
\]
The boundary term vanishes because \(H^1(\mathbb{R})\) functions decay at infinity (a standard Sobolev embedding result, Level A [D20-B45]), leaving \(\langle\phi|\hat p|\psi\rangle = \langle\hat p\phi|\psi\rangle\): \(\hat p\) is symmetric on \(H^1(\mathbb{R})\). On the *whole line* this maximal domain is also self-adjoint — the deficiency indices vanish — which is the precise statement that free momentum needs no boundary condition [D20-B46].

A convenient dense subspace that simplifies formal manipulations is the **Schwartz space** \(\mathcal{S}(\mathbb{R})\): smooth functions decaying faster than any power, closed under differentiation, multiplication by polynomials, and the Fourier transform. Every physically interesting unbounded operator (\(\hat x,\hat p,\hat H\) for reasonable potentials) is essentially self-adjoint on \(\mathcal{S}\) or a similar nice domain, meaning its closure is the unique self-adjoint extension [D20-B45, B46]. Physics texts routinely compute on \(\mathcal{S}\) and never mention domains; the theorems of §4.2 apply to the self-adjoint closures.

The vocabulary of the extension theory deserves fixing now, since §4.3.4 uses it. An operator \(\hat A\) on domain \(D(\hat A)\) is *closable* if \(\psi_n\to0\) and \(\hat A\psi_n\to\chi\) imply \(\chi=0\); its *closure* \(\overline{\hat A}\) is the smallest closed extension, obtained by completing the graph \(\{(\psi,\hat A\psi)\}\). A symmetric operator \(\hat A\) has *deficiency indices* \(n_\pm = \dim\ker(\hat A^\dagger \mp i)\): the dimensions of the spaces of solutions to \(\hat A^\dagger\psi = \pm i\psi\). The von Neumann extension theorem (Level A [D20-B46]) states that \(\hat A\) admits self-adjoint extensions iff \(n_+ = n_-\); the number of independent extensions is then parametrized by a unitary map between the two deficiency subspaces. For \(\hat p\) on \([0,L]\) with Dirichlet boundary conditions the indices are \((1,1)\), giving the one-parameter \(\theta\)-family of §4.3.4; for \(\hat p\) on the half-line with a Dirichlet condition at the origin the indices are unequal and *no* self-adjoint extension exists — momentum on a half-line is not a well-defined observable, which is why half-line problems are always formulated through the Hamiltonian, not through \(\hat p\) alone [D20-B45, B46]. When \(n_\pm=(0,0)\) the operator is essentially self-adjoint: its closure is the unique self-adjoint extension, which is the generic situation for Schrödinger Hamiltonians with reasonably behaved potentials on \(\mathbb{R}^3\) (Level A [D20-B45]).

The domain of the Hamiltonian itself follows the same pattern. For \(\hat H = -\frac{\hbar^2}{2m}\nabla^2 + V(\mathbf{x})\), the kinetic term requires two derivatives, so \(D(\hat H)\subset H^2(\mathbb{R}^3)\cap D(V)\): wavefunctions whose second derivatives are square-integrable and on which the potential acts. For bounded \(V\) this domain is essentially the Sobolev space \(H^2\); for singular potentials (Coulomb, delta shells) the domain conditions encode the short-distance physics, which is why "the Hamiltonian" of a singular problem is really a family of operators indexed by boundary conditions [D20-B45, B46].

### 4.3.3 The position–momentum commutator from domains

The canonical commutation relation \([\hat x,\hat p] = i\hbar\) has a subtlety worth one paragraph now and full treatment in §5.3 (Installment 10). On wavefunctions, \(\hat x\hat p\psi = x(-i\hbar\psi')\) and \(\hat p\hat x\psi = -i\hbar(\psi + x\psi')\), so \([\hat x,\hat p]\psi = i\hbar\psi\) — provided \(x\psi\in D(\hat p)\), i.e., \(x\psi\) remains differentiable with square-integrable derivative. For \(\psi\in\mathcal{S}\) this holds, so the commutator is defined on a dense domain; it cannot hold on all of \(L^2\) because \(\hat x\) and \(\hat p\) have no common eigenbasis and no bounded operator can satisfy the relation (the "no-go" argument via traces in finite dimensions fails here precisely because the operators are unbounded — Level A [D20-B27, B28]). This is the algebraic shadow of the uncertainty principle developed in Part 5.

### 4.3.4 Hermitian versus self-adjoint: the extension problem

§4.2.3 warned that Hermitian does not imply self-adjoint for unbounded operators. The canonical example is the momentum operator on a finite interval \([0,L]\) with wavefunctions vanishing at both endpoints, \(D(\hat p)=\{\psi\in H^1(0,L):\psi(0)=\psi(L)=0\}\). Integration by parts now yields a boundary term
\[
-i\hbar\big[\phi^{*}(x)\psi(x)\big]_{0}^{L} = 0
\]
because both functions vanish at the endpoints — so \(\hat p\) is still *symmetric* (Hermitian). But its adjoint has a *larger* domain: the adjoint boundary condition is automatically satisfied, and \(D(\hat p^\dagger)\supsetneq D(\hat p)\). The operator is Hermitian but not self-adjoint, and its spectrum is not guaranteed real or complete [D20-B46, B45].

Self-adjoint *extensions* are obtained by relaxing the boundary condition to a one-parameter family. For momentum on \([0,L]\), the self-adjoint extensions are labeled by a phase \(\theta\in[0,2\pi)\):
\[
\psi(L) = e^{i\theta}\psi(0),
\]
with eigenfunctions \(e^{ip_n x/\hbar}\), \(p_n = (2\pi n + \theta)\hbar/L\), \(n\in\mathbb{Z}\) (Level A [D20-B45, B46]). Each \(\theta\) is a *different physical system*: \(\theta=0\) is the periodic ring, \(\theta\neq0\) describes a ring pierced by a flux — the momentum shift is precisely the Aharonov–Bohm phase revisited in §10.4 (Level B; physical interpretation). The lesson generalizes: **boundary conditions are part of the operator's definition**, and different self-adjoint extensions of the same formal differential expression describe different physics. The classification of self-adjoint extensions via deficiency indices is a systematic theory (Level A [D20-B46]) whose full development is deferred to Installment 33; for singular potentials such as the delta shell, the choice of extension encodes the strength of the contact interaction (Level B [D20-B31, B46]).

The same issue arises for Hamiltonians: a potential with a \(1/x^2\) singularity or a particle confined to a half-line requires specifying a boundary condition at the singular point, and the spectrum depends on it. Physicists' habit of writing "\(\psi\) vanishes at the wall" or "\(\psi\) and \(\psi'\) are continuous" is exactly the selection of a self-adjoint extension — the informal boundary conditions of wave mechanics *are* the rigorous domain conditions [D20-B32, B46].

A second canonical example makes the stakes concrete. Consider a particle on the half-line \(x\ge0\) in a potential that is regular except at the origin. The free Hamiltonian \(\hat H_0 = -\frac{\hbar^2}{2m}\frac{d^2}{dx^2}\) on functions vanishing at \(x=0\) is self-adjoint with Dirichlet boundary condition and gives the spectrum of a particle in a box anchored at the origin. But the *same differential expression* also admits the Robin family
\[
\psi'(0) = \alpha\,\psi(0),\qquad \alpha\in\mathbb{R}\cup\{\infty\},
\]
where \(\alpha=\infty\) recovers Dirichlet and \(\alpha=0\) gives Neumann. Each real \(\alpha\) defines a different self-adjoint Hamiltonian with a different spectrum: the Robin boundary condition is physically a zero-range (delta-shell) potential at the origin whose strength is \(\alpha\) (Level A for the mathematics [D20-B45, B46]; Level B for the physical identification with contact interactions, developed in §10.9's exactly-solvable model zoo). The infinite square well of §7.2 uses Dirichlet conditions at both walls; the finite well uses matching conditions \(\psi,\psi'\) continuous; the delta-comb and Kronig–Penney models of Part 10 use the Robin family explicitly. Boundary conditions are not bookkeeping — they are part of the operator, and different choices are different physical systems [D20-B31, B46].

### 4.3.5 Stone's theorem: symmetries generate conserved quantities

Stone's theorem (Level A; [D20-B45, B46]) states a precise correspondence between continuous symmetries and conserved quantities. If \(\{\hat U(t)\}_{t\in\mathbb{R}}\) is a strongly continuous one-parameter group of unitary operators — \(\hat U(t_1+t_2)=\hat U(t_1)\hat U(t_2)\), \(\hat U(0)=\hat I\), and \(t\mapsto\hat U(t)|\psi\rangle\) is continuous — then there is a unique self-adjoint operator \(\hat G\), the *generator*, such that
\[
\hat U(t) = e^{-i\hat G t/\hbar}.
\]
Conversely, every self-adjoint \(\hat G\) generates such a unitary group via the functional calculus of §4.2.6. The generator is recovered as \(\hat G = i\hbar\,\frac{d}{dt}\hat U(t)\big|_{t=0}\) on its domain.

Three canonical instances organize the theory:

1. **Time translations.** \(\hat U(t)=e^{-i\hat H t/\hbar}\) is generated by the Hamiltonian \(\hat H\). Stone's theorem is the rigorous basis for the Schrödinger equation: the generator of time evolution *is* the observable called energy, and energy conservation is the statement that \(\hat H\) generates a symmetry of the dynamics.

2. **Spatial translations.** On \(L^2(\mathbb{R})\), \((T(a)\psi)(x) = \psi(x-a)\) is a unitary group generated by \(\hat p\): \(T(a) = e^{-ia\hat p/\hbar}\). Differentiating the transformation law \(T^\dagger(a)\hat x T(a) = \hat x + a\hat I\) at \(a=0\) yields \(-\tfrac{i}{\hbar}[\hat p,\hat x] = \hat I\), i.e., \([\hat x,\hat p] = i\hbar\) — the canonical commutation relation *derived* from translation covariance rather than postulated (Level A [D20-B27, B28]).

3. **Rotations.** On the angular-momentum Hilbert space, rotations form an \(SO(3)\) (or \(SU(2)\)) group generated by \(\hat{\mathbf L}\) (or \(\hat{\mathbf J}\)); the commutation relations \([\hat L_i,\hat L_j] = i\hbar\epsilon_{ijk}\hat L_k\) are the Lie-algebra shadow of the rotation group, developed in §7.6 and Part 10.

The deep content is Wigner's theorem in infinitesimal form: any continuous symmetry of quantum mechanics is implemented by a unitary (or antiunitary, for time reversal) operator, and its generator is a self-adjoint observable whose eigenvalues are conserved when the symmetry commutes with \(\hat H\) (Level A [D20-B27, B34]). This is Noether's theorem in quantum form; the explicit conservation proofs via \([\hat H,\hat G]=0\) belong to Part 5 (Installment 10). Stone's theorem also explains why the momentum *operator* — not merely the momentum *variable* — is the natural object: it is the generator of translations, and its eigenvalues are the translation "charges" conjugate to position [D20-B34, B45].

### 4.3.6 Distributions: the delta function and generalized eigenstates

The position and momentum eigenvalue equations have no solutions in \(L^2\), yet the physics demands them: "the particle is at \(x_0\)" and "the particle has momentum \(p_0\)" must correspond to states. The resolution is the theory of *generalized functions* (distributions), developed by Schwartz in the 1940s and imported into physics by Dirac's own informal use of \(\delta(x)\) [D20-B12, B45].

The **Dirac delta** \(\delta(x-a)\) is defined not as a function but as a linear functional on a space of test functions \(f\):
\[
\int_{-\infty}^{\infty} \delta(x-a)\,f(x)\,dx = f(a).
\]
It is the distributional limit of narrow normalized bumps — Gaussians of width \(\epsilon\to0\), rectangles of width \(2\epsilon\to0\), or Lorentzians — and it inherits a derivative \(\delta'(x-a)\) defined by \(\int\delta'(x-a)f(x)dx = -f'(a)\). Distributions are not square-integrable and do not represent physical states; they are *generalized eigenfunctions* that acquire meaning only inside integrals against normalizable wavefunctions (Level A [D20-B45, B46]).

The position eigenstate \(|x\rangle\) is the wavefunction \(\delta(x-x_0)\): it satisfies \(\hat x\,\delta(x-x_0) = x_0\,\delta(x-x_0)\) in the distributional sense, has "norm" \(\langle x_0|x_0\rangle = \delta(0) = \infty\), and is orthogonal to all position eigenstates except itself: \(\langle x'|x\rangle = \delta(x'-x)\). Likewise the momentum eigenstate is the plane wave \(|p\rangle\) with wavefunction \(e^{ipx/\hbar}/\sqrt{2\pi\hbar}\), satisfying \(\hat p|p\rangle = p|p\rangle\) and \(\langle p'|p\rangle = \delta(p'-p)\) (Level A [D20-B27, B32]). The normalization \(1/\sqrt{2\pi\hbar}\) is fixed by requiring the Fourier kernel \(\langle x|p\rangle\) to be symmetric and unitary; it is the unique choice making position and momentum representations unitarily equivalent (verified explicitly in §4.4.1).

The completeness relations become integrals over these generalized bases:
\[
\hat I = \int_{-\infty}^{\infty}|x\rangle\langle x|\,dx = \int_{-\infty}^{\infty}|p\rangle\langle p|\,dp.
\]
Applied to a state, \(\langle x|\psi\rangle = \psi(x)\) recovers the wavefunction, and \(\langle p|\psi\rangle = \phi(p)\) recovers its momentum-space representative — the Fourier transform of §4.4.1, now seen as the *overlap* between two generalized bases. Every formula of wave mechanics — normalization \(\int|\psi(x)|^2dx = \int|\phi(p)|^2dp = 1\), expectation values \(\langle\hat x\rangle = \int x|\psi|^2dx\), transition amplitudes \(\langle\phi|\psi\rangle = \int\phi^{*}\psi\,dx\) — is a special case of inserting these resolutions of the identity between bra and ket [D20-B12, B27].

The rigorous statement underlying all of this is the *spectral theorem for unbounded self-adjoint operators*: the projection-valued measure \(d\hat E_x(\lambda)\) for \(\hat x\) is concentrated on the real line with density \(|x\rangle\langle x|\), and similarly for \(\hat p\). The delta function is the physicist's shorthand for the Radon–Nikodym derivative of this measure — correct inside every integral it appears in, and meaningless outside (Level A [D20-B45, B46]; physics-level exposition [D20-B27, B32]). Dirac himself introduced the notation in 1939 precisely because the formalism needed it; von Neumann's 1932 Hilbert-space treatment had already placed it on rigorous footing [D20-B14, B15].

Two practical cautions complete the distribution toolkit. First, plane waves and delta functions are *tempered distributions*: they pair meaningfully only with test functions in \(\mathcal{S}(\mathbb{R})\) (or \(L^1\cap L^2\)), so expressions like \(\int e^{ipx/\hbar}dx = 2\pi\hbar\,\delta(p)\) are distributional identities valid inside integrals, not pointwise equalities — writing \(e^{ipx/\hbar}\) "is" a delta function is a category error that nonetheless yields correct results when handled consistently (Level A [D20-B45]). Second, derivatives of delta functions appear whenever a discontinuity or kink is differentiated: the step function \(\theta(x)\) has \(\theta'(x)=\delta(x)\), which is why differentiating a wavefunction with a cusp produces a delta-function contribution to the probability current — a bookkeeping device that becomes physically real in models with contact interactions (§10.9) (Level A [D20-B45]; physical application Level B [D20-B31]).

---

## 4.4 Fourier Analysis and Special Functions

### 4.4.1 The Fourier transform as a unitary map

The change of basis between position and momentum representations is the **Fourier transform**. For \(\psi\in L^2(\mathbb{R})\), define
\[
\phi(p) = \langle p|\psi\rangle = \frac{1}{\sqrt{2\pi\hbar}}\int_{-\infty}^{\infty} e^{-ipx/\hbar}\,\psi(x)\,dx,
\]
with inverse
\[
\psi(x) = \frac{1}{\sqrt{2\pi\hbar}}\int_{-\infty}^{\infty} e^{+ipx/\hbar}\,\phi(p)\,dp.
\]
The kernel \(e^{-ipx/\hbar}/\sqrt{2\pi\hbar} = \langle x|p\rangle\) is precisely the overlap of §4.3.6; the transform is the matrix element of the basis-change operator between two orthonormal generalized bases [D20-B12, B27].

The essential properties, all Level A [D20-B45, B46, B32]:

- **Linearity and invertibility:** the transform is a bijection on \(L^2\); Fourier inversion restores \(\psi\) exactly.
- **Unitarity (Plancherel theorem):** \(\int|\psi(x)|^2dx = \int|\phi(p)|^2dp\). Norm — hence total probability — is preserved, confirming that position and momentum representations describe the same state. This is the concrete realization of §4.2.4: the Fourier transform is a unitary operator on \(L^2\).
- **Self-duality:** applying the transform twice returns the reflected function, \(\mathcal{F}^2\psi(x) = \psi(-x)\); exchanging \(x\leftrightarrow p\) and \(\hbar\to 1/\hbar\) interchanges the roles of the two representations. Position and momentum are *Fourier-dual* variables — the deepest structural fact of nonrelativistic QM.
- **Derivative–multiplication duality:** \(\mathcal{F}[\psi'](p) = (ip/\hbar)\phi(p)\), so in momentum space the operator \(\hat p\) is *multiplication by \(p\)*: \((\hat p\phi)(p) = p\,\phi(p)\). Differentiation in \(x\) becomes multiplication in \(p\), and vice versa — which is why the free Hamiltonian \(\hat H = \hat p^2/2m\) is diagonal in momentum space and trivially solvable there (Level A [D20-B27, B32]).
- **Convolution theorem:** \(\mathcal{F}[f*g] = \mathcal{F}[f]\,\mathcal{F}[g]\) (up to \(\sqrt{2\pi\hbar}\) conventions), and multiplication in \(x\) becomes convolution in \(p\). This converts differential equations into algebraic ones — the mechanism behind exactly solvable systems and, in scattering theory, the momentum-space Lippmann–Schwinger equation of §7.10 (Level A [D20-B32]).
- **Pointwise versus \(L^2\) convergence:** the Fourier integral converges absolutely for \(\psi\in L^1\cap L^2\) and converges to \(\psi\) almost everywhere; for general \(\psi\in L^2\) the transform exists only as an \(L^2\) limit, so \(\phi(p)\) is defined up to sets of measure zero and pointwise values of wavefunctions carry no physical meaning — only integrals against test functions do. This is the distributional viewpoint of §4.3.6 applied to the transform itself (Level A [D20-B45, B46]).
- **Bandwidth theorem (statement only):** a wavefunction cannot be simultaneously narrow in position and momentum; quantitatively, the product of the position and momentum widths obeys \(\Delta x\,\Delta p \ge \hbar/2\), the Robertson–Schrödinger bound for \([\hat x,\hat p]=i\hbar\). The full derivation — Cauchy–Schwarz on \(\Delta\hat x|\psi\rangle\) and \(\Delta\hat p|\psi\rangle\) — is §5.3 material (Installment 10); the Gaussian of Worked Example 4.2 saturates the bound (Level A [D20-B27, B28]).

The Fourier transform is also the rigorous home of the *uncertainty principle's* wave-packet content: position and momentum widths are inverse — squeezing \(\Delta x\) widens \(\Delta p\) — because the Fourier kernel \(e^{-ipx/\hbar}\) oscillates faster as \(p\) grows, making high-momentum components sensitive to fine position structure (Level A [D20-B32]).

### 4.4.2 Position and momentum representations of wave packets

A general state \(|\psi\rangle\) has two wavefunctions: \(\psi(x)=\langle x|\psi\rangle\) and \(\phi(p)=\langle p|\psi\rangle\), Fourier-related. Physical intuition attaches differently to each: \(\psi(x)\) describes where the particle is likely to be found, \(\phi(p)\) what momentum it is likely to carry. A *wave packet* is a normalizable superposition of plane waves — a localized bump in \(x\) built from a band of momenta centered at \(p_0\):
\[
\psi(x,t) = \int \phi(p)\,e^{i(px - E_p t)/\hbar}\,\frac{dp}{\sqrt{2\pi\hbar}},\qquad E_p = \frac{p^2}{2m}.
\]
In momentum space, free-particle evolution is trivial: each component acquires the phase \(e^{-ip^2t/2m\hbar}\), so \(\phi(p,t) = \phi(p,0)e^{-ip^2t/2m\hbar}\); all dynamics is interference among momentum components (Level A [D20-B27, B32]). The wave-packet's group velocity \(v_g = d\omega/dk = \hbar k_0/m = p_0/m\) reproduces classical velocity, while the packet disperses because different momentum components travel at different phase velocities — the spreading of §7.1 (Level A; detailed treatment deferred). Ehrenfest's theorem (Part 5) guarantees that the *centroid* of a narrow packet obeys classical equations of motion; the packet's width is governed by the uncertainty trade-off of §4.4.1.

The momentum representation also makes several exact results almost trivial. A *plane wave* \(e^{ip_0x/\hbar}\) is a momentum eigenstate with definite \(p=p_0\) and completely indefinite position — the extreme of the uncertainty trade-off, since \(\Delta p = 0\) forces \(\Delta x\to\infty\). A *wave packet* centered at \(p_0\) is a wave with carrier wave number \(k_0 = p_0/\hbar\) and slowly varying envelope; de Broglie's relation \(\lambda = h/p\) of Part 2 is precisely the statement that the carrier wavelength is \(2\pi/k_0 = h/p_0\) (Level A [D20-B05, B27]). In scattering theory (§7.10), an incident plane wave is the natural asymptotic state precisely because it is an eigenstate of the free Hamiltonian — the S-matrix formalism is built on momentum eigenstates because they diagonalize the free evolution [D20-B27, B32].

The momentum representation also clarifies bound states: a potential \(V(x)\) is multiplicative in position space but becomes a convolution operator in momentum space, \((\hat V\phi)(p) = \int V(p-p')\phi(p')dp'/\sqrt{2\pi\hbar}\), while kinetic energy \(p^2/2m\) is multiplicative in \(p\) and differential in \(x\). Neither representation diagonalizes both terms of \(\hat H = \hat p^2/2m + V(x)\) simultaneously — this is the mathematical form of the position–momentum incompatibility, and it is why bound-state problems require solving differential equations rather than algebraic ones [D20-B27, B32].

### 4.4.3 Special functions in situ

The exactly solvable Schrödinger problems of Part 7 reduce, via separation of variables, to ordinary differential equations whose solutions are classical special functions. Rather than catalog them now (the full tables belong to Part 13, §13.7), we introduce each where its physical role first appears, with enough structure to recognize it later (Level A; standard references [D20-B29, B31, B45]).

**Hermite functions — the harmonic oscillator.** The one-dimensional oscillator equation \(-\frac{\hbar^2}{2m}\psi'' + \tfrac12 m\omega^2 x^2\psi = E\psi\), in the dimensionless variable \(\xi = x\sqrt{m\omega/\hbar}\), becomes the Hermite differential equation. Its polynomial solutions are the **Hermite polynomials** \(H_n(\xi)\): \(H_0=1\), \(H_1=2\xi\), \(H_2=4\xi^2-2\), \(H_3=8\xi^3-12\xi\), generated recursively, orthogonal with Gaussian weight \(\int_{-\infty}^{\infty}H_nH_m e^{-\xi^2}d\xi = \sqrt{\pi}\,2^n n!\,\delta_{nm}\). The oscillator eigenfunctions are \(\psi_n(x)\propto H_n(\xi)e^{-\xi^2/2}\); the Gaussian \(e^{-\xi^2/2}\) supplies normalizability and the polynomials supply the \(n\) nodes required by the Sturm–Liouville nodal theorem of §4.4.4. Hermite functions also diagonalize the Fourier transform: they are (up to phase) their own Fourier transforms — a fact underlying coherent-state theory in §7.3 [D20-B27, B31].

**Legendre polynomials — azimuthal symmetry.** When a central potential problem separates into radial and angular parts, the angular equation in the polar angle is Legendre's equation
\[
\frac{d}{d\mu}\left[(1-\mu^2)\frac{dP}{d\mu}\right] + l(l+1)P = 0,\qquad \mu=\cos\theta,
\]
whose regular solutions are the **Legendre polynomials** \(P_l(\mu)\): \(P_0=1\), \(P_1=\mu\), \(P_2=\tfrac12(3\mu^2-1)\), \(P_3=\tfrac12(5\mu^3-3\mu)\). They are orthogonal on \([-1,1]\) with unit weight, \(\int_{-1}^{1}P_lP_{l'}d\mu = \tfrac{2}{2l+1}\delta_{ll'}\), and \(P_l\) has exactly \(l\) zeros in \((-1,1)\). Legendre polynomials govern potentials with azimuthal symmetry about one axis (symmetric tops, certain model potentials) and appear in the partial-wave expansion of scattering amplitudes, where each angular momentum \(l\) contributes a \(P_l(\cos\theta)\) term (§7.10) [D20-B27, B31].

**Spherical harmonics — full rotational symmetry.** Restoring the azimuthal angle \(\phi\) gives the angular equation of the rigid rotor and of every central-force problem:
\[
\hat L^2 Y = \hbar^2 l(l+1)Y,\qquad \hat L_z Y = \hbar m Y,
\]
with solutions \(Y_l^m(\theta,\phi)\), the **spherical harmonics**. They form a complete orthonormal set on the unit sphere, \(\int Y_l^{m*}Y_{l'}^{m'}d\Omega = \delta_{ll'}\delta_{mm'}\), with \(l=0,1,2,\ldots\) and \(m=-l,\ldots,l\) — the \((2l+1)\)-fold degeneracy of each angular momentum level being the rotational symmetry made visible. \(Y_0^0 = 1/\sqrt{4\pi}\) is constant; the \(l=1\) harmonics are proportional to \(x/r, y/r, z/r\) (the three \(p\)-orbital shapes). Spherical harmonics are the angular eigenfunctions of the hydrogen atom, the rigid rotor of §7.4, and the partial-wave basis of scattering theory; their algebraic properties (raising/lowering operators, addition theorem, Clebsch–Gordan coupling) are Part 10 material [D20-B27, B31].

**Laguerre polynomials — the hydrogen radial function.** The radial Schrödinger equation for the Coulomb potential, after extracting the exponential and power-law factors, reduces to the associated Laguerre equation whose polynomial solutions are the **associated Laguerre polynomials** \(L_n^{k}(\rho)\), orthogonal on \([0,\infty)\) with weight \(\rho^k e^{-\rho}\). The hydrogen radial functions are \(R_{nl}(r)\propto e^{-\rho/2}\rho^l L_{n-l-1}^{2l+1}(\rho)\) with \(\rho = 2r/na_0\); the 1s function is a pure exponential times \(L_0=1\), the 2s function adds one node through \(L_1^1(\rho)=2+\rho\) — again the node count of §4.4.4 in action. Laguerre functions also describe the radial excitations of the 2D and 3D isotropic oscillator [D20-B27, B31].

**Bessel functions — cylindrical and scattering geometry.** Problems with cylindrical symmetry (infinite circular well, Aharonov–Bohm ring, two-dimensional systems) and the partial-wave expansion of scattering reduce to Bessel's equation
\[
x^2 y'' + x y' + (x^2 - \nu^2)y = 0,
\]
whose solutions are the **Bessel functions** \(J_\nu(x)\) (regular at the origin) and \(Y_\nu(x)\) (singular). For integer order, \(J_0(x)\approx 1 - x^2/4\), \(J_1(x)\approx x/2\) at small \(x\); they oscillate with decaying amplitude \(\sim\sqrt{2/\pi x}\cos(x-\nu\pi/2-\pi/4)\) at large \(x\). Bessel functions are orthogonal on finite intervals with weight \(x\), and in scattering theory the \(l\)-th partial wave is proportional to \(J_l(kr)\) inside the interaction region, matched to outgoing Hankel functions outside — the machinery of §7.10 (Level A [D20-B27, B31, B45]).

A unifying remark: every one of these functions is an *eigenfunction of a Sturm–Liouville problem* — which is to say, they are the special cases of §4.4.4 in which the coefficients \(p(x), q(x), w(x)\) take particular forms. Recognizing the ODE behind a named function is often faster than recalling its properties; the polynomial families above all have generating equations that can be derived from the corresponding Schrödinger problem on demand [D20-B29, B45].

These five families are not arbitrary choices — they are members of the **classical orthogonal polynomials**, the functions \(P_n(x)\) satisfying a second-order ODE of Sturm–Liouville type with a polynomial coefficient structure and orthogonal with respect to a weight \(w(x)\) on an interval. The classification is classical (Level A [D20-B45]): Jacobi polynomials on \([-1,1]\) (of which Legendre is the symmetric case), Hermite on \((-\infty,\infty)\) with weight \(e^{-x^2}\), Laguerre on \([0,\infty)\) with weight \(e^{-x}\), and Chebyshev polynomials on \([-1,1]\). Each arises when separation of variables is applied to a problem with a particular symmetry — Hermite from the quadratic (harmonic) potential, Laguerre from the Coulomb (inverse-distance) potential, Legendre and spherical harmonics from rotational symmetry, Bessel from cylindrical symmetry. The Coulomb problem itself, strictly, produces *confluent hypergeometric functions* \({}_1F_1\) rather than elementary polynomials; the Laguerre polynomials emerge only after the hydrogen quantization condition truncates the series — a reminder that special functions encode both the differential equation and the boundary conditions simultaneously (Level A [D20-B31, B45]).

### 4.4.4 Sturm–Liouville theory: the eigenvalue engine

Almost every one-dimensional bound-state problem in Part 7 has the form
\[
-\frac{d}{dx}\left[p(x)\frac{dy}{dx}\right] + q(x)\,y(x) = \lambda\, w(x)\,y(x),\qquad a<x<b,
\]
a **Sturm–Liouville equation** with coefficient functions \(p>0\), \(q\), weight \(w>0\), and eigenvalue parameter \(\lambda\) (Level A [D20-B45, B31]). Self-adjointness requires *separated boundary conditions* at the endpoints — conditions of the form
\[
\alpha_1 y(a) + \alpha_2 y'(a) = 0,\qquad \beta_1 y(b) + \beta_2 y'(b) = 0,
\]
with real coefficients, which include Dirichlet (\(y=0\)), Neumann (\(y'=0\)), and Robin (mixed) cases. For regular problems on finite intervals, or singular problems with appropriate decay conditions, the theory delivers (Level A [D20-B45, B46]):

1. **Real, discrete spectrum:** the eigenvalues \(\lambda_0 < \lambda_1 < \lambda_2 < \cdots\) are real, bounded below, and accumulate only at \(+\infty\) (or form a continuous spectrum for scattering-type problems).
2. **Orthogonality and completeness:** eigenfunctions satisfy \(\int_a^b w(x)y_m y_n\,dx = 0\) for \(m\neq n\) and form a complete orthonormal basis of \(L^2_w([a,b])\) — any wavefunction expands in them, which is why Sturm–Liouville eigenfunctions are the backbone of separation-of-variables solutions.
3. **The nodal theorem:** the \(n\)-th eigenfunction (ordered by eigenvalue) has exactly \(n\) interior zeros. This single theorem explains the node structure of every 1D spectrum — the ground state has no nodes, each excitation adds one — and underlies the oscillator ladder construction of §7.3 and the hydrogen radial functions of §7.5.

In Schrödinger form, the time-independent equation \(-\frac{\hbar^2}{2m}\psi'' + V(x)\psi = E\psi\) is Sturm–Liouville with \(p = \hbar^2/2m\), \(q = V\), \(w = 1\), \(\lambda = E\). Bound states correspond to normalizable eigenfunctions — the requirement that \(\psi\to0\) at infinity is a boundary condition *at infinity*, and it is precisely what quantizes the spectrum: only special \(E\) values admit solutions decaying on both sides (Level A [D20-B27, B31]). The infinite well, harmonic oscillator, and Coulomb radial equation are all Sturm–Liouville problems whose named-function solutions were catalogued in §4.4.3.

The mechanism is worth making explicit on the simplest case, the infinite square well on \([0,L]\) with \(V=0\) inside and \(\psi(0)=\psi(L)=0\). The equation reduces to \(\psi'' + k^2\psi = 0\) with \(k^2 = 2mE/\hbar^2\), giving \(\psi(x) = A\sin(kx) + B\cos(kx)\). The boundary condition at \(x=0\) forces \(B=0\); at \(x=L\) it requires \(\sin(kL)=0\), i.e., \(kL = n\pi\), \(n=1,2,3,\ldots\) — the boundary conditions *quantize* the eigenvalue. The eigenfunctions \(\psi_n(x) = \sqrt{2/L}\sin(n\pi x/L)\) have exactly \(n-1\) interior zeros, confirming the nodal theorem (the \(n\)-th eigenfunction has \(n-1\) nodes for a problem with ground state index starting at 1, or \(n\) nodes counting from the ground state as the zeroth excited level — conventions differ; the invariant statement is that node count increases by one per level) [D20-B27, B29]. The spectrum \(E_n = n^2\pi^2\hbar^2/2mL^2\) is discrete, real, and unbounded above; the eigenfunctions are orthogonal and complete on \([0,L]\), so *any* wavefunction in the well expands in sines — which is why Fourier sine series appear throughout the treatment of confined systems [D20-B45].

Two caveats keep the framework honest. First, Sturm–Liouville theory is a *one-dimensional* result (or applies to each separated coordinate of a higher-dimensional problem); genuinely multi-dimensional problems without separation of variables require other methods. Second, singular endpoints — Coulomb \(1/r\), centrifugal \(l(l+1)/r^2\), delta potentials — require the limit-point/limit-circle analysis of §4.3.4's extension theory; the "obvious" boundary conditions can fail to define a self-adjoint operator (Level A [D20-B45, B46]).

The logical chain of Part 4 is now complete: Hilbert space (§4.1) → operators and spectral theorem (§4.2) → domains, unbounded operators, and distributions (§4.3) → Fourier duality and special-function/Sturm–Liouville machinery (§4.4). Part 5 will state the physical postulates and derive the Schrödinger equation on this foundation.

---

## Worked Example 4.2 — Fourier transform of a Gaussian wavepacket, with unit checks

**Setup.** Take an electron localized in a Gaussian position packet centered at \(x_0=0\) with position width \(\sigma_x = \sigma = 1.0\times10^{-10}\ \mathrm{m}\) (0.1 nm — atomic-scale localization, Level B as an illustrative choice). The normalized position wavefunction is
\[
\psi(x) = (2\pi\sigma^2)^{-1/4}\exp\!\left(-\frac{x^2}{4\sigma^2}\right),
\qquad \int_{-\infty}^{\infty}|\psi(x)|^2dx = 1.
\]
Check the probability density: \(|\psi(x)|^2 = (2\pi\sigma^2)^{-1/2}e^{-x^2/2\sigma^2}\), a normalized Gaussian of variance \(\sigma^2\), so \(\Delta x = \sigma = 1.0\times10^{-10}\ \mathrm{m}\). Electron mass \(m_e = 9.109\,383\,7\times10^{-31}\ \mathrm{kg}\), \(\hbar = 1.054\,571\,817\times10^{-34}\ \mathrm{J\,s}\), \(c = 2.998\,\times10^8\ \mathrm{m/s}\), \(e = 1.602\,\times10^{-19}\ \mathrm{C}\) [D20-B52].

**Step 1: Fourier transform.** Using \(\phi(p) = (2\pi\hbar)^{-1/2}\int e^{-ipx/\hbar}\psi(x)dx\) and completing the square in the exponent,
\[
\phi(p) = \left(\frac{2\sigma^2}{\pi\hbar^2}\right)^{1/4}\exp\!\left(-\frac{p^2\sigma^2}{\hbar^2}\right).
\]
Check normalization: \(|\phi(p)|^2 = (2\sigma^2/\pi\hbar^2)^{1/2}e^{-2p^2\sigma^2/\hbar^2}\). Integrating, \(\int e^{-2\sigma^2p^2/\hbar^2}dp = \hbar\sqrt{\pi}/(\sigma\sqrt{2})\), so \(\int|\phi|^2dp = (2\sigma^2/\pi\hbar^2)^{1/2}\cdot\hbar\sqrt{\pi}/(\sigma\sqrt2) = \sqrt{2\sigma^2/(\pi\hbar^2)}\cdot\hbar\sqrt{\pi}/(\sigma\sqrt2)\). The \(\sqrt2\) and \(\sqrt\pi\) cancel, leaving \(\sigma\hbar/\hbar\cdot(1/\sigma) = 1\). ✓ Plancherel confirmed by direct integration.

**Step 2: Momentum width.** \(|\phi(p)|^2\propto e^{-2\sigma^2p^2/\hbar^2} = e^{-p^2/2\sigma_p^2}\) with \(\sigma_p = \hbar/(2\sigma)\). Numerically,
\[
\sigma_p = \frac{1.054\,571\,817\times10^{-34}}{2\times1.0\times10^{-10}} = 5.27\times10^{-25}\ \mathrm{kg\,m\,s^{-1}}.
\]
Unit check: \(\hbar/\sigma\) has units \((\mathrm{kg\,m^2\,s^{-1}})/\mathrm{m} = \mathrm{kg\,m\,s^{-1}}\), momentum. ✓ Expressed as a momentum times \(c\): \(\sigma_p c = 5.27\times10^{-25}\times2.998\times10^8 = 1.58\times10^{-16}\ \mathrm{J}\), and dividing by \(e\) gives \(\sigma_p c \approx 9.9\times10^2\ \mathrm{eV}\) — a momentum spread of roughly \(1\ \mathrm{keV}/c\).

**Step 3: Uncertainty saturation.**
\[
\Delta x\,\Delta p = \sigma\cdot\frac{\hbar}{2\sigma} = \frac{\hbar}{2} = 5.27\times10^{-35}\ \mathrm{J\,s}.
\]
The Gaussian *saturates* the Robertson–Schrödinger bound \(\Delta x\Delta p\ge\hbar/2\) — it is a minimum-uncertainty state. This is the wave-mechanical avatar of the bandwidth theorem: narrowing \(\sigma\) by a factor of 10 would widen \(\sigma_p\) by the same factor.

**Step 4: Relativistic consistency check.** The characteristic momentum is \(\sigma_p\); the corresponding velocity scale is \(\sigma_p/m_e = 5.27\times10^{-25}/9.109\times10^{-31} = 5.79\times10^5\ \mathrm{m/s}\), giving \(v/c \approx 1.9\times10^{-3}\). The nonrelativistic Schrödinger treatment is self-consistent: the packet's kinetic energy \(\langle\hat p^2\rangle/2m_e = \sigma_p^2/(2m_e) = (5.27\times10^{-25})^2/(2\times9.109\times10^{-31}) \approx 1.5\times10^{-19}\ \mathrm{J} \approx 0.95\ \mathrm{eV}\), far below \(m_ec^2\). The localization energy (~1 eV) is the price of confining an electron to 0.1 nm — the same scale that makes atomic binding energies electron-volts rather than kilo-electron-volts [D20-B52].

**Step 5: Time evolution (preview).** Each momentum component acquires phase \(e^{-ip^2t/2m_e\hbar}\); since \(\phi(p)\) has width \(\sigma_p\), the packet spreads on the timescale \(t\sim m_e\sigma^2/\hbar\). Numerically, \(m_e\sigma^2/\hbar = 9.109\times10^{-31}\times10^{-20}/1.0546\times10^{-34} \approx 8.6\times10^{-17}\ \mathrm{s}\) — femtosecond-scale spreading for atomic localization. Full wave-packet dynamics is §7.1 (Installment 14); here the point is that *all* of it is encoded in the Fourier pair \((\psi,\phi)\) and the phase rule \(\phi(p,t)=\phi(p,0)e^{-iE_pt/\hbar}\).

---

## Worked Example 4.3 — Infinite square well as a Sturm–Liouville problem, with numbers

**Setup.** An electron is confined to a one-dimensional infinite well of width \(L = 1.0\times10^{-9}\ \mathrm{m}\) (1 nm — a realistic quantum-dot scale, Level B as illustrative). Inside the well \(V=0\); the walls impose Dirichlet boundary conditions \(\psi(0)=\psi(L)=0\) — the self-adjoint extension of §4.3.4 appropriate to impenetrable walls.

**Step 1: Solve the eigenvalue problem.** The time-independent Schrödinger equation is \(-\frac{\hbar^2}{2m_e}\psi'' = E\psi\), i.e., \(\psi'' + k^2\psi = 0\) with \(k = \sqrt{2m_eE}/\hbar\). General solution \(\psi(x) = A\sin(kx)+B\cos(kx)\). Boundary conditions: \(\psi(0)=0 \Rightarrow B=0\); \(\psi(L)=0 \Rightarrow \sin(kL)=0 \Rightarrow k_n = n\pi/L\), \(n=1,2,3,\ldots\). Hence
\[
E_n = \frac{\hbar^2 k_n^2}{2m_e} = \frac{n^2\pi^2\hbar^2}{2m_e L^2},\qquad
\psi_n(x) = \sqrt{\frac{2}{L}}\sin\!\left(\frac{n\pi x}{L}\right).
\]

**Step 2: Numerical spectrum.** Using \(\hbar = 1.054\,571\,817\times10^{-34}\ \mathrm{J\,s}\), \(m_e = 9.109\,383\,7\times10^{-31}\ \mathrm{kg}\), \(L = 10^{-9}\ \mathrm{m}\), and \(1\ \mathrm{eV} = 1.602\,\times10^{-19}\ \mathrm{J}\) [D20-B52]:
\[
E_1 = \frac{\pi^2(1.0546\times10^{-34})^2}{2(9.109\times10^{-31})(10^{-9})^2}
= \frac{9.8696\times1.1122\times10^{-68}}{1.8218\times10^{-48}}
\approx 6.03\times10^{-20}\ \mathrm{J} \approx 0.376\ \mathrm{eV}.
\]
Then \(E_2 = 4E_1 \approx 1.50\ \mathrm{eV}\), \(E_3 = 9E_1 \approx 3.38\ \mathrm{eV}\), \(E_4 = 16E_1 \approx 6.02\ \mathrm{eV}\). Unit check: \(\hbar^2/(mL^2)\) has units \((\mathrm{kg^2\,m^4\,s^{-2}})/(\mathrm{kg\cdot m^2}) = \mathrm{kg\,m^2\,s^{-2}} = \mathrm{J}\). ✓ The spectrum is discrete, real, and grows quadratically in \(n\) — the \(n^2\) spacing is the fingerprint of particle-in-a-box confinement.

**Step 3: Nodal theorem verification.** \(\psi_n(x) = \sqrt{2/L}\sin(n\pi x/L)\) vanishes at \(x = jL/n\) for \(j=1,\ldots,n-1\) inside the well — exactly \(n-1\) interior nodes, plus the two boundary zeros. The ground state \(n=1\) has no interior nodes; each excitation adds one, as §4.4.4 requires (Level A [D20-B27, B29]).

**Step 4: De Broglie consistency check.** The ground state has \(k_1 = \pi/L\), so its wavelength is \(\lambda_1 = 2\pi/k_1 = 2L = 2.0\ \mathrm{nm}\) — precisely half a wavelength fits between the walls, the standing-wave condition Bohr used for the atom in Part 2 (Level B historical connection [D20-B04]). Momentum \(p_1 = h/\lambda_1 = 6.626\times10^{-34}/(2\times10^{-9}) = 3.31\times10^{-25}\ \mathrm{kg\,m\,s^{-1}}\), and \(E_1 = p_1^2/2m_e = (3.31\times10^{-25})^2/(2\times9.109\times10^{-31}) \approx 6.02\times10^{-20}\ \mathrm{J}\) — agreeing with Step 2 to rounding. The Sturm–Liouville eigenvalue, the standing-wave picture, and the de Broglie relation are three views of one result.

**Step 5: Orthogonality check.** For \(m\neq n\),
\[
\int_0^L \psi_m\psi_n\,dx = \frac{2}{L}\int_0^L \sin\frac{m\pi x}{L}\sin\frac{n\pi x}{L}dx = 0,
\]
the standard sine orthogonality, and \(\int_0^L\psi_n^2dx = 1\). Any initial wavefunction expands as \(\psi(x,0) = \sum_n c_n\psi_n(x)\) with \(c_n = \int_0^L\psi_n\psi\,dx\), and the time-evolved state is \(\psi(x,t) = \sum_n c_n\psi_n(x)e^{-iE_nt/\hbar}\) — the spectral decomposition of §4.2.6 applied to a Sturm–Liouville basis (Level A [D20-B27]). This is the template for every separable bound-state problem in Part 7: boundary conditions select the eigenvalues, the nodal theorem counts the states, and completeness guarantees the expansion.

---

## Figure 4.3 — Position and momentum wavefunctions of a Gaussian packet

```
   |ψ(x)|² (position)                |φ(p)|² (momentum)
   narrow in x  ──►  broad in p

   │ ψ²              │                │ φ²
   │  ╭╮             │                │   ╭╮
   │ ╱  ╲            │                │  ╱  ╲
   │╱    ╲           │                │ ╱    ╲
   └────────── x     │                └────────── p
      σ = 0.1 nm                       σp = ħ/2σ ≈ 1 keV/c

        Fourier transform F (unitary)
   σx · σp = ħ/2   (minimum-uncertainty state)
```

*Schematic.* A Gaussian wavepacket of position width \(\sigma\) has a momentum-space probability density that is also Gaussian, of width \(\hbar/2\sigma\). Narrowing the position packet widens the momentum packet in exact inverse proportion; the product of widths is fixed at \(\hbar/2\). The Fourier transform is the unitary map exchanging the two pictures — the quantitative content of wave–particle duality at the level of state representation.

## Figure 4.4 — Generalized eigenbases and resolution of the identity

```
   abstract state |ψ⟩ ──expand──► Σ |x⟩⟨x|ψ⟩  = ∫ ψ(x)|x⟩ dx
        │                                    │
        │ same state,                     same state,
        │ momentum basis                   energy basis
        ▼                                    ▼
   Σ |p⟩⟨p|ψ⟩ = ∫ φ(p)|p⟩ dp        Σ |En⟩⟨En|ψ⟩ = Σ cn|En⟩

   Î = ∫|x⟩⟨x|dx = ∫|p⟩⟨p|dp = Σ|En⟩⟨En|
        (position)   (momentum)      (energy)

   ⟨x|p⟩ = e^{ipx/ħ}/√(2πħ)   ← the unitary overlap
   ⟨x|x'⟩ = δ(x−x'),  ⟨p|p'⟩ = δ(p−p')   (delta normalization)
```

*Schematic.* The same abstract state expands in any complete basis — position, momentum, or energy eigenstates. Continuous bases carry delta-function normalization and completeness integrals; discrete bases carry Kronecker deltas and sums. The Fourier kernel \(\langle x|p\rangle\) is the unitary matrix element connecting the two continuous representations. Distributions appear only inside these integrals; they are bookkeeping devices for the projection-valued measures of §4.2.6, not physical states.

---

## Boundary statements and deferrals

- **Self-adjoint extension classification.** Deficiency-index theory, the limit-point/limit-circle criterion, and the full catalog of extensions for singular potentials are deferred to Installment 33 (functional-analysis supplement, [D20-B46]); §4.3.4 gives the method and the canonical example only.
- **Uncertainty derivation.** The Cauchy–Schwarz derivation of \(\Delta A\Delta B\ge\tfrac12|\langle[\hat A,\hat B]\rangle|\) and its saturation conditions is §5.3 material (Installment 10); Worked Example 4.2 verifies saturation for the Gaussian only.
- **Schrödinger equation and postulates.** Part 5 states the postulate set and derives \(i\hbar\partial_t\psi = \hat H\psi\); this installment supplies the Hilbert-space machinery on which those postulates act.
- **Special-function catalogs.** Recurrence relations, generating functions, asymptotics, and tables are Part 13 material (§13.7); D03 owns the deeper special-function theory. Functions here are introduced only as they arise in QM eigenproblems.
- **Wave-packet dynamics.** Group velocity, dispersion, spreading times, and Ehrenfest correspondence are §7.1 (Installment 14); §4.4.2 gives only the representation-level statement.
- **Scattering and partial waves.** Bessel-function partial-wave machinery and the optical theorem are §7.10 (Installments 18–19); the introduction here is motivational.
- **Relativistic generalization.** The Fourier-duality and distribution machinery here is nonrelativistic; the relativistic wave equations and their mathematical pathologies (negative-energy solutions, Klein paradox) are §6.4 and Part 10.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        20 — Quantum Mechanics
CURRENT DOCUMENT ID:   PHYS-D20
CURRENT PART:          4 (COMPLETE)
CURRENT CHAPTER:       Ch. 4 (Part 4 — Mathematical Foundations)
COMPLETED SECTIONS:    Part 4 §4.3 (bounded vs unbounded operators, domains
                       D(x̂)={xψ∈L²}, D(p̂)=H¹(ℝ), Sobolev decay, Schwartz
                       space as dense nice domain, commutator [x̂,p̂]=iħ on
                       dense domain, Hermitian≠self-adjoint on [0,L] with
                       extension family ψ(L)=e^{iθ}ψ(0) → p_n=(2πn+θ)ħ/L,
                       boundary conditions as self-adjoint extensions,
                       Stone's theorem U(t)=e^{−iGt/ħ} with generators Ĥ,
                       p̂ (translations), L̂/Ĵ (rotations), Wigner/Noether
                       bridge, distributions: δ as functional, δ′, |x⟩,
                       |p⟩ generalized eigenstates, ⟨x|x'⟩=δ(x−x'),
                       ⟨x|p⟩=e^{ipx/ħ}/√(2πħ), completeness integrals);
                       Part 4 §4.4 (Fourier transform definition/inverse,
                       Plancherel unitarity, F²ψ(x)=ψ(−x) self-duality,
                       derivative↔multiplication duality, convolution
                       theorem, bandwidth/uncertainty statement, momentum
                       representation diagonalizes p̂²/2m, wave packets
                       and group velocity preview, special functions in
                       situ: Hermite/H_n, Legendre/P_l, spherical harmonics
                       Y_l^m, associated Laguerre, Bessel J_ν/Y_ν with
                       orthogonality weights and physical roles,
                       Sturm–Liouville general form −(py')'+qy=λwy,
                       separated self-adjoint BCs, discrete real spectrum,
                       orthogonality/completeness, nodal theorem)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 5–15 and supplements (see TOC_AND_ALLOCATION.md);
                       Part 4 functional-analysis supplement remains
                       scheduled as Installment 33
APPROXIMATE WORD COUNT: ~22,700 cumulative of 100,000 target (~23%); this file
                       wc -w 7,166 recorded in metadata
SOURCES CONSULTED:     plan/TOC_AND_ALLOCATION.md; plan/RECONNAISSANCE.md;
                       plan/BIBLIOGRAPHY.md; MASTER_DIRECTIVE.md §5–§7;
                       PHYS-D20-Inst-03.md continuity record
EQUATIONS DOCUMENTED:  ‖Aψ‖≤M‖ψ‖ boundedness; D(x̂)={xψ∈L²};
                       D(p̂)=H¹(ℝ)={ψ,ψ'∈L²}; integration-by-parts boundary
                       term −iħ[φ*ψ]_{−∞}^{∞}; [x̂,p̂]ψ=iħψ on dense domain;
                       ψ(L)=e^{iθ}ψ(0), p_n=(2πn+θ)ħ/L; Stone U(t)=e^{−iGt/ħ};
                       T(a)=e^{−iap̂/ħ}; T†xT=x+a; δ functional ∫δ(x−a)f=f(a);
                       δ′ pairing; ⟨x|x'⟩=δ(x−x'); ⟨p|p'⟩=δ(p−p');
                       ⟨x|p⟩=e^{ipx/ħ}/√(2πħ); Î=∫|x⟩⟨x|dx=∫|p⟩⟨p|dp;
                       φ(p)=(2πħ)^{−1/2}∫e^{−ipx/ħ}ψdx; F²ψ(x)=ψ(−x);
                       F[ψ']=(ip/ħ)φ(p); convolution theorem;
                       ΔxΔp≥ħ/2 statement; Hermite eq + weight e^{−ξ²};
                       Legendre eq + weight 1 on [−1,1]; spherical
                       harmonics Y_l^m orthonormal on S²; Laguerre weight
                       ρ^k e^{−ρ}; Bessel eq x²y''+xy'+(x²−ν²)y=0;
                       SL form −(py')'+qy=λwy; separated BCs; nodal theorem
WORKED EXAMPLES:       Worked Example 4.2: Gaussian wavepacket
                       σ_x=1.0×10⁻¹⁰ m → φ(p)=(2σ²/πħ²)^{1/4}e^{−p²σ²/ħ²},
                       σ_p=ħ/2σ=5.27×10⁻²⁵ kg·m/s ≈ 0.99 keV/c,
                       ΔxΔp=ħ/2 saturated, v≈5.8×10⁵ m/s (v/c≈1.9×10⁻³,
                       nonrelativistic consistent), ⟨p²⟩/2m≈0.95 eV,
                       spreading timescale mσ²/ħ≈8.6×10⁻¹⁷ s
FIGURES:               Fig 4.3 position/momentum dual Gaussian widths
                       (σx·σp=ħ/2); Fig 4.4 generalized eigenbases and
                       resolution of identity with ⟨x|p⟩ overlap
IMPORTANT CONCEPTS ESTABLISHED: unbounded operators need dense domains;
                       H¹ Sobolev domain for p̂; Schwartz space as nice dense
                       domain; Hermitian≠self-adjoint on finite interval;
                       boundary conditions = self-adjoint extensions
                       (θ-parameter family); Stone's theorem: unitary groups
                       ↔ self-adjoint generators; momentum generates
                       translations, Ĥ generates time evolution; delta
                       function as distributional functional; generalized
                       eigenstates |x⟩,|p⟩ with delta normalization;
                       completeness integrals Î=∫|x⟩⟨x|dx; Fourier transform
                       as unitary basis change; position↔momentum duality;
                       convolution theorem; minimum-uncertainty Gaussians;
                       special functions = Sturm–Liouville eigenfunctions
                       (Hermite/Legendre/Y_l^m/Laguerre/Bessel); SL theory:
                       real discrete spectrum, weighted orthogonality,
                       completeness, nodal theorem
CROSS-REFERENCES CREATED: PHYS-D01–D03 (functional analysis depth),
                       PHYS-D15 (coherent states), PHYS-D16 (relativistic
                       boundary), PHYS-D21 (QFT/scattering), PHYS-D24
                       (entanglement), PHYS-D25 (interpretations),
                       PHYS-D26 (many-body), PHYS-D42 (numerics), PHYS-D44
                       (matter-wave interferometry), PHYS-D49 (quantum chaos)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none known; Part 4 now complete ahead of TOC
                       schedule (TOC placed §4.3–4.4 in Inst-09); installment
                       numbering vs TOC table continues to diverge per prior
                       compression — flagged for Stage-2 review
EXACT NEXT GENERATION TASK: Write PHYS-D20-Inst-05.md — Part 5 §5.1–5.3:
                       canonical postulate set (state space, observables,
                       measurement, composite systems) and their equivalence
                       across formulations; Schrödinger equation derivation
                       from unitary evolution + Hamiltonian construction;
                       continuity equation and probability current; canonical
                       commutation relations and ladder-operator algebra;
                       conservation theorems ([Ĥ,Â]=0 ↔ conservation);
                       Ehrenfest theorem. §5.4 equation catalog may begin
                       if scope permits; otherwise defer to Inst-06.
```
