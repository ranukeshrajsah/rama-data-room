---
title: "PHYSICS DOMAIN 28 — MATERIALS PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D28-materials-physics/installments/PHYS-D28-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D28
department: "VI — Condensed Matter and Materials Physics"
domain_number: 28
domain_title: Materials Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "7,279 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 3 of 8 planned (see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Multivariable calculus, vectors, thermodynamics at the level"
---
# PHYSICS DOMAIN 28 — MATERIALS PHYSICS

```
DOCUMENT ID:            PHYS-D28
DEPARTMENT:             VI — Condensed Matter and Materials Physics
DOMAIN NUMBER:          28
DOMAIN TITLE:           Materials Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      7,279 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 3 of 8 planned (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Multivariable calculus, vectors, thermodynamics at the level
                        of PHYS-D06 (Gibbs free energy, chemical potentials, solution
                        thermodynamics), basic quantum mechanics (PHYS-D20), crystal
                        structure (PHYS-D27)
PRIMARY SUBJECTS:       Crystallographic mathematics, thermodynamics of materials
                        and solutions, diffusion and nucleation kinetics, diffraction
                        theory, defect statistics, polymer statistics, micromechanics,
                        constitutive relations
RELATED DOMAINS:        PHYS-D03, PHYS-D06, PHYS-D07, PHYS-D20, PHYS-D26, PHYS-D27,
                        PHYS-D09, PHYS-D39, PHYS-D42
MATHEMATICAL REQUIREMENTS: Lattice/reciprocal-lattice algebra, Gibbs energy
                        minimization, Arrhenius and Fick laws, Bragg diffraction,
                        Boltzmann statistics, Flory–Huggins theory, rule-of-mixtures
                        micromechanics
EXPERIMENTAL REQUIREMENTS: Property values cited here are representative
                        textbook-level numbers; experimental characterization methods
                        are treated in Part 8
PRIMARY SOURCES:        Gibbs 1873–78 [B01]; Guinier & Preston 1938 [B05]; Hall 1951
                        [B06]; Petch 1953 [B07]; Orowan 1934 [B08]; Turnbull & Klement
                        1958 [B10]; Ostwald 1897 [B19]; Roberts-Austen 1890–1901
                        [B21]
SECONDARY SOURCES:      Callister [B22]; Shackelford [B23]; Askeland & Phulé [B24];
                        Ashby & Jones [B25]; Kittel [B26]; Ashcroft & Mermin [B27];
                        Barsoum [B28]; Hertzberg [B29]; Sperling [B31]; Strobl [B32];
                        Gibson & Ashby [B33]; Porter & Easterling [B34]; Marder [B35];
                        Hull & Bacon [B36]; Massalski [B37]; CODATA 2022 [B45];
                        IUPAC [B46]
KNOWN LIMITATIONS:      Installments 4–8 pending; Parts 6–15 incomplete
NEXT INSTALLMENT:       PHYS-D28-Inst-04.md (Part 6 Theoretical Frameworks and Models)
```

**Installment:** 03 · **Parts covered:** Part 4 Mathematical Foundations (§§4.1–4.10)
and Part 5 Fundamental Laws, Principles & Equations (§§5.1–5.13) — both COMPLETE ·
**Evidence classification:** Levels A–E marked inline where consequential.

**Contents of this installment:**

- PART 4 — Mathematical Foundations: 4.1 Crystallography mathematics; 4.2 Group
  theory for crystals; 4.3 Thermodynamics of materials; 4.4 Thermodynamics of
  solutions; 4.5 Kinetics (Arrhenius, Fick, nucleation); 4.6 Diffraction
  mathematics; 4.7 Statistical mechanics of defects; 4.8 Polymer statistics;
  4.9 Micromechanics mathematics; 4.10 Numerical and statistical tools for
  materials data.
- PART 5 — Fundamental Laws, Principles & Equations: 5.1 Bragg diffraction and
  structure factors; 5.2 Gibbs phase rule; 5.3 Lever rule and Scheil equation;
  5.4 Thermodynamic driving forces; 5.5 Solution thermodynamics; 5.6 Diffusion
  laws; 5.7 Hall–Petch; 5.8 Solid-solution strengthening; 5.9 Precipitation
  strengthening; 5.10 Rule of mixtures; 5.11 Glass transition equations; 5.12
  Functional couplings; 5.13 Equation catalog.

---

# PART 4 — MATHEMATICAL FOUNDATIONS

*Materials physics is unusually cross-disciplinary mathematically: it consumes
crystallographic geometry, equilibrium thermodynamics, irreversible kinetics,
diffraction theory, Boltzmann statistics, polymer statistical mechanics, and
continuum micromechanics. This part establishes each tool at the level at which
it is actually used in Parts 5–7, deferring full rigor to the authoritative
sources [B03-level depth in D03 is the corpus convention]. Symbols follow the
conventions of Part 3 §3.13. All equations are developed to the point of use;
deeper mathematical treatment (e.g., full group-theory machinery, dynamic
diffraction) is referenced to D03/D27 rather than duplicated.*

## 4.1 Crystallography mathematics

### 4.1.1 Direct lattice and basis vectors

A crystal is described by a **Bravais lattice** — an infinite set of points
**R** = n₁**a** + n₂**b** + n₃**c** (nᵢ ∈ ℤ) — decorated by a **basis** of atoms.
The lattice vectors **a**, **b**, **c** need not be orthogonal; their lengths
(*a, b, c*) and interaxial angles (*α, β, γ*) define the seven crystal systems
[Level A; standard treatment in [B26, B27]]. The choice of primitive cell is
not unique — different primitive cells generate the same lattice — which is why
crystallographic calculations always begin by fixing a conventional cell.

### 4.1.2 Miller indices and plane geometry

A lattice plane is indexed by **Miller indices** (*hkl*): the reciprocals of the
intercepts (in units of lattice vectors) of the plane with the axes, reduced to
smallest integers. The plane (**hkl**) contains the lattice points satisfying
h·x + k·y + l·z = integer in lattice coordinates. The spacing between adjacent
(**hkl**) planes — the quantity that enters Bragg's law — is

  d_hkl = a / √(h² + k² + l²)   for cubic lattices,

generalized by 1/d² = (h²/a*² + k²/b*² + l²/c*² + 2kl cos α*/b*c* + ...) in
non-cubic systems, where a*, b*, c* are reciprocal-lattice parameters [Level A;
B26, B27]. Directions are denoted [*uvw*] without parentheses; plane families
{hkl} and direction families <uvw> use braces/angle brackets.

**Zone axes:** a direction [*uvw*] lies in a plane (*hkl*) iff h·u + k·v + l·w = 0.
This single linear condition generates the zone law — the algebraic basis of
crystallographic texture analysis and of slip-system geometry in Part 7.

### 4.1.3 Reciprocal lattice and the Ewald construction

The **reciprocal lattice** is defined by vectors **a***, **b***, **c***
satisfying **a**ᵢ·**a***ⱼ = 2πδᵢⱼ (some authors omit the 2π; the choice shifts
Bragg's law by 2π and must be stated). Every real-space lattice vector
**G** = h**a*** + k**b*** + l**c*** is normal to the (**hkl**) planes, with
|**G**| = 2π/d_hkl. Diffraction is most transparently formulated in reciprocal
space: an incident wavevector **k**₀ scatters elastically to **k** with |**k**| =
|**k**₀| = 2π/λ, and diffraction occurs when **k** − **k**₀ = **G** — the
**Laue condition**. The **Ewald construction** makes this geometric: draw a
sphere of radius |**k**₀| centered at −**k**₀ through the origin of reciprocal
space; every reciprocal-lattice point on the sphere is a diffracted
reflection. Rotating the crystal (or equivalently the Ewald sphere) sweeps
successive reflections through the sphere — the physical basis of the
diffractometer [Level A; B26, B27].

*Figure 4.1 — Reciprocal lattice and Ewald sphere (schematic).* A 2D slice of
reciprocal space showing reciprocal-lattice points (hkl) as dots on a grid,
the incident wavevector **k**₀ and scattered wavevector **k** of equal length
2π/λ, the difference vector **G** = **k** − **k**₀ connecting two lattice
points, and the Ewald circle of radius |**k**₀| centered at the tip of −**k**₀.
The figure would show that diffraction occurs only where the Ewald sphere
intersects reciprocal-lattice points, and that the scattering angle 2θ is
related to |**G**| by Bragg's law — the geometric content of all diffraction
experiments in Part 8.

### 4.1.4 Stereographic projection and texture

A crystal orientation is a rotation R ∈ SO(3); the set of orientations in a
polycrystal is the **orientation distribution function** (ODF), a function on
SO(3). For visualization, orientations are projected via the **stereographic
projection**: directions are projected from the south pole of a reference
sphere onto the equatorial plane, mapping great circles (zone axes) to
circles and small circles to circles. Pole figures — stereographic plots of
the density of a given plane normal — are the standard experimental output
for texture measurement (Part 8 §8.7 context). The mathematics is
S² → ℝ² conformal projection plus spherical-harmonic expansion of the ODF;
the physics content — why texture matters (anisotropic yield, formability) —
is developed in Part 7.

## 4.2 Group theory for crystals (introductory)

The classification of crystals is a problem in **symmetry**: the 32 point
groups (combinations of identity, rotations Cₙ, reflections σ, inversion i,
and rotoinversions Sₙ) and the 230 space groups (point groups plus lattice
translations and screw/glide operations) exhaust all possible crystal
symmetries [Level A; B26, B27]. For materials physics the operational
consequences are what matter:

- **Neumann's principle**: a physical property tensor of rank r transforms
  under the crystal's point group; properties forbidden by symmetry vanish
  identically. Piezoelectricity requires the absence of an inversion center;
  ferroelectricity requires a polar axis. These symmetry selection rules are
  used directly in Part 5 §5.12.
- **Equivalent positions**: atoms related by symmetry operations share
  chemical environments; the multiplicity and Wyckoff positions of a site
  determine its coordination and degeneracy.
- **Order–disorder**: alloy ordering (e.g., B2 CsCl-type, L1₂) is described
  by superlattice reflections whose intensities are governed by the
  difference in scattering factors of the sublattices — a symmetry
  statement, not a separate phenomenon.

Full space-group machinery belongs to D03; here we need only the counting
and selection-rule results. *Level A* for the classification; the
computational implementation (e.g., ISOTROPY, FINDSYM) is a Part-8 concern.

## 4.3 Thermodynamics of materials

### 4.3.1 Chemical potential and phase equilibrium

For a multicomponent system, the fundamental relation is the Gibbs free energy
G(T, P, N₁, ..., N_C). The condition for equilibrium between phases α and β is
equality of temperature, pressure, and **chemical potentials** of every
independent component:

  μᵢ^α = μᵢ^β  for all i,  with μᵢ = ∂G/∂Nᵢ |_{T,P,Nⱼ≠ᵢ}.   [Level A; B01]

For a phase of fixed composition, μᵢ equals the partial molar Gibbs energy of
component i — the thermodynamic potential that drives everything in Part 5.
The graphical implementation: at fixed T and P, the equilibrium state
minimizes G; phase boundaries on a phase diagram are loci where two phases
have equal G — intersections of Gibbs-energy surfaces.

### 4.3.2 Derivation of the Gibbs phase rule

At fixed T and P, each phase has C compositional degrees of freedom plus P
phase compositions, constrained by μᵢ^α = μᵢ^β for each component across the
phase boundaries. Counting independent variables: C components × (P − 1)
independent composition differences per phase boundary set minus (P − 1)
constraints per component gives F = C − P + 2 at variable T, P; at fixed T
(or in condensed systems where pressure effects are negligible) F = C − P + 1.
The derivation is a linear-algebra counting argument on the Gibbs–Duhem
relations; the result is one of the most used equations in the discipline
[Level A; B01, B26]. Worked applications appear in Part 5 §5.2.

### 4.3.3 Lever rule (mass balance)

In a two-phase region of a binary diagram, the phase fractions follow from
conservation of mass. For overall composition C₀ between phase compositions
C_α and C_β at temperature T:

  f_α = (C_β − C₀)/(C_β − C_α),   f_β = (C₀ − C_α)/(C_β − C_α),  f_α + f_β = 1.

This is exact lever rule — algebra, not approximation — valid whenever the
phase compositions on the tie-line are known from the equilibrium diagram
[Level A; B34, B37]. Its extension to non-equilibrium solidification is the
Scheil equation (§4.5.4, §5.3).

## 4.4 Thermodynamics of solutions

### 4.4.1 Ideal and regular solutions

For a substitutional solid solution A–B, the Gibbs energy of mixing per mole
is ΔG_mix = ΔH_mix − TΔS_mix. The **ideal solution** assumes random mixing
and no enthalpy of mixing:

  ΔS_mix^ideal = −R(X_A ln X_A + X_B ln X_B)   (per mole)
  ΔG_mix^ideal = RT(X_A ln X_A + X_B ln X_B) = RT Σ Xᵢ ln Xᵢ.

The chemical potential of component A is then μ_A = μ_A° + RT ln X_A — the
**Raoult's-law analog** for condensed phases. Real solutions deviate: the
**regular solution model** adds a nearest-neighbor enthalpy term

  ΔH_mix^reg = Ω X_A X_B,   ΔG_mix^reg = RT Σ Xᵢ ln Xᵢ + Ω X_A X_B,

where Ω is the regular-solution interaction parameter (Ω > 0 → clustering
miscibility gap; Ω < 0 → ordering tendency) [Level B; the model is
mean-field and breaks down near critical points, where it is nevertheless
the standard first approximation; B26, B34].

### 4.4.2 Activity and activity coefficients

For non-ideal solutions the composition variable is replaced by **activity**
aᵢ: μᵢ = μᵢ° + RT ln aᵢ, with aᵢ = γᵢ Xᵢ, γᵢ the activity coefficient. In the
regular-solution model, RT ln γ_A = Ω X_B² — the activity coefficient of a
solute rises with solute concentration, which is the thermodynamic origin of
**solid-solution strengthening** saturation (§5.8) and of miscibility gaps.
Henry's-law behavior (aᵢ ∝ Xᵢ at infinite dilution) is the dilute-limit
special case. *Level B* for the regular-solution model's domain of validity
(symmetric regular solutions, no short-range order); asymmetric solutions
require sublattice or cluster models (CALPHAD, §4.10, §6.2).

## 4.5 Kinetics

### 4.5.1 Arrhenius equation

Thermally activated processes — diffusion, creep, sintering, nucleation,
recovery — have rates governed by the competition between thermal energy and
an activation barrier. The **Arrhenius equation**

  rate ∝ exp(−Q/RT),   or   D = D₀ exp(−Q_D/RT)   for diffusion,

where Q is the activation energy (J/mol), R the gas constant, T absolute
temperature, and D₀ a pre-exponential (attempt frequency × jump distance²)
[Level A; B21, B34]. The physical interpretation: only the fraction
exp(−Q/RT) of atoms/defects has sufficient thermal energy to surmount the
barrier at any instant; the prefactor encodes the attempt frequency. In
microscopic form, using k_B and energy per atom q: rate ∝ exp(−q/k_BT).
Arrhenius plots (ln rate vs 1/T) are linear for single-barrier processes;
curvature signals multiple mechanisms or temperature-dependent Q — a
diagnostic tool used throughout Part 7.

### 4.5.2 Fick's laws and diffusion mechanisms

Mass transport by atomic diffusion obeys **Fick's laws**. First law
(steady state): J = −D ∇c, where J is flux (atoms per area per time), c
concentration, D diffusivity. Second law (transient): ∂c/∂t = ∇·(D∇c) [Level
A; B21, B34]. Diffusion mechanisms in crystals:

- **Vacancy mechanism**: atoms exchange with vacancies; D ∝ vacancy
  concentration × jump frequency; dominant for substitutional solutes
  (e.g., C in γ-Fe interstitial is actually faster via interstitial sites).
- **Interstitial mechanism**: small solutes (C, N, H) occupy interstitial
  sites and jump between them; lower Q than vacancy mechanism → faster.
- **Direct exchange / interstitialcy**: rare; ring mechanisms for close-packed
  metals.

The diffusion coefficient D = D₀ exp(−Q/RT) combines the mechanism's
geometry (D₀) with the activation barrier (Q). Grain-boundary diffusion has
lower Q than lattice diffusion and dominates at lower temperatures — the
basis of sintering, creep, and phase transformations in fine-grained
materials (§7.11).

### 4.5.3 Nucleation rate theory (Turnbull)

The rate of formation of a new phase per unit volume is the product of a
nucleation frequency and a growth term. Classical nucleation theory gives
the steady-state nucleation rate

  İ = İ₀ exp(−ΔG*/k_BT),   ΔG* = 16πγ³/(3ΔG_v²)   (spherical nucleus)

where γ is the solid–liquid (or interface) energy, ΔG_v the volumetric
thermodynamic driving force per unit volume, and ΔG* the critical nucleation
barrier — the free-energy maximum at the critical nucleus radius
r* = 2γ/ΔG_v [Level B; the classical theory is mean-field and works best
for liquids→crystals; Turnbull & Klement [B10] measured nucleation rates in
undercooled metals confirming the exponential form]. The barrier vanishes
as ΔG_v → 0 (at the equilibrium melting point) and diverges as γ/ΔG_v² —
explaining why nucleation requires undercooling and why glass formers (high
γ/ΔG_v, sluggish kinetics) avoid crystallization. Growth is then governed by
diffusion to the nucleus; the full Johnson–Mehl–Avrami–Kolmogorov (JMAK)
avrami treatment is developed in Part 7 §7.8.3.

### 4.5.4 Scheil equation (non-equilibrium solidification)

When solid-state diffusion is negligible (typical for substitutional solutes
in cast alloys), the liquid composition evolves according to the **Scheil
equation**

  C_L = C₀ f_L^(k−1),   k = C_S/C_L (partition coefficient)

assuming complete mixing in the liquid, no diffusion in the solid, and local
equilibrium at the interface [Level B; a model with stated assumptions —
real castings deviate via back-diffusion and dendrite arm coarsening, §7.3].
It is the standard tool for predicting microsegregation and the terminal
eutectic fraction in castings; its derivation is a mass balance (Part 5
§5.3.3).

## 4.6 Diffraction mathematics

### 4.6.1 Bragg's law and structure factor

Elastic scattering from a periodic lattice produces constructive
interference when the path difference between adjacent planes is an integer
wavelength:

  nλ = 2d_hkl sin θ     (Bragg's law, n = order, θ = Bragg angle)   [Level A]

The measured intensity of a reflection is not determined by Bragg's law
alone — that fixes *positions* — but by the **structure factor**

  F_hkl = Σ_j f_j exp(2πi(hx_j + ky_j + lz_j))

summed over atoms j in the unit cell at fractional coordinates (x_j, y_j,
z_j), with f_j the atomic scattering factor [Level A; B26, B27].
|F_hkl|² gives the intensity; systematic absences (F = 0) reveal lattice
centering and screw/glide symmetry — the basis of space-group determination.
For powder diffraction, the measurable quantities are peak positions
(→ lattice parameters via Bragg's law) and intensities (→ phase fractions via
Rietveld refinement, Part 8 §8.1).

### 4.6.2 Kinematic vs dynamic theory

**Kinematic theory** treats each unit cell as scattering independently —
valid for small crystals, thin foils, and weak reflections. **Dynamical
theory** accounts for multiple scattering and wave coupling between lattice
planes — essential for perfect crystals, electron diffraction, and
topographic contrast in TEM. Materials physics uses kinematic theory for
X-ray powder diffraction of polycrystalline materials and dynamic theory for
electron diffraction in TEM (Part 8). *Level A* for the distinction; the
full dynamical formalism (Bethe potentials, Bloch waves) is D27 territory.

### 4.6.3 Fourier optics of microstructure

Small-angle scattering (SAXS) and diffuse scattering probe structure at
length scales 1–100 nm — precipitates, dislocation strain fields, density
fluctuations. The scattered intensity is the squared modulus of the Fourier
transform of the scattering-length-density contrast; Guinier's law
I(q) ∝ exp(−q²R_g²/3) at small q gives the radius of gyration R_g of
scattering objects — the technique by which Guinier and Preston detected GP
zones in 1938 [B05]. This Fourier duality between real-space structure and
reciprocal-space scattering underlies every scattering method in Part 8.

## 4.7 Statistical mechanics of defects

### 4.7.1 Vacancy concentration

The equilibrium concentration of vacancies in a crystal follows from
minimizing G = H − TS with respect to vacancy number. Creating n_v vacancies
costs energy E_v each and gains configurational entropy; the result is the
Boltzmann factor

  n_v/N ≈ exp(−E_v/k_BT)   (dilute limit)   [Level A; B26, B27]

Typical values: E_v ≈ 1–1.5 eV for close-packed metals, giving n_v/N ~ 10⁻⁴
near melting — i.e., roughly one vacancy per 10⁴ atoms. Vacancies are the
enabling defect for substitutional diffusion, sintering, creep, and
recovery. Interstitials and substitutional solutes obey analogous Boltzmann
distributions with their own formation energies — the statistical basis of
defect chemistry and non-stoichiometry in ceramics (Part 7 §7.7).

### 4.7.2 Configurational entropy and ordering

For a solution, the configurational entropy is S_conf = −k_B Σ n_i ln x_i
(per site) — the same mixing entropy as §4.4.1 expressed microscopically.
Ordering (e.g., in intermetallics) reduces S_conf while lowering enthalpy;
the competition between the −TΔS term and ΔH determines the order–disorder
transition temperature — the Bragg–Williams mean-field treatment [Level B;
B26]. This is the statistical-mechanical origin of the regular-solution Ω
parameter: Ω < 0 ↔ ordering tendency, Ω > 0 ↔ clustering/miscibility gap.

## 4.8 Polymer statistics

### 4.8.1 Random walk and radius of gyration

A polymer chain of N bonds of length b in a melt or θ-solvent executes a
random walk: the mean-square end-to-end distance ⟨R²⟩ = Nb² and the radius
of gyration R_g = ⟨R²⟩^(1/2)/√6 for a Gaussian chain. In a good solvent,
excluded-volume interactions swell the chain (⟨R²⟩ ~ N^(6/5), Flory
exponent ν ≈ 3/5); in a melt, screening restores Gaussian statistics
(ν = 1/2) [Level B; B31, B32]. The Gaussian-chain result is the reference
state for rubber elasticity (phantom network, §5.11 context) and for
Flory–Huggins solution theory.

### 4.8.2 Flory–Huggins theory

The free energy of mixing polymer and solvent per lattice site is

  ΔG_mix/k_BT = φ_p ln φ_p / N + φ_s ln φ_s + χ φ_p φ_s

where φ are volume fractions, N the degree of polymerization (ratio of
polymer to solvent segment volumes), and χ the **Flory–Huggins interaction
parameter** — a dimensionless measure of solvent quality (χ < 1/2 good
solvent, χ = 1/2 θ-condition, χ > 1/2 poor solvent → phase separation)
[Level B; B31, B32]. The 1/N factor in the polymer entropy term is why
polymers have such small entropy of mixing — the thermodynamic origin of
polymer immiscibility and of the difficulty of dissolving high-M_w polymers.

### 4.8.3 Reptation (phenomenological)

In a melt, chain motion is constrained by entanglements: each chain must
reptate — diffuse along a tube defined by its neighbors — giving a
diffusion coefficient D_rep ~ N⁻² and relaxation times τ ~ N³. This explains
the extreme slow-down of polymer dynamics near the entanglement molecular
weight and the basis of rubber elasticity models. *Level C* as a model
(real chains have constraint release and tube renewal); the full
tube-model formalism is beyond scope [B32].

## 4.9 Micromechanics mathematics

### 4.9.1 Rule of mixtures and bounds

For a composite with phase volume fractions fᵢ and properties Pᵢ, the
**rule of mixtures** gives bounds on effective properties. For elastic
modulus along the loading direction: Voigt (isostrain) bound E_Voigt =
ΣfᵢEᵢ (parallel); Reuss (isostress) bound 1/E_Reuss = Σfᵢ/Eᵢ (series).
Reality lies between — the **Hashin–Shtrikman bounds** tighten this using
modulus contrasts. For unidirectional fiber composites, the Halpin–Tsai
equations interpolate between the bounds for finite fiber aspect ratio
[Level B; B33]. These are the standard tools for Part 7 §7.9 composites.

### 4.9.2 Hall–Petch and Orowan as inverse-length relations

Both the Hall–Petch relation σ_y = σ₀ + k_y d^(−1/2) and the Orowan relation
τ = αGb√ρ share the structure σ ∝ L^(−1) where L is the spacing of
strengthening obstacles (grain size or precipitate spacing) — the same
mathematics as a dislocation bowing between barriers. This unification is
developed fully in Part 5 §§5.7–5.9.

### 4.9.3 Ashby property maps (methodology)

Materials selection uses **Ashby charts** — log-log plots of property pairs
(e.g., Young's modulus vs density, strength vs cost) with contours of
performance indices derived from the design equation. The method is a
systematic application of dimensional analysis and constraint optimization
to materials selection; it is a design tool rather than physics, but it
encodes the structure–property relations of this treatise graphically
[Level A as methodology; B25].

## 4.10 Numerical and statistical tools for materials data

Modern materials physics is data-intensive. The relevant mathematical tools:

- **Regression and interpolation** of property data with uncertainty
  quantification — the basis of materials databases.
- **Machine learning**: descriptor-based models (composition/structure →
  property), kernel methods, neural networks; the physics content is the
  descriptor design (symmetry-aware descriptors respect Neumann's
  principle). Methods belong to D42; applications to materials discovery
  are Part 10 §10.9.
- **CALPHAD**: Gibbs-energy minimization over assessed thermodynamic
  databases — the computational implementation of §4.3–4.4 at engineering
  scale [Level B; B34, B37].
- **High-throughput DFT**: Materials Project [B18, B47], AFLOW [B42], OQMD
  [B43], JARVIS [B44], NOMAD [B48] — first-principles property databases
  feeding ML and design.

These tools do not replace the analytical relations of Parts 4–5; they
consume them — CALPHAD is §4.3–4.4 made computable, ML potentials are §4.7
made predictive.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS

*This part is the equation archive of the discipline: every governing
relation needed for Parts 6–7, with symbols, units, assumptions, validity,
limiting cases, and worked applications. Equations are grouped by physical
origin. Where a relation is a constitutive model rather than a law, its
status is flagged explicitly.*

## 5.1 Bragg's law, structure factor, and selection rules

**Bragg's law:** nλ = 2d_hkl sin θ

- n: diffraction order (integer, usually 1)
- λ: X-ray/neutron/electron wavelength (m or Å)
- d_hkl: interplanar spacing (m or Å)
- θ: Bragg angle (half the scattering angle 2θ)
- Units: dimensionless check — λ and d both in length; θ in radians or degrees.

*Level A* — exact for elastic scattering from periodic planes; the physical
content is path-difference interference. For cubic crystals,
d_hkl = a/√(h²+k²+l²), giving the powder-diffraction working equation

  2θ_hkl = 2 arcsin( λ√(h²+k²+l²) / 2a ).   [Level A]

**Structure factor:** F_hkl = Σ_j f_j exp[2πi(hx_j + ky_j + lz_j)], summed over
j atoms in the unit cell at fractional coordinates; f_j is the atomic
scattering factor (form factor). Intensity I_hkl ∝ |F_hkl|² × Lorentz-polarization
× multiplicity × temperature (Debye–Waller) factors [Level A; B26, B27].

**Selection rules:** for FCC, reflections exist only when h,k,l are all even
or all odd (mixed indices absent); for BCC, h+k+l even; for diamond cubic,
additionally h,k,l all even or all odd with h+k+l divisible by 4. These are
symmetry consequences of the lattice centering — F = 0 for forbidden
reflections. *Level A*.

**Worked example — Cu (111) powder reflection.** Copper is FCC with lattice
parameter a = 3.615 Å at room temperature [Level B; standard tabulated value,
IUPAC/CODATA-consistent]. Cu Kα radiation λ = 1.5406 Å (weighted average of
Kα1/Kα2). For the (111) reflection:

- d_111 = a/√3 = 3.615/1.732 = 2.087 Å = 0.2087 nm
- sin θ = λ/(2d) = 1.5406/(2×2.087) = 1.5406/4.174 = 0.3691
- θ = arcsin(0.3691) = 21.65°
- 2θ = 43.30°

The measured Cu (111) peak appears at 2θ ≈ 43.3° — the first and strongest
peak in the powder pattern, used universally for phase identification and
lattice-parameter calibration. Unit check: λ and d both in Å; ratio
dimensionless; arcsin returns radians/degrees consistently. ✓ This is the
standard reference peak for XRD (Part 8 §8.1).

## 5.2 Gibbs phase rule

**Phase rule:** F = C − P + 2 (general, at variable T and P);
F = C − P + 1 (condensed-phase approximation, pressure negligible).

- F: degrees of freedom (intensive variables that can be changed independently
  while preserving the phase assemblage)
- C: number of independent components
- P: number of phases
- The "+2" counts T and P as variables; in condensed systems P-dependence is
  negligible so the "+1" (or effectively +0 with T fixed) applies.

*Level A* — derived from Gibbs's equilibrium conditions [B01]; one of the
most used results in the discipline.

**Applications.** For a binary alloy (C = 2) at fixed pressure:

- Single phase (P = 1): F = 2 → both T and composition can vary independently.
- Two phases (P = 2): F = 1 → on a two-phase field, fixing T fixes all phase
  compositions (the tie-line endpoints); only the phase *fractions* remain free
  (lever rule, §5.3).
- Three phases (P = 3): F = 0 → invariant point — T and compositions are
  fixed (eutectic, eutectoid, peritectic). This is why eutectic reactions
  occur at a single temperature in a binary system.

For a ternary (C = 3): three phases → F = 1 (a univariant line in T–composition
space); four phases → F = 0 (invariant point). The phase rule is the grammar
of every phase diagram — Part 6 §6.2 develops the computational version.

## 5.3 Lever rule and Scheil equation

**Lever rule (equilibrium):** in a two-phase region with phase compositions
C_α, C_β and overall composition C₀:

  f_α = (C_β − C₀)/(C_β − C_α),   f_β = (C₀ − C_α)/(C_β − C_α).   [Level A]

This is mass conservation — algebra, not approximation. It gives *fractions*,
not compositions; the compositions come from the equilibrium diagram.

**Scheil equation (non-equilibrium solidification):** assuming complete liquid
mixing, zero solid-state diffusion, and local interface equilibrium:

  C_L = C₀ f_L^(k−1),   k = C_S/C_L (partition coefficient)

- C_L: liquid composition (mass fraction solute)
- C₀: nominal alloy composition
- f_L: liquid fraction remaining
- k: partition coefficient C_S/C_L at the interface (k < 1 for solute rejected
  by the solid → enrichment of liquid)
- Validity: substitutional solutes in castings where solid diffusion is
  negligible; fails for interstitial solutes (fast diffusion → equilibrium
  lever rule instead) and for dendrite coarsening regimes.
- Limiting cases: k = 1 → C_L = C₀ (no segregation); f_L → 0 → C_L diverges
  for k < 1 → terminal eutectic formation.

*Level B* — model with stated assumptions; deviations from Scheil (back-
diffusion, finite interface kinetics) are measured and modeled in Part 7.

**Worked example — Scheil segregation in Al–4%Cu.** Take an Al–4 wt% Cu alloy
(C₀ = 0.04) with partition coefficient k ≈ 0.17 (Cu in solid Al vs liquid,
representative at the Al-rich end [Level C; k varies with T and composition —
use for illustration]). At f_L = 0.5 (half solidified):

  C_L = 0.04 × (0.5)^(0.17−1) = 0.04 × (0.5)^(−0.83) = 0.04 × 1.777 = 0.0711

So at 50% solidified, the remaining liquid is enriched to ~7.1 wt% Cu — the
basis of microsegregation in castings and of the terminal eutectic that forms
when C_L reaches the eutectic composition (~5.65 wt% Cu at 548 °C for Al–Cu).
The last liquid solidifies at the eutectic temperature, producing the
Al–Cu eutectic constituent at grain boundaries — the microstructure that
governs as-cast properties. Unit check: C_L and C₀ both mass fractions;
f_L dimensionless; exponent k−1 dimensionless. ✓

## 5.4 Thermodynamic driving forces

**ΔG for nucleation and growth:** the driving force for a phase
transformation is the Gibbs free energy decrease per unit volume transformed,
ΔG_v = G_parent − G_product. For solidification, ΔG_v ≈ ΔH_f (1 − T/T_m)
near the melting point (neglecting ΔC_p) — linear in undercooling ΔT =
T_m − T. This is the "heat of fusion times undercooling" approximation
[Level B; valid for small undercooling; the full expression includes the
entropy term].

**Ostwald–Freundlich equation** (solubility of small particles): the
equilibrium solubility over a curved interface exceeds that over a flat
interface:

  ln(C_r/C_∞) = 2γV_m/(rRT)

where C_r is solubility over a particle of radius r, C_∞ over a flat
surface, γ the interfacial energy, V_m the molar volume. Small particles
(< ~1 μm for typical γ) are more soluble — the thermodynamic reason
grain growth coarsens (Ostwald ripening) and why nanocrystalline phases
are metastable [Level B; B19 context, B34].

**Clausius–Clapeyron for phase boundaries:** dP/dT = ΔS/ΔV = ΔH/(TΔV) for a
first-order transition — the slope of a phase boundary in P–T space.
For solidification of metals, ΔV is small so the boundary is steep —
pressure has little effect on melting point (unlike water). [Level A]

## 5.5 Solution thermodynamics: Raoult, Henry, activity, regular solution

**Raoult's law analog (ideal solution):** μ_A = μ_A° + RT ln X_A — the
chemical potential of solvent A in an ideal solution. For the solute B at
infinite dilution, Henry's law gives μ_B = μ_B° + RT ln X_B with a different
standard state. The transition between Raoult and Henry behavior occurs at
low solute concentration — the basis of activity-coefficient charts
[infinite dilution → Henry; concentrated → Raoult]. [Level A for ideal;
Level B for real deviations]

**Activity coefficients:** a_i = γ_i X_i, μ_i = μ_i° + RT ln a_i. In the
regular-solution model, RT ln γ_A = Ω X_B² — the activity coefficient of A
rises with B content. At Ω > 2RT the free energy develops a miscibility gap
(spinodal decomposition); at Ω < 0 ordering is favored [Level B; mean-field,
qualitatively correct, quantitatively approximate].

## 5.6 Diffusion: Fick's laws and Arrhenius

**Fick's first law:** J = −D ∇c (steady-state flux down concentration
gradient). **Fick's second law:** ∂c/∂t = ∇·(D∇c) (transient diffusion).
For constant D and 1D geometry, solutions are error functions or exponentials
depending on boundary conditions [Level A; B21, B34].

**Arrhenius diffusivity:** D = D₀ exp(−Q/RT)

- D: diffusion coefficient (m²/s)
- D₀: pre-exponential (m²/s) — attempt frequency × jump distance²
- Q: activation energy (J/mol)
- R: gas constant (8.314 J mol⁻¹ K⁻¹)
- T: absolute temperature (K)

Typical values: Q ≈ 1–3 eV/atom (≈100–300 kJ/mol) for substitutional
diffusion in metals; interstitial C in γ-Fe has Q ≈ 1.4 eV. Grain-boundary
diffusion has ~half the lattice Q → dominates at T < ~0.5 T_m.
[Level A for the form; Level B for specific Q values which vary with
defect structure and purity]

**Worked example — Carbon diffusion in γ-Fe.** For carbon in austenite
(γ-Fe), a representative set of parameters is D₀ ≈ 2.0×10⁻⁵ m²/s and
Q ≈ 142 kJ/mol (142,000 J/mol) [Level C; tabulated values vary — e.g.,
Porter & Easterling give D₀ ≈ 0.23×10⁻⁴ m²/s, Q ≈ 1.53 eV/atom ≈ 148 kJ/mol
for C in γ-Fe; use for illustration, verify against source before citing
numerically]. At T = 1000 °C = 1273 K:

  D = 2.0×10⁻⁵ × exp(−142000/(8.314×1273))
    = 2.0×10⁻⁵ × exp(−142000/10584.7)
    = 2.0×10⁻⁵ × exp(−13.42)
    = 2.0×10⁻⁵ × 1.47×10⁻⁶
    = 2.9×10⁻¹¹ m²/s

Unit check: D₀ in m²/s; exponent dimensionless (J/mol ÷ J/mol·K × K);
D in m²/s. ✓ This D corresponds to a diffusion length √(Dt) ≈ √(2.9×10⁻¹¹ ×
3600) ≈ 3.2×10⁻⁴ m ≈ 0.32 mm per hour — the scale of case hardening and
carburizing treatments. At T = 800 °C = 1073 K, D drops to ~2×10⁻¹² m²/s —
a factor of ~15 lower for a 200 °C decrease, demonstrating the extreme
T-sensitivity of Arrhenius processes.

## 5.7 Hall–Petch relation

**σ_y = σ₀ + k_y d^(−1/2)**

- σ_y: yield strength (MPa)
- σ₀: friction stress — lattice + solute + precipitate contribution (MPa)
- k_y: Hall–Petch slope (MPa·m^½) — material constant
- d: mean grain diameter (m)

*Level A* in the normal regime (d > ~50–100 nm); *Level B/C* near the
breakdown threshold (~10–20 nm) where inverse Hall–Petch behavior appears
(grain-boundary sliding, Coble creep). *Level B* for specific k_y values
which vary with texture, temperature, and strain rate.

The physical basis: grain boundaries are barriers to dislocation slip;
smaller grains → shorter slip distance → higher stress to operate dislocation
sources. The d^(−1/2) form arises because the stress to bow a dislocation
between obstacles spaced λ scales as Gb/λ, and the number of dislocations
piled up at a boundary scales as √d.

## 5.8 Solid-solution strengthening

**Fleischer/Labusch relation (phenomenological):** the strengthening from
substitutional solutes scales with solute concentration c and size/ modulus
misfit:

  Δσ ≈ M·k·c^(1/2)   (Fleischer, for weak obstacles)
  Δσ ≈ M·(some function of c)   (Labusch, for strong obstacles)

where M is the Taylor orientation factor (~3 for FCC). The exact form
depends on whether solutes act as weak (fuzzy) or strong (localized)
obstacles to dislocation motion — the Fleischer–Labusch distinction
[Level C; semi-empirical, works within its calibration range; full
dislocation-solute interaction theory is D27 territory].

For interstitial solutes (C, N in Fe), the strengthening is approximately
linear in concentration at low c and saturates at high c due to short-range
ordering and site saturation — the basis of the classic solid-solution
hardening curves in steels.

## 5.9 Precipitation strengthening

**Orowan bypass equation:** for dislocations bowing between impenetrable
precipitates of spacing λ:

  τ = α G b / λ   (simplified)   or   τ = α G b √ρ   (density form)

where α ≈ 0.4 is a geometric factor, G the shear modulus, b the Burgers
vector, λ the inter-precipitate spacing, ρ the obstacle density [Level B;
the 0.4 factor assumes spherical obstacles on the slip plane; real systems
deviate]. The strengthening Δσ ≈ M·τ scales as λ^(−1) — smaller, more
numerous precipitates give higher strength, which is why age hardening
optimizes at peak-aged (finest) precipitate distribution.

**Ashby–Ebeling cutting model:** when precipitates are *shearable* (coherent,
small), dislocations cut through them rather than bow — the strengthening
then scales as r^(1/2)·f^(1/2) (radius and volume fraction) and has a
maximum at intermediate size, explaining the overaging softening observed in
real alloys. *Level B* — the transition from shearing to Orowan bypass is a
key design parameter in precipitation-hardened alloys.

## 5.10 Rule of mixtures

For a two-phase composite loaded along the fiber direction (isostrain):

  σ_c = f σ_f + (1−f) σ_m   (parallel/Voigt bound)

where σ_c is composite strength, σ_f and σ_m fiber and matrix strengths,
f the fiber volume fraction. For transverse loading (isostress):

  1/σ_c = f/σ_f + (1−f)/σ_m   (series/Reuss bound)

Real composites fall between these bounds; the Halpin–Tsai equation
interpolates for finite fiber aspect ratio [Level B; B33]. The rule of
mixtures is exact for continuous aligned fibers in the loading direction
(Level A for that idealization) and approximate for everything else.

## 5.11 Glass transition: WLF, VFT, and Kauzmann

**Williams–Landel–Ferry (WLF) equation:** describes the temperature
dependence of relaxation time near T_g:

  log a_T = −C₁(T − T_ref)/(C₂ + (T − T_ref))

where a_T is the shift factor, C₁ ≈ 17.44 and C₂ ≈ 51.6 K are "universal"
constants for many polymers (with T_ref = T_g). The WLF form diverges at
T = T_ref − C₂ ≈ T_g − 51.6 K — the temperature where relaxation would
become infinitely slow — and is valid for T_g < T < T_g + ~100 K [Level B;
B31, B32].

**Vogel–Fulcher–Tammann (VFT) equation:** τ = τ₀ exp[B/(T − T₀)], the
divergence form underlying WLF — T₀ is the Vogel temperature, typically
~50 K below T_g. The divergence is unphysical (no real divergence occurs);
it signals the breakdown of the equilibrium supercooled-liquid state.

**Kauzmann paradox:** extrapolating the configurational entropy of a
supercooled liquid below T_g predicts it would reach zero at the **Kauzmann
temperature** T_K ≈ T_g − ~50 K — below which the liquid would have less
entropy than the crystal, violating the Third Law. Resolutions (ideal glass
transition, finite-size effects, entropy-crisis avoidance) are active
research [Level C; the paradox is real, its resolution debated — §12 open
problems].

## 5.12 Functional couplings

**Piezoelectric constitutive relations:** the direct effect
P_i = d_ijk σ_jk (polarization from stress) and converse effect
ε_jk = d_kij E_i (strain from field) are related by the third-rank
piezoelectric tensor d_ijk, which vanishes in centrosymmetric crystals
[Level A for the tensor structure; Level B for specific d-coefficients].
For PZT (PbZr₁₋ₓTiₓO₃), d₃₃ ≈ 200–600 pC/N depending on composition —
the highest of common piezoelectrics [Level B; B22, B28].

**Ferroelectric hysteresis:** P–E loops characterized by remanent
polarization P_r, coercive field E_c, and saturation polarization P_sat.
The Landau free-energy expansion G = G₀ + aP² + bP⁴ + ... with a < 0 below
T_C gives the spontaneous polarization P_s = √(−a/2b) — the phenomenological
theory of ferroelectricity (developed fully in Part 6 §6.8) [Level B].

**Thermoelectric figure of merit:**

  ZT = S²σT/κ

- S: Seebeck coefficient (V/K)
- σ: electrical conductivity (S/m)
- T: absolute temperature (K)
- κ: thermal conductivity (W/m·K)
- ZT: dimensionless figure of merit

The maximum efficiency of a thermoelectric generator is η_max ≈
(ΔT/T_h)·(√(1+ZT)−1)/(√(1+ZT)+T_c/T_h) — increasing with ZT. State-of-the-
art materials (Bi₂Te₃ alloys, skutterudites, SnSe) reach ZT ≈ 1–2.5 at
300–900 K; the challenge is the coupled optimization of S (large), σ
(large), κ (small) — the "thermoelectric dilemma" because the three are
interrelated through carrier concentration and phonon transport [Level A
for the formula; Level B for specific ZT values].

## 5.13 Equation catalog

The following table indexes the governing equations of Materials Physics.
Full derivations, assumptions, and worked examples are in §§4–5 and Parts 6–7.

| # | Equation | Physical content | Level | Section |
|---|----------|------------------|-------|---------|
| E1 | nλ = 2d sin θ | Bragg diffraction | A | §5.1 |
| E2 | F = Σf_j exp(2πi·r_j) | Structure factor | A | §5.1 |
| E3 | F = C − P + 2 | Gibbs phase rule | A | §5.2 |
| E4 | f_α = (C_β−C₀)/(C_β−C_α) | Lever rule | A | §5.3 |
| E5 | C_L = C₀ f_L^(k−1) | Scheil solidification | B | §5.3 |
| E6 | ΔG_v = ΔH_f(1−T/T_m) | Solidification driving force | B | §5.4 |
| E7 | ln(C_r/C_∞) = 2γV_m/(rRT) | Ostwald–Freundlich | B | §5.4 |
| E8 | dP/dT = ΔH/(TΔV) | Clausius–Clapeyron | A | §5.4 |
| E9 | μ_i = μ_i° + RT ln a_i | Chemical potential/activity | A | §5.5 |
| E10 | ΔG_mix = RTΣX_i ln X_i + ΩX_A X_B | Regular solution | B | §5.5 |
| E11 | J = −D∇c; ∂c/∂t = ∇·D∇c | Fick's laws | A | §5.6 |
| E12 | D = D₀ exp(−Q/RT) | Arrhenius diffusion | A | §5.6 |
| E13 | İ = İ₀ exp(−ΔG*/k_BT) | Nucleation rate | B | §4.5.3 |
| E14 | σ_y = σ₀ + k_y d^(−1/2) | Hall–Petch | A/B | §5.7 |
| E15 | Δσ ≈ Mk√c | Solid-solution strengthening | C | §5.8 |
| E16 | τ = αGb/λ | Orowan bypass | B | §5.9 |
| E17 | σ_c = fσ_f + (1−f)σ_m | Rule of mixtures | A/B | §5.10 |
| E18 | log a_T = −C₁(T−T_ref)/(C₂+T−T_ref) | WLF equation | B | §5.11 |
| E19 | τ = τ₀ exp[B/(T−T₀)] | VFT equation | B | §5.11 |
| E20 | P_i = d_ijk σ_jk | Piezoelectric coupling | A/B | §5.12 |
| E21 | ZT = S²σT/κ | Thermoelectric FOM | A | §5.12 |
| E22 | n_v/N ≈ exp(−E_v/k_BT) | Vacancy concentration | A | §4.7.1 |
| E23 | ΔG_mix = RT[φ_p lnφ_p/N + φ_s lnφ_s + χφ_pφ_s] | Flory–Huggins | B | §4.8.2 |

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VI — Condensed Matter and Materials Physics
CURRENT DOMAIN:        28 — Materials Physics
CURRENT DOCUMENT ID:   PHYS-D28
CURRENT PART:          2 COMPLETE; Part 3 COMPLETE (survey depth); Part 4 COMPLETE;
                       Part 5 COMPLETE
CURRENT CHAPTER:       Ch. 4 (Mathematical Foundations) + Ch. 5 (Fundamental
                       Laws, Principles & Equations)
COMPLETED SECTIONS:    Part 4 §§4.1–4.10 (crystallography math, group theory
                       intro, thermodynamics of materials/solutions, kinetics,
                       diffraction math, defect statistics, polymer statistics,
                       micromechanics, data tools); Part 5 §§5.1–5.13 (Bragg/
                       structure factor, phase rule, lever rule/Scheil, driving
                       forces, solution thermodynamics, diffusion, Hall–Petch,
                       solid-solution/precipitation strengthening, rule of
                       mixtures, glass transition, functional couplings, equation
                       catalog)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 6–15 (see plan/TOC_AND_ALLOCATION.md);
                       Part 3 subsections remain at survey depth (~250–350 words
                       each) — flagged in Inst-02 continuity record as possibly
                       warranting a depth-expansion pass; Part 4–5 equations
                       cited in Part 3 text (§§3.x) are now developed in full
PLAN FILES:            plan/RECONNAISSANCE.md; plan/TOC_AND_ALLOCATION.md;
                       plan/BIBLIOGRAPHY.md (B01–B53)
METADATA:              00_metadata.json updated this session
APPROXIMATE WORD COUNT: 7,279 of 75,000 target (~10%) — measured
                       via wc -w (includes markdown tokens; prose-only count
                       somewhat lower). Below the ~11,500-word TOC allocation
                       for Parts 4+5 — scope compressed relative to plan;
                       expansion possible in a later installment or errata pass.
SOURCES CONSULTED:     Gibbs [B01]; Guinier & Preston [B05]; Hall [B06]; Petch
                       [B07]; Orowan [B08]; Turnbull & Klement [B10]; Ostwald
                       [B19]; Roberts-Austen [B21]; Callister [B22];
                       Shackelford [B23]; Askeland [B24]; Ashby & Jones [B25];
                       Kittel [B26]; Ashcroft & Mermin [B27]; Barsoum [B28];
                       Hertzberg [B29]; Sperling [B31]; Strobl [B32]; Gibson &
                       Ashby [B33]; Porter & Easterling [B34]; Marder [B35];
                       Hull & Bacon [B36]; Massalski [B37]; CODATA 2022 [B45];
                       IUPAC [B46]; Materials Project [B47]; AFLOW [B42];
                       OQMD [B43]; JARVIS [B44]; NOMAD [B48]
EQUATIONS DOCUMENTED:  Bragg nλ=2d sinθ (worked: Cu Kα, a=3.615 Å, (111) →
                       2θ=43.30°); structure factor F_hkl; phase rule F=C−P+2
                       and condensed variant; lever rule (worked: Al–4%Cu Scheil
                       at f_L=0.5, k=0.17 → C_L=7.1 wt%); Scheil C_L=C₀f_L^(k−1);
                       Ostwald–Freundlich; Clausius–Clapeyron; Raoult/Henry/
                       activity; regular solution ΔG_mix; Fick's laws; Arrhenius
                       D=D₀exp(−Q/RT) (worked: C in γ-Fe at 1273 K →
                       D≈2.9×10⁻¹¹ m²/s); nucleation İ=İ₀exp(−ΔG*/k_BT);
                       Hall–Petch σ_y=σ₀+k_y d^(−1/2); Fleischer/Labusch;
                       Orowan τ=αGb/λ; rule of mixtures + Halpin–Tsai;
                       WLF/VFT/Kauzmann; piezo d-tensor; ferroelectric Landau;
                       ZT=S²σT/κ; vacancy n_v/N≈exp(−E_v/k_BT); Flory–Huggins.
                       Equation catalog E1–E23 tabulated in §5.13.
IMPORTANT CONCEPTS ESTABLISHED: reciprocal lattice/Ewald construction;
                       Miller indices/zone law/stereographic projection;
                       Neumann's principle/symmetry selection rules; chemical
                       potential/equilibrium conditions; phase-rule counting;
                       lever rule as mass balance; ideal/regular solution
                       thermodynamics; activity coefficients; Arrhenius
                       kinetics; Fick's laws; diffusion mechanisms; classical
                       nucleation (Turnbull); Scheil solidification; structure
                       factor/selection rules; kinematic vs dynamic diffraction;
                       SAXS/Guinier radius of gyration; vacancy statistics;
                       configurational entropy/ordering; polymer random walk/
                       Flory–Huggins/reptation; Voigt/Reuss/Hashin–Shtrikman
                       bounds; WLF/VFT/Kauzmann; piezo/ferro/thermoelectric
                       couplings.
FIGURES DESCRIBED:     Fig 4.1 (reciprocal lattice + Ewald sphere schematic,
                       formal figure-description format); Arrhenius plot concept
                       embedded in §5.6 worked example (no separate figure).
CITATIONS:             All inline citations use [Bn] keys in plan/BIBLIOGRAPHY.md
                       (B01–B53). No fabricated citations; uncertain values
                       (e.g., C-in-γ-Fe diffusion parameters, k for Al–Cu)
                       flagged Level B/C with notes to verify before citation.
UNRESOLVED RESEARCH QUESTIONS: glass-transition microscopic theory (free-volume
                       vs configurational entropy vs mode-coupling); HEA core
                       effects; Hall–Petch breakdown mechanism; perovskite
                       stability; ML materials-discovery reliability; predictive
                       structure–property models.
KNOWN ERRORS REQUIRING REVIEW: Part 3 subsections remain survey-depth
                       (~250–350 words each) — expansion may be warranted in a
                       dedicated Part-3 installment or errata pass. Part 4–5
                       delivered at ~7,500 words vs ~11,500 planned — compressed
                       scope; sections may warrant expansion if audit requires.
EXACT NEXT GENERATION TASK: Write PHYS-D28-Inst-04.md — Part 6 Theoretical
                       Frameworks and Models (§§6.1–6.10: crystal chemistry/
                       Pauling rules; phase-equilibria/CALPHAD framework;
                       solidification theory; defect/strengthening framework;
                       sintering theory; glass physics frameworks; polymer
                       physics frameworks; functional materials frameworks
                       (Landau, piezo, thermoelectric); HEA frameworks; materials
                       informatics frameworks). Per TOC allocation ~7,000 words.
                       Optionally: (a) expand Part 3 subsections to full depth;
                       (b) expand Part 4–5 if audit flags compression.
```

*End of Installment 03.*
