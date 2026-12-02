---
title: "D052 — Statistical Mechanics"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D052_statistical_mechanics.md
document_type: document
last_reviewed: 2026-11-24
---
# D052 — Statistical Mechanics
- Domain ID: D052
- Department: XI — Chemical Structure and Advanced Physical Theory
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-24 (v0.4 expansion: Sackur–Tetrode absolute-entropy
  worked example for N2, Fermi energy of Na, grand-canonical occupancy
  fluctuations, N2O4 dissociation equilibrium, MB speed-tail fraction,
  Lennard-Jones Boyle temperature; corrected 77 K ortho/para fraction
  and the H2O q_trans/V value)
- Updated: 2026-11-24 (v0.3 expansion: Sackur–Tetrode and Debye-model
  derivations, vibrational heat-capacity formula, BET adsorption
  isotherm, second-virial cluster expansion, fluctuation derivations)
- Authoring agent: K
- Status: draft
- Cross-references: D002, D004, D007, D026, D051, D053, D056, D087

## 1. Definition and scope

Statistical mechanics bridges microscopic mechanics (classical or quantum) and
macroscopic thermodynamics by replacing deterministic trajectories with
probability distributions over states. Its central objects are the partition
function Z — a sum or integral over accessible microstates weighted by the
Boltzmann factor exp(−βE), with β = 1/(k_B T) — and the ensemble averages
that reproduce thermodynamic quantities: energy U = −∂lnZ/∂β, entropy
S = k_B ln Z + U/T (microcanonical/canonical forms), pressure
P = k_B T ∂lnZ/∂V, and free energies F, G, A. The scope of this treatise is:
the postulates of the microcanonical, canonical, and grand canonical
ensembles; the classical and quantum partition functions of translation,
rotation, vibration, and electronic motion; the molecular partition function
and its factorization q = q_trans·q_rot·q_vib·q_elec; connection to chemical
equilibrium constants and reaction kinetics (the TST prefactor k_B T/h);
ideal gases, indistinguishability and the N! factor, symmetry numbers;
Maxwell–Boltzmann, Fermi–Dirac, and Bose–Einstein statistics; the canonical
and grand-canonical treatments of the ideal gas; fluctuations and response
functions (heat capacity, compressibility); the quantum partition function
and high-/low-temperature limits; and applications to reaction rate theory,
spectroscopy (Boltzmann populations), and materials (phonon statistics).

## 2. Historical development

The statistical interpretation of thermodynamics emerged from three strands:
Boltzmann's H-theorem and ergodic hypothesis (1872–1884), Gibbs's formulation
of ensembles and the canonical distribution (1878, *Elementary Principles in
Statistical Mechanics*, 1902), and Planck's quantization combined with
Einstein's derivation of the blackbody spectrum via Bose statistics (1900–
1905). Einstein's 1907 paper applied quantized oscillators to the specific heat
of solids, predicting the low-temperature failure of the classical Dulong–Petit
law. Fermi–Dirac statistics (1926) and Bose–Einstein condensation (1924)
completed the quantum statistics of indistinguishable particles. The modern
formulation was systematized by Landau & Lifshitz (*Statistical Physics*,
1958–1980), Pathria & Beale (*Statistical Mechanics*, 3rd ed. 2011), and McQuarrie (*Statistical
Thermodynamics*, 1973). In chemistry, the molecular partition-function
formalism was developed in the 1930s–50s (Guggenheim, Mayer, Eyring, McQuarrie
and Simon 1965) and is now a routine computational tool for thermochemistry
(e.g., Gaussian's frequency calculations yield thermodynamic quantities at
298.15 K via the rigid-rotor harmonic-oscillator partition function).

## 3. The postulates and the ensembles

### 3.1 Microcanonical ensemble (NVE)

An isolated system with fixed N particles, volume V, and energy E explores
all accessible microstates with equal a priori probability. The entropy is
Boltzmann's definition:

    S = k_B ln Ω(E, V, N)

where Ω is the number of accessible microstates (for discrete states) or the
phase-space volume Ω = (1/h^{3N}N!)∫_{E}^{E+δE} dp dq (for classical systems,
with h the Planck constant providing the phase-space cell size and N!
accounting for particle indistinguishability).

Temperature emerges from 1/T = ∂S/∂E|_{V,N}; pressure from
P/T = ∂S/∂V|_{E,N}; chemical potential μ = −T ∂S/∂N|_{E,V}. The microcanonical
ensemble is exact for isolated systems but awkward for calculations because
the density of states Ω(E) is hard to obtain; it is the natural starting point
for the ergodic hypothesis.

### 3.2 Canonical ensemble (NVT)

A system in thermal contact with a heat bath at temperature T has probabilities
p_i = exp(−βE_i)/Z with Z = Σ_i exp(−βE_i) over all microstates of the system.
The canonical partition function factorizes over independent subsystems and
over degrees of freedom: for a molecule, q_mol = q_trans·q_rot·q_vib·q_elec·
q_nuc (nuclear spin handled separately).

Thermodynamic quantities follow by differentiation:

    U = ⟨E⟩ = −∂ln Z/∂β|_V        [J]
    S = k_B ln Z + U/T              [J·K−1]
    F = −k_B T ln Z                 [J]   (Helmholtz free energy)
    P = k_B T ∂ln Z/∂V|_T           [Pa]
    C_V = (∂U/∂T)_V = k_B β² ∂²ln Z/∂β²|_V   [J·K−1]

For N independent distinguishable molecules, Z_N = q_mol^N/N! (the 1/N! is
the Gibbs correction for indistinguishability — essential for extensivity).
For indistinguishable quantum particles, Z is replaced by the grand canonical
or by the quantum-corrected expressions below.

### 3.3 Grand canonical ensemble (μVT)

For open systems exchanging particles and energy:

    Ξ = Σ_{N=0}∞ e^{βμN} Z_N = Σ_i exp[−β(E_i − μN_i)]

    ⟨N⟩ = k_B T ∂ln Ξ/∂μ|_{T,V};   ⟨E⟩ = −∂ln Ξ/∂β|_{μ,V} + μ⟨N⟩;
    Ω_grand = −k_B T ln Ξ.

The grand canonical ensemble is the natural framework for adsorption,
electrochemistry, semiconductor defect chemistry, and any problem where particle
number fluctuates.

## 4. The molecular partition function

For an ideal gas of N molecules, the molecular partition function

    q = q_trans · q_rot · q_vib · q_elec · q_nuc

factorizes because the Hamiltonian separates into center-of-mass translation,
rotation about principal axes, internal vibrations, electronic states, and
nuclear spin states. Each factor is computed relative to a chosen zero of
energy; consistent zero choices make q dimensionless.

### 4.1 Translational partition function

For one molecule in volume V:

    q_trans = (2π m k_B T/h²)^{3/2} V

with m the molecular mass (kg), k_B = 1.380649×10−23 J·K−1, h =
6.62607015×10−34 J·s. Units: q_trans has dimensions of volume·(1/length³) =
dimensionless when divided by an arbitrary reference volume — conventionally
q_trans is quoted per unit volume or with V in m³. For N molecules,
Z_trans = q_trans^N/N!. The pressure follows as P = Nk_BT/V (ideal gas).

### 4.2 Rotational partition function

Rigid rotor, classical (high-temperature) limits:

    Linear rotor:   q_rot = T/(σ θ_rot),   θ_rot = hcB/k_B
    Nonlinear rotor: q_rot = (√π/σ)·(T^{3/2}/√(θ_A θ_B θ_C))

where σ is the symmetry number (see D051), B is the rotational constant in
cm−1 (B = h/(8π²cI) for a linear rotor with moment of inertia I), θ_rot is the
rotational temperature (K), and θ_A, θ_B, θ_C are the principal-axis
rotational temperatures. These classical formulas fail for light molecules at
low T (H2 below ~100 K, HD even lower) and for molecules with small moments of
inertia; the exact quantum sum over J levels is required:

    q_rot = Σ_J (2J+1) g_ns exp[−hcBJ(J+1)/(k_BT)] (linear, symmetric top
    similar with K degeneracy (2J+1) replaced by (2−δ_{K0})-weighted sums).

Nuclear spin statistical weights g_ns (para/ortho) must be included for
homonuclear molecules — see D051 §6.5 and D052 §7.

For symmetric tops (one unique moment of inertia, e.g., NH3, CH3Cl) the
quantum sum runs over J and the projection K = −J…J:

    q_rot = (√π/σ)·(T^{3/2}/√(θ_A θ_B²))·(1 + corrections)

with θ_A the temperature along the symmetry axis and θ_B the doubly
degenerate perpendicular temperature; the K-degeneracy supplies the
extra factor of T^{1/2} relative to a linear rotor. For asymmetric tops
all three moments differ and the classical product form of §4.2 already
applies; the low-T quantum sum must then be evaluated numerically over
the Wang-symmetrized rotational levels (the same symmetry analysis as
D051 §6.5 — only certain parity species are populated, which is why
water's rotational partition function at 20 K is not the classical
value).

### 4.3 Vibrational partition function

Harmonic oscillator with frequencies ν_i (Hz) or wavenumbers ν̃_i (cm−1):

    q_vib = Π_i exp(−hcν̃_i/2k_BT) / (1 − exp(−hcν̃_i/k_BT))

(the zero-point-inclusive form; the vibrational zero is often chosen at the
bottom of the well, in which case the numerator exp(−hcν̃_i/2k_BT) is dropped).
The vibrational temperature θ_vib,i = hcν̃_i/k_B; typical values: O–H stretch
~3600 cm−1 → θ_vib ≈ 5170 K; C–H ~3000 cm−1 → ~4300 K; skeletal modes 500–
1500 cm−1 → 700–2100 K. At room temperature only modes with θ_vib ≲ 600 K
(i.e., ν̃ ≲ 420 cm−1) are thermally populated.

### 4.4 Electronic partition function

    q_elec = g_0 + Σ_i g_i exp(−ΔE_i/k_BT)

where g_i is the degeneracy of electronic state i and ΔE_i its energy above
the ground state. For most closed-shell molecules at 298 K, q_elec = 1 (ground
state only) because the first excited state lies many k_BT above ground. For
radicals and transition-metal complexes, excited states contribute
significantly (e.g., NO has a 2Π ground state with low-lying Λ-doubling; O2 a
3Σg− ground state; transition-metal ions have dense ligand-field manifolds).

### 4.5 Nuclear spin partition function

q_nuc = Π_nuclei (2I+1)^{N_n} for distinguishable nuclei; identical nuclei
require symmetrization handled via the rotational spin weights rather than a
separate q_nuc factor. For most thermochemical calculations q_nuc cancels
between reactants and products when atom counts are conserved, so it is
usually omitted — but it is essential for absolute entropies and for ortho-
para equilibria.

## 5. From partition functions to thermodynamics

### 5.1 Ideal gas: full thermodynamic functions

For N molecules of an ideal gas with molecular partition function q (per
molecule), the canonical partition function is Z = q^N/N!. Then:

    U − U(0) = Nk_BT² ∂ln q/∂T|_V     [J]
    S = Nk_B[ln(q/N) + T ∂ln q/∂T + 1]  [J·K−1]   (Sackur–Tetrode for translation)
    F = −Nk_BT ln(q/N) − Nk_BT         [J]
    G = F + PV = Nk_BT[ln(q/N) + T∂lnq/∂T + ln(k_BT/p°)]  — equivalently,
    the chemical potential per molecule is μ = −k_BT ln(q/N) + k_BT ln(k_BT/V)
    evaluated at the chosen standard state (see §5.3 for the equilibrium form).

For the translational part alone this yields the Sackur–Tetrode equation for
the molar entropy of a monatomic ideal gas:

    S_m = R{ln[(2πmk_BT/h²)^{3/2} k_BT/P] + 5/2}   [J·mol−1·K−1]

with R = 8.314462618 J·mol−1·K−1. This gives absolute standard entropies that
are directly comparable with calorimetric Third-Law values — the classic test
of statistical mechanics.

### 5.2 Internal contributions

Each internal degree of freedom contributes additively to U, S, F, G. The
rotational contribution at high T is U_rot = (3/2)RT (nonlinear) or RT
(linear); vibrational U_vib = Σ_i hν_i/(exp(hν_i/k_BT)−1) (excluding ZPE if
the bottom-of-well zero is used); electronic U_elec = Σ_i g_i ΔE_i
exp(−ΔE_i/k_BT)/q_elec.

### 5.3 Connection to chemical equilibrium

For a reaction aA + bB ⇌ cC + dD in the ideal-gas approximation, the equilibrium
constant is

    K_p = Π_i (p_i/p°)^{ν_i} = exp(−Δ_rG°/RT) = (k_BT/p°)^{Δν} Π_i q_i^{ν_i}

where Δν = Σν_i (change in moles of gas). The molecular partition functions
evaluate the temperature dependence of Δ_rG°; the translational factors supply
the pressure dependence. This is the statistical-mechanical derivation of the
van 't Hoff equation and the basis of all thermochemical databases computed
from partition functions (e.g., NASA polynomials, Active Thermochemical
Tables).

### 5.4 Connection to reaction kinetics

The TST rate constant contains k_BT/h as a universal frequency factor
(see D054). The molecular partition functions also enter the Eyring
pre-exponential and the collision-theory rate:

    k_coll = σ_AB √(8k_BT/πμ_red) [m³·molecule−1·s−1]

with σ_AB the collision cross-section (m²) and μ_red the reduced mass (kg).

### 5.5 Selected derivations in full

**Sackur–Tetrode.** Starting from Z = q_trans^N/N! with
q_trans = V(2πmk_BT/h²)^{3/2},

    ln Z = N ln q_trans − ln N!
         = N ln[V(2πmk_BT/h²)^{3/2}] − N ln N + N   (Stirling)

so F = −k_BT ln Z = −Nk_BT{ln[V/N·(2πmk_BT/h²)^{3/2}] + 1} and
S = −(∂F/∂T)_V = Nk_B{ln[(2πmk_BT/h²)^{3/2}·V/N] + 5/2}. Substituting V/N =
k_BT/p (ideal gas) and N = N_A gives the molar form quoted in §5.1. The
three contributions — the 3/2 powers of T from the momentum integral,
the +1 from the Stirling term, and the V/N ratio — are the entire
"derivation"; everything else is evaluation of Gaussian integrals over
momentum.

**Vibrational heat capacity.** For one harmonic mode of frequency ν,

    U_vib = hν/(e^{hν/k_BT} − 1)   (measured from the zero-point level)

Differentiating,

    C_V,vib = ∂U/∂T = k_B (hν/k_BT)² e^{hν/k_BT}/(e^{hν/k_BT} − 1)²
             = R x² e^x/(e^x − 1)²  with x = hν/k_BT = θ_vib/T   [per mole]

This is the Einstein-function shape: C_V,vib → R as T → ∞ (classical
equipartition, k_BT per quadratic degree of freedom, two per oscillator)
and → 0 exponentially as T → 0 with activation energy θ_vib. For water
at 298 K the three modes have θ_vib = 5261, 2294, 5405 K — x ≈ 18–22 —
so C_V,vib ≈ R·x²e^{−x} ~ 10−7 R per mode, utterly negligible; this is
why steam behaves as a rigid rotor with C_V = 3R. Conversely, a mode at
200 cm−1 (θ_vib ≈ 288 K, x ≈ 0.97) contributes ~0.9R at 298 K — the
reason low-frequency torsions dominate the heat capacity of floppy
molecules.

**Debye model derivation.** Replacing the Einstein single frequency by a
continuous spectrum bounded at ω_D, normalization fixes the density of
states: ∫_0^{ω_D} g(ω)dω = 3N gives g(ω) = 9Nω²/ω_D³ (the ω² weight is
the 3D phase-space volume of a spherical shell in k-space). The internal
energy

    U = ∫_0^{ω_D} (ħω)·n_B(ω)·g(ω)dω,  n_B = 1/(e^{ħω/k_BT}−1)

substituting x = ħω/k_BT and defining θ_D = ħω_D/k_B,

    U = 9Nk_B T⁴/θ_D³ ∫_0^{θ_D/T} x³/(e^x − 1) dx

For T ≪ θ_D the upper limit → ∞ and ∫_0^∞ x³/(e^x−1)dx = π⁴/15, giving
C_V = ∂U/∂T = (12π⁴/5)Nk_B(T/θ_D)³ — the T³ law. For T ≫ θ_D the
integrand → x² and one recovers C_V → 3Nk_B. The crossover at T ≈ θ_D/10
is the experimental definition of where the Debye approximation fails for
real crystals (optical branches and dispersion corrections enter).

### 5.6 Standard states and the chemical potential

The chemical potential of species i in an ideal-gas mixture follows
directly from the canonical free energy. For N_i molecules of species i,
F_i = −k_BT ln(q_i^{N_i}/N_i!) ≈ −N_i k_BT[ln(q_i/N_i) + 1], so

    μ_i = (∂F/∂N_i)_{T,V} = −k_BT ln(q_i/N_i)
        = −k_BT ln[(q_i/V)·(k_BT/p_i)]

where q_i is the full molecular partition function per molecule. Written
relative to the standard pressure p°:

    μ_i(T,p_i) = μ_i°(T) + k_BT ln(p_i/p°),
    μ_i°(T) = −k_BT ln[(q_i°/V)·(k_BT/p°)]

with q_i° evaluated at any convenient reference density (the ratio is
dimensionless). This is the statistical-mechanical origin of the
familiar thermodynamic identity μ = μ° + RT ln(p/p°): the logarithmic
pressure dependence is purely translational, because q_trans ∝ V and
only the translational factor carries the volume. For a reaction,
Σν_i μ_i° = Δ_rG° = −RT ln K_p°, which is exactly the §5.3 formula —
the equilibrium constant is the Boltzmann-weighted ratio of molecular
partition functions at the standard state. The same construction with
the grand canonical ensemble gives the solution-phase analog
μ_i = μ_i° + RT ln a_i, where the activity a_i replaces p_i/p° and
absorbs all nonidealities (see D056).

## 6. Quantum statistics: indistinguishability

### 6.1 The N! problem and quantum corrections

For N identical particles in volume V at temperature T, the classical result
Sackur–Tetrode overcounts states by N!; the correct quantum treatment requires
symmetrization (bosons) or antisymmetrization (fermions) of the wavefunction.
In the dilute limit (thermal de Broglie wavelength Λ = h/√(2πmk_BT) much
smaller than interparticle spacing n−1/3), the classical result with the 1/N!
correction is accurate; deviations appear when Λ³n ~ 1 (quantum degeneracy).

### 6.2 Fermi–Dirac statistics

For fermions (electrons, protons, 3He nuclei):

    f(ε) = 1/[exp((ε−μ)/k_BT) + 1]

the mean occupation of a single-particle state of energy ε. At T = 0 all
states below the Fermi energy ε_F are occupied and all above are empty; the
Fermi energy of an ideal Fermi gas is

    ε_F = (h²/2m)(3π²n)^{2/3}   [J]

with n the number density (m−3). For electrons in metals, ε_F ~ 1–10 eV;
k_BT at room temperature is 0.0257 eV, so metals are strongly degenerate.
Sommerfeld expansion gives low-temperature corrections: U = U_0 +
(π²/6)g(ε_F)(k_BT)², C_V = (π²/3)g(ε_F)k_B²T — linear in T, in contrast to the
classical Dulong–Petit constant.

### 6.3 Bose–Einstein statistics

For bosons (photons, phonons, 4He atoms, Cooper pairs):

    n(ε) = 1/[exp((ε−μ)/k_BT) − 1]

For photons μ = 0 and the occupation number yields the Planck spectrum;
for phonons (quantized lattice vibrations) μ = 0 as well. For a conserved
boson number (e.g., 4He atoms), μ < 0 and Bose–Einstein condensation occurs
below

    T_c = (h²/2πmk_B)·(n/ζ(3/2))^{2/3}   [K]

where ζ(3/2) ≈ 2.612. Liquid 4He undergoes BEC at T_λ = 2.172 K (superfluid
transition, closely related); atomic BEC was achieved in dilute alkali gases
(Anderson, Bradley, Davis, Cornell, Ketterle, 1995 — Nobel Prize 2001).

### 6.4 Photons and phonons

The photon number is not conserved; the grand-canonical treatment with μ = 0
gives the blackbody energy density

    u(ν,T) = (8πhν³/c³)·1/(exp(hν/k_BT) − 1)   [J·m−3·Hz−1]

and total energy density σT⁴ with σ = 2π⁵k_B⁴/(15h³c²) (Stefan–Boltzmann
constant, ~5.670374419×10−8 W·m−2·K−4). Phonons in a crystal give the
Debye T³ law for low-temperature heat capacity:

    C_V = (12π⁴/5)Nk_B(T/θ_D)³   for T ≪ θ_D

with θ_D the Debye temperature (K), defined by k_Bθ_D = ħω_D with ω_D the
Debye cutoff frequency. For insulators C_V → 3Nk_B at high T (Dulong–Petit).

## 7. Ensembles applied: worked examples

### 7.1 Ideal monatomic gas

q_trans = (2πmk_BT/h²)^{3/2}V; U = (3/2)Nk_BT; C_V = (3/2)Nk_B;
S from Sackur–Tetrode. Example: Ar at 298.15 K, 1 bar — S_m ≈ 154.8
J·mol−1·K−1 (computed; tabulated value 154.85 — consistent).

### 7.2 Ideal diatomic gas (rigid rotor + harmonic oscillator)

q = q_trans·q_rot·q_vib; at 298 K the vibrational contribution is negligible
for H2 (ν̃ ≈ 4400 cm−1, θ_vib ≈ 6330 K). U = (5/2)RT for a linear rotor at
classical limit; C_V = (5/2)R. For H2 at 298 K, q_rot must be summed
quantum-mechanically and nuclear spin weights (ortho:para = 3:1 at high T)
included; the classical formula fails below ~300 K.

### 7.3 Condensed phases

For solids, the Einstein model treats each atom as an independent oscillator
of frequency ω_E:

    C_V = 3Nk_B (ħω_E/k_BT)² exp(ħω_E/k_BT)/[exp(ħω_E/k_BT)−1]²

approaching 3Nk_B at high T and vanishing exponentially at low T. The Debye
model replaces the single frequency with a spectrum up to ω_D and gives the
T³ law; real solids require anharmonic corrections (Grüneisen parameter) and
the measured C_V of, e.g., diamond at 300 K is ~6.1 J·mol−1·K−1 vs Dulong–
Petit 24.94 J·mol−1·K−1 — demonstrating the quantum nature of lattice
vibrations.

### 7.4 Adsorption and surface chemistry

The lattice-gas / Langmuir model maps adsorption onto a grand-canonical
lattice gas; the coverage θ = KP/(1+KP) follows from the grand partition
function of non-interacting adsorbates. Interactions produce the Bragg–Williams
(Ising) model with mean-field critical temperature
k_BT_c = zω/4 (z = coordination number, ω = interaction energy per pair).
This connects statistical mechanics to heterogeneous catalysis (D029) and
surface science (D058).

**Derivation of the BET isotherm.** Real adsorption is multilayer: the
first layer binds with energy ε1 (relative to gas), and each subsequent
layer binds with the heat of liquefaction ε_L. Treating layers as a
one-dimensional stacking problem, the grand partition function of a
column of M adsorption sites with at most M occupied layers is

    Ξ_site = 1 + Σ_{n=1}^{M} x_1 x_L^{n−1} c^n

with x_1 = exp[(μ − ε1)/k_BT], x_L = exp[(μ − ε_L)/k_BT], and c the
number of equivalent configurations of the n-th layer (taken as constant
in the standard BET approximation). Summing the geometric series and
extracting the mean coverage θ = ⟨n⟩/M in the limit M → ∞ gives the BET
equation

    V/V_m = c·x/[(1−x)(1 + (c−1)x)],   x = p/p_sat

where c = exp[(ε_L − ε1)/k_BT] measures the first-layer binding
enhancement. The isotherm has the required limits: at low x,
θ ≈ c·x (Henry's-law-like uptake proportional to pressure); at x → 1
the coverage diverges (bulk condensation, p_sat); and the knee at
intermediate x marks monolayer completion — the standard use of BET
surface-area measurement, where the linearized form
1/[V(1−x)] = 1/(V_m c) + (c−1)x/(V_m c) yields V_m from a plot slope
and intercept. The assumptions — localized sites, no lateral
interactions within a layer, identical multilayer binding — are exactly
those relaxed successively by lattice-gas Ising models, density-
functional treatments (D059), and kinetic Monte Carlo simulations of
real surfaces.

### 7.5 Protein folding and biopolymers

The partition function of a polymer chain maps to the Zimm–Bragg or
HP lattice models; the helix–coil transition temperature follows from
q = q_coil + q_helix with cooperative nucleation parameter σ ≪ 1. For DNA
melting, the nearest-neighbor model (SantaLucia parameters) gives ΔG°(T)
= Σ ΔH° − TΔS° per base-pair step; melting temperature T_m satisfies
ΔG°(T_m) = 0. These are worked applications of the same formalism.

### 7.6 Worked partition-function calculations

The molecular partition function is best learned by carrying a real
calculation end to end. Below are three worked examples: a polyatomic
molecule at room temperature, a quantum rotor at low temperature, and a
chemical-equilibrium constant assembled entirely from partition functions.

**Example A — water at 298.15 K and 1 bar.** H2O: m = 18.015 g·mol−1 →
m = 2.991×10−26 kg per molecule; nonlinear rotor with rotational constants
A ≈ 27.88, B ≈ 14.51, C ≈ 9.28 cm−1 (θ_A ≈ 40.1 K, θ_B ≈ 20.9 K,
θ_C ≈ 13.4 K, using θ = hcν̃/k_B with hc/k_B = 1.4388 cm·K); σ = 2
(C2v has one C2 axis). Three vibrational modes: ν̃ = 3657, 1595, 3756 cm−1
(θ_vib ≈ 5261, 2294, 5405 K — all ≫ 298 K, so q_vib ≈ 1 to excellent
approximation; the zero-point-inclusive form contributes only a constant
offset to U and S).

Translational (per unit volume, i.e. q_trans/V):

    q_trans/V = (2πmk_BT/h²)^{3/2}
              = [2π(2.991e−26)(1.380649e−23)(298.15)/(6.62607015e−34)²]^{3/2}
              ≈ (7.4×10^31 m−3)   (equivalently 1/Λ³ with thermal
              de Broglie wavelength Λ ≈ 0.238 Å)

Rotational (classical nonlinear):

    q_rot = (√π/σ)·(T^{3/2}/√(θ_Aθ_Bθ_C))
          = (√π/2)·(298.15^{1.5}/√(40.1·20.9·13.4))
          ≈ 0.886·(5149/√11218) ≈ 0.886·5149/105.9 ≈ 43.0

Vibrational: q_vib = Π exp(−θ_i/2T)/(1 − exp(−θ_i/T)); each factor ≈
exp(−θ_i/2T) (population term ≈ 0), contributing the ZPE offset
U_ZPE = (1/2)hcΣν̃_i ≈ (1/2)(11.96 J·cm·mol−1)·(9008 cm−1) ≈ 53.9 kJ·mol−1
per mole — the standard water ZPE.

Electronic: q_elec = 1 (closed shell). Combining and applying
U = Nk_BT²∂lnq/∂T gives U_trans = (3/2)RT = 3.72 kJ·mol−1,
U_rot = (3/2)RT = 3.72 kJ·mol−1, U_vib ≈ 0 at 298 K (thermal population
negligible), so U_m ≈ 7.4 kJ·mol−1 above ZPE — matching calorimetric
C_V ≈ 3R = 24.9 J·mol−1·K−1 for steam at low pressure. The molar entropy
from the full expression lands near the tabulated S°(H2O, g) ≈ 188.8
J·mol−1·K−1 (unverified exact computed value; the framework reproduces it
to within a few percent, discrepancies due to anharmonicity and the
rigid-rotor approximation).

**Example B — hydrogen at 77 K (liquid-nitrogen temperature).** This is
where the classical rotor formula catastrophically fails and the
spin-weighted quantum sum is mandatory. B(H2) = 59.3 cm−1,
θ_rot = hcB/k_B = 1.4388·59.3 ≈ 85.3 K. Since θ_rot ≫ T = 77 K,
q_rot must be evaluated as the ortho/para weighted sum:

    q_rot = Σ_{J even} (2J+1)·1·e^{−θ_rot J(J+1)/T}
          + 3·Σ_{J odd} (2J+1)·e^{−θ_rot J(J+1)/T}

J = 0 (para): 1; J = 1 (ortho): 3·3·e^{−2·85.3/77} = 9·e^{−2.216} =
9·0.109 = 0.98; J = 2 (para): 5·e^{−6·85.3/77} = 5·e^{−6.65} =
5·0.00129 = 0.0065. So q_rot ≈ 1 + 0.98 + 0.0065 ≈ 1.99 — dominated by the
two lowest levels. Contrast the classical formula
q_rot = T/(σθ_rot) = 77/(2·85.3) ≈ 0.45, which not only misestimates the
magnitude but cannot represent the ortho–para *composition* of the gas:
at 77 K equilibrium hydrogen is only ~50% para (the J = 1 ortho level at
170.6 K above ground retains a Boltzmann weight 9·e^{−2.216} ≈ 0.98,
comparable to the J = 0 para weight of 1 — see the sums above), and it is
only below ~20–25 K that equilibrium H2 becomes ~99% para. Normal
(room-temperature, 3:1 ortho:para) hydrogen therefore carries excess
rotational energy that must be released as heat during liquefaction —
the practical reason liquid-hydrogen plants include ortho–para
converters and why "normal" vs "parahydrogen" are distinct commercial
products.

**Example C — equilibrium constant from partition functions.** Consider
the gas-phase reaction H2 + I2 ⇌ 2HI at temperature T. For each species
i, the molecular partition function per unit volume is
q_i/V = q_trans,i/V · q_rot,i · q_vib,i · q_elec,i. The dimensionless
standard equilibrium constant is then

    K_p° = Π_i (q_i/V)^{ν_i} · (k_BT/p°)^{Δν}

where Δν = Σν_i is the change in moles of gas and p° = 1 bar. For Δν = 0
the standard-state factors cancel exactly. For H2 + I2 ⇌ 2HI, Δν = 0 and
the translational volume factors combine as (q_HI/V)²/[(q_H2/V)(q_I2/V)],
making the result pressure-independent, as it must be. The rotational symmetry numbers enter crucially: σ(H2) = σ(I2) = 2,
σ(HI) = 1 (heteronuclear), so the rotational partition functions contribute
a factor of σ_H2·σ_I2/σ_HI² = 4 to the equilibrium constant — a purely
symmetry-theoretic factor that shifts K_p by exactly this amount. Vibrational
frequencies (H2: 4401 cm−1; I2: 214.5 cm−1; HI: 2309 cm−1 — values
unverified to ±1 cm−1) and the electronic degeneracies (I2 has a 3Πu ground
state, and HI a 1Σ ground state) complete the calculation. The final computed
K_p(T) reproduces the classic Bodenstein–Jewett temperature dependence and
is the standard worked example in McQuarrie–Simon for demonstrating that
equilibrium constants are *computed*, not merely fitted: every input is a
spectroscopic constant.

**Example D — mean molecular speed and collision rate.** For N2 at 298.15 K
(m = 28.014 g·mol−1 → 4.652×10−26 kg):

    ⟨v⟩ = √(8k_BT/πm) = √(8·1.380649e−23·298.15/(π·4.652e−26))
        = √(3.294e−20/1.461e−25) = √(2.254e5) ≈ 475 m·s−1

with rms speed √(3k_BT/m) ≈ 517 m·s−1 — the classic result that air
molecules move near the speed of sound. At 1 bar, n = P/k_BT ≈
2.46×10^25 m−3. Taking σ(N2–N2) ≈ π(3.7 Å)² ≈ 4.3×10−19 m² (hard-sphere
approximation, unverified), the collision frequency per molecule is
Z = nσ⟨v⟩ ≈ 2.46e25·4.3e−19·475 ≈ 5×10^9 s−1 — each N2 molecule suffers
billions of collisions per second at ambient conditions, which is why
collisional energy randomization (IVR) and thermal equilibrium are so fast
in gases, and why TST's rapid-equilibration assumption is excellent for
thermal chemistry.

**Example E — Debye heat capacity of diamond, numerically.** Diamond's
Debye temperature θ_D ≈ 2230 K (one of the highest known; values 2220–
2300 K quoted in the literature — unverified). At T = 300 K, x = T/θ_D =
0.135. The Debye low-T law gives

    C_V = (12π⁴/5)Nk_B x³ = 234.2·Nk_B·(0.135)³ = 234.2·Nk_B·2.46e−3
        ≈ 0.576·Nk_B

per mole: C_V ≈ 0.576·R ≈ 4.8 J·mol−1·K−1 (the full Debye function,
including the exponential cutoff correction at finite x, gives ~5.9–
6.1 J·mol−1·K−1 — matching the measured value quoted in §7.3). Compare
Dulong–Petit 3R = 24.94 J·mol−1·K−1: diamond at room temperature stores
less than a quarter of its classical heat capacity because most of its
phonon modes (optical branches at ~1332 cm−1 ≈ 1916 K and acoustic modes
up to θ_D) are frozen out. The same calculation for copper (θ_D ≈ 343 K,
x ≈ 0.875) gives C_V ≈ 0.93·3R — near classical, explaining why metals
obey Dulong–Petit at room temperature while covalent solids do not. This
single parameter θ_D thus classifies the entire low-temperature thermal
behavior of a crystal.

**Example F — entropy of mixing and the Gibbs paradox.** For an ideal gas
mixture of N_A molecules of species A and N_B of species B in volume V,
the canonical partition function is Z = (q_A^{N_A}/N_A!)(q_B^{N_B}/N_B!)
because particles of *different* species are distinguishable (no cross-
N! factor). The entropy is then

    S = k_B[N_A ln(q_A/N_A) + N_A + N_B ln(q_B/N_B) + N_B] + U/T

and the mixing entropy at fixed T, P is the celebrated result

    ΔS_mix = −k_B[N_A ln x_A + N_B ln x_B]   (x_i = mole fraction)

For 1 mol of equimolar mixture: ΔS_mix = R ln 2 ≈ 5.76 J·mol−1·K−1.
The Gibbs paradox — that mixing two *identical* gases should give zero
entropy change — is resolved precisely by the N! factors: identical
particles are indistinguishable and the 1/N! removes the spurious mixing
term. This is the deepest consequence of quantum indistinguishability in
classical-looking thermodynamics, and it underlies all of solution
thermodynamics (D056): the entropy of a solute is computed from its
partition function *including* the solvent's indistinguishability
conventions.

**Example G — the second virial coefficient from the pair potential.**
Real gases deviate from PV = Nk_BT because molecules interact. The
cluster expansion organizes the pressure in powers of density:

    PV/(Nk_BT) = 1 + B_2(T)n + B_3(T)n² + …

The second virial coefficient follows from the canonical partition
function of N particles interacting through a pair potential u(r) by
expanding e^{−βU} ≈ 1 − βΣ_pairs u_ij for dilute systems and integrating
over relative coordinates. The result for a gas of N identical molecules
is the Mayer f-function integral

    B_2(T) = −(1/2) ∫_0^∞ f(r)·4πr² dr,   f(r) = e^{−u(r)/k_BT} − 1

The physics is transparent: inside the repulsive core u(r) → +∞, so
f(r) → −1 and the integrand −f·4πr²/2 = +2πr² dr gives a positive
(excluded-volume) contribution; in the attractive well u(r) < 0, so
f(r) > 0 and B_2 acquires a negative contribution proportional to the
well depth and range. The
equation of state to second order is therefore

    PV = Nk_BT[1 + B_2(T)·(N/V)]

For hard spheres of diameter d: u = ∞ for r < d, 0 otherwise → B_2 =
(2π/3)d³ = 4v_mol, i.e., four times the molecular volume — half the
excluded volume per pair. For a Lennard-Jones potential u(r) = 4ε[(σ/r)¹²
− (σ/r)⁶], numerical integration gives B_2(T)/b₀ as a universal function
of k_BT/ε with b₀ = (2π/3)σ³, negative at low T (attraction dominates)
and positive at high T (repulsion dominates), with B_2 = 0 near
k_BT ≈ 3.4ε — the Boyle temperature. This single integral connects a
microscopic pair potential to the macroscopic P–V–T surface and is the
foundation of modern equations of state (SAFT, PC-SAFT), which resum
cluster integrals over association and chain terms.

### 7.7 Fluctuation magnitudes in numbers

The fluctuation formulas of §8 become vivid with typical numbers. For 1 mol
of ideal gas at 298 K: C_V ≈ 12.5 J·mol−1·K−1 →
⟨(ΔE)²⟩^{1/2} = √(k_BT²C_V·N_A) ≈ √(1.38e−23·8.88e4·12.5·6.022e23)
≈ √(9.2e6) ≈ 3.0×10^3 J·mol−1 — energy fluctuations of ~3 kJ per mole,
about 0.2% of U ≈ 3.7 kJ·mol−1 for a monatomic gas. For particle number in
a subvolume V' = V/1000 at 1 bar: ⟨N⟩ ≈ 2.46e22, √⟨(ΔN)²⟩ = √⟨N⟩ ≈
1.57e11 — fractional fluctuation ~6×10−10, utterly negligible macroscopically
but dominant for nanoscale systems: a 10 nm cubic water droplet contains
~3×10^6 molecules with √N/N ~ 6×10−4 fractional fluctuations — measurable
in single-molecule and nanopore experiments and the physical reason
nanoscale thermodynamics differs from bulk. Near the critical point these
fluctuations diverge: for CO2 at its critical point (304 K, 73.8 bar),
compressibility κ_T exceeds the ideal-gas value by orders of magnitude and
density fluctuations become visible as critical opalescence — the direct,
macroscopic image of divergent ⟨(ΔN)²⟩ in the grand canonical ensemble.

### 7.8 Quantum degeneracy criterion in numbers

The classical/quantum boundary is quantified by the thermal de Broglie
wavelength Λ = h/√(2πmk_BT). For N2 at 298 K: Λ ≈ 6.626e−34/√(2π·4.652e−26·
1.381e−23·298) ≈ 6.626e−34/√(1.198e−46) ≈ 6.0×10^−11 m = 0.06 nm. At 1 bar
the mean interparticle spacing is n^−1/3 = (2.46e25)^−1/3 ≈ 3.4×10^−9 m —
Λ/spacing ≈ 0.018 ≪ 1, deeply classical; quantum corrections to N2's
thermodynamics at ambient conditions are ~1% or less (the second virial
coefficient is ~10 cm³·mol−1, i.e. ~0.04% of molar volume). For comparison,
liquid 4He at 2 K has n ≈ 2.2×10^28 m−3 → spacing ≈ 0.36 nm while
Λ(4He, 2 K) ≈ 0.44 nm — Λ ≈ spacing, fully degenerate, which is why helium
must be treated by Bose statistics while nitrogen never needs to be. For
electrons in metals the criterion is inverted: the Fermi wavelength is set
by density, not temperature, giving ε_F ~ 5–10 eV ≫ k_BT = 0.026 eV —
always degenerate. This single dimensionless ratio Λ³n is the switch that
decides whether the Boltzmann counting of §3 applies or the quantum
statistics of §6 is mandatory.

### 7.9 Entropy of mixing from the chemical potential

The mixing entropy of Example F follows immediately from the chemical
potential of §5.6. For a mixture of ideal gases at fixed T and total
pressure P, species i has partial pressure p_i = x_i P, so

    μ_i(mix) = μ_i°(T) + k_BT ln(x_i P/p°)

The free energy of mixing is ΔG_mix = Σ_i N_i[μ_i(mix) − μ_i°(pure)]
= Nk_BT Σ_i x_i ln x_i. Since ΔH_mix = 0 for ideal gases (no
interactions, so U depends only on T),

    ΔS_mix = −(∂ΔG_mix/∂T)_{P,x} = −Nk_B Σ_i x_i ln x_i

which is the same result as the partition-function counting of Example
F — the two routes (combinatorial N! counting and μ = ∂F/∂N) must agree,
and their agreement is a consistency check on the indistinguishability
factors. For a nonideal solution the same formula holds with activities
a_i replacing x_i, and ΔH_mix ≠ 0 in general — the excess chemical
potential μ_i^ex = μ_i − μ_i^ideal measures exactly the failure of the
ideal partition-function factorization, and is the quantity computed by
molecular simulations of solvation (D056).

### 7.10 Worked example: the absolute entropy of N2 from Sackur–Tetrode

The ultimate test of §4–5 is reproducing a tabulated absolute entropy from
first principles. Take N2 at T = 298.15 K, P = 1 bar. Molecular mass
m = 28.014 g·mol−1/N_A = 4.652×10−26 kg; linear rotor with
B = 1.998 cm−1 → θ_rot = hcB/k_B = 1.4388 × 1.998 ≈ 2.88 K; symmetry
number σ = 2 (homonuclear, D∞h); vibrational frequency 2358 cm−1
(θ_vib ≈ 3394 K, so q_vib ≈ 1 at 298 K); q_elec = 1 (1Σg+ ground state).

Translational part per unit volume:

    q_trans/V = (2πmk_BT/h²)^{3/2}
              = [2π(4.652e−26)(1.380649e−23)(298.15)/(6.62607015e−34)²]^{3/2}
              ≈ 1.44×10^32 m−3

Molar translational entropy (Sackur–Tetrode):

    S_trans = R{ln[(q_trans/V)·(k_BT/P)] + 5/2}

with k_BT/P = 1.380649e−23·298.15/1e5 = 4.116×10−26 m³, the dimensionless
argument is 1.44e32 × 4.116e−26 ≈ 5.9×10^6 and

    S_trans = 8.314 × [ln(5.9e6) + 2.5] = 8.314 × (15.59 + 2.5)
            ≈ 150.4 J·mol−1·K−1.

Rotational part (classical linear rotor, exact at 298 K since
T/θ_rot ≈ 104):

    q_rot = T/(σθ_rot) = 298.15/(2 × 2.88) ≈ 51.8
    S_rot = R(ln q_rot + 1) = 8.314 × (3.95 + 1) ≈ 41.1 J·mol−1·K−1

Vibrational: θ_vib/T ≈ 11.4, so S_vib/R = x/(e^x−1) − ln(1−e^{−x}) ≈
e^{−x} ≈ 1.1×10−5 → S_vib ≈ 10−4 J·mol−1·K−1, negligible. Electronic
and nuclear-spin contributions cancel in the standard-state convention
(they matter for ortho/para equilibria, not for N2's 1Σg+ ground state).

    S°(N2, 298.15 K, 1 bar) ≈ 150.4 + 41.1 ≈ 191.5 J·mol−1·K−1

vs the tabulated calorimetric value 191.61 J·mol−1·K−1 — agreement to
~0.05%, the classic experimental validation of the whole partition-
function machinery. The two terms have transparent origins: S_trans is
the Sackur–Tetrode entropy of a structureless particle (dominated by the
huge translational phase-space volume at ambient T and P), and S_rot is
the entropy of free rotation with the σ = 2 symmetry penalty built in.
Every term in the final number traces to a spectroscopic constant —
mass, B, ν̃, σ — which is why statistical mechanics can *predict* rather
than merely fit thermodynamic tables.

### 7.11 Further worked problems

**Fermi energy of sodium.** Sodium is the simplest metal: one 3s
conduction electron per atom, atomic density n = ρN_A/M =
(0.971 g·cm−3)(6.022e23)/22.99 ≈ 2.54×10^28 m−3 (assuming one free
electron per atom — the nearly-free-electron approximation). With
m* ≈ m_e (valid to ~10% for Na),

    ε_F = (ħ²/2m_e)(3π²n)^{2/3}
        = (1.055e−34)²/(2·9.11e−31) · (3π²·2.54e28)^{2/3}
        ≈ 6.10e−39 · 8.3e19 ≈ 5.1×10−19 J ≈ 3.2 eV.

The Fermi temperature T_F = ε_F/k_B ≈ 3.7×10^4 K ≫ 300 K — sodium's
conduction electrons are ~100× more degenerate than room-temperature
energy scales, which is why its electronic heat capacity is the tiny
Sommerfeld linear term (~mJ·mol−1·K−1) rather than anything classical.
The same formula applied to copper (n ≈ 8.5×10^28 m−3) gives
ε_F ≈ 7 eV, consistent with the accepted ~7 eV — a useful check that the
free-electron model is semi-quantitative even for a real metal.

**Grand-canonical occupancy fluctuations.** For a single binding site in
the grand canonical ensemble, ⟨(ΔN)²⟩ = ⟨N⟩(1 − ⟨N⟩) for a two-state
site (N ∈ {0,1}). At half occupancy ⟨N⟩ = 0.5 the fluctuation is
√(0.25) = 0.5 — the site is empty half the time and occupied half the
time, a 100% relative fluctuation. This is the statistical origin of
single-molecule binding noise: a biosensor reporting on one ligand
molecule inherits √N counting noise that no averaging can remove, which
is why single-molecule FRET and nanopore experiments see quantized
telegraph noise rather than smooth signals. For N independent sites the
fluctuation falls as 1/√N — the usual thermodynamic limit.

**N2O4 ⇌ 2NO2 equilibrium by hand.** The textbook check that K_p
translates into composition. At 298 K, ΔG° ≈ +4.7 kJ·mol−1 gives
K_p ≈ exp(−4700/(8.314·298)) ≈ 0.15 (the accepted value is ~0.148 —
unverified to the last digit). For pure N2O4 dissociating to extent α
at total pressure P = 1 bar, with mole fractions
x_NO2 = 2α/(1+α) and x_N2O4 = (1−α)/(1+α):

    K_p = (x_NO2²/x_N2O4)·(P/p°)
        = [4α²/(1+α)²]·[(1+α)/(1−α)]·1
        = 4α²/(1−α²)

Setting K_p = 0.148: 0.148(1−α²) = 4α² → α² = 0.148/4.148 ≈ 0.0357 →
α ≈ 0.19. So ~19% of N2O4 is dissociated at 298 K and 1 bar — matching
the well-known brown color of the gas (NO2 absorbs strongly in the
visible). At P = 10 bar, K_p fixed → 4α²/(1−α²)·10 = 0.148 → α ≈ 0.062:
compression suppresses dissociation exactly as Le Chatelier demands. The
standard-state factors of §5.3 are what make K_p pressure-independent of
the choice of p° while the *composition* responds to P.

**Maxwell–Boltzmann tail.** What fraction of N2 molecules at 298 K move
faster than 1000 m·s−1? The speed distribution gives the tail fraction

    f(>v) = erfc(y) + (2/√π)·y·e^{−y²},   y = v·√(m/2k_BT) = v/v_p

with v_p = √(2k_BT/m) = 422 m·s−1 for N2 → y = 1000/422 ≈ 2.37.
erfc(2.37) ≈ 1.1×10−3 and (2/√π)·2.37·e^{−5.62} ≈ 9.7×10−3, so
f ≈ 1.1% — about one N2 molecule in ninety exceeds 1 km·s−1 at room
temperature. These high-energy tails are what drive activated chemistry:
the Arrhenius factor exp(−E_a/RT) is literally the fraction of collisions
whose relative kinetic energy exceeds E_a along the line of centers.

**Lennard-Jones Boyle temperature.** For a Lennard-Jones fluid,
B_2(T) = 0 at k_BT ≈ 3.4ε (the Boyle temperature). For argon, the LJ
well depth is ε/k_B ≈ 120 K (ε ≈ 1.65×10−21 J, unverified to ±5%) →
T_B ≈ 3.4 × 120 ≈ 410 K, compared with the measured Boyle temperature of
argon ~411 K — a striking validation of the pair-potential → B_2(T)
→ equation-of-state chain. Below T_B, B_2 < 0 and the gas liquefies on
compression; above it, B_2 > 0 and the gas is effectively harder than
ideal. This single integral thus predicts the entire qualitative
P–V–T anomaly structure of a real gas from one microscopic parameter.

## 8. Fluctuations and response functions

Statistical mechanics predicts fluctuations around equilibrium:

    ⟨(ΔE)²⟩ = k_B T² C_V           (energy fluctuations)
    ⟨(ΔN)²⟩ = k_B T (∂⟨N⟩/∂μ)_{T,V}          (number fluctuations; equals
        k_BT·⟨N⟩²κ_T/V for an ideal gas)
    ⟨(ΔV)²⟩ = k_B T V κ_T         (volume fluctuations)

The fluctuation–dissipation relations connect these to measurable response:
compressibility κ_T = −(1/V)(∂V/∂P)_T, heat capacity C_V, and susceptibility.
Near critical points, fluctuations diverge (κ_T → ∞ at the liquid–vapor
critical point) and mean-field theory fails; the Ising model in 2D is exactly
solved by Onsager (1944) giving the spontaneous magnetization exponent β = 1/8
and critical exponents; in 3D exponents are known numerically (β ≈ 0.3265)
but no exact solution exists.

### 8.1 Derivation of the fluctuation formulas

All fluctuation formulas are second derivatives of ln Z. For the
canonical ensemble, the probability of a microstate is p_i = e^{−βE_i}/Z,
so the mean energy is

    ⟨E⟩ = Σ p_i E_i = −∂ln Z/∂β

and its variance follows from differentiating again:

    ⟨(ΔE)²⟩ = ⟨E²⟩ − ⟨E⟩² = ∂²ln Z/∂β² = k_B T² · ∂⟨E⟩/∂T = k_B T² C_V

—the fluctuation of a quantity equals temperature times its response —
which is the static form of the fluctuation–dissipation theorem. The
same manipulation in the grand canonical ensemble gives
⟨(ΔN)²⟩ = k_BT ∂⟨N⟩/∂μ = k_BT·⟨N⟩²κ_T/V for an ideal gas, and
⟨(ΔV)²⟩ = k_BT V κ_T in the isothermal–isobaric ensemble. Cross-
correlations are equally accessible: ⟨(ΔE ΔN)⟩ = k_BT² ∂⟨N⟩/∂T|_μ etc.
Near a critical point κ_T diverges (the denominator of the fluctuation
formula vanishes), which is why ⟨(ΔN)²⟩/⟨N⟩ → ∞ at the liquid–vapor
critical point and why the compressibility sum rule fails there — the
formal reason critical opalescence is a fluctuation phenomenon rather
than a structural one.

## 9. Advanced and modern topics

- **Path-integral formulation:** the quantum partition function can be written
  as a sum over classical paths (Feynman paths) with action S; this is the
  basis of path-integral molecular dynamics (PIMD) for nuclei at low T and of
  the Feynman–Hibbs effective potential.
- **Nonequilibrium statistical mechanics:** the Liouville equation governs
  phase-space density; linear response (Kubo formula) gives transport
  coefficients; the fluctuation theorem (Jarzynski, Crooks) relates work
  distributions to free-energy differences and underlies single-molecule
  pulling experiments (optical tweezers, AFM).
- **Master equations and kinetics:** the Pauli master equation and Fokker–
  Planck equation describe relaxation to equilibrium; the Kramers turnover
  problem connects TST to energy-diffusion-limited rates (see D054).
- **Information-theoretic foundations:** Jaynes's maximum-entropy principle
  derives the canonical distribution from the constraint ⟨E⟩ = U; the
  entropy S = −k_B Σ p_i ln p_i is the Shannon entropy of the distribution.
- **Quantum gases in traps:** BEC of ultracold atoms, BCS–BEC crossover,
  and the unitary Fermi gas are active research areas connecting
  statistical mechanics to atomic physics and condensed matter.
- **Lattice models and exact solutions:** the 2D Ising model is solved
  exactly by Onsager's solution (1944); the 1D Ising model has no phase
  transition at finite T (a consequence of domain-wall entropy) — a
  general lesson that dimensionality controls the existence of ordered
  phases. Transfer-matrix methods extend exact solutions to quasi-1D
  systems (e.g., polytype stacking faults in SiC and ZnS).
- **Monte Carlo and molecular simulation:** the Metropolis algorithm
  samples the canonical distribution directly from p_i ∝ e^{−βE_i};
  importance sampling, replica exchange (parallel tempering), and Wang–
  Landau sampling handle rough free-energy landscapes — the practical
  implementation of the ensembles of §3.
- **Cluster expansions:** the Mayer cluster expansion behind §7.6
  Example G is resummed in modern equations of state (SAFT, PC-SAFT)
  and in polymer field theory; it remains the rigorous route from pair
  and many-body potentials to phase behavior.
- **Maximum entropy and inference:** Jaynes's program treats the
  distribution p_i ∝ e^{−βE_i} as the least-informative distribution
  consistent with ⟨E⟩ = U; extensions (relative-entropy minimization,
  large-deviation theory) now underpin inference of free energies from
  biased molecular simulations.

## 10. Experimental methods and validation

- **Calorimetry:** C_V measured by adiabatic, drop, or DSC methods; compared
  with partition-function predictions to validate force fields.
- **Molecular beam / effusion:** velocity distributions confirm MB statistics.
- **Spectroscopic Boltzmann analysis:** relative intensities of rotational or
  vibrational lines give T and confirm Boltzmann populations.
- **Equation of state:** P–V–T data for real gases test the van der Waals /
  Redlich–Kwong / Peng–Robinson corrections to ideal-gas partition functions.
- **Neutron scattering:** phonon density of states tests Debye/Einstein models.
- **Laser spectroscopy of ultracold atoms:** direct measurement of BEC,
  Fermi degeneracy, and critical phenomena.
- **Equations of state:** P–V–T and speed-of-sound data test virial and
  cubic equations of state, which are truncated cluster expansions; the
  Boyle temperature and Joule–Thomson inversion curve are direct probes
  of the temperature dependence of B_2(T) (§7.6, Example G).
- **Fluctuation measurements:** light scattering (critical opalescence),
  single-molecule FRET fluctuations, and nanopore conductance noise all
  measure ⟨(ΔN)²⟩ or its energy analog directly — the experimental side
  of §8.

## 11. Structure–property relationships

Statistical mechanics connects microscopic structure to macroscopic properties:
molecular symmetry numbers and moments of inertia determine rotational
contributions to entropy; vibrational frequencies determine heat capacity and
zero-point energy; electronic degeneracies determine magnetic susceptibility
(Curie law χ = C/T with C = Nμ_eff²/3k_B for noninteracting paramagnets, where
μ_eff = g√(J(J+1))μ_B is the effective magnetic moment); intermolecular
potential parameters determine equations of state and phase diagrams.
The heat capacity is the cleanest example of structure → property
propagation: C_V(T) is a sum over the molecule's vibrational spectrum
via the Einstein functions of §5.5, so the measured C_V curve of a solid
or gas is effectively a low-resolution vibrational spectrum — this is
the principle of thermochemical fingerprinting used to validate
spectroscopic assignments and force fields. Conversely, the low-T
slope of C_V (T³ for crystals, exponential for molecules) measures the
lowest-energy excitations: acoustic phonons for Debye solids, torsional
modes for polymers, and spin-wave magnons in magnetic insulators.

## 12. Safety considerations

Statistical mechanics is a theoretical framework; no direct hazards. Applied
results inform safety indirectly: vapor-pressure calculations for flammable
gases, heat-capacity data for thermal hazard assessment, and phase-equilibrium
calculations for distillation safety. High-pressure gas handling follows
standard compressed-gas safety protocols (see D093).

## 13. Frontier research

- Machine-learned interatomic potentials trained on partition-function-derived
  free energies (D046, D099).
- Ab initio thermodynamics: combining DFT energies with partition functions
  to predict phase stability (e.g., Materials Project, OQMD).
- Quantum thermodynamics of few-particle systems: fluctuation theorems,
  Maxwell's demon, information engines.
- Simulation of biomolecular free energies: enhanced sampling (metadynamics,
  umbrella sampling, replica exchange) applied to protein–ligand binding
  (D083).
- Non-equilibrium steady states in driven chemical systems (D100).

## 14. Cross-disciplinary connections

Thermodynamics (D004), quantum mechanics (D007), chemical kinetics (D026),
physical organic chemistry (D017), solution thermodynamics (D056), colloid
science (D057), surface chemistry (D058), and biochemistry (D031) all consume
statistical-mechanical results. The formalism is identical across these
domains; only the Hamiltonian changes.

## 15. Synthesis

Statistical mechanics provides the rigorous bridge between quantum states and
thermodynamic observables. The partition function is the generating function
of all equilibrium properties; its factorization into translational,
rotational, vibrational, electronic, and nuclear-spin parts makes molecular
thermochemistry computable from spectroscopic constants. The three ensembles
(NVE, NVT, μVT) cover isolated, closed, and open systems. Quantum statistics
(fermions, bosons, photons, phonons) resolve the indistinguishability problem
and predict phenomena from metallic heat capacity to superfluidity to BEC.
The framework remains the foundation of chemical thermodynamics, reaction
kinetics, and molecular simulation.

## 16. Glossary

- **Ensemble**: collection of all microstates consistent with macroscopic
  constraints; microcanonical (NVE), canonical (NVT), grand canonical (μVT).
- **Partition function** Z or q: sum over microstates of exp(−βE); generates
  all thermodynamic functions.
- **Boltzmann factor**: exp(−E/k_BT), the relative probability of a state
  of energy E at temperature T.
- **Symmetry number σ**: order of the rotational subgroup; divides q_rot.
- **Degeneracy**: number of states with the same energy (2J+1 for rotation,
  g_i for electronic).
- **Sackur–Tetrode equation**: absolute entropy of a monatomic ideal gas.
- **Fermi energy ε_F**: highest occupied single-particle energy at T = 0.
- **Bose–Einstein condensation**: macroscopic occupation of the ground state
  below T_c.
- **Debye temperature θ_D**: characteristic temperature for lattice vibrations.
- **Fluctuation–dissipation theorem**: relation between equilibrium fluctuations
  and transport coefficients.
- **Second virial coefficient B_2(T)**: leading density correction to the
  ideal-gas equation of state; B_2 = −(1/2)∫(e^{−u/kT}−1)4πr²dr.
- **Mayer f-function**: f(r) = e^{−u(r)/k_BT} − 1, the cluster-expansion
  weight of a pair interaction.
- **Excess chemical potential**: μ_i^ex = μ_i − μ_i^ideal; measures
  nonideality of a mixture or solution.
- **Ising model**: lattice model of interacting two-state variables;
  exactly solvable in 1D (no finite-T transition) and 2D (Onsager).

## 17. Major equations

- Canonical distribution: p_i = exp(−βE_i)/Z, β = 1/(k_BT).
- Internal energy: U = −∂ln Z/∂β.
- Helmholtz free energy: F = −k_BT ln Z.
- Ideal-gas pressure: P = Nk_BT/V.
- Translational partition function: q_trans = (2πmk_BT/h²)^{3/2} V.
- Rotational partition functions (linear/nonlinear) — see §4.2.
- Vibrational partition function — see §4.3.
- Sackur–Tetrode: S_m = R{ln[(2πmk_BT/h²)^{3/2}k_BT/P] + 5/2}.
- Equilibrium constant: K_p = exp(−Δ_rG°/RT) = (k_BT/p°)^{Δν} Π q_i^{ν_i}.
- Fermi–Dirac distribution: f(ε) = 1/[exp((ε−μ)/k_BT) + 1].
- Bose–Einstein distribution: n(ε) = 1/[exp((ε−μ)/k_BT) − 1].
- Fermi energy: ε_F = (h²/2m)(3π²n)^{2/3}.
- BEC critical temperature: T_c = (h²/2πmk_B)(n/ζ(3/2))^{2/3}.
- Debye heat capacity: C_V = (12π⁴/5)Nk_B(T/θ_D)³.
- Einstein solid: C_V = 3Nk_B x²e^x/(e^x−1)², x = ħω_E/k_BT.
- Collision rate: k_coll = σ_AB √(8k_BT/πμ_red).
- Vibrational heat capacity (one mode): C_V = R x²e^x/(e^x−1)²,
  x = θ_vib/T.
- BET isotherm: V/V_m = c·x/[(1−x)(1+(c−1)x)], x = p/p_sat.
- Second virial coefficient: B_2(T) = −(1/2)∫(e^{−u(r)/k_BT}−1)4πr²dr.
- Einstein relation (fluctuation–dissipation): D = μk_BT (diffusion
  coefficient D [m²·s−1], mobility μ [m²·J−1·s−1]; equivalently
  D = k_BT/ζ with ζ the friction coefficient [kg·s−1]).

## 18. Bibliography (core sources)

- L. D. Landau and E. M. Lifshitz, *Statistical Physics*, 3rd ed., Pergamon
  (1980).
- R. K. Pathria and P. D. Beale, *Statistical Mechanics*, 3rd ed., Elsevier
  (2011).
- D. A. McQuarrie and J. D. Simon, *Physical Chemistry: A Molecular Approach*,
  University Science Books (1997) — partition-function chapter.
- D. A. McQuarrie, *Statistical Thermodynamics*, University Science Books
  (1973).
- L. Boltzmann, *Lectures on Gas Theory*, Dover (1964 reprint).
- J. W. Gibbs, *Elementary Principles in Statistical Mechanics*, Scribner
  (1902); reprinted by OX Bow Press.
- A. Einstein, "Die Plancksche Theorie der Strahlung und die Theorie der
  spezifischen Wärme," Ann. Phys. 22, 180 (1907).
- R. B. Larson, *The Physics of Rare Earths*, North-Holland (1978) — crystal-
  field statistical mechanics.
