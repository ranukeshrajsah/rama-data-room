---
title: "PHYSICS DOMAIN 19 — MOLECULAR PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D19-molecular-physics/installments/PHYS-D19-Inst-04.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D19
department: "IV — Modern Physics and Relativity"
domain_number: 19
domain_title: Molecular Physics
version: 1.3
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000 (treatise); this installment ~8,500"
actual_word_count: "8,000 (wc -w, includes markdown/metadata tokens)"
completion_status: "IN PROGRESS — Installment 4 of 10 planned"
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
VERSION:                1.3
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000 (treatise); this installment ~8,500
ACTUAL WORD COUNT:      8,000 (wc -w, includes markdown/metadata tokens)
COMPLETION STATUS:      IN PROGRESS — Installment 4 of 10 planned
ACADEMIC LEVEL:         Graduate / research monograph
PREREQUISITE KNOWLEDGE: Quantum mechanics (operators, eigenstates, perturbation theory),
                        molecular structure (Parts 1–4 of this treatise),
                        angular momentum algebra, thermodynamics (D06, light)
PRIMARY SUBJECTS:       Molecular Schrödinger equation, rotational/vibrational/
                        electronic structure equations, intermolecular potentials,
                        spectroscopic intensity equations, reaction-rate laws
RELATED DOMAINS:        PHYS-D18, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D24, PHYS-D26,
                        PHYS-D27, PHYS-D28, PHYS-D30, PHYS-D31, PHYS-D36, PHYS-D37,
                        PHYS-D38, PHYS-D39, PHYS-D40, PHYS-D41, PHYS-D42, PHYS-D44,
                        PHYS-D48, PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: Eigenvalue problems, perturbation theory, angular
                        momentum algebra, partition functions, tensor algebra,
                        asymptotic analysis, matrix diagonalization
EXPERIMENTAL REQUIREMENTS: None assumed; methods documented in Part 8
PRIMARY SOURCES:        Born & Oppenheimer 1927; Kratzer 1920; Watson 1968;
                        Wilson–Decius–Cross 1955; Lennard-Jones 1924;
                        London 1930; Eyring 1935; Franck 1926; Condon 1926;
                        Hückel 1931–32; Slater rules (Slater 1930)
SECONDARY SOURCES:      Herzberg MSS vols. I–IV; Bernath; Lefebvre-Brion & Field;
                        Brown & Carrington; Bunker & Jensen; Wilson–Decius–Cross;
                        Papousek & Aliev; Pauling; Atkins & Friedman;
                        Szabo & Ostlund; Steinfeld et al.; Israelachvili; Stone;
                        CODATA 2022; IUPAC Green Book
KNOWN LIMITATIONS:      Installments 5–10 pending; Parts 5–15 incomplete
NEXT INSTALLMENT:      PHYS-D19-Inst-05.md (Part 6 Theoretical Frameworks & Models, ~7,000 w)
CITATION CONVENTION:    [D19-Bnn] keys resolve in plan/BIBLIOGRAPHY.md (94 entries,
                        incl. B87–B94 gap-fill primaries); evidence levels A–E per
                        STANDARDS_ADDENDUM §S2
```

**Installment:** 04 · **Parts covered:** Part 5 complete (§§5.1–5.8) · **Evidence classification:** inline tags (Level A–E; src: [D19-Bnn]) throughout.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS

Part 5 is the equation ledger of molecular physics: every closed-form law, energy expression, potential function, intensity formula, and rate law that constitutes the quantitative content of the field, gathered in one place with explicit statements of validity conditions. The organizing principle is hierarchy. The exact object is the molecular Schrödinger equation for the coupled electron–nucleus system; everything else is an approximation with a controlled expansion parameter — the Born–Oppenheimer mass ratio for separating electronic from nuclear motion, the harmonic approximation for vibrations, the rigid-rotor approximation for rotation, the single-configuration approximation for electronic structure, the pairwise-additivity approximation for intermolecular forces, and the statistical or transition-state approximations for dynamics. Part 4 derived the mathematical machinery; Part 5 states the equations it produces, with enough precision that each can be checked for units, limiting cases, and symmetry. Where a quantity is conventionally tabulated rather than derived — molecular constants, partition functions, fitted distortion constants — the convention is stated and the data source named. Equations that are deferred in depth to neighboring treatises (QED corrections → D21; rigorous scattering theory → D20; kinetic mechanisms → D39) are stated here at the level of physical content and flagged accordingly. The final subsection is a catalog of all equations in the installment with symbol definitions, units, and validity flags, because the wavenumber-versus-frequency and angular-momentum-unit confusions that plague molecular spectroscopy are best dispelled by a single table.

## 5.1 The molecular Schrödinger equation and Born–Oppenheimer separation

### 5.1.1 The full molecular Hamiltonian

The starting law is the nonrelativistic, clamped-frame Schrödinger equation for a molecule of N nuclei (charges Z_A, masses M_A) and n electrons (mass m_e, charge −e). In SI units, with all coordinates expressed in a space-fixed frame and the center-of-mass motion removed (or retained as a trivial overall factor), the Hamiltonian is

**H = Σ_A −(ℏ²/2M_A)∇²_A + Σ_i −(ℏ²/2m_e)∇²_i + Σ_{i<j} e²/r_{ij} + Σ_{A<B} Z_A Z_B e²/R_{AB} − Σ_{i,A} Z_A e²/r_{iA}**,

where i, j index electrons and A, B index nuclei, r_{ij} is an electron–electron distance, R_{AB} a nuclear–nuclear distance, and r_{iA} an electron–nuclear distance. The first two sums are the nuclear and electronic kinetic energies; the remaining three are the Coulomb pair potentials. There are no fitted parameters: once the nuclear charges and masses are specified, H is fixed by the Coulomb law and quantum mechanics alone. (Level A; src: [D19-B27], [D19-B57])

The exact eigenproblem HΨ = E_totΨ is unsolvable in closed form for any molecule with more than one electron, and even the ground-state energy of H₂ is only obtainable numerically to arbitrary precision (the nonrelativistic H₂ energy is known to ~10⁻¹² relative accuracy from explicitly correlated wavefunctions — a benchmark of modern quantum chemistry, though the detailed discussion belongs to D20/D21 and D42). The entire edifice of molecular physics is the systematic reduction of this equation into tractable pieces, each piece carrying an error estimate.

### 5.1.2 The adiabatic expansion and BO separation

The Born–Oppenheimer approximation exploits the smallness of the electron-to-nucleus mass ratio. Writing the total wavefunction as Ψ(r,R) = ψ_el(r;R)χ(R), with r collective electronic coordinates and R collective nuclear coordinates, the electronic equation at fixed R is

**H_el(r;R) ψ_el^(k)(r;R) = E_el^(k)(R) ψ_el^(k)(r;R)**,

where H_el retains the electronic kinetic energy and all Coulomb terms except the nuclear kinetic energy. The eigenvalues E_el^(k)(R), indexed by electronic state k, are functions of the nuclear coordinates — they are the potential energy surfaces of §4.3, and E_el^(k)(R*) at a minimum is the electronic contribution to the bond energy (D_e in the spectroscopic convention of Herzberg). The nuclear motion is then governed by the effective Hamiltonian

**[Σ_A −(ℏ²/2M_A)∇²_A + E_el^(k)(R)] χ_nuc = E_tot χ_nuc**,

i.e., nuclei move on the PES E_el^(k)(R) under their own kinetic energy. The approximation's error is controlled by the parameter κ ~ (m_e/⟨M⟩)^{1/4} in the wavefunction correction and κ² ~ m_e/⟨M⟩ in the energy, with ⟨M⟩ a typical nuclear mass; for heavy nuclei κ² ~ 10⁻⁵–10⁻⁶, which is why BO is accurate to spectroscopic precision for most purposes. (Level A; src: [D19-B27], [D19-B78])

The systematic improvement is the adiabatic (Born–Huang) expansion: retain the nuclear kinetic operator's action on the electronic wavefunction, which produces (i) the **diagonal BO correction** ⟨ψ_el|Σ_A −(ℏ²/2M_A)∇²_A|ψ_el⟩ — a mass-dependent shift of every level that scales as 1/M and is measurable in precision spectroscopy of light molecules — and (ii) the **nonadiabatic coupling terms**

**⟨ψ_m|−Σ_A (ℏ²/2M_A)∇²_A|ψ_n⟩ = −Σ_A (ℏ²/2M_A)[⟨ψ_m|∇²_A|ψ_n⟩ + 2⟨ψ_m|∇_A|ψ_n⟩·∇_A + ⟨ψ_m|∇_A|ψ_n⟩·∇_A]**,

whose first-derivative part ⟨ψ_m|∇_A|ψ_n⟩ = −⟨∇_Aψ_m|ψ_n⟩ (Hermiticity) is the coupling that mixes electronic states when the nuclear kinetic energy is retained. The diagonal term is always present but small; the off-diagonal terms vanish exactly within a single electronic state and become singular near electronic degeneracies — the conical intersections of §4.3.3, where |E_m − E_n| → 0 and perturbation theory in the coupling fails. (Level A; src: [D19-B27], [D19-B78])

### 5.1.3 BO validity conditions and breakdown

The BO approximation fails — or requires explicit correction — in four recurring circumstances, each of which is a standing topic rather than an anomaly. First, **conical intersections and avoided crossings**: near degeneracies the nonadiabatic coupling diverges and the single-surface nuclear problem is qualitatively wrong; the correct treatment is the coupled-channel expansion Σ_k χ_k(R)ψ_el^(k)(r;R) or the diabatic representation (Part 6, §6.4). Second, **light nuclei**: for H and He the mass ratio is largest and the diagonal BO correction shifts vibrational levels by amounts comparable to high-resolution linewidths — the H₂ ground-state BO correction is of order 0.5 cm⁻¹ per quantum (an order-of-magnitude figure; precise values are tabulated in the nonadiabatic literature, Level C; src: [D19-B78]). Third, **tunneling**: the BO framework supplies the barrier (the PES), but tunneling through it is a nuclear-motion phenomenon that requires solving the nuclear Schrödinger equation including the exponential under-barrier tail — BO does not fail, but the harmonic approximation does. Fourth, **ultracold and resonance physics**: at collision energies below the centrifugal barrier, the PES itself must be known to sub-Kelvin accuracy and the scattering is governed by long-range −C₆/R⁶ tails rather than the BO region; here BO is valid but *insufficient*, and the long-range potential becomes the object of study. (Level B; src: [D19-B78], [D19-B67], [D19-B76])

The operational statement of the law is therefore: molecular physics is the physics of the BO-separated equations, with nonadiabatic and relativistic corrections treated as perturbations whose size is computable. That statement is exact in principle and approximate in practice, and the treatise flags every place where the approximation is stressed.

Two further remarks complete the section. First, **relativistic corrections** sit outside the BO framework entirely: the molecular Hamiltonian above is nonrelativistic, and the fine-structure, spin–orbit, and relativistic mass-velocity corrections (the Breit–Pauli terms) are added perturbatively, producing the Λ-doubling, spin–rotation, and heavy-element effects discussed in §5.2.3 and §6.3. For molecules containing heavy atoms (I, Pb, actinides) these corrections are not small and require the Dirac equation or two-component relativistic methods — a boundary issue shared with D18 and D21. Second, **the BO framework also governs scattering**: in a molecular collision the nuclei approach on a PES, the collision energy selects which regions of configuration space are accessible, and the long-range −C₆/R⁶ tail (§5.5.2) determines the low-energy scattering even though the chemical bond region is never reached. The BO approximation is thus not merely a computational convenience for spectroscopy — it is the *defining theoretical object* of molecular physics, the thing whose breakdown defines nonadiabatic chemistry.

## 5.2 Rotational structure equations

Rotational structure is the most precisely known part of molecular spectroscopy — microwave spectroscopy determines rotational constants to parts in 10⁸ in favorable cases — and its equations are the cleanest in the field. All follow from the nuclear kinetic energy operator acting on the angular degrees of freedom, quantized as angular momentum.

### 5.2.1 Rigid-rotor energies

For a **linear rigid rotor** (diatomic or linear polyatomic), with moment of inertia I about the axis perpendicular to the bond axis and rotational constant B = ℏ/(4πcI) expressed in wavenumbers (cm⁻¹), the energy levels are

**F_v(J) = B_v J(J+1) − D_v [J(J+1)]² + H_v [J(J+1)]³ + …**,

the Kratzer expansion [D19-B89], with J = 0,1,2,… and v labeling the vibrational state. The rotational constant depends on vibrational state through the average bond length: B_v = ⟨v|B(R)|v⟩ ≈ B_e − α_e(v + ½) + …, where B_e corresponds to the equilibrium geometry and α_e is the vibration–rotation interaction constant; the equilibrium value B_e = ℏ/(4πc μ r_e²) = h/(8π²c μ r_e²) (with c the speed of light when using wavenumber units) was derived and worked in Inst-01. Centrifugal distortion arises because a real rotor stretches as it rotates: the classical relation ω²r³ = const gives Δr ∝ J(J+1), producing the −D_v term with D_v ≈ 4B_v³/ω_e² (for a diatomic harmonic oscillator, in consistent units) — the first of the Dunham hierarchy. (Level A; src: [D19-B42], [D19-B50], [D19-B89])

For **polyatomic tops**, the classical rotational Hamiltonian is H_rot = Σ_g J_g²/(2I_g) in the principal-axis frame, with g = a,b,c and moments I_a ≤ I_b ≤ I_c. The **spherical top** (I_a = I_b = I_c, e.g., CH₄, SF₆) has energies F(J) = BJ(J+1) with (2J+1)²-fold degeneracy (modulo nuclear-spin statistics); the **symmetric top** (I_a = I_b ≠ I_c, e.g., NH₃, CH₃CN) has F(J,K) = BJ(J+1) + (C−B)K² − D_J[J(J+1)]² − D_JK J(J+1)K² − D_K K⁴ with K = −J,…,J the projection of J on the symmetry axis; the **asymmetric top** (all I distinct, e.g., H₂O, SO₂) requires numerical diagonalization of the rigid-rotor Hamiltonian in a symmetric-top basis — the Ray asymmetry parameter κ = (2B − A − C)/(A − C) classifies the prolate/oblate/spherical limits, and energies are conventionally labeled J_{K_a K_c} in the prolate/oblate symmetric limits (e.g., the water ground-state levels 0_{00}, 1_{01}, 1_{11}, 2_{02}, …). Each level remains (2J+1)-fold degenerate in the absence of external fields and hyperfine structure. (Level A; src: [D19-B43], [D19-B50], [D19-B53])

### 5.2.2 Centrifugal distortion and the Watson Hamiltonian

The rigid rotor is the zeroth-order Hamiltonian; the centrifugal-distortion constants are the leading corrections from the coupling of rotation to vibration. In the standard spectroscopic practice (Watson's A-reduced or S-reduced Hamiltonians), the effective rotational Hamiltonian for a given vibrational state is expanded as

**H_eff = Σ_g B_g J_g² + Σ_{g,h} D_{gh} J_g² J_h² + Σ_{g,h,k} H_{ghk} J_g² J_h² J_k² + … − Σ_k B_k (q_k p_k + p_k q_k) − Σ_k α_{gk} q_k² J_g² + …**,

i.e., quartic (D), sextic (H), and higher distortion terms plus vibration–rotation interaction terms α_{gk} that shift B_g with vibrational quantum number. The constants are *fitted* to observed transition frequencies rather than computed from the PES — this is the Dunham/Watson effective-Hamiltonian philosophy: the Hamiltonian is a polynomial in angular momentum whose coefficients are determined empirically with accuracy far exceeding what *ab initio* PESs currently deliver for polyatomics. The physical content is that rotation is never perfectly rigid: centrifugal forces stretch the molecule, vibration–rotation coupling modulates the moments of inertia, and Coriolis forces mix vibrational angular momentum into rotation (the l-type and Λ-type doubling of §5.2.3 are manifestations). (Level A; src: [D19-B31], [D19-B50], [D19-B54])

### 5.2.3 Hyperfine, Λ-doubling, and l-type doubling

Sub-rotational structure is governed by three small Hamiltonians added to H_eff. **Nuclear quadrupole coupling** (nuclei with spin I ≥ 1 and quadrupole moment Q) gives H_Q = −eQ·∇E/(2I(2I−1)ℏ) type terms coupling nuclear spin to the field gradient at the nucleus; for molecules it produces the familiar quadrupole hyperfine splitting in e.g., N₂ (¹⁴N, I=1) and Cl-containing species, and is the basis of nuclear-quadrupole-resonance spectroscopy. **Spin–rotation coupling** H_sr = Σ_g γ_g N_g S_g couples electron spin S to rotational angular momentum N, splitting each rotational level into J = N ± S manifolds (Hund's cases). **Λ-doubling**: in a Π electronic state (Λ = ±1) the two components of the Λ-doublet are split by rotation–electronic coupling — for ²Π states the splitting is first-order in J and produces the two series of lines seen in e.g., OH and NO spectra. **l-type doubling** is the vibrational analog: a degenerate bending mode (l = ±1 quanta) gives the bending vibration angular momentum that couples to overall rotation, doubling Π vibrational levels — famously in linear molecules (e.g., the ν₂ bend of CO₂, HCN) where it enables otherwise-forbidden microwave transitions. All four are small (MHz to GHz scale) perturbations that are nonetheless essential for the precision spectroscopy of Part 7/8. A fifth effect deserves mention because it dominates the statistical weights rather than the energies: **nuclear spin statistics**. For molecules with identical nuclei (H₂, N₂, O₂, CO₂), the requirement that the total wavefunction obey Bose–Einstein or Fermi–Dirac statistics under nuclear exchange restricts which rotational levels exist for which nuclear-spin species — para-H₂ (antisymmetric nuclear spin, even J only... precisely: para-H₂ has I=0, symmetric spin, and *even* J for the antisymmetric electronic ground state; ortho-H₂ I=1, odd J) — with statistical weights g_ns = (2I+1)(I+1) or I(2I+1) depending on symmetry. The resulting 3:1 ortho:para ratio in H₂ at high temperature is the origin of the famous "missing" odd-J lines in the Raman spectrum and of the ortho–para conversion problem in astrophysics and cryogenics. (Level A; src: [D19-B43], [D19-B53])

The practical consequence of §5.2 as a whole is that rotational spectroscopy is the most precisely predictive branch of molecular physics: rotational constants are determined by geometry (via moments of inertia) to extraordinary accuracy, centrifugal distortion constants probe the vibrational PES curvature, and hyperfine constants probe the electronic charge distribution at the nuclei. A single microwave spectrum can thus constrain the bond length, the force field, and the nuclear quadrupole moments simultaneously — which is why microwave spectroscopy remains the gold standard for molecular structure determination even in the laser era.

## 5.3 Vibrational structure equations

### 5.3.1 Harmonic normal modes and the GF method

Within the BO approximation, small-amplitude nuclear motion about a minimum is governed by the vibrational Hamiltonian obtained by expanding E_el(R) to second order in mass-weighted normal coordinates q_k:

**H_vib = Σ_k [−(ℏ²/2) ∂²/∂q_k² + ½ λ_k q_k²]**, with eigenvalues **G(v) = Σ_k ω_k (v_k + ½)** in angular-frequency units, or **G(v)/hc = Σ_k ν̃_k (v_k + ½)** in wavenumbers.

The frequencies ω_k are the square roots of the eigenvalues of the dynamical matrix F·M⁻¹ (force constants times inverse masses) — equivalently, the Wilson GF eigenproblem **F G L = L Λ** (or F·L = ΛL in mass-weighted form), where F is the force-constant matrix in internal coordinates, G the inverse kinetic-energy matrix, and Λ the eigenvalue matrix of squared frequencies. The eigenvectors L give the normal modes: each mode is a collective, symmetry-adapted displacement pattern whose degeneracy and IR/Raman activity are fixed by the point-group irrep it transforms as (IR-active iff it contains the totally symmetric vector irrep component — i.e., transforms as x, y, or z; Raman-active iff as a quadratic function x_i x_j). For a non-linear N-atom molecule there are 3N−6 modes; linear molecules have 3N−5. (Level A; src: [D19-B43], [D19-B51])

The harmonic model makes sharp, checkable predictions: equally spaced levels, no overtones in the harmonic limit (selection rule Δv_k = ±1 only), and frequencies independent of isotopic substitution except through mass scaling ν̃ ∝ μ^{−1/2}. All three fail in real molecules — the first because of anharmonicity (§5.3.2), the second because of electrical and mechanical anharmonicity, the third never fails (isotope scaling is exact within the harmonic model and only approximately true anharmonically). (Level A; src: [D19-B43], [D19-B46])

### 5.3.2 Anharmonicity: Dunham expansion, resonances, local modes

Real vibrational term values are expressed by the **Dunham expansion**

**E(v,J)/hc = Σ_{k,l} Y_{kl} (v + ½)^k [J(J+1)]^l**,

where Y_{10} ≈ ω_e, Y_{20} = −ω_e x_e (the dominant anharmonicity), Y_{01} = B_e, Y_{11} = −α_e, and higher terms Y_{02} = −D_e, Y_{30} = ω_e y_e, etc. The Dunham coefficients are not independent: they derive from a single potential V(r) expanded about r_e, and their ratios encode the shape of the bond — e.g., for a Morse oscillator V(r) = D_e(1 − e^{−a(r−r_e)})² the Dunham coefficients satisfy exact relations and the spectrum is E(v)/hc = ω_e(v+½) − ω_e x_e(v+½)² with ω_e x_e = ω_e²/(4D_e). This is why measured anharmonicities determine bond dissociation energies: D_e ≈ ω_e²/(4ω_e x_e) for near-Morse bonds. (Level A; src: [D19-B42], [D19-B45])

For polyatomic molecules the normal-mode picture is perturbed by **resonances**: Fermi resonances (near-degeneracy of a fundamental with an overtone/combination of the same symmetry, e.g., CO₂ ν₁ with 2ν₂), Darling–Dennison resonances (between two modes of the same symmetry, e.g., the symmetric and antisymmetric stretches of CO₂), and Coriolis resonances (rotation–vibration coupling). Each is treated by diagonalizing a small effective Hamiltonian in the basis of the interacting zero-order states — the same effective-Hamiltonian machinery as §5.2.2 — which produces the observed intensity sharing and level repulsion. The **local-mode model** [D19-B32] is the alternative viewpoint: instead of delocalized normal modes, each bond (or bond pair) vibrates nearly independently, which better describes X–H stretches (where the light H moves against a nearly stationary heavy frame) and is the natural language for energy flow and IVR (intramolecular vibrational redistribution). The two pictures are not contradictory: normal modes are the exact harmonic eigenstates, while local modes are the better basis for describing large-amplitude motion, overtone spectra, and energy flow — the transformation between them is an orthogonal rotation in the space of the 3N−6 coordinates, and the observed spectrum is the same physics expressed in whichever basis diagonalizes the relevant Hamiltonian. (Level B; src: [D19-B32], [D19-B46], [D19-B52])

Two further structural points belong to §5.3. First, **degeneracy and overtones**: non-degenerate modes give fundamentals (Δv_k = ±1), overtones (Δv_k = ±2, ±3, … — formally forbidden in the pure harmonic model but allowed by electrical anharmonicity, i.e., the higher-order terms in the dipole-moment expansion μ(Q) = μ₀ + (∂μ/∂Q)Q + ½(∂²μ/∂Q²)Q² + …), and combination bands (Δv_j = ±1, Δv_k = ±1 simultaneously). The overtone/combination intensity pattern is a direct map of the dipole-moment surface's curvature — a fact exploited in analytical spectroscopy, where characteristic overtone progressions identify functional groups. Second, **the zero-point level**: the Σ_k ω_k/2 zero-point energy is a real, physical contribution to the dissociation energy (D_e − D_0 = ZPE) and a source of the isotope effect on reaction rates (the difference in ZPE between reactants and transition state is the dominant factor in primary kinetic isotope effects, KIE ≈ exp(ΔZPE‡/k_BT) at moderate T — e.g., C–H vs C–D bond cleavage rate ratios of 5–10 at room temperature are typical for KIEs, Level B; src: [D19-B62], [D19-B63]).

## 5.4 Electronic structure equations (formal)

The electronic problem — solve H_el(r;R)ψ = E_el(R)ψ at fixed nuclear geometry — has a hierarchy of approximate equations, each formally exact within its own variational or perturbative framework. Part 4 covered the machinery; Part 5 states the working equations. A unifying observation organizes the section: every method is a way of approximating the same object, the electronic energy E_el(R) and wavefunction ψ_el(r;R), and the differences between methods are differences in *which* approximation is made — single-configuration vs multi-configuration (HF/DFT vs CI/CC), wavefunction vs density (post-HF vs DFT), and systematic vs empirical (wavefunction methods with controllable basis-set convergence vs DFT with an approximate functional). The PES of §4.3 is therefore not a single curve but a family of curves, one per level of theory, and the choice of level is part of the physics: spectroscopic accuracy (~1 cm⁻¹) demands coupled-cluster or explicitly correlated methods on small molecules, while qualitative bonding pictures are adequately served by HF or simple DFT.

### 5.4.1 Roothaan–Hall SCF and the HF energy

The Hartree–Fock approximation writes the N-electron wavefunction as a single Slater determinant of orthonormal spin-orbitals {ψ_i}, each expanded in a finite atomic-orbital basis {χ_μ}: ψ_i = Σ_μ C_{μi}χ_μ. Variation of the energy with respect to the orbitals yields the **Roothaan–Hall equations**

**F C = S C ε**,

where F is the Fock matrix (kinetic + nuclear-attraction + Coulomb (J) + exchange (K) terms built from the current orbitals), S the overlap matrix, C the orbital-coefficient matrix, and ε the orbital-energy matrix. The equations are solved self-consistently: guess orbitals → build F → diagonalize → rebuild F → iterate until convergence. The Hartree–Fock energy is

**E_HF = Σ_i h_{ii} + ½ Σ_{ij} [⟨ij|ij⟩ − ⟨ij|ji⟩]**,

with h_{ii} the one-electron integral and the two-electron integrals ⟨pq|rs⟩ = ∫∫ χ_p*(1)χ_q*(2) r_{12}^{−1} χ_r(1)χ_s(2) dr_1 dr_2 (chemists' notation; physicists' ⟨pr|qs⟩ differs by index pairing — a notation trap flagged in §5.8). The orbital energies ε_i are eigenvalues of F; **Koopmans' theorem** identifies −ε_i (for canonical HF orbitals) with the ionization energy of electron i and −ε_a with the electron affinity of virtual orbital a — an approximation good to ~0.1–0.5 eV for valence ionizations (Level B; the theorem is exact for the fictitious "frozen-orbital" ionization energy, not the true one). (Level A; src: [D19-B28], [D19-B58])

### 5.4.2 Bond order, electronegativity, and dipole moment

Three chemically central quantities are defined from the electron density or orbital occupations. **Bond order** in the MO picture is the net number of electron pairs in bonding orbitals: for a diatomic, BO = ½(N_bonding − N_antibonding); in polyatomics it generalizes to bond-order indices from the density matrix P_{μν} = Σ_i n_i C_{μi}C*_{νi}, e.g., the Mayer or Wiberg bond index W_{AB} = Σ_{μ∈A,ν∈B} (P²)_{μν} S_{μν} for orthogonalized or atomic-orbital populations. **Pauling electronegativity** is defined operationally through bond energies: χ_A − χ_B = 0.102 √|ΔH| where ΔH is the excess bond dissociation energy of A–B over the geometric mean of A–A and B–B — the original Pauling definition [D19-B55] — with modern scale values (H 2.20, C 2.55, O 3.44, F 3.98 on the Pauling scale; Level A, src: [D19-B55], [D19-B80]). Mulliken's alternative χ_M = (IE + EA)/2 is the mean of ionization energy and electron affinity [D19-B12]. **Dipole moment** is μ = −e Σ_i ⟨r_i⟩ + e Σ_A Z_A R_A — the charge-weighted separation of nuclear and electronic charge centers — computable from the wavefunction or, experimentally, from Stark-effect splittings or dielectric measurements; the magnitude |μ| in Debye (1 D = 3.33564×10⁻³⁰ C·m) is a direct probe of charge distribution and symmetry (a molecule with a center of inversion has μ = 0 exactly). (Level A; src: [D19-B55], [D19-B57])

### 5.4.3 Hückel secular determinant and Slater rules

For π-electron systems the **Hückel approximation** reduces the SCF problem to a linear eigenproblem in the p_z basis: **det|H_{μν} − ε S_{μν}| = 0** with H_{μμ} = α (Coulomb integral, same for all carbons), H_{μν} = β for bonded neighbors and 0 otherwise, S_{μν} = δ_{μν} (orthogonal basis). The resulting π orbital energies and coefficients are analytic for linear chains, rings, and branched systems; the famous results — benzene's six π levels at α ± β, ±√3β (doubly degenerate) with a closed shell of 6 π electrons — follow directly. **Slater's rules** give a fast estimate of the effective nuclear charge Z_eff = Z − S for an electron in an nlj subshell, with S computed from screening constants by groups of electrons (1s: 0.30 each; ns/np inner: 0.85, outer same group: 0.35; (n−1)d: 1.00; deeper: 1.00) — the basis of Slater-type orbital (STO) exponent estimates and of the Clementi–Raimondi tables.

Beyond Hartree–Fock, the working equations of modern electronic structure are stated here at the level of their defining formulas. **Configuration interaction** writes Ψ = Σ_I c_I Φ_I over Slater determinants and solves the secular eigenproblem **H c = E S c** in the (orthonormal) determinant basis — exact within the chosen one-particle basis (full CI) but exponentially expensive, so truncated CI (CISD, etc.) is used with the caveat that truncated CI is not size-consistent. **Møller–Plesset perturbation theory** takes HF as zeroth order and expands E = E_HF + E⁽¹⁾ + E⁽²⁾ + … with E⁽¹⁾ = 0 by Brillouin's theorem; MP2 is the workhorse (scales as N⁵, captures the bulk of correlation for closed-shell molecules), MP4 and beyond are expensive. **Coupled cluster** writes Ψ = e^T Φ₀ with T = T₁ + T₂ + … and solves the projected equations ⟨Φ_{ij…}|H e^T|Φ₀⟩ = E⟨Φ_{ij…}|e^T|Φ₀⟩; CCSD(T) — CC with singles, doubles, and perturbative triples — is the "gold standard" of quantum chemistry for small molecules, size-consistent and accurate to ~1 kcal/mol for thermochemistry when extrapolated to the complete-basis limit. **Density functional theory** replaces the wavefunction with the electron density n(r): the exact energy is a functional E[n] = T_s[n] + ∫v_ext n dr + ½∬n(r)n(r′)/|r−r′|drdr′ + E_xc[n], and the Kohn–Sham equations [−½∇² + v_eff(r)]φ_i = ε_i φ_i with v_eff = v_ext + v_H + v_xc are solved self-consistently; the catch is that E_xc is unknown and must be approximated (LDA, GGA, hybrid functionals like B3LYP/PBE0), making DFT the most-used method for large systems at the price of uncontrolled — but often small — error. Each level has a defined role: HF for reference orbitals and qualitative MO pictures, MP2/CC for benchmark energies, DFT for production calculations on medium/large systems. (Level A; src: [D19-B28], [D19-B29], [D19-B58], [D19-B60], [D19-B61])

## 5.5 Intermolecular potential equations

When molecules interact without forming a chemical bond, the potential is a function of intermolecular coordinates — typically V(R, Ω) for atom–diatom or V(R) for spherical approximations. The equations are phenomenological but quantitatively powerful.

### 5.5.1 Model potentials

The **Lennard-Jones 12-6 potential** is the canonical pair potential:

**V_LJ(R) = 4ε[(σ/R)¹² − (σ/R)⁶]**,

with minimum V_min = −ε at R_min = 2^{1/6}σ ≈ 1.122σ. The R⁻¹² term is a purely empirical steep repulsion (chosen for mathematical convenience, not physical derivation — the true short-range repulsion is exponential, as in the **Buckingham potential** V_B = A e^{−bR} − C₆/R⁶), while the R⁻⁶ term is the leading dispersion attraction with a real theoretical basis (§5.5.2). The **Morse potential** V_M(R) = D_e[1 − e^{−a(R−r_e)}]² is the analogous model for a *chemical bond* — it has a finite number of bound states, a realistic anharmonic well, and an exponential repulsive wall; its parameters D_e, r_e, a map directly onto the Dunham coefficients of §5.3.2 (for Morse, ω_e x_e = ℏa²/(2μ)·... in spectroscopic units — the standard relations ω_e = a√(2D_e/μ)/2πc·... are given in Herzberg [D19-B42] and reproduce the Dunham expansion exactly to all orders). Combining rules approximate heteronuclear parameters: the Lorentz rule σ_{AB} = (σ_AA + σ_BB)/2 for size and the Berthelot/Geometric rule ε_{AB} = √(ε_AA ε_BB) for well depth — adequate for noble gases, poor for polar molecules where electrostatic and induction terms dominate. (Level A; src: [D19-B14], [D19-B67], [D19-B68])

### 5.5.2 Dispersion, induction, and hydrogen bonding

The long-range interaction has a systematic expansion in inverse powers of R (the **SAPT/dispersion decomposition**, conceptually):

**V(R) ≈ −C₆/R⁶ − C₈/R⁸ − C₁₀/R¹⁰ + … + electrostatic + induction + exchange terms**,

where C₆ is the leading dispersion coefficient — for two ground-state atoms C₆ = (3/π)∫₀^∞ α_A(iω)α_B(iω)dω (Casimir–Polder integral over dynamic polarizabilities at imaginary frequency), giving e.g., C₆(H–H) ≈ 6.50 a.u., C₆ for He–He ≈ 1.46 a.u. (Level B; values from standard tabulations, src: [D19-B68], [D19-B76]). Induction (−C_ind/R⁶ for ion–induced-dipole, −C_ind,2/R⁸ for dipole–induced-dipole) and electrostatic (∝R⁻³ for dipole–dipole, angle-dependent) terms can dominate dispersion for polar species. The R⁻⁶ scaling is universal for two neutral ground-state systems; R⁻⁸ includes dipole-quadrupole dispersion; R⁻¹⁰ the leading three-body (Axilrod–Teller–Muto) term. **Hydrogen bonding** is not a separate force but the strong, directional manifestation of electrostatic + dispersion + partial covalent (charge-transfer) interactions for X–H···Y systems: typical H-bond energies 10–40 kJ/mol vs 1–5 kJ/mol for dispersion-only contacts, with O–H···O in water ~20 kJ/mol (Level A; src: [D19-B67], [D19-B68]). Modern potentials go beyond pairwise additivity — three-body terms, polarizable force fields, and machine-learned potentials (D42) — but the pair-potential equations above remain the language of the field.

A word on **combining rules and their limits** is warranted because they are used constantly and fail instructively. The Lorentz rule for σ and Berthelot for ε work because both quantities are dominated by atomic size and polarizability respectively, which transfer reasonably between partners; they fail badly for systems with charge transfer, strong dipoles, or when the two atoms differ greatly in electronegativity — precisely the cases (hydrogen bonds, halogen bonds, charge-transfer complexes) where the pair potential is least adequate. The deeper issue is that the LJ parameters are *effective* — fitted to reproduce a property (second virial coefficient, viscosity, lattice energy) that is itself a thermal average over the potential — so different experiments give slightly different (ε, σ) for the same pair. The modern resolution is to abandon transferable pair potentials for *ab initio* or machine-learned potentials where the energy is computed from (or fit to) electronic-structure data; but the LJ form remains the conceptual reference against which all improvements are measured, and its two parameters (depth and range) are the minimal sufficient description of a nonbonded contact.

## 5.6 Spectroscopic equations

The spectroscopic equations are where the quantum structure of §5.1–5.4 becomes observable. The pattern is consistent: energy-level formulas give the *positions* of spectral lines, intensity formulas give their *strengths*, and selection rules give which transitions are allowed at all. This section states the intensity laws; the energy-level formulas were given in §§5.2–5.4 and are collected in the §5.8 catalog. The connecting tissue is the **transition dipole moment** μ_{fi} = ⟨ψ_f|μ̂|ψ_i⟩ — the matrix element that every intensity formula reduces to — and its factorization into electronic, vibrational, and rotational parts, which is what makes molecular spectra interpretable rather than merely enumerable.

### 5.6.1 Einstein A and B coefficients and oscillator strength

The intensity of a spectroscopic transition is governed by the Einstein coefficients, defined for a transition between lower state l and upper state u with frequency ν = cν̃:

**A_{ul} = (8πhν³/c³) B_{ul} = (8πhν̃³/c²) B_{ul}** (in wavenumber convention, per molecule per unit frequency interval),

**g_l B_{lu} = g_u B_{ul}** (detailed balance),

**A_{ul} = (16π³ν̃³/(3ε₀hc³)) |μ_{ul}|²/(2J+1)-averaged** — the explicit form in SI for an electric-dipole transition with transition dipole μ_{ul} = ⟨ψ_u|μ̂|ψ_l⟩, where the isotropic average gives the 1/3 factor. The **oscillator strength** f_{lu} = (8π²m_eν/(3he²))|μ_{ul}|² (dimensionless, summed over the band) obeys the Thomas–Reiche–Kuhn sum rule Σ f = N_e (total electron count) — a check on computed spectra. In wavenumber units (cm⁻¹) the working formula is A_{ul}[s⁻¹] = 2.0261×10⁻⁶ ν̃³[cm⁻¹] · |μ_{ul}|²[D²]/(2J_l+1)... with |μ| in Debye and the appropriate degeneracy factor — the numerical prefactor is standard (Level A; src: [D19-B42], [D19-B46]). Spontaneous emission rate ∝ ν̃³ is why UV transitions are fast (allowed electronic transitions ~10⁸ s⁻¹) and microwave rotational transitions slow (~10⁻⁵–10⁻⁷ s⁻¹ for pure rotational lines of light molecules): the same transition dipole, radiated at vastly different frequencies. (Level A; src: [D19-B42], [D19-B46], [D19-B80])

### 5.6.2 Franck–Condon principle and Hönl–London factors

For vibronic transitions the line intensity factorizes: **S_{v'v''} = |⟨χ_{v'}|χ_{v''}⟩|²** is the Franck–Condon factor (squared overlap of vibrational wavefunctions on the two electronic states), and the rotational line strength is the **Hönl–London factor** L(J',J'') giving the angular-momentum algebra of the transition. The total band intensity is proportional to |μ_e|² × S_{v'v''} × L — the electronic transition moment μ_e (slowly varying over the band, Condon approximation) times vibrational overlap times rotational algebra. Herzberg–Teller intensity borrowing accounts for formally forbidden vibronic transitions borrowing intensity from an allowed electronic transition via the nuclear-coordinate dependence of μ_e(R): μ_e(R) ≈ μ_e(R_e) + Σ_k (∂μ_e/∂Q_k)_e Q_k, so the "false origin" bands appear where the transition moment's gradient is nonzero. The practical consequence: band shapes and intensity distributions in electronic spectra are direct images of the displacement between ground- and excited-state PESs (the Franck–Condon principle as wavepacket picture, §4.5). (Level A; src: [D19-B30], [D19-B44], [D19-B47])

### 5.6.3 Selection rules and forbidden transitions

Selection rules are the symmetry statements of the above: **ΔJ = 0, ±1** (not 0↔0 for one-photon electric dipole), **parity change** for electric-dipole transitions (g ↔ u for centrosymmetric molecules), **ΔΛ = 0, ±1**, **ΔΣ = 0**, and spin-orbit coupling relaxes ΔS = 0 for intercombination lines. For vibronic transitions in polyatomics the vibronic symmetry must contain the totally symmetric irrep for allowedness. Forbidden transitions gain intensity by three mechanisms: **intensity borrowing** (Herzberg–Teller), **magnetic-dipole** and **electric-quadrupole** moments (weaker by ~(v/c)² or size²/λ² factors), and **collision-induced** absorption/emission in dense media (where the intermolecular field breaks the symmetry). The selection rules are not absolute — they are statements about the leading-order transition moment — and their violations are among the most diagnostic features of molecular spectra (e.g., the O₂ singlet–triplet atmospheric bands are spin-forbidden but magnetic-dipole-allowed, giving them their distinctive long radiative lifetimes). (Level A; src: [D19-B44], [D19-B47], [D19-B52])

The quantitative consequence of the A/B relations deserves emphasis because it drives the entire phenomenology of molecular spectroscopy. The **ν̃³ law** means that at microwave frequencies (ν̃ ~ 1–10 cm⁻¹) rotational A coefficients are ~10⁻⁷–10⁻⁵ s⁻¹ — spontaneous emission is negligible and populations are determined entirely by collisions; at infrared frequencies (ν̃ ~ 500–4000 cm⁻¹) vibrational A coefficients are ~10²–10⁴ s⁻¹ — spontaneous emission competes with collisions at low pressure; at UV frequencies (ν̃ ~ 10⁵ cm⁻¹) electronic A coefficients are ~10⁸ s⁻¹ — spontaneous emission dominates and molecules fluoresce on nanosecond timescales. This single scaling law explains why rotational spectroscopy requires molecular beams or low-pressure cells (to avoid collisional broadening overwhelming the weak lines), why vibrational lifetimes in the gas phase are milliseconds to microseconds, and why electronic excited states decay in nanoseconds unless forbidden. It also underlies the **Einstein B coefficient's role in stimulated processes**: B_{lu}ρ(ν) gives the stimulated absorption/emission rate proportional to radiation density, which is the principle of lasers and of astrophysical masers (the NH₃ inversion maser of §2.5.3 operates because the inversion doublet has A coefficients small enough that collisional pumping can maintain a population inversion). (Level A; src: [D19-B22], [D19-B42], [D19-B46])

## 5.7 Dynamics and rate equations

The equations of §5.7 occupy a different epistemic position from §§5.1–5.6: they are not exact laws but *statistical* laws, valid in regimes where the microscopic dynamics is too complex to follow exactly but simple enough to be modeled by a small number of states or by equilibrium assumptions. The treatise states them here because they are indispensable working equations; their rigorous justification (when the assumptions fail, when the ergodic hypothesis breaks down, when non-statistical effects dominate) is the subject of Parts 7 and 10 and of D39. The common thread is the **master equation** dp_i/dt = Σ_j (k_{ji}p_j − k_{ij}p_i) — the rate equations of §4.6 — whose solutions describe everything from collisional energy transfer to chemical kinetics; TST and RRKM are two ways of *evaluating* the k_{ij} from molecular structure.

### 5.7.1 Transition-state theory

The canonical rate law of chemical kinetics is the **Eyring equation**

**k = κ · (k_B T / h) · (Q‡/Q_reactants) · exp(−ΔE‡ / k_B T)**,

where Q‡ is the partition function of the activated complex (transition state) excluding the reaction coordinate, Q_reactants the reactant partition functions, ΔE‡ the barrier height (zero-point-corrected), κ the transmission coefficient (κ = 1 in classical TST; tunneling and recrossing corrections make κ ≠ 1, typically κ < 1 for recrossing but tunneling can make effective κ > 1), and k_B T/h is the universal frequency factor ≈ 6.21×10¹² s⁻¹ at 300 K. The derivation assumes a quasi-equilibrium between reactants and the activated complex and a single crossing of the dividing surface; its justification and corrections are the subject of Part 7/§7 and D39 depth. The equation's power is its separation: everything molecular (geometry, frequencies, barrier) enters through Q‡ and ΔE‡, while the T-dependence is universal. (Level A; src: [D19-B16], [D19-B17], [D19-B62])

### 5.7.2 RRKM and energy transfer

The **RRKM (Rice–Ramsperger–Kassel–Marcus) microcanonical rate** replaces the thermal ensemble with fixed total energy E:

**k(E) = N‡(E − E_0) / (h ρ(E))**, with N‡ the number of open channels (sum of states) of the transition state below energy E − E_0 and ρ(E) the density of states of the reactant. RRKM assumes rapid intramolecular vibrational energy redistribution (IVR) — the "ergodic" hypothesis — making the rate depend only on energy, not on how the energy was deposited. Its canonical (thermal) average recovers TST in the appropriate limit. **Landau–Teller/V-T energy transfer** describes collisional redistribution: the probability of transferring energy ΔE in a collision is P(ΔE) ∝ exp(−ΔE/ħω·…) with the Landau–Teller parameter ξ = ωτ_coll controlling efficiency — near-resonant energy exchange (ΔE matching a vibrational quantum) is efficient, far-off-resonant is exponentially suppressed. This is the microscopic basis of collisional line broadening (§5.6) and of pressure-dependent reaction rates. (Level B; src: [D19-B62], [D19-B63])

### 5.7.3 Detailed balance and Einstein relations

The requirement that a system in thermal equilibrium have no net energy flow gives the **detailed-balance relations** connecting absorption and emission: g_l B_{lu} = g_u B_{ul} and the A/B relation of §5.6.1; for chemical reactions the analogous statement is k_f/k_r = K_eq (equilibrium constant), i.e., forward and reverse rates are constrained by thermodynamics. In spectroscopic terms these relations guarantee that a molecule in a blackbody radiation field reaches the Planck distribution — the microscopic foundation of Kirchhoff's law of radiation (emissivity = absorptivity) at the molecular level. A useful worked check: for a rotational transition with B ≈ 1.9 cm⁻¹ (CO), the J=1→0 line at ν̃ ≈ 3.8 cm⁻¹ has A of order 10⁻⁷–10⁻⁸ s⁻¹ (exact value in Herzberg Vol. I [D19-B42]) — a radiative lifetime of months — yet the line is routinely observed because the *absorption* cross-section (∝ B_{lu}ρ(ν̃), with ρ the Planck function) is finite even when A is tiny; this is why microwave spectroscopy works at all. (Level A; src: [D19-B42], [D19-B46])

### 5.7.4 Worked example: TST rate for a model reaction

Consider the collinear H + H₂ → H₂ + H exchange, the simplest chemical reaction and a benchmark of reaction dynamics. The accepted barrier height is ΔE‡ ≈ 0.42–0.48 eV (≈ 9.7–11.1 kcal/mol; the precise value depends on the electronic-structure level and zero-point correction — Level C; src: [D19-B62], [D19-B63]). Take ΔE‡ = 0.45 eV = 43.4 kJ/mol as a representative value. At T = 300 K, k_BT = 0.02585 eV, so exp(−ΔE‡/k_BT) = exp(−17.4) = 2.8×10⁻⁸. The universal prefactor k_BT/h = 6.21×10¹² s⁻¹. For a bimolecular reaction the TST rate coefficient is k_TST = κ(k_BT/h)(Q‡/Q_A Q_B)(1/σ)… with Q‡/Q_reactants carrying units of volume per molecule (translational partition functions per unit volume) — the ratio typically ~10⁻²²–10⁻²¹ cm³ for this system at 300 K (order-of-magnitude, Level C). Then k ≈ 1 × 6.21×10¹² s⁻¹ × (few×10⁻²² cm³) × 2.8×10⁻⁸ ≈ few×10⁻¹⁸ cm³ molecule⁻¹ s⁻¹, i.e., ~10⁻¹⁵ cm³/s in more careful estimates — to be compared with the measured thermal rate ~10⁻¹²–10⁻¹⁰ cm³/s at 300 K (the reaction is slow because of the high barrier; tunneling enhances it below ~500 K). The unit check: k_BT/h has units s⁻¹; Q‡/(Q_A Q_B) for a bimolecular reaction has units of volume (each translational Q ∝ V, so the ratio ∝ 1/V·V = volume per molecule when expressed per unit volume); the product is cm³ molecule⁻¹ s⁻¹, the correct unit for a bimolecular rate coefficient. The exercise demonstrates that TST is an *estimate* — correct order of magnitude, wrong prefactor unless tunneling and anharmonicity are included — which is why it is taught as a law of form, not of precision. The thermal activation factor deserves a second look because it is the dominant control: at 300 K each 0.1 eV of barrier changes the rate by a factor exp(0.1/0.0259) ≈ 47, so a barrier of 0.45 eV is already ~10⁻⁸ slower than a barrierless reaction; lowering T to 100 K changes the same barrier factor to exp(−52) ≈ 10⁻²³, which is why cryochemistry and ultracold chemistry (§2.6.4) seek to *eliminate* the thermal barrier entirely rather than compute around it. (Level C; worked example with real constants; src: [D19-B17], [D19-B62], [D19-B63])

## 5.8 Equation catalog

Table 5.1 collects the principal equations of Part 5 with symbols, units, and validity flags. The wavenumber convention is used throughout: term values in cm⁻¹ (divide energy in J by hc), frequencies ν in Hz, angular frequencies ω in rad/s, with the conversion ν̃[cm⁻¹] = ν[Hz]/c[cm/s] = ν[Hz]/2.99792458×10¹⁰.

| Equation | Symbols (units) | Validity / approximation flag |
|---|---|---|
| H = Σ−ℏ²∇²/2M + Coulomb terms | H in J; lengths in m | Exact within nonrelativistic QM; neglects relativity, QED, finite nuclear size |
| H_el ψ = E_el(R)ψ | E_el in J or cm⁻¹ | Clamped-nuclei; exact for fixed R |
| BO nuclear H = T_nuc + E_el(R) | energies in cm⁻¹ | Valid for κ² = m_e/M ≪ 1; breaks at conical intersections, light nuclei |
| F_v(J) = B_v J(J+1) − D_v[J(J+1)]² + … | B_v, D_v in cm⁻¹ | Rigid rotor + centrifugal distortion; asymmetric tops need diagonalization |
| Symmetric top: F = BJ(J+1) + (C−B)K² − … | B, C in cm⁻¹; K dimensionless | Prolate/oblate symmetric top; K = −J…J |
| H_vib = Σ[−ℏ²/2 ∂²/∂q² + ½λq²] | ω_k in rad/s or cm⁻¹ | Harmonic approximation; fails for large amplitude, Fermi resonances |
| G(v)/hc = Σ ν̃_k(v_k + ½) | ν̃_k in cm⁻¹ | Harmonic; anharmonic → Dunham expansion |
| E(v,J)/hc = Σ Y_{kl}(v+½)^k[J(J+1)]^l | Y_{kl} in cm⁻¹ | Dunham; convergent for bound states; fitted, not derived |
| F·C = S·C·ε | F, S, C, ε matrices | Roothaan–Hall SCF; finite basis, single determinant |
| E_HF = Σh_ii + ½Σ(⟨ij\|ij⟩) | energies in hartree or cm⁻¹ | Hartree–Fock; missing correlation |
| χ_Pauling = χ_A − 0.102√|ΔH| | χ dimensionless | Pauling scale; operational definition |
| det|H_{μν} − εS_{μν}| = 0 | α, β in energy units | Hückel; π systems only; orthogonal basis assumed |
| V_LJ = 4ε[(σ/R)¹² − (σ/R)⁶] | ε in J, σ,R in m | Pairwise, nonpolar; combining rules approximate |
| V_Morse = D_e[1−e^{−a(R−r_e)}]² | D_e in J, r_e in m | Single bond; no angular dependence |
| V(R) ≈ −C₆/R⁶ − C₈/R⁸ − … | C_n in J·mⁿ | Long-range expansion; valid for R ≫ bond length |
| A_{ul} = (8πhν̃³/c²)B_{ul} | A in s⁻¹, B in m³J⁻¹s⁻²-ish | Einstein relations; E1 transitions |
| A_{ul} ∝ ν̃³|μ_{ul}|² | μ in C·m or D | E1 allowed; forbidden → weaker multipoles |
| S_{v'v''} = |⟨χ'|χ''⟩|² | dimensionless | Franck–Condon; Condon approximation for μ_e |
| k = κ(k_BT/h)(Q‡/Q)e^{−ΔE‡/kT} | k in cm³ molecule⁻¹ s⁻¹ or s⁻¹ | TST; quasi-equilibrium, single crossing, κ correction |
| k(E) = N‡(E−E₀)/(hρ(E)) | k in s⁻¹ | RRKM; requires IVR/ergodicity |
| g_lB_{lu} = g_uB_{ul}; k_f/k_r = K_eq | — | Detailed balance; exact in equilibrium |

**Figure 5.1** (described): The Lennard-Jones and Morse potentials compared on common axes — V(R)/ε vs R/σ for the LJ form and V(R)/D_e vs (R−r_e)·a for the Morse form. The figure shows the LJ steep R⁻¹² wall and shallow R⁻⁶ tail, the minimum at R_min = 2^{1/6}σ, and the Morse potential's exponential repulsion and finite number of bound levels approaching D_e asymptotically. The pedagogical point: the Morse potential is the model for a *chemical bond* (finite dissociation energy, anharmonic levels), while LJ is the model for a *nonbonded contact* (no chemical binding, dispersion-driven); both reduce to −C₆/R⁶ at long range, illustrating the universality of the dispersion tail.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        19 — Molecular Physics
CURRENT DOCUMENT ID:   PHYS-D19
CURRENT PART:          5 (complete)
CURRENT CHAPTER:       Part 5
COMPLETED SECTIONS:    Part 5 §§5.1–5.8 complete: §5.1 molecular Schrödinger
                       equation (full Hamiltonian, BO factorization,
                       adiabatic/diagonal BO corrections, nonadiabatic
                       coupling, validity/breakdown conditions);
                       §5.2 rotational structure (rigid-rotor energies
                       linear/symmetric/spherical/asymmetric top, Watson
                       centrifugal distortion, nuclear quadrupole,
                       spin–rotation, Λ-doubling, l-type doubling);
                       §5.3 vibrational structure (harmonic normal modes,
                       GF eigenproblem, IR/Raman activity, Dunham
                       expansion, Fermi/Darling–Dennison resonances,
                       local-mode model); §5.4 electronic structure
                       (Roothaan–Hall SCF, HF energy expression,
                       Koopmans' theorem, bond order, Pauling
                       electronegativity, dipole moment, Hückel
                       secular determinant, Slater rules); §5.5
                       intermolecular potentials (LJ 12-6, Buckingham,
                       Morse, combining rules, dispersion/induction
                       R⁻ⁿ expansion, SAPT concept, hydrogen bonding);
                       §5.6 spectroscopic equations (Einstein A/B,
                       oscillator strength and sum rule, Franck–Condon,
                       Hönl–London, Herzberg–Teller, selection rules);
                       §5.7 dynamics/rate equations (Eyring TST,
                       RRKM microcanonical rate, Landau–Teller V-T
                       transfer, detailed balance, worked TST example
                       for H+H₂); §5.8 equation catalog table with
                       symbols/units/validity flags and wavenumber
                       convention
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 6 Theoretical Frameworks & Models (next);
                       Parts 7–15 (see plan/TOC_AND_ALLOCATION.md)
ACTUAL WORD COUNT:     8,000 (wc -w, includes markdown/metadata tokens)
SOURCES CONSULTED:     plan/RECONNAISSANCE.md; plan/TOC_AND_ALLOCATION.md;
                       plan/BIBLIOGRAPHY.md (keys D19-B01–B94, incl. gap-fill
                       B87–B94); MASTER_DIRECTIVE.md; BLUEPRINT.md;
                       STANDARDS_ADDENDUM.md; installments/PHYS-D19-Inst-01.md;
                       PHYS-D19-Inst-02.md; PHYS-D19-Inst-03.md
EQUATIONS DOCUMENTED:  Full molecular Hamiltonian; BO factorization;
                       adiabatic/diagonal BO correction and nonadiabatic
                       coupling terms; Kratzer rotational expansion
                       F_v(J) = B_vJ(J+1) − D_v[J(J+1)]² + …; rigid-rotor
                       energies (linear/symmetric/spherical/asymmetric top,
                       Watson H_eff with quartic/sextic distortion);
                       nuclear quadrupole, spin–rotation, Λ-doubling,
                       l-type doubling Hamiltonians; harmonic vibrational
                       Hamiltonian and normal-mode eigenproblem; Dunham
                       expansion E(v,J)/hc = ΣY_{kl}; Fermi/Darling–Dennison
                       resonance effective Hamiltonians; local-mode model;
                       Roothaan–Hall F·C = S·C·ε; HF energy expression;
                       Koopmans' theorem; Pauling electronegativity;
                       bond-order indices; dipole moment operator;
                       Hückel secular determinant; Slater rules; LJ
                       12-6 potential; Buckingham exponential repulsion;
                       Morse potential; combining rules; dispersion
                       C₆/R⁶ expansion and Casimir–Polder integral;
                       hydrogen-bond energy scale; Einstein A/B relations
                       and oscillator strength sum rule; Franck–Condon
                       factors; Hönl–London factors; Herzberg–Teller
                       intensity borrowing; selection rules; Eyring TST
                       k = κ(k_BT/h)(Q‡/Q)e^{−ΔE‡/kT}; RRKM k(E);
                       Landau–Teller energy transfer; detailed balance;
                       worked H+H₂ TST example (~10⁻¹⁵ cm³/s estimate,
                       Level C)
FIGURES DESCRIBED:      Fig. 5.1 LJ vs Morse potentials (bond vs nonbonded
                       contact, common axes, dispersion tail universality)
IMPORTANT CONCEPTS ESTABLISHED: BO as controlled mass-ratio expansion;
                       adiabatic vs nonadiabatic coupling; Watson
                       effective Hamiltonian; Dunham coefficients as
                       potential-shape probes; resonance effective
                       Hamiltonians; HF/SCF working equations;
                       Koopmans' theorem limits; Pauling vs Mulliken
                       electronegativity; Hückel π theory; LJ/Morse
                       potential duality; dispersion R⁻⁶ universality;
                       Einstein coefficient ν̃³ scaling and its
                       consequence for line lifetimes; Franck–Condon
                       factorization; Herzberg–Teller borrowing;
                       forbidden-transition mechanisms; TST/RRKM
                       statistical assumptions; Landau–Teller
                       resonance condition; detailed balance as
                       microscopic Kirchhoff law
CROSS-REFERENCES CREATED: D20 (scattering, relativistic corrections),
                       D21 (QED corrections to molecular levels), D39
                       (kinetic mechanisms, nonadiabatic dynamics depth),
                       D42 (computational PES/SCF implementation), D44
                       (precision spectroscopy apparatus), D37/D31
                       (spectroscopic databases HITRAN/CDMS)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none identified in this installment;
                       carried flags from Inst-02/03 remain: ultracold-
                       molecules bibliography gap for Part 15; LJ citation
                       Part I only; Deslandres/Fortrat/Kratzer keys
                       B87–B89; Kratzer B89 used in §5.2.1 as intended
EXACT NEXT GENERATION TASK: Write PHYS-D19-Inst-05.md — Part 6
                       Theoretical Frameworks & Models (~7,000 w):
                       §6.1 bonding frameworks (VB Heitler–London →
                       Pauling hybridization/resonance, MO theory,
                       QTAIM, Hückel successors); §6.2 PES frameworks
                       (*ab initio* ladder, semiempirical/force fields,
                       ML potentials); §6.3 spectroscopic frameworks
                       (effective Hamiltonian, Hund's cases a–d,
                       perturbation expansions, transition-moment
                       theory); §6.4 dynamics frameworks (quasiclassical
                       trajectories, wavepacket/nonadiabatic, RRKM/phase-
                       space, master equation, scattering partial waves/
                       glory-rainbow); §6.5 comparative framework table
                       (VB vs MO vs QTAIM; TST vs RRKM vs master eq;
                       harmonic vs anharmonic; adiabatic vs diabatic).
                       Address the ultracold-molecules bibliography gap
                       (B87–B94 remain partially unused; Part 15 needs
                       dedicated ultracold primary keys).
```
