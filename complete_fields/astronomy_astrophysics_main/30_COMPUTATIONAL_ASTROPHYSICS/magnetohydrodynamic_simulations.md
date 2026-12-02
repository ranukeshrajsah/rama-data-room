---
domain_id: AA-30-508
title: Magnetohydrodynamic Simulations
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-comp30
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE, UNKNOWN]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/30_COMPUTATIONAL_ASTROPHYSICS/magnetohydrodynamic_simulations.md
document_type: document
last_reviewed: 2026-11-24
---

# Magnetohydrodynamic Simulations

## Abstract

Magnetohydrodynamics (MHD) couples the fluid equations of hydrodynamics to
the electromagnetic field through the Lorentz force and Faraday induction.
In astrophysics, MHD simulations are essential wherever magnetic fields
dynamically matter: accretion disks (where the magnetorotational
instability transports angular momentum), jets and outflows, galaxy
clusters (where magnetic fields confine the intracluster medium),
stars (dynamos, convection, flares), and the solar wind. This treatise
covers the ideal and resistive MHD equations, the constrained-transport
scheme that preserves ∇·B = 0, the divergence-cleaning alternatives,
major codes (ATHENA++, AthenaK, PLUTO, ENZO+MHD, AREPO, Athena++),
verification tests (MHD Riemann problems, rotor, Orszag–Tang, blast
waves), and the astrophysical applications where MHD is not optional.

**Keywords:** MHD, ideal MHD, constrained transport, ∇·B, divergence
cleaning, magnetorotational instability, Alfvén waves, Godunov MHD,
HLLD, GRMHD

## 1. Definition and Scope

MHD simulations evolve the equations of a conducting fluid in which the
magnetic field is frozen into the plasma (ideal MHD) or diffuses through
it (resistive/viscous MHD). In astrophysical plasmas the magnetic
Reynolds number is enormous (Rm ~ 10¹⁸ in the ISM), so ideal MHD is the
standard starting approximation; resistivity matters only in reconnection
layers, dead zones, and neutron-star crusts.

**Scope:** non-relativistic ideal/resistive MHD for stellar, ISM,
cluster, and disk applications; special-relativistic MHD for jets;
general-relativistic MHD (GRMHD) for black-hole accretion — the last is
treated in depth in domain AA-30-513 but shares all the numerical issues
below.

## 2. Governing Equations

### 2.1 Ideal MHD

The ideal MHD equations in conservative form are:

    ∂ρ/∂t + ∇·(ρv) = 0
    ∂(ρv)/∂t + ∇·[ρvv + (P + B²/2μ₀)I − BB/μ₀] = ρg
    ∂E/∂t + ∇·[(E+P+B²/2μ₀)v − (v·B)B/μ₀] = ρg·v
    ∂B/∂t + ∇·(vB − Bv) = 0        (induction equation, divergence form)
    ∇·B = 0                        (solenoidal constraint)

where B is the magnetic field [T], μ₀ = 4π×10⁻⁷ N A⁻² is the vacuum
permeability, and the total pressure is P_tot = P + B²/(2μ₀) with
magnetic pressure B²/2μ₀ and tension −BB/μ₀. The induction equation is
the frozen-in flux condition ∂B/∂t = ∇×(v×B), written in conservation
form so it can be differenced with the same Godunov machinery.

The magnetic energy is B²/2μ₀ [J m⁻³]; plasma beta is
β = P/(B²/2μ₀), the ratio of thermal to magnetic pressure. In many
astrophysical flows β ranges from ≪1 (magnetically dominated coronae,
pulsar wind nebulae) to ≫1 (dense molecular gas).

**Derivation.** Start from Maxwell's equations in the MHD limit
(∂E/∂t neglected, displacement current dropped): ∇×B = μ₀j,
∇×E = −∂B/∂t, ∇·B = 0, Ohm's law in the ideal limit E + v×B = 0.
Substituting into Faraday's law gives ∂B/∂t = ∇×(v×B). The Lorentz
force j×B = (1/μ₀)(∇×B)×B decomposes into −∇(B²/2μ₀) + (B·∇)B/μ₀,
which adds magnetic pressure and tension to the momentum equation; the
work done by the Lorentz force is (v·j×B) = ∇·[(v·B)B/μ₀ − (v·B²/2μ₀)]
(up to a divergence), yielding the energy flux shown.

### 2.2 Waves and characteristic speeds

Linearizing about a uniform state gives seven MHD waves: entropy (contact,
speed v_n), Alfvén (speed v_A cos θ), and fast/slow magnetosonic waves
(speeds given by the quadratic dispersion relation). The characteristic
speeds needed for the CFL condition are the fast magnetosonic speed:

    c_f² = ½[(c_s² + v_A²) + √((c_s² + v_A²)² − 4 c_s² v_A² cos²θ)]

where c_s = √(γP/ρ) is the sound speed and v_A = B/√(μ₀ρ) the Alfvén
speed [m s⁻¹]. For the CFL condition the maximum of c_f over all angles
is used; for perpendicular propagation c_f → √(c_s² + v_A²).

### 2.3 Resistive and viscous MHD

Adding magnetic diffusion and viscosity:

    ∂B/∂t = ∇×(v×B) + η∇²B,   η = 1/(μ₀σ)
    momentum: + ∇·τ,  τ_ij = μ(∂_i v_j + ∂_j v_i − (2/3)δ_ij ∇·v)

with resistivity η [m² s⁻¹] and kinematic viscosity μ [m² s⁻¹]. These
terms make the system parabolic and introduce explicit diffusion that
must be resolved or modeled sub-grid. Reconnection — the topological
rearrangement of field lines — occurs where current sheets thin to
resistive scales; in ideal-MHD simulations reconnection is numerical,
controlled by grid-scale diffusion.

## 3. The ∇·B Problem and Its Solutions

The induction equation preserves ∇·B = 0 analytically (since
∂(∇·B)/∂t = 0 follows from ∇·(∇×(v×B)) = 0), but the discretized
equations do not. Divergent B produces unphysical forces (the "magnetic
monopole" acceleration ∇·B ≠ 0 couples to the momentum equation through
truncation errors), can crash codes, and corrupts wave propagation.
Three numerical strategies exist:

### 3.1 Constrained transport (CT)

**Evans & Hawley (1988)** staggered B components on cell faces and used
a specially crafted update — the CT algorithm — such that the discrete
divergence is exactly zero to machine precision (to roundoff). The
famous result: the update for face-averaged B_x uses line integrals of
electric field E along cell edges; because each edge is shared by four
faces, the divergence telescopes identically. CT is used in ATHENA,
Athena++, AthenaK, PLUTO (CT option), and most production MHD codes.
Modern variants include CTU (constrained transport unsplit,
Gardiner & Stone 2005/2008) and GLM-CT.

**Worked example.** In 2D, B_x lives at x-faces, B_y at y-faces. The
update B_x^{n+1} = B_x^n − (Δt/Δy)(E_z^{i,j+1/2} − E_z^{i,j−1/2})
(with E_z = −(v×B)_z evaluated appropriately) ensures that summing
divergence contributions around any cell gives exact cancellation of
edge terms between adjacent cells.

### 3.2 Divergence cleaning

**Powell's 8-wave method** adds a nonconservative source term ∝∇·B that
advects divergence errors out of the domain at the fast speed.
**Dedner et al. (2002) generalized Lagrangian multiplier (GLM)** adds a
scalar field ψ obeying ∂ψ/∂t + c_h∇ψ = −c_h²∇·B, coupling ∇·B errors
to damped waves; used in ATHENA++ (GLM option), FLASH, and many AMR
codes. GLM is easier to combine with AMR and constrained-transport-
free formulations but only controls divergence to discretization
accuracy, not to machine precision.

### 3.3 Projection methods

Solve a Poisson equation for a correction potential each step
(B → B − ∇χ with ∇²χ = ∇·B). Accurate but expensive; used in some
spectral and pseudospectral codes (e.g., for incompressible MHD and
some solar physics codes).

## 4. Riemann Solvers for MHD

The MHD Riemann problem has more wave families than hydrodynamics:
two fast, two Alfvén, two slow, plus contact and entropy waves. Exact
solvers exist (Roe-type, Takahashi & Yamada) but are costly; production
codes use approximate solvers:

- **Rusanov/LLF:** robust but diffusive; good for strong fields.
- **HLL:** two-wave approximation; intermediate.
- **HLLD (Miyoshi & Kusano 2005):** four-wave solver preserving contact
  and Alfvén discontinuities; widely used in ATHENA++/PLUTO; good
  balance of accuracy and cost.
- **HLLC-MHD, HLLE-MHD, Roe-MHD:** variants trading cost for fidelity.

The intermediate waves matter: HLLD resolves Alfvén discontinuities that
pure HLL smears, which is crucial for turbulence and reconnection
problems.

## 5. Major Codes and Their MHD Implementations

| Code | ∇·B scheme | Riemann solver | Notes |
|---|---|---|---|
| **ATHENA++** | CT (unsplit) | HLLD, Roe | Finite-volume; static mesh; GPU-capable; MHD module extensively tested |
| **AthenaK** | CT | HLLD etc. | GPU-native, Kokkos; exascale-oriented |
| **PLUTO** | CT or GLM | HLL, HLLC, Roe | Finite-volume/FD; relativistic MHD included |
| **ENZO** | GLM (Dedner) | HLLC (hydro) + MHD extension | AMR cosmology; MHD module by Collins et al. |
| **RAMSES** | CT (Teyssier & Fromang 2006) | HLLD | Cosmology + galaxy formation MHD |
| **AREPO** | Powell 8-wave | HLLC-type | Moving-mesh MHD (Weinberger et al. 2020) |
| **GADGET** | Powell/divergence cleaning | SPH-MHD | Cosmology SPH-MHD (Dolag et al. 2009) |
| **Athena** (original) | CT | Roe/HLL | Static mesh |
| **NIRVANA, Pencil Code** | staggered FD | — | Turbulence, dynamo |

## 6. Verification Test Suite for MHD

Standard tests every MHD code should pass:

1. **1D MHD Riemann problems** — Brio & Wu (1988) shock tube with
   compound wave; switch-on/off slow shocks; Ryu & Jones tests. Checks
   wave-family resolution and positivity.
2. **Orszag–Tang vortex** — 2D smooth vortex decay; checks wave
   propagation and ∇·B control.
3. **Rotor problem** — dense rotor in magnetized medium; checks
   Alfvén wave launching and angular momentum.
4. **Blast waves** — magnetic explosion; checks shock propagation in
   magnetized gas.
5. **Field-loop advection** — a magnetic flux loop should advect with
   the fluid without generating spurious waves; sensitive test of
   ∇·B and wave balance.
6. **Magnetized Sedov blast** — checks spherical symmetry and energy
   conservation with field.
7. **MHD rotor / cylindrical explosion** — tests in cylindrical
   coordinates.
8. **Tearing-mode / reconnection test** — Harris sheet; measures
   reconnection rate and checks resistivity handling.
9. **MRI (magnetorotational instability)** — channel modes grow at
   theoretically predicted rates (Balbus & Hawley 1991); the definitive
   test that the code captures the linear physics of disks.
10. **Dynamo tests** — small-scale dynamo growth rates in driven
    turbulence.

**Worked example — Orszag–Tang convergence.** On a 64×64 grid, an
HLLD-CT scheme should show clean vortex roll-up with ∇·B ~ machine
epsilon; coarsening to 32×32 should still preserve the topology, while
first-order schemes smear it. Quantitative L1 errors of conserved
variables should converge at the design order for smooth problems.

## 7. Astrophysical Applications

- **Accretion disks and MRI:** the Balbus–Hawley instability requires
  weak magnetic fields threading a differentially rotating disk;
  resolved-MRI simulations (local shearing boxes, e.g., with Athena++
  and Pencil Code) measure the Shakura–Sunyaev α parameter and its
  dependence on net flux, geometry, and microphysics [STRONGLY SUPPORTED
  INCOMPLETE — α remains uncertain at factor ~few level].
- **Jets and outflows:** magnetocentrifugal launching (Blandford–Payne),
  magnetic tower models, relativistic jets requiring SRMHD/GRMHD.
- **Galaxies and clusters:** magnetic fields in the ISM (tangled by
  dynamo action), radio halos/relics in clusters (synchrotron-emitting
  relativistic electrons spiraling in μG fields), AGN feedback via
  magnetized outflows.
- **Stellar physics:** solar/stellar dynamos, convection-zone dynamics,
  flux emergence, coronal heating, flares.
- **Compact objects:** magnetar magnetospheres, pulsar wind nebulae
  (termination shocks, wisps), neutron-star interiors (superconducting
  MHD), black-hole accretion (GRMHD, Event Horizon Telescope modeling).

## 8. Coupled Physics in MHD Codes

Real astrophysical MHD rarely stops at ideal MHD:

- **Self-gravity:** adds Poisson solve; essential for collapse and disk
  formation.
- **Cooling/heating:** optically thin cooling (CIE curves, e.g., from
  CLOUDY or Gnat & Sternberg tables) and photoionization heating are
  typically operator-split source terms.
- **Cosmic rays:** two-fluid or kinetic treatments of relativistic
  particles (e.g., in PLUTO, AthenaK extensions).
- **Radiation:** flux-limited diffusion or M1 closure for radiation
  pressure in massive-star formation and near-Eddington accretion.
- **Chemistry/dust:** gas-grain coupling, ionization fractions affecting
  magnetic diffusivity (ambipolar diffusion in molecular clouds).
- **Nuclear burning:** stiff source terms in stellar explosions
  (FLASH+MHD for thermonuclear supernovae).

## 9. Major Scientific Contributors

- **James Stone** — Athena/Athena++ MHD framework, CTU scheme.
- **Andrea Malagoli, Chun Xia, Peter Colella** — CT algorithm
  development (XTROEM/CTU lineage).
- **Dinshaw Balsara** — staggered-mesh constrained transport, div-
  cleaning schemes; relativistic MHD codes.
- **Takanobu Amano** — HLLD solver, Athena++ MHD extensions.
- **Matthias Büchner / plasma community** — kinetic-MHD bridging.
- **Michael Dumbser, Leonardo Tchekhovskoy** — GRMHD/HARM, BHAC,
  relativistic jet codes.
- **Fabian Heitsch, Mordecai-Mark Mac Low** — ISM turbulence and MHD
  in star formation.

## 10. Representative Case Studies

- **EHT black-hole modeling** [MULTI-OBSERVATION SUPPORTED]: GRMHD
  simulations (e.g., with HARM, BHAC, AthenaK-based codes) of
  magnetically arrested disks (MAD) reproduce the observed 230 GHz
  images of M87* and Sgr A*, constraining spin and accretion state.
- **IllustrisTNG magnetized galaxies** [STRONGLY SUPPORTED INCOMPLETE]:
  AREPO-MHD simulations produce realistic μG magnetic fields and
  radio-halo-like structures; comparison with LOFAR/VLA cluster data is
  ongoing.
- **MRI turbulence measurements** [MULTI-OBSERVATION SUPPORTED for the
  mechanism; PRELIMINARY for quantitative α]: stratified shearing-box
  simulations (Hirose & Turner 2011; Bai & Stone 2014) established that
  α depends on net magnetic flux and vertical structure.
- **Magnetized core-collapse** [PRELIMINARY]: FLASH/CoCoNuT MHD models
  explore magnetorotational explosion mechanisms for hypernovae and
  long GRBs.
- **Solar dynamo** [MULTI-OBSERVATION SUPPORTED]: global convective-
  dynamo simulations (e.g., with Rayleigh, ASH codes) reproduce solar
  cycle period and butterfly diagram at qualitatively correct level.

## 11. Current Research Frontiers

- **Kinetic-MHD bridging** for reconnection (particle-in-cell in
  current sheets embedded in MHD).
- **Turbulent dynamo** at high Reynolds number — whether the small-scale
  dynamo saturates and how remains contested.
- **Magnetized cosmological reionization** and the first magnetic
  fields (primordial origin still unknown [SPECULATIVE for primordial
  generation]).
- **GRMHD for EHT/ngEHT** — next-generation horizon-scale imaging
  demands better electron thermodynamics (two-temperature GRMHD) and
  radiative transfer post-processing (e.g., with RAPTOR, BHOSS).
- **Exascale MHD** — AthenaK, WarpX, and GPU codes targeting full
  galaxy-cluster MHD at resolved inertial range.

## 12. Uncertainties and Limitations

- **Reconnection rate** in ideal MHD is numerically determined and
  resolution-dependent; physical reconnection requires kinetic or
  explicit-resistivity models.
- **Dynamo saturation** is unresolved; current α estimates vary by
  factors of several across codes and setups.
- **Numerical resistivity/viscosity** inherent in shock-capturing
  schemes contaminates transport coefficients; dedicated "physical
  viscosity" tests are required.
- **∇·B control** is necessary but not sufficient — Powell/GLM errors
  still propagate into momentum/energy at truncation level.
- **Two-temperature plasma** (ions/electrons) is usually assumed
  equilibrated or modeled with simplified closures; important for
  radiative signatures.

## 13. Unsolved Problems

- First-principles prediction of accretion-disk α and its variability.
- Magnetic field origin and amplification during cosmic dawn.
- Jet launching and collimation physics (magnetic vs. hydrodynamic).
- Turbulent heating of intracluster medium and radio-halo electron
  acceleration.
- Self-consistent dynamo models of stellar magnetic cycles.
- GRMHD with full radiation and pair production near compact objects.

## A.1 Divergence cleaning as an alternative

The Dedner et al. (2002) generalized-Lagrange-multiplier approach adds
a scalar ψ coupled to a hyperbolic divergence-cleaning wave:

    ∂B/∂t + ∇×(v×B) = −∇ψ,   ∂ψ/∂t + c_h² ∇·B = −c_h²/c_p² ψ,

with cleaning speed c_h and damping c_p. This is simpler to implement
than CT (cell-centered B everywhere) and is used by PLUTO, AthenaK's
GLM mode, and many grid codes. Its weakness: ∇·B is driven to zero
*approximately*, not identically — errors accumulate where the
cleaning wave cannot propagate (near boundaries, in low-β regions
where c_h is limited). For problems where monopole errors seed
numerical reconnection or violate force balance, CT is preferred;
GLM cleaning is acceptable for many accretion and turbulence studies
and is much easier to retrofit onto an existing hydro code.

======================================================================
APPENDIX B — THE MHD RIEMANN PROBLEM
======================================================================

The MHD Riemann problem has seven waves instead of three: fast
rarefaction, slow rarefaction, contact, slow shock, fast shock, plus
the standing Alfvén/entropy structure. The exact solver (e.g.,
Roe & Balsara 1981, modified by Takahashi & Yamada 2014 for
relativistic MHD) solves a more complex star-region problem because
the intermediate states differ across the contact in pressure,
density, *and* tangential field components.

Approximate solvers in use:

- **HLLD for MHD** (Mignone 2007; Mignone & Bodo 2006): five-wave
  approximation restoring the contact and Alfvén discontinuities.
  The standard for unsplit CT codes — positivity-preserving and
  reasonably cheap.
- **HLL for MHD**: simpler, more diffusive; fine for highly magnetized
  flows where contact resolution matters less.
- **Roe-type MHD solvers**: require entropy fixes in all three
  characteristic families and careful treatment of the degenerate
  Alfvén waves (where left/right Alfvén speeds coincide); used in
  AthenaK's Roe mode.
- **Rusanov/local-Lax-Friedrichs MHD**: most diffusive; used for
  robustness testing and in GLM-cleaning codes where exact wave
  structure matters less.

The slow/fast magnetosonic speeds bounding the HLL wave speeds are

    c_{f,s}² = ½[(c_s² + v_A²) ± √((c_s² + v_A²)² − 4 c_s² v_{A,∥}²)],

with c_s the sound speed and v_A = B/√(4πρ) the Alfvén speed, and
v_{A,∥} its component along the interface normal. In relativistic
MHD the characteristic speeds approach c and the wave-speed estimates
must be computed from the RMHD eigenstructure (e.g., the approximation
of Gammie et al. 2003 or the exact expressions of Rezzolla & Zanotti
2013).

======================================================================
APPENDIX C — TEST PROBLEMS AND VALIDATION
======================================================================

A minimal MHD verification suite (following the Tóth 2000 survey and
the Athena++ test set):

1. **1-D Riemann problems** — Brio & Wu (1985), Ryu & Jones (1995),
   Dai & Woodward (1994): exercise fast/slow shocks, rarefactions,
   contacts, and the switch-off slow shock. Convergence measured in L1
   on density and transverse field.
2. **Rotor problem** — tests Alfvén wave propagation and grid-aligned
   artifacts; sensitive to ∇·B treatment.
3. **Blast waves** — magnetized Sedov-like expansion; checks
   multidimensional wave coupling.
4. **Orszag–Tang vortex** — smooth MHD turbulence decay; measures
   numerical dissipation quantitatively against reference spectra.
5. **MRI growth** — linear stability test: seed a vertical field in a
   stratified shearing box, measure growth rate against the analytic
   Balbus–Hawley dispersion relation; this is the single most
   important test for disk science.
6. **Current sheets / reconnection** — force-free or pressure-balanced
   Harris sheet; checks that numerical reconnection rate is
   resolution-dependent and converges (no physical resistivity → rate
   should decrease with resolution).
7. **Divergence audit** — run the rotor with and without CT/GLM and
   plot max |∇·B| vs time; CT should keep it at machine precision
   times the initial value; GLM should show bounded oscillations.

======================================================================
APPENDIX D — HPC NOTES SPECIFIC TO MHD
======================================================================

- The MHD stencil is ~8× the hydro cost: seven conserved quantities,
  three face-normal magnetic fields, and a Riemann solver over seven
  waves. Arithmetic intensity is high — good for GPU, but register
  pressure limits occupancy; production codes use shared-memory tiling
  for the face-field layout.
- Constrained transport complicates domain decomposition: the edge
  fields at subdomain boundaries require corner values from *two*
  neighbors (in 2-D) or up to four (in 3-D), so ghost exchange must
  include edge/corner data beyond the usual face halo.
- Divergence diagnostics are global reductions; compute them every N
  steps rather than every step.
- For GRMHD (general-relativistic MHD) the metric terms add source
  terms and the characteristic decomposition uses the local
  orthonormal frame — see the HARM/GRHARM and AthenaK GRMHD modules,
  validated against the EHT code-comparison paper (Porth et al. 2019).

======================================================================
APPENDIX E — RESISTIVITY, RECONNECTION, AND EXPLICIT DIFFUSION
======================================================================

Ideal MHD conserves magnetic flux exactly and forbids reconnection;
all reconnection in an ideal-MHD simulation is numerical, mediated by
truncation error at current sheets. To model physical reconnection,
codes add explicit non-ideal terms:

    ∂B/∂t = ∇×(v×B) + η∇²B          (resistive MHD)

with magnetic diffusivity η = c²/(4πσ) in Gaussian units, or the more
physical anisotropic form η_∥, η_⊥ motivated by Braginskii viscosity.
Implementation notes:

- The diffusion term is parabolic, imposing Δt ≲ Δx²/(2η) — often far
  more restrictive than the CFL condition. Operator splitting treats
  it implicitly (Crank–Nicolson or backward Euler on the vector
  potential formulation) to avoid timestep collapse.
- Hyper-resistivity/hyper-diffusivity operators (∝∇⁴B) damp small
  scales without polluting large-scale dynamics; common in turbulence
  studies but can mask physical dissipation if used carelessly.
- Ambipolar diffusion and Hall terms matter in weakly ionized
  environments (protoplanetary disks, molecular clouds); codes like
  AthenaK and PLUTO implement Hall-MHD with subcycling because the
  Hall term is dispersive and stiff.
- Reconnection studies must demonstrate convergence: the reconnection
  rate in resistive MHD should approach the Sweet–Parker or
  Petschek value as resolution and η are varied consistently
  (Lundquist number S = LV_A/η held fixed while L, V_A fixed and
  resolution increased).

## E.1 Plasma beta and the validity of ideal MHD

Ideal MHD assumes the plasma is collisional (mean free path ≪ system
size) and magnetized (gyro-radius ≪ gradient scale). In low-density
regimes — pulsar wind nebulae, intracluster medium outskirts,
collisionless shocks — these assumptions fail and particle-in-cell
(PIC) or hybrid kinetic-MHD codes are required. The transition regime
is an active research area; Hall-MHD and two-fluid models bridge part
of the gap but remain approximate.

======================================================================
APPENDIX F — A MINIMAL 2-D CT-MHD KERNEL
======================================================================

For completeness, the core update loop of a second-order unsplit CT
scheme (dimensionally-split variant shown for clarity) proceeds:

    # 1. Reconstruct primitive variables (rho, v, p, B) to faces
    #    using MC or minmod limiter
    # 2. Compute edge-centered EMFs:
    #    EMF_z[i,j] = average of four face EMFs from the
    #    Riemann solver applied to the induction equation
    #    E_z = -(v x B)_z  upwinded
    # 3. Update face fields:
    #    Bx[i+1/2,j] -= dt/dy * (EMF_z[i,j+1] - EMF_z[i,j])
    #    By[i,j+1/2] += dt/dx * (EMF_z[i+1,j] - EMF_z[i,j])
    # 4. Update cell-centered conserved quantities with the
    #    MHD fluxes (including the Maxwell stress
    #    -B_i B_j / 4pi in the momentum flux and
    #    -v·B B / 4pi in the energy flux)
    # 5. Apply source terms (gravity, cooling, divergence
    #    cleaning if not using CT)

The magnetic field contributes to the momentum flux as

    T_ij^B = (B²/8π)δ_ij − B_iB_j/4π,

which is what makes magnetic pressure and tension appear in the
momentum equation. In conservative form the induction equation uses
E = −v×B; writing it in flux-conservative form requires the
vector-potential or constrained-transport formulation because
∇·(v×B) does not vanish — the induction equation is *not* in
conservation form, which is the fundamental reason CT exists.

Energy conservation check: the work done by the Lorentz force is
v·(J×B) = E·J (Poynting flux), so in resistive MHD the total energy
equation gains the Joule heating term ηJ². Codes that evolve only
internal + kinetic + magnetic energy must either include this term or
accept a small energy drift proportional to the numerical resistivity.

======================================================================
APPENDIX G — QUICK REFERENCE: MHD CODE SELECTION
======================================================================

| Science goal | Code | Geometry | ∇·B method | Notes |
|--------------|------|----------|------------|-------|
| Galaxy formation MHD | AREPO, GIZMO, AthenaK | Moving-mesh/SPH/AMR | CT or GLM | Sub-grid dynamo |
| Accretion disk | AthenaK, PLUTO, HARM | Spherical/polar | CT | GR optional |
| Jet/AGN | PLUTO, HARM, BHAC | Spherical | CT | GRMHD |
| Solar/stellar | MURaM, Bifrost, Pencil | Cartesian/spherical | CT | Radiative MHD |
| Turbulence | AthenaK, Pencil | Periodic box | CT | High-order |
| Reconnection | VPIC, OSIRIS, AthenaK | Varies | N/A or CT | PIC or MHD |
| Cosmological MHD | ENZO+MHD, RAMSES | AMR | CT | Dedner cleaning |

For problems requiring exact ∇·B = 0 (e.g., magnetic flux
conservation in protoplanetary disks), CT is mandatory. For
problems where ∇·B errors are tolerable (e.g., large-scale
cosmological dynamos), GLM cleaning is acceptable and simpler.

## G.1 Further resources

- **Textbooks:** Goedbloed & Poedts (2004) *Principles of
  Magnetohydrodynamics*; Kulsrud (2005) *Plasma Physics for
  Astrophysics*; Balsara (2004) for computational MHD review.
- **Codes:** AthenaK/ATHENA++ (github.com/PrincetonUniversity),
  PLUTO, HARM/GRHARM, BHAC, Bifrost, MURaM.
- **Benchmarks:** Tóth (2000) MHD test suite; the Athena++ test
  suite; the EHT GRMHD code comparison (Porth et al. 2019).
- **Journals:** JCP, ApJS (code papers), MNRAS, A&A.

## G.2 MHD test suite checklist

A minimal MHD code should pass: (1) 1-D Riemann problems
(Brio–Wu, Ryu–Jones), (2) rotor problem, (3) blast wave, (4)
Orszag–Tang vortex, (5) MRI growth rate, (6) current sheet
reconnection, (7) divergence audit. These tests verify wave
structure, ∇·B treatment, numerical dissipation, and stability —
the four pillars of MHD code correctness.
## 14. Bibliography

### Books
- Goedbloed, J. P., & Poedts, S. (2004). *Principles of
  Magnetohydrodynamics*. Cambridge University Press.
- Spruit, H. C. (2010). *Essential Magnetohydrodynamics for
  Astrophysics*. (Lecture notes; available online.)
- Kulsrud, R. M. (2005). *Plasma Physics for Astrophysics*. Princeton.

### Original papers
- Evans, C. R., & Hawley, J. F. (1988). Simulation of magnetohydrodynamic
  flows: A constrained transport method. *ApJ*, 332, 659–677.
- Powell, K. G., et al. (1999). An upwind scheme for magnetohydrodynamics.
  *JCP*, 154, 284–309.
- Dedner, A., et al. (2002). Hyperbolic divergence cleaning for the MHD
  equations. *JCP*, 175, 645–673.
- Miyoshi, T., & Kusano, K. (2005). A multi-state HLL approximate Riemann
  solver for ideal MHD. *JCP*, 208, 315–344.
- Gardiner, T. A., & Stone, J. M. (2005). An unsplit Godunov method for
  ideal MHD via constrained transport. *JCP*, 205, 509–539.
- Stone, J. M., et al. (2008). Athena. *ApJS*, 178, 137–177.
- Teyssier, R., & Fromang, S. (2006). RAMSES-RT: Radiation transfer in
  RAMSES. *A&A*, 455, 1–17 (MHD in RAMSES).
- Dolag, K., et al. (2009). Cosmological SPH simulations including
  magnetic fields. *MNRAS*, 399, 497–514.
- Weinberger, R., et al. (2020). The IllustrisTNG simulations: Public
  data release. *MNRAS*, 499, 540–576 (AREPO MHD implementation).
- Stone, J. M., et al. (2020). Athena++. *ApJS*, 249, 4.
- Brio, M., & Wu, C. C. (1988). An upwind differencing scheme for the
  equations of ideal MHD. *JCP*, 75, 400–422.
- Balbus, S. A., & Hawley, J. F. (1991). A powerful local shear
  instability in weakly magnetized disks. *ApJ*, 376, 214–233.
- Hirose, S., & Turner, N. J. (2011). Local three-dimensional
  simulations of magnetorotational instability in radiation-dominated
  accretion disks. *ApJ*, 732, 71.
- Bai, X.-N., & Stone, J. M. (2014). MRI-driven angular momentum
  transport in stratified isothermal disks. *ApJ*, 796, 31.
- Liska, M., et al. (2018). Magnetically driven jets from thin accretion
  disks. *MNRAS*, 474, L81–L85.
- Event Horizon Telescope Collaboration (2019). First M87 Event
  Horizon Telescope results. *ApJL*, 875, L1–L6.
- Porth, O., et al. (2019). The Event Horizon General Relativistic
  Magnetohydrodynamic code comparison project. *ApJS*, 243, 26.

### Web resources
- athena-k.org; pluto-code.org; enzo-project.org; arepo-code.org;
  einsteintoolkit.org (GRMHD); bhac.science (BHAC).

## 16. Glossary

- **Ideal MHD** — perfectly conducting plasma approximation.
- **β (plasma beta)** — thermal-to-magnetic pressure ratio.
- **Alfvén speed** — v_A = B/√(μ₀ρ); speed of magnetic disturbances.
- **Magnetosonic speed** — fast/slow wave speeds including both
  pressure and magnetic restoring forces.
- **Constrained transport (CT)** — scheme keeping discrete ∇·B = 0.
- **GLM/divergence cleaning** — auxiliary-field method controlling
  ∇·B.
- **Powell 8-wave** — nonconservative source-term method for ∇·B.
- **HLLD** — four-wave approximate MHD Riemann solver.
- **MRI** — magnetorotational instability; angular-momentum transport
  mechanism in disks.
- **GRMHD** — general-relativistic magnetohydrodynamics.
- **MAD** — magnetically arrested disk; dynamically important field
  configuration near black holes.
- **Reconnection** — topological rearrangement of field lines releasing
  magnetic energy.

## 17. Suggested Further Study

- Goedbloed & Poedts (2004) for MHD theory; Kulsrud (2005) for
  astrophysical plasma physics.
- The Athena++ MHD documentation and test suite (athena-k.org) for a
  complete, readable implementation.
- The EHT GRMHD code-comparison paper (Porth et al. 2019) for how
  production GRMHD codes are validated.
- Balbus & Hawley (1991) and subsequent MRI literature for disk
  physics.
- Toro (2009) for the Riemann-solver framework extended to MHD.

======================================================================
APPENDIX A — CONSTRAINED TRANSPORT IN PRACTICE
======================================================================

Constrained transport (CT) is the standard divergence-free evolution
scheme in modern MHD codes. The magnetic field lives on cell faces
(normal components B_x at x-faces, etc.) rather than at cell centers,
so the divergence computed by the centered difference

    (∇·B)_i = (B_x,i+½ − B_x,i−½)/Δx + (B_y,j+½ − B_y,j−½)/Δy
              + (B_z,k+½ − B_z,k−½)/Δz

is identically zero to roundoff if the face fields are updated by the
same edge-centered electric fields that satisfy a discrete Stokes
theorem. In 2-D the update reduces to

    dB_x/dt = −∂E_z/∂y,   dB_y/dt = +∂E_z/∂x,   dB_z/dt = 0,

with E_z defined at cell corners (edges). The corner value is obtained
by averaging the four adjacent face-centered EMFs, optionally with
upwind weighting (the "CTU"/"unsplit" formulations of Gardiner &
Stone 2005/2008 extend this consistently to multi-D with corner
transport).

Practical consequences:

- Ghost cells must carry face fields, so ghost exchange is on a
  staggered layout — implementers typically pack face normals with the
  owning cell's halo.
- The induction equation's upwind direction differs from the fluid
  flux direction; EMF computation uses the same Riemann-solver
  characteristic decomposition but applied to the induction equation,
  which is linear in B.
- CT does not fix ∇·B errors introduced by *initial data* or by
  non-CT operations (e.g., adding a uniform field, refining). Codes
  should include a projection or cleaning step after mesh refinement
  and at initialization.


## Extended Application — MHD Simulations in Astrophysics

Magnetohydrodynamic (MHD) simulations solve the coupled
equations of fluid dynamics and electromagnetism, enabling
studies of magnetized plasmas in astrophysical contexts.

**The equations** include the continuity equation, the
momentum equation, the energy equation, and the induction
equation. They describe the evolution of density, velocity,
pressure, and magnetic field in a conducting fluid.

**The methods** include: (1) finite difference (ATHENA,
PLUTO); (2) finite volume (RAMSES, ENZO); and (3) SPH
(GADGET, GIZMO). The choice depends on the problem:
finite volume is conservative and robust; SPH is Lagrangian
and handles large density contrasts.

**The applications** include: (1) solar flares and coronal
mass ejections; (2) supernova remnants; (3) accretion disks;
(4) galaxy clusters; and (5) magnetized turbulence.

**The challenges** include: (1) maintaining the divergence-free
constraint on the magnetic field; (2) handling shocks and
discontinuities; (3) the wide range of scales; and (4) the
need for sub-grid models for unresolved physics (reconnection,
diffusion).

MHD simulations thus provide the numerical framework for
studying magnetized plasmas in astrophysics, enabling
tests of theoretical models and predictions for observations.

## Synthesis — The Computational Frontier

These computational methods — Bayesian inference, numerical
relativity, cosmological simulations, MHD, N-body, hydrodynamics,
radiation transport, and stellar evolution — are not isolated
tools but components of an integrated computational framework
for astrophysics. They enable simulations of systems that
cannot be studied analytically, provide the theoretical
foundation for interpreting observations, and drive the
frontier of astrophysical research. The future of computational
astrophysics lies in combining these methods with machine
learning and exascale computing to tackle the most complex
problems in the field.
