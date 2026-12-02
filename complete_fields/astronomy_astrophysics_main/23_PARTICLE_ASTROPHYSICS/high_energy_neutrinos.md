---
domain_id: AA-23-406
title: High-Energy Neutrinos
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: particle-astrophysics-agent
evidence_labels: [DIRECTLY OBSERVED, EXPERIMENTALLY ESTABLISHED, OBSERVATIONALLY INFERRED, THEORETICALLY DERIVED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/23_PARTICLE_ASTROPHYSICS/high_energy_neutrinos.md
document_type: document
last_reviewed: 2026-11-24
---

# High-Energy Neutrinos

## Abstract

High-energy neutrinos are neutral, weakly interacting particles produced by hadronic interactions, radioactive decays, cosmic-ray interactions and possibly new physics. Unlike photons and charged cosmic rays, neutrinos travel essentially unimpeded through matter and magnetic fields, making them unique messengers of the most energetic processes in the Universe. Astrophysical neutrinos span MeV energies from supernovae and solar fusion to TeV–PeV energies from cosmic-ray accelerators and possibly EeV energies from extreme sources.

This treatise covers neutrino production mechanisms, propagation, detection principles, major experiments including IceCube, KM3NeT, Baikal-GVD and future observatories, source classes, the diffuse astrophysical flux, point-source searches, multimessenger correlations and unresolved problems. Evidence labels distinguish detected neutrinos from inferred sources and mechanisms.

**Keywords:** high-energy neutrinos, IceCube, KM3NeT, Baikal-GVD, astrophysical neutrinos, neutrino astronomy, cosmic-ray acceleration, multimessenger astronomy, diffuse neutrino flux, point sources.

## 1. Definition and scope

High-energy neutrinos are typically defined as neutrinos with energies above ~100 MeV, extending to PeV and possibly EeV. They are produced by:

- **Hadronic interactions:** cosmic-ray protons and nuclei collide with gas or photons, producing pions that decay to neutrinos and gamma rays.
- **Leptonic processes:** muon decay, pion decay and neutron decay produce neutrinos.
- **Nuclear processes:** supernova neutrinos, solar neutrinos and radioactive decays.
- **Particle physics:** dark matter annihilation or decay could produce neutrinos.

This treatise focuses on astrophysical neutrinos above GeV energies, especially those detected by IceCube and related observatories.

## 2. Historical origins

Neutrinos were predicted by Pauli in 1930 and detected by Cowan and Reines in 1956 from a nuclear reactor. Solar neutrinos were detected by Davis in the 1960s–1980s and by Kamiokande and Super-Kamiokande in the 1980s–2000s. Supernova 1987A produced a burst of MeV neutrinos detected by Kamiokande, IMB and Baksan, confirming stellar-collapse neutrino emission.

High-energy neutrino astronomy began with attempts to detect atmospheric neutrinos and astrophysical sources. AMANDA at the South Pole pioneered neutrino telescopes in ice; IceCube, completed in 2010, became the first detector to observe a diffuse flux of astrophysical neutrinos in 2013. KM3NeT in the Mediterranean and Baikal-GVD in Lake Baikal are expanding northern-hemisphere coverage.

## 3. Development of scientific understanding

Early neutrino telescopes searched for point sources predicted by cosmic-ray acceleration models. IceCube’s 2013 detection of a diffuse astrophysical flux above ~30 TeV established that the Universe produces high-energy neutrinos. Subsequent analyses identified a possible excess toward the Galactic plane, correlations with gamma-ray sources and individual events such as IceCube-170922A associated with the blazar TXS 0506+056.

Current understanding is that astrophysical neutrinos likely originate from hadronic interactions in cosmic-ray accelerators, but the dominant source class remains uncertain. Candidates include blazars, starburst galaxies, tidal disruption events, gamma-ray bursts, supernova remnants and galaxy clusters.

## 4. Fundamental physical principles

### 4.1 Neutrino production from pion decay

The dominant mechanism for high-energy astrophysical neutrinos is pion decay:

\[
\pi^+ \to \mu^+ + \nu_\mu,\qquad
\mu^+ \to e^+ + \nu_e + \bar\nu_\mu,
\]

and similarly for π⁻. Each charged pion produces one ν_μ from pion decay and one ν_e plus one ν̄_μ from muon decay. The resulting neutrino spectrum reflects the parent pion spectrum, which reflects the cosmic-ray proton spectrum.

For a parent proton spectrum dN_p/dE_p∝E_p^-α, the neutrino spectrum is approximately

\[
\frac{dN_\nu}{dE_\nu}\propto E_\nu^{-\alpha}
\]

at energies well above threshold.

### 4.2 Neutrino oscillations

Neutrinos change flavor during propagation. The oscillation probability depends on energy, baseline and mixing parameters. For astrophysical neutrinos over cosmological distances, the flavor ratio at Earth is approximately ν_e:ν_μ:ν_τ≈1:1:1 due to averaged oscillations, though source-dependent deviations are possible [THEORETICALLY DERIVED].

### 4.3 Interaction cross section

Neutrinos interact via charged-current (CC) and neutral-current (NC) processes:

- CC: ν_l + N → l^- + hadrons (or ν̄_l + N → l^+ + hadrons)
- NC: ν_l + N → ν_l + hadrons

The cross section rises approximately linearly with energy above ~100 GeV. At PeV energies, the Earth becomes opaque to neutrinos from below the horizon, so detectors observe up-going events through the Earth and down-going events only at lower energies or from the atmosphere above.

### 4.4 Detection via Cherenkov light

High-energy neutrinos interact in ice or water, producing charged leptons that emit Cherenkov light. Muon neutrinos produce long-range muons that can traverse kilometers; electron neutrinos produce electromagnetic cascades; tau neutrinos produce taus that can decay and regenerate neutrinos.

## 5. Mathematical foundations

### 5.1 Neutrino flux from p-p interactions

For cosmic-ray protons interacting with gas, the neutrino emissivity is approximately

\[
q_\nu(E_\nu)\propto n_{\rm gas}\int dE_p\,\sigma_{pp}(E_p)\frac{dN_p}{dE_p}F_\nu(E_\nu,E_p),
\]

where n_gas is target density, σ_pp is inelastic cross section and F_ν is the neutrino yield per interaction. The spectrum depends on parent proton spectrum and interaction kinematics.

### 5.2 Flavor ratio

At production, pion decay gives roughly ν_e:ν_μ:ν_τ≈1:2:0 (counting ν and ν̄). After oscillation over long baselines, the average flavor ratio becomes approximately 1:1:1. Deviations can arise from muon energy losses, neutron decay, or new physics [THEORETICALLY DERIVED].

### 5.3 Event rate

The expected number of events is

\[
N = T\int dE_\nu\,A_{\rm eff}(E_\nu)\,\Phi_\nu(E_\nu)\,P_{\rm det}(E_\nu),
\]

where T is exposure time, A_eff is effective area, Φ_ν is neutrino flux and P_det is detection probability. IceCube’s effective area increases with energy, reaching ~1 km² at PeV energies.

### 5.4 Atmospheric neutrino background

Cosmic rays interacting with the atmosphere produce neutrinos up to ~100 TeV. The atmospheric flux falls steeply with energy and is the dominant background for astrophysical searches. Prompt atmospheric neutrinos from charm decay are subdominant but uncertain at high energy.

## 6. Physical mechanisms

### 6.1 Hadronic acceleration sites

Neutrinos are produced when accelerated protons or nuclei interact with gas or photons. Candidate sites include supernova remnants, pulsar wind nebulae, starburst galaxies, AGN jets, gamma-ray bursts, tidal disruption events and galaxy clusters.

### 6.2 Photohadronic interactions

In AGN and GRBs, protons may interact with photons rather than gas. Photopion production requires high-energy protons and intense radiation fields. This mechanism can produce neutrinos with energies correlated with gamma rays.

### 6.3 Neutron decay

Neutrons produced in hadronic interactions can decay to protons and neutrinos. This is a minor channel but can contribute to the neutrino flux.

### 6.4 Dark matter and exotic sources

Dark matter annihilation or decay could produce neutrinos. No conclusive signal has been detected, but searches continue. Lorentz-invariance violation or other new physics could also modify neutrino propagation or flavor ratios [SPECULATIVE].

## 7. Classification systems

- **By energy:** MeV (solar, supernova), GeV–TeV (atmospheric, astrophysical), PeV (astrophysical), EeV (extreme).
- **By flavor:** ν_e, ν_μ, ν_τ and antineutrinos.
- **By production:** hadronic, leptonic, nuclear, exotic.
- **By source:** Galactic, extragalactic, transient, diffuse.

## 8. Observational evidence

### 8.1 IceCube diffuse flux

IceCube detected a diffuse flux of astrophysical neutrinos above ~30 TeV in 2013. The spectrum is approximately E^-2.5 to E^-2.9 depending on energy range and analysis. The flux is isotropic, suggesting extragalactic sources dominate [DIRECTLY OBSERVED].

### 8.2 IceCube-170922A and TXS 0506+056

In September 2017, IceCube detected a ~290 TeV neutrino coincident with a gamma-ray flare from the blazar TXS 0506+056. Follow-up observations found evidence for a neutrino excess from this source direction in 2014–2015. This provided the first compelling association between a high-energy neutrino and an astrophysical source [OBSERVATIONALLY INFERRED, significance debated].

### 8.3 Galactic plane emission

IceCube has reported evidence for neutrino emission from the Galactic plane, particularly from the inner Galaxy. The significance is moderate and the interpretation depends on background modeling [PRELIMINARY].

### 8.4 Point-source searches

IceCube has searched for point sources including SNRs, PWNe, AGN and gamma-ray binaries. No single source has reached the conventional discovery threshold, though several have shown excesses [PRELIMINARY].

### 8.5 Multimessenger correlations

Neutrino alerts have triggered follow-up by gamma-ray, X-ray, optical and gravitational-wave observatories. Correlations with gamma-ray flares and gravitational-wave events constrain source models but remain statistically limited.

## 9. Instrumentation and measurement

### 9.1 IceCube

IceCube is a cubic-kilometer neutrino detector at the South Pole using 5,160 digital optical modules embedded in Antarctic ice. It detects Cherenkov light from charged leptons produced by neutrino interactions. IceCube-Gen2 will expand the array and improve sensitivity.

### 9.2 KM3NeT

KM3NeT is a Mediterranean neutrino telescope under construction, with ARCA (high-energy) and ORCA (low-energy) components. It will provide northern-sky coverage complementary to IceCube.

### 9.3 Baikal-GVD

Baikal-GVD is a Russian neutrino telescope in Lake Baikal, with growing sensitivity to high-energy neutrinos.

### 9.4 Other observatories

ANTARES (predecessor to KM3NeT), NEMO, TRIDENT (proposed), P-ONE (proposed), and future projects aim to expand coverage. Radio detectors such as ARA, ARIANNA and RNO-G target ultra-high-energy neutrinos via Askaryan emission.

### 9.5 Low-energy neutrino detectors

Super-Kamiokande, SNO, Borexino, KamLAND and future experiments detect MeV neutrinos from the Sun, supernovae and reactors. These are distinct from high-energy astrophysical neutrinos but share oscillation physics.

## 10. Theoretical models

### 10.1 Diffuse astrophysical flux

The observed diffuse flux may be produced by a population of unresolved sources. Models include starburst galaxies, AGN, GRBs and galaxy clusters. The spectrum and flavor ratio constrain source properties.

### 10.2 Point-source models

Individual sources such as TXS 0506+056 or Galactic sources may contribute to the flux. Point-source searches test whether the diffuse flux is dominated by few bright sources or many faint ones.

### 10.3 Galactic versus extragalactic

IceCube’s isotropy suggests extragalactic dominance, but Galactic plane emission may contribute at lower energies. The transition energy and relative contributions are uncertain.

### 10.4 Multimessenger models

Neutrino emission should accompany gamma-ray emission in hadronic sources. Models predict correlations between neutrino and gamma-ray fluxes, spectra and variability. Absence of strong correlations in many sources constrains hadronic fractions.

## 11. Important discoveries

- Cowan & Reines detected reactor neutrinos (1956).
- Davis detected solar neutrinos (1968 onward).
- Kamiokande/IMB/Baksan detected SN 1987A neutrinos (1987).
- AMANDA/IceCube pioneered neutrino astronomy.
- IceCube detected diffuse astrophysical neutrinos (2013).
- IceCube-170922A associated with TXS 0506+056 (2017).
- Evidence for Galactic plane neutrino emission (recent, preliminary).

## 12. Major scientific contributors

Frederick Reines, Clyde Cowan, Raymond Davis, Masatoshi Koshiba, Riccardo Giacconi, Francis Halzen, Spencer Klein, Doug Cowen, Carlos Argüelles, Ali Kheirandish and many collaboration members have shaped neutrino astronomy. International collaborations dominate modern work.

## 13. Important objects and systems

Important objects include TXS 0506+056, the Galactic plane, supernova remnants, pulsar wind nebulae, starburst galaxies (NGC 253, M82), AGN, GRBs, galaxy clusters and the Sun. Important systems include Antarctic ice, Mediterranean water, Lake Baikal, Earth’s atmosphere and astrophysical plasmas.

## 14. Representative case studies

### 14.1 IceCube-170922A / TXS 0506+056

A ~290 TeV neutrino coincided with a gamma-ray flare from the blazar TXS 0506+056. Archival analysis found a neutrino excess from this direction in 2014–2015. This is the strongest individual-source association to date, though the statistical significance and interpretation remain debated [OBSERVATIONALLY INFERRED].

### 14.2 Diffuse astrophysical flux

IceCube’s diffuse flux is isotropic and has a spectrum roughly E^-2.5. It likely originates from unresolved extragalactic sources, but the dominant class is unknown.

### 14.3 Galactic plane emission

Recent IceCube analyses report excesses toward the Galactic plane, especially the inner Galaxy. If confirmed, they would indicate Galactic cosmic-ray accelerators contribute to the neutrino flux.

### 14.4 Supernova 1987A

The MeV neutrino burst from SN 1987A confirmed core-collapse neutrino emission and constrained neutrino properties. It is a landmark in neutrino astrophysics but distinct from high-energy sources.

## 15. Current research

Current research focuses on identifying point sources, measuring the diffuse spectrum and flavor ratio, searching for Galactic emission, correlating with gamma rays and gravitational waves, and improving detector sensitivity. IceCube-Gen2, KM3NeT and Baikal-GVD will provide better statistics and sky coverage.

## 16. Competing theories

- **Starburst dominance:** Star-forming galaxies may produce much of the diffuse flux.
- **AGN/blazar dominance:** Relativistic jets may contribute significantly.
- **GRB contribution:** Transient sources may produce rare high-energy neutrinos.
- **Dark matter:** Could produce neutrinos but lacks conclusive evidence.
- **Galactic sources:** May contribute at lower energies or specific regions.

## 17. Uncertainties and observational limitations

Uncertainties include source classification, spectral shape, flavor composition, atmospheric background, detector systematics and statistical significance of point sources. Observational limitations include low event rates, limited angular resolution for cascades and incomplete sky coverage.

## 18. Unsolved problems

- What are the dominant sources of astrophysical neutrinos?
- Is the diffuse flux Galactic or extragalactic?
- Can individual sources be identified unambiguously?
- What is the maximum neutrino energy?
- Do neutrinos trace cosmic-ray acceleration directly?
- Are there neutrinos from dark matter or new physics?

## 19. Interdisciplinary relationships

Neutrino astronomy connects particle physics, nuclear physics, astrophysics, cosmic-ray physics, gamma-ray astronomy, gravitational-wave astronomy and multi-messenger astronomy. It probes extreme environments inaccessible to photons and charged particles.

## 20. Future research directions

IceCube-Gen2 will improve sensitivity by ~5×. KM3NeT and Baikal-GVD will provide northern coverage. Radio detectors will target ultra-high-energy neutrinos. Multimessenger follow-up will identify transient sources. Improved flavor and spectral measurements will constrain source models.

## 21. Comprehensive synthesis

High-energy neutrinos are unique messengers of hadronic processes in the Universe. IceCube’s detection of a diffuse flux and possible source associations has opened neutrino astronomy, but the dominant sources remain uncertain. Future observatories and multimessenger correlations will resolve whether neutrinos trace cosmic-ray accelerators, starburst galaxies, AGN or new physics.

## 26. IceCube: detector detail and landmark results

IceCube (South Pole, 2010–present) is a cubic-kilometer array of 5,160 digital optical modules (DOMs) deployed on 86 vertical strings between 1,450 and 2,450 m depth in Antarctic ice. Each DOM contains a 10-inch photomultiplier tube recording Cherenkov light from relativistic charged particles. Three event topologies dominate: (i) **track events** — muons from ν_μ charged-current interactions traversing kilometers, giving ~0.5° angular resolution but only ~1/3 of the energy deposited; (ii) **cascade events** — ν_e and ν_τ charged-current plus neutral-current interactions producing nearly spherical light deposits with ~10–15% energy resolution but ~10–20° angular resolution; (iii) **starting events** — contained cascades with vertex inside the detector, enabling the best energy reconstruction. The DeepCore sub-array (denser strings in the center) lowers the threshold to ~10 GeV.

Key results: (i) **Diffuse astrophysical flux** — after 7.5 years, IceCube measured a per-flavor flux Φ_ν ≈ 1.5–2 × 10⁻¹⁸ GeV⁻¹ cm⁻² s⁻¹ sr⁻¹ at ~100 TeV–PeV with spectral index γ ≈ 2.5–2.9, establishing a genuine high-energy neutrino background (DIRECTLY OBSERVED, 2013 discovery). (ii) **TXS 0506+056** — on 22 September 2017 IceCube detected IC170922A, a ~290 TeV track pointing within 0.1° of the blazar TXS 0506+056, which was in a gamma-ray flaring state; a retrospective search found a ~3σ neutrino excess from this source in 2014–2015 (MULTI-OBSERVATION SUPPORTED; interpretation as a hadronic blazar remains CONTESTED given the modest significance). (iii) **NGC 1068** — a 4.2σ excess of cascade events from the direction of the nearby Seyfert galaxy NGC 1068 (2022), the first evidence of neutrino emission from an AGN core rather than a jet — suggesting neutrino production in the obscured accretion region (PRELIMINARY, under active follow-up). (iv) **Milky Way diffuse** — in 2023 IceCube reported evidence of neutrino emission from the Galactic plane, consistent with cosmic-ray interactions in the ISM (PRELIMINARY). (v) **Glashow resonance** — a ~6.3 PeV cascade event consistent with ν̄_e + e⁻ → W⁻ (the Glashow resonance at 6.3 PeV) detected in 2021, the first direct evidence of the resonance in astrophysical neutrinos (DIRECTLY OBSERVED, single event).

## 27. Neutrino production physics detail

### 27.1 Pion decay chains and flavor ratios

Charged-pion decay chains produce neutrinos in fixed flavor ratios at production: π⁺ → μ⁺ + ν_μ followed by μ⁺ → e⁺ + ν_e + ν̄_μ yields, per pion, one ν_μ, one ν̄_μ, one ν_e (and antineutrino counterparts for π⁻). At Earth, neutrino oscillations over astronomical baselines average to flavor ratios ν_e : ν_μ : ν_τ ≈ 1 : 1 : 1 — a DIRECTLY OBSERVED prediction of standard oscillation physics confirmed by IceCube's flavor measurements. Deviations from 1:1:1 would signal new physics (e.g., sterile neutrinos, Lorentz violation) or unusual production mechanisms (e.g., muon-damped sources where muons lose energy before decaying, yielding ν_e : ν_μ ≈ 1 : 0 or neutron-decay sources yielding pure ν̄_e). The measured flavor composition is consistent with 1:1:1 within uncertainties (MULTI-OBSERVATION SUPPORTED).

### 27.2 Energy spectra and multimessenger connections

Neutrinos trace hadronic acceleration directly: wherever protons or nuclei are accelerated and interact with matter (p-p) or radiation (p-γ), charged pions produce neutrinos with ~1/4 of the parent proton energy per neutrino (E_ν ≈ E_p/20 for p-p; E_ν ≈ 0.05 E_p for p-γ at the Δ resonance). The diffuse neutrino spectrum's index γ ≈ 2.5–2.9 is softer than the E⁻² expected from simple DSA — suggesting either a population of softer sources, significant propagation effects, or a mixed leptonic/hadronic contribution. The neutrino-gamma-ray connection is quantitative: in pure hadronic sources the neutrino and gamma-ray fluxes are linked by the pion branching ratios — roughly E_ν² Φ_ν ≈ (1/3–1/2) E_γ² Φ_γ for p-p interactions (MODEL-DEPENDENT on details). This relation is the basis for multimessenger source identification: a gamma-ray source with no accompanying neutrinos is likely leptonic; one with neutrinos is hadronic.

## 28. Other neutrino telescopes

- **KM3NeT** (Mediterranean, under construction): two arrays — ARCA (offshore Sicily, ~1 km³, optimized for TeV–PeV astrophysical neutrinos, northern sky) and ORCA (offshore France, ~few Mton, optimized for atmospheric neutrino oscillation physics at ~GeV). ARCA will provide complementary sky coverage to IceCube and better sensitivity to the Galactic center region.
- **Baikal-GVD** (Lake Baikal, Russia): ~0.4 km³ effective volume, operating since 2018, northern sky coverage; detected its first astrophysical neutrino candidate in 2023 (PRELIMINARY).
- **P-ONE** (Pacific Ocean, proposed), **IceCube-Gen2** (planned ~8 km³ extension), **TRIDENT** (South China Sea, proposed ~7.5 km³) — next-generation facilities aiming for ~10× IceCube sensitivity and better angular resolution for point-source searches.
- **Atmospheric neutrinos**: Super-Kamiokande, IceCube and other detectors measure atmospheric neutrino oscillations — a separate but related physics program that calibrates detector response and tests standard oscillation parameters.

## 29. Source candidates and multimessenger context

Candidate neutrino sources span the same classes as gamma-ray sources but require hadronic processes: (i) AGN jets and cores (TXS 0506+056, NGC 1068); (ii) starburst galaxies (M82, NGC 253 — predicted to contribute ~10–20% of the diffuse flux); (iii) GRBs (prompt and afterglow emission — IceCube non-detections constrain models); (iv) tidal disruption events; (v) Galactic sources — SNRs, PWNe, the Galactic center, microquasars; (vi) the "neutrino fog" of unresolved faint sources contributing to the diffuse background. The multimessenger program — correlating neutrinos with gamma rays (Fermi-LAT, HAWC, LHAASO), X-rays (Swift, Chandra, NuSTAR), radio (VLA, ALMA) and gravitational waves (LIGO/Virgo/KAGRA) — is the primary strategy for identifying individual sources. The 2017 TXS 0506+056 multimessenger campaign (neutrino + gamma-ray flare + X-ray/radio follow-up) is the template.

## 30. Worked examples and order-of-magnitude checks

### 30.1 IceCube effective area and event rates

IceCube's effective area for ν_μ at 1 PeV is ~1 km² (track events) — roughly 10⁶ times smaller than a cosmic-ray air-shower array's effective area but with essentially zero background for point sources at high energy. The astrophysical diffuse flux ~2×10⁻¹⁸ GeV⁻¹cm⁻²s⁻¹sr⁻¹ at 100 TeV yields an event rate ~ few per year per flavor above 100 TeV — matching the observed ~100–200 high-energy events in 7.5 years. A single 290 TeV event like IC170922A has a probability ~10⁻⁴–10⁻⁵ of being atmospheric background — establishing it as astrophysical (DIRECTLY OBSERVED).

### 30.2 Waxman-Bahcall bound and the energy budget

The Waxman-Bahcall bound limits the neutrino flux from optically thin sources: E² Φ_ν ≲ few × 10⁻⁸ GeV cm⁻² s⁻¹ sr⁻¹. IceCube's measured flux ~10⁻⁸–10⁻⁷ is close to this bound — implying sources are moderately efficient at converting proton energy to neutrinos, and that the total energy budget in UHECRs and neutrinos is comparable. This bound is THEORETICALLY DERIVED (with assumptions about source transparency) and provides a powerful consistency check.

### 30.3 Glashow resonance check

The ν̄_e e⁻ → W⁻ resonance peaks at E_ν = M_W²/(2m_e) ≈ (80.4 GeV)²/(2×0.511 MeV) ≈ 6.3 PeV. A 6.3 PeV antineutrino has cross section σ ≈ 2π G_F M_W²/√2 × ... ≈ 10⁻³¹ cm² — about 100× the typical charged-current cross section at that energy. The detection of a cascade consistent with this resonance (IceCube 2021, single event with deposited energy ~6 PeV) confirms the Standard Model prediction in an astrophysical context (DIRECTLY OBSERVED, PRELIMINARY for astrophysical origin).

## 31. Summary of expansion additions

This depth-expansion pass added: (i) detailed IceCube detector description and landmark results (diffuse flux, TXS 0506+056, NGC 1068, Galactic plane, Glashow resonance); (ii) neutrino production physics including pion decay chains, flavor ratios at source vs Earth, and the neutrino-gamma-ray flux relation; (iii) other neutrino telescopes (KM3NeT, Baikal-GVD, IceCube-Gen2, TRIDENT); (iv) source candidates and the multimessenger strategy; and (v) worked examples for effective area, Waxman-Bahcall bound and Glashow resonance.

## 32. Atmospheric neutrinos and the oscillation program

A major side-product of neutrino telescopes is precision measurement of atmospheric neutrino oscillations — neutrinos produced by cosmic-ray interactions in Earth's atmosphere (p + N → π±/K± → μ± + ν_μ/ν̄_μ, followed by muon decay to ν_e). Super-Kamiokande established atmospheric neutrino oscillations in 1998 (Nobel Prize 2015); IceCube measures atmospheric neutrinos up to ~10 TeV where oscillations are negligible but the spectrum probes cosmic-ray composition and hadronic interactions; KM3NeT/ORCA will measure oscillation parameters (θ₂₃ octant, mass ordering) with atmospheric neutrinos at ~GeV energies. These measurements calibrate the detector's energy and angular response and test standard oscillation physics — providing the baseline against which astrophysical neutrino anomalies would be detected.

## 33. Neutrino astronomy beyond IceCube: proposed and future facilities

- **IceCube-Gen2**: planned ~8 km³ extension plus a ~500 km² radio array (RNO-G style) for >10 PeV neutrinos; will improve point-source sensitivity ~5× and enable the Glashow resonance to be used as a composition/astronomy tool.
- **KM3NeT/ARCA**: ~1 km³ in the Mediterranean, completion ~2028; northern-sky coverage including the Galactic center; will perform competitive diffuse-flux and point-source searches.
- **TRIDENT**: proposed ~7.5 km³ array in the South China Sea.
- **P-ONE**: proposed ~3 km³ array in the Pacific Ocean.
- **Baikal-GVD**: currently ~0.4 km³, expanding toward ~1 km³.
- **Space-based**: missions like POEMMA and EUSO concepts propose detecting optical Cherenkov/fluorescence from neutrino-induced upward-going showers — potentially extending sensitivity to >10¹⁹ eV neutrinos from UHECR interactions (cosmogenic neutrinos).
- **Radio arrays**: ARA, ARIANNA (Antarctica) and RNO-G (Greenland) detect Askaryan radio emission from neutrino showers, targeting >10¹⁷ eV neutrinos with ~100 km² effective areas at low cost.

## 34. Detection channels and background discrimination

Neutrino telescopes face backgrounds from: (i) atmospheric muons (dominant for downgoing events — mitigated by Earth absorption of neutrinos from below and by fiducial-volume cuts); (ii) atmospheric neutrinos (irreducible at <100 TeV — distinguished by spectral hardness: astrophysical flux has γ ~ 2.5 vs atmospheric γ ~ 3.7); (iii) detector noise and mis-reconstructed events. The "starting event" topology (vertex inside detector) is nearly background-free above ~60 TeV and was key to the 2013 diffuse-flux discovery. Point-source searches use likelihood analyses comparing on-source to off-source regions; the TXS 0506+056 alert (IceCube-170922A) triggered a global multimessenger follow-up campaign — the first real-time neutrino astronomy alert (DIRECTLY OBSERVED operational milestone).

## 35. Neutrino flavor physics and beyond-standard-model tests

IceCube's flavor-ratio measurements test: (i) standard three-flavor oscillations (predicting ~1:1:1 at Earth); (ii) sterile neutrino admixtures (which would distort ratios); (iii) Lorentz-invariance violation (energy-dependent flavor distortions); (iv) neutrino decay (would suppress ν_τ at high energy); (v) non-standard interactions. Current data are consistent with standard oscillations within ~20% uncertainties; IceCube-Gen2 and KM3NeT will improve this by ~an order of magnitude. The Glashow resonance event also tests the ν̄_e component of the flux — a direct probe of production mechanisms.

## 36. Neutrino astronomy's role in multimessenger astrophysics

Neutrinos are the only messengers that: (i) point directly back to sources (unlike charged cosmic rays, which are deflected by magnetic fields); (ii) penetrate dense environments (unlike gamma rays, which are absorbed by γγ pair production); (iii) are produced only by hadronic processes (unlike gamma rays, which can be leptonic). This makes neutrinos the decisive discriminator of hadronic acceleration — the smoking gun for cosmic-ray origins. The 2017 TXS 0506+056 event demonstrated the multimessenger workflow: neutrino alert → gamma-ray/X-ray/radio follow-up → source identification → theoretical modeling. Future detections of steady sources (starburst galaxies, Galactic sources) or transient coincidences (GRBs, TDEs, supernovae) will complete the picture of where and how the universe accelerates particles.

## 37. Neutrino source population synthesis

Population models predict the diffuse neutrino flux as the sum over source classes weighted by their luminosity functions and redshift evolution. Starburst galaxies are predicted to contribute ~10–30% of the diffuse flux at ~100 TeV (with a harder spectrum than AGN); AGN cores and jets contribute the remainder; Galactic sources (SNRs, PWNe) dominate below ~100 TeV in the Galactic plane direction. The measured diffuse spectrum's softness (γ ≈ 2.5–2.9) and the lack of strong anisotropy argue for a dominant extragalactic contribution at >100 TeV, possibly from a population of faint, numerous sources rather than rare bright ones — analogous to the unresolved X-ray background. The absence of detected point sources (other than TXS 0506+056 and NGC 1068) suggests either that sources are individually faint or that the flux is spread over many objects — a question IceCube-Gen2's improved sensitivity will address.

### 37.1 Worked example: starburst galaxy neutrino flux

For M82 at d ≈ 3.6 Mpc with star-formation rate ~10 M⊙/yr and cosmic-ray energy density ~100× Galactic: the neutrino luminosity L_ν ≈ (1/3) × L_CR × f_pp where f_pp ≈ 0.1–0.3 is the fraction of proton energy lost to pions. With L_CR ≈ 10⁴² erg/s (calorimetric estimate from gamma rays), L_ν ≈ 10⁴¹ erg/s. At 100 TeV the predicted flux Φ_ν ≈ L_ν/(4π d² E_ν) ≈ 10⁴¹/(4π (1.1×10²⁵)² × 10¹⁴ eV × 1.6×10⁻¹² erg/eV) ≈ 10⁴¹/(4π × 1.2×10⁵⁰ × 1.6×10²) ≈ 4×10⁻¹³ erg cm⁻² s⁻¹ ≈ 10⁻¹⁵ GeV⁻¹ cm⁻² s⁻¹ — below IceCube's point-source sensitivity (~10⁻¹² for a 1-year search) but potentially detectable in stacking analyses of nearby starbursts (NGC 253, M82, Arp 220, NGC 4945). IceCube stacking analyses of star-forming galaxies report ~2σ hints — PRELIMINARY.
## 22. Bibliography

### Reviews

- Halzen, F., & Klein, S. R. (2010), “Astrophysics with high-energy neutrinos,” *Reviews of Modern Physics* 82, 323–355.
- Kheirandish, A., & Mimura, Y. (2022), “High-energy astrophysical neutrinos,” *Progress in Particle and Nuclear Physics* 129, 104003.
- IceCube Collaboration (2020), “The IceCube Neutrino Observatory: instrumentation and online systems,” *Journal of Instrumentation* 15, P12015.

### Original papers

- Reines, F., & Cowan, C. L. (1956), “Detection of the free neutrino,” *Physical Review* 92, 830–831.
- Davis, R., Jr. (1968), “Solar neutrinos. I. A tentative detection,” *Physical Review Letters* 12, 303–305.
- Hirata, K., et al. (1987), “Observation of a neutrino burst from the supernova SN 1987A,” *Physical Review Letters* 58, 1490–1493.
- IceCube Collaboration (2013), “Evidence for High-Energy Extraterrestrial Neutrinos at the IceCube Detector,” *Science* 342, 1242856.
- IceCube Collaboration (2018), “Neutrino emission from the direction of the blazar TXS 0506+056,” *Science* 361, 147–151.
- IceCube Collaboration (2022), “Detection of a particle shower from astrophysical neutrino candidate,” *Nature* 591, 220–224.

### Mission documents

- IceCube public data releases and technical reports.
- KM3NeT technical design reports.
- Baikal-GVD technical reports.

## 23. Glossary

- **High-energy neutrino:** neutrino with energy >~100 MeV.
- **Astrophysical neutrino:** neutrino produced outside the Solar System/atmosphere.
- **Diffuse flux:** unresolved sum of many sources.
- **Point source:** localized neutrino emitter.
- **Flavor ratio:** relative ν_e:ν_μ:ν_τ fluxes.
- **Cherenkov detector:** detects light from charged particles.
- **IceCube:** cubic-kilometer neutrino telescope at South Pole.
- **KM3NeT:** Mediterranean neutrino telescope.
- **Baikal-GVD:** Lake Baikal neutrino telescope.

## 24. Equation and symbol index

- Pion decay: π⁺→μ⁺+ν_μ; μ⁺→e⁺+ν_e+ν̄_μ.
- Neutrino spectrum: dN_ν/dE_ν∝E_ν^-α.
- Flavor ratio at Earth: ≈1:1:1.
- Event rate: N=T∫A_eff(E)Φ(E)P_det(E)dE.
- Cross section: rises approximately linearly with energy above ~100 GeV.
- Optical depth: Earth opaque to up-going neutrinos above ~PeV.

## 25. Suggested further study

Read Halzen & Klein (2010) for review, Kheirandish & Mimura (2022) for modern overview, IceCube papers for data, KM3NeT/Baikal-GVD documents for future, and multimessenger papers for source associations. Study neutrino oscillations, hadronic interaction models and detector simulations.

## 26. The diffuse neutrino background and source-population studies

IceCube's discovery of a diffuse flux of high-energy astrophysical
neutrinos — first reported in 2013 and now measured with high
significance over more than a decade of operation — established that
neutrinos are produced throughout the universe, but the sources
responsible for the bulk of the flux remain unidentified. The
diffuse neutrino spectrum, extending from ~10 TeV to ~10 PeV, is
consistent with a power law of index ~2.5–2.7, steeper than the
E^-2 spectrum expected from simple shock-acceleration models, and
is normalized at roughly 10⁻⁸ GeV cm⁻² s⁻¹ sr⁻¹ at 100 TeV
[MULTI-OBSERVATION SUPPORTED]. The flavor composition measured from
the ratio of track to cascade events is consistent with the expected
1:1:1 ratio at Earth after oscillation, confirming that the neutrinos
are of astrophysical rather than atmospheric origin.

The search for point sources and source-class contributions has
produced several suggestive but not definitive results. The 2017
IceCube–TXS 0506+056 association — a ~3σ excess of high-energy
neutrinos coincident with a gamma-ray flare from a blazar at
redshift z = 0.34 — provided the first evidence for an extragalactic
neutrino source, though the statistical significance and the
interpretation of the accompanying gamma-ray emission remain
debated. Subsequent analyses have identified additional candidate
sources, including NGC 1068 (a nearby Seyfert galaxy) and a growing
list of blazar candidates, but none has reached the 5σ discovery
threshold individually. The non-detection of significant clustering
in the arrival directions of the diffuse flux places constraints on
the contribution from rare, bright sources and suggests that the
flux may be dominated by a population of faint or numerous sources
— star-forming galaxies, AGN, or a yet-unidentified class — rather
than by a few dominant sources [CONTESTED].

The flavor composition and energy spectrum of the diffuse flux
provide constraints on the source physics. The measured flavor
ratios are consistent with pion-decay origin (with the expected
oscillation-averaged 1:1:1 ratio), ruling out purely neutron-decay
or muon-damped scenarios at high significance. The steep spectrum
suggests either a population of sources with intrinsically steep
injection spectra or significant energy-dependent attenuation
(e.g., by gamma-gamma absorption in the sources or by neutrino
oscillation effects). The absence of a detected cutoff up to ~10 PeV
places constraints on the maximum proton energy in the sources and
on the density of target photons or gas. Future detectors —
IceCube-Gen2 with its tenfold increase in effective volume, KM3NeT
in the Mediterranean, and Baikal-GVD in Lake Baikal — will improve
the sensitivity to point sources and the diffuse flux by an order
of magnitude, enabling population studies that will determine
whether the neutrino sky is dominated by AGN, star-forming
galaxies, or a new class of sources, and whether the highest-energy
neutrinos trace the same sources as the highest-energy cosmic rays.

