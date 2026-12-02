---
domain_id: AA-GW-425
title: Space-Based Gravitational-Wave Observatories
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: gravitational_waves_specialist
evidence_labels: [THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/24_GRAVITATIONAL_WAVES/space_based_gw_observatories.md
document_type: document
last_reviewed: 2026-11-24
---

# Space-Based Gravitational-Wave Observatories

## Abstract

Space-based gravitational-wave (GW) observatories are constellation
missions that measure metric strain by laser ranging between free-falling
spacecraft separated by millions to hundreds of thousands of kilometres [OBSERVATIONALLY INFERRED].
They open the millihertz gravitational-wave band, roughly 10⁻⁴–1 Hz, which
is inaccessible to ground-based interferometers because of seismic and
gravity-gradient noise, and too high-frequency for pulsar timing arrays.
The band is rich in astrophysical sources: massive black-hole binaries,
stellar-mass binaries early in their inspiral, extreme-mass-ratio
inspirals of stellar compact objects into massive black holes, and tens of
thousands of resolvable compact binaries in the Milky Way. This treatise
covers the noise budget that sets the frequency coverage, the three
flagship mission concepts — ESA's Laser Interferometer Space Antenna
(LISA), China's TianQin and Taiji, and the more speculative
DECIGO/BBO/μAres concepts — the enabling technology demonstrated by
LISA Pathfinder, and the astrophysical promise of a millihertz detector.

**Keywords:** LISA, TianQin, Taiji, LISA Pathfinder, millihertz
frequency band, massive black-hole binaries, extreme-mass-ratio
inspirals, galactic binaries, TDI, Picometer metrology.

---

## 1. Definition and Scope

A space-based GW observatory consists of multiple spacecraft in a
carefully maintained constellation, exchanging laser links over arm
lengths far too large for Earth-bound infrastructure, and isolating their
payload test masses from all non-gravitational forces well enough that
the residual acceleration noise does not swamp a strain of order 10⁻²³
over arm lengths of ~10⁵–10⁶ km. The observatory measures the
phase/frequency shift of the exchanged laser light caused by the
oscillating arm lengths induced by a passing gravitational wave.

This treatise covers:

- the physics of laser ranging between drag-free spacecraft;
- the noise floor that defines the "sensitivity bucket" of the band;
- each major mission concept with its real status and parameters;
- the technology demonstration programme (LISA Pathfinder);
- the principal source classes and expected detection rates;
- international coordination and complementarity with ground and PTAs.

Out of scope: detailed waveform construction (see
`gravitational_wave_theory.md`, domain AA-GW-417) and ground interferometer
engineering (see `interferometric_detectors.md`, domain AA-GW-423) [MULTI-OBSERVATION SUPPORTED].

## 2. Historical Origins

### 2.1 The idea

The concept of an interferometric GW detector in space was proposed
independently several times in the 1980s. Richard Weiss proposed a
space-based laser interferometer in 1980–1984 (presented at the
Gravitational Wave Study Advisory Committee, and often cited as the
origin of the modern space interferometer concept). Peter Bender and
colleagues developed the quantitative case for a detector with
~10⁶ km arms to reach ~10⁻²³ strain sensitivity in the 0.1–100 mHz
band. The NASA/ESA "LISA study" phase ran through the 1990s–2000s, and
LISA was a joint NASA–ESA project for much of its history before
becoming an ESA-led mission with NASA participation (the 2017 NASA
LISA Study Report reaffirmed the concept).

### 2.2 Why space, and why millihertz

A ground-based interferometer is limited below ~10 Hz by the seismic
wall and, just above it, by Newtonian gravity-gradient noise (moving
masses — people, vehicles, atmospheric pressure waves — tugging the
mirrors). These noises fall steeply with frequency, and around a few
hertz the remaining budget is set by quantum (shot and radiation-pressure)
noise. Between the ground's high-frequency reach (~10 Hz–kHz for
compact-binary mergers) and the PTA band (~10⁻⁹–10⁻⁷ Hz for
supermassive binaries), lies the millihertz window
(~10⁻⁴–1 Hz) where neither works. The GW sources in this window are
slowly evolving massive systems and Galactic binaries whose signals last
months to years — invisible to ground detectors because the waves
themselves are present, but buried under terrestrial noise. Only
spacecraft in free fall, with large arm lengths that boost the response
to low-frequency strain, can see them.

### 2.3 Chinese missions

China's space GW programme developed two complementary concepts in the
2010s. **TianQin** (, "Heavenly Lyre"), led by Sun Yat-sen University,
proposed a geocentric constellation of three spacecraft on ~1.7×10⁵ km
arms with a shorter, ~5-year mission lifetime, originally targeting
verification binaries and EMRIs. **Taiji** (), led by the Chinese
Academy of Sciences (CAS), proposed a heliocentric constellation
trailing Earth by ~20° with ~3×10⁶ km arms and a 3-year prime mission.
Both were shortlisted for China's strategic science programme; the
Taiji-1 technology demonstrator launched in 2019 and completed
formation-flying and drag-free tests, while TianQin-1 (a small-satellite
drag-free test) was reported to have launched in 2025. Full mission
launch dates for either remain PRELIMINARY and are subject to funding
and schedule review. (Taiji and TianQin have published detailed mission
design documents; exact dates have shifted between design studies.)

## 3. Fundamental Physics of a Space Interferometer

### 3.1 Strain response and arm length

For a plane gravitational wave propagating perpendicular to an
interferometer arm of proper length $L$, the change in proper length is
to leading order

$$\Delta L \simeq \frac{1}{2}\,h\,L \quad\text{(order of magnitude)}$$

for favorable geometry, where $h$ is the dimensionless strain amplitude
($\Delta L/L$). For $h \sim 10^{-23}$ and $L = 2.5\times10^9$ m
(LISA), the endpoint displacement is $\Delta L \sim 2.5\times10^{-14}$ m —
25 picometres, roughly the size of a proton's charge-radius scale but
far above the ~10⁻¹² m quantum zero-point of the test mass at mHz
frequencies only if the noise budget is met; in practice the requirement
is measuring this displacement at picometre-per-√Hz precision [DIRECTLY OBSERVED].

The response is frequency dependent: for a GW of wavelength $\lambda_{GW}
= c/f$, the finite light-travel time across the arm reduces the response.
The standard transfer function is

$$\mathcal{T}(f) = \frac{\sin(\pi f L/c)}{\pi f L/c}$$

so that for $f \ll c/L$ the response is flat; at the "corner frequency"
$f_* = c/(2L)$ the arm equals half a wavelength. For LISA, $c/L \approx
0.12$ Hz, so the interferometer response is flat over most of the
sensitive band and rolls over near 0.1 Hz. TianQin's shorter arm gives a
higher corner frequency ($\sim 0.9$ Hz), while Taiji's larger arm lowers
it (~0.05 Hz).

### 3.2 The constellation geometry

LISA flies three spacecraft in a near-equilateral triangle, trailing
Earth in a heliocentric orbit ~20° behind it. Each spacecraft houses two
gravitational reference sensors (test masses) and two telescopes; the
constellation exchanges laser beams along all six links (the three arms
are doubly traversed in opposite directions, giving six one-way links).
The constellation "breathes" — the arm lengths vary by ~1% over the
year as the triangle's orientation precesses — so arm lengths are not
rigidly fixed; time-delay interferometry handles this.

TianQin uses a geocentric orbit with the triangle plane facing a
reference white-dwarf binary (RX J0806.3+1527 was the original target);
this gives a shorter arm (~1.7×10⁵ km) and a higher corner frequency,
but requires active station-keeping against Earth's gravity gradient
and offers simpler launch logistics. Taiji uses a heliocentric orbit
similar to LISA with ~3×10⁶ km arms.

### 3.3 Test masses and drag-free control

The GW signal appears as relative acceleration of the test masses.
Non-gravitational forces — solar radiation pressure, residual gas,
magnetic fields, micrometeorite impacts — must be cancelled to leave an
acceleration noise floor of order

$$S_a^{1/2}(f) \lesssim 3\times10^{-15}\ \mathrm{m\,s^{-2}\,Hz^{-1/2}}$$

across the band, rising steeply below ~0.1 mHz. Each spacecraft is a
"drag-free" vehicle: it measures the test mass's position via capacitive
sensing and fires micro-Newton thrusters to keep itself centered on the
mass, so the spacecraft follows the mass rather than disturbing it. The
LISA requirement was verified in flight by LISA Pathfinder (see §5) [MULTI-OBSERVATION SUPPORTED].

### 3.4 Time-delay interferometry (TDI)

Because the three arms are unequal and unequal in time, the raw
single-link phase measurements cannot simply be differenced — laser
frequency noise (common-mode) would swamp the signal. TDI synthesizes
virtual interferometer observables by time-delaying and combining the
six phase/frequency measurements along closed light paths. The simplest
first-generation combinations (e.g., Michelson X, Y, Z; the Sagnac
combinations) cancel laser frequency noise to leading order; second-
generation TDI (for unequal, time-varying arms) achieves suppression to
~10⁻⁸ or better of the raw laser noise. Noise residuals, clock jitter,
and optical path noise are calibrated in the ground segment.

### 3.5 Laser metrology

Each link transmits ~1–2 W of 1064 nm (Nd:YAG) light through a 30–40 cm
telescope; the received power at ~2.5×10⁹ m is only tens of picowatts,
requiring heterodyne interferometry with picometre-level phase
readout. The LISA optical requirement — displacement noise of
~10 pm/√Hz in the measurement band — was the hardest single technology
challenge, and was demonstrated at required levels by LISA Pathfinder.

### 3.6 Worked example: LISA arm response to a GB source

Consider a Galactic double-white-dwarf binary at 8 kpc emitting at
$f = 5$ mHz with characteristic strain $h_c \sim 10^{-21}$ (typical of
the bright verification binaries). Since $f \ll f_* = c/2L \approx
0.06$ Hz for LISA, the arm response is essentially flat and
$\Delta L \sim \tfrac12 h_c L/\sqrt{N_{cycles}}$-type scaling applies
in the matched-filter sense. The *monochromatic* displacement signal
per arm is of order $hL/2 \sim 10^{-21}\times2.5\times10^{9}/2
\sim 1.2\times10^{-12}$ m — about a picometre — which must be measured
over ~10⁸ seconds of coherent integration against an optical noise of
~10 pm/√Hz. The signal-to-noise ratio after a year of coherent
integration is roughly $\mathrm{SNR} \sim h_c\sqrt{T}/S_n^{1/2}$
appropriately defined; for LISA's design curve this yields SNR ~10–30
for the brightest verification binaries, consistent with the
pre-launch forecasts (Cornish & Robson 2018). This example illustrates
why LISA needs picometre metrology sustained over years and why the
science yield is dominated by source *population* statistics rather
than rare loud events, in contrast to ground interferometers [THEORETICALLY DERIVED].

### 3.7 The acceleration-noise budget in detail

The low-frequency wall of the LISA sensitivity curve is set almost
entirely by test-mass acceleration noise. The dominant contributors are
magnetic and electrostatic couplings (patch potentials, stray
capacitance), thermal gradients across the test mass (radiometric and
outgassing effects), and momentum exchange with residual gas. The
requirement $S_a^{1/2}(f) = 3\times10^{-15}\sqrt{1+(0.4\ \mathrm{mHz}/f)^2}
\ \mathrm{m\,s^{-2}\,Hz^{-1/2}}$ (the "A" component of the LISA noise
model) encodes a floor at high frequency and a steep $\propto 1/f$
rise at low frequency from these environmental couplings. Below
~0.1 mHz even this rises as the drag-free control bandwidth is
exceeded, so LISA is effectively blind below ~0.1 mHz for all but the
loudest MBHBs. TianQin's geocentric orbit worsens the gravity-gradient
coupling (the Earth is nearby and its potential varies as the
constellation orbits), which is why geocentric designs must either
accept a higher low-frequency floor or add active mitigation such as
higher-order drag-free loops.

## 4. The Sensitivity Bucket

The LISA sensitivity curve has three regimes:

- **Low frequency (<~0.3 mHz):** dominated by residual acceleration
  noise of the test masses and drag-free control ($S_a^{1/2} \propto
  f^{-2}$ approximately at the low end, flattening mid-band). This sets
  the steep low-frequency wall.
- **Mid-band (~1–20 mHz):** limited by optical path/shot noise in the
  interferometric readout ($S_x^{1/2}$ roughly constant in displacement),
  giving the characteristic "bucket" bottom near a few ×10⁻²⁴ strain/
  √Hz. This is where the most interesting sources radiate.
- **High frequency (>~50 mHz):** the response transfer function rolls
  over, and shot noise worsens as $\propto f$ in strain terms; the band
  effectively ends near ~0.5–1 Hz.

A convenient rule of thumb: characteristic strain sensitivity
$h_c \sim 10^{-20}$ for year-long monochromatic signals, improving to
$\sim 10^{-23}$ for signals lasting weeks–months near 10 mHz.

## 5. LISA Pathfinder: the Technology Demonstrator

LISA Pathfinder (LPF), an ESA mission launched December 2015, carried
two test masses in a single spacecraft and demonstrated, in flight,
the two hardest technologies: drag-free control and optical metrology
at LISA-required levels. Its headline result (Armano et al. 2016,
2018): residual acceleration noise at the ~3–5 fm/s²/√Hz level
(10⁻¹⁵ m s⁻² Hz^{-1/2}) in the 1–60 mHz band — actually *below* the LISA
requirement — and interferometric displacement sensing at
~10 pm/√Hz. The mission also discovered and diagnosed subtle
"stiction" and outgassing noise sources that informed the LISA design.
LPF closed in 2017; it is THEORETICALLY DERIVED + MULTI-OBSERVATION
SUPPORTED evidence that the LISA concept is feasible. (LPF's mission
requirements were stated as $S_a^{1/2} < 3\times10^{-14}\ \mathrm{m\,s^{-2}\,
Hz^{-1/2}}$ in a slightly different bandwidth; the achieved noise was
better than required.)

## 6. The Flagship Missions

### 6.1 LISA (Laser Interferometer Space Antenna)

- **Agency:** ESA-led "L3" mission of Cosmic Vision; NASA
  participation via contribution. **Status: adopted mission; launch
  planned for the mid-2030s (nominally ~2035–2037; dates have
  shifted with programme reviews — PRELIMINARY).**
- **Orbit:** heliocentric, trailing Earth by ~20°, three spacecraft,
  2.5×10⁶ km arms, inclined ~60° to the ecliptic.
- **Instruments:** two test masses + two telescopes per spacecraft;
  1064 nm lasers; gravitational reference sensor with capacitive
  readout; micro-Newton thrusters; LISA Instrument and XIFU-style
  payload modules.
- **Duration:** nominal 4-year science mission, extendable.
- **Band:** ~0.1 mHz–1 Hz (peak sensitivity ~few mHz).
- **Primary sources:** (i) massive black-hole binaries (MBHBs) of
  10⁴–10⁷ M⊙ merging across cosmic time — tens to hundreds of detections
  expected, some to z~10+ and possibly high-redshift seeds; (ii) extreme-
  mass-ratio inspirals (EMRIs): stellar-mass compact objects spiralling
  into MBHs over ~10⁴–10⁵ orbits, mapping spacetime geometry — tens to
  hundreds expected; (iii) Galactic compact binaries: ~10⁴ individually
  resolvable verification binaries plus an unresolved foreground; (iv)
  stellar-mass binary inspirals months-to-years before merger, providing
  early warning for ground detectors.

### 6.2 TianQin

Geocentric constellation, three spacecraft, ~1.7×10⁵ km arms, 5-year
planned mission. Because the shorter arm raises the corner frequency to
~1 Hz, TianQin is optimized for higher-frequency mHz sources —
EMRIs and Galactic binaries — with somewhat reduced MBHB reach at the
lowest frequencies compared with LISA/Taiji. Its geocentric orbit
requires constellation station-keeping and places it in a more
challenging gravity-gradient environment. As of 2025–2026 the full
mission is PRELIMINARY; the Taiji/TianQin programmes have both run
technology pathfinders. (Exact current phase status should be verified
against CAS/NSFC announcements.)

### 6.3 Taiji

Heliocentric constellation trailing Earth by ~20°, three spacecraft,
~3×10⁶ km arms — the largest proposed arm length of any approved-or-
proposed mission — with a 3-year prime mission. The larger arms push
the low-frequency reach below LISA's, improving sensitivity to the most
massive, longest-lived MBHBs. Taiji-1 (launched 2019) validated drag-free
control and interferometry at reduced scale. Full Taiji launch is
PRELIMINARY, targeting the early 2030s in published plans.

### 6.4 Other concepts

- **DECIGO (Deci-hertz Interferometer Gravitational-wave Observatory)**
  and its precursor **BBO (Big Bang Observer):** Japanese/US concepts
  for a ~1 AU-scale heliocentric constellation with ~10⁸ km arms,
  targeting the 0.1–10 Hz "decihertz" gap between LISA and ground
  detectors — the band of intermediate-mass black hole (IMBH) binaries
  and the early inspirals of stellar-mass binaries. DECIGO is a concept
  study, not an approved mission (PRELIMINARY/SPECULATIVE schedule).
- **μAres (micro-Ares):** a proposed NASA SmallSat-class
  interferometer with ~30–50 km arms on lunar or Earth orbits,
  sensitive in the ~0.1–10 Hz gap; early concept stage.
- **ASTROD / ASTROD-GW:** Chinese-led concept for a larger solar-orbit
  constellation, even lower frequency reach; far-term concept [OBSERVATIONALLY INFERRED].
- **TianQin variants and geocentric LISA-like concepts** continue to be
  studied internationally.

The decihertz band is scientifically crucial because IMBH binaries
(10²–10⁵ M⊙) merge there and because stellar-mass binaries spend years
in band, enabling multi-band GW astronomy when combined with LISA and
ground detectors.

## 7. Source Populations and Expected Yield

### 7.1 Massive black-hole binaries

MBHBs (10⁴–10⁸ M⊙) radiate in LISA's band during the months-to-years
before merger. LISA is expected to detect tens to hundreds, reaching
redshifts z ≳ 10 for the most massive systems and enabling direct
observations of black-hole seed formation and growth in the first
billion years. Because the merger rate of MBHBs is poorly constrained,
the yield has large systematic uncertainty — a key open problem is the
"final parsec" problem (see `unresolved` notes in the registry;
dynamical hardening mechanisms such as stellar scattering and gas
disks must bridge the gap between galaxy merger and GW-driven inspiral).

### 7.2 Extreme-mass-ratio inspirals

EMRIs — a stellar-mass black hole or neutron star orbiting a MBH
(10⁴–10⁷ M⊙) through ~10⁴–10⁵ cycles — are LISA's premier precision
probe of strong-field gravity. The small body's orbit maps the MBH's
spacetime geometry (multipole moments, spin, and any deviation from
Kerr) with exquisite precision. Rates are highly uncertain (perhaps a
few to a few hundred per mission) because they depend on stellar
dynamics in galactic nuclei.

### 7.3 Galactic binaries

The Milky Way contains ~10⁷–10⁸ compact binaries (mostly double white
dwarfs) emitting in the mHz band. LISA will individually resolve
~10⁴ of them — essentially all the bright ones — providing a guaranteed
science return and superb tests of binary evolution, tidal physics, and
Galactic structure. Several "verification binaries" (known systems
predicted to be individually detectable) anchor the data analysis.

### 7.4 Stellar-mass binaries and multi-band sources

LISA will detect stellar-mass BBH/BNS inspirals months-to-years before
they enter the ground band, providing sky-localized early warning and
enabling multi-band parameter estimation — a capability unique to a
space mission and a key science driver.

### 7.5 Other mHz-band source classes

Beyond the headline sources, the mHz band hosts several secondary but
scientifically important populations:

- **Intermediate-mass-ratio inspirals (IMRIs):** stellar-mass compact
  objects orbiting IMBHs of 10²–10⁴ M⊙ — bridge objects between LISA
  and ground detectors and potential probes of IMBH existence [DIRECTLY OBSERVED].
- **Massive black-hole binaries with environmental effects:** circumbinary
  disks and stellar cusps can imprint measurable phase shifts on the
  inspiral waveform, offering a way to probe galactic nuclei physics.
- **Cosmological backgrounds:** an astrophysical foreground from
  unresolved Galactic binaries is guaranteed; primordial or cosmological
  backgrounds (e.g., from early-universe phase transitions or cosmic
  strings) are searched for beneath it.
- **Verification binaries:** the ~dozen+ known double white dwarfs
  (e.g., HM Cancri/AM CVn, ES Ceti, and the detached systems catalogued
  by LISA verification studies) serve as guaranteed detection targets
  and calibration sources.

## 8. Comparison with Ground Interferometers

| Property | LISA | Advanced LIGO/Virgo/KAGRA |
|---|---|---|
| Arm length | 2.5×10⁶ km | ~4 km |
| Band | 0.1 mHz–1 Hz | ~10 Hz–kHz |
| Source lifetime in band | months–years | seconds–minutes |
| Dominant sources | MBHB, EMRI, Galactic binaries | Stellar-mass compact binaries |
| Strain floor | ~10⁻²³–10⁻²⁴ | ~10⁻²³ |
| Localization | arcmin–degrees (EMRI/MBHB), better for multi-band | deg² (network) |

The two are complementary, not competing: LISA sees the early,
low-frequency inspiral of stellar-mass binaries that ground detectors
later catch at merger, and opens the MBHB/EMRI universe that ground
detectors cannot touch.

## 9. Mission Operations and Analysis at Scale

### 9.1 Mission operations concept

A LISA-class mission operates in three phases: (i) launch and
transfer to the science orbit (months); (ii) constellation acquisition
— establishing the three-arm geometry, phasing the orbits, and
commissioning the telescopes; and (iii) science operations with the
three arms locked by laser links and continuous downlink of phase
measurements. Because the constellation "breathes," the arm lengths
change by up to ~1% annually, so the ground segment must continuously
update the light-travel-time model used in TDI. Mission lifetime is
nominally 4 years (extendable), set by propellant for station-keeping
and by the gradual degradation of the constellation geometry if
uncontrolled.

### 9.2 Data analysis at scale

LISA will produce a data stream containing *thousands* of overlapping
signals — a fundamentally different analysis problem from ground
interferometers, which see isolated, seconds-long events. The
community has adopted a "global fit" paradigm (the LISA Data Challenge
program): a single Bayesian inference model must account for all
sources simultaneously, including the unresolved Galactic-binary
foreground, to avoid source confusion biasing the bright-source
parameters. This has driven development of fast, GPU-accelerated
samplers and reduced-order waveform models. Ground-based analogues —
pulsar timing arrays — already face and solve a similar global-fit
problem, providing methodological precedent.

### 9.3 Multi-messenger and multi-band synergy

A space interferometer's highest-value science often comes from
combination. A stellar-mass BBH detected by LISA years before merger can
be localized to a small sky region and handed to ground detectors for
a high-precision measurement at merger — "multi-band" gravitational
wave astronomy. Similarly, an EMRI or MBHB merger may be accompanied by
electromagnetic emission from the circumbinary environment (accretion
disk variability, jet precession), making LISA an electromagnetic
follow-up trigger source. Coordination with next-generation
electromagnetic surveys (Rubin/LSST, Roman) and with pulsar timing
arrays (which cover the nanohertz band of the same MBHB population at
earlier inspiral phases) makes the mHz mission the middle link of a
multi-band gravitational-wave observatory spanning ~20 orders of
magnitude in frequency.

### 9.4 Verification and calibration strategy

Because the LISA signal is buried in a dense foreground of Galactic
binaries, the mission relies on known verification binaries — Galactic
compact binaries whose orbital parameters are already measured
electromagnetically — as end-to-end tests of the instrument and the
analysis pipeline. These systems, catalogued by the LISA consortium's
verification-binary working group, are predicted to be detected at
high SNR within months of commissioning and provide an absolute
calibration anchor for the whole analysis chain.

## 10. Current Research and Open Problems

- **Mission readiness:** LISA is in payload/technology development;
  key risks are optical metrology at flight scale, test-mass
  acceleration noise in the flight environment, and constellation
  operations. The 2024–2025 programme reviews have kept launch in the
  mid-2030s but dates remain PRELIMINARY.
- **Source modelling:** waveform models for MBHBs with eccentricity and
  environmental effects (gas, stellar cusps), and for EMRIs with
  self-force corrections, are active areas; the "final parsec" and
  EMRI-rate uncertainties dominate science forecasts.
- **Data analysis:** LISA will produce a data stream with thousands of
  overlapping signals — a global-fit problem unlike ground interferometry,
  requiring sophisticated source separation and population inference.
- **International landscape:** ESA LISA, Chinese Taiji/TianQin, and
  concept missions (DECIGO/BBO/μAres) will collectively cover the
  mHz–decihertz band; coordination on data standards and joint
  analyses is an open community question.
- **Risk retirement:** LISA Pathfinder retired the two dominant
  technical risks (drag-free performance and optical metrology), but
  the mission-level risks — constellation acquisition, long-duration
  operations, and the fidelity of the TDI noise cancellation in flight —
  can only be fully retired by the flight itself. The community's
  mitigation strategy is an extensive pre-launch technology and
  end-to-end simulation programme, including the LISA Data Challenges
  and hardware-in-the-loop testbeds.
- **Gravitational-wave versus modified-gravity science:** because LISA
  measures waveform phase over millions of cycles for EMRIs and MBHBs,
  it is exquisitely sensitive to deviations from general relativity
  (extra polarizations, modified dispersion, scalar hair) — a science
  case qualitatively different from the short, loud events of ground
  detectors.

## 11. Bibliography

*Books and reviews*
- Amaro-Seoane, P., et al. 2017, "Laser Interferometer Space Antenna,"
  arXiv:1702.00786 (the LISA science-case review).
- Danzmann, K., & Rush, S. 1998, "The LISA mission: Pre-phase A
  status," Classical and Quantum Gravity 15, 1397.
- Sathyaprakash, B., et al. 2012, "Scientific Objectives of the
  Indian Pulsar Timing Array," Classical and Quantum Gravity (review).

*Mission documents*
- ESA LISA: https://www.esa.int/Science_Exploration/Space_Science/LISA
- NASA LISA Study Report (2017): https://www.nasa.gov/
- LISA Pathfinder results: Armano et al. 2016, PRL 116, 231101;
  Armano et al. 2018, PRL 120, 061101.

*Original papers and concepts*
- Weiss, R. 1980 (space interferometer concept).
- Bender et al. 1998, "LISA: Laser Interferometer Space Antenna for
  gravitational wave measurements," Classical and Quantum Gravity 15,
  453.
- Luo, J., et al. 2016, "TianQin: a space-borne gravitational wave
  detector," Classical and Quantum Gravity 33, 035010.
- Ruan, W.-H., et al. 2020, "Taiji program: Gravitational-wave
  sources," International Journal of Modern Physics D 29, 1940005.
- Kawamura, S., et al. 2006, "The Japanese space gravitational wave
  antenna DECIGO," Classical and Quantum Gravity 23, S125.
- Sesana, A. 2016, "Prospects for multi-band observations of massive
  black hole binaries with LISA and the Einstein Telescope,"
  Phys. Rev. Lett. 116, 231102.

*Web resources*
- LISA Consortium: https://www.lisamission.org/
- Taiji: http://taiji.pku.edu.cn/
- TianQin: https://tianqin.phy.cuhk.edu.hk/

## 12. Glossary

- **MBHB:** massive black-hole binary.
- **EMRI:** extreme-mass-ratio inspiral.
- **TDI:** time-delay interferometry.
- **Drag-free:** spacecraft control that cancels non-gravitational
  forces on the test mass.
- **Verification binary:** a known Galactic compact binary predicted
  to be individually detectable by LISA.
- **mHz band:** millihertz gravitational-wave frequency band,
  ~10⁻⁴–1 Hz.

## 13. Equation and Symbol Index

| Symbol | Meaning | Units |
|---|---|---|
| $L$ | interferometer arm length | m |
| $h$ | dimensionless GW strain | — |
| $\Delta L$ | arm-length change | m |
| $f$ | GW frequency | Hz |
| $f_* = c/2L$ | arm corner frequency | Hz |
| $\mathcal{T}(f)$ | frequency response function | — |
| $S_a^{1/2}$ | acceleration noise amplitude spectral density | m s⁻² Hz^{-1/2} |
| $S_x^{1/2}$ | displacement noise ASD | m Hz^{-1/2} |

## 14. Suggested Further Study

Read Amaro-Seoane et al. (2017) for the LISA science case; Armano et
al. (2016, 2018) for LISA Pathfinder; Luo et al. (2016) for TianQin;
and the LISA Data Challenges documentation for the global-fit
analysis problem.

## 15. The LISA mission and the mHz gravitational-wave sky

The Laser Interferometer Space Antenna (LISA) — a European Space
Agency (ESA) mission with NASA participation, scheduled for launch in
the mid-2030s — will open the millihertz gravitational-wave band,
inaccessible to ground-based detectors due to seismic and gravity-
gradient noise. LISA consists of three spacecraft in a triangular
formation with 2.5-million-kilometer arms, following Earth in its
orbit around the Sun. The spacecraft exchange laser beams to measure
the changes in arm length caused by passing gravitational waves,
achieving a strain sensitivity of ~10⁻²⁰/√Hz at ~1 mHz — sufficient
to detect gravitational waves from supermassive black-hole binaries
at cosmological distances [MULTI-OBSERVATION SUPPORTED].

LISA's primary science targets include: (1) the mergers of supermassive
black-hole binaries (10⁴–10⁷ M⊙) at redshifts z ~ 1–10, which will
trace the assembly history of galaxies and the growth of black holes
across cosmic time; (2) extreme mass-ratio inspirals (EMRIs), in which
a stellar-mass compact object spirals into a supermassive black hole,
providing precision tests of general relativity in the strong-field
regime and measurements of the black-hole mass and spin to high
accuracy; (3) the stochastic background from unresolved compact-
binary mergers in the local universe, which will constrain the
population of stellar-mass black holes and neutron stars; and (4)
possibly exotic sources such as cosmic strings, phase transitions in
the early universe, and primordial black-hole mergers [THEORETICALLY
DERIVED].

The data-analysis challenge for LISA is unprecedented: the detector
will observe thousands of sources simultaneously, with signals
overlapping in time and frequency. Unlike ground-based detectors,
where signals are brief and isolated, LISA sources evolve slowly over
months to years and many sources will be in-band at any given time.
The "global fit" problem — simultaneously fitting all sources in the
data — is a major computational challenge that is being addressed
through the LISA Data Challenges and the development of specialized
analysis pipelines. The successful solution of this problem will
enable the extraction of individual source parameters from a
confused data stream, providing a complete picture of the mHz
gravitational-wave sky.

## 16. Other space-based concepts and the low-frequency frontier

Several other space-based gravitational-wave concepts are being
studied alongside LISA. TianQin, a Chinese mission concept, proposes
a geocentric constellation with ~100,000-km arms optimized for the
mHz band, with a focus on supermassive black-hole binaries and
EMRIs. Taiji, another Chinese concept, proposes a heliocentric
constellation similar to LISA but with a different orbital
configuration. DECIGO (Deci-hertz Interferometer Gravitational-wave
Observatory), a Japanese concept, proposes a space-based detector in
the 0.1–10 Hz band — the "decihertz gap" between LISA and ground-based
detectors — which would be uniquely sensitive to intermediate-mass
black-hole mergers, primordial black-hole mergers, and the early
inspiral of stellar-mass binaries. These concepts, if realized, would
extend the gravitational-wave spectrum and provide complementary
science to LISA.

The low-frequency gravitational-wave band (below ~1 mHz) is
inaccessible to space-based interferometers due to arm-length and
mission-design constraints, but can be probed by pulsar timing
arrays, which use the Galaxy's millisecond pulsars as a galactic-scale
interferometer. PTAs are sensitive to gravitational waves with
frequencies ~1–100 nHz, corresponding to supermassive black-hole
binaries with orbital periods of years to decades. The recent
detection of a common-spectrum process consistent with a stochastic
background from unresolved supermassive black-hole binaries (reported
by NANOGrav, EPTA, and PPTA in 2023) demonstrates the viability of
this approach and opens a new observational window on the cosmic
merger history of supermassive black holes. Future PTA data, combined
with improved noise modeling and the identification of individual
sources, will provide precision measurements of the supermassive
black-hole population and the physics of their mergers.

## 17. Data-analysis challenges and the path to science operations

The data-analysis challenge for space-based gravitational-wave
detectors is fundamentally different from that for ground-based
interferometers. Ground-based detectors observe brief, isolated
signals in a relatively quiet data stream; space-based detectors
observe thousands of sources simultaneously, with signals evolving
slowly over months to years and overlapping in frequency. The "global
fit" problem — simultaneously fitting all sources in the data —
requires sophisticated algorithms that can handle the high dimensionality
of the parameter space and the correlations between sources. The LISA
Data Challenges, a series of open problems designed to develop and
test analysis pipelines, have demonstrated that the global-fit
problem is tractable with current computational methods, though the
computational cost remains significant [MULTI-OBSERVATION SUPPORTED].

The noise environment for space-based detectors is also different
from that for ground-based detectors. Ground-based detectors are
dominated by seismic noise at low frequencies and photon shot noise
at high frequencies; space-based detectors are dominated by
acceleration noise from the spacecraft (thermal, magnetic, and
radiation-pressure disturbances) at low frequencies and by shot
noise in the laser interferometry at high frequencies. The LISA
Pathfinder mission demonstrated that the required acceleration noise
(~3 fm s⁻²/√Hz at 1 mHz) is achievable with current technology,
validating the mission design and providing a crucial technology
readiness demonstration [DIRECTLY OBSERVED].

The path to science operations for LISA involves several phases:
the mission development and launch (scheduled for the mid-2030s),
the commissioning phase (months to a year), and the science phase
(years to decades). During the science phase, the data will be
processed through a pipeline that includes data conditioning,
noise characterization, source detection, parameter estimation, and
catalog production. The data products will be made available to the
community through the LISA consortium and, eventually, through
public data releases. The scientific return of LISA will depend
critically on the success of the global-fit analysis and on the
community's ability to extract physical insights from the complex,
confused data stream — a challenge that is being addressed through
the LISA Data Challenges and the development of open-source analysis
tools.
