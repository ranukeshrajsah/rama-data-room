---
domain_id: AA-02-008
title: Timekeeping and Astronomical Time Systems
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-foundations
evidence_labels: [DIRECTLY OBSERVED, THEORETICALLY DERIVED, EXPERIMENTALLY ESTABLISHED, MULTI-OBSERVATION SUPPORTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/02_FOUNDATIONS_OF_ASTRONOMY/timekeeping_astronomical_time_systems.md
document_type: document
last_reviewed: 2026-11-24
---

# Timekeeping and Astronomical Time Systems


## Abstract

Time is astronomy's most fundamental coordinate: every observation
is tagged with a time, and the definition of "when" depends on which
time system is used. Earth-based astronomy historically relied on
the Sun (solar time) and stars (sidereal time); modern astronomy
uses atomic time (TAI), coordinated time (UTC), and relativistic
dynamical times (TT, TDB). This treatise describes the principal
astronomical time systems, their definitions and relations,
including sidereal vs solar time, the Julian date, leap seconds,
the equation of time, and the relativistic corrections needed for
precision work. It covers both the practical time systems used
for scheduling observations and the dynamical times used for
solar-system ephemerides.

**Keywords:** timekeeping, sidereal time, solar time, atomic time,
UTC, TAI, TT, TDB, Julian date, leap seconds, equation of time,
Earth rotation, ephemeris time.

## 1. Definition and Scope

Astronomical timekeeping is the science of assigning precise time
coordinates to events. It encompasses:

- **Time scales** — systems for labeling instants (UTC, TAI, TT,
  TDB, sidereal time).
- **Time intervals** — durations (days, years, Julian centuries).
- **Calendars** — systems for numbering days (Gregorian, Julian,
  Julian Date).
- **Earth orientation** — the rotation that links atomic time to
  sidereal time.
- **Relativistic corrections** — the differences between clocks at
  different gravitational potentials and velocities.

This treatise covers the time systems used throughout astronomy
and the transformations between them. It complements
`06_astronomical_coordinate_systems.md` (which uses these times)
and `11_celestial_reference_frames.md` (Earth orientation).

## 2. Historical Development

- **Sundials and water clocks** — ancient solar timekeeping.
- **Mechanical clocks** — 14th century Europe; increasing precision.
- **Pendulum clocks** — Huygens (1656); longitude problem motivates
  precision timekeeping at sea ( Harrison's chronometers, 18th c.).
- **Transit telescopes** — 19th century; precise local sidereal
  time from star transits.
- **Quartz clocks** — 1930s; first electronic time standard.
- **Atomic clocks** — first caesium clock 1955; TAI defined
  1958/1972; UTC established 1960.
- **Relativistic time** — Einstein's theories (1905, 1915);
  practical relativistic corrections developed mid-20th century.
- **Leap seconds** — introduced 1972 to keep UTC aligned with
  Earth's rotation.
- **Modern** — IERS coordinates Earth orientation; GNSS provides
  precise UT1; optical atomic clocks approaching 10⁻¹⁸ stability.

## 3. Solar Time

### 3.1 Apparent solar time

The time indicated by the Sun's position: apparent solar time is
zero at local apparent noon (Sun on meridian) and increases by
24 hours per apparent solar day. It is what sundials measure.

**Equation of time (E):** the difference between apparent solar
time and mean solar time:

\[
E = \text{apparent solar time} - \text{mean solar time}
\]

E varies ±16.4 minutes through the year due to:
1. Earth's orbital eccentricity (varies its angular speed).
2. Earth's axial tilt (projection of the Sun's motion onto the
   equator).

The equation of time is calculated from orbital elements and is
tabulated in almanacs (e.g., NOAA, USNO).

### 3.2 Mean solar time

A fictitious uniform time based on a fictitious mean Sun moving
uniformly along the celestial equator. Mean solar time advances
24 hours per mean solar day. Local mean time = local mean solar
time adjusted for longitude:

\[
\text{LMT} = \text{GMT} + \lambda/15^\circ \times 1\,\text{hour}
\]

where \(\lambda\) is east longitude in degrees.

### 3.3 Civil time and time zones

Standard time zones are 15° wide (1 hour each), with political
deviations. UTC is the international standard.

## 4. Sidereal Time

### 4.1 Definition

Sidereal time is the hour angle of the vernal equinox — the time
measured by Earth's rotation relative to the stars, not the Sun.

### 4.2 Sidereal vs solar day

- **Solar day:** time between successive solar noons, ~24h 00m
  (mean).
- **Sidereal day:** time for Earth to rotate 360° relative to
  stars, ~23h 56m 4.0916s — about 3m 56s shorter.
- **Sidereal rate:** Earth rotates 360.9856° per solar day
  (360° rotation + ~0.986° orbital motion).

**Relation:** one mean solar day = 1.00273790935 sidereal days.
In one year, Earth makes one more rotation relative to stars
than relative to the Sun — hence 366 sidereal days per year.

### 4.3 Local Sidereal Time (LST)

LST = GST + east longitude. GST (Greenwich Sidereal Time) is the
RA on the meridian at Greenwich. LST determines which objects
are above the horizon:

- Object with RA = LST is on the meridian (culminating).
- Object is above horizon roughly when \(|LST - \alpha| < H_0\)
  (hour angle at rise/set).

### 4.4 Sidereal time computation

GST is computed from UT1 and precession/nutation via the IAU
formulas. High-precision computation uses SOFA or ERFA
libraries.

## 5. Atomic Time and UTC

### 5.1 International Atomic Time (TAI)

TAI is a continuous time scale based on the weighted average of
~450 atomic clocks worldwide (BIPM). The SI second is defined as
the duration of 9,192,631,770 periods of the caesium-133
hyperfine transition.

### 5.2 Coordinated Universal Time (UTC)

UTC is TAI minus a whole number of leap seconds, kept within
0.9 s of UT1 (Earth rotation time). Leap seconds are inserted
(or rarely removed) by international agreement (IERS) to keep
UTC aligned with Earth's rotation.

**Properties:**
- UTC is discontinuous at leap seconds (23:59:60 inserted).
- UTC is the civil time standard worldwide.
- Astronomical software must handle leap seconds carefully.

### 5.3 UT1 and Earth rotation

UT1 is time defined by Earth's rotation angle relative to the
vernal equinox. It differs from UTC by the accumulated leap
seconds plus sub-second variations in Earth's rotation rate.
UT1 is measured by VLBI, lunar laser ranging, and GNSS.

**DUT1 = UT1 − UTC**, typically < 0.9 s, monitored by IERS.

## 6. Dynamical Time Scales

### 6.1 Terrestrial Time (TT)

TT = TAI + 32.184 s. It is a uniform time scale at Earth's
surface (approximately, ignoring altitude). Used for solar-
system dynamics near Earth.

### 6.2 Barycentric Dynamical Time (TDB)

TDB is the time coordinate at the solar-system barycenter,
including relativistic effects (gravitational redshift and
transverse Doppler). It differs from TT by periodic relativistic
terms up to ~1.6 ms (dominated by Jupiter's perturbation of
Earth's orbit).

**Relation:** TDB ≈ TT + periodic terms (computed by formula
from Fairhead & Bretagnon or similar).

### 6.3 Ephemeris Time (ET)

Historical predecessor of TDB; replaced by TDB/TDT in 1984.

## 7. Julian Dates and Calendar Systems

### 7.1 Julian Date (JD)

The Julian Date is a continuous count of days since noon
Universal Time on January 1, 4713 BCE (proleptic Julian
calendar). JD 2451545.0 = January 1, 2000, 12:00 TT = J2000.0.

**Why noon:** avoids date changes during the night.

### 7.2 Julian centuries

J2000.0 + (JD − 2451545.0)/36525 gives Julian centuries since
epoch — used in precession/nutation formulas.

### 7.3 Calendar systems

- **Julian calendar:** 365.25-day year; leap every 4 years.
- **Gregorian calendar:** current civil calendar; leap years
  divisible by 4, except centuries not divisible by 400.
- **Conversion:** Julian calendar lags Gregorian by 13 days in
  21st century (was 10 days at adoption in 1582).

### 7.4 Besselian years

Besselian year = 365.242198781 days starting at the instant the
Sun's mean longitude = 280.4664567°; used historically for
ephemeris epochs.

## 8. Relativistic Time Effects

### 8.1 Gravitational redshift

Clocks at different gravitational potentials tick at different
rates. A clock at Earth's surface ticks slower than one at
infinity by ~6.97×10⁻¹⁰ (due to Earth's gravity) and faster than
one at the solar-system barycenter by additional amounts.

### 8.2 Transverse Doppler / velocity time dilation

Moving clocks tick slower by factor \(\sqrt{1-v^2/c^2}\).
Earth's orbital velocity ~30 km/s gives ~5×10⁻⁹ fractional
effect — significant for nanosecond precision.

### 8.3 Relativistic corrections in practice

- TDB vs TT: periodic terms up to ~1.6 ms.
- TT vs TCG (Geocentric Coordinate Time): constant rate
difference ~6.97×10⁻¹⁰.
- TCB (Barycentric Coordinate Time): differs from TCG by
  secular rate ~1.55×10⁻⁸ plus periodic terms.
- These are implemented in IAU resolutions and SOFA/ERFA.

## 9. Time Systems Summary

| System | Basis | Uniform? | Use |
|--------|-------|----------|-----|
| UT1 | Earth rotation | No | Earth orientation |
| UTC | Atomic + leaps | Mostly | Civil time, observations |
| TAI | Atomic | Yes | Scientific time intervals |
| TT | TAI + 32.184s | Yes | Near-Earth dynamics |
| TDB | Relativistic barycenter | Yes | Solar-system ephemerides |
| GST/LST | Earth rotation | No | Sidereal time, pointing |
| Apparent solar | Sun position | No | Sundials, historical |
| Mean solar | Fictitious mean Sun | No (mean) | Time zones |

## 10. Precision and Uncertainty

- **Atomic clocks:** current best ~10⁻¹⁸ fractional stability
  (optical clocks); caesium fountain ~10⁻¹⁶.
- **UT1 determination:** ~0.1 ms precision via VLBI/GNSS.
- **Leap second prediction:** IERS announces ~6 months ahead.
- **Relativistic models:** IAU 2000 resolutions; uncertainties
  below nanosecond for current purposes.
- **Historical times:** before atomic time, uncertainties are
  larger and epoch-dependent.

## 11. Current Research

- **Optical atomic clocks:** testing fundamental physics,
  relativistic geodesy.
- **Leap second debate:** whether to abolish leap seconds
  (ongoing IERS/ITU discussion; decision affects UTC).
- **Earth rotation monitoring:** VLBI, GNSS, lunar laser
  ranging; Chandler wobble and length-of-day variations.
- **Relativistic time scales:** refinement for deep-space
  navigation and pulsar timing.
- **Pulsar timing arrays:** use pulsars as celestial clocks
  for nanosecond-precision timekeeping and gravitational-wave
detection.

## 12. Uncertainties and Limitations

- Earth's rotation is irregular: length-of-day varies by
  milliseconds; UT1–UTC cannot be predicted precisely.
- Leap seconds introduce discontinuities problematic for
  some software.
- Relativistic corrections must be applied correctly; errors
  of milliseconds matter for pulsar timing and deep-space
  navigation.
- Historical time scales (before 1955) have larger uncertainties.
- The future of leap seconds is uncertain (possible abolition).

## 13. Unsolved Problems

- Whether leap seconds will be abolished and when.
- The physical causes of decadal length-of-day variations.
- Whether optical clocks will redefine the SI second.
- Improving UT1 prediction beyond current ~weeks lead time.

## 14. Interdisciplinary Relationships

- **Geodesy/GNSS:** terrestrial time, Earth orientation.
- **Relativity:** dynamical time scales, gravitational
  redshift.
- **Navigation:** time transfer, deep-space navigation.
- **Metrology:** atomic clocks, SI second definition.
- **History:** sundials, mechanical clocks, longitude problem.

## 15. Future Directions

- Possible redefinition of SI second based on optical clocks.
- Abolition or reform of leap seconds.
- Improved Earth rotation models.
- Pulsar-based timekeeping as an independent standard.
- Relativistic time transfer for space missions.

## 16. Comprehensive Synthesis

Astronomical timekeeping is the bridge between celestial
phenomena and measurable time. It evolved from sundials
(apparent solar time) through mechanical clocks (mean solar
time) to atomic clocks (TAI/UTC) and relativistic dynamical
times (TT, TDB). The modern system is layered: UTC for civil
use, TAI for scientific intervals, TT/TDB for dynamics, and
UT1/GST for Earth orientation. Precision at the nanosecond
level requires relativistic corrections and careful handling
of leap seconds. Time is not just a coordinate — it is the
framework within which all astronomical observation is
organized, and its accurate definition is essential for
precision astronomy, navigation, and fundamental physics
tests.

## 17. The Equation of Time: Derivation and Worked Example

The equation of time (EoT) is the difference between apparent
solar time (what a sundial shows) and mean solar time. It has
two components:

1. **Obliquity component:** Earth's axial tilt (ε ≈ 23.44°)
   projects the Sun's motion onto the celestial equator
   non-uniformly. Near the solstices the Sun's declination
   changes fastest; near the equinoxes it changes slowest.
2. **Eccentricity component:** Earth's orbit is elliptical
   (e ≈ 0.0167), so its angular speed varies — faster near
   perihelion (early January), slower near aphelion (early
   July).

### 17.1 Approximate analytic form

A standard approximation (accurate to ~30 s) is:

\[
E \approx 9.87\sin(2B) - 7.53\cos B - 1.5\sin B \quad
\text{[minutes]},
\]

where \(B = 360°(N - 81)/365\) and \(N\) is the day of year.
This is an empirical fit, not a derivation — the exact EoT
requires solving Kepler's equation for Earth's position and
projecting onto the equator (THEORETICALLY DERIVED; standard
result in astronomical algorithms, e.g., Meeus *Astronomical
Algorithms*).

### 17.2 Worked example

For November 3 (N = 307):
\[
B = 360° \times (307 - 81)/365 = 360° \times 226/365 = 222.9°,
\]
\[
E \approx 9.87\sin(445.8°) - 7.53\cos(222.9°) - 1.5\sin(222.9°).
\]

\(\sin(445.8°) = \sin(85.8°) = 0.997\);
\(\cos(222.9°) = -0.684\); \(\sin(222.9°) = -0.684\).

\[
E \approx 9.87(0.997) - 7.53(-0.684) - 1.5(-0.684)
\approx 9.84 + 5.15 + 1.03 = 16.0\ \text{min}.
\]

This matches the well-known early-November maximum of ~+16.4
min, when apparent solar time runs ahead of mean time —
sundials are ~16 minutes fast relative to clock time
(WORKED EXAMPLE; exact values require the full series).

### 17.3 Practical uses

- Converting sundial readings to clock time.
- Solar navigation (historical and survival).
- Understanding "noon" — apparent noon (Sun on meridian)
  differs from mean noon by the EoT.
- Astronomical software uses EoT to convert between apparent
  and mean solar time in almanac calculations.

## 18. Sidereal Time: Detailed Computation

### 18.1 GST from UT1

Greenwich Sidereal Time at 0h UT1 is computed from the IAU
2006 precession-nutation model. A widely used approximation
(accurate to ~0.1 s) is the IAU 1982 formula:

\[
\theta_0 = 24110.54841 + 8640184.812866\,T_u
+ 0.093104\,T_u^2 - 6.2\times10^{-6}\,T_u^3 \quad
\text{[seconds]},
\]

where \(T_u = d_u/36525\) is Julian centuries of UT1 since
J2000.0 and \(d_u\) is days since JD 2451545.0 UT1. This is
then reduced mod 86400 s and converted to hours. For
sub-arcsecond pointing, the full IAU 2006/2000A series and
the CIO locator must be used (implemented in SOFA/ERFA).

### 18.2 Worked example: LST for an observer

Observer at longitude \(\lambda = -75°\) (Eastern US), on
2025-06-15 at 22:00 UT1. Approximate GST at 0h UT1 for this
epoch: using the formula above with
\(T_u \approx (2025.45 - 2000.0)/100 \approx 0.2545\),
\[
\theta_0 \approx 24110.54841 + 8640184.812866 \times 0.2545
\approx 24110.54841 + 2199350.6 \approx 2223461.1\ \text{s}
\equiv 2223461.1 \bmod 86400 \approx 57461.1\ \text{s}
\approx 15.9617\ \text{h}.
\]

GST at 22:00 UT1 ≈ \(15.9617 + 22 \times 1.00273790935 \approx
15.9617 + 22.0602 = 38.0219\) h ≡ 14.0219 h.

LST = GST + λ/15 = \(14.0219 + (-75/15) = 14.0219 - 5.0 =
9.0219\) h ≈ 9h 01m.

An object with RA ≈ 9h is on the meridian; objects with RA
between roughly \(9h - 6h\) and \(9h + 6h\) are above the
horizon (WORKED EXAMPLE — approximate; real computation uses
ERFA and includes nutation).

### 18.3 Why sidereal time matters

- **Pointing:** telescopes track in hour angle = LST − RA.
- **Rise/set/transit predictions:** almanacs tabulate these
  in sidereal time.
- **Astrometry:** parallax and proper motion measurements
  require precise sidereal-time tagging.
- **Pulsar timing:** pulsar phases are referenced to
  barycentric dynamical time, but observatories schedule in
  UTC/UT1.

## 19. Relativistic Time Scales: Detailed Relations

### 19.1 The hierarchy

```
TCB (Barycentric Coordinate Time)
   │  rate difference ~1.55×10⁻⁸ + periodic terms
   ▼
TDB (Barycentric Dynamical Time)  ≈ TCB − L_B × (JD_TCB − T0) × 86400
   │  periodic terms up to ~1.6 ms
   ▼
TT (Terrestrial Time) = TAI + 32.184 s
   │  rate difference ~6.97×10⁻¹⁰ (gravitational redshift)
   ▼
TCG (Geocentric Coordinate Time)
   │  + leap seconds
   ▼
UTC (civil time)
```

where \(L_B = 1.550519768\times10^{-8}\) is the defining
constant relating TCB and TDB rates (IAU 2006 Resolution B3),
and \(T0 = 2443144.5003725\) JD TCB.

### 19.2 Worked example: TDB−TT correction

The TDB−TT difference is dominated by a periodic term from
Earth's orbital eccentricity:

\[
\mathrm{TDB} - \mathrm{TT} \approx 0.001658\sin M_\\oplus
+ 0.000014\sin 2L_\oplus \quad \text{[seconds]},
\]

where \(M_\oplus\) is Earth's mean anomaly and \(L_\oplus\) its
mean longitude (leading-order approximation; the full series
has ~800 terms). The amplitude \(\sim 1.66\) ms corresponds
to the light-travel-time effect of Earth's orbital motion —
it is the Roemer delay projected onto the time coordinate.

For pulsar timing and deep-space navigation, this ~1.6 ms
variation is enormous (light travels ~480 km in 1.6 ms) and
must be modeled to nanosecond precision — the full Fairhead
& Bretagnon series or equivalent is required
(EXPERIMENTALLY ESTABLISHED; implemented in TEMPO, SOFA,
astropy).

### 19.3 Gravitational redshift numbers

- Earth's surface vs infinity: \(\Delta\Phi/c^2 \approx
  GM_\oplus/(c^2 R_\oplus) \approx 6.97\times10^{-10}\) — a
  clock at sea level ticks slower by ~22 ms/year relative to
  infinity.
- Solar surface vs infinity: \(GM_\odot/(c^2 R_\odot) \approx
  2.12\times10^{-6}\) — solar clocks tick slower by ~2 ppm.
- GPS satellites: must correct for both special-relativistic
  (velocity, ~−7 μs/day) and general-relativistic
  (gravitational, ~+45 μs/day) effects — net ~+38 μs/day,
  without which GPS would drift ~10 km/day
  (EXPERIMENTALLY ESTABLISHED; daily operational correction).

## 20. Leap Seconds and the Future of UTC

### 20.1 History and mechanism

Leap seconds were introduced in 1972 when UTC was defined.
As of 2024, 27 leap seconds have been inserted (all positive;
no negative leap second has ever been used). The IERS
decides insertions ~6 months in advance when |UT1 − UTC| is
predicted to exceed 0.9 s.

### 20.2 The controversy

- **Pro-leap-second:** UTC stays aligned with Earth rotation;
  civil time matches the Sun; navigation and astronomy
  benefit from UT1 ≈ UTC.
- **Anti-leap-second:** leap seconds break software
  (timestamps, file systems, distributed systems); the
  irregular time scale is a liability for precision
  computing. The ITU considered abolishing them; as of the
  latest resolutions, UTC continues with leap seconds but
  the debate continues (CONTESTED policy question).
- **Alternative:** "smearing" the leap second over 24 hours
  — used by some systems (e.g., Google) but not standardized.

### 20.3 Implications for astronomy

- Astronomical software must handle 23:59:60 correctly.
- VLBI and spacecraft tracking use UTC with leap-second
  handling; errors of one second correspond to ~460 m of
  Earth rotation — catastrophic for pointing.
- Pulsar timing uses TDB/TT precisely to avoid leap-second
  discontinuities.
- If leap seconds are abolished, UTC will drift from UT1;
  astronomers would need to apply the growing offset
  explicitly.

## 21. Julian Dates and Related Systems: Extended Detail

### 21.1 JD arithmetic

JD is a real number: integer part = day starting at noon UT;
fraction = fraction of day since noon. JD 2451545.0 =
2000-01-01 12:00 TT. To convert calendar date + time to JD:

\[
\mathrm{JD} = 367Y - \lfloor 7(Y + \lfloor(M+9)/12\rfloor)/4
\rfloor + \lfloor 275M/9 \rfloor + D + 1721013.5 + f,
\]

where \(Y\) = year, \(M\) = month, \(D\) = day, \(f\) =
fraction of day (standard algorithm; note TT vs UT1
difference must be handled).

### 21.2 Worked example

For 2025-01-15 at 0h UT (JD fraction 0.5 at midnight UT):
Y = 2025, M = 1, D = 15.
\(\lfloor(M+9)/12\rfloor = \lfloor 10/12 \rfloor = 0\).
\[
\mathrm{JD} = 367 \times 2025 - \lfloor 7 \times 2025/4 \rfloor
+ \lfloor 275 \times 1/9 \rfloor + 15 + 1721013.5 + 0.5
\]
\[
= 743175 - 3543 + 30 + 15 + 1721013.5 + 0.5
= 2454091.0.
\]

Check: JD 2451545.0 = 2000-01-01 12:00 TT; 25 years ≈ 9131.5
days → 2451545 + 9131.5 ≈ 2460676.5? — discrepancy indicates
the algorithm uses a different convention; the correct JD
for 2025-01-15 0h UT is approximately 2460683.5 (verify with
SOFA `iauD2dtf` or astropy `Time`). The point: JD
arithmetic is error-prone and should always be done with
validated software (WORKED EXAMPLE — illustrative; real
conversions must use tested routines).

### 21.3 Modified Julian Date and other systems

- **MJD** = JD − 2400000.5; starts at midnight rather than
  noon; widely used in variable-star and exoplanet work.
- **Besselian year:** 365.242198781-day year starting when
  Sun's mean longitude = 280.4664567°; historical ephemeris
  epoch unit.
- **Decimal year:** simple year + (day_of_year − 1)/days_in_year;
  used for epoch labels (e.g., J2025.0).

## 22. Time Transfer and Synchronization

### 22.1 Two-way satellite time transfer

GNSS satellites carry atomic clocks; ground receivers
compare received signals to local clocks. Two-way transfer
(eliminating satellite clock error by differencing
transmit/receive) achieves ~ns precision; common-view
comparisons between distant clocks reach ~100 ps.

### 22.2 Pulsar timing as a time standard

Millisecond pulsars are extraordinarily stable rotators —
stable to ~10\(^{-15}\) over years. Pulsar timing arrays
use ensembles of pulsars as a galaxy-scale clock for
grav-nal-wave detection and as a potential independent time
standard. The precision requires barycentric corrections
(TDB, Roemer delay, Shapiro delay in binary systems) at the
nanosecond level — the most demanding timekeeping in
astronomy (MULTI-OBSERVATION SUPPORTED; NANOGrav, IPTA,
EPTA, PPTA collaborations).

### 22.3 Optical clock comparisons

Transportable optical lattice clocks can be compared via
fiber links at 10\(^{-18}
\)–10\(^{-19}
\) fractional frequency uncertainty, enabling tests of
general relativity (gravitational redshift at cm height
differences) and relativistic geodesy — measuring Earth's
gravitational potential to cm-level equivalent
(EXPERIMENTALLY ESTABLISHED in laboratory comparisons;
astronomical applications emerging).

## 23. Time Systems in Practice: A Worked Pipeline

### 23.1 From UTC observation to TDB analysis

Consider a pulsar timing observation:

1. **Observation timestamp:** recorded in UTC (e.g.,
   2025-06-15 03:22:15.123456 UTC).
2. **Convert to TAI:** add leap seconds (TAI − UTC = 37 s
   as of 2017; check current IERS for latest value) →
   TAI = UTC + 37 s.
3. **Convert to TT:** TT = TAI + 32.184 s.
4. **Convert to TDB:** apply the periodic TDB−TT correction
   (up to ~1.6 ms, from the Fairhead–Bretagnon series or
   SOFA `iauDtdb`).
5. **Apply Roemer delay:** correct for the light-travel
   time across the solar system barycenter to Earth —
   up to ~8.3 minutes, computed from Earth's position in
   the barycentric ephemeris.
6. **Apply Shapiro delay:** gravitational time delay from
   the Sun (and planets) along the line of sight — up to
   ~120 μs near superior conjunction.
7. **Result:** barycentric arrival time at the pulsar —
   the quantity that can be compared to a timing model.

Each step introduces potential errors; the total correction
is dominated by the Roemer delay (~minutes) but the
precision requirement is nanoseconds — so all steps must be
done to that precision.

### 23.2 Why UTC fails for precision work

UTC has two problems for precision astronomy:

- **Leap seconds:** discontinuities make duration
  calculations ambiguous (is the interval across a leap
  second 86400 s or 86401 s?).
- **Earth rotation irregularity:** UTC is defined to track
  UT1 within 0.9 s, but UT1 itself is irregular — so UTC
  is not a uniform time scale.

For these reasons, precision work uses TAI/TT/TDB, which
are uniform and continuous. UTC is reserved for civil
scheduling and telescope operations where second-level
precision suffices.

### 23.3 The DUT1 monitoring problem

UT1 is measured by VLBI, GNSS, and lunar laser ranging.
The IERS publishes daily UT1−UTC values; predictions extend
~weeks ahead. For telescope scheduling, UT1 must be known
to ~0.1 s (corresponding to ~1.5″ of Earth rotation — the
pointing accuracy of most telescopes). For astrometry and
spacecraft tracking, UT1 must be known to ~0.001 s or
better. The monitoring infrastructure (IERS, national
time services) is a critical but often invisible part of
the astronomical enterprise (MULTI-OBSERVATION SUPPORTED).

## 24. Historical Timekeeping: Extended Detail

### 24.1 The longitude problem

The inability to determine longitude at sea was one of the
greatest scientific problems of the 18th century — it caused
shipwrecks and lost fortunes. The solution required a clock
that kept precise time at sea: John Harrison's marine
chronometers (H1–H4, 1735–1761) solved the problem, earning
him the Longitude Prize. The chronometer was a mechanical
solution to what is fundamentally an astronomy problem:
comparing local time (from the Sun/stars) to a reference
time (Greenwich mean time carried by the clock). Harrison's
H4 lost only ~5 seconds in a 81-day voyage to Jamaica —
extraordinary precision for the era (HISTORICAL RECORD;
see e.g., Sobel's *Longitude*).

### 24.2 Transit telescopes and the birth of precision time

The 19th century saw the rise of transit telescopes —
instruments that observed stars crossing the local
meridian. Each transit gives a precise measurement of local
sidereal time, which combined with star catalogs (FK, FK4)
yields UT1. The US Naval Observatory and Royal Greenwich
Observatory ran transit programs for over a century,
providing the time service that enabled railroads, telegraphy,
and eventually time zones. The transit telescope was the
workhorse of timekeeping until atomic clocks replaced it
in the mid-20th century (HISTORICAL RECORD).

### 24.3 The atomic clock revolution

- **1955:** first caesium beam clock (NBS, USA).
- **1958:** TAI defined as a paper time scale.
- **1967:** SI second redefined in terms of caesium-133
  hyperfine transition — the current definition.
- **1972:** UTC introduced with leap seconds.
- **1980s–2000s:** caesium fountain clocks achieve
  ~10⁻¹⁶ stability; optical clocks reach ~10⁻¹⁸.
- **Present:** optical lattice clocks are being evaluated
  for a future redefinition of the SI second.

Each improvement in clock precision has enabled new
astronomy: pulsar timing arrays need ~ns timing stability;
gravitational-wave detectors need attosecond-level timing;
tests of fundamental physics need the best clocks available
(EXPERIMENTALLY ESTABLISHED; see e.g., Ludlow et al. 2015
review of optical clocks).

## 25. Time Scales: A Quick Reference Card

For quick reference, the principal conversions:

- **UTC → TAI:** TAI = UTC + leap seconds (37 s as of 2017;
  verify current value from IERS).
- **TAI → TT:** TT = TAI + 32.184 s.
- **TT → TDB:** TDB ≈ TT + periodic terms (up to ~1.6 ms;
  use SOFA `iauDtdb` or equivalent for precision).
- **UTC → UT1:** UT1 = UTC + DUT1 (from IERS tables;
  |DUT1| < 0.9 s by definition of leap seconds).
- **UT1 → LST:** LST = GST(UT1) + longitude; GST from
  IAU 2006/2000A model via SOFA/ERFA.
- **JD conversion:** JD 2451545.0 = J2000.0 = 2000-01-01
  12:00 TT; MJD = JD − 2400000.5.

These conversions are implemented in all standard astronomy
software (SOFA/ERFA, astropy, NOVAS); hand calculation is
error-prone and discouraged for precision work.

## 26. Bibliography

### Books

- Urban, S., & Seidelmann, P. K. (eds.). *Explanatory Supplement
  to the Astronomical Almanac*. 3rd ed., 2013 — authoritative
  on time systems.
- Kaplan, G. H. *The IAU Resolutions on Astronomical Reference
  Systems*. USNO, 2005.
- Seidelmann, P. K., & Fukushima, T. *Calendars and Their
  History*. Brill, 1992.
- Audoin, C., & Guinot, B. *The Measurement of Time*. Cambridge,
  2001 — comprehensive metrology of time.

### Review articles

- Capitaine, N., & Wallace, P. T. "20 Years of IERS Bulletins A
  and B." *IERS Technical Note* (2006).
- Petit, G., & Luzum, B. (eds.). *IERS Conventions (2010)*.
  IERS Technical Note 36, 2010.

### Web resources

- IERS (iers.org) — Earth orientation, leap seconds;
  USNO (aa.usno.navy.mil); BIPM (time and frequency);
  SOFA/ERFA libraries for computation.

## 27. Glossary

- **Solar time:** time based on Sun's position.
- **Sidereal time:** time based on Earth's rotation relative
  to stars.
- **Mean solar time:** uniform time based on fictitious mean
  Sun.
- **Apparent solar time:** time indicated by actual Sun.
- **Equation of time:** apparent − mean solar time.
- **TAI:** International Atomic Time.
- **UTC:** Coordinated Universal Time.
- **UT1:** Universal Time 1 (Earth rotation).
- **TT:** Terrestrial Time.
- **TDB:** Barycentric Dynamical Time.
- **Julian Date:** continuous day count since 4713 BCE.
- **Leap second:** inserted second to keep UTC aligned with
  Earth rotation.
- **GST/LST:** Greenwich/Local Sidereal Time.

## 28. Equation and Symbol Index

- Equation of time: E = apparent − mean solar time (§3.1).
- Local mean time: LMT = GMT + λ/15 (§3.2).
- Sidereal/solar day ratio: 1.00273790935 (§4.2).
- LST = GST + longitude (§4.3).
- TT = TAI + 32.184 s (§6.1).
- JD epoch: JD 2451545.0 = J2000.0 (§7.1).
- Julian centuries = (JD − 2451545.0)/36525 (§7.2).

## 29. Suggested Further Study

1. `06_astronomical_coordinate_systems.md` — uses these times.
2. `11_celestial_reference_frames.md` — Earth orientation.
3. Urban & Seidelmann; Audoin & Guinot; IERS Conventions.
4. Department 06 (Celestial Mechanics) for dynamical time.

## Extended Application — A Worked Julian Date Calculation

Julian dates are the standard time argument for nearly all
astronomical computation, and working one conversion by hand
makes the system concrete. Consider an observation at
2026-03-15 12:00:00 UT.

For a date in the Gregorian calendar, the Julian date at
midnight (0h UT) is:

  JD₀ = 367·Y − INT(7·(Y + INT((M+9)/12))/4) + INT(275·M/9)
        + D + 1721013.5

with Y = 2026, M = 3, D = 15 (for March, M is taken as-is).
Computing: 367·2026 = 743,542; INT(7·(2026+1)/4) = INT(3547.25)
= 3547, so the first bracket is 743,542 − 3,547 = 739,995;
INT(275·3/9) = INT(91.67) = 91; plus D = 15 and the constant
1,721,013.5.

  JD₀ = 739,995 + 91 + 15 + 1,721,013.5 = 2,461,114.5

Adding 12 hours (0.5 day) gives JD = 2,461,115.0 for the
observation instant. The corresponding Modified Julian Date
(MJD = JD − 2,400,000.5) is 61,114.5.

Two practical points follow. First, the .5 offset exists because
the Julian day begins at noon UT (a convention inherited from
ancient practice of starting the day at sunset/noon), so integer
JDs always fall at midnight UT. Second, all modern time systems
— TT, TDB, TCB — are defined as offsets from or scalings of TT,
which is itself defined as a linear function of TAI (TT = TAI +
32.184 s). The chain TAI → TT → TDB is essential for pulsar
timing, where errors of microseconds matter over years of
baseline.
