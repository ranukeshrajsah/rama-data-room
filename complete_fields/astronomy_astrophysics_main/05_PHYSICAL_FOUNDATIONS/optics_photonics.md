---
domain_id: AA-05-066
title: Optics and Photonics
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-physical-foundations
evidence_labels: [EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/05_PHYSICAL_FOUNDATIONS/optics_photonics.md
document_type: document
last_reviewed: 2026-11-24
---

# Optics and Photonics

## Abstract

Optics is the physics of light — its propagation, reflection,
refraction, diffraction, interference, polarization, and interaction
with matter. Photonics is its applied and quantum extension: the
generation, manipulation, and detection of photons, including lasers,
fiber optics, nonlinear optics, and quantum optics. This treatise
develops geometrical optics (ray tracing, lenses, mirrors, imaging),
wave optics (diffraction, interference, Fourier optics), polarization,
the physics of telescopes and detectors, and the emerging quantum
photonic technologies. Astronomical applications are direct and
profound: every telescope is an optical instrument, and understanding
optical design, aberrations, adaptive optics, interferometry, and
photon detection is prerequisite to observational astronomy. Constants
follow CODATA 2018/2022.

**Keywords:** geometrical optics, wave optics, diffraction, telescope,
adaptive optics, interferometry, laser, fiber optics, polarization,
aberrations, photodetection.

## 1. Definition and scope

Classical optics treats light as rays (geometrical optics, valid when
features ≫ wavelength) or waves (wave optics, essential when features
~ wavelength). Quantum optics treats light as photons; photonics
engineers photon sources, detectors, and circuits. Scope: the
electromagnetic spectrum from radio through optical/IR to X-ray
optics; radio and X-ray optics share the same principles but with
wavelength-specific materials and geometries.

## 2. Historical origins and development

Optics begins with Euclid's *Optics* (~300 BCE), Alhazen's *Book of
Optics* (11th century — the first correct account of vision and
refraction), and the spectacle-making traditions of medieval Europe.
Kepler's *Dioptrice* (1611) and *Astronomia Optica* (1604) founded
modern optical theory; Descartes and Snell developed refraction;
Newton's *Opticks* (1704) championed the corpuscular theory while
Huygens developed wave theory. Young's double-slit (1801) and
Fresnel's wave theory established light's wave nature; Maxwell
unified optics with electromagnetism (1865). The 20th century brought
quantum optics (Planck, Einstein, Bohr), the laser (Townes, Schawlow,
Maiman 1960), fiber optics ( Kao 1966, Nobel 2009), and modern
adaptive optics and interferometry. Astronomical optics advanced
through Galileo's telescope (1609), Kepler's design, Newton's
reflector, and the giant telescopes of the 20th–21st centuries.

## 3. Fundamental physical principles

### 3.1 Geometrical optics

In the ray approximation, light travels in straight lines and changes
direction at interfaces according to:

- **Reflection:** angle of incidence = angle of reflection
  ($\theta_i = \theta_r$).
- **Refraction (Snell's law):**

$$n_1\sin\theta_1 = n_2\sin\theta_2,$$

where $n = c/v$ is the refractive index. Derivation follows from
Fermat's principle (light takes the stationary-time path) or from
phase matching at the interface.

- **Total internal reflection:** when $n_1 > n_2$ and
  $\sin\theta_1 > n_2/n_1$, all light reflects — the basis of fiber
  optics and prism binoculars.

**Lenses and mirrors:** thin-lens equation

$$\frac{1}{f} = \frac{1}{d_o} + \frac{1}{d_i},$$

where $f$ is focal length, $d_o$ object distance, $d_i$ image distance.
Mirror equation has the same form with sign conventions. Magnification
$m = -d_i/d_o$. The f-number $f/D$ (focal length / aperture diameter)
characterizes light-gathering: irradiance at focus $\propto (D/f)^2$.

**Aberrations:** real optics deviate from ideal:
- **Spherical aberration:** rays at different heights focus at
  different points — fixed by aspheric surfaces or corrective optics.
- **Coma:** off-axis point sources produce comet-shaped images.
- **Astigmatism:** tangential and sagittal focal surfaces differ.
- **Field curvature:** focal plane is curved, not flat.
- **Chromatic aberration:** $n$ depends on wavelength, so different
  colors focus differently — fixed by achromatic doublets or
  reflective (mirror) telescopes.
- **Distortion:** magnification varies with field position.

### 3.2 Wave optics

Light is an electromagnetic wave; its amplitude and phase obey the
wave equation. Key phenomena:

- **Interference:** superposition of coherent waves; path difference
  $\Delta = m\lambda$ gives constructive interference, $(m+1/2)\lambda$
  destructive. The double-slit intensity pattern is
  $I(\theta) \propto \cos^2(\pi d\sin\theta/\lambda)$.
- **Diffraction:** bending around obstacles/apertures. The angular
  resolution of a circular aperture (Rayleigh criterion) is

$$\theta_{\rm min} = 1.22\frac{\lambda}{D},$$

where $D$ is the aperture diameter — the fundamental diffraction limit.
For a 10 m telescope at 500 nm: $\theta_{\rm min} =
1.22(5\times10^{-7})/(10) = 6.1\times10^{-8}$ rad $= 0.0126''$ —
far finer than atmospheric seeing (~1″).

- **Fourier optics:** the far-field diffraction pattern is the Fourier
  transform of the aperture function; imaging is a linear filter. This
  underlies aperture synthesis interferometry (radio astronomy) and
  adaptive optics.

### 3.3 Polarization

Light is a transverse electromagnetic wave; its electric field vector
can be decomposed into orthogonal components. Polarization states:
unpolarized, linear, circular, elliptical. Optical elements:
- **Polarizers:** transmit one polarization component.
- **Waveplates:** introduce phase shifts between components.
- **Birefringent materials:** different refractive indices for
  different polarizations.

Polarimetry diagnoses magnetic fields (synchrotron polarization,
Zeeman effect), scattering geometry, and dust properties.

## 4. Photonics: lasers, fibers, nonlinear optics

### 4.1 Lasers

Light amplification by stimulated emission of radiation requires:
population inversion (more atoms in excited state), a cavity (optical
feedback), and a gain medium. Properties: coherence (temporal and
spatial), monochromaticity, directionality, high intensity. Types:
solid-state (Nd:YAG, Ti:sapphire), gas (HeNe, Ar⁺), semiconductor
(diode lasers), fiber, free-electron. Laser guide stars create
artificial stars for adaptive optics; laser interferometers measure
lengths to attometer precision (LIGO uses them — though LIGO is
gravitational-wave detection, it relies on photonics).

### 4.2 Fiber optics

Total internal reflection guides light through flexible fibers.
Single-mode fibers preserve spatial coherence; multimode fibers carry
more power but with modal dispersion. Applications: astronomical
spectrograph feeds, interferometric beam combination, and the
photonic lantern (mode-scrambling for efficient coupling into
spectrographs).

### 4.3 Nonlinear optics

At high intensities, the polarization responds nonlinearly to the
electric field, producing:
- **Second-harmonic generation:** $2\omega$ from $\omega$.
- **Self-phase modulation / Kerr effect:** intensity-dependent
  refractive index.
- **Four-wave mixing:** frequency conversion.
- **Optical parametric oscillators/amplifiers:** tunable coherent
  sources.

These are used in frequency combs (calibration of spectrographs to
cm/s precision — crucial for exoplanet radial velocities) and quantum
light sources.

## 5. Telescopes and astronomical instrumentation

### 5.1 Telescope types

- **Refracting telescopes:** lenses; limited by chromatic aberration
  and lens size — largest ~1 m.
- **Reflecting telescopes:** mirrors; no chromatic aberration,
  scalable — all major telescopes are reflectors. Designs: Newtonian,
  Cassegrain, Ritchey–Chrétien, Gregorian.
- **Catadioptric:** lenses + mirrors (Schmidt camera — corrects
  spherical aberration with a corrector plate).
- **Radio telescopes:** parabolic dishes, interferometers, phased
  arrays — diffraction-limited by baseline length, not dish size.
- **X-ray/gamma-ray telescopes:** grazing-incidence mirrors (XMM,
  Chandra), coded masks, Compton telescopes, Cherenkov detectors —
  different physics (photon energies too high for lenses).

### 5.2 Adaptive optics

Atmospheric turbulence distorts wavefronts, blurring images to ~1″.
Adaptive optics (AO) measures the wavefront distortion (with a
wavefront sensor or laser guide star) and corrects it with a deformable
mirror at kHz rates, restoring near-diffraction-limited resolution.
Modern systems (Keck AO, VLT/SPHERE, Gemini/GPI, TMT/ELT planned)
achieve Strehl ratios >0.8 in the near-IR. Extreme AO and
multi-conjugate AO push further. AO is essential for high-contrast
imaging of exoplanets and for resolving stellar surfaces.

### 5.3 Interferometry

Combining light from multiple telescopes with controlled phase
differences synthesizes an aperture equal to the baseline. The van
Cittert–Zernike theorem relates the measured coherence to the source
brightness distribution. Applications:
- **Optical/IR interferometry:** VLTI, CHARA, NPOI — resolve stellar
  diameters, binary orbits, AGN structure.
- **Radio interferometry:** VLA, ALMA, VLBI, EHT — synthesize
  apertures up to Earth-sized (EHT) or space-VLBI baselines.
- **Intensity interferometry:** Hanbury Brown–Twiss — measures
  angular diameters via photon correlation statistics.

### 5.4 Spectroscopy

Spectrographs disperse light into its component wavelengths,
revealing composition, temperature, velocity, and magnetic field.
Types: prism, diffraction grating, echelle, Fourier transform
spectrometer (FTS — used in high-resolution solar/stellar work).
Resolution $R = \lambda/\Delta\lambda$ ranges from $R \sim 100$ (low-
resolution surveys) to $R 	imes 10^5$ (ultra-high-resolution
spectrographs for exoplanet atmospheres and fundamental-constant
tests).

## 6. Detection physics

- **Photographic plates:** historical; still used in some surveys.
- **CCDs:** semiconductor pixel arrays converting photons to
  electrons; quantum efficiency up to ~95%; the workhorse of optical/
  NIR astronomy.
- **CMOS:** faster readout, lower power; increasingly used.
- **Bolometers:** measure photon energy as heat; essential for
  far-IR/sub-mm and CMB.
- **Photomultipliers:** single-photon counting for faint/fast
  sources.
- **Avalanche photodiodes (APDs):** high-gain photon counting.
- **Superconducting detectors:** transition-edge sensors (TES),
  kinetic inductance detectors (KIDs) — photon-number-resolving,
  used in sub-mm astronomy and quantum optics.
- **Radio receivers:** cryogenic amplifiers, mixers, correlation
  receivers.
- **Gamma-ray detectors:** scintillators, semiconductor detectors,
  air-shower arrays.

## 7. Astronomical applications

This treatise IS the physics of observational astronomy:

1. **Every telescope** is an optical instrument; understanding its
   design, aberrations, and limitations is prerequisite to
   interpreting observations.
2. **Adaptive optics** enables high-resolution imaging of exoplanet
   systems, stellar surfaces, and galactic nuclei.
3. **Interferometry** synthesizes Earth-sized apertures, enabling
   event-horizon imaging (EHT) and microarcsecond astrometry.
4. **Spectroscopy** is the primary tool for measuring composition,
   temperature, velocity, magnetic fields, and redshift.
5. **Photometry** measures fluxes and magnitudes, the foundation of
   distance measurement and variability studies.
6. **Polarimetry** diagnoses magnetic fields and scattering
   geometry.
7. **High-energy optics** (X-ray mirrors, gamma-ray detectors) extend
   observations to the most energetic photons.
8. **Laser guide stars** enable AO on faint targets lacking natural
   guide stars.
9. **Frequency combs** calibrate spectrographs for cm/s radial-
   velocity precision, enabling Earth-mass exoplanet detection and
   fundamental-constant tests.
10. **Quantum optics** may enable photon-number-resolving detection
    and quantum-limited measurements.

## 8. Important discoveries and contributors

Euclid, Alhazen, Kepler, Galileo, Newton, Huygens, Young, Fresnel,
Maxwell, Maiman (laser), Kao (fiber optics), Townes, Schawlow,
Hardy (interferometry), Hanbury Brown & Twiss, Roddier (adaptive
optics), Labeyrie (optical interferometry), modern AO pioneers
(Ellerbroeck, Beckers), EHT collaboration.

## 9. Classification systems

- **Geometrical vs wave vs quantum** optics.
- **Refractive vs reflective vs catadioptric** telescopes.
- **Single-aperture vs interferometric** imaging.
- **Seeing-limited vs diffraction-limited** resolution.
- **Direct vs indirect** detection (imaging vs photometry/spectroscopy).
- **Coherent vs incoherent** light.
- **Linear vs nonlinear** optical processes.
- **Classical vs quantum** light states.

## 10. Current research, uncertainties, unsolved problems

- Extreme adaptive optics for Earth-like exoplanet imaging (requires
  10⁻¹⁰ contrast at ~0.1″ separation).
- Segmented-aperture telescopes (TMT, ELT, GMT) and their phasing.
- Quantum-limited detectors and photon-number-resolving
  capabilities.
- Free-space optical communication for deep-space links.
- Nonlinear and quantum optical phenomena at astronomical flux
  levels (usually negligible, but relevant for high-power lasers).

## 11. Interdisciplinary relationships

Optics connects to electromagnetism, quantum mechanics (photons),
plasma physics (Cherenkov, synchrotron), and instrumentation (08).
It is the enabling technology for nearly all observational astronomy
(departments 07–09).

## 12. Comprehensive synthesis

Optics and photonics are the physics and engineering of light — the
messenger that carries nearly all astronomical information. From
Kepler's dioptrics to adaptive optics and the Event Horizon
Telescope, the field has continually pushed the boundaries of what can
be observed. The interplay of geometrical, wave, and quantum optics
determines the resolution, sensitivity, and information content of
every measurement; modern astronomy is inseparable from modern
photonics.

## 13. Extended development: core derivations in more detail

### 13.1 Refraction at a spherical surface and the lensmaker's
formula

A ray striking a spherical refracting surface of radius $R$ at height
$y$ from the axis refracts according to Snell's law. Paraxial
expansion ($\sin\theta \approx \theta$, angles small) gives the
refraction invariant $n_1(u_1 + y/R_1) = n_2(u_2 + y/R_2)$, where
$u_i$ are ray angles. For a thin lens of index $n$ in air with two
surfaces of radii $R_1, R_2$ and center thickness neglected, adding
the two surface contributions yields the **lensmaker's equation**:

$$\frac{1}{f} = (n-1)\left(\frac{1}{R_1} - \frac{1}{R_2}\right),$$

where $f$ is the focal length. For a biconvex lens $R_1 > 0$,
$R_2 < 0$; for a plano-convex lens one radius is infinite. The
thin-lens assumption ($d \ll f$) fails for fast beams and thick
elements, requiring ray-transfer (ABCD) matrix methods.

**Derivation check:** for $n = 1.5$, $R_1 = +10\ \mathrm{cm}$,
$R_2 = -10\ \mathrm{cm}$: $1/f = 0.5(0.1 + 0.1) = 0.1\ \mathrm{cm^{-1}}$,
$f = 10\ \mathrm{cm}$ — a typical simple magnifier.

### 13.2 The diffraction limit derived

A circular aperture of diameter $D$ produces an Airy pattern with
first zero at angle $\theta = 1.22\lambda/D$ (Rayleigh criterion).
Derivation: the Fraunhofer diffraction integral over a circular
aperture gives intensity $I(\theta) \propto [2J_1(x)/x]^2$ with
$x = \pi D\theta/\lambda$; the first zero of $J_1$ at $x = 3.8317$
gives $\theta = 1.22\lambda/D$. The factor 1.22 comes from the
Bessel-function zero, not from geometry alone.

For a telescope, the **diffraction-limited angular resolution** is

$$\theta_{\rm diff} = 1.22\frac{\lambda}{D}.$$

In arcseconds with $\lambda$ in microns and $D$ in meters:
$\theta_{\rm arcsec} \approx 0.25\,\lambda_\mu/D_m$.

### 13.3 Thin-film interference

A film of thickness $d$ and index $n$ produces interference when
$2nd\cos\theta_t = m\lambda$ (constructive) or $(m+\tfrac12)\lambda$
(destructive), where $\theta_t$ is the refracted angle. This is the
physics of anti-reflection coatings ($d = \lambda/4n$ gives
destructive interference for reflected light), dielectric mirrors
(stacks of $\lambda/4$ layers with alternating high/low index giving
$>99.9\%$ reflectivity), and the colors of soap bubbles and oil
slicks. In astronomy, thin-film coatings on CCDs and telescope optics
control reflectivity and protect against degradation.

### 13.4 Coherence and the visibility of interference

The degree of temporal coherence is measured by the coherence time
$\tau_c \sim 1/\Delta\nu$, where $\Delta\nu$ is the spectral bandwidth.
For a source of angular size $\theta_s$ observed by an interferometer
with baseline $B$, spatial coherence requires $B\theta_s \lesssim
\lambda$ — the basis of stellar interferometry and the reason
interferometers resolve sources, not images. The **complex degree of
coherence** $\gamma(\tau) = \langle E(t)E^*(t+\tau)\rangle/
\langle|E|^2\rangle$ determines fringe visibility $V = |\gamma|$;
for a thermal source $V$ decreases with baseline and with spectral
bandwidth.

## 14. Extended development: signal-to-noise and photometric systems

### 14.1 The astronomical magnitude system

Pogson's ratio defines magnitudes logarithmically:

$$m_1 - m_2 = -2.5\log_{10}\left(\frac{F_1}{F_2}\right),$$

normalized so that Vega ($\alpha$ Lyr) has $m_V \approx 0.03$ in the
$V$ band, though modern systems (AB, ST) define zero-points
differently. A difference of 5 magnitudes is exactly a factor of 100
in flux; the faintest objects detected by large telescopes reach
$m \sim 30$, corresponding to fluxes of $\sim10^{-19}\ \mathrm{erg\,
cm^{-2}\,s^{-1}}$ — about one photon per minute per square meter in
the optical for the very faintest sources.

### 14.2 Photon-noise-limited SNR

For a source delivering $N_\star$ detected photons and background
$N_{\rm bg}$ photons over the aperture and exposure time, the
signal-to-noise ratio is

$$\mathrm{SNR} = \frac{N_\star}{\sqrt{N_\star + N_{\rm bg} + N_{\rm dark} + N_{\rm read}^2}},$$

where the denominator is the total noise. In the photon-noise limit
(bright source, negligible background): $\mathrm{SNR} = \sqrt{N_\star}$,
so a 10-sigma detection needs 100 photons. For faint sources
background-dominated: $\mathrm{SNR} = N_\star/\sqrt{N_{\rm bg}}$.
The exposure time required for a given SNR scales as
$t \propto 10^{0.4(m - m_0)}$ for photon-noise-limited and $t \propto
10^{0.8(m-m_0)}$ for background-limited observations — explaining why
deep imaging is so expensive.

### 14.3 The Strehl ratio and adaptive optics performance

The Strehl ratio $S$ — the peak intensity of an aberrated point-spread
function relative to the diffraction-limited value — is the standard
metric of AO performance. For small wavefront errors $\sigma$ (in
radians of phase), $S \approx \exp(-\sigma^2)$. A Strehl of 0.8
requires $\sigma \lesssim 0.5$ rad rms, demanding wavefront sensing
and deformable-mirror correction at kHz rates. Modern extreme AO
systems (SCExAO, GPI, SPHERE) achieve Strehl ratios $>0.8$ in the
near-IR, enabling direct imaging of exoplanets at contrasts of
$10^{-4}$–$10^{-6}$.

## 15. Extended development: worked examples

### Example 1 — Diffraction limit of a telescope

For the Hubble Space Telescope ($D = 2.4\ \mathrm{m}$) at
$\lambda = 500\ \mathrm{nm}$:

$$\theta = 1.22(5\times10^{-7})/2.4 = 2.54\times10^{-7}\ \mathrm{rad}
= 0.052\ \mathrm{arcsec}.$$

HST's actual resolution is limited by its optics to $\sim0.05"$,
matching the diffraction limit. For a ground-based 10-m telescope at
the same wavelength without AO: $\theta = 0.0125"$, but atmospheric
seeing typically degrades this to $\sim0.5"–1"$ — 40–80 times worse
than the diffraction limit, which is why AO is essential.

### Example 2 — Interferometric resolution

The Very Large Telescope Interferometer (VLTI) with baseline
$B = 130\ \mathrm{m}$ at $\lambda = 2.2\ \mu\mathrm{m}$ (K-band):

$$\theta = \lambda/B = 2.2\times10^{-6}/130 = 1.7\times10^{-8}\
\mathrm{rad} = 3.5\ \mathrm{mas}.$$

This resolves structures of $\sim$1 AU at the distance of nearby
star-forming regions (140 pc) — enabling studies of protoplanetary
disk inner regions and stellar surfaces. The Event Horizon Telescope,
with Earth-diameter baselines ($B \sim 10^4\ \mathrm{km}$) at
$\lambda = 1.3\ \mathrm{mm}$, achieves $\theta \sim 25\ \mu\mathrm{as}$,
resolving the shadow of Sgr A* **[DIRECTLY OBSERVED]**.

### Example 3 — Photon-noise-limited exposure time

A $V = 20$ star delivers roughly $F_V = 10^{-11}\ \mathrm{erg\,cm^{-2}\,
s^{-1}}$ in a 100-nm bandpass. A 1-m telescope collects
$A = \pi(50\ \mathrm{cm})^2 = 7854\ \mathrm{cm^2}$, giving
$\sim10^{-7}\ \mathrm{erg\,s^{-1}}$ or, at $\lambda = 550\ \mathrm{nm}$
($E_{\rm ph} = 3.6\times10^{-12}\ \mathrm{erg}$), $\sim3\times10^4$
photons/s. With 50% throughput and 1" seeing, a 1-s exposure gives
$N_\star \sim 10^4$ photons → SNR $\sim 100$. For $V = 25$ (100$	imes$
fainter), need $10^4$ times longer for the same SNR in the
photon-noise limit — a 3-hour exposure.

### Example 4 — Coronagraph contrast requirement

Imaging an Earth-like exoplanet ($10^{-10}$ contrast at visible
wavelengths) requires suppressing starlight by 10 orders of magnitude
while transmitting the planet's light. A Lyot coronagraph achieves
this through a sequence of pupil and image-plane masks that reject
the on-axis stellar diffraction pattern. Combined with extreme AO
(Strehl $>0.9$) and post-processing (angular differential imaging),
current instruments achieve contrasts of $10^{-5}$–$10^{-6}$ at
$0.1"$–$1"$ separations in the near-IR — still 4–5 orders of magnitude
short of Earth-analog imaging, motivating next-generation concepts
(starshades, nulling interferometers) **[STRONGLY SUPPORTED INCOMPLETE]**.

## 16. Extended development: additional astronomical applications

### 16.1 Spectrophotometry and spectral energy distributions

Astronomical photometry through standardized filter systems ($UBVRI$,
$griz$, $JHK$) measures flux in bands designed to sample key spectral
features. The AB magnitude system defines
$m_{AB} = -2.5\log_{10}(F_\nu/3631\ \mathrm{Jy})$, where 3631 Jy is the
flux density of a source with $F_\nu$ constant per unit frequency.
Spectral energy distributions (SEDs) assembled from multi-band
photometry constrain physical parameters — stellar temperature,
reddening, dust emission — through model fitting. The precision of
modern surveys (Gaia, SDSS, Pan-STARRS) reaches millimag levels,
enabling detailed stellar astrophysics and exoplanet transit
photometry.

### 16.2 High-contrast imaging techniques

Direct imaging of exoplanets requires suppressing starlight by
factors of $10^4$–$10^{10}$ while preserving planet light. Techniques
include:

- **Coronagraphy**: occulting masks and Lyot stops reject starlight.
- **Angular differential imaging (ADI)**: field rotation separates
  planet signal from quasi-static speckles.
- **Spectral differential imaging (SDI)**: methane absorption features
  in giant planets distinguish them from stellar speckles.
- **Nulling interferometry**: destructive interference of starlight
  while transmitting off-axis planet light.
- **Starshades**: external occulters flying in formation with a space
  telescope (proposed for Habitable Worlds Observatory).

These techniques, combined with extreme AO, have imaged directly
$\sim$20 exoplanets and circumstellar disks, probing planet formation
in the critical 10–100 AU region.

### 16.3 Integral field spectroscopy and integral-field units

Integral field spectrographs (IFUs) combine imaging and spectroscopy:
each spatial pixel delivers a full spectrum, producing data cubes
$(x, y, \lambda)$. Instruments like MUSE (VLT), KCWI (Keck), and
NIRSpec/IFU (JWST) enable spatially resolved spectroscopy of extended
sources — mapping gas kinematics in galaxies, studying AGN narrow-line
regions, and characterizing exoplanet atmospheres via transit
spectroscopy. The data volume is enormous (thousands of spectra per
exposure), requiring automated pipelines and machine-learning
classification.

### 16.4 Lucky imaging and speckle interferometry

For bright sources, short-exposure imaging ($\sim10\ \mathrm{ms}$)
"freezes" atmospheric turbulence, producing speckle patterns. Selecting
the sharpest frames (lucky imaging) or analyzing the speckle
statistics (speckle interferometry) recovers diffraction-limited
information without AO. This technique, pioneered by Labeyrie and
developed by Hipparcos/Gaia heritage, achieves resolutions of
$\sim20\ \mathrm{mas}$ on 2–4 m telescopes and remains useful for
bright-star astrometry and binary-star characterization.

## 17. Extended development: more derivations and worked examples

### 17.1 Angular size and cosmological surface brightness

The angular diameter distance $D_A$ relates physical size $s$ to
angular size $\theta$ by $\theta = s/D_A$. For small angles,
$D_A = D_L/(1+z)^2$ where $D_L$ is luminosity distance. Surface
brightness dimming follows from flux conservation: specific intensity
$I_\nu$ transforms as $I_\nu/\nu^3 = \mathrm{const}$ along rays, so
observed surface brightness at frequency $\nu_{\rm obs}$ from a source
at redshift $z$ is dimmed by $(1+z)^{-3}$ — the Tolman surface-
brightness test, a direct consequence of Liouville's theorem and
evidence for expanding spacetime **[DIRECTLY OBSERVED]**.

### 17.2 Spectrograph resolution and the étendue

A spectrograph's resolving power is

$$R = \frac{\lambda}{\Delta\lambda} = \frac{m f_{\rm cam}}{D\,\beta f_{\rm col}},$$

where $m$ is diffraction order, $f_{\rm cam}$ camera focal length,
$D$ beam diameter, $\beta$ slit width. Practical limits: for a
1-m telescope at $\lambda = 500\ \mathrm{nm}$, $R \sim 10^4$–$10^5$
is achievable, giving radial-velocity precision
$\sigma_v \sim c/R \sim 3$–$30\ \mathrm{km\,s^{-1}}$. Frequency
combs (laser frequency combs) now calibrate spectrographs to
$<10\ \mathrm{cm\,s^{-1}}$ precision — enabling Earth-mass exoplanet
detection via Doppler wobble and tests of fundamental-constant
variation **[DIRECTLY OBSERVED]**.

The **étendue** (or throughput) $\mathcal{E} = A\Omega$ — aperture area
times solid angle — is conserved through any optical system and sets
the fundamental limit on spectroscopic sensitivity. For a telescope
of diameter $D$ and field of view $\theta$, $\mathcal{E} \approx
\pi(D/2)^2 \cdot \pi\theta^2/4$; this is why larger telescopes and
wider fields dramatically increase survey speed.

### 17.3 Fiber optics for multi-object spectroscopy

Optical fibers transport light from the telescope focal plane to
spectrographs, enabling multi-object spectroscopy: hundreds to
thousands of fibers positioned on targets simultaneously. Modern
instruments (DESI, 4MOST, WEAVE, Subaru/PFS) use 1000–5000 fibers per
exposure. Fiber optics preserve étendue (neglecting losses), so the
spectrograph sees the same $A\Omega$ as the telescope aperture; the
challenge is minimizing focal-ratio degradation (FRD) — the spreading
of the beam inside the fiber — which broadens the spectral resolution.
Astronomical fibers are typically 1–2 arcseconds in diameter,
matched to seeing, and use fused-silica cores with low-OH cladding to
minimize absorption in the near-IR.

### 17.4 Detector physics: CCDs and beyond

Charge-coupled devices (CCDs) dominate optical astronomy: photons
create electron-hole pairs in silicon ($\sim3.6\ \mathrm{eV}$ per
pair at 500 nm), charges are collected in pixels and read out with
read noise $\sim2$–$5\ e^-$. Key metrics:

- **Quantum efficiency (QE)**: fraction of photons detected;
  back-illuminated CCDs reach $>90\%$ in the visible.
- **Dark current**: thermally generated electrons; minimized by
  cooling to $\sim-100\ °\mathrm{C}$.
- **Full well**: maximum electrons per pixel before saturation;
  typically $10^5$–$10^6\ e^-$.
- **Read noise**: electronics noise per readout; critical for faint
  sources.

For infrared, HgCdTe (MCT) arrays and InSb detectors extend sensitivity
to $5\ \mu\mathrm{m}$; for sub-mm and radio, heterodyne mixers and
bolometers replace photon-counting with coherent or incoherent
detection. The James Webb Space Telescope's NIRCam/MIRI instruments
use HAWAII-2RG HgCdTe arrays with QE $>70\%$ from 0.6–5 $\mu\mathrm{m}$.

### 17.5 Worked example: multi-object spectrograph survey speed

DESI (Dark Energy Spectroscopic Instrument) uses 5000 fibers over a
$3.2^\circ$ field of view. For a survey targeting $m_r < 20.5$ galaxies
at $z \sim 0.1$–$1.6$: each fiber delivers $\sim10^4$ photons/s for a
typical target, and a 15-minute exposure yields SNR $\sim10$ per
resolution element — sufficient for redshift measurement. The survey
efficiency is $\sim$5000 spectra per pointing $\times$ $\sim$10
pointings per night $= 50,000$ spectra/night — a factor of $10^3$
improvement over single-slit spectroscopy. This multiplexing advantage
is what makes modern cosmological surveys (DESI, Euclid, Rubin/LSST)
feasible.

### 17.6 Worked example: telescope resolution vs wavelength

The diffraction limit scales linearly with wavelength:
$\theta \propto \lambda/D$. For a 30-m telescope (ELT):
- Optical ($\lambda = 500\ \mathrm{nm}$): $\theta = 1.22(5\times
  10^{-7})/30 = 2.0\times10^{-8}\ \mathrm{rad} = 4.2\ \mathrm{mas}$.
- Near-IR ($\lambda = 2.2\ \mu\mathrm{m}$): $\theta = 18.5\ \mathrm{mas}$.
- Mid-IR ($\lambda = 10\ \mu\mathrm{m}$): $\theta = 84\ \mathrm{mas}$.

AO performs best in the near-IR (longer $\lambda$ = more forgiving
wavefront errors, brighter guide stars in some bands), which is why
extreme AO systems target the $H$ and $K$ bands for exoplanet imaging.
At longer wavelengths the diffraction limit is coarser but the
atmosphere is more transparent and thermal background is lower in
space — the trade-offs that drive instrument design across the
electromagnetic spectrum.

## 18. Closing note: light as the astronomical messenger

Every photon that reaches a telescope has traversed the full chain of
optical physics: emission by a quantum process in a distant source,
propagation through curved spacetime and intervening media, collection
by a diffraction-limited (or seeing-limited) aperture, filtering by
interference coatings, and detection by a quantum-limited sensor. Each
stage is governed by equations derived in this treatise, and the
information content of the final measurement is set by the weakest
link — atmospheric turbulence, detector noise, or photon statistics.
The progression from Galileo's refractor to the Event Horizon
Telescope and JWST represents a continuous optimization of this chain:
wider apertures for diffraction, AO for turbulence, space for
background, and quantum-efficient detectors for photon counting.
Future instruments — extremely large telescopes, starshade
occulters, interferometric arrays — will push each link further, but
the fundamental physics of light remains unchanged. What changes is
our ability to exploit it: to image the event horizon of a black
hole, to detect the atmosphere of an Earth-like planet, or to measure
the expansion of the universe to percent precision. The optics and
photonics described here are not merely tools of astronomy; they are
the enabling technology that defines what astronomy can know.

## Bibliography

Books:
- Hecht, E., *Optics*, 5th ed., Pearson, 2017 — standard textbook.
- Saleh & Teich, *Fundamentals of Photonics*, 2nd ed., Wiley, 2007.
- Born & Wolf, *Principles of Optics*, 7th ed., Cambridge, 1999.
- Roggemann & Welsh, *Imaging Through Turbulence*, CRC Press, 1996.
- Hardy, J.W., *Adaptive Optics for Astronomical Telescopes*,
  Oxford, 1998.
- Longair, *High Energy Astrophysics* vol. 1 (radiation processes,
  includes optical physics).

Review articles:
- Beckers, J.M., *Adaptive optics for astronomy: principles,
  performance, and applications*, Annu. Rev. Astron. Astrophys. 31,
  13 (1993).
- Monnier, J.D., *Optical interferometry in astronomy*, Rep. Prog.
  Phys. 66, 789 (2003).
- Event Horizon Telescope Collaboration, *First M87 Event Horizon
  Telescope Results*, ApJ 875, L1 (2019).

Original papers:
- Rayleigh, *On the theory of optical images*, Phil. Mag. 8, 261
  (1879) [diffraction limit].
- Maiman, T.H., *Stimulated optical radiation in ruby*, Nature 187,
  493 (1960).
- Kao, K.C. & Hockham, G.A., *Dielectric-fibre surface waveguides
  for optical frequencies*, Proc. IEEE 113, 1151 (1966).
- Hanbury Brown & Twiss, *A test of a new type of stellar
  interferometer*, Nature 178, 1046 (1956).
- Labeyrie, A., *Interference fringes obtained by stellar
  interferometry*, Astrophys. J. 196, L71 (1975).

Web: NASA ADS; SPIE proceedings; EHT data releases.

## Glossary

- **Refractive index n:** ratio of c to phase velocity in medium.
- **Fermat's principle:** light follows stationary-time path.
- **Snell's law:** refraction at interface.
- **Aberration:** deviation from ideal imaging.
- **Diffraction limit:** $\theta \sim \lambda/D$ resolution bound.
- **Strehl ratio:** peak intensity / diffraction-limited peak.
- **Adaptive optics:** real-time wavefront correction.
- **Interferometry:** aperture synthesis via wave interference.
- **Coherence:** phase correlation of light.
- **Photon:** quantum of electromagnetic radiation.
- **Laser:** coherent light amplification by stimulated emission.
- **Fiber optics:** light guidance by total internal reflection.

## Equation and symbol index

| Symbol | Meaning | Units |
|---|---|---|
| $n$ | refractive index | dimensionless |
| $\lambda$ | wavelength | m |
| $D$ | aperture diameter | m |
| $f$ | focal length | m |
| $\theta$ | angle / angular resolution | rad |
| $\Delta$ | path difference | m |
| $I(\theta)$ | diffraction intensity | arbitrary |
| $R$ | spectral resolution | dimensionless |
| $v_{ph}$ | phase velocity | m s⁻¹ |
| $E, B$ | electric/magnetic field | V m⁻¹, T |

## Suggested further study

- Hecht (2017); Born & Wolf (1999); Hardy (1998) for AO; Monnier
  (2003) for interferometry; for high-energy optics: Ramsey,
  *X-ray Detectors*.

## Extended Application — Optics in Astronomical Instruments

Optical physics is the foundation of telescopes, cameras, and
spectrographs, and its principles constrain what astronomical
instruments can achieve.

**Diffraction limit.** The angular resolution of a circular
aperture is θ = 1.22λ/D, where λ is wavelength and D is
diameter. For a 10-m telescope at 500 nm, θ ≈ 0.013 arcsec —
the diffraction limit that adaptive optics must approach to
achieve diffraction-limited imaging. In practice, atmospheric
turbulence degrades resolution to ~1 arcsec for ground-based
telescopes, a factor ~100 worse than the diffraction limit.

**Wavefront aberrations** are classified by Zernike polynomials,
which decompose the wavefront error into orthogonal modes:
piston, tilt, defocus, astigmatism, coma, spherical aberration,
and higher-order terms. Adaptive optics systems measure these
modes in real time and correct them with deformable mirrors,
restoring near-diffraction-limited performance.

**Etendue** (throughput) G = A·Ω is conserved in any optical
system — it cannot be increased, only preserved or degraded.
This is why fast wide-field surveys require large apertures
*and* wide fields, and why space telescopes (no atmosphere)
can achieve étendue impossible from the ground.

**Coherence** is the property that enables interferometry:
light from the same source, split and recombined, interferes
if the path difference is less than the coherence length
~c/Δν. Radio interferometers exploit this to achieve
resolution equivalent to a telescope the size of the Earth —
the Event Horizon Telescope's 1.3 mm baseline spans the
planet, resolving the shadow of M87*'s black hole.

Optics is thus not merely the physics of lenses and mirrors;
it is the physics of information transfer from sky to
detector, and its limits define the capabilities of all
astronomical instruments.

These principles define the fundamental limits of astronomical
observation.
