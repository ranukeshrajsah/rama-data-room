---
title: "PHYSICS DOMAIN 19 — MOLECULAR PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D19-molecular-physics/installments/PHYS-D19-Inst-05.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D19
department: "IV — Modern Physics and Relativity"
domain_number: 19
domain_title: Molecular Physics
version: 1.4
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000 (treatise); this installment ~7,500"
actual_word_count: "7,317 (wc -w, includes markdown/metadata tokens)"
completion_status: "IN PROGRESS — Installment 5 of 10 planned"
academic_level: Graduate / research monograph
prerequisite_knowledge: "Quantum mechanics (operators, eigenstates, perturbation theory),"
---
# PHYSICS DOMAIN 19 — MOLECULAR PHYSICS

```
DOCUMENT ID:            PHYS-D19
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          19
DOMAIN TITLE:           Molecular Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.4
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000 (treatise); this installment ~7,500
ACTUAL WORD COUNT:      7,317 (wc -w, includes markdown/metadata tokens)
COMPLETION STATUS:      IN PROGRESS — Installment 5 of 10 planned
ACADEMIC LEVEL:         Graduate / research monograph
PREREQUISITE KNOWLEDGE: Quantum mechanics (operators, eigenstates, perturbation theory),
                        molecular structure (Parts 1–5 of this treatise),
                        angular momentum algebra, variational methods,
                        scattering theory at the formal level (D20 boundary)
PRIMARY SUBJECTS       Molecular bonding frameworks (VB, MO, QTAIM, Hückel),
                        potential-energy-surface construction methods,
                        effective-Hamiltonian and perturbation theory,
                        dynamical frameworks (trajectories, wavepackets,
                        statistical theories, master equations, scattering)
RELATED DOMAINS:        PHYS-D18, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D24, PHYS-D26,
                        PHYS-D27, PHYS-D28, PHYS-D30, PHYS-D31, PHYS-D36, PHYS-D37,
                        PHYS-D38, PHYS-D39, PHYS-D40, PHYS-D41, PHYS-D42, PHYS-D44,
                        PHYS-D48, PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: Eigenvalue problems, perturbation theory, angular
                        momentum algebra, variational principles, master equations,
                        partial-wave expansions, topology of critical points
EXPERIMENTAL REQUIREMENTS: None assumed; methods documented in Part 8
PRIMARY SOURCES:        Heitler & London 1927; Lewis 1916/1923; Hund 1925–27;
                        Mulliken 1928–32; Hückel 1931–32; Pauling 1960;
                        Kratzer 1920; Watson 1968; Eyring 1935; Tully 1990;
                        Truhlar & Garrett 1984; Marcus 1956
SECONDARY SOURCES:      Herzberg MSS vols. I–IV; Bernath; Lefebvre-Brion & Field;
                        Brown & Carrington; Bunker & Jensen; Wilson–Decius–Cross;
                        Papousek & Aliev; Pauling; Coulson; Atkins & Friedman;
                        Szabo & Ostlund; Jensen; Cramer; Levine & Bernstein;
                        Steinfeld et al.; Schatz; Shapiro & Brumer; Turro;
                        Israelachvili; Stone; CODATA 2022; IUPAC Green Book
KNOWN LIMITATIONS:      Installments 6–10 pending; Parts 6–15 incomplete
NEXT INSTALLMENT:      PHYS-D19-Inst-06.md (Part 7a structure/bonding phenomena, ~4,000 w)
CITATION CONVENTION:    [D19-Bnn] keys resolve in plan/BIBLIOGRAPHY.md (94 entries,
                        incl. B87–B94 gap-fill primaries); evidence levels A–E per
                        STANDARDS_ADDENDUM §S2
```

**Installment:** 05 · **Parts covered:** Part 6 complete (§§6.1–6.5) · **Evidence classification:** inline tags (Level A–E; src: [D19-Bnn]) throughout.

---

# PART 6 — THEORETICAL FRAMEWORKS & MODELS

Part 5 cataloged the equations of molecular physics; Part 6 is about the *frameworks* — the organized sets of assumptions, approximation hierarchies, and interpretive languages — that generate those equations and decide which of them to trust in a given situation. A framework in this sense is more than a method: it is a statement about what the objects of molecular physics *are*. The valence-bond framework says molecules are assemblies of localized electron pairs held by electrostatic and exchange forces; the molecular-orbital framework says the molecule is a single quantum system whose electrons occupy delocalized orbitals determined self-consistently; QTAIM says the molecule is a topological object defined by the critical points of its electron density; the effective-Hamiltonian framework says a spectrum is reproduced by a small matrix of spectroscopic constants fitted to data; the statistical frameworks say that when the microscopic detail is intractable, rate laws emerge from counting states. These frameworks are not competitors in the naive sense — they are different compressions of the same underlying Schrödinger equation, each exact in a limit and approximate in practice. The installment's task is therefore twofold: to state each framework's defining assumptions, mathematical content, regime of validity, and characteristic failures, and to make explicit the *comparative* relations between frameworks — where they agree, where they disagree, and which questions each can answer that the others cannot. The recurring theme, inherited from Part 5, is that every framework is a controlled approximation whose error is estimable; the art of molecular physics is choosing the approximation whose error is smaller than the quantity being computed.

## 6.1 Bonding frameworks

### 6.1.1 Valence-bond theory: from Heitler–London to Pauling

Valence-bond (VB) theory descends directly from the Lewis electron-pair picture [D19-B07]: a bond is a pair of electrons shared between two atoms, and molecular structure is built by pairing electrons into bonds satisfying the octet rule. The quantum-mechanical realization began with the **Heitler–London calculation** [D19-B10]: for H₂, write the wavefunction as a symmetrized product of 1s orbitals on the two protons,

**Ψ_HL = N [1s_A(1) 1s_B(2) ± 1s_B(1) 1s_A(2)] φ_spin**, with the singlet (antiparallel spin, + combination for the spatial part) giving the bonding state and the triplet the antibonding state. The energy is a function of internuclear distance R with three contributions: the classical Coulomb terms (nuclear repulsion, electron–nucleus attraction, electron–electron repulsion — computable exactly for 1s orbitals), plus the **exchange integral** K(R) = ∫∫ 1s_A*(1)1s_B*(2) (e²/r₁₂) 1s_B(1)1s_A(2) dr₁dr₂, which is negative for the bonding combination and produces the covalent attraction. The Heitler–London calculation reproduced the H₂ bond energy within ~10–15% of experiment (the exact nonrelativistic value requires the full CI limit of the same Hilbert space — VB and MO are two parametrizations of the *same* variational problem for two electrons in a minimal basis). This is the foundational result: the chemical bond is not electrostatic alone (the ionic terms contribute) but arises from the *exchange* of identical electrons — a purely quantum effect with no classical analog. (Level A; src: [D19-B10], [D19-B57])

The VB program was systematized by **Pauling** [D19-B55]: (i) the **hybridization** concept — atomic orbitals on a center mix (sp, sp², sp³, dsp³, …) to give directed valence orbitals matching observed geometry (tetrahedral sp³ for CH₄, trigonal sp² for ethylene); (ii) **resonance** — when no single electron-pairing scheme dominates, the true wavefunction is a superposition Ψ = Σ_k c_k Ψ_k of VB structures, with the resonance energy lowering explaining e.g. benzene's extra stability; (iii) the **electronegativity scale** derived from bond-energy systematics (used in Part 5, §5.4.2); and (iv) the ionic–covalent resonance picture of polar bonds. Pauling's framework remains the working language of organic chemistry: functional groups, reaction mechanisms (arrow pushing as electron-pair bookkeeping), and qualitative bonding predictions are all VB-native. Its quantitative status is weaker — modern "VB theory" is a sophisticated computational method (spin-coupled VB, generalized valence bond, breathing-orbital VB) that systematically improves on Pauling's structures, but the qualitative structure-pairing picture persists. **Kossel's** complementary ionic theory [D19-B90] — electron transfer to closed shells, electrostatic bonding — covers the other end of the bond-type spectrum and underlies lattice-energy models (→ D26/D27). The stereochemical prerequisites of VB thinking — van't Hoff's and Le Bel's tetrahedral carbon [D19-B05], [D19-B91], and Kekulé's structural formulae for aromatics [D19-B92], [D19-B93], [D19-B94] — are the pre-quantum layer on which the electron-pair idea was built. (Level A; src: [D19-B05], [D19-B07], [D19-B55], [D19-B90], [D19-B91], [D19-B92], [D19-B93], [D19-B94])

VB theory's characteristic strength is *locality*: bonds are objects localized between atom pairs, which makes it the natural framework for reaction mechanisms (bond breaking/forming as events at specific sites), for organic structural chemistry, and for the resonance description of conjugated and aromatic systems. Its characteristic weakness is quantitative: the perfect-pairing restriction (each electron in exactly one bond pair) is variationally inferior to delocalized descriptions for systems with strong electron correlation — stretched bonds, diradicals, transition metals — where the wavefunction is intrinsically multi-configurational. (Level B; src: [D19-B55], [D19-B56], [D19-B58])

### 6.1.2 Molecular-orbital theory

The MO framework, developed by Hund and Mulliken in parallel with VB [D19-B08], [D19-B11], [D19-B56], inverts the ontology: the molecule is a single quantum system, electrons occupy **delocalized molecular orbitals** ψ_i = Σ_μ C_{μi}χ_μ extended over the whole molecule (LCAO — linear combination of atomic orbitals), and bonding/antibonding character is determined by orbital energy and nodal structure rather than by localized pairs. The working equations are the Roothaan–Hall SCF of Part 5 (§5.4.1): F·C = S·C·ε, solved self-consistently for the orbital coefficients. The conceptual payoff is enormous: MO theory gives a unified account of bond order (net bonding minus antibonding occupation), magnetism (unpaired electrons in degenerate orbitals — O₂'s paramagnetism is the textbook triumph, inexplicable in simple VB), aromaticity (Hückel's closed-shell rule in MO language), and the entire apparatus of modern electronic-structure calculation — HF, CI, MPn, CC, DFT are all MO-based. Modern quantum chemistry *is* MO theory in practice; VB survives as interpretation and as a complementary computational route for multireference problems. (Level A; src: [D19-B11], [D19-B56], [D19-B58])

The MO framework is organized visually through **MO diagrams**: for a diatomic, the atomic orbitals of the separated atoms correlate to molecular orbitals of σ, π, δ, … symmetry (σ from s–s or p_z–p_z head-on overlap; π from p_x,p_y side-on; δ from d orbitals), ordered by energy with bonding below antibonding counterparts; filling the orbitals according to the Pauli principle and Hund's rule gives bond order, magnetism, and spectroscopic term symbols in one stroke. For polyatomics the analog is the **Walsh diagram**: MO energies plotted as functions of molecular geometry, showing how orbital energies cross and reorder as the molecule bends or stretches — the reason, for example, that H₂O is bent while BeH₂ is linear (the symmetric vs antisymmetric combinations of O 2p orbitals swap energetic ordering with angle). MO diagrams are not merely pedagogical: the correlation between separated-atom and united-atom limits fixes which orbitals are Rydberg (nonpenetrating, hydrogenic) versus valence (penetrating, compact), a distinction that organizes the entire electronic spectroscopy of §5.4 and Part 7.4. (Level A; src: [D19-B56], [D19-B57], [D19-B44])

The historical priority question — VB vs MO — was settled not by correctness (both are variational approximations to the same Schrödinger equation, and for a given basis set the *full-CI* limit is identical) but by computational tractability: MO/SCF scales polynomially and DFT inherits its density-based efficiency, while VB's localized structures are harder to compute at high accuracy. The two frameworks are related by a unitary transformation in the space of electron-pair functions (the "perfect pairing" ↔ "canonical orbital" correspondence), so for well-behaved closed-shell molecules they give the same numbers dressed in different language; they diverge where electron correlation is strong and where chemical intuition about localized bonds matters. (Level B; src: [D19-B56], [D19-B58], [D19-B61])

### 6.1.3 Atoms-in-molecules (QTAIM) and energy decomposition

The third bonding framework is not a wavefunction ansatz but a *topological* one: **Quantum Theory of Atoms in Molecules** (Bader) defines atoms, bonds, and rings as the critical points and gradient paths of the electron density ρ(r) and its Laplacian ∇²ρ(r). The framework's axioms are few: (i) the molecule partitions into atomic basins bounded by zero-flux surfaces ∇ρ·n̂ = 0; (ii) a bond path — a line of maximum electron density between two nuclei — indicates bonded interaction; (iii) ∇²ρ < 0 at the bond critical point signals shared-shell (covalent) character, ∇²ρ > 0 closed-shell (ionic/vdW/H-bond) character. QTAIM converts bonding from an interpretive metaphor into measurable quantities: basin populations give atomic charges, bond critical-point densities and their Laplacians give bond order/strength measures, and the virial theorem partition of energy gives a rigorous energy decomposition. Its strength is that it is *derived*, not assumed: given an accurate ρ(r) (from experiment via X-ray diffraction or from high-level calculation), the topology is unique. Its weakness is that ρ(r) alone does not determine the wavefunction — QTAIM is a lens on the density, not a method for computing it; the underlying electronic-structure calculation still requires MO/CI/DFT machinery. Energy-decomposition analysis (EDA) is the complementary framework: the interaction energy is partitioned into physically named terms — electrostatic (classical Coulomb of frozen densities), Pauli/exchange repulsion, polarization/induction, dispersion, charge transfer — by choosing a sequence of constrained calculations (the Morokuma–Kitaura or Ziegler–Rauk schemes); this decomposition is framework-agnostic but inherits the accuracy of the underlying method. (Level B; src: [D19-B57], [D19-B61], [D19-B68])

### 6.1.4 Hückel theory and its successors

**Hückel theory** [D19-B13] is the minimal MO framework for π systems: the secular determinant det|H_{μν} − εS_{μν}| = 0 with H_{μμ} = α, H_{μν} = β (nearest neighbors), S_{μν} = δ_{μν}. Its triumphs are analytic — benzene's six π levels, the 4n+2 rule for aromaticity (a closed shell of π electrons in a cyclic conjugated system), the alternant hydrocarbon pairing theorem — and it remains the fastest qualitative predictor of π orbital energies and coefficients. Its successors repair its defects in order of increasing cost: **extended Hückel** (S_{μν} ≠ δ_{μν}, all valence orbitals, overlap-weighted couplings — removes the orthogonality assumption and handles σ frameworks too); **PPP (Pariser–Parr–Pople)** and other semiempirical π methods (adds explicit electron repulsion, SCF in the π space); and **Hückel-plus** corrections for heteroatoms and substituents via parameters (heteroatom α,β shifts calibrated to experiment). The conceptual legacy is that π conjugation is a *separable* electronic subsystem — the σ framework sets the geometry, the π electrons determine electronic structure — an approximation that fails for non-planar or strongly coupled systems but remains the standard language of organic electronic structure. (Level A; src: [D19-B13], [D19-B55], [D19-B56])

## 6.2 Potential-energy-surface frameworks

The PES of Part 4 (§4.3) is exact in principle — it is E_el(R) at fixed geometry — but it must be *constructed*, and the construction method defines a framework with its own accuracy hierarchy. The ladder is organized by how the electronic energy is obtained and how the nuclear coordinates are sampled.

### 6.2.1 The *ab initio* ladder

At the top of the accuracy hierarchy sit methods that compute E_el(R) from the Schrödinger equation with controlled approximations: **Hartree–Fock** (single determinant, neglects correlation — good geometries and frequencies for closed-shell molecules, systematically overestimates bond lengths by ~1–2% and underestimates frequencies), then the correlation hierarchy **MP2 → CCSD → CCSD(T)** with basis-set extrapolation to the complete-basis limit (CBS). CCSD(T)/CBS is the de facto "gold standard" for small-molecule thermochemistry and spectroscopy: it achieves ~1 cm⁻¹ accuracy on fundamental frequencies and ~0.1 kcal/mol on reaction energies for systems where it is affordable (roughly ≤ 30–50 atoms with modern implementations), at cost scaling as N⁷ (CCSD(T)) or better with local methods. The framework's promise is *systematic improvability*: each rung (basis set size, correlation level) has a known convergence pattern, so the error is estimable by extrapolation rather than guessed. Its cost is the bottleneck: a CCSD(T)/CBS energy for a 20-atom molecule at one geometry can take days, and a PES requires thousands of geometries — which is why full-dimensional *ab initio* PESs exist for triatomics and tetratomics but only for medium molecules with heavy approximations. Relativistic corrections (scalar relativistic, spin–orbit via Breit–Pauli or Douglas–Kroll) are added perturbatively for heavy elements; QED corrections are negligible except for precision spectroscopy (→ D21). (Level A; src: [D19-B58], [D19-B59], [D19-B60], [D19-B61])

Between the *ab initio* points lies a second methodological layer: **PES representation and fitting**. Ab initio energies are computed at a finite set of geometries; a continuous, differentiable PES for dynamics must interpolate (or fit) those points. The standard representations are permutationally invariant polynomials (PIPs — symmetrized monomials in internuclear distances), reproducing-kernel (Gaussian-process) interpolants, and neural-network fits; each enforces the correct permutational and inversion symmetries of identical nuclei, and each has a characteristic interpolation error that can be estimated by leave-one-out cross-validation. A well-constructed PES reproduces the *ab initio* energies to ~cm⁻¹ and the forces to ~0.1% — good enough that the PES, not the electronic structure, becomes the limiting factor for many applications. The fitting framework is also where the boundary between electronic structure and dynamics blurs: a "spectroscopically accurate" PES is one whose fitted surface reproduces observed vibrational term values, which requires not just accurate energies but accurate *curvatures* — the second derivatives that determine frequencies and tunneling. (Level B; src: [D19-B59], [D19-B60], [D19-B61])

### 6.2.2 Semiempirical and molecular-mechanics frameworks

**Semiempirical methods** (AM1, PM3, PM6, MNDO, extended-Hückel-derived) keep the SCF/MO structure but replace the computationally expensive two-electron integrals with parameterized approximations calibrated to experimental heats of formation, geometries, and spectra. They scale nearly linearly with system size and handle thousands of atoms, at the price of uncontrolled error — accuracy ~5–10 kcal/mol for energies, acceptable for qualitative trends and conformational searches, not for quantitative energetics. **Molecular mechanics / force fields** (MM2/MM3/MM4; AMBER, CHARMM, OPLS classes — implementation depth → D38/D42) go further: they abandon electrons entirely, representing the energy as a sum of bonded terms (bond stretches as harmonic/Morse, angle bends, torsions as Fourier series, plus nonbonded LJ + electrostatics). Force fields are the workhorse of biomolecular and condensed-phase simulation (→ D26/D38) because they are fast enough for nanosecond–microsecond dynamics of ~10⁵ atoms; their parameters are fitted to *ab initio* data and experiment, and their validity is confined to the chemical space of the fit — a force field parameterized on proteins will silently fail on a reactive intermediate or a novel functional group. The framework hierarchy is thus: *ab initio* for accuracy, semiempirical for speed with electronic character, force fields for scale without electrons — and the choice among them is a choice about which physics to keep and which to parameterize away. (Level B; src: [D19-B59], [D19-B60], [D19-B61])

### 6.2.3 Reactive force fields and machine-learned potentials

The frontier of PES frameworks is **machine-learned potentials** (MLPs): a flexible function (neural network, kernel ridge, Gaussian process) is fit directly to *ab initio* energies and forces at a set of geometries, then interpolates to new geometries with near-*ab initio* accuracy at force-field speed — provided the training set covers the relevant configuration space. Behler–Parrinello-type neural network potentials, kernel methods (GDML, GAP), and message-passing graph networks have demonstrated ~meV/atom energy accuracy and reliable forces for systems from small molecules to condensed phases; the open problem is *extrapolation* — an MLP is only as good as the diversity of its training data, and it can fail silently in unexplored regions (transition states, dissociation limits, unusual bonding). **Reactive force fields** (ReaxFF and descendants) occupy a middle ground: bond-order-dependent empirical potentials that can describe bond breaking/forming with MM-like speed, used for large-scale reactive simulations (combustion, catalysis, materials). The conceptual point for molecular physics: these frameworks blur the traditional boundaries — an MLP is a PES that *learns* the BO surface without solving the electronic problem at each point, and its accuracy is bounded by the *ab initio* data it was trained on plus the fidelity of the interpolation. The PES itself remains the BO object of Part 4; what changes is how E_el(R) is computed, not what it means. (Level B; src: [D19-B60], [D19-B61])

## 6.3 Spectroscopic frameworks

Spectroscopy is where the frameworks of Parts 4–5 meet experiment, and the governing framework is the **effective Hamiltonian**: instead of solving the full rovibronic Schrödinger equation, one writes a matrix Hamiltonian in a basis of zero-order states whose parameters (rotational, vibrational, coupling constants) are determined by fitting observed transition frequencies. This is a *phenomenological* framework — it reproduces the spectrum without necessarily reproducing the underlying physics — but it is extraordinarily powerful because the fitted constants are themselves physically meaningful (they encode geometry, force constants, coupling strengths). The effective-Hamiltonian philosophy, codified by Watson [D19-B31] and Bunker–Jensen [D19-B54], is the bridge between the exact molecular Hamiltonian and the observed spectrum.

### 6.3.1 Effective Hamiltonians and Hund's cases

For a diatomic molecule in a given electronic state, the zero-order Hamiltonian is H₀ = B[R] **N**² + spin–orbit + spin–spin + …, where **N** is the rotational angular momentum of the nuclear framework, and the electronic state is characterized by Λ (projection of electronic orbital angular momentum on the internuclear axis), Σ (total electron spin projection), Ω = Λ + Σ (total angular momentum projection), and the reflection/parity labels. **Hund's cases** [D19-B08], [D19-B47] are the four limiting coupling schemes: **case (a)** — spin–orbit and Λ-doubling dominate over rotation (heavy molecules, large Λ, small B): Ω and Λ are good quantum numbers; **case (b)** — rotation dominates over spin–orbit (light molecules, small Λ): N and S are good, J = N + S; **case (c)** — spin–orbit so strong that Λ,Σ are not good but Ω is (heavy halides, actinides); **case (d)** — Λ-doubling so large that Ω± decouple (Rydberg states of some molecules). Real spectra often interpolate between cases — the effective Hamiltonian is built in whichever basis is closest, with the other couplings as perturbations. The term symbols ²Σ⁺, ¹Π, ³Δ_g encode (multiplicity)(Λ)(parity/reflection)(gerade/u) and are the language of every diatomic spectrum; polyatomic molecules add the point-group irrep and the symmetric/asymmetric top labels of §5.2.1. (Level A; src: [D19-B08], [D19-B31], [D19-B44], [D19-B47], [D19-B50])

The effective Hamiltonian is constructed by expanding the exact molecular Hamiltonian in powers of the small parameters (B/ω, spin–orbit/ω, Λ-doubling/B, etc.) and truncating at the order needed for the desired accuracy. The **Dunham expansion** E(v,J)/hc = Σ Y_{kl}(v+½)^k[J(J+1)]^l [D19-B42], [D19-B45] is the simplest example: Y_{kl} are the spectroscopic constants, determined by fitting term values; their ratios encode the potential shape (§5.3.2). For polyatomics the Watson Hamiltonian [D19-B31] and its successors organize the same idea in the rotational subspace. The key methodological point is that effective-Hamiltonian fits are *overdetermined* — many more observed transitions than fitted constants — so the constants are robust and their uncertainties are statistical, not systematic; this is why microwave spectroscopy can determine bond lengths to 10⁻⁵ Å precision even though the underlying electronic structure is only known to ~10⁻³. (Level A; src: [D19-B31], [D19-B42], [D19-B50], [D19-B54])

### 6.3.2 Perturbation expansions: Dunham, Van Vleck, and contact transformations

The systematic version of the effective-Hamiltonian program is **perturbation theory** applied to the molecular Hamiltonian. The Dunham expansion is the result of treating rotation as a perturbation on vibration and expanding in powers of (B/ω); the Watson Hamiltonian is the result of a **Van Vleck contact transformation** — a unitary transformation e^{iS} H e^{−iS} that eliminates the vibration–rotation coupling terms to a chosen order, producing an effective Hamiltonian acting only in the rotational space with renormalized constants. The Van Vleck procedure is the general engine: choose a zeroth-order Hamiltonian H₀ that is exactly solvable, identify the perturbation V = H − H₀, and construct a canonical transformation that removes off-diagonal couplings order by order; the result is an effective Hamiltonian whose matrix elements are the spectroscopic constants. This framework is what makes high-resolution spectroscopy possible: the effective Hamiltonian is small enough to diagonalize exactly, and its parameters are fitted to data rather than computed — a pragmatic but rigorous reduction of an intractable problem to a tractable one. Its failure mode is *resonances*: when two zero-order states are near-degenerate, perturbation theory diverges and the states must be treated by exact diagonalization in the degenerate subspace (the Fermi/Darling–Dennison matrices of §5.3.2) — the effective Hamiltonian must be *resonance-aware*. (Level A; src: [D19-B31], [D19-B50], [D19-B52], [D19-B54])

### 6.3.3 Transition-moment theory and intensity borrowing

The companion framework to the energy-level effective Hamiltonian is the **transition-moment** framework: line intensities are governed by transition dipole moments μ_{fi} = ⟨ψ_f|μ̂|ψ_i⟩, expanded in the same perturbative scheme as the energies. The leading term is the **electronic transition moment** μ_e(R) evaluated at equilibrium geometry (Condon approximation); the next term is the **Herzberg–Teller expansion** μ_e(R) ≈ μ_e(R_e) + Σ_k (∂μ_e/∂Q_k)_e Q_k, which gives intensity to formally forbidden vibronic transitions through the nuclear-coordinate dependence of the transition moment — the "false origins" of §5.6.2. Higher-order terms (Duschinsky rotation for geometry changes between states, anharmonic corrections to the vibrational wavefunctions) refine the intensities further. The framework's power is that it separates *energy* (positions) from *intensity* (strengths): the effective Hamiltonian predicts where lines are, the transition-moment theory predicts how strong they are, and the product gives the spectrum. Its limitation is that transition moments are harder to measure and compute than energies — intensities are more sensitive to basis-set incompleteness, electron correlation, and the Condon approximation's breakdown — so intensity calculations are typically less accurate than frequency calculations by an order of magnitude. (Level A; src: [D19-B30], [D19-B44], [D19-B47], [D19-B52])

For polyatomic molecules the effective-Hamiltonian framework is enriched by **symmetry and coupling**: the Hamiltonian must be invariant under the molecular point group (Bunker–Jensen [D19-B54] provides the group-theoretical machinery), and the fitted constants are organized into irreducible representations that determine which couplings are allowed. Global fits to multiple isotopologues exploit the mass-scaling of the constants — rotational constants scale as 1/mass, vibrational frequencies as 1/√mass, centrifugal-distortion constants as higher powers — so a single potential can simultaneously reproduce the spectra of H, D, and T-substituted species, providing a stringent internal consistency check on the force field. This is the modern descendant of the Dunham program: where Dunham fitted Y_{kl} for one isotopologue, the Watson/Bunker–Jensen program fits a full force field and dipole-moment surface to all available isotopic and vibrational data simultaneously, turning spectroscopy into a precision probe of the PES itself. The framework's ultimate goal — a "spectroscopic force field" accurate enough to predict unobserved transitions and to serve as a benchmark for *ab initio* theory — is realized for small molecules (H₂O, CO₂, CH₄) where the effective Hamiltonian has effectively converged to the exact spectrum. (Level A; src: [D19-B31], [D19-B50], [D19-B52], [D19-B54])

## 6.4 Dynamics frameworks

Dynamics frameworks answer a different question from spectroscopy: not *where* the energy levels are but *how* the molecule moves between them. The frameworks divide into classical/semiclassical (trajectories), quantum (wavepackets), statistical (counting states), and scattering (partial waves) — each valid in a different regime and each with characteristic approximations.

### 6.4.1 Quasiclassical trajectories

The **quasiclassical trajectory (QCT)** framework treats nuclei as classical particles moving on a single potential-energy surface, with initial conditions sampled from the quantum vibrational/rotational distributions (usually via normal-mode action–angle variables). Each trajectory is a solution of Hamilton's equations on the PES; observables (reaction probabilities, product state distributions, scattering angles) are obtained by averaging over an ensemble of trajectories with appropriate initial-condition weighting. QCT is computationally cheap — it scales linearly with trajectory count and handles any PES that can be evaluated — and it captures the *mechanistic* content of dynamics: which geometries lead to reaction, how energy flows between modes, where the reaction bottleneck is. Its limitations are the standard classical ones: it misses tunneling (except via semiclassical corrections), zero-point energy leakage (the classical oscillator has no ZPE, so energy can flow into modes that are quantum-mechanically frozen), and interference effects. The ZPE problem deserves elaboration because it is the dominant quantitative error in QCT: a classical trajectory initialized with the correct quantum *energy* still has the wrong *phase-space distribution* — the classical microcanonical ensemble allows energy to populate low-frequency modes that are quantum-mechanically frozen, so energy flows "downhill" into modes that should be empty, artificially accelerating intramolecular vibrational redistribution and altering product-state distributions. The standard remedy is **quasiclassical initialization with ZPE constraints**: each normal mode is initialized with action J_k = ℏ(v_k + ½) and its conjugate angle sampled uniformly, which preserves the quantum ZPE in the initial conditions; the residual error is that the classical dynamics does not *enforce* ZPE — it can still leak during the trajectory — but the initial-condition fix removes the worst systematic bias. For reactions involving H-atom transfer or light-atom tunneling, semiclassical corrections (Wigner or instanton methods) or full quantum dynamics are required; QCT alone underestimates tunneling-dominated rates by orders of magnitude at low temperature. (Level B; src: [D19-B62], [D19-B63], [D19-B64]) For heavy systems and high energies where ℏω ≪ E, QCT is excellent; for light systems (H, D) and low energies, quantum effects dominate and QCT fails qualitatively. The framework's role in molecular physics is as the *workhorse* of reaction dynamics — it is what makes it possible to compute state-to-state cross sections for systems too large for quantum scattering — and its systematic quantum corrections are an active research area (→ D39). (Level B; src: [D19-B62], [D19-B63], [D19-B64])

### 6.4.2 Wavepacket and nonadiabatic quantum dynamics

The fully quantum framework is **wavepacket propagation**: the nuclear wavefunction Ψ(R,t) is evolved on one or more coupled potential-energy surfaces under the time-dependent Schrödinger equation iℏ∂Ψ/∂t = HΨ, where H includes the nuclear kinetic energy and the (possibly R-dependent) electronic Hamiltonian. For a single adiabatic surface this is a standard wavepacket calculation; for multiple surfaces the electronic states are coupled through the nonadiabatic coupling terms of §5.1.2, and the wavepacket can hop between surfaces — the **surface-hopping** method [D19-B35] approximates this by letting classical trajectories switch surfaces probabilistically according to the local coupling strength, combining QCT efficiency with nonadiabatic physics. The wavepacket framework is the natural language for **femtochemistry** [D19-B38]: pump–probe experiments launch a vibrational/electronic wavepacket on an excited-state PES, and its motion — bond breaking, isomerization, proton transfer — is imaged in real time as a function of pump–probe delay. The framework's strength is that it is *exact* in principle (it solves the same Schrödinger equation as everything else) and *visual* — the wavepacket's position and shape are directly interpretable. Its cost is exponential scaling with dimensionality: exact wavepacket propagation is feasible for ≤ ~6–8 degrees of freedom, so for polyatomics it must be combined with approximations (MCTDH, Gaussian wavepackets, surface hopping, or reduced-dimensionality models). The wavepacket framework also underlies **coherent control**: because the outcome of a photochemical reaction depends on the interference between pathways on different surfaces, shaping the laser pulse (phase, amplitude, timing) can steer the wavepacket toward a chosen product — demonstrated experimentally in diatomics and small polyatomics and a central theme of ultrafast science (→ D39). The connection to spectroscopy is direct: the same wavepacket that propagates on the excited-state PES is what emits the fluorescence spectrum, so time-resolved and frequency-resolved measurements are two views of the same dynamics. (Level B; src: [D19-B35], [D19-B38], [D19-B64], [D19-B65])

### 6.4.3 Statistical theories: RRKM, phase space, and TST

The **statistical** frameworks replace detailed dynamics with state counting. **RRKM theory** [D19-B62], [D19-B63] assumes that the molecule's vibrational energy is fully randomized (IVR) before reaction, so the unimolecular rate depends only on total energy E: k(E) = N‡(E − E₀)/(hρ(E)), where N‡ is the transition-state sum of states and ρ the reactant density of states. **Phase-space theory** generalizes this to bimolecular reactions by counting the available phase space of the products. **TST** [D19-B16], [D19-B17] is the thermal limit of RRKM, with the quasi-equilibrium assumption between reactants and the activated complex; **variational TST** [D19-B36] improves it by optimizing the dividing surface to minimize recrossing. These frameworks are powerful because they need only the PES topology (barrier height, frequencies, moments of inertia) — not the dynamics — to predict rates; their failure mode is *non-statistical* behavior: when IVR is slower than reaction (small molecules, low energies, or specific mode excitation), the rate depends on *how* the energy was deposited, not just how much. The distinction between statistical and dynamical regimes is itself a research frontier — mode-specific chemistry, non-RRKM behavior in van der Waals clusters, and the transition from statistical to dynamical reaction at low energies are all active topics (→ D39). (Level B; src: [D19-B16], [D19-B17], [D19-B36], [D19-B62], [D19-B63])

### 6.4.4 Master equation and energy-grained master equation

For systems in a *bath* — collisions, radiation, condensed-phase environments — the appropriate framework is the **master equation**: dp_i/dt = Σ_j (k_{ji}p_j − k_{ij}p_i), a set of coupled rate equations for the populations p_i of states i. The microscopic input is the set of state-to-state rate constants k_{ij}, obtained from scattering calculations (quantum or classical), from detailed-balance-constrained models, or from experiment. The **energy-grained master equation (EGME)** [D19-B63] is a coarse-grained version: states are grouped by energy rather than by quantum numbers, and the rate constants are energy-transfer probabilities averaged over the manifold — appropriate when the detailed state-to-state dynamics is unknown but the energy-transfer physics is understood (Landau–Teller, dipole–dipole, etc.). The master-equation framework is the bridge between microscopic dynamics and macroscopic observables: it is what converts state-to-state cross sections into pressure-dependent line shapes, relaxation rates, and chemical kinetics. Its assumption is *Markovian* dynamics — the future depends only on the present state, not on the history — which fails for coherent dynamics (wavepacket recurrences, quantum beats) and for strongly coupled systems where memory effects matter. A useful special case deserves mention because it connects directly to spectroscopy: in the impact approximation, where collisions are brief and uncorrelated, the master equation reduces to the standard line-broadening formulas — Lorentzian profiles with width γ = n⟨vσ⟩ (collision rate), Voigt profiles when Doppler broadening is added — recovering the phenomenology of Part 8 without solving the full dynamics. The master equation is thus the *formal* statement of what "collisional broadening" means microscopically: each collision is a transition between internal states, and the line shape is the Fourier transform of the resulting population relaxation. (Level B; src: [D19-B62], [D19-B63])

### 6.4.5 Scattering frameworks: partial waves, glory, and rainbow

The **scattering** framework treats a collision as a quantum-mechanical event governed by the S-matrix: the incoming plane wave is expanded in partial waves (angular momentum eigenstates), each partial wave acquires a phase shift δ_l by the interaction potential, and the differential cross section is dσ/dΩ = |f(θ)|² with f(θ) = (1/2ik)Σ_l (2l+1)(e^{2iδ_l} − 1)P_l(cosθ). The partial-wave expansion is the quantum analog of the classical impact-parameter picture: each l corresponds to an angular momentum ℏ√(l(l+1)) ≈ ℏl and hence to a range of impact parameters; the phase shifts encode how the potential deflects each partial wave. The **glory** (forward scattering enhancement when the deflection function has an extremum near zero degrees) and **rainbow** (caustic singularity where the classical deflection function has a maximum) are semiclassical signatures of the potential's shape — they appear as oscillations in the differential cross section and are direct probes of the intermolecular potential at specific distances. The **diffraction oscillations** at large angles are the quantum interference between partial waves. This framework is where molecular physics meets atomic physics: the same partial-wave formalism applies to electron–molecule scattering (→ D41), atom–molecule collisions (→ D20), and molecule–surface scattering (→ D26). Its quantum-classical boundary is controlled by the ratio of the de Broglie wavelength to the potential range — when λ ≪ R, many partial waves contribute and the classical limit is approached, but quantum oscillations (glory, rainbow, diffraction) persist as long as the potential is smooth enough to support them. (Level A; src: [D19-B62], [D19-B63], [D19-B76])

**Worked example — quantum vs classical regime in Ar–Ar scattering.** Consider two argon atoms colliding at thermal energy E = (3/2)k_BT = (3/2)(1.380649×10⁻²³ J/K)(300 K) = 6.21×10⁻²¹ J ≈ 38.7 meV. The reduced mass is μ = m_Ar/2 = (39.948 u)(1.66054×10⁻²⁷ kg/u)/2 = 3.317×10⁻²⁶ kg — the factor 1/2 is the standard reduced-mass result for two equal masses. The relative de Broglie wavelength is λ = h/√(2μE) = 6.626×10⁻³⁴/√(2·3.317×10⁻²⁶·6.21×10⁻²¹) = 6.626×10⁻³⁴/√(4.12×10⁻⁴⁶) = 6.626×10⁻³⁴/2.03×10⁻²³ = 3.26×10⁻¹¹ m ≈ 0.33 Å — much smaller than the Ar–Ar equilibrium separation R_min ≈ 3.8 Å (LJ σ ≈ 3.4 Å). The wave number is k = 2π/λ = 1.93×10¹¹ m⁻¹, and the number of significant partial waves is l_max ≈ k·R_min = 1.93×10¹¹ × 3.8×10⁻¹⁰ ≈ 73. Unit check: k carries units of inverse length and R_min of length, so their product is dimensionless — as an angular-momentum quantum number must be. Interpretation: ~73 contributing partial waves is large enough that the scattering is essentially classical in character (many interfering waves produce a smooth, nearly classical differential cross section), yet the quantum oscillations — the glory maximum near forward angles, the rainbow caustic at the classical rainbow angle, and the diffraction ripples at large angles — remain observable because they arise from the *shape* of the deflection function rather than from few-wave interference. This is precisely why crossed-molecular-beam experiments (Stern's method, §2.5.1) resolve oscillatory differential cross sections even at thermal energies: the number of partial waves controls the *smoothness* of the cross section, not the *existence* of quantum structure. At ultracold energies (E → 0, the regime of buffer-gas and Stark-decelerated molecules, §2.6.4), only the s-wave (l = 0) contributes and the elastic cross section saturates at σ ≈ 4πa² with a the scattering length — the regime where Feshbach resonances and quantum control become possible (→ D44). (Level B; src: [D19-B62], [D19-B63], [D19-B76])

## 6.5 Comparative framework table

The frameworks of Part 6 are most useful when their domains of validity and characteristic outputs are compared directly. Table 6.1 collects the principal comparisons; the entries are qualitative judgments about regime of validity, not precise error bars — the error of any framework is ultimately bounded by the accuracy of the PES/electronic structure on which it rests.

| Framework pair | Question answered | Regime of validity | Characteristic failure | Typical accuracy |
|---|---|---|---|---|
| VB vs MO | Bonding picture: localized pairs vs delocalized orbitals | VB: organic mechanisms, resonance, qualitative structure; MO: quantitative energetics, magnetism, aromaticity | VB fails for strong correlation/diradicals; MO fails for chemical intuition about localized bonds | Both exact at full-CI limit; MO computationally superior for large systems |
| MO vs QTAIM | What is a bond? Orbital occupation vs density topology | MO: orbital-resolved properties (magnetism, spectroscopy); QTAIM: bond order/strength from ρ(r) | MO orbitals are gauge-dependent; QTAIM needs accurate ρ(r) and is interpretive, not predictive | QTAIM exact given exact ρ(r); MO exact at full-CI |
| *Ab initio* vs force field | How accurate/fast is the PES? | *Ab initio*: benchmark energetics, spectroscopy; FF: large-scale dynamics, biomolecules | *Ab initio* too slow for >50 atoms; FF fails outside fitted chemical space | CCSD(T)/CBS ~1 cm⁻¹, ~0.1 kcal/mol; FF ~1–5 kcal/mol |
| Semiempirical vs MLP | Speed vs accuracy trade-off | Semiempirical: qualitative trends, huge systems; MLP: near-*ab initio* accuracy at FF speed | Semiempirical uncontrolled error; MLP fails outside training set | Semiempirical ~5–10 kcal/mol; MLP ~meV/atom if trained well |
| Effective Hamiltonian vs full diagonalization | How to extract constants from spectra | Effective H: fitted constants, resonance-aware; full diag: exact within basis | Effective H fails at strong perturbation/resonance breakdown; full diag intractable for large molecules | Effective H exact to truncation order; fitted constants statistical |
| TST vs RRKM vs master equation | How to get rate constants? | TST: thermal bimolecular; RRKM: microcanonical unimolecular; master eq: state-to-state kinetics | TST fails for non-equilibrium; RRKM fails for non-ergodic; master eq needs k_ij input | TST ~factor of 2–10 without tunneling; RRKM good if IVR fast; master eq exact given k_ij |
| QCT vs wavepacket | Classical vs quantum dynamics | QCT: heavy systems, high E, large molecules; wavepacket: light systems, tunneling, coherence | QCT misses tunneling/ZPE/interference; wavepacket exponentially expensive | QCT qualitatively right, quantitatively approximate; wavepacket exact but dimension-limited |
| Adiabatic vs diabatic | How to handle electronic states? | Adiabatic: single PES, weak coupling; diabatic: coupled surfaces, strong coupling/CI | Adiabatic fails at conical intersections; diabatic needs careful construction | Both exact if all couplings retained; diabatic better for dynamics through CI |
| Harmonic vs anharmonic | How to treat vibrations? | Harmonic: small amplitude, high frequency; anharmonic: overtones, resonances, dissociation | Harmonic fails for large amplitude, Fermi resonances, bond breaking | Harmonic exact for quadratic PES; anharmonic converges to exact |

Two cross-cutting observations organize the table. First, **every framework is a compression**: VB compresses the wavefunction into localized pairs, MO into delocalized orbitals, QTAIM into density topology, effective Hamiltonians into fitted constants, statistical theories into state counts, and MLPs into learned interpolations. The compression is lossy — it discards information that another framework retains — but it is also *efficient*: the discarded information is precisely what is irrelevant to the question being asked. The art is matching the compression to the question. Second, **the frameworks form a hierarchy of increasing fidelity and decreasing tractability**: force fields < semiempirical < DFT < MP2 < CCSD(T) < full CI for electronic structure; QCT < surface hopping < exact wavepacket for dynamics; harmonic < anharmonic < exact PES for vibrations. Molecular physics is the discipline of navigating this hierarchy — knowing which rung is high enough for the accuracy required and which rung is low enough to be computationally feasible.

**Figure 6.1** (described): A correlation diagram showing the four Hund's cases for a diatomic molecule as a function of the ratio of spin–orbit coupling to rotational spacing (A/B) and of Λ-doubling to rotation. The figure plots schematic energy levels for a ²Π state: at small A/B (case b) the levels are labeled by N and J = N ± ½ with spin–rotation splitting; at intermediate A/B the spin–orbit splitting ΛΣ becomes resolved and the levels approach case (a) labels Ω = 3/2, 1/2; at large A/B the Λ-doublets are fully separated and the levels approach case (d) with Ω± decoupled. The figure illustrates that the "case" labels are not distinct physical regimes but limiting descriptions of a continuous interpolation — the effective Hamiltonian must be built in whichever basis diagonalizes the dominant coupling, with the others treated as perturbations. The pedagogical point: Hund's cases are not laws but *coordinate choices* in angular-momentum space, and the spectroscopist's task is to identify which choice makes the Hamiltonian most nearly diagonal.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        19 — Molecular Physics
CURRENT DOCUMENT ID:   PHYS-D19
CURRENT PART:          6 (complete)
CURRENT CHAPTER:       Part 6
COMPLETED SECTIONS:    Part 6 §§6.1–6.5 complete: §6.1 bonding frameworks
                       (VB Heitler–London → Pauling hybridization/resonance/
                       electronegativity, Kossel ionic theory, VB computational
                       refinements; MO Hund–Mulliken → Mulliken → modern MO,
                       LCAO, SCF connection, VB-MO unitary correspondence;
                       QTAIM atoms-in-molecules and energy-decomposition
                       analysis; Hückel theory and successors extended
                       Hückel/PPP); §6.2 PES frameworks (*ab initio* ladder
                       HF→MP2→CCSD→CCSD(T)/CBS with systematic improvability,
                       semiempirical AM1/PM3/PM6, molecular mechanics
                       MM2/3/4 AMBER/CHARMM/OPLS, reactive force fields
                       ReaxFF, machine-learned potentials and their
                       extrapolation problem); §6.3 spectroscopic
                       frameworks (effective Hamiltonian method, Watson
                       Hamiltonian, Hund's cases a–d and term symbols,
                       Dunham expansion, Van Vleck contact transformation,
                       resonance-aware effective Hamiltonians,
                       transition-moment theory and Herzberg–Teller
                       expansion); §6.4 dynamics frameworks (quasiclassical
                       trajectories and their classical limitations,
                       wavepacket propagation and surface hopping,
                       femtochemistry, RRKM/phase-space/TST statistical
                       theories, variational TST, master equation and
                       EGME, scattering partial-wave formalism, glory/
                       rainbow/diffraction interpretation, worked
                       Ar–Ar scattering example with l_max ≈ 73 partial
                       waves); §6.5 comparative framework table (VB vs MO
                       vs QTAIM; *ab initio* vs FF vs semiempirical vs MLP;
                       effective Hamiltonian vs full diagonalization;
                       TST vs RRKM vs master equation; QCT vs wavepacket;
                       adiabatic vs diabatic; harmonic vs anharmonic) and
                       compression-hierarchy synthesis
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 7a structure/bonding phenomena (next);
                       Parts 7b, 8–15 (see plan/TOC_AND_ALLOCATION.md)
ACTUAL WORD COUNT:     7,317 (wc -w, includes markdown/metadata tokens)
SOURCES CONSULTED:     plan/RECONNAISSANCE.md; plan/TOC_AND_ALLOCATION.md;
                       plan/BIBLIOGRAPHY.md (keys D19-B01–B94, incl. gap-fill
                       B87–B94); MASTER_DIRECTIVE.md; BLUEPRINT.md;
                       STANDARDS_ADDENDUM.md; installments/PHYS-D19-Inst-01.md
                       through PHYS-D19-Inst-04.md
EQUATIONS DOCUMENTED:  Heitler–London H₂ wavefunction and exchange integral;
                       Pauling hybridization and resonance framework;
                       Roothaan–Hall SCF reference (Part 5); Hückel secular
                       determinant and 4n+2 rule; *ab initio* method ladder
                       (HF→MP2→CCSD→CCSD(T)/CBS); semiempirical and MM
                       energy decompositions; MLP training-set limitation;
                       effective Hamiltonian H_eff and Watson Hamiltonian;
                       Hund's cases (a)–(d) coupling schemes and term
                       symbols; Dunham expansion; Van Vleck contact
                       transformation; Herzberg–Teller transition-moment
                       expansion; QCT initial-condition sampling; surface-
                       hopping algorithm; RRKM k(E) = N‡(E−E₀)/(hρ(E));
                       phase-space theory; variational TST; master equation
                       dp_i/dt; EGME coarse-graining; S-matrix partial-
                       wave expansion f(θ) = (1/2ik)Σ(2l+1)(e^{2iδ_l}−1)
                       P_l(cosθ); glory/rainbow/diffraction interpretation;
                       worked Ar–Ar scattering example (λ ≈ 0.33 Å,
                       l_max ≈ 73)
FIGURES DESCRIBED:      Fig. 6.1 Hund's-case correlation diagram for a ²Π
                       state (case b → a → d interpolation as function of
                       A/B and Λ-doubling/B)
IMPORTANT CONCEPTS ESTABLISHED: Framework = controlled approximation with
                       estimable error; VB/MO/QTAIM as three bonding
                       ontologies related by unitary transformation at
                       full-CI limit; PES construction ladder and its
                       accuracy-cost trade-offs; MLPs as learned BO surfaces
                       bounded by training data; effective Hamiltonian as
                       fitted-constant compression of exact dynamics;
                       Van Vleck contact transformation as general engine;
                       Hund's cases as coordinate choices not laws;
                       transition-moment theory as intensity complement to
                       energy-level theory; QCT/wavepacket/statistical/
                       scattering as four dynamical regimes; partial-wave
                       l_max as quantum-classical boundary diagnostic;
                       framework hierarchy of fidelity vs tractability
CROSS-REFERENCES CREATED: D20 (scattering formalism depth, partial-wave
                       theory), D21 (QED corrections), D26/D27/D28
                       (condensed-phase force fields, QTAIM in materials),
                       D30 (clusters), D31/D37 (spectroscopic databases),
                       D38 (biomolecular force fields), D39 (reaction
                       dynamics depth, nonadiabatic mechanisms, MLP
                       development), D41 (electron-molecule scattering),
                       D42 (computational implementation of all PES
                       methods), D44 (ultracold scattering, Feshbach
                       resonances, apparatus)
UNRESOLVED RESEARCH QUESTIONS: none blocking; carried flags persist —
                       ultracold-molecules bibliography gap for Part 15
                       (B87–B94 partially unused; dedicated ultracold
                       primary keys still needed); LJ Part I citation
                       caveat; Level C values (H₂ BO correction, TST
                       barrier/Q, CO A-coefficients) remain flagged
KNOWN ERRORS REQUIRING REVIEW: none identified in this installment
EXACT NEXT GENERATION TASK: Write PHYS-D19-Inst-06.md — Part 7 Part A
                       structure/bonding/complex phenomena (~4,000 w):
                       §7.1 structure phenomena (equilibrium geometries,
                       conformational landscapes, fluxionality,
                       pseudorotation, Jahn–Teller/Renner–Teller,
                       aromaticity/antiaromaticity, isotope effects);
                       §7.2 bonding phenomena (bond formation/breaking as
                       avoided crossings, hydrogen bonding hierarchy,
                       vdW complexes, Zundel/Eigen, hydrated electron);
                       §7.3 begins rotational–vibrational phenomena if
                       space permits (P/Q/R branches, Fermi/Darling–
                       Dennison/Coriolis resonances, Λ/l-doubling,
                       hindered rotation, nuclear-spin statistics).
                       Continue using B87–B94 where historically
                       appropriate; flag ultracold bibliography gap for
                       Part 15 resolution.
```
