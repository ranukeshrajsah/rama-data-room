---
domain_id: AA-30-512
title: Radiation Transport
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-comp30
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE, UNKNOWN]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/30_COMPUTATIONAL_ASTROPHYSICS/radiation_transport.md
document_type: document
last_reviewed: 2026-11-24
---

# Radiation Transport









## Abstract

Radiation transport describes the propagation, absorption, scattering,
and emission of photons through matter — the process that determines
what astronomers observe and how radiation couples to the gas dynamics
of stars, galaxies, and the interstellar medium. The full problem is a
7-dimensional integro-differential equation (3 space, 2 angle, 1
frequency/time) that is computationally intractable in general, so
practical methods range from analytic closures (diffusion, Eddington
approximation) through moment methods (M1, variable-Eddington) to
Monte Carlo transport (skirt, POLARIS, RADMC-3D) and direct simulation
of the transfer equation on grids (ART, CRASH, Athena++ RT modules).
This treatise covers the radiative transfer equation, the optical-depth
regimes that determine which approximation applies, the major methods
and codes, applications from stellar atmospheres to galaxy formation,
and the validation problems that limit predictive accuracy.

**Keywords:** radiative transfer, opacity, optical depth, diffusion
approximation, Eddington approximation, M1 closure, Monte Carlo
transport, ray tracing, cosmological radiative transfer, reionization

## 1. Definition and Scope

Radiation transport (RT) governs how electromagnetic radiation
interacts with matter through absorption, emission, and scattering.
In astrophysics it is needed for:

- **Interpreting observations**: spectra, images, and surface
  brightness distributions require RT modeling of the emitting/
  absorbing medium.
- **Coupling to dynamics**: radiation pressure, photoionization
  heating, and radiation drag affect gas dynamics in star formation,
  AGN feedback, and stellar winds.
- **Cosmology**: the ionization state of the IGM during reionization
  is set by the RT of ionizing photons from the first galaxies.

The RT problem is hard because photons travel along straight lines
(neglecting gravity), interact probabilistically, and span enormous
ranges in optical depth — from τ ≪ 10⁻⁶ in the IGM to τ ≫ 10⁶ in
stellar interiors.

## 2. The Radiative Transfer Equation

### 2.1 Formal solution

For a ray along direction n̂ through a medium with extinction
coefficient α_ν [m⁻¹] (absorption + scattering) and emissivity
j_ν [W m⁻³ sr⁻¹ Hz⁻¹], the specific intensity I_ν obeys:

    dI_ν/ds = j_ν − α_ν I_ν

where s is path length [m]. The formal solution along a ray is:

    I_ν(s) = I_ν(0) exp(−τ_ν(s)) + ∫₀^s j_ν(s') exp(−[τ_ν(s)−τ_ν(s')]) ds'

with optical depth τ_ν(s) = ∫₀^s α_ν(s') ds' dimensionless. In
words: intensity is attenuated by exp(−τ) and augmented by emission
along the path weighted by the same attenuation.

**Worked example.** For a uniform slab of thickness L with constant
j_ν and α_ν, τ = α_ν L:

    I_ν(L) = (j_ν/α_ν)(1 − e^{−τ}) = S_ν(1 − e^{−τ})

where S_ν = j_ν/α_ν is the source function. For τ ≪ 1,
I_ν ≈ S_ν τ (optically thin); for τ ≫ 1, I_ν ≈ S_ν (blackbody-like,
intensity independent of depth — the Eddington-Barbier relation).

### 2.2 Moments of the radiation field

Define the moments of I_ν over solid angle:

- Energy density: u_ν = (1/c)∫ I_ν dΩ [J m⁻³ Hz⁻¹]
- Flux: F_ν = ∫ I_ν n̂ dΩ [W m⁻² Hz⁻¹]
- Pressure tensor: P_ν,ij = (1/c)∫ I_ν n̂_i n̂_j dΩ [Pa Hz⁻¹]

Integrating the RT equation over angles gives conservation laws for
these moments — a fluid-like description of radiation.

### 2.3 The closure problem

The moment equations are not closed: P_ν,ij depends on the angular
distribution of I_ν, which is unknown. Closures relate P_ν to u_ν and
F_ν:

- **Eddington approximation**: P_ν = u_ν/3 I (isotropic in the fluid
  frame).
- **M1 closure**: assumes I_ν is a specific two-parameter function;
  gives P_ν = D·u_ν I with D the Eddington factor depending on flux
  factor f = |F_ν|/(cu_ν).
- **Variable-Eddington / O-night closure**: P_ν,ij computed from a
  model angular distribution (e.g., Minerbo, Levermore).
- **VET (variable Eddington tensor)**: compute the full angular
  dependence via short characteristics and iterate.

## 3. Optical-Depth Regimes

The appropriate method depends on the optical depth τ:

| Regime | τ | Method |
|---|---|---|
| Optically thin | τ ≪ 1 | No scattering solution needed; emission additive along rays |
| Moderately thin | 0.01 < τ < 100 | Short characteristics / ray tracing |
| Diffusion | τ ≫ 1, large-scale | Flux-limited diffusion (FLD), M1, VET |
| Very thick | τ → ∞ | Radiative equilibrium, diffusion |

**Worked example.** For a uniform sphere of radius R = 1 pc with
α = 10⁻¹⁸ cm⁻¹ = 10⁻¹⁶ m⁻¹, τ = αR ≈ 3×10¹⁴ m × 10⁻¹⁶ m⁻¹ ≈ 0.3 —
optically thin. For a molecular cloud R = 1 pc, α = 10⁻¹⁷ cm⁻¹,
τ ~ 3 — moderately thick. For a stellar interior R = 7×10⁸ m,
α ~ 1 m⁻¹, τ ~ 7×10⁸ — extremely thick, diffusion regime.

## 4. Methods and Codes

### 4.1 Ray tracing / short characteristics

Solve the formal RT equation along rays through a grid. For each ray,
interpolate α_ν, j_ν, S_ν at cell crossings and integrate the
exponential attenuation. Used for: post-processing simulation outputs
into synthetic observations, and as the transport solver in
moment-method iterations.

Codes/implementations: RADMC-3D (Dullemond et al.), POLARIS (Reissl
et al.), RADISHE, SKIRT's ray-tracer mode, yt's ray-tracing.

### 4.2 Long characteristics

Rays pass through the entire domain; used for cosmological RT
(e.g., C²-Ray, ATON, CRASH) where the source distribution is global.

### 4.3 Moment methods

Solve the angle-integrated equations with a closure:

- **Flux-limited diffusion (FLD)**: F_ν = −D∇u_ν with diffusion
  coefficient D limited to preserve causality (Levermore & Pomraning
  1981). Simple, robust, but inaccurate in streaming regimes.
- **M1 closure** (Levermore 1984; Dubroca & Feugas 1999): two-moment
  system with analytic Eddington factor; widely used in AMR codes
  (RAMSES-RT, CROC, SPHINX).
- **VET**: most accurate moment method; computationally expensive.

Codes: RAMSES-RT, ENZO+RT (Moray), ART (Kravtsov), Athena++ RT,
GIZMO RT, AREPO RT.

### 4.4 Monte Carlo radiative transfer

Sample photon packets through the medium; each packet scatters,
is absorbed, or escapes with probabilities from α_ν, j_ν. Advantages:
exact angular/frequency dependence, handles arbitrary geometry,
polychromatic radiation naturally, and produces observables directly
(spectra, images). Disadvantages: noise ∝ 1/√N_photons, slow
convergence.

Codes:

- **SKIRT** (Camps & Baes 2015; Baes et al. 2020): state-of-the-art
  for dusty galaxies; used for far-IR/sub-mm SEDs of IllustrisTNG,
  EAGLE, and observed galaxies.
- **POLARIS** (Reissl et al. 2016): polarized RT through molecular
  clouds and protostellar envelopes; dust scattering polarization.
- **Hyperion** (Robitaille 2011): SED fitting of young stellar
  objects; massively parallel.
- **MCRT codes** for supernovae (SEDONA, ARTIS), kilonovae
  (POSSIS, TARDIS), AGN tori (SKIRT, STOKES, CCLUMPY).

### 4.5 Cosmological radiative transfer

For reionization and IGM ionization, specialized methods handle
cosmological expansion and redshift-space effects:

- **C²-Ray** (Mellema et al. 2006): photon-conserving ray tracing.
- **ATON** (Aubert & Teyssier 2008): moment method on AMR.
- **CRASH** (Maselli et al.): ray tracing + ionization fronts.
- **THESAN** (Kannan et al. 2022): coupled AREPO hydrodynamics +
  moment RT for reionization.
- **21cmFAST**: seminumerical, fast approximate reionization.

## 5. Applications

- **Stellar atmospheres**: plane-parallel or spherical RT for
  spectrum synthesis (e.g., with PHOENIX, TLUSTY, CMFGEN).
- **Star formation**: radiation pressure feedback on collapsing
  cores, photoevaporation of protoplanetary disks.
- **Galaxy formation**: dust attenuation/re-emission in SED fitting;
  photoionization of the CGM.
- **AGN**: obscuring torus RT for unification models; broad/narrow
  line region kinematics.
- **Supernovae/kilonovae**: expanding-ejecta RT for light curves and
  spectra.
- **Reionization**: ionization topology, 21-cm signal prediction.
- **Planetary atmospheres**: radiative-convective equilibrium models.

## 6. Verification and Validation

Standard RT benchmarks:

- **Two-stream / plane-parallel problems** — analytic solutions.
- **Spherical atmosphere** — Eddington-Barbier test.
- **Scattering albedo tests** — conservative scattering.
- **Shadow test** — beam behind optically thick obstacle.
- **Thermal equilibrium** — matter and radiation temperatures equalize
  in equilibrium.
- **Cosmological tests** — ionization-front positions vs. analytic
  Strömgren sphere.

## 7. Major Scientific Contributors

- **Subrahmanyan Chandrasekhar** — RT theory foundation.
- **Victor Ambartsumian** — early RT formalism.
- **Günther Rybicki, George Lightman** — *Radiative Processes in
  Astrophysics* (1979), the standard text.
- **Jonathan Mandel** — ARTIS, supernova RT.
- **Maarten Baes, Peter Camps** — SKIRT.
- **Stefan Reissl** — POLARIS.
- **Paul R. Shapiro** — cosmological RT theory.
- **Ghara R. Mellema** — C²-Ray, reionization RT.

## 8. Representative Case Studies

- **Milky Way dust** [MULTI-OBSERVATION SUPPORTED]: SKIRT models of
  simulated galaxies reproduce observed far-IR SEDs and sub-mm
  colors.
- **Reionization history** [STRONGLY SUPPORTED INCOMPLETE]: RT
  simulations + CMB τ constraints give z_reion ~ 7–8.
- **SN 1987A spectra** [MULTI-OBSERVATION SUPPORTED]: ARTIS/SEDONA
  models reproduce observed line profiles.
- **Protoplanetary disk shadows** [OBSERVATIONALLY INFERRED]: POLARIS
  models match ALMA scattered-light images.
- **kilonova AT2017gfo** [MULTI-OBSERVATION SUPPORTED]: POSSIS/TARDIS
  models constrain ejecta composition and opacity.

## 9. Current Research Frontiers
n
- **GPU-accelerated Monte Carlo** — 100–1000× speedups (e.g., SKIRT
  GPU, ARTIS on GPUs).
- **Neural RT surrogates** — learned mappings from density fields to
  observables, trained on RT solutions.
- **Polarized RT at scale** — for magnetic-field inference from dust
  polarization (e.g., B-fields in molecular clouds, Planck data).
- **Time-dependent RT for transients** — 3D moving-mesh RT.
- **Cosmological RT convergence** — resolution requirements for
  converged reionization morphology.

## 10. Uncertainties and Limitations

- **Opacities** — dust and molecular opacities are uncertain at factor
  ~2–10 level in many regimes.
- **Scattering phase functions** — often assumed isotropic or
  Henyey–Greenstein; real grains have complex angular dependence.
- **Non-LTE effects** — level populations may depart from LTE,
  requiring statistical-equilibrium solutions coupled to RT.
- **Resolution convergence** — RT results are sensitive to grid/
  particle resolution especially in clumpy media.
- **Sobolev approximation** — widely used for expanding atmospheres
  but breaks down in non-monotonic flows.

## 11. Unsolved Problems
n
- Full non-LTE RT for supernova and kilonova spectra.
- Coupled radiation-hydrodynamics for super-Eddington accretion.
- Magnetic-field inference from polarized dust emission.
- First-principles dust opacity models for arbitrary compositions.
- Radiation transport in the presence of strong magnetic fields
  (magnetized RT).

## Appendix A — The Radiative Transfer Equation

### A.1 Formal Statement

The radiative transfer equation (RTE) describes how specific
intensity $I_\nu$ evolves along a ray:

$$\frac{dI_\nu}{ds} = -\kappa_\nu I_\nu + j_\nu +
\frac{\kappa_{s,\nu}}{4\pi} \int_{4\pi} p(\hat{n},\hat{n}')
I_\nu(\hat{n}') d\Omega'$$

where:
- $\kappa_\nu = \kappa_{a,\nu} + \kappa_{s,\nu}$ is total extinction
  (absorption + scattering).
- $j_\nu$ is emission coefficient (erg s⁻¹ cm⁻³ Hz⁻¹ sr⁻¹).
- $p(\hat{n},\hat{n}')$ is scattering phase function.

For pure absorption/emission (no scattering):

$$\frac{dI_\nu}{ds} = -\kappa_\nu I_\nu + j_\nu$$

**Solution** along a ray from $s=0$ to $s$:

$$I_\nu(s) = I_\nu(0) e^{-\tau_\nu(s)} +
\int_0^s j_\nu(s') e^{-[\tau_\nu(s) - \tau_\nu(s')]} ds'$$

where $\tau_\nu(s) = \int_0^s \kappa_\nu(s'') ds''$ is optical depth.

### A.2 Moment Equations

Integrating over solid angle gives moment equations:

**Zeroth moment** (energy density):

$$\frac{\partial E}{\partial t} + \nabla \cdot \mathbf{F} =
-\kappa_a E + \dot{E}_{\rm em}$$

where $E = \frac{1}{c}\int I d\Omega$ is radiation energy
density, $\mathbf{F} = \int I \hat{n} d\Omega$ is flux.

**First moment** (flux):

$$\frac{1}{c}\frac{\partial \mathbf{F}}{\partial t} +
\nabla \cdot \mathbb{P} = -\kappa \mathbf{F}$$

where $\mathbb{P} = \frac{1}{c}\int I \hat{n}\hat{n} d\Omega$ is
pressure tensor.

**Closure problem**: moment equations require closure relation
for $\mathbb{P}$ in terms of $E$ and $\mathbf{F}$.

### A.3 Closure Relations

**Diffusion approximation** (optically thick):

$$\mathbb{P} = \frac{E}{3} \mathbb{I}$$

Valid when $\tau \gg 1$; radiation isotropic.

**Free-streaming** (optically thin):

$$\mathbb{P} = \mathbf{F} \otimes \mathbf{F} / (cE)$$

Valid when $\tau \ll 1$; radiation streams freely.

**Eddington approximation**:

$$\mathbb{P} = \frac{E}{3} \mathbb{I} +
\frac{\mathbf{F} \otimes \mathbf{F}}{cE} \left(1 - \frac{E}{3} \cdot
\frac{cE}{F^2}\right)$$

Interpolates between diffusion and free-streaming.

**M1 closure**:

$$\mathbb{P} = \frac{1-f}{2} E \mathbb{I} +
\frac{3f-1}{2} \frac{\mathbf{F} \otimes \mathbf{F}}{F^2}$$

where $f = f(E, F)$ is Eddington factor interpolating between
limits.

## Appendix B — Monte Carlo Radiative Transfer

### B.1 The Monte Carlo Method

Monte Carlo RT simulates photon packets:

1. **Emission**: sample photon packets from sources with
   probability proportional to emissivity.
2. **Propagation**: propagate through medium, interact stochastically.
3. **Absorption**: photon absorbed with probability
   $\kappa_a/\kappa$ per interaction.
4. **Scattering**: photon scattered with new direction from phase
   function.
5. **Detection**: photons reaching observer contribute to image.

### B.2 Photon Packet Method

Each packet represents many photons:

- **Weight**: packet carries energy $\epsilon$.
- **Frequency**: packet has frequency $\nu$ (or frequency shift
  for scattering).
- **Direction**: unit vector $\hat{n}$.
- **Position**: location in space.

**Propagation**: distance to next interaction sampled from
exponential distribution:

$$s = -\frac{\ln \xi}{\kappa}$$

where $\xi \sim U(0,1)$.

### B.3 Variance Reduction

**Peeling-off**: at each scattering, compute contribution to
observer direction without spawning new packet.

**Forced scattering**: force photon to scatter toward observer.

**Implicit capture**: reduce packet weight by absorption
probability instead of terminating.

**Russian roulette**: terminate packets with low weight
probabilistically.

### B.4 Worked Example: Monte Carlo RT for Galaxy

```python
import numpy as np

def monte_carlo_rt(galaxy_model, n_packets=1e6):
    """Monte Carlo radiative transfer for galaxy."""

    # Initialize image
    image = np.zeros((512, 512))

    for i in range(n_packets):
        # Sample emission position
        pos = sample_position(galaxy_model)
        direction = sample_direction()
        weight = 1.0
        frequency = sample_frequency()

        # Propagate
        while weight > 0.01:
            # Sample optical depth to next interaction
            tau = -np.log(np.random.random())

            # Propagate to next interaction
            pos, direction = propagate(pos, direction, tau, galaxy_model)

            # Check if reached observer
            if reached_observer(pos, direction):
                # Add to image
                pixel = project_to_image(pos)
                image[pixel] += weight
                break

            # Interact
            if np.random.random() < absorption_probability():
                # Absorbed
                weight *= (1 - albedo)
            else:
                # Scattered
                direction = scatter_direction(direction)
                weight *= albedo

            # Russian roulette
            if weight < 0.1:
                if np.random.random() > weight / 0.1:
                    break
                weight /= 0.1

    return image
```

## Appendix C — Deterministic Radiative Transfer Methods

### C.1 Short Characteristics

Solve RTE along discrete rays:

1. Discretize domain into grid cells.
2. For each cell, trace rays from boundaries.
3. Solve RTE along each ray using short characteristics
   (interpolate source function from neighboring cells).

**Advantages**: deterministic, no noise, parallelizable.

**Disadvantages**: requires closure for scattering; memory
intensive for large grids.

### C.2 Variable Eddington Tensor (VET)

Compute Eddington tensor from angular moments:

$$f_{ij} = \frac{\int I n_i n_j d\Omega}{\int I d\Omega}$$

**Algorithm**:
1. Solve transport equation for specific intensity.
2. Compute Eddington tensor.
3. Solve moment equations with this closure.
4. Iterate until convergence.

**Codes**: Athena++, RAMSES-RT, ART.

### C.3 Flux-Limited Diffusion (FLD)

Approximate RTE with diffusion equation:

$$\frac{\partial E}{\partial t} = \nabla \cdot \left(\frac{c}{3\kappa_R}
\nabla E\right) - \kappa_P E + \dot{E}_{\rm em}$$

where $\kappa_R$ is Rosseland mean opacity, $\kappa_P$ is
Planck mean.

**Flux limiter**: prevent superluminal flux in optically thin
regions.

**Advantages**: simple, fast, robust.

**Disadvantages**: inaccurate in optically thin regions; no
directionality.

### C.4 M1 Closure

Solve moment equations with M1 closure:

- **Zeroth moment**: energy density evolution.
- **First moment**: flux evolution.
- **Closure**: Eddington factor from $E$ and $F$.

**Advantages**: captures directionality; less expensive than
full transport.

**Disadvantages**: approximate; can fail in complex geometries.

**Codes**: AthenaK-MHD, GIZMO, AREPO-RT.

## Appendix D — Opacity and Microphysics

### D.1 Opacity Sources

**Bound-free**: ionization of atoms/ions.

$$\kappa_{\rm bf} = \frac{4\pi^2 e^2}{3 m_e c} \frac{n_{\rm ion}}{\nu}
\bar{g}_{\rm bf}$$

**Free-free**: electron-ion bremsstrahlung.

$$\kappa_{\rm ff} = \frac{4 e^6}{3 m_e h c} \sqrt{\frac{2\pi}{3 k m_e}}
\frac{n_e n_i Z^2}{\nu^3 T^{1/2}} \bar{g}_{\rm ff}$$

**Electron scattering**: Thomson scattering.

$$\kappa_{\rm es} = \frac{n_e \sigma_T}{\rho}$$

**Molecular lines**: rotational/vibrational transitions.

**Dust opacity**: absorption and scattering by dust grains.

### D.2 Rosseland and Planck Means

**Rosseland mean** (diffusion approximation):

$$\frac{1}{\kappa_R} = \frac{\int_0^\infty \frac{1}{\kappa_\nu}
\frac{\partial B_\nu}{\partial T} d\nu}{\int_0^\infty
\frac{\partial B_\nu}{\partial T} d\nu}$$

**Planck mean** (emission):

$$\kappa_P = \frac{\int_0^\infty \kappa_\nu B_\nu d\nu}
{\int_0^\infty B_\nu d\nu}$$

### D.3 Non-LTE Effects

In low-density media, LTE breaks down:

- **Level populations**: determined by collisional and radiative
  rates, not just temperature.
- **Non-LTE codes**: solve statistical equilibrium equations.
- **Applications**: supernova spectra, AGN broad-line regions,
  molecular clouds.

### D.4 Worked Example: Rosseland Mean Opacity

```python
def rosseland_mean_opacity(T, kappa_nu, nu_grid):
    """Compute Rosseland mean opacity."""
    # Planck function derivative
    h = 6.626e-27  # erg s
    c = 3e10       # cm/s
    k = 1.381e-16  # erg/K

    x = h * nu_grid / (k * T)
    B_nu = (2 * h * nu_grid**3 / c**2) / (np.exp(x) - 1)

    # dB_nu/dT
    dB_dT = B_nu * x / T * (np.exp(x) / (np.exp(x) - 1))

    # Rosseland mean
    numerator = np.trapz(dB_dT / kappa_nu, nu_grid)
    denominator = np.trapz(dB_dT, nu_grid)

    kappa_R = denominator / numerator
    return kappa_R
```

## Appendix E — Radiative Transfer in Astrophysics

### E.1 Stellar Atmospheres

- **Plane-parallel**: standard for stars.
- **Spherical**: for extended atmospheres (supergiants).
- **Non-LTE**: for hot stars, supernovae.
- **Codes**: PHOENIX, TLUSTY, CMFGEN, FASTWIND.

### E.2 Accretion Disks

- **Radiation pressure**: important for high accretion rates.
- **Comptonization**: inverse Compton scattering in hot coronae.
- **Relativistic effects**: near black holes.
- **Codes**: GRMHD + RT (e.g., BHAC, HARM3D).

### E.3 Reionization

- **Cosmological RT**: photon transport through intergalactic
  medium.
- **Codes**: C²-Ray, THESAN, 21cmFAST, Aton.
- **Challenges**: large volumes, long timescales, coupled with
  galaxy formation.

### E.4 Supernovae

- **Radiation hydrodynamics**: coupled RT + hydrodynamics.
- **Non-LTE**: for spectra formation.
- **Codes**: STELLA, ARTIS, SUMO, TARDIS.

### E.5 Galaxy Formation

- **Dust radiative transfer**: UV/optical/NIR emission.
- **Codes**: SKIRT, Hyperion, DIRTY, RADMC-3D.
- **Challenges**: complex geometries, multi-phase ISM,
  anisotropic scattering.

## Appendix F — Numerical Methods

### F.1 Grid-Based Methods

- **Short characteristics**: along discrete rays.
- **Long characteristics**: along rays to boundary.
- **Discrete ordinates**: angular discretization (SN method).
- **Spherical harmonics**: angular moment expansion (PN method).

### F.2 Monte Carlo Methods

- **Photon packets**: stochastic photon transport.
- **Implicit Monte Carlo**: for optically thick media.
- **Hybrid methods**: MC + diffusion for efficiency.

### F.3 Moment Methods

- **Flux-limited diffusion**: simple, fast.
- **M1**: captures directionality.
- **Variable Eddington tensor**: accurate, expensive.
- **PN**: high-order angular moments.

### F.4 Hybrid Methods

- **MC + diffusion**: MC for optically thin, diffusion for
  optically thick.
- **Adaptive mesh refinement**: higher resolution where needed.
- **GPU acceleration**: massive parallelism for MC.

## Appendix G — Performance and Scaling

### G.1 Computational Cost

Radiative transfer is expensive:

- **Optically thick**: many scatterings per photon.
- **High resolution**: many grid cells or rays.
- **Multi-frequency**: many frequency bins.
- **Time-dependent**: many time steps.

### G.2 Optimization Strategies

- **Frequency grouping**: solve RT for groups of frequencies.
- **Implicit methods**: larger time steps for stiff problems.
- **Adaptive mesh**: concentrate resolution where needed.
- **GPU acceleration**: parallelize photon packets or rays.
- **Approximate methods**: FLD, M1 for speed.

### G.3 Scaling

- **Strong scaling**: fixed problem size, more processors.
- **Weak scaling**: problem size ∝ processors.
- **Monte Carlo**: embarrassingly parallel (photon packets).
- **Grid methods**: parallelize over rays or cells.

## Appendix H — Worked Examples

### H.1 Simple Slab Geometry

```python
def solve_slab_RT(kappa, j, s_grid, I0=0.0):
    """Solve RTE for plane-parallel slab."""
    # Optical depth grid
    tau = np.cumsum(kappa * np.gradient(s_grid))

    # Intensity at each point
    I = np.zeros_like(s_grid)

    for i, s in enumerate(s_grid):
        # Integrate from boundary to point s
        for j in range(i):
            ds = s_grid[j+1] - s_grid[j]
            tau_j = tau[j]
            j_nu = j[j]  # Emission coefficient
            I[i] += j_nu * np.exp(-(tau[i] - tau_j)) * ds

    return I
```

### H.2 Dust Radiative Transfer

```python
def dust_rt(stars, dust, wavelengths):
    """Compute dust-reprocessed emission."""
    # Absorb stellar light
    absorbed = 0
    for star in stars:
        for dust_grain in dust:
            absorbed += star.luminosity * dust_grain.absorption

    # Re-emit as thermal radiation
    for grain in dust:
        T = grain.temperature(absorbed)
        emission = planck_function(wavelengths, T)
        yield emission
```

## Appendix I — Best Practices

1. **Choose appropriate method**: MC for complex geometries,
   moments for speed, hybrid for efficiency.
2. **Verify convergence**: increase resolution/packets until
   results stabilize.
3. **Validate against analytics**: test on problems with known
   solutions.
4. **Consider approximations**: FLD/M1 for speed when accuracy
   permits.
5. **Monitor performance**: profile and optimize bottlenecks.
6. **Document assumptions**: scattering phase function, opacity
   sources, closure relations.
7. **Test limiting cases**: optically thin/thick, LTE/non-LTE.

## Appendix J — Future Directions

- **GPU acceleration**: massive parallelism for MC RT.
- **Machine learning**: neural networks for RT emulation.
- **Hybrid methods**: combine MC, moments, and diffusion
  optimally.
- **Multi-physics coupling**: RT + hydrodynamics + chemistry.
- **Exascale computing**: enable high-resolution, multi-frequency
  RT.

======================================================================
APPENDIX K — MOMENT METHODS AND CLOSURE RELATIONS
======================================================================

Moment methods evolve angle-integrated quantities (energy density
E, flux F, pressure tensor P) instead of the full specific
intensity I_ν(n̂). The zeroth, first, and second moments of the
transfer equation give:

    ∂E/∂t + ∇·F = −c κ_E E + c S_E        (energy)
    (1/c²)∂F/∂t + ∇·P = −κ_F F/c + S_F/c  (flux)
    ∂P/∂t + ... = −κ_P P + S_P           (pressure)

The system is underdetermined — the pressure tensor P must be
expressed in terms of E and F via a closure relation.

## K.1 Closure relations

- **Diffusion (Eddington) closure:** P = (1/3)E I in the optically
  thick limit; P = E f(n̂) with f the Eddington factor in general.
  The Minerbo or Levermore closures interpolate between thick and
  thin regimes using the Eddington factor f = P/E.
- **M1 closure:** evolves E and F with a closure that assumes the
  specific intensity is a weighted sum of two beams (forward and
  backward). Preserves causality and handles the transition regime.
- **Variable Eddington factor:** compute f from the angle-dependent
  intensity in a simplified model (e.g., a two-stream approximation).

## K.2 Implementation

Moment methods are much cheaper than Monte Carlo — they evolve a
few scalar/vector fields on the grid rather than sampling photon
trajectories. This makes them suitable for coupled radiation-
hydrodynamics where the RT must be solved every hydro timestep.
The trade-off is accuracy in the transition regime (τ ~ 1) where
the closure approximation is poorest.

## K.3 Hybrid approaches

Modern codes combine methods: use moment methods in the optically
thick regions (where diffusion is accurate) and Monte Carlo or
characteristics in the thin/transition regions. The "hybrid" or
"two-moment with MC closure" approach of Skinner et al. and the
"RAMSES-RT" code of Rosdahl et al. implement this.

======================================================================
APPENDIX L — CHARACTERISTICS AND LONG CHARACTERISTICS METHODS
======================================================================

## L.1 Short characteristics

The formal solution of the transfer equation along a ray is

    I_ν(s) = I_ν(0) exp(−τ_ν) + ∫_0^s S_ν(s') exp(−[τ_ν(s)−τ_ν(s')]) ds'

Short characteristics integrate this along short segments (one
cell or a few cells) and iterate over the grid until convergence.
Simple to implement but requires many iterations for high optical
depth.

## L.2 Long characteristics

Integrate along entire rays from boundary to boundary. More
accurate for high optical depth but requires storing/interpolating
intensity along rays — expensive for 3-D.

## L.3 Feautrier method

Transform the second-order moment equations into a symmetric
form and solve with a tridiagonal solver along rays. Efficient
for plane-parallel atmospheres (stellar atmospheres, plane-parallel
slabs) but not directly applicable to 3-D.

======================================================================
APPENDIX M — MONTE CARLO RADIATION TRANSPORT IN DETAIL
======================================================================

## M.1 Photon packet method

Monte Carlo RT samples photon trajectories stochastically:

1. Emit photon packets from sources with frequency ν sampled
   from the source function.
2. Propagate through the grid, interacting with matter via
   absorption, scattering, and emission.
3. At each interaction, sample the outcome (absorption,
   scattering angle, re-emission frequency).
4. Record the contribution to the desired output (image,
   spectrum, heating rate).

## M.2 Variance reduction

- **Implicit Monte Carlo:** for high optical depth, use expected
  values rather than sampling individual interactions — reduces
  noise by orders of magnitude.
- **Weight windows:** adjust photon weights to maintain uniform
  statistical quality throughout the domain.
- **Russian roulette:** terminate low-weight photons probabilistically
  to save computation.
- **Correlated sampling:** use the same random numbers for
  different model parameters to reduce variance in parameter
  estimation.

## M.3 Parallelization

MC RT is embarrassingly parallel — each photon packet is
independent. The standard approach is domain decomposition: each
MPI rank owns a spatial subdomain and processes photons that
enter it; photons crossing boundaries are communicated via MPI.
The communication overhead is manageable if the optical depth
per subdomain is moderate; for very high optical depth, most
photons thermalize locally and few cross boundaries.

## M.4 Codes

- **SKIRT:** Monte Carlo RT for dusty galaxies; handles scattering,
  absorption, and emission from UV to radio.
- **POLARIS:** Monte Carlo RT for protoplanetary disks and
  molecular clouds.
- **Hyperion:** Monte Carlo RT for AGN torus and galaxy SEDs.
- **RADMC-3D:** Monte Carlo + accelerated lambda iteration for
  protoplanetary disks.
- **CRASH:** Monte Carlo RT for reionization.
- **C²-Ray / ATON / THESAN:** ray-tracing/MTT for cosmological
  reionization.

======================================================================
APPENDIX N — COUPLED RADIATION-HYDRODYNAMICS
======================================================================

Radiation transport is rarely solved in isolation — it couples to
gas dynamics, chemistry, and gravity. The standard approaches:

## N.1 Operator splitting

The hydro and RT equations are solved alternately:

1. Advance hydro equations (without radiation) for Δt_hydro.
2. Solve RT equations for the same Δt, computing heating/cooling
   rates.
3. Update gas internal energy with the radiation heating/cooling.

This is simple but can fail when the radiation and hydro timescales
are comparable (e.g., radiation-pressure-driven winds, photo-
ionization fronts). Strang splitting (half-step RT, full-step
hydro, half-step RT) improves accuracy to second order.

## N.2 Implicit coupling

For stiff coupling (optically thick regions where the radiation
timescale ≪ hydro timestep), solve the coupled system implicitly:

    (E^{n+1} − E^n)/Δt = ∇·F(E^{n+1}) − κ_E E^{n+1} + S_E

where F depends on E^{n+1} through the closure relation. This
requires solving a nonlinear system each timestep — expensive but
necessary for accurate radiation-pressure feedback.

## N.3 Radiation pressure

The radiation pressure force on gas is

    f_rad = (κ_F/c) F_ν  (flux-limited diffusion)

or more precisely the integral over frequency of the specific
intensity times the opacity. In the optically thick limit,
f_rad ~ (1/c) ∇P_rad = (aT⁴/3c) ∇lnT. Radiation pressure can
exceed gas pressure in luminous regions (e.g., near massive stars,
in AGN accretion disks), driving winds and outflows.

## N.4 Photo-ionization and chemistry coupling

In ionized regions (H II regions, the intergalactic medium during
reionization), the radiation field determines the ionization state,
which affects the opacity, which affects the radiation field — a
strongly coupled nonlinear problem. Codes like C²-Ray and ATON
solve this iteratively: compute ionization front positions, update
opacities, recompute radiation field, repeat until convergence.
## 12. Bibliography

### Books
- Rybicki, G. B., & Lightman, A. P. (1979). *Radiative Processes in
  Astrophysics*. Wiley.
- Mihalas, D., & Mihalas, B. W. (1984). *Foundations of Radiation
  Hydrodynamics*. Oxford University Press.
- Chandrasekhar, S. (1960). *Radiative Transfer*. Dover.

### Original papers
- Chandrasekhar, S. (1950). *Radiative Transfer*. Oxford University
  Press.
- Eddington, A. S. (1926). The radiative equilibrium of stars.
  *MNRAS*, 86, 408.
- Levermore, C. D., & Pomraning, G. C. (1981). A flux-limited
  diffusion theory. *ApJ*, 248, 321.
- Levermore, C. D. (1984). Relating Eddington factors to flux
  limiters. *JQSRT*, 31, 149–160.
- Dubroca, B., & Feugas, J. L. (1999). Etude théorique et numérique
  de la fermeture M1. *CEA report*.
- Mellema, G. R., et al. (2006). C²-Ray: A new method for cosmological
  radiative transfer. *New Astronomy*, 11, 374.
- Aubert, D., & Teyssier, R. (2008). Shapiro, ATON, cosmological RT.
  *MNRAS*, 387, 295.
- Camps, P., & Baes, M. (2015). SKIRT: An advanced dust radiative
  transfer code. *A&A*, 590, A136.
- Baes, M., et al. (2020). SKIRT 9. *A&A*, 639, A51.
- Reissl, S., et al. (2016). POLARIS: 3D polarised radiative
  transfer. *MNRAS*, 457, 2737.
- Robitaille, T. P. (2011). Hyperion: Fast 3D dust radiative
  transfer. *A&A*, 536, A79.
- Kannan, R., et al. (2022). The THESAN project. *MNRAS*, 511, 4004.
- Mandel, K., et al. (2020). ARTIS. *MNRAS*, 491, 705.
- Hillier, D. J. (1990). CMFGEN. *A&A*, 231, 116.
- Hauschildt, P. H., et al. (1999). PHOENIX. *ApJ*, 525, 871.

### Web resources
- skirt.ugent.be; polaris.readthedocs.io; hyperion-rt.org; radmc3d;
  athena-k.org (RT module); enzo-project.org (Moray RT).

## 13. Glossary

- **Specific intensity I_ν** — radiance per unit frequency [W m⁻²
  sr⁻¹ Hz⁻¹].
- **Optical depth τ** — dimensionless measure of attenuation.
- **Source function S_ν** — ratio of emissivity to extinction.
- **Opacity κ / α_ν** — absorption+scattering coefficient.
- **Eddington approximation** — P = u/3 closure.
- **M1 closure** — two-moment analytic closure.
- **VET** — variable Eddington tensor method.
- **FLD** — flux-limited diffusion.
- **Monte Carlo RT** — photon-packet stochastic transport.
- **Sobolev approximation** — large-velocity-gradient escape
  probability.
- **Strömgren sphere** — ionization-front radius around a source.
- **Non-LTE** — departure from local thermodynamic equilibrium.

## 14. Equation and Symbol Index

- RT equation: dI_ν/ds = j_ν − α_ν I_ν.
- Formal solution: I_ν(s) = I_ν(0)e^{−τ} + ∫j_ν e^{−Δτ}ds′.
- Optical depth: τ_ν = ∫α_ν ds′.
- Moments: u_ν, F_ν, P_ν,ij.
- Uniform slab: I_ν(L) = S_ν(1−e^{−τ}).
- Strömgren radius: R_S = (3Q/4πα_B n²)^{1/3}.
- Diffusion: F = −(c/3α)∇u.

## 15. Suggested Further Study

- Rybicki & Lightman (1979) for foundations.
- Mihalas & Mihalas (1984) for radiation hydrodynamics.
- The SKIRT and POLARIS papers for Monte Carlo methods.
- The THESAN and C²-Ray papers for cosmological RT.


## Extended Application — Radiative Transfer in Astrophysics

Radiative transfer describes how radiation propagates through
matter, determining the emergent spectra and the heating
and cooling of astrophysical plasmas. It is essential for
stellar atmospheres, accretion disks, and the interstellar
medium.

**The equation** is the radiative transfer equation:

  dI_ν/ds = −κ_ν ρ I_ν + j_ν

where I_ν is the specific intensity, κ_ν is the absorption
coefficient, j_ν is the emission coefficient, and ρ is the
density. This is an integro-differential equation that must
be solved numerically for realistic problems.

**The methods** include: (1) formal solution (along rays);
(2) moment methods (Eddington approximation); (3) Monte
Carlo (for scattering); and (4) discrete ordinates (for
multi-dimensional problems).

**The applications** include: (1) stellar atmospheres
(spectral synthesis); (2) accretion disks (continuum and
line emission); (3) supernovae (light curves); (4)
interstellar medium (line transfer); and (5) cosmology
(CMB anisotropies).

**The challenges** include: (1) the high dimensionality
(3D space + 2D angle + frequency); (2) the coupling to
hydrodynamics (radiation pressure); (3) the need for
atomic data (opacities, line strengths); and (4) the
computational cost.

Radiative transfer thus provides the link between the
physical conditions of astrophysical plasmas and their
observed spectra — it is essential for interpreting
astronomical observations.
