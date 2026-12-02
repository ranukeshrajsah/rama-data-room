---
domain_id: AA-30-511
title: Stellar Evolution Codes
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-comp30
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE, UNKNOWN]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/30_COMPUTATIONAL_ASTROPHYSICS/stellar_evolution_codes.md
document_type: document
last_reviewed: 2026-11-24
---

# Stellar Evolution Codes

## Abstract

Stellar evolution codes solve the equations of stellar structure and
evolution — hydrostatic equilibrium, mass conservation, energy transport,
and nuclear burning — as boundary-value problems, following stars from
pre-main-sequence contraction through death (white dwarf, neutron star,
or black hole). They are among the oldest and most mature computational
codes in astrophysics, yet they remain actively developed because nuclear
reaction rates, mixing prescriptions, and mass-loss laws continue to
carry large uncertainties. This treatise covers the governing equations,
the Henyey relaxation method that makes solution practical, the input
physics (EOS, opacities, reaction rates), the major codes (MESA as the
de facto standard, plus KEPLER, GENEC, STAREVOL, TYCHO, Modules for
Experiments in Stellar Astrophysics), binary evolution extensions,
population synthesis, and the persistent calibration problems that limit
predictive power.

**Keywords:** stellar structure, Henyey method, stellar evolution, MESA,
KEPLER, GENEC, opacities, nuclear reactions, mixing, mass loss, binary
evolution, population synthesis

## 1. Definition and Scope

Stellar evolution codes compute the time-dependent structure of a star:
radius, luminosity, temperature, composition profile, and evolutionary
state, as functions of initial mass, metallicity, and binary
configuration. "1D" codes assume spherical symmetry and solve radial
structure; they are the workhorse of the field. Multi-D codes (for
convection, rotation, pulsation) are specialized and less mature.

Scope includes: single-star evolution (pre-MS to remnant), binary
interactions (mass transfer, common envelope, tides), and population
synthesis (Monte Carlo or deterministic integration of many stellar
tracks to predict observable populations).

## 2. Governing Equations

The four differential equations of stellar structure (in Lagrangian
mass coordinate m [kg], enclosed mass):

### 2.1 Mass conservation

    dm/dr = 4πr²ρ        →    dr/dm = 1/(4πr²ρ)

### 2.2 Hydrostatic equilibrium

    dP/dr = −Gmρ/r²      →    dP/dm = −Gm/(4πr⁴)

where P [Pa] is pressure, ρ [kg m⁻³] density, G gravitational constant,
r radius [m], m enclosed mass [kg].

### 2.3 Energy transport

Radiative:

    dT/dr = −(3κρ/16σT³)(L_r/4πr²)

Convective (mixing-length theory):

    ∇ = ∇_ad + ∇_rad·(some function of convective efficiency)

where κ [m² kg⁻¹] is opacity, σ Stefan–Boltzmann constant [W m⁻² K⁻⁴],
T temperature [K], L_r luminosity [W], ∇ = dlnT/dlnP the temperature
gradient.

### 2.4 Energy generation

    dL_r/dm = ε_nuc − ε_ν − ε_grav

where ε_nuc is nuclear energy generation rate [W kg⁻¹], ε_ν neutrino
losses, ε_grav = T ds/dt gravitational contraction heating.

**Worked example — solar core.** For the Sun, central conditions
T_c ≈ 1.57×10⁷ K, ρ_c ≈ 150 g cm⁻³ = 1.5×10⁵ kg m⁻³, P_c ≈
2.5×10¹⁶ Pa. Hydrostatic equilibrium: dP/dr = −Gmρ/r². At r = 0.1 R☉
(m ≈ 0.04 M☉, r ≈ 7×10⁷ m), the required dP/dr ≈ −(6.67×10⁻¹¹ ×
8×10³⁰ × 1.5×10⁵)/(7×10⁷)² ≈ −1.6×10¹⁶ Pa m⁻¹, consistent with the
pressure dropping from P_c to ~10¹⁵ Pa over ~0.1 R☉.

## 3. The Henyey Method

The stellar structure equations are a coupled nonlinear boundary-value
problem. The **Henyey method** (Henyey, Watanabe & Junker 1964) linearizes
the equations about a current guess, forms a block-tridiagonal Jacobian,
and solves for corrections iteratively — Newton–Raphson in the
finite-difference discretization. Because all four equations are solved
simultaneously (unlike older shooting methods), it handles both
hydrostatic and non-hydrostatic phases and is robust near rapid
evolutionary phases.

**Alternative methods:**

- **Shooting/marching** (e.g., early codes): integrate outward from
  center with guessed boundary values; fails during rapid phases.
- **Collocation**: used in some asteroseismology codes.
- **Spectral methods**: high-accuracy for pulsations.

## 4. Input Physics

The accuracy of any stellar evolution calculation is limited by input
physics:

### 4.1 Equation of state

Pressure P(ρ, T, composition) including ideal gas, radiation pressure,
electron degeneracy (non-relativistic and relativistic), Coulomb
corrections, and electron–positron pairs at high T. Tables or
analytical fits (e.g., OPAL EOS, FreeEOS, HELM, PC/SAHA) are
interpolated. At T > 10⁹ K or ρ > 10⁶ g cm⁻³, relativistic and
pair effects matter.

### 4.2 Opacities

Radiative opacity κ(ρ, T, composition) from atomic physics:

- **OPAL** (Iglesias & Rogers 1996): iron-group opacity bump,
  crucial for pulsations and massive-star evolution.
- **OP** (Seaton): older, still used in some codes.
- **Ferguson et al.** low-temperature opacities for cool stars.
- **Compton scattering** at high T; **free-free/bound-free** at
  intermediate; **H⁻ opacity** for cool stars.

### 4.3 Nuclear reaction rates

Charged-particle reactions (CNO cycle, triple-α, ¹²C(α,γ)¹⁶O) and
neutron captures; rates from laboratory measurements (e.g., LUNA
underground accelerator) and theoretical Hauser–Feshbach for
unstable nuclei. Key reactions:

- p-p chain (Sun-like stars)
- CNO cycle (massive stars)
- Triple-α (helium ignition)
- ¹²C(α,γ)¹⁶O — controls carbon/oxygen ratio, still uncertain at
  ~±20–30% level [STRONGLY SUPPORTED INCOMPLETE]
- ²²Ne(α,n)²⁵Mg — s-process neutron source
- Electron captures and beta decays in late burning stages

### 4.4 Mixing

Convective mixing (mixing-length theory or full-spectrum turbulence
models), semiconvection, thermohaline mixing, rotation-induced mixing
(circular meridional circulation, shear instability), gravity-wave
transport, and convective overshoot. The free parameters (α_MLT,
overshoot length f_ov, diffusion coefficients) are calibrated to
observations and dominate uncertainties in stellar models.

### 4.5 Mass loss

Stellar winds parameterized as functions of luminosity, mass, radius,
and metallicity (e.g., Vink et al. 2001 for hot stars; Reimers for
RGB; Blocker for AGB). Mass loss is the dominant uncertainty in
massive-star and AGB evolution [CONTESTED in detail].

## 5. Major Codes

### 5.1 MESA (Modules for Experiments in Stellar Astrophysics)

Paxton et al. (2011, 2013, 2015, 2018, 2019): the de facto standard.
1D, implicit, Henyey-based, with extensive nuclear networks,
rotational mixing, tides, and binary interaction modules. Public,
modular, Python-instrumented. Used for: single-star tracks,
binary evolution, asteroseismology, population synthesis
(via MESA Isochrones and Stellar Tracks, MIST). Over 500 papers use
MESA annually.

### 5.2 Other major codes

- **KEPLER** (Weaver, Woosley & Heger 1978; updated): implicit
  hydrodynamics+structure; famous for supernova progenitor models.
- **GENEC** (Eggenberger et al. 2008): Geneva group; includes rotation,
  used for massive-star and WR-star models.
- **STAREVOL** (Siess 2006): low/intermediate-mass stars, AGB.
- **TYCHO** (Young & Arnett 1987): fully coupled nuclear-burning
  network, used for supernova nucleosynthesis.
- **Modules for Experiments in Stellar Astrophysics (MESA)** as above.
- **Djehuty** (Clement 2004): implicit, high-mass and AGB.
- **BEC** (Binary Evolution Code, Hurley, Pols & Tout 2000): fast
  parameterized binary evolution for population synthesis.
- **POSYDON** (Fragos et al. 2023): modern binary population
  synthesis combining detailed MESA-like physics with rapid codes.

### 5.3 Multi-D and specialized codes

- **PROMPI/CO5BOLD/ANTARES**: 2D/3D radiation-hydrodynamics for
  convection and pulsation.
- **ATHENA++/Dedalus**: for specific problems (shell burning,
  ingestion events).
- **SEVEND / GARSTEC**: asteroseismology-focused tracks.

## 6. Binary Evolution and Population Synthesis

Most stars are in binaries; interactions dominate the fate of a large
fraction. Codes model:

- **Roche-lobe overflow**: mass transfer when a star fills its Roche
  lobe; stable vs. unstable (common-envelope) cases.
- **Common-envelope evolution**: the envelope engulfs the companion;
  outcome (merger vs. ejection) determines whether a compact binary
  forms. Efficiency parameter α_CE is highly uncertain [CONTESTED].
- **Tidal interactions**: synchronization and circularization.
- **Stellar winds + Bondi-Hoyle accretion**.
- **Gravitational-wave-driven inspiral** for compact binaries.

**Population synthesis** (e.g., COMPAS, COSMIC, POSYDON, MOBSE)
integrates millions of binary systems with rapid prescriptions to
predict merger rates for LIGO/Virgo/KAGRA, supernova rates, and
X-ray binary populations.

**Worked example — binary merger rate.** A population-synthesis code
draws ~10⁶ binaries from an IMF, evolves each with BEC/COMPAS
prescriptions, and counts those reaching double compact-object
merger within a Hubble time; the predicted local rate is compared to
LVK's measured ~10–100 Gpc⁻³ yr⁻¹ for BBH mergers. The dominant
uncertainties are common-envelope efficiency, natal kicks, and
metallicity-dependent winds.

## 7. Observational Validation

- **Stellar clusters**: color-magnitude diagrams, isochrone fitting
  constrains age, metallicity, distance, and overshoot.
- **Eclipsing binaries**: masses and radii to ~1% precision test
  stellar models directly.
- **Asteroseismology**: oscillation frequencies probe internal
  structure, convection boundaries, and core rotation (Kepler, TESS).
- **Supernova progenitors**: pre-explosion imaging constrains initial
  masses.
- **Gravitational-wave sources**: compact-binary merger rates and
  mass distributions constrain binary physics.
- **Nucleosynthesis**: abundances in metal-poor stars and presolar
  grains constrain nuclear rates.

## 8. Major Scientific Contributors

- **Icko Iben, Ann Boesgaard** — early stellar evolution theory.
- **Onno Pols, Peter Eggleton, John Tout** — binary evolution,
  BEC code.
- **Bill Paxton, Frank Timmes, Falk Herwig** — MESA development.
- **Georges Meynet, André Maeder** — rotating massive-star models.
- **Hideyuki Saio, Jørgen Christensen-Dalsgaard** — pulsation
  theory, asteroseismology.
- **Falk Herwig** — AGB nucleosynthesis, s-process.
- **Selma de Mink, Norbert Langer** — massive-star binaries,
  chemically homogeneous evolution.
- **Vassilios Kalogera, Frederic Rasio** — population synthesis,
  compact binaries.

## 9. Representative Case Studies

- **Solar model** [MULTI-OBSERVATION SUPPORTED]: standard solar model
  reproduces luminosity, radius, and neutrino fluxes (with the
  neutrino oscillation resolution of the solar neutrino problem).
- **Kepler asteroseismology** [MULTI-OBSERVATION SUPPORTED]: mixed
  modes in red giants constrain core rotation and convective-boundary
  mixing beyond standard MLT.
- **GW150914 progenitor** [OBSERVATIONALLY INFERRED]: binary
  population synthesis predicts BBH merger rates consistent with
  LVK measurements within factor ~2.
- **Betelgeuse** [PRELIMINARY]: MESA models of the 2019–2020
  dimming suggest a dust-driven or pulsation-driven explanation.
- **SN 1987A progenitor** [DIRECTLY OBSERVED]: Sk -69° 202 was a
  ~19 M☉ B3 supergiant; stellar models must reproduce its luminosity
  and temperature at explosion.

## 10. Current Research Frontiers
n
- **3D convection**: replacing MLT with direct 3D radiation-
  hydrodynamics for surface convection and overshoot.
- **Magnetic fields in stellar evolution**: dynamo-generated fields
  affecting mixing and mass loss.
- **Improved nuclear rates**: underground measurements (LUNA,
  CASPAR) reducing key-reaction uncertainties.
- **Binary population synthesis with full physics**: POSYDON and
  MESA-based Monte Carlo replacing rapid prescriptions.
- **Gravitational-wave population inference**: using LVK catalogs to
  constrain binary evolution parameters.

## 11. Uncertainties and Limitations

- **Convective mixing** is parameterized; MLT parameters calibrated
  on the Sun may not apply to other masses/metallicities.
- **Mass loss** rates for hot, cool, and eruptive phases have large
  uncertainties (factors of 2–10).
- **Common-envelope efficiency** α_CE ~ 0.1–5 is essentially unknown.
- **Rotation-induced mixing** coefficients are poorly constrained.
- **Nuclear reaction rates** for unstable nuclei (s-process,
  r-process path) are largely theoretical [PRELIMINARY].
- **Multi-D effects** (asphericity, magnetic fields, pulsation) are
  absent in 1D codes.

## 12. Unsolved Problems

- The progenitors of Type Ia supernovae (single vs. double degenerate).
- The origin of abundance anomalies in globular-cluster stars.
- The maximum mass of neutron stars and the black-hole mass gap.
- The role of binarity in chemically peculiar stars.
- Self-consistent models of common-envelope ejection.
- The final fate of very massive stars (>100 M☉, pair-instability).

## A.1 Minimal inlist structure

    &star_job
       show_log_description_at_start = .true.
       create_pre_main_sequence_model = .true.
       change_initial_net = .true.
       new_net_name = 'o18_and_ne22.net'
       save_model_when_terminate = .true.
    /

    &controls
       initial_mass = 1.0        ! solar masses
       initial_z = 0.02          ! metallicity
       max_age = 1.0d10          ! years
       max_years_for_timestep = 1.0d8
       mixing_length_alpha = 2.0
       overshoot_f0 = 0.016      ! exponential overshoot
       overshoot_f = 0.016
       use_Ledoux_criterion = .false.
       alpha_element_multiplier = -1  ! scale alpha elements
    /

## A.2 Key controls and their physical meaning

- **`initial_mass`, `initial_z`**: zero-age main sequence starting
  point. For pre-MS evolution, set `create_pre_main_sequence_model`
  and provide `initial_log_L`/`initial_log_Teff`.
- **`mixing_length_alpha`**: mixing-length theory parameter for
  convection; solar-calibrated value ~1.8–2.0. Different values
  affect the RGB bump and core He-burning luminosity.
- **`overshoot_f0`, `overshoot_f`**: convective overshooting
  efficiency; exponentially decaying diffusion coefficient beyond
  the formal convective boundary. Extends main-sequence lifetime
  and affects core sizes.
- **`use_Ledoux_criterion`**: switches from Schwarzschild to Ledoux
  criterion for convection; includes the μ-gradient (composition
  gradient) term, which stabilizes against convection in regions
  with strong composition gradients (e.g., during shell burning).
- **`mlt_option`**: choice of mixing-length formulation —
  `MLT_option = 'Henyey'` (default), `'Cox'`, `'Henyey_MLT'`.
- **`use_gold_tolerance`**: enables the "gold" timestep control
  that automatically reduces timesteps when any nuclear reaction
  rate changes by more than a factor.
- **`max_timestep`**: caps the timestep; important during rapid
  phases (He flash, thermal pulses).

## A.3 Stopping conditions

MESA stops when any of these are met:
- `max_age` — maximum age in years
- `max_years_for_timestep` — maximum timestep in years
- `max_model_number` — maximum number of saved models
- `center_h1_fraction < 1d-12` — central H exhaustion (end of MS)
- `he_core_mass > 0.5` — core mass threshold
- Custom stopping conditions via `extras_controls` or `run_star_extras`

## A.4 Output and analysis

MESA writes `history.data` (global quantities vs time) and
`profile.data` (radial profiles at each saved model). The `star`
object in Python allows on-the-fly analysis:

    s = star(defaults_list_name='make_pre_ms')
    s.evolve()
    logL = s.log_L
    logTeff = s.log_Teff
    age = s.star_age

The `mesa_sdk` provides a Python interface for batch processing
and parameter studies.

======================================================================
APPENDIX B — THE STELLAR STRUCTURE EQUATIONS IN DETAIL
======================================================================

The four differential equations solved by every 1-D stellar
evolution code:

## B.1 Mass conservation

    dm/dr = 4πr²ρ

Relates enclosed mass m to radius r and density ρ. Boundary
conditions: m(0) = 0, m(R) = M.

## B.2 Hydrostatic equilibrium

    dP/dr = −Gmρ/r²

Pressure gradient balances gravity. This assumes the star is in
mechanical equilibrium — valid because the dynamical time
~30 min for the Sun is ≪ nuclear time ~10¹⁰ yr.

## B.3 Energy transport

Radiative:

    dT/dr = −(3κρ/16σT³)(L_r/4πr²)

Convective (mixing-length theory):

    ∇_rad > ∇_ad → convection; use MLT flux instead

## B.4 Energy generation

    dL_r/dm = ε_nuc − ε_ν − ε_grav

where ε_nuc is nuclear energy generation, ε_ν neutrino losses,
and ε_grav = T ds/dt is the gravitational energy release (negative
for contraction, positive for expansion).

## B.5 Equation of state

The pressure includes gas, radiation, and degeneracy:

    P = P_gas + P_rad + P_deg

- Ideal gas: P_gas = ρkT/(μm_H)
- Radiation: P_rad = aT⁴/3
- Degeneracy: P_deg from Fermi–Dirac integrals (non-relativistic
  or relativistic limits)

The mean molecular weight μ depends on composition (ionization
state) and must be computed self-consistently with the EOS.

======================================================================
APPENDIX C — CONVECTION AND MIXING
======================================================================

## C.1 Mixing-length theory (MLT)

The standard treatment of convection: a fluid element displaced
by distance ℓ = αH_p (pressure scale height) exchanges heat with
surroundings and returns. The convective flux is

    F_conv = ρ v_c c_p T (∇ − ∇_ad) / (dlnT/dr ...)

where v_c is the convective velocity determined by requiring the
buoyancy work to equal the kinetic energy dissipated.

## C.2 Overshooting

Convective boundaries are not sharp — fluid elements retain
momentum and overshoot into stable regions. Implemented as an
exponential decay of the mixing coefficient:

    D_ov(r) = D_0 exp(−2|r − r_b|/(f_ov H_p))

where f_ov ~ 0.01–0.03 is calibrated from observations (e.g.,
the width of the main-sequence turnoff, the luminosity of the
red clump).

## C.3 Thermohaline mixing

When a stabilizing μ-gradient (heavy elements on top of light)
coexists with a destabilizing temperature gradient, thermohaline
convection can occur — analogous to salt fingering in oceans.
Important during red giant branch evolution when ³He burning
creates a μ-inversion.

## C.4 Semiconvection

In regions where ∇_rad is between ∇_ad and ∇_L (Ledoux criterion),
the star is stable against convection but unstable against
semiconvection — a slow, diffusive mixing process. Important
in massive stars during core H burning.

======================================================================
APPENDIX D — NUCLEAR REACTION NETWORKS
======================================================================

## D.1 Network size vs accuracy

- **Small networks (≤20 isotopes):** sufficient for H/He burning
  in low-mass stars; used in rapid population synthesis.
- **Medium networks (50–200 isotopes):** required for advanced
  burning stages (C, Ne, O, Si) in massive stars; MESA's default
  `basic.net` has ~80 species.
- **Large networks (300+ isotopes):** needed for detailed
  nucleosynthesis yields and p-process/r-process studies.

## D.2 Implicit vs explicit integration

Nuclear burning is stiff — reaction timescales vary by orders of
magnitude. Explicit integration requires timesteps ~ the fastest
reaction timescale (~seconds for ¹²C(α,γ)¹⁶O at T ~ 10⁸ K), which
is impractical. Implicit methods (backward Euler, BDF) solve the
coupled system:

    dY_i/dt = Σ_j (production − destruction) rates

with a Newton–Raphson iteration on the Jacobian matrix.

## D.3 Screening and electron captures

At high densities, Coulomb interactions enhance reaction rates
(screening). The Salpeter/Graboske prescriptions are standard.
Electron captures on heavy nuclei (e.g., ⁵⁶Fe → ⁵⁶Mn → ⁵⁶Cr)
are important during core collapse and are tabulated from
shell-model calculations.

======================================================================
APPENDIX E — BINARY STELLAR EVOLUTION
======================================================================

## E.1 Roche-lobe overflow (RLOF)

When a star expands beyond its Roche lobe, mass transfers to the
companion. The mass-loss rate is computed from the Roche-lobe
overflow formalism (e.g., Ritter 1988, Kolb & Ritter 1990).

## E.2 Common-envelope evolution

When mass transfer is unstable (donor much more massive than
accretor, or deep convective envelope), the envelope engulfs
both stars. The outcome — merger, close binary, or ejection —
depends on the common-envelope efficiency parameter α_CE.
This is one of the largest uncertainties in binary population
synthesis.

## E.3 Tidal interactions

Tidal forces circularize orbits and synchronize rotation. The
timescale depends on the tidal Love number k₂ and the
dissipation mechanism (convective vs radiative damping).
Important for short-period binaries and for circularizing
orbits before RLOF.

## E.4 Gravitational-wave-driven inspiral

For compact binaries (neutron stars, black holes), gravitational
wave emission drives orbital decay. The Peters (1964) formula
gives the merger timescale:

    t_merge = (5/256) c⁵ a⁴ / (G³ m₁ m₂ (m₁+m₂)) × f(e)

where f(e) accounts for eccentricity. This is implemented in
binary evolution codes to predict merger rates for LIGO/Virgo.

======================================================================
APPENDIX F — POPULATION SYNTHESIS CODES
======================================================================

- **MESA + binary modules:** full stellar evolution for individual
  binaries; computationally expensive but most detailed.
- **COMPAS, COSMIC, POSYDON:** rapid binary population synthesis —
  use fitting formulae or interpolated tracks instead of full
  evolution; can simulate 10⁶–10⁷ binaries in hours.
- **StarTrack, BSE, binary_c:** older rapid codes still widely used.

The rapid codes make approximations (e.g., analytic fits to
single-star tracks) that introduce systematic errors; the modern
approach is to calibrate them against MESA grids.

======================================================================
APPENDIX G — ROTATION AND MAGNETIC FIELDS
======================================================================

## G.1 Rotational mixing

Rotation induces several instabilities that transport angular
momentum and chemical species:

- **Eddington–Sweet circulation:** meridional circulation driven
  by the centrifugal distortion of the equipotential surface.
  Timescale ~ t_nuc × (Ω_crit/Ω)².
- **Shear instability:** differential rotation generates turbulence
  when the Richardson number Ri < 1/4.
- **Solberg–Høiland instability:** convection modified by rotation;
  the Ledoux criterion becomes ∇_rad > ∇_ad + (φ/δ)∇_μ + rotational
  terms.
- **Goldreich–Schubert–Fricke (GSF) instability:** doubly
  diffusive instability in stably stratified rotating stars;
  important for angular momentum transport in radiative zones.
- **Tayler–Spruit dynamo:** magnetic fields generated by winding
  of toroidal field by differential rotation; provides a mechanism
  for angular momentum transport in stellar interiors without
  convection.

## G.2 Implementation in 1-D codes

1-D codes cannot resolve the 2-D/3-D structure of rotational
mixing; they parameterize it via diffusion coefficients:

    D_rot = D_ES + D_SI + D_GSF + ...

where each term is computed from local stellar structure (Ω, dΩ/dr,
N², etc.). The diffusion equation for angular momentum is

    ρ ∂Ω/∂t = (1/r²) ∂/∂r (ρ r² D ∂Ω/∂r) + torques

and similarly for chemical species with D_mix = D_conv + D_rot.

## G.3 Magnetic braking

For stars with convective envelopes coupled to magnetized winds,
angular momentum is lost via magnetic braking. The standard
prescription (e.g., Weber–Davis, Matt et al. 2015) gives the
spin-down timescale:

    τ_J = J/Ĵ ~ 10⁹–10¹⁰ yr for solar-type stars

This is implemented in binary evolution codes to predict the
spin evolution of tidal-locked binaries.

======================================================================
APPENDIX H — WORKED EXAMPLE: SOLAR MODEL CALIBRATION
======================================================================

A standard test of any stellar evolution code is reproducing the
Sun at age 4.57 Gyr:

    Target: L_⊙ = 3.828e33 erg/s, R_⊙ = 6.957e10 cm,
           T_eff = 5772 K, Z_⊙ = 0.0142 (Asplund et al. 2009)

The calibration procedure:

1. Set initial composition to proto-solar (Z higher by ~0.005
   to account for diffusion).
2. Adjust mixing_length_alpha to match R_⊙ at solar age.
3. Adjust initial helium abundance Y_0 to match L_⊙.
4. Include atomic diffusion (gravitational settling + thermal
   diffusion) — without it, surface helium is too high.
5. Include rotation and magnetic braking to match the solar
   rotation period (25 days at equator).

A well-calibrated code should reproduce all solar properties to
~1% accuracy. Deviations indicate problems with the EOS, opacities,
nuclear rates, or mixing prescriptions.

## H.1 Sensitivity tests

- **Mixing length:** ±0.1 in α changes R_⊙ by ~1% and the depth
  of the convective envelope by ~0.01 R_⊙.
- **Helium abundance:** ±0.01 in Y_0 changes L_⊙ by ~3%.
- **Diffusion:** including/excluding diffusion changes surface
  helium by ~0.02 and metals by ~0.001 dex.
- **Overshoot:** f_ov = 0 vs 0.016 changes main-sequence lifetime
  by ~5% and core mass at turnoff by ~10%.

These sensitivities are why different codes (MESA, GENEC, KEPLER)
can disagree on isochrone ages by ~10–20% even when calibrated to
the same solar model — the calibration doesn't fully constrain the
input physics.

======================================================================
APPENDIX I — PULSATIONS AND ASTEROSEISMOLOGY
======================================================================

## I.1 Radial pulsations

Stars pulsate when the thermal timescale in the driving region is
comparable to the pulsation period. The classic κ-mechanism
(ionization of H and He) drives Cepheids, RR Lyrae, and δ Scuti
stars. Linear non-adiabatic pulsation codes (e.g., GYRE, MAD)
solve for eigenfrequencies and growth rates.

## I.2 Non-radial pulsations and asteroseismology

Non-radial modes probe the stellar interior. The oscillation
equations in the Cowling approximation (neglecting perturbations
to the gravitational potential) give eigenfrequencies that depend
on the internal sound-speed and density profiles. Space missions
(Kepler, TESS) have detected solar-like oscillations in thousands
of stars, enabling precise measurements of masses, radii, and ages
— the basis of "grid-based" or "individual" asteroseismic
modeling.

## I.3 Implementation in evolution codes

MESA includes a pulsation module (`run_star_extras` with
`pulsation` controls) that solves the linear non-adiabatic
pulsation equations on the fly. This allows consistent treatment
of pulsation-driven mass loss (e.g., in AGB stars) and mode
coupling.

======================================================================
APPENDIX J — MASS LOSS PRESCRIPTIONS
======================================================================

## J.1 Reimers' law (RGB)

    Ṁ = 4×10⁻¹³ η (L/L_⊙)(R/R_⊙)/(M/M_⊙) M_⊙/yr

with η ~ 0.4–0.8 calibrated from globular cluster RGB masses.

## J.2 Blocker & Schröder–Cuntz (RGB/AGB)

Extensions of Reimers that include a temperature dependence
and a pulsation-driven component for AGB stars.

## J.3 Vink et al. (2001) (massive stars)

Line-driven wind prescription for O/B stars, calibrated against
observed mass-loss rates. Includes a bistability jump at T_eff ~
25,000 K where the wind properties change discontinuously.

## J.4 Super-Eddington winds

For stars near or above the Eddington limit, continuum-driven
winds can exceed the line-driven rates by orders of magnitude.
Implemented via the Owocki–Gayley or Grafener–Owocki formalisms;
critical for Luminous Blue Variables and Wolf-Rayet stars.

## J.5 Pulsation-driven winds (AGB)

AGB stars have pulsation-enhanced dust-driven winds. The standard
prescription couples the pulsation period/amplitude to the mass-
loss rate via empirical relations (e.g., Vassiliadis & Wood 1993,
Origlia et al. 2014). This is one of the largest uncertainties in
AGB evolution and in the chemical enrichment of the ISM.

======================================================================
APPENDIX K — TEST SUITES AND VERIFICATION
======================================================================

Every stellar evolution code maintains a test suite of standard
problems:

1. **Zero-age main sequence (ZAMS):** a 1 M_⊙ model should have
   L ~ 1 L_⊙, R ~ 1 R_⊙, T_eff ~ 5770 K at solar composition.
2. **Solar calibration:** reproduce the Sun at 4.57 Gyr (see
   Appendix H).
3. **Helium flash:** a 0.8 M_⊙ star should undergo a helium flash
   at the tip of the RGB, with peak L ~ 10⁹–10¹⁰ L_⊙ for ~seconds.
   The flash is numerically challenging — implicit timestepping
   and careful nuclear network are required.
4. **Core collapse:** a 20 M_⊙ star should proceed through Si
   burning to Fe core formation; the code should track the
   collapse or at least reach the pre-collapse configuration.
5. **Binary mass transfer:** a 5 M_⊙ + 3 M_⊙ binary with initial
   period 10 days should undergo stable RLOF when the donor
   reaches the RGB; the accretor should gain mass and spin up.
6. **Conservation checks:** total mass, energy, and angular
   momentum should be conserved to within the timestep tolerance;
   nucleon number should be exactly conserved by the nuclear
   network.

## K.1 Resolution and timestep convergence

Stellar evolution codes use adaptive mesh refinement in the radial
direction (MESA uses ~1000–5000 mesh points) and adaptive
nuclear timestepping. Convergence tests:

- Double the number of mesh points → luminosity and radius should
  change by <1%.
- Halve the maximum timestep → same result.
- Increase nuclear network size → abundances should converge for
  the isotopes of interest.

The most sensitive quantities are the core masses at burning-stage
transitions (He core mass at RGB tip, CO core mass at AGB) —
these determine the final fate (white dwarf, neutron star, black
hole) and are sensitive to mixing prescriptions.
## 13. Bibliography

### Books
- Kippenhahn, R., Weigert, A., & Weiss, A. (2012). *Stellar
  Structure and Evolution* (2nd ed.). Springer.
- Hansen, C. J., Kawaler, S. D., & Trimble, V. (2004). *Stellar
  Interiors*. Springer.
- Clayton, D. D. (1983). *Principles of Stellar Evolution and
  Nucleosynthesis*. University of Chicago Press.

### Original papers
- Henyey, L. G., Watanabe, M., & Junker, B. W. (1964). A new method
  for automatic computation of stellar evolution. *ApJ*, 139, 306.
- Paxton, B., et al. (2011). Modules for Experiments in Stellar
  Astrophysics (MESA). *ApJS*, 192, 3.
- Paxton, B., et al. (2013). MESA: Updates. *ApJS*, 208, 4.
- Paxton, B., et al. (2015). MESA: Improvements. *ApJS*, 220, 15.
- Paxton, B., et al. (2018). MESA: Updates II. *ApJS*, 234, 34.
- Paxton, B., et al. (2019). MESA: Updates III. *ApJS*, 243, 10.
- Pols, O. R., et al. (1995). Stellar models at low metallicities.
  *MNRAS*, 274, 964.
- Hurley, J. R., Pols, O. R., & Tout, C. A. (2000). Comprehensive
  analytic formulae for stellar evolution. *MNRAS*, 315, 543.
- Eggenberger, P., et al. (2008). GENEC code. *Ap&SS*, 316, 43.
- Siess, L. (2006). STAREVOL. *A&A*, 448, 717.
- Weaver, T. A., Woosley, S. E., & Heger, A. (1978). The KEPLER code.
  *ApJS*, 101, 181.
- Iglesias, C. A., & Rogers, F. J. (1996). Updated OPAL opacities.
  *ApJ*, 464, 943.
- Vink, J. S., de Koter, A., & Lamers, H. J. G. L. M. (2001). Mass
  loss predictions for O and B stars. *A&A*, 369, 574.
- Fragos, T., et al. (2023). POSYDON: Binary population synthesis.
  *ApJS*, 264, 45.
- Choi, J., et al. (2016). MESA Isochrones and Stellar Tracks (MIST).
  *ApJ*, 823, 102.

### Web resources
- mesa.sourceforge.net; posydon.org; compas.science; startrack
  documentation.

## 14. Glossary

- **Henyey method** — simultaneous linearized solution of stellar
  structure equations.
- **MLT** — mixing-length theory for convection.
- **Overshoot** — convective penetration beyond formal boundary.
- **Equation of state (EOS)** — P(ρ,T,composition).
- **Opacity** — radiative absorption coefficient κ.
- **Nuclear network** — coupled reaction-rate equations.
- **Common envelope** — phase where companion is engulfed.
- **Population synthesis** — Monte Carlo integration of stellar
  tracks.
- **Isochrone** — locus of constant-age stellar models.
- **Asteroseismology** — study of stellar oscillations.
- **MESA** — Modules for Experiments in Stellar Astrophysics.
- **Roche lobe** — equipotential surface defining mass-transfer onset.

## 15. Equation and Symbol Index

- Mass conservation: dm/dr = 4πr²ρ; dr/dm = 1/(4πr²ρ).
- Hydrostatic equilibrium: dP/dr = −Gmρ/r²; dP/dm = −Gm/(4πr⁴).
- Radiative transport: dT/dr = −(3κρ/16σT³)(L_r/4πr²).
- Energy generation: dL_r/dm = ε_nuc − ε_ν − ε_grav.
- Ideal gas + radiation EOS: P = ρkT/(μm_H) + aT⁴/3.
- Schwarzschild criterion: ∇_rad > ∇_ad → convection.

## 16. Suggested Further Study

- Kippenhahn, Weigert & Weiss (2012) for theory.
- The MESA papers (Paxton et al. 2011–2019) for implementation.
- The POSYDON and COMPAS papers for binary populations.
- The MIST isochrone papers for observational calibration.

======================================================================
APPENDIX A — THE MESA INLIST: A PRACTICAL GUIDE
======================================================================

MESA (Modules for Experiments in Stellar Astrophysics) is the de
facto standard 1-D stellar evolution code. Its Python-based "inlist"
interface controls every aspect of a run.


## Extended Application — Stellar Evolution Codes in Practice

Stellar evolution codes solve the equations of stellar
structure and evolution, predicting the life cycles of stars
from formation to death. They are essential for interpreting
observations and understanding stellar populations.

**The equations** include: (1) hydrostatic equilibrium;
(2) energy transport (radiation or convection); (3) nuclear
reactions; (4) mass loss; and (5) chemical evolution. These
are solved as a function of time for a star of given
initial mass and composition.

**The major codes** include: MESA (Modules for Experiments
in Stellar Astrophysics), GENEC, STAREVOL, and KEPLER. MESA
is the most widely used, providing a flexible framework for
stellar evolution calculations.

**The applications** include: (1) predicting stellar
properties (luminosity, temperature, lifetime); (2)
interpreting observations (isochrones, spectra); (3)
stellar populations (galaxies, clusters); and (4) nucleosynthesis
(element production).

**The challenges** include: (1) the uncertainty in input
physics (opacities, nuclear rates, convection); (2) the
complexity of late evolutionary stages (supernovae,
compact objects); and (3) the need for calibration against
observations.

Stellar evolution codes thus provide the theoretical
foundation for understanding stellar populations and
element production — they are essential tools for
interpreting astronomical observations.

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
