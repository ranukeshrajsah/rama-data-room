---
domain_id: AA-09-141
title: Solar Magnetohydrodynamics
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: solar-physics-agent
keywords: [MHD, solar magnetohydrodynamics, Alfvén waves, magnetic reconnection, flux freezing, solar plasma]
evidence_labels: [THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, DIRECTLY OBSERVED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/09_SOLAR_PHYSICS/solar_magnetohydrodynamics.md
document_type: document
last_reviewed: 2026-11-24
---

# Solar Magnetohydrodynamics

## Abstract

Solar magnetohydrodynamics (MHD) is the study of the Sun's plasma
as a conducting fluid interacting with magnetic fields — the
framework that explains solar activity from sunspots to the solar
wind. The MHD equations combine the Navier-Stokes equations of fluid
dynamics with Maxwell's equations of electromagnetism, treating the
solar plasma as a single conducting fluid. Key concepts include flux
freezing, Alfvén waves, magnetic reconnection, and the solar dynamo.
This treatise covers the MHD equations, their application to solar
physics, wave modes, reconnection, and numerical simulations.

## 1. Definition and scope

This domain covers solar magnetohydrodynamics: the MHD description
of the solar plasma, the governing equations, wave modes (Alfvén,
fast, slow), magnetic reconnection, flux freezing, and numerical
simulations. It provides the theoretical framework for understanding
solar activity. Specific applications (dynamo, flares, CMEs) are
treated in sibling domains (`solar_magnetic_fields.md`,
`solar_flares.md`, `coronal_mass_ejections.md`).

## 2. Historical origins

- **Faraday (1831)**: discovered electromagnetic induction; foundation
  of MHD.
- **Alfvén (1942)**: predicted Alfvén waves; Nobel Prize 1970 for
  MHD work.
- **Parker (1955)**: developed dynamo theory; introduced α-Ω dynamo.
- **Sweet (1958)** and **Petschek (1964)**: reconnection models.
- **Schlüter & Biermann (1950)**: first application of MHD to solar
  physics (coronal streamers).
- **Hansen, Schatten, Svalgaard (1970s)**: early MHD solar wind models.
- **Dikpati, Charbonneau, Rempel (2000s–present)**: modern MHD
  simulations of dynamo, flares, CMEs.
- **Bifrost, MURaM, MAS (2000s–present)**: state-of-the-art 3D MHD
  codes for solar atmosphere and corona.

## 3. Development of understanding

MHD was developed in the 1940s–1950s by Alfvén and others. Its
application to solar physics began with Schlüter & Biermann's
coronal streamer model and Parker's dynamo theory. The development
of computers enabled numerical MHD simulations, which now reproduce
solar phenomena from granulation to CMEs. Modern codes (Bifrost,
MURaM, MAS) simulate the solar atmosphere self-consistently with
magnetism.

## 4. Fundamental physical principles

1. **MHD approximation.** The solar plasma is a conducting fluid;
   treat ions and electrons as a single fluid with charge neutrality.
2. **Flux freezing.** In ideal MHD (η = 0), magnetic field lines
   are frozen into the plasma; they move with the fluid.
3. **Lorentz force.** The magnetic field exerts force on plasma:
   F = J×B = (∇×B)×B/μ₀.
4. **Alfvén waves.** Transverse waves propagating along field lines;
   speed v_A = B/√(μ₀ρ).
5. **Magnetic reconnection.** When field lines of opposite polarity
   meet, they reconnect; releases magnetic energy.
6. **Dynamo action.** Fluid motion generates and sustains magnetic
   fields; the solar dynamo operates at the tachocline.

## 5. Mathematical foundations

### 5.1 MHD equations

**Mass conservation:**
$$\frac{\partial \rho}{\partial t} + \nabla\cdot(\rho\mathbf{v}) = 0$$

**Momentum equation:**
$$\rho\frac{D\mathbf{v}}{Dt} = -\nabla p + \frac{1}{\mu_0}(\nabla\times\mathbf{B})\times\mathbf{B} + \rho\mathbf{g} + \mathbf{F}_{\rm visc}$$

**Induction equation:**
$$\frac{\partial \mathbf{B}}{\partial t} = \nabla\times(\mathbf{v}\times\mathbf{B}) + \eta\nabla^2\mathbf{B}$$

**Energy equation:**
$$\frac{\rho^\gamma}{\gamma-1}\frac{D}{Dt}\left(\frac{p}{\rho^\gamma}\right) = \mathbf{J}\cdot\mathbf{E} + \text{heating terms}$$

**Divergence-free condition:**
$$\nabla\cdot\mathbf{B} = 0$$

### 5.2 Alfvén wave speed

$$v_A = \frac{B}{\sqrt{\mu_0\rho}}$$
For B = 0.3 T (3000 G), ρ = 10⁻⁴ kg m⁻³ (photosphere): v_A =
0.3/√(1.257×10⁻⁶ × 10⁻⁴) = 0.3/√(1.257×10⁻¹⁰) = 0.3/1.12×10⁻⁵ ≈
2.7×10⁴ m s⁻¹ = 27 km s⁻¹.

### 5.3 Plasma beta

$$\beta = \frac{p_{\rm gas}}{p_{\rm mag}} = \frac{2\mu_0 p}{B^2}$$
β ≫ 1: gas pressure dominates; β ≪ 1: magnetic field dominates.
In corona, β ~ 0.01–0.1; in photosphere, β ~ 1–10.

### 5.4 Magnetic Reynolds number

$$R_m = \frac{UL}{\eta} = \frac{\mu_0 U L}{\eta_m}$$
For the Sun, R_m ~ 10⁸–10¹⁰; flux freezing excellent except in
current sheets.

### 5.5 Alfvén wave dispersion relation

For parallel propagation:
$$\omega^2 = k^2 v_A^2$$
ω = kv_A; phase and group speed = v_A.

### 5.6 Fast and slow magnetosonic waves

Fast mode: compressional, propagates perpendicular and parallel;
speed ~max(v_A, c_s). Slow mode: compressional, propagates along
field lines; speed ~min(v_A, c_s).

Worked example — Alfvén speed in corona: B = 0.01 T (100 G),
ρ = 10⁻¹⁰ kg m⁻³: v_A = 0.01/√(1.257×10⁻⁶ × 10⁻¹⁰) = 0.01/√(1.257×10⁻¹⁶)
= 0.01/1.12×10⁻⁸ = 8.9×10⁵ m s⁻¹ = 890 km s⁻¹ — typical coronal
Alfvén speed.

## 6. Physical mechanisms

### 6.1 Flux freezing

- In ideal MHD, magnetic field lines move with plasma.
- Plasma can move along field lines freely; perpendicular motion
  drags field lines.
- Violated in current sheets where reconnection occurs.

### 6.2 Alfvén waves

- Transverse waves along field lines; restore force is magnetic
tension.
- Carry energy and momentum; may heat corona and accelerate solar
  wind.
- Observed in spicules, fibrils, coronal loops.

### 6.3 Fast and slow magnetosonic waves

- Fast mode: compressional; propagates in all directions; may
  steepen into shocks.
- Slow mode: compressional along field lines; may form shocks;
  observed in coronal loops.

### 6.4 Magnetic reconnection

- When oppositely directed field lines meet, they reconnect.
- Releases magnetic energy; drives flares and CMEs.
- Sweet-Parker: slow reconnection; Petschek: fast reconnection;
  plasmoid-mediated: fast reconnection.
- Reconnection rate depends on resistivity and geometry.

### 6.5 Dynamo action

- Fluid motion generates magnetic field; α-Ω dynamo at tachocline.
- Differential rotation stretches poloidal → toroidal; helical
  turbulence regenerates poloidal.
- Babcock-Leighton mechanism: surface flux transport.

### 6.6 Flux emergence

- Buoyant magnetic flux tubes rise through convection zone.
- Emerge at photosphere as bipolar active regions.
- Twisted tubes may form flux ropes that erupt as CMEs.

## 7. Classification systems

- By wave mode: Alfvén, fast magnetosonic, slow magnetosonic.
- By plasma beta: high-β (gas dominated), low-β (magnetic dominated).
- By regime: ideal MHD (frozen-in), resistive MHD (diffusion),
  Hall MHD, two-fluid MHD.
- By application: dynamo, flares, CMEs, solar wind, coronal heating.
- By numerical method: finite difference, finite volume, spectral,
  particle-in-cell.

## 8. Observational evidence

- **Magnetograms**: photospheric magnetic field measurements.
  DIRECTLY OBSERVED.
- **Spectropolarimetry**: Zeeman and Hanle effects; field strength
  and direction. DIRECTLY OBSERVED.
- **EUV/X-ray imaging**: coronal structure traces magnetic field.
  DIRECTLY OBSERVED (emission) / OBSERVATIONALLY INFERRED (field).
- **Radio bursts**: gyrosynchrotron emission from energetic
  electrons in magnetic fields. DIRECTLY OBSERVED.
- **Alfvén waves**: transverse oscillations in spicules, fibrils,
  coronal loops. DIRECTLY OBSERVED.
- **Reconnection signatures**: flare ribbons, EUV brightenings,
  jet dynamics. DIRECTLY OBSERVED.
- **In-situ measurements**: solar wind magnetic field, switchbacks.
  DIRECTLY OBSERVED.

## 9. Experimental methods

- **Magnetography**: full-disk and high-resolution field measurements.
- **Spectropolarimetry**: Zeeman and Hanle effects.
- **EUV/X-ray imaging**: coronal structure.
- **Radio observations**: gyrosynchrotron, plasma emission.
- **In-situ measurements**: solar wind plasma and fields.
- **Numerical simulations**: 3D MHD codes.
- **Laboratory plasma experiments**: scaled MHD experiments.

## 10. Instrumentation and measurement

- **SDO/HMI**: vector magnetograms; full-disk.
- **Hinode/SOT**: high-resolution spectropolarimetry.
- **Solar Orbiter/PHI**: high-latitude vector magnetograms.
- **Parker Solar Probe/FIELDS**: in-situ magnetic field.
- **SDO/AIA, Hinode/XRT**: EUV/X-ray imaging.
- **Radio telescopes**: Nobeyama, RATAN, LOFAR, MWA.
- **Numerical codes**: Bifrost, MURaM, MAS, Pencil Code, RAMENS.

## 11. Theoretical models

- **Mean-field dynamo**: α-Ω dynamo; Steenbeck, Krause & Rädler.
- **Babcock-Leighton dynamo**: surface flux transport.
- **Flux transport dynamo**: Charbonneau, Dikpati.
- **3D MHD simulations**: convection zone, dynamo, flares, CMEs.
- **Reconnection models**: Sweet-Parker, Petschek, plasmoid-mediated.
- **Wave heating models**: Alfvén wave heating of corona.

## 12. Important discoveries

- **Alfvén waves**: Alfvén (1942) predicted; Nobel 1970.
- **Flux freezing**: fundamental MHD concept.
- **Solar dynamo**: Parker (1955) developed theory.
- **Reconnection**: Sweet (1958), Petschek (1964) models.
- **Coronal streamers**: Schlüter & Biermann (1950) first MHD
  application.
- **Alfvén waves in solar atmosphere**: observed in spicules,
  fibrils, coronal loops.
- **Switchbacks**: Parker Solar Probe discovered magnetic field
  reversals in solar wind.
- **3D MHD simulations**: reproduce solar phenomena from
  granulation to CMEs.

## 13. Major scientific contributors

Alfvén (MHD waves, Nobel 1970), Parker (dynamo theory), Sweet &
Petschek (reconnection), Schlüter & Biermann (coronal streamers),
Steenbeck (mean-field dynamo), Krause & Rädler (dynamo theory),
Charbonneau (flux transport dynamo), Rempel (MHD simulations),
Gudiksen (Bifrost), Cheung (flux emergence), Aulanier (breakout
model), Török (flux rope models), Shibata (reconnection models).

## 14. Important objects and systems

- Solar plasma: conducting fluid with magnetic fields.
- Magnetic field: generated by dynamo, shapes plasma.
- Alfvén waves: transverse MHD waves.
- Reconnection sites: current sheets.
- Flux ropes: twisted magnetic structures.
- Dynamo: magnetic field generation mechanism.

## 15. Representative case studies

- **Solar dynamo**: α-Ω dynamo at tachocline; explains solar cycle.
- **Coronal heating**: Alfvén wave heating vs. nanoflare heating;
  MHD simulations.
- **Solar flares**: magnetic reconnection drives energy release.
- **CMEs**: flux rope eruption via MHD instabilities.
- **Solar wind acceleration**: MHD models with wave heating.
- **Granulation**: 3D MHD simulations reproduce surface convection.

## 16. Current research

- Dynamo mechanism: which model best reproduces solar cycle?
- Coronal heating: which mechanism dominates?
- Reconnection: fast vs. slow reconnection in solar conditions.
- Wave heating: Alfvén wave dissipation mechanisms.
- Flux emergence: how do flux tubes rise and form active regions?
- CME initiation: which instability dominates?
- Numerical methods: improving MHD codes for solar applications.

## 17. Competing theories / unresolved tensions

- **Dynamo mechanism**: α-Ω vs. Babcock-Leighton vs. distributed.
- **Coronal heating**: wave vs. nanoflare vs. reconnection.
- **Reconnection rate**: Sweet-Parker vs. Petschek vs. plasmoid.
- **CME initiation**: flux rope vs. breakout vs. ideal instability.
- **Solar wind acceleration**: thermal vs. wave vs. magnetic.

## 18. Uncertainties and observational limitations

- MHD is an approximation; two-fluid effects may matter.
- Reconnection occurs at scales below resolution.
- Coronal magnetic field not directly measured.
- Numerical simulations have limited resolution and physics.
- Turbulence is not fully captured.
- Boundary conditions are uncertain.

## 19. Unsolved problems

1. What is the exact dynamo mechanism?
2. What heats the corona?
3. How does magnetic reconnection work in solar conditions?
4. How are particles accelerated in flares?
5. How do CMEs initiate and propagate?
6. How does the solar wind accelerate?

## 20. Interdisciplinary relationships

- Plasma physics: MHD, reconnection, turbulence.
- Fluid dynamics: Navier-Stokes, turbulence.
- Electromagnetism: Maxwell's equations.
- Stellar astrophysics: MHD in other stars.
- Fusion energy: magnetic confinement.
- Geophysics: Earth's magnetic dynamo.
- Space physics: magnetosphere, solar wind.

## 21. Future research directions

- Improved 3D MHD simulations with better physics.
- Machine learning for MHD simulations.
- Higher-resolution observations for validation.
- Multi-scale modeling (from granulation to heliosphere).
- Two-fluid and kinetic effects.
- Connection between simulations and observations.

## 22. Comprehensive synthesis

Solar magnetohydrodynamics is the theoretical framework for
understanding the Sun's magnetic activity. The MHD equations
combine fluid dynamics with electromagnetism, treating the solar
plasma as a conducting fluid. Key concepts — flux freezing, Alfvén
waves, reconnection, dynamo — explain solar phenomena from sunspots
to the solar wind. Modern 3D MHD simulations reproduce solar
phenomena with increasing fidelity, while observations (magnetograms,
EUV imaging, in-situ measurements) provide validation. MHD remains
the primary tool for understanding solar physics and remains an
active area of research.

## 23. Extended physical treatment

### 23.1 Detailed MHD equations

The MHD equations describe the solar plasma as a single conducting
fluid. In conservative form:

**Mass conservation:**
$$\frac{\partial\rho}{\partial t} + \nabla\cdot(\rho\mathbf{v}) = 0$$

**Momentum equation:**
$$\rho\frac{D\mathbf{v}}{Dt} = -\nabla p + \frac{1}{\mu_0}(\nabla\times\mathbf{B})\times\mathbf{B}
+ \rho\mathbf{g} + \mathbf{F}_{\rm visc}$$

The Lorentz force (∇×B)×B/μ₀ can be decomposed into magnetic pressure
(−∇(B²/2μ₀)) and tension ((B·∇)B/μ₀) terms.

**Induction equation:**
$$\frac{\partial\mathbf{B}}{\partial t} = \nabla\times(\mathbf{v}\times\mathbf{B})
+ \eta\nabla^2\mathbf{B}$$

The first term is flux freezing (ideal MHD); the second is resistive
diffusion. In the Sun, magnetic Reynolds number R_m ~ 10⁸–10¹⁰, so
flux freezing is excellent except in current sheets.

**Energy equation:**
$$\frac{\rho^\gamma}{\gamma-1}\frac{D}{Dt}\left(\frac{p}{\rho^\gamma}\right)
= \mathbf{J}\cdot\mathbf{E} + Q_{\rm rad} + Q_{\rm cond} + Q_{\rm heat}$$

**Constraints:** ∇·B = 0 (no magnetic monopoles); ∇·v relates to
compressibility.

### 23.2 Detailed wave modes

Three MHD wave modes propagate in magnetized plasma:

**Alfvén waves:**
- Transverse; propagate along field lines
- Restoring force: magnetic tension
- Speed: v_A = B/√(μ₀ρ) ~ 100–2000 km s⁻¹ in corona
- Incompressible; no density perturbation
- Observed in spicules, fibrils, coronal loops

**Fast magnetosonic waves:**
- Compressional; propagate in all directions
- Speed: ~max(v_A, c_s) ~ 500–3000 km s⁻¹ in corona
- May steepen into shocks; observed in flares, CMEs

**Slow magnetosonic waves:**
- Compressional; propagate along field lines
- Speed: ~min(v_A, c_s) ~ 100–500 km s⁻¹ in corona
- Observed in coronal loops; may be heated

### 23.3 Detailed magnetic reconnection

Reconnection changes magnetic field topology, releasing energy:

**Sweet-Parker model:**
- Thin current sheet; slow reconnection
- Rate: v_rec ~ v_A/√R_m ~ 1–10 m s⁻¹
- Too slow for flare timescales (~minutes)

**Petschek model:**
- Fast reconnection; rate ~v_A ln R_m ~ 10–100 km s⁻¹
- Requires specific geometry (X-point with slow-mode shocks)

**Plasmoid-mediated reconnection:**
- Current sheet breaks into islands; each reconnection fast
- Rate ~0.01–0.1 v_A; consistent with flare observations
- Observed in simulations; possibly in observations

**Turbulent reconnection:**
- MHD turbulence enhances reconnection
- Rate ~0.001–0.01 v_A; stochastic

### 23.4 Detailed flux freezing and its breakdown

In ideal MHD, magnetic field lines are frozen into plasma:

$$\frac{D\mathbf{B}}{Dt} = (\mathbf{B}\cdot\nabla)\mathbf{v}
- \mathbf{B}(\nabla\cdot\mathbf{v})$$

Flux freezing holds when R_m ≫ 1. It breaks down in:

- **Current sheets**: thin layers where field gradients large;
  reconnection occurs.
- **Magnetic nulls**: where B = 0; topology changes.
- **Separatrices**: boundaries between different field topologies.
- **Reconnection sites**: flare ribbons, CME current sheets.

### 23.5 Detailed dynamo in MHD

The solar dynamo generates magnetic field via MHD induction:

$$\frac{\partial\mathbf{B}}{\partial t} = \nabla\times(\mathbf{v}\times\mathbf{B})
+ \eta\nabla^2\mathbf{B}$$

For mean-field dynamo, decompose into mean field ⟨B⟩ and
fluctuations B′; the α-effect arises from helical turbulence:

$$\langle\mathbf{v}'\times\mathbf{B}'\rangle = \alpha\langle\mathbf{B}\rangle
- \eta_t(\nabla\times\langle\mathbf{B}\rangle)$$

The α-Ω dynamo: Ω effect (differential rotation) amplifies toroidal
field; α effect regenerates poloidal. Operates at tachocline.

### 23.6 Detailed MHD simulations

Modern MHD codes simulate solar phenomena:

- **Bifrost** (Gudiksen): radiative MHD; chromosphere/corona;
  wave heating.
- **MURaM** (Rempel, Stein): photosphere; granulation, sunspots.
- **MAS** (Mikic, Linker): corona; solar wind; CME propagation.
- **Pencil Code**: general MHD; dynamo, turbulence.
- **RAMENS** (Iijima): radiative MHD; chromosphere.

Challenges: resolving small scales, capturing all physics
(radiation, conduction, reconnection, turbulence), computational
cost.

### 23.7 Detailed MHD in solar wind

The solar wind is a super-Alfvénic MHD flow:

- **Frozen-in field**: IMF carried by solar wind; forms Parker
  spiral.
- **MHD waves**: Alfvén waves propagate; may heat/accelerate wind.
- **Shocks**: fast wind overtakes slow; CIRs; CME-driven shocks.
- **Turbulence**: solar wind is turbulent; cascade to small scales.
- **Reconnection**: in heliosphere; CME interactions; switchbacks.

### 23.8 Detailed MHD limitations

MHD is an approximation; limitations:

- **Two-fluid effects**: ions and electrons decouple; matter in
  partially ionized plasma.
- **Kinetic effects**: particle distributions non-Maxwellian;
  reconnection physics.
- **Turbulence**: unresolved; subgrid models required.
- **Radiation**: optically thin; complex line transfer.
- **Boundary conditions**: uncertain; affect solutions.

### 23.9 Detailed MHD observations

MHD predictions tested by:

- **Magnetograms**: photospheric field; boundary conditions.
- **EUV/X-ray imaging**: coronal structure; field topology.
- **Radio bursts**: gyrosynchrotron; field strength.
- **In-situ**: solar wind plasma and field.
- **Alfvén waves**: transverse oscillations observed.
- **Reconnection signatures**: flare ribbons, EUV brightenings.

## 27. Characteristic dimensionless numbers

MHD regimes in the Sun are classified by dimensionless numbers that
compare competing physical processes. The **Reynolds number**
Re = UL/ν compares inertial to viscous forces; in the solar
convection zone Re ~ 10^10–10^12, making the flow essentially
inviscid on large scales and placing the dynamics in the
high-Reynolds-number turbulent regime. The **magnetic Reynolds
number** Rm = UL/η (η = magnetic diffusivity) compares advection
to Ohmic diffusion; in the convection zone Rm ~ 10^4–10^5, while
in the radiative interior Rm ~ 10^2–10^3, and in the corona
Rm → ∞ (collisionless plasma). The **Lundquist number** S =
μ₀LV_A/η = Rm (for Alfvén-speed scaling) measures the ratio of
Alfvén crossing time to resistive diffusion time; in the corona
S ~ 10^12–10^14, which makes Sweet–Parker reconnection absurdly
slow and forces the adoption of faster reconnection mechanisms.
The **plasma beta** β = p_gas/p_mag = 2μ₀p/B² measures the
relative importance of gas and magnetic pressure: β >> 1 in the
convection zone (gas-dominated, magnetic field is passive),
β ~ 1 in the photosphere/chromosphere (equipartition), and β << 1
in the corona (magnetically dominated, plasma is forced to follow
field lines). The **Alfvén Mach number** M_A = v/v_A compares flow
speed to Alfvén speed; sub-Alfvénic flows (M_A < 1) dominate the
corona and magnetosphere, while super-Alfvénic flows characterize
the solar wind beyond the Alfvén surface (~10–20 R_sun). The
**Mach number** M = v/c_s compares flow speed to sound speed.
These numbers define the MHD regimes: the convection zone is a
high-β, high-Re, turbulent dynamo; the corona is a low-β,
high-S, force-free magnetic structure; and the solar wind is a
super-Alfvénic, supersonic expansion.

## 28. MHD wave modes in the solar atmosphere

The solar atmosphere supports a rich spectrum of MHD waves that
carry energy and momentum and provide diagnostics of the plasma.
In the low-β corona, the **shear Alfvén wave** — transverse
displacement of field lines propagating at the Alfvén speed
v_A = B/√(μ₀ρ) — is the fundamental mode; it does not compress the
plasma and is therefore invisible in intensity but observable in
velocity and magnetic-field perturbations. **Magnetoacoustic
waves** (fast and slow modes) involve both magnetic and gas
pressure; the fast mode propagates isotropically and can be
reflected/refracted by magnetic structures, while the slow mode
is guided along field lines and can steepen into shocks. In flux
tubes, the **kink mode** (m = 1 transverse displacement) and
**sausage mode** (m = 0 radial expansion/contraction) are the
body modes; kink waves are observed as transverse oscillations
of coronal loops and are a candidate mechanism for coronal
heating. **Torsional Alfvén waves** — azimuthal twisting
propagating along flux tubes — are generated by photospheric
vortex motions and may carry significant energy into the corona.
**Slow magnetoacoustic waves** produce the observed ~3-minute and
~5-minute oscillations in the chromosphere and transition region
and are visible as propagating intensity disturbances in EUV.
The dispersion relations for these modes — ω² = k²v_A² for
Alfvén waves, ω² = k²(c_s² + v_A²) for fast modes, ω² = k²v_A²cos²θ
for slow modes — define their propagation characteristics and
are directly tested by observations of coronal loops, spicules,
and the quiet-Sun corona.

## 29. Magnetic reconnection: theory and application

Magnetic reconnection — the topological rearrangement of magnetic
field lines that converts magnetic energy into kinetic and thermal
energy — is the fundamental energy-release mechanism for solar
flares, CMEs, and coronal heating. The classical **Sweet–Parker
model** treats reconnection as a steady-state diffusion process
in a current sheet of length L and width δ; it predicts a
reconnection rate M_A ~ S^{-1/2} ~ 10^{-6} for coronal parameters,
farc too slow to explain flare timescales (minutes). The
**Petschek model** introduces slow-mode shocks that accelerate
the outflow and raise the rate to M_A ~ 1/ln S ~ 0.01–0.1, still
marginal for the fastest events. Modern theory recognizes that
reconnection is **collisionless** in the corona and proceeds
through **Hall reconnection** (two-fluid effects on ion scales),
**plasmoid-mediated reconnection** (secondary tearing islands that
fragment the current sheet and produce bursty, fast energy release),
and **turbulent reconnection** (stochastic field-line wandering
that broadens the diffusion region). Observations from SDO/AIA,
IRIS, and ground-based telescopes show flare current sheets with
plasmoid chains, inflow velocities ~10–100 km/s, and outflow
velocities ~100–1000 km/s — DIRECTLY OBSERVED evidence for fast,
turbulent reconnection. The reconnection rate in solar flares
is typically M_A ~ 0.01–0.1, intermediate between Sweet–Parker
and Petschek, and the exact mechanism remains an active research
problem.

## 30. Dynamo theory: from mean-field to Babcock–Leighton

The solar dynamo — the mechanism that generates and sustains the
Sun's magnetic field — is understood through mean-field
magnetohydrodynamics, which separates the field into a large-scale
mean component and small-scale fluctuations. The **α–Ω dynamo**
describes the conversion of poloidal field to toroidal field by
differential rotation (the Ω effect) and the regeneration of
poloidal field from toroidal field by helical turbulence (the α
effect); it produces oscillatory solutions with periods of
decades and is the foundation of solar-cycle theory. The
**Babcock–Leighton mechanism** is a specific realization in which
the poloidal field is regenerated by the decay of tilted bipolar
active regions at the surface: Joy's-law tilts cause net flux of
one polarity to drift poleward and the opposite to drift equatorward,
building the polar field that seeds the next cycle. This
surface-flux-transport (SFT) dynamo is now the leading paradigm
because it naturally explains the observed surface field
evolution, the polar-field–cycle-amplitude correlation, and the
Hale cycle. The tachocline — the thin shear layer at the base of
the convection zone (~0.7 R_sun) where the rotation profile
transitions from differential to solid-body — is the site where
the toroidal field is amplified and stored, and its stability
properties determine whether flux tubes rise coherently to form
sunspots. Mean-field theory provides the mathematical framework;
numerical simulations (e.g., the ASH, Rayleigh, and EULAG codes)
solve the full MHD equations and reproduce many solar-cycle
features, though the precise balance of α-effect, meridional flow,
and flux emergence remains debated.

## 31. MHD turbulence in the solar convection zone

The solar convection zone is a turbulent MHD system with Reynolds
and magnetic Reynolds numbers exceeding 10^10. The turbulence is
anisotropic — rotation and magnetic fields break isotropy, producing
structures elongated along the rotation axis and along field lines.
The **Iroshnikov–Kraichnan** spectrum (E(k) ~ k^{-3/2}) describes
weak MHD turbulence where Alfvén waves dominate; the
**Goldreich–Sridhar** spectrum (E(k) ~ k^{-5/3} perpendicular,
k^{-1} parallel) describes strong MHD turbulence with a critical
balance between Alfvén and nonlinear timescales. Solar observations
of granulation, supergranulation, and the magnetic carpet suggest a
turbulent cascade spanning scales from ~1000 km (granulation) to
the global scale, with energy injected by convection and dissipated
at small scales. The **magnetic carpet** — the ever-present small-scale
magnetic flux at the photospheric surface — is maintained by
continuous flux emergence and cancellation, and its contribution to
the total magnetic energy budget is comparable to that of active
regions despite its small spatial scale. Turbulence also plays a
role in the dynamo: the α-effect is a statistical property of
helical turbulence, and the turbulent diffusivity that transports
flux in flux-transport models is a parameterization of this
unresolved turbulence. Direct numerical simulations of solar
convection (e.g., the ASH code) resolve the largest scales but
must parameterize the smallest, making the connection between
resolved dynamics and subgrid turbulence an active area of research.

## 32. Boundary conditions, initial value problems, and numerical methods

Solar MHD problems are posed as either boundary value problems
(e.g., computing the coronal magnetic field from photospheric
magnetograms) or initial value problems (e.g., simulating flare
evolution). The **potential field source surface (PFSS)** model
extrapolates the photospheric field into the corona assuming a
current-free field below a source surface at ~2.5 R_sun where the
field becomes radial; it is fast and robust but neglects currents
and is therefore inaccurate in active regions. **Nonlinear force-free
field (NLFFF)** extrapolations incorporate the force-free condition
(∇×B = αB) and match observed coronal loops better but require
vector magnetograms and are computationally expensive. **MHD
simulations** solve the full equations on grids or meshes; major
codes include MAS (Magnetohydrodynamic Algorithm outside a Sphere)
for global corona, BATS-R-US for heliosphere, DIP for active-region
flare simulations, and the Pencil Code for turbulence studies.
Numerical challenges include the extreme range of scales (from
photospheric ~100 km to heliospheric ~1 AU), the low-β regime where
magnetic forces dominate and numerical errors can create spurious
flows, and the need for adaptive mesh refinement to resolve current
sheets and shocks. **Reduced-MHD** models simplify the equations by
assuming a strong guide field and are used for wave and turbulence
studies in flux tubes. **Data-driven simulations** assimilate
observed magnetograms and flows as boundary conditions to forecast
coronal evolution; the "Magnetohydrodynamics Around a Sphere"
technique and similar data-constrained models are now used for
event forecasting, though their predictive skill remains limited by
the chaotic nature of the underlying dynamics.

## 33. MHD in the solar wind and heliosphere

The solar wind is a supersonic, super-Alfvénic MHD flow that carries
the Sun's magnetic field into interplanetary space. The **Parker
spiral** — the Archimedean spiral pattern of the IMF formed by the
combination of radial outflow and solar rotation — is the basic
geometry; at 1 AU the spiral angle is ~45°, and the field strength
follows the Parker model B ~ r^{-2} for the radial component and
B ~ r^{-1} for the azimuthal component. **Corotating interaction
regions (CIRs)** form where fast solar-wind streams overtake slow
ones, creating compression regions and forward/reverse shock pairs
that are major drivers of recurrent geomagnetic activity. **CME-driven
shocks** are bow shocks that form when a CME's speed exceeds the
local fast-magnetosonic speed; they accelerate SEPs and compress the
heliosphere ahead of the CME. The **heliospheric current sheet** —
the warped surface separating outward and inward magnetic polarity —
is the large-scale structure that organizes the solar wind into
streams and sectors, and its tilt varies with the solar cycle. MHD
models of the heliosphere (e.g., ENLIL, EUHFORIA, AWSoM) solve the
MHD equations with inner boundary conditions from magnetograms to
predict solar-wind conditions throughout the heliosphere; they are
the operational tools for space-weather forecasting and are
continuously improved by comparison with in-situ measurements from
ACE, DSCOVR, STEREO, Parker Solar Probe, and Solar Orbiter.

## 34. Open problems in solar MHD

The major open problems in solar MHD are: the **dynamo problem**
— how the Sun's magnetic field is generated and sustained, and why
its cycle amplitude varies; the **coronal heating problem** — how
the corona is heated to ~1–2 MK while the photosphere is ~5800 K,
and whether the solution is wave heating, nanoflares, or a
combination; the **flare/CME initiation problem** — what triggers
the sudden release of stored magnetic energy, and whether it is
ideal MHD instability or resistive/turbulent reconnection; and
the **solar wind acceleration problem** — how the corona is heated
and accelerated to supersonic speeds, and whether the fast/slow
wind distinction is primarily thermal or magnetic in origin. These
problems are interconnected: the dynamo generates the field, the
field structures the corona, the corona heats the wind, and the
wind carries the field into the heliosphere. Solving them requires
the full range of MHD tools described here — from mean-field theory
to direct numerical simulation — applied to observations that are
now of unprecedented quality and coverage.

The next decade of solar physics will be defined by the synergy of
these approaches — observations, theory, and simulation — applied to
the Sun's magnetic universe.

It is a field where the equations are known but their solutions are
not, and where every new observation constrains the theory further.

That is what makes it one of the most active and challenging areas
of modern astrophysics.

It remains at the frontier of plasma physics and astrophysics alike.
## 24. Bibliography

### Books
- Stix, M., *The Sun: An Introduction* (Springer, 2nd ed. 2002).
- Priest, E., *Solar Magnetohydrodynamics* (Dordrecht, 1982).
- Boyd, T. J. & Sanderson, J. J., *The Physics of Plasmas*
  (Cambridge, 2003).
- Goedbloed, J. P. & Poedts, S., *Principles of Magnetohydrodynamics*
  (Cambridge, 2004).
- Parker, E. N., *Cosmical Magnetic Fields* (Oxford, 1979).

### Review articles
- Charbonneau, P., "Dynamo models of the solar cycle," Living Rev.
  Sol. Phys. 7, 3 (2010).
- Rempel, M., "Numerical simulations of sunspots," Living Rev. Sol.
  Phys. 9, 2 (2012).
- Gudiksen, B. V., et al., "Numerical simulations of the solar
  atmosphere," in *The Sun* (Cambridge, 2004).
- Shibata, K., & Magara, T., "Solar flares: magnetohydrodynamic
  processes," Living Rev. Sol. Phys. 8, 6 (2011).
- Cranmer, S. R., "Coronal heating by MHD waves," Living Rev. Sol.
  Phys. 6, 3 (2009).

### Original papers
- Alfvén, H., "Existence of electromagnetic-hydrodynamic waves,"
  Nature 150, 405 (1942).
- Parker, E. N., "Hydromagnetic dynamo models," ApJ 122, 293 (1955).
- Sweet, P. A., "The neutral point theory of solar flares,"
  in *Electromagnetic Phenomena in Cosmical Physics* (1958).
- Petschek, H. E., "The mechanism of flares," in *The Physics of
  Solar Flares* (1964).
- Schlüter, A., & Biermann, L., "Strahlungsgürtel und
  Strahlungshülle der Sonne," Z. Naturforsch. 5a, 237 (1950).
- Stein, R. F., & Nordlund, Å., "Simulations of solar granulation,"
  ApJ 499, 914 (1998).
- Gudiksen, B. V., & Nordlund, Å., "An extended numerical study
  of the solar chromosphere," ApJ 618, 1020 (2005).
- Rempel, M., et al., "Numerical simulations of quiet Sun
  magnetoconvection," ApJ 691, 640 (2009).
- Török, T., & Kliem, B., "Confined and eruptive filament
  eruptions and coronal mass ejections," A&A 406, 1043 (2003).
- Manchester, W. B., et al., "Three-dimensional MHD simulations of
  coronal mass ejections," ApJ 622, 1225 (2005).

### Mission documents / data releases
- SDO/HMI data via JSOC.
- Hinode/SOT data via JAXA/NAOJ.
- Solar Orbiter/PHI data via ESA.
- Parker Solar Probe/FIELDS data via NASA.
- Numerical simulation data via respective collaborations.

### Web resources
- Living Reviews in Solar Physics; MHD simulation codes websites;
  NASA Heliophysics Science Division.

## 24. Glossary

- **MHD**: magnetohydrodynamics; study of conducting fluids with
  magnetic fields.
- **Flux freezing**: magnetic field lines frozen into plasma.
- **Alfvén wave**: transverse MHD wave along field lines.
- **Fast magnetosonic wave**: compressional wave; all directions.
- **Slow magnetosonic wave**: compressional wave along field lines.
- **Reconnection**: change in magnetic field topology releasing
  energy.
- **Plasma beta**: ratio of gas to magnetic pressure.
- **Magnetic Reynolds number**: R_m = UL/η; ratio of advection to
  diffusion.
- **Dynamo**: mechanism generating magnetic field from fluid motion.
- **Flux rope**: twisted magnetic structure.
- **Lorentz force**: J×B force on plasma.

## 25. Equation and symbol index

- ∂ρ/∂t + ∇·(ρv) = 0 — mass conservation
- ρDv/Dt = −∇p + (∇×B)×B/μ₀ + ρg — momentum equation
- ∂B/∂t = ∇×(v×B) + η∇²B — induction equation
- v_A = B/√(μ₀ρ) — Alfvén speed
- β = 2μ₀p/B² — plasma beta
- R_m = UL/η — magnetic Reynolds number
- ω² = k²v_A² — Alfvén wave dispersion

Symbols: ρ (density, kg m⁻³), v (velocity, m s⁻¹), p (pressure, Pa),
B (magnetic field, T), μ₀ (permeability), η (magnetic diffusivity,
m² s⁻¹), g (gravity), J (current density), E (electric field),
ω (angular frequency), k (wavenumber), R_m (magnetic Reynolds
number), β (plasma beta), v_A (Alfvén speed).

## 26. Suggested further study

- Stix (2002) for general solar physics.
- Priest (1982) for solar MHD.
- Boyd & Sanderson (2003) for plasma physics.
- Charbonneau (2010) for dynamo review.
- Rempel (2012) for MHD simulations.

