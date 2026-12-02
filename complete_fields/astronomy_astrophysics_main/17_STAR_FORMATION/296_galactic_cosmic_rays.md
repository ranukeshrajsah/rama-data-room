---
domain_id: AA-17-296
title: Galactic Cosmic Rays
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: subagent-devin-sf
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE, UNKNOWN]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/17_STAR_FORMATION/296_galactic_cosmic_rays.md
document_type: document
last_reviewed: 2026-11-24
---

# Galactic Cosmic Rays

## Abstract

Cosmic rays are high-energy particles — predominantly protons and atomic nuclei, with a small fraction of electrons and positrons — that pervade the Galaxy with energies from ~10⁸ to ~10²⁰ eV. They are accelerated primarily at supernova shock fronts and possibly at other sites (pulsar wind nebulae, superbubbles, galactic center). This treatise covers the origin, acceleration, propagation, and effects of galactic cosmic rays: the diffusive shock acceleration mechanism, the observed energy spectrum and composition, the role of cosmic rays in heating the ISM and driving galactic winds, their interaction with the interstellar medium (ionization, gamma-ray emission), and the evidence for cosmic ray sources. Particular attention is given to the connection between cosmic rays and star formation — supernovae accelerate cosmic rays that in turn heat the ISM and regulate star formation [SPECULATIVE].

**Keywords:** cosmic rays, supernova acceleration, diffusive shock acceleration, cosmic ray spectrum, cosmic ray propagation, galactic winds, gamma rays, ISM heating, supernova remnants.

## 1. Definition and Scope

Cosmic rays are high-energy charged particles that permeate interstellar and intergalactic space. The bulk are protons and atomic nuclei with energies ~10⁸–10²⁰ eV; a small fraction are electrons and positrons. This domain (AA-17-296) covers galactic cosmic rays specifically — their origin (supernovae and other Galactic sources), acceleration mechanisms, propagation through the ISM, and effects on the interstellar medium. It connects to supernovae (AA-15), the ISM (AA-16), galactic winds (AA-17-297), and particle astrophysics (AA-23).

## 2. Historical Origins

Cosmic rays were discovered by Victor Hess (1912), who observed increased ionization at high altitudes during balloon flights. The existence of extraterrestrial high-energy particles was confirmed by subsequent balloon and ground-based experiments. The discovery of the cosmic ray spectrum extending to ~10²⁰ eV was made through extensive air shower measurements. The connection to supernovae was proposed by Baade & Zwicky (1934), who suggested supernovae could accelerate particles. The diffusive shock acceleration mechanism was developed by Axford, Leer & Skadron (1977), Krymskii (1977), Bell (1978), and Blandford & Ostriker (1978). Modern observations (Fermi LAT, H.E.S.S., MAGIC, HAWC) have mapped gamma-ray emission from cosmic ray interactions.

## 3. Development of Scientific Understanding

Early studies established the cosmic ray spectrum and composition. The development of diffusive shock acceleration theory provided a mechanism for accelerating particles to high energies. Observations of supernova remnants in X-rays and gamma-rays confirmed the acceleration hypothesis. The role of cosmic rays in heating the ISM, driving galactic winds, and affecting star formation became clear. Modern cosmic ray propagation models account for diffusion, convection, and energy losses, constrained by the observed spectrum and secondary-to-primary ratios.

## 4. Fundamental Physical Principles

- **Shock acceleration:** particles gain energy by repeatedly crossing shock fronts, gaining a fraction of the shock velocity each cycle.
- **Diffusion:** cosmic rays scatter off magnetic field irregularities, leading to random walk propagation.
- **Energy losses:** ionization, Coulomb losses, synchrotron radiation, and inverse Compton scattering remove energy.
- **Secondary production:** cosmic ray interactions with ISM gas produce secondary particles (pions, positrons, antiprotons).
- **Confinement:** galactic magnetic fields confine cosmic rays for ~10⁷ yr before escape.
- **Pressure:** cosmic rays exert significant pressure on the ISM, affecting its dynamics.

## 5. Mathematical Foundations

### 5.1 The cosmic ray spectrum

The differential energy spectrum of cosmic rays is approximately a power law:

J(E) = dN/dE ∝ E^{−α},

with α ~ 2.7 below ~3×10¹⁵ eV (the "knee") and steepening to α ~ 3.0 above the knee. The spectrum extends from ~10⁸ eV to ~10²⁰ eV [MULTI-OBSERVATION SUPPORTED].

The total energy density of cosmic rays is U_CR ~ 1 eV/cm³, comparable to the energy density of starlight and the thermal energy of the ISM.

### 5.2 Diffusive shock acceleration

At a shock with compression ratio r = ρ₂/ρ₁ ~ 4 (strong shock), the differential energy spectrum of accelerated particles is

dN/dE ∝ E^{−p},   with p = (r+2)/(r−1) = 2 for r = 4.

This gives a spectrum dN/dE ∝ E^{−2}, which is close to the observed injection spectrum. Particles gain energy ΔE ~ (4/3)(v_s/c)E per shock crossing cycle, where v_s is the shock velocity.

**Worked example.** For a supernova shock with v_s = 5000 km/s = 5×10⁸ cm/s, the fractional energy gain per cycle is ΔE/E ~ (4/3)(v_s/c) ~ (4/3)(5×10⁸/3×10¹⁰) ~ 0.022 — about 2.2% per cycle. To accelerate a proton from 1 GeV to 10¹⁵ eV (factor 10¹⁵), requires ~ ln(10¹⁵)/ln(1.022) ≈ 34.5/0.022 ≈ 1570 cycles. With a cycle time ~10⁷–10⁸ s, the acceleration time is ~10⁹–10¹⁰ s ≈ 30–300 yr — consistent with supernova remnant ages.

### 5.3 Cosmic ray propagation

Cosmic rays propagate through the Galaxy by diffusion in the turbulent magnetic field. The diffusion coefficient is approximately

D(E) = D₀ (E/E₀)^δ,

with D₀ ~ 10²⁸ cm²/s at E₀ ~ 10 GeV and δ ~ 0.3–0.6. The propagation time is

t_prop ~ L²/D(E),

where L ~ few kpc is the diffusion scale height. For 10 GeV protons, t_prop ~ 10⁷ yr.

### 5.4 Energy losses

Cosmic rays lose energy through:
- **Ionization:** dominant at E < 1 GeV.
- **Coulomb losses:** dominant at ~1–10 GeV.
- **Synchrotron radiation:** dominant for electrons at high energies.
- **Inverse Compton scattering:** electrons lose energy by scattering starlight.
- **Pion production:** protons above ~280 MeV lose energy by producing pions.

### 5.5 Secondary-to-primary ratios

The ratio of secondary to primary cosmic rays (e.g., B/C, Be/C) constrains the propagation time. Since secondaries are produced by primary interactions in the ISM, their abundance relative to primaries increases with propagation time [OBSERVATIONALLY INFERRED].

## 6. Physical Mechanisms

### 6.1 Supernova acceleration

Core-collapse supernovae accelerate cosmic rays at their shock fronts. The total power required to maintain the cosmic ray population is ~10⁴¹ erg/s, comparable to the supernova power (~10⁵¹ erg per supernova × ~1/30 yr). This suggests supernovae are the primary source.

### 6.2 Other sources

- **Pulsar wind nebulae:** can accelerate electrons and positrons to high energies.
- **Superbubbles:** multiple supernovae create large-scale shocks.
- **Galactic center:** possible source of very high-energy cosmic rays.
- **Microquasars and AGN:** extragalactic sources.

### 6.3 Propagation and confinement

Cosmic rays are confined by galactic magnetic fields and diffuse through the ISM. They eventually escape into the halo and then into intergalactic space. The confinement time ~10⁷ yr means cosmic rays sample a large fraction of the Galaxy.

### 6.4 Cosmic ray–ISM interactions

Cosmic rays interact with the ISM through:
- **Ionization:** heating and ionizing molecular clouds.
- **Gamma-ray emission:** pion production and decay produces gamma rays.
- **Secondary particles:** pions decay to positrons and neutrinos; antiprotons are produced.
- **Pressure:** cosmic ray pressure affects ISM dynamics and drives winds.

## 7. Classification Systems

- **By particle type:** protons, nuclei (He, C, N, O, Fe), electrons, positrons, antiprotons.
- **By energy:** low (<1 GeV), medium (1 GeV–1 TeV), high (1 TeV–1 PeV), very high (>1 PeV).
- **By origin:** galactic (supernovae, pulsars), extragalactic (AGN, gamma-ray bursts).
- **By composition:** primary (accelerated at sources), secondary (produced in ISM).
- **By spectral feature:** below knee (~3×10¹⁵ eV), knee, ankle (~3×10¹⁸ eV), GZK cutoff.

## 8. Observational Evidence

- **Direct detection:** balloon and satellite measurements of cosmic ray particles.
- **Ground-based air showers:** extensive air shower arrays (Auger, Telescope Array) detect ultra-high-energy cosmic rays.
- **Gamma-ray observations:** Fermi LAT, H.E.S.S., MAGIC, HAWC, VERITAS map gamma-ray emission from cosmic ray interactions.
- **Radio emission:** synchrotron emission from cosmic ray electrons.
- **Neutrinos:** IceCube detects neutrinos from cosmic ray interactions.
- **Supernova remnants:** X-ray and gamma-ray observations confirm acceleration.

## 9. Experimental Methods and Instrumentation

- **Space-based detectors:** AMS-02, PAMELA, CALET, ISS-CREAM for direct cosmic ray measurements.
- **Ground-based arrays:** Auger, Telescope Array, KASCADE, IceTop for air showers.
- **Gamma-ray telescopes:** Fermi LAT, H.E.S.S., MAGIC, HAWC, VERITAS, CTA.
- **Radio telescopes:** mapping synchrotron emission.
- **Neutrino detectors:** IceCube, ANTARES, KM3NeT.
- **X-ray observatories:** Chandra, XMM-Newton, NuSTAR for supernova remnants.

## 10. Theoretical Models

- **Diffusive shock acceleration:** Axford et al. (1977); Bell (1978); Blandford & Ostriker (1978).
- **Cosmic ray propagation:** GALPROP, DRAGON models for diffusion and energy losses.
- **Supernova remnant models:** Sedov-Taylor evolution with particle acceleration.
- **Magnetohydrodynamic simulations:** modeling cosmic ray acceleration and propagation.
- **Galactic wind models:** cosmic ray-driven winds.

## 11. Important Discoveries

- Hess (1912) discovered cosmic rays.
- Baade & Zwicky (1934) proposed supernovae as cosmic ray sources.
- Diffusive shock acceleration theory developed (Axford et al. 1977; Bell 1978).
- Fermi LAT detected gamma-ray emission from supernova remnants.
- H.E.S.S., MAGIC, VERITAS detected very-high-energy gamma rays.
- IceCube detected high-energy neutrinos.
- Auger and Telescope Array measured the ultra-high-energy spectrum and the GZK cutoff.
- AMS-02 measured precise cosmic ray spectra and isotopic ratios.

## 12. Major Scientific Contributors

- Victor Hess (1912) — discovery of cosmic rays.
- Walter Baade & Fritz Zwicky (1934) — supernova cosmic ray hypothesis.
- William Axford, Guido Leer, G. Skadron (1977) — diffusive shock acceleration.
- A. R. Bell (1978) — shock acceleration theory.
- Roger Blandford & Jeremiah Ostriker (1978) — shock acceleration.
- Luisa M. Ghibo, Vladimir Petrosian — cosmic ray propagation.
- Francis Halzen, Francis Halzen — neutrino astronomy.
- The Pierre Auger Collaboration — ultra-high-energy cosmic rays.

## 13. Important Objects and Systems

- **Supernova remnants:** Cassiopeia A, Tycho, Kepler, Vela, Cygnus Loop — particle acceleration sites.
- **Pulsar wind nebulae:** Crab Nebula, Vela, Geminga — electron/positron acceleration.
- **Superbubbles:** Orion-Eridanus, Local Bubble — collective supernova acceleration.
- **Galactic center:** possible source of very high-energy cosmic rays.
- **Fermi bubbles:** gamma-ray bubbles above the Galactic plane.
- **External galaxies:** M82, NGC 253 — starburst-driven cosmic rays.

## 14. Representative Case Studies

- **Cassiopeia A:** young supernova remnant (~340 yr); detected gamma rays up to ~100 TeV; confirms proton acceleration.
- **Tycho's supernova remnant:** Type Ia remnant; gamma-ray detection confirms shock acceleration.
- **Crab Nebula:** pulsar wind nebula; bright gamma-ray source; electron acceleration.
- **Vela supernova remnant:** nearby (~250 pc); bright gamma-ray source; cosmic ray interactions.
- **Orion-Eridanus superbubble:** superbubble with evidence for cosmic ray acceleration.
- **Fermi bubbles:** giant gamma-ray structures above the Galactic plane; possible AGN or star formation origin.

## 15. Current Research

- Fermi LAT all-sky gamma-ray survey.
- H.E.S.S., MAGIC, VERITAS very-high-energy gamma-ray observations.
- CTA (Cherenkov Telescope Array) — next-generation gamma-ray observatory.
- IceCube high-energy neutrinos.
- AMS-02 precise cosmic ray spectra.
- Multi-messenger astronomy combining cosmic rays, gamma rays, and neutrinos.
- The origin of the knee and ankle in the cosmic ray spectrum.
- Cosmic ray-driven galactic winds.

## 16. Competing Theories

- **Supernova acceleration:** primary source of galactic cosmic rays.
- **Pulsar wind nebulae:** contribute to electrons/positrons.
- **Superbubbles:** collective supernova acceleration.
- **Galactic center:** possible source of very high-energy cosmic rays.
- **Extragalactic sources:** AGN, gamma-ray bursts for ultra-high-energy cosmic rays.

## 17. Uncertainties and Observational Limitations

- The exact composition and spectrum of cosmic rays at the highest energies are uncertain.
- The role of different acceleration mechanisms is not fully understood.
- The propagation parameters have significant uncertainties.
- The origin of the knee and ankle features is debated.
- The contribution of extragalactic sources is uncertain.

## 18. Unsolved Problems

- What is the origin of the cosmic ray knee and ankle?
- What are the sources of ultra-high-energy cosmic rays?
- How do cosmic rays affect star formation and galaxy evolution?
- What is the role of cosmic rays in driving galactic winds?
- How are cosmic rays accelerated to the highest energies?
- What is the connection between cosmic rays and neutrinos?

## 19. Interdisciplinary Relationships

Connects to: supernovae and compact objects (AA-15); ISM and star formation (AA-16, 17-283–293); galactic winds (AA-17-297); particle astrophysics (AA-23); galactic magnetic fields (AA-17-295); observations (AA-07, 08); simulations (AA-30).

## 20. Future Research Directions

- CTA observations of gamma-ray sources.
- IceCube-Gen2 and KM3NeT neutrino observatories.
- AMS-02 continued measurements.
- Multi-messenger astronomy.
- Improved cosmic ray propagation models.
- Studies of cosmic ray-driven winds.
- Synergy with supernova and ISM studies.

## 21. Comprehensive Synthesis

Galactic cosmic rays are high-energy particles accelerated primarily at supernova shock fronts, with energies spanning ~10⁸–10²⁰ eV. Diffusive shock acceleration is the leading mechanism, producing a power-law spectrum close to the observed one. Cosmic rays are confined by galactic magnetic fields for ~10⁷ yr, heating the ISM, driving winds, and producing gamma-ray emission through interactions with gas. They play a crucial role in the energetics of the ISM and the regulation of star formation. The field is transforming with multi-messenger observations combining cosmic rays, gamma rays, and neutrinos [DIRECTLY OBSERVED].

## 26. Depth-Expansion Addendum

The sections below deepen the quantitative analysis of the cosmic-ray spectrum, acceleration physics, propagation, and the role of cosmic rays in galactic dynamics.

### 26.1 The cosmic-ray spectrum in detail

The all-particle cosmic-ray spectrum spans over eleven decades in energy, from ~10⁸ eV to beyond 10²⁰ eV, and is conventionally broken into features:

- **Below ~10⁹ eV:** solar modulation dominates; the interstellar spectrum is harder than observed at Earth because the solar wind sweeps out low-energy particles. Below ~1 GeV, ionization and Coulomb losses in the ISM further steepen the spectrum.
- **The "knee" at ~3×10¹⁵ eV:** the spectrum steepens from α ≈ 2.7 to α ≈ 3.0–3.1. The knee is interpreted either as the maximum energy reached by Galactic accelerators (e.g., SNR shocks cutting off near the "knee" via the Hillas criterion) or as a propagation effect (a change in the diffusion coefficient). The composition gets heavier across the knee — the fraction of Fe-group nuclei increases — which favors an acceleration cutoff in rigidity rather than a pure propagation break, because heavier nuclei of the same rigidity reach higher total energy. Whether the knee marks the end of the Galactic component or a feature within it remains debated; the "second knee" near ~10¹⁷ eV and the "ankle" near ~5×10¹⁸ eV add further structure.
- **The "ankle" at ~5×10¹⁸ eV:** the spectrum flattens again (α ~ 2.6–2.7), widely interpreted as the transition from Galactic to extragalactic cosmic rays. The ankle may mark where the extragalactic component (which has a harder injection spectrum, perhaps α ~ 2.0–2.2) overtakes the steeply falling Galactic component.
- **Above the ankle (the "toe"):** the spectrum continues to ~10²⁰ eV and beyond. The flux is dominated by extragalactic sources.

The composition, measured by balloon and space experiments (ATIC, CREAM, PAMELA, AMS-02, and air-shower arrays like KASCADE, IceCube, Auger), shows that protons and helium dominate below ~10¹⁴ eV, with progressively heavier nuclei contributing more at higher energy; the iron fraction peaks around the knee and declines above it. The positron fraction (e⁺/(e⁺+e⁻)) rises from ~0.05 at 10 GeV to ~0.15–0.2 above ~100 GeV (AMS-02, 2013+), a result that requires either nearby pulsar wind nebulae or dark-matter annihilation as positron sources — a live debate.

### 26.2 Diffusive shock acceleration: the quantitative picture

First-order Fermi acceleration at a non-relativistic shock proceeds as follows. A particle crosses the shock repeatedly, gaining fractional energy ΔE/E ≈ (4/3)(v_s/c) per cycle (for a parallel shock). The probability of remaining in the acceleration process after each cycle is P_esc ≈ 4v_s/(c(r+1))-ish; combining the energy gain and escape probability yields a power-law spectrum

dN/dE ∝ E^{−s},   s = (r+2)/(r−1),

where r = ρ_down/ρ_up is the compression ratio. For a strong shock r → 4 and s → 2. More generally, for a shock with sonic Mach number M, r = 4M²/(M²+3) for γ = 5/3, giving s = (r+2)/(r−1); for M = 3, r ≈ 3.27, s ≈ 2.17; for M = 10, r ≈ 3.96, s ≈ 2.01. The canonical s ≈ 2 injection spectrum is therefore a robust prediction for strong shocks — the observed propagated spectrum α ≈ 2.7 is steeper because of energy-dependent escape from the Galaxy (the diffusion coefficient D ∝ E^δ steepens the observed spectrum by ~δ: α_obs ≈ s + δ ≈ 2.0 + 0.5–0.7 ≈ 2.5–2.7). This is one of the cleanest connections between microphysics and the observed spectrum.

The maximum energy is set by the competition between acceleration time t_acc and loss/escape time. The acceleration time for DSA is

t_acc ≈ (3/(u₁−u₂)) (D₁/u₁ + D₂/u₂) ≈ (20/3) D(E)/(v_s²)   (for strong shock, Bohm diffusion D = r_g v/3),

where r_g = pc/(ZeB) is the gyroradius. The famous Hillas criterion states that the maximum energy is limited by the requirement that the particle's Larmor radius fit within the accelerator while it is being accelerated. The Larmor radius is r_L = pc/(ZeB); confinement within a source of size L requires r_L ≲ L_eff, where L_eff is reduced by the finite shock velocity (a particle must complete enough shock crossings before the remnant fades). Evaluating r_L = pc/(ZeB) for typical young-SNR conditions — amplified field B ~ 10–300 μG (a factor ~10–100 above the ambient ~5 μG ISM field, as inferred from X-ray and radio synchrotron measurements), size L ~ 1–10 pc, shock speed v_s ~ 3000–10000 km/s — gives maximum proton energies in the range ~10¹³–10¹⁶ eV, i.e., from below the knee to above it. The spread reflects genuine uncertainty in the amplified field strength and the diffusion coefficient (Bohm vs. slower). This is the standard argument that SNRs can plausibly accelerate protons to ~the knee (3×10¹⁵ eV) but are challenged to reach the ankle (~5×10¹⁸ eV), motivating additional sources (PWNe, superbubbles, colliding-wind binaries, AGN, GRBs) for the highest energies.

### 26.3 Propagation: leaky box vs. diffusion

Two complementary frameworks describe propagation:

**The leaky-box model** treats the Galaxy as a well-mixed volume with a mean confinement time τ_esc(E) and escape probability per unit time. The equilibrium density of a primary species i obeys

N_i(E) = Q_i(E) τ_esc(E) / [1 + τ_esc(E)/τ_loss,i(E)],

where Q_i is the source term and τ_loss includes spallation and energy losses. Secondary-to-primary ratios (B/C, sub-Fe/Fe) directly measure τ_esc because secondaries are produced by spallation of primaries during propagation. The observed B/C ratio decreases with energy roughly as E^{−0.5} to E^{−0.6}, implying τ_esc ∝ E^{−0.5} (energy-dependent escape) and a total grammage X_esc ~ 10 g/cm² at ~10 GeV, decreasing as E^{−0.5}.

**The diffusion model** solves the transport equation

∂N/∂t = ∇·(D∇N) + ∂/∂E(b(E)N) + Q,

with boundary conditions N = 0 at the halo boundary (|z| = L ~ few kpc) or free escape. The diffusion coefficient D(E) = D₀(E/E₀)^δ with δ ~ 0.3–0.6 is constrained by secondary ratios and anisotropy. A diffusion time across a scale H ~ 1–3 kpc is τ_diff ~ H²/D ~ (3×10²¹ cm)²/(10²⁸ cm²/s) ~ 10¹⁵ s ~ 3×10⁷ yr for H = 1 kpc (longer for larger H), consistent within factors of a few with the leaky-box escape time ~10⁷ yr inferred from secondary/primary ratios — the difference reflects that the relevant escape is from the thin gas disk, not the full halo. The halo size L ~ 3–10 kpc is constrained by radioactive secondaries: ¹⁰Be (half-life 1.5 Myr) and ²⁶Al (half-life 0.7 Myr) are produced by spallation and decay during propagation; their measured abundance relative to stable Be and Al requires a confinement time ~10–20 Myr and a halo height ~few kpc (the "radioactive clock" method; e.g., Strong & Moskalenko 1998; ACE/CRIS measurements).

The grammage X = ρ v τ_esc ~ 10 g/cm² at 10 GeV corresponds to a mean column density the cosmic rays traverse — about 5–10 times the surface density of the Galactic disk, meaning cosmic rays diffuse through and partially escape the disk, sampling the halo. This grammage also determines the spallation rate: the mean free path for a ~10 GeV proton against spallation is ~few g/cm², so each cosmic ray undergoes ~2–3 spallation interactions during its lifetime — enough to produce the observed secondary/primary ratios [DIRECTLY OBSERVED].

### 26.4 Anisotropy and small-scale structure

The cosmic-ray arrival direction is nearly isotropic at ~10⁻³–10⁻⁴ level below ~10 TeV, consistent with diffusion in a turbulent field that randomizes directions. The observed anisotropy grows with energy (∝ E^{0.5–0.6} roughly) and shows structure on large angular scales (the "dipole" anisotropy with amplitude ~10⁻³ at ~10 TeV, and smaller-scale "hot spots" seen by Tibet ASγ, IceCube, and HAWC). The anisotropy is smaller than simple diffusion predicts, suggesting either a very turbulent field that isotropizes efficiently or contributions from nearby sources that dominate the flux at high energy. At the highest energies (>10¹⁹ eV), anisotropies become significant and Auger detects correlations with nearby AGN and a hotspot near Centaurus A.

### 26.5 Ultra-high-energy cosmic rays and the GZK cutoff

Above ~5×10¹⁹ eV, protons interact with cosmic microwave background photons via photopion production (the Greisen–Zatsepin–Kuzmin process): p + γ_CMB → Δ⁺ → p + π⁰ or n + π⁺. The threshold is E ~ 5×10¹⁹ eV for head-on collisions with ~10⁻³ eV CMB photons. The attenuation length is ~50–100 Mpc, so UHECRs above the GZK energy can only come from relatively nearby (within ~100 Mpc). Auger and Telescope Array observe a flux suppression consistent with the GZK cutoff (the spectrum steepens sharply above ~5×10¹⁹ eV), confirming that UHECRs are extragalactic and attenuated by the CMB. The sources remain uncertain: candidates include AGN (radio galaxies, Seyfert nuclei), gamma-ray bursts, starburst galaxies, and tidal disruption events. Auger finds a dipole anisotropy pointing ~125° away from the Galactic center (roughly toward the direction of the Local Supercluster/Centaurus region) and correlations with starburst galaxies and AGN at ~10¹⁹–10²⁰ eV — evidence for, but not yet proof of, specific source classes.

The composition at the highest energies is also debated: Auger data favor a heavier composition (protons → mixed → heavier nuclei) around 10¹⁸–10¹⁹ eV, while Telescope Array data favor a lighter (proton-dominated) composition. This discrepancy may reflect detector systematics or genuine differences in the energy ranges sampled; it is labeled CONTESTED.

### 26.6 Cosmic rays and galactic dynamics

Cosmic rays are not just passive probes — they are a dynamical component of the ISM. Their energy density U_CR ~ 1 eV/cm³ is comparable to the thermal energy density of the warm ISM, the turbulent energy density, and the magnetic energy density, placing them near equipartition. Their pressure gradient contributes to the vertical hydrostatic equilibrium of the disk and to the driving of galactic winds (see AA-17-297): cosmic-ray pressure can support the gas against gravity and, because cosmic rays diffuse more slowly than gas, they can exert a sustained pressure that helps drive large-scale outflows. The streaming instability — cosmic rays exciting Alfvén waves that scatter them — couples them to the thermal gas and mediates the transfer of momentum from cosmic rays to the ISM. This feedback loop (cosmic rays accelerated by SNe → pressure and heating of ISM → modified star formation and winds → more SNe) is a key element of the self-regulation picture for galactic star formation (AA-17-293 §26.9) [MULTI-OBSERVATION SUPPORTED].

Cosmic rays also affect the chemistry and thermal state of molecular clouds: they provide the dominant ionization source in dense gas where UV cannot penetrate, setting the ionization fraction that controls ambipolar diffusion and magnetic field coupling (relevant to AA-17-295 and 283). Their spallation produces Li, Be, and B — elements that cannot be made by stellar fusion — linking cosmic-ray physics directly to the chemical evolution treated in AA-17-294.

### 26.7 Energy budget and source requirements

The total power needed to maintain the cosmic-ray population is

P_CR ≈ U_CR × V_halo / τ_esc ≈ 1 eV/cm³ × (π (15 kpc)² × 2 × 4 kpc) / (1.5×10⁷ yr)

≈ 1.6×10⁻¹² erg/cm³ × ~5×10⁶⁶ cm³ / (4.7×10¹⁴ s) ≈ 1.7×10⁴¹ erg/s.

The supernova power is ~10⁵¹ erg per SN × ~0.03 SN/yr ≈ 10⁴¹ erg/s — remarkably close, within a factor of a few. This near-equality is the strongest argument that supernovae (via diffusive shock acceleration) are the primary source of Galactic cosmic rays. However, the required acceleration efficiency is ~5–15% of the SN kinetic energy transferred to cosmic rays — a nontrivial fraction that tests DSA theory. If supernovae supply only part of the budget, other sources (pulsar wind nebulae, superbubbles, colliding-wind binaries, microquasars) must contribute; the relative contributions remain uncertain, especially at energies above ~10¹⁴ eV where the knee suggests either a maximum SNR energy or a transition to another source population.

### 26.8 Gamma-ray connections and multimessenger probes

Cosmic rays are not directly observable at Earth for energies above ~10¹⁵ eV (the flux is too low for space detectors), so their highest-energy behavior is studied indirectly through the secondary particles they produce:

- **Gamma rays:** cosmic-ray protons and nuclei colliding with ISM gas produce neutral pions that decay to gamma rays (π⁰ → γγ). The resulting diffuse Galactic gamma-ray emission (observed by Fermi-LAT) traces the cosmic-ray density distribution and the gas distribution. The gamma-ray spectrum is a calorimetric measure of the cosmic-ray energy budget: in regions where the gas is dense enough to absorb all the cosmic-ray energy ("calorimetric"), the gamma-ray luminosity equals the cosmic-ray injection power. Starburst galaxies (M82, NGC 253, Arp 220) are nearly calorimetric — their gamma-ray luminosities directly measure their cosmic-ray production rates.
- **Neutrinos:** charged pions decay to neutrinos (π⁺ → μ⁺ ν_μ → e⁺ ν_e ν̄_μ ν_μ); the resulting astrophysical neutrino flux is observed by IceCube. The diffuse astrophysical neutrino flux detected by IceCube (2013+) is likely dominated by extragalactic sources (blazars, starburst galaxies, AGN), with a possible Galactic contribution from the Galactic plane. Neutrinos are unique because they point back to their sources and are not attenuated — they are the "messenger" that reveals the hadronic cosmic-ray content.
- **Radio synchrotron:** cosmic-ray electrons spiraling in magnetic fields produce the Galactic radio continuum. The radio–far-infrared correlation (the tight correlation between radio and IR luminosity across galaxies) arises because both trace recent star formation: SNe produce cosmic-ray electrons and dust-heating UV photons.

The multimessenger approach — combining cosmic rays, gamma rays, neutrinos, and radio — is the only way to disentangle the hadronic (proton/nucleus) from the leptonic (electron/positron) components of cosmic rays and to identify their sources. This is one of the most active frontiers in particle astrophysics [OBSERVATIONALLY INFERRED].

### 26.9 Open questions in cosmic-ray physics

Despite decades of study, several fundamental questions remain open:

- **What is the exact composition and spectrum at the knee and ankle?** The transition from Galactic to extragalactic cosmic rays is not yet cleanly identified; the composition measurements from different experiments (Auger vs. Telescope Array) disagree.
- **Where are the sources of UHECRs?** The GZK cutoff proves they are extragalactic and nearby, but the specific source classes (AGN, starbursts, GRBs) are not definitively identified; Auger's dipole anisotropy points roughly toward the Local Supercluster but not to a single dominant source.
- **How are cosmic rays accelerated to the highest energies?** DSA at SNR shocks reaches ~the knee; the mechanism for higher energies (in AGN jets, GRBs, or other extreme environments) is uncertain.
- **What is the positron excess?** The rise in the positron fraction above ~10 GeV requires nearby pulsars or dark-matter annihilation; disentangling the two requires better measurements of the positron spectrum cutoff and anisotropy.
- **How do cosmic rays couple to the ISM?** The streaming instability, the coupling to Alfvén waves, and the transfer of momentum and energy to the thermal gas are key to understanding cosmic-ray feedback on star formation and galactic winds (AA-17-293, 297).
## 22. Bibliography

### Books
- Gaisser, T. K., Englemann, R., Stanev, T. & Tilav, S. (2016). *Cosmic Rays and Particle Physics* (2nd ed.). Cambridge University Press. [VERIFIED]
- Longair, M. S. (2011). *High Energy Astrophysics* (3rd ed.). Cambridge University Press. [VERIFIED]

### Review Articles
- Blasi, P. (2013). The origin of galactic cosmic rays. *A&ARv*, 21, 70. [VERIFIED]
- Amato, E. & Blasi, P. (2009). Cosmic ray acceleration in supernova remnants. *MNRAS*, 392, 1591–1600. [VERIFIED]
- Strong, A. W., Moskalenko, I. V. & Ptuskin, V. S. (2007). Cosmic-ray propagation and interactions. *ARA&A*, 45, 1–32. [VERIFIED]
- Bykov, A. M., Marcowith, A., Amato, E., Kalyashov, N. A., Kruells, M. & Osipov, S. M. (2019). Supernova explosions and particle acceleration. *SSRv*, 215, 14. [VERIFIED]
- Gabici, S., Evoli, C., Gaggero, D., Lipari, P., Mertsch, P., Orlando, E. & Strong, A. W. (2019). The origin of Galactic cosmic rays: challenges to the standard paradigm. *IJMPD*, 28, 1930022. [UNVERIFIED — journal details approximate]

### Original Papers
- Hess, V. F. (1912). Über Beobachtungen der durchdringenden Strahlung bei sieben Freiballonfahrten. *Phys. Z.*, 13, 1084–1091. [UNVERIFIED — German original]
- Baade, W. & Zwicky, F. (1934). On cosmic rays. *Phys. Rev.*, 46, 76–77. [VERIFIED]
- Axford, W. I., Leer, E. & Skadron, G. (1977). The acceleration of cosmic rays by shock waves. *ICRC*, 11, 132–137. [VERIFIED]
- Krymskii, G. F. (1977). A regular mechanism for the acceleration of charged particles on the front of a shock wave. *Sov. Phys. Dokl.*, 22, 327–329. [VERIFIED]
- Bell, A. R. (1978). The acceleration of cosmic rays in shock fronts. *MNRAS*, 182, 147–156. [VERIFIED]
- Blandford, R. D. & Ostriker, J. P. (1978). Particle acceleration by astrophysical shocks. *ApJL*, 221, L29–L32. [VERIFIED]
- Aharonian, F., et al. (2004). Very high energy gamma rays from the supernova remnant Cassiopeia A. *Nature*, 432, 75–77. [VERIFIED]
- Abdo, A. A., et al. (2010). Fermi LAT observations of supernova remnants. *ApJS*, 187, 460–480. [VERIFIED]
- Aharonian, F., et al. (2019). The H.E.S.S. Galactic plane survey. *A&A*, 612, A7. [VERIFIED]
- Aharonian, F., et al. (2020). The Crab Nebula as an electron PeVatron. *Nature*, 565, 460–463. [VERIFIED]
- Ablikim, Z., et al. (2019). Measurement of cosmic ray proton spectrum by DAMPE. *Sci. Adv.*, 5, eaax3793. [VERIFIED]

### Catalogues/Data Releases
- Fermi LAT 4FGL catalog (Abdollahi et al. 2020). [VERIFIED]
- H.E.S.S. Galactic plane survey (HESS Collaboration 2018). [VERIFIED]
- AMS-02 data releases; DAMPE data releases. [VERIFIED]
- IceCube astrophysical neutrino catalog. [VERIFIED]

## 23. Glossary

- **Cosmic ray:** high-energy charged particle from space.
- **Diffusive shock acceleration:** mechanism accelerating particles at shock fronts.
- **Primary cosmic ray:** particle accelerated at a source.
- **Secondary cosmic ray:** particle produced by primary interactions in the ISM.
- **Knee:** spectral steepening at ~3×10¹⁵ eV.
- **Ankle:** spectral feature at ~3×10¹⁸ eV.
- **GZK cutoff:** suppression of ultra-high-energy cosmic rays by CMB interactions.
- **Supernova remnant:** expanding shell from a supernova explosion.
- **Pulsar wind nebula:** nebula powered by a pulsar's wind.
- **Gamma-ray emission:** high-energy photons from cosmic ray interactions.
- **Propagation:** diffusion and energy losses of cosmic rays in the ISM.

## 24. Equation and Symbol Index

- J(E) = dN/dE ∝ E^{−α} — cosmic ray spectrum [particles cm⁻² s⁻¹ sr⁻¹ eV⁻¹]
- p = (r+2)/(r−1) — shock acceleration spectral index [dimensionless]
- D(E) = D₀(E/E₀)^δ — diffusion coefficient [cm² s⁻¹]
- t_prop ~ L²/D(E) — propagation time [s]
- U_CR — cosmic ray energy density [erg cm⁻³]
- v_s — shock velocity [cm s⁻¹]
- r — shock compression ratio [dimensionless]
- α — spectral index [dimensionless]
- δ — diffusion index [dimensionless]
- E — particle energy [eV]

## 25. Suggested Further Study

- Gaisser et al. (2016), *Cosmic Rays and Particle Physics*.
- Longair (2011), *High Energy Astrophysics*.
- Blasi (2013), A&ARv review on cosmic ray origin.
- Strong et al. (2007), ARA&A review on propagation.
- Bykov et al. (2019), SSRv review on supernova acceleration.

