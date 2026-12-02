---
domain_id: AA-05-063
title: Plasma Physics
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-physical-foundations
evidence_labels: [EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, CONTESTED, SPECULATIVE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/05_PHYSICAL_FOUNDATIONS/plasma_physics.md
document_type: document
last_reviewed: 2026-11-24
---

# Plasma Physics

## Abstract

A plasma is an ionized gas — a quasi-neutral mixture of electrons,
ions, and neutral particles whose collective electromagnetic behavior
dominates over collisions. Because matter is ionized above ~10⁴ K, most
of the visible universe is plasma: stars, nebulae, the interstellar
and intergalactic media, accretion disks, jets, and the solar wind.
This treatise develops the kinetic and fluid descriptions of plasmas,
the physics of charged-particle motion in electromagnetic fields,
collective oscillations and waves, instabilities, magnetic
reconnection, and the regimes where plasma physics becomes
magnetohydrodynamics. It concludes with the astronomical applications:
solar wind, stellar coronae, fusion, cosmic-ray propagation, and
laboratory plasma astrophysics. Constants follow CODATA 2018/2022.

**Keywords:** plasma, ionization, Debye length, plasma frequency,
Alfvén waves, magnetic reconnection, solar wind, MHD transition,
kinetic theory, two-fluid model.

## 1. Definition and scope

Plasma is the fourth state of matter: a gas in which a significant
fraction of atoms are ionized, such that the medium responds
collectively to electromagnetic fields. Formal criteria:

1. **Quasineutrality:** $n_i Z_i \approx n_e$ over scales larger than
   the Debye length $\lambda_D$.
2. **Collectivity:** the plasma parameter
   $\Gamma = (e^2/a)/(k_B T)$ measures coupling; weakly coupled
   ($\Gamma \ll 1$) plasmas admit kinetic theory; strongly coupled
   plasmas require other methods.
3. **Magnetization:** charged particles gyrate about magnetic field
   lines before colliding, when the collision frequency
   $\nu_{\rm coll} \ll \omega_{ce} = eB/m$.

Scope: non-relativistic and mildly relativistic classical plasmas.
Quantum degeneracy effects are treated separately (condensed matter);
relativistic plasmas require special treatment.

## 2. Historical origins and development

Plasma physics emerged in the 1920s from gas-discharge studies (Langmuir
coined "plasma" in 1928, noting the resemblance to biological plasma)
and the theory of gas ionization. The 1940s–50s saw the development of
MHD (Alfvén's waves, Cowling, Chandrasekhar), the two-fluid and
single-fluid descriptions, and the foundations of plasma wave theory.
The Space Age transformed the field: in-situ measurements of the solar
wind (Mariner 2, 1962), Earth's magnetosphere (Explorer, IMP, ISEE,
Van Allen belts discovered 1958), and cometary/planetary
magnetospheres drove rapid progress. Laboratory fusion programs
(tokamaks, stellarators) and space missions continue to drive theory.

## 3. Fundamental physical principles

### 3.1 Single-particle motion

In uniform $\vec B$ and $\vec E$, a charged particle executes
cyclotron (gyromotion) about field lines plus drift along them. The
gyrofrequency and gyroradius are

$$\omega_c = \frac{|q|B}{m},\qquad r_L = \frac{m v_\perp}{|q|B},$$

where $v_\perp$ is the velocity component perpendicular to $\vec B$.
For electrons at $B = 1$ G, $T = 10^6$ K ($v_{th} \approx 4\times10^9$
cm/s): $\omega_{ce} \approx 1.76\times10^7$ rad s⁻¹,
$r_{Le} \approx 2\times10^2$ cm — electrons spiral tightly about field
lines; ions (protons) have $r_{Li} \approx 4$ m.

Particles also undergo gradient and curvature drifts:

$$\vec v_{\nabla B} = \frac{m v_\perp^2}{2qB^3}(\vec B\times\nabla B),
\qquad
\vec v_c = \frac{m v_\parallel^2}{qB^3}(\vec B\times(\vec B\cdot\nabla)\vec B),$$

and $E\times B$ drift $\vec v_E = \vec E\times\vec B/B^2$ (independent
of charge and mass — crucial for bulk plasma motion).

### 3.2 Collective effects: Debye shielding and plasma oscillations

A test charge $Q$ in a plasma attracts a screening cloud of opposite
charge. The Debye length

$$\lambda_D = \sqrt{\frac{\varepsilon_0 k_B T_e}{n_e e^2}}
$$

gives the screening distance. For $n_e = 10^6$ cm⁻³, $T_e = 10^4$ K:
$\lambda_D \approx 7$ cm. Over distances $\gg \lambda_D$ the plasma is
quasineutral; within $\lambda_D$ individual charges dominate.

Displaced electrons oscillate about ions at the plasma (Langmuir)
frequency

$$\omega_{pe} = \sqrt{\frac{n_e e^2}{\varepsilon_0 m_e}}
= 5.64\times10^4 \sqrt{n_e\ [{\rm cm}^{-3}]}\ {\rm rad\,s^{-1}}.$$

This is the fundamental timescale for electron response; ion plasma
frequency $\omega_{pi} = \omega_{pe}\sqrt{m_e/m_i}$ is slower by
$\sqrt{m_e/m_i} \approx 1/43$ for protons.

### 3.3 The two-fluid and MHD descriptions

The **two-fluid model** treats electrons and ions as separate fluids
coupled by the electric field and collisions. When collisional coupling
is strong or scales are large, the **single-fluid MHD approximation**
applies (see `magnetohydrodynamics.md`, AA-05-064): the plasma behaves
as one conducting fluid with frozen-in magnetic fields.

## 4. Plasma waves

Plasmas support a rich spectrum of waves, classified by frequency and
polarization:

- **Langmuir waves** (electron plasma oscillations):
  $\omega^2 = \omega_{pe}^2 + 3k^2 v_{th}^2$ for long wavelengths —
  essentially $\omega \approx \omega_{pe}$; Bohm–Gross dispersion.
- **Ion acoustic waves:** $\omega/k \approx c_s = \sqrt{k_B(T_e +
  3T_i)/m_i}$ — sound-like waves where electrons provide pressure and
  ions provide inertia.
- **Alfvén waves:** transverse magnetic perturbations propagating along
  field lines at the Alfvén speed
  $v_A = B/\sqrt{\mu_0 \rho}$ (SI) — the fundamental MHD wave; see
  MHD treatise.
- **Magnetosonic waves:** compressional modes combining gas and
  magnetic pressure.
- **Whistler waves:** right-hand circularly polarized waves below
  $\omega_{ce}$, important in magnetospheres and pulsar magnetospheres.
- **Upper-hybrid waves:** combination of plasma and cyclotron
  frequencies in magnetized plasmas.

## 5. Instabilities and magnetic reconnection

Plasmas are generically unstable: small perturbations can grow
exponentially. Key instabilities:

- **Two-stream instability:** counter-streaming electron beams drive
  Langmuir waves — important in shocks, aurorae, and cosmic-ray
  precursors.
- **Weibel instability:** anisotropic velocity distributions generate
  magnetic fields — invoked for gamma-ray burst and pulsar-wind
  magnetization.
- **Buneman instability:** electron–ion relative drift.
- **Mirror, firehose, ion-cyclotron instabilities:** anisotropy-driven
  modes in space and astrophysical plasmas.
- **Magnetorotational instability (MRI):** differential rotation in
  disks amplifies weak magnetic fields, driving turbulence and
  angular-momentum transport — likely the primary viscosity in
  accretion disks [MULTI-OBSERVATION SUPPORTED as mechanism;
  microphysical details CONTESTED].

**Magnetic reconnection** is the topological rearrangement of field
lines converting magnetic energy to kinetic and thermal energy. The
Sweet–Parker rate $v_{\rm rec} \sim v_A/\sqrt{S}$ (with Lundquist
number $S = v_A L/\eta$) is too slow for many astrophysical phenomena;
the Petschek mechanism and plasmoid-mediated reconnection give faster,
$S$-independent rates in modern simulations [STRONGLY SUPPORTED
INCOMPLETE — the "fast reconnection" problem persists in some regimes].

## 6. Ionization and radiation transport

Plasma composition is set by ionization balance: collisional
ionization vs radiative recombination, photoionization vs
recombination, charge exchange. The Saha equation (LTE) gives
ionization fractions in thermal equilibrium; non-LTE requires solving
the rate equations. Radiation transport in plasmas involves
free–free (bremsstrahlung), bound–free (photoionization edges),
bound–bound (lines), and scattering (Thomson, Compton) processes —
the basis of most astronomical spectroscopy.

## 7. Astronomical applications

1. **Solar wind and corona:** the Sun's corona ($T \sim 10^6$ K) is a
   magnetized plasma; the solar wind flows supersonically at
   ~400–800 km/s, carrying the interplanetary magnetic field (Parker
   spiral). Coronal heating (magnetic reconnection, wave dissipation,
   nanoflares) is a major unsolved problem [STRONGLY SUPPORTED
   INCOMPLETE].
2. **Stellar atmospheres and winds:** hot stars have ionized winds
   driven by radiation pressure on lines and continuum; O/B star winds
   reach $v \sim 1000$–$3000$ km/s with mass-loss rates
   $10^{-8}$–$10^{-5}\,M_\odot$/yr. The CAK (Castor–Abbott–Klein)
   theory models line-driven winds.
3. **Interstellar medium:** H II regions are photoionized plasmas
   ($T \sim 10^4$ K) whose emission-line spectra diagnose abundances
   and conditions. The hot ISM ($T \sim 10^6$ K) is a supernova-heated
   plasma filling much of the Galactic volume.
4. **Accretion disks and jets:** disks are differentially rotating
   plasmas where MRI generates turbulence; jets are magnetized
   relativistic outflows launched by magnetic stresses (Blandford–Znajek
   for black holes).
5. **Intracluster medium:** the gas in galaxy clusters is a hot
   ($10^7$–$10^8$ K), low-density plasma that emits X-rays via
   bremsstrahlung; its hydrostatic equilibrium in the cluster
   potential measures total mass including dark matter.
6. **Cosmic rays:** propagation through the Galaxy is diffusion in
   turbulent magnetic fields; scattering off Alfvén waves confines
   cosmic rays for ~10⁷ yr.
7. **Magnetospheres:** Earth's, Jupiter's, pulsar magnetospheres —
   plasma-filled cavities shaped by magnetic fields and rotating
   conductors. Pulsar magnetospheres accelerate particles to
   $10^{12}$–$10^{13}$ eV.
8. **Reconnection events:** solar flares, coronal mass ejections,
   magnetospheric substorms — all powered by magnetic reconnection
   converting field energy to particle acceleration and heating.

## 8. Important discoveries and contributors

Langmuir (plasma oscillations, 1928), Alfvén (MHD waves, Nobel 1970),
Spitzer (astrophysical plasmas, *Physics of Fully Ionized Gases*),
Sturrock, Kulsrud, Bell, Blandford, Mestel, Parker (solar wind,
MHD dynamo), Cowling, Chandrasekhar, Goldreich & Sridhar (MHD
turbulence), Loureiro et al. (plasmoid reconnection), modern
PIC (particle-in-cell) simulations.

## 9. Classification systems

- **Weakly vs strongly coupled** ($\Gamma$).
- **Collisional vs collisionless** (mean free path vs system size —
  most space/astrophysical plasmas are collisionless).
- **Magnetized vs unmagnetized** ($\omega_{ce} \gg$ or $\ll$ collision
  frequency).
- **Non-relativistic vs relativistic** ($v_{th} 	imes v/c$).
- **Warm vs hot vs relativistic** temperature regimes.
- **Laboratory vs space vs astrophysical** (density, field, scale).

## 10. Current research, uncertainties, unsolved problems

- Coronal heating mechanism — UNKNOWN despite decades of study.
- Fast magnetic reconnection rate in collisionless plasmas —
  STRONGLY SUPPORTED INCOMPLETE.
- Particle acceleration in shocks and reconnection — the origin of
  cosmic rays up to the knee (~PeV) is established in supernova
  remnants [MULTI-OBSERVATION SUPPORTED], but PeV–EeV origins remain
  CONTESTED.
- Turbulent dynamo action in galaxies and stars — how magnetic fields
  are amplified and sustained.
- Kinetic effects in low-collisionality plasmas — increasingly
  resolved by PIC simulations but analytically intractable.

## 11. Interdisciplinary relationships

Plasma physics connects to MHD (64), fluid dynamics (62), radiation
physics (65), electromagnetism, and condensed matter (67). Laboratory
fusion (ITER, NIF) and space missions provide complementary probes.

## 12. Comprehensive synthesis

Plasma physics is the physics of the ionized universe: stars, nebulae,
accretion flows, jets, and the interstellar medium are all plasmas.
Its central concepts — collective response, magnetic confinement,
wave–particle interactions, and reconnection — explain phenomena from
solar flares to gamma-ray bursts. The field remains at the frontier
because the relevant scales span many orders of magnitude and the
collisionless, magnetized, turbulent regime resists simple analytic
treatment; progress comes from the interplay of theory, laboratory
plasma experiments, space missions, and large-scale simulation.

# Part II — Expanded Treatment: Derivations, Worked Examples, and Astronomical Applications

This part extends the treatise with the quantitative detail needed for
astrophysical use: fuller derivations of the kinetic theory, linear wave
and instability analysis, a worked Parker solar-wind model, plasma
parameters for the major astrophysical plasmas, and the instruments and
observations that test the theory.

## II.1 The Vlasov–Maxwell system in detail

A collisionless plasma is described by a phase-space distribution
function $f_s(\mathbf{x},\mathbf{v},t)$ for species $s$ (electrons,
ions, neutrals do not couple to fields directly). The Vlasov equation

$$\frac{\partial f_s}{\partial t} + \mathbf{v}\cdot\nabla f_s +
\frac{q_s}{m_s}\left(\mathbf{E} + \mathbf{v}\times\mathbf{B}\right)
\cdot \frac{\partial f_s}{\partial \mathbf{v}} = 0$$

states that the distribution is conserved along particle orbits in the
six-dimensional phase space $(\mathbf{x},\mathbf{v})$; the right-hand
side vanishes because there is no collisional term. Maxwell's
equations close the system:

$$\nabla\cdot\mathbf{E} = \frac{\rho_q}{\varepsilon_0},\qquad
\nabla\times\mathbf{B} - \frac{1}{c^2}\frac{\partial \mathbf{E}}{\partial t}
= \mu_0 \mathbf{J},$$

with charge density $\rho_q = \sum_s q_s \int f_s\,d^3v$ and current
$\mathbf{J} = \sum_s q_s \int \mathbf{v} f_s\,d^3v$. Dimensional check:
$[f_s] = \mathrm{m}^{-3}\mathrm{s}^3$, $[\rho_q]=\mathrm{C\,m^{-3}}$,
and each term of the Vlasov equation has units of $f_s$ per second.

The system conserves total energy

$$\mathcal{E} = \sum_s \int \frac{1}{2}m_s v^2 f_s\,d^3x\,d^3v
+ \frac{\varepsilon_0}{2}\int |\mathbf{E}|^2\,d^3x
+ \frac{1}{2\mu_0}\int |\mathbf{B}|^2\,d^3x,$$

a statement of Liouville's theorem for the coupled particle–field
system. In the solar wind at 1 AU the Coulomb collision time between
protons is $\tau_{pp} \sim 10^{15}$ s — fourteen orders of magnitude
longer than the transit time — so the collisionless assumption is
excellent and the Vlasov description is the correct starting point.

**Derivation of quasineutrality.** Poisson's equation in Fourier space
gives $k^2 \tilde{\phi} = -\rho_q/\varepsilon_0$. A charge
perturbation on scale $\lambda$ is screened if electrons can respond
within a plasma period $\omega_{pe}^{-1}$; the distance an electron
diffuses thermally during one period is the Debye length
$\lambda_D = v_{th}/\omega_{pe} = \sqrt{\varepsilon_0 k_B T_e/(n_e e^2)}$.
For $k\lambda_D \gg 1$ ($\lambda \ll \lambda_D$) the medium is
non-neutral at the scale of the perturbation; for $k\lambda_D \ll 1$
charge fluctuations are exponentially screened. The two conditions
$\lambda_D \ll L$ (system size) and $\omega_{pe} \gg \tau_{coll}^{-1}$
(collective response faster than collisions) are the standard plasma
criteria; both are satisfied in essentially every astrophysical plasma.

## II.2 Linear wave modes: dispersion relations derived

Linearizing $f_s = f_{s0} + f_{s1}$ with $f_{s0}$ a Maxwellian gives the
dielectric function

$$\varepsilon(k,\omega) = 1 + \sum_s \frac{1}{k^2\lambda_{Ds}^2}
\left[1 + \zeta_s Z(\zeta_s)\right], \qquad
\zeta_s = \frac{\omega}{k v_{ths}},$$

where $Z$ is the plasma dispersion function and $v_{ths}$ the species
thermal speed. Setting $\varepsilon = 0$ yields the longitudinal
(electrostatic) modes. In the cold limit $\zeta \gg 1$ one recovers
the Bohm–Gross dispersion relation for Langmuir waves,

$$\omega^2 = \omega_{pe}^2 + 3 k^2 v_{th}^2 \quad (k\lambda_D \ll 1),$$

the factor 3 arising from the Maxwellian thermal correction. For
$k\lambda_D \gg 1$ the mode becomes the ion-acoustic wave with

$$\omega^2 = \frac{k^2 c_s^2}{1 + k^2\lambda_{De}^2}, \qquad
c_s = \sqrt{\frac{k_B(T_e+T_i)}{m_i}}.$$

Transverse electromagnetic modes follow from the full tensor
dielectric function; in the cold magnetized plasma the three branches
are the Alfvén wave ($\omega = k v_A |\cos\theta|$ in the MHD limit),
the whistler ($\omega = k^2 c^2/(\omega_{ce} \cos\theta)$ at high
frequency) and the extraordinary (X) and ordinary (O) magnetoionic
modes that govern radio-wave propagation through the ionosphere and
interstellar medium. The Appleton–Hartree equation is the cold-plasma
specialization used throughout radio astronomy.

**Worked example — ion-acoustic waves in the solar wind.** At 1 AU,
$n_e \approx 7\ \mathrm{cm^{-3}}$, $T_e \approx 1.1\times10^5$ K,
$T_i \approx 1.3\times10^4$ K (measured by Helios and Wind). Then
$c_s = \sqrt{k_B(T_e+T_i)/m_p} \approx \sqrt{(1.38\times10^{-23}
(1.23\times10^5))/(1.67\times10^{-27})} \approx 3.2\times10^4\
\mathrm{m\,s^{-1}}$. For $k\lambda_{De} \ll 1$ the phase speed is
$c_s$; with $\lambda_{De} \approx 8$ m the long-wavelength condition
holds for wavelengths $\gg 10$ m. Solar-wind ion-acoustic wave packets
with $f \sim 0.01$–$1$ Hz are routinely detected by the Wind and STEREO
spacecraft, confirming the kinetic prediction.

## II.3 Landau damping and the two-stream instability

Landau damping is the collisionless damping of a wave by resonant
particles with $v \approx \omega/k$. For a Maxwellian, the damping rate
for $k\lambda_D \ll 1$ Langmuir waves is

$$\gamma_L = -\sqrt{\frac{\pi}{8}}\,\omega_{pe}\,
\frac{1}{(k\lambda_D)^3}\exp\left(-\frac{1}{2k^2\lambda_D^2}\right),$$

exponentially small at long wavelength but order-unity for
$k\lambda_D \sim 1$. Physically, particles slightly slower than the
phase velocity gain energy from the wave while faster particles lose
it; for a monotonically decreasing distribution function the net flux
is into the wave's damping. This result, first understood by Landau
(1946) and demonstrated experimentally by Malmberg & Wharton (1964),
is a purely kinetic phenomenon with no fluid counterpart.

The two-stream instability arises for a distribution with a positive
directional derivative $\partial f_0/\partial v > 0$ in the resonant
region — e.g., counter-streaming electron beams. The growth rate peaks
when the beam density and drift satisfy $\omega_{pb} \sim k v_{drift}$;
the instability saturates by trapping particles in the wave's
potential wells (the Bernstein–Greene–Kruskal equilibrium). In
astrophysics it explains type III solar radio bursts (electron beams
exciting Langmuir waves that mode-convert to radio emission), the
microwave zebra patterns of flare loops, and plasma emission lines in
supernova remnants.

## II.4 The MHD transition and the validity of single-fluid theory

The single-fluid MHD description requires the plasma to be collisional
enough to enforce a common temperature and velocity: the relevant
condition is $\omega_{ce} \gg \nu_{coll}$ is NOT required — rather the
gyrofrequency must exceed collision frequency so that particles
magnetize before colliding ($\omega_{ce}/\nu_{ei} \gg 1$), and the
frequency of interest must satisfy $\omega \ll \nu_{coll}$ OR the
dynamics must be organized on scales $L \gg r_g$ where $r_g = v_{th}/
\omega_{ce}$ is the gyroradius. Formally, the ordering is

$$r_g \ll L, \qquad \lambda_D \ll L, \qquad \omega_{pe}^{-1} \ll
\tau_{dyn}.$$

In the solar wind $r_g \sim 10^2$–$10^3$ km and $L \sim 10^{11}$ m,
satisfying the condition easily; in pulsar magnetospheres and in the
collisionless shock upstream of supernova remnants the ordering fails
and full kinetic (particle-in-cell) treatment is required. The
transition is not merely academic: the shock thickness in the solar
wind is a few proton inertial lengths $c/\omega_{pi} \approx 100$ km,
far below the collisional mean free path, and ion reflection and
heating at the shock are intrinsically kinetic.

## II.5 Magnetic reconnection: Sweet–Parker vs Petschek

Reconnection converts magnetic energy to kinetic and thermal energy at
a current sheet where the field topology changes. The Sweet–Parker
model gives an inflow speed

$$v_{in} = v_A \sqrt{\frac{\eta}{\mu_0 L v_A}}
= v_A S^{-1/2},$$

where $S = \mu_0 L v_A/\eta$ is the Lundquist number. For the solar
corona $S \sim 10^{12}$, so Sweet–Parker inflow is $10^{-6}v_A$ —
four orders of magnitude too slow to explain flare reconnection times
($\sim 10^2$–$10^3$ s) unless the sheet is extremely long and thin.
Petschek's model introduces slow-mode shocks that allow $v_{in} \sim
v_A/\ln S$, fast enough for flares. Modern theory (Hall reconnection,
 plasmoid-mediated reconnection, and kinetic effects) shows the real
rate is set by the ion inertial length or gyroradius rather than by
resistivity, giving $v_{in} \sim 0.01$–$0.1\,v_A$ consistent with
observations of flare current sheets by SDO/AIA and IRIS. The
resistive term $\eta$ is given by the Spitzer value

$$\eta = \frac{m_e \nu_{ei}}{n_e e^2} \approx
1.03\times10^{-2}\,\frac{Z \ln\Lambda}{T_e^{3/2}}\ \Omega\,\mathrm{m},$$

with Coulomb logarithm $\ln\Lambda \approx 24$. For $T_e = 10^6$ K,
$\eta \approx 10^{-5}\ \Omega\,\mathrm{m}$ — utterly negligible, which
is why collisionless reconnection physics dominates.

**Worked example — flare reconnection time.** Take a flare current sheet
of length $L = 10^7$ m in the corona ($v_A \approx 10^6$ m/s, $B
\approx 0.01$ T). Petschek-like inflow $v_{in} \sim 0.1 v_A = 10^5$
m/s gives a reconnection time $\tau_{rec} \sim L/v_{in} \sim 100$ s,
matching the impulsive phase of typical flares. The Sweet–Parker rate
with Spitzer $\eta$ gives $S \sim 10^{12}$, $v_{in} \sim 10^{-6}v_A$,
$\tau_{rec} \sim 10^8$ s — clearly inconsistent, demonstrating that
pure resistive MHD fails and kinetic or Hall physics is required.

## II.6 Plasma parameters of the major astrophysical plasmas

Table (computed from standard references — Draine 2011; Priest 2014;
Kulsrud 2005):

| Plasma | $n_e$ (m⁻³) | $T$ (K) | $\lambda_D$ | $\omega_{pe}^{-1}$ | $\beta$ | regime |
|--------|------------|---------|-------------|--------------------|---------|--------|
| Solar corona | $10^{14}$–$10^{15}$ | $10^6$ | $\sim 1$ cm | $\sim 0.1$ ns | $\ll 1$ | MHD, low-$\beta$ |
| Solar wind at 1 AU | $7\times10^6$ | $10^5$ | $\sim 8$ m | $\sim 10\ \mu$s | $eta \sim 1$ | collisionless MHD |
| Warm ISM | $10^5$ | $10^4$ | $\sim 10$ m | $\sim 10\ \mu$s | $\beta \sim 1$ | partially ionized |
| Hot ISM / ICM | $10^3$–$10^6$ | $10^7$–$10^8$ | $10^2$–$10^4$ km | $\sim 0.1$–$10\ \mu$s | $\beta \sim 0.01$–$1$ | MHD |
| Accretion disk (AGN) | $10^{18}$–$10^{20}$ | $10^6$–$10^9$ | $\ll 1$ m | $\sim$ fs–ps | varies | radiation-dominated |
| Pulsar magnetosphere | $10^{12}$–$10^{15}$ | $\sim 10^7$ | tiny | ns | $\beta \ll 10^{-6}$ | force-free, QED regime |

These span 12 orders of magnitude in density and 4 in temperature;
the unifying description is the Vlasov–Maxwell system with different
orderings of $\lambda_D$, $r_g$, and collisionality.

## II.7 Instabilities relevant to astronomy

Beyond two-stream and tearing modes, the astrophysically important
instabilities include:

- **Firehose instability:** $p_\parallel - p_\perp > B^2/\mu_0$ drives
  Alfvén-wave growth; observed in the solar wind as the marginal
  stability bound $p_\perp/p_\parallel \gtrsim 1 - B^2/(\mu_0 p_\parallel)$
  (the double-adiabatic / CGL prediction, modified by collisions and
  expansion). Violation drives rapid scattering that restores
  marginal stability — a self-regulating plasma.
- **Mirror instability:** $p_\perp/p_\parallel > 1 + 1/\beta_\perp$
  produces magnetic mirrors and density enhancements; seen upstream of
  planetary bow shocks and in the magnetosheath.
- **Weibel instability:** counter-streaming populations generate
  current filaments and magnetic fields from an initially unmagnetized
  plasma; the leading candidate for magnetic-field generation in
  gamma-ray-burst afterglows and pulsar-wind nebulae (label:
  THEORETICALLY DERIVED, PRELIMINARY observational support).
- **Kelvin–Helmholtz instability** at shear layers (e.g., the heliospheric
  current sheet, jet boundaries) drives mixing and turbulence;
  observed by SDO and Parker Solar Probe.
- **Magnetorotational instability** (Balbus–Hawley): the angular-
  momentum transport mechanism in accretion disks, treated in detail
  in `magnetohydrodynamics.md`; growth rate $\gamma_{MRI} \sim
  \Omega/2$ for weak fields.

## II.8 Instruments and observations

Plasma physics in space is tested in situ: Parker Solar Probe (NASA,
2018–) samples the corona to within $\sim 8$ solar radii with fields,
plasma, and energetic-particle instruments, directly measuring the
Alfvén-critical surface, switchbacks (large-amplitude Alfvénic
fluctuations), and the source of the solar wind. Solar Orbiter (ESA)
adds remote-sensing context. Wind, ACE, and DSCOVR at L1 provide
continuous solar-wind monitoring. Cluster and MMS (NASA Magnetospheric
Multiscale) resolve electron-scale reconnection in Earth's
magnetotail with four-spacecraft tetrahedral gradients. On the ground,
radio interferometers (LOFAR, MWA, SKA pathfinders) map plasma emission
and Faraday rotation; optical instruments (DKIST, SST) resolve
chromospheric and coronal magnetic structure.

## II.9 Worked problem set (solutions sketched)

1. Compute $eta$ for the solar wind at 1 AU with $n=7\times10^6$ m⁻³,
   $T=10^5$ K, $B=5$ nT. $p = 2nk_BT \approx 1.9\times10^{-10}$ Pa;
   $p_B = B^2/2\mu_0 \approx 10^{-11}$ Pa; $\beta \approx 20$. The
   wind is plasma-pressure dominated at 1 AU but becomes
   magnetically dominated closer in (Parker spiral field $\propto
   1/r$ grows faster than pressure).
2. Estimate the coronal heating requirement: radiative + conductive
   losses in an active-region loop of $10^7$ m length are $\sim
   10^3$–$10^4$ W m⁻², requiring wave or reconnection dissipation of
   Alfvén waves with $B \sim 0.05$ T — consistent with observed
   wave fluxes only if dissipation is efficient (the coronal heating
   problem, label: STRONGLY SUPPORTED INCOMPLETE).
3. For an AGN jet with $B=1$ G ($10^{-4}$ T) and particle density
   $n=10^8$ m⁻³, $v_A = B/\sqrt{\mu_0 \rho} \approx 10^6$ m/s; the
   observed apparent superluminal motions ($\beta_{app} \sim 10$)
   require bulk Lorentz factors $\Gamma \sim 10$ with viewing angle
   $\theta \lesssim 1/\Gamma$ — the beaming solution (see
   `special_relativity.md` and `general_relativity.md`).

# Part III — Further Derivations and Worked Examples

## III.1 The Parker solar wind: a transonic plasma outflow

The steady, spherical, isothermal wind model derives the solar wind
from the plasma momentum equation. Conservation of mass gives
$\rho v r^2 = \dot M/(4\pi) = $ const, so $dv/v = -d\rho/\rho - 2dr/r$.
With $p = a_s^2\rho$ (isothermal sound speed
$a_s = \sqrt{k_B T/\bar m}$, $\bar m$ mean particle mass) and the solar
gravitational potential, the radial momentum equation becomes

$$\left(1 - \frac{a_s^2}{v^2}\right) v \frac{dv}{dr} =
\frac{2a_s^2}{r} - \frac{GM_\odot}{r^2}.$$

The right side vanishes at the **critical radius**
$r_c = GM_\odot/(2a_s^2)$. For a corona at $T \approx 1.5\times10^6$ K
($a_s \approx 1.5\times10^5$ m/s), $r_c \approx 4$–$5\,R_\odot$.
Regularity of the solution requires $v = a_s$ at $r = r_c$ — the flow
is transonic, passing from subsonic to supersonic exactly at the
critical point, just as in de Laval nozzle flow. Integrating the
Bernoulli-like form
$v^2 - 2a_s^2\ln v + 2GM_\odot/r = $ const
and applying the inner boundary condition $v \ll a_s$ at the base gives
a unique supersonic branch: $v \approx 400$–$800$ km/s at 1 AU, the
observed fast/slow wind ranges (DIRECTLY OBSERVED by in-situ
spacecraft; model is THEORETICALLY DERIVED, isothermal
approximation crude). The pressure-gradient term $2a_s^2/r$ plays the
role of the nozzle's area expansion; the solar wind is heated by
coronal processes (waves, reconnection — see II.5–II.6) not by
thermal expansion from the photosphere, which would predict speeds of
only $\sim$ tens of km/s.

**Worked example:** for $T = 1.5$ MK, $a_s = \sqrt{1.38\times10^{-23}
\times 1.5\times10^6 / (0.6\times1.67\times10^{-27})} \approx
1.4\times10^5$ m/s; $r_c = 6.67\times10^{-11}\times1.99\times10^{30}/
(2\times(1.4\times10^5)^2) \approx 3.4\times10^9$ m $\approx 5\,R_\odot$.
Parker Solar Probe measurements show the subsonic-to-supersonic
transition and Alfvén-critical surface indeed lie at $\sim$10–20
$R_\odot$ for typical conditions, consistent with a hotter or
non-isothermal critical point.

## III.2 Collisionless shocks and the jump conditions

Because Coulomb mean free paths in most astrophysical plasmas exceed
the system size, shocks are **collisionless**: particles interact via
collective electromagnetic fields (instabilities, wave–particle
scattering) rather than binary collisions. The Rankine–Hugoniot
conditions — conservation of mass, momentum flux, and energy flux
across the discontinuity — still apply in ideal MHD. For a
gas-dynamic shock of Mach number $M_1 = v_1/c_s$ and adiabatic index
$\gamma = 5/3$, the compression ratio is

$$r = \frac{\rho_2}{\rho_1} = \frac{(\gamma+1)M_1^2}{(\gamma-1)M_1^2+2}
\;\xrightarrow{M_1\gg1}\; \frac{\gamma+1}{\gamma-1} = 4,$$

and the post-shock temperature is
$k_B T_2 \approx \frac{3}{16}\bar m v_s^2$ for strong shocks
(THEORETICALLY DERIVED; real astrophysical shocks often show lower
effective compression because of cosmic-ray acceleration and
non-adiabatic effects — CONTESTED in detail). In a perpendicular
magnetized shock the tangential field is compressed by the same
factor, $B_2 = rB_1$, while for a parallel shock $B$ is unchanged.

**Astronomical applications:** supernova remnant blast waves ($v_s \sim
10^3$–$10^4$ km/s, Mach numbers $\sim10^2$–$10^3$, post-shock
$T \sim 10^7$–$10^8$ K producing X-ray emission and cosmic-ray
acceleration — DIRECTLY OBSERVED in X-rays and non-thermal emission);
the heliospheric termination shock where the solar wind meets the
interstellar medium (Voyager crossings, DIRECTLY OBSERVED at ~94 AU);
accretion shocks onto neutron stars and white dwarfs ($v_{ff} \sim
0.1c$–$0.5c$, requiring relativistic shock theory, STRONGLY SUPPORTED
INCOMPLETE); and cluster merger shocks observed in the radio
(relics/phoenixes) and X-ray (cold fronts).

## III.3 The double-adiabatic (CGL) closure

For a collisionless plasma with rapidly gyrating particles, Chew,
Goldberger, and Low derived the double-adiabatic equations by
conserving the first and second adiabatic invariants:
$p_\perp/(nB) = $ const and $p_\parallel n^3/B^2 = $ const. Equivalently
$p_\perp \propto nB$ and $p_\parallel \propto n^3/B^2$. Under
expansion in a diverging magnetic field, $p_\parallel$ falls faster
than $p_\perp$, driving $p_\parallel - p_\perp$ upward until the
**firehose instability** threshold $p_\parallel - p_\perp = B^2/\mu_0$
is reached; scattering by the resulting waves restores marginal
stability. Conversely, compression perpendicular to $\mathbf B$
increases $p_\perp$ until the **mirror instability** threshold
$p_\perp/p_\parallel = 1 + 1/\beta_\perp$ is reached. In situ
measurements in the solar wind confirm both bounds are approximately
saturated (OBSERVATIONALLY INFERRED → MULTI-OBSERVATION SUPPORTED),
making anisotropy regulation a quantitative test of collisionless
kinetic theory.

## III.4 Resistivity and the Lundquist number

The Spitzer resistivity of a fully ionized plasma scales as
$\eta \propto Z\,\ln\Lambda\, T^{-3/2}$ (THEORETICALLY DERIVED from
Fokker–Planck collision theory; a standard fit is
$\eta \approx 5.2\times10^{-5}\,Z\ln\Lambda\,(T/10^4\,{\rm K})^{-3/2}$
$\Omega\cdot$m). For a solar coronal loop with $T \sim 10^6$ K,
$\ln\Lambda \sim 20$, $\eta \sim 10^{-6}\,\Omega\cdot$m. The
resistive diffusion (Lundquist) time across a loop of length
$L = 10^8$ m is
$\tau_L = \mu_0 L^2/\eta \approx 10^{16}$ s $\sim 10^9$ yr —
utterly negligible. The magnetic Reynolds number
$Rm = \mu_0 vL/\eta$ for $v \sim 10^5$ m/s is then $\sim10^{12}$,
and the Lundquist number $S = \mu_0 v_A L/\eta \sim 10^{12}$–$10^{14}$.
Consequently all astrophysical reconnection and field evolution must
be mediated by non-ideal, non-resistive physics — anomalous resistivity,
turbulent diffusion, or kinetic-scale breaking of the frozen-in
condition (see II.5). This is why magnetic reconnection remains the
central unsolved problem of plasma astrophysics (label: STRONGLY
SUPPORTED INCOMPLETE).

## III.5 Plasma parameters as diagnostic tools

The dimensionless parameters of plasma physics function as
classifiers of the appropriate theory: $\beta = 2\mu_0 nk_BT/B^2$
compares thermal to magnetic pressure; $Rm$ and $S$ compare
advection to resistive and Alfvénic timescales; the plasma
parameter $\Lambda = n\lambda_D^3$ measures collective vs
individual behavior; and $\omega_{ce}/\nu_{\rm coll}$ measures
magnetization. A worked classification: the solar wind at 1 AU has
$\beta \approx 1$–$20$ (II.9), $S \sim 10^{11}$, and is
collisionless ($\Lambda \sim 10^{10}$); the solar corona has
$\beta \ll 1$, $S \sim 10^{12}$; the intracluster medium has
$\beta \sim 10^2$–$10^3$; pulsar magnetospheres have
$\beta \ll 10^{-6}$ (force-free). These regimes determine which
terms survive in the momentum equation and which wave modes are
accessible — the foundation for the MHD treatment in
`magnetohydrodynamics.md`.

## Bibliography

Books:
- Chen, F.F., *Introduction to Plasma Physics and Controlled Fusion*,
  2nd ed., Springer, 1984.
- Boyd & Sanderson, *The Physics of Plasmas*, Cambridge, 2003.
- Spitzer, L., *Physics of Fully Ionized Gases*, 2nd ed., Wiley, 1962.
- Kulsrud, R.M., *Plasma Physics for Astrophysics*, Princeton, 2005.
- Baumjohann & Treumann, *Basic Space Plasma Physics*, Imperial
  College Press, 1997.

Review articles:
- Kulsrud, *Plasma astrophysics: key issues in plasma astrophysics*,
  Annu. Rev. Astron. Astrophys. 43, 63 (2005).
- Loureiro & Uzdensky, *Magnetic reconnection: from the Sweet–Parker
  model to stochastic plasmoid chains*, Plasma Phys. Control. Fusion
  58, 014021 (2016).
- Zweibel & Yamada, *Magnetic reconnection in astrophysical and
  laboratory plasmas*, Annu. Rev. Astron. Astrophys. 47, 291 (2009).

Original papers:
- Langmuir, I., *Oscillations in ionized gases*, Proc. Natl. Acad.
  Sci. USA 14, 628 (1928).
- Alfven, H., *Existence of electromagnetic-hydrodynamic waves*,
  Nature 150, 405 (1942).
- Parker, E.N., *Dynamics of the interplanetary gas and magnetic
  fields*, ApJ 128, 664 (1958).
- Balbus & Hawley, *A powerful local shear instability in weakly
  magnetized disks*, ApJ 376, 214 (1991).

Web: NASA ADS; space plasma mission archives (NASA, ESA, JAXA).

## Glossary

- **Plasma:** ionized gas with collective EM behavior.
- **Debye length λ_D:** charge-screening distance.
- **Plasma frequency ω_p:** natural electron oscillation frequency.
- **Gyrofrequency ω_c:** cyclotron frequency of charged particle.
- **Gyroradius r_L:** radius of helical particle orbit.
- **Quasineutrality:** local charge balance.
- **Magnetic reconnection:** topological rearrangement of field lines.
- **Alfvén speed v_A:** speed of magnetic disturbances.
- **Lundquist number S:** ratio of advective to resistive timescales.

## Equation and symbol index

| Symbol | Meaning | Units |
|---|---|---|
| $\lambda_D$ | Debye length | m |
| $\omega_{pe}$ | electron plasma frequency | rad s⁻¹ |
| $\omega_{ce}$ | electron cyclotron frequency | rad s⁻¹ |
| $r_L$ | Larmor/gyroradius | m |
| $v_A$ | Alfvén speed | m s⁻¹ |
| $S$ | Lundquist number | dimensionless |
| $\Gamma$ | plasma coupling parameter | dimensionless |
| $\nu_{\rm coll}$ | collision frequency | s⁻¹ |
| $n_e$ | electron number density | m⁻³ |
| $T_e$ | electron temperature | K or eV |

## Suggested further study

- Chen (1984); Kulsrud (2005); for MHD applications: Priest,
  *Magnetohydrodynamics of the Sun*; for space physics: Kivelson &
  Russell, *Introduction to Space Physics*.

---

