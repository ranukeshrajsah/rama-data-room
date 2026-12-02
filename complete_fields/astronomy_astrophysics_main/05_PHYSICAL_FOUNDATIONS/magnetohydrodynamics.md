---
domain_id: AA-05-064
title: Magnetohydrodynamics
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-physical-foundations
evidence_labels: [EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/05_PHYSICAL_FOUNDATIONS/magnetohydrodynamics.md
document_type: document
last_reviewed: 2026-11-24
---

# Magnetohydrodynamics

## Abstract

Magnetohydrodynamics (MHD) is the single-fluid description of a
conducting plasma coupled to magnetic fields — the workhorse theory of
astrophysical magnetism. It treats the plasma as a continuous,
electrically conducting fluid whose magnetic field is frozen into the
motion (Alfvén's theorem) and which obeys a coupled set of equations
for mass, momentum, energy, induction, and Ampère's law. This
treatise develops the MHD equations from first principles, the
magnetic-field evolution equation and flux freezing, the three
fundamental MHD wave modes, magnetic forces and stresses, magnetic
reconnection and instabilities, dynamo theory, and the astronomical
applications: solar magnetism, stellar dynamos, accretion disks,
cosmic magnetic fields, and relativistic MHD jets. Constants follow
CODATA 2018/2022.

**Keywords:** MHD, Alfvén theorem, frozen-in flux, induction
equation, Alfvén waves, magnetosonic waves, dynamo, magnetic
reconnection, magnetorotational instability, cosmic magnetism.

## 1. Definition and scope

MHD applies when a plasma is sufficiently collisional or the scales are
sufficiently large that electrons and ions move together — the
single-fluid limit of plasma physics (`plasma_physics.md`, AA-05-063).
Formally valid when the ion gyro-radius and ion skin depth are small
compared with gradient scales, and the plasma frequency is high enough
that charge separation is negligible (quasineutrality).

Scope: non-relativistic MHD is the classical theory; relativistic MHD
(RMHD) extends it to $v \sim c$ flows (jets, GRBs); Hall MHD and
two-fluid MHD treat regimes where ions and electrons decouple.

## 2. Historical origins and development

The theory was founded by Hannes Alfvén (Nobel Prize 1970) in the
1940s, who showed that magnetic fields in a conducting fluid behave as
if frozen into the flow and that transverse waves propagate along field
lines. Early work by Cowling, Chandrasekhar (his 1961 monograph
*Hydrodynamic and Hydromagnetic Stability* remains definitive), and
Lighthill developed the stability theory. The Space Age brought direct
confirmation: in-situ measurements of the interplanetary magnetic field
(Mariner 2, 1962), Earth's magnetosphere, and later solar missions.
Modern MHD is central to solar physics, stellar dynamos, accretion
disk theory, and galaxy formation.

## 3. Fundamental principles

### 3.1 The MHD equations

The complete set consists of the fluid equations plus Maxwell's
equations in the MHD approximation (displacement current neglected):

**Mass continuity:**

$$\frac{\partial\rho}{\partial t} + \nabla\cdot(\rho\vec v) = 0.$$

**Momentum:**

$$\rho\frac{D\vec v}{Dt} = -\nabla p + \frac{1}{\mu_0}(\nabla\times\vec B)
\times\vec B - \rho\nabla\Phi + \nabla\cdot\boldsymbol{\sigma},$$

where $D/Dt = \partial/\partial t + \vec v\cdot\nabla$ is the
material derivative, $\Phi$ is the gravitational potential, and
$\boldsymbol{\sigma}$ the viscous stress. The magnetic force per unit
volume can be written as the divergence of the Maxwell stress tensor:

$$\frac{1}{\mu_0}(\nabla\times\vec B)\times\vec B =
-\nabla\left(\frac{B^2}{2\mu_0}\right) + \frac{1}{\mu_0}
(\vec B\cdot\nabla)\vec B.$$

The first term is magnetic pressure $p_B = B^2/(2\mu_0)$; the second is
the magnetic tension along field lines. Together they show that field
lines behave like elastic strings under tension plus a pressure.

**Induction equation:**

$$\frac{\partial\vec B}{\partial t} = \nabla\times(\vec v\times\vec B)
+ \eta\nabla^2\vec B,$$

where $\eta = 1/(\mu_0\sigma)$ is the magnetic diffusivity and
$\sigma$ the electrical conductivity. For $\eta \to 0$ (ideal MHD),
this is equivalent to flux freezing.

**Divergence-free constraint:**

$$\nabla\cdot\vec B = 0,$$

no magnetic monopoles.

**Energy:**

$$\frac{\partial}{\partial t}\left(\frac{B^2}{2\mu_0} +
\rho e + \frac12\rho v^2\right) + \nabla\cdot\left[\vec v\left(
\frac{B^2}{2\mu_0} + \rho e + p + \frac12\rho v^2\right)
- \frac{1}{\mu_0}\vec B(\vec v\cdot\vec B)\right] = 0,$$

for ideal MHD (conservation of total energy: kinetic + thermal +
magnetic + gravitational).

### 3.2 Alfvén's frozen-in theorem

For ideal MHD ($\eta = 0$, infinite conductivity), the flux through any
surface moving with the fluid is constant. Equivalently, field lines
are material lines: plasma can move along field lines but not across
them. This follows directly from the induction equation; taking the
flux through a comoving surface gives
$d\Phi/dt = 0$.

**Consequence:** magnetic topology is preserved in ideal MHD; field
lines cannot break or reconnect — reconnection requires finite
resistivity or non-ideal effects (see §5).

### 3.3 The magnetic Reynolds number

The ratio of induction to diffusion is the magnetic Reynolds number

$$Re_M = \frac{UL}{\eta} = \mu_0\sigma U L.$$

For $Re_M \gg 1$ flux freezing holds; for $Re_M \ll 1$ the field
diffuses freely. In most astrophysical contexts $Re_M$ is enormous
($10^8$–$10^{20}$), making ideal MHD an excellent approximation —
which is why reconnection (requiring $Re_M \sim 1$ locally) is
paradoxical and interesting.

## 4. MHD waves

Linearizing the MHD equations about a uniform equilibrium gives three
wave modes:

### 4.1 Alfvén waves

Transverse waves propagating along the background field
$\vec B_0$ at the Alfvén speed

$$v_A = \frac{B_0}{\sqrt{\mu_0\rho}}.$$

They are incompressible ($\nabla\cdot\vec v = 0$), with
$\delta\vec v \perp \vec B_0$ and $\delta\vec B \perp \vec B_0$,
related by $\delta B/B_0 = -\delta v/v_A$. Alfvén waves carry energy
along field lines and are the primary mechanism for transporting
magnetic energy in stellar coronae, magnetospheres, and accretion
disks.

**Worked example:** in the solar corona, $B \sim 10$ G $= 10^{-3}$ T,
$n \sim 10^8$ cm⁻³ $= 10^{14}$ m⁻³, $\rho \approx n m_p =
1.67\times10^{-13}$ kg m⁻³. Then
$v_A = 10^{-3}/\sqrt{(4\pi\times10^{-7})(1.67\times10^{-13})}
= 10^{-3}/\sqrt{2.1\times10^{-19}} = 10^{-3}/4.58\times10^{-10}
\approx 2.2\times10^6$ m/s $\approx 2200$ km/s.
This exceeds the sound speed ($c_s \sim 150$ km/s at $10^6$ K) —
coronal dynamics are magnetically dominated (low plasma beta).

### 4.2 Magnetosonic waves

Compressional waves combining gas pressure and magnetic pressure:
- **Fast magnetosonic:** compresses both plasma and field; speed
  $c_f = \sqrt{(c_s^2 + v_A^2)/2 + \sqrt{(c_s^2+v_A^2)^2/4 -
  c_s^2 v_A^2 \cos^2\theta}}$.
- **Slow magnetosonic:** gas-pressure dominated; speed
  $c_s \lesssim c_{slow} \lesssim v_A$ depending on angle.

The angle $\theta$ between wavevector and $\vec B_0$ determines the
mixing; at $\theta = 0$ the fast mode is purely Alfvénic and the slow
mode is purely acoustic.

### 4.3 Plasma beta

The ratio of thermal to magnetic pressure

$$\beta = \frac{p}{B^2/(2\mu_0)} = \frac{2\mu_0 p}{B^2}$$

organizes MHD regimes: $\beta \ll 1$ — magnetic pressure dominates
(coronae, magnetospheres); $\beta \gg 1$ — gas pressure dominates
(stellar interiors, dense ISM); $\beta \sim 1$ — equipartition
(common in ISM, ICM).

## 5. Magnetic forces and stresses in detail

The Lorentz force density $\vec f_L = \vec J\times\vec B$ (with
$\vec J = \nabla\times\vec B/\mu_0$ from Ampère's law) has two
components: magnetic pressure $-\nabla(B^2/2\mu_0)$ pushing field lines
apart, and magnetic tension $(\vec B\cdot\nabla)\vec B/\mu_0$ pulling
them straight. These forces:

- Confine plasma (magnetic bottles, tokamaks, stellar magnetospheres).
- Drive outflows (magnetic pressure gradients accelerate winds and
  jets).
- Transport angular momentum (magnetic stresses in disks and stars).
- Heat plasma (reconnection, wave damping).

## 6. Magnetic reconnection and instabilities

### 6.1 Reconnection

When oppositely directed field lines are brought together, they can
reconnect — changing topology and releasing magnetic energy. The
classical Sweet–Parker model gives reconnection rate
$v_{\rm in}/v_A \sim S^{-1/2}$, too slow for solar flares; modern
simulations show plasmoid-mediated "fast" reconnection with rate
$\sim 0.01$–$0.1\,v_A$ independent of $S$ [STRONGLY SUPPORTED
INCOMPLETE — the collisionless regime remains debated]. Reconnection
drives solar flares, coronal mass ejections, magnetospheric
substorms, and possibly particle acceleration in jets.

### 6.2 Key instabilities

- **Kink instability:** twisted flux tubes become unstable when the
  twist exceeds a critical value — relevant for solar filaments,
  coronal loops, and jet stability.
- **Tayler instability:** toroidal fields in stars are unstable to
  non-axisymmetric perturbations — limits stellar magnetic field
  strength.
- **Magnetorotational instability (MRI):** weak magnetic fields in
  differentially rotating disks are unstable to axisymmetric
  perturbations, generating turbulence and transporting angular
  momentum. The instability criterion (Balbus–Hawley 1991) is
  $d\Omega^2/dr < 0$ for a weakly magnetized disk. This is likely the
  dominant viscosity source in accretion disks [MULTI-OBSERVATION
  SUPPORTED].
- **Parker instability (magnetic buoyancy):** magnetic pressure
  supports plasma against gravity; when $B^2/(8\pi) \gtrsim$ gas
  pressure the field rises — important in stellar interiors and ISM.
- **Rayleigh–Taylor and Kelvin–Helmholtz:** standard fluid
  instabilities modified by magnetic fields.

## 7. Dynamo theory

Astrophysical magnetic fields are generated and sustained by dynamo
action — the conversion of kinetic energy (rotation, convection) into
magnetic energy. The induction equation with a velocity field
$\vec v$ and turbulent EMF $\mathcal{E} = \langle\delta\vec v\times
\delta\vec B\rangle$ gives the mean-field dynamo equation:

$$\frac{\partial\langle\vec B\rangle}{\partial t} =
\nabla\times(\langle\vec v\rangle\times\langle\vec B\rangle +
\mathcal{E}) + \eta\nabla^2\langle\vec B\rangle,$$

with $\mathcal{E} = \alpha\langle\vec B\rangle - \beta\nabla\times
\langle\vec B\rangle$ in the simplest closure (the $\alpha$–$\omega$
dynamo). The $\alpha$ effect (helical turbulence) regenerates poloidal
field from toroidal; differential rotation ($\omega$ effect)
regenerates toroidal from poloidal. This explains:

- The solar 22-year magnetic cycle (Babcock–Leighton dynamo).
- Galactic magnetic fields (~μG, coherent on kpc scales).
- Stellar magnetic fields and activity cycles.

Dynamo saturation (how fields reach observed strengths) remains an
active area [STRONGLY SUPPORTED INCOMPLETE].

## 8. Astronomical applications

1. **Solar physics:** sunspots are magnetic flux concentrations
   ($B \sim 3000$ G); the solar wind carries the interplanetary
   magnetic field; coronal loops are confined by magnetic tension;
   flares and CMEs release magnetic energy; the solar dynamo drives
   the 11/22-year cycle. SOHO, SDO, Parker Solar Probe, and Solar
   Orbiter provide direct MHD tests.
2. **Stellar magnetism:** convective envelopes + rotation generate
   magnetic fields via dynamo; Ap/Bp stars have fossil fields;
   magnetars have $B \sim 10^{14}$–$10^{15}$ G — the strongest known
   fields, where QED effects become important.
3. **Accretion disks:** MRI-driven turbulence provides effective
   viscosity; magnetic fields launch winds and jets; magnetized
   disks around black holes produce relativistic jets via
   Blandford–Znajek (extracting rotational energy from the ergosphere).
4. **Galaxies and clusters:** galactic magnetic fields (~μG) affect
   star formation, cosmic-ray propagation, and gas dynamics; the
   intracluster medium is weakly magnetized ($\beta \gg 1$ but
   dynamically important); radio halos and relics trace shock
   acceleration in cluster mergers.
5. **Interstellar medium:** magnetic fields support clouds against
   collapse (magnetic support), channel outflows, and shape
   star-forming regions; ambipolar diffusion lets neutrals slip
   through ions in weakly ionized gas.
6. **Relativistic jets:** AGN and GRB jets are magnetized,
   relativistic MHD flows; magnetic energy may dominate the jet
   power budget (Poynting-flux dominated vs kinetic dominated —
   CONTESTED).
7. **Cosmic magnetism:** the origin of the first magnetic fields
   (primordial vs astrophysical generation) is unknown; current
   intergalactic fields are measured via Faraday rotation and
   gamma-ray cascades [STRONGLY SUPPORTED INCOMPLETE].

## 9. Important discoveries and contributors

Alfvén (MHD waves, frozen-in theorem, Nobel 1970), Cowling, Chandrasekhar,
Lighthill, Parker (solar wind, dynamo, instability), Balbus & Hawley
(MRI, 1991), Blandford & Znajek (1977, black-hole jet power), Lynden-Bell,
Parker (dynamo), Spruit (dynamo theory), Braithwaite & Spruit (stable
stellar fields), Priest (solar MHD), low (dynamo), modern numerical
MHD (ATHENA, PLUTO, Pencil codes).

## 10. Current research, uncertainties, unsolved problems

- The precise mechanism of coronal heating and CME initiation.
- Fast reconnection in collisionless regimes.
- Dynamo saturation and the detailed operation of the solar/stellar/
  galactic dynamos.
- The origin of cosmic magnetic fields (primordial seeds).
- Whether AGN jets are Poynting-flux or kinetic-energy dominated.
- MHD turbulence and its role in angular-momentum transport.

## 11. Interdisciplinary relationships

MHD sits at the intersection of plasma physics (63), fluid dynamics
(62), electromagnetism, and relativity (61). It is essential for
solar physics (09), stellar astrophysics (13), compact objects (15),
and galaxy evolution (18). Laboratory plasma experiments (fusion
devices) provide complementary tests.

## 12. Comprehensive synthesis

Magnetohydrodynamics is the effective theory of magnetized cosmic
plasmas — a remarkably successful framework that reduces the
seven-equation plasma system to five coupled fluid equations plus
induction. Its central insight, Alfvén's frozen-in theorem, explains
why magnetic fields are dynamically important throughout the
universe: they channel energy, transport angular momentum, confine
plasma, and drive the most energetic phenomena. The theory's
limitations — reconnection, turbulence, dynamo saturation, and the
collisionless regime — define the current research frontier.

## 13. Extended development: derivations of the MHD equations

### 13.1 The induction equation

Start with Maxwell's equations in the MHD limit (nonrelativistic,
quasi-neutral plasma). Faraday's law and Ohm's law for a moving
conductor give

$$\frac{\partial \vec B}{\partial t} = \nabla\times(\vec v\times\vec B)
+ \eta\nabla^2\vec B,$$

where $\eta = 1/(\mu_0\sigma)$ is the magnetic diffusivity and
$\sigma$ the electrical conductivity. This is the **induction
equation** — the magnetic analog of the vorticity equation in fluid
dynamics. The first term ($\nabla\times(\vec v\times\vec B)$)
represents advection and stretching of field lines by the flow; the
second ($\eta\nabla^2\vec B$) represents Ohmic diffusion.

For a perfectly conducting plasma ($\eta = 0$), the flux through any
loop moving with the fluid is conserved — **Alfvén's frozen-in
theorem**. For finite $\eta$, the magnetic Reynolds number
$\mathrm{Re}_m = UL/\eta$ determines whether advection or diffusion
dominates. In most astrophysical plasmas $\mathrm{Re}_m \gg 1$
($\mathrm{Re}_m \sim 10^{10}$ in the solar corona, $10^8$ in the
ISM), so the frozen-in approximation is excellent except in thin
current sheets where gradients are large.

### 13.2 The momentum equation with magnetic forces

The MHD momentum equation is the Navier–Stokes equation plus the
Lorentz force:

$$\rho\frac{D\vec v}{Dt} = -\nabla p + \rho\vec g
+ \frac{1}{\mu_0}(\nabla\times\vec B)\times\vec B + \nu\nabla^2\vec v.$$

Using the vector identity
$(\nabla\times\vec B)\times\vec B = \nabla(B^2/2\mu_0) -
(\vec B\cdot\nabla)\vec B/\mu_0$, the Lorentz force decomposes into:

- **Magnetic pressure** $\nabla(B^2/2\mu_0)$ — isotropic, pushes plasma
  from high-field to low-field regions.
- **Magnetic tension** $(\vec B\cdot\nabla)\vec B/\mu_0$ — acts along
  field lines, like tension in a stretched rope; provides the
  restoring force for Alfvén waves.

The magnetic pressure $p_B = B^2/2\mu_0$ competes with gas pressure
$p$; their ratio is the plasma beta $\beta = p/p_B = 2\mu_0 p/B^2$.
In the solar corona $\beta \ll 1$ (magnetic field dominates); in the
ISM $\beta \sim 1$–10 (roughly equipartition); in molecular clouds
$\beta$ can be $\gg 1$ (gas pressure dominates until gravity takes
over).

### 13.3 The energy equation

The MHD energy equation includes magnetic energy density
$B^2/2\mu_0$ and Poynting flux $\vec S = \vec E\times\vec B/\mu_0$:

$$\frac{\partial}{\partial t}\left(\frac{\rho v^2}{2} + \rho e
+ \frac{B^2}{2\mu_0}\right) + \nabla\cdot\left[\vec v\left(\frac{\rho
v^2}{2} + \rho e + p\right) + \frac{\vec B\times(\vec v\times\vec B)}
{\mu_0} + \vec S\right] = \rho\vec g\cdot\vec v + Q_{\rm visc} + Q_{\rm rad}.$$

The Poynting flux transports electromagnetic energy; in steady state
$\nabla\cdot\vec S = -\vec J\cdot\vec E$ (energy dissipated in
resistive heating). This is the basis of MHD power extraction from
rotating black holes (Blandford–Znajek) and accretion disks.

## 14. Extended development: MHD waves and instabilities in detail

### 14.1 The three MHD wave modes

Linearizing the MHD equations about a uniform plasma with field
$\vec B_0$ gives three wave modes:

- **Alfvén waves**: transverse, incompressible, velocity perpendicular
  to both $\vec k$ and $\vec B_0$; speed $v_A = B_0/\sqrt{\mu_0\rho}$.
  Restoring force: magnetic tension.
- **Fast magnetosonic waves**: compressive, isotropic in the limit
  $v_A \gg c_s$; speed $v_f \approx \sqrt{c_s^2 + v_A^2}$.
- **Slow magnetosonic waves**: compressive, anisotropic; speed
  $v_s \approx c_s v_A/\sqrt{c_s^2 + v_A^2}$ (for $\vec k \perp
  \vec B_0$).

For $\beta \ll 1$ ($v_A \gg c_s$): fast waves become Alfvén-like,
slow waves become acoustic-like. For $\beta \gg 1$: fast waves are
sound-like, slow waves are Alfvén-like. The wave speeds determine
which perturbations propagate and how energy is transported in
astrophysical plasmas.

### 14.2 Key instabilities

- **Magnetorotational instability (MRI)**: weak magnetic fields in a
  differentially rotating disk are unstable to axisymmetric perturbations,
  tapping free energy from the rotation gradient. Growth rate
  $\gamma \sim \Omega$ (orbital frequency). This is the leading
  mechanism for angular momentum transport in accretion disks and
  likely drives MHD turbulence with effective $\alpha \sim 0.01$–$0.1$.
- **Parker instability**: magnetic buoyancy — field lines rise through
  a stratified atmosphere where gas pressure decreases outward. Creates
  magnetic flux emergence in the solar convection zone and may drive
  coronal heating.
- **Rayleigh–Taylor instability**: occurs when a denser fluid rests
  on a lighter one (e.g., supernova ejecta decelerating into ISM,
  or magnetic field rising through convection zone). Magnetic fields
  can stabilize or enhance depending on geometry.
- **Kelvin–Helmholtz instability**: shear between two fluids with
  different velocities; drives turbulence at interfaces (e.g., jet
  boundaries, solar wind streams).
- **Current-driven instability (kink)**: twisted magnetic field lines
  become unstable when the twist exceeds a critical value; may drive
  solar flares and jet collimation.
- **Tearing instability**: resistive instability that breaks magnetic
  field lines and reconnects them; fundamental to magnetic
  reconnection and flare physics.

### 14.3 Magnetic reconnection

Reconnection converts magnetic energy to kinetic and thermal energy
by breaking and rejoining field lines. The Sweet–Parker rate is
$M_A = v_{\rm in}/v_A \sim 1/\sqrt{S}$ where $S = v_A L/\eta$ is the
Lundquist number ($S \sim 10^{12}$ in the corona) — far too slow to
explain observed flare timescales. The Petschek mechanism, with slow
mode shocks, achieves $M_A \sim 0.01$–$0.1$ — still slower than
observed but closer. Modern theories invoke turbulent reconnection
(Lazarian–Vishniac), plasmoid-mediated reconnection, and kinetic
physics to achieve fast rates $M_A \sim 0.1$ consistent with
observations **[MULTI-OBSERVATION SUPPORTED]**.

## 15. Extended development: worked examples

### Example 1 — Alfvén speed in various environments

$$v_A = \frac{B}{\sqrt{\mu_0\rho}}.$$

- Solar corona ($B = 0.01\ \mathrm{T}$, $n = 10^8\ \mathrm{cm^{-3}}$,
  $
ho = 1.67\times10^{-16}\ \mathrm{kg\,m^{-3}}$):
  $v_A = 0.01/\sqrt{(4\pi\times10^{-7})(1.67\times10^{-16})}
  = 2.2\times10^5\ \mathrm{m\,s^{-1}} = 220\ \mathrm{km\,s^{-1}}$.
- Solar wind at 1 AU ($B = 5\times10^{-9}\ \mathrm{T}$,
  $n = 5\ \mathrm{cm^{-3}}$): $v_A \sim 50\ \mathrm{km\,s^{-1}}$.
- Interstellar medium ($B = 5\times10^{-10}\ \mathrm{T}$,
  $n = 0.03\ \mathrm{cm^{-3}}$): $v_A \sim 10\ \mathrm{km\,s^{-1}}$.
- Accretion disk around black hole ($B = 1\ \mathrm{T}$,
  $\rho = 10^{-6}\ \mathrm{kg\,m^{-3}}$): $v_A \sim 300\
  \mathrm{km\,s^{-1}}$.

The Alfvén speed determines how quickly magnetic disturbances
propagate and whether the magnetic field is dynamically important
($v_A \gtrsim c_s$) or not ($v_A \ll c_s$).

### Example 2 — Magnetic Reynolds number

$$\mathrm{Re}_m = \frac{UL}{\eta} = \mu_0\sigma UL.$$

For the solar corona: $U \sim 100\ \mathrm{km\,s^{-1}}$,
$L \sim 10^4\ \mathrm{km}$, $\sigma \sim 10^6\ \mathrm{S\,m^{-1}}$
(Spitzer conductivity): $\mathrm{Re}_m \sim 10^{10}$ — deeply frozen-in.
For the ISM: $U \sim 10\ \mathrm{km\,s^{-1}}$, $L \sim 1\
\mathrm{pc}$, $\sigma \sim 10^3\ \mathrm{S\,m^{-1}}$: $\mathrm{Re}_m
\sim 10^8$ — also frozen-in. The exception is in current sheets where
gradient scale lengths $L \to$ microscopic, reducing $\mathrm{Re}_m$
to $\sim1$ and allowing reconnection.

### Example 3 — Plasma beta in different environments

$$\beta = \frac{p}{p_B} = \frac{2\mu_0 n k_B T}{B^2}.$$

- Solar corona ($n = 10^8\ \mathrm{cm^{-3}}$, $T = 10^6\
  \mathrm{K}$, $B = 0.01\ \mathrm{T}$): $\beta \sim 0.01$ —
  magnetically dominated.
- Solar wind ($n = 5\ \mathrm{cm^{-3}}$, $T = 10^5\ \mathrm{K}$,
  $B = 5\times10^{-9}\ \mathrm{T}$): $\beta \sim 1$ — equipartition.
- Warm ISM ($n = 0.1\ \mathrm{cm^{-3}}$, $T = 8000\ \mathrm{K}$,
  $B = 5\times10^{-10}\ \mathrm{T}$): $\beta \sim 10$ — gas dominated.
- Molecular cloud core ($n = 10^4\ \mathrm{cm^{-3}}$, $T = 10\
  \mathrm{K}$, $B = 10^{-9}\ \mathrm{T}$): $\beta \sim 0.1$ —
  magnetically dominated.
- Accretion disk ($n = 10^{20}\ \mathrm{cm^{-3}}$, $T = 10^7\
  \mathrm{K}$, $B = 1\ \mathrm{T}$): $\beta \sim 0.01$ — strongly
  magnetized.

The beta parameter determines whether magnetic fields channel the
flow (low $\beta$) or are passively advected (high $\beta$).

### Example 4 — Dynamo number for the solar dynamo

The dynamo number $D = \alpha\Omega L^3/\eta^2$ (for $\alpha$-$\Omega$
dynamo) or $D = (\Delta\Omega L^2/\eta)(\alpha L/\eta)$ determines
whether magnetic field generation exceeds diffusion. For the Sun:
$\alpha \sim 1\ \mathrm{m\,s^{-1}}$, $\Omega \sim 3\times10^{-6}\
\mathrm{rad\,s^{-1}}$, $L \sim 2\times10^8\ \mathrm{m}$,
$\eta \sim 1\ \mathrm{m^2\,s^{-1}}$: $D \sim 10^5$ — strongly
supercritical, explaining the 11-year cycle. For galaxies, $D$ is
also $\gg 1$, sustaining large-scale magnetic fields over gigayears.

## 16. Extended development: additional astrophysical applications

### 16.1 Pulsar magnetospheres

Neutron stars have surface magnetic fields $B \sim 10^8$–$10^{15}\
\mathrm{G}$ and rotate with periods $P \sim 1\ \mathrm{ms}$–$10\
\mathrm{s}$. The rotating magnetic field creates a magnetosphere
filled with plasma corotating with the star out to the light cylinder
$r_L = c/\Omega = cP/2\pi \sim 10^4$–$10^7\ \mathrm{m}$. Beyond
$r_L$, field lines cannot corotate and open, carrying away energy as
Poynting flux — powering the pulsar wind and synchrotron nebula.
The magnetosphere is populated by pair production (electron-positron
creation) in the strong fields, creating a plasma with
$\sigma = B^2/(\mu_0\rho c^2) \gg 1$ near the star, decreasing to
$\sigma \sim 1$ at the wind termination shock. MHD models of pulsar
magnetospheres (force-free electrodynamics, PIC simulations) predict
spin-down luminosities matching observations to within a factor of
a few **[MULTI-OBSERVATION SUPPORTED]**.

### 16.2 Magnetar giant flares

Magnetars ($B \sim 10^{14}$–$10^{15}\ \mathrm{G}$) occasionally produce
giant flares releasing $\sim10^{44}$–$10^{46}\ \mathrm{erg}$ in
$\sim0.1$–$1\ \mathrm{s}$ — the most energetic events since the Big
Bang. The leading model involves a catastrophic rearrangement of the
internal magnetic field, possibly triggered by crustal fracture,
releasing magnetic energy that powers a fireball and Alfvén waves.
The December 2004 flare from SGR 1806-20 released
$\sim10^{46}\ \mathrm{erg}$ — briefly outshining the entire Milky Way
in gamma-rays **[DIRECTLY OBSERVED]**.

### 16.3 Galaxy cluster magnetic fields

Galaxy clusters host $\mu$G magnetic fields extending over Mpc
scales. These fields are observed through synchrotron radio emission
(relics, halos), Faraday rotation of background polarized sources,
and X-ray surface-brightness fluctuations. The fields are likely
amplified by turbulent dynamos during cluster formation and maintained
by ongoing mergers and AGN feedback. The magnetic pressure
$p_B = B^2/2\mu_0 \sim 10^{-14}\ \mathrm{erg\,cm^{-3}}$ is comparable
to the thermal pressure of the intracluster medium — magnetic fields
are dynamically important but not dominant in clusters **[MULTI-
OBSERVATION SUPPORTED]**.

### 16.4 Cosmic-ray confinement and transport

Galactic cosmic rays (protons, electrons, nuclei with energies up to
$10^{20}\ \mathrm{eV}$) are confined to the Galaxy by magnetic fields.
The diffusion coefficient $D \sim v r_L/3$ (for scattering mean free
path $\sim$ gyroradius) gives confinement times
$t_{\rm conf} \sim L^2/D \sim 10^7$–$10^8\ \mathrm{yr}$ for GeV
cosmic rays — consistent with the secondary-to-primary ratio
(B/C) measurements. At energies $>10^{15}\ \mathrm{eV}$, cosmic rays
may escape the Galaxy entirely or be confined by extragalactic
fields. The knee in the cosmic-ray spectrum at $\sim3\times10^{15}\
\mathrm{eV}$ may mark the transition from Galactic to extragalactic
dominance **[OBSERVATIONALLY INFERRED]**.

### 16.5 Solar wind and heliosphere

The solar wind is a magnetized, supersonic outflow from the Sun.
Near the Sun, the wind is dominated by the coronal magnetic field;
far from the Sun, the field is wound into a Parker spiral by solar
rotation. The wind carries the solar magnetic field outward,
creating the heliosphere — a bubble in the interstellar medium.
At the termination shock ($\sim90$–$100\ \mathrm{AU}$), the wind
slows from supersonic to subsonic; at the heliopause, solar wind
pressure balances interstellar pressure. Voyager 1 crossed the
heliopause in 2012, providing the first in-situ measurements of
interstellar space **[DIRECTLY OBSERVED]**.

## 17. Extended development: relativistic MHD and extreme
magnetospheres

### 17.1 The need for relativistic MHD

Classical MHD assumes nonrelativistic velocities ($v \ll c$) and
weak fields. In pulsar magnetospheres, AGN jets, and GRB fireballs,
velocities approach $c$ and magnetic energy density exceeds rest-mass
energy. Relativistic MHD (RMHD) generalizes the equations using the
stress-energy tensor

$$T^{\mu\nu} = \rho h u^\mu u^\nu + p g^{\mu\nu}
- \frac{B^\mu B^\nu}{\mu_0} + \frac{B^2}{2\mu_0}g^{\mu\nu},$$

where $h = 1 + \epsilon/c^2 + p/\rho c^2$ is the specific enthalpy.
The RMHD equations conserve energy, momentum, and magnetic flux in
curved or flat spacetime. The key dimensionless parameter is the
magnetization

$$\sigma = \frac{B^2}{\mu_0 \rho c^2},$$

the ratio of magnetic to rest-mass energy density. In pulsar winds
near the star $\sigma \gg 1$; at the wind termination shock
$\sigma \sim 1$; in GRB jets $\sigma$ may remain $\gg 1$ out to large
distances.

### 17.2 Force-free electrodynamics

In the limit $\sigma \gg 1$, inertia is negligible and the plasma
adjusts to satisfy the **force-free condition**

$$\rho_{\rm e}\vec E + \vec j\times\vec B = 0,$$

which implies $\vec E\cdot\vec B = 0$ and that field lines are
equipotential surfaces. Force-free electrodynamics (FFE) describes
pulsar magnetospheres and black-hole magnetospheres where magnetic
fields dominate. The Blandford–Znajek mechanism extracts rotational
energy from a Kerr black hole via magnetic field lines threading
the ergosphere, powering relativistic jets with efficiency
$\eta \sim 0.01$–$0.1$ for realistic field configurations **[THEORETICALLY
DERIVED; consistent with AGN jet observations]**.

### 17.3 Magnetic reconnection in relativistic plasmas

In relativistic reconnection, the Alfvén speed approaches $c$ and
the outflow is mildly relativistic. The reconnection rate remains
$M_A \sim 0.1$ but the energy release is enhanced by the higher
Alfvén speed. Relativistic reconnection is invoked for:

- **Pulsar wind nebulae**: termination shocks and magnetic dissipation
  at the wind shock.
- **GRB jets**: magnetic dissipation may power the prompt emission
  and afterglow.
- **Black-hole magnetospheres**: reconnection in the ergosphere may
  drive flares and jet variability.
- **Solar flares**: the same physics at nonrelativistic speeds.

PIC (particle-in-cell) simulations of relativistic reconnection show
nonthermal particle acceleration producing power-law distributions —
the likely origin of the high-energy emission in these systems.

### 17.4 Kinetic effects and the limits of MHD

MHD assumes collisional coupling between species. In low-density
astrophysical plasmas (solar wind, magnetospheres, ICM), collision
frequencies may be too low for fluid approximation. Kinetic effects
become important:

- **Anisotropic pressure**: collisionless plasma develops pressure
tensors with different parallel and perpendicular components,
modifying wave propagation and instabilities.
- **Kinetic instabilities**: firehose, mirror, and whistler
  instabilities scatter particles and regulate pressure anisotropy.
- **Particle acceleration**: magnetic reconnection and shocks
  accelerate particles to nonthermal energies via Fermi mechanisms.
- **Wave-particle interactions**: Alfvén waves heat and accelerate
  ions; whistler waves scatter electrons.

Fully kinetic simulations (PIC, Vlasov) are computationally
expensive but essential for understanding the microphysics that MHD
cannot capture — particularly particle acceleration and plasma
heating in shocks and reconnection sites.

## Bibliography

Books:
- Alfvén, H., *Cosmical Electrodynamics*, Oxford, 1950.
- Chandrasekhar, S., *Hydrodynamic and Hydromagnetic Stability*,
  Oxford, 1961.
- Priest, E.R., *Magnetohydrodynamics of the Sun*, Cambridge, 2014.
- Moffatt, H.K., *Magnetic Field Generation in Electrically
  Conducting Fluids*, Cambridge, 1978.
- Biskamp, D., *Magnetohydrodynamic Turbulence*, Cambridge, 2003.
- Goedbloed & Poedts, *Principles of Magnetohydrodynamics*, Cambridge,
  2004.

Review articles:
- Balbus & Hawley, *Instability, turbulence, and enhanced transport
  in accretion disks*, Rev. Mod. Phys. 70, 1 (1998).
- Parker, E.N., *Cosmical Magnetic Fields*, Oxford, 1979.
- Spruit, H.C., *Dynamo action by differential rotation in a
  stably stratified stellar interior*, A&A 381, 923 (2002).
- Blandford & Znajek, *Electromagnetic extraction of energy from
  Kerr black holes*, MNRAS 179, 433 (1977).
- Zweibel & Yamada, *Magnetic reconnection in astrophysical and
  laboratory plasmas*, Annu. Rev. Astron. Astrophys. 47, 291 (2009).

Original papers:
- Alfvén, H., *Existence of electromagnetic-hydrodynamic waves*,
  Nature 150, 405 (1942).
- Parker, E.N., *Hydromagnetic dynamo models*, ApJ 122, 293 (1955).
- Balbus & Hawley, *A powerful local shear instability in weakly
  magnetized disks*, ApJ 376, 214 (1991).
- Blandford & Znajek (1977) [above].

Web: NASA ADS; Living Reviews in Solar Physics; MHD simulation
papers (Athena++, PLUTO, Pencil).

## Glossary

- **Frozen-in flux:** field lines move with the plasma (ideal MHD).
- **Alfvén speed v_A:** $B/\sqrt{\mu_0\rho}$.
- **Magnetic pressure:** $B^2/(2\mu_0)$.
- **Magnetic tension:** $(\vec B\cdot\nabla)\vec B/\mu_0$.
- **Plasma beta β:** gas pressure / magnetic pressure.
- **Magnetic Reynolds number Re_M:** induction/diffusion ratio.
- **Magnetic diffusivity η:** $1/(\mu_0\sigma)$.
- **Dynamo:** self-sustaining magnetic-field generation.
- **MRI:** magnetorotational instability.
- **Lundquist number S:** $v_A L/\eta$.

## Equation and symbol index

| Symbol | Meaning | Units |
|---|---|---|
| $\vec B$ | magnetic field | T |
| $\vec v$ | fluid velocity | m s⁻¹ |
| $\rho$ | mass density | kg m⁻³ |
| $p$ | gas pressure | Pa |
| $\mu_0$ | vacuum permeability | N A⁻² (4π×10⁻⁷) |
| $\sigma$ | electrical conductivity | S m⁻¹ |
| $\eta$ | magnetic diffusivity | m² s⁻¹ |
| $v_A$ | Alfvén speed | m s⁻¹ |
| $c_s$ | sound speed | m s⁻¹ |
| $\beta$ | plasma beta | dimensionless |
| $Re_M$ | magnetic Reynolds number | dimensionless |
| $S$ | Lundquist number | dimensionless |
| $\mathcal{E}$ | turbulent EMF | V m⁻¹ |
| $\alpha$ | dynamo alpha coefficient | m s⁻¹ |

## Suggested further study

- Priest (2014); Moffatt (1978); Biskamp (2003); for disk applications:
  Balbus & Hawley (1998) review; for dynamo: Parker (1979).

## Extended Application — MHD in Astrophysical Plasmas

Magnetohydrodynamics (MHD) treats the plasma as a conducting
fluid coupled to the magnetic field, valid when the
collisional mean free path is small compared to the system
size — true in stellar interiors, accretion disks, and
compact-object magnetospheres, but *not* in the diffuse
interstellar medium or intracluster gas where collisionless
effects dominate.

The induction equation,

  ∂B/∂t = ∇×(v×B) + η∇²B,

governs field evolution: the first term is flux freezing
(field lines move with the fluid), the second is Ohmic
dissipation. In ideal MHD (η → 0), magnetic flux through any
co-moving surface is conserved — the foundation of dynamo
theory and of the frozen-in field approximation used in
solar-wind and accretion-disk models.

The Alfvén speed v_A = B/√(4πρ) sets the timescale for
magnetic disturbances; in the solar corona (B ~ 10–100 G,
ρ ~ 10^-15 g/cm³) v_A ~ 1000 km/s, explaining why coronal
waves cross the Sun in minutes. In accretion disks, the
magnetorotational instability (MRI) — a linear instability of
differentially rotating magnetized plasma — is the leading
candidate for the anomalous viscosity that drives accretion;
without MRI, molecular viscosity is orders of magnitude too
small to explain observed accretion rates.

MHD simulations (ATHENA, PLUTO, BATS-R-US) are now standard
tools for modeling solar flares, supernova remnants, galaxy
clusters, and black-hole accretion flows, but they rely on
closure approximations (resistivity, viscosity, reconnection
rates) that remain active research areas.

These applications demonstrate that MHD is not merely a
formalism but the operative physics of magnetized cosmic
plasmas.
