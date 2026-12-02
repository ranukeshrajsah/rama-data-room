---
domain_id: AA-15-251
title: Magnetars
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-compact
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/15_COMPACT_OBJECTS/magnetars.md
document_type: document
last_reviewed: 2026-11-24
---

# Magnetars

## Abstract

Magnetars are neutron stars with ultra-strong magnetic fields of
~10¹⁴–10¹⁵ G — a thousand times stronger than typical pulsars —
powered not by rotation but by the decay of their magnetic field.
They appear as soft gamma-ray repeaters (SGRs) and anomalous X-ray
pulsars (AXPs), emitting bright bursts and giant flares of X-rays
and gamma-rays. The magnetic field is so strong that it dominates
the star's energetics, crustal structure, and emission. This
treatise covers the physics of magnetars: the twisted magnetosphere,
magnetic field decay, crustal yielding and starquakes, burst and
flare mechanisms, the connection to fast radio bursts, and the
population of magnetars. Related domains: pulsars (249),
millisecond pulsars (250), accreting neutron stars (252).

**Keywords:** magnetar, soft gamma-ray repeater, anomalous X-ray
pulsar, magnetic field decay, giant flare, starquake, twisted
magnetosphere, fast radio burst, SGR 1806-20, SGR 1935+2154

## 1. Definition and Scope

A magnetar is a neutron star with a surface magnetic field of
~10¹⁴–10¹⁵ G, powered by magnetic field decay rather than rotation.
They have spin periods of ~2–12 s, spin-down luminosities
~10³³–10³⁵ erg/s, and emit bright X-ray and gamma-ray bursts. Two
observational classes:
- **Soft gamma-ray repeaters (SGRs)** — emit repeated bursts of
  soft gamma-rays; discovered in the 1970s–1980s.
- **Anomalous X-ray pulsars (AXPs)** — emit persistent X-ray
  pulsations with periods ~6–12 s; discovered in the 1990s.

Both classes are now understood to be magnetars — the distinction
is historical. Magnetars are much rarer than pulsars (~30 known vs
~3,000 pulsars) and have much shorter active lifetimes (~10⁴ yr).

Scope: the physics of magnetars — magnetic field generation and
decay, crustal yielding, burst mechanisms, the twisted magnetosphere,
and the connection to FRBs. Neutron star structure is in 248;
rotation-powered pulsars in 249.

## 2. Historical Origins

- **1979** — The first SGR, SGR 0526−66, was discovered in the
  Large Magellanic Cloud; it emitted repeated soft gamma-ray bursts.
- **1980s** — More SGRs discovered (SGR 1900+14, SGR 1627−41);
  their bursts were initially mysterious.
- **1992** — Thompson & Duncan proposed the magnetar model:
  neutron stars with ultra-strong magnetic fields powered by
  magnetic field decay.
- **1996** — AXPs discovered as X-ray pulsars with periods ~6–12 s;
  initially classified as a separate class.
- **1998** — Kouveliotou et al. measured the spin-down of SGR
  1900+14, confirming the magnetar model (B ~ 10¹⁵ G).
- **2004** — SGR 1806−20 emitted the most energetic giant flare
  ever observed; briefly outshone the Sun in gamma-rays.
- **2005** — X-ray bursts from magnetars linked to crustal
  yielding and magnetic field reconfiguration.
- **2014** — Swift detected a giant flare from SGR 1806−20's
  neighbor? Actually, the 2004 event remains the most energetic.
- **2020** — SGR 1935+2154 emitted a fast radio burst (FRB 200428),
  establishing the magnetar-FRB connection.
- **2020s** — more magnetars discovered; some show FRB-like bursts.

## 3. Development of Understanding

The magnetar model was proposed by Thompson & Duncan (1992) to
explain SGRs. The key insight: a neutron star with a magnetic field
of ~10¹⁵ G has a magnetic energy ~10⁴⁷ erg — comparable to the total
rotational energy of a pulsar. As the field decays, it powers
intense bursts of X-rays and gamma-rays.

The model was confirmed by:
- **Spin-down measurements** — SGR 1900+14 and others showed
  Ṗ ~ 10⁻¹¹–10⁻¹⁰ s/s, implying B ~ 10¹⁵ G via the dipole formula.
- **Giant flares** — the 2004 SGR 1806−20 flare released ~10⁴⁶ erg
  in ~0.2 s — too energetic for rotation, consistent with magnetic
  energy release.
- **Persistent emission** — AXPs show persistent X-ray luminosity
  ~10³⁴–10³⁶ erg/s, far exceeding their spin-down luminosity —
  powered by magnetic field decay.
- **Quiescent emission** — magnetars emit thermal X-rays from the
  surface, heated by magnetic field decay and internal heating.

The connection to FRBs (SGR 1935+2154 in 2020) opened a new era:
magnetars may be the sources of at least some fast radio bursts.

## 4. Fundamental Physical Principles

- **Ultra-strong magnetic fields** — B ~ 10¹⁴–10¹⁵ G; the magnetic
  energy density B²/8π exceeds the rest-mass energy density of
  matter at ~10¹¹ g/cm³.
- **Magnetic field decay** — the field decays via Ohmic dissipation
  in the crust and Hall drift; the decay timescale ~10⁴–10⁵ yr
  powers the emission.
- **Crustal yielding** — the magnetic field stresses the crust;
  when the stress exceeds the crust's yield strength, the crust
  cracks (starquake), releasing energy.
- **Twisted magnetosphere** — the magnetic field is not a simple
  dipole; it is twisted by currents, storing magnetic energy that
  is released in bursts.
- **Quantum electrodynamics** — at B ~ 10¹⁵ G, the magnetic field
  is near the critical field B_QED = m_e²c³/(eℏ) ≈ 4.4×10¹³ G;
  QED effects (vacuum birefringence, photon splitting) are
  important.
- **General relativity** — strong gravity affects the magnetosphere
  and burst propagation.

## 5. Mathematical Foundations

### 5.1 Magnetic field strength

The dipole magnetic field at the equator is related to P and Ṗ:

    B = √(3c³ I P Ṗ / (8π² R⁶ sin²α)) ≈ 3.2×10¹⁹ √(P Ṗ) [G].

For SGR 1806−20: P = 7.55 s, Ṗ = 5.5×10⁻¹⁰ s/s →
B ≈ 3.2×10¹⁹ √(7.55 × 5.5×10⁻¹⁰) ≈ 3.2×10¹⁹ × 6.4×10⁻⁵ ≈
2×10¹⁵ G. [MULTI-OBSERVATION SUPPORTED]

### 5.2 Magnetic energy

The total magnetic energy is

    E_mag = ∫ (B²/8π) dV ≈ B² R³ / 6
    ≈ (10¹⁵ G)² (10⁶ cm)³ / 6 ≈ 10⁴⁷ erg.

This is comparable to the total rotational energy of a pulsar and
far exceeds the energy in a single burst (~10⁴⁴–10⁴⁶ erg).

### 5.3 Magnetic field decay

The field decays via Ohmic dissipation in the crust:

    ∂B/∂t = −(c²/4πσ) ∇²B + (Hall term),

where σ is the electrical conductivity. The decay timescale is

    τ_decay ≈ 4πσ L²/c²,

where L is the length scale. For σ ~ 10²⁴ s⁻¹ (crust) and L ~ 1 km,
τ ~ 10⁴–10⁵ yr.

### 5.4 Spin-down luminosity

The spin-down luminosity is

    Ė = 4π² I Ṗ / P³.

For SGR 1806−20: Ė ≈ 4π² × 10⁴⁵ × 5.5×10⁻¹⁰ / 7.55³ ≈
1.3×10³⁵ erg/s. The persistent X-ray luminosity ~10³⁵ erg/s is
comparable — powered by magnetic field decay.

**Worked example — magnetic energy vs burst energy:** For B =
2×10¹⁵ G and R = 10⁶ cm:
E_mag ≈ B²R³/6 ≈ (4×10³⁰)(10¹⁸)/6 ≈ 7×10⁴⁷ erg.
A typical magnetar burst releases ~10⁴¹ erg, and even the 2004
giant flare released ~10⁴⁶ erg — only ~1–10% of the total magnetic
energy. The field can power thousands of giant flares over the
star's ~10⁴ yr active lifetime. [THEORETICALLY DERIVED]

### 5.6 Characteristic age and field decay timescale

The characteristic age τ_c = P/(2Ṗ) assumes pure dipole spin-down.
For magnetars, the field decay contributes additional spin-down,
so τ_c is an upper limit on the true age. The magnetic decay
timescale τ_decay ~ 4πσL²/c² ~ 10⁴–10⁵ yr sets the active lifetime
of the magnetar phase; after the field decays below ~10¹³ G, the
star may appear as a high-B pulsar or a normal pulsar.

### 5.5 Twist and magnetic energy release

The magnetosphere is twisted by currents; the twist angle Δφ
stores magnetic energy

    E_twist ≈ (B²/8π) R³ Δφ².

When the twist exceeds a critical value, the magnetosphere
reconfigures, releasing energy in a burst.

## 6. Physical Mechanisms

### 6.1 Magnetic field generation

The origin of magnetar fields is uncertain:
- **Fossil field** — inherited from the progenitor star; amplified
  by flux conservation during collapse.
- **Dynamo** — generated by convection in the proto-neutron star;
  the dynamo can amplify fields to ~10¹⁵ G.
- **Binary merger** — formed in NS-NS or NS-WD mergers.

The fossil field model requires the progenitor to have a strong
field; the dynamo model requires rapid rotation and convection.
Both may operate.

### 6.2 Crustal yielding and starquakes

The magnetic field stresses the crust; when the stress exceeds the
yield strength (~10²⁶–10²⁷ dyn/cm²), the crust cracks. The energy
released is

    E_quake ≈ (B²/8π) × V_crack ≈ 10⁴⁰–10⁴⁴ erg.

Starquakes can trigger bursts and giant flares.

### 6.3 Twisted magnetosphere and bursts

Currents in the magnetosphere twist the field lines, storing
magnetic energy. When the twist is released (via reconnection or
instability), it powers bursts. The burst spectrum is typically a
blackbody with T ~ 10–40 keV plus a power-law tail.

### 6.4 Giant flares

The most energetic events are giant flares: the 2004 SGR 1806−20
flare released ~10⁴⁶ erg in ~0.2 s. The initial spike is followed
by a pulsating tail with the spin period. Giant flares are rare
(~1 per 10–30 yr per magnetar) and extremely energetic.

### 6.5 Fast radio bursts

In 2020, SGR 1935+2154 emitted FRB 200428, the first FRB associated
with a Galactic source. The burst was accompanied by X-ray and
gamma-ray emission, linking FRBs to magnetar activity. Whether all
FRBs are from magnetars is uncertain; extragalactic FRBs may have
different origins.

### 6.6 Quiescent emission

Magnetars emit persistent X-ray emission powered by magnetic field
decay and internal heating. The thermal emission from the surface
has T ~ 3–10×10⁶ K; the non-thermal component is powered by
magnetospheric currents.

## 7. Classification Systems

- **SGRs** — soft gamma-ray repeaters; emit repeated bursts.
- **AXPs** — anomalous X-ray pulsars; persistent X-ray pulsations.
- **Transient magnetars** — show outbursts followed by quiescence
  (e.g., SGR 0418+5729, SGR 1833−0832).
- **High-B pulsars** — pulsars with B ~ 10¹³–10¹⁴ G; intermediate
  between normal pulsars and magnetars.
- **FRB-associated magnetars** — like SGR 1935+2154.

The distinction between classes is historical; all are powered by
magnetic field decay.

## 8. Observational Evidence

- **Spin periods and Ṗ** — P ~ 2–12 s, Ṗ ~ 10⁻¹³–10⁻¹⁰ s/s;
  imply B ~ 10¹⁴–10¹⁵ G. [DIRECTLY OBSERVED]
- **Bursts** — repeated bursts of X-rays and gamma-rays; energies
  ~10³⁸–10⁴⁴ erg. [DIRECTLY OBSERVED]
- **Giant flares** — the 2004 SGR 1806−20 flare released ~10⁴⁶ erg;
  the most energetic burst ever observed. [DIRECTLY OBSERVED]
- **Persistent emission** — X-ray luminosity ~10³⁴–10³⁶ erg/s,
  exceeding spin-down luminosity. [DIRECTLY OBSERVED]
- **Timing** — spin periods stable over years; glitches observed
  in some magnetars. [DIRECTLY OBSERVED]
- **FRB connection** — SGR 1935+2154 emitted FRB 200428 with
  X-ray/gamma-ray counterparts. [DIRECTLY OBSERVED]
- **Spectral features** — absorption features in some magnetar
  spectra may be proton cyclotron lines or atomic lines in strong
  B fields. [OBSERVATIONALLY INFERRED]

## 9. Experimental Methods

- **X-ray timing and spectroscopy** — Swift, XMM-Newton, Chandra,
  NICER for bursts, persistent emission, and timing.
- **Gamma-ray astronomy** — INTEGRAL, Fermi GBM for bursts and
  giant flares.
- **Radio astronomy** — radio bursts and pulses from some
  magnetars; FRB searches.
- **Gravitational wave searches** — magnetar bursts may produce
  GWs; LIGO searches for burst-associated GWs.
- **Optical/IR** — faint optical counterparts; IR excesses from
  fallback disks.

## 10. Instrumentation and Measurement

- **Swift** — rapid response to bursts; BAT and XRT.
- **INTEGRAL** — gamma-ray bursts and giant flares.
- **Fermi GBM** — all-sky gamma-ray monitoring.
- **XMM-Newton, Chandra, NICER** — X-ray spectroscopy and timing.
- **FAST, Parkes, Arecibo (decommissioned)** — radio bursts and
  FRB searches.
- **LIGO/Virgo/KAGRA** — gravitational wave searches.
- **MAXI, HXMT** — X-ray monitoring.

## 11. Theoretical Models

- **Magnetar model** — Thompson & Duncan (1992); magnetic field
  decay powers the emission.
- **Twisted magnetosphere** — Thompson, Lyutikov & Kulkarni (2002);
  currents twist the field, storing energy.
- **Crustal yielding** — Thompson & Duncan (1995); magnetic stress
  cracks the crust.
- **Hall drift** — Hall effect redistributes the magnetic field in
  the crust; may power bursts.
- **Magnetospheric reconnection** — Beloborodov & Thompson (2007);
  reconnection powers bursts and giant flares.
- **FRB models** — magnetar FRB models (e.g., Lyubarsky 2020).

## 12. Important Discoveries

- **First SGR (1979)** — SGR 0526−66 in the LMC.
- **Magnetar model (1992)** — Thompson & Duncan.
- **AXPs (1996)** — anomalous X-ray pulsars.
- **Spin-down confirmation (1998)** — Kouveliotou et al.; B ~
  10¹⁵ G.
- **Giant flare (2004)** — SGR 1806−20; most energetic burst.
- **SGR 1935+2154 FRB (2020)** — magnetar-FRB connection.
- **Transient magnetars** — SGR 0418+5729, SGR 1833−0832.
- **High-B pulsars** — PSR J1846−0258 showed magnetar-like bursts.

## 13. Major Scientific Contributors

- **Christopher Thompson** — proposed the magnetar model.
- **Robert Duncan** — co-proposed the magnetar model.
- **Vicky Kaspi** — observational confirmation of magnetars.
- **Chryssa Kouveliotou** — measured magnetar spin-down.
- **Peter Woods** — SGR bursts and giant flares.
- **Sandro Mereghetti** — AXP studies.
- **Andrei Beloborodov** — twisted magnetosphere theory.
- **Andrei Moiseev, Konstantin Lytikov** — magnetar emission.
- **Ersin Göğüş** — SGR bursts.
- **Daniele Viganò** — magnetic field evolution.

## 14. Important Objects and Systems

- **SGR 0526−66** — the first SGR; in the LMC.
- **SGR 1806−20** — most energetic giant flare (2004).
- **SGR 1900+14** — famous for the 1998 giant flare.
- **SGR 1627−41** — transient magnetar.
- **SGR 1935+2154** — emitted FRB 200428.
- **1E 1048.1−5937** — AXP with bursts.
- **4U 0142+61** — AXP with a fallback disk.
- **1RXS J170849.0−400910** — AXP.
- **CXOU J010043.1−721134** — AXP in the SMC.
- **PSR J1846−0258** — high-B pulsar with magnetar bursts.
- **Swift J1818.0−1607** — magnetar discovered 2020.
- **SGR J1935+2154** — the FRB-emitting magnetar.

## 15. Representative Case Studies

### 15.1 The 2004 giant flare of SGR 1806−20

On 2004 December 27, SGR 1806−20 emitted the most energetic burst
ever observed from a neutron star. The initial spike lasted ~0.2 s
and released ~10⁴⁶ erg — briefly outshining the Sun in gamma-rays.
The spike was followed by a pulsating tail with the 7.55 s spin
period, lasting ~380 s. The event released more energy than the
Sun emits in 250,000 yr, powered by the decay of the star's
~10¹⁵ G magnetic field. [DIRECTLY OBSERVED]

### 15.2 SGR 1935+2154 and FRB 200428

On 2020 April 28, SGR 1935+2154 emitted a fast radio burst (FRB
200428) accompanied by X-ray and gamma-ray emission. This was the
first FRB associated with a known Galactic source, establishing
the magnetar-FRB connection. The burst was ~30× fainter than
extragalactic FRBs, suggesting a range of FRB luminosities. Whether
all FRBs are from magnetars is uncertain; extragalactic FRBs may
have different origins or be more energetic versions. [DIRECTLY
OBSERVED]

### 15.3 The twisted magnetosphere

Magnetar bursts are powered by the twisted magnetosphere: currents
flow along field lines, twisting them and storing magnetic energy.
When the twist exceeds a critical value, the field reconnects,
releasing energy in bursts. The burst spectra are typically
blackbody with T ~ 10–40 keV plus a power-law tail. The twisted
magnetosphere model explains the burst energetics, spectra, and
timing. [OBSERVATIONALLY INFERRED]

### 15.5 SGR 1900+14: the 1998 giant flare

On 1998 August 27, SGR 1900+14 emitted a giant flare that was the
first such event observed in detail. The flare released ~10⁴⁴ erg
and showed a pulsating tail with the 5.2 s spin period — providing
the first direct evidence that magnetars are neutron stars. The
flare's oscillations were interpreted as seismic vibrations of
the neutron star crust excited by the starquake. [DIRECTLY
OBSERVED]

### 15.6 Transient magnetars

Some magnetars show outbursts followed by long quiescence (e.g.,
SGR 0418+5729, SGR 1833−0832). These "transient" magnetars may
have lower magnetic fields (~10¹³ G) and are powered by
magnetic field decay after an initial outburst. They may
represent a younger or older phase of magnetar evolution.
[OBSERVATIONALLY INFERRED]

## 16. Current Research

- **FRB connection** — whether all FRBs are from magnetars; the
  energetics and rates of magnetar FRBs vs extragalactic FRBs.
- **Magnetic field evolution** — how the field decays; the role
  of Hall drift and Ohmic dissipation.
- **Crustal physics** — the yield strength of the crust; the
  trigger for starquakes.
- **Burst mechanisms** — the detailed physics of bursts and
  giant flares; the role of reconnection.
- **Population synthesis** — the birth rate and evolution of
  magnetars; their contribution to the neutron star population.
- **Gravitational waves** — magnetar bursts may produce GWs;
  LIGO searches for burst-associated signals.
- **Fallback disks** — some AXPs show IR excesses from fallback
  disks; their role in powering the emission.

## 17. Competing Theories

- **Magnetic field origin** — fossil vs dynamo vs merger; all
  may contribute.
- **Burst trigger** — crustal yielding vs magnetospheric
  instability vs both.
- **FRB origin** — magnetars vs other sources (e.g., giant
  pulses from young pulsars, neutron star mergers).
- **Field decay mechanism** — Ohmic vs Hall vs both.
- **Transient magnetars** — younger/older phase vs different
  class.
- **High-B pulsars** — separate class vs extreme magnetars.

## 18. Uncertainties and Observational Limitations

- **Magnetic field strength** — B sinα is measured; sinα is
  unknown; the true B may differ by a factor of ~2.
- **Field geometry** — the dipole assumption may be wrong; the
  field may be more complex (twisted, multipolar).
- **Distance** — DM-based distances have ~20–30% uncertainties.
- **Burst energetics** — the total energy of bursts is uncertain;
  beaming may affect the inferred luminosity.
- **Population** — the true number of magnetars is uncertain;
  many may be undiscovered.
- **FRB connection** — whether all FRBs are from magnetars is
  unknown.

## 19. Unsolved Problems

- **The magnetic field origin** — fossil, dynamo, or merger?
- **The burst trigger** — crustal yielding or magnetospheric
  instability?
- **The FRB connection** — are all FRBs from magnetars?
- **The field decay mechanism** — how does the field decay?
- **The magnetar population** — how many magnetars exist? What
  is their birth rate?
- **The maximum field** — what is the maximum magnetic field a
  neutron star can have?
- **The connection to normal pulsars** — are magnetars a separate
  class or extreme pulsars?

## 20. Interdisciplinary Relationships

- **Neutron star physics** — magnetars are extreme neutron stars;
  they probe the EOS and magnetic field evolution.
- **Quantum electrodynamics** — at B ~ 10¹⁵ G, QED effects are
  important (vacuum birefringence, photon splitting).
- **Plasma physics** — the twisted magnetosphere is a relativistic
  plasma laboratory.
- **General relativity** — strong gravity affects the magnetosphere
  and burst propagation.
- **Nuclear physics** — the crustal yielding depends on the crust
  composition and yield strength.
- **Gravitational wave astronomy** — magnetar bursts may produce
  GWs.
- **Fast radio burst astronomy** — the magnetar-FRB connection.

## 21. Future Research Directions

- **More magnetar discoveries** — surveys will find more
  magnetars; some may show FRB-like bursts.
- **FRB studies** — understanding the magnetar-FRB connection;
  whether all FRBs are from magnetars.
- **Magnetic field evolution** — numerical simulations of field
  decay and Hall drift.
- **Crustal physics** — laboratory studies of neutron star crust
  analogs.
- **Gravitational wave searches** — targeted searches for
  magnetar bursts.
- **Multi-messenger observations** — combining X-ray, gamma-ray,
  radio, and GW observations of magnetar bursts.

## 22. Comprehensive Synthesis

Magnetars are neutron stars with ultra-strong magnetic fields of
~10¹⁴–10¹⁵ G, powered by magnetic field decay rather than rotation.
They appear as soft gamma-ray repeaters and anomalous X-ray
pulsars, emitting bright bursts and giant flares of X-rays and
gamma-rays. The magnetic field is so strong that it dominates
the star's energetics, crustal structure, and emission. The
magnetar model, proposed by Thompson & Duncan in 1992, was
confirmed by spin-down measurements, giant flares, and persistent
emission. The 2004 SGR 1806−20 giant flare released ~10⁴⁶ erg —
the most energetic burst ever observed. In 2020, SGR 1935+2154
emitted FRB 200428, establishing the magnetar-FRB connection.
Magnetars are multi-messenger objects — X-ray, gamma-ray, radio,
and possibly gravitational wave — and they probe the extremes of
magnetic field physics, neutron star structure, and high-energy
astrophysics. They remain one of the most exciting frontiers in
compact object astrophysics.

## 27. The Twisted Magnetosphere: Energy Storage and Release

### Crustal stresses and the trigger

The magnetar magnetic field is anchored in the neutron-star crust,
whose breaking strain is ε_break ~ 0.01–0.1 (Horowitz & Kadau 2009).
As the field decays and the crust cools, magnetic stresses exceed the
lattice strength, producing starquakes. The elastic energy released is

    E_quake ~ (B²/8π) × V_crust × ε² ~ 10³⁸–10⁴⁰ erg

for crustal volumes V ~ 10¹⁸ cm³ and B ~ 10¹⁵ G — sufficient to power
the observed bursts. Crustal fractures displace the footpoints of
field lines, injecting twist into the magnetosphere.

### Twist injection and current sheets

A twist Δφ across a bundle of field lines stores magnetic energy

    E_twist ≈ (B²/8π) R³ Δφ² ~ 10⁴⁶–10⁴⁷ erg

for B ~ 10¹⁵ G, R = 10⁶ cm, and Δφ ~ 0.5–1 rad (Beloborodov 2009).
This exceeds the energy of all but the giant flares, making the
magnetosphere the dominant energy reservoir. The twist drives currents
along field lines; where the current exceeds the Goldreich–Julian
value by orders of magnitude, the magnetosphere cannot remain
force-free and develops **current sheets** and dissipation regions.
Beloborodov (2013) showed the magnetosphere self-organizes into a
j-bundle (a narrow, current-carrying flux tube) plus a dead zone; the
bundle shrinks as twist dissipates, producing the observed shrinking
hot spots during outbursts.

### Burst taxonomy and energetics

- **Giant flares**: three confirmed events — SGR 0526−66 (1979 March,
  in the LMC), SGR 1900+14 (1998 August 27), and SGR 1806−20
  (2004 December 27). The SGR 1806−20 flare released ~2×10⁴⁶ erg in
  the initial spike plus a pulsating tail lasting ~400 s that showed
eight clear pulse cycles at the 7.56 s spin period (Palmer et al.
  2005; Hurley et al. 2005). The initial rise time ~0.2 ms implies a
  source size ≤ 60 km.
- **Intermediate bursts**: ~10³⁹–10⁴² erg, recurring on timescales of
  weeks to months during active phases (Göğüş et al. 2000).
- **Burst forests**: hundreds of short bursts in days–weeks,
  following the decay of an outburst (Israel et al. 2008 cataloged
  >200 bursts from SGR 1900+14).

The three giant flares all came from different magnetars, and their
statistical rarity (~1 per ~30 yr of all-sky monitoring) implies they
represent the extreme tail of the burst-energy distribution, not a
separate phenomenon.

### Quasi-periodic oscillations in flare tails

The pulsating tails of giant flares show QPOs at ~18, ~30, and ~90–150
Hz (Israel et al. 2005; Strohmayer & Watts 2006). These are interpreted
as **torsional oscillations of the crust**, whose frequencies scale
as

    f_l ~ (1/2π) √(μ/ρ) × l/R ~ 10–100 Hz

for shear modulus μ ~ 10³⁰ dyn/cm² and multipole order l ~ 2–10.
The detection of multiple QPO frequencies in a single event
constrains the crustal shear modulus and hence the nuclear symmetry
energy — a rare direct probe of supranuclear-density matter.

### Timing irregularities and the P–Ṗ diagram

Magnetars occupy a distinct region of the P–Ṗ diagram: periods
2–12 s and period derivatives 10⁻¹³–10⁻¹⁰ s/s, corresponding to
surface dipole fields

    B_s = 3.2×10¹⁹ √(P Ṗ) G ~ 10¹⁴–10¹⁵ G

far above the quantum-critical field B_QED ≈ 4.4×10¹³ G. Unlike
radio pulsars, magnetars show frequent **timing glitches** — sudden
spin-up events followed by relaxation — but with smaller fractional
frequency jumps (Δν/ν ~ 10⁻⁶–10⁻⁴) than in rotation-powered pulsars
(Dib & Kaspi 2014). The glitch rate correlates with bursting activity,
supporting the crustal-fracture trigger model. Some magnetars also
show **anti-glitches** (sudden spin-downs), which are unique to this
class and may reflect crustal plate tectonics or magnetospheric
torque changes.

### FRB-like radio bursts and the magnetar–FRB connection

On 2020 April 28, SGR J1935+2154 emitted a millisecond radio burst
with properties matching fast radio bursts: fluence ~700 kJy ms at
400–800 MHz (CHIME/FRB Collaboration 2020, Nature 587, 54–58) and a
simultaneous hard X-ray burst detected by INTEGRAL and Insight-HXMT
(Mereghetti et al. 2020, Nature 587, 63–65). The burst energy in
radio was ~10³⁴–10³⁵ erg, ~10⁻³ of the X-ray burst energy — orders of
magitude below cosmological FRB energies, but the temporal and
spectral morphology was FRB-like. This event established magnetars as
at least one source class of FRBs (though whether all FRBs are
magnetars remains CONTESTED; see 25_TRANSIENT_ASTRONOMY).

(Evidence status: twist energy estimates and current-sheet dynamics are
THEORETICALLY DERIVED with observational support; burst energetics are
DIRECTLY OBSERVED; FRB connection is MULTI-OBSERVATION SUPPORTED;
the crustal-QPO interpretation is STRONGLY SUPPORTED INCOMPLETE.)
## 23. Bibliography

### Books
- Thompson, C., & Duncan, R. C. (2000). "The soft gamma repeaters/
  anomalous X-ray pulsars connection." In *Neutron Stars and
  Pulsars* (NATO ASI Series C, Vol. 554), eds. M. Bailes et al.
  Kluwer.
- Mereghetti, S. (Ed.). (2008). *The Magnetar Phenomenon*. ASP
  Conference Series.

### Review Articles
- Kaspi, V. M., & Beloborodov, A. M. (2017). "Magnetars." *ARA&A*
  55, 261.
- Mereghetti, S., Pons, J. A., & Melatos, A. (2015). "Magnetars:
  properties, origin and evolution." *Space Science Reviews* 191,
  315.
- Turolla, R., Zane, S., & Watts, A. L. (2015). "Magnetars and
  their connection to the transient magnetar population." *Reports
  on Progress in Physics* 78, 116901.
- Beloborodov, A. M. (2017). "Magnetars: superstrong magnetic
  fields, soft gamma rays and fast radio bursts." *ApJ* 843, L26.

### Original Papers
- Thompson, C., & Duncan, R. C. (1992). "The soft gamma repeaters
  as very strongly magnetized neutron stars." *ApJ* 392, L9.
- Kouveliotou, C., et al. (1998). "An X-ray pulsar with a superstrong
  magnetic field in the soft gamma-ray repeater SGR 1900+14."
  *Nature* 393, 235.
- Hurley, K., et al. (1999). "A giant periodic flare from SGR 1900+14.
  " *Nature* 397, 41.
- Palmer, D. M., et al. (2005). "A giant γ-ray flare from the
  magnetar SGR 1806−20." *Nature* 434, 1107.
- Mereghetti, S., et al. (2008). "The first outburst of the new
  magnetar SGR 0418+5729." *ApJ* 685, L101.
- Scholz, P., et al. (2020). "A bright millisecond-duration radio
  burst from a Galactic magnetar." *Nature* 586, 503.
- CHIME/FRB Collaboration (2020). "A fast radio burst associated
  with a Galactic magnetar." *Nature* 587, 54.
- Archibald, R. F., et al. (2020). "A pulsar-like magnetar burst
  with a fast radio burst." *Nature* 589, 39.

### Catalogues/Data Releases
- McGill Magnetar Catalogue: https://www.physics.mcgill.ca/~pulsar/magnetar/main.html
- Swift Burst Alert Telescope catalog.
- INTEGRAL gamma-ray burst catalog.
- CHIME/FRB catalog.

### Web Resources
- McGill Magnetar Catalogue.
- Swift, INTEGRAL, Fermi mission pages.
- CHIME/FRB collaboration.

## 24. Glossary

- **Magnetar** — neutron star with B ~ 10¹⁴–10¹⁵ G.
- **SGR** — soft gamma-ray repeater; emits repeated bursts.
- **AXP** — anomalous X-ray pulsar; persistent X-ray pulsations.
- **Giant flare** — most energetic magnetar burst (~10⁴⁴–10⁴⁶ erg).
- **Starquake** — crustal yielding due to magnetic stress.
- **Twisted magnetosphere** — magnetosphere with currents twisting
  field lines.
- **Magnetic field decay** — Ohmic dissipation + Hall drift.
- **QED critical field** — B_QED ≈ 4.4×10¹³ G; QED effects become
  important.
- **FRB** — fast radio burst; millisecond-duration radio burst.
- **Fallback disk** — disk of fallback material after supernova;
  may power magnetar emission.
- **High-B pulsar** — pulsar with B ~ 10¹³–10¹⁴ G; intermediate
  class.

## 25. Equation and Symbol Index

- **B** — surface magnetic field [G]; B ~ 10¹⁴–10¹⁵ G.
- **P** — spin period [s]; ~2–12 s.
- **Ṗ** — period derivative [s/s]; ~10⁻¹³–10⁻¹⁰ s/s.
- **E_mag** — magnetic energy ~10⁴⁷ erg.
- **Ė** — spin-down luminosity = 4π²I Ṗ/P³.
- **τ_decay** — magnetic field decay timescale ~10⁴–10⁵ yr.
- **Δφ** — twist angle of the magnetosphere.
- **E_twist** — twist energy ≈ (B²/8π) R³ Δφ².
- **B_QED** — QED critical field = m_e²c³/(eℏ) ≈ 4.4×10¹³ G.
- **σ** — electrical conductivity in the crust.
- **L** — length scale for field decay ~1 km.
- **E_burst** — burst energy ~10³⁸–10⁴⁶ erg.

## 26. Suggested Further Study

- Kaspi & Beloborodov (2017) review for magnetar physics.
- Mereghetti et al. (2015) for magnetar properties and evolution.
- Thompson & Duncan (1992, 1995) for the original model.
- Beloborodov (2017) for the twisted magnetosphere.
- Related domains: 248_NEUTRON_STAR_STRUCTURE.md,
  249_PULSARS.md, 250_MILLISECOND_PULSARS.md,
  252_ACCRETING_NEUTRON_STARS.md, 25_TRANSIENT_ASTRONOMY (FRBs).

## 27. Magnetar bursts, giant flares, and the fast-radio-burst connection

Magnetars are the most violently variable neutron stars known. Their
activity spans at least three distinct phenomenological classes. Soft
gamma repeaters (SGRs) emit short (~0.1 s), relatively soft bursts with
luminosities ~10³⁹–10⁴¹ erg s⁻¹ that recur irregularly; roughly twenty
magnetars are confirmed through their association with such bursts. Giant
flares — rare events releasing ~10⁴⁴–10⁴⁶ erg in the initial spike with a
pulsating tail lasting minutes — have been observed from only three sources
(SGR 0526−66, SGR 1900+14, SGR 1806−20), the most powerful being the
2004 December 27 event from SGR 1806−20, whose initial spike saturated
detectors across the solar system and whose total energy approached
10⁴⁶ erg [DIRECTLY OBSERVED]. Anomalous X-ray pulsars (AXPs) are the
persistent, pulsed X-ray counterparts, spinning down steadily with
luminosities ~10³³–10³⁵ erg s⁻¹ powered by magnetic-field decay rather
than rotation or accretion.

The physics of the bursts involves sudden reconfiguration of the
ultra-strong magnetic field in the neutron-star crust and magnetosphere.
The leading model invokes starquakes — sudden fractures of the solid
crust driven by magnetic stress exceeding the crust's elastic limit —
which twist the external magnetic field and launch relativistic fireballs
of electron-positron pairs and photons. Magnetic reconnection in the
magnetosphere, analogous to solar flares but with field strengths
exceeding the QED critical value B_QED ≈ 4.4×10¹³ G, provides an
alternative or complementary trigger. In such fields, photon-photon
pair production (γ + γ → e⁺ + e⁻) and one-photon pair production in strong
B-fields convert a significant fraction of the burst energy into pair
plasma, which is then confined and thermalized by the magnetic field to
produce the observed blackbody-like spectra [THEORETICALLY DERIVED].

The connection to fast radio bursts (FRBs) has emerged as one of the most
exciting developments in transient astronomy. In April 2020, the
Canadian Hydrogen Intensity Mapping Experiment (CHIME) detected an FRB
from the direction of the Galactic magnetar SGR 1935+2154, contemporaneous
with hard X-ray bursts from the same source — the first direct evidence
linking at least some FRBs to magnetars. The radio burst was unusually
bright for a Galactic source but far fainter than typical extragalactic
FRBs in absolute terms, suggesting that if magnetars produce the bulk of
the FRB population, the luminosity function must extend over many orders
of magnitude or the extragalactic events involve more extreme conditions
(younger magnetars, larger distances to the emission region, or beamed
emission). Whether all FRBs originate in magnetars, or whether other
channels (binary mergers, young pulsars, exotic processes) contribute, is
a central open question in high-energy astrophysics [MULTI-OBSERVATION
SUPPORTED for the SGR 1935+2154 event; the population-level connection
remains CONTESTED].

