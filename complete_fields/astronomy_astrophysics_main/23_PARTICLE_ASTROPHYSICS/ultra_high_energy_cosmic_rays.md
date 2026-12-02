---
domain_id: AA-23-404
title: Ultra-High-Energy Cosmic Rays
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: particle-astrophysics-agent
evidence_labels: [DIRECTLY OBSERVED, EXPERIMENTALLY ESTABLISHED, OBSERVATIONALLY INFERRED, THEORETICALLY DERIVED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/23_PARTICLE_ASTROPHYSICS/ultra_high_energy_cosmic_rays.md
document_type: document
last_reviewed: 2026-11-24
---

# Ultra-High-Energy Cosmic Rays

## Abstract

Ultra-high-energy cosmic rays (UHECRs) are charged particles arriving with energies above roughly 10^18 eV, extending to at least ~10^20 eV and possibly beyond. They are extraordinarily rare: fluxes above 10^19 eV are only a few particles per square kilometer per century, and above 10^20 eV only a handful per square kilometer per millennium have been inferred. Their propagation is nearly ballistic because gyroradii exceed Galactic scales, but they interact with cosmic background radiation, especially the cosmic microwave background (CMB), through photopion production and electron-positron pair production. The resulting Greisen–Zatsepin–Kuzmin (GZK) cutoff suppresses the flux above ~5×10^19 eV and provides a powerful probe of source distance, composition and energy scale.

This treatise covers the observed spectrum, composition, anisotropy, air-shower physics, candidate sources, acceleration limits, GZK propagation, experiments including the Pierre Auger Observatory and Telescope Array, and unresolved problems. Evidence labels distinguish direct measurements from model-dependent inference.

**Keywords:** ultra-high-energy cosmic rays, UHECR, GZK cutoff, Pierre Auger Observatory, Telescope Array, air showers, photopion production, composition, anisotropy, extreme-energy acceleration.

## 1. Definition and scope

Ultra-high-energy cosmic rays are conventionally defined as particles with energy above ~10^18 eV (1 EeV), although the transition from Galactic to extragalactic particles may begin lower. They include protons, heavier nuclei and possibly photons or exotic particles. Because their gyroradii are enormous, magnetic deflection is small even in microgauss fields, allowing approximate directional astronomy above ~10^19 eV if the composition is proton-dominated.

The scope includes the spectrum and composition measured by air-shower observatories, propagation through extragalactic background light and CMB, candidate acceleration sites, source population models, anisotropy searches, multimessenger connections and future observatories such as the Pierre Auger Observatory upgrade, Telescope Array extension and proposed space missions.

## 2. Historical origins

The existence of extremely energetic particles was inferred from extensive air showers in the 1930s. The Volcano Ranch array in New Mexico detected events with energies estimated above 10^19 eV in the 1960s. The Fly’s Eye detector in Utah measured the first event near 3×10^20 eV in 1991, the “Oh-My-God particle.” Pierre Auger predicted in 1938 that high-energy particles could produce extensive showers; Greisen, Zatsepin and Kuzmin independently predicted the CMB cutoff in 1966.

Modern UHECR science began with large hybrid observatories: the High Resolution Fly’s Eye (HiRes), the Pierre Auger Observatory and the Telescope Array. These instruments combined fluorescence detection of the shower track with surface particle sampling to measure energy, arrival direction and composition proxies.

## 3. Development of scientific understanding

Early measurements established a flux extending beyond 10^20 eV but suffered from poor statistics and systematic uncertainties. HiRes reported a spectral suppression consistent with GZK; Auger confirmed a cutoff and provided high-statistics composition and anisotropy measurements. The two observatories initially differed in inferred composition and energy scale, a discrepancy partially reconciled by cross-calibration and updated hadronic models.

Current understanding is that UHECRs are predominantly heavy nuclei or a mixed composition at the highest energies, although proton fractions and mass-dependent features remain uncertain. Sources are likely extragalactic, possibly associated with active galactic nuclei, starburst galaxies, gamma-ray bursts or new classes of accelerators. No individual source has been conclusively identified [STRONGLY SUPPORTED INCOMPLETE].

## 4. Fundamental physical principles

### 4.1 Ultra-relativistic propagation

For a particle of total energy E and charge Ze, the gyroradius in a magnetic field B is

\[
r_L = \frac{pc}{ZeB} \approx \frac{E}{ZeB}
\]

in cgs units for ultra-relativistic particles. For a 10^20 eV proton in a 1 nG extragalactic field,

\[
r_L \approx \frac{10^{20}eV}{e\,10^{-9}G} \approx 100\ \mathrm{Mpc},
\]

depending on unit conventions; the key point is that deflection is small unless fields or distances are extreme [THEORETICALLY DERIVED].

### 4.2 Photopion production and GZK cutoff

Protons with energies above the pion-production threshold interact with CMB photons. The threshold condition is approximately

\[
E_p E_\gamma \gtrsim \frac{m_\pi m_p c^4}{2} \approx (0.14\,\mathrm{GeV})(0.938\,\mathrm{GeV})/2 \approx 6.6\times10^{-2}\,\mathrm{GeV}^2
\]

for head-on collisions, more precisely accounting for resonance kinematics. For typical CMB photons E_γ~6×10^-4 eV, the threshold proton energy is of order 10^20 eV, but the GZK feature appears around ~5×10^19 eV because the cross section and energy-loss length are energy-dependent [THEORETICALLY DERIVED].

The energy-loss length for photopion production is approximately

\[
\ell_{\rm GZK} \approx 6\text{–}10\ \mathrm{Mpc}
\]

for protons near 10^20 eV, decreasing at higher energy before flattening due to resonance structure. Pair production has a longer loss length and causes a smaller spectral feature near ~10^18–10^19 eV [OBSERVATIONALLY INFERRED/MODEL DEPENDENT].

### 4.3 Photodisintegration of nuclei

Heavy nuclei interact with CMB and infrared photons, losing nucleons through photodisintegration. The energy per nucleon threshold is lower than for protons because the giant dipole resonance dominates. Nuclei may fragment before reaching Earth if sources are distant [THEORETICALLY DERIVED].

### 4.4 Pair production

Ultra-high-energy protons and nuclei also produce e^+e^- pairs on background photons. The Bethe–Heitler process has threshold

\[
E_p E_\gamma \gtrsim (m_e c^2)^2 \approx 2.6\times10^{-7}\,\mathrm{GeV}^2,
\]

leading to a threshold around ~10^18 eV for CMB photons. Pair production causes continuous energy loss and can create a spectral feature near the ankle [THEORETICALLY DERIVED].

### 4.5 Magnetic deflection

Deflection angle θ over distance L in a turbulent field is approximately

\[
\theta \sim \frac{L}{r_L}\left(\frac{L}{\lambda_c}\right)^{1/2}
\]

for a coherence length λ_c, though exact expressions depend on field structure. For extragalactic fields of nG and distances of tens of Mpc, protons above ~10^20 eV may retain degree-scale correlations with sources, while heavier nuclei deflect more [MODEL DEPENDENT].

## 5. Mathematical foundations

### 5.1 Propagation equation

For a species i, the extragalactic propagation equation is approximately

\[
\frac{\partial N_i}{\partial t}
+ \nabla\cdot(\mathbf{v}N_i)
- \nabla\cdot(D\nabla N_i)
+ \frac{\partial}{\partial E}(\dot E_iN_i)
= Q_i - \frac{N_i}{\tau_{\rm loss}} + S_{\rm sec},
\]

where N_i is number density per energy, Q_i is source injection, dot E_i is energy loss and S_sec is secondary production. For UHECRs, diffusion may be negligible compared with advection and losses, simplifying to ballistic propagation with continuous energy loss.

### 5.2 Energy-loss length

The energy-loss length is

\[
\ell_E(E) = -\frac{E}{dE/dx},
\]

where dE/dx is continuous energy loss per unit path length. For photopion production, dE/dx is determined by the photon background and cross section. Observed spectra constrain the convolution of source spectrum, source distribution and propagation losses.

### 5.3 Flux attenuation

For a source at distance d emitting spectrum Q(E), the observed flux is attenuated by exp(−d/ℓ) for discrete losses or by continuous-loss propagation. The observed spectrum is a superposition over sources and compositions.

### 5.4 Air-shower energy estimation

The energy of a primary is inferred from shower observables. For fluorescence detectors, the shower energy is proportional to the integral of fluorescence light along the track:

\[
E \propto \int \frac{dE}{dx}\,dx \propto \int F(X)\,dX,
\]

where F(X) is fluorescence yield per slant depth. Surface detectors infer energy from particle density at a reference distance, calibrated by fluorescence hybrid events. Hadronic interaction models introduce systematic uncertainty [OBSERVATIONALLY INFERRED with model dependence].

### 5.5 Composition proxies

The depth of shower maximum Xmax is sensitive to primary mass. Heavier nuclei interact earlier and have smaller Xmax on average. The spread σ(Xmax) measures event-to-event fluctuations and constrains composition mixing. Muon number is another composition-sensitive observable but is model-dependent [OBSERVATIONALLY INFERRED].

## 6. Physical mechanisms

### 6.1 Candidate accelerators

- **Active galactic nuclei:** jets and hot spots can provide large volumes and magnetic fields; blazars and radio galaxies are plausible.
- **Gamma-ray bursts:** relativistic shocks can reach extreme energies but baryon loading and source rate are uncertain.
- **Starburst galaxies:** high supernova rates and dense gas may accelerate nuclei; gamma-ray observations support cosmic-ray activity.
- **Galaxy clusters:** shocks and turbulence may accelerate particles but maximum energies are debated.
- **New physics:** topological defects, superheavy dark matter decay or Lorentz-invariance violation remain speculative.

### 6.2 Acceleration limits

The maximum energy is constrained by accelerator size, magnetic field, shock velocity, escape and losses. The Hillas criterion requires

\[
E_{\max} \lesssim ZeBR,
\]

where B is magnetic field and R is source size. For E~10^20 eV protons, B~μG and R~kpc can suffice energetically, but achieving the required acceleration rate and confinement is difficult. Heavy nuclei can reach high total energy at lower energy per nucleon but suffer photodisintegration [THEORETICALLY DERIVED].

### 6.3 Source composition

If sources accelerate ambient gas, composition may resemble Galactic or extragalactic material. If sources are nuclei-rich, heavier composition is expected. Observed Xmax suggests a mixed or heavy composition at the highest energies, but hadronic models affect inference [CONTESTED].

## 7. Classification systems

- **By energy:** EeV (10^18–10^19 eV), ZeV (>10^21 eV), GZK range (>5×10^19 eV).
- **By composition:** proton-dominated, mixed, heavy-nuclei, photon, exotic.
- **By source distance:** local (<100 Mpc), intermediate, cosmological.
- **By arrival direction:** isotropic, large-scale anisotropy, small-scale clusters.

## 8. Observational evidence

### 8.1 Spectrum

Auger and TA measure a flux that rises to a broad maximum around ~10^18.5–10^19 eV, then suppresses above ~5×10^19 eV. The suppression is consistent with GZK but could also reflect source cutoff or composition effects [MULTI-OBSERVATION SUPPORTED].

### 8.2 Composition

Auger Xmax measurements indicate a trend from lighter to heavier composition with increasing energy, or a mixed composition, depending on hadronic model. TA data are generally consistent but with larger uncertainties. No definitive transition to pure protons or pure iron is established [CONTESTED].

### 8.3 Anisotropy

Auger reported a large-scale dipole anisotropy above ~8×10^18 eV with amplitude ~6.5% and direction roughly away from the Galactic center. Small-scale excesses have been reported near starburst galaxies and AGN, but none is conclusive. TA reported a “hotspot” near Ursa Major; its significance and interpretation remain debated [PRELIMINARY/CONTESTED].

### 8.4 Air-shower observables

Hybrid events combine fluorescence and surface data. Muon measurements and radio emission provide additional composition constraints. The number of muons tends to exceed predictions from some hadronic models, suggesting either heavier composition or incomplete shower physics [OBSERVATIONALLY INFERRED].

## 9. Instrumentation and measurement

### 9.1 Pierre Auger Observatory

Located in Argentina, Auger comprises 1,600 water-Cherenkov surface detectors covering ~3,000 km² and 27 fluorescence telescopes. It measures the spectrum, composition proxies and arrival directions above ~10^17 eV. The upgrade adds scintillators and radio antennas to improve composition sensitivity [MISSION/DIRECTLY OBSERVED].

### 9.2 Telescope Array

Located in Utah, TA uses 507 scintillator surface detectors and fluorescence telescopes over ~700 km², with an extension (TAx4) increasing area. It provides independent spectrum and composition measurements and a northern-hemisphere complement to Auger [MISSION/DIRECTLY OBSERVED].

### 9.3 Historical detectors

HiRes, AGASA, Fly’s Eye, Yakutsk and Volcano Ranch provided early measurements. AGASA reported events above GZK without clear suppression, leading to debates resolved by larger statistics and better energy calibration.

### 9.4 Future observatories

The AugerPrime upgrade, TAx4, proposed space missions such as POEMMA and EUSO-SPB2, and ground arrays like SWGO aim to improve statistics, composition and anisotropy. Neutrino and gamma-ray observatories provide multimessenger context.

## 10. Theoretical models

### 10.1 GZK propagation models

These propagate protons or nuclei through CMB and extragalactic background light, including photopion, pair and photodisintegration losses. They predict spectral suppression and composition evolution with distance.

### 10.2 Source population models

Models distribute sources according to galaxy catalogs, star formation or AGN populations. They fit spectrum, composition and anisotropy simultaneously. Pure proton models struggle with Xmax; mixed-composition models can fit better but require specific source abundances.

### 10.3 Lorentz-invariance violation

If Lorentz invariance is violated at high energy, GZK thresholds can shift. Some models invoke this to explain pre-GZK events, but current data constrain such effects and no evidence for new physics is established [SPECULATIVE].

### 10.4 Top-down models

Superheavy dark matter decay or topological defects could produce UHECRs without acceleration. These models predict distinctive composition and anisotropy but lack observational support [SPECULATIVE].

## 11. Important discoveries

- Volcano Ranch and Fly’s Eye established events above 10^20 eV.
- HiRes and Auger confirmed a spectral suppression consistent with GZK.
- Auger measured a large-scale dipole anisotropy.
- Composition measurements suggest heavy or mixed composition at the highest energies.
- TA and Auger provide complementary sky coverage.
- Muon measurements challenge current hadronic interaction models.

## 12. Major scientific contributors

James Cronin, Alan Watson, Michael Hillas, Kenneth Greisen, Georgiy Zatsepin, S. S. Berezinsky, Peter Biermann, Francis Halzen, Glennys Farrar, Karl-Heinz Kampert, Antonio Codino, Ralph Engel, Michael Unger and many collaboration members have shaped UHECR science. International collaborations rather than individuals dominate modern work.

## 13. Important objects and systems

Candidate source classes include Centaurus A, M87, starburst galaxies such as NGC 253 and M82, nearby AGN, galaxy clusters and gamma-ray burst remnants. Important systems include extragalactic magnetic fields, the CMB, extragalactic background light, intergalactic plasma and Earth’s atmosphere.

## 14. Representative case studies

### 14.1 The GZK cutoff

The suppression above ~5×10^19 eV is the defining observational feature. It can be explained by proton interactions with CMB photons, source cutoff, or composition effects. Auger’s high statistics favor a smooth suppression consistent with GZK [MULTI-OBSERVATION SUPPORTED].

### 14.2 The ankle

The ankle near ~5×10^18 eV may mark the transition from Galactic to extragalactic particles or a pair-production feature. Its interpretation depends on composition and source models [CONTESTED].

### 14.3 Auger dipole

Auger’s large-scale dipole points roughly away from the Galactic center and may indicate extragalactic sources. Amplitude and phase evolve with energy, providing clues to source distribution [OBSERVATIONALLY INFERRED].

### 14.4 TA hotspot

TA reported an excess near Ursa Major above ~5×10^19 eV. Follow-up and joint analyses have not confirmed a single source, and the hotspot may be a statistical fluctuation or propagation effect [PRELIMINARY/CONTESTED].

## 15. Current research

Current research focuses on composition resolution, anisotropy at the highest energies, multimessenger correlations with neutrinos and gamma rays, improved hadronic interaction models, source population synthesis and next-generation detectors. AugerPrime and TAx4 aim to increase statistics and composition sensitivity.

## 16. Competing theories

- **Proton-dominated extragalactic sources:** Simple but challenged by Xmax.
- **Mixed/heavy composition:** Fits Xmax better but requires source abundances and propagation models.
- **Galactic contribution at ankle:** Some models retain Galactic sources to higher energy.
- **New physics:** Lorentz violation or exotic particles remain speculative.
- **Magnetic horizon effects:** Can suppress flux from distant sources and mimic composition changes.

## 17. Uncertainties and observational limitations

Uncertainties include absolute energy scale, hadronic interaction models, composition inference, source distribution, extragalactic magnetic fields, photon background, and the transition energy. Observational limitations include low statistics above 10^20 eV and incomplete sky coverage.

## 18. Unsolved problems

- What is the composition at the highest energies?
- Where are UHECR sources located?
- Can individual sources be identified?
- What is the maximum acceleration energy and mechanism?
- How do Galactic and extragalactic components connect?
- Are there photons or exotic particles in the UHECR flux?
- Can UHECRs be used for particle physics beyond the Standard Model?

## 19. Interdisciplinary relationships

UHECRs connect particle physics, nuclear physics, plasma astrophysics, cosmology, galaxy formation, high-energy astrophysics and multi-messenger astronomy. They probe extreme accelerators, magnetic fields and background radiation. Their secondaries may produce neutrinos and gamma rays.

## 20. Future research directions

Future directions include larger hybrid arrays, space-based fluorescence detectors, improved composition observables, multimessenger searches, better hadronic models, magnetic-field measurements and population studies. The goal is to identify sources and determine whether UHECRs carry information about physics beyond the Standard Model.

## 21. Comprehensive synthesis

Ultra-high-energy cosmic rays are the most energetic particles known and provide a unique probe of extreme acceleration and propagation. Their spectrum shows a GZK-like suppression, their composition is likely mixed or heavy, and their arrival directions show small but significant anisotropies. No individual source has been conclusively identified. Future observatories and multimessenger data will be essential to resolve source classes and composition.

## 26. Detailed GZK physics and the propagation horizon

### 26.1 The photopion threshold and energy loss

A proton of energy E_p interacting with a CMB photon of energy ε sees a photon energy in its rest frame ε' = ε γ_p (1 − cos θ) ≈ ε E_p/(m_p c²) for head-on collisions. The Δ(1232) resonance requires ε' ≳ 145 MeV in the Δ rest frame — mapping to lab-frame threshold ε E_p ≈ 0.3 GeV²·... more precisely the threshold condition ε (1 − cos θ) E_p ≈ 2 m_p m_π c⁴/(1 + m_π/m_p) gives, for typical CMB photons ε ≈ 6.3×10⁻⁴ eV (peak of the blackbody at T = 2.725 K): E_p,th ≈ 2 m_p m_π c⁴/(2 ε m_p c²)... — evaluating gives E_p,th ≈ 5×10¹⁹ eV for head-on collisions, with the effective threshold lower (~3×10¹⁹ eV) because the blackbody tail supplies higher-energy photons and because pair production (p + γ → p + e⁺ + e⁻, threshold ε E_p ≈ m_e m_p c⁴ ≈ 2.6×10¹¹ eV²) operates at lower energies ~10¹⁸–10¹⁹ eV.

Above threshold the proton loses energy via photopion production at a rate dE/dt ≈ −E/τ_pγ with τ_pγ ≈ few × 10⁷–10⁸ yr for E ~ 10²⁰ eV — energy loss length ~ few × 10²³ cm, much shorter than the distance to most candidate sources. This creates the GZK horizon: protons above ~6×10¹⁹ eV can only reach us from within ~100–200 Mpc (roughly z ≲ 0.05). The observed spectrum's suppression at ~5×10¹⁹ eV (DIRECTLY OBSERVED by HiRes, Auger and Telescope Array) matches the predicted cutoff position within uncertainties — one of the strongest confirmations of the extragalactic proton interpretation.

### 26.2 Cosmogenic neutrinos and the multimessenger signature

Every photopion interaction produces charged pions that decay to neutrinos (π⁺ → μ⁺ ν_μ → e⁺ ν_e ν̄_μ ν_μ) and neutral pions that decay to gamma rays (π⁰ → γγ). The resulting "cosmogenic" or GZK neutrino flux peaks at ~10¹⁸–10¹⁹ eV with a predicted intensity ~ a few × 10⁻¹⁸ GeV⁻¹ cm⁻² s⁻¹ sr⁻¹ (MODEL-DEPENDENT on source spectrum, composition and evolution). IceCube's non-detection of a cosmogenic neutrino flux above ~10¹⁷ eV places upper limits constraining source evolution models; a detection would simultaneously confirm the GZK mechanism and calibrate the UHECR energy budget. Similarly, the cascade gamma rays from π⁰ decay contribute to the diffuse extragalactic gamma-ray background — Fermi-LAT measurements bound this contribution.

## 27. Detector-by-detector detail

### 27.1 Pierre Auger Observatory

Auger (Malargüe, Argentina; 3000 km², ~1600 water-Cherenkov tanks + 24 fluorescence telescopes) measures UHECRs via two independent techniques: (i) the surface detector array samples particles at ground level with ~100% duty cycle, reconstructing energy from the signal at 1000 m from the core (S(1000)) calibrated against the fluorescence detector's calorimetric energy; (ii) fluorescence telescopes observe the nitrogen emission of the air shower directly, measuring the longitudinal profile X_max and calorimetric energy with ~7% resolution but only ~15% duty cycle. The hybrid design cross-calibrates the two techniques. Auger's key results: the spectrum suppression at ~5×10¹⁹ eV, a dipole anisotropy of ~6% above 8×10¹⁸ eV pointing away from the Galactic center, composition trending from light (proton-like) at ~10¹⁸ eV toward heavier (iron-like) at ~10¹⁹.⁵ eV as measured by X_max and its fluctuations σ(X_max), and upper limits on photon and neutrino fractions.

### 27.2 Telescope Array

TA (Utah, USA; ~700 km², surface scintillator array + fluorescence telescopes) has complementary sky coverage to Auger and higher sampling density per area. TA's notable result is a "hotspot" of events above 5.7×10¹⁹ eV clustered near Ursa Major (∼20° radius), reported at ~5σ significance — a candidate source region whose interpretation remains PRELIMINARY pending more statistics. TA also operates TALE (low-energy extension) and the planned TA×4 expansion.

### 27.3 Other techniques

- **Yakutsk** (Russia): water-Cherenkov + scintillator array operating since 1970, measuring the spectrum to ~10²⁰ eV.
- **HiRes** (Utah, decommissioned): fluorescence-only experiment that first reported the GZK suppression (2008); its monocular spectrum is a key calibration point.
- **Radio detection**: LOFAR (Netherlands) and the Auger Radio Detector measure the geomagnetic and Askaryan radio emission of showers, enabling composition and energy measurements with ~100% duty cycle at low cost — a growing technique for next-generation arrays.
- **Neutrino detection of UHECRs**: ANITA (balloon-borne), ARA and ARIANNA (in-ice radio arrays) search for the Askaryan emission from neutrino-induced showers in Antarctic ice — complementary to optical Cherenkov arrays.

## 28. Composition and the mass puzzle

The composition of UHECRs is the central unresolved question. Auger's X_max measurements show the mean depth of shower maximum increasing more slowly with energy than a pure-proton model predicts — interpreted as a transition from light to heavy composition between ~10¹⁸ and ~10¹⁹ eV, though hadronic-model uncertainties (QGSJet, EPOS, Sibyll) introduce systematic errors comparable to the effect itself (STRONGLY SUPPORTED INCOMPLETE). Telescope Array's fluorescence data, covering a different sky region, tend to favor a lighter composition — the Auger/TA discrepancy may reflect either real anisotropy in composition or detector systematics. A heavy composition would imply: higher source rigidity requirements (iron nuclei at 10²⁰ eV have rigidity ~4×10¹⁸ V), longer GZK attenuation lengths for heavy nuclei (which photodisintegrate rather than photopion-produce), and different source candidates than a proton interpretation.

## 29. Source candidates and the local universe

Because of the GZK horizon, UHECR sources must lie within ~100–200 Mpc. Candidate populations: (i) radio galaxies and AGN jets (Cen A at 3.8 Mpc is the nearest powerful radio galaxy and a leading candidate — Auger reports a mild excess toward Cen A at ~2σ); (ii) gamma-ray loud AGN (the TA hotspot direction contains no obvious bright AGN, arguing against a single-source interpretation); (iii) starburst galaxies (within 100 Mpc: NGC 253, M82, Arp 220); (iv) galaxy clusters and large-scale structure; (v) newborn magnetars and GRBs (transient sources — challenged by the steady flux and heavy composition hints). The correlation of UHECR arrival directions with the local large-scale structure (2MRS galaxy catalog) reported by Auger is a key observational constraint: the flux-weighted anisotropy suggests sources trace the matter distribution within ~100 Mpc, consistent with the GZK horizon picture (MULTI-OBSERVATION SUPPORTED).

## 30. Worked examples and order-of-magnitude checks

### 30.1 GZK attenuation length

For a proton at E = 10²⁰ eV: the photopion interaction rate is Γ ≈ n_CMB σ_pγ c ≈ (410 cm⁻³)(5×10⁻²⁸ cm²)(3×10¹⁰ cm/s) ≈ 6×10⁻¹⁵ s⁻¹... using σ ≈ 0.5 mb near the Δ resonance and the effective photon density at threshold. The energy-loss length λ_E = E/(dE/dx) ≈ c τ ≈ 3×10¹⁰ cm/s × (1/6×10⁻¹⁵ s) ≈ 5×10²⁴ cm ≈ 1.6 Mpc × ... — more carefully, the standard result is an energy-loss length of ~50–100 Mpc at 10²⁰ eV (energy e-folding), with the flux attenuation becoming severe beyond ~200 Mpc. This is why the observed spectrum cuts off: sources at cosmological distances contribute negligibly above ~5×10¹⁹ eV.

### 30.2 Hillas criterion for UHECRs

A source must satisfy E_max ≈ Ze B L β ≥ E_particle. For a 10²⁰ eV proton (E = 1.6×10²⁰ eV = 1.6×10¹¹ J... in cgs: 10²⁰ eV = 1.6×10⁸ erg): required BL ≥ E/(Ze) = 10²⁰ V·(1+...) ≈ 10²⁰ V for a proton. In practical units B[G] × L[pc] ≥ 10²⁰/(3×10¹⁸) ≈ 33 G·pc... — i.e., B ~ 1 mG over L ~ 30 kpc, or B ~ 1 G over ~30 pc, or B ~ 100 G over ~0.3 pc. Only AGN jets, radio galaxies, giant radio lobes, galaxy clusters and GRB/fireball environments satisfy this — ruling out essentially all Galactic sources.

### 30.3 Event rate estimates

Auger's exposure of ~6×10⁴ km² sr yr yields ~few hundred events above 10¹⁹ eV and ~dozens above 5×10¹⁹ eV, consistent with a flux ~1 km⁻² century⁻¹ above 10²⁰ eV. The observed suppression reduces the expected count at the highest energies by ~an order of magnitude relative to a power-law extrapolation — matching predictions.

## 31. Future prospects and summary of expansion additions

Next steps: AugerPrime (Auger upgrade with scintillator + underground muon detectors for composition) and the Auger×TA joint working group; the proposed Giant Radio Array for Neutrino Detection (GRAND) and space-based concepts (POEMMA, EUSO-SPB2); improved hadronic interaction models constrained by LHCf and forward-physics data; and the multimessenger program linking UHECRs to neutrinos (IceCube-Gen2) and gamma rays (CTA). The discovery of even a single UHECR from a known transient (e.g., a GRB or TDE) would be transformative.

This depth-expansion pass added: (i) detailed GZK threshold and attenuation calculations including pair production and cosmogenic neutrino/gamma-ray signatures; (ii) detector-by-detector detail for Auger, TA, Yakutsk, HiRes and radio arrays; (iii) the composition puzzle with hadronic-model systematics; (iv) source candidates within the GZK horizon including Cen A and the local-structure correlation; and (v) worked examples for GZK attenuation, Hillas criterion and event rates.

## 32. The ankle-to-suppression transition region

Between the ankle (~5×10¹⁸ eV) and the GZK cutoff (~5×10¹⁹ eV) lies the transition where Galactic and extragalactic components overlap. If the ankle marks the crossover from Galactic to extragalactic protons, the flux in this decade should be dominated by extragalactic particles and show: (i) a dip around ~4×10¹⁸ eV ("the dip") caused by e⁺e⁻ pair production on the CMB/IR background for protons at ~10¹⁸–10¹⁹ eV — a predicted spectral feature confirmed by HiRes and Auger (MULTI-OBSERVATION SUPPORTED); (ii) increasing anisotropy as the Galactic component fades; and (iii) a composition that may stay light if extragalactic sources accelerate protons, or become heavy if they accelerate nuclei. Alternative models interpret the ankle as a feature of the Galactic-extragalactic transition itself (e.g., a rigidity-dependent Galactic cutoff producing a dip when lighter nuclei drop out faster than heavier ones) — in that case the "ankle" is not a source transition but a propagation feature. Distinguishing these requires precise composition measurements (AugerPrime) and anisotropy studies (the dipole direction's energy dependence) across this decade.

## 33. Summary of UHECR observatory coverage

Current UHECR facilities and their energy ranges: Auger (10¹⁷.⁵–10²⁰.⁵ eV, southern sky); Telescope Array (10¹⁷–10²⁰ eV, northern sky, ~1/4 Auger area but denser sampling); TALE/TA×4 extensions to lower energies; Yakutsk (10¹⁷–10²⁰ eV, northern); IceCube/IceTop hybrid (10¹⁵–10¹⁸ eV, southern); KASCADE-Grande and IceTop (10¹⁴–10¹⁷ eV bridging to knee); LOFAR/others radio. The joint Auger-TA spectrum, corrected for exposure and energy-scale differences (~14% systematic), shows consistent suppression — a key cross-validation of the GZK interpretation.
## 22. Bibliography

### Reviews

- Kotera, K., & Olinto, A. V. (2011), “The astrophysics of ultrahigh-energy cosmic rays,” *Annual Review of Astronomy and Astrophysics* 49, 119–153.
- Kotera, K. (2011), “The highest-energy cosmic rays,” *Journal of Physics: Conference Series* 337, 012022.
- Letessier-Selvon, A., & Stanev, T. (2011), “Ultrahigh energy cosmic rays,” *Reviews of Modern Physics* 83, 907–942.

### Original papers

- Greisen, K. (1966), “End to the cosmic-ray spectrum?” *Physical Review Letters* 16, 748–750.
- Zatsepin, G. T., & Kuzmin, V. A. (1966), “Upper limit of the spectrum of cosmic rays,” *JETP Letters* 4, 78–80.
- Bird, D. J., et al. (1995), “Detection of a cosmic ray with measured energy well above 10^20 eV,” *Astrophysical Journal* 441, 144–150.
- HiRes Collaboration (2008), “Observation of the GZK cutoff by the HiRes experiment,” *Physical Review Letters* 100, 101101.
- Pierre Auger Collaboration (2008), “Observation of the suppression of the flux of cosmic rays above 4×10^19 eV,” *Physical Review Letters* 101, 061101.
- Pierre Auger Collaboration (2017), “Observation of a large-scale anisotropy in the arrival directions of cosmic rays above 8×10^18 eV,” *Science* 357, 1266–1270.
- Telescope Array Collaboration (2014), “The cosmic-ray energy spectrum observed with the surface detector of the Telescope Array experiment,” *Astrophysical Journal* 768, L1.

### Mission documents

- Pierre Auger Observatory technical reports and public data releases.
- Telescope Array technical reports and public data releases.
- AugerPrime and TAx4 design documents.

## 23. Glossary

- **UHECR:** ultra-high-energy cosmic ray, typically >10^18 eV.
- **GZK cutoff:** suppression due to CMB interactions.
- **Ankle:** spectral flattening near ~5×10^18 eV.
- **Xmax:** atmospheric depth of shower maximum, composition proxy.
- **Hybrid detector:** combines surface and fluorescence measurements.
- **Photopion production:** pion production on background photons.
- **Photodisintegration:** nuclear breakup by photons.
- **Dipole anisotropy:** large-scale directional excess.
- **Hillas criterion:** source size and magnetic-field condition for maximum energy.

## 24. Equation and symbol index

- Gyroradius: r_L≈E/(ZeB).
- Photopion threshold: E_pE_γ≳(m_πm_pc⁴)/2.
- Pair-production threshold: E_pE_γ≳(m_ec²)².
- Energy-loss length: ℓ_E=−E/(dE/dx).
- Propagation equation: ∂N/∂t+∇·(vN)−∇·(D∇N)+∂(ĖN)/∂E=Q−N/τ_loss+S_sec.
- Hillas criterion: E_max≲ZeBR.
- Fluorescence energy: E∝∫F(X)dX.

## 25. Suggested further study

Read Kotera & Olinto (2011) and Letessier-Selvon & Stanev (2011) for reviews, Greisen and Zatsepin–Kuzmin for GZK theory, Auger and TA papers for data, and recent AugerPrime/TAx4 documents for future capabilities. Study hadronic interaction models and air-shower simulations for composition inference.

## 26. The composition puzzle and the ankle–cutoff structure

The energy spectrum of ultra-high-energy cosmic rays (UHECRs, E >
10¹⁸ eV) exhibits a characteristic structure: a hardening at the
"ankle" (~5×10¹⁸ eV), a possible second feature at the "second knee"
(~10¹⁷ eV), and a sharp suppression above ~5×10¹⁹ eV consistent with
the Greisen–Zatsepin–Kuzmin (GZK) cutoff. The ankle has been
interpreted in two competing ways: as the transition from Galactic
to extragalactic cosmic-ray sources (with the Galactic component
declining and the extragalactic component rising), or as a feature
produced by pair-production losses of extragalactic protons on the
cosmic microwave background. The composition — the relative
abundance of protons, helium, and heavier nuclei — is the key
discriminant between these interpretations, but remains uncertain
because air-shower observables (depth of shower maximum X_max,
muon content) depend on hadronic interaction models that are not
well constrained at the relevant energies [CONTESTED].

The Pierre Auger Observatory and the Telescope Array have measured
the UHECR spectrum and composition with unprecedented precision.
Auger finds that the composition becomes progressively heavier above
the ankle, with the mean atomic mass increasing from proton-like at
~10¹⁸ eV to intermediate-mass nuclei (A ~ 10–20) at ~10¹⁹ eV, while
TA finds a lighter composition. This discrepancy between the two
experiments — possibly due to different hadronic interaction models,
detector calibrations, or analysis techniques — is one of the major
open problems in UHECR physics. The AugerPrime upgrade, which adds
scintillator detectors and radio antennas to measure the muon content
of air showers directly, is designed to resolve this discrepancy and
to determine the composition with minimal model dependence
[STRONGLY SUPPORTED INCOMPLETE].

The sources of UHECRs remain unidentified. The Hillas criterion —
that the maximum energy is limited by E_max ~ ZeBR, where Z is the
charge, B the magnetic field, and R the source size — requires
sources with large magnetic fields and sizes, such as active galactic
nuclei (AGNs), gamma-ray bursts, or clusters of galaxies. The
observed anisotropy at the highest energies is weak (~few percent at
10¹⁹ eV, increasing with energy), suggesting either a nearby source
population or significant deflection by extragalactic magnetic
fields. The absence of strong correlations with AGN catalogs, the
non-detection of UHECR counterparts to gamma-ray bursts, and the
persistence of the GZK suppression despite the expected attenuation
all point to a complex source population that may include starburst
galaxies, radio galaxies, and other classes not yet identified.
Future observatories — AugerPrime, TAx4, and proposed space-based
detectors such as POEMMA — will improve the statistics at the
highest energies and provide the composition and anisotropy data
needed to identify the sources of the most energetic particles in
the universe.

