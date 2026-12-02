---
domain_id: AA-GW-427
title: Neutrino Astronomy
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: gravitational_waves_specialist
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED, OBSERVATIONALLY INFERRED, SPECULATIVE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/24_GRAVITATIONAL_WAVES/neutrino_astronomy.md
document_type: document
last_reviewed: 2026-11-24
---

# Neutrino Astronomy

## Abstract

Neutrino astronomy is the study of the universe through neutrinos —
neutral, nearly massless particles that interact only via the weak
force and gravity, and therefore traverse cosmological distances and
dense environments unimpeded. Because neutrinos escape from the deep
interiors of stars, supernovae, and accreting black holes, they carry
information unavailable to photons. This treatise covers the physics
of neutrino oscillations, the detection principle (weak-interaction
reactions in enormous target volumes), the major source classes —
the Sun, core-collapse supernovae, cosmic-ray interactions, and
compact-object mergers — and the landmark detections that established
the field: the solar-neutrino problem and its resolution, SN 1987A's
neutrino burst, IceCube's discovery of high-energy astrophysical
neutrinos, and the TXS 0506+056 multi-messenger association. It also
covers the detector landscape (Super-Kamiokande, IceCube, ANTARES,
KM3NeT, Hyper-Kamiokande, DUNE, JUNO, and next-generation facilities)
and neutrino astronomy's role in multi-messenger science alongside
gravitational waves.

**Keywords:** neutrino oscillations, solar neutrinos, SN 1987A,
IceCube, Super-Kamiokande, high-energy neutrinos, PMNS matrix,
multi-messenger astronomy, neutrino detectors.

---

## 1. Definition and Scope

Neutrino astronomy is the detection and interpretation of neutrinos of
astrophysical origin. Neutrinos come in three flavors — electron
($\nu_e$), muon ($\nu_\mu$), and tau ($\nu_\tau$), plus their
antiparticles — and oscillate between flavors as they propagate [OBSERVATIONALLY INFERRED].
Astrophysical neutrinos span an enormous energy range: from ~0.1 MeV
solar pp-chain neutrinos to ~PeV (10¹⁵ eV) neutrinos from cosmic-ray
accelerators, over more than seven orders of magnitude in energy.

This treatise covers:

- neutrino physics: flavors, oscillations, masses, and detection;
- the major source classes and their neutrino emission;
- the detection technique (Cherenkov light in water/ice, scintillation,
  radiochemical methods);
- landmark detections and the solar-neutrino problem;
- the high-energy neutrino sky and IceCube;
- neutrinos in multi-messenger events (especially compact-object
  mergers);
- the detector landscape and future facilities.
- neutrino astronomy's relationship to gravitational-wave and
  electromagnetic multi-messenger science, treated in detail in
  `multimessenger_reconstruction.md` (AA-GW-428) and
  `multimessenger_cosmology.md` (AA-GW-430).

Out of scope: neutrino oscillation phenomenology in detail (covered in
particle-physics domains) and the GW side of multi-messenger events
(see `multimessenger_reconstruction.md`, AA-GW-428).

## 2. Neutrino Physics Essentials

### 2.1 Properties and the Standard Model

Neutrinos are neutral leptons that interact only via the weak
interaction and gravity. In the Standard Model they are massless, but
oscillation experiments prove they have tiny nonzero masses. They are
extremely penetrating: a ~MeV neutrino travels through ~light-years
of lead before interacting with appreciable probability. This makes
them unique messengers — they escape from stellar cores, supernova
engines, and relativistic jets that are opaque to photons — but also
makes them extraordinarily hard to detect.

### 2.2 Flavors and oscillations

Neutrinos are produced in flavor eigenstates ($\nu_e$, $\nu_\mu$,
$\nu_\tau$) but propagate as mass eigenstates ($\nu_1$, $\nu_2$,
$\nu_3$), related by the PMNS mixing matrix. The oscillation
probability between flavors depends on the mass-squared differences
$\Delta m^2_{ij}$ and the mixing angles. The solar and atmospheric
measurements give (approximate, current best-fit values; see
NuFIT/PDG for the latest):

$$\Delta m^2_{21} \approx 7.5\times10^{-5}\ \mathrm{eV}^2,\qquad
\Delta m^2_{31} \approx 2.5\times10^{-3}\ \mathrm{eV}^2$$

with mixing angles $\theta_{12} \approx 34°$, $\theta_{23} \approx
45°$, $\theta_{13} \approx 8.5°$. The sign of $\Delta m^2_{31}$
(normal vs. inverted mass ordering) is not yet determined — an open
problem being attacked by JUNO, DUNE, and atmospheric-neutrino
experiments. Neutrino masses are at most ~0.1–0.3 eV (cosmological
upper bound ~0.12 eV on the sum of masses, model-dependent).

The oscillation length in vacuum is

$$L_{osc} = \frac{4\pi E_\nu}{\Delta m^2 c^3} \approx
2.48\ \mathrm{m}\ \times \frac{E_\nu[\mathrm{GeV}]}{\Delta m^2[\mathrm{eV}^2]}$$

Worked example: for solar $^8$B neutrinos ($E_\nu \sim 10$ MeV) and
$\Delta m^2_{21} \approx 7.5\times10^{-5}$ eV²,
$L_{osc} \approx 2.48 \times 0.010 / 7.5\times10^{-5} \approx 330$ km —
comparable to the Earth–Sun distance, which is why solar neutrino
oscillation is a vacuum+MSW effect sensitive to the solar density
profile. For atmospheric neutrinos ($E_\nu \sim 1$ GeV) and
$\Delta m^2_{31} \approx 2.5\times10^{-3}$ eV², $L_{osc} \approx
1000$ km — comparable to atmospheric baselines, explaining the
zenith-angle-dependent deficit seen by Super-Kamiokande.

### 2.3 Detection channels

Neutrino detection relies on rare weak-interaction processes:

- **Charged-current (CC) interactions:** $\nu_e + n \to p + e^-$,
  $\nu_\mu + n \to p + \mu^-$, etc. The charged lepton carries most
  of the neutrino energy and produces Cherenkov light (in water/ice)
  or scintillation (in liquid scintillator).
- **Neutral-current (NC) interactions:** $\nu + N \to \nu + \text{hadrons}$;
  flavor-blind, produce hadronic cascades.
- **Inverse beta decay (IBD):** $\bar\nu_e + p \to e^+ + n$, the
  dominant channel for reactor and supernova $\bar\nu_e$ in
  scintillator detectors; gives a clean delayed-coincidence signature
  (prompt positron + delayed neutron capture).
- **Elastic scattering:** $\nu + e^- \to \nu + e^-$, used for solar
  neutrinos (directional information).
- **Glashow resonance:** $\bar\nu_e + e^- \to W^-$ at $E_\nu =
  M_W^2/2m_e \approx 6.3$ PeV — a smoking-gun channel for ultrahigh-
  energy antineutrinos; IceCube has reported candidate events [SPECULATIVE].
- **Neutrino–nucleus coherent elastic scattering (CEvNS):** low-
  energy, flavor-blind, important for supernova and reactor neutrinos
  in large detectors.

### 2.4 Historical development

The neutrino was hypothesized by Wolfgang Pauli in 1930 to explain the
continuous beta-decay spectrum (energy conservation appeared violated);
Fermi developed the theory in 1934. It was detected in 1956 by Cowan
and Reines using a nuclear reactor antineutrino source — a landmark
that earned the 1995 Nobel Prize. Neutrino astronomy proper began with
the solar-neutrino experiments of the 1960s (Davis's Homestake) and
the 1987A burst, which proved neutrinos carry information from cosmic
sources. The field was transformed by Super-Kamiokande's atmospheric
oscillation discovery (1998) and IceCube's high-energy neutrino sky
(2013).

## 3. Solar Neutrinos

### 3.1 The solar-neutrino problem

The Sun produces energy by the pp-chain and CNO cycle, emitting
neutrinos as byproducts. Raymond Davis's Homestake experiment (1968)
first measured the solar neutrino flux and found roughly one-third of
the flux predicted by the Standard Solar Model — the "solar
neutrino problem." Subsequent experiments (Kamiokande, Super-Kamiokande,
SAGE, GALLEX/GNO, Borexino) confirmed the deficit. The resolution
(Nobel Prize 2002, Davis and Koshiba) was neutrino oscillation: the
Sun produces only $\nu_e$, but they oscillate to $\nu_\mu$/$\nu_\tau$
en route, and most early detectors were sensitive mainly to $\nu_e$.
The Sudbury Neutrino Observatory (SNO, 1999–2006), using heavy water,
measured all three flavors via NC interactions and confirmed that the
total flux matched solar-model predictions — proving oscillation and
validating the Standard Solar Model.

### 3.2 Precision solar neutrinos

Borexino measured the full pp-chain spectrum (pp, pep, $^7$Be,
$^8$B, CNO) with unprecedented precision, and the CNO neutrino
measurement (2020) provided the first direct detection of CNO-cycle
neutrinos — a milestone in stellar physics. Super-Kamiokande and
SNO continue to refine $^8$B and hep measurements. These experiments
constrain both solar physics (core temperature, metallicity,
oscillation parameters) and neutrino physics.

## 4. Core-Collapse Supernovae: SN 1987A

### 4.1 The event

SN 1987A, a core-collapse supernova in the Large Magellanic Cloud
(~50 kpc), was observed on February 23, 1987. Hours before the optical
brightening, a burst of neutrinos was detected:

- **Kamiokande II:** ~11 events over ~12 s
- **IMB:** ~8 events
- **Baksan:** ~5 events

Total ~24 neutrinos over ~12 seconds — the first detection of
neutrinos from beyond the Solar System and a direct confirmation that
core collapse is powered by gravitational binding energy released
mostly as neutrinos (the "neutrino burst"). The ~12 s duration and
energies (~10–40 MeV) matched theoretical predictions of the cooling
of the newly formed proto-neutron star.

### 4.2 Physics extracted

SN 1987A established: (i) neutrinos carry the bulk of the collapse
energy (~10⁵³ erg); (ii) the neutrino burst precedes the optical
signal (neutrinos escape immediately; photons diffuse out over
hours); (iii) constraints on neutrino mass (~<20 eV from the burst
spread — now superseded by oscillation bounds); (iv) confirmation of
the basic core-collapse picture. It remains the only confirmed
extragalactic supernova neutrino detection; the next Galactic
supernova will be a far richer event for the current generation of
large detectors.

### 4.3 Future supernova neutrino astronomy

Super-Kamiokande (50 kt water Cherenkov), Hyper-Kamiokande (planned,
~260 kt — the next-generation water Cherenkov), IceCube (which detects
supernova neutrinos via a collective rise in the single-photoelectron
rate across the whole array), JUNO and DUNE (large liquid-scintillator
and liquid-argon detectors), and KamLAND will together observe the
next Galactic supernova with tens of thousands of events — enabling
tomography of the collapse, neutron-star formation, and possibly
detection of the neutronization burst and accretion-phase features.

### 4.4 What a future Galactic supernova will deliver

A core-collapse supernova in the Milky Way (expected roughly once per
century, though the rate is uncertain) would be a transformational
multi-messenger event. The neutrino burst would arrive hours before the
optical light, providing an early warning (via SNEWS) that lets
astronomers point every telescope at the event. Current detectors would
collect tens of thousands of events:

- **Super-K / Hyper-K:** tens of thousands of $\bar\nu_e$ via IBD and
  elastic scattering, with energy and time resolution sufficient to
  resolve the neutronization burst, accretion phase, and cooling tail [DIRECTLY OBSERVED].
- **IceCube:** a collective rise in the single-photoelectron rate
  across ~5,000 DOMs — not individual events but a statistical excess
  over ~10 s, providing a robust, background-free detection and a
  measurement of the total energy.
- **KM3NeT, P-ONE, Baikal-GVD:** complementary northern-sky coverage.
- **JUNO, DUNE:** high-statistics spectra; DUNE's liquid-argon TPC
  offers excellent energy resolution for the neutronization burst's
  $\nu_e$ component.

The combination would allow reconstruction of the proto-neutron-star
cooling curve, the equation of state, neutrino oscillation effects in
the dense medium (MSW resonances), and the neutron-star vs. black-hole
remnant question — one of the most information-rich events in
astrophysics.

### 4.5 Detection methods for supernova neutrinos

Supernova neutrinos (~10 MeV) are detected via several channels in
different media:

- **Water/ice Cherenkov:** $\bar\nu_e$ via IBD produces a positron
  that emits Cherenkov light, plus a delayed neutron capture on
  protons (or Gd in Super-K's dissolved-gadolinium phase) giving a
  clean delayed coincidence. $\nu_e$ via CC on $^{16}$O produces an
  electron plus nuclear de-excitation gamma rays — the "neutronization
  burst" signature.
- **Liquid scintillator:** IBD with excellent energy resolution and
  efficient neutron tagging (KamLAND, Borexino, JUNO).
- **Liquid argon TPC:** $\nu_e$ CC on $^{40}$Ar with superb energy and
  vertex resolution — DUNE's specialty; also sensitive to the
  neutronization burst.
- **Coherent elastic scattering (CEvNS):** flavor-blind, low-energy,
  now observed in reactor experiments; relevant for future supernova
  detection in low-threshold detectors.

The diversity of detection channels across detectors is what makes a
future Galactic supernova so rich: each technology probes a different
neutrino flavor and energy regime, allowing flavor-resolved
spectroscopy of the collapse.

## 5. High-Energy Neutrino Astronomy and IceCube

### 5.1 The IceCube discovery

IceCube, a cubic-kilometer neutrino detector embedded in Antarctic
ice at the South Pole, began full operation in 2011. In 2013 it
reported the first detection of a diffuse flux of high-energy
astrophysical neutrinos — neutrinos with energies from ~10 TeV to
~PeV, far above atmospheric backgrounds. The flux is isotropic on the
sky, implying extragalactic origins. This opened the field of
high-energy neutrino astronomy.

### 5.2 Source identification: TXS 0506+056

The landmark source identification came in 2017: IceCube detected a
~290 TeV neutrino (IceCube-170922A) coincident in direction and time
with a gamma-ray flare from the blazar TXS 0506+056, a known
very-high-energy gamma-ray emitter ~1.5 billion light-years away.
The coincidence, at ~3σ significance, was the first evidence linking
a high-energy neutrino to a specific astrophysical source — strongly
suggesting that blazars (and specifically this flaring state) accelerate
protons to PeV energies. A later archival search found a 2014–2015
neutrino excess from the same source's direction, strengthening the
association. The result is labeled STRONGLY SUPPORTED INCOMPLETE:
it is compelling but not a definitive, unambiguous proof that blazars
are the dominant source of the diffuse flux.

### 5.3 Other source searches

IceCube has searched for neutrino emission from many source classes:

- **Gamma-ray bursts (GRBs):** stacking analyses of hundreds of GRBs
  found no significant neutrino excess — constraining models in which
  GRBs are the dominant sources of ultra-high-energy cosmic rays.
- **Tidal disruption events (TDEs):** a possible neutrino association
  with the TDE AT2019dsg was reported (2021), again suggestive but not
  definitive.
- **Star-forming galaxies and the diffuse flux:** the isotropy of the
  diffuse flux suggests a dominant extragalactic contribution, with
  possible contributions from starburst galaxies, blazars, and other
  source classes.
- **The Galactic plane:** IceCube has detected a diffuse Galactic
  neutrino excess (2023) consistent with cosmic-ray interactions in
  the Milky Way — the first resolved Galactic neutrino sky.

### 5.4 Worked example: why so few events

The tiny neutrino cross-section makes detection volumes enormous [DIRECTLY OBSERVED].
For a ~10 MeV supernova neutrino, the CC cross-section on a nucleon
is roughly $\sigma \sim 10^{-44}$–$10^{-43}$ cm² (it scales roughly
as $E_\nu^2$). A water Cherenkov detector of mass $M$ contains
$N \sim (M/m_p)\times(	ext{nucleons per }\mathrm{H_2O})$ targets;
for Super-K's 50 kt, $N \sim 3\times10^{33}$ nucleons. The expected
event count from a fluence $F$ (neutrinos per cm²) is

$$N_{events} \sim N\,\sigma\,F \sim 3\times10^{33}\times10^{-43}
\times F \sim 3\times10^{-10}\,F$$

SN 1987A delivered $F \sim 10^{10}$–$10^{11}$ neutrinos cm⁻² at Earth
(≈10⁵³ erg spread over ~10 MeV neutrinos at ~50 kpc), giving of order
a few events per kiloton-scale detector — exactly the ~11 events seen
by Kamiokande II. This illustrates why supernova neutrino astronomy
requires megaton-class detectors (Hyper-K, DUNE, JUNO) for precision,
and why high-energy (TeV–PeV) neutrino astronomy requires cubic-
kilometer volumes: at PeV energies $\sigma$ is ~$10^{-35}$ cm² but
the required target is correspondingly vast because the fluxes are
utterly tiny.

### 5.5 The flavor composition at Earth

Astrophysical neutrino sources produce neutrinos via pion decay:
$\pi^+ \to \mu^+ + \nu_\mu$, then $\mu^+ \to e^+ + \nu_e + \bar\nu_\mu$,
giving an initial flavor ratio at production of roughly
$(\nu_e:\nu_\mu:\nu_\tau) \approx (1:2:0)$ (or $(1:1:1)$ after
full pion/muon decay chains in some models). After oscillation over
astronomical baselines, the flavors mix toward roughly equal
proportions — $(1:1:1)$ — at Earth for standard three-flavor
oscillation. IceCube's shower-to-track ratio and the measured flavor
composition are consistent with this expectation, though precision is
limited. Deviations would signal new physics (e.g., neutrino decay,
sterile neutrinos, or nonstandard interactions) — an active test.

### 5.6 Detection principle at high energy

At TeV–PeV energies, neutrinos interact in the ice via CC interactions
producing muons that travel kilometers and emit Cherenkov light,
creating long "tracks" pointing back to the source (angular resolution
~0.5–1° at PeV). Lower-energy interactions produce spherical
"cascades" with poorer angular resolution but full energy containment.
IceCube's effective area grows with energy, reaching ~km² at PeV;
KM3NeT/ARCA in the Mediterranean will provide complementary northern
sky coverage, and IceCube-Gen2 (planned, ~8 km³) will improve
sensitivity by an order of magnitude.

## 6. Neutrinos in Compact-Object Mergers

### 6.1 The expectation

Binary neutron-star mergers are expected to produce a burst of
neutrinos during the merger and post-merger phases — the merger ejects
neutron-rich matter that undergoes rapid neutron capture (r-process)
nucleosynthesis, and the remnant (a hypermassive neutron star or black
hole) cools by neutrino emission. The expected neutrino fluence at
40 Mpc is roughly ~10⁻⁴–10⁻² erg cm⁻² spread over tens of MeV —
detectable in principle by the large supernova detectors but marginal [DIRECTLY OBSERVED].

The detection prospects can be estimated with the same counting
argument as SN 1987A: a typical BNS merger radiates ~10⁵³ erg in
neutrinos, but spread over only ~10 MeV each and at ~10⁷ times the
distance of a Galactic supernova, so the fluence at Earth is many
orders of magnitude lower than for SN 1987A. For GW170817 at ~40 Mpc,
the predicted event count in a megaton-class detector was of order a
few to a few tens — right at the threshold of detectability, which is
why the null result was unsurprising and why a factor-of-ten improvement
in detector mass (Hyper-K, DUNE) is needed for routine BNS neutrino
detection. By contrast, a BNS merger in the Milky Way or Local Group
would yield thousands of events and be unambiguous.

### 6.2 GW170817: the null result

During GW170817, IceCube, ANTARES, and other neutrino detectors
searched for coincident neutrinos and found none — setting upper
limits on the neutrino fluence that were consistent with but did not
strongly constrain theoretical models. The null result was itself
informative: it ruled out the most optimistic neutrino-emission
scenarios and demonstrated the operational readiness of neutrino
detectors for multi-messenger follow-up. (A low-significance, delayed
candidate was discussed but not claimed.)

### 6.3 NSBH and future prospects

For neutron-star–black-hole mergers and future nearby BNS mergers,
the combination of GW localization and neutrino non-detection or
detection will constrain the remnant fate (prompt collapse vs.
supramassive NS vs. stable NS) and the r-process ejecta. Next-generation
neutrino detectors (Hyper-K, DUNE, JUNO) will improve sensitivity to
the MeV burst by an order of magnitude, making the next Galactic or
very-nearby extragalactic BNS a realistic multi-messenger neutrino
event.

## 7. The Detector Landscape

### 7.1 Operating detectors

- **Super-Kamiokande** (Japan, 50 kt water Cherenkov): solar,
  atmospheric, supernova, and long-baseline neutrino oscillations;
  Nobel Prize 2015 (Kajita) for atmospheric oscillations.
- **IceCube / IceCube-DeepCore** (South Pole, ~1 km³ ice): high-energy
  astrophysical neutrinos; also atmospheric and solar neutrinos.
- **ANTARES** (Mediterranean, decommissioned ~2022) and **KM3NeT**
  (under construction; ARCA high-energy + ORCA oscillation):
  northern-sky high-energy neutrinos.
- **SNO+** (Canada, liquid scintillator): low-energy solar and
  geo-neutrinos.
- **Borexino** (completed 2021): precision solar neutrinos.
- **KamLAND** (Japan): reactor anti-neutrinos and geo-neutrinos.
- **Daya Bay / RENO / Double Chooz:** reactor neutrino oscillations
  (measured $\theta_{13}$).
- **P-ONE** (Pacific Ocean, under construction): deep-sea neutrino
  telescope.
- **Baikal-GVD:** lake neutrino telescope in Russia.

### 7.2 Next-generation facilities

- **Hyper-Kamiokande** (Japan): ~260 kt water Cherenkov, ~10×
  Super-K; solar, atmospheric, supernova, long-baseline (T2HK).
- **DUNE** (US, liquid argon TPC): long-baseline oscillations,
  supernova, atmospheric, beam neutrinos; excellent energy resolution [THEORETICALLY DERIVED].
- **JUNO** (China, 20 kt liquid scintillator): reactor neutrinos,
  supernova, mass-ordering determination.
- **IceCube-Gen2:** ~8 km³ effective volume, order-of-magnitude
  sensitivity improvement.
- **KM3NeT** completion and **P-ONE**: expand the high-energy sky map.

## 8. Neutrinos as Cosmic Messengers

### 8.1 Advantages over photons

Neutrinos are produced in hadronic processes (proton-proton and
proton-photon interactions producing pions that decay to neutrinos),
so they uniquely trace **cosmic-ray acceleration** — photon emission
can come from leptonic processes, but neutrinos require hadrons. This
makes them the only direct probe of where the universe accelerates
protons and nuclei to relativistic energies — the century-old cosmic-
ray origin problem.

### 8.2 Multi-messenger role

Neutrinos complement GWs and EM in several ways:

- **Core-collapse supernovae:** neutrinos arrive hours before the
  optical signal and carry the collapse dynamics; they are the only
  direct probe of the proto-neutron star.
- **Compact-object mergers:** the MeV neutrino burst and any high-
  energy emission trace the remnant and jet; non-detection constrains
  the remnant lifetime.
- **Blazars and cosmic accelerators:** high-energy neutrinos identify
  hadronic acceleration in relativistic jets, as in TXS 0506+056.
- **The diffuse neutrino background:** its spectrum and isotropy
  encode the integrated history of cosmic-ray acceleration across
  cosmic time.

### 8.3 Atmospheric, reactor, and geo-neutrinos

Not all neutrino astronomy targets astrophysical accelerators:

- **Atmospheric neutrinos:** produced by cosmic-ray interactions in
  Earth's atmosphere; their flavor ratios and zenith-angle dependence
  revealed neutrino oscillations (Super-K, 1998). They are a background
  for high-energy astrophysical searches at lower energies.
- **Reactor anti-neutrinos:** from nuclear fission; used to measure
  $\theta_{13}$ (Daya Bay, RENO, Double Chooz) and to monitor reactors;
  also a background for geo-neutrino and supernova searches.
- **Geo-neutrinos:** $\bar\nu_e$ from radioactive decay in Earth's
  interior (U, Th, K); measured by KamLAND and Borexino, constraining
  Earth's radiogenic heat budget.
- **Diffuse supernova neutrino background (DSNB):** the integrated
  flux from all past core-collapse supernovae; not yet definitively
  detected but within reach of current/future detectors — a guaranteed
  future discovery.

### 8.4 Synthesis

Neutrino astronomy occupies a unique niche in multi-messenger science:
it is the only channel that directly traces hadronic cosmic-ray
acceleration, it provides the earliest warning of a Galactic supernova,
and it probes environments (stellar cores, relativistic jets, the early
universe) that are opaque to photons. The field has progressed from a
single historic detection (SN 1987A) to a precision science with
measured oscillation parameters, a mapped high-energy sky, and a
diverse detector portfolio spanning MeV to PeV energies. Its greatest
near-term opportunity is the next Galactic supernova — a guaranteed,
high-statistics multi-messenger event — and its greatest long-term
opportunity is identifying the sources of the diffuse high-energy
neutrino flux and the cosmic-ray origin problem.

## 9. Open Problems and Current Research

- **Mass ordering and CP violation:** the sign of $\Delta m^2_{31}$
  and the Dirac CP phase are unknown; JUNO, DUNE, and Hyper-K will
  address them in the 2030s.
- **The diffuse astrophysical neutrino flux:** its sources are
  unresolved; whether blazars, starburst galaxies, or a new population
  dominates is an open question.
- **TXS 0506+056 and blazar contribution:** the association is strong
  but not definitive; more neutrino-bright blazars or population
  studies are needed.
- **Supernova neutrino detection:** the next Galactic supernova will
  be a once-in-a-generation event; detector readiness and real-time
  alert systems (SNEWS — the SuperNova Early Warning System) are
  active areas.
- **Neutrino mass:** the absolute mass scale and Majorana vs. Dirac
  nature remain unknown; KATRIN, neutrinoless double-beta decay
  experiments (nEXO, LEGEND, KamLAND-Zen), and cosmology constrain it.

## 14. The Neutrino Detector Landscape

Neutrino astronomy spans an enormous range of energies and
detection technologies. The major facilities:

- **Super-Kamiokande** (Japan, operational since 1996; upgraded
  to Super-K-Gd with gadolinium loading in 2020) — a 50-kton
  water Cherenkov detector detecting neutrinos via
  $\nu_e + e^- \to \nu_e + e^-$ elastic scattering and
  inverse-beta-decay (IBD) on protons. Energy range:
  $\sim5$ MeV–$\sim100$ GeV. Primary sources: solar neutrinos,
  atmospheric neutrinos, supernova burst neutrinos, and
  diffuse supernova neutrino background (DSNB).

- **IceCube** (South Pole, operational since 2010; upgraded to
  IceCube-Gen2 planned) — a cubic-kilometer array of 5,160
  digital optical modules in Antarctic ice detecting Cherenkov
  light from muons produced by $\nu_\mu$ charged-current
  interactions. Energy range: $\sim10$ GeV–$\sim10$ PeV.
  Primary sources: atmospheric neutrinos, astrophysical
  neutrinos (diffuse and point sources), and neutrino bursts.

- **KM3NeT** (Mediterranean, under construction) — a cubic-
  kilometer-scale neutrino telescope in the deep Mediterranean
  Sea, complementary to IceCube in sky coverage (northern
  hemisphere) and with better angular resolution for cascade
  events.

- **JUNO** (China, operational 2025) — a 20-kton liquid-scintillator
  detector optimized for reactor neutrinos and supernova burst
  neutrinos, with excellent energy resolution ($\sim3\%/\sqrt{E}$)
  for precision spectral measurements.

- **DUNE** (US, under construction) — a multi-kiloton liquid-
  argon time-projection chamber optimized for long-baseline
  oscillation physics but also capable of supernova neutrino
  detection with excellent energy and flavor resolution.

- **SNO+** (Canada, operational) — a liquid-scintillator detector
  (formerly SNO heavy water) capable of detecting the DSNB and
  supernova neutrinos via IBD, with reduced cosmogenic
  backgrounds compared to water Cherenkov.

- **Borexino** (Italy, operational 2007–2021) — a radiopure
  liquid-scintillator detector that made precision measurements
  of solar neutrinos across all flavors, confirming the MSW
  oscillation picture.

- **KamLAND** (Japan, operational since 2002) — a 1-kton liquid-
  scintillator detector that first observed reactor antineutrino
  disappearance and later detected geo-neutrinos and
  supernova neutrinos (non-detection of SN 1987A-type events
  placed limits on the DSNB).

- **IceCube-Gen2, KM3NeT-ARCA, Baikal-GVD, P-ONE** — next-
  generation and planned detectors that will increase the
  astrophysical neutrino sample by an order of magnitude and
  improve point-source sensitivity.

## 15. Supernova Neutrinos: SN 1987A and Beyond

The only confirmed supernova neutrino detection is SN 1987A,
which occurred in the Large Magellanic Cloud on 1987 February 23 [MULTI-OBSERVATION SUPPORTED].
Three detectors observed a burst of $\sim$20 neutrinos over
$\sim$12 seconds:

- **Kamiokande II** (Japan): 11 events, $\bar\nu_e$ via IBD,
  energies $7.5$–$35$ MeV.
- **IMB** (US): 8 events, $\bar\nu_e$ via IBD, energies
  $20$–$40$ MeV.
- **Baksan** (USSR): 5 events, $\bar\nu_e$ via IBD, energies
  $12$–$25$ MeV.

The total energy in neutrinos was
$E_\nu\sim3\times10^{53}$ erg — about $100$ times the optical
luminosity of the supernova and $10$ times the kinetic energy
of the ejecta, confirming that core collapse is a neutrino-
dominated phenomenon. The burst duration ($\sim10$ s) and
energy spectrum constrained the proto-neutron-star cooling
timescale and the neutrino opacities in dense matter.

The neutrino signal preceded the optical discovery by $\sim$3
hours, demonstrating the potential of neutrinos as early-warning
messengers for core-collapse supernovae. The next Galactic
supernova (expected within $\sim$30–100 years based on the
observed rate) will produce $\sim10^4$–$10^6$ neutrino events
in current detectors, enabling precision spectroscopy of the
neutrino burst and potentially revealing new physics (e.g.,
neutrino oscillations in dense matter, exotic particle emission,
or the QCD phase transition).

## 16. The Diffuse Supernova Neutrino Background

The DSNB is the cumulative neutrino emission from all past core-
collapse supernovae, analogous to the cosmic microwave background
for photons. It peaks at $\sim10$–$30$ MeV and is predicted to
have a flux of $\sim10$–$100$ cm$^{-2}$ s$^{-1}$ per flavor,
though the exact normalization depends on the supernova rate and
the neutrino emission model. Detection is challenging because
the signal is buried under backgrounds from atmospheric neutrinos
and reactor antineutrinos.

Current limits:

- **Super-Kamiokande** (with gadolinium loading) has placed the
  most stringent upper limits on the $\bar\nu_e$ DSNB flux,
  approaching the theoretical predictions. A detection within
  the next few years is plausible if the supernova rate and
  neutrino emission are at the high end of models.

- **KamLAND** and **SNO+** have also reported competitive
  limits, with SNO+ expected to improve sensitivity with
  reduced cosmogenic backgrounds.

- **JUNO** and **DUNE** will provide complementary measurements
  with different systematic uncertainties, potentially enabling
  a precision DSNB detection that constrains the cosmic
  supernova rate history.

A DSNB detection would be a major result: it would confirm the
neutrino emission models for core collapse, constrain the
cosmic star-formation history at high redshift (where super-
novae are too faint for direct observation), and test whether
exotic particles (e.g., axions, sterile neutrinos) are emitted
in the burst.

## 17. High-Energy Neutrino Astronomy

Above $\sim100$ GeV, neutrino astronomy probes cosmic-ray
acceleration and extreme astrophysical environments:

- **Diffuse astrophysical flux** — IceCube detected a diffuse
  flux of astrophysical neutrinos in 2013, with a spectrum
  $dN/dE\propto E^{-2.5}$ and normalization
  $\Phi\sim10^{-18}$ GeV$^{-1}$ cm$^{-2}$ s$^{-1}$ sr$^{-1}$
  at 100 TeV. The origin is likely a combination of star-
  forming galaxies, AGN, and possibly Galactic sources.

- **Point sources** — IceCube has identified several candidate
  point sources, including the blazar TXS 0506+056 (associated
  with a $\sim290$ TeV neutrino in 2017 and a lower-energy
  excess in 2014–2015 archival data), the Galactic plane
  (diffuse emission from cosmic-ray interactions), and
  NGC 1068 (a Seyfert galaxy). The point-source sensitivity
  is limited by the atmospheric-neutrino background and the
  angular resolution ($\sim0.5$–$1$ degree for muon tracks).

- **Neutrino bursts** — IceCube searches for short-duration
  bursts (seconds to minutes) from transient sources such as
  GRBs, TDEs, and compact-object mergers. No confirmed
  astrophysical burst has been detected, placing upper limits
  on the neutrino emission from these sources.

- **Multi-messenger associations** — the TXS 0506+056 event
  was the first confirmed association between a high-energy
  neutrino and an EM counterpart (a gamma-ray flare from the
  blazar), establishing blazars as a class of neutrino
  sources. Subsequent searches have found additional
  candidate associations but no other confirmed ones.

## 18. Neutrinos and Gravitational-Wave Sources

Neutrinos and GWs are complementary messengers for compact-
object mergers:

- **BNS mergers** — the merger ejecta and HMNS are expected
  to emit $\sim10^{53}$ erg in neutrinos over $\sim$ seconds,
  primarily $\nu_e$, $\bar\nu_e$, $\nu_\mu$, $\bar\nu_\mu$,
  $\nu_\tau$, $\bar\nu_\tau$. For a Galactic BNS merger
  ($d\sim10$ kpc), IceCube would detect $\sim10^3$–$10^4$
  events; for extragalactic events ($d\sim100$ Mpc), the
  signal is below current sensitivity. The next Galactic BNS
  merger would be a landmark multi-messenger event.

- **Core-collapse supernovae** — the next Galactic SN will
  produce a neutrino burst detectable in all current
  detectors, providing a real-time alert for optical
  follow-up and constraining the explosion mechanism.

- **NSBH mergers** — the neutrino emission is expected to be
  lower than BNS (less ejecta, more prompt collapse) but
  non-zero for favorable parameters. Detection prospects are
  similar to BNS: Galactic events only.

- **Long GRBs and collapsars** — the collapsar model predicts
  neutrino emission from the proto-neutron-star phase and the
  jet-launching region; current limits constrain the neutrino
  luminosity to $\lesssim10^{51}$ erg for nearby events.

The joint detection of GWs and neutrinos from the same source
would provide unprecedented constraints on the merger physics:
the GW signal measures the masses and spins, while the neutrino
signal measures the ejecta mass, composition, and the
HMNS lifetime — together they would determine whether the
merger produced a stable NS, an HMNS, or a prompt BH, and
constrain the neutrino-driven wind that sets the kilonova
properties.
## 10. Bibliography

*Reviews and textbooks*
- Giunti, C., & Kim, C. W. 2007, *Fundamentals of Neutrino Physics and
  Astrophysics* (Oxford University Press).
- Mirizzi, A., et al. 2016, "Supernova Neutrinos: Production,
  Oscillations and Detection," Rivista del Nuovo Cimento 39, 1.
- Halzen, F., & Hooper, D. 2002, "High-energy neutrino astronomy: The
  cosmic ray connection," Reports on Progress in Physics 65, 1025.
- Aartsen, M. G., et al. (IceCube) 2013, "Evidence for High-Energy
  Extraterrestrial Neutrinos at the IceCube Detector," Science 342,
  1242856.
- Aartsen, M. G., et al. (IceCube) 2018, "Neutrino emission from the
  direction of the blazar TXS 0506+056 prior to the IceCube-170922A
  alert," Science 361, 147.

*Solar neutrinos and oscillations*
- Aharmim, B., et al. (SNO) 2013, "Combined Analysis of all Three
  Phases of Solar Neutrino Data from the Sudbury Neutrino
  Observatory," Physical Review C 88, 065502.
- Bellini, G., et al. (Borexino) 2014, "Spectroscopy of CNO solar
  neutrinos first evidence," Nature 562, 505 (CNO detection).
- Fukuda, Y., et al. (Super-Kamiokande) 1998, "Evidence for
  Oscillation of Atmospheric Neutrinos," Physical Review Letters 81,
  1562.
- Davis, R., Jr. 1968, "Solar Neutrinos. II. Experimental Limits on
  Gravitational and Cosmological Models," Physical Review Letters 21,
  1205.

*Supernova 1987A*
- Hirata, K., et al. (Kamiokande II) 1987, "Observation of a Neutrino
  Burst from the Supernova SN 1987A," Physical Review Letters 58, 1490.
- Bionta, R. M., et al. (IMB) 1987, "Observation of a Neutrino Burst
  in Coincidence with Supernova 1987A in the Large Magellanic Cloud,"
  Physical Review Letters 58, 1494.
- Alekseev, E. N., et al. (Baksan) 1987, "Detection of the neutrino
  signal from SN1987A in the LMC using the Inr Baksan underground
  scintillation telescope," JETP Letters 45, 589.

*High-energy neutrinos*
- IceCube Collaboration, "TXS 0506+056": Science 2018 (above);
  ApJ follow-ups on the diffuse flux and source searches.
- KM3NeT Collaboration: http://www.km3net.org/

*Web resources*
- IceCube: https://icecube.wisc.edu/
- SNEWS: https://snews.bnl.gov/
- IceCube public data: https://icecube.wisc.edu/data-releases/

## 11. Glossary

- **Neutrino flavor:** electron, muon, or tau neutrino.
- **Oscillation:** conversion between neutrino flavors during
  propagation due to nonzero mass.
- **PMNS matrix:** the leptonic mixing matrix (analogous to the CKM
  matrix for quarks).
- **Cherenkov light:** radiation emitted when a charged particle
  exceeds the local speed of light in a medium.
- **Inverse beta decay (IBD):** $ar\nu_e + p \to e^+ + n$; the
  dominant supernova/reactor detection channel.
- **Diffuse flux:** the unresolved sum of all astrophysical neutrino
  sources.
- **SNEWS:** SuperNova Early Warning System — a global network that
  alerts astronomers to a Galactic supernova neutrino burst.

## 12. Equation and Symbol Index

| Symbol | Meaning | Units |
|---|---|---|
| $
u_e,\nu_\mu,\nu_\tau$ | neutrino flavors | — |
| $\Delta m^2_{ij}$ | mass-squared difference | eV² |
| $\theta_{ij}$ | mixing angles | rad |
| $E_\nu$ | neutrino energy | eV or MeV |
| $\sigma$ | interaction cross-section | cm² |
| $M_W$ | W-boson mass | GeV |

## 13. Suggested Further Study

Read Giunti & Kim for neutrino physics foundations; Mirizzi et al.
(2016) for supernova neutrinos; Halzen & Hooper (2002) for high-energy
neutrino astronomy; and the IceCube papers for the discovery and
TXS 0506+056 results.

