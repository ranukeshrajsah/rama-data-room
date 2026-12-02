---
title: "PHYSICS DOMAIN 23 — NUCLEAR PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D23-nuclear-physics/installments/PHYS-D23-Inst-04.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D23
department: "V — Quantum and Fundamental Physics"
domain_number: 23
domain_title: Nuclear Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "(updated in continuity record at end of file)"
completion_status: "IN PROGRESS — Installment 4 of 10 planned (see continuity record)"
academic_level: "Graduate/research monograph; prerequisites stated per section"
prerequisite_knowledge: "Quantum mechanics (Hilbert space, angular momentum algebra, perturbation theory), linear algebra (eigenvalue problems, sparse matrices), basic group theory; Parts 1–3 of this treatise"
related_domains: "PHYS-D03, PHYS-D18, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D26, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D45"
---
# PHYSICS DOMAIN 23 — NUCLEAR PHYSICS

```
DOCUMENT ID:            PHYS-D23
DEPARTMENT:             V — Quantum and Fundamental Physics
DOMAIN NUMBER:          23
DOMAIN TITLE:           Nuclear Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      (updated in continuity record at end of file)
COMPLETION STATUS:      IN PROGRESS — Installment 4 of 10 planned (see continuity record)
ACADEMIC LEVEL:         Graduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Quantum mechanics (Hilbert space, angular momentum algebra, perturbation theory), linear algebra (eigenvalue problems, sparse matrices), basic group theory; Parts 1–3 of this treatise
PRIMARY SUBJECTS:       Mathematical foundations of nuclear physics — Hilbert-space and second-quantization formalism, angular-momentum algebra, group theory, nuclear Hamiltonian and effective interactions, shell-model and collective-model mathematics, reaction-theory formalism
RELATED DOMAINS:        PHYS-D03, PHYS-D18, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D26, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D45
MATHEMATICAL REQUIREMENTS: Hilbert spaces and Fock space; Clebsch–Gordan, 3j/6j symbols; Wigner–Eckart theorem; SU(2)/SU(3) group theory; Hartree–Fock/HFB; BCS/Bogoliubov; Nilsson model; Strutinsky method; Bohr–Mottelson collective coordinates; cranking and angular-momentum projection; S-matrix and partial-wave formalism; Hauser–Feshbach; DWBA/ADWA; WKB barrier penetration
EXPERIMENTAL REQUIREMENTS: None assumed; measurement methods documented in Part 8
PRIMARY SOURCES:        Mayer 1948–49; Jensen–Haxel–Suess–Jensen 1949; Nilsson 1955; Bohr–Mottelson 1953–55; Strutinsky 1967–68; Hauser–Feshbach 1952; Feshbach–Porter–Thomas 1957; Hill–Wheeler 1953
SECONDARY SOURCES:      Krane; Wong; Heyde; Bohr–Mottelson; Ring–Schuck; Preston–Bhaduri; Satchler; Vandenbosch–Huizenga; Blatt–Weisskopf; Caurier et al.; Bender–Heenen–Reinhard; Epelbaum et al.; Fröbrich–Lipperheide; Hodgson
KNOWN LIMITATIONS:      Installments 5–10 pending; Parts 4–15 incomplete; Part 4 coverage split after §4.4 — §§4.5–4.7 (decay-theory, data/evaluation, and numerical-methods mathematics) deferred to Inst-05 per the declared split contingency (see continuity record)
NEXT INSTALLMENT:       PHYS-D23-Inst-05.md (Part 4 §§4.5–4.7 remainder, then Part 5 §§5.1–5.3)
```

**Installment:** 04 · **Parts covered:** Part 4 §§4.1–4.4 (Mathematical Foundations: toolkit, Hamiltonian structure, shell-model and collective-model mathematics, reaction-theory mathematics) · **Evidence classification:** Level A–E tags applied inline with source keys [D23-Bnn] per `plan/BIBLIOGRAPHY.md`.

---

# PART 4 — MATHEMATICAL FOUNDATIONS

## Installment 4: §§4.1–4.4 — The mathematical machinery of nuclear structure and reactions

*(Parts 3 established *what* the objects of nuclear physics are; Part 4 establishes *how* they are computed. This installment develops the mathematical formalism — Hilbert-space and second-quantization tools, angular-momentum algebra, group theory, the structure of the nuclear Hamiltonian, the mathematics of shell and collective models, and the formalism of reaction theory — at the level needed to read the research literature. The decay-theory, data-evaluation, and numerical-methods mathematics (§§4.5–4.7) completes Part 4 in Installment 5. The general mathematical foundations referenced throughout are developed in PHYS-D03; only the nuclear-specific applications are treated here.)*

## 4.1 Mathematical toolkit recap

### 4.1.1 Hilbert spaces, Fock space, and second quantization

An *A*-nucleon nucleus is a quantum system whose state lives in the *A*-fold tensor product of single-nucleon Hilbert spaces, antisymmetrized because nucleons are fermions:

$$\mathcal{H}_A = \mathcal{H}_1 \otimes \mathcal{H}_1 \otimes \cdots \otimes \mathcal{H}_1 \Big|_{\text{antisym}}, \qquad \Psi(1,2,\ldots,A) = -\Psi(2,1,\ldots,A).$$

The dimension of this space is astronomically large — for medium-mass nuclei the number of Slater determinants in even a modest valence space exceeds 10¹⁰ (§4.3.1) — so the first task of nuclear theory is to find a tractable basis and a controlled truncation. The **Fock space** formalism is the tool that makes this systematic (Level B; foundations in PHYS-D03, applied treatment in [D23-B79]; [D23-B80]).

In Fock space one introduces creation and annihilation operators *c*†_α, *c*_α for each single-particle orbital α = (*n*, *l*, *j*, *m*_j, τ) — including the isospin label τ = p, n, which doubles the orbital count. They obey the canonical anticommutation relations

$$\{c_\alpha, c_\dagger_\beta\} = \delta_{\alpha\beta}, \qquad \{c_\alpha, c_\beta\} = 0,$$

which encode the Pauli exclusion principle algebraically: *c*²_α = 0 forbids double occupancy. The vacuum |0⟩ is annihilated by all *c*_α; a Slater determinant is |Φ⟩ = ∏_{i∈occ} *c*†_i |0⟩. The great computational advantage is that *any* one- or two-body operator becomes a sum over orbitals with matrix elements that are evaluated once:

$$\hat{O}_1 = \sum_{\alpha\beta} t_{\alpha\beta}\, c^\dagger_\alpha c_\beta, \qquad \hat{O}_2 = \frac{1}{2}\sum_{\alpha\beta\gamma\delta} \bar{v}_{\alpha\beta\gamma\delta}\, c^\dagger_\alpha c^\dagger_\beta c_\delta c_\gamma,$$

where *t*_{αβ} are single-particle matrix elements and *v̄*_{αβγδ} are **antisymmetrized** two-body matrix elements. Matrix elements between determinants are then computed by Wick's theorem as contractions of these operator sums — no explicit *A*-body wavefunction is ever written down (Level B; src: [D23-B79]; [D23-B80]; [D23-B58]). The price is that particle number is no longer manifest — it is carried by the number operator *N̂* = Σ_α *c*†_α *c*_α, which commutes with the Hamiltonian only if it contains no pairing (particle-nonconserving) terms.

This framework is the common language of essentially every modern nuclear-structure calculation: shell-model codes (§4.3.1), Hartree–Fock and HFB solvers (§4.2.3), and coupled-cluster or *ab initio* methods (§4.2.1). Its foundations — quantized fields and the connection to quantum field theory — are treated in PHYS-D03 and PHYS-D21.

### 4.1.2 Angular momentum algebra: Clebsch–Gordan, 3j/6j symbols, and the Wigner–Eckart theorem

Angular momentum is the organizing symmetry of nuclear physics: every nuclear state carries total angular momentum *J* and parity π, and virtually every observable is a tensor operator acting on *J*. The algebra is standard quantum mechanics (PHYS-D20) but its nuclear applications are unusually intensive, because *J* couples three distinct sources — orbital *L*, nucleon spin *S*, and for deformed systems the collective rotation *R* — and because transition matrix elements are the raw material of spectroscopy.

Coupling two angular momenta *j*₁ and *j*₂ gives *J* ranging |*j*₁−*j*₂| to *j*₁+*j*₂ in integer steps, with coupled states

$$|j_1 j_2; J M\rangle = \sum_{m_1 m_2} \langle j_1 m_1\, j_2 m_2 | J M\rangle\, |j_1 m_1\rangle |j_2 m_2\rangle,$$

where the **Clebsch–Gordan coefficients** ⟨*j*₁*m*₁ *j*₂*m*₂|*J**M*⟩ are real, normalized, and vanish unless *m*₁ + *m*₂ = *M* (Level A; standard angular-momentum theory; nuclear application in [D23-B80]; [D23-B79]). In nuclear structure the fundamental coupling is *l* ⊗ *s* = ½ → *j* = *l* ± ½, which produces the spin–orbit doublets of §3.3.2; heavier couplings (*j*₁ ⊗ *j*₂ → *J* for two valence nucleons, or *L* ⊗ *S* for collective rotation-plus-vibration states) are built from nested Clebsch–Gordan series.

For recoupling problems — moving a particle between shells, computing fractional parentage, or evaluating three-body matrix elements — the algebra is more efficiently carried by the **Wigner 3j symbols**

$$(j_1\, j_2\, j_3;\; m_1\, m_2\, m_3) = \frac{(-1)^{j_1-j_2-m_3}}{\sqrt{2j_3+1}}\langle j_1 m_1\, j_2 m_2 | j_3\, -m_3\rangle,$$

which are manifestly antisymmetric under column permutations, and the **Racah 6j symbols**, which describe recoupling of three angular momenta, ( *j*₁*j*₂)*J*₁₂, *j*₃ → *J* vs *j*₁, (*j*₂*j*₃)*J*₂₃, *J* (Level A; src: [D23-B80]). Nuclear matrix elements — spectroscopic factors, β-decay matrix elements, two-nucleon transfer amplitudes — are almost universally expressed in these symbols precisely because they make selection rules and recoupling symmetries manifest.

The workhorse result is the **Wigner–Eckart theorem**. For a spherical tensor operator *T*^(*k*)_q of rank *k*, the matrix element between angular-momentum eigenstates factorizes:

$$\langle \alpha' j' m' | T^{(k)}_q | \alpha j m\rangle = (-1)^{j'-m'}\begin{pmatrix} j' & k & j \\ -m' & q & m \end{pmatrix} \langle \alpha' j' || T^{(k)} || \alpha j\rangle,$$

where the 3j symbol contains all the *m*-dependence (angular geometry) and the **reduced matrix element** ⟨α′*j*′||*T*^(*k*)||α*j*⟩ contains all the nuclear-structure physics (Level A; src: [D23-B80]; [D23-B79]). The theorem yields the selection rules Δ*j* = 0, ±1, …, ±*k* (not 0↔0 for *k* = 0), Δ*m* = *q*, and — combined with parity conservation of the strong and electromagnetic interactions — the familiar *EL*/*ML* transition classifications. Transition probabilities are conventionally expressed through **reduced transition probabilities** *B*(*EL*) and *B*(*ML*), defined by

$$B(EL; i\to f) = \frac{1}{2I_i+1}\left|\langle f || \mathcal{M}(EL) || i\rangle\right|^2,$$

which are scalar quantities — independent of *M* — and therefore directly comparable between theory and experiment. Weisskopf's single-particle estimates (§5.5.3; [D23-B82]) provide the benchmark scale: a strong collective E2 transition can exceed the single-particle estimate by two orders of magnitude, while a weak single-particle transition sits near it.

**Worked example — Clebsch–Gordan coefficients for the spin–orbit doublet of a d orbital.** (Level A; standard angular-momentum algebra; coefficients verified against tabulated values in [D23-B80]; [D23-B86].)

*Given:* a nucleon in an *l* = 2 (d) orbital with spin *s* = ½ couples to total *j*. For the stretched state *j* = *l* + ½ = 5/2, *m*_j = 3/2, find the Clebsch–Gordan decomposition into |*m*_l, *m*_s⟩ product states.

*Solution:* The general result for coupling *l* with *s* = ½ to *j* = *l* + ½ is

$$|j=l+\tfrac12,\, m_j\rangle = \sqrt{\frac{l+m_j+\tfrac12}{2l+1}}\,|m_l = m_j-\tfrac12\rangle|\uparrow\rangle + \sqrt{\frac{l-m_j+\tfrac12}{2l+1}}\,|m_l = m_j+\tfrac12\rangle|\downarrow\rangle.$$

For *l* = 2, *m*_j = 3/2:

$$\left|\tfrac52,\tfrac32\right\rangle = \sqrt{\tfrac{2+\tfrac32+\tfrac12}{5}}\,|1,\uparrow\rangle + \sqrt{\tfrac{2-\tfrac32+\tfrac12}{5}}\,|2,\downarrow\rangle = \sqrt{\tfrac45}\,|m_l{=}1,\uparrow\rangle + \sqrt{\tfrac15}\,|m_l{=}2,\downarrow\rangle.$$

*Check:* The coefficients are real, non-negative (Condon–Shortley phase convention), and normalized: (4/5) + (1/5) = 1 — the state is a unit vector in the two-dimensional product space. Orthogonality with the *j* = *l* − ½ = 3/2 partner, which for the same *m*_j = 3/2 is √(1/5)|1,↑⟩ − √(4/5)|2,↓⟩ (up to phase convention), gives (4/5)(1/5) − (1/5)(4/5)·(sign) = 0. *Unit check:* Clebsch–Gordan coefficients are dimensionless probabilities-amplitude weights; the sum of squares over the product basis equals 1, as required. *Physical reading:* the stretched *j* = 5/2 state is dominated (80%) by the orbital aligned with spin (|*m*_l| = 1, spin up) but contains a 20% admixture of the spin-flipped configuration — the admixture is what makes ⟨**l**·**s**⟩ nonzero and is the microscopic origin of the spin–orbit splitting of §3.3.2.

### 4.1.3 Group theory: SU(2), SU(3), seniority, and point groups

Group theory enters nuclear physics at three levels of increasing abstraction.

**SU(2) — angular momentum and isospin.** The rotation group of spin-½ (and, by extension, the angular-momentum algebra of §4.1.2) is SU(2); its irreducible representations are labeled by *j* and have dimension 2*j*+1. Isospin is an independent SU(2) acting on proton/neutron labels (§3.3.5; [D23-B15]; [D23-B16]). Because the nuclear Hamiltonian is approximately invariant under separate spatial rotations and isospin rotations, states are labeled |*α*, *J* *M*, *T* *T*_z⟩, and Wigner–Eckart applies separately to each SU(2). Isospin breaking by the Coulomb interaction means only *T*_z (equivalently *N*−*Z*) remains an exact label; the *T* multiplets of §3.3.5 are the approximately degenerate irreps.

**SU(3) — the Elliott model.** For light nuclei in a single major shell (the sd shell is the classic case), the nuclear Hamiltonian is approximately invariant under the *U*(3) ⊃ SU(3) algebra of quadrupole deformations; Elliott's SU(3) model (1958) showed that rotational bands and *K*-band structure in sd-shell nuclei emerge directly from SU(3) irreps, with the quadrupole operator *Q* as the algebra's primary tensor (Level B; src: [D23-B79]; [D23-B80]). The model is historically important as the first microscopic explanation of deformation — decades before the Nilsson diagram (§4.3.3) — and it remains the symmetry organizing light sd-shell spectroscopy and the foundations of algebraic models (IBM-type approaches, beyond the present scope). Its limitations — single-shell restriction, poor quantitative energies — are precisely why it was superseded by the deformed shell model for heavy nuclei (Level B; src: [D23-B85]).

**Seniority as a dynamical symmetry.** In a single *j*-shell with a pure pairing force, the seniority quantum number *v* (§3.3.3) is conserved and states organize into seniority multiplets; the associated algebra is the quasispin SU(2) (or Sp(2*j*+1) in the generalized pairing case), under which the pair-creation operator *S*† plays the role of a ladder operator (Level B; src: [D23-B79]; [D23-B80]). The seniority scheme is the group-theoretic expression of why pairing dominates the spectroscopy of semi-magic nuclei, and its breaking by realistic interactions (which include non-pairing multipoles) is measured by seniority-violating observables.

**Point groups for deformed nuclei.** A permanently deformed nucleus lacks full rotational symmetry; its *intrinsic* state is invariant only under the operations of a finite point group. Axially symmetric prolate or oblate shapes have the axial point group *D*2h (eight elements: identity, three C₂ rotations about the principal axes, three mirror planes, and inversion); triaxial nuclei — γ ≠ 0°, 60° — have only *D*2 (four elements: E and the three C₂ rotations, mirrors and inversion being lost). The point-group irreducible representations — usually labeled A, B₁, B₂, B₃ — classify intrinsic configurations and determine which rotational bands can be built on them (the *K* quantum number of §3.3.4 is the projection of *J* on the body axis and is conserved only modulo point-group operations). This classification is essential for interpreting the band structures of transitional and triaxial nuclei (Level B; src: [D23-B83]; [D23-B94]).

## 4.2 Nuclear Hamiltonian structure

### 4.2.1 The bare nuclear Hamiltonian: two-body and three-body forces

The exact nonrelativistic Hamiltonian of an *A*-nucleon nucleus is

$$\hat{H} = \sum_{i=1}^{A}\left(-\frac{\hbar^2}{2m}\nabla_i^2\right) + \sum_{i<j} v_{ij} + \sum_{i<j<k} V_{ijk} + \cdots,$$

where *v*_{ij} is the two-nucleon (NN) interaction, *V*_{ijk} the three-nucleon (3N) force, and the ellipsis denotes four-body and higher terms (Level A; the structure is exact, the truncation is controlled by chiral EFT, below). The NN force itself is determined by nucleon–nucleon scattering and few-body data: it has a strong short-range repulsive core (~0.5 fm), an intermediate-range tensor force dominated by one-pion exchange, and a long-range one-pion-exchange tail with isospin dependence (Level A for the empirical facts; Level B for the theoretical organization; src: [D23-B63]; [D23-B64]; [D23-B80]).

Three-nucleon forces are not optional: the triton binding energy and the saturation properties of nuclear matter cannot be reproduced with NN forces alone. In chiral effective field theory (χEFT) — the systematic expansion of the nuclear force in powers of (*Q*/Λ_χ), where *Q* is the typical momentum scale (~*m*_π) and Λ_χ ≈ 1 GeV is the chiral-symmetry-breaking scale — the nuclear Hamiltonian is organized by a power-counting index ν. Two-nucleon forces enter at leading order (LO, ν = 0, contact + one-pion exchange), next-to-leading order (NLO, ν = 2), and next-to-next-to-leading order (NNLO, ν = 3, two-pion exchange + relativistic corrections). Three-nucleon forces first appear at N2LO (ν = 3): a two-pion-exchange "cubic" term and two shorter-range contact terms, whose strengths are fit to three-nucleon data such as the triton binding energy and nd scattering lengths (Level B; src: [D23-B63]; [D23-B64]). This hierarchy gives controlled theoretical uncertainties — observables computed at successive orders converge, and the truncation error can be estimated — which is the essential difference between χEFT and older purely phenomenological forces (Level B; src: [D23-B63]).

For *ab initio* methods — no-core shell model, coupled cluster, quantum Monte Carlo, lattice EFT — the χEFT Hamiltonian truncated at NNLO or N3LO is now the standard input, and light nuclei up to *A* ≈ 40–100 can be computed essentially exactly (the feasibility frontier depends on method; Level B; src: [D23-B65]; [D23-B66]; [D23-B67]). For heavier systems the full *A*-body problem remains computationally intractable, and the field instead constructs **effective interactions** that act within truncated model spaces (§4.2.2) or effective **energy density functionals** that act on one-body densities (§4.2.3, §4.3.6).

### 4.2.2 Effective interactions: G-matrix, Skyrme, Gogny, M3Y; bare versus effective forces

The bare NN force cannot be used directly in finite-nucleus calculations for two reasons: the hard core produces divergences in perturbation theory, and the many-body problem cannot be solved exactly anyway. Two distinct strategies address this.

**The G-matrix (Brueckner theory).** The first strategy keeps the bare force but resums its short-range correlations. The **G-matrix** is the effective two-body interaction in nuclear matter obtained by solving the Bethe–Goldstone equation — the in-medium Lippmann–Schwinger equation with Pauli blocking of intermediate states:

$$G(\omega) = v + v\,\frac{Q}{\omega - H_0}\,G(\omega),$$

where *Q* projects onto unoccupied intermediate states and *ω* is the starting energy. The G-matrix is finite (the hard core is tamed by summing ladder diagrams) and energy-dependent; it underlies Brueckner–Hartree–Fock calculations of nuclear matter and infinite systems (Level B; src: [D23-B58]; [D23-B63]). Its finite-nucleus descendants are the realistic interactions used in shell-model spaces outside the *ab initio* reach.

**Phenomenological effective forces.** The second strategy abandons the bare force entirely and parameterizes the effective interaction directly. Three families dominate:

- **Skyrme forces** — zero-range contact interactions with momentum-dependent and spin-orbit terms plus a density-dependent two-body (or three-body-equivalent) term. A general Skyrme functional contains ~10–15 parameters fitted to nuclear masses, radii, and giant-resonance energies. Their zero range makes Hartree–Fock equations local and computationally fast, enabling large-scale mass-table calculations (the HFB-21, HFB-24 mass models; §3.1.2) (Level B; src: [D23-B57]; [D23-B58]; [D23-B55]).
- **Gogny forces** — finite-range Gaussian central terms plus a zero-range density-dependent pairing term and a spin-orbit term (~15 parameters). The finite range improves surface properties and makes the pairing channel explicit; they are the standard for beyond-mean-field GCM+QRPA calculations (Level B; src: [D23-B58]; [D23-B94]).
- **M3Y and folding interactions** — the M3Y interaction is a G-matrix-based effective force derived from the Paris NN potential, parameterized as a sum of Yukawa terms; it is used primarily to construct **folding potentials** for nucleus–nucleus scattering by folding the interaction with target and projectile densities (§4.4.2) (Level B; src: [D23-B90]; [D23-B93]).

The **bare-versus-effective** distinction is not cosmetic: an effective interaction's parameters absorb the effects of the truncated space, the neglected many-body correlations, and (for Skyrme/Gogny) the assumption of a Slater-determinant or quasiparticle mean field. They must therefore be refit when the model space or the many-body treatment changes — a Skyrme force fitted to spherical HF is not transferable to GCM calculations without refitting (Level B; src: [D23-B58]).

### 4.2.3 Hartree–Fock and Hartree–Fock–Bogoliubov mathematics

The **Hartree–Fock (HF) approximation** replaces the exact *A*-body state by a single Slater determinant |Φ⟩ and minimizes the energy expectation ⟨Φ|*Ĥ*|Φ⟩ subject to orthonormality. Because the two-body interaction is a two-body operator, ⟨Φ|*Ĥ*|Φ⟩ can be written exactly as a functional of the one-body density matrix ρ(*r*, *r*′):

$$E[\rho] = \sum_i \langle i | t | i\rangle + \frac12\sum_{ij}\left(\langle ij|v|ij\rangle - \langle ij|v|ji\rangle\right),$$

with the direct (Hartree) and exchange (Fock) terms written in coordinate or orbital representation. Minimization yields the **HF equations**

$$h[\rho]\,\varphi_i(\mathbf{r}) = \epsilon_i\,\varphi_i(\mathbf{r}), \qquad h[\rho] = t + \Gamma[\rho],$$

a set of *A* coupled nonlinear eigenvalue equations in which the mean field *h*[ρ] depends on the density generated by the occupied orbitals — hence "self-consistent." Iteration to self-consistency is the HF algorithm; the resulting orbitals are the **canonical orbitals**, and the eigenvalues ε_i are the **single-particle energies** (removal energies in Koopmans' approximation) (Level B; src: [D23-B58]; [D23-B80]). HF violates particle number only in appearance — |Φ⟩ has definite *A* — but it violates other symmetries: it breaks rotational invariance (deformed solutions), time-reversal (blocked odd nuclei), and, most importantly for open-shell nuclei, it cannot describe pairing because a single determinant has no pair correlations.

**Hartree–Fock–Bogoliubov (HFB)** restores pairing by generalizing the variational state to a quasiparticle vacuum |Φ⟩ = ∏_k γ_k|0⟩, where the quasiparticle operators are linear combinations of particle creation and annihilation operators:

$$\gamma_k = \sum_i \left(U_{ik}\, c_i + V_{ik}\, c^\dagger_i\right),$$

with the (*U*, *V*) amplitudes determined self-consistently. The HFB state is a coherent superposition of determinants with different particle numbers — number symmetry is *spontaneously broken* — but it contains the BCS pair correlations of §4.3.2 in a fully self-consistent mean field. The HFB equations are the HF equations generalized to include the anomalous density κ(*r*, *r*′) = ⟨Φ|*c*(*r*′)*c*(*r*)|Φ⟩ alongside ρ. Symmetry restoration — particle-number projection, angular-momentum projection (§4.3.5.2), isospin projection — is then a post-HFB correction, because the broken-symmetry solution is usually a much better starting point than the symmetry-projected one (Level B; src: [D23-B58]; [D23-B57]). Modern nuclear mass tables (HFB-24, Duflo–Zuker-type models) are computed precisely this way, and the resulting binding energies achieve ~0.5–0.7 MeV rms accuracy across the chart — remarkable for a mean-field theory, achieved by absorbing residual correlations into the functional (Level B; src: [D23-B57]; [D23-B56]).

## 4.3 Shell-model and collective-model mathematics

### 4.3.1 Model-space truncation: m-scheme, J-scheme, dimensions, and Lanczos diagonalization

The shell model is exact diagonalization of the nuclear Hamiltonian within a truncated space: an inert **core** (e.g., ¹⁶O for sd-shell nuclei) plus a **valence space** of active orbitals. The choice of valence space is the central approximation — it must contain the orbitals near the Fermi surface that participate in low-energy spectroscopy, while excluding the deeply bound core orbitals and the far continuum. Classic spaces: *p*-shell (¹⁶O), *sd*-shell (²⁰Ne–⁴⁰Ca), *pf*-shell (⁶⁸Ni–⁸⁸Sr region), and today the *sd*pf, *pf*sdg, and *pf*g9/2 spaces reached by Monte Carlo shell model and importance truncation for exotic nuclei (Level B; src: [D23-B79]; [D23-B80]; [D23-B59]).

Two basis choices exist. The **m-scheme** basis consists of Slater determinants |Φ⟩ = ∏*c*†_{n_i l_i j_i m_{j_i}}|0⟩ labeled by the *z*-projection *M* = Σ*m*_j of each determinant. It is computationally convenient — the Hamiltonian is extremely sparse in m-scheme (each two-body matrix element connects determinants differing in at most two orbitals) — but it does not have good total *J*, so each eigenstate obtained at fixed *M* is a mixture of *J* values. The **J-scheme** (or LS-coupled) basis uses eigenstates of total *J* and *M*, built by nested Clebsch–Gordan coupling of valence pairs; it has good quantum numbers but denser matrices. Modern codes work in m-scheme with *M*-projection onto *J*-labeled eigenstates, exploiting the fact that the lowest state at each *M* usually corresponds to the lowest *J* allowed (Level B; src: [D23-B79]).

The dimension problem is severe. In the sd shell there are 12 proton and 12 neutron valence *m*-states (0d5/2: 6, 1s1/2: 2, 0d3/2: 4 per species); a nucleus with *n*_p valence protons and *n*_n valence neutrons has m-scheme dimension C(12, *n*_p)·C(12, *n*_n) summed over *M*. For ²⁸Si (*n*_p = *n*_n = 6 above the ¹⁶O core) this gives C(12,6)² = 924² = **853,776** Slater determinants — already large for direct diagonalization, and the *pf* shell (≈20 m-states per species) pushes mid-shell dimensions to ~10¹⁰–10¹², beyond any dense-matrix method (Level B; src: [D23-B79]; [D23-B80]).

**Worked example — counting the m-scheme dimension of ²⁸Si.** (Level A arithmetic; nuclear structure context Level B; src: [D23-B79].)

*Given:* the sd-shell valence space above an inert ¹⁶O core contains 12 single-particle *m*-states for protons and 12 for neutrons (0d5/2 contributes 6, 1s1/2 contributes 2, 0d3/2 contributes 4 — each *j* contributes 2*j*+1 *m*-values). ²⁸Si has *Z* = 14, *N* = 14; relative to the ¹⁶O core (*Z* = *N* = 8) there are *n*_p = *n*_n = 6 valence protons and 6 valence neutrons.

*Required:* the total number of m-scheme Slater determinants spanning the full sd-shell model space for ²⁸Si.

*Solution:* The number of ways to place 6 identical fermions in 12 available *m*-states is the binomial coefficient C(12,6) = 12!/(6!6!) = 924 per isospin species. Protons and neutrons occupy independent orbital sets (they are distinguishable by isospin), so the total dimension is

$$D_{\text{m-scheme}} = \binom{12}{6}_{p}\times\binom{12}{6}_{n} = 924 \times 924 = 853{,}776.$$

*Check:* This counts all determinants across all *M* values (each determinant has a definite *M*, and the count is *M*-independent in total). The J-scheme dimension — the number of states with good *J* — is smaller by roughly an order of magnitude because each *J* multiplet of dimension 2*J*+1 collapses to one J-scheme basis state; the commonly used practical dimension for full sd-shell calculations of mid-shell nuclei is of order 10⁴–10⁵ in J-scheme (Level B; src: [D23-B79]). *Unit check:* the dimension is a pure count — dimensionless. The combinatorial content is the point: shell-model feasibility is a *dimension* problem, and every modern technique (importance truncation, Monte Carlo shell model, DMRG tensor networks) is an algorithm for reaching larger effective dimensions (Level B; src: [D23-B79]; [D23-B65]).

The eigenvalue problem *H*|ψ⟩ = *E*|ψ⟩ in this huge sparse basis is solved by **Lanczos (or Arnoldi) iteration**: rather than diagonalizing the full matrix, one builds the Krylov subspace by repeated application of *H* to a random start vector, producing a small tridiagonal matrix whose extremal eigenvalues converge to the lowest (and, with variants, excited) eigenvalues of *H*. Only matrix–vector products are needed, which for a two-body Hamiltonian cost O(*D*·*n*_orb²) per iteration — feasible to *D* ~ 10⁹ with modern implementations (Level B; src: [D23-B79]; [D23-B80]).

### 4.3.2 Pairing: the seniority scheme and BCS/Bogoliubov quasiparticles

Within a single *j*-shell, a pure pairing interaction *V*_pair = −*G* Σ *S*†*S* (where *S*† = Σ_{m>0} *c*†_m *c*†_{−m} creates a *J* = 0 pair) conserves seniority *v* — the number of unpaired particles — and produces the seniority multiplet structure of §3.3.3 (Level B; src: [D23-B79]). In the seniority limit the ground state of an even number of particles is the fully paired state (*v* = 0) and the lowest excited states have *v* = 2, giving the characteristic pattern of 0⁺ ground states, 2⁺ first excited states built on broken pairs, and seniority isomers (§7.1.3).

The **BCS approximation** trades exact particle number for analytic solvability. The BCS ground state is

$$|\mathrm{BCS}\rangle = \prod_k \left(u_k + v_k\, c^\dagger_{k\uparrow} c^\dagger_{k\downarrow}\right)|0\rangle,$$

a coherent superposition of all even-particle-number components, with amplitudes (*u*_k, *v*_k) satisfying *u*²_k + *v*²_k = 1. The variational parameters are determined by the **gap equations**

$$\Delta_k = -\frac12\sum_{k'} V_{kk'}\,\frac{\Delta_{k'}}{E_{k'}}, \qquad E_k = \sqrt{(\varepsilon_k - \lambda)^2 + \Delta_k^2},$$

where *E*_k is the quasiparticle energy, λ the chemical potential fixing ⟨*N*⟩ = *A*, and Δ_k the pairing gap. The physical content: single-particle levels within ~Δ of the Fermi surface are smeared over an energy window of width ~Δ ≈ 12/√*A* MeV (§3.3.3), producing the odd–even mass staggering and reducing the moment of inertia below rigid values (Level B; src: [D23-B80]; [D23-B79]). The BCS state violates particle number; for strong pairing (light nuclei) the violation is severe and exact-diagonalization or particle-number-projected methods are required, while for heavy open-shell nuclei BCS/HFB is excellent (Level B; src: [D23-B58]).

**Bogoliubov quasiparticles** generalize BCS to non-separable interactions: the quasiparticle operators γ†_k = Σ_i (*u*_ik *c*†_i + *v*_ik *c*_i) define a new vacuum |Φ_BCS⟩ = ∏γ_k|0⟩ that is the HFB state of §4.2.3. The quasiparticle picture unifies pairing with the mean field: blocked orbitals in odd nuclei are treated by putting one quasiparticle in an excited state, and the "quasiparticle vacuum" is the correlated ground state. This is the mathematical foundation of all modern nuclear mass models and of the QRPA description of vibrations (§4.3.6) (Level B; src: [D23-B58]; [D23-B83]).

### 4.3.3 The Nilsson Hamiltonian: deformed oscillator, asymptotic quantum numbers, and the Coriolis term

The Nilsson model extends the spherical shell model to axially deformed nuclei by solving the Schrödinger equation in an anisotropic harmonic-oscillator potential. The starting Hamiltonian is

$$H_{\mathrm{Nilsson}} = H_{\mathrm{osc}} + \kappa\,\hbar\omega_0\left[\mu\,\mathbf{l}\cdot\mathbf{s} + \frac12\mu^2\,\mathbf{l}^2\right] \quad (\text{asymptotic form})$$

or, in the modern convention,

$$H = \sum_i \left[\frac{p_i^2}{2m} + \frac12 m\left(\omega_\perp^2(x_i^2+y_i^2) + \omega_z^2 z_i^2\right)\right] - \kappa\hbar\omega_0\left(2\mathbf{l}\cdot\mathbf{s} + \mu\,\bigl[\mathbf{l}^2 - \langle \mathbf{l}^2\rangle_N\bigr]\right),$$

where the oscillator frequencies satisfy volume conservation ω_⊥²ω_z = ω_0³ with ω_0 ≈ 41*A*^(−1/3) MeV, the ⟨*l*²⟩_N subtraction keeps the l² term diagonal within each major oscillator shell, and the deformation is parametrized by δ (or β₂). The term proportional to **l**·**s** is the deformed spin–orbit interaction that produces the down-sloping "intruder" orbitals of the Nilsson diagram (Figure 3 of Inst-02); the **l**² term shifts levels between major shells. The Nilsson diagram is the eigenvalue plot of this Hamiltonian versus deformation: levels are labeled by asymptotic quantum numbers [*N n*_z Λ]Ω^π at large deformation, where *N* is the total oscillator quantum, *n*_z the axial quanta, Λ the projection of *l* on the symmetry axis, Ω = Λ ± ½ the projection of *j*, and π the parity (Level B; src: [D23-B21]; [D23-B85]).

The Nilsson model is the microscopic foundation of the collective model: a Slater determinant built from Nilsson orbitals at deformation δ is the **intrinsic state** of a deformed nucleus, and the observed rotational spectrum is built on this intrinsic state by angular-momentum projection (§4.3.5.2). The **Coriolis coupling** — the term −ω*j*_x arising when transforming to the rotating frame — couples bands with Δ*K* = ±1 and produces the alignment (backbending) phenomenon of §3.3.4; the **decoupling parameter** for *K* = ½ bands quantifies the anomalous signature splitting of *j*-wave orbitals (Level B; src: [D23-B85]; [D23-B21]). The Nilsson Hamiltonian's parameters (κ ≈ 0.05–0.06, μ ≈ 0.6–0.8 in the standard parametrization) are fit to spherical shell-model spectra and deformed-systematics simultaneously, a compromise that is one reason the model is quantitative for spectroscopy but only qualitative for absolute energies (Level B; src: [D23-B85]).

### 4.3.4 The Strutinsky shell-correction method

The Strutinsky method is the bridge between the smooth liquid-drop mass formula and the microscopic shell structure, and it underlies all modern microscopic-macroscopic mass models (FRDM, WS4, etc.). The total energy is decomposed as

$$E(A,Z,\beta) = E_{\mathrm{macro}}(A,Z,\beta) + \delta E_{\mathrm{shell}} + \delta E_{\mathrm{pair}},$$

where *E*_macro is the smooth liquid-drop (or droplet) energy — a function of mass, charge, and deformation — δ*E*_shell is the shell correction, and δ*E*_pair the pairing correction (Level B; src: [D23-B23]; [D23-B56]).

The shell correction is computed by a subtle procedure: the single-particle spectrum of a deformed Woods–Saxon (or folded-Yukawa) potential is calculated at each deformation; the **Strutinsky-averaged** energy Ẽ is obtained by replacing the discrete level density with a smoothed one — each level ε_i is spread by a Gaussian of width γ (chosen ≈ ℏω_0, the shell spacing) and corrected for curvature by a second derivative term; the shell correction is then δ*E*_shell = Σ_i *n*_i ε_i − Ẽ, i.e., the difference between the actual occupied energy sum and its smoothed counterpart. The **plateau condition** requires δ*E*_shell to be insensitive to the choice of γ within a reasonable range — if it is, the decomposition into smooth and oscillating parts is meaningful (Level B; src: [D23-B23]).

The pairing correction is typically δ*E*_pair ≈ −*G*·Δ²/g (a BCS-like term with level density *g* at the Fermi surface) and is evaluated in the seniority or BCS approximation. The method's power is that it separates the *smooth* physics (which the liquid drop describes well) from the *oscillating* shell and pairing effects (which require the single-particle spectrum); the resulting masses reproduce experiment to ~0.5–0.7 MeV rms — the accuracy standard for mass models used in astrophysics (Level B; src: [D23-B23]; [D23-B56]; [D23-B57]).

### 4.3.5 Collective-model mathematics

The collective model of Bohr and Mottelson describes nuclei whose low-lying excitations are coherent motion of the nuclear surface rather than independent-particle excitations. The surface is expanded in multipoles,

$$R(\theta,\phi) = R_0\left[1 + \sum_{\lambda\mu} \alpha_{\lambda\mu} Y_{\lambda\mu}(\theta,\phi)\right],$$

with deformation parameters α_{λμ} (α_{20} ∝ β₂, α_{22} ∝ γ for quadrupole; α_{30} for octupole). The classical kinetic energy separates into vibrational and rotational parts:

$$T = \sum_{\lambda\mu} \frac{B_\lambda}{2}|\dot\alpha_{\lambda\mu}|^2 + \sum_{k=1}^{3}\frac{\hbar^2}{2\mathcal{I}_k}R_k^2,$$

where *B*_λ are mass parameters (irrotational-flow values for a sharp surface are standard estimates), the *R*_k are components of the rotational angular velocity, and ℑ_k are the three **moments of inertia** — equal for axial symmetry, distinct for triaxial shapes (Level B; src: [D23-B20]; [D23-B83]).

Quantization proceeds by treating the α_{λμ} as collective coordinates and the Euler angles as rotational coordinates. The resulting spectrum consists of **rotational bands** built on intrinsic states (vibrational phonons, quasiparticle configurations, or the ground state) with energies

$$E(I,K) = E_{\mathrm{intrinsic}} + \frac{\hbar^2}{2\mathcal{I}}\left[I(I+1) - K^2\right] + \text{vibrational terms},$$

where *K* is the projection of *I* on the body axis (a good quantum number for axial shapes, approximate for triaxial). The electromagnetic transition strengths follow from the collective coordinates: E2 transitions between rotational states have *B*(E2) ∝ (*e*·*Z*·*R*₀²·β₂)² — the coherent sum over all protons — explaining the ~100-Weisskopf-unit E2 strengths of deformed nuclei (§3.3.4) (Level B; src: [D23-B83]; [D23-B94]).

#### 4.3.5.2 Cranking, Thouless–Valatin, and projection techniques

The collective model's parameters — moments of inertia ℑ, mass parameters *B*_λ, and the zero-point energies of vibrations — are not arbitrary; they are computed microscopically from the underlying shell structure by **projection and generator-coordinate methods**.

**Cranking** computes moments of inertia microscopically. A nucleus rotating with angular velocity ω about a principal axis is described by the cranked Hamiltonian *H*′ = *H* − ω*J*_z (or *J*_x for a principal axis perpendicular to symmetry); the expectation ⟨*J*⟩(ω) gives the spin–frequency relation, and the moment of inertia follows from ℑ = d⟨*J*⟩/dω. The **Thouless–Valatin** mass parameter extends this to vibrational mass parameters: for a collective coordinate *q* generated by an operator *Q̂*, the collective mass is

$$B_{\mathrm{TV}} = 2\hbar^2\left\langle \frac{\partial \Phi}{\partial \omega} \middle| \frac{\partial \Phi}{\partial \omega}\right\rangle - \text{recoil terms},$$

where |∂Φ/∂ω⟩ is the linear response of the mean-field state to the cranking field — the same linear-response machinery that underlies RPA (§4.3.6) (Level B; src: [D23-B83]; [D23-B94]).

**Angular-momentum projection** restores the *J* quantum number broken by the deformed intrinsic state |Φ(δ)⟩. The projected state with good *J*, *M*, *K* is

$$|\Psi^{JM}_K\rangle = \frac{2J+1}{16\pi^2}\int d\Omega\; D^{J*}_{MK}(\Omega)\,\hat{R}(\Omega)\,|\Phi\rangle,$$

where *D*^J_MK are Wigner *D*-functions and *R̂*(Ω) rotates the intrinsic state through all Euler angles Ω. The projection integral enforces good *J* by averaging over all orientations — the deformed state is a superposition of all *M* and *J* ≥ *K*, and projection extracts the desired component (Level B; src: [D23-B83]; [D23-B94]). The **generator coordinate method (GCM)** goes further: the exact wavefunction is expanded as a superposition of intrinsic states |Φ(β)⟩ over the deformation coordinate,

$$|\Psi\rangle = \int d\beta\; g(\beta)\,|\Phi(\beta)\rangle,$$

and the Hill–Wheeler integral equation ∫*dβ*′[*H*(β,β′) − *E*·*N*(β,β′)]*g*(β′) = 0 determines the amplitudes *g*(β), where *H*(β,β′) and *N*(β,β′) are the Hamiltonian and norm kernels between intrinsic states at different deformations. GCM is the beyond-mean-field method that produces shape coexistence, fission paths, and large-amplitude collective motion (Level B; src: [D23-B83]; [D23-B94]; [D23-B91]).

### 4.3.6 Energy density functional theory and beyond-mean-field methods

The HFB formalism of §4.2.3 can be elevated to a complete theory by recognizing that the energy *E*[ρ, κ, *J*, …] is not just a functional of the density for a *given* Hamiltonian — it can be taken as the *fundamental* object, the **energy density functional (EDF)**, parameterized directly and fit to data. The Skyrme and Gogny forces of §4.2.2 are special cases where the EDF is derived from an effective interaction; covariant (relativistic mean-field) functionals like DD-ME and NL3* derive from meson-exchange Lagrangians. The EDF is a functional of all local one-body densities — particle density ρ(*r*), kinetic density τ(*r*), spin-current density **J**(*r*), pairing density κ(*r*), and for covariant functionals the scalar and vector densities — and its derivatives define the mean fields that enter the HFB equations self-consistently (Level B; src: [D23-B58]; [D23-B57]).

Beyond-mean-field methods restore correlations that a single Slater determinant or quasiparticle vacuum cannot contain:

- **Quasiparticle RPA (QRPA)** — the small-amplitude limit of time-dependent HFB — describes vibrations (phonons) as coherent superpositions of two-quasiparticle excitations with forward and backward amplitudes *X*, *Y*; it gives the energies and transition strengths of giant resonances (§3.3.6) and low-lying vibrational states. The Thouless–Valatin projection of §4.3.5.2 is the cranking counterpart of the same linear-response physics (Level B; src: [D23-B62]; [D23-B83]).
- **Particle-vibration coupling (PVC)** — beyond QRPA — couples single-particle motion to the collective phonon field, producing the spreading width of resonances and the fragmentation of single-particle strength observed far from stability (Level B; src: [D23-B62]; [D23-B89]).
- **GCM and symmetry restoration** — the projection techniques of §4.3.5.2 applied to HFB intrinsic states — generate shape coexistence, configuration mixing, and the restoration of broken symmetries; this is the standard beyond-mean-field tool for transitional nuclei and fission (Level B; src: [D23-B83]; [D23-B91]).

The division of labor in modern nuclear theory is therefore: *ab initio* methods for light nuclei where the bare Hamiltonian can be solved exactly; EDF/HFB for the global chart and masses; QRPA/PVC/GCM for spectroscopy and dynamics; and shell-model diagonalization for detailed spectroscopy of specific valence spaces (Level B; src: [D23-B58]; [D23-B79]; [D23-B65]). The mathematical unification of these approaches — all are approximations to the same *A*-body Schrödinger equation with the same underlying Hamiltonian — is the deep structure of Part 4.

## 4.4 Reaction theory mathematics

### 4.4.1 Scattering theory: phase shifts, the S-matrix, and the optical theorem

A nuclear reaction is a scattering problem in the relative coordinate **r** between projectile and target. For a central potential *V*(*r*), the Schrödinger equation separates into partial waves; the radial wavefunction for angular momentum *l* has the asymptotic form

$$u_l(r) \xrightarrow{r\to\infty} \frac{i}{2}\left(S_l\,e^{ikr} - e^{-ikr}\right),$$

where *k* = √(2μ*E*)/ℏ is the wave number (μ the reduced mass) and *S*_l is the **partial-wave S-matrix element**. For purely elastic scattering *S*_l = *e*^{2iδ_l} with δ_l the real **phase shift**, and unitarity |*S*_l| = 1. When absorption into non-elastic channels is possible, |*S*_l| < 1 and the **transmission coefficient** *T*_l = 1 − |*S*_l|² measures the fraction of the *l*-th partial wave absorbed — the same *T*_l that feeds Hauser–Feshbach calculations (§4.4.3) (Level B; src: [D23-B28]; [D23-B90]).

The full elastic amplitude is the partial-wave sum

$$f(\theta) = \frac{1}{2ik}\sum_{l=0}^{\infty}(2l+1)\left(S_l - 1\right)P_l(\cos\theta),$$

and the total cross section follows from the optical theorem

$$\sigma_{\mathrm{tot}} = \frac{4\pi}{k}\,\mathrm{Im}\,f(0) = \frac{\pi}{k^2}\sum_l (2l+1)\left(1 - |S_l|^2\right) = \frac{\pi}{k^2}\sum_l (2l+1)T_l,$$

which states that the total cross section is the sum over partial waves of their absorption probabilities, weighted by the statistical factor (2*l*+1) and the geometric factor π/*k*². The elastic cross section has the same partial-wave form with |*S*_l − 1|² replacing *T*_l; the reaction (non-elastic) cross section is the difference (Level A for the formalism; Level B for nuclear applications; src: [D23-B90]; [D23-B28]; [D23-B26]).

The **S-matrix** is the fundamental object of reaction theory: it relates asymptotic outgoing waves to incoming waves and is unitary (flux conservation) and symmetric (detailed balance) for the full problem. Its eigenvalues *S*_l contain all information about elastic scattering and absorption; its off-diagonal elements *S*_{cc′} between channels *c* and *c*′ describe transitions between reaction channels. The phase-shift formalism is the mathematical bridge between the optical model (§4.4.2), the compound-nucleus model (§4.4.3), and direct reactions (§4.4.4) — each is a different way of computing the same *S*-matrix (Level B; src: [D23-B26]; [D23-B28]; [D23-B90]).

**Figure 5** (description): Argand diagram of the partial-wave S-matrix. A unit circle in the complex plane representing |*S*_l| = 1 (pure elastic scattering). Points on the circle correspond to real phase shifts *S*_l = *e*^{2iδ_l}; as δ_l increases through a resonance, *S*_l traverses the circle counterclockwise. Absorption moves *S*_l inside the circle: |*S*_l| < 1, and the distance from the origin is related to the transmission coefficient *T*_l = 1 − |*S*_l|². Annotations show a typical low-energy partial wave trajectory (near the origin at low *k*, moving outward as *l* passes through the grazing angular momentum *l*_g ≈ *kR*), a resonance circle for a compound-nucleus state, and the optical-theorem relation Im*f*(0) = (*k*/4π)σ_tot connecting the forward amplitude to the total cross section.

### 4.4.2 The optical model: Woods–Saxon, folding potentials, and coupled channels

The **optical model** (reviewed in [D23-B28]; formalized in [D23-B93]) replaces the many-body scattering problem by a one-body Schrödinger equation with a complex potential *U*(*r*) = *V*(*r*) + *iW*(*r*) (§3.3.4). The mathematics is the partial-wave formalism of §4.4.1 applied to this potential: for each partial wave *l*, the radial Schrödinger equation is integrated from the origin outward, the logarithmic derivative is matched to the Coulomb+free asymptotic form at large *r*, and the resulting *S*_l gives the phase shift δ_l (now complex, δ_l = δ_l^R + *i*δ_l^I with δ_l^I < 0 for absorption). The real part *V* produces the phase shifts; the imaginary part *W* produces the absorption — |*S*_l| = *e*^{−2Im δ_l} < 1, and *T*_l = 1 − *e*^{−4Im δ_l} (Level B; src: [D23-B28]; [D23-B93]).

The potential *U*(*r*) is constructed in several ways. **Phenomenological Woods–Saxon forms** — a real volume term with spin–orbit and Coulomb components plus an imaginary surface and/or volume term — are fitted globally to elastic-scattering data (the Koning–Delaroche global optical potentials are the standard for neutrons and protons up to ~200 MeV) (Level B; src: [D23-B48]; [D23-B93]). **Folding potentials** construct *V*(*r*) microscopically by folding an effective NN interaction (typically the M3Y or a chiral-EFT force) with the target and projectile density distributions:

$$V_{\mathrm{fold}}(\mathbf{r}) = \int d\mathbf{r}'\, \rho_t(\mathbf{r}')\, v_{NN}(|\mathbf{r}-\mathbf{r}'|) \otimes \rho_p,$$

which is the standard approach for heavy-ion and exotic-beam scattering where global fits do not exist (Level B; src: [D23-B90]; [D23-B92]).

**Coupled channels** is the essential extension for inelastic scattering and transfer: the full problem is a set of coupled radial equations, one per channel *c* (elastic, inelastic to discrete states, transfer, breakup), with channel-dependent potentials *U*_c and coupling potentials *V*_{cc′} derived from the nuclear interaction. The coupled-channel *S*-matrix is unitary and its off-diagonal elements give the inelastic and transfer cross sections directly; this is the mathematical basis of the DWBA and CDCC methods (§4.4.4) and of coupled-channels fusion (§4.4.5) (Level B; src: [D23-B26]; [D23-B92]; [D23-B90]).

### 4.4.3 The Hauser–Feshbach theory of compound-nucleus reactions

The **compound-nucleus model** (Bohr, 1936; formalized by Hauser–Feshbach, 1952) assumes that the projectile is captured, its energy is shared among all *A* nucleons, and the system decays statistically after a long lifetime (~10⁻¹⁸–10⁻¹⁵ s) — long enough to "forget" the entrance channel but short enough that gamma emission competes with particle emission (Level B; src: [D23-B26]; [D23-B27]).

The Hauser–Feshbach cross section for a reaction *a* + *A* → *b* + *B* through a compound nucleus of spin *J* is

$$\sigma_{ab} = \pi\bar{\lambda}^2 \sum_{J\pi} \frac{2J+1}{(2I_a+1)(2I_A+1)}\,\frac{T_c^a(J)\,T_c^b(J)}{\sum_{c''}T_c^{c''}(J)}\,W_{ab}(J),$$

where *λ̄* = ℏ/*p* is the reduced wavelength, *T*_c^a and *T*_c^b are the **transmission coefficients** for forming the compound nucleus in channel *a* and decaying through channel *b*, the denominator sums over all open decay channels *c*″ (unitarity — every formed compound nucleus decays somewhere), and *W*_{ab} is the **width-fluctuation correction** accounting for correlations between entrance and exit widths when the number of open channels is small (Level B; src: [D23-B27]; [D23-B26]).

The transmission coefficients are the optical-model *T*_l of §4.4.2 summed over the relevant partial waves and spins; the decay width for channel *c* is Γ_c = *T*_c/(2πρ), where ρ is the level density of the compound nucleus (§4.6.2, deferred to Inst-05). The Hauser–Feshbach formula thus factorizes the reaction into formation (optical model) × statistical decay (level densities × transmission coefficients) — a clean separation that is the basis of all statistical reaction theory (Level B; src: [D23-B27]; [D23-B26]; [D23-B48]).

Two important caveats: the theory assumes complete equilibration (violated by pre-equilibrium and direct processes), and it requires level densities as input — which is why the Gilbert–Cameron level-density model (§4.6.2) is inseparable from Hauser–Feshbach calculations in practice (Level B; src: [D23-B41]; [D23-B42]; [D23-B40]). For short-lived nuclei where the compound state cannot be formed directly, **surrogate reactions** — measuring a related reaction on a stable nucleus and inferring the desired cross section via Hauser–Feshbach ratios — have become essential (Level B; src: [D23-B40]).

### 4.4.4 DWBA and ADWA for transfer reactions

Direct reactions — in particular single- and multi-nucleon transfer — are described by the **distorted-wave Born approximation (DWBA)** and its three-body generalization, the **adiabatic distorted-wave approximation (ADWA)**. The starting point is the exact transition matrix

$$T_{fi} = \langle \Psi_f^{(-)} | V | \Psi_i^{(+)} \rangle,$$

where |Ψ_i^(+)⟩ and |Ψ_f^(−)⟩ are the exact scattering states (incoming and outgoing boundary conditions) and *V* is the interaction responsible for the transition (the residual two-body force). DWBA approximates the exact states by products of distorted waves and internal states:

$$\Psi_i^{(+)} \approx \chi_i^{(+)}(\mathbf{r})\,\phi_i, \qquad \Psi_f^{(-)} \approx \chi_f^{(-)}(\mathbf{r})\,\phi_f,$$

where χ_i, χ_f are **distorted waves** — solutions of the optical-model Schrödinger equation with the entrance and exit channel potentials — and φ_i, φ_f are the internal nuclear states. The Born approximation then gives

$$T_{fi}^{\mathrm{DWBA}} = \langle \chi_f^{(-)}\phi_f | V | \chi_i^{(+)}\phi_i\rangle,$$

which factorizes into a nuclear-structure part (the overlap ⟨φ_f|V|φ_i⟩, related to spectroscopic factors) and a kinematic part (the distorted-wave overlap, the "DWD" factor) (Level B; src: [D23-B90]; [D23-B92]).

**Zero-range DWBA** replaces the finite-range NN interaction by a delta function with a strength *D*₀ fitted to (e, e′p) or (p, d) data, reducing the six-dimensional integral to three dimensions; **finite-range DWBA** keeps the full finite-range interaction at the cost of greater complexity. The angular distribution shape — diffraction oscillations at forward angles — is determined by the distorted waves and the orbital angular momentum transfer *l*, making transfer reactions a spectroscopic tool for measuring single-particle orbitals and occupation numbers far from stability (Level B; src: [D23-B90]; [D23-B79]).

**ADWA** treats transfer as a three-body problem: the deuteron is explicitly a proton–neutron pair, and the entrance channel is described by an effective deuteron optical potential *U*_d = *U*_p + *U*_n (the sum of proton and neutron optical potentials folded over the deuteron wavefunction). This avoids the deuteron breakup problem that plagues standard DWBA for (d, p) and (p, d) reactions — the deuteron is weakly bound and breaks up easily in the nuclear field — and is now the standard for transfer on rare isotopes (Level B; src: [D23-B90]; [D23-B92]).

### 4.4.5 Fusion: Hill–Wheeler barrier penetration and coupled-channels effects

Nuclear fusion — the capture of two nuclei into a single compound system — is controlled by tunneling through the Coulomb-plus-nuclear barrier (§3.3.4). The **Hill–Wheeler penetrability** is the WKB transmission probability through a parabolic barrier:

$$P(E) = \frac{1}{1 + \exp(2G(E))}, \qquad G(E) = \frac{1}{\hbar}\int_{r_1}^{r_2}\sqrt{2\mu\left[V(r) - E\right]}\,dr,$$

where *V*(*r*) is the total potential (Coulomb + nuclear + centrifugal) and the integral runs between the classical turning points *r*_1, *r*_2. For energies well below the barrier top (*G* >> 1), *P* ≈ *e*^{−2G} — the exponential suppression that makes charged-particle fusion cross sections vanish at low energy and motivates the S-factor of §3.3.4 (Level B; src: [D23-B22]; [D23-B91]).

For heavy-ion fusion the simple one-dimensional barrier is inadequate because the colliding nuclei have internal structure — rotations, vibrations, transfer channels — that couple to the relative motion. **Coupled-channels fusion** solves the multi-channel problem: each internal state |*α*⟩ of the colliding pair defines a channel with its own potential *U*_α and coupling *V*_{αα′} to the entrance channel; the total fusion cross section is the sum over all channels of their transmission probabilities. The coupling has two competing effects: it **enhances** sub-barrier fusion (channels with lower effective barriers open at lower energies, producing the famous barrier distribution) and **suppresses** above-barrier fusion (flux is diverted to non-fusion channels) (Level B; src: [D23-B92]; [D23-B26]). The barrier distribution — the second derivative of the fusion excitation function with respect to energy, d²σ/d*E*² — is a direct experimental probe of the channel couplings and is one of the most precisely measured quantities in heavy-ion physics (Level A for the method; Level B for interpretation; src: [D23-B92]).

At extreme sub-barrier energies and for very heavy systems (superheavy-element production), fusion is further hindered by **deep sub-barrier hindrance** — a suppression beyond what coupled-channels predicts, attributed to the increasing difficulty of forming a compact compound nucleus from two very heavy, deformed partners — and by quasi-fission, where the system reaches the barrier but re-separates instead of fusing (Level B; src: [D23-B91]; [D23-B39]). The same barrier-penetration mathematics governs α decay (§5.5.1), cluster decay, and the astrophysical fusion rates of §3.3.4 — one formalism, three physical contexts (Level B; src: [D23-B13]; [D23-B14]; [D23-B91]).

---

*Installment 4 ends at §4.4.5. Installment 5 continues Part 4 with §§4.5–4.7 (decay-theory mathematics: WKB α decay and Geiger–Nuttall derivation, β-decay ft values, Weisskopf statistical decay; data/evaluation mathematics: AME least-squares, level densities, reaction-rate integration; and numerical methods) before beginning Part 5 (Fundamental Laws, Equations & Data Standards).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    V — Quantum and Fundamental Physics
CURRENT DOMAIN:        23 — Nuclear Physics
CURRENT DOCUMENT ID:   PHYS-D23
CURRENT PART:          4 (mathematical foundations, §§4.1–4.4 complete;
                       §§4.5–4.7 pending — split contingency invoked)
CURRENT CHAPTER:       Part 4 in progress; Parts 5–15 pending
COMPLETED SECTIONS:    Part 1 §§1.1–1.6 (Inst-01); Part 2 §§2.1–2.9
                       (Inst-01–02); Part 3 §§3.1–3.6 (Inst-03);
                       Part 4 §§4.1–4.4 (Inst-04)
SECTIONS IN PROGRESS:  Part 4 §§4.5–4.7 (deferred to Inst-05)
REMAINING SECTIONS:    Part 4 §§4.5–4.7; Parts 5–15
                       (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 8,245 this installment (wc -w, full file);
                       cumulative ~29,662 of 80,000 target (~37.1%)
SOURCES CONSULTED:     plan/RECONNAISSANCE.md; plan/TOC_AND_ALLOCATION.md;
                       plan/BIBLIOGRAPHY.md; installments/PHYS-D23-Inst-01.md,
                       PHYS-D23-Inst-02.md, PHYS-D23-Inst-03.md (keys cited
                       this installment: B13,B14,B15,B16,B20,B21,B22,B23,
                       B26,B27,B28,B39,B40,B41,B42,B48,B55,B56,B57,B58,
                       B59,B62,B63,B64,B65,B66,B67,B79,B80,B82,B83,B85,
                       B86,B89,B90,B91,B92,B93,B94)
EQUATIONS DOCUMENTED:  A-body Hilbert space and Fock-space anticommutators
                       (§4.1.1); one-/two-body operator second-quantized
                       forms (§4.1.1); CG coefficient definition and l⊗s
                       coupling worked example (§4.1.2); 3j/6j symbol
                       relations (§4.1.2); Wigner–Eckart theorem and B(EL)
                       definition (§4.1.2); SU(2)/SU(3)/seniority/point-group
                       classification (§4.1.3); nuclear Hamiltonian with
                       NN+3N forces (§4.2.1); chiral EFT power counting
                       (§4.2.1); Bethe–Goldstone G-matrix equation
                       (§4.2.2); HF energy functional and HF equations
                       (§4.2.3); HFB quasiparticle transformation (§4.2.3);
                       m-scheme dimension C(12,6)²=853,776 worked example
                       for ²⁸Si (§4.3.1); BCS gap equations (§4.3.2);
                       Nilsson Hamiltonian and asymptotic quantum numbers
                       (§4.3.3); Strutinsky decomposition E=E_macro+δE_shell
                       +δE_pair (§4.3.4); Bohr–Mottelson surface expansion
                       and rotational energy formula (§4.3.5);
                       Thouless–Valatin mass parameter and angular-momentum
                       projection integral (§4.3.5.2); GCM Hill–Wheeler
                       equation (§4.3.5.2); EDF densities and QRPA
                       X/Y amplitudes (§4.3.6); partial-wave S-matrix,
                       T_l=1−|S_l|², optical theorem (§4.4.1); coupled-
                       channels formalism (§4.4.2); Hauser–Feshbach cross
                       section formula (§4.4.3); DWBA/ADWA T-matrix
                       (§4.4.4); Hill–Wheeler penetrability P=[1+exp(2G)]⁻¹
                       (§4.4.5)
IMPORTANT CONCEPTS ESTABLISHED: Fock space and second quantization;
                       antisymmetrized two-body matrix elements; Wick's
                       theorem; Clebsch–Gordan/3j/6j algebra; Wigner–Eckart
                       and reduced matrix elements; B(EL)/B(ML); SU(2)
                       isospin, SU(3) Elliott model, seniority/quasispin,
                       point groups; bare NN+3N Hamiltonian; chiral EFT
                       hierarchy; G-matrix vs phenomenological effective
                       forces (Skyrme/Gogny/M3Y); HF/HFB self-consistency;
                       m-scheme vs J-scheme; Lanczos diagonalization;
                       seniority and BCS/Bogoliubov quasiparticles;
                       Nilsson Hamiltonian and asymptotic quantum numbers;
                       Coriolis coupling and decoupling; Strutinsky shell
                       correction and plateau condition; Bohr–Mottelson
                       collective coordinates β_λμ; moments of inertia;
                       cranking and Thouless–Valatin; angular-momentum
                       projection; GCM/Hill–Wheeler; EDF theory; QRPA
                       and particle-vibration coupling; phase shifts and
                       S-matrix unitarity; transmission coefficients;
                       optical theorem; folding potentials; coupled
                       channels; Hauser–Feshbach factorization;
                       width-fluctuation corrections; surrogate reactions;
                       DWBA/ADWA distorted waves; spectroscopic factors;
                       Hill–Wheeler penetrability; coupled-channels fusion;
                       barrier distributions; deep sub-barrier hindrance
CROSS-REFERENCES CREATED: D03 (mathematical foundations), D18 (atomic
                       angular momentum), D20 (scattering theory formalism),
                       D21 (QFT/second quantization), D22 (chiral EFT/QCD),
                       D26 (condensed matter mean field), D36 (fusion
                       confinement), D41 (measurement), D42 (numerical
                       methods), D45 (accelerators)
UNRESOLVED RESEARCH QUESTIONS: microscopic derivation of shell-model
                       effective interactions from chiral EFT; role of
                       three-nucleon forces in medium-mass nuclei;
                       uncertainty quantification of EDF functionals;
                       beyond-mean-field treatment of fission dynamics;
                       deep sub-barrier hindrance mechanism
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D23-Inst-05.md — complete Part 4
                       (§§4.5–4.7): decay-theory mathematics (WKB α-decay
                       and Geiger–Nuttall derivation, β-decay Fermi/
                       Gamow–Teller operators and ft values, Weisskopf
                       statistical decay and detailed balance); data/
                       evaluation mathematics (AME least-squares mass
                       evaluation, Gilbert–Cameron level densities,
                       Maxwellian reaction-rate integration and reciprocity
                       theorem); numerical methods in nuclear physics
                       (shell-model codes, DFT solvers, reaction codes,
                       Monte Carlo Hauser–Feshbach, DMRG/tensor networks).
                       Estimated ~3,000–3,500 words. THEN begin Part 5
                       (Fundamental Laws, Equations & Data Standards,
                       §§5.1–5.3): conservation laws, Q-value/mass-energy
                       balance, semi-empirical mass formula and Bethe
                       parabola, Woods–Saxon potential and shell gaps,
                       Nilsson Hamiltonian, pairing gap, rotational and
                       vibrational formulas. If §§4.5–4.7 + Part 5 exceeds
                       ~9,000 words, split Part 5 at §5.3 (Inst-05 covers
                       §§4.5–4.7 + §5.1–5.2; Inst-06 covers §5.3 onward).
```
