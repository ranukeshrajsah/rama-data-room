---
domain_id: AA-05-065
title: Radiation Physics
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-physical-foundations
evidence_labels: [EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, CONTESTED, SPECULATIVE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/05_PHYSICAL_FOUNDATIONS/radiation_physics.md
document_type: document
last_reviewed: 2026-11-24
---

# Radiation Physics








## Abstract

Radiation physics is the study of the emission, propagation, and
interaction of electromagnetic radiation — the primary messenger of
astronomy. It encompasses the quantum nature of light, the
classification of radiative processes (thermal, scattering, atomic,
nuclear), the radiative transfer equation that governs how radiation
travels through matter, and the instrumental physics of detection.
This treatise develops blackbody radiation and its astrophysical
applications, atomic and molecular transitions, scattering processes,
the radiative transfer equation and its solutions, and the connection
to telescopes and detectors. Because virtually all astronomical
information arrives as radiation, this treatise underpins the entire
observational enterprise. Constants follow CODATA 2018/2022 and
`31_ASTRONOMICAL_CONSTANTS/CONSTANTS.md`.

**Keywords:** blackbody radiation, radiative transfer, opacity,
emissivity, Planck function, Wien's law, Rayleigh–Jeans, scattering,
photoelectric effect, synchrotron radiation, inverse Compton.

## 1. Definition and scope

Radiation physics covers the electromagnetic spectrum from radio
(~MHz) to gamma rays (>TeV) and beyond, plus the particle radiation
(cosmic rays, neutrinos) treated in `particle_physics.md` (AA-05-059).
Scope: classical electrodynamics + quantum mechanics of light–matter
interaction; the radiative transfer equation for macroscopic media;
instrumentation principles. It does not cover the quantum field theory
of photons in detail (see QFT texts) or gravitational waves (a
separate messenger).

## 2. Historical origins and development

The field descends from Newton's corpuscular hypothesis, Huygens'
wave theory, Young's interference (1801), Maxwell's unification of
electromagnetism (1865), and Hertz's radio waves (1887). The quantum
era began with Planck's blackbody law (1900), Einstein's photon
(1905), Bohr's atom (1913), and the matrix/wave mechanics of
1925–26. Key radiation phenomena were identified in the early 20th
century: the photoelectric effect, Compton scattering (1923),
synchrotron radiation (Schwinger 1949 theory; observed earlier), and
bremsstrahlung. The post-war period brought radio astronomy (Jansky
1932), X-ray astronomy (Uhuru 1970), and the development of modern
detectors. The 20th century also saw the maturation of radiative
transfer theory (Schwarzschild, Eddington, Chandrasekhar, Sobolev).

## 3. Fundamental physical principles

### 3.1 The photon and light–matter interaction

Light consists of photons of energy $E = h\nu = hc/\lambda$ and
momentum $p = h/\nu = h/\lambda$. Interactions with matter:

- **Absorption:** photon energy raises an atom/molecule to an excited
  state or ejects an electron (photoionization).
- **Emission:** spontaneous (excited state decays), stimulated
  (Einstein B coefficient — the basis of lasers and masers), and
  thermal (blackbody).
- **Scattering:** elastic (Thomson, Rayleigh) or inelastic
  (Compton, Raman).

Einstein's coefficients relate absorption, spontaneous emission, and
stimulated emission; detailed balance gives the Planck function.

### 3.2 Blackbody radiation

A blackbody absorbs all incident radiation and emits a spectrum
depending only on temperature $T$. The spectral radiance per unit
frequency is

$$B_\nu(T) = \frac{2h\nu^3}{c^2}\frac{1}{e^{h\nu/k_BT} - 1},$$

and per unit wavelength

$$B_\lambda(T) = \frac{2hc^2}{\lambda^5}\frac{1}{e^{hc/(\lambda k_BT)} - 1}.$$

**Derivation sketch:** Planck's law follows from the quantized
oscillator energy levels $E_n = nh\nu$ and Bose statistics; the
integral over all frequencies gives the Stefan–Boltzmann law

$$F = \sigma T^4, \qquad \sigma = \frac{2\pi^5 k_B^4}{15h^3c^2}
= 5.670374...\times10^{-8}\ {\rm W\,m^{-2}K^{-4}},$$

the total flux emitted by a blackbody surface. Wien's displacement law
$\lambda_{\rm max} T = 2.898\times10^{-3}$ m·K gives the peak wavelength.

**Worked example:** the Sun's photosphere ($T \approx 5778$ K) peaks at
$\lambda_{\rm max} = 2.898\times10^{-3}/5778 = 5.02\times10^{-7}$ m
$= 502$ nm — green light, consistent with the Sun appearing white-yellow.
For a 10,000 K star: $\lambda_{\rm max} = 290$ nm (UV); for a
$10^6$ K corona: $\lambda_{\rm max} = 2.9$ nm (soft X-rays).

**Regimes:** Rayleigh–Jeans ($h\nu \ll k_BT$): $B_\nu \approx 2\nu^2
k_BT/c^2$ — classical, valid at radio wavelengths; Wien ($h\nu \gg
k_BT$): exponential cutoff — the ultraviolet catastrophe that motivated
quantum theory.

### 3.3 Kirchhoff's laws

Good absorbers are good emitters: emissivity $\epsilon_\nu$ and
absorptivity $\alpha_\nu$ satisfy $\epsilon_\nu/\alpha_\nu = B_\nu(T)$.
A gray body has $\epsilon_\nu$ independent of frequency; a blackbody
has $\epsilon_\nu = 1$.

## 4. Atomic and molecular radiation

### 4.1 Bound–bound transitions

Atoms emit/absorb at discrete frequencies corresponding to energy-level
differences $h\nu = E_u - E_l$. The Einstein coefficients give
spontaneous emission rate $A_{ul}$, absorption $B_{lu}\rho_\nu$, and
stimulated emission $B_{ul}\rho_\nu$ with $g_l B_{lu} = g_u B_{ul}$
and $A_{ul}/B_{ul} = 8\pi h\nu^3/c^3$. Spectral lines carry information
about composition, temperature, density, velocity, and magnetic field
(Zeeman splitting).

### 4.2 Bound–free and free–free

Photoionization (bound–free) produces continuum edges; recombination
produces continuum + line emission. Free–free (bremsstrahlung)
emission from accelerating charges has emissivity

$$j_\nu^{\rm ff} = \frac{8}{3}\sqrt{\frac{2\pi}{3}}\frac{Z^2 e^6 n_e
n_i}{m_e^{3/2}c^2\sqrt{k_BT}}\,g_{\rm ff}\,e^{-h\nu/k_BT},$$

with Gaunt factor $g_{\rm ff}$ of order unity — the dominant continuum
process in hot ionized plasmas (H II regions, coronae, ICM).

### 4.3 Scattering

- **Thomson scattering:** low-energy photons scatter off free electrons
  with cross section
  $\sigma_T = 8\pi r_e^2/3 = 6.6524587\times10^{-29}$ m²
  ($r_e = e^2/(4\pi\varepsilon_0 m_e c^2) = 2.818\times10^{-15}$ m —
  classical electron radius). Frequency-independent; important in
  electron-scattering-dominated atmospheres.
- **Rayleigh scattering:** scattering by particles much smaller than
  wavelength; $\propto \lambda^{-4}$ — responsible for blue sky,
  reddening of starlight.
- **Compton scattering:** inelastic scattering for $h\nu \gtrsim m_e
  c^2$; the Compton wavelength $\lambda_C = h/(m_e c) = 2.426\times
  10^{-12}$ m sets the scale. Inverse Compton scattering (low-energy
  photons gain energy from relativistic electrons) produces X-rays and
gamma rays in AGN jets, pulsar wind nebulae, and gamma-ray bursts.
- **Synchrotron radiation:** relativistic electrons spiraling in
  magnetic fields emit a power-law continuum — dominant in radio
  galaxies, supernova remnants, and pulsar wind nebulae.

## 5. The radiative transfer equation

### 5.1 Derivation

Consider radiation intensity $I_\nu$ (specific intensity, W m⁻² sr⁻¹
Hz⁻¹) traveling through a medium. Along a ray, absorption (opacity
$\kappa_\nu$) removes intensity, emission ($j_\nu$, emissivity) adds it:

$$\frac{dI_\nu}{ds} = -\kappa_\nu \rho I_\nu + j_\nu.$$

Defining optical depth $d\tau_\nu = \kappa_\nu\rho\,ds$ and source
function $S_\nu = j_\nu/(\kappa_\nu\rho)$:

$$\frac{dI_\nu}{d\tau_\nu} = -I_\nu + S_\nu.$$

This is a first-order linear ODE with formal solution

$$I_\nu(\tau_\nu) = I_\nu(0)e^{-\tau_\nu} + \int_0^{\tau_\nu}
S_\nu(\tau_\nu')e^{-(\tau_\nu - \tau_\nu')}d\tau_\nu'.$$

**Physical meaning:** intensity at optical depth $\tau$ is the
incident intensity attenuated by $e^{-\tau}$ plus emission from the
overlying layers weighted by their optical depth. At $\tau = 1$ we see
"one optical depth" into the medium.

**Limiting cases:**
- Optically thin ($\tau \ll 1$): $I_\nu \approx I_\nu(0) + j_\nu L$ —
  emission adds without significant absorption (H II regions, thin
  coronae).
- Optically thick ($\tau \gg 1$): $I_\nu \approx S_\nu$ — the source
  function; for LTE, $S_\nu = B_\nu(T)$ — blackbody.

### 5.2 Opacity and emissivity

Opacity $\kappa_\nu$ (cm² g⁻¹ or m² kg⁻¹) measures absorption per
unit mass; emissivity $j_\nu$ (W m⁻³ sr⁻¹ Hz⁻¹) measures emission per
unit volume. Kirchhoff's law gives $j_\nu/\kappa_\nu = B_\nu(T)$ in LTE.
Opacities are dominated by bound–bound, bound–free, free–free,
scattering, and (at high energies) pair production processes. Tables
(e.g., OPAL, OP) provide Rosseland and Planck mean opacities for
stellar models.

### 5.3 Moments and diffusion approximation

Integrating the transfer equation over solid angle gives the radiation
energy density $u_\nu$, flux $\vec F_\nu$, and pressure tensor
$\mathbf{P}_\nu$. In the diffusion approximation (optically thick,
nearly isotropic radiation):

$$\vec F_\nu = -\frac{c}{3\kappa_\nu\rho}\nabla u_\nu =
-\frac{4\pi}{3\kappa_\nu\rho}\nabla B_\nu(T) \quad \text{(LTE)},$$

the radiative diffusion equation — the basis of stellar energy
transport.

**Worked example — stellar radiative diffusion:** in the Sun's
radiative interior, $\kappa \sim 1$ cm²/g, $\rho \sim 1$ g/cm³,
$T$ varies from $7\times10^6$ K (center) to $2\times10^7$... 
Actually the relevant quantity is the temperature gradient;
the diffusion approximation gives $F = -(4acT^3/3\kappa\rho)\nabla T$.
For $T = 10^7$ K, $dT/dr \sim 10^{-4}$ K/m... this is the standard
stellar-structure machinery; see stellar physics treatises.

## 6. Instrumentation and measurement

Radiation is detected by:

- **Photographic plates** (historical): linear response, archival value.
- **Photomultiplier tubes (PMTs):** single-photon counting, fast
timing — basis of Cherenkov detectors (H.E.S.S., MAGIC, VERITAS,
CTA) and neutrino telescopes.
- **CCDs and CMOS:** array detectors for optical/NIR imaging and
  spectroscopy.
- **Bolometers:** thermal detectors measuring total absorbed power —
  far-IR/sub-mm (Herschel, ALMA), CMB (Planck).
- **Semiconductor detectors:** Si/Ge CCDs, X-ray CCDs (Chandra, XMM),
  gamma-ray (CdZnTe, LaBr₃).
- **Radio receivers:** heterodyne mixers, bolometer arrays, aperture
  synthesis interferometry (VLA, ALMA, EHT).
- **Gamma-ray detectors:** pair-conversion telescopes (Fermi-LAT),
  atmospheric Cherenkov telescopes (IACTs), air-shower arrays
  (HAWC, LHAASO).

Key detector figures of merit: quantum efficiency, spectral resolution,
temporal resolution, field of view, background rejection, and
sensitivity (minimum detectable flux). Modern astronomy is
photon-starved — detecting individual photons is routine at high
energies, so every detected photon carries maximal information.

## 7. Astronomical applications

This treatise IS the foundation of observational astronomy:

1. **Stellar photometry and spectroscopy:** blackbody + atmospheric
   models fit observed spectra; line strengths diagnose abundances,
   temperature, gravity, rotation, magnetic fields.
2. **Distance measurement:** flux $F = L/(4\pi d^2)$ relates observed
   flux to luminosity; standard candles (Cepheids, SNe Ia, TRGB) rely
   on calibrated luminosities. Extinction/reddening corrects for
   interstellar absorption and scattering.
3. **Planetary and solar physics:** thermal emission from planets and
   moons; reflected sunlight; auroral and airglow emission; solar
   spectral irradiance.
4. **High-energy astrophysics:** synchrotron, inverse Compton,
   bremsstrahlung, and nuclear line emission produce the radio through
   gamma-ray sky; gamma-ray bursts, AGN, pulsars, and supernova
   remnants are all radiative phenomena.
5. **Cosmology:** the CMB is near-perfect blackbody radiation at
   $T = 2.72548$ K (COBE FIRAS, DIRECTLY OBSERVED); its anisotropies
   encode cosmological parameters; redshift stretches all wavelengths
   by $(1+z)$.
6. **Radiative processes in extreme environments:** pair production
   ($\gamma\gamma \to e^+e^-$) attenuates TeV gamma rays from distant
   sources; photon splitting and vacuum birefringence (QED) may occur
   near magnetars.

## 8. Important discoveries and contributors

Planck, Einstein, Bohr, Compton, Röntgen (X-rays, 1895), Hertz
(radio), Jansky (Galactic radio emission, 1932), Reber (radio
telescopes), Uhuru (X-ray astronomy), Pontecorvo (neutrinos),
Chandrasekhar (radiative transfer), Sobolev (moving atmospheres),
Rybicki & Lightman (*Radiative Processes in Astrophysics*, 1979 — the
standard text).

## 9. Classification systems

- **Thermal vs non-thermal** emission (blackbody vs power-law).
- **Line vs continuum** radiation.
- **Emission vs absorption** vs scattering.
- **Optically thin vs thick** regimes.
- **Wavelength regimes:** radio, IR, optical, UV, X-ray, gamma-ray.
- **Mechanism:** bremsstrahlung, synchrotron, Compton, atomic, nuclear,
  maser, Cherenkov.

## 10. Current research, uncertainties, unsolved problems

- Non-LTE radiative transfer in complex geometries (winds, disks,
  outflows) — computationally intensive.
- Dust opacity and its wavelength dependence — affects star formation
  and galaxy evolution.
- The cosmic infrared background and its sources.
- High-energy processes near compact objects (pair cascades,
  photon splitting).
- Polarization physics (synchrotron, scattering, magnetic field
  diagnostics) — increasingly important with new instruments.

## 11. Interdisciplinary relationships

Radiation physics connects to atomic physics, plasma physics (63),
MHD (64), quantum mechanics, and instrumentation (08). It is the
common language of virtually all observational astronomy.

## 12. Comprehensive synthesis

Radiation physics is the bridge between the microscopic world of
quantum transitions and the macroscopic universe we observe. The
radiative transfer equation — deceptively simple in form — governs how
information escapes from stellar interiors, accretion disks, and
galactic nuclei to reach our telescopes. Understanding emission and
absorption processes is prerequisite to interpreting every
d astronomical observation; the field remains essential as
instrumentation pushes to new wavelengths and sensitivities.

## 13. Extended development: deriving the key radiative processes

### 13.1 Planck's law from mode counting

The spectral radiance of a blackbody follows from counting
electromagnetic modes in a cavity. In a volume $V$, the number of
modes per unit frequency per unit solid angle is $8\pi\nu^2/c^3$
(two polarizations × $4\pi$ steradians × phase-space density
$\nu^2/c^3$). Each mode carries mean energy
$\langle E\rangle = h\nu/(e^{h\nu/kT}-1)$ in thermal equilibrium
(Bose–Einstein statistics). Combining:

$$B_\nu(T) = \frac{2h\nu^3}{c^2}\frac{1}{e^{h\nu/k_BT}-1}.$$

The factor $2h\nu^3/c^2$ is the vacuum mode density; the Bose factor
gives the thermal occupation. In the Rayleigh–Jeans limit
($h\nu \ll kT$): $B_\nu \approx 2\nu^2 kT/c^2$ — classical equipartition.
In the Wien limit ($h\nu \gg kT$): $B_\nu \approx (2h\nu^3/c^2)e^{-h\nu/
kT}$ — exponential suppression of high-energy modes.

### 13.2 Wien's displacement law and Stefan–Boltzmann law

Maximizing $B_\nu$ over frequency gives $\nu_{\max} = 2.82\,kT/h$;
in wavelength form $\lambda_{\max}T = 2.898\times10^{-3}\ \mathrm{m\,K}$
(Wien's law). Integrating $B_\nu$ over all frequencies:

$$\sigma_{\rm SB} = \frac{2\pi^5 k_B^4}{15h^3c^2}
= 5.670374419\times10^{-8}\ \mathrm{W\,m^{-2}\,K^{-4}},$$

and the total flux from a surface is $F = \sigma_{\rm SB} T^4$. The
numerical coefficient involves $\zeta(4) = \pi^4/90$ from the Bose
integral — a beautiful connection between blackbody radiation and
the Riemann zeta function.

### 13.3 Thomson scattering cross-section

For photon energies $h\nu \ll m_ec^2$, scattering off a free electron
is elastic in the electron rest frame. The differential cross-section
is

$$\frac{d\sigma_T}{d\Omega} = \frac{r_e^2}{2}(1 + \cos^2\theta),$$

where $r_e = e^2/(4\pi\varepsilon_0 m_ec^2) = 2.82\times10^{-15}\
\mathrm{m}$ is the classical electron radius. Integrating over solid
angle gives $\sigma_T = 8\pi r_e^2/3 = 6.6525\times10^{-29}\
\mathrm{m^2}$ — independent of frequency (gray opacity) and the
dominant source of opacity in ionized gas at optical/UV wavelengths.
This is what sets the Eddington luminosity.

### 13.4 Boltzmann equation and its moments

The Boltzmann equation for the photon distribution function $f(\vec r,
\hat n, \nu)$ is

$$\frac{1}{c}\frac{\partial f}{\partial t} + \hat n\cdot\nabla f
= \left(\frac{\partial f}{\partial t}\right)_{\rm coll}.$$

Taking moments (integrating over solid angle weighted by $1$, $\hat n$,
$\hat n\hat n$) yields conservation equations for energy density
$u$, flux $\vec F$, and pressure tensor $\mathbf{P}$ — the foundation
of radiative transfer. The zeroth moment gives energy conservation;
the first gives momentum conservation (radiation pressure force);
the second relates pressure to the Eddington tensor. In the diffusion
limit ($\tau \gg 1$), $\mathbf{P} \approx u\mathbf{I}/3$ (isotropic)
and $\vec F = -(c/3\kappa\rho)\nabla u$ — Fick's law for radiation.

## 14. Extended development: radiative processes in detail

### 14.1 Bremsstrahlung (free–free emission)

Accelerating charges radiate; for electron-ion collisions the
emissivity per unit volume is

$$j_\nu^{\rm ff} = \frac{8}{3}\left(\frac{2\pi}{3}\right)^{1/2}
\frac{Z^2 e^6 n_e n_i}{m_e^2 c^3}\left(\frac{m_e}{kT}\right)^{1/2}
g_{\rm ff}(\nu,T)e^{-h\nu/kT},$$

where $g_{\rm ff} \sim 1$ is the Gaunt factor (quantum correction).
The spectrum is roughly flat at low frequencies and cuts off
exponentially at $h\nu \sim kT$. Bremsstrahlung dominates X-ray
emission from hot ($T \gtrsim 10^6\ \mathrm{K}$) optically thin plasma
— the mechanism behind cluster X-ray emission and supernova remnant
continuum.

### 14.2 Synchrotron emission

Relativistic electrons spiraling in magnetic fields emit
synchrotron radiation with characteristic frequency

$$\nu_c = \frac{3eB\gamma^2}{4\pi m_ec} \approx 4.2\ \mathrm{MHz}\times
B[\mathrm{G}]\,\gamma^2.$$

The spectrum is a power law $F_\nu \propto \nu^{-(p-1)/2}$ for an
electron energy distribution $N(E) \propto E^{-p}$. Synchrotron
emission is the dominant non-thermal process in radio astronomy —
from supernova remnants to AGN jets to galaxy clusters. The same
electrons produce inverse-Compton emission at higher energies by
scattering background photons, creating the characteristic
synchrotron-self-Compton spectrum of blazars.

### 14.3 Recombination and line emission

When an electron is captured by an ion, it cascades through bound
states emitting photons. The recombination coefficient
$\alpha_B(T) \propto T^{-1/2}$ gives the rate of recombinations per
unit volume $= \alpha_B n_e n_p$. For H II regions, the balance
between ionizations (by UV photons from hot stars) and recombinations
determines the nebular emission measure $EM = \int n_e^2 dl$. The
H$\alpha$ line ($\lambda = 6563\ \mathrm{\AA}$) is the workhorse of
star-formation studies; its luminosity directly measures the ionizing
photon rate.

### 14.4 Two-photon emission and forbidden lines

Some transitions are "forbidden" by electric-dipole selection rules
but proceed via magnetic-dipole or electric-quadrupole transitions
with much longer lifetimes ($\sim$seconds vs nanoseconds). In low-
density gas these metastable states decay radiatively before
collisional de-excitation, producing the famous forbidden lines:
[O III] $\lambda 5007$ (auroral/nebular diagnostics), [N II]
$\lambda 6583$, [S II] $\lambda\lambda 6716,6731$ (density
diagnostics via line ratio). These lines are the primary tools for
mapping ionized gas in galaxies and determining nebular physical
conditions **[DIRECTLY OBSERVED]**.

### 14.5 Masers and lasers in space

Population inversion — more atoms in an excited state than the ground
state — leads to stimulated emission and maser (microwave) or laser
(optical/IR) action. Astrophysical masers are common: OH masers in
star-forming regions ($\lambda = 18\ \mathrm{cm}$), H$_2$O masers in
AGN and star-forming regions ($\lambda = 1.35\ \mathrm{cm}$), and
SiO masers in evolved-star envelopes. These masers trace dense,
shocked gas and are used for astrometry (parallax distances to
star-forming regions) and magnetic-field mapping (Zeeman splitting).

## 15. Extended development: worked examples

### Example 1 — Blackbody flux from a star

The Sun's photosphere has $T_{\rm eff} = 5778\ \mathrm{K}$. Its
bolometric flux at Earth is

$$F = \sigma_{\rm SB} T^4 \left(\frac{R_\odot}{d}\right)^2
= 5.67\times10^{-8}(5778)^4 (6.96\times10^8/1.496\times10^{11})^2
= 1361\ \mathrm{W\,m^{-2}}.$$

This is the solar constant — the total electromagnetic power per unit
area at Earth's orbit. The peak wavelength is
$\lambda_{\max} = 2.898\times10^{-3}/5778 = 5.0\times10^{-7}\
\mathrm{m} = 500\ \mathrm{nm}$, in the visible band — explaining why
our eyes evolved to peak sensitivity near 500–550 nm.

### Example 2 — Dust equilibrium temperature

A dust grain at distance $r$ from a star of luminosity $L$ absorbs
stellar radiation over its cross-section $\pi a^2$ and re-emits
thermally over $4\pi a^2$. Equilibrium gives

$$T_{\rm dust} = T_*\left(\frac{R_*}{2r}\right)^{1/2}
\left(\frac{\langle Q_{\rm abs}\rangle_*}{\langle Q_{\rm abs}\rangle_T}
\right)^{1/4}.$$

For the Sun at 1 AU: $T_{\rm dust} = 5778(6.96\times10^8/(2\times
1.496\times10^{11}))^{1/2} = 279\ \mathrm{K}$ (with $Q$ factors
near unity in the IR). At 100 AU (Kuiper belt): $T \approx 28\
\mathrm{K}$; at 10 pc from a $L = 10^4 L_\odot$ star:
$T \approx 90\ \mathrm{K}$ — the temperatures probed by far-IR and
sub-mm observations of protoplanetary disks.

### Example 3 — Eddington luminosity and radiation pressure

For a $1\ M_\odot$ object: $L_{\rm Edd} = 1.26\times10^{31}\
\mathrm{W} = 3.3\times10^4 L_\odot$. At the photosphere, radiation
pressure $P_{\rm rad} = L/(4\pi R^2 c)$ balances gravity when
$L = L_{\rm Edd}$. For stars more massive than $\sim100\ M_\odot$,
the Eddington limit approaches the observed maximum stellar mass —
evidence that radiation pressure sets the upper mass limit for
stars **[OBSERVATIONALLY INFERRED]**.

### Example 4 — Compton scattering energy shift

A low-energy photon ($h\nu \ll m_ec^2$) scattering off a
non-relativistic electron loses a fraction

$$\frac{\Delta\nu}{\nu} \approx -\frac{h\nu}{m_ec^2}(1-\cos\theta).$$

For CMB photons ($h\nu \sim 6\times10^{-4}\ \mathrm{eV}$) scattering
off hot cluster gas ($kT \sim 5\ \mathrm{keV}$, electron thermal
energy $\gg h\nu$), the electrons transfer energy to the photons —
the **Sunyaev–Zel'dovich effect**, a spectral distortion used to
detect galaxy clusters independent of redshift **[DIRECTLY OBSERVED]**.
The Compton $y$-parameter $y = (kT_e/m_ec^2)\tau_e$ quantifies the
distortion strength.

### Example 5 — Optical depth and the diffusion approximation

In a stellar interior, photons scatter $N \sim \tau^2$ times before
escaping, where $\tau = \kappa\rho R$ is the optical depth. For the
Sun, $\tau \sim 10^7$ at the center, giving $N \sim 10^{14}$
scatterings and a photon diffusion time

$$t_{\rm diff} \approx \frac{R^2}{c\lambda_{\rm mfp}} \sim
\frac{3R^2\kappa\rho}{c} \sim 10^5\ \mathrm{yr}.$$

This explains why solar luminosity is set by the core's energy
generation rate, not by how quickly photons can escape — the Sun
would take $10^5$ years to radiate away its current photon energy
content, yet has been shining for $4.6\times10^9$ years.

## 16. Extended development: additional astronomical applications

### 16.1 Spectral energy distribution fitting

Multi-wavelength photometry and spectroscopy constrain physical
parameters through SED fitting. For stars, model atmospheres
(ATLAS9, PHOENIX, MARCS) predict fluxes as functions of
$T_{\rm eff}$, $\log g$, and metallicity; fitting observed photometry
yields these parameters with uncertainties. For galaxies, stellar
population synthesis models (BC03, FSPS, Prospector) combine stellar
evolution tracks with dust attenuation and nebular emission to fit
the full UV-to-IR SED, constraining stellar mass, star-formation
history, dust content, and metallicity. The James Webb Space
Telescope's deep fields provide rest-frame UV-to-optical SEDs for
galaxies at $z \sim 1$–10, revolutionizing our understanding of early
galaxy formation **[OBSERVATIONALLY INFERRED]**.

### 16.2 Polarization and scattering diagnostics

Polarization arises from scattering (Rayleigh, Thomson, dust),
synchrotron emission, and Zeeman effects. The degree and angle of
polarization constrain geometry and magnetic fields:

- **Interstellar polarization**: dichroic absorption by aligned dust
  grains traces the Galactic magnetic field; Planck measured the
  polarized dust foreground across the sky.
- **AGN polarization**: scattered light reveals hidden nuclei in
  Type 2 Seyfert galaxies; polarization position angles constrain
  scattering geometry.
- **CMB polarization**: E-modes trace density perturbations; B-modes
  would signal primordial gravitational waves — not yet detected
  **[PRELIMINARY]**.

### 16.3 Non-LTE effects in stellar atmospheres

Local thermodynamic equilibrium (LTE) assumes collisional processes
dominate over radiative ones, so level populations follow the Boltzmann
distribution at the local temperature. In low-density regions (stellar
chromospheres, winds, nebulae), radiative rates exceed collisional
rates and LTE fails — requiring full non-LTE statistical equilibrium
calculations. Non-LTE effects are crucial for interpreting strong
lines (H$\alpha$, Ca II H&K, UV resonance lines) and for determining
accurate abundances from spectral analysis **[THEORETICALLY DERIVED]**.

### 16.4 Radiative transfer in moving media

When gas moves at velocity $v$ comparable to thermal speeds, the
radiative transfer equation must be solved in the comoving frame,
accounting for Doppler shifts and aberration. This is essential for
stellar winds, expanding supernova envelopes, and accretion flows.
The Sobolev approximation — treating each line as locally interacting
only with a narrow velocity range — greatly simplifies the problem
and is widely used in stellar atmosphere and wind modeling.
Relativistic effects become important in jets and GRB fireballs,
requiring covariant radiative transfer.

## 17. Extended development: radiative transfer in stellar interiors

### 17.1 The diffusion approximation

Deep inside stars, the radiation field is nearly isotropic and the
flux is small compared to the energy density. Expanding the transfer
equation in powers of $1/\tau$ gives the diffusion equation

$$\vec F = -\frac{c}{3\kappa\rho}\nabla u = -D\nabla u,
\qquad D = \frac{c}{3\kappa\rho},$$

where $u = aT^4$ is the radiation energy density and $D$ is the
radiative diffusivity. This is Fick's law for photons: energy flows
down the gradient of radiation energy density, with diffusion
coefficient set by opacity. For the Sun, $\kappa \sim 1\ \mathrm{cm^2\,
g^{-1}}$ and $\rho \sim 1\ \mathrm{g\,cm^{-3}}$ give
$D \sim 10^{12}\ \mathrm{cm^2\,s^{-1}}$ — comparable to turbulent
viscosity but much larger than molecular thermal conductivity.

### 17.2 Radiative equilibrium in stars

In a static star, the luminosity $L(r)$ generated interior to radius
$r$ must equal the radiative flux through that shell:

$$L(r) = 4\pi r^2 F(r) = -\frac{16\pi r^2}{3\kappa\rho}
\frac{d(aT^4)}{dr}.$$

This is the radiative temperature gradient — the equation that
replaces the adiabatic gradient in radiative zones. The Schwarzschild
criterion for convection: convection occurs when the radiative
gradient exceeds the adiabatic one, i.e., when radiative transport
cannot carry the required flux without becoming unstable. In the Sun,
the outer ~30% by radius is convective; the inner ~70% is radiative.

### 17.3 Opacity sources

Radiative opacity $\kappa$ (cm²/g) has several contributions:

- **Electron scattering** (Thomson): $\kappa_{\rm es} = 0.2(1+X)$
  cm²/g, where $X$ is hydrogen mass fraction — dominant in hot,
  ionized gas.
- **Free–free (bremsstrahlung)**: $\kappa_{\rm ff} \propto \rho
  T^{-3.5}$ — dominant in cool, dense gas.
- **Bound–free (photoionization)**: $\kappa_{\rm bf} \propto \rho
  T^{-3}$ — important in partially ionized gas.
- **Bound–bound (lines)**: millions of spectral lines contribute
  significantly, especially in cooler stars; line blanketing is a
  major uncertainty in stellar models.
- **Molecular and dust opacity**: dominant in cool stars and
  protoplanetary disks.

The total opacity determines the stellar structure: high opacity →
steep temperature gradients → convection; low opacity → radiative
diffusion suffices.

### 17.4 Worked example: solar radiative gradient

At $r = 0.5 R_\odot$ in the Sun, $\rho \approx 10\ \mathrm{g\,cm^{-3}}$,
$T \approx 5\times10^6\ \mathrm{K}$, $L(r) \approx 0.5 L_\odot$.
With $\kappa \approx 1\ \mathrm{cm^2\,g^{-1}}$:

$$\frac{dT}{dr} = -\frac{3\kappa\rho L(r)}{64\pi r^2 \sigma T^3}
= -\frac{3(1)(10)(2\times10^{33})}{64\pi(3.5\times10^{10})^2
(5.67\times10^{-5})(5\times10^6)^3}$$

$$\approx -\frac{6\times10^{34}}{64\pi(1.2\times10^{21})(5.67\times
10^{-5})(1.25\times10^{20})} \approx -4\times10^{-8}\ \mathrm{K\,cm^{-1}}.$$

Over a pressure scale height $H_p \sim 10^{10}\ \mathrm{cm}$, this
gives $\Delta T \sim 4\times10^5\ \mathrm{K}$ — consistent with the
temperature drop across the radiative zone. [THEORETICALLY DERIVED;
consistent with solar models]

## 18. Extended development: specific intensity and the radiative
transfer equation

### 18.1 Specific intensity and flux

The fundamental quantity in radiative transfer is the **specific
intensity** $I_\nu(\vec r, \hat n)$ — power per unit area per unit
solid angle per unit frequency. It is conserved along rays in
vacuum (Liouville's theorem), which is why surface brightness is
redshift-invariant up to the $(1+z)^{-3}$ cosmological dimming.

The flux through a surface is

$$F_\nu = \int I_\nu \cos\theta\, d\Omega,$$

and the mean intensity is

$$J_\nu = \frac{1}{4\pi}\int I_\nu d\Omega.$$

For isotropic radiation $I_\nu = \mathrm{const}$: $F_\nu = \pi I_\nu$
and $J_\nu = I_\nu$; for a blackbody $B_\nu$, the emergent flux is
$\pi B_\nu$ per unit surface area.

### 18.2 The formal solution

For a plane-parallel atmosphere with optical depth $\tau$ measured
inward from the surface, the emergent intensity at angle $\mu =
\cos\theta$ is

$$I_\nu(0, \mu) = \int_0^\infty S_\nu(\tau_\nu) e^{-\tau_\nu/\mu}
\frac{d\tau_\nu}{\mu},$$

where $S_\nu$ is the source function. This shows that we observe to
optical depth $\tau \sim \mu$: at disk center ($\mu = 1$) we see to
$\tau \sim 1$; at the limb ($\mu \to 0$) only to $\tau \sim \mu \ll 1$.
This explains **limb darkening** — the Sun's limb appears cooler
because we see higher, cooler layers — and is the basis of
Eddington–Barbier approximation $I_\nu(0,\mu) \approx S_\nu(\tau = \mu)$.

### 18.3 Worked example: emergent flux from a gray atmosphere

take $S_\nu = B_\nu(T)$ constant. Then

$$F_\nu = 2\pi\int_0^1 I_\nu(0,\mu)\mu\,d\mu = \pi B_\nu(T),$$

recovering the blackbody flux. For a real atmosphere $S_\nu$ varies
with depth; the emergent flux is a weighted integral over the
source-function profile, with weights peaking at $\tau \sim 1$.
This is why stellar spectra probe the photosphere — the layer where
$\tau \sim 1$ — not the deeper interior.

## Bibliography

Books:
- Rybicki, G.B. & Lightman, A.P., *Radiative Processes in
  Astrophysics*, Wiley, 1979 — the standard text.
- Mihalas & Weibel Mihalas, *Foundations of Radiation Hydrodynamics*,
  Oxford, 1984.
- Chandrasekhar, S., *Radiative Transfer*, Dover, 1960.
- Lang, K.R., *Astrophysical Formulae*, Springer (vol. I: radiation).
- Gray, D.F., *The Observation and Analysis of Stellar Photospheres*,
  3rd ed., Cambridge, 2005.

Review articles:
- Rybicki & Lightman (1979) [book above];
- Draine, B.T., *Physics of the Interstellar and Intergalactic
  Medium*, Princeton, 2011.
- Longair, *High Energy Astrophysics*, Cambridge (vols. 1–3).

Original papers:
- Planck, M., *Zur Theorie des Gesetzes der Energieverteilung im
  Normalspectrum*, Verh. Dtsch. Phys. Ges. 2, 237 (1900).
- Einstein, A., *Über einen die Erzeugung und Verwandlung des
  Lichtes betreffenden heuristischen Gesichtspunkt*, Ann. Phys. 17,
  132 (1905).
- Compton, A.H., *A quantum theory of the scattering of X-rays by
  light elements*, Phys. Rev. 21, 483 (1923).
- Schwinger, J., *On the classical radiation of accelerated
electrons*, Phys. Rev. 75, 1912 (1949) [synchrotron theory].

Web: NASA ADS; NIST atomic spectra database; HEASARC.

## Glossary

- **Specific intensity I_ν:** radiance per unit frequency (W m⁻²
  sr⁻¹ Hz⁻¹).
- **Optical depth τ_ν:** dimensionless measure of absorption.
- **Source function S_ν:** ratio of emissivity to opacity.
- **Opacity κ_ν:** absorption cross section per unit mass.
- **Emissivity j_ν:** emission per unit volume per steradian.
- **Blackbody:** perfect absorber/emitter; Planck spectrum.
- **LTE:** local thermodynamic equilibrium.
- **Thomson/Compton/Rayleigh scattering:** photon–electron/atom
  scattering regimes.
- **Synchrotron:** relativistic electron emission in B-field.
- **Bremsstrahlung:** free–free emission.
- **Gaunt factor:** quantum correction to classical emission.

## Equation and symbol index

| Symbol | Meaning | Units |
|---|---|---|
| $B_\nu(T)$ | Planck function | W m⁻² sr⁻¹ Hz⁻¹ |
| $\sigma$ | Stefan–Boltzmann constant | 5.670×10⁻⁸ W m⁻² K⁻⁴ |
| $I_\nu$ | specific intensity | W m⁻² sr⁻¹ Hz⁻¹ |
| $j_\nu$ | emissivity | W m⁻³ sr⁻¹ Hz⁻¹ |
| $\kappa_\nu$ | opacity | m² kg⁻¹ |
| $\tau_\nu$ | optical depth | dimensionless |
| $S_\nu$ | source function | same as I_ν |
| $\sigma_T$ | Thomson cross section | 6.652×10⁻²⁹ m² |
| $\lambda_C$ | Compton wavelength | 2.426×10⁻¹² m |
| $T$ | temperature | K |
| $\nu, \lambda$ | frequency, wavelength | Hz, m |

## Suggested further study

- Rybicki & Lightman (1979); Mihalas (1978); Draine (2011); for
  instrumentation: Howell, *Handbook of CCD Astronomy*; Roggemann &
  Welsh, *Imaging Through Turbulence*.

## Extended Application — Radiation as the Primary Astronomical Signal

Astronomy is the science of measuring radiation — photons,
neutrinos, cosmic rays, and gravitational waves — and
radiation physics provides the framework for interpreting it.

**Blackbody radiation** is the baseline: every object emits
thermal radiation with a Planck spectrum characterized by
temperature T. The Stefan–Boltzmann law (L = 4πR²σT⁴)
relates luminosity to radius and temperature; Wien's law
(λ_max = 2.9×10^-3/T m·K) gives the peak wavelength. The
cosmic microwave background is a near-perfect blackbody at
2.725 K — the most precise blackbody ever measured.

**Non-thermal radiation** dominates high-energy astrophysics.
Synchrotron emission from relativistic electrons in magnetic
fields produces power-law spectra (F_ν ∝ ν^α) and is the
signature of supernova remnants, radio galaxies, and pulsar
wind nebulae. Inverse Compton scattering boosts low-energy
photons to high energies, producing X-rays and gamma rays in
jets and coronae.

**Radiative transfer** is the equation that governs how
radiation propagates through matter:

  dI_ν/ds = −κ_ν ρ I_ν + j_ν,

where κ_ν is absorption coefficient, j_ν is emission
coefficient, and ρ is density. Solving this equation —
analytically for simple cases, numerically for realistic
ones — is the core task of stellar atmospheres, accretion
disks, and interstellar-medium modeling.

Radiation is thus not merely the messenger; it is the
physical process that couples matter to the observable
universe, and its theory is the language of astrophysical
inference.

## Extended Application — Radiative Transfer in Stellar Atmospheres

The emergent spectrum of a star is determined by solving the
radiative transfer equation through its atmosphere. For a
plane-parallel atmosphere in LTE, the formal solution gives
the emergent intensity:

  I_ν(0) = ∫ S_ν(τ_ν) e^{-τ_ν} dτ_ν

where S_ν is the source function and τ_ν is optical depth. The
source function in LTE equals the Planck function B_ν(T), so
the spectrum reflects the temperature structure of the
atmosphere.

The Eddington approximation — assuming the intensity is
linearly anisotropic — yields the temperature structure:

  T⁴(τ) = (3/4) T_eff⁴ (τ + 2/3)

showing that the effective temperature corresponds to τ ≈ 2/3,
the "surface" we see. This simple relation underlies stellar
spectroscopy and explains why absorption lines form where the
temperature gradient is steepest.

Real atmospheres require non-LTE treatment (for strong lines
and low densities), line blanketing (thousands of overlapping
lines), and convection (which sets the temperature gradient in
the outer layers). Modern codes (PHOENIX, ATLAS, MARCS)
solve these problems numerically, producing synthetic spectra
that match observations to ~1% — the foundation of stellar
parameter determination.
