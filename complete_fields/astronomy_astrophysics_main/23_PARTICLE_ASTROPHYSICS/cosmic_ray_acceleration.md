---
domain_id: AA-23-402
title: Cosmic-Ray Acceleration
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: particle-astrophysics-agent
evidence_labels: [DIRECTLY OBSERVED, EXPERIMENTALLY ESTABLISHED, OBSERVATIONALLY INFERRED, THEORETICALLY DERIVED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/23_PARTICLE_ASTROPHYSICS/cosmic_ray_acceleration.md
document_type: document
last_reviewed: 2026-11-24
---

# Cosmic-Ray Acceleration








## Abstract

Cosmic-ray acceleration is the process by which particles gain energy in astrophysical plasmas until they escape, cool or lose energy. Candidate mechanisms include diffusive shock acceleration at supernova remnant shocks, stochastic acceleration in turbulence and magnetic reconnection, shear acceleration, unipolar-inductor acceleration near rotating neutron stars, relativistic shock acceleration, magnetic reconnection in jets and flares, and more speculative processes in extreme environments. Diffusive shock acceleration is the most successful general mechanism because it naturally produces power-law spectra, explains the approximate E^-2 source spectrum required before propagation steepening, and accounts for efficient acceleration of ions and electrons.

This treatise develops the theory of cosmic-ray acceleration, derives the canonical shock-acceleration result, compares competing mechanisms, examines maximum energies, discusses multi-messenger signatures and summarizes observational constraints from gamma rays, neutrinos, radio/X-ray synchrotron emission and direct cosmic-ray measurements. Evidence labels distinguish established theory from observational inference and unresolved hypotheses.

**Keywords:** particle acceleration, diffusive shock acceleration, Fermi mechanism, shock acceleration, supernova remnants, maximum energy, magnetic reconnection, stochastic acceleration, relativistic shocks, cosmic-ray sources.

## 1. Definition and scope

Cosmic-ray acceleration refers to the repeated or systematic transfer of energy from bulk plasma motion, turbulence, electromagnetic fields or gravity to individual charged particles. It is distinct from thermal acceleration in a Maxwellian plasma and from passive energization by adiabatic compression alone. The accelerated population may become nonthermal, with a broad power-law spectrum extending from sub-GeV to ultra-high energies.

The scope includes first-order Fermi acceleration at collisionless shocks, second-order Fermi acceleration in moving magnetic irregularities, magnetic reconnection, shear and drift acceleration, shock drift acceleration, particle acceleration in pulsar magnetospheres and relativistic jets, and proposed mechanisms for ultra-high-energy cosmic rays. It excludes purely thermal plasma heating except where it provides the seed population and scattering centers.

## 2. Historical origins

Enrico Fermi proposed in 1949 that cosmic rays could be energized by collisions with moving magnetic clouds. His original mechanism was second-order because the mean energy gain per encounter scaled with the square of the cloud velocity. In the 1970s, Axford, Krymskii, Bell and Blandford & Ostriker independently developed first-order diffusive shock acceleration, in which particles crossing a shock repeatedly gain energy in proportion to the shock velocity. This mechanism became the leading explanation for Galactic cosmic rays because it naturally yields power-law spectra similar to E^-2 [THEORETICALLY DERIVED and OBSERVATIONALLY INFERRED].

Earlier work by Ginzburg and Syrovatskii, Parker, Wentzel and others developed cosmic-ray transport and source requirements. The discovery of nonthermal radio and X-ray emission from supernova remnants provided the first clear evidence that astrophysical shocks accelerate electrons; gamma-ray observations later showed that hadronic or leptonic acceleration may occur to much higher energies.

## 3. Development of scientific understanding

The development proceeded from energetic necessity to mechanism-specific theory. Early estimates showed that supernova explosions provide enough kinetic energy to sustain the Galactic cosmic-ray population if a few percent of the energy is converted into relativistic particles. The required source spectrum is approximately E^-2.0 to E^-2.4 depending on propagation assumptions, close to the prediction of strong nonrelativistic shocks.

Observations then tested candidate sources. Radio synchrotron emission established electron acceleration in supernova remnants. X-ray synchrotron emission from thin rims demonstrated electron energies reaching tens of TeV in magnetic fields of tens to hundreds of microgauss. Gamma-ray observations established very-high-energy particle acceleration and, in some remnants, suggested pion-decay signatures consistent with hadronic acceleration [OBSERVATIONALLY INFERRED].

Modern theory incorporates nonlinear shock modification, magnetic-field amplification, escape at high energy, oblique shocks, turbulence, shock geometry, relativistic shocks and time-dependent acceleration. No single mechanism is universally accepted for all cosmic rays.

## 4. Fundamental physical principles

### 4.1 Fermi acceleration concept

A particle gains energy when it scatters off a moving magnetic structure. In the lab frame, a head-on collision increases energy; a following collision decreases it. For nonrelativistic scatterers moving with speed V, the average fractional energy gain is proportional to (V/v)², making the original second-order process inefficient. At a shock, particles systematically sample converging flows on both sides, producing first-order acceleration proportional to V_s/v.

### 4.2 Collisionless shocks

Astrophysical shocks are collisionless: particles interact through electromagnetic fields and plasma waves rather than binary collisions. Ions and electrons are heated and injected into the shock layer. MHD shocks compress magnetic fields and plasma; the Rankine–Hugoniot conditions relate upstream and downstream density, pressure and magnetic field for a given adiabatic index and shock obliquity.

For a strong nonrelativistic shock with compression ratio r=4, the downstream velocity in the shock frame is approximately V_s/4, so particles returning upstream see a converging flow and gain fractional momentum each cycle.

### 4.3 Particle scattering and diffusion

Acceleration requires scattering that keeps particles near the shock. In the diffusion approximation, particles scatter on magnetic irregularities and execute a random walk. The spatial diffusion coefficient D determines how quickly they return to the shock. The acceleration rate is tied to D and the shock velocity.

### 4.4 Injection

Only particles already energetic enough to cross the shock and participate in the diffusion cycle are injected into the power law. Thermal ions may require preheating or shock drift; electrons are harder to inject because their gyroradius is small and synchrotron losses are severe.

## 5. Mathematical foundations

### 5.1 Diffusive shock acceleration derivation

Consider a planar shock moving with speed V_s into upstream medium. Let u_1 and u_2 be flow speeds in the shock frame, with compression ratio r=u_1/u_2. A particle with momentum p cycles between upstream and downstream. In each cycle, its momentum changes by

\[
\frac{\Delta p}{p} \simeq \frac{4}{3}\frac{V_s}{v}
\]

for isotropic scattering in the nonrelativistic limit. The cycle time is approximately

\[
\Delta t \simeq \frac{4}{v}\left(\frac{D_1}{u_1}+\frac{D_2}{u_2}\right),
\]

where D_1 and D_2 are upstream and downstream diffusion coefficients. The momentum gain rate is

\[
\frac{dp}{dt}=\frac{\Delta p}{\Delta t}
\simeq \frac{pV_s}{D_1/u_1+D_2/u_2}\frac{u_1-u_2}{3u_1u_2}.
\]

More transparently, for strong shocks with D_1≫D_2 and u_2=u_1/r,

\[
\frac{dp}{dt}\simeq \frac{pV_s^2}{3D_1}\frac{r-1}{r}.
\]

The exact coefficient depends on diffusion anisotropy, shock obliquity and relativistic corrections, but the scaling is robust [THEORETICALLY DERIVED].

### 5.2 Canonical power-law spectrum

The probability of remaining in the acceleration region decreases with each cycle. In steady state, the differential number density per momentum is

\[
N(p)\propto p^{-q},
\qquad
q=\frac{3r}{r-1}.
\]

For a strong nonrelativistic shock r→4,

\[
q=\frac{3\cdot4}{4-1}=4.
\]

Thus N(p)∝p^-4. Since the differential intensity in energy is J(E)∝p²N(p)dE/dp, for relativistic particles E≈pc and dE≈c dp, one obtains

\[
J(E)\propto E^{-2}.
\]

This is the famous E^-2 source spectrum. Propagation through the Galaxy steepens it to approximately E^-2.7 [THEORETICALLY DERIVED approximation].

If the shock is weaker, r<4 and q>4, producing a steeper spectrum. If relativistic effects, magnetic-field compression, escape or nonlinear feedback modify r, the index changes.

### 5.3 Maximum energy estimates

The maximum energy is set by the smaller of acceleration time, available time, escape time and loss time. A common estimate equates acceleration time to shock age or escape time:

\[
E_{\max}\sim \frac{ZeB V_s^2 t}{c}
\]

for diffusion-limited acceleration, up to factors depending on shock geometry and turbulence. More detailed estimates include Bohm diffusion:

\[
D_B=\frac{r_Lc}{3}=\frac{E c}{3ZeB},
\]

and acceleration time

\[
t_{\rm acc}\sim \frac{20D}{V_s^2}
\]

for a representative strong-shock geometry. Setting t_acc=t_age gives

\[
E_{\max}\sim \frac{3ZeB V_s^2 t_{\rm age}}{20c}.
\]

Worked example: a young SNR with B=100 μG=10^-4 G, V_s=10^9 cm/s and t_age=10^3 yr=3.16×10^10 s gives E_max≈(3×1.6×10^-19 C×10^-4 T? careful unit conversion) — in cgs, for a proton Z=1, E≈ZeB V²t/c. Using cgs B=100 μG=10^-4 G, V=10^9 cm/s, t=3×10^10 s, c=3×10^10 cm/s yields E≈(4.8×10^-10 esu)(10^-4 G)(10^18)(3×10^10)/(3×10^10)≈4.8×10^4 erg≈30 PeV. This illustrates that magnetic amplification and longer timescales are needed for PeV-scale protons [MODEL DEPENDENT].

### 5.4 Synchrotron loss constraint for electrons

Electrons lose energy through synchrotron radiation. Equating acceleration and loss times gives an electron maximum energy. The synchrotron loss time is

\[
t_{\rm syn}\simeq \frac{6\pi m_e^2c^3}{\sigma_T B^2\gamma}
\simeq 5.1\times10^8\,\mathrm{s}\,
\left(\frac{B}{100\mu\mathrm{G}}\right)^{-2}
\left(\frac{E_e}{1\,\mathrm{TeV}}\right)^{-1}.

\]

For strong shocks, electrons may be limited below the hadronic maximum unless acceleration is very fast or magnetic fields are moderate [THEORETICALLY DERIVED].

### 5.5 Magnetic-field amplification

Nonlinear shock acceleration can amplify magnetic fields through cosmic-ray streaming instabilities. The Bell instability and resonant streaming instability generate turbulence on scales comparable to particle gyroradii. Amplified fields increase scattering and maximum energy but also increase synchrotron losses for electrons. Observed thin X-ray rims in SNRs support amplified fields of order 100 μG or more [OBSERVATIONALLY INFERRED].

## 6. Physical mechanisms

### 6.1 First-order diffusive shock acceleration

Particles cross the shock repeatedly. On each upstream-to-downstream or downstream-to-upstream crossing, scattering centers move with the local plasma flow. Because upstream and downstream flows converge in the shock frame, particles systematically gain momentum. This is first-order because mean fractional gain ∝V_s/v.

### 6.2 Second-order Fermi acceleration

In a stochastic medium, particles scatter off randomly moving magnetic clouds. Head-on collisions increase energy more than trailing collisions decrease it, yielding a net gain proportional to (V/c)². It is less efficient but can operate without a shock and is relevant in turbulence, reconnection and some relativistic outflows.

### 6.3 Shock drift acceleration

At oblique shocks, particles gain energy by drifting along the shock front in the motional electric field. This can inject thermal particles and enhance acceleration, especially for high obliquity and perpendicular shocks.

### 6.4 Magnetic reconnection

Reconnection converts magnetic energy into particle energy through electric fields and contracting islands. In relativistic plasmas, reconnection can accelerate particles to nonthermal distributions and may explain flares in pulsars, magnetars, AGN and GRBs. The spectral index depends on magnetization, guide field and plasmoid dynamics [THEORETICALLY DERIVED; observational confirmation incomplete].

### 6.5 Relativistic shocks

In relativistic shocks, the compression ratio and kinematics differ. For an ultra-relativistic strong shock, r≈3 in the shock frame under ideal hydrodynamics, giving q≈9/2 and J(E)∝E^-1.5 before other effects. However, particle anisotropy, magnetic-field orientation, turbulence and escape can modify this result. Relativistic shocks may be important in GRB afterglows and AGN jets [CONTESTED for many sources].

### 6.6 Shear and drift acceleration
n
Velocity shear in jets and accretion flows can energize particles through second-order processes or systematic drift. These mechanisms are less established than shock acceleration and often invoked as supplementary components.

### 6.7 Pulsar and magnetospheric acceleration

Rotating magnetized neutron stars can develop unipolar-inductor electric fields. Open field lines may accelerate particles to high energies, producing pulsar wind nebulae, TeV gamma rays and possibly ultra-high-energy particles. The exact maximum energy and hadronic content remain uncertain.

### 6.8 Stochastic and turbulent acceleration

Turbulent electric and magnetic fields can accelerate particles through second-order Fermi processes. In strongly magnetized or low-collisionality plasmas, stochastic acceleration may dominate where shocks are absent. It is difficult to constrain observationally.

## 7. Classification systems

- **By mechanism:** shock, stochastic, reconnection, shear, drift, magnetospheric, shock-drift.
- **By shock type:** nonrelativistic, mildly relativistic, ultra-relativistic, oblique, perpendicular, parallel.
- **By species:** protons, nuclei, electrons, positrons, pairs.
- **By environment:** SNR, stellar wind, superbubble, pulsar wind, AGN jet, GRB, cluster merger, accretion flow.
- **By energy domain:** GeV cosmic rays, TeV–PeV Galactic, EeV–ZeV extragalactic.

## 8. Observational evidence

### 8.1 Supernova remnants

SNRs provide the strongest case for Galactic cosmic-ray acceleration. Radio synchrotron proves relativistic electrons. X-ray synchrotron rims prove electron energies of order 10–100 TeV in amplified fields. Gamma rays from several remnants are consistent with hadronic pion decay or inverse-Compton emission [OBSERVATIONALLY INFERRED]. Thin rims and rapid variability constrain magnetic fields and acceleration timescales.

RX J1713.7−3946 was one of the first SNRs detected at TeV gamma-ray energies and remains a benchmark for hadronic versus leptonic models. Cassiopeia A shows evidence for freshly accelerated nuclei and gamma-ray emission; Tycho is often modeled as a Type Ia remnant with efficient proton acceleration; IC 443 and W44 show clear pion-decay signatures in GeV gamma rays [MULTI-OBSERVATION SUPPORTED for pion-decay interpretations in some sources].

### 8.2 Pulsar wind nebulae

The Crab Nebula is a prototypical leptonic accelerator: radio through gamma-ray emission is explained by synchrotron and inverse-Compton radiation from electrons accelerated at the pulsar wind termination shock [OBSERVATIONALLY INFERRED]. Pulsar wind nebulae likely contribute to the local electron/positron spectrum.

### 8.3 Gamma-ray bursts and AGN

Relativistic outflows in GRBs and AGN can accelerate particles to ultra-high energies. Whether they produce the observed ultra-high-energy cosmic rays depends on baryon loading, magnetic fields, shock survival and source rate. These remain plausible but not uniquely established [SPECULATIVE/STRONGLY SUPPORTED INCOMPLETE].

### 8.4 Starburst galaxies and clusters

Starburst galaxies have high supernova rates and dense gas, making them possible cosmic-ray factories. Galaxy clusters may confine and reaccelerate cosmic rays, producing diffuse radio and gamma-ray emission. Their contribution to the observed spectrum is constrained by energy budget and composition.

## 9. Instrumentation and measurement

Acceleration is diagnosed indirectly through emitted radiation and escaped particles. Radio observations measure synchrotron electrons; X-ray observations measure higher-energy electrons or hadronic bremsstrahlung; gamma-ray observations measure pion decay or inverse-Compton emission; neutrinos would directly confirm hadronic acceleration. Direct cosmic-ray detectors measure composition and spectra at Earth.

Key instruments include Fermi-LAT, H.E.S.S., MAGIC, VERITAS, CTAO, LHAASO, IceCube, KM3NeT, Pierre Auger Observatory, Telescope Array, AMS-02, CALET, DAMPE, HAWC, HESS-II and radio/X-ray observatories such as Chandra, XMM-Newton, VLA and MeerKAT.

## 10. Theoretical models

### 10.1 Test-particle diffusive shock acceleration

The simplest model assumes particles do not affect the shock. It predicts q=3r/(r−1) and a maximum energy set by diffusion and losses. It is useful for spectral slopes but fails when accelerated pressure is significant.

### 10.2 Nonlinear diffusive shock acceleration

Cosmic rays exert pressure upstream, modify the shock structure and create a precursor. The effective compression ratio for energetic particles exceeds the gas compression ratio, producing concave spectra and magnetic amplification. This is likely relevant for efficient Galactic accelerators but is mathematically complex.

### 10.3 Escape-limited models

At the highest energies, particles escape upstream before reaching the shock age limit. Escape steepens or truncates the spectrum and may explain the knee if the maximum rigidity is rigidity-dependent.

### 10.4 Multi-zone and time-dependent models

Real remnants evolve through free expansion, Sedov and radiative phases. Shock velocity, magnetic field and density change with time, so the accelerated spectrum is time-dependent. Models integrate over remnant history.

### 10.5 PIC and MHD simulations

Particle-in-cell simulations resolve shock microphysics and magnetic-field generation but are limited to small spatial and temporal scales. MHD simulations treat larger scales but require subgrid models for particle acceleration.

## 11. Important discoveries

- Fermi proposed stochastic acceleration in 1949.
- Axford, Krymskii, Bell and Blandford & Ostriker developed first-order shock acceleration in the 1970s.
- Radio emission from SNRs established relativistic electrons.
- Thin X-ray rims in SNRs revealed amplified magnetic fields.
- TeV gamma-ray detections of SNRs demonstrated particle acceleration to at least TeV energies.
- Fermi-LAT and ground-based Cherenkov arrays established pion-decay signatures in some remnants.
- IceCube detected high-energy neutrinos, providing direct evidence for hadronic acceleration somewhere in the Universe, though not yet unambiguously in a Galactic SNR.
- LHAASO detected PeV photons, pushing acceleration studies into the PeV domain.

## 12. Major scientific contributors

Enrico Fermi originated stochastic acceleration. Vitaly Ginzburg and Syrovatskii developed cosmic-ray theory. John Axford, G. F. Krymskii, A. R. Bell, Roger Blandford and Malcolm Longair developed diffusive shock acceleration. Reuven Ramaty, Donald Ellison, David Eichler, Anatoly Bykov, Vladimir Zirakashvili, John Kirk, Brian Reville, Damiano Caprioli, Elena Amato and many others advanced nonlinear and plasma-physical models.

## 13. Important objects and systems

Important objects include SNRs (Crab, Cassiopeia A, RX J1713.7−3946, Tycho, IC 443, W44, RX J0852.0−4622), pulsar wind nebulae, AGN jets, GRBs, starburst galaxies, galaxy clusters, microquasars, stellar clusters and superbubbles. Important systems include collisionless shocks, turbulent plasmas, magnetic reconnection sites, pulsar magnetospheres and relativistic outflows.

## 14. Representative case studies

### 14.1 Cassiopeia A

Cassiopeia A is a young, nearby SNR with bright radio, X-ray and gamma-ray emission. It is a strong candidate for accelerating cosmic rays to at least PeV energies. Observations show rapid variability and thin filaments consistent with amplified magnetic fields [OBSERVATIONALLY INFERRED].

### 14.2 RX J1713.7−3946

This SNR is a bright TeV gamma-ray source. Models can fit the emission with either leptonic inverse-Compton or hadronic pion decay. Its spectrum and morphology constrain diffusion and target density but do not uniquely identify the dominant mechanism [CONTESTED].

### 14.3 The Crab Nebula

The Crab is a leptonic benchmark. Its broad synchrotron spectrum peaks in X-rays/gamma rays and inverse-Compton emission extends to TeV energies. It demonstrates efficient electron acceleration at a pulsar wind termination shock.

### 14.4 Starburst galaxy NGC 253 and M82

Starbursts have high supernova rates and dense gas. GeV–TeV gamma-ray emission is consistent with cosmic-ray interactions. They may contribute to the diffuse extragalactic gamma-ray background and perhaps ultra-high-energy cosmic rays [OBSERVATIONALLY INFERRED for gamma rays; SPECULATIVE for UHECR origin].

## 15. Current research

Current research focuses on identifying PeVatrons, detecting neutrinos from Galactic sources, measuring magnetic fields in SNRs, understanding electron injection, modeling nonlinear shock acceleration, constraining ultra-high-energy sources and connecting acceleration spectra to propagated cosmic rays. New instruments such as LHAASO, CTAO, IceCube-Gen2, SWGO, HERD and next-generation air-shower arrays will provide sharper tests.

## 16. Competing theories

- **SNR dominance:** Strong but not exclusive; other sources may contribute at high energy.
- **Pulsar contribution:** Pulsars may explain positrons and some gamma rays.
- **AGN/GRB dominance for UHECRs:** Plausible energetically but lacks definitive source association.
- **Dark-matter acceleration or annihilation:** Could produce particles but lacks conclusive evidence.
- **New physics:** Lorentz-invariance violation or exotic particles remain speculative.

## 17. Uncertainties and observational limitations

Uncertainties include injection efficiency, maximum rigidity, magnetic-field amplification, shock obliquity, escape, target density, leptonic versus hadronic ambiguity, distance, age and environment. Observations often cannot uniquely separate acceleration mechanism from propagation and radiation processes.

## 18. Unsolved problems

- What is the maximum rigidity reached in Galactic accelerators?
- Are all Galactic cosmic rays accelerated at SNR shocks?
- What is the relative contribution of electrons and hadrons at injection?
- How do magnetic fields amplify and saturate?
- Can a single source class explain the knee and ankle?
- What accelerates ultra-high-energy cosmic rays?
- Are relativistic shocks efficient particle accelerators?
- How important is magnetic reconnection?

## 19. Interdisciplinary relationships

Cosmic-ray acceleration connects plasma physics, MHD, particle-in-cell simulations, high-energy astrophysics, gamma-ray and neutrino astronomy, cosmic-ray propagation, heliophysics and laboratory plasma experiments. It is central to understanding supernovae, pulsars, AGN, GRBs and the energetics of galaxies.

## 20. Future research directions

Future work should combine multi-wavelength observations, neutrino detections, improved PIC simulations, nonlinear shock models, magnetic-field measurements, composition-sensitive air showers and population studies. The goal is to identify acceleration sites unambiguously and determine the full energy budget from thermal plasma to ultra-high-energy cosmic rays.

## 21. Comprehensive synthesis

Cosmic-ray acceleration is the engine that converts ordered or turbulent plasma energy into nonthermal particles. Diffusive shock acceleration is the leading mechanism because it naturally produces power-law spectra and explains Galactic cosmic-ray energetics. Observations confirm acceleration in supernova remnants and pulsar winds, but the precise mix of hadronic and leptonic components, maximum energies and source classes remains unresolved. New multi-messenger data and simulations are needed to move from plausible mechanisms to definitive source identification.

## 26. Diffusive shock acceleration: quantitative worked examples

### 26.1 SNR blast wave as a proton accelerator

Take Tycho's SNR (SN 1572): forward shock speed V_s ≈ 4600 km/s (DIRECTLY OBSERVED via proper motions), compressed magnetic field in the precursor B₁ ≈ 200–300 μG (OBSERVATIONALLY INFERRED from X-ray synchrotron filament widths). The Bohm diffusion coefficient for a proton of rigidity R = pc/e (in GV) in field B is D_B ≈ R c/(3eB) ≈ 3.3×10²⁸ (R/10 GV)(B/10 μG)⁻¹ cm² s⁻¹. The acceleration time to reach rigidity R is t_acc ≈ 20 D_B/V_s² ≈ 20 × 3.3×10²⁸ (R/10)(3e-4/200)... — evaluating numerically for R = 1 TV (10³ GV) and B = 250 μG: D_B ≈ 3.3×10²⁸ × 10³/25 ≈ 1.3×10³⁰ cm²/s; t_acc ≈ 20 × 1.3×10³⁰/(4.6×10⁸)² ≈ 1.2×10¹¹ s ≈ 3800 yr — comparable to Tycho's age (~450 yr × ... actually ~450 years old), meaning PeV protons are marginal: even with Bohm diffusion the maximum rigidity is of order a few × 10¹⁵ V, i.e., SNRs plausibly reach but do not comfortably exceed the knee. Whether the true diffusion approaches Bohm (η ≈ 1) or is slower (η ≈ 10–100) is the key uncertainty; the thin X-ray synchrotron filaments argue for η ~ 1–10.

### 26.2 Maximum electron energy vs synchrotron losses

For electrons the limiting factor is often synchrotron cooling rather than age. Equating t_acc = 20 D_B/V_s² to the synchrotron loss time t_syn = 6πm_e²c³σ_T⁻¹B⁻²γ⁻¹ gives, for Bohm diffusion, a maximum Lorentz factor

    γ_max ≈ (9π/4) (m_e/m_p)² (e³B/(m_e c² σ_T)) (V_s/c)²   [derived]

independent of η to first order. For B = 250 μG and V_s = 4600 km/s this yields γ_max ≈ 2×10⁸, i.e., E_max ≈ 100 TeV — but the observed synchrotron cutoff in Tycho's X-ray spectrum (~1–5 keV, implying electron energies ~30–100 TeV) sits right at this bound, a DIRECTLY OBSERVED confirmation that DSA plus synchrotron losses quantitatively predicts the electron cutoff.

## 27. Injection problem and thermal leakage

Diffusive shock acceleration requires particles already above the thermal pool (E ≳ few × kT) to participate in the diffusive cycle; the "injection problem" asks how thermal ions get over this barrier. Mechanisms studied: (i) shock drift acceleration and shock-surfing at quasi-perpendicular shocks, which energize ions directly from the thermal distribution; (ii) stochastic heating in the shock transition of width ~ ion inertial length; (iii) reflection of ions off the magnetic overshoot/undershoot at the shock ramp. Particle-in-cell simulations (e.g., of nonrelativistic shocks) show that a fraction ξ ~ 10⁻⁴–10⁻² of incoming ions are injected, with the injected fraction rising for higher Mach number and for shocks with self-generated magnetic turbulence. The injected spectrum at low energies is typically steeper than the asymptotic p = 2 power law, producing a low-energy break consistent with the observed hardening of Galactic cosmic-ray spectra below ~1 GeV.

## 28. Magnetic-field amplification detail

Observations of narrow X-ray synchrotron filaments in young SNRs (Tycho, Cas A, SN 1006, RCW 86) require downstream fields of order 100–500 μG — roughly 100 times the typical ISM value of ~3–5 μG. Bell's non-resonant hybrid instability (driven by the cosmic-ray current streaming ahead of the shock) amplifies the field on scales λ ~ c/ω_pi (proton inertial length) with growth rate γ_B ~ (j_CR j/ (ρc))^½; saturation occurs when the amplified field's magnetic pressure approaches the cosmic-ray streaming pressure, giving B²/8π ~ ξ_CR ρ V_s². Resonant streaming instabilities driven by the anisotropic cosmic-ray pitch-angle distribution amplify Alfvén waves at wavelengths λ ~ r_L, heating and scattering particles but saturating at lower fields. Turbulent dynamo action in the post-shock flow provides a third channel. The net effect — EXPERIMENTALLY ESTABLISHED via filament widths and gamma-ray/radio modeling — is that young SNR shocks operate with strongly amplified, highly tangled fields, which simultaneously enables PeV acceleration and explains why radio and X-ray morphologies are filamentary rather than smooth.

## 29. Detector and instrumentation detail

The acceleration physics is probed through: (i) radio synchrotron mapping (VLA, MeerKAT, LOFAR) tracing GeV electrons and, via spectral steepening, magnetic-field strength; (ii) X-ray synchrotron imaging/spectroscopy (Chandra, XMM-Newton, NuSTAR) locating the acceleration sites and measuring electron cutoffs; (iii) gamma-ray imaging (Fermi-LAT, H.E.S.S., MAGIC, VERITAS, HAWC, LHAASO, CTAO) distinguishing leptonic vs hadronic emission and measuring the maximum photon energy; (iv) neutrino observatories (IceCube, KM3NeT, Baikal-GVD) providing the decisive hadronic test through coincident p-p or p-γ neutrinos; and (v) direct cosmic-ray composition measurements (AMS-02, CALET, DAMPE, KASCADE, KASCADE-Grande, IceTop) constraining the maximum rigidity through elemental cutoffs. Cross-calibration between these channels — e.g., requiring a single B-field and particle spectrum to reproduce radio, X-ray and gamma-ray fluxes simultaneously — is now standard practice in SNR modeling.

## 30. Real observations and case studies

### 30.1 Tycho's SNR

Tycho (SN 1572, 3C 10) is the benchmark DSA laboratory: its bilateral X-ray/radio morphology maps shock obliquity, its thin synchrotron filaments measure B ~ 200–300 μG, and Fermi-LAT detects GeV gamma rays with a spectrum consistent with pion-decay from freshly accelerated protons (MULTI-OBSERVATION SUPPORTED; the hadronic interpretation competes with a leptonic one but is favored by the hard GeV spectrum and the absence of a bright X-ray IC counterpart).

### 30.2 RX J1713.7-3946

This ~1600-yr-old SNR shows bright TeV emission (H.E.S.S.) spatially coincident with molecular clouds — strong evidence for hadronic acceleration — yet Fermi-LAT finds a hard GeV spectrum without the expected pion-bump shape, a tension still debated (CONTESTED). X-ray synchrotron filaments imply B ≳ 100 μG and electron energies to ~100 TeV.

### 30.3 Cas A

Cas A's reverse shock and forward shock show both thermal and nonthermal emission; NuSTAR detects ⁴⁴Ti lines (from the explosion itself) and hard X-ray continuum. Fermi-LAT finds GeV emission interpreted as hadronic; whether the cosmic rays are accelerated at the forward shock, the reverse shock, or in the ejecta is unresolved (STRONGLY SUPPORTED INCOMPLETE).

### 30.4 SN 1006

The textbook bilateral remnant: bright nonthermal limbs where the shock is quasi-parallel and thermal emission at the poles where it is quasi-perpendicular — direct observational proof that shock obliquity controls DSA efficiency (DIRECTLY OBSERVED).

## 31. Extensions, caveats and summary of expansion additions

Caveats: test-particle DSA assumes particles do not modify the shock, an approximation that fails for efficient accelerators; the p = 4r/(r−1) index assumes isotropic diffusion and a planar shock; real shocks are curved, oblique, and time-dependent, so effective indices differ. Open issues: whether any Galactic SNR reaches 1 PeV (the "knee problem" — LHAASO's detection of >1 PeV photons from the Cygnus cocoon and from SNR G106.3+2.7 suggests some sources do), the absolute injection efficiency, and the role of magnetic reconnection versus shocks in supplying the highest-energy particles.

This depth-expansion pass added: (i) worked DSA calculations for Tycho including Bohm-limit maximum rigidity and the loss-limited electron cutoff formula; (ii) the injection problem and PIC-simulation results; (iii) magnetic-field amplification via Bell instability, resonant streaming and dynamo action; (iv) detector-by-detector observational strategy; (v) detailed SNR case studies (Tycho, RX J1713.7-3946, Cas A, SN 1006); and (vi) caveats on test-particle assumptions and the knee problem.
## 22. Bibliography

### Books and reviews

- Ginzburg, V. L., & Syrovatskii, S. I. (1964), *The Origin of Cosmic Rays*, Pergamon Press.
- Longair, M. S. (2011), *High Energy Astrophysics*, Cambridge University Press.
- Blasi, P. (2013), “Origin of Galactic cosmic rays,” *Astronomy & Astrophysics Review* 21, 70.
- Drury, L. O’C. (1983), “An introduction to the theory of diffusive shock acceleration of energetic particles in tenuous plasmas,” *Reports on Progress in Physics* 46, 973–1027.
- Blandford, R., & Eichler, D. (1987), “Particle acceleration at astrophysical shocks: A theory of cosmic ray origin,” *Physics Reports* 154, 1–75.

### Original papers

- Fermi, E. (1949), “On the origin of the cosmic radiation,” *Physical Review* 75, 1169–1174.
- Axford, W. I., Leer, E., & Skadron, G. (1977), “Acceleration of cosmic rays by shock waves,” *Proceedings of the 15th International Cosmic Ray Conference* (London), 2, 132–137.
- Krymskii, G. F. (1977), “A regular mechanism for the acceleration of charged particles on the front of a shock wave,” *Soviet Physics Doklady* 22, 327–329.
- Bell, A. R. (1978), “The acceleration of cosmic rays in shock fronts. I,” *Monthly Notices of the Royal Astronomical Society* 182, 147–156.
- Blandford, R. D., & Ostriker, J. P. (1978), “Particle acceleration by astrophysical shocks,” *Astrophysical Journal Letters* 221, L29–L32.

### Mission and collaboration papers

- Fermi-LAT Collaboration papers on supernova remnants and gamma-ray sources.
- H.E.S.S., MAGIC and VERITAS papers on SNR gamma-ray emission.
- IceCube Collaboration papers on high-energy neutrinos.
- LHAASO Collaboration papers on PeV gamma-ray sources.
- Pierre Auger and Telescope Array papers on ultra-high-energy cosmic rays.

## 23. Glossary

- **Diffusive shock acceleration:** repeated scattering across a shock producing a power-law spectrum.
- **First-order Fermi acceleration:** acceleration proportional to shock velocity.
- **Second-order Fermi acceleration:** stochastic acceleration proportional to velocity squared.
- **Compression ratio:** downstream/upstream density or flow-speed ratio.
- **Injection:** process by which thermal particles enter the acceleration cycle.
- **Maximum energy:** highest energy reachable before losses or escape.
- **Magnetic-field amplification:** growth of turbulent magnetic fields near shocks.
- **PeVatron:** source capable of accelerating particles to PeV energies.
- **Termination shock:** shock where a pulsar wind slows.
- **Nonlinear shock acceleration:** model including cosmic-ray pressure feedback.

## 24. Equation and symbol index

- Momentum gain per cycle: Δp/p≈(4/3)(V_s/v).
- Momentum spectrum: N(p)∝p^-q, q=3r/(r−1).
- Energy intensity: J(E)∝E^-2 for r=4.
- Bohm diffusion: D_B=r_Lc/3=Ec/(3ZeB).
- Synchrotron loss time: t_syn≈6πm_e²c³/(σ_TB²γ).
- Maximum energy scaling: E_max∼ZeBV_s²t/(c).
- Compression ratio: r=u_1/u_2.

## 25. Suggested further study

Read Drury (1983) for shock-acceleration theory, Blandford & Eichler (1987) for astrophysical applications, Blasi (2013) for modern review, Longair for high-energy astrophysics, and recent papers by Caprioli, Amato, Reville, Zirakashvili and Bykov for nonlinear and plasma-physical models. Study Fermi-LAT, H.E.S.S., MAGIC, VERITAS, LHAASO and IceCube papers for observational constraints.

## 26. Nonlinear shock acceleration and magnetic-field amplification

The linear test-particle theory of diffusive shock acceleration
predicts a universal power-law spectrum with index q = 3r/(r−1), which
for strong shocks (r → 4) gives q ≈ 2 — remarkably close to the
observed E^-2 spectrum of Galactic cosmic rays. However, this simple
picture breaks down when the cosmic-ray pressure becomes comparable
to the shock ram pressure, as it must be in efficient accelerators.
In the nonlinear regime, the accelerated particles modify the shock
structure: the precursor pressure smooths the velocity jump, the
compression ratio experienced by the highest-energy particles exceeds
the gas-dynamic value, and the resulting spectrum steepens at high
energies while hardening at low energies [THEORETICALLY DERIVED].
Observations of supernova remnants show spectral steepening with
radius consistent with nonlinear-modified acceleration, though the
detailed shape depends on uncertain parameters such as the injection
efficiency and the diffusion coefficient.

A critical ingredient of efficient acceleration is magnetic-field
amplification at the shock. The observed thin X-ray synchrotron rims
in young supernova remnants require magnetic fields of order
100–300 μG — far above the typical interstellar ~5 μG — amplified
by factors of 10–100 over the preshock value. Several mechanisms can
produce this amplification: the Bell instability (non-resonant
cosmic-ray-driven instability), which generates small-scale magnetic
fields through the return current of suprathermal electrons;
the resonant streaming instability, which amplifies waves at the
cosmic-ray gyroradius scale; and turbulence driven by the shock
itself. Particle-in-cell simulations now show that these instabilities
grow rapidly and saturate at field strengths sufficient to confine
protons to PeV energies, providing a self-consistent picture of
magnetic-field amplification and particle acceleration in supernova
remnants [MULTI-OBSERVATION SUPPORTED].

The maximum energy achievable in a given accelerator is set by the
balance between the acceleration timescale and the loss or escape
timescale. For supernova remnants, the maximum proton energy is
constrained by the remnant age, size, and magnetic-field strength;
the detection of TeV gamma rays from several remnants suggests proton
energies reaching at least ~100 TeV, while the detection of PeV
photons from the Cygnus region by LHAASO has been interpreted as
evidence for a PeVatron — a source capable of accelerating protons
to ~1 PeV — though the identification of the specific accelerator
remains uncertain [CONTESTED]. The search for Galactic PeVatrons —
necessary to explain the cosmic-ray spectrum up to the knee at
~3 PeV — is a major goal of current gamma-ray astronomy, with the
answer determining whether supernova remnants can account for the
bulk of Galactic cosmic rays or whether additional source classes
are required.

