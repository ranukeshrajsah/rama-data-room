---
title: "PHYSICS DOMAIN 18 — ATOMIC PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D18-atomic-physics/installments/PHYS-D18-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D18
department: "IV — Modern Physics and Relativity"
domain_number: 18
domain_title: Atomic Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "6,972 (this installment per wc -w; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 3 (of 10 planned; see TOC_AND_ALLOCATION)"
academic_level: "Postgraduate/research monograph; prerequisites stated per section"
prerequisite_knowledge: "Nonrelativistic quantum mechanics at operator/Hilbert-space level (D20);"
---
# PHYSICS DOMAIN 18 — ATOMIC PHYSICS

```
DOCUMENT ID:            PHYS-D18
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          18
DOMAIN TITLE:           Atomic Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      6,972 (this installment per wc -w; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 3 (of 10 planned; see TOC_AND_ALLOCATION)
ACADEMIC LEVEL:         Postgraduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Nonrelativistic quantum mechanics at operator/Hilbert-space level (D20);
                        angular-momentum algebra (D20/D03); special functions (D03);
                        Installments 1–2 (Parts 1–3) assumed as background
PRIMARY SUBJECTS:       Mathematical foundations: angular-momentum algebra; special functions
                        of atomic physics; atomic units and scaling; semiclassical methods;
                        numerical methods; Green's functions and effective-range theory;
                        statistical tools for populations
RELATED DOMAINS:        PHYS-D03, PHYS-D07, PHYS-D19, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D31,
                        PHYS-D36, PHYS-D42, PHYS-D44
MATHEMATICAL REQUIREMENTS: Differential equations; eigenvalue problems; special functions;
                        perturbation and variational methods; group theory (angular momentum);
                        Green's functions; linear algebra
EXPERIMENTAL REQUIREMENTS: none directly; statistics of line intensities (§4.7) underlies Part 8
PRIMARY SOURCES:        Edmonds 1957; Varshalovich–Moskalev–Khersonskii 1988; Cowan 1981;
                        Lindgren & Morrison 1986; Bethe & Salpeter 1957; CODATA 2022
SECONDARY SOURCES:      Foot; Bransden & Joachain; Sobelman; Gallagher; Woodgate; Herzberg;
                        Drake (ed.) handbook; NIST ASD; Nobel lectures
KNOWN LIMITATIONS:      Installments 4–10 pending; Parts 4–15 incomplete
NEXT INSTALLMENT:       PHYS-D18-Inst-04.md (Part 5 Fundamental Laws, Principles & Equations)
```

**Installment:** 03 · **Parts covered:** Part 4 (§§4.1–4.7, complete) · **Evidence classification:** Levels A–E marked inline per STANDARDS_ADDENDUM S2; citations use keys `[D18-Bnn]` defined in `plan/BIBLIOGRAPHY.md`.

---

# PART 4 — MATHEMATICAL FOUNDATIONS

*(Part 4 supplies the mathematical machinery that Parts 5–7 use without re-derivation. The treatment is selective and application-oriented: every tool is introduced with its physical interpretation, its domain of validity inside atomic physics, and at least one worked use. Deep general theory is referenced to D03 and D20 rather than duplicated. Throughout, "Level A" for standard results means the statements are textbook-established mathematics; sources are the authoritative treatments [D18-B38, D18-B42, D18-B43].)*

## 4.1 Review tools: what atomic physics actually consumes

Atomic physics does not require new mathematics; it consumes a fixed set of tools developed elsewhere, and Part 4 exists to state *which tool answers which question*. The inventory is short enough to survey completely:

1. **Ordinary and partial differential equations** — the radial Schrödinger equation is an ODE; its regularity conditions at r = 0 and r → ∞ are what generate the discrete spectrum (§4.3). Partial differential equations in several coordinates appear only through separation of variables, which is why §4.2 precedes §4.3.
2. **Eigenvalue problems and spectral theory** — bound states are eigenfunctions of a self-adjoint Hamiltonian; the continuum is the continuous spectrum. The discrete/continuous dichotomy is not a convenience but the mathematical expression of the physical bound/ionized boundary (Level A; src: [D18-B32, D18-B38]).
3. **Fourier analysis** — spectral lines are the frequency-domain image of time-domain decay; line profiles, Fourier-transform spectrometry, and wave-packet dynamics in Rydberg atoms are all Fourier statements (src: [D18-B31, D18-B34]).
4. **Special functions** — the solutions of the Coulomb problem are Legendre, confluent hypergeometric, Whittaker, Laguerre, Bessel, and Coulomb functions; §4.3 develops exactly these and no others.
5. **Perturbation theory** — time-independent perturbation theory is the workhorse for fine structure, hyperfine structure, external fields, and electron correlation (§6.5–6.6, Part 10). Its *organization* for atoms — the hierarchy of perturbations in powers of α, and the many-body perturbation expansion — is the subject of Part 6; here we note only that perturbation theory converges only when the unperturbed problem is exactly solvable, which is why hydrogen is the reference system for the entire discipline (Level A; src: [D18-B38, D18-B39]).
6. **Variational methods** — the Rayleigh–Ritz principle gives an upper bound to the ground-state energy and underlies all basis-set atomic-structure calculations (§4.5; full treatment in D42, D20).
7. **Linear algebra and group theory** — angular-momentum algebra is finite-dimensional representation theory of SU(2); §4.2 develops the working subset.
8. **Green's functions** — scattering and the response of the atom to external probes are Green-function problems; §4.6 develops the scattering version and flags the Coulomb complication.
9. **Statistics** — Boltzmann and Saha distributions connect atomic structure data to observable line intensities; §4.7 previews the machinery used throughout Part 7.

Two meta-principles organize the rest of Part 4. First, *solvable problems are rare*: exactly solvable potentials in atomic physics are essentially the Coulomb potential and the harmonic oscillator, plus their screened/modeled descendants. Every realistic atom is treated by one of three routes — perturbation about Coulomb (hydrogenic ions), mean field plus correlation (many-electron atoms), or numerical solution (general potentials). Second, *approximation schemes must be checkable*: each method introduced below comes with its validity condition and a known failure mode, because atomic precision is high enough that the failure modes are measurable.

A word on notation and division of labor is warranted before proceeding. D03 owns the general theory of special functions, Green's functions, and asymptotics; D20 owns the operator formalism of quantum mechanics — commutators, representations, the Schrödinger equation as an eigenvalue problem. This part does not re-derive those foundations; it states the *atomic instantiation*: which special functions solve the Coulomb problem (§4.3), which angular-momentum identities appear in every line-strength calculation (§4.2), and which approximation hierarchies control real atoms (§4.5). Where a general result is needed only as a statement, it is cited to the owning domain. The one genuinely atomic contribution of Part 4 is the *scaling structure* of §4.4 — the Z² and α powers that organize the entire precision hierarchy of the discipline.

## 4.2 Angular momentum algebra

### 4.2.1 Spherical harmonics Y_l^m and the Legendre family

The angular part of any central-field problem is governed by the angular-momentum operators

L² Y_l^m(θ,φ) = ħ² l(l+1) Y_l^m,   L_z Y_l^m = ħ m Y_l^m,

with l = 0,1,2,…, m = −l,…,+l (Level A; src: [D18-B42]). The spherical harmonics

Y_l^m(θ,φ) = N_l^m P_l^{|m|}(cos θ) e^{imφ},   N_l^m = sqrt{(2l+1)/(4π) · (l−|m|)!/(l+|m|)!},

are built from the associated Legendre functions P_l^m(x) = (1−x²)^{m/2} d^mP_l/dx^m of the ordinary Legendre polynomials P_l(x), which themselves arise as the solutions of the Legendre equation

(1−x²)P_l'' − 2xP_l' + l(l+1)P_l = 0

obtained by separating Laplace's equation or the angular Schrödinger equation in spherical coordinates (Level A; src: [D18-B42]). Orthogonality and completeness,

∫ Y_{l'm'}* Y_l^m dΩ = δ_{ll'}δ_{mm'},   Σ_{l,m} Y_l^{m*}(Ω)Y_l^m(Ω') = δ(Ω−Ω'),

give the angular basis in which every atomic wavefunction is expanded. Three properties carry direct physical weight:

- **Parity.** Y_l^m(π−θ, φ+π) = (−1)^l Y_l^m — the parity of a one-electron state is (−1)^l. This single fact generates the Laporte selection rule (odd l ↔ even l for E1) that halves the accessible spectrum of every atom (Level A).
- **Magnetic quantum number and degeneracy.** For fixed l there are 2l+1 values of m, degenerate in the absence of a field — the degeneracy lifted by the Zeeman effect (§3.4.1). In a central field the m-degeneracy is exact and reflects rotational invariance.
- **Addition theorem.** Σ_m Y_l^{m*}(Ω₁)Y_l^m(Ω₂) = (2l+1)/(4π) P_l(cos γ), where γ is the angle between Ω₁ and Ω₂ — the form in which angular momentum enters scattering amplitudes and two-center integrals.
- **Product and coupling.** Products Y_{l₁}^{m₁}Y_{l₂}^{m₂} expand in Y_L^M through the same CG coefficients — the spherical-harmonic addition rule. This is how one-electron orbitals combine into two-electron states: the angular part of a two-electron configuration is a sum over coupled Y_L^M terms, and each term corresponds to an LS-coupled term of Part 3.

The associated Legendre functions also appear in the *molecular* problem through prolate spheroidal coordinates (two-center Coulomb problem → D19); the confluent limit connects them to Coulomb functions in §4.3.2.

### 4.2.2 Clebsch–Gordan coefficients, Wigner 3j and 6j symbols

When two angular momenta couple, j₁ ⊗ j₂ = |j₁−j₂|, …, j₁+j₂, the simultaneous eigenstates |JM⟩ of J² and J_z are linear combinations of product states |j₁m₁⟩|j₂m₂⟩:

|j₁ j₂; J M⟩ = Σ_{m₁,m₂} ⟨j₁ m₁ j₂ m₂ | J M⟩ |j₁ m₁⟩ |j₂ m₂⟩,

with the **Clebsch–Gordan coefficient** ⟨j₁ m₁ j₂ m₂ | J M⟩ nonzero only when m₁+m₂ = M (magnetic quantum number conservation) and when the **triangular condition** |j₁−j₂| ≤ J ≤ j₁+j₂ holds (Level A; src: [D18-B42, D18-B43]). The coefficients are real, orthonormal in their indices, and fixed up to a phase convention by these conditions alone. Their physical role in atoms is to assemble many-electron states: two electrons with orbital momenta l₁, l₂ couple to total L; spins couple to total S; and L and S then couple to J — the LS-coupling hierarchy of §3.2.3 is a chain of Clebsch–Gordan decompositions.

The symmetry-related **Wigner 3j symbol**

( j₁  j₂  J ; m₁  m₂  −M ) = (−1)^{j₁−j₂+M}/√(2J+1) ⟨j₁ m₁ j₂ m₂ | J M⟩

is the form in which angular-momentum algebra is conventionally written: it is manifestly invariant under column permutations (up to a sign), vanishes unless m₁+m₂+m₃ = 0, and appears directly in the partial-wave expansion of plane waves and scattering amplitudes (Level A; src: [D18-B42, D18-B43]).

When *three* angular momenta are coupled there are two inequivalent bracketings — ((j₁j₂)J₁₂)j₃ vs ((j₂j₃)J₂₃)j₁ — related by the **Wigner 6j symbol**:

|((j₁j₂)J₁₂)j₃; J⟩ = Σ_{J₂₃} (−1)^{j₁+j₂+j₃+J} √[(2J₁₂+1)(2J₂₃+1)]
    { j₁  j₂  J₁₂ ; j₃  J  J₂₃ } |((j₂j₃)J₂₃)j₁; J⟩.

The 6j symbols are essential for many-electron atoms, where LS coupling couples all electrons' L's and S's and jj coupling couples each j_i = l_i + s_i first; transforming between the two coupling schemes is a sequence of 6j recouplings (Level A; src: [D18-B42, D18-B43, D18-B38]).

A concrete many-electron application fixes the scale of the algebra. Two equivalent p-electrons (l₁ = l₂ = 1, s₁ = s₂ = ½) can couple to total L = 0, 1, 2 and S = 0, 1 subject to the Pauli principle: the allowed terms are ³P, ¹D, ¹S — the configuration p² has exactly three terms, not the nine (L,S) combinations naive counting suggests. The exclusion of ³S, ¹P, ³D, ³F (etc.) follows because the total wavefunction must be antisymmetric under exchange of the two electrons, which translates into a correlation between the exchange symmetry of the spin/orbital part and the spatial part — enforced automatically once CG coefficients are used to build properly symmetrized states (Level A; src: [D18-B38]). This is the arithmetic of Hund's rules: the ground term is the one maximizing S (then L) *among the allowed terms*, and the CG algebra is what decides which terms exist.

**Mini-Worked Example A — the two-spin-½ Clebsch–Gordan coefficients.** Two spin-½ particles (j₁ = j₂ = ½) give J = 1 (triplet) and J = 0 (singlet). The stretched state is unique: |1,1⟩ = |↑↑⟩. For M = 0, angular-momentum conservation and orthonormality fix, up to phases,

|1,0⟩ = (|↑↓⟩ + |↓↑⟩)/√2   (triplet, symmetric),
|0,0⟩ = (|↑↓⟩ − |↓↑⟩)/√2   (singlet, antisymmetric),

which are the Pauli-allowed spin functions for two equivalent p-electrons — the antisymmetric singlet is the reason equivalent-electron terms obey the Pauli exclusion automatically (Level A). In spectroscopic notation the triplet is ³P (L=1 for two p-electrons requires the symmetric spin function) and the singlet ¹D/¹S; the CG coefficients are the arithmetic that converts "two electrons in p orbitals" into term energies in Part 6.

### 4.2.3 Tensor operators, irreducible tensors, and reduced matrix elements

A **tensor operator of rank k** is a set of 2k+1 operators T^k_q (q = −k,…,+k) that transform under rotations exactly like the spherical harmonics Y_k^q — equivalently, under an infinitesimal rotation about axis i, [J_i, T^k_q] is the same linear combination as for a state of angular momentum k. The rank-k tensor is *irreducible* if it cannot be decomposed into lower-rank tensors; scalars (k = 0) are invariants, vectors (k = 1) transform as polar or axial vectors, and the quadrupole interaction is k = 2. In atomic physics the ranks that matter are: the electric-dipole operator r_q (k = 1, odd parity) governing E1 transitions; the magnetic-dipole operator (k = 1, even parity) governing M1; the quadrupole operator (k = 2); and the nuclear-spin coupling operators of hyperfine structure (k = 1 for Fermi contact and dipolar terms, k = 2 for the electric-quadrupole term) (Level A; src: [D18-B31, D18-B38]).

The **Wigner–Eckart theorem** is the master formula of atomic spectroscopy. For a tensor operator T^k acting within (or between) angular-momentum multiplets,

⟨α' j' m' | T^k_q | α j m⟩ = (−1)^{j'−m'} ( j'  k  j ; −m'  q  m ) ⟨α' j' || T^k || α j⟩,

where the 3j symbol carries *all* dependence on the magnetic quantum numbers m, m', q, and the reduced matrix element ⟨α' j' || T^k || α j⟩ — conventionally complex, independent of m — contains all the physics of the transition (Level A; src: [D18-B42, D18-B43, D18-B31]). The theorem converts the calculation of any matrix element into (i) a universal angular factor (the 3j symbol, tabulated and algebraically exact) and (ii) one reduced matrix element per transition multiplet. Its consequences organize the entire subject:

- **Selection rules are selection rules of 3j symbols.** The 3j ( j'  k  j ; −m'  q  m ) vanishes unless −m'+q+m = 0 (i.e., q = m'−m) and the triangle |j−k| ≤ j' ≤ j+k holds. For E1 (k = 1) this yields ΔJ = 0, ±1 (not 0↔0), ΔM = 0, ±1; combined with parity (odd operator) it yields the Laporte rule; combined with spin (E1 does not act on spin) it yields ΔS = 0 in LS coupling. Every selection rule of §3.3.1 is a 3j-symbol selection rule — a Level-A statement that unifies what otherwise looks like a list.
- **Line strengths are reduced matrix elements.** The line strength S of §3.3.2 is proportional to |⟨f||T^k||i⟩|² summed over the multiplet — precisely the m-independent quantity the theorem isolates. Oscillator strengths, Einstein A coefficients, and relative intensities within a multiplet all factor through Wigner–Eckart: relative M-components of a Zeeman-split line are ratios of 3j symbols, computable without any atomic-structure input (Level A; src: [D18-B31]).
- **Landé g-factors follow from rank-1 algebra.** The Zeeman Hamiltonian H_Z = μ_B B·(L + g_s S)/ħ is a scalar product of two rank-1 tensors; its eigenvalues within a J-multiplet give the Landé interval-rule structure and the g_J formula of Part 6/§5, derived by the same reduced-matrix-element machinery.
- **Hyperfine structure is the same theorem at rank ≤ 2 on the nuclear side.** The Fermi contact interaction (electron spin density at the nucleus), the magnetic dipole–dipole coupling, and the electric-quadrupole interaction are respectively rank-1, rank-1, and rank-2 tensor operators acting on the combined electronic–nuclear system; their reduced matrix elements contain the nuclear moments (magnetic dipole μ_I, quadrupole Q) that atomic spectroscopy measures (Level A; src: [D18-B31, D18-B38]).

A useful sanity check on the machinery: for the hydrogen 1s → 2p Lyman-α transition the E1 operator connects l = 0 to l = 1 with q = 0, ±1 components; the three M-sublevel amplitudes are ratios of 3j symbols (1/√3-type factors) and the *sum* over final m and average over initial m returns the isotropic line strength — the content of the Thomas–Reiche–Kuhn sum rule discussed in Part 5. The point for Part 4 is that no part of this requires recomputing atomic structure: once the reduced matrix element is known, every polarization, angular distribution, and Zeeman-component intensity follows from angular algebra alone (Level A; src: [D18-B31]).

**Convention warning (real, recurring).** Three normalization conventions for reduced matrix elements coexist in the literature — Edmonds [D18-B42], Varshalovich–Moskalev–Khersonskii [D18-B43], and the Cowan/Sobelman spectroscopy convention [D18-B31, D18-B38] — related by factors of √(2J+1) and phases. The corpus follows Edmonds/Varshalovich for the algebra and Sobelman for spectroscopic line strengths; every Part 5–7 formula will state its convention. Confusing the conventions is a documented source of factor-of-(2J+1) errors in the literature (Level B; src: [D18-B31, D18-B42]).

## 4.3 Special functions of atomic physics

The Schrödinger equation for a Coulomb potential is solvable in closed form, and its solutions are the named functions of this section. They are not interchangeable decorations: each has a precise job — bound states, continuum states, or angular parts — and Part 5 will quote them as the exact hydrogenic basis.

### 4.3.1 Confluent hypergeometric and Whittaker functions: the bound hydrogenic atom

For a one-electron ion of nuclear charge Z, separation ψ = R_{nl}(r)Y_l^m(θ,φ) reduces the radial equation to

[ d²/dr² + (2μ/ħ²)(E + Ze²/(4πε₀r)) − l(l+1)/r² ] u(r) = 0,   u(r) = rR_{nl}(r),

with μ the reduced mass (§3.1.4). Substituting ρ = 2κr with κ = √(−2μE)/ħ for bound states (E < 0) gives the **Whittaker equation**

d²w/dρ² + [−1/4 + κ' /ρ − l(l+1)/ρ²] w = 0,

whose two independent solutions are the Whittaker functions M_{κ',l+1/2}(ρ) and W_{κ',l+1/2}(ρ). Requiring u(r) → 0 as r → 0 selects M; requiring decay as r → ∞ selects the combination that truncates — the confluent hypergeometric series ₁F₁(a;b;x) = Σ_k (a)_k/(b)_k x^k/k! diverges unless its parameter a is a non-positive integer. The truncation condition is

a = −(n − l − 1) = −n_r,   n_r = 0,1,2,… radial nodes,

which is the algebraic origin of the principal quantum number n = n_r + l + 1 and, through the eigenvalue condition κ' = Zμe²/(4πε₀ħ²κ), the spectrum E_n = −μZ²e⁴/(2(4πε₀)²ħ²n²) = −Z²·13.6057 eV/n² (reduced-mass corrected; Level A; src: [D18-B32, D18-B38, D18-B46]).

The bound radial functions reduce to associated Laguerre polynomials:

R_{nl}(r) = (2Z/(na₀))^{3/2} sqrt{(n−l−1)!/(2n(n+l)!)} e^{−ρ/2} ρ^l L_{n−l−1}^{2l+1}(ρ),   ρ = 2Zr/(na₀),

with L_n^k the generalized Laguerre polynomials — the same functions that reappear in oscillator strengths and in the Coulomb-Sturmian basis sets of §4.5 (Level A; src: [D18-B42]). Their nodal structure — n_r radial nodes and l angular nodes — is the quantum-mechanical content of the Bohr–Sommerfeld quantization of §2.B.3: each node count is an integer quantum number, and the truncation of the hypergeometric series is the rigorous version of "action is quantized." For many-electron atoms the same functions serve as the *basis* — the hydrogenic orbitals are the starting set for every atomic-structure calculation (§4.5), because they diagonalize the dominant one-body Coulomb term.

Two properties of this solution deserve emphasis because they propagate into later parts. First, the **orthogonality and completeness** of the R_{nl} within each l-channel: radial wavefunctions of the same l but different n are orthogonal, which is what allows the same basis to represent any radial function — the foundation of CI expansions (§4.5). Second, the **analytic continuation to E > 0**: letting κ → ik converts the decaying Whittaker W into the oscillatory Coulomb functions of §4.3.2 *with the same quantum numbers* — the mathematical statement that bound and continuum states are two regimes of one solution, the fact that makes photoionization cross sections and detailed balance (§7.1, §5.11) computable from the same machinery. The hydrogen atom is the only atom for which this entire construction is exact; every other atom borrows the functions as a basis and treats the residual potential perturbatively or numerically.

### 4.3.2 Coulomb functions and partial waves: the continuum

For E > 0 the Whittaker parameter becomes imaginary and the solutions are the **Coulomb functions** F_l(η,ρ) and G_l(η,ρ) — regular and irregular at the origin — with

η = Zμe²/(4πε₀ħ²k) = −Z/(ka₀)   (Sommerfeld parameter, attractive for η < 0 conventions vary),   ρ = kr.

At large r they behave as

F_l ~ sin(ρ − η ln 2ρ − lπ/2 + σ_l),   G_l ~ cos(ρ − η ln 2ρ − lπ/2 + σ_l),

where σ_l = arg Γ(l+1+iη) is the **Coulomb phase shift** — the long-range Coulomb field distorts even the asymptotic phase, which is why Coulomb scattering cannot be treated by the short-range machinery of §4.6 without modification (Level A; src: [D18-B32]). In the neutral-atom collision problem the Coulomb singularity is screened, and the partial-wave expansion

ψ_k(r,θ) = (1/kr) Σ_l (2l+1) i^l e^{iδ_l} sin(kr − lπ/2 + δ_l) P_l(cos θ)

takes over, with δ_l the *short-range* phase shift. The partial cross section for each l is σ_l = (4π/k²)(2l+1) sin²δ_l and the total σ = Σ_l σ_l — the partial-wave decomposition that makes scattering computable one angular momentum at a time. The functions j_l(kr), y_l(kr) (spherical Bessel) and Hankel functions h_l^{(±)} = j_l ± iy_l are the η → 0 limits and the building blocks of all partial-wave scattering; j_l(x) ~ x^l/(2l+1)!! for small x is the centrifugal barrier in function form — the reason low-l partial waves penetrate the core and high-l waves see only the outer potential (Level A; src: [D18-B32, D18-B34]).

The Born approximation — replacing the exact T-matrix by the first-order matrix element ⟨φ_f|V|φ_i⟩ — closes the loop with spectroscopy: photoionization and electron-impact excitation cross sections are Born-series problems, and the dipole approximation that underlies E1 transition amplitudes (§4.2.3) is the long-wavelength limit of the same expansion. Where the Born series fails — low-energy electron scattering, resonances — the phase-shift/effective-range language of §4.6 takes over (Level A; src: [D18-B32]).

### 4.3.3 The hypergeometric equation: intro for non-Coulomb potentials

Where the potential is not exactly Coulomb — screened Coulomb (Thomas–Fermi, model potentials of §6.4), two-center molecular potentials (D19), or model oscillator-plus-Coulomb potentials — the radial equation typically reduces to the **Gauss hypergeometric equation**

x(1−x)y'' + [c−(a+b+1)x]y' − ab y = 0,

with solutions ₂F₁(a,b;c;x) and, in the confluent limit x → ∞ appropriately scaled, back to ₁F₁. The classification that matters: a second-order ODE with three regular singular points is hypergeometric; merging two singular points gives the confluent equation; merging all three gives the Coulomb (Whittaker) equation. This hierarchy — hypergeometric ⊃ confluent ⊃ Coulomb — is why atomic physics is unusually rich in named functions: the Coulomb potential sits at the degenerate end of a family, and every perturbation of it (screening, second center, oscillator confinement) moves back up the family to a function with its own name and tabulated properties (Level A; src: [D18-B38, D18-B43]).

Atomic physics needs this mainly as *vocabulary* — most non-Coulomb atomic potentials are handled numerically (§4.5) rather than by named functions — but the hypergeometric family underlies the Coulomb–Sturmian basis and several exactly solvable model potentials used in pedagogical and benchmark calculations. The Coulomb–Sturmian functions, in particular, are a complete set built from Laguerre polynomials times exponentials that diagonalize the Coulomb Hamiltonian *and* form a convenient L² basis for CI expansions — the standard compromise between hydrogenic accuracy at the nucleus and Gaussian integrability in quantum-chemistry codes (Level B; src: [D18-B38, D18-B39]).

**Figure 4.1 (described, not reproduced).** Radial probability densities |rR_{nl}(r)|² for hydrogen n = 2 states, plotted versus r/a₀. The 2s curve shows a single radial node near r ≈ 2a₀ (the n_r = 1 node) and a cusp-like maximum at the origin; the 2p curve shows no radial node (n_r = 0) but vanishes as r² at the origin (the l = 1 centrifugal barrier) and peaks near r ≈ 4–5a₀. A third faint curve shows the hydrogenic 3d state for comparison. The figure annotates the expectation values ⟨r⟩_{2s} = 6a₀ and ⟨r⟩_{2p} = 5a₀ — the non-intuitive ordering that semiclassical intuition (circular vs elliptical orbits) gets wrong and that WKB (§4.4) reproduces only with the Langer correction. This figure would be the canonical illustration that "n" labels energy, not radius, and that l controls penetration of the core.

## 4.4 Atomic units, scaling, and semiclassical methods

### 4.4.1 Atomic units and the hydrogenic scaling laws

Atomic physics has its own natural unit system, **atomic units (a.u.)**, defined by setting

ħ = m_e = e = 4πε₀ = 1.

In these units length is measured in bohr radii a₀ = 4πε₀ħ²/(m_e e²) = 5.29177210903 × 10⁻¹¹ m; energy in hartrees E_h = m_e e⁴/((4πε₀)²ħ²) = 4.3597447222071 × 10⁻¹⁸ J = 27.211386245988 eV; velocity in units of αc ≈ 2.18769126364 × 10⁶ m/s; and time in ħ/E_h ≈ 2.4188843265864 × 10⁻¹⁷ s (Level A; src: [D18-B46]). The system is not merely a convenience: in atomic units the hydrogenic Hamiltonian is

H = −½∇² − Z/r,

with eigenvalues E_n = −Z²/(2n²) — the entire spectrum of every hydrogenic ion, in *one line*. The scaling laws that follow are among the most-used results in the discipline:

- Energies scale as Z²: E_n(Z) = −Z²·(E_h/2)/n² = −Z²·13.6057 eV/n² (reduced-mass corrected).
- Lengths scale as 1/Z: ⟨r⟩ ∝ n²a₀/Z.
- Velocities scale as Zαc: relativistic corrections scale as (Zα)² relative to binding.
- The fine-structure parameter is α = e²/(4πε₀ħc) ≈ 1/137.036; the Lamb shift and g−2 scale as powers of α beyond the Dirac level.

The consequence is the **iso-electronic sequence**: He⁺, Li²⁺, … share hydrogenic structure with Z² scaling until screening breaks it for the outer electron. Hydrogenic uranium (Z = 92, one electron) has a 1s binding of ≈ 132 keV — relativistic, strong-field QED territory (Level A scaling; the application → Part 10/§12).

The relativistic corrections fit the same scaling scheme and explain the fine-structure hierarchy of §1.1. For a hydrogenic ion the Dirac fine-structure splitting scales as (Zα)⁴mc²/n³ — i.e., as α² times the binding energy times an extra Z² — while the Lamb shift and higher QED terms scale as additional powers of α (and Z⁴ for the leading self-energy). This is why hydrogen and He⁺ remain the precision testbeds: at low Z the QED corrections are small enough to compute to many digits and large enough to measure; at high Z they grow until perturbation theory in αZ breaks down and nonperturbative strong-field methods are required (Level B; src: [D18-B33, D18-B21]). The atomic units also expose a useful velocity diagnostic: the characteristic electron velocity in level n is ~Zαc/n, so the nonrelativistic approximation is controlled by Zα/n — for neutral atoms the valence electrons satisfy Z_effα/n ≪ 1 comfortably, while 1s electrons in heavy atoms do not.

**Worked Example B — atomic units in action: the hydrogen ground-state energy from CODATA constants.** Given the 2022 CODATA values m_e = 9.1093837015 × 10⁻³¹ kg, e = 1.602176634 × 10⁻¹⁹ C (exact), ħ = 1.054571817 × 10⁻³⁴ J·s, ε₀ = 8.8541878128 × 10⁻¹² F/m, compute a₀ and E_h, then the hydrogen 1s energy.

Step 1 — bohr radius: a₀ = 4πε₀ħ²/(m_e e²) = (4π)(8.8541878128e−12)(1.054571817e−34)² / [(9.1093837e−31)(1.602176634e−19)²] = 5.29177 × 10⁻¹¹ m = 0.0529177 nm. Units check: numerator F/m · J²s² = (C²/(N·m²))·(kg²m⁴/s²) = C²kg²m²/(N s²)·…; simpler — the standard SI combination 4πε₀ħ²/(m_e e²) has dimensions of length by construction of the Coulomb problem (verified in D04 dimensional analysis). Numeric: 5.291772 × 10⁻¹¹ m (Level A; src: [D18-B46]).

Step 2 — hartree: E_h = ħ²/(m_e a₀²) = (1.054571817e−34)²/[(9.1093837e−31)(5.291772e−11)²] = 4.3597447 × 10⁻¹⁸ J. Conversion check: divide by e = 1.602176634e−19 J/eV gives 27.211386 eV (Level A; src: [D18-B46]).

Step 3 — hydrogen 1s: E_1 = −E_h/2 = −2.1798724 × 10⁻¹⁸ J = −13.605693 eV. This is the *Rydberg energy* R_∞hc — indeed hcR_∞ = E_h/2 gives R_∞ = E_h/(2hc) = 10,973,731.57 m⁻¹ (m⁻¹ units: E_h/(hc) has units of inverse length since hcE has units of energy×length/… verified: E_h = 27.2114 eV, hc = 1.98644586 × 10⁻¹⁶ J·cm → E_h/(hc) = 2.1947 × 10⁷ cm⁻¹ = 2 × R_∞). The factor of 2 is the spin-free nonrelativistic hydrogen result: binding = Hartree/2n². (Level A; src: [D18-B46].) Cross-check against §2.B.1's R_H = 109677.58 cm⁻¹: the infinite-mass value R_∞ = 109737.32 cm⁻¹ differs by exactly the reduced-mass factor 1/(1 + m_e/m_p) — consistent.

### 4.4.2 Semiclassical methods: WKB and the quantum defect

For large quantum numbers the de Broglie wavelength is short compared with the scale of potential variation, and the Wentzel–Kramers–Brillouin (WKB) approximation applies. For a radial problem with effective potential V_eff(r) = V(r) + ħ²l(l+1)/(2μr²), bound states satisfy the Bohr–Sommerfeld quantization

∫_{r₁}^{r₂} sqrt{2μ[E − V_eff(r)]} dr = (n_r + ½)πħ,   n_r = 0,1,2,…,

the ½ being the Maslov index of two turning points (Level A; src: [D18-B34, D18-B38]). Two refinements matter for atoms:

- **The Langer correction.** Replacing l(l+1) by (l+½)² in V_eff makes the WKB quantization exact for the Coulomb problem — without it, the l = 0 states are wrong. This correction is the rigorous statement of "angular momentum keeps the electron away from the origin" and is essential for Rydberg states of non-hydrogenic atoms (Level A; src: [D18-B34]).
- **The quantum defect.** For a non-hydrogenic atom, the Rydberg electron sees a Coulomb tail −Z_eff e²/(4πε₀r) outside a non-Coulomb core. WKB applied to the outer region gives energies

E_{n,l} = −R_M/(n − μ_l)²,   μ_l = μ_l(n) slowly varying,

the **quantum defect** μ_l (defined in §3.4.3) absorbing all core-penetration effects into a shift of the effective principal quantum number n* = n − μ_l. For alkali atoms μ_s ≈ 1–4, μ_p ≈ 0.9–2.9, μ_d ≈ 0.15–0.3 — small for high l because the centrifugal barrier keeps the electron out of the core (Level A; src: [D18-B34]). The quantum-defect formula is simultaneously a numerical fitting device and the entry point to **quantum defect theory** (Part 10): it connects bound Rydberg states to scattering phase shifts through the same μ_l, which is why Rydberg spectroscopy measures electron–atom scattering lengths (Level B; src: [D18-B34]).

WKB's failure modes are equally instructive: it fails near classical turning points (handled by connection formulas to Airy functions), near the origin (Langer), and for wavefunctions rather than energies. It is an *energy-level* tool, not a *wavefunction* tool — though the wavefunction can be reconstructed by integrating the local momentum.

The Coulomb case is the calibration test that validates the whole scheme: applying Bohr–Sommerfeld quantization to V(r) = −Ze²/(4πε₀r) with the Langer correction returns *exactly* E_n = −Z²Eh/(2n²) — not approximately, but identically, because the Coulomb problem's action integral is exactly linear in n_r. This is why the WKB/quantum-defect language is the standard description of Rydberg atoms: the non-Coulomb core changes only the *boundary condition* at small r (encoded in μ_l), while the outer Coulomb region remains exactly solvable, so the spectrum retains its 1/(n−μ_l)² form with corrections that vanish as n⁻³ or faster (Level A; src: [D18-B34]). The same structure underlies multichannel quantum defect theory (Part 10), where several series (s, p, d, … channels) share one underlying short-range K-matrix.

## 4.5 Numerical methods for atomic structure (preview → D42)

When no closed form exists, atomic structure is computed. The hierarchy of methods, in increasing sophistication, is:

1. **Variational basis-set methods.** The Rayleigh–Ritz principle: for any trial function, ⟨H⟩ ≥ E₀. Expanding the wavefunction in a finite basis {|χ_i⟩} (hydrogenic orbitals, Slater-type orbitals e^{−ζr}Y_l^m, or Gaussian-type orbitals) converts the eigenvalue problem into a finite matrix diagonalization H_{ij} = ⟨χ_i|H|χ_j⟩. The method is systematically improvable — enlarge the basis — but the matrix dimension grows combinatorially with electron number, which is the fundamental obstruction to full configuration interaction (Level A; src: [D18-B38, D18-B39]).
2. **Self-consistent field.** The Hartree–Fock equations of §2.B.5 are the variational problem restricted to a single Slater determinant; they produce the orbitals and total energy of the independent-particle approximation, with the residual correlation error quantified by Møller–Plesset perturbation theory (MP2, MP3, …) or by CI on top (Level A; src: [D18-B38, D18-B39]).
3. **Configuration interaction and coupled cluster.** CI diagonalizes H in a truncated space of determinants (all singles and doubles, CISD, is the standard truncation); coupled-cluster theory exponentiates the cluster operator e^T and achieves size-consistency — the property CI lacks — making CCSD(T) the "gold standard" of quantum chemistry and increasingly of precision atomic structure (Level B; src: [D18-B39]). Explicitly correlated methods (Hylleraas-type for two-electron atoms) handle the electron–electron cusp that basis expansions converge slowly on — helium energy to ~10⁻¹⁰ relative accuracy is the benchmark (Level B; src: [D18-B33, D18-B39]).
4. **Numerical integration.** For model potentials or one-dimensional radial problems, direct Numerov/finite-difference integration of the radial equation is exact to machine precision and underlies both benchmark calculations and Rydberg-atom structure codes (Level A; src: [D18-B34]).

The organizing principle: *choose the method whose approximation error is smaller than the physics you need*. Hartree–Fock gives ~1% of correlation energy; MP2 recovers ~95% for closed shells; CCSD(T) reaches spectroscopic accuracy (~cm⁻¹) for light atoms; full CI is possible only for ≤ ~10 electrons. Precision spectroscopy of many-electron atoms (§12) pushes against exactly this frontier (Level B; src: [D18-B39, D18-B44]).

Two practical points deserve note because they recur in the literature. First, **basis-set choice controls convergence**: hydrogenic/Slater-type orbitals have the correct cusp at the nucleus and the correct asymptotic decay, while Gaussian-type orbitals — ubiquitous in quantum chemistry because all their integrals are analytic — converge more slowly for atomic properties and require large exponents to mimic the cusp; modern "correlation-consistent" basis sets systematically approach the complete-basis-set limit and the residual error is extrapolated, not assumed (Level B; src: [D18-B38, D18-B39]). Second, **symmetry is exploited, not assumed**: the many-electron Hamiltonian commutes with total J, parity, and (in LS coupling) L and S, so the CI space is block-diagonalized by term symmetry before diagonalization — reducing the matrix dimension by orders of magnitude and enforcing exact term degeneracies that truncated CI would otherwise break (Level A; src: [D18-B38]).

## 4.6 Green's functions and effective-range theory

### 4.6.1 The Lippmann–Schwinger equation and the Coulomb problem

Scattering is most naturally formulated through the **Green's function** — the resolvent of the Hamiltonian, G(E) = (E − H)⁻¹, which maps a source distribution to the field it produces. The free Green's function

G_0⁺(E) = 1/(E − H_0 + iε)

generates the outgoing-wave boundary condition (the +iε prescription pushes the pole below the real axis, selecting only the retarded solution), and the full scattering solution satisfies the Lippmann–Schwinger integral equation

|ψ⁺⟩ = |φ⟩ + G_0⁺(E) V |ψ⁺⟩,

whose solution expanded in partial waves gives the phase shifts δ_l and hence all cross sections (Level A; src: [D18-B32]). Iterating the equation generates the Born series — the perturbative expansion in powers of V — whose first term is the Born approximation of §4.3.2 and whose failure at low energy signals the need for resummation (R-matrix, K-matrix, or direct integration). For atomic collisions the complication is the Coulomb tail: V ~ −Z_eff e²/r never falls faster than 1/r, so the usual short-range Green's-function machinery fails — the asymptotic states are Coulomb functions (§4.3.2), not plane waves, and the Coulomb Green's function has a known closed form but a singular structure that makes perturbation theory in it delicate (Level B; src: [D18-B32]). Practical atomic scattering therefore works in one of two regimes: (i) neutral-atom collisions at energies where the potential is effectively short-ranged (screened by the atomic electrons — the regime of §7.4), or (ii) Coulomb problems handled with Coulomb-distorted waves throughout.

The scattering amplitude in each partial wave follows from the standing-wave solution: f_l(θ) = (2l+1)/(2ik) (e^{2iδ_l} − 1) P_l(cos θ), and the optical theorem Im f(0) = kσ_tot/4π links the forward amplitude to the total cross section — a Level-A unitarity relation that any atomic scattering code must satisfy. For identical-particle or spin-resolved collisions the amplitudes combine coherently, which is why electron–hydrogen scattering shows exchange oscillations at backward angles that no classical trajectory model reproduces (Level A; src: [D18-B32]).

### 4.6.2 Effective-range theory

At low collision energy only the s-wave (l = 0) contributes, and the scattering amplitude is characterized by a single number — the **scattering length** a_s — through the **effective-range expansion**

k cot δ_0(k) = −1/a_s − ½ r_e k² + O(k⁴),

with r_e the effective range (Level A; src: [D18-B32]). The expansion is model-independent: any short-range potential that reproduces the measured δ_0(k) at low k has the same a_s and r_e. Its atomic applications are direct: electron–atom scattering lengths determine Rydberg quantum defects (§4.4.2); atom–atom scattering lengths determine Bose–Einstein condensation (cross-ref D29); and the Ramsauer–Townsend minimum in electron–rare-gas scattering — a deep minimum in the momentum-transfer cross section near ~1 eV — is the experimental signature of δ_0 passing through π, i.e., the potential supporting a bound state just below threshold (Level B; src: [D18-B32, D18-B34]). Levinson's theorem connects the zero-energy phase shift to the number of bound states, closing the loop between scattering and structure: *the same potential that binds the atom determines how it scatters* (Level A).

## 4.7 Statistical tools: Boltzmann, Saha, and line intensities

Atomic spectra observed in plasmas, flames, and stellar atmospheres are not just lists of transition frequencies — their *intensities* are governed by the populations of the levels involved. The statistical machinery, developed in D07 and applied here at the atomic level:

- **Boltzmann distribution.** In local thermodynamic equilibrium (LTE), the population of level i relative to level j is

N_i/N_j = (g_i/g_j) exp[−(E_i − E_j)/k_B T],

with g_i the total statistical weight (2J_i+1 for fine-structure levels, times nuclear (2F+1) factors for hyperfine). Line intensity therefore measures *both* the transition probability (Einstein A, oscillator strength of §3.3.2) *and* the Boltzmann factor — the reason "Boltzmann plots" (ln(I·λ/gA) vs E_upper) extract temperatures from relative line intensities (Level A; src: [D18-B31, D18-B36]).
- **Saha equation.** For ionization equilibrium between stage i and i+1,

n_{i+1} n_e / n_i = (2π m_e k_B T/h²)^{3/2} · (2 Z_{i+1}/Z_i) · e^{−I_i/k_B T} · [partition-function ratio],

relating the ionization potential I_i to the ratio of ion to neutral density (Level A; full derivation → D07; atomic data needed → Part 13). The Saha equation is the reason spectral lines from different ionization stages coexist only in narrow temperature windows — each stage "turns on" when k_BT ~ I_i — and is the basis of plasma diagnostics (§7.5, §9.2).
- **Partition functions and LTE validity.** The partition function Z = Σ g_i e^{−E_i/kT} sums over bound levels; for Rydberg atoms the sum diverges without a cutoff (the continuum merges), a subtlety handled by the Saha/Boltzmann joint treatment. LTE requires collisions to dominate radiative decay — valid in dense plasmas and stellar photospheres, *invalid* in low-density nebulae where every line is effectively a two-level problem (Level B; src: [D18-B31, D18-B36]).

The statistical layer is where atomic *data* becomes atomic *observables*: oscillator strengths and partition functions are computed once (Parts 5–6) and consumed forever by astrophysics (D31–D32), plasma physics (D36), and analytical chemistry (D39). Its precision requirements — ~1% oscillator strengths for quantitative spectroscopy — are a measurable fraction of the correlation-energy problem of §4.5.

One more tool of the same family deserves mention because it underlies every line-intensity calculation: the **curve of growth / equivalent width** formalism. The strength of an absorption line is not proportional to column density indefinitely — once the line center saturates, additional atoms broaden the wings rather than deepen the core. The curve of growth relates the measured equivalent width W_λ to the column density N_l and oscillator strength f through the Voigt profile of §3.3.3, and its three regimes (linear, Doppler-saturated, damping) determine which spectroscopic regime a given observation probes. This is the mathematical bridge between the quantum-mechanical transition probability and the astronomical/analytical observable (Level A; src: [D18-B31, D18-B36]).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        18 — Atomic Physics
CURRENT DOCUMENT ID:   PHYS-D18
CURRENT PART:          4 (complete)
CURRENT CHAPTER:       Part 4 §§4.1–4.7 complete
COMPLETED SECTIONS:    Part 1 (§§1.1–1.6); Part 2 §2.A.1–2.A.4, §2.B.1–2.B.10;
                       Part 3 §3.1–3.6; Part 4 §4.1, §4.2.1–4.2.3, §4.3.1–4.3.3,
                       §4.4.1–4.4.2, §4.5, §4.6.1–4.6.2, §4.7
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 5–15 (see TOC_AND_ALLOCATION)
APPROXIMATE WORD COUNT: 6,972 this installment (wc -w); cumulative 21,048 of 75,000 target (~28.1%)
SOURCES CONSULTED:     [D18-B31]–[D18-B39], [D18-B42]–[D18-B43], [D18-B46]–[D18-B47],
                       [D18-B34] (Rydberg/quantum defects), [D18-B32] (scattering),
                       [D18-B33] (two-electron benchmark), [D18-B36] (spectroscopic data
                       conventions); CODATA 2022 constants
EQUATIONS DOCUMENTED:  angular-momentum eigenvalue equations L²Y = ħ²l(l+1)Y, L_zY = ħmY;
                       spherical-harmonic normalization and orthonormality; CG expansion
                       and triangular/m-conservation conditions; Wigner 3j definition and
                       6j recoupling formula; Wigner–Eckart theorem (Edmonds convention);
                       Legendre equation and associated Legendre functions; Whittaker
                       equation and ₁F₁ truncation condition a = −n_r; hydrogenic E_n and
                       R_nl(r) with Laguerre polynomials; Coulomb functions F_l, G_l,
                       Sommerfeld parameter η, Coulomb phase shift σ_l; partial-wave
                       expansion; Gauss hypergeometric equation; atomic-unit definitions
                       (ħ=m_e=e=4πε₀=1; a₀, E_h, αc, ħ/E_h); hydrogenic scaling laws
                       E ∝ Z², r ∝ 1/Z, v ∝ Zαc; WKB/Bohr–Sommerfeld quantization with
                       Maslov index and Langer correction; quantum-defect formula
                       E = −R_M/(n−μ_l)²; Rayleigh–Ritz variational principle; HF/MP2/CI/
                       CC hierarchy (qualitative); Lippmann–Schwinger equation;
                       effective-range expansion k cot δ_0 = −1/a_s − ½r_e k²;
                       Levinson's theorem (statement); Boltzmann distribution; Saha
                       equation (form); partition functions; Boltzmann plots
IMPORTANT CONCEPTS ESTABLISHED: review-tool inventory for atomic physics; spherical
                       harmonics and Legendre family; Clebsch–Gordan coefficients;
                       Wigner 3j/6j symbols; Wigner–Eckart theorem and reduced matrix
                       elements; irreducible tensor operators; selection rules as 3j
                       selection rules; line strengths via reduced matrix elements;
                       reduced-matrix-element convention dependence (Edmonds vs
                       Varshalovich vs Cowan/Sobelman); confluent hypergeometric
                       truncation as origin of n; Whittaker functions; Coulomb
                       functions and Coulomb phase shift; partial-wave/Bessel formalism;
                       hypergeometric classification; atomic units and hydrogenic
                       Z²-scaling; iso-electronic sequences; WKB quantization, Maslov
                       index, Langer correction; quantum defects and quantum-defect
                       theory link to scattering; numerical-method hierarchy
                       (basis sets → SCF → MP → CI → CC → explicitly correlated);
                       Green's functions and the Coulomb-tail problem; effective-range
                       theory and Ramsauer–Townsend minimum; Boltzmann/Saha statistics
                       and LTE validity; oscillator strengths as data products
WORKED EXAMPLES:      A — two-spin-½ Clebsch–Gordan coefficients (triplet/singlet);
                       B — atomic-unit calculation of a₀, E_h, and hydrogen 1s energy
                       from CODATA constants with unit checks
FIGURES DESCRIBED:     Figure 4.1 — hydrogenic radial probability densities |rR_nl|²
                       for n=2 (2s vs 2p nodes, ⟨r⟩ values); Figure captions inline
CROSS-REFERENCES CREATED: D03 (Green's functions/special functions depth), D07
                       (statistical mechanics), D19 (two-center/hypergeometric),
                       D20 (operator formalism), D29 (BEC scattering lengths),
                       D31–D32 (astrophysical data needs), D36 (plasma diagnostics),
                       D42 (computational methods), D44 (precision measurement)
UNRESOLVED RESEARCH QUESTIONS: proton-radius puzzle (Level D); muon g−2 tension
                       (Level D); nuclear clocks; antihydrogen spectroscopy;
                       precision tests of α variation
KNOWN ERRORS REQUIRING REVIEW: BIBLIOGRAPHY.md created in Inst-01; all 55 entries
                       asserted real — Part 15 should re-verify DOIs/ISBNs.
                       Balmer 1885 primary venue cited as [D18-B07] (Wiener
                       Berichte per bibliography; original read at Basel —
                       flag for Part 15 verification). Ritz 1908 covered via
                       [D18-B29]/[D18-B51] (no dedicated key).
EXACT NEXT GENERATION TASK: Write PHYS-D18-Inst-04.md — Part 5 Fundamental Laws,
                       Principles & Equations (§§5.1–5.12): Schrödinger equation →
                       hydrogenic spectrum; Rydberg formula and series; Bohr–Sommerfeld
                       (historical) and correspondence principle; Dirac hydrogen
                       fine-structure formula; Lamb shift and hyperfine splitting
                       formulas (Fermi contact, dipole, quadrupole); selection rules;
                       Einstein A/B coefficients and oscillator-strength sum rules;
                       Zeeman and Stark splitting formulas; isotope-shift formulas;
                       Saha equation and Boltzmann distribution; collisional
                       cross-section/rate-coefficient definitions and detailed
                       balance; final equation catalog with symbols/units/validity.
```
