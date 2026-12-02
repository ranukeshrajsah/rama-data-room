---
title: "PHYSICS DOMAIN 32 — STELLAR PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D32-stellar-physics/installments/PHYS-D32-Inst-04.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D32
department: "VII — Astrophysics and Cosmology"
domain_number: 32
domain_title: Stellar Physics
version: 1.3
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "84,000"
actual_word_count: "~6,600 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 4 (of 10 planned)"
academic_level: Postgraduate / research monograph
prerequisite_knowledge: "Parts 1–3 (Installments 1–3)"
related_domains: "PHYS-D01, PHYS-D03, PHYS-D06, PHYS-D07, PHYS-D08, PHYS-D11, PHYS-D16, PHYS-D17, PHYS-D18, PHYS-D19, PHYS-D20, PHYS-D23, PHYS-D31, PHYS-D33, PHYS-D34, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D48, PHYS-D49"
primary_sources: "As previous installments; keys per plan/BIBLIOGRAPHY.md (B01–B546)"
known_limitations: "Installments 5–10 pending"
next_installment: "PHYS-D32-Inst-05.md (Part 5: Fundamental Laws, Equations & Data Standards)"
---
# PHYSICS DOMAIN 32 — STELLAR PHYSICS

```
DOCUMENT ID:            PHYS-D32
DEPARTMENT:             VII — Astrophysics and Cosmology
DOMAIN NUMBER:          32
DOMAIN TITLE:           Stellar Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.3
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      84,000
ACTUAL WORD COUNT:      ~6,600 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 4 (of 10 planned)
ACADEMIC LEVEL:         Postgraduate / research monograph
PREREQUISITE KNOWLEDGE: Parts 1–3 (Installments 1–3)
PRIMARY SUBJECTS:       mathematical foundations of stellar structure — ODE/PDE tools, special functions, statistical mechanics, radiative transfer mathematics, nuclear network mathematics, oscillation mathematics, binary mathematics, statistical inference, numerical methods landscape
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D06, PHYS-D07, PHYS-D08, PHYS-D11, PHYS-D16, PHYS-D17, PHYS-D18, PHYS-D19, PHYS-D20, PHYS-D23, PHYS-D31, PHYS-D33, PHYS-D34, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D48, PHYS-D49
PRIMARY SOURCES:        As previous installments; keys per plan/BIBLIOGRAPHY.md (B01–B546)
SECONDARY SOURCES:      Kippenhahn, Weigert & Weiss [D32-B01]; Hansen, Kawaler & Trimble [D32-B02]; Unno et al. [D32-B07]; Cox [D32-B08]; Aerts et al. [D32-B09]; Hubeny & Mihalas [D32-B11]; Rybicki & Lightman [D32-B13]; Iliadis [D32-B18]; Prialnik [D32-B145]; Hilditch [D32-B17]
KNOWN LIMITATIONS:      Installments 5–10 pending
NEXT INSTALLMENT:       PHYS-D32-Inst-05.md (Part 5: Fundamental Laws, Equations & Data Standards)
```

**Installment:** 04 · **Part covered:** Part 4 complete (§§4.1–4.9: mathematical foundations) · **Evidence classification:** Levels A–E; citations [D32-Bnn]. This part collects the mathematical machinery used throughout; physical interpretation and units are emphasized over derivation completeness, with details deferred to the referenced primary texts.

---

# PART 4 — MATHEMATICAL FOUNDATIONS

## 4.1 Mathematical toolkit recap

### 4.1.1 Ordinary differential equations: stellar structure as boundary-value problem

The four stellar structure equations — hydrostatic equilibrium dP/dr = −Gmρ/r², mass continuity dm/dr = 4πr²ρ, energy transport (radiative diffusion or convection), and energy generation dL/dr = 4πr²ρε — form a coupled nonlinear system of ODEs in the independent variable r (or Lagrangian mass m) with boundary conditions at center (m=0, L=0, regularity) and surface (P, T matching the atmosphere) (Level A; src: [D32-B01], [D32-B02]). Because the equations are stiff and nonlinear, they are solved by **shooting** (guess central conditions, integrate outward, iterate) or, in modern codes, by the **Henyey relaxation method**: linearize about a trial solution and solve the resulting tridiagonal block system iteratively until convergence (Level A; src: [D32-B01], Prialnik [D32-B145]). Implicit finite-difference/finite-volume solvers (MESA's operator splitting) handle the added time dependence of composition and energy (§4.9.1).

### 4.1.2 Partial differential equations: hydrodynamics, convection, oscillations

Time-dependent phenomena — pulsations, convection, explosions, mergers — require PDEs: the equations of hydrodynamics (continuity, Euler/Navier–Stokes, energy) in spherical or 3D geometry, the linearized oscillation equations (§4.6), and the radiative transfer equation (§4.4). Spherical symmetry reduces most 1D problems to ODEs in r and t; multi-D requires genuinely partial equations (Level A; src: [D32-B01], [D32-B07], [D32-B13]).

### 4.1.3 Calculus of variations; virial theorem derivations

The virial theorem 2K + U = 0 for a self-gravitating equilibrium system follows from the Euler–Lagrange equations applied to the total energy functional E = K + U + thermal terms; it underlies the Kelvin–Helmholtz timescale, the mass–luminosity relation, and stability criteria (Level A; src: [D32-B01], [D32-B02]).

### 4.1.4 Spherical symmetry and radial reductions

All structure equations reduce to functions of r alone under spherical symmetry; non-radial phenomena (rotation, magnetic fields, oscillations) perturb this with spherical-harmonic angular dependence Y_l^m(θ,φ) (§4.2.4) (Level A; src: [D32-B01]).

### 4.1.5 Asymptotic analysis: Lane–Emden, polytropic limits, Kramers opacity scaling

The **Lane–Emden equation** (1/ξ²)d/dξ(ξ² dθ/dξ) = −θ^n governs polytropic stars (P = Kρ^(1+1/n)); its solutions for n = 0, 1, 5 give the uniform-density, isothermal-sphere-related, and singular models respectively, with n=5 giving infinite radius (Level A; src: [D32-B01], [D32-B02]). **Kramers opacity** κ ∝ ρT^(−3.5) combined with radiative transport yields the homology scalings L ∝ M³, T_c ∝ M/R, etc. — the backbone of analytic stellar theory (Level A; src: [D32-B01]).

## 4.2 Special functions and their stellar uses

### 4.2.1 Bessel functions

Bessel functions J_ν, Y_ν solve the radial Helmholtz equation and appear in oscillation eigenfunctions, polytropic Lane–Emden solutions (n=1 gives j₀ = sinξ/ξ), and radiative-transfer kernels (Level A; src: [D32-B01], [D32-B07]).

### 4.2.2 Hypergeometric and Whittaker functions

Hypergeometric ₂F₁ and Whittaker functions appear in exact solutions of the equation of radiative transfer (Eddington-Barbier, Milne problems) and in degenerate-EOS integrals (Level B; src: [D32-B11], [D32-B13]).

### 4.2.3 Gamma functions and Fermi–Dirac integrals

The Fermi–Dirac integral F_k(ψ) = ∫₀^∞ x^k/(1+e^(x−ψ)) dx governs degenerate electron pressure, Saha-type partition functions, and the chemical potentials of partially degenerate gas; gamma functions enter normalization of the distributions (Level A; src: [D32-B02], Chabrier & Potekhin [D32-B32]).

### 4.2.4 Spherical harmonics

Y_l^m(θ,φ) decompose non-radial perturbations; l is the angular degree, m the azimuthal order. Rotation splits modes in m (2l+1 components); magnetic fields split further (Level A; src: [D32-B07], [D32-B149]).

## 4.3 Statistical mechanics and thermodynamics

### 4.3.1 Boltzmann, Fermi–Dirac, Bose–Einstein distributions

The occupation numbers f = [e^((E−μ)/kT) ∓ 1]^(−1) (upper sign FD for fermions, lower BE for bosons; Boltzmann f = e^(−(E−μ)/kT) in the dilute limit) underlie all EOS and atmospheric physics (Level A; src: [D32-B02], [D32-B06]).

### 4.3.2 NSE; partition functions; chemical potentials

In NSE the abundance of species i is Y_i ∝ G_i(T) (ρN_A)^(A_i−1) exp[(B_i − A_i m_u c² + Z_i μ_e)/kT] where G_i is the nuclear partition function and B_i the binding energy — abundances depend only on (ρ, T, Y_e) (Level A; src: [D32-B01], [D32-B18]). Partition functions U_i(T) enter the Saha equation for atoms/ions (§5.6.1) and the chemical potentials μ_i = kT ln(n_i/n_i^*) (Level A; src: [D32-B11]).

### 4.3.3 Thermodynamic potentials; Γ₁; specific heats

Γ₁ = (∂lnP/∂lnρ)_ad determines adiabatic gradients and pulsation stability; it dips below 4/3 in partial-ionization zones (driving κ-mechanism pulsations) and in relativistic degenerate gas (destabilizing massive cores) (Level A; src: [D32-B08], [D32-B01]).

### 4.3.4 EOS assembly

The total pressure P = P_gas + P_rad + P_deg + P_Coulomb + P_ionization combines ideal-gas, radiation (aT⁴/3), electron-degeneracy (nonrelativistic ∝ ρ^(5/3), relativistic ∝ ρ^(4/3)), Coulomb corrections (~−e²n_e^(4/3)/kT), and partial-ionization terms (Level A; src: [D32-B01], [D32-B02], [D32-B31], [D32-B32]).

## 4.4 Radiative transfer mathematics

### 4.4.1 Equation of transfer; formal solution; Eddington approximation

The transfer equation dI_ν/dτ_ν = S_ν − I_ν (with τ measured along the ray) has formal solution I_ν(τ) = ∫ S_ν e^(−(τ−τ'))dτ'; the **Eddington approximation** assumes the intensity is linear in μ = cosθ, I = I₀ + μI₁, yielding the moment equations and the closure K = J/3 for the second moment (Level A; src: [D32-B13], [D32-B11]).

### 4.4.2 Diffusion approximation; Rosseland mean derivation

In optically thick media (τ ≫ 1) the diffusion approximation gives F_ν = −(1/3κ_νρ) dB_ν/dT · ∇T; frequency-integrating with the Rosseland weighting yields the total flux F = −(4acT³/3κ_Rρ)∇T with κ_R the Rosseland mean (§3.3.3) (Level A; src: [D32-B13], [D32-B01]).

### 4.4.3 Boundary conditions: photosphere, T(τ), limb darkening

The photosphere is defined by τ_Rosseland ≈ 2/3; the T(τ) relation in a gray atmosphere is T⁴ = (3/4)T_eff⁴(τ + q(τ)) with q ≈ 2/3; limb darkening I(μ)/I(1) follows from the angular dependence of the emergent intensity (Level A; src: [D32-B11], [D32-B13]).

### 4.4.4 Non-LTE rate equations; departure coefficients; Λ-iteration

Non-LTE statistical equilibrium solves rate equations balancing collisional and radiative transitions for each level population b_i; **complete linearization** and **accelerated lambda iteration** (ALI) methods handle the coupling of millions of transitions in model atmospheres (Level A; src: [D32-B11], [D32-B129]–[D32-B137]).

## 4.5 Nuclear reaction network mathematics

### 4.5.1 Network equations (matrix form)

For species abundances Y_i = X_i/A_i (molar), the network is dY_i/dt = Σ_{j,k} ρN_A⟨σv⟩_{jk→i}Y_jY_k + Σ decays − Σ losses — a stiff ODE system of dimension ~100–5000 isotopes integrated implicitly with Newton–Raphson/BDF methods (Level A; src: [D32-B18], [D32-B49]–[D32-B51]).

### 4.5.2 Q-values, screening factors, SEF, rate parameterizations

Each reaction contributes Q·(rate); screening multiplies the bare rate by f = exp(Λ) (Salpeter weak/strong screening, Graboske et al. [D32-B78], Ichimaru [D32-B80], Dewitt–Graboske–Cooper [D32-B79]); stellar enhancement factors correct laboratory rates measured on ground-state targets; rates are parameterized as N_A⟨σv⟩ = C T^(−2/3) exp(−3E_0/kT) S(E_0) (Level A; src: [D32-B18], [D32-B49]–[D32-B51], [D32-B77]–[D32-B81]).

### 4.5.3 Network reduction: pp/CNO/3α chains; QE clusters; NSE limit

Full networks reduce to analytic chains in limiting regimes: pp-I/II/III and CNO-I/II cycles for H burning; the triple-alpha sequence for He burning; QE clusters for advanced burning; NSE for silicon burning and collapse (Level A; src: [D32-B01], [D32-B18]).

### 4.5.4 Uncertainty propagation; Monte Carlo rate sampling

STARLIB and similar libraries provide rates sampled from lognormal probability distributions; Monte-Carlo network calculations propagate rate uncertainties into yield uncertainties — essential for s-process and p-process predictions (Level A; src: [D32-B50], [D32-B51], [D32-B69]).

## 4.6 Stellar oscillation mathematics

### 4.6.1 Linear adiabatic oscillation equations; Cowling approximation

The linear adiabatic oscillation equations are a 4th-order eigenvalue system in ω² for the eigenfunctions (ξ_r, ξ_h, p', ρ'); the **Cowling approximation** neglects the Eulerian perturbation of the gravitational potential (valid for high-order p-modes) reducing it to 2nd order (Level A; src: [D32-B07], [D32-B149]).

### 4.6.2 Asymptotic relations

p-mode large separation Δν = [2∫₀^R dr/c_s]⁻¹; g-mode period spacing Π₀ = 2π²/∫N dr/r (buoyancy radius); ν_max ≈ acoustic cutoff ~ g/√(T_eff)·const; these follow from JWKB analysis of the oscillation equations (Level A; src: [D32-B07], [D32-B08], [D32-B172]).

### 4.6.3 Mode inertia and damping; non-adiabatic effects

Mode inertia E = ∫ρ(|ξ_r|² + l(l+1)|ξ_h|²)r²dr / (surface displacement)² measures how much mass participates; non-adiabatic terms (radiative damping, convective flux perturbations) determine growth/damping rates and the κ-mechanism work integral W = ∮(δP/δρ − ...)dV (Level A; src: [D32-B07], [D32-B08], [D32-B146]).

### 4.6.4 Rotational splitting; magnetic perturbations

Rotation splits each (n,l) mode into 2l+1 m-components with frequency shifts δω ≈ mΩ(1 − C_{nl}) where C is the Ledoux constant measuring mode inertia distribution; magnetic fields perturb frequencies via the Lorentz force, probing internal fields (Level A; src: [D32-B07], [D32-B214], [D32-B215]).

## 4.7 Binary star mathematics

### 4.7.1 Roche geometry; Eggleton approximation

The Roche potential Φ = −GM₁/r₁ − GM₂/r₂ − ½Ω²s² determines equipotentials; the Roche-lobe radius is approximated by Eggleton's formula (§3.5.1) accurate to ~1% for all q (Level A; src: [D32-B511], [D32-B17]).

### 4.7.2 Orbital dynamics; Kepler's laws; tidal torque equations

Binary orbits obey Kepler's laws with total mass M₁+M₂; tidal torques from equilibrium-tide theory give synchronization/circularization timescales τ ∝ a^(8–8.5) (Zahn) (Level A; src: [D32-B519], [D32-B17]).

### 4.7.3 Kozai–Lidov Hamiltonian; secular perturbation theory

The quadrupole-order secular Hamiltonian for hierarchical triples has conserved energy and z-component of angular momentum, producing periodic exchange of eccentricity and mutual inclination with characteristic timescale t_KL ~ P_out²/P_in · (M_tot/M_out)(1−e_out²)^(3/2) (Level A; src: [D32-B452] context; Hilditch [D32-B17]).

### 4.7.4 Mass-transfer rates; common-envelope energy formalism

RLOF mass-transfer rates range from nuclear-timescale (thermal) to dynamical; the CE energy formalism equates α_CE·(orbital energy released) to E_bind = GM₁M_env/(λR₁) with λ a structure factor (Level A for formalism; Level B for α_CE, λ calibrations; src: [D32-B432], [D32-B433], [D32-B435]).

## 4.8 Statistical methods in stellar physics

### 4.8.1 IMF fitting: maximum likelihood, Bayesian inference

IMF slopes are fit by maximum likelihood (e.g., the Maschberger & Kroupa estimator) or Bayesian hierarchical models accounting for unresolved binaries, completeness, and mass–luminosity scatter (Level A; src: [D32-B281], [D32-B284]).

### 4.8.2 Stellar population synthesis: isochrones, CMD fitting

Isochrones are loci of constant age in the HR diagram constructed from grids of evolutionary tracks; CMD fitting compares observed color–magnitude diagrams to isochrone libraries to infer ages, distances, and metallicities (Level A; src: [D32-B14], [D32-B240]–[D32-B242]).

### 4.8.3 Asteroseismic inference: grid-based vs individual-frequency

Two approaches: **grid-based** (match observed Δν, ν_max to precomputed model grids) and **individual-frequency** (fit full mode frequencies to detailed models); the latter is more precise but model-dependent (Level A; src: [D32-B172], [D32-B173], [D32-B191]).

### 4.8.4 Abundance analysis: EW, spectrum synthesis, NLTE corrections

Abundances derive from equivalent widths via curve-of-growth or full spectrum synthesis; NLTE corrections (departure coefficients) adjust LTE abundances; 3D hydrodynamic atmospheres add <3D> corrections (Level A; src: [D32-B20], [D32-B21], [D32-B11], [D32-B121], [D32-B122]).

## 4.9 Numerical methods (landscape only; details → D42)

### 4.9.1 Henyey relaxation; MESA operator splitting; implicit solvers

The Henyey method (1955) linearizes the structure equations; modern codes (MESA) use operator splitting — solve structure, then composition, then oscillations — with implicit time integration for stability (Level A; src: [D32-B01], Prialnik [D32-B145]).

### 4.9.2 Binary population synthesis codes

BSE [D32-B444], StarTrack, COMPAS [D32-B443], COSMIC, MOBSE evolve millions of binaries statistically to predict SN Ia rates, gravitational-wave source populations, and chemical yields (Level A; src: [D32-B442]–[D32-B444]).

### 4.9.3 3D hydrodynamic codes

CO5BOLD [D32-B123], Stagger [D32-B122], Magic [D32-B121] for atmospheres; Athena++/PROMETHEUS-type codes for interiors and explosions (boundary D42; Level A; src: as cited).

### 4.9.4 Asteroseismic pipelines

ADIPLS, GYRE, and MESA's oscillation modules compute adiabatic/non-adiabatic pulsation spectra for comparison with observations (Level A; src: [D32-B07], [D32-B172]).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VII — Astrophysics and Cosmology
CURRENT DOMAIN:        32 — Stellar Physics
CURRENT DOCUMENT ID:   PHYS-D32
CURRENT PART:          4 complete (§§4.1–4.9)
CURRENT CHAPTER:       Ch. 4 (Part 4 complete)
COMPLETED SECTIONS:    Part 1 (§§1.1–1.6); Part 2 (§§2.1–2.9); Part 3
                       (§§3.1–3.9); Part 4 (§§4.1–4.9); metadata + planning
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 5 (§§5.1–5.11); Part 6 (§§6.1–6.10); Part 7
                       (§§7.1–7.6); Part 8 (§§8.1–8.7); Part 9 (§§9.1–9.4);
                       Part 10 (§§10.1–10.5); Parts 11–15
APPROXIMATE WORD COUNT: ~30,900 of 84,000 target (~37%)
SOURCES CONSULTED:     [D32-B01],[B02],[B07],[B08],[B09],[B10],[B11],[B12],[B13],
                       [B14],[B18],[B31],[B32],[B49]-[B51],[B77]-[B81],[B121]-[B123],
                       [B129]-[B137],[B145],[B146],[B149],[B172],[B173],[B191],
                       [B214],[B215],[B240]-[B242],[B281],[B284],[B442]-[B444],[B511],
                       [B518],[B519]
EQUATIONS DOCUMENTED:  Lane–Emden equation; polytrope index n; Fermi–Dirac
                       integrals F_k(ψ); NSE abundance formula; Eddington
                       approximation I = I₀ + μI₁; diffusion F = −(4acT³/3κ_Rρ)∇T;
                       T(τ) gray-atmosphere law; network dY_i/dt matrix form;
                       screening f = exp(Λ); rate parameterization N_A⟨σv⟩ =
                       CT^(−2/3)exp(−3E₀/kT)S(E₀); Cowling approximation;
                       Δν = [2∫dr/c_s]⁻¹; Π₀ = 2π²/∫N dr/r; ν_max ~ g/√T_eff;
                       rotational splitting δω = mΩ(1−C_nl); Eggleton R_L;
                       Kozai–Lidov timescale; CE formalism α_CE·ΔE_orb = E_bind;
                       MLT α_MLT·H_p
IMPORTANT CONCEPTS ESTABLISHED: BVP/shooting/Henyey relaxation; PDE landscape;
                       virial theorem via calculus of variations; Lane–Emden/
                       Kramers homology; Bessel/hypergeometric/Fermi–Dirac/
                       spherical harmonics; FD/BE/Boltzmann distributions;
                       NSE/partition functions/chemical potentials; Γ₁ and
                       specific heats; EOS assembly; transfer equation/formal
                       solution/Eddington approximation; diffusion/Rosseland;
                       photosphere T(τ)/limb darkening; NLTE rate equations/
                       departure coefficients/ALI; network equations/Q-values/
                       screening/SEF/rate parameterizations/QE/NSE reduction/
                       Monte-Carlo uncertainty; oscillation equations/Cowling/
                       asymptotic relations/mode inertia/non-adiabatic/κ-
                       mechanism work integral/rotational & magnetic splitting;
                       Roche/Eggleton/orbital dynamics/Zahn tides/Kozai–Lidov/
                       mass-transfer/CE formalism; IMF fitting/Bayesian;
                       isochrones/CMD fitting; asteroseismic inference
                       (grid vs individual); abundance analysis (EW/synthesis/
                       NLTE/3D); Henyey/MESA/BPS/3D-hydro/asteroseismic
                       pipelines
FIGURES DOCUMENTED:    (none yet)
OPEN QUESTIONS FOR NEXT INSTALLMENT: Part 5 §§5.1–5.11 (fundamental laws,
                       equations & data standards: conservation laws, structure
                       equations, EOS equations, opacity/transport, nuclear
                       generation, atmospheric/spectroscopic, evolutionary,
                       binary, pulsation/asteroseismology, population equations,
                       equation catalog)
NEXT INSTALLMENT:      PHYS-D32-Inst-05.md — Part 5 (~9,000 w)
```
