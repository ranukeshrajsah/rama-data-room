---
domain_id: AA-23-401
title: Cosmic Rays
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: particle-astrophysics-agent
evidence_labels: [DIRECTLY OBSERVED, EXPERIMENTALLY ESTABLISHED, OBSERVATIONALLY INFERRED, THEORETICALLY DERIVED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/23_PARTICLE_ASTROPHYSICS/cosmic_rays.md
document_type: document
last_reviewed: 2026-11-24
---

# Cosmic Rays

## Abstract

Cosmic rays are energetic particles arriving from space with energies from approximately 10 MeV to at least 10^20 eV and, on rare occasions, higher. They consist principally of relativistic nuclei, with electrons, positrons, antiprotons, electrons and a minority of other antiparticles, and a tiny fraction of high-energy photons and neutrinos that are normally classified as secondary messengers rather than charged cosmic rays. Because charged particles are deflected by interstellar, heliospheric and terrestrial magnetic fields, cosmic rays are not a telescope in the ordinary sense: their spectra, chemical composition, anisotropies, secondary nuclei, antinuclei, electrons and positrons jointly constrain a propagation path that connects stellar nucleosynthesis, particle acceleration, transport through magnetized plasma, heliospheric modulation and detection technology.

This treatise presents the physical definitions of cosmic-ray populations, the observed spectrum and composition, the evolution of acceleration and propagation theory, the mathematics of diffusion and energy losses, the major experiments and observatories, and the principal unresolved problems. It distinguishes measured quantities from quantities inferred through propagation models and makes the evidence status explicit wherever current understanding is incomplete.

**Keywords:** cosmic rays, primary cosmic rays, secondary cosmic rays, propagation, diffusive transport, GCRs, anomalies, AMS-02, Voyager, KASCADE, IceCube, Pierre Auger Observatory, LHAASO, diffusion equation, particle acceleration.

## 1. Definition and scope

In the conventional definition, a cosmic ray is an energetic charged particle measured after arrival outside a localized accelerator or laboratory source. The charged component contains protons, helium, heavier nuclei, electrons and positrons; secondary products include light nuclei such as lithium, beryllium and boron, antiprotons, antideuterons and occasionally antinuclei. Gamma rays, high-energy neutrinos, gravitational waves and ultrahigh-energy photons are energetic astrophysical particles but are usually treated as separate messengers because they travel ballistically or with negligible magnetic deflection.

Cosmic-ray energy is customarily quoted per nucleus for nuclei and per particle for leptons. A spectrum is often written in kinetic energy per nucleon, energy per nucleus or total energy; these conventions affect slopes and features. The primary component is the part accelerated or released from source processes. The secondary component is produced during propagation by spallation, radioactive decay, pair production, pion production, decay and interactions with photons and gas.

The department spans galactic cosmic rays below roughly 10^18–10^19 eV, extragalactic or transition-energy particles above that range, solar and heliospheric particles, and cosmic-ray–related physics. This file focuses on the charged cosmic-ray population itself; acceleration mechanisms are treated in domains 402, 403 and 407, neutrinos and gamma rays in 405 and 406, radiation processes in 412–415, and experiments in 416.

## 2. Historical origins

The discovery of cosmic rays emerged from ionization measurements that could not be explained by ordinary terrestrial radiation. In 1912 Victor Hess flew ionization chambers in balloon ascents and found that radiation increased with altitude, demonstrating an extraterrestrial origin [DIRECTLY OBSERVED historically]. Robert Millikan later popularized the term “cosmische Strahlung” and developed absorptions and high-altitude measurements. J. Robert Oppenheimer, Bruno Rossi, Carl Anderson, Patrick Blackett, Pierre Auger, Sergei Vernov and many others established the charged-particle nature, showers, antimatter and giant extensive air showers.

The mid-twentieth century transformed cosmic-ray science from counting radiation to spectroscopy. Emulsion stacks and plastic detectors measured nuclear composition; balloon and satellite instruments resolved the spectrum; ground arrays detected air showers; and nuclear physics explained spallation and energy loss. The 1990s and 2000s brought magnetic spectrometers, isotope separation and precision composition measurements. The Alpha Magnetic Spectrometer (AMS-02), installed on the International Space Station in 2011, became the benchmark instrument for charged-particle spectra and rare components [EXPERIMENTALLY ESTABLISHED].

## 3. Development of scientific understanding

Early models treated cosmic rays as a nearly featureless spectrum. The observation of a power-law-like intensity and nearly isotropic arrival distribution led to a propagation picture: particles are produced in discrete accelerators, scatter repeatedly in galactic magnetic fields, and escape over million-year timescales. Victor Hess’s altitude measurements and Bruno Rossi’s directional and temporal analyses provided foundational evidence for charged particles undergoing magnetic deflection [HISTORICALLY ESTABLISHED].

The spectral hardening near a few hundred GV and later softening or spectral breaks revealed that the simple leaky-box and single-power-law picture was incomplete. AMS-02 measured proton and helium spectra with high precision, reporting hardenings around tens to hundreds of GV rigidity and finer structure at higher rigidities [OBSERVATIONALLY INFERRED]. Recent AMS-02 results have reported additional features near very high rigidities, including a proton turnover or softening near 1–2 TV and additional spectral breaks; these details remain under active scrutiny because statistics and systematics differ between analyses [PRELIMINARY/CONTESTED].

Composition measurements showed that heavy nuclei extend the primary spectrum and that secondary/primary ratios encode confinement time. Features such as the B/C ratio support energy-dependent propagation, but whether transport is spatially homogeneous or governed by turbulence remains open.

## 4. Fundamental physical principles

### 4.1 Cosmic-ray charge and rigidity

A particle of charge Ze and total momentum p has rigidity

\[
\mathcal{R} = \frac{pc}{Ze} = \frac{p}{Ze/c}\;.
\]

In practical units,

\[
\mathcal{R}\,[\mathrm{GV}] \approx \frac{p\,[\mathrm{GeV}/c]}{Z}.
\]

Rigidity is the momentum per unit charge. Magnetic deflection depends on rigidity rather than energy alone. For relativistic particles, energy per charge is approximately rigidity, while low-energy nuclei can have different kinetic energy per nucleon at fixed rigidity because of mass differences [THEORETICALLY DERIVED].

### 4.2 Larmor motion and diffusion

A charged particle in a magnetic field B perpendicular to its velocity gyrates with angular frequency

\[
\omega_g = \frac{ZeB}{\gamma m c},
\qquad
r_L = \frac{\gamma m v_\perp}{ZeB}.
\]

For a proton with total energy E≈pc, the gyroradius is approximately

\[
r_L \approx \frac{E}{ZeB}
\]

in SI or cgs-compatible high-energy limits. For a 10^15 eV proton in a 3 μG field, r_L is of order a few parsecs, smaller than typical galactic diffusion lengths. Particles therefore undergo many random scattering events before escape.

### 4.3 Interactions and losses

Cosmic rays lose energy through ionization at low energy, adiabatic expansion, synchrotron and inverse-Compton losses for electrons, hadronic pion production above threshold, photodisintegration of nuclei, radioactive decay and spallation. In the Galaxy, high-energy protons and nuclei interact with interstellar gas with a mean free path set by cross sections of order tens of millibarns. Secondary products include gamma rays, neutrinos, electrons, positrons and light nuclei.

## 5. Classification systems

### 5.1 By origin region

- **Solar energetic particles (SEPs):** impulsive and gradual events associated with the Sun; energies typically up to hundreds of MeV, occasionally GeV [DIRECTLY OBSERVED].
- **Anomalous cosmic rays (ACRs):** low-energy particles accelerated at the heliospheric termination shock and related boundaries; Voyager data clarified their origin [OBSERVATIONALLY INFERRED].
- **Galactic cosmic rays (GCRs):** accelerated or injected in the Galaxy; dominate roughly below 10^18–10^19 eV, although the transition is gradual [OBSERVATIONALLY INFERRED].
- **Extragalactic cosmic rays:** sources outside the Milky Way; likely dominate only above the transition region, with exact composition unknown [STRONGLY SUPPORTED INCOMPLETE].

### 5.2 By component

- **Primary nuclei:** accelerated or freshly injected species; H, He, C, O, Ne, Mg, Si, Fe and related groups.
- **Secondary nuclei:** Li, Be, B and some F produced mainly by spallation.
- **Primary electrons and positrons:** electrons may include primary sources; positrons may be secondary or source-related.
- **Antimatter:** antiprotons are predominantly secondary; antideuterons and antinuclei may probe dark matter or exotic sources [SPECULATIVE for rare antimatter].
- **Ultra-heavy nuclei:** elements beyond iron probe source environments and acceleration limits [PRELIMINARY].

### 5.3 By energy range

- Low energy: <1 GeV/nucleon, strongly modulated by the heliosphere.
- GeV–TeV: precisely measured by AMS-02, CALET, DAMPE, PAMELA and balloon experiments.
- PeV–EeV: measured by air-shower arrays and large surface/fluorescence detectors.
- Above ~10^19 eV: extragalactic candidates; interactions with cosmic microwave background become important.

## 6. Observed spectrum

The differential intensity J(E) is usually expressed in particles per area, time, solid angle and energy. A common parametrization is

\[
J(E) = K \left(\frac{E}{E_0}\right)^{-\gamma},
\]

where J has units m^-2 s^-1 sr^-1 GeV^-1 for total particle energy, K is a normalization, E_0 is a reference energy and γ is the spectral index. For protons near 10–100 GeV, γ is roughly 2.7; exact fits depend on energy convention, solar modulation and systematic uncertainties [OBSERVATIONALLY INFERRED].

The spectrum is not a single power law. Major observed or reported features include:

- Solar modulation below tens of GeV, causing time-dependent suppression.
- The proton and helium “hardening” near tens to hundreds of GV, now well established by AMS-02 and confirmed by earlier experiments.
- Additional structures at TV and multi-TV rigidities reported by AMS-02, with interpretation still debated.
- The knee near ~3–4 PeV in the all-particle spectrum, traditionally associated with a change in galactic acceleration or propagation.
- The second knee near ~10^17 eV and ankle near ~5×10^18 eV, with possible composition changes.
- A suppression near ~5×10^19 eV consistent with the Greisen–Zatsepin–Kuzmin (GZK) expectation [OBSERVATIONALLY INFERRED/MULTI-OBSERVATION SUPPORTED].

The all-particle spectrum is reconstructed from shower observables, not direct particle counting. Composition-sensitive observables include muon number, shower maximum depth Xmax, rise-time and lateral-distribution parameters. Systematic differences between hadronic interaction models can shift inferred composition and energy scale [OBSERVATIONALLY INFERRED with model dependence].

## 7. Composition

At GeV–TeV energies, direct measurements show proton dominance followed by helium and then heavier nuclei. Flux ratios decline rapidly with atomic number, though the elemental pattern is not a simple power law because source abundance, acceleration efficiency, propagation and spallation all matter. Approximately, the observed elemental abundances resemble a mix of solar-system-like material and source-processed material, but with important differences such as enhanced refractory elements and possible superbubble or massive-star contributions [OBSERVATIONALLY INFERRED].

The boron-to-carbon ratio is the classic propagation clock. Boron is mainly secondary, while carbon is primarily accelerated. A larger B/C ratio at low energy indicates longer residence time; the ratio decreases with rigidity as confinement weakens. Fits often give diffusion coefficient scalings such as D(R) ∝ R^δ with δ≈0.3–0.7, but exact values depend on assumptions about source distribution, halo size, reacceleration and convection [MODEL DEPENDENT].

Iron and ultra-heavy nuclei provide complementary constraints. Their large charge increases rigidity-dependent transport and lowers the maximum energy reachable at fixed rigidity. Their survival also constrains source distances and acceleration timescales [OBSERVATIONALLY INFERRED].

## 8. Mathematical foundations

### 8.1 Leaky-box transport equation

A useful simplified propagation equation for species i is

\[
\frac{\partial N_i}{\partial t}
= q_i - \frac{N_i}{\tau_{\rm esc}}
- \sum_j \Gamma_{ij} N_i
+ \sum_j \Gamma_{ji} N_j
- \frac{\partial}{\partial E}(\dot E_i N_i)
+ \frac{\partial}{\partial E}\left[D_{pp}\frac{\partial N_i}{\partial E}\right].
\]

Here N_i(E,t) is the phase-space or differential density depending on convention; q_i is source injection; τ_esc is escape time; Γ_ij are interaction/decay rates; dot E_i is continuous energy loss; and D_pp is energy-diffusion coefficient for stochastic reacceleration. The equation is an approximation: spatial diffusion, convection, anisotropy and boundary conditions are simplified.

In steady state and neglecting reacceleration,

\[
N_i(E) \approx \frac{q_i(E)\tau_{\rm esc}(E)}{1+\tau_{\rm esc}(E)/\tau_{\rm loss}(E)}
\]

for a species with continuous loss time τ_loss, up to source and secondary terms. This relation explains why secondary/primary ratios measure escape and why steep source spectra can remain nearly power-law after propagation.

### 8.2 Diffusion in magnetized turbulence

The spatial transport equation can be written

\[
\frac{\partial f}{\partial t}
+ \mathbf{v}\cdot\nabla f
+ \dot{\mathbf{p}}\cdot\nabla_p f
= \nabla\cdot(D\nabla f)+\frac{1}{p^2}\frac{\partial}{\partial p}
\left[p^2D_{pp}\left(\frac{\partial f}{\partial p}-\frac{\langle\Delta p\rangle}{\langle\Delta p^2\rangle}f\right)\right]+Q,
\]

the standard Fokker–Planck/transport form in the diffusion approximation. D is a spatial diffusion tensor, often reduced to a scalar D(E) when scattering is strong and anisotropic components are averaged. For isotropic turbulence, D scales with particle velocity and mean free path:

\[
D \approx \frac{1}{3}v\lambda,
\qquad
\lambda \approx r_L\left(\frac{B}{\delta B}\right)^2 f(k)
\]

under simplified resonance estimates, where δB/B is the turbulent magnetic-field fraction and f(k) depends on the turbulence spectrum. This is a model, not a universal law [THEORETICALLY DERIVED approximation].

### 8.3 Grammage and secondary production

Propagation can be expressed through grammage X, the column density traversed:

\[
X(E)=\rho_{\rm ISM}\,v\,\tau_{\rm esc}(E),
\qquad
\frac{dN_i}{dX} = \text{source} - \sigma_{ij}N_i + \sigma_{ji}N_j - \frac{N_i}{\lambda_i}.
\]

Here ρ_ISM is interstellar gas density, σ_ij is effective spallation cross section and λ_i is interaction length. B/C ratios constrain X(E), often represented as X ≈ X_0 β R^{-δ} with model-dependent coefficients.

### 8.4 Solar modulation

Inside the heliosphere, the solar wind convects cosmic rays outward while magnetic irregularities scatter them inward. A force-field approximation gives the modulated intensity approximately as

\[
J_{\rm mod}(E) \approx \frac{p^2}{(p+Ze\phi/c)^2}\,
J_{\rm LIS}(E+Ze\phi),
\]

where φ is the modulation potential in GV and J_LIS is the local interstellar spectrum. This approximation is useful but not exact; drift, time dependence and charge-sign effects matter, especially during solar-polarity reversals [THEORETICALLY DERIVED approximation].

## 9. Energy losses

### 9.1 Ionization

For low-energy nuclei, continuous energy loss is approximately

\[
-\frac{dE}{dt}\simeq 4\pi n_e r_e^2 m_e c^3 \frac{Z^2}{\beta^2}
\left[\ln\left(\frac{2m_e c^2\beta^2\gamma^2 W_{\max}}{I^2}\right)-2\beta^2\right],
\]

where n_e is electron density, r_e is classical electron radius, Z is nuclear charge, β=v/c, γ is Lorentz factor, I is mean excitation energy and W_max is maximum transferable energy. Exact forms depend on material and density-effect corrections [THEORETICALLY DERIVED].

### 9.2 Synchrotron losses for electrons

Relativistic electrons lose energy in magnetic fields at

\[
-\frac{dE}{dt}=\frac{4}{3}\sigma_T c U_B \gamma^2,
\qquad U_B=\frac{B^2}{8\pi},
\]

in cgs units, with σ_T the Thomson cross section. The characteristic synchrotron photon energy is

\[
\epsilon_s\simeq \frac{3}{2}\gamma^2 \frac{eB}{m_e c}\sin\theta,
\]

with θ the pitch angle. Electron spectra therefore steepen with energy because loss time decreases as γ^-1.

### 9.3 Inverse-Compton losses

For electrons scattering low-energy photons in the Thomson regime,

\[
-\frac{dE}{dt}=\frac{4}{3}\sigma_T c U_{\rm ph}\gamma^2,
\]

where U_ph is radiation energy density. In the Klein–Nishina regime the cross section falls and losses saturate. Cosmic microwave background, infrared and starlight fields cause energy-dependent electron cooling over kiloparsec scales.

### 9.4 Hadronic losses

Protons above the pion-production threshold interact with interstellar gas and photons. The inelasticity and multiplicity depend on center-of-mass energy. Secondary pions decay into gamma rays, neutrinos and electrons/positrons. This coupling links cosmic rays to diffuse gamma-ray emission and high-energy neutrinos.

## 10. Sources and candidate accelerators

Candidate galactic sources include supernova remnants, pulsar wind nebulae, massive-star winds, stellar clusters, superbubbles, gamma-ray binaries, microquasars and possibly collective acceleration in the Galactic center. Supernova remnants are favored for the bulk of Galactic cosmic rays because their kinetic energy and shock velocities are sufficient, and gamma-ray observations show evidence for particle acceleration [OBSERVATIONALLY INFERRED].

Extragalactic sources may include active galactic nuclei, gamma-ray bursts, starburst galaxies, galaxy clusters, tidal disruption events and newborn pulsars. The relative contributions remain uncertain. Some models invoke multiple populations or distributed acceleration rather than a single source class.

### 10.1 Supernova remnants

SNR shocks provide nonrelativistic shock acceleration. Gamma-ray emission from remnants such as RX J1713.7−3946, Cassiopeia A, Tycho, IC 443, W44 and RX J0852.0−4622 shows that relativistic particles are produced [DIRECTLY OBSERVED gamma-ray emission]. Whether gamma rays are predominantly leptonic (inverse Compton) or hadronic (pion decay) is source-dependent and remains debated.

### 10.2 Pulsars and pulsar wind nebulae

Pulsars inject electron-positron pairs and possibly hadrons through magnetospheres and winds. Pulsar wind nebulae such as the Crab Nebula emit synchrotron radiation and inverse-Compton gamma rays [DIRECTLY OBSERVED]. Their contribution to the all-electron and positron spectrum is plausible but not uniquely established.

### 10.3 Active galactic nuclei and transients

Blazars and radio galaxies can accelerate particles to ultra-high energies. Gamma-ray bursts and tidal disruption events are candidate sources of ultra-high-energy cosmic rays but generally fail energy-budget tests unless beaming or favorable parameters are assumed [STRONGLY SUPPORTED INCOMPLETE/SPECULATIVE depending on model].

## 11. Experimental methods

### 11.1 Direct detection

Direct instruments measure charge, momentum, velocity and energy-loss signatures before or during atmospheric entry. Magnet spectrometers determine rigidity from track curvature in magnetic fields. Examples include AMS-02 on the ISS, PAMELA, CALET, DAMPE, ACE, and balloon payloads. Direct measurements dominate below roughly 100 GeV–1 TeV depending on species and instrument.

AMS-02 uses a permanent magnet and multiple tracking detectors to measure rigidity and charge; time-of-flight, ring-imaging Cherenkov and calorimeter systems identify species and measure energy. Its high statistics have transformed proton, helium, electron and positron spectroscopy and enabled rare-component searches.

### 11.2 Indirect detection

Above direct-detection reach, cosmic rays are inferred through extensive air showers. Charged primaries collide with atmospheric nuclei and produce pions, muons, electrons, photons and hadrons. Ground arrays sample particles at the surface; fluorescence telescopes detect nitrogen fluorescence from the shower track; radio arrays detect coherent radio emission; and hybrid observatories combine techniques.

The Pierre Auger Observatory in Argentina combines water-Cherenkov surface detectors with fluorescence telescopes and measures the cosmic-ray spectrum, composition proxies and anisotropy above ~10^17 eV. The Telescope Array in Utah uses scintillator surface detectors and fluorescence telescopes. KASCADE and KASCADE-Grande historically measured the knee region; IceCube and IceTop provide TeV–PeV measurements and neutrino correlation science; LHAASO measures very-high-energy gamma rays and cosmic rays; and TAIGA/TAIGa-HiSCORE-style experiments explore hybrid detection.

### 11.3 Space-based measurements

Space instruments such as Fermi-LAT, CALET, DAMPE and AMS-02 measure charged particles or gamma rays. Voyager 1 and 2 crossed the heliopause and measured low-energy interstellar cosmic rays, providing the first direct glimpse of the unmodulated local interstellar spectrum below GeV energies [DIRECTLY OBSERVED].

## 12. Instrumentation and measurement

Important detector elements include silicon trackers, transition-radiation detectors, time-of-flight scintillators, ring-imaging Cherenkov detectors, electromagnetic and hadronic calorimeters, water-Cherenkov tanks, scintillator arrays, fluorescence telescopes, radio antennas and neutrino optical modules.

Systematic uncertainties arise from geomagnetic cutoff, atmospheric depth, detector acceptance, energy calibration, hadronic interaction models, event reconstruction, solar modulation and contamination by secondary particles produced in the spacecraft or atmosphere. The most precise spectral features still require careful separation of detector response from astrophysical structure.

## 13. Theoretical models

### 13.1 Leaky-box model

The leaky-box model treats the Galaxy as a well-mixed volume with particles escaping after a mean residence time τ_esc. It reproduces secondary ratios reasonably well but cannot describe spatial gradients or anisotropies.

### 13.2 Diffusion-halo model

A more realistic model places sources in a thin Galactic disk and particles in a magnetized halo of height L. The steady-state diffusion equation is approximately

\[
-D\nabla^2 N + \frac{N}{\tau_{\rm loss}} = Q,
\]

with boundary conditions N=0 at the halo edge if escape is rapid there. For a thin disk, the solution depends on the ratio of diffusion time to loss time and constrains L/D through B/C and radioactive secondary ratios.

### 13.3 Reacceleration and convection

Some models include stochastic reacceleration in interstellar turbulence and Galactic-wind convection. Reacceleration can soften low-energy secondary ratios without requiring a steep source spectrum. Convection may become important at low rigidity or in regions of strong outflow.

### 13.4 Multi-component source models

Recent AMS-02 structures motivate models with multiple source populations, different acceleration sites, rigidity-dependent injection or source spectra. A single smooth power-law source spectrum may be insufficient. Alternative explanations include propagation effects, magnetic-horizon effects or uncertainties in cross sections [CONTESTED].

## 14. Important discoveries

- **1912:** Hess demonstrates radiation increases with altitude, establishing an extraterrestrial charged-particle component.
- **1930s–40s:** Anderson discovers the positron; Auger and others establish extensive air showers; Blackett and others connect showers to cosmic-ray primaries.
- **1950s–60s:** Emulsion and balloon experiments measure nuclear composition and establish primary/secondary distinctions.
- **1970s–90s:** Precision spectra and B/C measurements establish energy-dependent confinement and source acceleration.
- **1990s–2010s:** Balloon and space experiments map electrons, positrons, antiprotons and nuclei; PAMELA and AMS-02 report positron excesses and spectral features.
- **2000s–2020s:** Pierre Auger and Telescope Array establish the GZK-like suppression and study composition and anisotropy at ultra-high energies.
- **2020s:** AMS-02 reports detailed high-rigidity spectra and rare components; LHAASO detects PeV photons and constrains accelerators; IceCube links neutrinos to cosmic-ray environments.

## 15. Major scientific contributors

Victor Hess established the extraterrestrial origin. Robert Millikan coined and promoted cosmic-ray terminology. Bruno Rossi developed shower theory and directional studies. Carl Anderson discovered the positron. Cecil Powell’s emulsion work and collaborators opened nuclear composition studies. Vladimir Ginzburg, Vitaly Ginzburg, George Field, Eugene Parker, Morris Lister Shapiro, J. Robert Oppenheimer, Subrahmanyan Chandrasekhar, Enrico Fermi, Ludwig Biermann and many others contributed propagation and acceleration theory. Modern leaders include members of AMS-02, Pierre Auger, IceCube, Fermi-LAT, LHAASO and related collaborations, whose collective work is cited through mission papers rather than individual names where appropriate.

## 16. Important objects and systems

Important objects include the Sun and solar energetic particle events; supernova remnants such as the Crab Nebula, Cassiopeia A, RX J1713.7−3946, Tycho, IC 443 and W44; pulsar wind nebulae; the Galactic center region; the Cygnus and Vela regions; active galaxies such as Centaurus A, M87 and blazars; starburst galaxies; gamma-ray bursts; and ultra-high-energy events detected by Auger and TA.

Systems rather than objects are equally important: the interstellar medium, Galactic magnetic field, heliosphere, solar wind, termination shock, magnetotail, Earth's atmosphere and detector media.

## 17. Representative case studies

### 17.1 The knee

The knee near a few PeV was discovered through air-shower size spectra. The all-particle spectrum steepens from roughly E^-2.7 to E^-3.0–3.1. Possible explanations include a maximum rigidity in Galactic accelerators, changing source composition, propagation effects or a transition from Galactic to extragalactic particles. Composition measurements suggest heavier nuclei may dominate near and above the knee, favoring a rigidity-dependent cutoff [OBSERVATIONALLY INFERRED].

### 17.2 The ankle

Near ~5×10^18 eV the spectrum flattens. One interpretation is the transition from Galactic to extragalactic cosmic rays, with heavier Galactic nuclei declining while a harder extragalactic component emerges. Another is a propagation feature such as e^+e^- pair production on the cosmic microwave background. Composition measurements remain uncertain [CONTESTED].

### 17.3 GZK suppression

Above ~5×10^19 eV, protons lose energy through photopion production on cosmic microwave background photons. Auger and TA observe a flux decline consistent with this expectation [MULTI-OBSERVATION SUPPORTED]. The detailed shape can constrain source distance, composition and energy scale.

### 17.4 AMS-02 positron fraction

AMS-02 measured the positron fraction rising above ~10 GeV, contradicting a simple secondary-only prediction. Pulsars, dark-matter annihilation and other primary sources are proposed. Secondary production in local sources may also contribute [OBSERVATIONALLY INFERRED; source interpretation CONTESTED].

### 17.5 Voyager interstellar spectra

Voyager 1 entered interstellar space in 2012 and Voyager 2 in 2018. Their low-energy cosmic-ray spectra provide direct measurements below the heliospheric modulation range and constrain local interstellar spectra [DIRECTLY OBSERVED].

## 18. Current research

Active areas include ultra-high-energy composition and anisotropy, the origin of spectral breaks, rare antimatter searches, dark-matter signatures in cosmic rays, the transition to extragalactic particles, multi-messenger correlations, improved propagation models and next-generation detectors. The Pierre Auger Observatory upgrade, Telescope Array extension, LHAASO, CTAO, IceCube-Gen2, SWGO, HERD, AMS-02 continued operations and future space missions will refine the field.

## 19. Competing theories

- **Single-power-law Galactic origin:** Simple but increasingly inadequate for detailed spectra.
- **Multiple Galactic populations:** Explains spectral hardening and composition features.
- **Dark-matter contributions:** Could explain positron excess and antinuclei, but lacks conclusive evidence.
- **Extragalactic dominance at lower energy:** Some models place the ankle earlier or later depending on composition.
- **New physics:** Lorentz-invariance violation, heavy dark matter or exotic particles remain speculative and are constrained by multiple observations.

## 20. Uncertainties and observational limitations

Major uncertainties include maximum accelerator rigidity, Galactic halo size, turbulence spectrum, source distribution, hadronic cross sections at high energy, solar modulation, energy calibration of air showers and the true composition near the ankle. Direct composition measurements end at lower energy than ground arrays, requiring model-dependent extrapolation.

## 21. Unsolved problems

- What is the maximum energy reached by Galactic accelerators?
- What fraction of the knee is due to source cutoff versus propagation?
- What is the composition and source distribution above the ankle?
- What produces the positron excess and possible antiproton features?
- Are antinuclei observed? What are their fluxes and origins?
- Can rare antimatter distinguish dark matter from astrophysics?
- How do Galactic and extragalactic components connect?
- What causes small-scale anisotropies and can they be tied to sources?

## 22. Interdisciplinary relationships

Cosmic rays connect particle physics, plasma physics, nuclear physics, magnetohydrodynamics, heliophysics, gamma-ray astronomy, neutrino astronomy, cosmology, astrochemistry and space instrumentation. They constrain interstellar turbulence, magnetic fields, gas distribution and star-formation history. Their secondaries produce gamma rays and neutrinos, linking charged-particle measurements to multi-messenger astronomy.

## 23. Future research directions

Future work should combine direct precision spectroscopy, upgraded air-shower arrays, radio detection, neutrino-gamma-ray correlations, improved propagation codes, high-energy nuclear cross-section measurements, magnetohydrodynamic simulations and source population modeling. Long-term goals include identifying individual sources through anisotropy, measuring composition transitions, detecting antinuclei and constraining acceleration mechanisms.

## 24. Comprehensive synthesis

Cosmic rays are a composite observable of particle acceleration, transport and interaction across cosmic environments. Their spectra and composition encode source properties but are filtered through magnetic scattering, gas interactions, radiation fields and solar modulation. The field has progressed from discovery of extraterrestrial radiation to precision spectroscopy and multi-messenger inference. The central challenge is disentangling acceleration, propagation and detection systematics while searching for new physics without overstating uncertain evidence.

## 29. Detailed spectral fits and the knee-to-ankle region

The all-particle spectrum measured by ground-based arrays is not a single power law but a sequence of broken power laws. Below the knee the best current description is a broken power law with indices Γ₁ ≈ 2.68 ± 0.01 below the break and Γ₂ ≈ 3.05 ± 0.01 above it, the break occurring at E_knee ≈ 3–4 × 10¹⁵ eV (DIRECTLY OBSERVED by KASCADE, IceTop, Tunka-133 and others; residuals between experiments are at the ~10% level and partly reflect different hadronic-interaction models used in shower reconstruction). Between the knee and the ankle (~10¹⁸ eV) the spectrum steepens further and may exhibit a second break — sometimes called the "second knee" or "dip" — around 10¹⁷ eV, whose position and depth are still debated. The ankle at ~5 × 10¹⁸ eV marks the transition to the extragalactic component; above it the spectrum flattens (Γ ≈ 2.7) until the GZK suppression sets in near ~5 × 10¹⁹ eV.

The standard parameterization used in propagation codes is

    Φ(E) = Σ_i C_i E^{-Γ_i} exp(−E/E_i^max)   [empirical]

where the sum runs over the major source populations (p+He component, CNO group, Fe group). The mass-dependent exponential cutoffs E_i^max encode either the maximum rigidity reached at the accelerator (R_max = E/Z ≈ few × 10¹⁵ V) or rigidity-dependent escape from the Galaxy. Because rigidity, not energy, is the conserved quantity for charge Z in a given magnetic field, a pure-rigidity cutoff predicts the knee position scales as E_knee ∝ Z — i.e., the Fe knee sits near 26 × 3.5 × 10¹⁵ eV ≈ 9 × 10¹⁶ eV, an energy where KASCADE-Grande and the Telescope Array's low-energy extension do see hints of a second composition-dependent feature.

## 30. Anisotropy: dipole, quadrupole and the phase problem

Galactic cosmic rays exhibit a small but statistically robust dipole anisotropy: an amplitude δ ≈ 10⁻³ at ~10 TeV rising to δ ≈ 10⁻⁴ at ~1 PeV, with a phase that drifts slowly with energy. Above ~10 TeV the dipole direction points roughly toward the Cygnus region of the Galaxy; at higher energies the phase shifts toward the Vela/Carina direction. In equatorial coordinates the low-energy phase is near right ascension ≈ 18 h — close to, but not exactly coincident with, the direction of Galactic center (α ≈ 17.7 h, δ ≈ −29°), which is a notable puzzle because simple diffusion models predict the dipole should point toward the Galactic center.

The leading interpretation (THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED) involves the superposition of: (i) a large-scale Compton–Getting-type convective term from the solar wind's outward motion; (ii) the anisotropic injection of freshly accelerated particles from nearby young SNRs (e.g., Vela, which is only ~290 pc away and dominates the TeV anisotropy); and (iii) drift of particles in the Galactic magnetic field, which bends the dipole away from the Galactic-center direction. At PeV energies the dipole is expected to align better with the Galactic center once the local-source contribution fades; IceCube's 10 TeV–10 PeV muon sample and HAWC/Tibet-ASγ data test this prediction, though statistics remain limited. At EeV energies Auger reports a dipole of amplitude ~6% above 8 × 10¹⁸ eV pointing ~125° away from the Galactic center — i.e., roughly extragalactic — while Telescope Array finds a hotspot near Ursa Major. Whether these high-energy anisotropies trace the local large-scale structure, the Galactic magnetic field's halo, or a source distribution is UNRESOLVED.

## 31. Solar modulation and the low-energy boundary condition

Inside the heliosphere, Galactic cosmic rays are modulated by the solar wind and the interplanetary magnetic field carried outward by it. The modulation potential φ (typically 300–1500 MV, varying with the 11-year solar cycle) suppresses low-energy particles: a force-field approximation gives

    J_TOA(E) = J_LIS(E + Zeφ) × [E(E + 2m_p c²)] / [(E + Zeφ)(E + Zeφ + 2m_p c²)]

For protons, a 1 GeV particle at solar minimum (φ ≈ 400 MV) is depressed by roughly a factor of ~3–5 relative to the local interstellar spectrum; at solar maximum (φ ≈ 1200 MV) the suppression exceeds an order of magnitude. This is why Voyager 1 and 2 — now beyond the heliopause since 2012 and 2018 respectively — measured the first direct view of the unmodulated local interstellar spectrum down to ~100 MeV/nucleon, revealing a low-energy turnover that was previously hidden. Voyager's measurements are DIRECTLY OBSERVED and have become the benchmark for propagation models: they show the interstellar proton spectrum continues to rise to ~300–400 MeV before turning over, consistent with ionization losses and adiabatic cooling in the surrounding ISM.

## 32. Cosmic-ray clocks and radioactive chronometers

A small fraction of cosmic-ray isotopes are radioactive, and their surviving abundances act as clocks measuring the average time particles spend in the Galaxy before escape. The canonical example is ¹⁰Be (half-life 1.39 Myr, β⁻ decay to ¹⁰B). ACE and ISOMAX measured the ¹⁰Be/⁹Be ratio in Galactic cosmic rays; combined with the stable Be isotope ratio this constrains the average residence time in the Galaxy to ~15–30 Myr for ~GeV particles. ²⁶Al (half-life 0.72 Myr) similarly measures the delay between nucleosynthesis and acceleration — its abundance relative to stable ²⁷Al indicates fresh supernova ejecta contribute measurably to the cosmic-ray population on Myr timescales. These measurements are EXPERIMENTALLY ESTABLISHED constraints on propagation models; they favor a leaky-box or halo-diffusion residence time of order tens of Myr rather than the much shorter values a purely disk-confined model would give.

## 33. Worked examples and order-of-magnitude checks

### 33.1 Grammage and residence time

The secondary/primary ratio B/C ≈ 0.3 at ~10 GeV/nucleon implies an average grammage x ≈ 10 g/cm² of traversed matter. Using n_H ≈ 1 cm⁻³ in the disk and a residence time τ_res ≈ 1.5 × 10⁷ yr ≈ 4.7 × 10¹⁴ s gives an effective column density n_H c τ ≈ 1 × 3×10¹⁰ × 4.7×10¹⁴ ≈ 1.4 × 10²⁵ cm⁻² ≈ 23 g/cm² — the same order as the measured grammage, confirming that the disk-crossing model with a ~kpc-scale halo is quantitatively consistent. (This is the standard "leaky box" closure; more refined halo-diffusion models give x(E) ∝ E^{−δ} with δ ≈ 0.3–0.5.)

### 33.2 Energy content of Galactic cosmic rays

Integrating the observed spectrum: the energy density of Galactic cosmic rays at ~1 GeV is u_CR ≈ 1 eV/cm³ (DIRECTLY OBSERVED via Voyager and AMS-02). The total power required to maintain this against escape losses is P ≈ u_CR × V_halo/τ_res ≈ 1 eV/cm³ × (π R² × 2h) / 4.7×10¹⁴ s. With R ≈ 15 kpc, h ≈ 4 kpc, V ≈ π(4.6×10²²)² × 2.5×10²² ≈ 1.7×10⁶⁸ cm³, we get P ≈ 1.6×10⁻¹² erg/cm³ × 1.7×10⁶⁸/4.7×10¹⁴ ≈ 6×10⁴¹ erg/s ≈ 1.5 × 10⁴² erg/s — remarkably close to the canonical estimate that supernovae supply ~10⁴¹–10⁴² erg/s if ~10% of their 10⁵¹ erg kinetic energy is converted to cosmic rays. This closure is one of the strongest arguments that supernova remnants are the dominant Galactic accelerators.

### 33.3 Ionization rate in molecular clouds

Cosmic rays ionize molecular clouds at a rate ζ ≈ 2 × 10⁻¹⁶ s⁻¹ per H₂ in diffuse gas (measured via H₃⁺ absorption lines — OBSERVATIONALLY INFERRED). The ionization is dominated by ~MeV particles that are excluded from dense cores by magnetic mirroring; the energy deposition per unit grammage at low energies makes cosmic rays the dominant ionization source where UV photons cannot penetrate. This ties cosmic-ray propagation directly to astrochemistry and star-formation physics.

## 34. Relationship to other treatises and summary of expansion additions

This treatise complements `cosmic_ray_acceleration.md` (how the particles are made), `cosmic_ray_propagation.md` (how they travel through the Galaxy), `ultra_high_energy_cosmic_rays.md` (the extragalactic component above the ankle), `gamma_ray_sources.md` (the photons produced when cosmic rays interact), and `high_energy_neutrinos.md` (the accompanying neutrino flux). The radiation processes that cosmic-ray electrons and hadrons produce are detailed in `synchrotron_radiation.md`, `inverse_compton_scattering.md`, `bremsstrahlung.md` and `hadronic_radiation_processes.md`; the detectors that measure cosmic rays are covered in `particle_astrophysics_experiments.md`.

This depth-expansion pass added: (i) detailed spectral-fit formalism including the knee/ankle breaks and rigidity-dependent cutoffs; (ii) anisotropy measurements and their interpretation, including the phase problem and the Auger/TA EeV dipole and hotspot; (iii) the solar-modulation force-field formula and the Voyager local interstellar spectrum; (iv) radioactive-chronometer constraints (¹⁰Be, ²⁶Al) on Galactic residence time; and (v) worked examples for grammage, cosmic-ray energy content and ionization rates.
## 25. Bibliography

### Review articles

- Ginzburg, V. L., & Syrovatskii, S. I. (1964), *The Origin of Cosmic Rays*, Pergamon Press [BOOK/review].
- Strong, A. W., Moskalenko, I. V., & Ptuskin, V. S. (2007), “Cosmic-ray propagation and interactions in the Galaxy,” *Annual Review of Nuclear and Particle Science* 57, 285–327 [REVIEW].
- Blasi, P. (2013), “Origin of Galactic cosmic rays,” *Astronomy & Astrophysics Review* 21, 70 [REVIEW].
- Kotera, K., & Olinto, A. V. (2011), “The astrophysics of ultrahigh-energy cosmic rays,” *Annual Review of Astronomy and Astrophysics* 49, 119–153 [REVIEW].
- AMS Collaboration (2021), “The Alpha Magnetic Spectrometer (AMS) on the International Space Station – Part I,” *Physics Reports* 894, 1–116 [REVIEW/MISSION].

### Original and mission papers

- Hess, V. F. (1912), “Über Beobachtungen der durchdringenden Strahlung bei sieben Freiballonfahrten,” *Physikalische Zeitschrift* 13, 1084–1091 [ORIGINAL].
- Anderson, C. D. (1933), “The positive electron,” *Physical Review* 43, 491–494 [ORIGINAL].
- Auger, P., et al. (1939), “Extensive cosmic-ray showers,” *Reviews of Modern Physics* 11, 288–291 [ORIGINAL/REVIEW].
- AMS Collaboration (2013), “First result from the Alpha Magnetic Spectrometer on the International Space Station,” *Physical Review Letters* 110, 141102 [ORIGINAL].
- AMS Collaboration (2021), “Properties of cosmic-ray proton fluxes measured by AMS,” *Physical Review Letters* 126, 041104 [ORIGINAL].
- Pierre Auger Collaboration (2017), “Observation of a large-scale anisotropy in the arrival directions of cosmic rays above 8×10^18 eV,” *Science* 357, 1266–1270 [ORIGINAL].
- IceCube Collaboration (2013), “Evidence for High-Energy Extraterrestrial Neutrinos at the IceCube Detector,” *Science* 342, 1242856 [ORIGINAL].

### Catalogues and mission documents

- NASA AMS-02 public data releases and mission documentation [MISSION/DATA].
- Pierre Auger Observatory public data and technical reports [MISSION/DATA].
- Telescope Array public data releases [MISSION/DATA].
- Voyager mission cosmic-ray instrument documentation [MISSION/DATA].

## 26. Glossary

- **Cosmic ray:** energetic charged particle from space.
- **Primary cosmic ray:** particle accelerated or released before propagation.
- **Secondary cosmic ray:** particle produced by interactions during propagation.
- **Rigidity:** momentum per unit electric charge, governing magnetic deflection.
- **GCR:** Galactic cosmic ray.
- **SEP:** solar energetic particle.
- **B/C ratio:** boron-to-carbon flux ratio used to infer propagation time.
- **Grammage:** column density traversed by a cosmic ray.
- **Ankle:** spectral flattening near ~5×10^18 eV.
- **Knee:** spectral steepening near ~3–4 PeV.
- **GZK cutoff:** suppression from interactions with cosmic microwave background photons.
- **Extensive air shower:** cascade produced when a cosmic ray enters the atmosphere.

## 27. Equation and symbol index

- Rigidity: R=pc/(Ze), units GV.
- Differential intensity: J(E), units m^-2 s^-1 sr^-1 GeV^-1.
- Power-law spectrum: J(E)=K(E/E0)^−γ.
- Larmor radius: r_L=γmv_perp/(ZeB).
- Diffusion coefficient: D≈vλ/3.
- Leaky-box steady state: N≈qτ_esc/(1+τ_esc/τ_loss).
- Electron synchrotron loss: dot E=−(4/3)σ_T c U_B γ².
- Inverse-Compton loss: dot E=−(4/3)σ_T c U_ph γ² in Thomson regime.
- Force-field modulation: J_mod(E)=p²/(p+Zeφ/c)² J_LIS(E+Zeφ).

## 28. Suggested further study

Study Ginzburg & Syrovatskii for classical propagation theory; Strong, Moskalenko and Ptuskin for modern GALPROP-style models; Blasi for acceleration; Kotera & Olinto for ultra-high-energy cosmic rays; AMS-02 papers for precision spectra; Auger and TA papers for spectrum and composition; and IceCube/Fermi papers for multi-messenger connections.

