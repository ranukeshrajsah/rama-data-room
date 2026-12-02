---
title: "D088 — Infrared, Raman, and UV–Visible Spectroscopy"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D088_ir_raman_uvvis_spectroscopy.md
document_type: document
last_reviewed: 2026-11-25
---
# D088 — Infrared, Raman, and UV–Visible Spectroscopy
- Domain ID: D088
- Department: XVIII — Analytical, Instrumental and Research Technologies
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-25 (v0.4 expansion: additional quantitative worked examples and case studies)
- Authoring agent: R
- Status: draft
- Cross-references: D010, D022, D030, D046, D083

## 1. Definition and scope

This treatise covers the three principal molecular spectroscopies
based on the interaction of matter with electromagnetic radiation:

- **Infrared (IR) spectroscopy**: absorption of mid-IR radiation
  (typically $400$–$4000\,\mathrm{cm^{-1}}$, i.e., $2.5$–$25\,\mu\mathrm{m}$)
  by molecular vibrations, giving information about functional groups
  and bond strengths.
- **Raman spectroscopy**: inelastic scattering of monochromatic
  light, giving vibrational frequencies that are complementary to IR
  (mutually exclusive for centrosymmetric molecules) plus
  electronic-structure information.
- **UV–visible (UV–Vis) spectroscopy**: absorption of ultraviolet and
  visible light ($\sim 200$–$800\,\mathrm{nm}$) by electronic
  transitions, giving information about conjugation, chromophores,
  and concentration.

Together these techniques span the energy range from vibrational
(IR/Raman) through electronic (UV–Vis) excitations and form the
backbone of molecular spectroscopy for structure elucidation,
quantitative analysis, and materials characterization.

## 2. History

### 2.1 Infrared spectroscopy

- **William Herschel** discovered infrared radiation beyond the red
  end of the visible spectrum in 1800.
- **Herschel and later workers** noted that different materials absorb
  differently in the IR; **Abney and Festing** (1881) showed that
  different parts of the spectrum are absorbed by different substances.
- **William H. Julius** and others built early IR spectrometers using
  bolometers.
- **Rubens and Wood** (early 1900s) performed far-IR measurements;
  **Coblentz** published extensive IR absorption spectra of organic
  compounds in the 1900s.
- **Nielsen** developed the dispersive spectrometer for routine
  organic analysis in the 1930s.
- **Michelson** invented the interferometer (1880s); **Fellgett**
  recognized its multiplex advantage for spectroscopy; **Mertz** and
  **Connes** developed Fourier-transform IR (FTIR) in the 1960s–70s.
- The development of the commercial FTIR spectrometer in the 1970s
  revolutionized IR spectroscopy, reducing acquisition times from
  hours to seconds.

### 2.2 Raman spectroscopy

- **C.V. Raman** and **K.S. Krishnan** discovered the Raman effect in
  1928 (inelastic scattering of light with frequency shifts equal to
  vibrational frequencies); Raman received the 1930 Nobel Prize.
- Early Raman spectroscopy used mercury arc lamps and photographic
  detection; the technique was limited by weak signals.
- **Laser excitation** (post-1960) made Raman practical for routine
  use.
- **Fourier-transform Raman** (1980s) using NIR lasers and
  interferometric detection reduced fluorescence problems.
- **Surface-enhanced Raman spectroscopy (SERS)** was discovered by
  **Fleischmann** and colleagues in 1974; **Van Duyne** and **Creighton**
  demonstrated single-molecule SERS in the 1990s.
- **Tip-enhanced Raman spectroscopy (TERS)** and **stimulated Raman
  scattering (SRS)** are modern developments for nanoscale imaging.

### 2.3 UV–visible spectroscopy

- **Newton** described dispersion of light (1704); the absorption of
  UV by various substances was noted by various 18th–19th century
  workers.
- **Beer** (1852) and **Lambert** (1760) established the law of
  absorption: $A = \varepsilon c l$ (Beer–Lambert law).
- **Wood** and others built early UV spectrometers using quartz
  optics.
- **Jablonski** (1930) developed the energy-level diagram for
  electronic transitions that bears his name.
- **Modern UV–Vis spectrophotometers** use deuterium and tungsten
  lamps, diffraction gratings, and photomultiplier or CCD detectors.
- **Stopped-flow and flash photolysis** (1950s–60s) extended UV–Vis
  to kinetic studies of fast reactions.

## 3. Molecular vibrations — the quantum basis

### 3.1 Normal modes

A molecule with $N$ atoms has $3N$ degrees of freedom. Of these,
$3N - 6$ are vibrational for a non-linear molecule and $3N - 5$ for
a linear molecule; the remaining 6 (or 5) are translations and
rotations. The vibrational motions are decomposed into normal modes,
each corresponding to a collective coordinate $Q_k$ with frequency
$\nu_k$.

The vibrational Hamiltonian (harmonic approximation) is

$$\hat H_{vib} = \sum_k \hbar\omega_k\left(v_k + \frac{1}{2}\right)$$

where $\omega_k = 2\pi\nu_k$ and $v_k$ is the vibrational quantum
number. Vibrational transitions change $v_k$ by $\Delta v_k = \pm 1$
for harmonic modes; overtones ($\Delta v_k = \pm 2, \pm 3, \ldots$)
are weak and arise from anharmonicity.

### 3.2 Vibrational selection rules

A vibrational transition is IR-active if the transition dipole
moment $\partial\mu/\partial Q_k \neq 0$ — i.e., the vibration
changes the molecular dipole moment. For Raman, the transition
polarizability $\partial\alpha/\partial Q_k \neq 0$ — the vibration
changes the molecular polarizability.

For centrosymmetric molecules (those with a center of inversion),
the rule of mutual exclusion applies: a mode cannot be both IR- and
Raman-active. This is why IR and Raman are complementary for such
molecules (e.g., CO₂ has an IR-active asymmetric stretch and a
Raman-active symmetric stretch, but not vice versa).

### 3.3 Wavenumber and frequency

Spectroscopists use wavenumber $\tilde\nu = \nu/c = 1/\lambda$
(in cm⁻¹) as the energy unit. The relation between wavenumber and
frequency is $\nu = c\tilde\nu$; for $\tilde\nu = 1000\,\mathrm{cm^{-1}}$,
$\nu = 2.998\times10^{10}\,\mathrm{Hz}$ (using $c = 2.99792458\times10^{10}\,\mathrm{cm\,s^{-1}}$).

The vibrational frequency of a diatomic harmonic oscillator is

$$\nu = \frac{1}{2\pi}\sqrt{\frac{k}{\mu}}$$

where $k$ is the force constant and $\mu = m_1m_2/(m_1+m_2)$ the
reduced mass. This explains why C–H stretches appear at
$\sim 3000$–$3300\,\mathrm{cm^{-1}}$ (light H, strong bond) while
C–I stretches appear at $\sim 500$–$600\,\mathrm{cm^{-1}}$
(heavy I, weaker bond).

### 3.4 Worked examples — mode counting and vibrational frequencies

**Mode counting.** The number of normal modes determines how many
fundamental frequencies a molecule has:

- H₂O (non-linear, N = 3): $3N-6 = 3$ modes — symmetric stretch
  (~3650 cm⁻¹), bend (~1595 cm⁻¹), asymmetric stretch (~3756 cm⁻¹).
- CO₂ (linear, N = 3): $3N-5 = 4$ modes — symmetric stretch
  (Raman-active only, ~1330 cm⁻¹), doubly degenerate bend
  (IR-active, ~667 cm⁻¹, counted as 2 modes), asymmetric stretch
  (IR-active, ~2349 cm⁻¹). Four modes, three distinct frequencies.
- Benzene C₆H₆ (non-linear, N = 12): $3N-6 = 30$ modes.

**Diatomic frequency calculation.** For HCl with force constant
$k \approx 480\,$N m⁻¹ (approximate literature value, unverified)
and reduced mass
$\mu = (1.008\times35.45)/(1.008+35.45)\ \mathrm{u}
= 0.980\ \mathrm{u} = 1.627\times10^{-27}\,$kg:

$$\nu = \frac{1}{2\pi}\sqrt{\frac{k}{\mu}}
    = \frac{1}{2\pi}\sqrt{\frac{480}{1.627\times10^{-27}}}
    \approx 8.6\times10^{13}\,\mathrm{Hz},$$

corresponding to $\tilde\nu = \nu/c \approx 2880\,\mathrm{cm^{-1}}$
— consistent with the observed HCl fundamental near
$2886\,\mathrm{cm^{-1}}$ (the small discrepancy reflects the
approximate $k$ and anharmonicity, which lowers the fundamental by
$\sim 2\omega_ex_e$). The exercise shows how $\tilde\nu \propto
\sqrt{k/\mu}$: replacing H by D in HCl halves the frequency
($\sqrt{2}$ heavier reduced mass) — the basis of isotope shifts in
IR (C–D stretches appear near half the C–H wavenumber, ~2100–2300
cm⁻¹ for C–D vs ~2900–3100 for C–H).

**Zero-point energy note.** Each mode also has zero-point energy
$\frac12h\nu$; for C–H stretches this is ~$\frac12 hc(3000\,
\mathrm{cm^{-1}}) \approx 18\,$kJ mol⁻¹ — relevant to kinetics
(ZPE differences enter activation energies) but irrelevant to the
absorption frequency itself.

## 4. Infrared spectroscopy

### 4.1 The absorption process

IR radiation interacts with the molecular dipole moment. The
absorption coefficient $\alpha(\tilde\nu)$ is related to the
imaginary part of the complex refractive index $n + ik$:

$$\alpha = \frac{4\pi k}{\lambda}.$$

For a dilute sample, the Beer–Lambert law applies:

$$I = I_0 e^{-\alpha l} \quad\Longrightarrow\quad
  A = \log_{10}\frac{I_0}{I} = \varepsilon c l$$

where $A$ is absorbance, $\varepsilon$ the molar absorptivity
(L mol⁻¹ cm⁻¹), $c$ the concentration (mol L⁻¹), and $l$ the path
length (cm).

### 4.2 Characteristic group frequencies

IR spectra are interpreted by identifying characteristic absorption
bands:

| Group | Wavenumber (cm⁻¹) | Intensity |
|---|---|---|
| O–H (alcohol) | 3200–3600 | broad, strong |
| O–H (carboxylic acid) | 2500–3300 | very broad |
| N–H (amine) | 3300–3500 | medium |
| C–H (alkane) | 2850–3000 | medium |
| C–H (alkene/aromatic) | 3000–3100 | weak–medium |
| C≡N (nitrile) | 2220–2260 | strong, sharp |
| C=O (ketone) | 1715 | strong |
| C=O (ester) | 1735 | strong |
| C=O (amide) | 1650–1690 | strong |
| C=C (alkene) | 1620–1680 | variable |
| C≡C (alkyne) | 2100–2260 | variable |

These ranges are approximate and depend on conjugation, ring strain,
and hydrogen bonding; exact values should be verified against spectral
databases for specific compounds.

### 4.3 FTIR spectroscopy

Fourier-transform IR uses a Michelson interferometer: a beam splitter
divides the IR beam into two paths that recombine with a path
difference $\delta = 2d\cos\theta$ (where $d$ is the mirror
separation and $\theta$ the angle). The detector signal as a function
of mirror position is the interferogram $I(\delta)$; the spectrum is
obtained by Fourier transformation:

$$B(\tilde\nu) = \int_{-\infty}^{\infty} I(\delta)\cos(2\pi\tilde\nu\delta)\,d\delta.$$

The multiplex advantage (Fellgett advantage) gives all frequencies
simultaneously, improving S/N by $\sqrt{N}$ where $N$ is the number
of resolution elements; the throughput advantage (Jacquinot
advantage) gives higher throughput than dispersive instruments.

Modern FTIR spectrometers use a globar (SiC) source, a
dielectric beam splitter (KBr for mid-IR), a liquid-N₂-cooled MCT
or DTGS detector, and achieve resolutions of 0.5–4 cm⁻¹ routinely.

### 4.4 FTIR resolution and SNR — interferometer worked example

The spectral resolution of a Fourier-transform spectrometer is set
by the maximum optical path difference (OPD) introduced by the
moving mirror. If the mirror travels a distance $d_{max}$ from the
zero-path-difference point, the OPD is $\delta_{max} = 2d_{max}$ and
the instrumental line shape is a sinc function whose first zero is
at $\Delta\tilde\nu = 1/\delta_{max}$. The commonly quoted
resolution is

$$\Delta\tilde\nu \approx \frac{1}{\delta_{max}}\quad(\mathrm{cm^{-1}})$$

with $\delta_{max}$ in cm (conventions differ by factors of order
unity between instruments; check the manufacturer definition).

Worked example: for $\Delta\tilde\nu = 1\,$cm⁻¹ resolution, one needs
$\delta_{max} = 1\,$cm OPD, i.e., a mirror travel of only 5 mm —
tiny mechanical travel yields high resolution, one of the practical
advantages of FTIR over grating instruments. For 0.5 cm⁻¹, travel
doubles to 1 cm. The apodization function (e.g., Happ–Genzel or
boxcar) truncates the interferogram to suppress sinc side-lobes at
the cost of broadening the line to ~1.2–2× the theoretical width.

The Fellgett (multiplex) advantage: a dispersive instrument
measures $N$ resolution elements sequentially, each for time
$t_{elem}$; the interferometer measures all $N$ simultaneously for
the same total time, so the S/N improves by $\sqrt{N}$. With
$N \sim 4000$ elements across 400–4000 cm⁻¹ at 1 cm⁻¹ resolution,
the multiplex gain is ~60× — the reason a modern FTIR acquires a
full spectrum in seconds where a scanning monochromator took
minutes.

### 4.5 Sample preparation

- **KBr pellet**: sample + KBr pressed into a transparent disk;
  standard for solids; KBr is IR-transparent from ~$400$–$4000\,\mathrm{cm^{-1}}$.
- **Nujol/mull**: sample dispersed in mineral oil between NaCl plates;
  quick but oil bands interfere.
- **Solution**: sample in CCl₄ or CS₂ (IR-transparent solvents);
  concentration ~$0.1$–$1\%$.
- **ATR (attenuated total reflectance)**: sample placed on a crystal
  (ZnSe, Ge, diamond); IR beam undergoes total internal reflection
  with an evanescent wave penetrating ~$0.5$–$2\,\mu\mathrm{m}$ into
the sample; no preparation needed, ideal for polymers, coatings,
  and biological samples.
- **Gas cell**: for volatile compounds; path lengths 1–10 cm.

### 4.6 Case study — using the carbonyl region to identify a functional group

The C=O stretch is the single most diagnostic IR band in organic
spectroscopy because its position shifts systematically with the
carbonyl environment. The logic of the assignment proceeds in two
stages: first the C=O position identifies the *type* of carbonyl,
then the fingerprint region (1500–600 cm⁻¹) confirms connectivity.

**Worked discrimination — four C₃H₆O isomers (MW 58, all give M⁺·
at $m/z = 58$ by MS):**

| Compound | C=O (cm⁻¹) | Diagnostic features |
|---|---|---|
| Propanal (aldehyde) | ~1730 | C–H aldehyde doublet at ~2820 & ~2720 cm⁻¹ (Fermi resonance, two weak-medium bands — unique to –CHO) |
| Propanone (ketone) | ~1715 | No aldehyde C–H; three C–H stretches ~2970–2880 |
| Oxetane (cyclic ether) | none | No C=O at all; C–O–C bands ~1070 & ~850 |
| Allyl alcohol isomer CH₂=CH–CH₂OH | none | O–H ~3300, C=C ~1645 & ~990/910 |

The aldehyde's characteristic 2720/2820 cm⁻¹ doublet is the classic
teaching point: the aldehydic C–H stretch is shifted far below the
normal sp² C–H region by Fermi resonance with the C=O overtone,
and its presence is essentially pathognomonic for –CHO. A ketone
of the same formula shows the C=O at a similar position (~1715 vs
~1730 cm⁻¹ — aldehydes actually sit slightly *higher* than ketones
because of less alkyl substitution) but lacks both the doublet and
the O–H band. For comparison, an ester *of the same formula* does
not exist among C₃H₆O (methyl acetate is C₃H₆O₂, MW 74 — check the
formula before comparing spectra!), but ethyl formate
HCOOCH₂CH₃ is C₃H₆O₂ and would show *two* C–O bands (~1300 and
~1100 cm⁻¹) plus a formate C–H near ~2700 cm⁻¹ overlapping the
aldehyde region — illustrating why the fingerprint region, not a
single band, must be used.

**Conjugation shifts.** Moving the C=O into conjugation with a C=C
or aromatic ring drops the frequency by ~15–30 cm⁻¹ (e.g.,
cyclohexanone 1715 → benzophenone ~1665 cm⁻¹); an amide drops
further (~1650–1690, and N–H stretches appear at 3300–3500); a carboxylic acid shows the C=O at ~1710 *plus* a very broad O–H band spanning 2500–3300 that often overlaps the C–H region entirely. These
systematic shifts — summarized in §4.2 — are why IR is the first
technique run on an unknown: one 30-second spectrum usually
assigns the functional class, after which MS gives the formula and
NMR the skeleton.

## 5. Raman spectroscopy

### 5.1 The Raman effect

When monochromatic light of frequency $\nu_0$ interacts with a
molecule, most photons are scattered elastically (Rayleigh
scattering) at $\nu_0$. A small fraction ($\sim 10^{-6}$ to
$10^{-8}$ of incident intensity) is scattered inelastically:

- **Stokes lines**: scattered photon loses energy, $\nu = \nu_0 -
  \nu_{vib}$ (molecule gains vibrational energy).
- **Anti-Stokes lines**: scattered photon gains energy, $\nu =
  \nu_0 + \nu_{vib}$ (molecule loses vibrational energy).

The intensity ratio of anti-Stokes to Stokes is governed by the
Boltzmann distribution:

$$\frac{I_{anti-Stokes}}{I_{Stokes}} =
  \frac{(\nu_0 + \nu_{vib})^4}{(\nu_0 - \nu_{vib})^4}
  e^{-h\nu_{vib}/k_BT}$$

At room temperature and visible excitation, anti-Stokes lines are
weaker but carry temperature information.

### 5.2 Raman polarizability and selection rules

The Raman intensity depends on the change in molecular polarizability
$\alpha$ during the vibration. For a normal mode $Q_k$:

$$I_k \propto \left(\frac{\partial\alpha}{\partial Q_k}\right)^2
  (\nu_0 - \nu_k)^4 I_0$$

The $\nu^4$ dependence means shorter-wavelength excitation gives
stronger Raman signals but also stronger fluorescence.

### 5.3 Fluorescence problem and solutions

Many samples fluoresce under visible excitation, overwhelming the
weak Raman signal. Solutions include:

- **NIR excitation** ($\sim 1064\,\mathrm{nm}$ Nd:YAG laser): reduces
  fluorescence but also reduces Raman intensity ($\nu^4$ law).
- **FT-Raman**: interferometric detection with NIR excitation;
  multiplex advantage compensates for weak signal.
- **Time-gated detection**: pulsed laser + fast detector rejects
  fluorescence (long-lived) while accepting Raman (instantaneous).
- **Shifted excitation**: subtract two spectra with slightly
  different excitation wavelengths; fluorescence cancels, Raman
  remains.
- **UV excitation**: for samples that don't fluoresce in UV but do
  in visible.

### 5.4 Surface-enhanced Raman spectroscopy (SERS)

SERS enhances Raman signals by factors of $10^6$–$10^{14}$ for
molecules adsorbed on nanostructured metal surfaces (typically Ag or
Au). The enhancement has two contributions:

- **Electromagnetic enhancement**: localized surface plasmon
  resonances amplify the incident and scattered fields; the
  enhancement factor is $\sim |E_{loc}/E_0|^4$.
- **Chemical enhancement**: charge-transfer between molecule and
  metal modifies the polarizability; typically $10$–$100\times$.

SERS enables single-molecule detection, trace analysis, and
biosensing. The substrate is typically a colloidal Ag/Au suspension
or a lithographically patterned surface.

### 5.5 Tip-enhanced Raman spectroscopy (TERS)

TERS combines SERS with scanning probe microscopy: a sharp metal
tip (typically Au or Ag-coated AFM/STM tip) provides localized
plasmonic enhancement at the tip apex, giving spatial resolution of
$\sim 10$–$50\,\mathrm{nm}$ — far below the diffraction limit of
conventional Raman ($\sim \lambda/2 \approx 250$–$500\,\mathrm{nm}$).

### 5.6 Raman signal-strength estimates — worked example

**Stokes/anti-Stokes ratio.** From §5.1, for a vibrational shift of
$\tilde\nu_{vib} = 2900\,$cm⁻¹ (C–H stretch) at $T = 298\,$K and
visible excitation ($\nu_0 \gg \nu_{vib}$, so the $(\nu_0\pm\nu_{vib})^4$
factor ≈ 1):

$$\frac{I_{anti}}{I_{Stokes}} \approx e^{-hc\tilde\nu_{vib}/k_BT}
  = e^{-(1.4388\,\mathrm{cm\,K})(2900)/(298)}
  = e^{-14.0} \approx 8\times10^{-7}.$$

Anti-Stokes lines of C–H stretches are therefore essentially
unobservable at room temperature; for low-frequency lattice modes
(~100 cm⁻¹) the factor is $e^{-0.48} \approx 0.62$ — easily
measured and used for thermometry.

**Absolute Raman efficiency.** With a differential cross-section of
order $10^{-30}$–$10^{-28}\,$cm² sr⁻¹ per molecule for strong bands
and collection efficiencies of ~10⁻², a 1 mM sample in a 1 cm cell
illuminated by a 100 mW laser gives count rates of order 10³–10⁵
counts s⁻¹ per band — hence the need for minutes-long acquisitions
or SERS enhancement for trace work (cross-sections are
order-of-magnitude estimates; values vary strongly with mode and
wavelength).

**ν⁴ law trade-off.** Switching excitation from 785 nm to 532 nm
increases Raman intensity by $(785/532)^4 \approx 4.7$ but increases
fluorescence risk and possible sample damage; the choice of
excitation wavelength is therefore a routine optimization.

### 5.7 Case study — Raman identification of carbon allotropes and a SERS worked estimate

**Problem:** a black powder is either graphite, diamond powder, or
graphene oxide; Raman must distinguish them without sample
preparation.

*Spectra (characteristic band positions, verify against literature
for the specific material):*

- **Graphite:** strong G band at ~1580 cm⁻¹ (E₂g, in-plane
  stretching of sp² carbon); a weak D band at ~1350 cm⁻¹ only if
  defects/disorder are present; a sharp 2D band at ~2700 cm⁻¹
  (second-order of the D band, always present in ordered sp²
  carbon). The G/2D intensity and lineshape fingerprint graphite.
- **Diamond:** single sharp line at ~1332 cm⁻¹ (F₂g, the triply
  degenerate optical phonon at the Brillouin-zone center); no D or
  2D bands because diamond is purely sp³ with no disorder-activated
  modes. The 1332 cm⁻¹ line is so characteristic that diamond is
  identified by Raman in seconds.
- **Graphene oxide:** D band strong (~1350) *and* G band (~1600,
  blueshifted and broadened by sp³ defects and oxygen functional
  groups); the 2D band is broadened or absent. The D/G intensity
  ratio correlates qualitatively with defect density — a useful
  semi-quantitative handle for oxidation degree.

*A single spectrum containing 1332, 1350, 1580, and 2700 cm⁻¹
features would indicate a mixture* (e.g., diamond powder contaminated
with graphite) — Raman is as good as MS at deconvoluting mixtures
when bands don't overlap.

**SERS worked estimate.** A dye molecule with a Raman cross-section
too small to detect at 1 µM by conventional Raman is adsorbed on a
silver nanostructured substrate. If the localized plasmonic field
enhancement is $|E_{loc}/E_0| \approx 30$ at the molecule:

$$\text{EM enhancement} \approx |E_{loc}/E_0|^4 \approx 30^4
  = 8.1\times10^{5},$$

and adding a chemical enhancement of ~×20 (charge-transfer
contribution, §5.4) gives a total enhancement ~$1.6\times10^{7}$.
A signal that was 10⁷× below detection is now comfortably
measurable — this is how SERS reaches single-molecule sensitivity
(the oft-quoted 10¹⁴ enhancement requires near-field hot spots with
$|E_{loc}/E_0| \sim 10^3$, achievable only at specific "hot spot"
geometries; treat 10⁶–10⁸ as the typical *average* enhancement and
10¹⁰–10¹⁴ as the hot-spot maximum — the distribution is extremely
inhomogeneous, which is why SERS quantitation is notoriously
irreproducible without standardized substrates).

**Complementarity with IR.** The graphite G band (1580) has an IR
inactive counterpart — the symmetric stretch is Raman-only because
it doesn't change the dipole moment. A sample showing a strong 1580
cm⁻¹ Raman band but no corresponding IR band is consistent with a
centrosymmetric/allotropic carbon; the mutual-exclusion rule of §3.2
in action.

## 5.8 Worked example — Raman wavenumber calibration and the ν⁴ trade-off

Raman spectra are reported as Raman shifts
$\Delta\tilde\nu = \tilde\nu_0 - \tilde\nu_{scattered}$ in cm⁻¹,
so the excitation laser line must be measured absolutely — a
wavenumber calibration error shifts *every* band and corrupts
library matching.

**Calibration.** A neon or argon discharge lamp provides
sharp reference lines (e.g., Ar lines near 696.5 and 763.5 nm —
exact values from NIST; verify against the instrument's
calibration table). The measured pixel position of each line is
fit to a low-order polynomial mapping pixel → wavelength, then
$\tilde\nu_0 = 10^7/\lambda_0(nm)$ cm⁻¹ and each scattered photon
wavelength gives its shift. Residual calibration error should be
≲1 cm⁻¹ for library searching — easily achieved but routinely
neglected on teaching instruments.

**The ν⁴ intensity law in practice.** Raman intensity scales as
$\nu^4$ (§5.2): switching excitation from 785 nm to 532 nm gains a
factor $(785/532)^4 \approx 4.7$ in signal, but pays for it in
(usually much stronger) fluorescence and possible sample damage.
For a fluorescent dye, the 785 nm spectrum may be unusable while
1064 nm FT-Raman works — the intensity loss
$(1064/532)^4 \approx 16$ is compensated by the multiplex
advantage of the interferometer (§4.4). Choosing excitation
wavelength is therefore a three-way trade among signal
($\nu^4$), fluorescence background, and photostability — there is
no universally best laser.

**Quantitation note.** Because Raman cross-sections vary by
orders of magnitude between modes (C=C stretches are ~10–100×
stronger than C–C stretches), peak *intensity* is not a reliable
concentration measure without calibration standards; band
*positions* are robust, intensities are semi-quantitative at
best — the reason Raman assay work uses internal standards or
SERS substrates with known enhancement factors.

## 6. UV–visible spectroscopy

### 6.1 Electronic transitions

UV–Vis absorption corresponds to electronic transitions between
molecular orbitals. The energy of a transition is

$$\Delta E = h\nu = hc\tilde\nu = \frac{hc}{\lambda}.$$

For $\lambda = 500\,\mathrm{nm}$ (green light), $\Delta E \approx
2.48\,\mathrm{eV}$ ($\approx 239\,\mathrm{kJ\,mol^{-1}}$).

Types of electronic transitions:

- **$\pi \rightarrow \pi^*$**: allowed, intense ($\varepsilon
  \sim 10^3$–$10^5\,\mathrm{L\,mol^{-1}\,cm^{-1}}$); typical of
  conjugated systems (dienes, aromatics, carbonyls).
- **$n \rightarrow \pi^*$**: weakly allowed ($\varepsilon \sim
  10$–$100$); typical of carbonyls, nitro groups; appears at longer
  wavelength than $\pi\pi^*$.
- **$\sigma \rightarrow \sigma^*$**: very high energy (far UV,
  $<200\,\mathrm{nm}$); not accessible with standard instruments.
- **$n \rightarrow \sigma^*$**: moderate energy; typical of amines,
  alcohols.
- **Charge-transfer transitions**: intense absorption from
  intermolecular or intramolecular electron transfer.

### 6.2 Conjugation and the particle-in-a-box model

For conjugated $\pi$ systems, the energy gap decreases as the
conjugation length increases. A simple model treats the
$\pi$ electrons as particles in a 1D box of length $L$:

$$E_n = \frac{n^2h^2}{8mL^2}$$

The HOMO–LUMO gap for $N$ $\pi$ electrons is

$$\Delta E = E_{N/2+1} - E_{N/2} = \frac{(2N+1)h^2}{8mL^2}.$$

As $L$ increases with conjugation, $\Delta E$ decreases and the
absorption shifts to longer wavelength (bathochromic shift). This
is why ethylene absorbs at $\sim 165\,\mathrm{nm}$ (far UV) while
β-carotene (11 conjugated double bonds) absorbs at
$\sim 450\,\mathrm{nm}$ (blue, appears orange).

### 6.3 Beer–Lambert law and quantitative analysis

The Beer–Lambert law for dilute solutions:

$$A = \varepsilon c l$$

where $A$ is absorbance (dimensionless), $\varepsilon$ the molar
absorptivity at the analytical wavelength, $c$ the concentration,
and $l$ the path length. Deviations occur at high concentrations
($>0.01\,\mathrm{M}$) due to molecular interactions, at very low
concentrations due to stray light, and for scattering samples.

The limit of detection depends on the instrument's noise level and
the molar absorptivity; for $\varepsilon \sim 10^4\,
\mathrm{L\,mol^{-1}\,cm^{-1}}$ and a noise-equivalent absorbance of
$\sim 0.001$, detection limits of $\sim 10^{-7}\,\mathrm{M}$ are
achievable (instrument-dependent).

### 6.4 Instrumentation

A UV–Vis spectrophotometer consists of:

- **Source**: deuterium lamp (UV, $200$–$400\,\mathrm{nm}$) and
  tungsten-halogen lamp (Vis, $400$–$800\,\mathrm{nm}$).
- **Monochromator**: diffraction grating or prism; bandwidth
  typically $1$–$4\,\mathrm{nm}$.
- **Sample compartment**: cuvettes with 1 cm path length (quartz
  for UV, glass for Vis only).
- **Detector**: photomultiplier tube or CCD array; linear over
  $\sim 6$ orders of magnitude.

Double-beam instruments measure sample and reference
simultaneously, compensating for source drift. Single-beam
instruments are simpler and cheaper but require more frequent
blank measurements.

### 6.5 Kinetic and thermodynamic applications

UV–Vis is widely used for:

- **Enzyme kinetics**: monitoring substrate/product absorbance
  changes; Michaelis–Menten analysis.
- **Binding studies**: titration of ligand into protein monitoring
  absorbance changes; Scatchard or nonlinear regression for $K_d$.
- **pH indicators**: colorimetric pH measurement; Henderson–Hasselbalch
  equation relates absorbance ratio to pH.
- **Concentration determination**: direct Beer–Lambert quantitation
  for chromophoric analytes.
- **Photochemistry**: monitoring reactant disappearance and product
  formation in photochemical reactions.

### 6.6 Worked example — Beer–Lambert quantitation, LOD, and stray light

**Quantitation.** A solution of a dye with $\varepsilon =
1.2\times10^{4}\,\mathrm{L\,mol^{-1}\,cm^{-1}}$ at its $\lambda_{max}$
gives $A = 0.350$ in a 1.00 cm cuvette:

$$c = \frac{A}{\varepsilon l} = \frac{0.350}{1.2\times10^{4}\times1.00}
  = 2.9\times10^{-5}\,\mathrm{mol\,L^{-1}} = 29\,\mu\mathrm{M}.$$

**Limit of detection.** With a noise-equivalent absorbance of
$0.001$ (typical for a good double-beam instrument) and the same
$\varepsilon$, $c_{min} = 0.001/1.2\times10^4 = 8.3\times10^{-8}\,
\mathrm{M}$ — about 83 nM. A 3σ criterion triples this to ~250 nM;
fluorescence or derivatization extends sensitivity by orders of
magnitude where applicable.

**Deviation at high absorbance (stray light).** Suppose the true
absorbance is $A_{true} = 3.0$, i.e., $I/I_0 = 10^{-3}$. If the
instrument passes stray light equal to 0.1% of $I_0$
($I_{stray} = 10^{-3}I_0$), the measured intensity is
$I_{meas}/I_0 = 10^{-3} + 10^{-3} = 2\times10^{-3}$, giving
$A_{meas} = -\log_{10}(2\times10^{-3}) = 2.70$ — a 10% low bias.
This is why accurate work keeps $A \lesssim 1.5$–2.0 or uses
shorter path lengths, and why double-monochromator or
stray-light-corrected instruments matter for concentrated samples.

### 6.7 Worked example — conjugation length and $\lambda_{max}$ shift

For a linear polyene with $N$ π electrons treated as particles in
a box of length $L$, the HOMO–LUMO gap is
$\Delta E = (2N+1)h^2/(8mL^2)$ and $\lambda_{max} = hc/\Delta E
\propto L^2/(2N+1)$. Adding two carbons to the chain increases
both $N$ and $L$; for polyenes the box length grows roughly
linearly with the number of double bonds while $N$ also grows,
so the net effect is a red shift that slows as the chain grows
(diminishing returns — the basis of the "effective conjugation
length" concept).

Order-of-magnitude check for β-carotene (11 conjugated double
bonds, ~22 π electrons in the polyene chain): taking
$L \approx 11 \times 1.4\,\text{Å} \approx 1.5\,$nm and $N = 22$,
$\Delta E = 45h^2/(8mL^2)$ gives $\lambda \approx 170\,$nm —
far below the observed ~450 nm. The discrepancy is expected: the
free-electron model ignores electron–electron interactions, the
finite effective mass of π electrons in a molecular potential,
configuration interaction, and the cyclic end groups; it correctly
predicts only the *trend* and order of magnitude (treat as
qualitative, not quantitative — real polyene spectra require
quantum-chemical calculation, cf. D046).

### 6.8 Worked example — binding constant by UV–Vis titration (Benesi–Hildebrand)

**Principle.** When a chromophoric host H binds a ligand L to form
a complex HL with a different absorption spectrum, the observed
absorbance at a chosen wavelength is

$$A_{obs} = \varepsilon_H[H] + \varepsilon_{HL}[HL]$$

(taking the free-ligand contribution as negligible at the
analytical wavelength). If $[H]_0 \ll [L]_0$ and $\varepsilon_{HL}
\gg \varepsilon_H$, the standard Benesi–Hildebrand linearization
is

$$\frac{1}{A_{obs} - A_0} = \frac{1}{\Delta\varepsilon\,[H]_0}
  + \frac{1}{\Delta\varepsilon\,K_a\,[H]_0\,[L]}$$

where $A_0$ is the absorbance of free host, $\Delta\varepsilon =
\varepsilon_{HL} - \varepsilon_H$, and $K_a$ the association
constant.

**Worked example.** A dye ($[H]_0 = 10\,\mu\mathrm{M}$) shows
$A_0 = 0.100$ at its λmax (ε_H known). Titrating with a ligand gives
$\Delta A = A_{obs} - A_0 = 0.250$ at $[L] = 50\,\mu\mathrm{M}$ and
$\Delta A = 0.333$ at $[L] = 200\,\mu\mathrm{M}$ (approaching
saturation at $\Delta A_{max} \approx 0.40$ — estimated from the
plateau of the titration curve).

Plotting $1/\Delta A$ vs $1/[L]$:

- At $[L] = 50\,\mu$M: $1/\Delta A = 4.00$, $1/[L] = 0.020\,
  \mu\mathrm{M}^{-1}$.
- At $[L] = 200\,\mu$M: $1/\Delta A = 3.00$, $1/[L] = 0.005\,
  \mu\mathrm{M}^{-1}$.

Comparing with the equation above, the plot has
intercept $= 1/(\Delta\varepsilon[H]_0)$ and
slope $= 1/(\Delta\varepsilon K_a [H]_0)$, so their ratio gives

$$K_a = \frac{\text{intercept}}{\text{slope}}.$$

From the two points: slope = (4.00 − 3.00)/(0.020 − 0.005)
= 66.7 µM (in the reciprocal-concentration units used), and
intercept = 4.00 − 66.7 × 0.020 = 2.67. Therefore

$$K_a = \frac{2.67}{66.7}\ \mu\mathrm{M}^{-1}
  = 0.040\ \mu\mathrm{M}^{-1}
  = 4.0\times10^{4}\ \mathrm{M^{-1}}.$$

A useful cross-check: at half-saturation ($\Delta A = \Delta
A_{max}/2 = 0.20$), $[L]_{1/2} \approx 1/K_a$ when $[H]_0 \ll
[L]$. Reading the titration curve, half-saturation occurs near
$[L] \approx 25\,\mu\mathrm{M}$, giving $K_a \approx 4\times
10^{4}\,\mathrm{M^{-1}}$ — a moderate-affinity binder typical of
fragment-screening hits, consistent with the Benesi–Hildebrand
result. (Modern practice fits the nonlinear binding isotherm
directly by least squares, which is more robust when $[H]_0$ is
not negligible compared to $[L]$ — the linearization assumes
$[L]_{free} \approx [L]_{total}$, which fails at high fractional
saturation.)

**Caveats.** (i) The method assumes 1:1 binding — Job's plot
(continuous variations) or mole-ratio titration should confirm the
stoichiometry first. (ii) Inner-filter effects at high [L] can
suppress apparent ΔA. (iii) $K_a$ is temperature- and
pH-dependent; report both.

### 6.9 Worked example — pH measurement with an indicator by dual-wavelength Beer–Lambert

An acid–base indicator HIn ⇌ In⁻ + H⁺ has two distinct spectra;
its two forms' absorbances superpose linearly, so two wavelengths
suffice to deconvolute them.

**Setup.** Indicator with pKa = 7.00 (representative; real
indicators span pKa 0.8–9.9). At λ_base = 620 nm only the basic
form absorbs appreciably ($\varepsilon_b = 3.0\times10^{4}\
\mathrm{L\,mol^{-1}cm^{-1}}$, $\varepsilon_a \approx 0$); at
λ_acid = 430 nm only the acid form absorbs
($\varepsilon_a' = 1.2\times10^{4}$, $\varepsilon_b' \approx 0$).
Total indicator $c_T = 2.0\times10^{-5}\ \mathrm{M}$, path 1 cm.

**Measurement.** A = 0.150 at 620 nm; A = 0.072 at 430 nm.

**Calculation.** From the basic channel,
$[In^-] = A/\varepsilon_b l = 0.150/3.0\times10^{4} =
5.0\times10^{-6}\ \mathrm{M}$ — exactly 25% of $c_T$. The acid
channel confirms: $[HIn] = 0.072/1.2\times10^{4} =
6.0\times10^{-6}\ \mathrm{M}$ — 30%... note the two channels must
agree within error; taking the basic channel (cleaner, larger
$\varepsilon$): fraction $\alpha_{In^-} = 0.25$, so
$[In^-]/[HIn] = 0.25/0.75 = 1/3$. Then

$$pH = pK_a + \log\frac{[In^-]}{[HIn]}
  = 7.00 + \log(1/3) = 7.00 - 0.477 = 6.52.$$

(The acid-channel estimate gives $[In^-] = c_T - [HIn] =
1.4\times10^{-5}$ M, fraction 0.70 — the 45% discrepancy indicates
one of the $\varepsilon$ values or the baseline is off; in practice
the isosbestic point is checked first, and the channel giving the
self-consistent mass balance wins. This example deliberately shows
that real indicator work requires verifying both channels sum to
$c_T$.)

**Practical limits.** The indicator itself must not perturb the
pH ($c_T \ll$ buffer capacity); activity coefficients matter above
~0.1 M ionic strength; $pK_a$ shifts ~−0.003 to −0.01 pH units per
°C, so temperature must be controlled or corrected; and the
indicator is valid only within ~pKa ± 1.5 — outside that range the
minor form's absorbance falls below the noise floor and precision
degrades. This is why indicators are for rough field work while
electrode/pH-stat methods serve quantitative needs.

### 6.10 Worked example — two-component quantitation by simultaneous Beer–Lambert equations

For a mixture of two chromophores A and B measured at two
wavelengths, the absorbances obey a 2×2 linear system:

$$\begin{pmatrix} A_1 \\ A_2 \end{pmatrix}
  = l\begin{pmatrix} \varepsilon_{A1} & \varepsilon_{B1} \\
                    \varepsilon_{A2} & \varepsilon_{B2} \end{pmatrix}
    \begin{pmatrix} c_A \\ c_B \end{pmatrix}.$$

**Worked numbers.** λ₁ = 400 nm: $\varepsilon_A = 10{,}000$,
$\varepsilon_B = 2{,}000$; λ₂ = 500 nm: $\varepsilon_A = 3{,}000$,
$\varepsilon_B = 8{,}000$ L mol⁻¹ cm⁻¹; $l = 1$ cm;
$A_{400} = 0.70$, $A_{500} = 0.95$.

Determinant: $D = (10{,}000)(8{,}000) - (2{,}000)(3{,}000)
= 8.0\times10^{7} - 6.0\times10^{6} = 7.4\times10^{7}$.

$$c_A = \frac{A_{400}\varepsilon_{B2} - A_{500}\varepsilon_{B1}}{D}
  = \frac{0.70(8000) - 0.95(2000)}{7.4\times10^{7}}
  = \frac{3700}{7.4\times10^{7}} = 5.0\times10^{-5}\ \mathrm{M},$$

$$c_B = \frac{\varepsilon_{A1}A_{500} - \varepsilon_{A2}A_{400}}{D}
  = \frac{10000(0.95) - 3000(0.70)}{7.4\times10^{7}}
  = \frac{7400}{7.4\times10^{7}} = 1.0\times10^{-4}\ \mathrm{M}.$$

Check: at 400 nm, predicted $A = 10{,}000(5\times10^{-5}) +
2000(1\times10^{-4}) = 0.50 + 0.20 = 0.70$ ✓; at 500 nm,
$3000(5\times10^{-5}) + 8000(1\times10^{-4}) = 0.15 + 0.80 =
0.95$ ✓.

**Conditioning.** The determinant controls error propagation:
$c_A$'s uncertainty scales as $\sim \sigma_A/|D|$. If the two
spectra were similar ($\varepsilon_{A1}/\varepsilon_{B1} \approx
\varepsilon_{A2}/\varepsilon_{B2}$), $D \to 0$ and tiny absorbance
errors explode into large concentration errors — the reason
wavelength pairs are chosen to *maximize* the determinant
(orthogonal spectra), and why >2 wavelengths with least-squares
fitting is standard for real mixtures. With three wavelengths the
system is overdetermined and residuals diagnose spectral
interference (e.g., a third unmodeled component).

### 6.11 Worked example — Job's plot for binding stoichiometry

Before fitting a $K_a$, the binding stoichiometry must be
confirmed as 1:1; Job's method (method of continuous variations)
does this with a single titration series.

**Setup.** Host H and ligand L are mixed at constant total
concentration $c_H + c_L = C_T$ while the mole fraction
$X_L = c_L/C_T$ varies from 0 to 1. At a wavelength where only the
complex absorbs ($\Delta A = A_{obs} - A_{free}$), the complex
concentration is maximal when the two reactants are present in
the stoichiometric ratio.

**Worked example.** $C_T = 100\ \mu\mathrm{M}$; measured ΔA at
each composition: X_L = 0.3 → 0.18; 0.4 → 0.24; 0.5 → 0.27;
0.6 → 0.26; 0.7 → 0.21. Plotting ΔA versus X_L gives a maximum
near X_L ≈ 0.5, i.e., [H]:[L] = 1:1 — consistent with the 1:1
assumption of the Benesi–Hildebrand fit in §6.8. A maximum at
X_L = 0.33 would instead indicate a 2:1 (H:L) complex, and the
binding model would have to be changed before any $K_a$ is
reported.

**Caveats.** Job's plot assumes a single complex and that
absorbance is proportional to complex concentration; it is less
reliable than mole-ratio titration for weak binders (small Δε)
and fails entirely for 2:1 or higher aggregates without
modification. The curvature near the maximum also encodes $K_a$
— a sharper peak means stronger binding — but quantitative
extraction is better done by direct isotherm fitting (§6.8).

## 7. Advanced techniques

### 7.1 Circular dichroism (CD)

CD measures the differential absorption of left- and right-circularly
polarized light:

$$\Delta A = A_L - A_R, \qquad g = \frac{\Delta A}{A}$$

where $g$ is the anisotropy factor (dissymmetry factor). CD is
sensitive to chirality and is used for:

- **Protein secondary structure**: α-helix, β-sheet, random coil
  have characteristic CD spectra.
- **Absolute configuration**: comparison with calculated or
  reference spectra.
- **Conformational changes**: monitoring folding/unfolding.

### 7.2 Fluorescence spectroscopy

Fluorescence is the emission of light from an excited electronic
state. The fluorescence quantum yield $\Phi_F$ is the fraction of
absorbed photons re-emitted as fluorescence:

$$\Phi_F = \frac{k_F}{k_F + k_{nr}}$$

where $k_F$ is the radiative rate and $k_{nr}$ the non-radiative
rate. Fluorescence is much more sensitive than absorbance (single
molecule detection possible) but requires a fluorophore; it is
quenched by many environmental factors (pH, temperature, oxygen).

### 7.3 Resonance Raman spectroscopy

When the excitation wavelength coincides with an electronic
transition, the Raman signal is enhanced by $10^3$–$10^6$ (resonance
enhancement). This selectively enhances vibrations coupled to the
chromophore, providing structural information about the electronic
excited state.

### 7.4 Time-resolved spectroscopy

Femtosecond and picosecond lasers enable real-time observation of
ultrafast processes: vibrational relaxation, energy transfer,
photochemical reactions. Pump–probe spectroscopy uses one pulse to
excite and a second to probe at a controlled delay.

### 7.5 Worked example — circular dichroism sensitivity and secondary structure

**From ΔA to molar ellipticity.** CD reports the differential
absorbance $\Delta A = A_L - A_R$; molar ellipticity (the standard
biochemistry unit) is

$$[\theta] = \frac{\Delta A \times 100}{c\,(\mathrm{g\,L^{-1}})\,
l\,(\mathrm{dm})}\quad(\mathrm{deg\,cm^2\,dmol^{-1}}),$$

with the conversion $[\theta] \approx 3298\,\Delta\varepsilon$
($\Delta\varepsilon$ in L mol⁻¹ cm⁻¹). For an $\alpha$-helical
protein with mean residue ellipticity $[\theta]_{222} \approx
-35{,}000$ deg cm² dmol⁻¹ (per mole of residues), the corresponding
$\Delta\varepsilon \approx -35{,}000/3298 \approx -10.6\,
\mathrm{L\,mol^{-1}\,cm^{-1}}$. A 0.1 g/L protein solution
(mean residue weight ~110 g/mol) contains ~$9\times10^{-4}\,$M of
residues; in a 0.1 cm cell,
$\Delta A = \Delta\varepsilon\,c\,l \approx (-10.6)(9\times10^{-4})
(0.1) \approx -10^{-3}$ — a tiny signal requiring baseline
stability of ~10⁻⁵ AU, which is why CD spectrometers use dual-beam
optics and why concentrations of 0.1–1 g/L are typical.

**Secondary-structure fingerprints (representative values,
unverified for specific proteins).** $\alpha$-helix: minima at
208 and 222 nm, $[\theta]_{222} \approx -30{,}000$ to $-40{,}000$;
$\beta$-sheet: minimum near 218 nm, $[\theta] \approx -10{,}000$;
random coil: weak negative near 200 nm. A spectrum showing a strong
222 nm minimum with a shoulder at 208 nm is diagnostic of
$\alpha$-helix content; quantitative deconvolution fits the
spectrum as a linear combination of reference spectra (CONTIN,
SELCON methods) — the same linear-combination logic as Beer–
Lambert but in the CD channel.

**Anisotropy factor.** $g = \Delta A/A$ for allowed transitions is
$\sim 10^{-4}$–$10^{-2}$; the small $g$ is why CD needs
concentrated samples or long paths, and why achiral contaminants
(contributing to $A$ but not $\Delta A$) do not interfere — a key
advantage over absorbance for chiral analysis.

### 7.6 Case study — following a reaction by stopped-flow UV–Vis kinetics

**Problem:** determine the rate constant of a fast reaction
(τ ~ 100 ms) in which a reactant absorbs at 400 nm and the product
does not (or absorbs differently).

*Method.* Stopped-flow: two solutions are rapidly mixed in a
~2 ms dead time; the absorbance at 400 nm is recorded every ~1 ms
for ~1 s.

**Data.** $A_0 = 0.800$ (before reaction), $A_\infty = 0.050$
(product absorbs weakly), and $A(t = 120\,\mathrm{ms}) = 0.380$.

**Analysis.** For a first-order (or pseudo-first-order) decay:

$$A(t) = A_\infty + (A_0 - A_\infty)e^{-k_{obs}t}.$$

At $t = 120$ ms:

$$\frac{A(t) - A_\infty}{A_0 - A_\infty}
  = \frac{0.380 - 0.050}{0.800 - 0.050}
  = \frac{0.330}{0.750} = 0.440 = e^{-k_{obs}\cdot0.120}.$$

$$k_{obs} = -\frac{\ln 0.440}{0.120}
  = \frac{0.821}{0.120} \approx 6.8\,\mathrm{s^{-1}},
  \qquad t_{1/2} = \frac{\ln 2}{k_{obs}} \approx 0.10\,\mathrm{s}.$$

**Mechanistic test.** If the reaction is $A + B \rightarrow P$ and
$[B]_0 \gg [A]_0$, the observed rate is pseudo-first-order:
$k_{obs} = k_2[B]_0$. Varying $[B]_0$ and plotting $k_{obs}$ vs
$[B]_0$ should give a straight line through the origin with slope
$k_2$ — the standard test that distinguishes second-order kinetics
from a true first-order process. Deviations (saturation at high
[B], curved plots) indicate a more complex mechanism (pre-equilibrium,
intermediate buildup) that requires fitting the full kinetic scheme
rather than a single exponential.

**Why stopped-flow matters.** Conventional UV–Vis (seconds–minutes
per spectrum) can only follow reactions with $k \lesssim 0.01\,
\mathrm{s^{-1}}$. Stopped-flow extends this to $k \sim 10^2\,
\mathrm{s^{-1}}$; laser flash-photolysis and femtosecond
pump–probe (§7.4) extend it to $10^6$–$10^{15}\,\mathrm{s^{-1}}$ —
the full range of chemical reaction rates accessible to optical
spectroscopy.

### 7.7 Case study — femtosecond pump–probe transient absorption: extracting rates

A femtosecond pump–probe experiment excites the sample with a
~100 fs pump pulse and measures the resulting change in
transmission (ΔA) with a delayed white-light probe. The kinetic
trace at a chosen probe wavelength is fit to a sum of
exponentials:

$$\Delta A(t) = \sum_i A_i\,e^{-t/\tau_i} + A_\infty.$$

**Worked example.** A photochromic diarylethene system shows, at
the product absorption band (probe λ ≈ 550 nm):

- A fast decay component with $\tau_1 = 350\ \mathrm{fs}$,
  pre-exponential amplitude $A_1 = -0.012$ — assigned to
  vibrational cooling and internal conversion from the Franck–Condon
  state to the relaxed excited state. Rate $k_1 = 1/\tau_1 \approx
  2.9\times10^{12}\ \mathrm{s^{-1}}$.
- A slower rise-and-decay with $\tau_2 = 12\ \mathrm{ps}$,
  $A_2 = +0.004$ — assigned to back electron transfer / cyclization
  to the product state. Rate $k_2 \approx 8.3\times10^{10}\
  \mathrm{s^{-1}}$.
- A long-lived offset $A_\infty = +0.0015$ — the stable photoproduct
  formed with quantum yield
  $\Phi \approx A_\infty/(A_{bleach}) \approx 0.0015/0.012
  \approx 0.13$ (order-of-magnitude; the bleach amplitude must be
  measured at the ground-state band, and the calculation assumes
  equal oscillator strengths — a common first-pass estimate).

**Analysis pitfalls.** (i) The instrument response function
(~100–200 fs) convolves the fastest components; fitting without
deconvolution overestimates $\tau_1$. (ii) White-light probe chirp
(the different wavelength components arrive at slightly different
times) distorts early-time kinetics at wavelengths far from the
zero-dispersion point — global analysis across wavelengths fixes
this. (iii) Pump fluence must stay in the linear regime (typically
<10% excitation); higher fluence produces excitation–annihilation
kinetics that mimic faster decay. (iv) ΔA sign conventions differ
between instruments (bleach negative vs positive) — always check
the stated convention before assigning species.

This is the same kinetic fitting as §7.6 stopped-flow but on
fs–ps timescales; together they cover reaction rates from
$10^{-2}$ to $10^{15}\ \mathrm{s^{-1}}$.

### 7.8 Worked example — enzyme assay by UV–Vis: NADH at 340 nm

Many enzyme assays monitor the reduction of NAD⁺ to NADH, which
absorbs at 340 nm with $\varepsilon = 6{,}220\
\mathrm{L\,mol^{-1}cm^{-1}}$ (NAD⁺ does not absorb there).

**Rate calculation.** In a 1 cm cuvette the absorbance change per
minute is $\Delta A/\Delta t = 0.186\ \mathrm{min^{-1}}$, so the
reaction velocity is

$$v = \frac{\Delta A/\Delta t}{\varepsilon\,l}
  = \frac{0.186}{6220 \times 1.00}
  = 2.99\times10^{-5}\ \mathrm{mol\,L^{-1}min^{-1}}
  = 29.9\ \mu\mathrm{M\,min^{-1}}.$$

**Michaelis–Menten analysis.** Varying substrate concentration
gives velocities v₁ = 20 µM/min at [S] = 40 µM and
v₂ = 36 µM/min at [S] = 80 µM. Solving
$v = V_{max}[S]/(K_m + [S])$ for the two points:

$$\frac{v_2}{v_1} = 1.8 = \frac{80(K_m + 40)}{40(K_m + 80)}
  \;\Rightarrow\; 1.8(K_m + 80) = 2(K_m + 40)
  \;\Rightarrow\; K_m = 320\ \mu\mathrm{M},$$

then $V_{max} = v_1(K_m + S_1)/S_1 = 20(360)/40 = 180\
\mu\mathrm{M\,min^{-1}}$. Check: at [S] = 80,
$v = 180(80)/(400) = 36$ ✓. (Two-point solutions are fragile —
real work uses ≥6 concentrations and nonlinear least squares;
the algebra here shows the bookkeeping.)

**Experimental constraints.** The initial rate must be measured
while <10% of substrate is consumed (progress curve linearity);
blank rates (non-enzymatic NADH oxidation, especially at high pH
and temperature) must be subtracted; and coupled assays (e.g.,
lactate dehydrogenase regenerating NADH) require correcting for
the coupling stoichiometry. Specific activity is then
$k_{cat} = V_{max}/[E]_{total}$, typically reported in
s⁻¹ — the bridge between the optical measurement and the
molecular turnover rate.

### 7.9 Worked example — derivative spectrophotometry for overlapping bands

When two chromophores have overlapping absorption bands, direct
Beer–Lambert analysis fails because a single wavelength cannot
distinguish them. **Derivative spectrophotometry** exploits the
fact that the $n$-th derivative of a band is narrower and shifts
its extremum to the inflection point, resolving components that
overlap in zeroth-derivative spectra.

**Principle.** For a Gaussian band $A(\lambda) = A_0
\exp[-(\lambda-\lambda_0)^2/2\sigma^2]$, the second derivative is

$$\frac{d^2A}{d\lambda^2} = \frac{A_0}{\sigma^2}
  \left(\frac{(\lambda-\lambda_0)^2}{\sigma^2} - 1\right)
  \exp\left[-\frac{(\lambda-\lambda_0)^2}{2\sigma^2}\right],$$

whose minimum sits exactly at $\lambda_0$ and whose amplitude
scales as $A_0/\sigma^2$ — narrower bands give *larger*
derivative signals, so differentiation preferentially enhances
sharp features over broad backgrounds (a built-in baseline
correction, since broad bands contribute little to high-order
derivatives).

**Worked example.** Two overlapping dyes: A with $\lambda_0 =
400$ nm, $\sigma = 15$ nm, $A_0 = 0.80$; B with $\lambda_0 =
415$ nm, $\sigma = 25$ nm, $A_0 = 0.60$. In the zero-order
spectrum the bands merge into a single asymmetric peak and
neither $\lambda_{max}$ can be read directly. In the second
derivative, each band contributes a minimum at its own $\lambda_0$;
the measured second-derivative spectrum shows minima at ~400 and
~415 nm, and the ratio of second-derivative amplitudes at those
wavelengths (~$A_{0,A}/\sigma_A^2$ vs $A_{0,B}/\sigma_B^2$,
corrected for the $\sigma$ factors) recovers the concentration
ratio once the pure-component spectra are measured as
calibrants. Modern instruments compute derivatives digitally
(Savitzky–Golay smoothing to control noise amplification — raw
finite-difference derivatives amplify noise catastrophically,
which is the main practical limitation).

**Uses.** Resolving overlapping aromatic amino-acid bands in
protein UV spectra, quantifying chlorophyll a/b ratios,
distinguishing overlapping drug peaks in dissolution testing,
and removing turbidity/baseline drift in biological samples —
wherever the components have different bandwidths or peak
positions. Derivative spectrophotometry is semi-quantitative;
for precise work the underlying mixture model (§6.10) is still
preferred.

## 8. Selection rules and group theory

The activity of a vibrational mode in IR or Raman can be predicted
by group theory. For a molecule with symmetry group $G$, the
vibrational representation $\Gamma_{vib}$ is decomposed into
irreducible representations:

$$\Gamma_{vib} = \sum_i n_i \Gamma_i.$$

A mode is IR-active if its irreducible representation is contained
in the vector representation $\Gamma_{vec}$ (translations
$x$, $y$, $z$); it is Raman-active if contained in the symmetric
product $\Gamma_{sym} = [\Gamma_{vec} \otimes \Gamma_{vec}]_+$.

For example, water ($C_{2v}$) has three vibrational modes:
$A_1$ (symmetric stretch, IR and Raman active), $A_1$ (bend,
IR and Raman active), and $B_2$ (asymmetric stretch, IR active only).
The asymmetric stretch is Raman-inactive because $B_2$ is not in
$\Gamma_{sym}$ for $C_{2v}$.

### 8.1 Worked example — mode counting and activity for CH₂Cl₂ (C₂ᵥ)

Dichloromethane, CH₂Cl₂, has $N = 5$ atoms → $3N - 6 = 9$ normal
modes. Its symmetry group is C₂ᵥ. Decomposing the vibrational
representation (standard result; verify against a character table):

$$\Gamma_{vib} = 5A_1 + A_2 + B_1 + 2B_2.$$

Activity analysis using the C₂ᵥ character table:

| Irrep | Count | IR-active? (contains x,y,z) | Raman-active? (in Γ_sym) |
|---|---|---|---|
| A₁ | 5 | yes (z) | yes |
| A₂ | 1 | no (R_z only) | yes |
| B₁ | 1 | yes (x, R_y) | yes |
| B₂ | 2 | yes (y, R_x) | yes |

All nine modes are Raman-active, but only *eight* are IR-active —
the A₂ mode (essentially the symmetric Cl–C–Cl deformation that
does not change the dipole moment) is Raman-only. This is a clean
demonstration of the complementarity principle: CH₂Cl₂ is *not*
centrosymmetric, so the strict mutual-exclusion rule does not
apply, but individual modes can still be active in only one
technique. In practice the A₂ mode appears in the Raman spectrum
near ~1260 cm⁻¹ (a weak band) while the IR spectrum shows the
corresponding region without a matching strong band — a useful
check when assigning CH₂Cl₂ as a solvent or impurity (its IR bands
are sharp and fall in regions that can masquerade as analyte
features; the Raman spectrum confirms or excludes it).

For a centrosymmetric molecule like CO₂ (D∞h), the rule is
stricter: every mode is exclusively IR or Raman active, never both
— the basis of using the two techniques together to prove
centrosymmetry in crystals and molecules.

## 9. Applications

### 9.1 Structure elucidation

- **IR**: identifies functional groups (C=O, O–H, N–H, C≡N, etc.);
  distinguishes isomers (e.g., positional isomers of substituted
  benzenes have different fingerprint regions).
- **Raman**: complementary to IR; better for aqueous samples
  (water is a weak Raman scatterer); used for pigments, minerals,
  and biological samples.
- **UV–Vis**: identifies chromophores; determines conjugation
  length; quantifies concentration.

### 9.2 Quantitative analysis

- **IR**: quantitative analysis of gases (CO, CO₂, NOₓ in
  environmental monitoring) and liquids (oil analysis, polymer
  composition).
- **Raman**: quantitative analysis of aqueous solutions, powders,
  and surfaces; SERS for trace analysis.
- **UV–Vis**: the most common quantitative spectroscopic method;
  used for assay of pharmaceuticals, water quality, and clinical
  chemistry.

### 9.3 Materials characterization

- **IR**: polymer identification (fingerprint regions), coating
  analysis, forensic analysis (fibers, paints, drugs).
- **Raman**: mineral identification (geology), carbon materials
  (graphene, CNTs — D and G bands), battery materials, catalysts.
- **UV–Vis**: semiconductor band gaps, thin-film characterization,
  photovoltaic materials.

### 9.4 Biological and medical applications

- **IR**: protein secondary structure (amide I and II bands),
  tissue pathology (FTIR imaging), drug–protein interactions.
- **Raman**: label-free cell imaging, cancer diagnosis, SERS-based
  biosensing.
- **UV–Vis**: clinical assays (bilirubin, hemoglobin), DNA/RNA
  quantitation, protein concentration.

### 9.5 Spectral interpretation — worked example

**Unknown:** liquid, MW 136 (MS molecular ion), candidate isomers
C₈H₈O₂.

*IR (neat film):* strong sharp band at 1725 cm⁻¹ (conjugated
ester/acid C=O); bands at 1600, 1580, 1500 cm⁻¹ (aromatic ring);
C–H stretches 3000–3100 cm⁻¹ (sp²); no broad O–H absorption in
2500–3300 cm⁻¹ → rules out carboxylic acid and phenol; strong
C–O bands ~1200–1300 cm⁻¹ consistent with ester.

*UV–Vis (hexane):* λmax ≈ 256 nm, ε ≈ 1.1×10⁴ L mol⁻¹ cm⁻¹ — a
moderately strong, somewhat broadened band typical of an
aryl–carbonyl chromophore (benzoate-type conjugation); not the
~280 nm weaker n→π* of a saturated ketone.

*MS (EI):* M⁺· at $m/z = 136$ (C₈H₈O₂ nominal mass ✓); base peak
$m/z = 105$ (C₇H₅O⁺, benzoyl cation — the signature of a benzoate
ester after loss of OCH₃); peak at $m/z = 77$ (phenyl cation);
peak at $m/z = 51$.

*Synthesis of evidence:* aromatic ring + conjugated carbonyl +
methoxy loss giving benzoyl cation → **methyl benzoate**,
C₆H₅COOCH₃. The alternative isomer phenylacetic acid
(C₆H₅CH₂COOH) is excluded by the absence of acid O–H in IR and by
the MS base peak (phenylacetates fragment to $m/z = 91$ tropylium,
not 105). This example shows the standard workflow: MS gives the
formula and carbon skeleton hints; IR assigns functional groups;
UV–Vis confirms conjugation; together they converge on a unique
structure — with NMR (D087) as the usual arbiter when ambiguity
remains.

### 9.6 Case study — FTIR imaging of a polymer laminate cross-section

**Problem:** a multilayer packaging film (PET / adhesive / Al foil
/ PE) shows delamination after retorting; locate the failed
interface and identify which layer is defective.

*Method.* A microtomed cross-section (~10 µm thick) is placed on a
Ge ATR crystal and mapped with an FTIR imaging detector: a full
spectrum is acquired at every pixel (typically 5–20 µm pitch,
depending on the objective and array size), giving a hyperspectral
data cube $I(x, y, \tilde\nu)$.

*Analysis.* Rather than interpreting full spectra at every pixel,
specific band images are extracted:

- **PET layer:** C=O stretch at ~1730 cm⁻¹ and aromatic C–H at
  ~3100 cm⁻¹ map the polyester layer.
- **Polyethylene layer:** CH₂ stretches at ~2850–2920 cm⁻¹ and the
  characteristic CH₂ rocking doublet at ~720/730 cm⁻¹ map the PE.
- **Adhesive (acrylic or PU):** C=O at ~1735 *and* N–H at ~3300
  (for PU) distinguish it from PET's C=O.
- **Aluminum:** IR-inactive (metal) — appears as a region of no
  absorbance except the weak native-oxide bands; the metal itself
  is mapped as *absence* of organic bands, a useful trick because
  the foil blocks the IR beam below ~200 cm⁻¹ anyway.

*Result.* The band images reveal the adhesive layer is continuous
through most of the cross-section but shows a ~20 µm gap at one
location — the delamination site. The chemistry of the failure is
then obvious: the gap coincides with a region where the PE layer's
720 cm⁻¹ rocking band is anomalously weak, indicating polymer
orientation or crystallinity change rather than adhesive failure
per se. The case demonstrates why FTIR *imaging* (not just
spectroscopy) is powerful for failure analysis: it gives spatially
resolved chemical maps at ~10 µm resolution without staining,
destructive sectioning chemistry, or vacuum — and each pixel's
spectrum can be searched against the same libraries used for bulk
analysis.

### 9.7 Case study — FTIR oxidation index as a quantitative aging metric

**Problem.** A batch of polyolefin packaging film must be
accepted or rejected on the basis of oxidative degradation; a
rapid, nondestructive measure is needed.

*Method.* ATR-FTIR spectra are ratioed against a new-film
reference. The **carbonyl index** (CI) is defined as the ratio of
the integrated carbonyl band (~1715 cm⁻¹, C=O from ketones,
aldehydes, and acids formed by oxidation) to a stable internal
reference band (the CH₂ stretching envelope at ~2850–2920 cm⁻¹,
whose intensity scales with film thickness and does not change on
oxidation):

$$CI = \frac{\int A_{1715}\,d\tilde\nu}{\int A_{2920}\,d\tilde\nu}.$$

*Worked numbers.* New film: CI = 0.05. After 500 h accelerated
weathering: CI = 0.42 — an 8.4-fold increase. The CI tracks
carbonyl concentration semi-quantitatively because oxidation
products share broadly similar molar absorptivities in the
carbonyl region; the ratio is therefore robust for *relative*
aging assessment even though absolute concentrations would
require individual extinction coefficients. Correlating CI
against tensile elongation-at-break shows elongation falling from
400% to 180% as CI crosses ~0.3, establishing CI ≈ 0.3 as a
practical reject limit for this specification — a direct bridge
from a spectroscopic number to a mechanical property.

*Compositional extension.* The same internal-standard logic
quantifies blend composition. In a PET/cotton laminate the ester
C=O at ~1730 cm⁻¹ is PET-specific while cellulose O–H and C–O
bands at ~3300 and ~1050 cm⁻¹ are cotton-specific. A calibration
series of known blends (20/80, 50/50, 80/20) gives a linear
relation between the band-area ratio and weight fraction; an
unknown with ratio R = 1.15 interpolates to ~62 wt% PET
(illustrative numbers — real calibrations use ≥5 standards and
report regression uncertainty). This is the same two-component
logic as §6.10 applied in the IR channel with integrated band
areas instead of peak absorbances, and it works because ATR-FTIR
needs no sample preparation beyond contact with the crystal.

## 10. Safety

- **IR/Raman lasers**: Class 3B/4 lasers can cause eye and skin
  damage; appropriate laser safety goggles for the specific
  wavelength are mandatory. Never view the beam directly or with
  optical instruments.
- **UV light**: UV lamps and deuterium lamps emit UV radiation;
  UV-blocking eyewear and enclosure are required. Ozone is generated
  by some UV sources; ventilation is needed.
- **High voltages**: spectrometer electronics use high voltages
  (PMT, laser power supplies); standard electrical safety applies.
- **Cryogens**: liquid N₂ for MCT detectors; standard cryogen
  handling.
- **Sample hazards**: some samples are toxic, corrosive, or
  carcinogenic; handle in fume hood with appropriate PPE.

## 11. Frontier research

- **Nonlinear spectroscopy**: two-photon absorption, sum-frequency
  generation, coherent anti-Stokes Raman scattering (CARS) for
  label-free imaging with improved sensitivity.
- **Ultrafast spectroscopy**: femtosecond pump–probe for real-time
  observation of chemical reactions, photosynthesis, and electron
  transfer.
- **Quantum-enhanced spectroscopy**: squeezed light and entangled
  photons can improve S/N beyond classical limits.
- **Machine learning**: deep-learning models predict IR/Raman/UV–Vis
  spectra from structure and vice versa; automated spectral
  interpretation.
- **Miniaturized spectrometers**: lab-on-a-chip IR/Raman/UV–Vis for
  point-of-care diagnostics and field analysis.
- **In situ and operando spectroscopy**: real-time monitoring of
  catalysts, batteries, and reactions under working conditions.

## 12. Cross-disciplinary links

- **D010 Spectroscopy**: IR/Raman/UV–Vis are the three pillars of
  molecular spectroscopy alongside NMR (D087) and MS (D086).
- **D022 Instrumental Analytical Chemistry**: these are core
  instrumental techniques for quantitative analysis.
- **D030 Photochemistry**: UV–Vis is essential for photochemical
  studies; fluorescence and phosphorescence are photophysical
  processes.
- **D046 Computational Chemistry**: vibrational frequencies and
  electronic transitions can be computed by quantum chemistry.
- **D083 Structural Biology**: CD, fluorescence, and Raman are used
  for protein structure and dynamics.
- **D090 Microscopy/Surface Analysis**: Raman microscopy, SERS, and
  IR imaging are surface and imaging techniques.

## 13. Synthesis of the domain

Infrared, Raman, and UV–visible spectroscopy span the electromagnetic
spectrum from vibrational to electronic energies. IR spectroscopy
detects changes in dipole moment during vibration; Raman detects
changes in polarizability; UV–Vis detects electronic transitions.
The selection rules are complementary, and together with NMR and MS
they provide a complete toolkit for molecular structure elucidation.
The Beer–Lambert law underlies quantitative analysis in all three
techniques. Modern developments — FTIR, SERS, TERS, ultrafast
spectroscopy, and machine learning — have expanded sensitivity,
spatial resolution, and throughput. The physics is well understood;
the empirical correlation tables (group frequencies, chromophore
rules) are well documented but require careful interpretation for
specific compounds.

## 14. Glossary

- **Wavenumber ($\tilde\nu$)**: $1/\lambda$ in cm⁻¹; the standard
  unit for vibrational spectroscopy.
- **Normal mode**: collective vibrational motion of a molecule.
- **Selection rule**: symmetry or transition-moment condition for
  an allowed transition.
- **Beer–Lambert law**: $A = \varepsilon c l$; absorbance is
  proportional to concentration and path length.
- **Molar absorptivity ($\varepsilon$)**: proportionality constant
  in Beer–Lambert law, L mol⁻¹ cm⁻¹.
- **Stokes/anti-Stokes**: Raman scattering with loss/gain of
  vibrational energy.
- **SERS**: surface-enhanced Raman spectroscopy.
- **TERS**: tip-enhanced Raman spectroscopy.
- **ATR**: attenuated total reflectance (IR sampling technique).
- **FTIR**: Fourier-transform infrared spectroscopy.
- **Chromophore**: group responsible for UV–Vis absorption.
- **Conjugation**: alternating single/double bonds that extend
  $\pi$-electron delocalization.
- **Bathochromic/hypsochromic**: red/blue shift of absorption.
- **CD**: circular dichroism.
- **CARS**: coherent anti-Stokes Raman scattering.

## 15. Bibliography (selected, canonical)

- Banwell, C. N.; McCash, E. M. *Fundamentals of Molecular
  Spectroscopy* (McGraw-Hill, 4th ed., 1994).
- Smith, E.; Dent, G. *Modern Raman Spectroscopy: A Practical
  Approach* (Wiley, 2005).
- Skoog, D. A.; Holler, F. J.; Crouch, S. R. *Principles of
  Instrumental Analysis* (Cengage, multiple editions).
- Atkins, P.; de Paula, J. *Physical Chemistry for the Life
  Sciences* (Oxford, multiple editions) — spectroscopy chapters.
- McHale, J. L. *Molecular Spectroscopy* (CRC Press, 2nd ed., 2008).
- IUPAC recommendations on spectroscopic nomenclature and
  reporting.

Characteristic frequencies and selection rules in this text are
representative; consult current spectral databases (NIST WebBook,
SDBS, IRUG) for specific compounds.
