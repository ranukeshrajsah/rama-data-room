---
title: "PHYSICS DOMAIN 19 — MOLECULAR PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D19-molecular-physics/installments/PHYS-D19-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D19
department: "IV — Modern Physics and Relativity"
domain_number: 19
domain_title: Molecular Physics
version: 1.2
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000 (treatise); this installment ~8,500"
actual_word_count: "7,730 (wc -w, includes markdown/metadata tokens)"
completion_status: "IN PROGRESS — Installment 3 of 10 planned"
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
VERSION:                1.2
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000 (treatise); this installment ~8,500
ACTUAL WORD COUNT:      7,730 (wc -w, includes markdown/metadata tokens)
COMPLETION STATUS:      IN PROGRESS — Installment 3 of 10 planned
ACADEMIC LEVEL:         Graduate / research monograph
PREREQUISITE KNOWLEDGE: Quantum mechanics (operators, eigenstates, perturbation theory),
                        atomic structure (D18), angular momentum algebra,
                        point-group representation theory (D03), thermodynamics (D06, light)
PRIMARY SUBJECTS:       Molecular structure, bonding, molecular spectra, potential
                        energy surfaces, molecular dynamics, intermolecular forces
RELATED DOMAINS:        PHYS-D18, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D24, PHYS-D26,
                        PHYS-D27, PHYS-D28, PHYS-D30, PHYS-D31, PHYS-D36, PHYS-D37,
                        PHYS-D38, PHYS-D39, PHYS-D40, PHYS-D41, PHYS-D42, PHYS-D44,
                        PHYS-D48, PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: Linear algebra and matrix diagonalization, group theory
                        (point groups), angular-momentum algebra, variational and
                        perturbation theory, tensor algebra, Fourier transforms
EXPERIMENTAL REQUIREMENTS: None assumed; methods documented in Part 8
PRIMARY SOURCES:        Born & Oppenheimer 1927; Roothaan 1951; Møller & Plesset 1934;
                        Kratzer 1920; Watson 1968; Wilson–Decius–Cross 1955;
                        Henry 1971; Tully 1990
SECONDARY SOURCES:      Herzberg MSS vols. I–IV; Bernath; Lefebvre-Brion & Field;
                        Brown & Carrington; Bunker & Jensen; Pauling; Atkins &
                        Friedman; Szabo & Ostlund; Israelachvili; Stone; Schatz;
                        Shapiro & Brumer
KNOWN LIMITATIONS:      Installments 4–10 pending; Parts 5–15 incomplete
NEXT INSTALLMENT:      PHYS-D19-Inst-04.md (Part 5 Fundamental Laws, Equations & Constants, ~8,500 w)
CITATION CONVENTION:    [D19-Bnn] keys resolve in plan/BIBLIOGRAPHY.md (94 entries,
                        incl. B87–B94 gap-fill primaries); evidence levels A–E per
                        STANDARDS_ADDENDUM §S2
```

**Installment:** 03 · **Parts covered:** Part 4 complete (§§4.1–4.7) · **Evidence classification:** inline tags (Level A–E; src: [D19-Bnn]) throughout.

---

# PART 4 — MATHEMATICAL FOUNDATIONS

Part 4 is the mathematical spine of the treatise: it assembles, in one place, every mathematical structure that molecular physics actually uses. The premise is that molecular physics is not a separate mathematics — it is the *application* of classical mechanics, quantum mechanics, linear algebra, group theory, and numerical analysis to a specific Hamiltonian. What makes the field distinctive is the *chain* of approximations that renders the full many-body problem tractable: the Born–Oppenheimer separation decouples electronic from nuclear motion; the harmonic approximation diagonalizes nuclear motion into normal modes; the effective-Hamiltonian method re-expresses the resulting spectra in terms of a small number of fitted constants; and the S-matrix formalism organizes scattering. Each stage introduces a controlled approximation whose error can in principle be estimated, and each stage has characteristic failure modes that recur throughout Parts 5–15. This installment develops the mathematics at the level of formal statement and worked example; computational implementation (basis sets, algorithms, software) is deferred to D42 and noted only where it changes the physics.

## 4.1 Tooling recap: the mathematical structures molecular physics inherits

Molecular physics consumes, without re-deriving, the machinery of D03 (mathematical physics) and D20 (quantum mechanics). For completeness and notation fixing, the structures are enumerated here with their molecular-specific roles.

**Linear algebra and eigenproblems.** Nearly every quantitative problem in the field is an eigenproblem: the time-independent Schrödinger equation HΨ = EΨ for electronic and nuclear motion; the vibrational normal-mode problem as a generalized eigenvalue problem (matrix products of force constants and inverse masses); the rotational energy problem of the asymmetric top as a diagonalization of the rotational Hamiltonian in a symmetric-top basis; and the electronic-structure problems of Hartree–Fock (nonlinear eigenproblem), configuration interaction (large sparse eigenproblem), and density-functional theory (Kohn–Sham eigenproblem). The practical consequence is that *spectrum = eigenvalue spectrum* is the universal reading rule: spectroscopic term values are eigenvalues of effective Hamiltonians, and every fitted molecular constant is a parameter of a matrix. Diagonalization algorithms, sparse-matrix methods, and iterative eigensolvers are D42 territory; the physics requirement is that the operator be Hermitian (or self-adjoint with boundary conditions) so that eigenvalues are real and eigenvectors orthogonal. (Level A; src: [D19-B57], [D19-B58])

**Group theory and representation theory.** Molecular symmetry is the second foundational structure. Point groups (C₁, C_s, C₂, C_{2v}, C_{3v}, D_{∞h}, T_d, O_h, …) classify nuclei, orbitals, normal modes, and electronic states; their irreducible representations (irreps) determine selection rules (whether ⟨Ψ_f|μ̂|Ψ_i⟩ vanishes by symmetry), activity (IR-active iff a normal mode transforms as a Cartesian vector component; Raman-active iff as a quadratic function), statistical weights of nuclear-spin states (ortho/para ratios follow from the symmetry species of the total wavefunction), and the labels (A₁, E, T₂, …) used throughout Parts 5–7. The working tool is the character table: a finite multiplication table plus orthogonality relations that let one reduce any basis of internal coordinates, orbitals, or spin functions into irreps. The molecular-specific subtlety is the treatment of *permutation–inversion* symmetry for fluxional molecules (e.g., NH₃, CH₅⁺) and the MS group (molecular symmetry group) of Longuet-Higgins, which rigorously treats feasible permutations rather than instantaneous point-group operations. (Level B; src: [D19-B53], [D19-B54])

**Angular-momentum algebra.** Rotation is described by the angular-momentum operators Ĵ_x, Ĵ_y, Ĵ_z satisfying [Ĵ_i, Ĵ_j] = iℏε_{ijk}Ĵ_k, with eigenstates |J M K⟩ labeled by total J, space-fixed projection M, and body-fixed projection K. Coupling of angular momenta (LS, jj, Hund's cases) uses Clebsch–Gordan coefficients and Wigner 3j/6j/9j symbols; spherical harmonics Y_J^M(θ,φ) provide the rotational wavefunctions of symmetric tops. The molecular twist relative to atoms is that the body-fixed frame makes K a good quantum number only approximately (asymmetric tops mix K states), and that vibration–rotation coupling (Coriolis terms, ℏ²-dependent operators) is a first-order perturbation in most spectroscopic Hamiltonians. (Level A; src: [D19-B47], [D19-B50], [D19-B53])

**Variational and perturbation theory.** Both are the workhorses of approximate molecular quantum mechanics. The variational principle — for any normalized trial Ψ, ⟨Ψ|H|Ψ⟩ ≥ E₀ — underlies Hartree–Fock (optimize orbitals within a determinant), configuration interaction (expand in determinants), and modern coupled-cluster and DFT (the latter via the Hohenberg–Kohn and Kohn–Sham theorems, whose molecular content is summarized in §4.4.3). Perturbation theory enters at every level: Rayleigh–Schrödinger for anharmonicity and fine structure, Møller–Plesset for electron correlation, Van Vleck contact transformations for effective Hamiltonians, and Dunham-type expansions for spectroscopic constants. The recurring pitfall is that molecular problems are *nonperturbative* in precisely the regions of interest — bond breaking, conical intersections, resonances — so the validity radius of every perturbative result must be stated, not assumed. (Level A; src: [D19-B29], [D19-B51], [D19-B57], [D19-B64])

**Fourier analysis and time–frequency methods.** Spectra are measured in frequency domain but dynamics live in the time domain; the Fourier transform F(ω) = ∫f(t)e^{iωt}dt connects them. Its molecular uses are concrete: the Fourier transform of a free-induction decay gives the spectrum and its linewidth; the autocorrelation function ⟨Ψ(0)|Ψ(t)⟩ Fourier-transformed gives the stick spectrum of a wavepacket propagation; pump–probe signals are inherently time-domain and require Fourier analysis to extract frequencies; and pressure-broadened line shapes are convolution theorems in disguise (Lorentzian × Gaussian = Voigt). Numerical Fourier transforms and windowing are D42; the physics content is the time–frequency duality and the resolution–duration uncertainty relation Δν·Δt ≳ 1/(2π) that limits every spectroscopic measurement. (Level A; src: [D19-B38], [D19-B69])

**Tensor algebra.** Molecular properties that couple vectors and tensors — polarizability α_{ij}, quadrupole Θ_{ij}, transition moments μ_i, and higher-order hyperpolarizabilities — are rank-2 (or higher) Cartesian tensors whose transformation under rotations is governed by Wigner D-matrices; in practice, isotropic averages (⟨α⟩ = Tr α/3) and anisotropies (γ² = Σ(α_ij − ⟨α⟩δ_ij)²-type measures) suffice for most spectroscopy, but alignment experiments and nonlinear optics require the full tensor. (Level B; src: [D19-B46], [D19-B54])

## 4.2 Classical nuclear motion: the three exactly-solvable models

Before quantization, nuclear motion on a PES is classical Hamiltonian mechanics. Three integrable models carry almost all of the analytic load in molecular spectroscopy: the rigid rotor, the harmonic oscillator, and the hindered/internal rotor. Each is an approximation whose quantum version is obtained by replacing Poisson brackets with commutators.

### 4.2.1 The rigid rotor and the three top types

The rigid rotor assumes fixed internuclear distances and angles — nuclei as point masses rigidly connected. The classical Hamiltonian in terms of the principal moments of inertia I_a ≤ I_b ≤ I_c is H = L_a²/(2I_a) + L_b²/(2I_b) + L_c²/(2I_c), where L_i are body-fixed angular-momentum components. Quantum mechanically the asymmetric-top problem is a matrix eigenproblem in the |J K M⟩ basis with matrix elements involving I_a, I_b, I_c; because [L_a, L_b] ≠ 0 in the body frame, exact closed-form energies exist only for the symmetric limits:

- **Linear molecule** (I_a = I_b = 0, I_c = I): E_J = B J(J+1), B = ℏ²/(2I) in energy units, or in spectroscopic wavenumbers B̃ = h/(8π²cI). Levels are (2J+1)-degenerate in M.
- **Symmetric top** (I_a = I_b ≠ I_c, prolate or oblate): E(J,K) = B J(J+1) + (A − B)K², with K = −J…J, giving K-structure — stacked ladders that split lines into sub-bands.
- **Spherical top** (I_a = I_b = I_c): E(J,K) = B J(J+1), but each J level has additional (2J+1) K-degeneracy removed by centrifugal/vibronic perturbations.
- **Asymmetric top**: no closed form; energies are eigenvalues of the rotational Hamiltonian matrix, expressible through the Ray asymmetry parameter κ = (2I_b − I_a − I_c)/(I_a − I_c) (or equivalently (2B − A − C)/(A − C)), which interpolates between the prolate (κ = −1) and oblate (κ = +1) limits. Water, formaldehyde, and most polyatomics are asymmetric tops; their spectra are the most complex in rotational spectroscopy and the most informative about geometry. (Level A; src: [D19-B50], [D19-B53])

The classical-to-quantum dictionary is direct: a molecule rotates because it has angular momentum; the energy spacing between adjacent J levels is 2BJ, which for a typical molecule (B ~ 1–10 cm⁻¹) puts pure rotational transitions in the microwave/mm-wave region — the physical reason microwave spectroscopy is the tool of choice for structure determination. Centrifugal distortion (the molecule stretches under rotation) breaks the rigid-rotor formula at order B²/ν̃_vib and is treated as a perturbation in Part 5.

Two further structures deserve mention because they recur throughout Parts 5–7. First, **nuclear-spin statistics**: identical nuclei are bosons or fermions, and the total molecular wavefunction must be symmetric or antisymmetric under their exchange; this constrains which combinations of rotational, vibrational, and spin states exist. For homonuclear molecules it produces the ortho/para distinction — H₂'s triplet (ortho) vs singlet (para) nuclear-spin states correlate with odd vs even J — with observable consequences: para-H₂ is IR-inactive (no dipole), ortho-para conversion is slow and metastable, and the spin statistics determine relative line intensities even in heteronuclear contexts where multiple identical nuclei are present (e.g., the 3:1 ortho:para ratio of water's rotational levels). Second, **stark and zeeman effects**: an external electric field mixes rotational states through the permanent dipole moment, shifting levels by ΔE = −μ·E·cos θ in first order (linear Stark effect for symmetric tops, quadratic for linear molecules), while a magnetic field couples through rotational and nuclear magnetic moments. These perturbations are the basis of molecular-beam resonance spectroscopy and molecular clocks, and they are the means by which external fields become spectroscopic observables — the field is not a disturbance to be minimized but a controlled perturbation whose response function encodes the molecule's dipole, polarizability, and magnetic moment. (Level A; src: [D19-B42], [D19-B46], [D19-B50])

### 4.2.2 The harmonic oscillator and the Wilson GF normal-mode problem

The vibrational problem begins with the harmonic approximation: expand the PES about a minimum to second order, E ≈ E_0 + (1/2)Σ_{ij} f_{ij} q_i q_j, where q_i are mass-weighted displacement coordinates and f_{ij} are force constants. Mass-weighting — q_i = √m_i Δx_i — is the crucial transformation that makes the kinetic energy isotropic, T = (1/2)Σq̇_i², so that the problem reduces to coupled harmonic oscillators with unit masses. The equations of motion q̈ = −Fq (F the force-constant matrix) admit normal coordinates Q_k = Σ_i L_{ik} q_i that simultaneously diagonalize F and the mass metric: the eigenvalue problem is

**F L = Λ L**, with Λ_{kk} = λ_k = ω_k²,

giving 3N−6 (nonlinear) or 3N−5 (linear) vibrational frequencies ω_k, plus 3N−6/5 zero eigenvalues corresponding to translations and rotations (the "trivial" modes that must be projected out). This is the **Wilson GF method** [D19-B51]: in redundant internal coordinates (bond stretches, angle bends), the force field F is built from valence force constants and the kinetic-energy matrix G (Wilson's G-matrix, inverse mass-weighted) replaces the simple mass metric; the eigenproblem GF·L = ΛL yields the same frequencies. The G-matrix formalism is what made polyatomic vibrational analysis practical in the 1930s–50s and remains the conceptual backbone of every frequency calculation. (Level A; src: [D19-B51])

The harmonic eigenvectors L_{ik} are the *normal modes*: collective, symmetry-adapted displacement patterns in which all atoms oscillate at a common frequency. Two consequences carry the entire spectroscopic content: (i) each mode's symmetry species (from group theory) decides its IR and Raman activity — the mode must transform as a component of the dipole moment operator (x, y, z) for IR absorption or as a quadratic (xx, xy, …) for Raman scattering; (ii) the eigenvector pattern tells one *which atoms move and how*, which is the physical content of a vibrational spectrum. Anharmonicity (Part 5) perturbs the eigenvalues but not the eigenvector picture qualitatively; local-mode models [D19-B32] treat the failure of normal modes for X–H stretches where strong anharmonic coupling localizes motion onto individual bonds.

The connection between the GF eigenproblem and observable intensities is worth spelling out. The IR absorption intensity of a fundamental transition is proportional to |∂μ/∂Q_k|² — the square of the transition dipole derivative along the normal coordinate — while the Raman intensity is proportional to |∂α/∂Q_k|², the polarizability derivative. Both derivatives are evaluated at equilibrium and transform as vectors/tensors under the molecular point group; by the same selection-rule logic as electronic transitions, a mode is IR-active only if its symmetry species matches a component of the dipole moment, and Raman-active only if it matches a component of the polarizability tensor. For centrosymmetric molecules (e.g., CO₂, ethylene) the mutual exclusion rule applies: no mode is both IR- and Raman-active, because the dipole is odd and the polarizability is even under inversion. This is why Raman spectroscopy is essential for centrosymmetric molecules that are IR-silent — the physics is group theory applied to transition moments, and the experimental consequence is that IR and Raman spectra are complementary, not redundant. (Level B; src: [D19-B43], [D19-B51], [D19-B53])

### 4.2.3 Action–angle variables, internal rotation, and hindered rotors

For integrable systems, Hamiltonian mechanics offers a second representation: canonical transformation to action–angle variables (I_k, θ_k), where the Hamiltonian depends only on actions, H = H(I), and the equations of motion are θ̇_k = ∂H/∂I_k = ω_k, İ_k = 0. The quantization rule I_k → (v_k + 1/2)ℏ recovers the harmonic-oscillator spectrum E = Σℏω_k(v_k + 1/2) — the first justification of the old quantum condition. Action–angle variables are the natural language for perturbation theory on near-integrable systems (vibration–rotation coupling as a small perturbation of uncoupled rotors and oscillators), and they underlie the Van Vleck contact-transformation method used to derive effective Hamiltonians for polyatomics. (Level B; src: [D19-B52], [D19-B64])

**Internal rotation** — torsional motion of a top attached to a frame, as in ethane, toluene, or the methyl groups of most organic molecules — is a hindered rotor: a periodic coordinate φ with potential V(φ) = (V_3/2)(1 − cos 3φ) + (V_6/2)(1 − cos 6φ) + … For V_3 barriers small compared to rotational spacings, the eigenfunctions are Mathieu functions; for large barriers, torsional levels become harmonic-oscillator-like in each well with tunneling splitting between equivalent wells (the ammonia inversion is the extreme case, where the "barrier" is the planar transition state and the tunneling splitting is ~24 GHz — the famous inversion doublet used in the ammonia maser). The mathematical structure — a particle on a ring in a periodic potential — is one-dimensional and exactly solvable (Mathieu equation); the physics content is the competition between free rotation and localization, which spectroscopy reads directly from torsional band spacings. (Level B; src: [D19-B46], [D19-B52], [D19-B62])

## 4.3 Potential-energy-surface mathematics

The PES E_e(R) — defined within the Born–Oppenheimer approximation — is a function on a 3N−6 (or 3N−5) dimensional space of internal coordinates. Its mathematics is differential geometry plus Morse theory: smooth functions, their critical points, and the topology those critical points impose.

### 4.3.1 Stationary points and the Hessian index

A **stationary point** R* satisfies ∇E_e(R*) = 0. The Hessian H_{ij} = ∂²E_e/∂R_i∂R_j (a symmetric (3N−6)×(3N−6) matrix, computable as the mass-weighted force-constant matrix) classifies it: eigenvalues all positive → minimum (stable geometry); one negative eigenvalue → first-order saddle (transition state); k negative eigenvalues → saddle of order k. The negative eigenvalue's eigenvector is the *reaction coordinate* — the direction of instability along which the system descends. This classification is rigorous and computable, and it is the mathematical basis of transition-state theory (§4.6): the dividing surface through a first-order saddle separates reactant from product regions of configuration space. (Level A; src: [D19-B17], [D19-B62])

The Hessian also contains the vibrational frequencies: at a minimum, the positive Hessian eigenvalues are exactly the squared harmonic frequencies ω_k² of §4.2.2 (in mass-weighted coordinates). Thus geometry optimization and frequency analysis are two faces of one computation — find the stationary point, diagonalize the Hessian — and the number of imaginary frequencies is the standard diagnostic: zero imaginary frequencies = minimum, one = transition state, two or more = higher-order saddle (not a valid TS for a single elementary step). This is why "a transition state has exactly one imaginary frequency" is not a convention but a theorem of Morse theory applied to E_e(R). (Level A; src: [D19-B62])

### 4.3.2 The intrinsic reaction coordinate and reaction-path following

The **intrinsic reaction coordinate (IRC)** is the steepest-descent path on the mass-weighted PES from a transition state to the reactant and product minima. In mass-weighted coordinates it satisfies d**s**/dτ = −∇E_e/|∇E_e| with the arc-length parameter τ, and its tangent vector at the saddle is the negative-eigenvalue eigenvector of the Hessian. The IRC is the unique (up to numerical tolerance) "reaction path" — the path a classical trajectory would follow in the absence of kinetic energy — and it is the coordinate in which transition-state properties (barrier height, curvature, tunneling corrections) are naturally expressed. Reaction-path following is a numerical procedure: from the saddle, integrate the steepest-descent ODE until a minimum is reached; predictor–corrector schemes (e.g., the Gonzalez–Schlegel algorithm) keep the path on the steepest-descent manifold. The conceptual depth — how the IRC relates to actual dynamical trajectories, which need not follow it — belongs to D39; the mathematics here is that the IRC is a geodesic-like curve defined by the gradient field of E_e and is computable wherever the PES is smooth. (Level B; src: [D19-B62])

### 4.3.3 Morse-theoretic topology and conical intersections

The global topology of a PES — how many minima, saddles, and higher-order critical points exist and how they connect — is constrained by **Morse theory**: for a smooth function on a manifold, the number and index of critical points are related to the manifold's topology through the Morse inequalities. For molecular PESs the practical content is that *the number of elementary steps is bounded by the number of saddles*, and that reaction networks (the connectivity graph of minima and transition states) are topological invariants robust to perturbation of the PES. This is why enumerating stationary points is a meaningful computational problem and why missing a saddle means missing a reaction channel. (Level B; src: [D19-B62])

**Conical intersections** are the singular points of the BO framework: configurations where two or more electronic eigenvalues of H_el(R) become degenerate. Near such a point the two adiabatic surfaces form a double cone — the "Mexican hat" topology — and the degeneracy cannot be lifted by any nuclear displacement within the degenerate subspace. Mathematically, the degeneracy is a codimension-2 phenomenon (two conditions, not three), which is why conical intersections are *ubiquitous* in polyatomic photochemistry even though they are points in a high-dimensional space. The nuclear kinetic-energy operator couples the two surfaces through the nonadiabatic coupling vector ⟨Ψ_1|∇_R|Ψ_2⟩, which diverges as 1/|R − R_CI| near the intersection — the mathematical signature of BO breakdown. The geometric phase (Berry phase) acquired by a wavefunction transported around a conical intersection is a measurable consequence of this topology (sign change of the electronic wavefunction, demonstrated in the sodium trimer and related systems). Full nonadiabatic dynamics — surface hopping, wavepacket propagation on coupled surfaces — is D39/D42; the mathematics here is the recognition that the BO PES framework fails at precisely the points where the topology demands it. (Level B; src: [D19-B27], [D19-B62], [D19-B64], [D19-B78])

## 4.4 Electronic-structure mathematics

The clamped-nuclei electronic problem — solve H_el(R)Ψ_el = E_el(R)Ψ_el for fixed nuclear coordinates — is the mathematical heart of molecular electronic structure. Its solution hierarchy is: exact (full configuration interaction), systematically improvable (coupled cluster), variational (Hartree–Fock, CI), and density-based (DFT). Each is an eigenproblem or variational problem with different trade-offs between rigor and tractability.

### 4.4.1 The Born–Oppenheimer factorization

The full molecular Hamiltonian is

H = −Σ_A (ℏ²/2M_A)∇²_A − Σ_i (ℏ²/2m_e)∇²_i + Σ_{i<j} e²/r_{ij} + Σ_{A<B} Z_A Z_B e²/R_{AB} − Σ_{i,A} Z_A e²/r_{iA},

with nuclear kinetic terms (∝1/M_A) small compared to electronic terms (∝1/m_e) by the mass ratio κ = m_e/M ~ 1/1836 (H) to ~1/40 000 (heavy nuclei). The BO approximation neglects the nuclear kinetic operator acting on the electronic wavefunction and seeks solutions of the form Ψ(r,R) = ψ_el(r;R)χ_nuc(R). The electronic problem at fixed R is an eigenproblem H_el(r;R)ψ_el = E_el(R)ψ_el; the nuclear problem is then [T_nuc + E_el(R)]χ_nuc = Eχ_nuc, where E_el(R) *is* the PES. The correction terms — the diagonal BO correction ⟨ψ_el|T_nuc|ψ_el⟩ and the nonadiabatic couplings ⟨ψ_m|∇_R|ψ_n⟩ — are the systematic expansion parameter, small except at conical intersections, for light nuclei (H, He), and for high-precision spectroscopy where even the leading correction shifts levels measurably. (Level A; src: [D19-B27], [D19-B78])

### 4.4.2 Hartree–Fock and the Roothaan–Hall equations

The simplest *ab initio* electronic method is the self-consistent-field (SCF) approximation. For N electrons, the Hartree–Fock ansatz is a single Slater determinant of orthonormal spin-orbitals; the energy is minimized variationally, yielding the Hartree–Fock equations — nonlinear eigenvalue equations for the orbitals. In a finite basis {χ_μ} of atomic orbitals, the orbitals expand as ψ_i = Σ_μ c_{μi}χ_μ, and the problem reduces to the **Roothaan–Hall equations** [D19-B28]:

**F C = S C ε**,

where F_{μν} = h_{μν} + Σ_{λσ} P_{λσ}[(μν|λσ) − (μλ|σν)] is the Fock matrix (one-electron integrals h plus Coulomb J and exchange K built from the density matrix P), S_{μν} = ⟨χ_μ|χ_ν⟩ is the overlap matrix (non-orthogonal basis), and C, ε are the MO coefficient matrix and orbital energies. The equations are solved self-consistently: guess P, build F, diagonalize, rebuild P, iterate to convergence — the "SCF cycle." The orbital energies ε_i have direct physical meaning (Koopmans' theorem: −ε_HOMO ≈ ionization energy, −ε_LUMO ≈ electron affinity, approximately), and the total HF energy is an upper bound to the exact ground-state energy (variational principle). The systematic error is **correlation energy** — the difference between HF and exact — which for molecules is typically 1–2% of the total energy but a much larger fraction of chemically relevant energy differences (bond energies, reaction barriers); recovering it is the job of post-HF methods. (Level A; src: [D19-B28], [D19-B57], [D19-B58])

### 4.4.3 Post-Hartree–Fock and density-functional methods (formal level)

The hierarchy of correlation treatments, stated at the formal level (implementation → D42, chemistry depth → D39):

- **Configuration interaction (CI):** expand the exact wavefunction in Slater determinants: Ψ = Σ_I c_I Φ_I, with the HF determinant plus all singly, doubly, … excited determinants. The CI eigenproblem HC = ESc (in the nonorthogonal basis) is a large sparse matrix diagonalization; full CI is exact within the basis but exponentially expensive. Truncated CI (CISD) captures most correlation for small molecules but is not size-consistent.
- **Møller–Plesset perturbation theory (MPn):** treat the difference between the true Hamiltonian and the HF Hamiltonian as a perturbation; MP2 (second order) is the workhorse of *ab initio* thermochemistry — it adds pairwise correlation corrections at cost scaling as N⁵, tractable for medium molecules.
- **Coupled cluster (CC):** Ψ = e^T Ψ_HF with cluster operator T = T₁ + T₂ + …; CCSD(T) (singles, doubles, and perturbative triples) is the current "gold standard" for molecular energetics — size-consistent, rapidly convergent, but N⁷ scaling.
- **Density-functional theory (DFT):** the Hohenberg–Kohn theorem states the ground-state energy is a functional of the electron density ρ(r) alone; the Kohn–Sham construction maps the interacting problem onto noninteracting electrons in an effective potential, yielding eigenvalue equations [−ℏ²∇²/2m + V_eff[ρ]]φ_i = ε_iφ_i with V_eff = V_ext + V_H + V_xc. The unknown exchange–correlation functional V_xc[ρ] is approximated (LDA, GGA, hybrid functionals); DFT gives near-CC accuracy at HF-like cost for many properties but is not systematically improvable and its excited-state content requires time-dependent extensions. The molecular physics point is that DFT is now the default electronic-structure engine for PES construction, and its formal foundations — the Hohenberg–Kohn theorems and the Kohn–Sham construction — are exact; only the functional is approximate.

Two further points complete the picture. First, **size-consistency and size-extensivity**: a method is size-consistent if the energy of two noninteracting fragments equals the sum of their separate energies — HF, MP2, CC, and DFT are size-consistent, but truncated CI (CISD) is not, which is why CISD is rarely used for thermochemistry despite being variational. Size-extensivity (energy scales linearly with system size) is a related but distinct property that CC satisfies exactly and MPn only approximately. These properties matter because bond energies and reaction energies are *differences* of total energies, and any method that fails size-consistency introduces errors proportional to the number of electrons — a systematic error that grows with molecular size and cannot be removed by basis-set improvement. Second, **basis-set dependence**: all these methods are defined relative to a finite basis {χ_μ}; the complete-basis-set limit is approached by systematic enlargement (cc-pVnZ hierarchies), and the residual basis-set error is a separate, controllable source of uncertainty from the electron-correlation error. The practical consequence is that *ab initio* molecular energetics has two independent convergence axes — correlation treatment and basis-set completeness — and modern composite methods (e.g., W1/W2, G4-type protocols) extrapolate along both to approach the exact nonrelativistic, clamped-nuclei limit. (Level B; src: [D19-B57], [D19-B58], [D19-B60], [D19-B61])

### 4.4.4 Many-electron wavefunctions: determinants, spin, and spatial symmetry

The N-electron wavefunction must be antisymmetric under electron exchange (Pauli principle), which forces it to be a linear combination of **Slater determinants** Φ = det[ψ₁(1)ψ₂(2)…ψ_N(N)] — antisymmetrized products of spin-orbitals. Determinants automatically satisfy the antisymmetry; they also automatically handle electron indistinguishability, which is why the exchange term in Hartree–Fock exists at all. The remaining structure is symmetry adaptation: molecular orbitals transform as irreps of the point group, so the determinant's total symmetry species is the direct product of its occupied orbitals' species — this is what makes "the ground state is ^1A₁ and the first excited state is ^1B₂" a statement about wavefunction symmetry, not just energy. Spin adaptation — constructing eigenfunctions of S² and S_z rather than individual determinant spin couplings — is a further linear-algebra step needed for open-shell molecules (O₂, NO, radicals) where multiple determinants share the same spatial symmetry. The connection to spectroscopy is direct: electronic term symbols (^1Σ⁺, ^3Π, …) are labels for the symmetry species of these determinants, and selection rules for electronic transitions are statements about whether ⟨Φ_f|μ̂|Φ_i⟩ is nonzero by symmetry. (Level A; src: [D19-B46], [D19-B53], [D19-B57])

## 4.5 Spectroscopy mathematics: from Hamiltonians to observables

Spectroscopy is the inverse problem of the preceding sections: measured term values are eigenvalues of effective Hamiltonians; intensities are matrix elements of transition operators. The mathematics is perturbation theory applied to near-integrable molecular Hamiltonians, organized by the Dunham expansion.

### 4.5.1 The Dunham expansion and effective Hamiltonians

For a diatomic molecule, the exact rovibrational energies can be written as a double power series in the vibrational and rotational quantum numbers — the **Dunham expansion** [D19-B89]:

E(v,J)/hc = Σ_{k,l} Y_{kl} (v + 1/2)^k [J(J+1)]^l,

where Y_{kl} are the Dunham coefficients. The leading coefficients have direct physical meaning: Y_{01} ≈ ω_e (harmonic vibrational frequency), Y_{10} ≈ B_e (equilibrium rotational constant), Y_{11} ≈ −α_e (vibration–rotation interaction), Y_{02} ≈ −D_e (centrifugal distortion), Y_{20} ≈ −ω_e x_e (first anharmonicity). Higher coefficients describe finer effects. The Dunham coefficients are *defined* by the expansion and *computed* from the potential curve and the nuclear masses via Dunham's 1932 theory; experimentally they are fitted to measured term values. The expansion converges for bound states below dissociation and breaks down near dissociation where the level density diverges. (Level A; src: [D19-B89], [D19-B42], [D19-B45])

For polyatomic molecules, the equivalent structure is the **effective Hamiltonian** — a Hamiltonian written in terms of the good quantum numbers and spectroscopic constants rather than the full nuclear coordinates. The Watson Hamiltonian [D19-B31] is the canonical form: it expresses the vibration–rotation Hamiltonian in terms of rotational constants that are functions of vibrational coordinates (B_v = B_e − Σα_i(v_i + d_i)), vibration–rotation interaction terms, and centrifugal distortion operators of increasing order. The effective Hamiltonian is not an approximation in the same sense as harmonic or rigid-rotor models — it is an *exact* reformulation in a chosen basis, with the approximation entering when the operator is truncated to the terms that are resolvable spectroscopically. The fitted constants (B_e, α_e, D_e, q, etc.) are thus both physical parameters (moments of inertia, force constants, electronic matrix elements) and mathematical parameters of a truncated operator; their extraction from spectra is the central inverse problem of molecular spectroscopy. (Level A; src: [D19-B31], [D19-B50], [D19-B53])

### 4.5.2 Selection rules, transition moments, and Hönl–London factors

A spectroscopic transition i → f has intensity proportional to |⟨Ψ_f|μ̂|Ψ_i|², where μ̂ is the transition dipole operator (for electric-dipole transitions). The **selection rules** are the symmetry and angular-momentum constraints on this matrix element: for a linear molecule, ΔJ = 0, ±1 with the J=0↮0 rule for ΔJ=0; ΔΛ = 0, ±1 for electronic transitions; parity must change for electric-dipole transitions. For polyatomics, the selection rule is expressed in point-group language: the direct product Γ_f ⊗ Γ(μ) ⊗ Γ_i must contain the totally symmetric irrep for the transition to be allowed. **Forbidden transitions** have vanishing leading-order matrix elements but acquire intensity through mechanisms that break the idealized symmetry: Herzberg–Teller vibronic coupling (the vibrational motion modulates the electronic transition moment), spin–orbit coupling (mixing singlet and triplet states), or external fields (Stark/Zeeman mixing). (Level B; src: [D19-B46], [D19-B53])

The **line strength** S(J′,J″) — the rotational part of the transition probability — is computed by angular-momentum algebra. For a ^1Σ–^1Σ transition of a diatomic, the Hönl–London factors give S ∝ (J″+1) for the R branch (ΔJ = +1), S ∝ J″ for the P branch (ΔJ = −1), and S ∝ J″(J″+1) for the Q branch (ΔJ = 0, forbidden for Σ–Σ but allowed when Λ ≠ 0). These factors are pure angular-momentum algebra — Clebsch–Gordan coefficients in disguise — and they determine the relative intensities within a band independent of the electronic transition moment. For symmetric tops, K-dependent Hönl–London factors produce the characteristic sub-band structure; for asymmetric tops, the line strengths require numerical diagonalization of the rotational Hamiltonian. The oscillator-strength sum rule — Σ_f f_{if} = N_e (the Thomas–Reiche–Kuhn sum rule) — provides a global check on the consistency of measured intensities.

The transition moment itself — ⟨Ψ_f|μ̂|Ψ_i⟩ — is a tensor contraction over all molecular coordinates. For a vibronic transition it factorizes (in the Born–Oppenheimer and Condon approximations) into an electronic part ⟨ψ_f^el|μ̂_el|ψ_i^el⟩ times a Franck–Condon vibrational overlap ⟨χ_f|χ_i⟩ times a rotational Hönl–London factor — the product structure that makes spectrum simulation tractable: the electronic transition moment is computed once, the vibrational overlaps are multidimensional integrals (§4.5.4), and the rotational factors are angular-momentum algebra. This factorization is the reason a single *ab initio* electronic-structure calculation can predict an entire band system's intensity pattern — the same transition moment, weighted by different Franck–Condon factors and Hönl–London factors, generates all the lines. Deviations from factorization — Duschinsky rotation, Herzberg–Teller borrowing, non-Condon effects — are the physics of intense but nominally forbidden bands and are the subject of Parts 6–7. (Level B; src: [D19-B46], [D19-B54])

### 4.5.3 Einstein coefficients, detailed balance, and the Fermi golden rule

The connection between spectroscopy and dynamics runs through the **Einstein coefficients**: A_{fi} (spontaneous emission), B_{fi} (stimulated emission), B_{if} (absorption). Their relations are fixed by detailed balance and the Planck radiation law:

A_{fi} = (8πhν̃³/c²)·B_{fi} = (8πhν³/c³)·B_{fi},   g_i B_{if} = g_f B_{fi},

where g_i, g_f are the degeneracies and ν̃ the wavenumber (the c² vs c³ distinction reflects the cm⁻¹ vs Hz convention — a classic source of unit errors). The A coefficient is the observable spontaneous-emission rate (s⁻¹); it is related to the transition dipole moment by

A_{fi} = (64π⁴ν̃³/(3hc³))·|μ_{fi}|²   (in cgs; SI form adjusts powers of ε₀),

showing that emission rate scales as ν³ — the reason UV transitions are fast (ns) and microwave transitions are slow (years for pure rotational spontaneous emission, which is why rotational spectroscopy uses absorption, not emission). The **Fermi golden rule** provides the microscopic expression for transition rates: Γ_{i→f} = (2π/ℏ)|⟨f|V̂|i⟩|²ρ(E_f), where V̂ is the perturbation (radiation field, collision, nonadiabatic coupling) and ρ(E_f) is the density of final states. The golden rule is the universal rate formula of molecular physics — it governs radiative decay, collisional energy transfer, predissociation, and nonadiabatic transitions — and its three factors (coupling matrix element, density of states, perturbation strength) organize all spectroscopy into transition-moment × density-of-states products. (Level A; src: [D19-B46], [D19-B47], [D19-B54])

### 4.5.4 Franck–Condon integrals and Duschinsky rotation

The intensity distribution within an electronic band system is governed by **Franck–Condon factors** — overlaps of vibrational wavefunctions on the initial and final electronic surfaces:

FC(v′,v″) = |⟨χ_{v′}(Q′)|χ_{v″}(Q″)⟩|².

For a single harmonic mode with displaced equilibrium positions (the Condon approximation), the overlap is a Poisson distribution in the displacement parameter Δ = √(μω/2ℏ)·ΔQ, giving the characteristic Franck–Condon progression — intensities peak at v′ ≈ Δ² and fall off as a Poisson envelope. For polyatomics, the normal modes of the two electronic states differ in both frequency and direction: the **Duschinsky rotation** matrix J relates them, Q′ = JQ″ + K (with Duschinsky matrix J and displacement vector K), and the Franck–Condon integrals become multidimensional harmonic-oscillator overlaps — computable by recursive algorithms but no longer analytic. The physics content is that electronic transitions are vertical (nuclei don't move during the ~10⁻¹⁵ s electronic transition), so the vibrational-state distribution reflects the *shape mismatch* between initial and final surfaces; this is why electronic spectra are broad progressions rather than sharp lines, and why the Franck–Condon envelope is a direct probe of geometry change upon excitation. (Level B; src: [D19-B30], [D19-B44], [D19-B51])

## 4.6 Dynamics and scattering mathematics

The dynamics of molecular collisions and photodissociation is organized by the S-matrix formalism — the quantum-mechanical generalization of the classical trajectory picture — and by master equations for energy transfer.

### 4.6.1 The S-matrix, cross sections, and partial waves

For a collision between two molecules, the scattering problem is formulated in terms of asymptotic channels — each channel α = (internal states of fragments, orbital angular momentum L, total energy E). The **S-matrix** S_{αβ} relates incoming to outgoing channel amplitudes; the observable cross section for transition α → β is

σ_{α→β} = (π/k_α²)·(2J+1)-averaged |S_{αβ} − δ_{αβ}|²-type expression,

more precisely σ_{α→β} = (π/k_α²) Σ_J (2J+1)|T^J_{αβ}|² with T = S − I, where k_α is the wave number in channel α and the sum runs over total angular momentum J. The **partial-wave expansion** decomposes the scattering amplitude into contributions of definite total angular momentum J — analogous to the partial-wave expansion of electron scattering in atoms — and each partial wave corresponds classically to an impact parameter b ≈ (J+1/2)/k. The physical content is that low-energy collisions are s-wave dominated (isotropic), higher energies probe higher partial waves (diffraction oscillations in the angular distribution), and resonances appear as poles of the S-matrix in the complex energy plane — shape resonances (trapped behind a centrifugal barrier in the entrance channel) and Feshbach resonances (bound states in closed channels coupled to the open channel). This is the same mathematics as atomic scattering (D20) applied to molecular channels; the molecular specificity is the richness of internal states (rotation, vibration, electronic) that makes the channel space large and the spectrum dense.

The classical limit of the S-matrix is the quasiclassical trajectory picture: each partial wave corresponds to a family of classical trajectories at a definite impact parameter, and the quantum cross section is the incoherent sum over them weighted by the S-matrix phase. The observable signatures — **glory** (forward-scattering enhancement when trajectories bunch at the rainbow angle), **rainbow** (the caustic where the deflection function has an extremum), **diffraction oscillations** (interference between trajectories passing on opposite sides of the repulsive core), and **orbiting resonances** (temporary capture in the attractive well) — are all direct consequences of the interference structure of the partial-wave sum. State-to-state differential cross sections measured in crossed molecular beams resolve these features experimentally, and they are the most detailed probes of the intermolecular potential available: the glory and rainbow positions encode the well depth and position, the diffraction period encodes the repulsive wall steepness, and the resonance positions and widths encode the long-range potential and coupling strengths. (Level B; src: [D19-B62], [D19-B63])

### 4.6.2 Rate equations and the master equation

For systems with many internal states — a gas of molecules exchanging rotational and vibrational energy, or a molecule undergoing predissociation through coupled channels — the dynamics is statistical rather than coherent. The **master equation** governs the time evolution of state populations p_i:

dp_i/dt = Σ_j [k_{j→i}p_j − k_{i→j}p_i],

with rate constants k_{i→j} given by Fermi golden rule expressions (collisional coupling × density of states). At equilibrium, detailed balance requires k_{i→j}/k_{j→i} = (g_i/g_j)e^{−(E_i−E_j)/k_BT}, recovering Boltzmann populations. The **energy-grained master equation (EGME)** variant — used for unimolecular reaction rates and collisional energy transfer — groups states by energy rather than quantum number, reducing the dimensionality while preserving the essential physics. The master equation is the mathematical bridge between microscopic state-to-state cross sections and macroscopic rate laws: it is how a few measured cross sections become a prediction of relaxation times, line shapes, and reaction yields. Its depth — RRKM theory, variational TST, chemical activation — belongs to D39; the mathematics here is the linear rate-equation structure and the detailed-balance constraint that guarantees thermodynamic consistency. (Level B; src: [D19-B18], [D19-B62], [D19-B63])

### 4.6.3 Wavepacket propagation on coupled surfaces

For photochemical and nonadiabatic dynamics, the coherent quantum description is wavepacket propagation: the nuclear wavefunction Ψ(R,t) evolves under the time-dependent Schrödinger equation iℏ∂Ψ/∂t = H_nucΨ on one or more coupled PESs. On a single surface, propagation is straightforward (split-operator Fourier methods, Chebyshev propagators); on coupled surfaces — near conical intersections where the BO approximation fails — the nuclear kinetic operator couples the electronic states and the propagation must include nonadiabatic coupling terms. The **surface-hopping** approximation [D19-B35] treats the nuclei classically but allows stochastic hops between surfaces at points of strong coupling — the workhorse of trajectory-based nonadiabatic dynamics. The mathematical content is the time-dependent Schrödinger equation on a multi-dimensional PES with nonadiabatic coupling; the physical content is that femtochemistry observes exactly this propagation — the motion of a nuclear wavepacket prepared by a femtosecond pump pulse and probed by a delayed pulse [D19-B38]. (Level B; src: [D19-B35], [D19-B38], [D19-B64], [D19-B65])

## 4.7 Numerical methods: a pointer to D42

The mathematical structures of §4.2–§4.6 become computational problems: geometry optimization (finding stationary points of E_e(R)), frequency analysis (Hessian diagonalization), PES scanning and interpolation, electronic-structure solution (SCF cycles, CI diagonalization, DFT self-consistency), spectrum simulation (line lists from effective Hamiltonians, Franck–Condon factor calculation, Duschinsky rotation), and dynamics (trajectory integration, wavepacket propagation, master-equation solution). The algorithms — Newton–Raphson and trust-region optimization, sparse eigensolvers, basis-set construction, path-integral methods — are the subject of D42. The physics-level point is that every numerical method inherits the approximations of the underlying model: a frequency calculation is only as good as the electronic-structure method that produced the Hessian, and a dynamics simulation is only as good as the PES on which it propagates. (Level B; src: [D19-B60], [D19-B61])

### 4.7.1 Worked example: the CO rotational constant and its microwave line

A quantitative demonstration of the rigid-rotor model and unit discipline. Carbon monoxide is a heteronuclear diatomic (^1Σ⁺ ground state), so it has a permanent dipole moment and pure rotational transitions are electric-dipole allowed. Herzberg Vol. IV gives the spectroscopic constants (in cm⁻¹): B_e = 1.93128087, α_e = 0.01750441, D_e = 6.121×10⁻⁶ [D19-B45]. The ground-vibrational-state rotational constant is

B_0 = B_e − α_e(v + 1/2)|_{v=0} = B_e − α_e/2 = 1.93128 − 0.00875 = 1.92253 cm⁻¹.

(The vibration–rotation interaction α_e lowers B in excited vibrational states because the average bond length increases with vibrational excitation — the molecule "spins slower" when vibrating.)

For a rigid rotor, the J=1→0 rotational transition has wavenumber

ν̃ = F(1) − F(0) = 2B_0 = 3.84506 cm⁻¹,

where F(J) = B_0 J(J+1) (ignoring centrifugal distortion D_e for this order-of-magnitude check; D_e contributes −4D_e ≈ −2.4×10⁻⁵ cm⁻¹, negligible at four figures). Converting to frequency:

ν = c·ν̃ = 2.99792458×10¹⁰ cm·s⁻¹ × 3.84506 cm⁻¹ = 1.1528×10¹¹ Hz = 115.28 GHz.

Unit check: c in cm·s⁻¹ × wavenumber in cm⁻¹ = s⁻¹ ✓. This is the famous CO J=1→0 line at 115.271 GHz, one of the brightest molecular lines in radio astronomy and the workhorse of molecular-cloud mapping [D19-B40], [D19-B74]. The centrifugal-distortion correction: F(J) = B_0J(J+1) − D_0[J(J+1)]², so the J=1→0 line is actually ν̃ = 2B_0 − 4D_0; with D_0 ≈ 6.1×10⁻⁶ cm⁻¹ this shifts the line by ~2.4×10⁻⁵ cm⁻¹ ≈ 0.7 MHz — small but spectroscopically resolvable, and it is precisely this kind of high-order term that precision spectroscopy exploits for fundamental-constant tests.

The example demonstrates the inverse problem that defines molecular spectroscopy: measured transition frequencies → fitted constants (B_0, D_0) → physical parameters (moment of inertia I = h/(8π²cB_0), bond length r_e via I = μr_e²). For CO, μ = 12.011×15.999/(28.010) u = 6.856 u = 1.1385×10⁻²⁶ kg, giving r_e = √(h/(8π²cB_e·μ)) — a geometry determination from a microwave frequency. This is the mathematical content of every rotational spectrum: the rigid-rotor formula is the leading term of an effective Hamiltonian whose higher-order corrections encode the molecule's departure from rigidity. (Level A; src: [D19-B45], [D19-B50], [D19-B77])

### Figure 4.1 — Schematic description (vibrational normal-mode eigenproblem)

*Figure 4.1 depicts the normal-mode analysis of a triatomic molecule (H₂O) as a three-panel schematic. Panel (a) shows the molecule's equilibrium geometry with displacement vectors Δ**x**_i for each atom, labeled as Cartesian displacements. Panel (b) shows the mass-weighting transformation q_i = √m_i Δx_i, illustrated by arrows of unequal length for H vs O atoms moving through the same displacement — emphasizing that the mass metric makes the kinetic energy isotropic. Panel (c) shows the three normal modes as eigenvectors of the force-constant matrix: the symmetric O–H stretch (both H atoms moving in phase along the bonds, frequency ~3657 cm⁻¹), the antisymmetric O–H stretch (H atoms moving out of phase, ~3756 cm⁻¹), and the H–O–H bend (H atoms moving perpendicular to the bonds, ~1595 cm⁻¹). Each mode is drawn as a set of displacement arrows on the molecular skeleton with the frequency labeled; symmetry species (A₁ for the symmetric stretch and bend, B₂ for the antisymmetric stretch in C_{2v}) are indicated. The figure illustrates that the 3N−6 = 3 vibrational degrees of freedom of a nonlinear triatomic are exactly three collective oscillation patterns — the eigenvectors of a matrix eigenproblem — and that each mode's frequency and symmetry determine its spectroscopic signature.*

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        19 — Molecular Physics
CURRENT DOCUMENT ID:   PHYS-D19
CURRENT PART:          4 (complete)
CURRENT CHAPTER:       Part 4
COMPLETED SECTIONS:    Part 4 §§4.1–4.7 complete: §4.1 tooling recap
                       (linear algebra/eigenproblems, point-group
                       representation theory, angular-momentum algebra,
                       variational/perturbation theory, Fourier analysis,
                       tensor algebra); §4.2 classical nuclear motion
                       (rigid rotor tops, Wilson GF normal modes,
                       action–angle variables, hindered rotors/internal
                       rotation); §4.3 PES mathematics (stationary points,
                       Hessian index, IRC, Morse topology, conical
                       intersections); §4.4 electronic structure
                       (BO factorization, Roothaan–Hall SCF, CI/MP/CC/DFT
                       formal level, Slater determinants/spin/symmetry);
                       §4.5 spectroscopy mathematics (Dunham expansion,
                       Watson effective Hamiltonian, selection rules/
                       Hönl–London factors, Einstein coefficients/Fermi
                       golden rule, Franck–Condon integrals/Duschinsky
                       rotation); §4.6 dynamics/scattering (S-matrix,
                       partial waves, cross sections, master equation,
                       wavepacket propagation); §4.7 numerical methods
                       pointer to D42
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 5 Fundamental Laws, Principles & Equations
                       (next); Parts 6–15 (see plan/TOC_AND_ALLOCATION.md)
ACTUAL WORD COUNT:     7,730 (wc -w, includes markdown/metadata tokens)
SOURCES CONSULTED:     plan/RECONNAISSANCE.md; plan/TOC_AND_ALLOCATION.md;
                       plan/BIBLIOGRAPHY.md (keys D19-B01–B94, incl. gap-fill
                       B87–B94); MASTER_DIRECTIVE.md; BLUEPRINT.md;
                       STANDARDS_ADDENDUM.md; installments/PHYS-D19-Inst-01.md;
                       installments/PHYS-D19-Inst-02.md
EQUATIONS DOCUMENTED:  Molecular Hamiltonian (full, BO factorization);
                       rigid-rotor energies (linear/symmetric/spherical/
                       asymmetric top, Ray κ parameter); Wilson GF
                       eigenproblem F·L = ΛL; hindered-rotor potential
                       V(φ); stationary-point Hessian classification;
                       IRC steepest-descent equation; conical-intersection
                       nonadiabatic coupling divergence; Roothaan–Hall
                       F·C = S·C·ε; post-HF hierarchy (CI, MPn, CC, DFT
                       Kohn–Sham); Dunham expansion E(v,J)/hc = ΣY_{kl};
                       Watson effective Hamiltonian structure; selection
                       rules and Hönl–London factors; Einstein A/B
                       relations and A–μ_fi connection; Fermi golden rule
                       Γ = (2π/ℏ)|V_fi|²ρ; Franck–Condon factors and
                       Duschinsky rotation Q′ = JQ″ + K; S-matrix and
                       partial-wave cross sections; master equation
                       dp_i/dt; CO worked example (B_0 = 1.92253 cm⁻¹,
                       J=1→0 line at 115.28 GHz, centrifugal correction)
FIGURES DESCRIBED:      Fig. 4.1 vibrational normal-mode eigenproblem
                       (mass-weighting, eigenvectors, H₂O modes)
IMPORTANT CONCEPTS ESTABLISHED: BO factorization as mass-ratio
                       expansion; normal modes as Hessian eigenvectors;
                       Wilson GF method; action–angle quantization;
                       hindered rotors and tunneling splitting (NH₃
                       inversion); PES stationary-point classification by
                       Hessian index; IRC as steepest-descent path; Morse
                       theory and conical-intersection topology; HF/CI/MP/
                       CC/DFT hierarchy with variational and size-
                       consistency properties; Slater determinants and
                       symmetry adaptation; Dunham expansion and effective
                       Hamiltonians; Einstein coefficients and detailed
                       balance; Fermi golden rule as universal rate
                       formula; Franck–Condon/Duschinsky intensity
                       theory; S-matrix/partial-wave scattering; master
                       equation and detailed balance; wavepacket
                       propagation and surface hopping
CROSS-REFERENCES CREATED: D03 (group theory, tensors, PDEs), D20 (QM
                       formalism, scattering), D26/D39 (DFT, reaction
                       dynamics), D42 (computational methods), D15
                       (ultrafast spectroscopy)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none identified in this installment;
                       Inst-02 flags (LJ citation Part I only; Deslandres/
                       Fortrat/Kratzer keys B87–B89) remain noted for Part 15
EXACT NEXT GENERATION TASK: Write PHYS-D19-Inst-04.md — Part 5
                       Fundamental Laws, Equations & Constants (~8,500 w):
                       §5.1 molecular Schrödinger equation and BO
                       separation (full Hamiltonian, adiabatic expansion,
                       BO validity/breakdown); §5.2 rotational structure
                       equations (rigid rotor, Watson centrifugal
                       distortion, l-type/Λ-doubling, spin–rotation,
                       nuclear quadrupole); §5.3 vibrational structure
                       (harmonic frequencies, GF matrix, IR/Raman rules,
                       Dunham, Fermi/Darling–Dennison resonances); §5.4
                       electronic structure equations (Roothaan–Hall,
                       HF energy, Koopmans, bond order, Pauling
                       electronegativity, Hückel secular determinant,
                       Slater rules); §5.5 intermolecular potentials
                       (LJ 12-6, Buckingham, Morse, combining rules,
                       dispersion/induction scalings, H-bond potentials,
                       SAPT concept); §5.6 spectroscopic equations
                       (Einstein A/B, oscillator strength, Franck–Condon,
                       Hönl–London, selection rules); §5.7 dynamics/rate
                       equations (TST k = κ(k_BT/h)(Q‡/Q)e^(−ΔE‡/k_BT),
                       RRKM concept, Landau–Teller, detailed balance);
                       §5.8 equation catalog table with symbols/units/
                       validity flags.
```
