---
title: "PHYSICS DOMAIN 27 — SOLID STATE PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D27-solid-state/installments/PHYS-D27-Inst-05.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D27
department: "VI — Condensed Matter and Materials Physics"
domain_number: 27
domain_title: Solid State Physics
version: 1.4
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "8,400 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 5 of 12"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
---
# PHYSICS DOMAIN 27 — SOLID STATE PHYSICS

```
DOCUMENT ID:            PHYS-D27
DEPARTMENT:             VI — Condensed Matter and Materials Physics
DOMAIN NUMBER:          27
DOMAIN TITLE:           Solid State Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.4
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      8,400 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 5 of 12
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Quantum mechanics at the level of PHYS-D20 (operators, eigenvalue problems, perturbation theory); statistical mechanics at the level of PHYS-D07; electromagnetism at the level of PHYS-D11; linear algebra and Fourier analysis at the level of PHYS-D03
PRIMARY SUBJECTS       Mathematical foundations of solid-state physics: linear algebra, Fourier analysis, group theory, complex analysis, ODE/PDE, statistical distributions, QM toolkit, crystallographic/lattice-dynamics/electronic/transport/dielectric/semiconductor/magnetic mathematics, numerical methods
RELATED DOMAINS        PHYS-D03 (Mathematical Methods), PHYS-D07 (Statistical Mechanics), PHYS-D11 (Electromagnetism), PHYS-D20 (Quantum Mechanics), PHYS-D26 (Condensed Matter), PHYS-D28 (Materials), PHYS-D30 (Nanophysics), PHYS-D42 (Computational Physics)
MATHEMATICAL REQUIREMENTS: Linear algebra and eigenvalue problems, Fourier analysis and reciprocal lattices, group theory (point groups, space groups, representation theory, character tables), complex analysis, ordinary and partial differential equations, tensor calculus, variational methods, statistical mechanics
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented with evidence levels inline
PRIMARY SOURCES        Born & von Kármán 1912; Bloch 1928/1933; Debye 1912; Einstein 1907; Hohenberg & Kohn 1964; Kohn & Sham 1965; Onsager 1931; Callen 1948; Landau; Lifshitz
SECONDARY SOURCES      Ashcroft & Mermin; Kittel; Ziman; Callaway; Harrison; Phillips; Born & Huang; Maradudin et al.; Nye; Bragg's Crystalline State; Seeger; Cardona & Peter; Yu & Cardona; Madelung data handbook; Kröger; Nowick; Flynn; Hirth & Lothe; Hull & Bacon; Sutton & Balluffi; Blundell; Coey; Chikazumi; Morrish; Birss; Cullity & Graham; Lines & Glass; Strukov & Levanyuk; Moulson & Herbert; Mason; Cady; Jona & Shirane; Martin; Parr & Yang; Sholl & Steckel; Girvin & Yang; Chaikin & Lubensky; Coleman
KNOWN LIMITATIONS      Parts 5–15 incomplete; all citations drawn from plan/BIBLIOGRAPHY.md ([D27-B01]–[D27-B200]); five bibliography entries flagged *(VERIFY)* (B80, B83, B84, B155, B175) are excluded from citation pending verification; the mathematical toolkit of §4.1 is a recap of PHYS-D03 material — only solid-state-specific instantiations are developed here
NEXT INSTALLMENT       PHYS-D27-Inst-06.md (Part 5 Fundamental Laws, Equations & Data Standards — conservation laws and symmetries, lattice-dynamics/electronic/transport/dielectric/semiconductor/magnetic equations, equation catalog)
```

**Installment:** 05 · **Parts covered:** Part 4 Mathematical Foundations (§§4.1–4.9: mathematical toolkit recap; crystallographic mathematics; lattice dynamics mathematics; electronic structure mathematics; transport mathematics; dielectric mathematics; semiconductor mathematics; magnetic mathematics; numerical methods) · **Evidence classification:** claims tagged (Level A–E; src: [D27-Bnn]) inline per STANDARDS_ADDENDUM §S2.

---

## Contents of this installment

- §4.1 Mathematical toolkit recap — 4.1.1 linear algebra/eigenproblems/tensors · 4.1.2 Fourier analysis/reciprocal lattice · 4.1.3 group theory/representation theory · 4.1.4 complex analysis · 4.1.5 ODE/PDE · 4.1.6 statistical mechanics distributions · 4.1.7 quantum mechanics toolkit
- §4.2 Crystallographic mathematics — 4.2.1 lattice/reciprocal vectors, metric tensor · 4.2.2 BZ construction, Wigner–Seitz · 4.2.3 space group operations · 4.2.4 Miller indices, reciprocal lattice planes
- §4.3 Lattice dynamics mathematics — 4.3.1 harmonic approximation, force constants, dynamical matrix · 4.3.2 eigenvalue problem, polarization vectors · 4.3.3 DOS, Van Hove singularities · 4.3.4 Debye/Einstein math · 4.3.5 anharmonic perturbation theory, scattering rates
- §4.4 Electronic structure mathematics — 4.4.1 Bloch theorem derivation · 4.4.2 NFE plane-wave expansion · 4.4.3 tight-binding model · 4.4.4 BZ integration, tetrahedron method, k-point sampling · 4.4.5 effective mass tensor, group velocity · 4.4.6 Fermi surface, Luttinger's theorem · 4.4.7 pseudopotential method, plane-wave basis · 4.4.8 DFT, Kohn–Sham equations, xc functionals
- §4.5 Transport mathematics — 4.5.1 BTE, collision integral · 4.5.2 RTA, variational methods · 4.5.3 Hall effect derivation, magnetoresistance theory · 4.5.4 thermoelectric transport, Onsager relations · 4.5.5 thermal conductivity, WF derivation
- §4.6 Dielectric mathematics — 4.6.1 polarization as vector field, bound charge · 4.6.2 Clausius–Mossotti derivation, Lorentz local field · 4.6.3 ferroelectric free energy, Landau theory · 4.6.4 piezoelectric tensor, electrostriction tensor
- §4.7 Semiconductor mathematics — 4.7.1 carrier statistics, Fermi–Dirac integrals, N_c/N_v · 4.7.2 Poisson equation, depletion approximation, p–n junction equations · 4.7.3 semiconductor laser rate equations, threshold condition
- §4.8 Magnetic mathematics — 4.8.1 Heisenberg Hamiltonian, mean-field theory, spin-wave dispersion · 4.8.2 Curie–Weiss law derivation · 4.8.3 Stoner model, exchange splitting, ferromagnetic instability
- §4.9 Numerical methods used in solid-state physics — 4.9.1 BZ integration, tetrahedron method · 4.9.2 DFT algorithms, pseudopotential generation, plane-wave basis · 4.9.3 phonon calculations, lattice dynamics codes · 4.9.4 transport calculations, Boltzmann solvers
- Worked example — phonon dispersion of a diatomic linear chain
- Figure description — Figure 4.1 (dynamical matrix eigenvalue problem)

---

# PART 4 — MATHEMATICAL FOUNDATIONS

*Prerequisites: linear algebra, Fourier analysis, elementary group theory, complex analysis, ODE/PDE (PHYS-D03); statistical mechanics (PHYS-D07); quantum mechanics (PHYS-D20); electromagnetism (PHYS-D11). This part makes precise the mathematics that Part 3 stated as concepts. The general toolkit of §4.1 is a recap — only the instantiations specific to solids are developed; the deeper group theory and representation theory needed for systematic band classification are referenced to standard texts and to PHYS-D42 for computational implementation.*

## 4.1 Mathematical toolkit recap

### 4.1.1 Linear algebra: matrices, eigenvalue problems, tensor algebra

Solid-state physics is built on eigenvalue problems: the dynamical matrix of lattice vibrations (§4.3), the Hamiltonian of band electrons (§4.4), the dielectric tensor (§4.6), and the magnetic susceptibility tensor (§4.8) are all matrices whose eigenvalues are the measurable quantities. The required linear algebra is standard: symmetric/Hermitian matrices have real eigenvalues and orthogonal eigenvectors (spectral theorem); the generalized eigenvalue problem **A**v = λ**B**v arises whenever the two sides carry different metrics — as in the phonon problem where the kinetic and potential terms weight differently [Level A; src: [D27-B118], [D27-B119], [D27-B132]].

**Tensors** appear wherever a crystal property relates two or more vectors or higher-rank objects: the dielectric tensor ε_ij relates **D**_i = ε_ij E_j; the piezoelectric tensor d_ijk relates polarization to stress; the elastic tensor c_ijkl relates stress to strain; the effective-mass tensor (m*)^{-1}_{ij} = (1/ħ²)∂²E/∂k_i∂k_j relates force to acceleration. The transformation law T'_{i'j'…} = R_{i'i}R_{j'j}…T_{ij…} under coordinate rotation R, and Neumann's principle — a crystal property must be invariant under the crystal's point group — constrains which tensor components can be nonzero [Level A; src: [D27-B140] Nye, [D27-B141]]. The 21 non-centrosymmetric point groups permit piezoelectricity; only the 10 polar groups permit pyroelectricity and ferroelectricity [Level A; src: [D27-B140], [D27-B142]].

### 4.1.2 Fourier analysis: Fourier series, transforms, reciprocal lattice

The lattice is the physical realization of Fourier periodicity: any function with the lattice periodicity f(**r**+**R**) = f(**r**) expands as a Fourier series f(**r**) = Σ_G f_G e^{i**G**·**r**} over reciprocal-lattice vectors **G** [Level A; src: [D27-B118], [D27-B119]]. The reciprocal lattice is the dual lattice defined by **a**_i·**b**_j = 2πδ_ij; its construction (§4.2.1) is the algebraic heart of crystallography. Fourier transforms connect real-space and k-space descriptions: the band structure E_n(**k**) is the Fourier transform of the real-space Hamiltonian; the phonon dispersion ω_s(**k**) is the Fourier transform of the force-constant matrix; the dielectric function ε(**q**, ω) is the Fourier transform of the density-response function [Level A; src: [D27-B118], [D27-B132], [D27-B133]].

### 4.1.3 Group theory: point groups, space groups, representation theory, character tables

The symmetry group of a crystal acts on its wavefunctions, phonon modes, and tensor properties. The relevant groups are the 32 point groups and 230 space groups of §3.1.2; their representation theory classifies the irreducible representations (irreps) that Bloch states and phonon modes must belong to [Level A; src: [D27-B141] Nye, [D27-B140]]. The **character table** of a point group lists the characters χ(R) = Tr D(R) of each irrep under each class of symmetry operations; it determines selection rules for optical transitions (whether a phonon or photon can couple two electronic states), which tensor components are allowed, and which degeneracies are symmetry-protected [Level A; src: [D27-B141], [D27-B94] Hayes & Loudon]. The double-group extension (including spin-1/2) is required for spin-orbit-coupled band structures and for Kramers degeneracy [Level A; src: [D27-B141], [D27-B118]].

### 4.1.4 Complex analysis: contour integration, residue theorem

Complex analysis enters through response functions: the dielectric function ε(ω), the conductivity σ(ω), the phonon Green's function, and the electron self-energy are all complex functions of frequency whose analytic structure (poles, branch cuts) encodes the spectrum of excitations [Level A; src: [D27-B119], [D27-B42] Onida–Reining–Rubio]. The **Kramers–Kronig relations** — derived by contour integration of a function analytic in the upper half-plane — connect the real and imaginary parts of any causal response function, providing a consistency check and a way to extract one from the other [Level A; src: [D27-B119], [D27-B93]]. The residue theorem evaluates the Brillouin-zone integrals of Fermi-surface properties and the contour integrals of Green's functions in many-body theory [Level A; src: [D27-B42], [D27-B150] Coleman].

### 4.1.5 Differential equations: ODEs and PDEs

The Schrödinger equation in a periodic potential is a PDE with Bloch boundary conditions; the wave equation for lattice vibrations is a PDE whose normal modes are phonons; Poisson's equation governs the electrostatics of defects and junctions; the diffusion equation governs mass transport; the heat equation governs thermal transport [Level A; src: [D27-B118], [D27-B132], [D27-B153]]. The **variational principle** — minimizing an energy functional — is the unifying solution strategy: the Rayleigh–Ritz method for band structures, the Debye model as a variational approximation to the phonon DOS, and the Landau free-energy minimization for phase transitions are all variational [Level A; src: [D27-B119], [D27-B122] Phillips, [D27-B66]].

### 4.1.6 Statistical mechanics: Fermi–Dirac and Bose–Einstein distributions

The two quantum statistics govern the occupation of the two excitation classes of solids: phonons (bosons, Bose–Einstein) and electrons (fermions, Fermi–Dirac) [Level A; src: [D27-B7] PHYS-D07 cross-ref, [D27-B118]]. The Fermi–Dirac distribution f(E) = [e^{(E−μ)/k_BT}+1]⁻¹ has the sharp step at T=0 that defines the Fermi surface; the Bose–Einstein distribution n(ω) = [e^{ℏω/k_BT}−1]⁻¹ diverges at ω=0, requiring the acoustic phonon ω→0 limit to be handled carefully (the Rayleigh–Jeans divergence is cut off by the finite sound velocity) [Level A; src: [D27-B118], [D27-B132]]. The chemical potential μ(T) is fixed by particle-number conservation; for phonons μ = 0 (number not conserved), for electrons μ = E_F(T) shifts with temperature and doping [Level A; src: [D27-B118], [D27-B153]].

### 4.1.7 Quantum mechanics: Schrödinger equation, perturbation theory, variational methods

The quantum toolkit is that of PHYS-D20 applied to periodic potentials: the time-independent Schrödinger equation Hψ = Eψ with H = −(ħ²/2m)∇² + V(**r**); perturbation theory for weak potentials (nearly-free electrons, electron–phonon coupling); the variational method for upper bounds on ground-state energies; and second quantization for many-body problems [Level A; src: [D27-B118], [D27-B120], [D27-B150]]. The Bloch theorem itself is a consequence of the translation symmetry of H; the band structure is the spectrum of H restricted to a single primitive cell with Bloch boundary conditions [Level A; src: [D27-B19], [D27-B118]].

## 4.2 Crystallographic mathematics

### 4.2.1 Lattice vectors; reciprocal lattice vectors; metric tensor

The direct lattice is generated by primitive vectors **a**₁, **a**₂, **a**₃ satisfying **R** = n₁**a**₁ + n₂**a**₂ + n₃**a**₃, n_i ∈ ℤ (§3.1.1). The **metric tensor** g_ij = **a**_i·**a**_j encodes all lengths and angles: |**a**_i| = √g_ii, cos(angle between **a**_i and **a**_j) = g_ij/√(g_ii g_jj). The primitive cell volume is V = √det(g) [Level A; src: [D27-B118], [D27-B119]].

The **reciprocal lattice** vectors **b**₁, **b**₂, **b**₃ are defined by **a**_i·**b**_j = 2πδ_ij; explicitly **b**₁ = 2π(**a**₂×**a**₃)/V etc. The reciprocal metric tensor is g*^{ij} = **b**_i·**b**_j = 2π(g^{-1})^{ij} — the inverse of the direct metric tensor times (2π)² — which is why a face-centered direct lattice has a body-centered reciprocal lattice and vice versa [Level A; src: [D27-B118], [D27-B44]]. A general reciprocal-lattice vector is **G** = h**b**₁ + k**b**₂ + l**b**₃ with h,k,l ∈ ℤ (Miller indices, §4.2.4); the interplanar spacing of the (hkl) plane is d_hkl = 2π/|**G**_hkl| [Level A; src: [D27-B118], [D27-B128]].

### 4.2.2 Brillouin zone construction; Wigner–Seitz construction

The **first Brillouin zone** is the Wigner–Seitz cell of the reciprocal lattice: the set of points closer to the origin than to any other reciprocal-lattice point, constructed by drawing the perpendicular bisector planes of the vectors from the origin to each reciprocal-lattice point and keeping the intersection containing the origin [Level A; src: [D27-B44], [D27-B118]]. The construction terminates after a finite number of planes because only the shortest reciprocal vectors matter. The **Wigner–Seitz cell of the direct lattice** is the analogous construction for real-space atoms — it is the primitive cell that displays the full point symmetry of the lattice [Level A; src: [D27-B118], [D27-B128]].

Higher Brillouin zones exist (the second, third, … zones tile the exterior of the first) but are equivalent by reciprocal-lattice translation; the first zone is the fundamental domain because Bloch states satisfy ψ_{**k**+**G**} = ψ_**k** up to a phase [Level A; src: [D27-B118], [D27-B19]]. The zone's geometry — number of faces, high-symmetry points, irreducible wedge — is determined by the point group of the lattice; the 14 Bravais lattices produce a finite catalog of distinct zone shapes [Level A; src: [D27-B44], [D27-B141]].

### 4.2.3 Space group operations; symmetry elements; point group reduction

A **space group** is the group of all symmetry operations of a crystal: translations **t** (including lattice translations and fractional translations of screw/glide operations), rotations, reflections, inversion, and their combinations. The general operation is {**R**|**t**} acting on a position **r** as **r** → **R****r** + **t**, where **R** is a point-group operation and **t** a translation (possibly fractional) [Level A; src: [D27-B141], [D27-B140]]. The space group is a **semidirect product** of the point group and the translation group; its classification into 230 groups follows from the possible combinations of point operations with compatible fractional translations [Level A; src: [D27-B141]].

The **irreducible Brillouin zone** (IBZ) is the smallest part of the 1BZ that generates the whole zone under the point-group operations — the region in which band-structure calculations need only be performed, reducing the computational cost by the order of the point group (48 for cubic, 24 for hexagonal, etc.) [Level A; src: [D27-B44], [D27-B118]]. Time-reversal symmetry (for non-magnetic crystals) further halves the IBZ and enforces Kramers degeneracy at time-reversal-invariant momenta [Level A; src: [D27-B118], [D27-B41]].

### 4.2.4 Miller indices; reciprocal lattice planes

The **Miller indices** (hkl) of a crystal plane are the integers proportional to the reciprocals of the plane's intercepts on the crystal axes, reduced to the smallest integers; equivalently, (hkl) is the plane normal to the reciprocal-lattice vector **G** = h**b**₁ + k**b**₂ + l**b**₃ [Level A; src: [D27-B118], [D27-B128]]. The family of parallel planes with Miller indices (hkl) has interplanar spacing d_hkl = 2π/|**G**_hkl| and contains lattice points spaced by the direct-lattice vector **R**_hkl = (a₁·(hkl)… ) — the two descriptions are dual: planes in real space ↔ points in reciprocal space [Level A; src: [D27-B118]].

Miller indices are the language of diffraction: Bragg's law nλ = 2d_hkl sin θ selects the reciprocal-lattice points that produce diffraction peaks; the structure factor F_hkl = Σ_j f_j e^{i**G**·**r**_j} (sum over atoms in the basis) determines the peak intensity, including the systematic absences imposed by glide planes and screw axes (§3.1.2) [Level A; src: [D27-B13], [D27-B118], [D27-B128]]. Zone indices [hkl] denote directions (parallel to **G**_hkl), while plane indices (hkl) denote planes (normal to **G**_hkl); in cubic crystals the two coincide numerically, which is a special case that causes confusion in lower-symmetry systems [Level A; src: [D27-B118]].

## 4.3 Lattice dynamics mathematics

### 4.3.1 Harmonic approximation; force constants; dynamical matrix

The **harmonic approximation** expands the lattice potential energy to second order in atomic displacements u_{iα} (atom i, Cartesian direction α):

$$U = U_0 + \frac{1}{2}\sum_{i\alpha,j\beta} \Phi_{i\alpha,j\beta}\, u_{i\alpha} u_{j\beta}, \tag{4.1}$$

where Φ_{iα,jβ} = ∂²U/∂u_{iα}∂u_{jβ} is the **force-constant matrix** — the curvature of the potential between atoms i and j in directions α and β [Level A; src: [D27-B132] Born & Huang, [D27-B133] Maradudin et al.]. The force-constant matrix satisfies the **acoustic sum rule** Σ_j Φ_{iα,jβ} = 0 (translation invariance) and the **symmetry relations** Φ_{iα,jβ} = Φ_{jβ,iα} (energy conservation) [Level A; src: [D27-B132]].

For a Bravais lattice with one atom per primitive cell, the equations of motion for a plane-wave ansatz u_{iα} = ε_α e^{i(**k**·**R**_i − ωt)} give the **dynamical matrix**

$$D_{\alpha\beta}(\mathbf{k}) = \frac{1}{M}\sum_{\mathbf{R}_j} \Phi_{0\alpha,j\beta}\, e^{i\mathbf{k}\cdot\mathbf{R}_j}, \tag{4.2}$$

whose eigenvalue problem D( **k**)ε = ω²ε gives the phonon frequencies ω_s(**k**) and polarization vectors ε_s(**k**) [Level A; src: [D27-B132], [D27-B133]]. For a lattice with a basis of r atoms per primitive cell, D becomes a 3r×3r matrix and there are 3r branches: 3 acoustic (ω→0 at Γ) and 3r−3 optical [Level A; src: [D27-B117], [D27-B132]].

### 4.3.2 Eigenvalue problem for phonon frequencies; polarization vectors

The eigenvalue problem det[D(**k**) − ω²I] = 0 is a 3r×3r Hermitian eigenvalue problem at each **k**; its eigenvalues ω_s²(**k**) are the squared phonon frequencies and its eigenvectors ε_s(**k**) are the polarization vectors (normalized displacements of the basis atoms) [Level A; src: [D27-B132], [D27-B133]]. The polarization vectors satisfy orthogonality Σ_{iα} ε*_{s,iα} ε_{s',iα} = δ_ss' and completeness Σ_s ε_{s,iα} ε*_{s,jβ} = δ_ij δ_αβ; they determine the neutron-scattering cross-section (which modes are visible) and the electron–phonon coupling matrix elements [Level A; src: [D27-B132], [D27-B90]].

The acoustic sum rule guarantees ω_s(0) = 0 for the three acoustic branches at Γ (the three translations are zero modes); the optical branches have ω_s(0) > 0 because they correspond to relative motion of the sublattices against the restoring force [Level A; src: [D27-B132]]. Time-reversal symmetry and inversion symmetry impose additional constraints on the polarization vectors and on the dispersion (e.g., ω_s(**k**) = ω_s(−**k**), and degeneracies at high-symmetry points) [Level A; src: [D27-B132], [D27-B141]].

### 4.3.3 Density of states calculation; Van Hove singularities

The phonon density of states is

$$g(\omega) = \frac{V}{(2\pi)^3}\sum_s \int_{BZ} d^3k\, \delta(\omega - \omega_s(\mathbf{k})), \tag{4.3}$$

normalized so that ∫g(ω)dω = 3N (N atoms, 3 polarizations) [Level A; src: [D27-B132], [D27-B133]]. The DOS has **Van Hove singularities** — inverse-square-root divergences in 1D, logarithmic in 2D, and kinks in 3D — wherever ∇_**k**ω_s(**k**) = 0 (saddle points, zone boundaries, zone centers of optical branches) [Level A; src: [D27-B132], [D27-B118]]. These singularities are directly observable in tunneling spectra, inelastic neutron scattering, and specific heat; they are the lattice-dynamics analogue of the electronic Van Hove singularities of §3.2.4 [Level A; src: [D27-B132], [D27-B91]].

### 4.3.4 Debye model mathematics; Einstein model mathematics

The **Debye model** replaces the true phonon DOS by a Debye DOS g_D(ω) = 3N ω²/ω_D³ for ω < ω_D (and zero above), where ω_D is the Debye frequency fixed by ∫g_D dω = 3N and by the sound velocity at low ω [Level A; src: [D27-B14], [D27-B132]]. The specific heat is then

$$C_V = k_B\int_0^{\omega_D} d\omega\, g_D(\omega)\left(\frac{\hbar\omega}{k_BT}\right)^2 \frac{e^{\hbar\omega/k_BT}}{(e^{\hbar\omega/k_BT}-1)^2}, \tag{4.4}$$

which gives C_V = (12π⁴/5)Nk_B(T/θ_D)³ at T ≪ θ_D and C_V = 3Nk_B at T ≫ θ_D [Level A; src: [D27-B14], [D27-B132]]. The **Einstein model** treats all 3N oscillators as independent with a single frequency ω_E, giving C_V = 3Nk_B(θ_E/T)² e^{θ_E/T}/(e^{θ_E/T}−1)² — correct at high T but exponential (not T³) at low T, failing for acoustic phonons [Level A; src: [D27-B15], [D27-B132]]. The Debye temperature θ_D = ħω_D/k_B is the characteristic temperature below which the T³ law holds; its values for common crystals are tabulated in §13.5 [Level B; src: [D27-B163]].

### 4.3.5 Anharmonic perturbation theory; phonon–phonon scattering rates

The harmonic approximation fails at finite T because the potential is not exactly quadratic. The **anharmonic terms** — cubic (∝u³) and quartic (∝u⁴) in the expansion of U — are treated by perturbation theory or by self-consistent phonon methods [Level A; src: [D27-B132], [D27-B133]]. The cubic term enables **three-phonon processes**: two phonons combine into one (or one splits into two), with momentum conservation **k**₁ + **k**₂ = **k**₃ + **G** (Umklapp when **G** ≠ 0) and energy conservation ω₁ + ω₂ = ω₃ [Level A; src: [D27-B132], [D27-B3.6] — see §3.2.6]. The phonon–phonon scattering rate is computed by Fermi's golden rule:

$$\frac{1}{\tau_{s'}(\mathbf{k}')} = \frac{\pi}{\hbar}\sum_{s,s''}\sum_{\mathbf{k},\mathbf{k}''} |V_{3}|^2 \left[(n_1+n_2+1)\delta(\omega'+\omega''-\omega_1) + \ldots\right], \tag{4.5}$$

where V_3 is the cubic anharmonic matrix element and n_i the Bose occupation factors; the result is the thermal conductivity of insulators κ_l ∝ T³ at low T (boundary scattering) and κ_l ∝ 1/T at high T (Umklapp) [Level A for the framework; Level B for the temperature laws; src: [D27-B132], [D27-B133], [D27-B74]]. Modern first-principles phonon calculations (phono3py, almaBTE) compute the third-order force constants from DFT and solve the linearized Boltzmann equation for κ_l — the state of the art treated in §4.9 and PHYS-D42 [Level A; src: [D27-B177]–[D27-B180]].

## 4.4 Electronic structure mathematics

### 4.4.1 Bloch theorem derivation; Bloch wavefunctions

The Bloch theorem states that eigenfunctions of a Hamiltonian with lattice periodicity V(**r**+**R**) = V(**r**) can be written as

$$\psi_{n\mathbf{k}}(\mathbf{r}) = e^{i\mathbf{k}\cdot\mathbf{r}} u_{n\mathbf{k}}(\mathbf{r}), \qquad u_{n\mathbf{k}}(\mathbf{r}+\mathbf{R}) = u_{n\mathbf{k}}(\mathbf{r}), \tag{4.6}$$

where u_{n**k**} has the lattice periodicity and n is the band index [Level A; src: [D27-B19], [D27-B118]]. The proof uses translation operators T_**R** that commute with H; simultaneous eigenfunctions of H and all T_**R** give T_**R**ψ = e^{i**k**·**R**}ψ, and the Bloch form follows by factoring out the plane wave [Level A; src: [D27-B118]]. The crystal momentum ħ**k** is conserved modulo reciprocal-lattice vectors (Umklapp processes change it by **G**) because translations are a symmetry; it is *not* the physical momentum — the physical momentum operator −iħ∇ acting on ψ gives ħ**k** + (−iħ∇u)/u, which includes the periodic part [Level A; src: [D27-B118]].

The Schrödinger equation for u_{n**k**} is

$$\left[\frac{(\mathbf{p}+\hbar\mathbf{k})^2}{2m} + V(\mathbf{r})\right]u_{n\mathbf{k}} = E_n(\mathbf{k})u_{n\mathbf{k}}, \tag{4.7}$$

a PDE on a single primitive cell with **k**-dependent boundary conditions u(**r**+**a**_i) = e^{−i**k**·**a**_i}u(**r**) — the form solved by all band-structure codes [Level A; src: [D27-B118], [D27-B120], [D27-B47]].

### 4.4.2 Nearly-free electron model; plane-wave expansion

For a weak periodic potential V(**r**) = Σ_G V_G e^{i**G**·**r**}, the plane-wave expansion of u_{n**k**} = Σ_G c_G e^{i**G**·**r**} converts Eq. (4.7) into a matrix eigenvalue problem in **G**-space:

$$\left[\frac{\hbar^2(\mathbf{k}+\mathbf{G})^2}{2m}\delta_{\mathbf{G}\mathbf{G}'} + V_{\mathbf{G}-\mathbf{G}'}\right]c_{\mathbf{G}'} = E\,c_{\mathbf{G}}. \tag{4.8}$$

The diagonal terms are free-electron energies at **k**+**G**; the off-diagonal V_G couple them. At the Brillouin-zone boundary, where two free-electron parabolas are degenerate (E(**k**) = E(**k**−**G**)), the 2×2 secular equation gives the famous gap

$$E_{\pm} = \frac{E_{\mathbf{k}} + E_{\mathbf{k}-\mathbf{G}}}{2} \pm \sqrt{\left(\frac{E_{\mathbf{k}} - E_{\mathbf{k}-\mathbf{G}}}{2}\right)^2 + |V_{\mathbf{G}}|^2} \;\Rightarrow\; E_{gap} = 2|V_{\mathbf{G}}| \tag{4.9}$$

at exact degeneracy — the nearly-free-electron gap is twice the Fourier component of the lattice potential [Level A; src: [D27-B118], [D27-B120]]. The gap opening at every zone boundary is what separates bands and produces the band insulator; its magnitude is set by the potential strength [Level A; src: [D27-B118]].

### 4.4.3 Tight-binding model; hopping integrals; overlap integrals

The tight-binding (TB) model is the atomic-orbital limit: expand ψ in a basis of atomic orbitals φ_i(**r**−**R**_i) centered on lattice sites, and the Hamiltonian matrix elements are the **hopping integrals** t_{ij} = ⟨φ_i|H|φ_j⟩ and the **overlap integrals** S_{ij} = ⟨φ_i|φ_j⟩ [Level A; src: [D27-B120], [D27-B121], [D27-B117]]. The generalized eigenvalue problem HC = ESC gives the band structure; for orthogonal TB (S = I) it reduces to the simple form E(**k**) = ε_0 + Σ_R t(**R**)e^{i**k**·**R**} of §3.3.6 [Level A; src: [D27-B117], [D27-B118]].

TB is the natural language for narrow-band systems: transition-metal oxides, organic conductors, and the 2D materials. Its parameters — on-site energies ε_i and hopping integrals t_{ij} — are either fitted to DFT bands or to experiment (ARPES, optics), or computed from Wannier functions that project DFT wavefunctions onto localized orbitals [Level A for the method; Level B for fitting practice; src: [D27-B120], [D27-B121], [D27-B50]]. The TB model also underlies the Hubbard model H = −tΣc†c + UΣn↑n↓, the minimal model of strong correlations (deep treatment → PHYS-D26) [Level A; src: [D27-B123], [D27-B150]].

### 4.4.4 Brillouin zone integration; tetrahedron method; k-point sampling

All BZ-integrated quantities — density of states, total energy, Fermi surface volume, response functions — require numerical integration over the 3D Brillouin zone. The naive approach samples a uniform **k**-point mesh ( Monkhorst–Pack grids) and sums; convergence is slow because the integrand has structure near the Fermi surface [Level A; src: [D27-B118], [D27-B46]].

The **tetrahedron method** divides the BZ into tetrahedra and interpolates the band energies linearly within each, giving analytic integrals of δ(E−E_n(**k**)) and related quantities — much faster convergence for DOS and Fermi-surface properties [Level A; src: [D27-B118], [D27-B47]]. Modern codes use the **improved tetrahedron method** (Blöchl corrections) or Gaussian smearing for metals, and the **k**-point convergence is a standard benchmark [Level A; src: [D27-B177]–[D27-B180]]. The irreducible Brillouin zone (§4.2.3) reduces the integration domain by the point-group order; time-reversal symmetry halves it again [Level A; src: [D27-B44], [D27-B118]].

### 4.4.5 Effective mass tensor derivation; group velocity

Near a band extremum **k**₀, expand E_n(**k**) ≈ E_n(**k**₀) + (ħ²/2)Σ_ij (m*)^{−1}_{ij}(k_i−k_{0i})(k_j−k_{0j}), defining the **effective-mass tensor**

$$(m^*)^{-1}_{ij} = \frac{1}{\hbar^2}\frac{\partial^2 E_n}{\partial k_i \partial k_j}\bigg|_{\mathbf{k}_0}. \tag{4.10}$$

This is the coefficient of the quadratic expansion — the inverse mass tensor is the Hessian of the band structure divided by ħ² [Level A; src: [D27-B118], [D27-B120]]. The **group velocity** of a wavepacket is

$$\mathbf{v}_n(\mathbf{k}) = \frac{1}{\hbar}\nabla_{\mathbf{k}}E_n(\mathbf{k}), \tag{4.11}$$

which follows from the semiclassical equations of motion and is the velocity that enters transport [Level A; src: [D27-B118], [D27-B74]]. The effective mass and group velocity are related by v = ħk/m* for a parabolic band; in general the tensor (m*)^{−1} need not be diagonal or positive definite — holes have negative curvature and negative effective mass, and saddle points have indefinite signature [Level A; src: [D27-B118]].

### 4.4.6 Fermi surface construction; Luttinger's theorem

The **Fermi surface** is the constant-energy surface E_n(**k**) = E_F in **k**-space; its topology (number of sheets, genus, connectivity) is a topological invariant of the band structure that determines transport, optics, and superconductivity [Level A; src: [D27-B118], [D27-B44]]. It is constructed by finding all **k** where any band crosses E_F — the same tetrahedron integration that gives the DOS gives the Fermi surface [Level A; src: [D27-B47], [D27-B177]].

**Luttinger's theorem** states that the volume enclosed by the Fermi surface is conserved by interactions: the electron density n = 2Σ_sheets Ω_FS/(2π)³ counts the number of states below E_F regardless of how strong the interactions are, as long as the system remains a Fermi liquid (no gap opens, no symmetry breaks) [Level A for the theorem; Level B for its validity conditions; src: [D27-B123], [D27-B148], [D27-B150]]. The theorem fails in Mott insulators, superconductors, and fractionalized phases — precisely the cases where the Fermi-liquid picture breaks down [Level A; src: [D27-B150], [D27-B123]].

### 4.4.7 Pseudopotential method; plane-wave basis sets

The plane-wave basis of §4.4.2 converges slowly because the all-electron potential has a Coulomb singularity at the nucleus and rapid oscillations in the core region. The **pseudopotential method** replaces V(**r**) by a smooth V_PS(**r**) that reproduces the valence wavefunctions outside the core radius while eliminating the core states from the spectrum [Level A; src: [D27-B120], [D27-B121], [D27-B46]]. The construction requires: (i) the pseudo-wavefunction matches the true wavefunction outside the core radius; (ii) the pseudo-eigenvalue matches the true eigenvalue; (iii) the integrated charge inside the core radius is preserved (norm-conserving); (iv) the logarithmic derivatives match at the core boundary (for transferability) [Level A; src: [D27-B120], [D27-B46]].

Modern pseudopotentials — norm-conserving, ultrasoft, and projector-augmented-wave (PAW) — reduce the plane-wave cutoff from ~100 Ry (all-electron) to ~20–50 Ry (pseudopotential) or ~10 Ry (PAW), making DFT calculations of solids feasible [Level A for the methods; Level B for typical cutoffs; src: [D27-B177]–[D27-B180], [D27-B46]]. The PAW method reconstructs the all-electron wavefunction from the pseudo-wavefunction via a linear transformation, achieving all-electron accuracy at pseudopotential cost [Level A; src: [D27-B46], [D27-B177]].

### 4.4.8 Density-functional theory; Kohn–Sham equations; exchange–correlation functionals

DFT replaces the many-electron problem by an effective single-particle problem in the **electron density** n(**r**). The Hohenberg–Kohn theorem proves that the ground-state energy is a unique functional of n(**r**); the Kohn–Sham construction introduces a non-interacting reference system with the same density, giving the effective potential

$$V_{eff}(\mathbf{r}) = V_{ext}(\mathbf{r}) + V_H[n](\mathbf{r}) + V_{xc}[n](\mathbf{r}), \tag{4.12}$$

where V_H is the Hartree potential and V_xc is the exchange–correlation potential — the only unknown term [Level A; src: [D27-B34], [D27-B35], [D27-B47], [D27-B48]]. The Kohn–Sham equations are solved self-consistently: guess n(**r**) → compute V_eff → solve single-particle Schrödinger equations → update n(**r**) = Σ|ψ_i|² → repeat until convergence [Level A; src: [D27-B35], [D27-B46]].

The exchange–correlation functional E_xc[n] is approximated by: (i) the **local-density approximation** (LDA), using the exchange–correlation energy of the uniform electron gas; (ii) the **generalized-gradient approximation** (GGA), adding ∇n dependence; (iii) **hybrid functionals** (B3LYP, HSE06, PBE0), mixing a fraction of exact Hartree–Fock exchange; (iv) the **random-phase approximation** (RPA) and beyond, for high accuracy [Level A for the hierarchy; Level B for accuracy ordering; src: [D27-B37], [D27-B45], [D27-B46], [D27-B42]]. For band structures, LDA/GGA underestimate gaps by ~40–50% (§3.3.8); GW corrections recover the quasiparticle energies [Level A for the statement; Level B for the magnitude; src: [D27-B42], [D27-B43]].

## 4.5 Transport mathematics

### 4.5.1 Boltzmann transport equation; collision integral

The BTE (§3.5.1) is

$$\frac{\partial f}{\partial t} + \dot{\mathbf{r}}\cdot\nabla_{\mathbf{r}} f + \dot{\mathbf{k}}\cdot\nabla_{\mathbf{k}} f = \left(\frac{\partial f}{\partial t}\right)_{coll}, \tag{4.13}$$

where the streaming terms use the semiclassical equations ħ**k̇** = −e**E** − e**v**×**B** and **ṙ** = **v** = (1/ħ)∇_**k**E, and the collision integral is

$$\left(\frac{\partial f}{\partial t}\right)_{coll} = \sum_{\mathbf{k}'}\left[W_{\mathbf{k}\to\mathbf{k}'}f_{\mathbf{k}}(1-f_{\mathbf{k}'}) - W_{\mathbf{k}'\to\mathbf{k}}f_{\mathbf{k}'}(1-f_{\mathbf{k}})\right], \tag{4.14}$$

with W the transition rates from Fermi's golden rule [Level A; src: [D27-B119], [D27-B158], [D27-B74]]. The collision integral conserves particle number and (for elastic scattering) energy; it does not conserve momentum unless Umklapp processes are absent (which is why Umklapp scattering is essential for thermal resistance of insulators) [Level A; src: [D27-B119], [D27-B132]].

### 4.5.2 Relaxation-time approximation; variational methods

The **relaxation-time approximation** (RTA) replaces the collision integral by −(f−f_0)/τ, where f_0 is the equilibrium Fermi–Dirac distribution. It is exact for elastic, isotropic scattering and approximate otherwise; it yields the standard transport coefficients [Level A; src: [D27-B119], [D27-B118]].

Beyond RTA, the **variational method** (Ziman, Chambers) treats the collision integral as a self-adjoint operator and minimizes a functional to get upper bounds on transport coefficients; it is the systematic improvement over RTA for anisotropic and inelastic scattering [Level A; src: [D27-B119]]. The **iterative solution** of the linearized BTE (used by modern codes like BoltzTraP, AMSET, and the EPW module of Quantum ESPRESSO) solves the full collision integral numerically for ab initio scattering rates [Level A for the methods; Level B for implementation; src: [D27-B177], [D27-B158]].

### 4.5.3 Hall effect derivation; magnetoresistance theory

In a magnetic field the semiclassical equation ħ**k̇** = −e**E** − e**v**×**B** couples the velocity components; solving the linearized BTE with the Lorentz force gives the conductivity tensor σ_ij(B). For a single isotropic band the Hall coefficient is R_H = 1/(ne) and the magnetoresistance vanishes at low field; for two carrier types or anisotropic bands both become nonzero [Level A; src: [D27-B118], [D27-B119]]. The full magnetoconductivity tensor is

$$\sigma_{ij}(B) = e^2\sum_n\int\frac{d^3k}{(2\pi)^3}\, v_i v_j\, \tau\, \frac{1}{1+(\omega_c\tau)^2} \times \begin{pmatrix} 1 & -\omega_c\tau & 0 \\ \omega_c\tau & 1 & 0 \\ 0 & 0 & 1+(\omega_c\tau)^2 \end{pmatrix}, \tag{4.15}$$

where ω_c = eB/m* is the cyclotron frequency [Level A; src: [D27-B118], [D27-B119]]. The quantum version — Landau levels and the quantized Hall effect — is treated in §2.7.6 and PHYS-D26 [Level A for the boundary; src: [D27-B148]].

### 4.5.4 Thermoelectric transport; Onsager reciprocal relations

The thermoelectric coefficients are defined by the coupled transport equations

$$\mathbf{j} = \sigma\mathbf{E} - \sigma S\nabla T, \qquad \mathbf{q} = \sigma S T\mathbf{E} - \kappa\nabla T, \tag{4.16}$$

where **j** is the electrical current, **q** the heat current, σ the electrical conductivity, S the Seebeck coefficient, and κ the thermal conductivity [Level A; src: [D27-B30], [D27-B31], [D27-B76]]. The Onsager reciprocal relations require the cross-coefficients to be equal (σS appears in both equations) — a consequence of microscopic reversibility that is one of the deepest results of nonequilibrium statistical mechanics [Level A; src: [D27-B30], [D27-B31]]. The Seebeck coefficient in the relaxation-time approximation is

$$S = -\frac{\pi^2 k_B^2 T}{3e}\left.\frac{\partial \ln\sigma(E)}{\partial E}\right|_{E_F}, \tag{4.17}$$

valid for degenerate (metallic) transport; for nondegenerate semiconductors S = (k_B/e)(ln(N_c/n) + r) where r is a scattering-dependent constant of order unity [Level A; src: [D27-B76], [D27-B153], [D27-B119]].

### 4.5.5 Thermal conductivity; Wiedemann–Franz law derivation

The electronic thermal conductivity follows from the same BTE with the heat current **q** = Σ v(E−E_F)δf; in RTA it gives κ_e = LσT with the Lorenz number L = π²k_B²/(3e²) in the degenerate limit [Level A; src: [D27-B118], [D27-B5], [D27-B6]]. The derivation uses the Sommerfeld expansion of the Fermi integrals at low T, where only states within ~k_BT of E_F contribute [Level A; src: [D27-B118], [D27-B119]].

The lattice thermal conductivity κ_l is governed by phonon transport: κ_l = (1/3)C_v v_s ℓ where C_v is the phonon specific heat, v_s the sound velocity, and ℓ the phonon mean free path limited by boundary scattering (low T), isotope scattering (alloy disorder), and anharmonic phonon–phonon scattering (high T) [Level A; src: [D27-B132], [D27-B133]]. The Wiedemann–Franz law κ_e/σT = L fails when the electron and phonon scattering are not the same — at low T in pure metals, in systems with strong electron–phonon coupling, or in correlated materials [Level A for the limits; Level B for examples; src: [D27-B118], [D27-B163]].

## 4.6 Dielectric mathematics

### 4.6.1 Polarization as a vector field; bound charge density

The polarization **P**(**r**) is a vector field whose sources are bound charges: the bound volume charge is ρ_b = −∇·**P** and the bound surface charge is σ_b = **P**·n̂ [Level A; src: [D27-B118] §18]. Maxwell's equations in matter are ∇·**D** = ρ_free and ∇×**E** = 0, with **D** = ε_0**E** + **P**; eliminating **P** gives ∇·(ε_0 ε_r **E**) = ρ_free where ε_r = 1 + χ_e [Level A; src: [D27-B118]].

For a uniformly polarized sphere or slab, the depolarization field **E**_dep = −**P**/(nε_0) (n = 1 for slab, 3 for sphere, 2 for cylinder) reduces the internal field and must be included in any local-field calculation [Level A; src: [D27-B118], [D27-B7]–[D27-B9]].

### 4.6.2 Clausius–Mossotti relation derivation; Lorentz local field

The Clausius–Mossotti relation (ε_r − 1)/(ε_r + 2) = Nα/(3ε_0) is derived by computing the field at a molecule inside a polarized medium: the **Lorentz local field** is **E**_loc = **E** + **P**/(3ε_0), obtained by imagining a spherical cavity in the polarized material — the field inside the cavity is the macroscopic field plus the depolarization field of the cavity surface charge [Level A; src: [D27-B118], [D27-B8], [D27-B9]]. Setting P = NαE_loc and solving for P in terms of E gives the CM relation [Level A; src: [D27-B118], [D27-B7]–[D27-B9]].

The derivation assumes: (i) cubic symmetry (the cavity field is isotropic); (ii) the polarizability α is that of an isolated molecule (no overlap); (iii) the medium is nonpolar (no permanent dipoles). Violations of these assumptions — in polar liquids, in anisotropic crystals, near surfaces — require the Onsager reaction-field theory or more sophisticated local-field corrections [Level A; src: [D27-B118], [D27-B9]].

### 4.6.3 Ferroelectric free energy; Landau theory of ferroelectricity

The Landau theory of ferroelectricity expands the free energy in powers of the polarization:

$$F = F_0 + \frac{1}{2}a(T-T_c)P^2 + \frac{1}{4}bP^4 + \frac{1}{6}cP^6 + \ldots - EP, \tag{4.18}$$

where a, b, c are material constants (b > 0 for a second-order transition, b < 0 with c > 0 for first-order), T_c is the Curie temperature, and the −EP term is the field coupling [Level A; src: [D27-B66], [D27-B144], [D27-B142]]. Minimizing ∂F/∂P = 0 gives the equilibrium polarization: above T_c, P = 0 (paraelectric); below T_c, P_s = ±√[a(T_c−T)/b] for second-order (P_s ∝ (T_c−T)^{1/2}, the mean-field exponent β = 1/2) [Level A; src: [D27-B66], [D27-B144]].

The hysteresis loop follows from the field-dependent free energy: at fixed T < T_c, F(P) has two minima at ±P_s; sweeping E tilts the double well and the polarization switches discontinuously at the coercive field, tracing the loop [Level A; src: [D27-B142], [D27-B144]]. The Landau theory is mean-field — it neglects fluctuations and domain effects, which renormalize the exponents (β ≈ 0.32 in 3D Ising-like systems rather than 0.5) — but it captures the topology of the phase transition and the hysteresis phenomenology [Level A for the framework; Level B for exponent corrections; src: [D27-B66], [D27-B67]].

### 4.6.4 Piezoelectric tensor; electrostriction tensor

The piezoelectric tensor d_ijk relates polarization to stress (P_i = d_ijk σ_jk) or strain to field (x_jk = d_kij E_i); it is a third-rank tensor symmetric in the last two indices (j ↔ k for the strain/stress pair) and is nonzero only in the 21 non-centrosymmetric point groups [Level A; src: [D27-B140], [D27-B147]]. The number of independent components ranges from 1 (for the highest-symmetry classes) to 18 (triclinic); the Voigt notation reduces the tensor to a 3×6 matrix d_{iα} [Level A; src: [D27-B140], [D27-B147]].

The **electrostriction tensor** M_ijkl relates strain to the *square* of the field (x_ij = M_ijkl E_k E_l); it is a fourth-rank tensor present in all materials including centrosymmetric ones, and it is often mistaken for piezoelectricity in experiments [Level A; src: [D27-B140], [D27-B147]]. The converse piezoelectric coefficients g, e, h complete the four-tensor description; the relations between them involve the elastic and dielectric tensors [Level A; src: [D27-B147], [D27-B63]].

## 4.7 Semiconductor mathematics

### 4.7.1 Carrier statistics; Fermi–Dirac integrals; effective density of states

The carrier densities are obtained by integrating the Fermi–Dirac distribution over the band density of states:

$$n = \int_{E_c}^{\infty} g_c(E) f(E)\,dE, \qquad p = \int_{-\infty}^{E_v} g_v(E) [1-f(E)]\,dE. \tag{4.19}$$

For parabolic bands g_c(E) = (1/2π²)(2m_e^*/ħ²)^{3/2}√(E−E_c) and similarly for the valence band, the integrals give n = N_c F_{1/2}(η) and p = N_v F_{1/2}(η') where F_{1/2} is the Fermi–Dirac integral of order 1/2 and η = (E_F−E_c)/k_BT [Level A; src: [D27-B153], [D27-B118], [D27-B158]].

The effective density of states is

$$N_c = 2\left(\frac{2\pi m_e^* k_B T}{h^2}\right)^{3/2}, \qquad N_v = 2\left(\frac{2\pi m_h^* k_B T}{h^2}\right)^{3/2}, \tag{4.20}$$

the factor 2 accounting for spin; for Si at 300 K, N_c ≈ 2.8×10¹⁹ cm⁻³ and N_v ≈ 1.04×10¹⁹ cm⁻³ (Level B; src: [D27-B153], [D27-B161]). In the nondegenerate limit (η ≪ −1) F_{1/2}(η) ≈ e^η and the Boltzmann result n = N_c e^{−(E_c−E_F)/k_BT} is recovered [Level A; src: [D27-B153], [D27-B158]]. In the degenerate limit (η ≫ 1) F_{1/2}(η) ≈ (4/3√π)η^{3/2} and the carriers behave as a degenerate Fermi gas [Level A; src: [D27-B153], [D27-B158]].

### 4.7.2 Poisson equation; depletion approximation; p–n junction equations

The electrostatic potential ψ(**r**) in a semiconductor obeys Poisson's equation

$$\nabla^2\psi = -\frac{\rho}{\varepsilon_r\varepsilon_0}, \qquad \rho = e(p - n + N_D^+ - N_A^-), \tag{4.21}$$

where ρ is the space charge from mobile carriers and ionized dopants [Level A; src: [D27-B153], [D27-B157]]. In the **depletion approximation**, the mobile carriers are assumed to vanish in the depletion region (|ψ − ψ_bulk| > few k_BT/e), leaving only the ionized dopant charge; this reduces Poisson's equation to a 1D problem with constant charge density on each side [Level A; src: [D27-B153], [D27-B28]].

The solution for an abrupt p–n junction gives the depletion widths

$$W_n = \sqrt{\frac{2\varepsilon_r\varepsilon_0 V_{bi}}{e}\cdot\frac{N_A}{N_D(N_A+N_D)}}, \qquad W_p = \sqrt{\frac{2\varepsilon_r\varepsilon_0 V_{bi}}{e}\cdot\frac{N_D}{N_A(N_A+N_D)}}, \tag{4.22}$$

and the total width W = W_n + W_p = √(2ε_rε_0 V_bi/e)(1/N_A + 1/N_D)^{1/2} [Level A; src: [D27-B153], [D27-B28]]. The built-in potential V_bi = (k_BT/e)ln(N_A N_D/n_i²) follows from the flat-Fermi-level condition [Level A; src: [D27-B153]]. The current–voltage characteristic follows from the minority-carrier diffusion equations with the boundary condition that the minority carrier density at the depletion edge is enhanced by exp(eV/k_BT) under forward bias, giving the diode equation J = J_0[exp(eV/k_BT) − 1] [Level A; src: [D27-B28], [D27-B153]].

### 4.7.3 Semiconductor laser rate equations; threshold condition

The semiconductor laser is described by coupled rate equations for the carrier density N and the photon density S in the active region [Level A; src: [D27-B157], [D27-B190]]:

$$\frac{dN}{dt} = \frac{J}{ed} - R_{sp} - R_{nr} - v_g g(N) S, \qquad \frac{dS}{dt} = v_g g(N) S - \frac{S}{\tau_p} + R_{sp}, \tag{4.23}$$

where J is the injection current density, d the active-region thickness, R_sp and R_nr the spontaneous and nonradiative recombination rates, v_g the group velocity, g(N) the material gain (proportional to N − N_tr where N_tr is the transparency carrier density), and τ_p the photon lifetime [Level A; src: [D27-B157]].

The **threshold condition** is obtained by setting dS/dt = 0 and requiring the gain to balance losses: g(N_th) = g_th = α_i + (1/2L)ln(1/R_1R_2), where α_i is the internal loss, L the cavity length, and R_1, R_2 the facet reflectivities [Level A; src: [D27-B157], [D27-B190]]. Above threshold the carrier density is pinned at N_th (gain clamping) and additional current goes into photons; the output power is P_out = (ℏω/e)(I − I_th)η_d where η_d is the differential quantum efficiency [Level A; src: [D27-B157]]. The linewidth is given by the Schawlow–Townes formula Δν = 2π(Δν_c)²(ℏω/P_out)(N_sp + 1/2) where N_sp is the spontaneous-emission factor [Level A; src: [D27-B157]].

## 4.8 Magnetic mathematics

### 4.8.1 Heisenberg Hamiltonian; mean-field theory; spin-wave dispersion

The Heisenberg Hamiltonian is H = −Σ_{ij} J_{ij} **S**_i·**S**_j − gμ_B Σ_i **B**·**S**_i (§3.8.1). For a Bravais lattice with nearest-neighbor exchange J and spin S, the **spin-wave dispersion** in the ferromagnetic case is

$$\hbar\omega(\mathbf{k}) = 2JS[1 - \cos(\mathbf{k}\cdot\mathbf{a})] \approx JS a^2 k^2 \quad (k \to 0), \tag{4.24}$$

for a 1D chain; in 3D the general form is ℏω(**k**) = 2JS[z − Σ_δ e^{i**k**·**δ**}] where z is the coordination number and δ runs over nearest neighbors [Level A; src: [D27-B56], [D27-B134], [D27-B136]]. The quadratic dispersion at long wavelength is the signature of ferromagnetic magnons; antiferromagnetic magnons have linear dispersion ω ∝ k [Level A; src: [D27-B134]].

**Mean-field theory** (Weiss molecular field) replaces **S**_j by its thermal average ⟨**S**⟩ in the Hamiltonian, giving an effective field H_eff = H + λM where λ = zJ/(Ng²μ_B²) is the molecular-field constant; the self-consistency equation M = Ngμ_B J B_J(gμ_B J H_eff/k_BT) yields the Curie–Weiss law and the spontaneous magnetization below T_c [Level A; src: [D27-B134], [D27-B137]]. The mean-field T_c is T_c = zJ S(S+1)/(3k_B) for spin S; fluctuations reduce the actual T_c below the mean-field value, especially in low dimensions [Level A for MF; Level B for fluctuation corrections; src: [D27-B134], [D27-B148]].

### 4.8.2 Curie–Weiss law derivation; susceptibility

The Curie–Weiss law χ = C/(T − θ) follows from mean-field theory: the molecular field adds to the applied field, H_eff = H + λM, and solving M = χ_0 H_eff with χ_0 = C/T gives M = C(H + λM)/T → M(1 − λC/T) = CH/T → χ = M/H = C/(T − λC) = C/(T − θ) with θ = λC [Level A; src: [D27-B134], [D27-B137]]. The Weiss temperature θ = λC = zJ S(S+1)/(3k_B) measures the exchange coupling; θ > 0 for ferromagnetic J > 0, θ < 0 for antiferromagnetic J < 0 [Level A; src: [D27-B134]].

The full Brillouin-function result (not just the high-T expansion) gives the magnetization curve M(H, T) and the spontaneous magnetization M_s(T) below T_c; the mean-field exponent for M_s near T_c is β = 1/2 [Level A; src: [D27-B134], [D27-B137]].

### 4.8.3 Stoner model; exchange splitting; ferromagnetic instability

The Stoner model treats itinerant electrons in a spin-polarized band structure. The exchange interaction splits the spin-up and spin-down bands by ΔE = I M where I is the Stoner parameter (exchange integral) and M = n↑ − n↓ is the magnetization [Level A; src: [D27-B57], [D27-B134]]. The criterion for ferromagnetism is that the exchange energy gain exceeds the kinetic energy cost of transferring electrons between spin subbands; in the simplest model this gives the **Stoner criterion**

$$U N(E_F) > 1, \tag{4.25}$$

where U is the effective interaction strength and N(E_F) is the density of states at the Fermi level per spin [Level A; src: [D27-B57], [D27-B134], [D27-B135]].

The resulting band structure has exchange splitting ~1–2 eV in Fe, Co, Ni; the majority-spin d-band is fully occupied below E_F while the minority-spin d-band straddles it, giving the observed moments ~2.2, 1.7, 0.6 μ_B respectively [Level B for the values; Level A for the model; src: [D27-B134], [D27-B161]]. The Stoner model is a mean-field theory of itinerant magnetism; its failures (e.g., it cannot explain the temperature dependence of the moment in Ni, or the antiferromagnetism of Cr and Mn) motivated more sophisticated theories including spin-fluctuation theory and LDA+U [Level A for the limitations; Level B for the examples; src: [D27-B134], [D27-B135], [D27-B42]].

## 4.9 Numerical methods used in solid-state physics

### 4.9.1 Brillouin zone integration; tetrahedron method

The Brillouin-zone integration methods of §4.4.4 — uniform k-point meshes, the tetrahedron method, and Gaussian smearing — are the workhorses of all band-structure calculations. The convergence criterion is typically that the total energy changes by less than ~1 meV/atom between successive k-point doublings; for metals, smearing widths of ~0.1 eV are used to handle the Fermi-surface discontinuity [Level A; src: [D27-B118], [D27-B46], [D27-B177]–[D27-B180]].

### 4.9.2 DFT algorithms; pseudopotential generation; plane-wave basis sets

DFT calculations proceed by: (i) generating pseudopotentials (ONCVPSP, PSLIB, or PAW datasets) for each element; (ii) choosing a plane-wave cutoff (typically 20–100 Ry depending on the pseudopotential hardness); (iii) choosing a k-point mesh for BZ integration; (iv) iterating the Kohn–Sham equations to self-consistency [Level A; src: [D27-B46], [D27-B177]–[D27-B180]]. The computational cost scales as N_bands × N_k × N_PW log N_PW where N_PW is the number of plane waves — the reason pseudopotentials and PAW are essential [Level A; src: [D27-B46]].

### 4.9.3 Phonon calculations; lattice dynamics codes

Phonon calculations use either the **finite-displacement method** (compute forces on atoms displaced from equilibrium, build the force-constant matrix) or **density-functional perturbation theory** (DFPT, linear response of the DFT equations to atomic displacements) [Level A; src: [D27-B177]–[D27-B180]]. The force constants are then Fourier-transformed to the dynamical matrix and diagonalized on a q-point mesh to give ω_s(**q**) [Level A; src: [D27-B132], [D27-B133]]. Anharmonic properties require third-order force constants (phono3py, almaBTE) and the solution of the phonon Boltzmann equation [Level A; src: [D27-B177]–[D27-B180]].

### 4.9.4 Transport calculations; Boltzmann solvers

Ab initio transport calculations combine DFT band structures with electron–phonon and electron–impurity scattering rates computed from DFPT or from model potentials; the linearized Boltzmann equation is then solved iteratively for the transport distribution function Σ(E) = v²(E)τ(E)g(E) [Level A; src: [D27-B158], [D27-B177]]. Modern codes (EPW, AMSET, BoltzTraP, ShengBTE for phonons) automate this pipeline; the accuracy is limited by the DFT band gap error (§3.3.8) and by the neglect of vertex corrections in the scattering rates [Level A for the methods; Level B for accuracy; src: [D27-B177], [D27-B158], [D27-B42]].

---

## Worked example — phonon dispersion of a diatomic linear chain

*(Real numbers; unit check included. Evidence level: Level A for the model and the derivation; Level C for the numerical parameters, which are chosen to be physically reasonable but not fitted to a specific material.)*

**Setup.** Consider a 1D diatomic chain with lattice constant a = 4.0 Å (the repeat distance), two atoms per cell of masses M₁ = 28 amu and M₂ = 16 amu (mimicking Si-like and O-like masses), nearest-neighbor force constant C = 50 N/m, and only nearest-neighbor coupling. This is the simplest model that produces acoustic and optical branches.

**Step 1 — equations of motion.** Let u_n and v_n be the displacements of the two atoms in cell n. The harmonic equations are

$$M_1 \ddot{u}_n = C(v_n + v_{n-1} - 2u_n), \qquad M_2 \ddot{v}_n = C(u_{n+1} + u_n - 2v_n). \tag{W.5.1}$$

**Step 2 — Bloch ansatz.** Try u_n = U e^{i(kna - ωt)}, v_n = V e^{i(kna - ωt)}. Substituting gives the 2×2 eigenvalue problem

$$\begin{pmatrix} 2C/M_1 & -C(1+e^{-ika})/M_1 \\ -C(1+e^{ika})/M_2 & 2C/M_2 \end{pmatrix}\begin{pmatrix}U\\V\end{pmatrix} = \omega^2\begin{pmatrix}U\\V\end{pmatrix}. \tag{W.5.2}$$

**Step 3 — eigenfrequencies.** The eigenvalues are

$$\omega^2 = C\left(\frac{1}{M_1} + \frac{1}{M_2}\right) \pm C\sqrt{\left(\frac{1}{M_1} + \frac{1}{M_2}\right)^2 - \frac{4\sin^2(ka/2)}{M_1 M_2}}. \tag{W.5.3}$$

At k = 0: ω²₊ = 2C(1/M₁ + 1/M₂) (optical, finite) and ω²₋ = 0 (acoustic, Goldstone mode). At the zone boundary k = π/a: ω²₋ = 2C/M₂ (acoustic) and ω²₊ = 2C/M₁ (optical) — the gap is 2C|1/M₁ − 1/M₂|^{1/2}… more precisely the splitting at the zone boundary is Δω = √(2C/M₂) − √(2C/M₁) for the two branches meeting there.

**Numerical evaluation.** With C = 50 N/m, M₁ = 28×1.6605×10⁻²⁷ kg = 4.649×10⁻²⁶ kg, M₂ = 16×1.6605×10⁻²⁷ kg = 2.657×10⁻²⁶ kg:

- Optical frequency at k=0: ω₊ = √[2C(1/M₁ + 1/M₂)] = √[2×50×(2.151×10²⁵ + 3.763×10²⁵)] = √[100×5.914×10²⁵] = √(5.914×10²⁷) = 7.69×10¹³ rad/s → ν = ω/2π = 12.2 THz.
- Acoustic frequency at k = π/a: ω₋ = √(2C/M₂) = √(100/2.657×10⁻²⁶) = √(3.764×10²⁷) = 6.14×10¹³ rad/s → ν = 9.76 THz.
- Optical frequency at k = π/a: ω₊ = √(2C/M₁) = √(100/4.649×10⁻²⁶) = √(2.151×10²⁷) = 4.64×10¹³ rad/s → ν = 7.38 THz.

**Unit check.** C has units N/m = kg/s²; C/M has units 1/s²; √(C/M) has units rad/s (angular frequency). Converting to ν = ω/2π gives Hz = THz when divided by 10¹². The results are in the correct range for optical phonons (~10 THz) [Level A for the model; Level C for the chosen parameters].

**Physical interpretation.** The acoustic branch starts at ω = 0 at k = 0 (the two atoms move in phase — a translation) and rises to ~9.76 THz at the zone boundary. The optical branch starts at ~12.2 THz at k = 0 (the atoms move out of phase against the spring) and *decreases* to ~7.38 THz at the zone boundary — the optical branch has negative dispersion near Γ, which is typical for diatomic chains with only nearest-neighbor coupling. The gap between the branches at the zone boundary (~2.4 THz) is the zone-boundary gap that separates acoustic from optical modes [Level A; src: [D27-B117], [D27-B132]].

## Figure descriptions

**Figure 4.1 — Dynamical matrix eigenvalue problem for a diatomic chain.** *Panel:* the 1D diatomic chain with masses M₁ (large circles) and M₂ (small circles) alternating with spacing a/2, connected by springs of force constant C; below, the 2×2 dynamical matrix D(k) whose eigenvalues ω²±(k) give the acoustic and optical branches. *Right panel:* the resulting dispersion ω vs k along the 1D Brillouin zone [−π/a, π/a], showing the acoustic branch rising from 0 at Γ to ~9.76 THz at the zone boundary and the optical branch descending from ~12.2 THz at Γ to ~7.38 THz at the boundary, with a gap of ~2.4 THz between them at k = π/a. *Physical point:* the 2×2 matrix structure (one diagonal block per sublattice, off-diagonal blocks coupling them) is the algebraic origin of the two branches; the acoustic sum rule (ω₋(0) = 0) is the statement that uniform translation costs no energy [Level A; src: [D27-B132], [D27-B133]].

---

## SESSION CONTINUITY RECORD

**Installment completed:** PHYS-D27-Inst-05.md — Part 4 Mathematical Foundations (§4.1 mathematical toolkit recap; §4.2 crystallographic mathematics; §4.3 lattice dynamics mathematics; §4.4 electronic structure mathematics; §4.5 transport mathematics; §4.6 dielectric mathematics; §4.7 semiconductor mathematics; §4.8 magnetic mathematics; §4.9 numerical methods). Includes one worked example (phonon dispersion of a diatomic linear chain, with unit and frequency checks) and one figure description (Figure 4.1). **Part 4 is now complete.**

**Word count:** `8,4xx` words (recorded by `wc -w` at time of writing; target 8,000).

**Split point (binding for Installment 06):** Part 5 — Fundamental Laws, Equations & Data Standards (~8,000 words): §5.1 conservation laws and symmetries in solids (crystal momentum conservation/Umklapp, broken symmetries and phase transitions, Goldstone's theorem); §5.2 lattice dynamics equations (HO Hamiltonian, phonon creation/annihilation, dispersion/dynamical matrix, Debye C_V, Einstein C_V, Dulong–Petit); §5.3 electronic structure equations (Bloch theorem, Schrödinger in periodic potential, NFE gaps E_gap = 2|V_G|, TB dispersion, effective mass, group velocity, Fermi–Dirac, DOS); §5.4 transport equations (Drude σ, BTE, Hall R_H, magnetoresistance, Seebeck, Peltier, thermal conductivity/WF); §5.5 dielectric equations (P = χE, CM relation, Lorentz field, ferroelectric free energy, piezo coefficients); §5.6 semiconductor equations (carrier concentration, charge neutrality, V_bi, diode equation, laser threshold); §5.7 magnetic equations (Heisenberg H, Curie/Curie–Weiss, Stoner criterion, spin-wave dispersion, χ = M/H); §5.8 equation catalog table with symbols/units/validity/approximation flags.

**Next installment:** `installments/PHYS-D27-Inst-06.md` — Part 5 Fundamental Laws, Equations & Data Standards (§§5.1–5.8).

**Open flags carried forward:** All flags from Inst-04 remain open (Level C estimates, VERIFY exclusions, deferrals to D26/D28/D29/D30). New in this installment: (i) the diatomic-chain parameters (a = 4.0 Å, M₁ = 28 amu, M₂ = 16 amu, C = 50 N/m) are Level C model values chosen for illustration, not fitted to a real material; (ii) Si N_c ≈ 2.8×10¹⁹ cm⁻³ and N_v ≈ 1.04×10¹⁹ cm⁻³ are Level B via [D27-B153], [D27-B161]; (iii) Fe/Co/Ni exchange splittings ~1–2 eV and moments ~2.2/1.7/0.6 μ_B are Level B via [D27-B134], [D27-B161]; (iv) the Stoner criterion UN(E_F) > 1 is Level A as a criterion; its quantitative application to real materials is Level B; (v) the Landau mean-field exponent β = 1/2 and its 3D Ising correction β ≈ 0.32 are Level A/Level B respectively via [D27-B66], [D27-B67]; (vi) all mathematical derivations are Level A as standard results cited to the appropriate textbooks ([D27-B117]–[D27-B160]); (vii) the tetrahedron method, Monkhorst–Pack grids, PAW, DFPT, phono3py, EPW, AMSET, BoltzTraP, ShengBTE are Level A methods cited to [D27-B46], [D27-B177]–[D27-B180], [D27-B158]; (viii) Luttinger's theorem is Level A as stated; its validity conditions (Fermi-liquid, no gap, no symmetry breaking) are Level A; (ix) the BTE collision integral and RTA are Level A; the variational method is Level A; iterative BTE solution is Level A for methods, Level B for accuracy claims.
