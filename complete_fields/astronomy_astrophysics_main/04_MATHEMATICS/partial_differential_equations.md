---
domain_id: AA-04-039
title: Partial Differential Equations in Astronomy
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: math-dept-agent
keywords: [PDEs, partial differential equations, wave equation, heat equation, Poisson equation, Navier-Stokes, radiative transfer, hydrodynamics, cosmology]
evidence_labels: [THEORETICALLY DERIVED, EXPERIMENTALLY ESTABLISHED, MULTI-OBSERVATION SUPPORTED, DIRECTLY OBSERVED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/04_MATHEMATICS/partial_differential_equations.md
document_type: document
last_reviewed: 2026-11-24
---

# Partial Differential Equations in Astronomy

## Abstract

Partial differential equations (PDEs) govern fields and
continuous media — and astronomy is a science of fields:
gravitational potentials, radiation fields, plasma flows,
magnetic fields, and the geometry of spacetime itself. The
canonical PDEs — Laplace/Poisson (elliptic), wave (hyperbolic),
heat/diffusion (parabolic) — and their generalizations
(Navier–Stokes, radiative transfer, Einstein field equations,
Boltzmann equation) describe stellar interiors, interstellar
media, accretion flows, galaxy formation, and cosmological
perturbations. This treatise develops PDE theory and its
astronomical applications.

## 1. Definition and Scope

A PDE relates a function of several variables and its partial
derivatives:

$$F\left(x_1,\dots,x_n, u, \frac{\partial u}{\partial x_1},
\dots, \frac{\partial^2 u}{\partial x_1\partial x_2},\dots\right) = 0.$$

Classification by order and type (for second-order linear PDEs
in two variables):

- **Elliptic**: $A u_{xx} + 2B u_{xy} + C u_{yy} = f$ with
  $B^2 - AC < 0$ — steady-state problems (Laplace, Poisson).
- **Parabolic**: $B^2 - AC = 0$ — diffusion (heat equation).
- **Hyperbolic**: $B^2 - AC > 0$ — wave propagation (wave
  equation).

Astronomical PDEs include: Poisson's equation (gravity),
wave equation (acoustic waves, GWs), heat equation (thermal
diffusion), Navier–Stokes (fluid dynamics), radiative transfer
equation (integro-differential), Boltzmann equation (kinetic
theory), magnetohydrodynamics (MHD), and Einstein field
equations (gravity as geometry).

## 2. Historical Origins

PDEs emerged from physics: the wave equation (d'Alembert 1746,
Euler 1748) for vibrating strings; Laplace's equation (1782)
for gravitational potential; Fourier's heat equation (1822) —
Fourier's *Théorie Analytique de la Chaleur* introduced Fourier
series and transformed heat conduction into PDEs; Navier–Stokes
equations (1822–1845) for viscous fluids; Maxwell's equations
(1865) for electromagnetism; Boltzmann's equation (1872) for
kinetic theory; Einstein's field equations (1915) for gravity.

Astronomy's role: Laplace used Poisson's equation for planetary
perturbations; Fourier analysis was developed partly for heat
but immediately applied to periodic astronomical phenomena;
stellar structure required solving PDEs; radiative transfer
(Rosseland, Eddington, Chandrasekhar) developed the integro-
differential equations of stellar atmospheres; and modern
cosmology is built on perturbation theory of the Einstein
field equations.

## 3. Development of Understanding

- **d'Alembert/Euler**: wave equation.
- **Laplace/Poisson**: potential theory.
- **Fourier**: heat equation, Fourier series.
- **Navier/Stokes**: fluid dynamics.
- **Maxwell**: electromagnetism.
- **Boltzmann**: kinetic theory.
- **Einstein**: field equations (1915).
- **20th century**: Sobolev spaces, weak solutions (Leray
  1934 for Navier–Stokes), numerical PDEs (finite difference,
  finite element, spectral methods).
- **Modern**: computational fluid dynamics, GRMHD simulations,
  physics-informed neural networks.

## 4. Fundamental Mathematical Concepts

### 4.1 Elliptic equations: Laplace and Poisson

Laplace's equation: $\nabla^2\phi = 0$. Poisson's equation:
$\nabla^2\phi = 4\pi G\rho$ (gravity) or $\nabla^2\phi =
-\rho/\epsilon_0$ (electrostatics).

Properties: solutions are smooth (analytic) in the interior;
maximum principle (no interior maxima/minima for harmonic
functions); uniqueness given boundary conditions; Green's
function gives the solution as an integral over sources.

**Green's function for Poisson in 3D**: $G(\mathbf{r},
\mathbf{r}') = -1/(4\pi|\mathbf{r}-\mathbf{r}'|)$, so

$$\phi(\mathbf{r}) = \int G(\mathbf{r},\mathbf{r}')\rho(\mathbf{r}')
d^3r' = -\int \frac{\rho(\mathbf{r}')}{|\mathbf{r}-\mathbf{r}'|}
d^3r',$$

recovering Newton's potential integral.

### 4.2 Hyperbolic equations: wave equation

$$\frac{\partial^2 u}{\partial t^2} = c^2\nabla^2 u.$$

Solutions propagate at speed $c$; characteristics are light
cones; d'Alembert's solution in 1D: $u(x,t) = f(x-ct) +
g(x+ct)$ for arbitrary $f,g$. In 3D, spherical waves
$u = f(r\pm ct)/r$ (for outgoing waves).

**Astronomical applications**: acoustic waves in stellar
interiors (helioseismology), sound waves in the early
universe (BAO), gravitational waves (linearized Einstein
equations), and electromagnetic waves.

### 4.3 Parabolic equations: heat/diffusion

$$\frac{\partial u}{\partial t} = \kappa\nabla^2 u,$$

where $\kappa$ is diffusivity. Solutions smooth out
instantly; infinite propagation speed (unphysical but
mathematically convenient); fundamental solution is the
Gaussian heat kernel.

**Astronomical applications**: thermal diffusion in stars,
neutron star cooling, heat conduction in planetary interiors,
diffusion of cosmic rays, turbulent mixing.

### 4.4 Navier–Stokes equations

$$\rho\left(\frac{\partial\mathbf{v}}{\partial t} +
(\mathbf{v}\cdot\nabla)\mathbf{v}\right) = -\nabla P +
\mu\nabla^2\mathbf{v} + \mathbf{f},$$

with continuity $\partial\rho/\partial t + \nabla\cdot(\rho
\mathbf{v}) = 0$. Nonlinear (advection term $(\mathbf{v}\cdot
\nabla)\mathbf{v}$) — the source of turbulence. Global
regularity is unproven (Millennium Prize problem).

**Astronomical applications**: stellar convection, accretion
disk flows, galaxy formation, supernova explosions, solar wind,
interstellar medium dynamics.

### 4.5 Radiative transfer equation

For specific intensity $I_\nu$ along a ray:

$$\frac{dI_\nu}{ds} = -\kappa_\nu\rho I_\nu + j_\nu,$$

where $\kappa_\nu$ is absorption coefficient, $j_\nu$ emission
coefficient. This is a linear integro-differential equation
when scattering is included (source function depends on
integral of $I_\nu$ over angles). Formal solution:

$$I_\nu(\tau_\nu) = \int_0^{\tau_\nu} S_\nu(\tau'_\nu)
e^{-(\tau_\nu-\tau'_\nu)}d\tau'_\nu + I_\nu(0)e^{-\tau_\nu},$$

where $\tau_\nu = \int\kappa_\nu\rho\,ds$ is optical depth.

### 4.6 Boltzmann equation

For the distribution function $f(\mathbf{x},\mathbf{v},t)$:

$$\frac{\partial f}{\partial t} + \mathbf{v}\cdot\nabla_x f
+ \mathbf{a}\cdot\nabla_v f = C[f,f],$$

where $C[f,f]$ is the collision operator. This is the
d Fundamental equation of kinetic theory — connects
microscopic particle dynamics to macroscopic fluid equations.

### 4.7 Einstein field equations

$G_{\mu\nu} = 8\pi G T_{\mu\nu}/c^4$ — 10 coupled nonlinear
PDEs for the metric. In perturbation theory, they linearize
to wave equations for metric perturbations — gravitational
waves.

## 5. Mathematical Mechanisms

### 5.1 Separation of variables

For linear PDEs with separable coefficients, assume
$u = X(x)Y(y)Z(z)T(t)$ — reduces PDE to ODEs. Works for:

- Wave equation in spherical/cylindrical coordinates →
  spherical/cylindrical harmonics.
- Heat equation → Fourier modes.
- Poisson equation in spherical symmetry → 1D ODE.

### 5.2 Green's functions

For linear PDEs $Lu = f$, the Green's function $G$ satisfies
$LG = \delta(\mathbf{x}-\mathbf{x}')$, and the solution is

$$u(\mathbf{x}) = \int G(\mathbf{x},\mathbf{x}')f(\mathbf{x}')
d^n x'.$$

This converts PDEs to integrals — powerful for Poisson's
equation (gravitational potential), wave equation (propagators),
and heat equation (heat kernel).

### 5.3 Characteristics

For hyperbolic PDEs, characteristics are curves along which
information propagates. In relativity, light cones are
characteristics of the wave equation — causal structure of
spacetime.

### 5.4 Maximum principle

For elliptic equations, solutions achieve extrema on the
boundary — no interior maxima/minima. This is why gravitational
potentials are smooth and why equilibrium configurations are
stable.

### 5.5 Conservation laws

Many PDEs have conservation laws (mass, energy, momentum) —
integral constraints that solutions must satisfy. In fluid
dynamics, these come from the continuity and Euler equations.

## 6. Governing Equations and Worked Examples

### 6.1 Poisson's equation for gravity

$$\nabla^2\Phi = 4\pi G\rho.$$

In spherical symmetry:

$$\frac{1}{r^2}\frac{d}{dr}\left(r^2\frac{d\Phi}{dr}\right)
= 4\pi G\rho(r).$$

Solution (with boundary condition $\Phi \to 0$ at infinity):

$$\Phi(r) = -4\pi G\left[\frac{1}{r}\int_0^r \rho(r')r'^2dr'
+ \int_r^\infty \rho(r')r'dr'\right].$$

**Worked example**: For a uniform sphere ($\rho = \rho_0$,
$r < R$), inside:

$$\Phi(r) = -\frac{2}{3}\pi G\rho_0(3R^2 - r^2).$$

At center: $\Phi(0) = -2\pi G\rho_0 R^2$. For Earth:
$\rho_0 = 5514$ kg/m³, $R = 6.371\times10^6$ m:
$\Phi(0) = -2\pi\times6.674\times10^{-11}\times5514\times
(6.371\times10^6)^2 \approx -9.4\times10^7$ J/kg. Surface
value: $-GM/R = -6.25\times10^7$ J/kg. Difference reflects
the mass distribution — real Earth is centrally concentrated.

### 6.2 Wave equation and sound speed

For a fluid, the wave equation for pressure perturbations:

$$\frac{\partial^2 P}{\partial t^2} = c_s^2\nabla^2 P,$$

where $c_s = \sqrt{\gamma P/\rho}$ is the adiabatic sound speed
(for ideal gas). In stars, $c_s \sim 500$ km/s (solar interior);
acoustic waves cross the Sun in ~1 hour — the basis of
helioseismology (p-modes; DIRECTLY OBSERVED via SOHO/MDI,
SDO/HMI, GONG — MULTI-OBSERVATION SUPPORTED).

### 6.3 Heat equation and thermal diffusion

$$\frac{\partial T}{\partial t} = \frac{\kappa}{\rho c_P}
\nabla^2 T,$$

where $\kappa$ is thermal conductivity, $c_P$ specific heat.
The diffusion timescale over length $L$: $t \sim \rho c_P
L^2/\kappa$.

**Worked example**: For a neutron star crust ($\rho \sim
10^{14}$ g/cm³, $\kappa 	imes c_P$ effective), thermal
diffusion times are ~years to centuries — explaining why
neutron stars cool slowly (observed in X-ray binaries —
MULTI-OBSERVATION SUPPORTED).

### 6.4 Radiative transfer in stellar atmospheres

The radiative transfer equation in plane-parallel geometry:

$$\mu\frac{dI_\nu}{d\tau_\nu} = I_\nu - S_\nu,$$

where $\mu = \cos\theta$, $\tau_\nu$ optical depth, $S_\nu$
source function. For LTE (local thermodynamic equilibrium),
$S_\nu = B_\nu(T)$ (Planck function). The emergent intensity:

$$I_\nu(0,\mu) = \int_0^\infty S_\nu(\tau_\nu)e^{-\tau_\nu/\mu}
\frac{d\tau_\nu}{\mu}.$$

This is the Eddington–Barbier relation — the foundation of
stellar spectroscopy (THEORETICALLY DERIVED; validated by
stellar atmosphere models — MULTI-OBSERVATION SUPPORTED).

### 6.5 Navier–Stokes in accretion disks

For a thin accretion disk, the radial momentum equation
(in cylindrical coordinates, steady state):

$$v_r\frac{dv_r}{dr} - \frac{v_\phi^2}{r} = -\frac{1}{\rho}
\frac{dP}{dr} - \frac{GM}{r^2} + \text{viscous terms}.$$

The azimuthal equation gives angular momentum transport.
The standard Shakura–Sunyaev $\alpha$-disk model parameterizes
turbulent viscosity as $\nu = \alpha c_s H$ — a PDE system
solved numerically for disk structure (THEORETICALLY DERIVED;
MULTI-OBSERVATION SUPPORTED by disk observations).

### 6.6 Cosmological perturbation equations

For scalar perturbations in Newtonian gauge, the density
contrast $\delta$ evolves according to:

$$\ddot{\delta} + 2H\dot{\delta} - 4\pi G\bar{\rho}\delta = 0$$

(in matter-dominated era, ignoring pressure). This is the
growth equation — solutions give $\delta \propto a$ in matter
domination, $\delta \propto \ln a$ in radiation domination.
The full treatment requires solving the Boltzmann + Einstein
equations coupled — done by codes like CLASS, CAMB
(THEORETICALLY DERIVED; MULTI-OBSERVATION SUPPORTED by CMB
and LSS).

## 7. Physical Mechanisms

- **Ellipticity**: equilibrium → smooth solutions.
- **Hyperbolicity**: causality → finite propagation speed.
- **Parabolicity**: diffusion → smoothing.
- **Nonlinearity**: turbulence, shocks, solitons.
- **Conservation laws**: integral constraints.
- **Boundary conditions**: determine unique solutions.

## 8. Classification Systems

- **Order**: first, second, higher.
- **Type**: elliptic, parabolic, hyperbolic (second-order
  linear).
- **Linearity**: linear vs. nonlinear.
- **Homogeneity**: homogeneous vs. inhomogeneous.
- **Boundary conditions**: Dirichlet, Neumann, Robin, periodic.
- **Well-posedness**: Hadamard's criteria (existence,
  uniqueness, continuous dependence).

## 9. Observational Evidence

- **Helioseismology**: acoustic wave frequencies match
  solar models — MULTI-OBSERVATION SUPPORTED.
- **Stellar oscillations**: asteroseismology constrains
  stellar interiors — DIRECTLY OBSERVED (Kepler, TESS, PLATO).
- **CMB anisotropies**: match cosmological perturbation
  theory — MULTI-OBSERVATION SUPPORTED.
- **Galaxy clustering**: matches structure formation theory —
  MULTI-OBSERVATION SUPPORTED.
- **Accretion disk spectra**: match disk models —
  MULTI-OBSERVATION SUPPORTED.
- **Gravitational waves**: match numerical relativity —
  DIRECTLY OBSERVED.

## 10. Instrumentation and Measurement

- Spectrographs: measure Doppler shifts → velocity fields.
- Photometers: measure brightness variations → oscillations.
- Interferometers: measure spatial structure → wave patterns.
- GW detectors: measure spacetime strain → wave equation.
- CMB satellites: measure temperature/polarization →
  perturbation theory.

## 11. Theoretical Models

- **Stellar structure**: Poisson + hydrostatic + energy
  equations (see AA-04-038).
- **Stellar atmospheres**: radiative transfer equation.
- **Accretion disks**: Navier–Stokes + radiative transfer.
- **Galaxy formation**: hydrodynamics + gravity + star
  formation.
- **Cosmology**: Einstein equations + Boltzmann equation.
- **Relativistic hydrodynamics**: GRMHD equations.

## 12. Important Discoveries

- Laplace's potential theory (1782–1829): planetary
  perturbations — DIRECTLY OBSERVED.
- Fourier's heat equation (1822): introduced Fourier series —
  THEORETICALLY DERIVED.
- Maxwell's equations (1865): electromagnetism —
  EXPERIMENTALLY ESTABLISHED.
- Boltzmann equation (1872): kinetic theory — THEORETICALLY
  DERIVED.
- Einstein field equations (1915): gravity as geometry —
  MULTI-OBSERVATION SUPPORTED.
- Stellar oscillations (1962 discovery, 1970s helioseismology)
  — DIRECTLY OBSERVED.
- CMB discovery (1965): validates cosmological models —
  DIRECTLY OBSERVED.
- GW150914 (2015): validates wave equation in GR —
  DIRECTLY OBSERVED.

## 13. Major Scientific Contributors

d'Alembert, Euler, Laplace, Fourier, Navier, Stokes, Maxwell,
Boltzmann, Einstein, Chandrasekhar (radiative transfer),
Eddington (stellar structure), Sobolev (weak solutions),
Leray (Navier–Stokes weak solutions), and the computational
physics community.

## 14. Important Objects and Systems

Stars (structure, atmospheres, oscillations), accretion disks,
galaxies (formation, dynamics), galaxy clusters (intracluster
medium), interstellar medium, solar wind, supernova remnants,
cosmological large-scale structure, CMB, gravitational waves.

## 15. Representative Case Studies

**Case 15.1 — Helioseismology.** The Sun's acoustic oscillations
(p-modes) are solutions of the wave equation in a stratified
atmosphere. Frequencies depend on interior structure (sound
speed profile). Observed frequencies (SOHO/MDI, SDO/HMI, GONG)
match standard solar models to ~0.1% — validating both the
wave equation and stellar structure theory (MULTI-OBSERVATION
SUPPORTED).

**Case 15.2 — Radiative transfer in stellar atmospheres.**
The emergent spectrum of a star is determined by solving the
radiative transfer equation through the atmosphere. The
Eddington–Barbier relation connects observed intensity to
temperature at optical depth ~1. This is the foundation of
stellar spectroscopy — determining temperatures, abundances,
velocities from spectra (THEORETICALLY DERIVED; MULTI-
OBSERVATION SUPPORTED by spectral synthesis codes like
ATLAS, PHOENIX, SYNTHE).

**Case 15.3 — Cosmological perturbation theory.** The observed
CMB anisotropies and galaxy clustering are described by
linear perturbations of FLRW spacetime. The Boltzmann equation
governed by photon-baryon coupling before recombination
produces the acoustic peaks in the CMB power spectrum —
the "standard ruler" of cosmology (MULTI-OBSERVATION
SUPPORTED; Planck, WMAP, ACT, SPT).

## 16. Current Research

- Numerical relativity: binary mergers, core-collapse.
- GRMHD simulations: black hole accretion, jet formation.
- Cosmological simulations: IllustrisTNG, EAGLE, SIMBA.
- Physics-informed neural networks for PDEs.
- Quantum algorithms for PDEs.
- Turbulence: still unsolved (Navier–Stokes regularity).

## 17. Competing Theories and Frameworks

- Newtonian vs. relativistic gravity.
- Eulerian vs. Lagrangian hydrodynamics.
- RANS vs. LES vs. DNS for turbulence.
- Linear vs. nonlinear perturbation theory.
- ΛCDM vs. modified gravity.

## 18. Uncertainties and Observational Limitations

- Turbulence: cannot be simulated from first principles at
  astrophysical scales.
- Microphysics: opacity, equation of state, nuclear rates
  have uncertainties.
- Boundary conditions: often poorly constrained.
- Initial conditions: for cosmology, constrained by CMB;
  for other systems, often unknown.
- Numerical resolution: limited by computational resources.

## 19. Unsolved Problems

- Navier–Stokes regularity (Millennium Prize).
- Turbulence: no complete theory.
- Star formation: multi-scale, multi-physics problem.
- Galaxy formation: feedback processes.
- Dark matter/energy: unknown nature.
- Quantum gravity: no complete theory.

## 20. Interdisciplinary Relationships

PDEs connect to: ODEs (AA-04-038), calculus (AA-04-034),
multivariable calculus (AA-04-035), differential geometry
(AA-04-036), tensor calculus (AA-04-037), numerical analysis
(AA-04-043), and all of physics. Engineering applications
(fluids, heat, electromagnetism, structures) share the same
mathematical framework.

## 21. Future Research Directions

- Exascale computing for cosmological and GRMHD simulations.
- Machine learning for turbulence closure.
- Physics-informed neural networks.
- Quantum algorithms for PDEs.
- Better microphysics (opacity, EOS) from laboratory + theory.

## 22. Extended Derivations, Worked Examples, and Astronomical Applications

### 22.1 Separation of Variables: The Helmholtz Equation and Spherical Harmonics

The Helmholtz equation ∇²u + k²u = 0 governs time-harmonic wave phenomena: acoustic and electromagnetic waves, quantum mechanical stationary states, and the spatial structure of stellar pulsations. In spherical coordinates with u(r,θ,φ) = R(r)Θ(θ)Φ(φ), separation yields three ordinary differential equations. The angular parts give the associated Legendre equation and the azimuthal equation d²Φ/dφ² + m²Φ = 0 with m ∈ ℤ (single-valuedness on the sphere), solved by Φ = e^(imφ). The polar equation is the associated Legendre equation

    (1/sinθ) d/dθ(sinθ dΘ/dθ) + [l(l+1) − m²/sin²θ] Θ = 0,

whose regular solutions on [0,π] are the associated Legendre functions P_l^m(cosθ), finite only when l is a non-negative integer and |m| ≤ l. The radial equation becomes the spherical Bessel equation

    r² R″ + 2r R′ + [k²r² − l(l+1)] R = 0,

with solutions j_l(kr) and y_l(kr). THEORETICALLY DERIVED; the quantization l ∈ ℤ is the mathematical origin of the angular momentum quantum numbers in both quantum mechanics and stellar pulsation theory.

**Worked example: multipole expansion of a gravitating mass.** In Newtonian gravity, ∇²Φ = 4πGρ outside the mass gives Laplace's equation, and its general solution in spherical coordinates is the multipole expansion

    Φ(r,θ,φ) = −GM/r + Σ_{l=1}^∞ Σ_{m=−l}^{l} (1/r^{l+1}) [a_{lm} Y_{lm}(θ,φ)],

where Y_{lm} are real spherical harmonics built from P_l^m(cosθ)e^(imφ). The coefficients a_{lm} are integrals of the interior density distribution. For Earth, the l = 2 coefficients produce the equatorial bulge's gravitational signature measured by satellite laser ranging (LAGEOS) to ~millimeter precision in the even zonal harmonics J₂, J₄, …. For stars, the same expansion describes the external gravitational field; for rotating neutron stars the mass quadrupole Q (the l=2 coefficient) determines the gravitational-wave strain from a triaxial rotor, h₀ ≈ (4G/c⁴)(Ω² I_{zz} ε)/d where ε = (I_xx − I_yy)/I_zz is the ellipticity — the tensor connecting interior physics to LIGO-band signals. MULTI-OBSERVATION SUPPORTED via pulsar timing and GW170817's tidal deformability constraints.

### 22.2 The Wave Equation: Derivation and Characteristics

Starting from conservation laws — mass continuity ∂ρ/∂t + ∇·(ρv⃗) = 0 and momentum ρ(∂v⃗/∂t + v⃗·∇v⃗) = −∇p + forces — linearize about a uniform rest state (ρ = ρ₀ + ρ₁, p = p₀ + c_s²ρ₁ with adiabatic sound speed c_s² = (∂p/∂ρ)_s). The result is the wave equation

    ∂²ρ₁/∂t² = c_s² ∇²ρ₁,

a second-order hyperbolic PDE. Its characteristic surfaces are the light cones t = const ± |x⃗|/c_s: information propagates at exactly c_s, and disturbances cannot outrun it. THEORETICALLY DERIVED (exact for the linearized system); the full Euler equations are quasi-linear and develop shocks when characteristics cross — the mathematical origin of supernova blast waves and solar wind termination shocks.

**Worked example: acoustic oscillations of a star.** For radial perturbations of a polytropic star, the wave equation with variable coefficients (since c_s varies with depth) yields a Sturm–Liouville eigenvalue problem after separation of the time dependence e^(iωt):

    d²ξ/dr² + (2/r + (1/c_s²) dc_s²/dr) dξ/dr + [ω²/c_s² − l(l+1)/r²] ξ = 0,

where ξ(r) is the displacement eigenfunction. The eigenfrequencies ω_nl form the spectrum of p-modes (pressure, l ≥ 0), g-modes (gravity, buoyancy-driven), and f-modes (fundamental surface modes). Solar p-modes have periods ~5 minutes and angular degrees l up to ~1000; helioseismology inverts the measured frequencies to map the Sun's internal sound-speed profile, revealing the tachocline at 0.7 R☉ and the helium abundance in the convection zone — DIRECTLY OBSERVED via SOHO/MDI and SDO/HMI Dopplergrams, the most precise interior probe of any star. For white dwarfs the same formalism predicts g-mode periods of hundreds to thousands of seconds, observed in ZZ Ceti (DAV) pulsators and used to measure rotation and crystallization.

### 22.3 The Diffusion Equation: Derivation and Green's Functions

Fick's law J⃗ = −D∇c combined with conservation ∂c/∂t + ∇·J⃗ = 0 gives the diffusion equation ∂c/∂t = D∇²c, a parabolic PDE. Its fundamental solution in infinite space is the heat kernel

    G(x,t) = (4πDt)^(−3/2) exp(−|x⃗|²/4Dt),

which is itself a Gaussian of variance σ² = 2Dt per coordinate — the mathematical statement that diffusion spreads variance linearly in time, so a disturbance of size L relaxes in time ~L²/D. The solution for arbitrary initial data is the convolution c(x,t) = ∫ G(x−x′,t) c(x′,0) d³x′. THEORETICALLY DERIVED.

**Astronomical applications.** (i) Radiative diffusion in stellar interiors: the radiative transfer equation in the diffusion approximation reduces to ∇·(D_rad ∇T) = source terms, with D_rad = 16σT³/(3κρ) the radiative diffusivity (κ = opacity, ρ = density). This is why massive stars have convective cores (radiation alone cannot carry the flux) while low-mass stars have radiative cores and convective envelopes — the Schwarzschild criterion ∇_rad > ∇_ad marks where diffusion fails. (ii) Element diffusion in stellar atmospheres and white-dwarf interiors: gravitational settling and thermal diffusion obey Fick's law with species-dependent D, producing the observed abundance stratification and the timescale τ ~ H²/D for helium settling in DA white dwarfs (~10⁶–10⁷ yr). (iii) Cosmic-ray transport: the diffusion-convection equation ∂N/∂t = ∇·(D∇N) − ∇·(VN⃗) + Q describes propagation through the Galactic magnetic field; the Boron-to-Carbon ratio measures the grammage traversed, X_esc ≈ μ v H²/(2D) with scale height H, constraining D ≈ 10²⁸–10²⁹ cm² s⁻¹ at GV rigidities — MULTI-OBSERVATION SUPPORTED by AMS-02 and Voyager data.

**Worked example.** For the solar interior, κ ≈ 1 cm² g⁻¹ (electron scattering dominated), ρ ≈ 150 g cm⁻³ at r = 0.3R☉, T ≈ 10⁷ K: D_rad = 16σT³/(3κρ) = 16 × 5.67×10⁻⁵ × 10²¹/(3 × 1 × 150) ≈ 2×10¹⁵ cm² s⁻¹. The photon random-walk time to cross the Sun, t ≈ R²/(3D_rad) with R = 7×10¹⁰ cm: t ≈ 4.9×10²¹/(6×10¹⁵) ≈ 8×10⁵ yr — the classic result that solar photons take ~10⁵–10⁶ years to random-walk from core to surface, versus 8 minutes for light to cross freely. This enormous separation of timescales is why the Sun is in thermal equilibrium and why neutrinos are the only direct probe of the core.

### 22.4 The Heat Equation and Thermal Relaxation of Compact Objects

The parabolic heat equation ∂T/∂t = κ_th ∇²T governs thermal evolution wherever conduction dominates: neutron-star crusts, white-dwarf cores, and planetary interiors. For a spherically symmetric body of radius R with surface boundary T(R) = T_s and uniform initial temperature, separation of variables gives T(r,t) = Σ A_n (sin(nπr/R)/r) e^(−n²π²κ_th t/R²). The fundamental mode decays on the thermal timescale

    τ_th = R²/(π² κ_th).

**Worked example: neutron-star crustal cooling.** For a neutron star with R = 10 km = 10⁶ cm and crustal thermal conductivity dominated by electrons, κ_th ~ 10²³–10²⁴ erg cm⁻¹ s⁻¹ K⁻¹ divided by heat capacity per volume c_V ~ 10²⁰ erg cm⁻³ K⁻¹ gives thermal diffusivity κ = κ_th/c_V ~ 10³–10⁴ cm² s⁻¹. Then τ_th ~ (10⁶)²/(10 × 10³) ~ 10⁷–10⁸ s ≈ months to years — the timescale on which post-accretion or post-outburst neutron stars cool, directly observed in quiescent low-mass X-ray binaries and accreting millisecond pulsars (e.g., SAX J1808.4−3658, IGR J00291+5934) monitored by Chandra and XMM-Newton. The detailed cooling curve depends on superfluidity in the core and the nuclear equation of state — a rare case where a PDE's eigenvalues map onto microphysical parameters. MULTI-OBSERVATION SUPPORTED.

### 22.5 Characteristics, Shocks, and the Method of Characteristics

For first-order quasilinear PDEs a(x,t,u)u_t + b(x,t,u)u_x = c(x,t,u), the method of characteristics reduces the PDE to ODEs along curves dx/dt = b/a, du/dt = c/a. When characteristics of the same family intersect, a smooth solution ceases to exist and a shock forms, propagating at the Rankine–Hugoniot speed determined by conservation-law jump conditions. In astrophysics this machinery underlies: blast-wave (Sedov–Taylor) solutions for supernova remnants, where the shock radius R_s ∝ (E t²/ρ)^(1/5) follows from dimensional analysis plus energy conservation; accretion shock solutions in galaxy clusters (cold fronts are contact discontinuities); and the solar wind's termination shock where the supersonic wind abruptly decelerates. The sonic point in stellar winds — where flow speed equals local sound speed — is a critical point of the wind equations whose existence requires the Parker critical solution; this is a boundary-value problem for ODEs that nonetheless illustrates the same characteristic structure that governs PDE shocks.

### 22.6 Classification Revisited: Elliptic, Parabolic, Hyperbolic in Astronomy

The trichotomy organizes essentially all of mathematical astrophysics: elliptic PDEs (Poisson, Laplace) govern static fields — gravitational potentials, electrostatic potentials in plasma, and the constraint equations of general relativity (the Hamiltonian and momentum constraints are elliptic on each spatial slice); parabolic PDEs (diffusion, heat) govern irreversible relaxation — thermal evolution, radiative diffusion, chemical mixing; hyperbolic PDEs (wave) govern propagating disturbances — pulsations, acoustic waves, light, and gravitational waves. Mixed-type problems (transonic flows, where the equations change type at the sonic surface) are among the hardest in mathematical physics and remain an active area, relevant to black-hole accretion flows and core-collapse supernovae.

## 23. Comprehensive Synthesis

PDEs are the mathematics of fields and continuous media — of
everything that varies in space and time. Astronomy is a
science of fields: gravitational, radiative, plasma, and
geometric. The canonical PDEs (Laplace, wave, heat) and their
generalizations (Navier–Stokes, radiative transfer, Einstein
equations, Boltzmann) describe the universe from stellar
interiors to cosmological structure. Understanding PDEs is
understanding how the universe evolves.

## 24. Bibliography

Books:

- R. Courant & D. Hilbert, *Methods of Mathematical Physics*
  (1924/1953) — classic PDE text.
- L. C. Evans, *Partial Differential Equations* (2010, 2nd ed.)
  — modern graduate text.
- S. Chandrasekhar, *Radiative Transfer* (1950) — classic.
- S. Chandrasekhar, *An Introduction to the Study of Stellar
  Structure* (1939).
- D. Mihalas & B. W. Weibel Mihalas, *Foundations of Stellar
  Atmospheres* (1984).
- J. D. Jackson, *Classical Electrodynamics* — PDEs in EM.
- L. D. Landau & E. M. Lifshitz, *Fluid Mechanics* (1959) —
  Navier–Stokes.
- S. Weinberg, *Gravitation and
  Cosmology* (1972) — cosmological PDEs.
- D. Ryden, *Introduction to Cosmology* (2017).

Original papers:

- J. Fourier, *Théorie Analytique de la Chaleur* (1822).
- S. D. Poisson, *Théorie mathématique de la chaleur* (1835).
- C. L. Navier, "Mémoire sur les lois du mouvement des fluides"
  (1822), *Mémoires de l'Académie des Sciences*.
- G. G. Stokes, "On the Theories of the Internal Friction of
  Fluids in Motion" (1845), *Trans. Cambridge Philos. Soc.*.
- J. C. Maxwell, *A Treatise on Electricity and Magnetism*
  (1873).
- L. Boltzmann, "Weitere Studien über das Wärmegleichgewicht
  unter Gasmolekülen" (1872), *Sitzungsberichte der
  Kaiserlichen Akademie der Wissenschaften*.
- A. Einstein, "Die Feldgleichungen der Gravitation" (1915).

Reviews:

- M. Vogelsberger et al., "Introducing the Illustris Project"
  (2014), *MNRAS* 444, 1518.
- P. Schneider, J. Ehlers & E. E. Falco, *Gravitational Lenses*
  (1992).

Data references:

- SOHO/MDI, SDO/HMI, GONG helioseismology data; Planck 2018;
  IllustrisTNG/EAGLE public data.

## 25. Glossary

- **Boltzmann equation**: kinetic theory PDE.
- **Elliptic equation**: steady-state (Laplace/Poisson).
- **Hyperbolic equation**: wave propagation.
- **Navier–Stokes**: viscous fluid dynamics.
- **Parabolic equation**: diffusion (heat).
- **Poisson equation**: $\nabla^2\phi = 4\pi G\rho$.
- **Radiative transfer**: equation for specific intensity.
- **Wave equation**: $\partial_t^2 u = c^2\nabla^2 u$.

## 26. Equation and Symbol Index

- $\nabla^2\phi = 4\pi G\rho$ — Poisson.
- $\partial_t^2 u = c^2\nabla^2 u$ — wave.
- $\partial_t u = \kappa\nabla^2 u$ — heat.
- $\rho(\partial_t + \mathbf{v}\cdot\nabla)\mathbf{v} =
  -\nabla P + \mu\nabla^2\mathbf{v} + \mathbf{f}$ — Navier–Stokes.
- $dI_\nu/ds = -\kappa_\nu\rho I_\nu + j_\nu$ — radiative
  transfer.
- $\partial_t f + \mathbf{v}\cdot\nabla_x f + \mathbf{a}\cdot
  \nabla_v f = C[f,f]$ — Boltzmann.
- $G_{\mu\nu} = 8\pi G T_{\mu\nu}/c^4$ — Einstein equations.
- $\ddot{\delta} + 2H\dot{\delta} - 4\pi G\bar{\rho}\delta = 0$
  — density growth.

## 27. Suggested Further Study

- Evans, Courant & Hilbert (PDE texts), Chandrasekhar
  (radiative transfer), Landau & Lifshitz (fluids), Weinberg
  (cosmology). Cross-references: AA-04-034 (calculus),
  AA-04-035 (multivariable), AA-04-037 (tensor calculus),
  AA-04-038 (ODEs), AA-04-041 (Fourier), AA-04-043 (numerics),
  AA-13-* (stellar), AA-16-* (ISM), AA-20-* (cosmology),
  AA-30-* (computational).
