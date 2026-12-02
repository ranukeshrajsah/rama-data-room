---
title: "D090 — Microscopy, Surface Analysis, and Imaging"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D090_microscopy_surface_analysis_imaging.md
document_type: document
last_reviewed: 2026-11-25
---
# D090 — Microscopy, Surface Analysis, and Imaging
- Domain ID: D090
- Department: XVIII — Analytical, Instrumental and Research Technologies
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-25 (v0.4 expansion: additional quantitative worked examples and case studies)
- Authoring agent: R
- Status: draft
- Cross-references: D010, D022, D029, D057, D058, D083, D089

## 1. Definition and scope

This treatise covers the major techniques for imaging and surface
analysis of materials at microscopic and nanoscopic scales:

- **Optical microscopy**: visible-light imaging with resolution
  limited by diffraction ($\sim 200\,\text{nm}$).
- **Electron microscopy (EM)**: transmission electron microscopy
  (TEM), scanning electron microscopy (SEM), and scanning
  transmission electron microscopy (STEM), with resolution down to
  atomic scale.
- **Scanning probe microscopy (SPM)**: atomic force microscopy (AFM),
  scanning tunneling microscopy (STM), and related techniques with
  sub-nanometer resolution.
- **Surface analysis**: X-ray photoelectron spectroscopy (XPS),
  Auger electron spectroscopy (AES), secondary ion mass spectrometry
  (SIMS), and related techniques for chemical composition of
  surfaces.

These techniques provide complementary information about structure,
composition, morphology, and electronic properties at scales from
centimeters to angstroms. This treatise covers the physics, the
governing equations, and the practical applications of each
technique.

## 2. History

### 2.1 Optical microscopy

- **Antonie van Leeuwenhoek** (1670s) built the first practical
  microscopes and observed microorganisms, blood cells, and other
  structures.
- **Robert Hooke** (1665) published *Micrographia*, describing
  cells in cork.
- **Ernst Abbe** (1873) derived the diffraction limit of optical
  microscopy: $d = \lambda/(2\text{NA})$.
- **August Köhler** (1893) developed Köhler illumination for
  uniform, glare-free lighting.
- **Modern fluorescence microscopy** (immunofluorescence, confocal)
  developed in the 20th century; **super-resolution microscopy**
  (PALM, STORM, STED) emerged in the 2000s, breaking the
  diffraction limit.

### 2.2 Electron microscopy

- **Ernst Ruska** built the first electron microscope (1931); he
  received the 1986 Nobel Prize (with Binnig and Rohrer).
- **Manfred von Ardenne** developed the scanning electron microscope
  (1937).
- **Transmission electron microscopy (TEM)** achieved atomic
  resolution in the 1950s–60s with high-voltage instruments.
- **Scanning transmission electron microscopy (STEM)** with
  aberration correction achieved sub-angstrom resolution in the
  1990s–2000s.
- **Cryo-electron microscopy (cryo-EM)** revolutionized structural
  biology in the 2010s; **Dubochet, Frank, and Henderson**
  received the 2017 Nobel Prize.

### 2.3 Scanning probe microscopy

- **Binnig and Rohrer** invented the scanning tunneling microscope
  (STM) in 1981; they received the 1986 Nobel Prize.
- **Binnig, Quate, and Gerber** invented the atomic force microscope
  (AFM) in 1986.
- **AFM** has since been extended to many modes: contact, tapping,
  non-contact, magnetic force, Kelvin probe force, and
  electrochemical AFM.
- **STM** achieved atomic resolution on metal surfaces and is used
  for surface science, molecular electronics, and quantum
  phenomena.

### 2.4 Surface analysis

- **Pierre Auger** discovered the Auger effect in 1925; Auger
  spectroscopy was developed in the 1950s–60s.
- **Kai Siegbahn** developed X-ray photoelectron spectroscopy
  (XPS) in the 1960s; he received the 1981 Nobel Prize.
- **SIMS** was developed in the 1960s–70s for depth profiling and
  surface analysis.
- **Modern surface analysis** combines XPS, AES, SIMS, LEED, and
  other techniques for comprehensive surface characterization.

## 3. Optical microscopy

### 3.1 The diffraction limit

The resolution of a conventional optical microscope is limited by
diffraction:

$$d = \frac{0.61\lambda}{\text{NA}}$$

where $d$ is the minimum resolvable distance, $\lambda$ the
wavelength of light, and NA the numerical aperture
($\text{NA} = n\sin\alpha$, where $n$ is the refractive index of
the medium between objective and specimen and $\alpha$ the
half-angle of the cone of light accepted by the objective).

For visible light ($\lambda \approx 500\,\text{nm}$) and a high-NA
objective ($\text{NA} = 1.4$, oil immersion), the theoretical
resolution limit is $d \approx 220\,\text{nm}$.

### 3.2 Contrast mechanisms

Optical microscopy uses several contrast mechanisms:

- **Bright-field**: transmitted light; sample appears dark against
  bright background; good for stained specimens.
- **Dark-field**: scattered light collected; sample appears bright
  against dark background; good for transparent specimens and
  nanoparticles.
- **Phase contrast**: converts phase differences (refractive index
  variations) into amplitude differences; no staining needed.
- **Differential interference contrast (DIC)**: Nomarski prism
  produces pseudo-3D images of transparent specimens.
- **Polarized light**: birefringent materials appear colored or
  bright against isotropic background; used for minerals, polymers,
  and crystals.
- **Fluorescence**: excitation at one wavelength, emission at a
  longer wavelength; extremely sensitive and specific; used for
  immunofluorescence, GFP imaging, and single-molecule detection.

### 3.3 Confocal microscopy

Confocal microscopy uses a pinhole to reject out-of-focus light,
giving optical sectioning and 3D reconstruction. A laser scans the
sample point-by-point; the detected signal is proportional to the
fluorescence intensity at each point. Resolution is similar to
conventional microscopy (~200 nm lateral, ~500 nm axial) but
out-of-focus background is eliminated.

### 3.4 Super-resolution microscopy

Several techniques break the diffraction limit:

- **PALM/STORM**: photoactivatable/photo-switchable fluorophores
  are turned on one at a time; the centroid of each single-molecule
  image is determined with nm precision; many images are combined
  to give super-resolved images (resolution ~20–50 nm).
- **STED** (stimulated emission depletion): a donut-shaped depletion
  beam suppresses fluorescence at the periphery, reducing the
  effective excitation volume; resolution ~30–80 nm.
- **Structured illumination microscopy (SIM)**: patterned
  illumination combined with computational reconstruction;
  resolution ~100 nm.

### 3.5 Worked example — diffraction limit, immersion, and depth of field

**Lateral resolution vs NA and wavelength.** With
$d = 0.61\lambda/\mathrm{NA}$:

- Dry objective, NA = 0.95, λ = 550 nm: $d = 0.61\times550/0.95
  = 353\,$nm.
- Oil-immersion objective, NA = 1.40, λ = 550 nm:
  $d = 0.61\times550/1.40 = 240\,$nm.
- Same oil objective at λ = 400 nm (near-UV): $d = 175\,$nm —
  shorter wavelength improves resolution but requires UV-capable
  optics and often increases photobleaching.
- The theoretical best for visible light is ~$d \approx 200\,$nm;
  this is why two points closer than ~200 nm cannot be distinguished
  in a conventional image no matter the magnification.

**Axial (depth) resolution.** The axial resolution of a widefield
microscope is much worse than lateral:
$d_z \approx 2n\lambda/\mathrm{NA}^2$ (order-of-magnitude
approximation; exact prefactors depend on illumination geometry).
For the oil objective above:
$d_z \approx 2\times1.515\times550/1.96 \approx 850\,$nm — about
3–4× worse than lateral, which is why out-of-focus blur is severe
in thick samples. Confocal microscopy rejects this out-of-focus
light with a pinhole, improving effective axial sectioning to
roughly ~500–800 nm under the same conditions (the pinhole trades
some signal for sectioning; exact values depend on pinhole size —
treat as approximate).

**Depth of field estimate.** For a lens of convergence semi-angle
$\alpha$, objects within $\Delta z \approx \lambda/(2\alpha^2)$
remain acceptably sharp (paraxial approximation). With NA = 1.4,
$\sin\alpha = \mathrm{NA}/n = 0.92$ → $\alpha \approx 67°$ — far
outside the paraxial regime, so the formula breaks down; the
practical DOF of a high-NA objective is only a few hundred nm,
which is why high-magnification images have razor-thin focus.
At low NA (e.g., NA = 0.1, $\alpha \approx 5.7°$),
$\Delta z \approx 550\,\mathrm{nm}/(2\times0.0099) \approx 28\,\mu\mathrm{m}$ — consistent with the deep focus of low-power
objectives.

### 3.6 Worked example — super-resolution localization precision

The localization precision of a single fluorophore imaged on a
camera is approximately

$$\sigma_{loc} \approx \frac{\sigma_{PSF}}{\sqrt{N}}$$

where $\sigma_{PSF} \approx 0.21\lambda/\mathrm{NA}$ is the
standard deviation of the point-spread function (~250 nm at
λ = 550 nm, NA = 1.4) and $N$ the number of detected photons.
For $N = 1000$ photons: $\sigma_{loc} \approx 250/\sqrt{1000}
\approx 8\,$nm — this is how PALM/STORM achieve ~20–50 nm final
resolution despite a 250 nm diffraction spot: each molecule is
localized to ~nm precision, and thousands of localizations are
overlaid into a super-resolved image. The $\sqrt{N}$ scaling means
bright, photostable fluorophores and long exposures improve
precision, but photobleaching caps $N$ — hence the trade-off
between localization precision and acquisition time.

For STED, the effective resolution is approximately

$$d_{STED} \approx \frac{\lambda}{2\,\mathrm{NA}\sqrt{1 + I/I_{sat}}},$$

where $I$ is the depletion intensity and $I_{sat}$ the saturation
intensity of the fluorophore. At $I/I_{sat} = 100$:
$d \approx 550\,\mathrm{nm}/(2\times1.4\times\sqrt{101})
\approx 19\,$nm — consistent with the ~30–80 nm routinely quoted
for biological STED (the simple formula neglects aberrations and
background). This is a deterministic (non-stochastic) resolution
enhancement, unlike PALM/STORM's statistical localization.

### 3.7 Worked example — fluorescence brightness: quantum yield, collection efficiency, and detected photons

The detected photon rate from a fluorophore is the product of
several small efficiencies — the reason fluorescence microscopy
is photon-hungry:

$$N_{det} = \Phi_F \cdot \sigma_{abs} \cdot I_{exc} \cdot
  \eta_{collection} \cdot \eta_{filter} \cdot \eta_{QE}$$

where $\Phi_F$ is the fluorescence quantum yield (~0.1–0.9 for
good fluorophores, ~0.03–0.1 for fluorescent proteins),
$\sigma_{abs}$ the absorption cross-section, $I_{exc}$ the
excitation photon flux, $\eta_{collection}$ the objective's
collection efficiency (~10–30% for high-NA lenses),
$\eta_{filter}$ the dichroic/filter transmission (~50–80%), and
$\eta_{QE}$ the detector quantum efficiency (~60–95% for modern
sCMOS at peak).

**Worked estimate.** A GFP-like fluorophore ($\Phi_F = 0.6$)
absorbing ~10⁵ photons s⁻¹ per molecule (typical for ~1 kW/cm²
excitation) emits ~6×10⁴ fluorescence photons s⁻¹. With
$\eta_{collection} = 0.2$, $\eta_{filter} = 0.6$,
$\eta_{QE} = 0.8$: detected rate $\approx 6\times10^4 \times
0.2 \times 0.6 \times 0.8 \approx 5.8\times10^3$ photons s⁻¹ per
molecule. A diffraction-limited spot containing ~100 molecules
delivers ~6×10⁵ photons s⁻¹ — matching the photon budgets of
§7.7 and explaining why single-molecule detection requires both
high $\Phi_F$ and high NA.

**The brightness figure of merit.** Practically, fluorophore
"brightness" is quoted as $\varepsilon \times \Phi_F$ (molar
absorptivity × quantum yield); GFP variants span ~10⁴–10⁵
M⁻¹cm⁻¹ × 0.2–0.8 — an order-of-magnitude range that matters
more than either factor alone. This is why mCherry/mNeonGreen
outperform older FPs in live-cell imaging: the gain is in
photons detected per excitation photon, the fundamental currency
of §7.7's SNR budget.

## 4. Electron microscopy

### 4.1 Electron optics

Electrons have wave-particle duality; the de Broglie wavelength is

$$\lambda = \frac{h}{p} = \frac{h}{\sqrt{2meV}}$$

where $h$ is Planck's constant, $m$ the electron mass, $e$ the
elementary charge, and $V$ the accelerating voltage. For $V =
200\,\text{kV}$, $\lambda \approx 0.0027\,\text{nm}$ — much smaller
than atomic dimensions, enabling atomic resolution.

However, the practical resolution is limited by lens aberrations
(spherical, chromatic, astigmatism), not by wavelength. Modern
aberration-corrected instruments achieve resolutions of
$\sim 0.05$–$0.1\,\text{nm}$.

### 4.2 Transmission electron microscopy (TEM)

In TEM, a high-energy electron beam ($100$–$300\,\text{kV}$)
passes through a thin specimen (~$10$–$100\,\text{nm}$ thick). The
transmitted electrons are collected by a detector below the sample.

Contrast mechanisms:

- **Mass-thickness contrast**: thicker or denser regions scatter
  more electrons, appearing darker.
- **Diffraction contrast**: crystalline regions diffract electrons;
  different crystal orientations give different contrast.
- **Phase contrast**: interference between transmitted and
  diffracted beams; sensitive to light elements and biological
  samples.
- **Z-contrast (HAADF-STEM)**: high-angle annular dark-field
  imaging; intensity ∝ $Z^2$, so heavy atoms appear bright.

TEM provides atomic-resolution images of crystals, nanoparticles,
interfaces, and biological macromolecules (with cryo-EM).

### 4.3 Scanning electron microscopy (SEM)

In SEM, a focused electron beam ($1$–$30\,\text{kV}$) scans the
sample surface in a raster pattern. Secondary electrons (SE) are
emitted from the surface and collected to form the image;
backscattered electrons (BSE) provide compositional contrast.

SEM resolution is typically $\sim 1$–$5\,\text{nm}$ for modern
field-emission instruments. The large depth of field gives
spectacular 3D-like images of surfaces.

### 4.4 Scanning transmission electron microscopy (STEM)

STEM combines TEM and SEM: a focused electron beam scans the
sample in TEM mode, and various detectors collect transmitted
electrons. HAADF-STEM provides Z-contrast imaging at atomic
resolution; EELS (electron energy-loss spectroscopy) provides
chemical analysis.

### 4.5 Cryo-electron microscopy (cryo-EM)

Cryo-EM preserves biological samples in their native hydrated
state by plunge-freezing in liquid ethane, creating amorphous ice.
Single-particle analysis reconstructs 3D structures from thousands
of 2D projections; resolution has improved from ~$10\,\text{Å}$
(2012) to near-atomic (~$1.5$–$3\,\text{Å}$) for many proteins.
Cryo-EM has become competitive with X-ray crystallography for
protein structure determination and is essential for large
complexes that won't crystallize.

### 4.6 Electron energy-loss spectroscopy (EELS)

EELS measures the energy lost by electrons passing through a
sample. The energy-loss spectrum contains information about:

- **Core-loss edges**: element-specific ionization edges (e.g., C
  K-edge at $284\,\text{eV}$, O K-edge at $532\,\text{eV}$).
- **Low-loss region**: plasmon peaks, interband transitions,
  vibrational modes.
- **Fine structure**: chemical bonding and oxidation state.

EELS provides spatially resolved chemical analysis at nm–Å
resolution.

### 4.7 Worked example — electron wavelength, SEM depth of field, and resolution

**De Broglie wavelength.** For an electron accelerated through
$V$, the non-relativistic wavelength is
$\lambda = h/\sqrt{2meV}$; the relativistic correction divides by
$\sqrt{1 + eV/(2mc^2)}$ (i.e., $\lambda = h/\sqrt{2meV(1+eV/2mc^2)}$).

- At $V = 100\,$kV: non-relativistic
  $\lambda = 6.626\times10^{-34}/\sqrt{2(9.109\times10^{-31})
  (1.602\times10^{-19})(1.0\times10^5)}
  = 3.86\times10^{-12}\,$m = 3.9 pm; relativistic ≈ 3.7 pm.
- At $V = 300\,$kV: non-relativistic ≈ 2.24 pm; relativistic ≈
  1.97 pm (the correction is ~12% and grows with voltage).

The ~2000× shorter wavelength than visible light is why electron
microscopy can, in principle, resolve atoms — but the practical
resolution is set by lens aberrations (spherical aberration
coefficient $C_s$, chromatic aberration $C_c$) and by the
information limit of the detector, not by $\lambda$. Modern
aberration-corrected STEM reaches ~50–100 pm information limit.

**SEM depth of field.** In SEM the probe-forming aperture gives a
convergence semi-angle $\alpha$; the depth of field over which the
beam stays acceptably focused is approximately

$$\mathrm{DOF} \approx \frac{\delta}{\tan\alpha}$$

where $\delta$ is the acceptable blur (≈ lateral resolution). For
$\alpha = 5\,$mrad and $\delta = 3\,$nm:
$\mathrm{DOF} \approx 3\,\mathrm{nm}/0.005 = 600\,$nm — and at
low magnification the aperture is typically stopped down
(smaller $\alpha$), extending DOF to micrometres, which is why SEM
images have the characteristic "everything in focus" look. This is
the opposite trade-off to optical microscopy: stopping down the
aperture increases DOF but increases aberration blur and reduces
current.

**Resolution vs probe size.** The SEM resolution is approximately
the larger of the probe diameter $d_{probe} \approx
0.61\lambda/\mathrm{NA}_{eff}$ (with $\mathrm{NA}_{eff} \approx
\alpha$ for small angles) and the electron–specimen interaction
volume. For $\alpha = 10\,$mrad and $\lambda = 2\,$pm:
$d_{probe} \approx 0.61\times2\,\mathrm{pm}/0.01 \approx 122\,$pm —
but spherical aberration typically limits real probes to
~1–5 nm at 20–30 kV unless corrected.

### 4.8 Worked example — HAADF Z-contrast and EELS edge energies

**Z-contrast.** In HAADF-STEM the image intensity scales roughly as
$I \propto Z^n$ with $n \approx 1.7$–$2.0$ (the exponent depends on
collection angle; ~1.7 is commonly quoted for typical geometries).
For a Pb (Z = 82) nanoparticle on a carbon (Z = 6) support:
$I_{Pb}/I_C \approx (82/6)^{1.7} \approx 70$ — heavy atoms appear
~70× brighter, which is why HAADF images of catalysts directly
reveal heavy-metal clusters without any staining or labeling.

**EELS core-loss edges.** Core-level ionization edges occur at
energies characteristic of the element: C K-edge ~284 eV, N K-edge
~400 eV, O K-edge ~532 eV, transition-metal L-edges ~400–900 eV
(L$_{2,3}$ split by spin–orbit coupling into two peaks separated
by ~10–20 eV). A spectrum showing a step at 284 eV with
$\pi^*$/$\sigma^*$ fine structure identifies sp² carbon (graphene,
CNT); the energy position shifts by a few eV with oxidation state
and hybridization — the basis of EELS chemical mapping at
near-atomic spatial resolution when combined with STEM.

**Low-loss region.** Plasmon peaks (collective electron
oscillations) appear at energies ~5–30 eV depending on the free-
electron density $n_e$: $\hbar\omega_p = \hbar\sqrt{n_e e^2/
(m_e\varepsilon_0)}$ — for metals ~15–30 eV, for semiconductors
lower. Interband transitions and vibrational modes appear below
~50 eV; the low-loss spectrum thus reports dielectric function,
band structure, and bonding simultaneously.

### 4.9 Case study — STEM/EELS mapping of a supported catalyst particle

**Problem:** a Pt/C fuel-cell catalyst shows activity loss after
accelerated stress testing; determine whether Pt particles have
sintered, dissolved, or been poisoned by carbon corrosion.

*Workflow:*

1. **HAADF-STEM survey.** The Z-contrast image (I ∝ Z^1.7–2, §4.8)
   reveals Pt particles (Z = 78) as bright dots on the carbon
   support (Z = 6). Comparing fresh vs aged catalysts: the aged
   sample shows fewer but larger particles — evidence of
   *Ostwald ripening/sintering* rather than dissolution (dissolved
   Pt would appear as diffuse intensity or be absent entirely).

2. **EELS spectrum imaging.** A spectrum is collected at every
   pixel of a region of interest. Three edges are extracted:
   - **C K-edge (~284 eV):** the π*/σ* fine structure distinguishes
     sp² graphite-like carbon from oxidized carbon (carboxyl,
     carbonyl contributions shift the edge and add pre-edge
     features near 288–290 eV).
   - **O K-edge (~532 eV):** presence of adsorbed oxygen or oxide
     species on the Pt surface.
   - **Pt M-edge (~2.2 keV region, M₄,₅):** confirms Pt identity
     and oxidation state (metal Pt vs Pt-oxide shift the edge by
     a few eV).

3. **Overlay and quantitation.** The elemental maps are overlaid
   on the HAADF image: Pt signal co-located with O signal indicates
   oxide formation (poisoning); Pt signal with reduced C signal
   indicates carbon-support corrosion underneath the particle.
   EELS quantitation (after thickness correction) gives atomic
   ratios — e.g., Pt:O = 4:1 suggests partial oxidation rather
   than complete PtO₂ formation.

*Result.* The aged catalyst shows Pt particles with an O-rich shell
and carbon-support thinning beneath them — consistent with
carbon-corrosion-induced Pt detachment and re-deposition
(Ostwald ripening), not simple sintering. This diagnosis would be
impossible by imaging alone: the HAADF image shows *where* the
particles are, but only EELS tells you *what* they are made of and
*what* they are sitting on — the power of correlative spectroscopy
in the electron microscope.

### 4.10 Worked example — mass-thickness contrast and image simulation

In bright-field TEM the dominant contrast for unstained specimens
is *mass-thickness*: thicker or denser regions scatter more
electrons out of the aperture and appear darker. To first
approximation the transmitted intensity follows a Beer–Lambert-
type law,

$$\frac{I}{I_0} \approx e^{-t/\lambda_{mfp}} \approx
  1 - \frac{t}{\lambda_{mfp}},$$

where $t$ is the effective mass-thickness and $\lambda_{mfp}$ the
electron mean free path in the material (~200–400 nm for 200 kV
electrons in light elements — order-of-magnitude, matrix-
dependent).

**Worked contrast estimate.** For a 50 nm carbon support film
($\rho \approx 2.0\ \mathrm{g\,cm^{-3}}$): mass-thickness
$\approx 50\ \mathrm{nm}\times2.0 = 100\ \mathrm{nm\cdot g\,cm^{-3}}$,
so $I/I_0 \approx e^{-100/300} \approx 0.72$ — the film transmits
~72% of the beam. A 5 nm platinum particle ($\rho = 21.4$) has
mass-thickness $5\times21.4 = 107$ — comparable to the whole
carbon film! The particle therefore appears almost as dark as an
additional ~100 nm of carbon, which is why even a *monolayer* of
heavy atoms is visible in TEM without any staining. The contrast
for small differences is

$$C = \frac{I_b - I_a}{I_b} \approx \frac{\Delta(mass\text{-}thickness)}
  {\lambda_{mfp}};$$

a 20 nm-C-equivalent difference gives $C \approx 20/300 \approx
6.7\%$ — detectable but low, which is why biological TEM relies on
heavy-metal stains (OsO₄, uranyl acetate) that multiply the
mass-thickness of membranes and nucleic acids by an order of
magnitude.

**Why this matters for interpretation.** Mass-thickness explains
two common artifacts: (i) a "hole" in a carbon film looks *bright*
because less material scatters electrons — it is absence of
contrast, not a real feature; (ii) a stain precipitate and a
real structure are indistinguishable by mass-thickness alone,
which is why morphology must be corroborated by diffraction
contrast (crystalline vs amorphous), EELS composition, or
immunolabeling. The same physics underlies the Z-contrast of
HAADF-STEM (§4.8), but there the signal scales as $Z^{1.7–2}$
rather than linearly with mass — heavier atoms are *over*-weighted
relative to their mass, which is why HAADF images highlight
metal clusters that TEM mass-thickness would render only modestly
dark.

## 5. Scanning probe microscopy

### 5.1 Scanning tunneling microscopy (STM)

STM uses a sharp metal tip ($\sim 50$–$100\,\text{nm}$ radius)
scanning a conductive surface at a distance of $\sim 0.5$–$1\,
\text{nm}$. A bias voltage is applied between tip and sample;
the tunneling current $I$ depends exponentially on tip–sample
distance $z$:

$$I \propto e^{-2\kappa z}$$

where $\kappa = \sqrt{2m\phi}/\hbar$ and $\phi$ is the work
function. By scanning the tip while maintaining constant current
(constant-height mode) or constant height while measuring current
(constant-current mode), atomic-resolution images are obtained.

STM resolution is limited by tip geometry and is typically
$\sim 0.1$–$0.3\,\text{nm}$ laterally and $\sim 0.01\,\text{nm}$
vertically. STM can image individual atoms and molecules on
conductive surfaces.

### 5.2 Atomic force microscopy (AFM)

AFM uses a cantilever with a sharp tip ($\sim 10$–$50\,\text{nm}$
radius) that interacts with the sample surface via van der Waals
forces, electrostatic forces, or chemical forces. The cantilever
deflection is measured by a laser beam reflected onto a
photodiode.

The force between tip and sample is often modeled by the
Lennard-Jones potential:

$$F(r) = 24\epsilon\left[2\left(\frac{\sigma}{r}\right)^{13}
  - \left(\frac{\sigma}{r}\right)^7\right]$$

where $\epsilon$ is the well depth and $\sigma$ the zero-crossing
distance.

AFM modes:

- **Contact mode**: tip touches sample; high resolution but can
  damage soft samples.
- **Tapping mode (AC mode)**: tip oscillates near resonance and
  taps the surface intermittently; minimizes lateral forces.
- **Non-contact mode**: tip oscillates above the surface;
  measures long-range forces.
- **PeakForce tapping**: controlled force modulation; gentle and
  quantitative.

AFM resolution is $\sim 0.1$–$1\,\text{nm}$ laterally and
$\sim 0.01\,\text{nm}$ vertically; it works on any surface
(conductive or insulating) in air, liquid, or vacuum.

### 5.3 Kelvin probe force microscopy (KPFM)

KPFM measures the contact potential difference (CPD) between tip
and sample, giving the surface work function or electrostatic
potential with $\sim 10$–$50\,\text{nm}$ lateral resolution.

### 5.4 Other SPM techniques

- **Magnetic force microscopy (MFM)**: measures magnetic forces
  from ferromagnetic samples.
- **Electrochemical AFM/STM**: monitors electrochemical processes
  at the nanoscale.
- **Scanning near-field optical microscopy (SNOM)**: combines
  optical imaging with near-field scanning for sub-diffraction
  optical resolution.

### 5.5 Worked example — STM tunneling current and vertical sensitivity

The tunneling current between tip and sample is
$I(z) = I_0\,e^{-2\kappa z}$ with
$\kappa = \sqrt{2m_e\phi}/\hbar$ for a rectangular barrier of
height $\phi$ (the work function). For a typical metal surface,
$\phi \approx 5\,$eV $= 8.0\times10^{-19}\,$J:

$$\kappa = \frac{\sqrt{2(9.109\times10^{-31})(8.0\times10^{-19})}}
  {1.055\times10^{-34}} \approx 1.15\times10^{10}\,\mathrm{m^{-1}}
  = 11.5\,\mathrm{nm^{-1}}.$$

The current therefore changes by a factor
$e^{2\kappa\Delta z} = e^{2\times11.5\times0.1} = e^{2.3} \approx
10$ for a 0.1 nm change in tip–sample distance. This exponential
sensitivity is the origin of STM's extraordinary vertical
resolution (~0.01 nm): a 10 pm height change produces a ~20%
current change, easily measured. It also means the tip must be
positioned to ~pm stability — vibrations are the practical limit.

For atomic corrugation of ~20–30 pm on close-packed metal
surfaces, the current modulation is ~30–50%, giving the familiar
atomic-resolution constant-current images. At typical tunneling
gaps of 0.5–1.0 nm, $I \sim$ nA–µA depending on bias and the
pre-exponential factor $I_0$ (which depends on the local density
of states — which is why STM images electronic, not just
topographic, structure).

### 5.6 Worked example — Lennard-Jones potential minimum and contact stiffness

For the Lennard-Jones potential
$F(r) = 24\epsilon[2(\sigma/r)^{13} - (\sigma/r)^7]$, the force
vanishes at $r_{eq} = 2^{1/6}\sigma \approx 1.122\sigma$, where the
potential minimum is $V(r_{eq}) = -\epsilon$. Expanding about the
minimum, the effective spring constant is

$$k = \left.\frac{d^2V}{dr^2}\right|_{r_{eq}}
  = \frac{72\,\epsilon}{\sigma^2}\,2^{-1/3}
  \approx \frac{57\,\epsilon}{\sigma^2}.$$

For a typical physisorption well $\epsilon \approx 0.1\,$eV and
$\sigma \approx 0.3\,$nm: $k \approx 57\times(0.1\times1.6\times
10^{-19}\,\mathrm{J})/(9\times10^{-20}\,\mathrm{m^2}) \approx
10\,$N/m — comparable to the spring constants of contact-mode AFM
levers (~0.1–40 N/m), which is why cantilever deflection must be
measured interferometrically or by optical lever with pm
sensitivity. In tapping mode the effective interaction is averaged
over the oscillation, reducing lateral shear forces on soft
samples (biological specimens, polymers) that contact mode would
damage.

### 5.7 Case study — reading an AFM force–distance curve: adhesion and modulus

A force–distance curve (approach/retract) is the AFM analogue of
a stress–strain curve: it reports the interaction force between
tip and sample as a function of tip–sample separation.

**Reading the curve.** On approach, the cantilever deflection is
zero until the tip contacts the surface (snap-in may occur if the
attractive force gradient exceeds the cantilever spring constant —
"jump-to-contact"). On retraction, the tip sticks to the surface
until the restoring force exceeds the adhesion force, at which
point it snaps off. The minimum force on retraction is the
*pull-off* or *adhesion* force $F_{adh}$.

**Worked adhesion calculation.** For a spherical tip of radius
$R = 20\,$nm interacting with a flat surface, the pull-off force
in the DMT (Derjaguin–Muller–Toporov) model is

$$F_{adh} = 2\pi R W$$

where $W$ is the work of adhesion (J m⁻²). If the measured pull-off
force is $F_{adh} = 5\,$nN:

$$W = \frac{F_{adh}}{2\pi R}
  = \frac{5\times10^{-9}}{2\pi\times20\times10^{-9}}
  = \frac{5\times10^{-9}}{1.26\times10^{-7}}
  \approx 0.04\,\mathrm{J\,m^{-2}}.$$

This is a typical value for physisorption (van der Waals adhesion)
on a clean surface — consistent with the tip and sample being
unmodified. A tenfold larger pull-off force (~0.4 J m⁻²) would
indicate specific chemical bonding or contamination; a near-zero
pull-off would indicate a passivated or lubricated surface.

**Elastic modulus from force curves.** Beyond adhesion, the
approach curve's shape in contact encodes the sample's mechanical
properties. For a parabolic (spherical) tip indenting an elastic
half-space, the Hertz model gives

$$F = \frac{4}{3}E^*\sqrt{R}\,\delta^{3/2}$$

where $E^* = E/(1-\nu^2)$ is the reduced modulus and $\delta$ the
indentation depth. Fitting the contact region of the curve gives
$E^*$ — the basis of AFM nanoindentation mapping. For a polymer
with $E \approx 3\,$GPa vs a glass with $E \approx 70\,$GPa, the
force curves differ dramatically in the contact region, allowing
AFM to map modulus at ~10 nm spatial resolution — impossible by
any other technique.

**Practical caveats.** (i) Tip radius $R$ must be calibrated
(e.g., on a known roughness standard) — a worn tip (R ~ 100 nm vs
nominal 10 nm) gives a tenfold error in $W$ and $E^*$. (ii) The
DMT vs JKR models apply in different adhesion regimes; the choice
affects the extracted $W$ by ~50%. (iii) Capillary forces from
ambient humidity add a meniscus contribution to adhesion that can
dominate in air — measurements in liquid or dry N₂ eliminate this.

### 5.8 Worked example — cantilever thermal noise and the force-detection limit

An AFM cantilever is a harmonic oscillator; even at thermal
equilibrium it vibrates, and this *thermal noise* sets the
fundamental force-detection limit.

**Equipartition estimate.** The mean-square displacement of the
cantilever tip is

$$\langle z^2 \rangle = \frac{k_B T}{k},$$

where $k$ is the cantilever spring constant. For a contact-mode
lever $k = 0.1\ \mathrm{N\,m^{-1}}$ at $T = 298$ K:

$$\langle z^2 \rangle = \frac{(1.381\times10^{-23})(298)}{0.1}
  = 4.1\times10^{-20}\ \mathrm{m^2}
  \;\Rightarrow\; \sqrt{\langle z^2\rangle} \approx 0.2\ \mathrm{nm}.$$

The corresponding thermal force noise in a bandwidth $B$ around
resonance is

$$F_{noise} \approx \sqrt{\frac{4k_B T k B}{\omega_0 Q}}$$

(for a high-Q cantilever; order-of-magnitude). With
$\omega_0/2\pi \approx 75$ kHz, $Q \approx 300$, $B = 1$ kHz:

$$F_{noise} \approx \sqrt{\frac{4(1.381\times10^{-23})(298)(0.1)(10^3)}
  {(2\pi\times7.5\times10^4)(300)}}
  \approx \sqrt{\frac{1.65\times10^{-18}}{1.41\times10^{8}}}
  \approx 1.1\times10^{-13}\ \mathrm{N} = 0.11\ \mathrm{pN}.$$

A 0.1 pN force sensitivity is why AFM can image single hydrogen
bonds and measure piconewton biomolecular forces — but only in
liquid or under high vacuum; in air, capillary and meniscus
forces dominate (§5.7 caveats). Softer levers ($k \sim 0.01$ N/m)
give better force sensitivity but slower response and greater
snap-to-contact instability; stiffer levers give faster imaging
at the cost of force resolution — the fundamental trade-off of
cantilever design.

## 6. Surface analysis techniques

### 6.1 X-ray photoelectron spectroscopy (XPS)

XPS measures the kinetic energy of photoelectrons ejected by X-ray
irradiation:

$$E_{kin} = h\nu - E_{binding} - \phi$$

where $h\nu$ is the X-ray photon energy, $E_{binding}$ the electron
binding energy, and $\phi$ the work function. The binding energy
is characteristic of the element and chemical environment;
chemical shifts (typically $0$–$10\,\text{eV}$) reveal oxidation
state and bonding.

XPS probes the top $\sim 1$–$10\,\text{nm}$ of the surface;
argon ion sputtering enables depth profiling.

### 6.2 Auger electron spectroscopy (AES)

The Auger effect: an inner-shell vacancy is filled by an outer
electron, and the released energy ejects a third electron (the
Auger electron). The Auger electron energy is characteristic of
the element:

$$E_{Auger} = E_{core} - E_{valence1} - E_{valence2} - \phi$$

AES probes the top $\sim 0.5$–$3\,\text{nm}$; combined with an
electron beam, it can provide spatial resolution of
$\sim 10$–$100\,\text{nm}$ (scanning Auger microscopy).

### 6.3 Secondary ion mass spectrometry (SIMS)

SIMS uses an energetic primary ion beam (typically $\text{Ga}^+$,
$\text{Cs}^+$, $\text{O}_2^+$, or cluster ions) to sputter the
sample surface; secondary ions are mass-analyzed by a mass
spectrometer.

SIMS provides:

- **Elemental and isotopic composition** of the surface.
- **Depth profiling**: sequential sputtering and analysis gives
  composition vs depth.
- **Imaging**: raster scanning gives 2D elemental maps.
- **Molecular SIMS**: intact molecular ions for surface chemistry.

SIMS is the most sensitive surface technique ($\text{ppb}$–$\text{ppt}$
levels for many elements) but has matrix effects and requires
careful calibration.

### 6.4 Other surface techniques

- **Low-energy electron diffraction (LEED)**: diffraction of
  low-energy electrons ($\sim 100\,\text{eV}$) gives surface
  structure at atomic resolution.
- **Reflection high-energy electron diffraction (RHEED)**: grazing
  incidence electron diffraction for thin-film growth monitoring.
- **X-ray reflectivity (XRR)**: interference fringes from X-ray
  reflection at interfaces give film thickness and density.
- **Ellipsometry**: polarization changes on reflection give
  film thickness and optical constants.
- **Fourier-transform infrared spectroscopy (FTIR) of surfaces**:
  vibrational spectra of adsorbates and thin films.

### 6.5 Worked example — XPS kinetic energy, chemical shift, and probing depth

**Kinetic energy.** For Al Kα radiation ($h\nu = 1486.6\,$eV,
$\lambda = 0.833\,$nm) incident on a sample whose C 1s level has
binding energy $E_B \approx 284.8\,$eV (referenced to the Fermi
level):

$$E_{kin} = h\nu - E_B = 1486.6 - 284.8 = 1201.8\,\mathrm{eV}.$$

(When binding energies are referenced to the vacuum level instead,
the work function $\phi \approx 4$–$5\,$eV must be subtracted; the
two conventions differ by exactly $\phi$ — spectra are almost
always reported on the Fermi-referenced scale.)

**Chemical shift.** The same C 1s level shifts with chemical
environment: adventitious carbon on a clean metal sits near
284.8 eV and is used for charge referencing; in an oxidized iron
sample, Fe 2p$_{3/2}$ appears at ~706.8 eV for Fe(0) metal but
shifts to ~710.8–711.2 eV for Fe(III) oxide — a ~4–5 eV chemical
shift that identifies the oxidation state. Similarly, C 1s in
C–C vs C–O vs O–C=O environments shifts by ~1.5 eV per oxidation
step, allowing deconvolution of a broad C 1s envelope into its
chemical components.

**Probing depth.** The information depth is set by the inelastic
mean free path $\lambda_e$ of the photoelectron, which for
$E_{kin} \approx 1$–$1.5\,$keV electrons in typical solids is
~1.5–3 nm. The detected signal from depth $z$ attenuates as
$e^{-z/(\lambda_e\cos\theta)}$ where $\theta$ is the take-off angle
from the surface normal; at normal emission the effective
sampling depth is ~3λ$_e$ ≈ 3–10 nm, matching the stated XPS
surface sensitivity. Tilting the sample (larger $\theta$)
exponentially suppresses the subsurface signal — angle-resolved
XPS (ARXPS) therefore gives non-destructive depth profiles of the
top few nm.

### 6.6 Worked example — SIMS sputter-rate and depth-resolution estimate

For a 10 nA Ga⁺ primary beam at 10 keV rastered over a 100 µm ×
100 µm area:

- Ion flux: $I/e = 10^{-8}/1.602\times10^{-19} = 6.2\times10^{10}$
  ions s⁻¹.
- Sputter yield $Y \approx$ 1–10 atoms per incident ion for
  typical solids (matrix-dependent); taking $Y = 3$ gives
  ~$1.9\times10^{11}$ atoms s⁻¹ removed.
- A monolayer of a typical solid contains ~$1.5\times10^{15}$
  atoms cm⁻²; the rastered area is $10^{-4}\,$cm², i.e.,
  ~$1.5\times10^{11}$ atoms per monolayer. Removal rate is thus
  ~1.3 monolayers s⁻¹ ≈ 0.3–0.5 nm s⁻¹ (monolayer ≈ 0.2–0.3 nm).

This crude estimate is consistent with the practical experience
that SIMS depth profiles take minutes to hours for micrometre-scale
depths, and that crater-edge effects (primary ions scattering out
of the crater) degrade depth resolution to ~10–20% of the total
depth — the reason careful cratering and low-energy beams are
used for shallow profiles. These numbers are order-of-magnitude;
actual sputter rates vary by orders of magnitude with matrix,
beam energy, and angle.

### 6.7 Worked example — LEED surface periodicity

LEED uses electrons of ~20–200 eV, for which the de Broglie
wavelength is

$$\lambda = \frac{h}{\sqrt{2meV}}.$$

At $E = 100\,$eV: $\lambda = 6.626\times10^{-34}/\sqrt{2(9.109\times
10^{-31})(1.602\times10^{-19})(100)} = 1.23\times10^{-10}\,$m =
0.123 nm — comparable to interatomic spacings, so the surface acts
as a 2D diffraction grating. At 20 eV, $\lambda \approx 0.27\,$nm;
at 200 eV, ~0.087 nm.

The diffraction condition is the 2D analogue of Bragg's law:
$\sin\theta = n\lambda/d_{surf}$ for surface lattice spacing
$d_{surf}$. For a clean Si(111) surface with $d_{surf} =
a_{Si}/\sqrt{3} = 5.43/\sqrt{3} = 3.14\,$Å and 100 eV electrons:
$\sin\theta = 1.23/3.14 = 0.392$ → first-order spots at
$\theta \approx 23°$ from the surface normal. The observed LEED
pattern (hexagonal array of spots for Si(111) 7×7 reconstruction,
or 1×1 for the unreconstructed surface) thus directly images the
surface unit cell — a technique sensitive to the topmost atomic
layer only, because at 100 eV the electron inelastic mean free
path is ~0.5 nm.

RHEED is the same physics at grazing incidence (~1–5°) and higher
energy (10–30 keV), giving a streaked pattern (because the Ewald
sphere intersects the reciprocal lattice rods) used for real-time
monitoring of thin-film growth layer-by-layer.

### 6.8 Case study — XPS deconvolution of TiO₂: quantifying Ti³⁺ defects

**Problem:** reduced TiO₂ (TiO₂₋ₓ) is a photocatalyst; the
concentration of Ti³⁺ surface defects controls its activity. XPS
must quantify the Ti³⁺/Ti⁴⁺ ratio in the top ~3 nm.

*Spectra.* Ti 2p shows a spin-orbit doublet (2p₃/₂ and 2p₁/₂
separated by ~5.7 eV, intensity ratio ~2:1). For stoichiometric
TiO₂ the Ti 2p₃/₂ peak sits at ~458.8 eV (Ti⁴⁺). In reduced
samples a second component appears at ~457.8 eV — a ~1 eV shift
to lower binding energy characteristic of Ti³⁺ (one fewer d-electron
changes the core-level screening).

*Deconvolution.* The Ti 2p₃/₂ envelope is fitted as a sum of
Voigt (Gaussian–Lorentzian) components: Ti⁴⁺ at 458.8 eV and
Ti³⁺ at 457.8 eV, plus a small contribution from surface
Ti–OH (~459.5 eV). The area fractions give the oxidation-state
distribution — but only after correcting for the 2p₁/₂ partner
and the different photoionization cross-sections (which are
nearly equal for the two oxidation states, so the ratio is
approximately the area ratio).

*Worked quantitation.* Suppose the Ti 2p₃/₂ region is fitted with
total area 10,000 counts·eV: Ti⁴⁺ component = 8,200, Ti³⁺ =
1,500, Ti–OH = 300. The Ti³⁺ fraction of total Ti is
1500/10000 = 15% — but this includes the OH contribution, so the
true Ti³⁺/(Ti³⁺+Ti⁴⁺) ratio is 1500/(8200+1500) ≈ 15.5%.
Because XPS probes only ~3 nm and Ti³⁺ segregates at the surface
and in the bulk differently, the XPS value is a *surface*
concentration; bulk Ti³⁺ (measured by EPR or magnetic
susceptibility) may differ substantially.

*Angle-resolved XPS (ARXPS).* Tilting the sample to increase the
take-off angle θ (measured from the surface normal) reduces the
probing depth as $e^{-z/(\lambda_e\cos\theta)}$. At θ = 0° the
depth is ~3λ_e ≈ 3 nm; at θ = 60° it is ~1.5λ_e ≈ 1.5 nm. If the
Ti³⁺ fraction increases at grazing angles, the defects are
surface-segregated; if constant, they are bulk-like — a
non-destructive depth profile without sputtering.

### 6.9 Worked example — X-ray reflectivity: film thickness from Kiessig fringes

Specular X-ray reflectivity (XRR) measures the interference
between X-rays reflected at the top and bottom interfaces of a
thin film on a substrate. The reflected amplitude oscillates as a
function of the out-of-plane wavevector transfer

$$q_z = \frac{4\pi}{\lambda}\sin\theta,$$

with fringe spacing set by the film thickness $D$:

$$\Delta q_z = \frac{2\pi}{D}.$$

**Worked example.** A polymer film of $D = 50$ nm gives
$\Delta q_z = 2\pi/50 = 0.126\ \mathrm{nm^{-1}}$. For Cu Kα
($\lambda = 0.154$ nm), $q_z = 0.126$ nm⁻¹ corresponds to
$\sin\theta = q_z\lambda/4\pi = 0.126(0.154)/12.566
= 1.5\times10^{-3}$, i.e., $\theta \approx 0.09°$ — XRR is a
grazing-incidence technique operating at angles of tenths of a
degree.

**Critical angle and electron density.** Below the critical
wavevector

$$q_c = \sqrt{16\pi r_e n_e},\qquad r_e = 2.818\times10^{-6}\
  \mathrm{nm},$$

the reflectivity is total. For a typical solid with electron
density $n_e \approx 0.7\ e\,\text{Å}^{-3} = 700\ e\,\text{nm}^{-3}$:

$$q_c = \sqrt{16\pi(2.818\times10^{-6})(700)}
  \approx 0.315\ \mathrm{nm^{-1}} = 0.0315\ \mathrm{Å^{-1}},$$

corresponding to $\theta_c \approx 0.22°$ for Cu Kα. The measured
$q_c$ therefore reports the *film's* electron density directly —
the basis of using XRR for density, thickness, and roughness of
single layers and multilayer stacks (where the Parratt recursion,
not the single-film Kiessig formula, is used). Typical precision:
thickness ~0.1 nm, density ~1–2%, interface roughness ~0.2 nm —
competitive with ellipsometry but element-averaged rather than
chemically specific.

### 6.10 Worked example — SIMS isotope-ratio quantitation and mass discrimination

SIMS measures isotope ratios with micron-scale lateral resolution
— the spatially resolved analogue of IRMS, at lower precision.

**The correction chain.** The raw ratio $R_{raw} = I(^{13}C)/I(^{12}C)$
must be corrected for (i) detector dead time and (ii) *mass
discrimination* — the instrument's unequal transmission/detection
efficiency for different masses, typically 1–3% per amu. Because
two isotopes of the same element have essentially identical
sputter yields and ionization probabilities, the measured ratio
needs only the discrimination correction:

$$R_{true} = R_{raw}\cdot\frac{R_{std,true}}{R_{std,raw}},$$

where the standard is measured bracketing the unknown.

**Worked example.** Measuring δ¹³C of a carbonate by SIMS. NBS-19
carbonate (certified δ¹³C = +1.95‰ vs VPDB, i.e.,
$R_{true} = 0.0112372(1.00195) = 0.011259$) gives raw ratio
0.01150 in the instrument; the unknown gives raw 0.01145.

$$R_{true,sample} = 0.01145\times\frac{0.011259}{0.01150}
  = 0.011211,$$

$$\delta^{13}C = \left(\frac{0.011211}{0.0112372} - 1\right)
  \times 1000 \approx -2.3\,\text{‰}.$$

The raw ratio differed from truth by ~2% (mass discrimination);
the bracketing standard removes it to first order. Residual
uncertainty is ~0.1–0.3‰ — three to ten times worse than IRMS
(±0.05‰) but with ~1 µm spatial resolution, which is the entire
point: isotope *mapping* of carbonate cements, biogenic carbon,
or environmental particles is impossible by bulk IRMS.

**Depth-profile quantitation.** Elemental depth profiles are
quantified by converting sputter time to depth via a measured or
calculated sputter rate (§6.6) and by matrix-matched standards;
the relative sensitivity factor
$RSF_i = (I_i/C_i)_{std}/(I_{ref}/C_{ref})_{std}$ converts ion
intensity ratios to concentration ratios. Crater-edge effects and
sputter-rate changes at interfaces distort deep profiles —
cluster-ion beams and shallow-depth protocols mitigate this but
cannot eliminate it, which is why SIMS quantitation is semi-
quantitative (±10–20% typical) compared with XPS (~±5%) or
techniques with internal standards.

### 6.11 Worked example — XPS/AES quantitation and sensitivity factors

XPS and AES are not inherently quantitative; converting peak
areas to atomic concentrations requires *sensitivity factors*
that account for the photoionization/Auger cross-section, the
inelastic mean free path, and the analyzer transmission.

**The quantitation formula.** For XPS, the atomic fraction of
element $i$ in the sampled volume is approximately

$$x_i = \frac{I_i/(\sigma_i\,\lambda_i)}
  {\sum_j I_j/(\sigma_j\,\lambda_j)},$$

where $I_i$ is the peak area, $\sigma_i$ the photoionization
cross-section for the chosen X-ray line, and $\lambda_i$ the
inelastic mean free path (approximated by the "effective
attenuation length," which depends on kinetic energy and
material). Commercial instruments tabulate sensitivity factors
(SFs) that bundle $\sigma_i\lambda_i$ per orbital.

**Worked example.** An oxidized silicon surface gives Si 2p area
$I_{Si} = 10{,}000$ cps·eV and O 1s area $I_O = 2{,}500$. Using
Scofield photoionization cross-sections ($\sigma_{Si\,2p} \approx
0.339$, $\sigma_{O\,1s} \approx 0.205$ relative to C 1s = 1.000)
and noting that both photoelectrons have similar kinetic energies
($E_{kin} \approx 1.3$–$1.4$ keV) so the attenuation lengths
approximately cancel:

$$x_O = \frac{2500/0.205}{10000/0.339 + 2500/0.205}
  = \frac{12{,}195}{29{,}498 + 12{,}195} \approx 0.29.$$

So the surface region probed (~3 nm) is ~29 at% oxygen. Since
stoichiometric SiO₂ is 66.7 at% O, this indicates a
*sub-stoichiometric* oxide (SiOₓ with x ≈ 0.9–1.0) or a mixture of
Si and SiO₂ within the probe depth — exactly the kind of
chemical-state information XPS delivers that a bulk technique
cannot. (Numbers are illustrative; real quantitation uses
instrument-specific sensitivity factors and reports atomic %
with ±5–10% uncertainty.)

**Caveats.** (i) Quantitation is *relative to the probe depth* —
a buried interface contributes proportionally to its depth-
weighted signal. (ii) Peak fitting (the chemical-shift
deconvolution of §6.5) introduces model dependence: different
numbers of components give different area fractions. (iii) AES has
additional matrix-dependent ionization cross-sections that vary
strongly with composition — AES quantitation is less reliable
than XPS for unknown matrices, which is why XPS is preferred
for routine surface composition.

## 7. Applications

### 7.1 Materials characterization

- **Semiconductors**: dopant profiling, interface chemistry,
  defect analysis.
- **Catalysts**: surface composition, active sites, poisoning.
- **Thin films and coatings**: thickness, composition, adhesion,
  corrosion.
- **Nanomaterials**: size, shape, crystal structure, surface
  chemistry.

### 7.2 Biology and medicine

- **Cell imaging**: fluorescence microscopy, confocal, super-
  resolution; TEM for ultrastructure; cryo-EM for macromolecules.
- **Histology**: H&E staining, immunohistochemistry, in situ
  hybridization.
- **Medical diagnosis**: XPS/AES for biomaterial surfaces; SIMS
  for drug distribution in tissues.
- **Drug delivery**: nanoparticle characterization, release
  kinetics.

### 7.3 Forensics and archaeology

- **Fiber analysis**: SEM for morphology, IR/Raman for polymer
  identification.
- **Paint analysis**: layer-by-layer composition.
- **Document examination**: ink analysis by Raman and XPS.
- **Archaeological materials**: surface analysis of artifacts,
  corrosion products.

### 7.4 Surface science

- **Catalysis**: model catalyst surfaces, adsorption studies.
- **Corrosion**: oxide film composition and thickness.
- **Tribology**: wear and friction surfaces.
- **Adhesion**: surface energy, interfacial chemistry.

### 7.5 Case study — correlative microscopy: same region, three techniques

**Problem:** a phase-separated polymer blend (PS/PMMA) shows
unexpectedly poor mechanical properties; determine the domain
size, composition, and interface chemistry of the morphology.

*Strategy — correlative workflow on the same sample region:*

1. **Fluorescence microscopy first.** PMMA is labeled with a
   fluorescent tag (or the blend is stained selectively). The
   fluorescence image shows the domain morphology: spherical
   PMMA domains ~2 µm diameter dispersed in a PS matrix — far
   larger than the ~20 nm expected for a miscible blend, indicating
   macrophase separation.

2. **SEM on the same region (after coating).** The sample is
   microtomed, the cut face is sputter-coated with ~5 nm Au/Pd,
   and imaged by SEM. Secondary-electron imaging shows the same
   domains in cross-section: PMMA domains appear as raised spheres
   (different etching response). Backscattered-electron imaging
   gives compositional contrast — PMMA (lower average Z) appears
   darker than PS.

3. **XPS on the exposed domain surface.** The sample is tilted so
   the X-ray beam probes a PMMA-rich region vs a PS-rich region.
   The C 1s spectra differ: PMMA shows an additional component at
   ~289 eV (the ester C=O carbon, O–C=O) absent in PS; the O 1s
   peak (~532 eV) is strong in PMMA, absent in PS. This confirms
   the chemical identity of the domains seen optically.

*Why correlative.* No single technique gives the complete answer:
fluorescence shows morphology but not chemistry; SEM shows
morphology at higher resolution but not composition; XPS gives
chemistry but only over a ~10 µm spot (too large to resolve
individual domains). By marking the same region across all three,
the morphology (2 µm domains), the chemistry (PMMA vs PS), and
the interface (XPS at the domain boundary shows mixed C 1s)
are all established — the power of correlative microscopy is that
the *spatial registration* between techniques is what makes the
combined information interpretable.

### 7.6 Case study — cryo-EM single-particle reconstruction: FSC and the resolution estimate

Single-particle cryo-EM reconstructs a 3D map from thousands of
2D particle images. The standard quality metric is the
**Fourier shell correlation (FSC)** between two half-maps
reconstructed independently from random halves of the dataset:

$$FSC(q) = \frac{\sum_{q} F_1(q)\,F_2^*(q)}
  {\sqrt{\sum_q |F_1(q)|^2 \sum_q |F_2(q)|^2}},$$

summed over Fourier pixels in each resolution shell $q$. FSC = 1
means perfect agreement; FSC → 0 means the two maps share only
noise.

**Worked example.** A 150 kDa membrane-protein complex yields
~50,000 good particle images after picking and 2D classification.
The half-map FSC falls below 0.5 at 4.0 Å and below the standard
**0.143 threshold** (Rosenthal–Henderson criterion, ~half-bit
information) at 3.2 Å. By convention the reported resolution is
3.2 Å — though side-chain interpretation at that resolution is
marginal, which is why 0.5 is sometimes quoted as a
"high-confidence" bound and why maps are inspected visually, not
just by FSC.

**What sets the resolution.** (i) *Particle count*: FSC noise
scales ~1/√N_particles — quadrupling particles improves
high-resolution FSC measurably. (ii) *Dose*: total exposure
~50–80 e⁻/Å² is the practical ceiling before radiation damage
consumes the high-resolution signal; dose fractionation into
~40 frames plus motion correction (beam-induced specimen motion
blurs high-resolution terms most) recovers much of it.
(iii) *Specimen*: conformational heterogeneity — particles in
different states — limits resolution unless classified into
separate 3D classes. (iv) *Algorithm*: refinement against an
initial model and B-factor sharpening (typical applied B ≈
−100 to −200 Å² to compensate the falloff) improve interpretability
but do not create information beyond the FSC limit.

**Comparison with crystallography.** Cryo-EM needs no crystals —
the decisive advantage for large, flexible, or membrane
complexes — but its resolution (~2–4 Å typical for good
specimens, occasionally better) generally trails X-ray
crystallography (~1–2.5 Å) for well-behaved systems, and FSC is a
softer quality criterion than crystallographic R/R_free. The two
methods are complementary: crystallography gives atomic detail
on ordered systems; cryo-EM handles the systems crystallography
cannot.

### 7.7 Worked example — fluorescence photon budget and the shot-noise limit

Fluorescence imaging is photon-starved by physics: a single
fluorophore emits at most ~10⁵–10⁶ photons before bleaching.
Whether a measurement is *shot-noise limited* determines what can
be improved.

**SNR formula.** For a detected signal of $N_s$ photons in a
$3\times3$ pixel aperture, background $N_b$ photons/pixel,
dark counts $N_d$, and camera read noise $\sigma_r$ e⁻/pixel:

$$\mathrm{SNR} = \frac{N_s}{\sqrt{N_s + n_{pix}(N_b + N_d)
  + n_{pix}\sigma_r^2}}.$$

**Worked example.** $N_s = 5000$ photons, $N_b = 20$,
$N_d = 1$, $\sigma_r = 2$ e⁻, $n_{pix} = 9$:

$$\mathrm{SNR} = \frac{5000}{\sqrt{5000 + 9(20+1) + 9(4)}}
  = \frac{5000}{\sqrt{5000 + 189 + 36}}
  = \frac{5000}{72.3} \approx 69.$$

**Dim sample.** $N_s = 500$: SNR = 500/√(500+189+36) = 500/26.9
≈ 18.6. A 10× drop in photons costs only ~3.7× in SNR — the √N
scaling is why low-light imaging favors *longer exposures or more
frames* over attempts to "amplify" the signal.

**Detector regimes.** (i) Shot-noise limited (SNR ≈ √N_s):
achieved when background and read noise are negligible — requires
low autofluorescence, narrowband filters, and sCMOS cameras with
$\sigma_r \sim 1$ e⁻. (ii) Background limited: SNR ≈
N_s/√(n_pix·N_b) — improving requires rejecting background
(confocal pinhole, TIRF, light-sheet) rather than more laser
power. (iii) Read-noise limited: only at very low signals;
EMCCD multiplication trades excess noise (×√2) for sub-electron
read noise. This budget is why TIRF (evanescent field ~100 nm)
dramatically improves membrane-protein SNR: it removes the
out-of-focus background photons entirely, effectively setting
$N_b \approx 0$.

### 7.8 Case study — fluorescence lifetime imaging (FLIM): measuring dynamics, not just intensity

**Problem.** Two cell populations show identical GFP fluorescence
intensity but are suspected to differ in protein conformation or
environment; intensity imaging cannot distinguish them.

*Method.* FLIM records the *time-resolved* fluorescence decay at
every pixel. After pulsed excitation, the fluorescence decays as

$$I(t) = I_0\,e^{-t/\tau_F} + I_0\,e^{-t/\tau_{nr}}$$

in the simplest single-exponential case, with measured lifetime
$\tau_F = 1/(k_F + k_{nr})$ — the inverse of the sum of radiative
and non-radiative rates. The intensity image reports *how many*
fluorophores are present; the lifetime image reports *how* they
are relaxing.

*Worked analysis.* Sample A shows mean lifetime $\tau = 2.5$ ns;
sample B shows $\tau = 2.0$ ns (typical GFP-like values; exact
lifetimes are fluorophore- and environment-dependent). The shorter
lifetime in B means a larger non-radiative rate — consistent with
quenching by a changed local environment (pH, viscosity, or a
binding partner), even though the steady-state intensities are
identical because the absorbed photon flux is the same.

*Multi-exponential reality.* Most cellular FLIM data need two or
more components: $I(t) = \sum_i \alpha_i e^{-t/\tau_i}$. Fitting
gives the fractional intensities $f_i = \alpha_i\tau_i/\sum
\alpha_j\tau_j$ (intensity-weighted populations) and amplitudes
$\alpha_i$ (species populations). The amplitude-weighted mean
lifetime $\tau_{int} = \sum \alpha_i\tau_i/\sum\alpha_i$ is the
robust single-number summary; the intensity-weighted
$\tau_\varphi$ is what steady-state anisotropy reports. Choosing
the wrong average is a classic FLIM analysis error.

*Why it matters.* FLIM-FRET is the quantitative version of FRET
imaging: the donor lifetime shortens in proportion to energy-
transfer efficiency $E = 1 - \tau_{DA}/\tau_D$, giving
$E$-maps with ~5–10% precision independent of fluorophore
concentration — impossible by intensity-FRET alone, which
conflates concentration changes with efficiency changes. This is
the same physics as §7.7's photon budget but in the time domain:
FLIM trades photons for lifetime resolution, so it is photon-
hungry and best suited to bright, photostable samples.

## 8. Safety

- **Electron microscopy**: high-voltage electron beams; X-ray
  generation; vacuum systems; cryogens (liquid N₂ for cryo-EM);
  standard electrical and radiation safety.
- **SPM**: no significant hazards; standard laboratory safety.
- **Surface analysis**: X-ray sources (XPS) require radiation
  shielding; ion beams (SIMS, AES) require vacuum and electrical
  safety; sputter guns use high voltage.
- **Sample preparation**: chemicals for staining, fixing, and
  coating; biological samples may be biohazards; radioactive or
  toxic samples require special handling.

## 9. Frontier research

- **Super-resolution microscopy**: PALM/STORM/STED continue to
  improve; lattice light-sheet microscopy for live-cell imaging.
- **Cryo-EM**: resolution approaching atomic; time-resolved
  cryo-EM; cryo-electron tomography for cellular ultrastructure.
- **Quantum sensing**: NV centers in diamond for nanoscale NMR and
  magnetic field imaging; single-molecule sensitivity.
- **Machine learning**: AI for image analysis, structure
  prediction from microscopy data, automated spectral
  interpretation.
- **In situ and operando microscopy**: real-time imaging of
  reactions, battery cycling, and catalytic processes under
  working conditions.
- **Correlative microscopy**: combining multiple techniques
  (e.g., light + EM, XPS + SIMS) on the same sample region.

## 10. Cross-disciplinary links

- **D010 Spectroscopy**: microscopy and surface analysis use
  spectroscopic principles.
- **D022 Instrumental Analytical Chemistry**: these are core
  instrumental techniques.
- **D029 Catalysis and Surface Chemistry**: surface analysis is
  essential for catalyst characterization.
- **D057 Colloid Chemistry**: EM and AFM characterize colloidal
  particles.
- **D058 Surface Chemistry and Interfaces**: XPS, AES, SIMS are
  the primary tools for surface analysis.
- **D083 Structural Biology**: cryo-EM and fluorescence microscopy
  are essential for biological imaging.
- **D089 X-Ray Crystallography**: XPS is related to X-ray
  techniques; powder diffraction complements microscopy.

## 11. Synthesis of the domain

Microscopy and surface analysis span a vast range of techniques
from optical imaging (~200 nm resolution) to atomic-resolution
electron microscopy and scanning probe microscopy (~0.1 nm), and
from bulk analysis to surface-specific techniques (XPS, AES, SIMS).
The techniques are complementary: optical microscopy provides
morphological information; EM provides structural and
compositional detail; SPM provides topological and electronic
information at atomic resolution; surface analysis provides
chemical composition of the top few nanometers. Together they
form the toolkit for characterizing materials at all length
scales relevant to chemistry. The physics is well established;
modern developments in aberration correction, super-resolution,
and machine learning continue to expand capabilities.

## 12. Glossary

- **NA**: numerical aperture; $n\sin\alpha$.
- **Diffraction limit**: minimum resolvable distance in optical
  microscopy, $\sim \lambda/(2\text{NA})$.
- **TEM**: transmission electron microscopy.
- **SEM**: scanning electron microscopy.
- **STEM**: scanning transmission electron microscopy.
- **HAADF**: high-angle annular dark-field imaging.
- **Cryo-EM**: cryogenic electron microscopy.
- **STM**: scanning tunneling microscopy.
- **AFM**: atomic force microscopy.
- **KPFM**: Kelvin probe force microscopy.
- **XPS**: X-ray photoelectron spectroscopy.
- **AES**: Auger electron spectroscopy.
- **SIMS**: secondary ion mass spectrometry.
- **LEED**: low-energy electron diffraction.
- **EELS**: electron energy-loss spectroscopy.
- **Super-resolution**: microscopy beyond the diffraction limit.
- **SERS**: surface-enhanced Raman spectroscopy.

## 13. Bibliography (selected, canonical)

- Williams, D. B.; Carter, C. B. *Transmission Electron
  Microscopy* (Springer, multiple editions).
- Goldstein, J.; Newbury, D. E.; et al. *Scanning Electron
  Microscopy and X-Ray Microanalysis* (Springer, multiple editions).
- Binnig, G.; Rohrer, H. *Surf. Sci.* **1983**, *126**, 236–244
  (STM).
- Binnig, G.; Quate, C. F.; Gerber, C. *Phys. Rev. Lett.* **1986**,
  *56*, 930–933 (AFM).
- Siegbahn, K. *Electron Spectroscopy for Atoms, Molecules, and
  Condensed Matter* (Wiley, 1995).
- Briggs, D.; Seah, M. P. (eds.) *Practical Surface Analysis*
  (Wiley, multiple editions).
- Frank, J. *Three-Dimensional Electron Microscopy of Macromolecular
  Assemblies* (Oxford, 2006).

Instrument specifications and resolution values are approximate and
instrument-dependent; consult manufacturer specifications for
authoritative data.
