---
domain_id: AA-15-249
title: Pulsars
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-compact
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/15_COMPACT_OBJECTS/pulsars.md
document_type: document
last_reviewed: 2026-11-24
---

# Pulsars

## Abstract

Pulsars are rapidly rotating, highly magnetized neutron stars that
emit beams of radio (and sometimes optical, X-ray, and gamma-ray)
radiation from their magnetic poles. Discovered in 1967 by Jocelyn
Bell Burnell and Antony Hewish, pulsars are nature's most precise
clocks and the most numerous class of neutron stars. Their regular
pulses encode their rotation period and its derivative, revealing
magnetic fields, ages, distances, and even the presence of planets
and gravitational waves. This treatise covers the lighthouse model,
magnetospheric physics, the spin-down law, pulse profiles and
emission geometry, timing analysis, glitches, binary pulsars, and
the population of radio pulsars. Related domains: millisecond
pulsars (250), magnetars (251), accreting neutron stars (252).

**Keywords:** pulsar, neutron star, magnetic dipole radiation, spin
down, lighthouse model, timing, glitch, binary pulsar, radio
astronomy, magnetosphere

## 1. Definition and Scope

A pulsar is a rotating, magnetized neutron star that produces
pulsed electromagnetic emission as its magnetic axis sweeps across
the observer's line of sight. The emission originates in the
magnetosphere — the region where the magnetic field dominates
plasma dynamics — typically at altitudes of a few to tens of stellar
radii. Pulsars have periods ranging from ~1 ms (millisecond pulsars)
to ~10 s (slow pulsars), magnetic fields of ~10⁸–10¹³ G, and are
powered by rotational kinetic energy lost to magnetic dipole
radiation and particle acceleration.

Scope: the phenomenology of radio pulsars — emission mechanism,
spin-down, timing, glitches, binaries, and population. Magnetars
(251) and accreting pulsars (252) are treated separately; neutron
star structure is in 248.

## 2. Historical Origins

- **1967** — Bell Burnell and Hewish discovered the first pulsar,
  PSR B1919+21, at Cambridge. Initially dubbed "LGM-1" (Little Green
  Men), the signal was soon recognized as a rotating neutron star.
- **1968** — Gold proposed the rotating neutron star model; Pacini
  independently proposed rotating magnetized stars as the energy
  source of the Crab Nebula.
- **1968** — Optical identification of the Crab pulsar confirmed
  the neutron star model.
- **1969** — Vela pulsar discovered; its large glitches revealed
  superfluidity.
- **1974** — Hulse & Taylor discovered the first binary pulsar
  (PSR B1913+16), opening the era of relativistic binary tests.
- **1979–1982** — discovery of millisecond pulsars; the recycling
  model connected them to low-mass X-ray binaries.
- **1980s–1990s** — large radio surveys (Parkes, Arecibo) discovered
  thousands of pulsars; gamma-ray pulsars found by COS-B and EGRET.
- **2000s–present** — Fermi LAT discovered >200 gamma-ray pulsars;
  FAST, CHIME, and MeerKAT are finding thousands more; pulsar
  timing arrays search for nanohertz gravitational waves.

## 3. Development of Understanding

The pulsar model evolved from the initial "lighthouse" picture to a
complex plasma physics problem. The basic model — a rotating magnetic
dipole emitting along its axis — explains the periodicity but not
the detailed pulse profiles, which require understanding of the
magnetosphere, particle acceleration, and radiation mechanisms.

Key developments:
- **Magnetosphere models** — the "vacuum gap" model (Ruderman & Sutherland
  1975) and the "space-charge-limited flow" model (Arons & Scharlemann
  1979) describe how particles are accelerated and radiation is produced.
- **Emission altitude** — radio emission comes from altitudes of
  ~10–100 stellar radii; the radius-to-frequency mapping explains
  pulse profile evolution with frequency.
- **Gamma-ray emission** — outer-gap and slot-gap models explain the
  gamma-ray pulse profiles; Fermi data strongly support outer-gap
  models.
- **Plasma physics** — particle-in-cell simulations now model the
  magnetosphere directly, revealing pair cascades, current sheets,
  and the structure of the polar cap.
- **Timing** — pulsars are clocks with stability rivaling atomic
  clocks; used for tests of gravity, detection of gravitational
  waves, and searches for dark matter.

## 4. Fundamental Physical Principles

- **Rotation** — the pulsar spins with period P; the magnetic axis
  is tilted by angle α relative to the rotation axis.
- **Magnetic dipole radiation** — the rotating magnetic dipole loses
  energy at a rate proportional to B²Ω⁴; this powers the emission.
- **Lighthouse effect** — when the magnetic axis points toward the
  observer, a pulse is detected; the duty cycle depends on the
  emission beam width and viewing geometry.
- **Plasma physics** — the magnetosphere is filled with electron-
  positron pairs created by gamma-ray photons interacting with the
  magnetic field; these particles emit coherent radio waves.
- **General relativity** — strong gravity affects the magnetosphere
  (light bending, frame dragging); binary pulsars test GR to high
  precision.
- **Electromagnetism** — the magnetic field at the surface is
  ~10¹² G; the light cylinder radius R_LC = cP/(2π) defines the
  boundary of the magnetosphere.
- **Relativistic beaming** — emission is beamed along the magnetic
  field lines; the observed pulse width depends on the emission
  altitude and viewing angle.

## 5. Mathematical Foundations

### 5.1 The spin-down law

A rotating magnetic dipole loses energy at the rate

    İ = −(2/3c³) |m̈|² = −(2/3c³) (B R³ sinα)² Ω⁴,

where m = B R³ is the magnetic dipole moment, Ω = 2π/P is the angular
velocity, and α is the inclination angle. The rotational kinetic
energy is E_rot = (1/2) I Ω², so

    İ = I Ω Ω̇ = −(2/3c³) B² R⁶ sin²α Ω⁴.

Since Ω̇ = dΩ/dt < 0, the period derivative is

    Ṗ = −(Ω̇/Ω) P = (8π²/3c³) (B² R⁶ sin²α / I P) × (1/P²)... 

More precisely, defining the spin-down luminosity

    Ė = 4π² I Ṗ / P³,

and equating to the dipole radiation power:

    Ė = (B² R⁶ sin²α / 6c³) Ω⁴ = (2π² B² R⁶ sin²α)/(3c³ P⁴).

Solving for B:

    B sinα = √(3c³ I P Ṗ / (8π² R⁶)).

For a canonical neutron star (I = 10⁴⁵ g cm², R = 10⁶ cm):

    B sinα ≈ 3.2×10¹⁹ √(P Ṗ)  [G],
    with P in seconds and Ṗ in s/s.

**Worked example — the Crab pulsar:** P = 0.0334 s, Ṗ = 4.2×10⁻¹³.
Then B sinα ≈ 3.2×10¹⁹ √(0.0334 × 4.2×10⁻¹³) = 3.2×10¹⁹ ×
3.75×10⁻⁷ ≈ 1.2×10¹³ G. With α ~ 60°, B ~ 1.4×10¹³ G. ✓

### 5.2 Characteristic age and magnetic field

The characteristic age τ_c is defined assuming magnetic dipole
spin-down from an initial period P₀ ≪ P:

    τ_c = P/(2Ṗ).

For the Crab: τ_c = 0.0334/(2×4.2×10⁻¹³) ≈ 1,260 yr (the actual age
is 967 yr, so P₀ was not negligible). For the Vela: τ_c ≈ 11,000 yr.

The surface magnetic field (equatorial) is

    B = √(3c³ I P Ṗ / (8π² R⁶ sin²α)) ≈ 3.2×10¹⁹ √(P Ṗ)/sinα [G].

### 5.3 The light cylinder and magnetosphere

The light cylinder radius is where the co-rotation speed equals c:

    R_LC = cP/(2π) ≈ 4.8×10⁹ P [cm].

For P = 1 s, R_LC ≈ 4.8×10⁹ cm ≈ 48 R_NS. The magnetosphere extends
to ~R_LC; beyond it, the field lines are swept back into a pulsar
wind.

### 5.4 Pulse period and timing

The observed pulse period P is the rotation period (or a harmonic).
Timing models fit P, Ṗ, and higher derivatives:

    φ(t) = φ₀ + ν(t−t₀) + (1/2)ν̇(t−t₀)² + (1/6)ν̈(t−t₀)³ + …,

where ν = 1/P is the spin frequency and ν̇ = −Ṗ/P² is the frequency
derivative. Timing residuals (observed minus predicted pulse times)
are typically <100 μs for the best pulsars.

### 5.5 Dispersion measure

Radio pulses are dispersed by the interstellar medium: lower
frequencies arrive later. The delay is

    Δt = 4.15×10⁶ ms × DM × (ν₁⁻² − ν₂⁻²) [MHz],

where DM = ∫ n_e dl is the dispersion measure in pc cm⁻³. DM gives
a distance estimate via the Galactic electron density model
(NE2001, YMW16).

## 6. Physical Mechanisms

### 6.1 The lighthouse model

The pulsar's magnetic axis is tilted by angle α to the rotation
axis. As the star rotates, the magnetic axis sweeps through space.
When it points toward the observer, the emission beam (centered on
the magnetic axis) crosses the line of sight, producing a pulse.
The observed pulse is the convolution of the intrinsic beam pattern
with the viewing geometry.

### 6.2 Magnetosphere structure

The magnetosphere is divided into:
- **Polar cap** — the region near the magnetic poles where field
  lines are open and particles are accelerated; radius r_pc ≈ R
  √(R/R_LC) ≈ 1.4 km for R = 10 km, P = 1 s.
- **Slot gap / outer gap** — acceleration regions in the outer
  magnetosphere where gamma-rays are produced.
- **Current sheet** — the equatorial current sheet where the
  magnetosphere transitions from closed to open field lines.
- **Pulsar wind** — the relativistic outflow beyond R_LC carrying
  away rotational energy.

### 6.3 Pair cascades and coherent emission

Primary particles accelerated in the polar cap emit gamma-rays,
which convert to electron-positron pairs in the strong magnetic
field. The pairs screen the electric field and produce coherent
radio emission via plasma instabilities (e.g., curvature radiation,
synchrotron maser). The detailed mechanism of coherent radio
emission remains uncertain.

### 6.4 Glitches

Sudden spin-ups (Δν/ν ~ 10⁻¹¹–10⁻⁵) followed by exponential
recovery. Explained by sudden unpinning of superfluid neutron
vortices in the inner crust, transferring angular momentum to the
crust. The Vela pulsar glitches every ~2–3 years with Δν/ν ~
10⁻⁶. Glitch sizes, waiting times, and recovery constrain the
superfluid density and vortex pinning.

### 6.5 Mode switching and nulling

Some pulsars switch between emission modes (different pulse
profiles) or turn off entirely (nulling). These are attributed to
changes in the magnetosphere — current flow, pair production rate,
or plasma density.

## 7. Classification Systems

- **By period** — normal pulsars (P ~ 0.1–10 s), millisecond
  pulsars (P ~ 1–20 ms), slow pulsars (P ~ 10–100 s, rare).
- **By magnetic field** — normal pulsars (B ~ 10¹¹–10¹³ G),
  millisecond pulsars (B ~ 10⁸–10⁹ G), magnetars (B ~ 10¹⁴–10¹⁵ G).
- **By companion** — isolated, binary (white dwarf, neutron star,
  main-sequence), or in globular clusters.
- **By emission** — radio-loud, radio-quiet (gamma-ray only),
  X-ray pulsars (accreting).
- **By age** — young (Crab, Vela), middle-aged, old (millisecond).

The P–Ṗ diagram is the fundamental classification tool: normal
pulsars occupy the upper right (high P, high Ṗ), millisecond pulsars
the lower left (low P, low Ṗ), and magnetars the upper left (low P,
high Ṗ).

## 8. Observational Evidence

- **Radio pulses** — periodic, highly stable signals detected by
  radio telescopes; the primary discovery method. [DIRECTLY OBSERVED]
- **Timing** — pulse arrival times measured to microsecond
  precision; used for mass measurements, GR tests, and GW detection.
  [DIRECTLY OBSERVED]
- **Multi-wavelength** — optical (Crab), X-ray (many pulsars),
  gamma-ray (Fermi) emission confirms the neutron star model.
  [DIRECTLY OBSERVED]
- **Binary pulsars** — orbital motion produces timing variations
  that measure masses and test GR. [DIRECTLY OBSERVED]
- **Glitches** — sudden period changes observed in many pulsars;
  evidence for superfluidity. [DIRECTLY OBSERVED]
- **Dispersion** — frequency-dependent delays measure the
  interstellar electron density and distance. [DIRECTLY OBSERVED]
- **Polarization** — radio polarization reveals the magnetic field
  geometry and plasma properties. [DIRECTLY OBSERVED]

## 9. Experimental Methods

- **Radio timing** — coherent dedispersion, folding, and timing
  analysis; the standard method for pulsar detection and study.
- **Surveys** — blind searches for periodic signals in radio data;
  Fourier transforms and acceleration searches for binaries.
- **Multi-frequency observations** — simultaneous radio, optical,
  X-ray, and gamma-ray observations constrain the emission geometry.
- **Very Long Baseline Interferometry (VLBI)** — precise astrometry
  and parallax measurements.
- **Pulsar timing arrays** — cross-correlating timing residuals from
  many pulsars to detect nanohertz gravitational waves.
- **Gravitational wave follow-up** — targeted searches for pulsars
  in GW events.

## 10. Instrumentation and Measurement

- **FAST (Five-hundred-meter Aperture Spherical Telescope)** —
  world's largest single-dish radio telescope; discovering thousands
  of pulsars.
- **Parkes (Murriyang)** — prolific pulsar survey telescope.
- **Arecibo (decommissioned)** — discovered many millisecond
  pulsars before collapse in 2020.
- **CHIME** — Canadian Hydrogen Intensity Mapping Experiment;
  detecting fast radio bursts and pulsars.
- **MeerKAT, ASKAP** — next-generation radio interferometers.
- **Fermi LAT** — gamma-ray pulsar discovery and timing.
- **NICER** — X-ray timing of pulsars; mass–radius measurements.
- **LIGO/Virgo/KAGRA** — gravitational wave detection; pulsar
  searches in GW data.

## 11. Theoretical Models

- **Vacuum gap model** — Ruderman & Sutherland (1975); particles
  accelerated in a vacuum gap above the polar cap.
- **Space-charge-limited flow** — Arons & Scharlemann (1979);
  continuous flow of particles from the polar cap.
- **Outer gap model** — Cheng, Ho & Ruderman (1986); acceleration
  in the outer magnetosphere; explains gamma-ray emission.
- **Slot gap model** — Muslimov & Harding (2003); extension of the
  outer gap to the polar cap.
- **Force-free electrodynamics** — Contopoulos, Kalapotharakis &
  Kazanas (2014); self-consistent magnetosphere solution.
- **Particle-in-cell simulations** — first-principles plasma
  simulations of the magnetosphere (e.g., Philippov & Spitkovsky
  2018).
- **Population synthesis** — models of pulsar birth, evolution,
  and selection effects.

## 12. Important Discoveries

- **First pulsar (1967)** — PSR B1919+21; period 1.337 s.
- **Crab pulsar optical ID (1968)** — confirmed neutron star model.
- **Vela pulsar glitches (1969)** — revealed superfluidity.
- **First binary pulsar (1974)** — PSR B1913+16; Hulse & Taylor.
- **First millisecond pulsar (1982)** — PSR B1937+21; 1.558 ms.
- **PSR B1257+12 planets (1992)** — first exoplanets discovered,
  around a pulsar.
- **Double pulsar PSR J0737−3039 (2003)** — two pulsars in one
  binary; the best GR laboratory.
- **First gamma-ray pulsars (1990s)** — COS-B, EGRET, Fermi.
- **Pulsar timing array evidence for GWs (2023)** — NANOGrav,
  EPTA, PPTA reported evidence for nanohertz gravitational waves.
- **Fastest pulsar (2006)** — PSR J1748−2446ad at 1.396 ms.

## 13. Major Scientific Contributors

- **Jocelyn Bell Burnell** — discovered pulsars (1967).
- **Antony Hewish** — led the discovery team; Nobel 1974.
- **Thomas Gold** — proposed the rotating neutron star model.
- **Franco Pacini** — proposed rotating magnetized stars for the
  Crab.
- **Russell Hulse & Joseph Taylor** — discovered binary pulsars;
  Nobel 1993.
- **Joseph Taylor** — pulsar timing and GR tests.
- **Roger Blandford** — magnetosphere theory, pulsar winds.
- **Alice Harding** — gamma-ray pulsar models.
- **Victoria Kaspi** — pulsar populations, magnetars.
- **Maura McLaughlin** — pulsar surveys, nulling.
- **NANOGrav/EPTA/PPTA collaborations** — pulsar timing arrays.

## 14. Important Objects and Systems

- **PSR B1919+21** — the first pulsar; P = 1.337 s.
- **PSR B0531+21 (Crab)** — 33 ms; young, bright, glitching.
- **PSR B0833−45 (Vela)** — 89 ms; large glitches every ~2–3 yr.
- **PSR B1913+16** — Hulse–Taylor binary; P = 59 ms; GR tests.
- **PSR B1937+21** — first millisecond pulsar; P = 1.558 ms.
- **PSR B1257+12** — pulsar with planets; P = 6.2 ms.
- **PSR J0737−3039A/B** — double pulsar; two pulsars in one binary.
- **PSR J1748−2446ad** — fastest known pulsar; P = 1.396 ms.
- **PSR J1023+0038** — transitional millisecond pulsar.
- **PSR J0437−4715** — closest millisecond pulsar (~156 pc).
- **PSR B0950+08** — bright, nearby pulsar.
- **PSR B0329+54** — bright, well-studied pulsar.

## 15. Representative Case Studies

### 15.1 The Crab pulsar

The Crab pulsar (PSR B0531+21) is the remnant of SN 1054, observed
by Chinese astronomers. It has P = 33 ms, Ṗ = 4.2×10⁻¹³, B ~ 4×10¹² G,
and is the brightest radio pulsar. It glitches frequently and is a
prolific gamma-ray emitter. The Crab Nebula, powered by the pulsar
wind, is one of the best-studied objects in astrophysics. [DIRECTLY
OBSERVED]

### 15.2 The Vela pulsar and glitches

The Vela pulsar (PSR B0833−45) has P = 89 ms and glitches every
~2–3 years with Δν/ν ~ 10⁻⁶ — the largest regular glitches known.
The glitch sizes are remarkably regular, suggesting a well-defined
superfluid reservoir in the inner crust. Post-glitch recovery
constrains the coupling between the superfluid and the crust.
[OBSERVATIONALLY INFERRED]

### 15.3 PSR B1913+16: the Hulse–Taylor binary

The first binary pulsar, discovered in 1974, has P = 59 ms and orbits
a neutron star companion in a 7.75-hour orbit. Timing over decades
showed the orbital period decreasing exactly as predicted by
gravitational wave emission — the first indirect detection of GWs.
The system tests GR to ~0.1% precision. [MULTI-OBSERVATION
SUPPORTED]

### 15.4 PSR J0737−3039: the double pulsar

The only known double pulsar system: PSR J0737−3039A (P = 22.7 ms)
and PSR J0737−3039B (P = 2.77 s) orbit each other every 2.4 hours.
Both are pulsars, allowing tests of GR to ~0.05% precision — the
most stringent tests of any theory of gravity. The system will
merge in ~85 Myr. [MULTI-OBSERVATION SUPPORTED]

### 15.5 Pulsar planets

PSR B1257+12 has three confirmed planets (masses ~0.02, 4.3, 3.9
M⊕) discovered via timing variations in 1992 — the first exoplanets
found. The planets likely formed from a circumbinary disk after the
pulsar's supernova, or from a fallback disk. PSR J1719−1438 has a
possible "diamond planet" (ultra-low density). [DIRECTLY OBSERVED]

## 16. Current Research

- **Fast Radio Bursts (FRBs)** — some FRBs may be from pulsars or
  magnetars; the connection is being explored.
- **Pulsar timing arrays** — NANOGrav, EPTA, PPTA reported evidence
  for nanohertz gravitational waves from supermassive black hole
  binaries (2023); improving sensitivity.
- **Gamma-ray pulsars** — Fermi continues to discover pulsars;
  population studies constrain emission models.
- **Mode switching and nulling** — understanding the magnetospheric
  state changes.
- **Gravitational wave searches** — continuous waves from
  non-axisymmetric pulsars; targeted searches for young pulsars.
- **Pulsar kicks** — the origin of neutron star natal kicks
  (~200–500 km/s) affects binary evolution and pulsar populations.
- **Magnetar connection** — some pulsars show magnetar-like
  outbursts; the boundary between pulsars and magnetars is blurred.

## 17. Competing Theories

- **Emission mechanism** — coherent radio emission mechanism
  (curvature radiation, synchrotron maser, bunching) remains
  uncertain.
- **Magnetosphere structure** — vacuum gap vs space-charge-limited
  vs force-free; the exact geometry of the accelerator.
- **Glitch mechanism** — vortex unpinning vs crust cracking vs
  superfluid instability; the exact trigger is debated.
- **Pulsar winds** — the composition and energy budget of the
  pulsar wind nebulae.
- **Mode switching** — magnetospheric state changes vs intrinsic
  pulsar properties.
- **Pulsar kicks** — asymmetric supernova explosions vs binary
  disruption vs electromagnetic kicks.

## 18. Uncertainties and Observational Limitations

- **Distance measurements** — DM-based distances have ~20–30%
  uncertainties; parallax and association methods are better but
  limited.
- **Emission geometry** — the inclination angle α and viewing
  angle ζ are degenerate in many models.
- **Magnetic field strength** — B sinα is measured; sinα is unknown
  for most pulsars.
- **Glitch physics** — the superfluid reservoir size and vortex
  pinning strength are uncertain.
- **Selection effects** — surveys miss faint, scattered, and
  binary pulsars; the true population is larger.
- **Gravitational wave background** — the NANOGrav signal could be
  from SMBH binaries or other sources; confirmation needed.

## 19. Unsolved Problems

- **The coherent emission mechanism** — how is the radio emission
  produced? What determines the pulse profile?
- **The glitch trigger** — what causes sudden vortex unpinning?
  Why do some pulsars glitch and others don't?
- **The death line** — why do pulsars turn off? What determines the
  pulsar lifetime?
- **The pulsar wind** — what is the composition (pairs vs ions)
  and how is it accelerated?
- **Mode switching** — what triggers the state changes?
- **The nanohertz GW background** — is it from SMBH binaries or
  other sources?
- **Pulsar kicks** — what is the origin of the natal kick?
- **The magnetar connection** — are magnetars a separate class or
  extreme pulsars?

## 20. Interdisciplinary Relationships

- **Neutron star physics** — pulsars are the primary probe of
  neutron star structure, superfluidity, and magnetic fields.
- **General relativity** — binary pulsars test GR; pulsar timing
  arrays search for GWs.
- **Plasma physics** — the magnetosphere is a relativistic plasma
  laboratory.
- **Interstellar medium** — dispersion measures probe the Galactic
  electron density.
- **Nucleosynthesis** — pulsar winds may accelerate cosmic rays;
  some r-process elements may come from NS mergers.
- **Exoplanets** — pulsar planets are a unique class of exoplanets.
- **Gravitational wave astronomy** — pulsar timing arrays are a
  new GW detector.

## 21. Future Research Directions

- **SKA** — will discover ~10⁵ pulsars, enabling precision tests of
  gravity and the ISM.
- **Next-generation timing arrays** — improved sensitivity to
  nanohertz GWs; possible detection of individual SMBH binaries.
- **Multi-wavelength surveys** — combining radio, gamma-ray, and
  X-ray data for a complete pulsar census.
- **FRB connection** — are FRBs from pulsars, magnetars, or other
  sources?
- **Plasma simulations** — PIC simulations of the magnetosphere
  will reveal the emission mechanism.
- **Gravitational wave searches** — continuous waves from pulsars;
  post-merger remnant searches.

## 22. Comprehensive Synthesis

Pulsars are among the most remarkable objects in the universe:
rotating neutron stars that act as precision clocks, particle
accelerators, and gravitational wave detectors. Discovered in 1967,
they have revolutionized our understanding of neutron stars, general
relativity, and plasma physics. The lighthouse model — a tilted
magnetic dipole sweeping its beam across the sky — explains the
periodicity, while the magnetosphere physics determines the pulse
profile and emission mechanism. Pulsars span a wide range of
properties: from the 1.4 ms fastest pulsars to the 10 s slowest,
from 10⁸ G millisecond pulsars to 10¹³ G normal pulsars, and from
isolated to binary systems. Their timing stability rivals atomic
clocks, enabling tests of GR to unprecedented precision and the
detection of nanohertz gravitational waves. Glitches reveal
superfluidity; binaries reveal masses and relativistic effects;
gamma-ray emission reveals the outer magnetosphere. Pulsars are
multi-messenger objects — radio, optical, X-ray, gamma-ray, and
gravitational wave — and they will remain at the forefront of
astrophysics for decades to come.

## 27. Pulse profiles, polarization, and emission geometry

Observed pulse profiles are stable fingerprints of the emission
geometry: most pulsars show one or two components per rotation,
classified by Rankin (1983) into core and inner/outer cone types
(DIRECTLY OBSERVED; the conal geometry itself is OBSERVATIONALLY
INFERRED with model dependence). The linear polarization position
angle often sweeps through an S-curve across the profile, described by
the rotating-vector model (Radhakrishnan & Cooke 1969),

    tan(ψ − ψ₀) = sin α sin(φ − φ₀) / [sin ζ cos α − cos ζ sin α cos(φ − φ₀)]

where α is the magnetic inclination, ζ the viewing angle, and φ the
pulse phase. Fitting the S-curve yields α and ζ and constrains the
emission altitude r ≈ (1–10)% of the light-cylinder radius
R_LC = cP/(2π) via aberration/retardation (Dyks et al. 2004).
Emission mechanisms — coherent curvature radiation in "spark" gaps
(Ruderman & Sutherland 1975) vs. pair-starved or striped-wind models —
remain debated (CONTESTED); the pair multiplicity and gap physics are
the main open problems.

## 28. Glitches, timing noise, and the double pulsar

**Glitches** are sudden spin-ups Δν/ν ~ 10⁻⁹–10⁻⁶ followed by slow
recovery; the standard explanation is sudden unpinning and outward
motion of superfluid vortices in the crust, transferring angular
momentum to the solid crust (Anderson & Itoh 1975; ALPAR et al. 1984 —
THEORETICALLY DERIVED, OBSERVATIONALLY INFERRED). The Vela pulsar
glitches every ~2–3 yr with Δν/ν ~ 10⁻⁶; the Crab glitches are smaller
and show persistent shifts. **Timing noise** is red, stochastic
phase wander superposed on the spin-down, likely magnetospheric
(DIRECTLY OBSERVED; mechanism PRELIMINARY). Some pulsars exhibit
abrupt profile/state changes (Lyne et al. 2010), linking timing and
emission physics.

**The double pulsar** PSR J0737−3039A/B (Burgay et al. 2003; Kramer
et al. 2006) is a 22.7 ms + 2.77 s neutron-star binary with orbital
period 2.45 h and eccentricity e = 0.088. Its periastron advance of
16.88°/yr matches GR to ~0.05% after accounting for galactic
acceleration (Kramer et al. 2021; DIRECTLY OBSERVED), gravitational-
wave damping is measured from the orbital decay, and the system will
merge in ~85 Myr — a guaranteed LISA-band source decades before
coalescence (Mangiagli et al. 2020). It remains the most stringent
strong-field test of GR outside merging black holes.

## 29. Rotational evolution and braking

The canonical spin-down law for magnetic dipole braking is

    Ṗ = (8π² R⁶ B² sin²α)/(3 c³ I P)

so that the characteristic age τ_c = P/(2Ṗ) assumes n = 3 braking
index and birth period ≪ current period. Deviations n ≠ 3 (measured
for the Crab, n ≈ 2.5; Lyne et al. 2015) indicate additional torque
terms — particle winds, magnetic field growth/decay, or gravitational
waves (the latter negligible for normal pulsars but potentially
detectable for the most rapidly spinning ones; LIGO continuous-wave
upper limits constrain ellipticities ε ≲ 10⁻⁸). The magnetic field
inferred from timing, B ≈ 3.2×10¹⁹ √(P Ṗ) G, is a *surface dipole*
estimate; the true magnetospheric field structure and its evolution
over ~10⁷ yr remain poorly constrained (PRELIMINARY). Magnetars
(see magnetars.md) occupy the high-B, high-Ṗ tail of the same diagram
and demonstrate that field decay, not just spin-down, shapes the
population.

## 30. Pulsar timing arrays and nanohertz gravitational waves

Millisecond pulsars — spun up by accretion to P ~ 1–10 ms with very
low Ṗ — form the most stable known clocks in nature, with timing
stability rivaling atomic clocks over years (Lorimer & Kramer 2005;
DIRECTLY OBSERVED). Arrays of ~70–100 well-timed MSPs monitored for
decades by PTA collaborations (NANOGrav, EPTA/InPTA, PPTA, and the
combined IPTA) search for correlated timing residuals induced by a
stochastic gravitational-wave background. In 2023 the NANOGrav, EPTA
and PPTA collaborations reported evidence for a common-spectrum
nanohertz process consistent with a supermassive-black-hole binary
background (Agazie et al. 2023; Antoniadis et al. 2023;
Reardon et al. 2023; PRELIMINARY — the Hellings–Downs spatial
correlation expected for an isotropic GW background has been reported
at marginal significance by some groups and remains under active
verification). Continued timing will either confirm the correlation
signature or reveal systematic noise; either outcome reshapes the
expected SMBH merger population (see supermassive_black_holes.md).
## 23. Bibliography

### Books
- Lorimer, D. R., & Kramer, M. (2005). *Handbook of Pulsar
  Astronomy*. Cambridge University Press.
- Manchester, R. N., & Taylor, J. H. (1977). *Pulsars*. W. H.
  Freeman.
- Lyne, A. G., & Graham-Smith, F. (2012). *Pulsar Astronomy* (4th
  ed.). Cambridge University Press.

### Review Articles
- Lorimer, D. R. (2008). "Binary and millisecond pulsars."
  *Living Reviews in Relativity* 11, 8.
- Kaspi, V. M., & Kramer, M. (2016). "Pulsar astrophysics."
  *ARAA* 54, 117.
- Lyne, A. G. (2017). "The impact of pulsars." *PASA* 34, e056.
- Spitkovsky, A. (2008). "On the mechanism of coherent pulsar
  radio emission." *ApJ* 682, 923.
- Philippov, A. A., & Spitkovsky, A. (2018). "Ab initio pulsar
  magnetosphere: three-dimensional particle-in-cell simulations
  of axisymmetric pulsars." *ApJ* 855, 94.

### Original Papers
- Hewish, A., et al. (1968). "Observation of a rapidly pulsating
  radio source." *Nature* 217, 709.
- Gold, T. (1968). "Rotating neutron stars as the origin of the
  pulsating radio sources." *Nature* 218, 731.
- Pacini, F. (1967). "Energy emission from neutron stars." *Nature*
  216, 567.
- Ruderman, M. A., & Sutherland, P. G. (1975). "Theory of pulsars:
  polar caps, sparks, and coherent microwave radiation." *ApJ* 196,
  51.
- Arons, J., & Scharlemann, E. T. (1979). "Pair formation above
  pulsar polar caps: structure of the low altitude acceleration
  zone." *ApJ* 231, 854.
- Hulse, R. A., & Taylor, J. H. (1975). "Discovery of a pulsar in a
  binary system." *ApJ* 195, L51.
- Backer, D. C., et al. (1982). "A millisecond pulsar." *Nature*
  300, 615.
- Wolszczan, A., & Frail, D. A. (1992). "A planetary system around
  the millisecond pulsar PSR1257+12." *Nature* 355, 145.
- Kramer, M., et al. (2006). "Tests of general relativity from
  timing the double pulsar." *Science* 314, 97.
- NANOGrav Collaboration (2023). "The NANOGrav 15-year data set:
  evidence for a gravitational-wave background." *ApJ Letters*
  951, L8.

### Catalogues/Data Releases
- ATNF Pulsar Catalogue: https://www.atnf.csiro.au/research/pulsar/psrcat
- Fermi LAT pulsar catalog.
- NANOGrav, EPTA, PPTA data releases.

### Web Resources
- ATNF Pulsar Catalogue.
- LIGO/Virgo/KAGRA for GW searches.
- NANOGrav, EPTA, PPTA collaboration pages.

## 24. Glossary

- **Pulsar** — rotating, magnetized neutron star with pulsed emission.
- **Lighthouse model** — the rotating magnetic dipole model.
- **Light cylinder** — R_LC = cP/(2π); boundary of the magnetosphere.
- **Polar cap** — region near the magnetic pole where particles
  are accelerated.
- **Spin-down** — loss of rotational energy; Ṗ > 0.
- **Characteristic age** — τ_c = P/(2Ṗ); assumes dipole spin-down.
- **Dispersion measure** — DM = ∫ n_e dl; measures distance.
- **Glitch** — sudden spin-up; evidence for superfluidity.
- **Timing residual** — observed minus predicted pulse arrival
  time.
- **P–Ṗ diagram** — period vs period derivative; classification tool.
- **Magnetosphere** — region dominated by the pulsar's magnetic
  field.
- **Pulsar wind** — relativistic outflow beyond the light cylinder.
- **Nulling** — sudden cessation of emission.
- **Mode switching** — changes in pulse profile.

## 25. Equation and Symbol Index

- **P** — rotation period [s].
- **Ṗ** — period derivative [s/s].
- **ν** — spin frequency [Hz]; ν = 1/P.
- **ν̇** — frequency derivative [Hz/s].
- **B** — surface magnetic field [G]; B sinα measured.
- **α** — inclination angle between magnetic and rotation axes.
- **I** — moment of inertia ~10⁴⁵ g cm².
- **R** — neutron star radius ~10 km.
- **R_LC** — light cylinder radius = cP/(2π).
- **Ė** — spin-down luminosity = 4π²I Ṗ/P³.
- **τ_c** — characteristic age = P/(2Ṗ).
- **DM** — dispersion measure = ∫ n_e dl [pc cm⁻³].
- **Δt** — dispersion delay = 4.15×10⁶ DM (ν₁⁻² − ν₂⁻²) ms.
- **φ(t)** — pulse phase as a function of time.

## 26. Suggested Further Study

- Lorimer & Kramer (2005) *Handbook of Pulsar Astronomy*.
- Lyne & Graham-Smith (2012) *Pulsar Astronomy*.
- Kaspi & Kramer (2016) review for modern perspective.
- Related domains: 248_NEUTRON_STAR_STRUCTURE.md,
  250_MILLISECOND_PULSARS.md, 251_MAGNETARS.md,
  252_ACCRETING_NEUTRON_STARS.md, 24_GRAVITATIONAL_WAVES.

## 27. Pulsar glitches, timing noise, and tests of fundamental physics

Pulsar timing is not perfectly stable. Two phenomena limit the precision
with which pulsars can serve as clocks and probes of gravity: glitches
and timing noise. Glitches are sudden, unresolved spin-ups of the rotation
rate — fractional frequency increases Δν/ν ~ 10⁻⁹–10⁻⁶ occurring in
seconds to minutes, followed by exponential or linear recovery over days
to years. The leading explanation involves the neutron-star superfluid:
the inner crust contains a neutron superfluid whose quantized vortices
are pinned to nuclear lattice sites; as the star spins down, the
superfluid's angular velocity must decrease, but pinned vortices prevent
this until the Magnus force exceeds the pinning force, triggering an
avalanche of vortex unpinning that transfers angular momentum to the
crust and produces the observed spin-up [THEORETICALLY DERIVED,
MULTI-OBSERVATION SUPPORTED]. The Vela pulsar glitches roughly every two
years with Δν/ν ~ 2×10⁻⁶; the Crab pulsar glitches more frequently with
smaller amplitudes; and some magnetars show anti-glitches (sudden spin-downs)
whose origin is less clear.

Timing noise — stochastic, low-frequency wander in pulse arrival times
beyond the spin-down model — affects nearly all pulsars and is the
limiting factor for precision timing applications including pulsar timing
arrays. Its origin is uncertain: candidate mechanisms include torque
variations from magnetospheric state changes, superfluid vortex creep,
interstellar-medium propagation effects, and free precession of the
neutron star. Some pulsars show strong timing noise correlated with their
spin-down state or mode-changing behavior, suggesting a magnetospheric
origin; others show noise spectra consistent with internal superfluid
dynamics [CONTESTED]. Distinguishing these mechanisms is important because
timing noise can mimic or mask the stochastic gravitational-wave
background signal sought by pulsar timing arrays.

Pulsars also provide precision tests of general relativity and
alternative theories. The double pulsar PSR J0737−3039A/B — two neutron
stars, both pulsed, in a 2.4-hour orbit — provides the most stringent
tests of relativistic gravity in the strong-field regime: periastron
advance, Shapiro delay, gravitational redshift, and orbital decay due to
gravitational-wave emission all match general-relativistic predictions to
within ~0.01% or better [DIRECTLY OBSERVED]. Pulsar timing also constrains
the time variation of fundamental constants, the existence of scalar-tensor
deviations from general relativity (through the absence of dipolar
radiation in some systems), and the possible existence of ultralight
scalar fields that would produce periodic timing residuals. These tests,
combined with the neutron-star mass and radius measurements discussed in
the structure treatise, make pulsars unique laboratories for fundamental
physics.

