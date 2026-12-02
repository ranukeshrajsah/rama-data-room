---
title: "PHYSICS DOMAIN 26 — CONDENSED MATTER PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D26-condensed-matter/installments/PHYS-D26-Inst-04.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D26
department: "VI — Condensed Matter and Materials Physics"
domain_number: 26
domain_title: Condensed Matter Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "4,308 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 4 of 10"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
---
# PHYSICS DOMAIN 26 — CONDENSED MATTER PHYSICS

```
DOCUMENT ID:            PHYS-D26
DEPARTMENT:             VI — Condensed Matter and Materials Physics
DOMAIN NUMBER:          26
DOMAIN TITLE:           Condensed Matter Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      4,308 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 4 of 10
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Quantum mechanics at the level of PHYS-D20 (Hilbert space, identical particles, creation/annihilation operators); statistical mechanics at the level of PHYS-D07 (partition functions, ensembles); complex analysis at the level of PHYS-D03; group theory at the level of PHYS-D03; Parts 1–3 of this treatise
PRIMARY SUBJECTS       : Hilbert space and Fock space, second quantization, Green's functions, path integrals, group theory and representation theory, topology and geometry, statistical mechanics and field theory, many-body mathematics, topology of quantum states, numerical methods landscape
RELATED DOMAINS        : PHYS-D03 (Mathematical Methods), PHYS-D07 (Statistical Mechanics), PHYS-D20 (Quantum Mechanics), PHYS-D21 (QFT), PHYS-D24 (Quantum Information), PHYS-D27 (Solid State), PHYS-D42 (Computational Physics)
MATHEMATICAL REQUIREMENTS: Rigorous functional analysis, group representation theory, differential geometry, complex analysis; RG formalism; Feynman diagrammatics; Bethe ansatz; bosonization; DMFT self-consistency; tensor networks
EXPERIMENTAL REQUIREMENTS: None assumed; methods are presented at physics level with pointers to PHYS-D42 for algorithmic detail
PRIMARY SOURCES        : Fetter & Walecka [D26-B97]; Negele & Orland [D26-B96]; Mahan [D26-B98]; Abrikosov AGD [D26-B145]; Doniach & Sondheimer [D26-B94]; Rickayzen [D26-B95]; Fradkin [D26-B67]; Altland & Simons [D26-B68]; Coleman [D26-B79]; Wen [D26-B69]; Kardar [D26-B100]; Cardy [D26-B101]; Goldenfeld [D26-B102]; Binney et al. [D26-B103]; Sachdev [D26-B81]; Schollwöck [D26-B85]; Georges et al. DMFT [D26-B84]; Haldane 1981 [D26-B181]; Lieb–Wu 1968 [D26-B180]; Bethe 1931 [D26-B6]
SECONDARY SOURCES      : Chaikin & Lubensky [D26-B72]; Ashcroft & Mermin [D26-B73]; Kittel [D26-B74]; Girvin & Yang [D26-B78]; Bernevig & Hughes [D26-B83]; Vanderbilt [D26-B82]; Fulde [D26-B104]; Huang [D26-B105]; Lifshitz–Pitaevskii [D26-B106]; Callaway [D26-B107]; Harrison [D26-B108]; Simon [D26-B109]
KNOWN LIMITATIONS      : Mathematical proofs are deferred to PHYS-D03 where appropriate; numerical algorithms are presented at landscape level (PHYS-D42 owns the details); CFT proofs deferred to PHYS-D21; entanglement proofs deferred to PHYS-D24
NEXT INSTALLMENT       : PHYS-D26-Inst-05.md (Part 5 — Fundamental Laws, Principles & Equations, §§5.1–5.8)
```

**Installment:** 04 · **Parts covered:** Part 4 — Mathematical Foundations (§§4.1–4.7, complete) · **Evidence classification:** claims tagged (Level A–E; src: [D26-Bnn]) inline per STANDARDS_ADDENDUM §S2.

---

# PART 4 — MATHEMATICAL FOUNDATIONS

*Scope note:* Part 4 assembles the mathematical machinery that condensed matter physics actually uses. The treatment is at the level of a working physicist: definitions, key equations, and the regimes where each tool is valid are given, while rigorous proofs are deferred to the mathematical-physics domains (PHYS-D03 for functional analysis and geometry, PHYS-D21 for CFT, PHYS-D42 for algorithms). Every tool is introduced with its *purpose* — what physical question it answers — before its formalism.

## 4.1 Mathematical toolkit recap (per D03)

### 4.1.1 Hilbert spaces for many-body systems; Fock space construction

The state space of $N$ interacting particles is the tensor product $\mathcal{H}_N = \mathcal{H}_1^{\otimes N}$, antisymmetrized for fermions or symmetrized for bosons. For a system with variable particle number — the generic situation in condensed matter, where the chemical potential fixes $\langle N \rangle$ rather than $N$ itself — the natural space is the **Fock space**

$$\mathcal{F} = \bigoplus_{N=0}^{\infty} \mathcal{H}_N^{(\pm)}, \tag{4.1}$$

where $\mathcal{H}_N^{(\pm)}$ denotes the (anti)symmetrized $N$-particle sector. The direct sum over all $N$ is what allows the grand canonical ensemble and the second-quantized formalism. For a lattice system with $M$ sites and spin $1/2$, $\dim \mathcal{F} = 4^M$ — this exponential growth is the fundamental obstacle to exact solution and the reason approximate methods (RG, DMFT, DMRG, QMC) exist (Level A; src: [D26-B96] Negele & Orland; [D26-B97] Fetter & Walecka).

### 4.1.2 Second quantization: fermionic/bosonic operators; canonical anticommutation relations

Second quantization replaces wavefunctions with operators. The **fermionic creation/annihilation operators** $c_{\mathbf{k}\sigma}^\dagger$, $c_{\mathbf{k}\sigma}$ satisfy the **canonical anticommutation relations** (CAR)

$$\{c_{\mathbf{k}\sigma}, c_{\mathbf{k}'\sigma'}^\dagger\} = \delta_{\mathbf{k}\mathbf{k}'}\delta_{\sigma\sigma'}, \qquad \{c_{\mathbf{k}\sigma}, c_{\mathbf{k}'\sigma'}\} = 0, \tag{4.2}$$

which encode the Pauli exclusion principle: $c^\dagger c^\dagger = 0$. The **bosonic operators** $b_{\mathbf{k}}^\dagger$, $b_{\mathbf{k}}$ satisfy the canonical commutation relations $[b,b^\dagger]=1$, allowing multiple occupancy (phonons, magnons, Cooper pairs as composite bosons). Any many-body Hamiltonian can be written in second-quantized form — e.g., the Hubbard model $H = -t\sum_{\langle ij\rangle\sigma} c_{i\sigma}^\dagger c_{j\sigma} + U\sum_i n_{i\uparrow}n_{i\downarrow}$ — and all equilibrium properties follow from the partition function $Z = \mathrm{Tr}\,e^{-\beta H}$ (Level A; src: [D26-B97], [D26-B145]).

### 4.1.3 Green's functions: retarded, advanced, Matsubara; analytic continuation

The **Green's function** $G(\mathbf{k},\omega)$ is the central object of many-body theory. Three variants are used:

- **Retarded** $G^R(t) = -i\theta(t)\langle \{c(t), c^\dagger(0)\}\rangle$ — causal response, analytic in the upper half-plane.
- **Advanced** $G^A(t) = i\theta(-t)\langle \{c(t), c^\dagger(0)\}\rangle$ — anti-causal, analytic in the lower half-plane.
- **Matsubara** $G(i\omega_n) = -\int_0^\beta d\tau\, e^{i\omega_n\tau}\langle T_\tau c(\tau)c^\dagger(0)\rangle$ — imaginary-time, discrete frequencies $\omega_n = (2n+1)\pi/\beta$ for fermions, $(2n)\pi/\beta$ for bosons.

The **spectral function** $A(\mathbf{k},\omega) = -\frac{1}{\pi}\mathrm{Im}\,G^R$ connects them: $G^R$ is obtained from $G(i\omega_n)$ by **analytic continuation** $i\omega_n \to \omega + i0^+$. The Dyson equation $G = G_0 + G_0\Sigma G$ relates the full Green's function to the noninteracting $G_0$ and the self-energy $\Sigma$ — the self-energy encodes all interaction effects (Level A; src: [D26-B94], [D26-B95], [D26-B97], [D26-B98]).

### 4.1.4 Functional methods: path integrals, Gaussian integrals, saddle-point

The **path-integral formulation** expresses the partition function as a functional integral over field configurations:

$$Z = \int \mathcal{D}[\bar\psi,\psi]\, e^{-S[\bar\psi,\psi]}, \qquad S = \int_0^\beta d\tau \left[\bar\psi(\partial_\tau + h)\psi + \mathcal{L}_{\mathrm{int}}\right], \tag{4.3}$$

where $h$ is the single-particle Hamiltonian and $\mathcal{L}_{\mathrm{int}}$ contains interactions. **Gaussian integrals** are exactly solvable and give the foundation for perturbation theory (Feynman diagrams); **saddle-point methods** (steepest descent) reduce interacting problems to classical variational problems — this is how BCS theory and the Ginzburg–Landau theory are derived from microscopic Hamiltonians (Level A; src: [D26-B67], [D26-B68], [D26-B97]).

### 4.1.5 Complex analysis: contour integration, residue theorem, branch cuts

Condensed matter physics uses complex analysis pervasively: contour integration for response functions, the residue theorem for spectral representations, and branch cuts for square-root dispersions and fractional powers. The **Kramers–Kronig relations** — which follow from analyticity — connect the real and imaginary parts of response functions, ensuring causality. **Branch cuts** in $G(z)$ encode the continuum of excitations; the discontinuity across the cut gives the spectral function. The **argument principle** underlies the topological classification of band insulators (the Chern number as a winding number of the eigenvector) [D26-B82].

## 4.2 Group theory and representation theory

### 4.2.1 Point groups and space groups (crystallographic)

The **point groups** (32 crystallographic point groups in 3D) describe the rotational and mirror symmetries of a crystal about a point; the **space groups** (230 in 3D) combine point-group operations with translations. These classify crystal structures, determine which tensor components are nonzero by symmetry, and constrain the form of effective Hamiltonians (e.g., the allowed spin–orbit coupling terms in a given crystal class). The **Brillouin zone** is the Wigner–Seitz cell of reciprocal space; its symmetry is the point group of the crystal (Level A; src: [D26-B73], [D26-B107]).

### 4.2.2 Lie groups and Lie algebras; SU(2) spin, SU(N) flavor

**Lie groups** are continuous symmetry groups; their infinitesimal generators form the **Lie algebra**. The relevant groups in condensed matter are SU(2) (spin rotations), U(1) (charge gauge), SU(N) (flavor/orbital degeneracy, e.g., SU(4) in graphene), and SO(3) (real-space rotations). The Lie algebra $[T_a, T_b] = i f_{abc} T_c$ determines the commutation relations of symmetry generators and hence the structure of conserved currents and Ward identities [D26-B97], [D26-B68].

### 4.2.3 Representation theory: irreducible representations, characters, Clebsch–Gordan

**Irreducible representations** (irreps) are the building blocks of how symmetry groups act on Hilbert space. The **character** $\chi_R(g) = \mathrm{Tr}_R(g)$ is a class function that determines whether a representation is reducible; the **Clebsch–Gordan coefficients** decompose tensor products of irreps into irreps — they appear in the coupling of angular momenta, the construction of Cooper pairs, and the classification of order parameters. For finite groups (point groups), the number of irreps equals the number of conjugacy classes; for compact Lie groups, the Peter–Weyl theorem gives a complete decomposition [D26-B68], [D26-B79].

### 4.2.4 Altland–Zirnbauer symmetry classification (10-fold way)

The **Altland–Zirnbauer (AZ) classification** organizes single-particle Hamiltonians by the presence or absence of time-reversal symmetry (TRS), particle-hole symmetry (PHS), and chiral/sublattice symmetry (CS). The 10 symmetry classes fall into three families: the three "standard" Wigner–Dyson classes (orthogonal, unitary, symplectic — no topology in 1D/2D except with CS), the four BdG classes (superconductors with TRS/PHS combinations), and the three chiral classes (sublattice symmetry). The classification predicts which topological invariants (Chern number, Z₂, winding number) can exist in each dimension and symmetry class — this is the periodic table of topological insulators and superconductors [D26-B125], [D26-B126], [D26-B55], [D26-B56].

## 4.3 Topology and geometry

### 4.3.1 Homotopy, homology; winding numbers; Chern numbers

**Homotopy** classifies maps between spaces up to continuous deformation; **homology** classifies holes in a space. In band theory, the Bloch Hamiltonian $H(\mathbf{k})$ defines a map from the Brillouin zone (a torus $T^d$) to the space of Hermitian matrices; the topology of this map is captured by **winding numbers** (1D) and **Chern numbers** (2D). The Chern number $C = (1/2\pi)\int \Omega\,d^2k$ is the first Chern class of the Berry-curvature bundle — it counts the number of times the occupied-state bundle wraps around the Bloch sphere [D26-B33], [D26-B82].

### 4.3.2 Berry phase formalism: connection, curvature, holonomy

The **Berry connection** $\mathbf{A}_n(\mathbf{k}) = i\langle u_n|\nabla_{\mathbf{k}}u_n\rangle$ is a U(1) gauge field on the Brillouin zone; the **Berry curvature** $\boldsymbol{\Omega}_n = \nabla\times\mathbf{A}_n$ is its field strength; the **holonomy** (Berry phase) around a closed loop is the Wilson loop $W = \exp(i\oint\mathbf{A}\cdot d\mathbf{k})$. The curvature is gauge-invariant and integrates to the Chern number; the connection is gauge-dependent but its holonomy around non-contractible loops is gauge-invariant modulo $2\pi$ [D26-B82], [D26-B155].

### 4.3.3 Wilson loops and Wilson loop spectra

The **Wilson loop** $W(\mathbf{k}_\parallel) = \mathcal{P}\exp\left(i\int A(k_\perp)dk_\perp\right)$ is the non-Abelian generalization of the Berry phase. Its eigenvalues $e^{i\theta_n(\mathbf{k}_\parallel)}$ — the **Wilson loop spectrum** — reveal the topology of the occupied subspace: a nontrivial winding of $\theta_n$ across the BZ signals a nontrivial Chern number or Z₂ invariant, and the Wilson loop eigenstates correspond to maximally localized Wannier functions. The Wilson loop spectrum is the modern tool for computing topological invariants in first-principles calculations [D26-B82], [D26-B56].

### 4.3.4 Fiber bundles and gauge fields (physics level; math proofs → D03)

The occupied-state bundle over the Brillouin zone is a **complex vector bundle**; the Berry connection is a **U(1) connection** on this bundle; the Berry curvature is its curvature. For degenerate bands, the structure group enlarges to U(N) and the connection becomes matrix-valued — this is the **non-Abelian Berry connection** relevant to topological semimetals and degenerate points. The Chern number is the first Chern class; higher Chern classes exist in higher dimensions. The mathematical theory of fiber bundles and characteristic classes is developed in PHYS-D03; here we use only the physics-level consequences (Level A; src: [D26-B82], [D26-B155]).

## 4.4 Statistical mechanics and field theory

### 4.4.1 Partition functions, ensembles (→ D07)

The **partition function** $Z = \mathrm{Tr}\,e^{-\beta H}$ (canonical) or $\mathcal{Z} = \mathrm{Tr}\,e^{-\beta(H-\mu N)}$ (grand canonical) generates all equilibrium thermodynamics: $F = -k_BT\ln Z$, $\langle O\rangle = -(1/\beta)\partial\ln Z/\partial\lambda$. The **ensembles** — microcanonical, canonical, grand canonical — are equivalent in the thermodynamic limit for short-range interactions; the grand canonical ensemble is the natural one for condensed matter because particle number is not fixed (Level A; src: [D26-B99] Plischke & Bergersen; [D26-B105] Huang; [D26-B106] Lifshitz–Pitaevskii; full treatment → PHYS-D07).

### 4.4.2 Landau mean-field theory mathematics

**Landau mean-field theory** expands the free energy in powers of the order parameter $\psi$:

$$F = F_0 + a(T-T_c)|\psi|^2 + b|\psi|^4 + \cdots, \tag{4.4}$$

with $a,b>0$ for a continuous transition. Minimization gives $|\psi|^2 = a(T_c-T)/(2b)$ for $T<T_c$ — the mean-field exponent $\beta = 1/2$. The theory is exact above the upper critical dimension $d_c$ but fails below it because it neglects fluctuations. The **Ginzburg–Landau** generalization adds gradient terms $|\nabla\psi|^2$ and is the basis of superconductivity phenomenology (Level A; src: [D26-B8]; [D26-B9]; [D26-B100]).

### 4.4.3 Renormalization group: real-space, momentum-shell, functional RG

The **renormalization group (RG)** systematically eliminates short-distance/short-time degrees of freedom, generating a flow in coupling-constant space. Three formulations are used in condensed matter:

- **Real-space RG** (Kadanoff block spin): coarse-grain the lattice by grouping spins into blocks; the block spin has effective couplings that flow under iteration [D26-B22].
- **Momentum-shell RG** (Wilson): integrate out shell by shell in momentum space; the flow equations $dg_i/d\ell = \beta_i(g)$ determine fixed points and critical exponents [D26-B23].
- **Functional RG** (Wetterich): a flow equation for the effective action $\Gamma_k$ as a function of an infrared cutoff $k$; it interpolates between mean-field ($k\to\Lambda$) and full theory ($k\to0$) and is the modern tool for fermionic systems [D26-B62] Shankar.

### 4.4.4 ε-expansion and fixed-point analysis

The **ε-expansion** treats the deviation from the upper critical dimension $d = 4-\epsilon$ as a small parameter and computes critical exponents as power series in $\epsilon$. For the Ising model, $\nu = 1/2 + \epsilon/12 + O(\epsilon^2)$, giving $\nu \approx 0.63$ at $\epsilon=1$ ($d=3$) — remarkably close to the exact value 0.630. The **fixed-point analysis** identifies the Gaussian fixed point (mean-field, unstable below $d_c$) and the Wilson–Fisher fixed point (nontrivial, stable below $d_c$) [D26-B100], [D26-B101], [D26-B102], [D26-B103].

### 4.4.5 Conformal field theory at criticality (introductory; proofs → D21)

At a critical point, the correlation length diverges and the theory becomes scale-invariant; in many cases it is also **conformal** — invariant under the full conformal group. **Conformal field theory (CFT)** classifies the possible critical theories by their central charge $c$ and operator content; the 2D minimal models $M(p,p')$ give the universality classes of the Ising ($c=1/2$), tricritical Ising ($c=7/10$), and Potts ($c=4/5$ for 3-state) models. CFT provides exact critical exponents, correlation functions, and universal amplitude ratios. The full mathematical development is deferred to PHYS-D21 [D26-B102], [D26-B103].

## 4.5 Many-body physics mathematics

### 4.5.1 Feynman diagrams and perturbation theory

**Feynman diagrams** organize the perturbation expansion of interacting systems. For fermions with a two-body interaction $V$, the diagrams are built from propagator lines $G_0$ and interaction vertices $V$; the linked-cluster theorem ensures only connected diagrams contribute to the free energy. The **Dyson equation** resums the self-energy to all orders; the **Bethe–Salpeter equation** resums two-particle correlations (particle–hole and particle–particle channels). Diagrammatic methods are exact in principle but require resummation or truncation in practice — they are the foundation of Fermi-liquid theory, BCS theory, and the GW approximation (Level A; src: [D26-B97], [D26-B98], [D26-B145]).

### 4.5.2 Bethe ansatz: coordinate and algebraic formulations

The **Bethe ansatz** is an exact method for solving 1D integrable models. In the **coordinate formulation**, the $N$-particle wavefunction is written as a superposition of plane waves with momenta $k_j$ determined by the **Bethe equations** — transcendental equations that quantize the allowed momenta. In the **algebraic formulation** (Yang–Baxter / quantum inverse scattering), the solution is organized by the $R$-matrix satisfying the Yang–Baxter equation, and the Bethe equations emerge from the diagonalization of the transfer matrix. Exact solutions exist for the 1D Heisenberg model [D26-B6], the 1D Hubbard model [D26-B180], and the Lieb–Liniger Bose gas; they give exact spectra, correlation functions, and thermodynamics (Level A; src: [D26-B6], [D26-B180]; full treatment → PHYS-D21).

### 4.5.3 Bosonization in 1D

**Bosonization** is the exact mapping of 1D fermions to 1D bosons (density waves). The fermion field $\psi(x)$ is written as $\psi(x) \sim e^{i\sqrt{\pi}\phi(x)}$ where $\phi$ is a bosonic field; the resulting theory is a Luttinger liquid with Hamiltonian $H = (v/2)\int [K(\partial_x\theta)^2 + K^{-1}(\partial_x\phi)^2]dx$, where $K$ is the Luttinger parameter controlling the interaction strength. All correlation functions are power laws with exponents determined by $K$ — there are no quasiparticles, only collective charge and spin modes (spin-charge separation). Bosonization is exact only in 1D; in higher dimensions it is approximate [D26-B181] Haldane; [D26-B79] Coleman.

### 4.5.4 DMFT self-consistency equations (physics level; numerics → D42)

**Dynamical mean-field theory (DMFT)** maps the lattice problem onto a single-impurity Anderson model in a self-consistent bath. The self-consistency condition is

$$G_{\mathrm{loc}}(i\omega_n) = \sum_{\mathbf{k}} \frac{1}{i\omega_n + \mu - \varepsilon_{\mathbf{k}} - \Sigma(i\omega_n)} = G_{\mathrm{imp}}(i\omega_n; \mathcal{G}_0^{-1}), \tag{4.5}$$

where $G_{\mathrm{imp}}$ is the impurity Green's function with Weiss field $\mathcal{G}_0$ and self-energy $\Sigma$ is identified with the impurity self-energy. DMFT is exact in infinite dimensions and becomes a good approximation in 3D; it captures the Mott transition, Kondo physics, and heavy-fermion behavior but misses nonlocal correlations (Level A; src: [D26-B84] Georges et al.; numerics → PHYS-D42).

### 4.5.5 Exact diagonalization, DMRG, QMC, tensor networks (physics regimes only)

The principal numerical methods for strongly correlated systems are:

- **Exact diagonalization (ED)**: diagonalize the full Hamiltonian in a truncated Hilbert space; exact but limited to ~$20$ sites for spin-$1/2$ [D26-B85].
- **DMRG/MPS/tensor networks**: variational methods based on matrix product states (1D) or projected entangled pair states (2D); DMRG is the method of choice for 1D gapped systems [D26-B85].
- **Quantum Monte Carlo (QMC)**: stochastic sampling of the path integral; sign-problem-free for bosons and for fermions at half-filling, but the sign problem limits general fermionic systems.
- **DMFT/cluster DMFT**: discussed above; cluster extensions restore some nonlocal correlations [D26-B84].

These methods are presented at landscape level; algorithmic detail is deferred to PHYS-D42 (Level A; src: [D26-B85], [D26-B84]).

## 4.6 Topology of quantum states

### 4.6.1 Topological invariants of band structures

The topological invariants of band structures are the Chern numbers $C_n$ (2D), the $\mathbb{Z}_2$ invariants (TRS systems), the winding numbers (1D chiral systems), and the mirror Chern numbers / rotation invariants (crystalline systems). They are computed from the Berry curvature or Wilson loop spectrum and are quantized to integers or $\mathbb{Z}_2$ values. The **periodic table** of topological insulators and superconductors (AZ classification) predicts which invariants exist in each dimension and symmetry class [D26-B33], [D26-B37], [D26-B40], [D26-B125], [D26-B126], [D26-B55], [D26-B56].

### 4.6.2 Entanglement entropy and topological entanglement entropy

The **entanglement entropy** $S_A = -\mathrm{Tr}\,\rho_A\ln\rho_A$ of a subsystem $A$ measures quantum correlations across the boundary. For a gapped phase in $d$ dimensions, $S_A = \alpha L^{d-1} - \gamma + \cdots$ where $L$ is the boundary length and $\gamma$ is the **topological entanglement entropy** — a universal constant that detects topological order. For the toric code, $\gamma = \ln 2$; for a Laughlin state at $\nu = 1/m$, $\gamma = \ln\sqrt{m}$. The topological entanglement entropy is robust against local perturbations and provides a bulk probe of topological order [D26-B130] Levin–Wen.

### 4.6.3 String-net models and Levin–Wen construction

**String-net models** are exactly solvable lattice models that realize topological order. The **Levin–Wen construction** associates a string-net wavefunction to a trivalent graph with edge labels from a fusion category; the ground state is a superposition of all string-net configurations satisfying local constraints at vertices. The model supports anyonic excitations whose fusion and braiding rules are determined by the input category — it is the general framework for constructing topological phases with prescribed anyon content [D26-B153] Levin–Wen; [D26-B129] Wen.

### 4.6.4 Anyon fusion and braiding rules

**Anyons** are point-like excitations in 2D with fractional statistics. Their properties are encoded in the **fusion rules** $a \times b = \sum_c N_{ab}^c c$ (which anyons can combine to form which) and the **braiding rules** (the unitary matrices implementing exchanges). For Abelian anyons, the braiding is a phase; for non-Abelian anyons, it is a matrix acting on a degenerate subspace. The **topological spin** $h_a$ satisfies $\theta_a = e^{2\pi i h_a}$; the **quantum dimension** $d_a$ measures the degeneracy contributed by anyon $a$. The complete set of fusion and braiding data defines a **modular tensor category** — the mathematical structure underlying topological quantum computation [D26-B42], [D26-B43], [D26-B57], [D26-B58], [D26-B152].

## 4.7 Numerical methods used in condensed matter physics (intro; methods → D42)

The numerical landscape for condensed matter physics is broad:

- **Exact diagonalization (ED)**: exact for small systems; benchmarks for all other methods [D26-B85].
- **DMRG/MPS/tensor networks**: state-of-the-art for 1D gapped systems; can handle hundreds of sites [D26-B85].
- **Quantum Monte Carlo (QMC)**: finite-temperature and ground-state methods; sign problem limits fermions [D26-B85].
- **DMFT/cluster DMFT**: dynamical mean-field for correlated electrons; exact in infinite dimensions [D26-B84].
- **GW approximation**: many-body perturbation theory for quasiparticle energies; builds on DFT [D26-B98].
- **TDDFT**: time-dependent DFT for excited states and optical response [D26-B98].
- **Functional RG**: flow equations for the effective action; fermionic systems [D26-B62].
- **Strong-coupling expansions**: high-temperature and strong-coupling series; complementary to weak-coupling methods [D26-B71].

Each method has a regime of validity: ED is exact but small; DMRG is 1D-gapped; QMC is finite-$T$ sign-problem-free; DMFT is infinite-dimensional; GW is weakly correlated; TDDFT is adiabatic; fRG is perturbative in some sense. The choice of method is dictated by the physics — dimension, coupling strength, temperature, and observable (Level A; src: [D26-B84], [D26-B85]; algorithms → PHYS-D42).

## Worked example — DMFT self-consistency for the Hubbard model

*(Physics-level illustration; no numerical solution attempted. Evidence level: Level A for the equations; Level B for the physical interpretation.)*

**Setup.** Consider the single-band Hubbard model on a 3D cubic lattice at half-filling, $U = 8t$ (strong coupling), $T = 0.05t$ (low temperature). We write down the DMFT self-consistency loop and estimate the quasiparticle weight $Z$.

**Step 1: Self-consistency condition.** The DMFT equations are:

$$G_{\mathrm{loc}}(i\omega_n) = \frac{1}{N}\sum_{\mathbf{k}} \frac{1}{i\omega_n + \mu - \varepsilon_{\mathbf{k}} - \Sigma(i\omega_n)} = G_{\mathrm{imp}}[\mathcal{G}_0^{-1}], \tag{W.1}$$

where $\varepsilon_{\mathbf{k}} = -2t(\cos k_x + \cos k_y + \cos k_z)$ is the tight-binding dispersion and $\mu$ is fixed by half-filling. The impurity Green's function $G_{\mathrm{imp}}$ is computed from the Anderson impurity model with Weiss field $\mathcal{G}_0^{-1}(i\omega_n) = i\omega_n + \mu - \Delta(i\omega_n)$, where $\Delta$ is the hybridization function.

**Step 2: Quasiparticle weight.** The quasiparticle residue is

$$Z = \left[1 - \frac{\partial \mathrm{Re}\,\Sigma(\omega)}{\partial\omega}\Big|_{\omega=0}\right]^{-1}. \tag{W.2}$$

At $U = 8t$ and half-filling, DMFT gives $Z \approx 0.1$–$0.2$ (Level B; typical values from Georges et al. [D26-B84]). The effective mass is $m^*/m = 1/Z \approx 5$–$10$ — moderately enhanced but not yet heavy-fermion.

**Step 3: Mott transition.** As $U$ increases, $Z \to 0$ at the Mott transition $U_c \approx 12t$ for the 3D cubic lattice at $T=0$ (Level B; DMFT predicts a first-order transition at finite $T$ and a crossover at $T=0$). The insulating phase has a gap $\Delta \approx U - 8t \approx 4t$ for $U = 12t$.

**Unit check:** All quantities are in units of $t$ (energy); $Z$ is dimensionless; $\Delta$ has units of energy. ✓

**Interpretation.** The DMFT loop illustrates the central idea of mean-field theories for correlated systems: replace the lattice by a self-consistent impurity, compute the impurity Green's function, extract the self-energy, and feed it back into the lattice Green's function. The quasiparticle weight $Z$ is the order parameter of the Mott transition — it vanishes continuously (or with a jump, depending on $T$) as the system goes insulating. DMFT is exact in infinite dimensions but approximate in 3D; cluster extensions restore nonlocal correlations [D26-B84].

## Figure description — RG flow in coupling-constant space

**Figure 4.1 (schematic).** *Renormalization-group flow for the 2D Ising model.* The horizontal axis is the reduced temperature $t = (T-T_c)/T_c$; the vertical axis is the reduced magnetic field $h = H/H_0$. The RG flow has two fixed points: the Gaussian fixed point $(0,0)$ — unstable in the $t$ direction, stable in the $h$ direction — and the Wilson–Fisher fixed point at $(t^*, h^*)$ — stable in both directions. The critical surface $t = 0$ flows to the Wilson–Fisher fixed point, giving the Ising critical exponents $\nu = 1$, $\eta = 1/4$ (exact in 2D). The flow away from the Gaussian fixed point is governed by the eigenvalues $y_t = 1/\nu = 1$ and $y_h = 15/8$; the scaling relations $\alpha + 2\beta + \gamma = 2$, $\gamma = \beta(\delta-1)$, $\nu d = 2-\alpha$ connect the exponents. This figure is the conceptual foundation for §§4.4.3–4.4.5; the same RG structure underlies the Kosterlitz–Thouless transition (with a line of fixed points instead of a single point) and quantum phase transitions (with $T$ replaced by a quantum control parameter).

---

## SESSION CONTINUITY RECORD

**Installment completed:** PHYS-D26-Inst-04.md — Part 4 complete: §§4.1 mathematical toolkit (Hilbert/Fock space [D26-B96], [D26-B97]; second quantization/CAR [D26-B97], [D26-B145]; Green's functions [D26-B94], [D26-B95], [D26-B98]; path integrals [D26-B67], [D26-B68]; complex analysis/Kramers–Kronig [D26-B82]), §§4.2 group theory (point/space groups [D26-B73], [D26-B107]; Lie groups [D26-B97], [D26-B68]; representation theory [D26-B68], [D26-B79]; Altland–Zirnbauer [D26-B125], [D26-B126], [D26-B55], [D26-B56]), §§4.3 topology/geometry (homotopy/Chern [D26-B33], [D26-B82]; Berry phase [D26-B82], [D26-B155]; Wilson loops [D26-B82], [D26-B56]; fiber bundles [D26-B82]), §§4.4 stat mech/field theory (partition functions [D26-B99], [D26-B105], [D26-B106]; Landau mean-field [D26-B8], [D26-B9]; RG [D26-B22], [D26-B23], [D26-B62]; ε-expansion [D26-B100]–[D26-B103]; CFT [D26-B102], [D26-B103]), §§4.5 many-body math (Feynman diagrams [D26-B97], [D26-B98], [D26-B145]; Bethe ansatz [D26-B6], [D26-B180]; bosonization [D26-B181], [D26-B79]; DMFT [D26-B84]; ED/DMRG/QMC/tensor networks [D26-B85], [D26-B84]), §§4.6 topology of quantum states (band invariants [D26-B33], [D26-B125], [D26-B126]; entanglement entropy [D26-B130]; string-net/Levin–Wen [D26-B153], [D26-B129]; anyon fusion/braiding [D26-B42], [D26-B43], [D26-B57], [D26-B58], [D26-B152]), §§4.7 numerical methods landscape [D26-B84], [D26-B85].

**Word count:** `4,308` words in this installment (recorded by `wc -w` at time of writing; target 9,000).

**Split point (binding for Installment 05):** Part 4 is now COMPLETE. Installment 05 begins **Part 5 — Fundamental Laws, Principles & Equations** per `plan/TOC_AND_ALLOCATION.md` (~9,000 words): §§5.1 conservation laws (charge/spin/energy/momentum/particle number, broken symmetries & Goldstone, Anderson–Higgs, Ward identities), §§5.2 electron liquid equations (Drude, Sommerfeld, Landau FL, Boltzmann), §§5.3 magnetic and correlation equations (Heisenberg/Ising/XY, Hubbard, t–J, Kondo, Anderson impurity, RKKY, superexchange, double exchange), §§5.4 superconductivity equations (BCS gap, GL, Josephson, Abrikosov, Anderson–Higgs), §§5.5 topological equations (Berry, Chern, TKNN, Z₂, Laughlin, composite fermions), §§5.6 critical phenomena equations (Landau free energy, scaling relations, KT RG, Wilson RG), §§5.7 disorder and localization equations (β(g), VRH, weak localization/UCF), §§5.8 equation catalog table.

**Next installment:** `installments/PHYS-D26-Inst-05.md` — Part 5 only (~9,000 words estimated). No Part 6 material begins until Installment 06.

**Open flags carried forward:** (i) CFT proofs deferred to PHYS-D21; entanglement proofs deferred to PHYS-D24; fiber-bundle mathematics deferred to PHYS-D03; numerical algorithms deferred to PHYS-D42 — these deferrals are stated inline. (ii) The DMFT worked example uses Level B estimates for $Z$ and $U_c$ — these are typical values from [D26-B84], not material-specific. (iii) The ε-expansion exponents are quoted to O(ε) only; higher-order terms are in [D26-B100]–[D26-B103]. (iv) Bibliography citation keys are drawn exclusively from `plan/BIBLIOGRAPHY.md`; no new references introduced. (v) The "periodic table" of topological phases is presented schematically; the full AZ table is in Part 13.
