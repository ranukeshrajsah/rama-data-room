---
domain_id: AA-GW-423
title: Interferometric Gravitational-Wave Detectors
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-gw-gapfill
evidence_labels: [DIRECTLY OBSERVED, EXPERIMENTALLY ESTABLISHED, MULTI-OBSERVATION SUPPORTED, OBSERVATIONALLY INFERRED, THEORETICALLY DERIVED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/24_GRAVITATIONAL_WAVES/interferometric_detectors.md
document_type: document
last_reviewed: 2026-11-24
---

# Interferometric Gravitational-Wave Detectors

## Abstract

Interferometric detectors are the instruments that achieved the first
direct detection of gravitational waves (GW150914, 2015) and now
dominate the audio-frequency band (roughly 10 Hz–10 kHz). This
treatise develops the physics of laser interferometric strain
measurement — the Michelson topology, Fabry–Pérot arm cavities, power
and signal recycling, suspension and seismic isolation, quantum noise
and squeezed light — and surveys the operational detectors: LIGO
Hanford and Livingston, Virgo, and KAGRA, their successive
configurations (Initial, Enhanced, Advanced), observing runs O1–O4b,
and the next-generation proposals Einstein Telescope and Cosmic
Explorer. Space-based interferometry (LISA) is treated separately in
AA-GW-425; detection statistics in AA-GW-422 and AA-GW-426. The
present treatise emphasizes the physical principles and engineering
realities that make the audio-band detections possible, with real
detector parameters, run chronology, and sensitivity figures drawn
from public LVK/Virgo/KAGRA documentation.

**Keywords:** laser interferometer, Fabry–Pérot cavity, power
recycling, squeezed light, seismic isolation, LIGO, Virgo, KAGRA,
Einstein Telescope, Cosmic Explorer, arm cavity, shot noise, radiation
pressure.

## 1. Definition and Scope

An interferometric GW detector is a laser interferometer arranged so
that a passing gravitational wave produces a measurable differential
change in the round-trip optical path lengths of its two arms. The
canonical topology is a power-recycled Fabry–Pérot Michelson
interferometer operated at or near a dark fringe: a beam splitter
divides light between two perpendicular arms terminated by test-mass
mirrors; the returning beams recombine at the beam splitter and the
resulting intensity at an output photodiode encodes the differential
arm-length change. Because a GW of strain $h$ changes each arm's
length by $\Delta L = \tfrac{1}{2}hL$ (for optimal polarization and
orientation), a 4-km arm and $h = 10^{-21}$ gives $\Delta L \sim
2\times10^{-18}$ m — far below an atomic diameter, requiring
displacement sensitivities near $10^{-19}$ m/$\sqrt{\mathrm{Hz}}$ in
the sensitive band.

This treatise covers ground-based instruments in detail. The space
mission LISA uses the same interferometric principle at million-kilometer
arm lengths but different noise physics (AA-GW-425), and pulsar timing
arrays use timing residuals rather than optical path length
(AA-GW-424).

## 2. Historical Origins

### 2.1 From Weber's bars to interferometers

Following Weber's resonant-bar claims (see AA-GW-422), several groups
recognized that broadband interferometers offered orders-of-magnitude
better sensitivity and immunity to narrowband backgrounds. Key early
contributions:

- **Robert Forward** (Hughes Research Laboratories, 1975–76): built
  and operated the first laser interferometric GW antenna, a
  0.5-m prototype that demonstrated the basic technique.
- **Rainer Weiss** (MIT, 1972): the internal report "Electromagnetically
  Coupled Broadband Gravitational Antenna" specified the
  Fabry–Pérot Michelson with power recycling and derived the noise
  requirements; this became the design basis for LIGO.
- **Ronald Drever** (Glasgow/Caltech): pioneered optical phase
  readout techniques, recycling concepts, and the practical laser and
  cavity engineering.
- **Kip Thorne** (Caltech): theoretical leadership; co-founded LIGO.

The U.S. National Science Foundation approved the LIGO construction
project in 1992; site preparation at Hanford, WA, and Livingston, LA,
proceeded in parallel with a worldwide effort (GEO600 in Germany,
Virgo in Italy from ~1990s, TAMA300 in Japan).

### 2.2 Initial LIGO and the quiet years

Initial LIGO operated from 2002 to 2010 with two 4-km interferometers [MULTI-OBSERVATION SUPPORTED].
Science runs S5–S6 yielded no detections but progressively better
astrophysical upper limits — including the first constraints on the
stochastic background and on continuous-wave sources — and,
critically, demonstrated the reliability of the instruments.
Enhanced LIGO (2009–2010) improved sensitivity ~2×. The Advanced LIGO
design incorporated a decade of lessons: heavier test masses, improved
seismic isolation, higher laser power, and squeezed-light injection.

### 2.3 The detection era

Advanced LIGO's first observing run (O1, September 2015–January 2016)
detected GW150914 within days of reaching design sensitivity — the
first direct observation of gravitational waves. Virgo joined the
network in August 2017 for O2, enabling three-detector sky
localization that was decisive for GW170817. KAGRA joined during O3b
(2020) at commissioning sensitivity and became a full network member
in O4 (2023).

## 3. Interferometer Physics

### 3.1 Basic topology and the dark fringe

In the simplest Michelson configuration, light from a laser is split
at a 50/50 beam splitter, travels down two perpendicular arms, reflects
from end mirrors, and recombines at the beam splitter. With equal arm
lengths and a lossless system, destructive interference sends all light
back toward the laser (the "dark fringe" at the output port); a
differential arm-length change $\Delta L$ produces an output field
proportional to $\Delta L/\lambda$. Power recycling adds a mirror at
the laser input to return the otherwise-unused carrier power into the
arms, multiplying the circulating power and hence the phase response.

For a GW of plus/cross polarization with optimal orientation, the two
arms respond differentially: one arm lengthens while the other
shortens (and vice versa a quarter-cycle later). The measured signal
is therefore proportional to the **differential** arm displacement,
which for a Michelson gives a response $\Delta L = hL/2$ for the best
orientation (the factor 1/2 arises because each arm changes by
$\pm hL/2$ in the TT frame).

### 3.2 Fabry–Pérot arm cavities

Each arm is an optical cavity formed by an input test mass (ITM) and an
end test mass (ETM) separated by $L = 4$ km (LIGO) or 3 km (Virgo,
KAGRA). The ITM is partially transmissive, forming a resonator with
finesse $\mathcal{F} \sim 450$ in Advanced LIGO. The light makes
hundreds of round trips, so the effective optical path is $N \times L$
with $N \sim 2\mathcal{F}/\pi \sim 300$ passes — vastly increasing the
phase response to arm-length changes while keeping physical size
manageable. Signal recycling (a mirror at the output port tuned to
return the signal sidebands into the arms) further shapes the
frequency response, effectively setting the detector's sensitive band [DIRECTLY OBSERVED].

### 3.3 Quantum noise: shot noise and radiation pressure

Two quantum noise sources dominate at high and low frequencies:

- **Shot noise** (high frequency): photon arrival statistics at the
  photodiode produce a white noise floor in displacement that rises
  with frequency as $\propto f$ (after the cavity pole). More laser
  power reduces shot noise but increases radiation pressure.
- **Radiation pressure noise** (low frequency): momentum kicks from
  photon impacts on the test masses scale with circulating power and
  fall with frequency. It sets the low-frequency part of the quantum
  limit.

The Standard Quantum Limit (SQL) is the trade-off optimum between
these two; modern detectors approach it using **squeezed light** —
quantum states of light with reduced noise in one quadrature at the
expense of increased noise in the conjugate quadrature — injected at
the output port. Advanced LIGO has used frequency-dependent squeezing
since O3; KAGRA and Virgo upgrades follow.

### 3.4 Classical noise sources

- **Seismic noise:** ground motion, microseisms (ocean waves ~0.1–0.3
  Hz), and human activity. Suppressed by multi-stage active and passive
  isolation: seismic attenuators, pendulum suspensions (quadruple
  pendulum in aLIGO), and active feedback. This sets the detector's
  low-frequency wall near ~10–20 Hz.
- **Thermal noise:** Brownian motion of mirror coatings (dominant
  ~30–300 Hz), suspension fibers, and (for KAGRA) cryogenic test
  masses at ~20 K to reduce thermal noise.
- **Gravity-gradient noise:** fluctuating atmospheric and ground mass
  density producing direct Newtonian forces on test masses; limiting
  below ~30 Hz and the target of future mitigation (e.g., Newtonian
  noise cancellation using seismometer arrays).
- **Scattered light:** light scattered from optics onto baffles or
  other surfaces and re-entering the beam; mitigated by baffles,
  beam dumps, and operational practices. Scattering is a leading cause
  of low-frequency noise transients ("scattering arches") in real data.

## 4. The Operating Detectors

### 4.1 LIGO Hanford and Livingston

Two 4-km interferometers in the United States, the most sensitive
detectors in the network. Advanced LIGO design sensitivity reaches a
strain ASD of ~$10^{-23}$/√Hz near 100–200 Hz. Hanford and Livingston
are separated by ~3,000 km, giving millisecond-scale time-of-flight
delays that enable sky localization via arrival-time triangulation
(with antenna-pattern amplitude ratios breaking degeneracies).

### 4.2 Virgo

A 3-km interferometer near Cascina, Italy, operated by the European
Gravitational Observatory (EGO) consortium. Advanced Virgo reached
sensitivity comparable to aLIGO by O3. Its different orientation and
~8,800 km separation from the LIGO sites make it essential for
three-detector localization — decisively demonstrated by GW170817's
~28 deg² sky map.

### 4.3 KAGRA

A 3-km interferometer in the Kamioka mine, Japan, operated by the
Institute for Cosmic Ray Research (ICRR), University of Tokyo. KAGRA's
distinguishing features are **cryogenic test masses** (sapphire
substrates cooled to ~20 K, reducing thermal noise) and its
**underground location** (suppressed seismic and gravity-gradient
noise). KAGRA joined O3b in 2020 at commissioning sensitivity and
became a full O4 member in 2023.

### 4.4 GEO600

A 600-m interferometer in Hannover, Germany, operated by the
Max Planck Institute for Gravitational Physics and Leibniz Universität
Hannover. It did not achieve detection-level sensitivity but served as
a technology testbed — notably the first large-scale demonstration of
squeezed-light injection (2010) and ongoing R&D for third-generation
detectors.

## 5. Successive Configurations

| Config | Approx. years | Key features |
|--------|---------------|--------------|
| Initial LIGO | 2002–2010 | First-generation 4-km interferometers |
| Enhanced LIGO | 2009–2010 | Incremental upgrades between science runs |
| Advanced LIGO (aLIGO) | 2015–present | Higher power, heavier masses, improved isolation |
| Advanced Virgo (AdV) | 2017–present | 3-km, joined O2 |
| KAGRA | 2020–present | Cryogenic, underground, 3-km |
| A+ / AdV+ / KAGRA+ | O4–O5 | Further incremental sensitivity gains (~1.5× range) |

Each upgrade trades commissioning time for sensitivity. O4a (May
2023–January 2025) ran with all four detectors and delivered ~1.5× the
BNS range of O3, producing GWTC-4.0 with >200 confident events.

## 6. Interferometer Response to a Gravitational Wave

For a monochromatic GW of frequency $f$ and plus polarization arriving
from direction $\hat n$ with polarization angle $\psi$, the response of
a Michelson interferometer is

$$
h(t) = F_+(\theta,\phi,\psi)\,h_+(t) + F_\times(\theta,\phi,\psi)\,h_\times(t),
$$

where $F_+, F_\times$ are the antenna-pattern functions depending on
the source sky position $(\theta,\phi)$ and polarization angle $\psi$,
and on the detector's arm orientation. The response is maximum for
overhead, optimally oriented sources ($F \sim 1$ for one polarization
combination) and zero for sources along the detector's symmetry axes
in certain polarizations — the well-known quadrupolar antenna pattern [MULTI-OBSERVATION SUPPORTED].
This orientation dependence is why sky localization requires ≥3
detectors with different orientations, and why detection rates are
lower than the "optimal orientation" estimates quoted as ranges.

For ground-based detectors the long-wavelength approximation holds
($\lambda_{GW} \gg L$ for $f \ll c/L \sim 75$ kHz for LIGO), so the
response is effectively frequency-independent up to the arm-cavity
pole at a few hundred Hz.

### 6.1 Antenna patterns and polarization

The antenna-pattern functions have a characteristic quadrupolar form.
For an interferometer whose arms point along unit vectors $\hat u$ and
$\hat v$, the response to a plus-polarized wave arriving from
$\hat n$ with polarization basis $\hat e_+, \hat e_\times$ is

$$
F_+ = \tfrac12\left[(\hat u\cdot\hat e_+)^2 - (\hat v\cdot\hat e_+)^2\right],
\qquad
F_\times = \tfrac12\left[(\hat u\cdot\hat e_\times)^2 - (\hat v\cdot\hat e_\times)^2\right].
$$

Both vanish for sources along the bisector directions of the arms
(orientation degeneracies), and the pattern has fourfold symmetry. A
network of detectors with different arm orientations samples different
combinations of $h_+$ and $h_\times$, which is what enables both sky
localization and polarization reconstruction when ≥3 detectors
observe simultaneously. For a two-detector network, sky position is
constrained to a ring on the sky (degenerate with polarization);
adding a third detector with different orientation breaks the
degeneracy.

**Worked example.** For GW170817, the LIGO Hanford and Livingston
detectors saw the signal with SNR ~30 and ~26 respectively, and Virgo
saw it weakly (SNR ~4–5) — enough to constrain the sky to ~28 deg²
rather than the hundreds of deg² typical of two-detector events [DIRECTLY OBSERVED].
The three-detector timing and amplitude ratios fixed the source
direction well enough for the successful electromagnetic follow-up
that discovered AT2017gfo.

## 7. Quantum-Enhanced Readout and Future Techniques

- **Squeezed light:** frequency-dependent squeezing injected at the
  output port reduces shot noise in the detection band at the cost of
  increased radiation-pressure noise at low frequency; used routinely
  in O4.
- **Signal recycling / optical spring:** shaping the optical response
  to trade bandwidth for sensitivity.
- **Higher laser power:** O4 uses ~750 kW circulating power per arm
  (design); thermal lensing and parametric instabilities are managed
  operationally.
- **Newtonian noise cancellation:** proposed for third-generation
  detectors using arrays of seismometers and microphones to subtract
the gravity-gradient noise — not yet operational.
- **Frequency-dependent squeezing and entanglement:** research front
  for beyond-SQL performance.

## 8. Noise Spectral Density and the Sensitivity Curve

The detector's performance is summarized by its **amplitude spectral
density** (ASD) $S_n^{1/2}(f)$, the square root of the one-sided noise
power spectral density, in units of strain/$\sqrt{\mathrm{Hz}}$. A
typical Advanced LIGO ASD has the following shape:

- Below ~10 Hz: steeply rising seismic wall ($\propto f^{-4}$ or
  steeper), rendering the detector insensitive.
- ~10–30 Hz: gravity-gradient and suspension thermal noise dominate;
  the "seismic wall" rolls off.
- ~30–300 Hz: coating thermal noise and quantum radiation pressure
  set a broad minimum near $S_n^{1/1} \sim 10^{-23}$ strain/$\sqrt{\mathrm{Hz}}$.
- Above ~300 Hz: shot noise rises approximately linearly with
  frequency, degrading high-frequency sensitivity.

**Worked example — minimum detectable strain.** For a burst signal of
duration $T \sim 0.1$ s concentrated near 150 Hz with ASD
$S_n^{1/2} = 10^{-23}$ strain/$\sqrt{\mathrm{Hz}}$, the characteristic
strain sensitivity is roughly $h_{min} \sim S_n^{1/2}/\sqrt{T} \sim
10^{-23}/\sqrt{0.1} \sim 3\times10^{-23}$ for SNR ~1; a detectable
event (SNR ≳ 8) needs $h \gtrsim 2.4\times10^{-22}$ over that timescale.
This is why only the most energetic compact-binary mergers are seen:
a BBH at 1 Gpc with $h \sim 10^{-21}$ is comfortably detectable, while
a core-collapse supernova at the same distance ($h \sim
10^{-21}$–$10^{-22}$ depending on asymmetry) is marginal.

The sensitivity curve is not static: it varies with commissioning
state, squeezing level, and environmental conditions through each run.
The LVK publishes time-dependent ASD curves for every observing run.

## 9. Interferometer Subsystems

A working detector comprises tightly coupled subsystems:

- **Laser:** a stabilized Nd:YAG laser at 1064 nm delivering ~ tens of
  watts; frequency and power stabilization to parts per million [OBSERVATIONALLY INFERRED].
- **Mode cleaner:** an optical cavity filtering the laser spatial mode
  and frequency noise before injection.
- **Input optics:** beam splitter, power-recycling mirror, mode-matching
  telescopes.
- **Arm cavities:** the 4-km (LIGO) or 3-km (Virgo/KAGRA) resonators
  with test masses of fused silica (LIGO/Virgo) or sapphire (KAGRA).
- **Test masses:** 40-kg (aLIGO) mirrors with dielectric multilayer
  coatings; the coating's mechanical loss dominates thermal noise.
- **Suspension:** quadruple pendulum suspensions providing seismic
  attenuation and low thermal noise; monolithic fused-silica final
  stages in Advanced LIGO.
- **Vacuum system:** 10⁻⁹–10⁻¹⁰ torr to suppress residual-gas
  scattering and Brownian noise; LIGO arms are the largest ultra-high-
  vacuum systems in the world.
- **Alignment and control:** feedback systems holding the cavities on
  resonance and the interferometer at the dark fringe; ~dozens of
  control loops per detector.
- **Readout:** photodiodes at the output port (and internal
  interferometers for control) digitized at ~ tens of kHz; the GW
  channel is derived from the error signal of the differential-arm
  length.
- **Calibration:** photon calibrators (radiation-pressure actuators)
  and coil actuators on test masses convert digital counts to physical
  strain.

## 10. Next-Generation Ground-Based Detectors

Two major third-generation (3G) projects are planned:

- **Einstein Telescope (ET):** a European underground facility with
  three 10-km arms in an equilateral triangle (or two nested
  interferometers in a "xylophone" configuration covering low and high
  frequency bands). Target sensitivity ~10× better than A+ over
  5 Hz–5 kHz. Location (likely Sardinia or Netherlands) and funding
  were under negotiation as of 2025–2026. Status: PLANNED.
- **Cosmic Explorer (CE):** a U.S. project proposing 40-km arm
  interferometers (two detectors for low/high frequency). Target
  similar to ET. Status: PLANNED/SPECULATIVE — not yet funded as of
  the corpus date.

Both aim to detect BNS mergers to z ≳ 1–2, potentially thousands of
events per year, and to enable precision tests of strong-field gravity
and cosmology. If built, they would extend the ground-based band to
lower frequencies (~3–5 Hz) where more massive binaries enter. The
decision timeline for both projects extends into the late 2020s;
their science case — including the ability to observe intermediate-
mass-ratio inspirals, subsolar-mass candidates, and a much larger
stochastic-background sensitivity — is a major driver of the
current U.S. and European funding discussions.

## 11. Detector Science and Operations

Operating an interferometer is a continuous engineering effort:

- **Commissioning:** bringing subsystems to specification between runs.
- **Calibration:** photon-calibrator and actuator-calibration systems
  map digital counts to physical strain with ~few-percent accuracy.
- **Data quality:** witness sensors (seismometers, microphones, magnetometers,
  weather) flag times when environmental noise contaminates the strain
  channel; DQ categories are released with each dataset.
- **Glitch mitigation:** non-Gaussian noise transients are identified
  and either vetoed or subtracted in offline analyses.
- **Duty cycle:** science-mode uptime typically 60–75% per detector per
  run, reduced by commissioning breaks, weather, and upgrades [THEORETICALLY DERIVED].

### 11.1 Data-quality categories and vetoes

Not all science-mode time is usable for detection. The LVK releases
**data-quality (DQ) products** classifying each detector's data into
categories: CAT1 (usable for all analyses), CAT2 (usable for most CBC
analyses but with caveats), CAT3 (usable only for specific analyses or
with gating), and CAT4 (not usable). Times flagged CAT3/CAT4 are
removed from standard searches. Environmental couplings — e.g.,
wind-driven ground motion at Hanford, microseism noise at both sites,
local human activity — produce non-stationary noise that the DQ system
identifies and flags. For events occurring during marginal DQ periods,
offline analyses must demonstrate robustness to the flagged noise.

### 11.2 Calibration chain

The strain time series is produced by a multi-stage calibration:

1. **Sensing function:** the optical readout converts mirror
   displacement to an error signal (units of watts or volts).
2. **Actuator calibration:** coil actuators on the test masses apply
   known forces; photon calibrators use radiation pressure from an
   auxiliary modulated laser to calibrate the response absolutely.
3. **Digital calibration:** filters and digital gains map the error
   signal to a calibrated strain channel $h(t)$ in physical units.

The calibration accuracy is ~few percent in amplitude and ~tens of
microseconds in timing — small compared to statistical uncertainties
for most events but included in systematic error budgets for precision
measurements (e.g., tests of GR, standard-siren cosmology).

## 12. Observational Performance Summary

The network's sensitivity is best expressed by the **BNS range** — the
distance to which a 1.4–1.4 M☉ inspiral yields SNR 8 for an optimally
oriented overhead source. Representative values:

- O1 (2015–16): ~60–80 Mpc per LIGO detector.
- O2 (2016–17): ~80–100 Mpc.
- O3 (2019–21): ~110–150 Mpc.
- O4a (2023–25): ~160–190 Mpc.

These are time-averaged, epoch-dependent figures; the LVK publishes
per-run BNS range curves on the observing summaries page. Range scales
roughly as the inverse of the noise ASD, so each successive upgrade
multiplies the detectable volume.

## 14. Observing-Run Chronology and Network Evolution

The ground-based network has grown from two LIGO detectors to a
four-detector global array:

| Run | Dates (approx.) | Detectors at design/participating | Notable events |
|-----|-----------------|-----------------------------------|----------------|
| S5/S6 (initial LIGO) | 2005–2010 | LHO, LLO | No detections; astrophysical upper limits |
| O1 | Sep 2015–Jan 2016 | LHO, LLO | GW150914, GW151012, GW151226, LVT151012 |
| O2 | Nov 2016–Aug 2017 | LHO, LLO, Virgo (from Aug) | GW170104, GW170814, GW170817 (+AT2017gfo), GW170608 |
| O3a/O3b | Apr 2019–Mar 2021 | LHO, LLO, Virgo; KAGRA (O3b) | ~80 events incl. GW190425, GW190521, GW190814, GW200105, GW200115 |
| O4a | May 2023–Jan 2025 | LHO, LLO, Virgo, KAGRA | GWTC-4.0 (>200 confident events) |
| O4b | ~2026 onward | same | ongoing |

The network's growth in baseline (from ~3,000 km LHO–LLO to
~9,000 km including Virgo/KAGRA) directly improved sky localization:
GW150914 was localized to hundreds of deg², while GW170817 with three
detectors achieved ~28 deg² within hours — sufficient for the
successful EM follow-up that discovered AT2017gfo.

## 15. Interdisciplinary Relationships

Interferometric detectors draw on precision metrology (laser
stabilization, vibration isolation), quantum optics (squeezed states,
quantum measurement theory), condensed-matter physics (mirror coating
Brownian noise, crystalline test masses for KAGRA), geophysics
(seismic and gravity-gradient noise), and software engineering (real-
time control systems, data acquisition). Their science output feeds
gravitational-wave astronomy (AA-GW-422), data analysis (AA-GW-426),
multi-messenger astronomy (AA-GW-428/429), and fundamental-physics
tests of general relativity. The instruments are also unique in
astronomy as "physics experiments that happen to be telescopes": the
same device that detects GWs simultaneously tests quantum measurement
limits at macroscopic scales and provides the most stringent
laboratory constraints on certain beyond-Standard-Model interactions
(e.g., exotic field couplings, Lorentz-violating effects) through
precision displacement measurements.

## 16. Unsolved Problems and Open Questions

- Can Newtonian noise cancellation extend ground-based sensitivity
  below ~10 Hz in practice?
- What is the ultimate quantum limit for broadband interferometry, and
  can entanglement or back-action evasion surpass it?
- Will 3G detectors be built, and on what timescale?
- How does the detector network's orientation bias shape the observed
  source population, and how is it corrected in population inference?

## 17. Historical Sensitivity Evolution

The improvement in detector sensitivity over five decades is one of
the most dramatic in experimental physics:

| Era | Representative sensitivity | Notes |
|-----|---------------------------|-------|
| Weber bars (1960s–70s) | $h \sim 10^{-16}$ claimed (refuted) | Narrowband, room-temperature |
| Cryogenic bars (1980s–90s) | $h \sim 10^{-18}$–$10^{-19}$ upper limits | ALLEGRO, Explorer, Nautilus |
| Initial LIGO (2002–10) | $S_n^{1/2} \sim 10^{-21}$–$10^{-22}$/√Hz | First broadband interferometers |
| Enhanced LIGO (2009–10) | ~$2\times$ better than initial | Incremental |
| Advanced LIGO O1 (2015) | ~$10^{-23}$/√Hz near 100–200 Hz | First detection |
| O3 (2019–21) | ~$1.5\times10^{-23}$/√Hz | Squeezed light introduced |
| O4a (2023–25) | ~$1\times10^{-23}$/√Hz | ~1.5× BNS range vs O3 |

The cumulative improvement from initial LIGO to O4a is roughly a
factor of ~10–20 in strain ASD, translating into a ~10³–10⁴ increase
in detectable volume. This is comparable to the improvement in
radio-telescope sensitivity over the same period and underlies the
explosive growth of the event catalog from 11 events (GWTC-1) to >200
(GWTC-4.0).

## 22. Detector Subsystems in Detail

A working GW interferometer is a symphony of subsystems, each
pushing against a different noise source:

- **Laser and input optics** — a 1064 nm Nd:YAG laser stabilized
  to $\sim$ Hz-level frequency noise, amplified to $\sim$100–200 W
  (aLIGO) or $\sim$500 W (A+ design), and injected into the
  power-recycled cavity. The laser frequency is locked to the
  cavity resonance via the Pound-Drever-Hall technique; residual
  frequency noise couples to strain through the cavity's
  frequency response.

- **Power and signal recycling cavities** — the Fabry-Pérot arm
  cavities (finesse $\mathcal{F}\sim450$ for aLIGO) store the
  laser light for $\sim$1 ms, amplifying the GW-induced phase
  shift. The signal-recycling cavity (tuned to a specific
  frequency, typically $\sim$100–300 Hz for broadband
  operation) recycles the signal sidebands back into the arms,
  further boosting sensitivity in the most important band.

- **Test-mass suspension** — the 40 kg fused-silica test masses
  are suspended from a quadruple pendulum with violin-mode
  strings, providing seismic isolation above $\sim$10 Hz. The
  suspension's normal modes (violin modes at $\sim$500 Hz,
  bounce modes at $\sim$1 Hz) are designed to place resonances
  outside the sensitive band; residual coupling is monitored by
  seismometers and actively suppressed by the control system.

- **Active seismic isolation** — below $\sim$10 Hz, the
  suspension's passive isolation is insufficient; active
  platforms use seismometer-fed feedback to suppress ground
  motion by $\sim$40–60 dB in the 0.1–10 Hz band.

- **Vacuum system** — the 4 km arms are evacuated to
  $\sim10^{-9}$ torr to eliminate gas damping and Brownian noise;
  the beam tubes are the largest ultra-high-vacuum systems ever
  built.

- **Calibration** — the strain response is calibrated by
  actuating the test masses with known displacements (via
  electrostatic drivers or photon radiation pressure) and
  measuring the output; the calibration uncertainty is
  $\sim1$–$5\%$ in amplitude and $\sim$ms in timing, a
  subdominant systematic for most analyses.

## 23. The Quantum Noise Limit and Squeezing

At frequencies above $\sim$100 Hz, the dominant noise is quantum:
the shot noise of the photon arrival at the photodetector
(white, $\propto f^{1/2}$ in strain) and the radiation-pressure
noise on the test masses (red, $\propto f^{-2}$). Together they
form the standard quantum limit (SQL), a consequence of the
Heisenberg uncertainty principle applied to the interferometer's
optical field.

Squeezed-light injection circumvents the SQL by correlating the
quantum fluctuations of the laser field: vacuum fluctuations
entering the dark port are "squeezed" to reduce noise in one
quadrature at the expense of the other. aLIGO and Advanced
Virgo have deployed frequency-dependent squeezing since O3,
reducing the high-frequency noise by $\sim$3 dB (a factor of
$\sim$1.4 in strain) and improving the BBH detection range by
$\sim$10–20%. Future upgrades (A+, Voyager, ET) will push
squeezing to $\sim$6–10 dB and combine it with higher laser
power to approach the fundamental limits set by mirror
thermal noise and coating Brownian noise.

## 24. Observing Runs and Network Performance

The ground-based network has evolved through a series of
observing runs:

| Run | Dates | Detectors | BBH events | Key advances |
|-----|-------|-----------|------------|--------------|
| O1 | 2015–2016 | LIGO H+L | 3 | First detections (GW150914, GW151226, GW170104) |
| O2 | 2016–2017 | LIGO H+L | 8 | GW170817 (BNS), first multi-messenger |
| O3 | 2019–2020 | LIGO H+L + Virgo | 79 | GWTC-3 catalog, NSBH events, population papers |
| O4 | 2023–2025 | LIGO A+ H+L + Virgo + KAGRA | ongoing | First 3-detector network, KAGRA data |
| O5 | planned | upgraded | planned | Further sensitivity, possibly ET pathfinder |

The network's sky localization improves dramatically with
more detectors: two-detector events have localizations of
$10^2$–$10^3$ deg$^2$; three-detector events achieve
$10$–$100$ deg$^2$; four-detector events (O4 with KAGRA)
can reach $\sim$deg$^2$ for favorable geometries. This is
critical for EM follow-up: GW170817's 28 deg$^2$ localization
enabled the discovery of AT2017gfo within hours.

## 25. Next-Generation Designs: ET, CE, and Beyond

Third-generation detectors aim for an order-of-magnitude
sensitivity improvement:

- **Einstein Telescope (ET)** — a proposed underground
  interferometer in Europe with 10 km arms arranged in a
  triangular geometry (three independent detectors in one
  facility). Cryogenic test masses (10–20 K) reduce thermal
  noise; the underground location eliminates seismic noise
  below 1 Hz. Target sensitivity: $\sim10^{-24}$ Hz$^{-1/2}$
  at 10 Hz, enabling detection of stellar-mass binaries to
  $z\sim10$ and massive black-hole binaries to $z\sim20$.

- **Cosmic Explorer (CE)** — a proposed 40 km L-shaped
  interferometer in the US, with two stages (CE1 for stellar-
  mass sources, CE2 for intermediate-mass). The longer arms
  reduce shot noise; the design targets similar sensitivity
  to ET but with different systematic uncertainties.

- **LISA** — the space-based detector described in
  `space_based_gw_observatories.md`, complementary to ground
  detectors in the millihertz band.

- **DECIGO/BBO** — proposed Japanese/US space interferometers
  targeting the decihertz band ($\sim0.1$–$10$ Hz), filling the
  gap between LISA and ground detectors and enabling
  multi-band observations of stellar-mass binaries.

The combined network of ground, space, and PTA detectors will
span nine orders of magnitude in frequency ($10^{-9}$ Hz to
$10^4$ Hz), providing a complete picture of the GW universe
from supermassive black-hole binaries to stellar-mass
mergers — the ultimate goal of gravitational-wave astronomy [OBSERVATIONALLY INFERRED].

## 26. Detector Health, Glitches, and Data Quality

No GW detector is perfect. The strain time series contains not
only noise and signals but also transient instrumental artifacts
("glitches") from scattered light, seismic disturbances, control
system upsets, and environmental couplings. Glitches can mimic
short-duration GW signals and are the dominant background for
burst searches; for compact-binary coalescence searches they are
less problematic because the inspiral's long duration is
inconsistent with glitch morphology, but they still require
careful vetoing and data-quality flags.

Each detector maintains a "data-quality" bitmask marking
periods of degraded sensitivity; analyses exclude or down-weight
flagged data. The duty cycle — the fraction of time the detector
is in observing mode with acceptable noise — is typically
$\sim60$–$80\%$ for aLIGO/A+ and lower for Virgo and KAGRA due
to their more complex environments. Improving duty cycle is as
important as improving sensitivity for increasing the event
rate, since the detected event count scales with both.

The calibration of the strain channel is verified continuously
using injected fake signals ("blind injections" and "hardware
injections") — simulated GW waveforms physically actuated on
the test masses or added digitally to the data stream — ensuring
that the analysis pipeline recovers known signals with the
expected parameters. This end-to-end testing is essential for
the credibility of the detection claims.
## 18. Bibliography

**Books**
- Thorne, K. S. (ed.), *Gravitational Waves* (Cambridge University
  Press, 2014) — includes detector chapters by experimentalists.
- Saulson, P. R., *Fundamentals of Interferometric Gravitational Wave
  Detectors* (World Scientific, 1994).

**Review articles**
- LIGO Scientific Collaboration, "Advanced LIGO," *Class. Quantum
  Grav.* 32, 074001 (2015).
- Acernese et al., "Advanced Virgo: a second-generation interferometric
  gravitational wave detector," *Class. Quantum Grav.* 32, 024001 (2015).
- Aso et al., "KAGRA: 2.5 generation interferometric gravitational wave
  detector," *Phys. Rev. D* 88, 043007 (2013).

**Original papers / technical reports**
- Weiss, R. "Electromagnetically coupled broadband gravitational
  antenna," MIT QPR (1972).
- Braginsky, V. B., & Khalili, F. Ya. (squeezed-state readout
  proposals, 1990s–2000s).
- Tse et al., "Quantum-Enhanced Advanced LIGO Detectors in the Era of
  Gravitational-Wave Astronomy," *Phys. Rev. Lett.* 123, 231107 (2019).

**Web resources**
- LIGO Laboratory: https://www.ligo.caltech.edu/
- Virgo/EGO: https://www.virgo-gw.eu/
- KAGRA: https://gwcenter.icrr.u-tokyo.ac.jp/en/
- GEO600: https://www.geo600.org/
- Einstein Telescope: https://www.et-gw.eu/
- Cosmic Explorer: https://cosmicexplorer.org/

## 19. Glossary

- **Arm cavity:** Fabry–Pérot optical resonator forming each arm.
- **Power recycling:** returning carrier light to the arms via an input mirror.
- **Signal recycling:** returning signal sidebands to set bandwidth/sensitivity.
- **Finesse ($\mathcal{F}$):** cavity quality factor; ~$\mathcal{F}/\pi$
  effective passes.
- **Shot noise:** photon-counting (quantum) noise at the readout.
- **Radiation pressure:** momentum-transfer noise from light on mirrors.
- **SQL:** Standard Quantum Limit — optimal trade-off of the two.
- **Squeezed light:** quantum state reducing noise in one quadrature.
- **BNS range:** distance for SNR 8 from a 1.4–1.4 M☉ inspiral.
- **Duty cycle:** fraction of time in science mode.

## 20. Equation and Symbol Index

| Symbol | Meaning | Units |
|--------|---------|-------|
| $h(t)$ | detector strain output | dimensionless |
| $L$ | arm length | m (4000, 3000) |
| $\Delta L$ | differential arm displacement | m |
| $\mathcal{F}$ | cavity finesse | dimensionless |
| $F_+, F_\times$ | antenna-pattern functions | dimensionless |
| $S_n(f)$ | noise PSD | strain²/Hz |
| $\lambda$ | laser wavelength | m (~1064 nm) |

## 21. Suggested Further Study

Read Thorne's *Gravitational Waves* (Cambridge 2014) for an
experimentalist's overview; Saulson (1994) for foundational
interferometer noise theory; the detector design papers for LIGO,
Virgo, and KAGRA listed above; and the ET/CE conceptual design
documents for next-generation prospects.

