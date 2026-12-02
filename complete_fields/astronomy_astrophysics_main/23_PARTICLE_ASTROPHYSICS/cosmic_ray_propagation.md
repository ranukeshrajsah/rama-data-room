---
domain_id: AA-23-403
title: Cosmic-Ray Propagation
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: particle-astrophysics-agent
evidence_labels: [DIRECTLY OBSERVED, EXPERIMENTALLY ESTABLISHED, OBSERVATIONALLY INFERRED, THEORETICALLY DERIVED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/23_PARTICLE_ASTROPHYSICS/cosmic_ray_propagation.md
document_type: document
last_reviewed: 2026-11-24
---

# Cosmic-Ray Propagation

## Abstract

Cosmic-ray propagation describes how energetic charged particles move through magnetized plasmas after acceleration. In the Galaxy, particles scatter on turbulent magnetic irregularities, undergo spatial diffusion, may be convected by Galactic winds, lose energy through interactions and radiation, produce secondaries and eventually escape into intergalactic space. Propagation transforms the source spectrum into the spectrum observed at Earth and controls composition, secondary-to-primary ratios, radioactive clocks, gamma-ray emission and anisotropy.

This treatise develops the transport equation, diffusion approximation, energy losses, solar modulation, halo models, secondary production and observational constraints. It emphasizes that propagation parameters are inferred through models, not directly measured, and that current uncertainties include halo size, turbulence spectrum, reacceleration, convection and spatial source distribution.

**Keywords:** cosmic-ray propagation, diffusion, leaky box, diffusion halo, secondary nuclei, B/C ratio, grammage, reacceleration, convection, solar modulation, interstellar medium.

## 1. Definition and scope

Cosmic-ray propagation is the ensemble evolution of particle distribution functions in phase space under magnetic scattering, collisions, energy losses, radioactive decay and boundary escape. It applies to Galactic cosmic rays, heliospheric modulation, extragalactic propagation and source-to-observer transport in clusters or jets. The chapter treats charged cosmic rays; photon and neutrino propagation are covered in related domains.

The goal is not merely to move particles but to predict observable spectra, ratios, isotopes, anisotropies and secondary radiation. Propagation models are therefore inverse problems: source and transport parameters are adjusted to match data.

## 2. Historical origins

The first modern propagation theory emerged after cosmic-ray isotropy was recognized. Ginzburg and Syrovatskii showed that isotropic arrival directions implied scattering in a magnetized medium. The leaky-box model provided a simple framework in which particles remain confined for a mean escape time. Subsequent work by Parker, Hall, Axford and others developed diffusion-convection equations. The discovery of secondary nuclei such as boron and beryllium supplied empirical evidence for spallation during propagation.

The 1990s and 2000s saw numerical propagation codes such as GALPROP, DRAGON and USINE incorporate realistic gas distributions, radiation fields, nuclear cross sections, magnetic fields and solar modulation. These models enabled global fits to cosmic-ray data and diffuse gamma-ray emission.

## 3. Development of scientific understanding

Early propagation was modeled as random scattering in a homogeneous medium. Improved measurements revealed energy-dependent confinement and the need for spatial structure. Radioactive isotope ratios such as 10Be/9Be became important clocks because 10Be decays with a half-life of ~1.4 Myr. Secondary/primary ratios showed that high-energy particles escape more quickly, implying D(E) increases with rigidity.

Modern understanding recognizes multiple transport regimes: low-energy particles are strongly modulated by the heliosphere; GeV–TeV particles diffuse through the Galactic magnetic field; PeV particles may approach the maximum rigidity of Galactic accelerators; and ultra-high-energy particles propagate nearly ballistically if extragalactic, though they interact with background radiation.

## 4. Fundamental physical principles

### 4.1 Scattering and diffusion

Charged particles follow helical trajectories around magnetic field lines. Irregularities in the field scatter particles in pitch angle. If scattering is frequent and nearly isotropic, the particle motion can be described statistically as diffusion. The spatial diffusion coefficient D has units m²/s (or cm²/s) and increases with rigidity until it reaches the Bohm limit or a turbulence-dependent saturation.

### 4.2 Escape and confinement

Particles escape when they reach the boundary of the magnetized halo or when diffusion becomes fast enough that escape time is shorter than interaction time. Escape time scales approximately as

\[
\tau_{\rm esc}\approx \frac{L^2}{2D}
\]

for a slab halo of half-height L, up to geometric factors. This relation is approximate and depends on boundary conditions and source distribution [THEORETICALLY DERIVED].

### 4.3 Spallation and radioactive decay

Nuclei collide with interstellar hydrogen and helium, fragmenting into lighter species. Radioactive isotopes decay with characteristic half-lives. Both processes produce secondary nuclei and modify composition. Cross sections are measured in accelerators and are essential inputs to propagation models.

### 4.4 Energy losses

Leptons lose energy through ionization, bremsstrahlung, synchrotron and inverse-Compton scattering. Hadronic particles lose energy through pion production and nuclear interactions. Adiabatic losses occur if particles are carried outward in an expanding wind or flow.

## 5. Mathematical foundations

### 5.1 General transport equation

The phase-space distribution f(r,p,t) obeys

\[
\frac{\partial f}{\partial t}
+ \mathbf{v}\cdot\nabla f
+ \dot{\mathbf{p}}\cdot\nabla_p f
= \nabla\cdot(D\nabla f)
+ \frac{1}{p^2}\frac{\partial}{\partial p}
\left[p^2D_{pp}\left(\frac{\partial f}{\partial p}-\frac{\langle\Delta p\rangle}{\langle\Delta p^2\rangle}f\right)\right]
+ Q - \frac{f}{\tau_{\rm loss}} + S_{\rm sec}.
\]

Here f is phase-space density, v is velocity, p is momentum, D is spatial diffusion tensor, D_pp is momentum diffusion coefficient, Q is source injection, τ_loss is loss time and S_sec is secondary source term. The equation assumes weak anisotropy and smooth fields [THEORETICALLY DERIVED].

### 5.2 Steady-state slab model

For a thin Galactic disk and cylindrical symmetry, a simplified steady-state equation is

\[
-D\frac{d^2N}{dz^2} + \frac{N}{\tau_{\rm esc}} = Q,
\]

with N=0 at z=±L. The solution gives N∝Q L²/D for slow losses. Secondary/primary ratios then constrain L²/D and energy dependence.

### 5.3 Leaky-box equation

A simpler model treats escape as exponential:

\[
\frac{dN_i}{dt}=q_i-\frac{N_i}{\tau_{\rm esc}}-\sum_j\Gamma_{ij}N_i+\sum_j\Gamma_{ji}N_j-\frac{\partial}{\partial E}(\dot E_iN_i).
\]

In steady state, N_i is determined by source, escape and losses. Leaky-box models fit secondary ratios but lack spatial information.

### 5.4 Diffusion coefficient scaling

A common parametrization is

\[
D(R)=D_0\left(\frac{R}{R_0}\right)^\delta,
\]

where R is rigidity and δ≈0.3–0.7. Quasilinear theory predicts δ related to the turbulence spectrum; a Kolmogorov spectrum gives δ≈1/3, while Bohm diffusion gives δ≈1. Observed B/C ratios favor δ around 0.4–0.6 depending on model [MODEL DEPENDENT].

### 5.5 Grammage

Grammage X is the column density traversed:

\[
X(E)=\rho v\tau_{\rm esc}(E),
\]

often expressed in g/cm². Secondary production depends on X and cross sections. Fits often use X(X_0,R)=X_0(R/R_0)^−δ.

### 5.6 Radioactive clocks

For a radioactive secondary with decay time τ_d, the surviving fraction is approximately
n
\[
\frac{N_{\rm radio}}{N_{\rm stable}} \propto \frac{1}{1+\tau_{\rm esc}/\tau_d}
\]

up to production details. Because τ_esc depends on rigidity, ratios such as 10Be/9Be constrain halo size and diffusion coefficient.

### 5.7 Anisotropy

In diffusion theory, anisotropy δ is related to the gradient of cosmic-ray density:

\[
\delta \approx \frac{3D}{v}\left|\frac{\nabla N}{N}\right|.
\]

Observed anisotropy is small at GeV–TeV energies and may increase at higher energies. Large-scale Compton-Getting and heliospheric effects must be removed.

## 6. Physical mechanisms

### 6.1 Spatial diffusion

Particles scatter on magnetic irregularities resonant with their gyroradius. The diffusion coefficient depends on rigidity, turbulence amplitude and spectral index. In a Kolmogorov-like turbulence spectrum, D increases approximately as R^{1/3}; in Bohm diffusion D∝R.

### 6.2 Convection

A Galactic wind or outflow carries cosmic rays outward. The transport equation includes a convection term V_w·∇N. Convection dominates at low energy and can flatten secondary ratios. The wind speed is uncertain, typically tens of km/s in models.

### 6.3 Reacceleration

Stochastic acceleration in interstellar turbulence can increase particle momentum. The momentum diffusion coefficient D_pp produces a term in the transport equation. Reacceleration is important below ~10 GeV/nucleon and may reduce the need for steep source spectra.

### 6.4 Energy losses

Leptons cool through synchrotron and inverse-Compton losses; hadrons through ionization and spallation. Energy losses steepen spectra at high energy and modify secondary production. For electrons, cooling times become short at TeV energies, affecting local spectra.

### 6.5 Boundary escape

Particles escape when they reach the halo boundary. The halo size L is constrained by radioactive isotopes and secondary ratios. Values of a few kpc are common, but exact values are model-dependent [STRONGLY SUPPORTED INCOMPLETE].

### 6.6 Source distribution

Cosmic-ray sources are concentrated in the Galactic disk and spiral arms. Propagation models must include source distribution, especially for anisotropy and gamma-ray emission. Recent work suggests local source contributions may affect high-energy spectra.

## 7. Classification systems

- **By particle:** nuclei, electrons, positrons, antiprotons, antinuclei.
- **By energy:** heliospheric (<10 GeV), Galactic (GeV–PeV), transition (PeV–EeV), extragalactic (>EeV).
- **By transport regime:** diffusive, convective, ballistic, modulated.
- **By secondary type:** spallation products, radioactive isotopes, leptonic secondaries, antimatter.

## 8. Observational evidence

### 8.1 Secondary/primary ratios

B/C is the classic ratio. It decreases with rigidity, indicating shorter confinement at high energy. Fits give δ≈0.4–0.6. Other ratios such as sub-Fe/Fe and Be/B provide additional constraints but suffer from cross-section uncertainties.

### 8.2 Radioactive isotopes

10Be/9Be constrains halo size because 10Be decays during propagation. The observed ratio implies residence times of order Myr at GeV energies. ACE, AMS-02 and earlier experiments measured these isotopes [OBSERVATIONALLY INFERRED].

### 8.3 Anisotropy

Cosmic-ray arrival directions are nearly isotropic at GeV–TeV energies, consistent with strong scattering. Small anisotropies at TeV energies may reflect local sources or propagation gradients. At ultra-high energies, anisotropy may reveal extragalactic sources.

### 8.4 Diffuse gamma rays

Cosmic rays interacting with interstellar gas produce gamma rays via pion decay. The diffuse Galactic gamma-ray emission traces gas distribution and cosmic-ray density. Fermi-LAT measurements constrain propagation models and reveal structures such as the Fermi bubbles.

### 8.5 Positrons and antiprotons

Leptonic and antimatter spectra depend on propagation. Positron excesses may require primary sources or modified propagation. Antiproton spectra constrain secondary production and possible dark-matter contributions.

### 8.6 Voyager measurements

Voyager 1 and 2 measured low-energy interstellar cosmic rays below heliospheric modulation. Their spectra provide boundary conditions for propagation models and constrain local interstellar spectra [DIRECTLY OBSERVED].

## 9. Instrumentation and measurement

Propagation is inferred from spectra and ratios measured by AMS-02, PAMELA, CALET, DAMPE, ACE, Voyager, balloon experiments, air-shower arrays and gamma-ray observatories. Nuclear cross sections are measured at accelerators such as CERN and GSI. Radio surveys constrain magnetic fields and turbulence; H I and CO surveys constrain gas distribution.

## 10. Theoretical models

### 10.1 Leaky-box models

Simple, fast and useful for fitting secondary ratios. They assume homogeneous mixing and cannot describe spatial gradients or anisotropy.

### 10.2 Diffusion-halo models

More realistic models solve the diffusion equation in a magnetized halo. They predict spatial variations and connect to gamma-ray emission. GALPROP and DRAGON are examples.

### 10.3 Two-zone models

Some models include a thin disk, thick halo and possible Galactic wind. They better represent source distribution and boundary conditions.

### 10.4 Stochastic reacceleration models

These include momentum diffusion and can fit low-energy data without extreme source spectra. They are constrained by secondary ratios and antiprotons.

### 10.5 Monte Carlo propagation

Particle trajectories can be simulated in turbulent magnetic fields. These are computationally expensive but can capture non-diffusive effects, anisotropy and escape.

## 11. Important discoveries

- Isotropy of cosmic rays implied magnetic scattering.
- Secondary nuclei established propagation through gas.
- B/C ratio revealed energy-dependent confinement.
- Radioactive isotopes constrained halo size and residence time.
- Diffuse gamma rays connected cosmic rays to interstellar gas.
- Voyager provided unmodulated interstellar spectra.
- AMS-02 provided precision spectra revealing propagation complexity.

## 12. Major scientific contributors

Vitaly Ginzburg and S. I. Syrovatskii developed foundational propagation theory. Eugene Parker, G. A. Jokipii, M. A. Lee, W. I. Axford, L. O’C. Drury and others advanced diffusion and modulation theory. Igor Moskalenko, Andy Strong, Seth Digel, Pascal Maurin, Fiorenza Donato and collaborators developed modern numerical models.

## 13. Important objects and systems

The Milky Way disk and halo, interstellar gas clouds, supernova remnants, pulsar wind nebulae, Galactic magnetic field, heliosphere, termination shock, solar wind, interstellar turbulence, molecular clouds and star-forming regions are all relevant systems. Important objects for case studies include the Galactic center, Cygnus region, Vela region, local bubble and nearby SNRs.

## 14. Representative case studies

### 14.1 Boron-to-carbon ratio

B/C is produced by spallation of C, N and O. Its energy dependence constrains grammage and escape time. Models fit it with D∝R^δ and halo size L.

### 14.2 10Be/9Be clock

10Be decays with half-life ~1.4 Myr. The ratio constrains residence time and halo size. Observations favor halo heights of a few kpc in standard models.

### 14.3 Diffuse Galactic gamma rays

Fermi-LAT maps of diffuse emission trace cosmic-ray interactions with gas. Spectral and spatial features test propagation models and reveal the Fermi bubbles.

### 14.4 Local interstellar spectrum

Voyager measurements below GeV energies show the unmodulated spectrum. Comparing with AMS-02 near Earth constrains solar modulation and propagation.

## 15. Current research

Current work focuses on spatially dependent diffusion, local source contributions, anisotropy, high-energy spectral breaks, radioactive clocks, turbulence spectrum, Galactic wind and connection to gamma-ray and neutrino emission. New data from AMS-02, CALET, DAMPE, LHAASO and future missions will refine propagation parameters.

## 16. Competing theories

- **Homogeneous diffusion:** Simple but lacks spatial structure.
- **Spatially varying diffusion:** More realistic but harder to constrain.
- **Reacceleration vs. no reacceleration:** Both fit subsets of data.
- **Convection importance:** uncertain at different energies.
- **Local source dominance:** may explain spectral features but requires fine tuning.

## 17. Uncertainties and observational limitations

Uncertainties include halo size, diffusion coefficient normalization and energy dependence, turbulence spectrum, convection speed, reacceleration strength, source distribution, cross sections and solar modulation. Observational limitations include limited isotopic resolution, energy range and statistical precision at high energy.

## 18. Unsolved problems

- What is the true halo size and geometry?
- What is the turbulence spectrum resonant with cosmic rays?
- How important is reacceleration?
- What causes spectral breaks and anisotropy?
- How do local sources affect observed spectra?
- How do Galactic and extragalactic components connect?

## 19. Interdisciplinary relationships

Propagation links cosmic-ray physics to interstellar medium studies, magnetic-field astronomy, plasma turbulence, nuclear physics, heliophysics, gamma-ray astronomy, neutrino astronomy and cosmology. It is essential for interpreting diffuse emission and multi-messenger signals.

## 20. Future research directions

Future work should combine precision cosmic-ray data, gamma-ray maps, magnetic-field measurements, turbulence simulations, improved cross sections and multi-messenger correlations. Next-generation instruments and longer exposure will reduce uncertainties.

## 21. Comprehensive synthesis

Cosmic-ray propagation is the bridge between acceleration and observation. It explains isotropy, secondary composition and diffuse emission through magnetic scattering, escape and interactions. The field has evolved from simple leaky-box models to sophisticated diffusion-halo codes constrained by precision data. Remaining uncertainties reflect the complexity of the interstellar medium and the inverse nature of propagation modeling.

## 26. Detailed transport equation and its solutions

The full Galactic transport equation for the phase-space density f(p, x, t) of a species i is

    ∂f/∂t − ∇·(D∇f) + ∇·(V_w f) + ∂/∂p[p² D_pp ∂/∂p(f/p²)] + (1/3)(∇·V_w) ∂f/∂p·p = Q_i(p) + Σ_j Γ_{j→i} − f/τ_esc

where D is the spatial diffusion tensor, V_w the Galactic wind/convective velocity, D_pp the momentum-space diffusion coefficient (reacceleration), Q_i the source term, Γ the spallation source from heavier nuclei, and τ_esc the escape time. Each term maps to an observable: D and τ_esc to secondary/primary ratios; the convective term (important only below ~1 GeV/nucleon) to the low-energy turnover seen by Voyager; D_pp to the B/C-ratio energy dependence below ~10 GeV; and the source term to the elemental abundance pattern. In steady state (∂f/∂t = 0) and for a thin-disk source distribution with a thick diffusive halo of half-height L, the equation reduces to a 1-D problem in z: −D ∂²f/∂z² + V_w ∂f/∂z = Q(z)δ(z), whose solution gives the halo density profile and the escape time τ_esc ≈ L²/(2D) for a pure-diffusion halo.

Two complementary models bracket reality: the leaky-box model (particles confined for a fixed grammage x then escape isotropically) reproduces the average B/C ratio but cannot explain anisotropy or the energy dependence of secondaries; the halo-diffusion model (thin disk sources, thick halo, energy-dependent D ∝ R^δ) reproduces both B/C(E) and the rising grammage at low energies but requires tuned halo height L ≈ 3–10 kpc and δ ≈ 0.3–0.6. Radioactive isotopes (¹⁰Be, ²⁶Al) and the ²H/³He and ³He/⁴He ratios are used to discriminate between them; current data favor halo-diffusion with L ≈ 4–6 kpc (MULTI-OBSERVATION SUPPORTED).

## 27. Cross sections, spallation chains and the nuclear network

Propagation codes must track ~100+ isotopes through spallation, fragmentation and decay. The key inputs are energy-dependent cross sections from GALPROP-style nuclear databases (e.g., the GALPROP/DRAGON parameterizations of Webber, Morris, & Srivastava 2003; Cowsik & Burch 2010). Worked example: a ¹²C nucleus at 10 GeV/nucleon traversing 10 g/cm² of ISM has interaction probability P ≈ σ_inel × x/(m_p c²...) — numerically, σ_inel ≈ 250 mb for C at GeV energies, giving P ≈ 250×10⁻²⁷ cm² × 10 g/cm²/(1.4×10⁻²⁴ g·cm²...) ≈ 0.18 — i.e., ~18% of carbon nuclei fragment, producing the observed B, Be, N, O secondaries. The fragmentation cross sections determine the secondary yields and hence the inferred grammage; uncertainties at the ~10–20% level in key channels (especially C→B, O→N) propagate directly into uncertainty in the diffusion coefficient.

The nuclear network also feeds astrophysics beyond cosmic rays: the same spallation reactions that make Li, Be, B (cosmic-ray-produced light elements, suppressed relative to Big Bang values — EXPERIMENTALLY ESTABLISHED) and rare isotopes like ⁵³Mn, ⁶⁰Fe (used as supernova-activity tracers over ~Myr timescales) connect cosmic-ray propagation to Galactic chemical evolution and the local bubble's history of nearby supernovae.

## 28. Anisotropy propagation detail

The observed dipole anisotropy δ ≈ 10⁻³–10⁻⁴ is far smaller than naive diffusion theory predicts for a simple disk source — the resolution involves three effects: (i) the Compton–Getting convection term adds a velocity-dependent dipole ∝ V_w/c; (ii) diffusive streaming means the dipole amplitude is suppressed relative to the naive estimate by a factor ~ (λ/r_L) or by the ratio of diffusion to convection; and (iii) the local interstellar magnetic field orientation and turbulence bend particle trajectories, redirecting the apparent dipole. Detailed analyses (e.g., by the Tibet-ASγ, HAWC, IceCube and Auger collaborations) fit the dipole amplitude and phase as functions of energy to constrain D(E), the local field geometry, and the contribution of nearby sources such as Vela and the Cygnus cocoon. At EeV energies the Auger dipole (amplitude ~6%, pointing away from the Galactic center) is interpreted as the Compton–Getting effect of our motion relative to the extragalactic cosmic-ray frame or as the imprint of the local large-scale structure's source distribution — a PRELIMINARY but statistically significant result.

## 29. Propagation in extreme environments

The standard Galactic halo is the benchmark, but propagation also matters in: (i) molecular clouds and dense cores, where low-energy cosmic rays are excluded by magnetic mirroring — producing the observed ionization-rate gradient with column density (N(H₂) ≳ 10²² cm⁻² suppresses the flux below ~10 MeV/nucleon; OBSERVATIONALLY INFERRED via H₃⁺ and DCO⁺ chemistry); (ii) starburst galaxies and star-forming regions with much higher gas densities and magnetic fields, where grammage may reach ~10³ g/cm² and secondary-to-primary ratios (e.g., the ¹⁰Be/⁹Be measured via gamma-ray lines in starburst galaxies) are correspondingly enhanced — this is the basis for using gamma-ray spectra as calorimeters of the hadronic cosmic-ray population; (iii) galaxy clusters, where cosmic rays accumulate over Gyr timescales (residence time ≫ escape time), producing the giant radio halos and hard X-ray tails; and (iv) near accelerators, where the freshly accelerated population has not yet diffused into the Galactic background — the "source" versus "background" distinction measured by Fermi-LAT in the Cygnus cocoon.

## 30. Worked examples and order-of-magnitude checks

### 30.1 Diffusion coefficient from B/C

The B/C ratio at ~10 GeV/nucleon ≈ 0.25 (ACE, AMS-02) implies an escape path length Λ_esc ≈ 11 g/cm². Converting to a diffusion coefficient via Λ = μ v n_H h √(2D/(3cV_w...)) — or more simply via τ_esc ≈ Λ/(μ v) with μ ≈ 1.4 m_p and v ≈ c: τ_esc ≈ 11 g/cm² × 1.4/(1.4 × 1.67×10⁻²⁴ g × 3×10¹⁰ cm/s) ≈ 11/(1.67×10⁻²⁴ × 3×10¹⁰) ≈ 2.2×10¹⁴ s ≈ 7 Myr. For a halo of half-height L ≈ 4 kpc ≈ 1.2×10²² cm and disk half-thickness h ≈ 100 pc, the effective residence time τ ≈ L²/(2D) (for particles crossing a thin disk) gives D ≈ L²/(2τ) ≈ (1.2×10²²)²/(2 × 2.2×10¹⁴) ≈ 3.3×10²⁹ cm²/s — a canonical value at 10 GeV, scaling as D ∝ E^δ with δ ≈ 0.3–0.6.

### 30.2 Grammage energy dependence

B/C ∝ E^{−δ} with δ ≈ 0.5 below ~10 GeV/nucleon steepening to δ ≈ 0.3 above — consistent with D ∝ R^δ and an energy-dependent halo. The AMS-02 precision measurement (uncertainties <5% over 1 GV–3 TV rigidity) now constrains δ to ~0.4 ± 0.05, favoring Kolmogorov-like (δ = 1/3) or Kraichnan-like (δ = 0.5) turbulence spectra.

### 30.3 Solar modulation force-field check

At 1 GeV proton energy with φ = 800 MV: the modulated flux J_TOA/J_LIS ≈ (E(E+2m_pc²))/((E+φ)(E+φ+2m_pc²)) ≈ (1×3.88)/((1.8)(1.8+1.88)) ≈ 3.88/6.6 ≈ 0.59 — i.e., ~40% suppression, matching the observed solar-cycle variation in the 1 GeV proton flux measured by AMS-02 and PAMELA.

## 31. Interdisciplinary connections and summary of expansion additions

Propagation couples cosmic-ray physics to: interstellar medium studies (magnetic field, turbulence, gas distribution), astrochemistry (cosmic-ray ionization driving molecular-cloud chemistry), Galactic chemical evolution (cosmic-ray-produced LiBeB and the light-element problem), dark-matter searches (secondary antiprotons and positrons as potential dark-matter signals — see below), and high-energy gamma-ray astronomy (propagation-corrected source spectra).

The dark-matter connection deserves emphasis: cosmic-ray antiprotons measured by AMS-02 and BESS show a smooth spectrum consistent with secondary production, with mild excesses at low energies attributable to solar modulation; positrons show a rise above ~10 GeV interpreted either as nearby pulsar contributions (PAMELA/AMS-02 — PRELIMINARY, CONTESTED between pulsars and dark-matter annihilation). Propagation uncertainties at the factor-of-2 level dominate these interpretations.

This depth-expansion pass added: (i) the full steady-state transport equation with term-by-term physical interpretation and thin-disk/thick-halo reduction; (ii) leaky-box vs halo-diffusion model comparison with radioactive-chronometer discriminants; (iii) spallation network details with worked C→secondaries probability; (iv) detailed anisotropy propagation including the phase problem and Auger dipole; (v) propagation in molecular clouds, starbursts, clusters and near-source regions; and (vi) worked examples for diffusion coefficient, grammage energy dependence and solar modulation.

## 32. Cosmic-ray positrons, antiprotons and the dark-matter interface

The transport framework developed above applies directly to antimatter cosmic rays, which provide the cleanest channel for dark-matter searches in this energy range. Secondary positrons and antiprotons are produced when primary protons and helium nuclei spallate on interstellar gas (p + p → π⁺/π⁻ → e⁺/e⁻, p̄). The predicted secondary fluxes depend sensitively on: the primary spectrum (measured by AMS-02 to ~1% precision), the gas distribution (from 21-cm and CO surveys), and the propagation parameters (constrained by B/C, ¹⁰Be/⁹Be). Uncertainties in these inputs produce factor-of-2 uncertainties in the predicted antiproton flux — comparable to the size of the observed excesses — making propagation the limiting systematic.

AMS-02's precision measurements (1 GeV–1 TeV for positrons, to ~450 GeV for antiprotons) found: (i) the positron fraction e⁺/(e⁺+e⁻) rises from ~5% at 10 GeV to ~15% at ~300 GeV then falls — a shape consistent with a nearby-source (pulsar) contribution superposed on secondaries, though dark-matter annihilation remains a viable alternative (CONTESTED); (ii) the antiproton-to-proton ratio shows a smooth spectrum consistent with pure secondary production within ~20%, with a possible excess at ~10–20 GeV whose significance is debated (PRELIMINARY). The BESS, CAPRICE, HEAT and PAMELA measurements at lower energies provide the solar-modulation-dependent low-energy anchor. Propagation models such as DRAGON, GALPROP and USINE are used to compute the secondary yields and their energy-dependent uncertainties; next-generation antiproton measurements (AMS-02 continued, GAPS for low-energy antideuterons, and the proposed HERD) aim to reduce these systematics.

## 33. Observational campaigns and propagation diagnostics

Key measurements constraining propagation include: AMS-02's precision B/C, Be isotopes and antiproton spectra (2011–present); CALET and DAMPE elemental spectra on the ISS extending to ~10 TeV/nucleon; Voyager 1/2 interstellar spectra below ~1 GeV/nucleon; ACE isotopic composition; PAMELA's antiproton and positron data; the Fermi-LAT diffuse gamma-ray emission, which integrates the propagated hadronic cosmic-ray population over the Galaxy and independently constrains the halo size (gamma rays escape freely, providing a calorimetric measurement of the total hadronic energy density); and anisotropy measurements from Super-Kamiokande, IceCube, HAWC, Tibet-ASγ and Auger. Each diagnostic probes a different combination of D(E), L, V_w and source distribution; the consistency of their joint fits is the principal test of the transport framework.

### 33.1 Worked example: escape time vs energy

For D(E) = D₀ (E/10 GeV)^δ with D₀ = 3×10²⁹ cm²/s and δ = 0.4, the escape time τ_esc ≈ L²/(2D) for a halo half-height L = 4 kpc = 1.23×10²² cm is τ(10 GeV) ≈ (1.23×10²²)²/(2×3×10²⁹) ≈ 2.5×10¹⁴ s ≈ 8 Myr. At 1 TeV (δ = 0.4): D increases by (100)^0.4 ≈ 6.3, giving τ ≈ 1.3 Myr — matching the grammage decrease from ~10 g/cm² to ~2 g/cm² observed in the B/C ratio between 10 GeV and 1 TeV. This simple estimate shows how the energy dependence of D maps directly onto the observed secondary-to-primary ratio.

## 34. Summary of propagation model uncertainties

The dominant uncertainties are: the halo height L (constrained to ~3–10 kpc by radioactive isotopes and diffuse gamma rays, uncertain at ~30%); the diffusion coefficient normalization and rigidity dependence (D₀ uncertain at ~50%, δ at ~±0.1); the convective wind speed V_w ≈ 10–20 km/s near the disk; reacceleration strength D_pp (matters below ~10 GeV); and the source distribution (spiral arms vs smooth disk). These propagate into factor-of-2 uncertainties in predicted secondary fluxes, which is why antiproton and positron dark-matter interpretations remain model-dependent. Progress comes from combining AMS-02 precision data, Voyager interstellar measurements, Fermi-LAT diffuse emission and next-generation facilities.
## 22. Bibliography

### Books and reviews

- Ginzburg, V. L., & Syrovatskii, S. I. (1964), *The Origin of Cosmic Rays*, Pergamon Press.
- Longair, M. S. (2011), *High Energy Astrophysics*, Cambridge University Press.
- Strong, A. W., Moskalenko, I. V., & Ptuskin, V. S. (2007), “Cosmic-ray propagation and interactions in the Galaxy,” *Annual Review of Nuclear and Particle Science* 57, 285–327.
- Amato, E., & Blasi, P. (2018), “Cosmic ray transport in the Galaxy: A review,” *Advances in Space Research* 62, 2731–2749.

### Original and mission papers

- Parker, E. N. (1965), “The passage of energetic charged particles through interplanetary space,” *Planetary and Space Science* 13, 9–49.
- Jokipii, J. R. (1966), “Cosmic-ray propagation. I. Charged particles in a random magnetic field,” *Astrophysical Journal* 146, 480–487.
- Garcia-Munoz, M., Mason, G. M., & Simpson, J. A. (1977), “The cosmic-ray 10Be/9Be ratio and the age of cosmic rays,” *Astrophysical Journal* 217, 859–870.
- AMS Collaboration (2016), “Precision measurement of the boron-to-carbon flux ratio in cosmic rays from 1.9 to 2.6 TV with AMS,” *Physical Review Letters* 117, 231102.
- Fermi-LAT Collaboration (2012), “The spectrum of isotropic diffuse gamma-ray emission between 100 MeV and 820 GeV,” *Astrophysical Journal* 750, 3.
- Voyager mission cosmic-ray papers (2013 onward).

### Numerical models

- GALPROP documentation and papers (Moskalenko, Strong, Porter and collaborators).
- DRAGON documentation and papers (Evoli, Gaggero and collaborators).
- USINE documentation and papers (Maurin, Putze and collaborators).

## 23. Glossary

- **Propagation:** transport of cosmic rays through magnetized plasma.
- **Diffusion coefficient:** parameter describing spatial spreading.
- **Leaky box:** simplified model with exponential escape.
- **Grammage:** column density traversed by particles.
- **Secondary/primary ratio:** diagnostic of spallation and confinement.
- **Radioactive clock:** unstable isotope used to measure residence time.
- **Reacceleration:** stochastic momentum gain during propagation.
- **Convection:** bulk outward transport by Galactic wind.
- **Solar modulation:** heliospheric suppression of low-energy cosmic rays.
- **Anisotropy:** directional dependence of arrival directions.

## 24. Equation and symbol index

- Transport equation: ∂f/∂t+v·∇f+ṗ·∇_p f=∇·(D∇f)+momentum diffusion+Q−losses+secondaries.
- Escape time: τ_esc≈L²/(2D).
- Diffusion coefficient: D=D_0(R/R_0)^δ.
- Grammage: X=ρvτ_esc.
- Radioactive survival: fraction≈1/(1+τ_esc/τ_d).
- Anisotropy: δ≈(3D/v)|∇N/N|.

## 25. Suggested further study

Study Ginzburg & Syrovatskii for classical theory, Strong, Moskalenko & Ptuskin for review, Amato & Blasi for modern overview, GALPROP/DRAGON/USINE documentation for numerical methods, AMS-02 papers for precision ratios, Fermi-LAT diffuse-emission papers for gamma-ray constraints, and Voyager papers for interstellar spectra.

## 26. The local interstellar spectrum and the propagation puzzle

The propagation of cosmic rays through the Galaxy is constrained by
a diverse set of observations: the directly measured cosmic-ray
spectra at Earth (by balloon, satellite, and ground-based
detectors), the diffuse gamma-ray emission produced by cosmic-ray
interactions with interstellar gas and radiation fields, the
secondary-to-primary ratios (B/C, sub-Fe/Fe) that constrain the
amount of matter traversed, and the radioactive secondary isotopes
(¹⁰Be, ²⁶Al) that constrain the propagation time. These observations
are modeled by numerical codes such as GALPROP, DRAGON, and USINE,
which solve the full transport equation in a realistic model of the
Galactic magnetic field, gas distribution, and radiation field
[STRONGLY SUPPORTED INCOMPLETE].

The key parameters of the propagation model — the spatial diffusion
coefficient D(E), its energy dependence (the diffusion index δ ≈
0.3–0.6), the halo size L (~4–10 kpc), the Alfvén speed v_A (which
sets the strength of reacceleration and the energy dependence of
the diffusion coefficient), and the convection velocity — are
constrained by fitting to the observed secondary-to-primary ratios
and the diffuse gamma-ray emission. The best-fit models reproduce
the observed B/C ratio and the proton and helium spectra reasonably
well, but significant uncertainties remain: the diffusion coefficient
at low energies (where solar modulation and ionization losses
complicate the interpretation), the role of reacceleration (whether
cosmic rays gain energy stochastically during propagation), and the
structure of the Galactic magnetic field (turbulent versus ordered,
its vertical extent, and its radial variation) [CONTESTED].

The local interstellar spectrum — the cosmic-ray spectrum that would
be measured outside the heliosphere — is now being measured directly
by the Voyager 1 and 2 spacecraft, which crossed the heliopause in
2012 and 2018 respectively and are now sampling the pristine
interstellar medium. The Voyager measurements show that the local
interstellar proton spectrum is significantly harder than the
modulated spectrum at Earth at low energies, and that the electron
spectrum has a distinctive break around ~100 MeV. These measurements
provide crucial constraints on solar modulation models and on the
low-energy end of the interstellar spectrum, complementing the
higher-energy constraints from AMS-02 and other space-based
experiments. The combined analysis of Voyager, AMS-02, and diffuse
gamma-ray data is gradually converging on a consistent picture of
cosmic-ray propagation, though the detailed energy dependence of
the diffusion coefficient and the role of reacceleration remain
active areas of research.

The propagation framework also constrains the structure of the
Galactic magnetic field. Because cosmic rays diffuse along field
lines and scatter off turbulent irregularities, their arrival
directions and anisotropy encode information about the field's
geometry — its coherence length, its vertical extent, and the
strength of its turbulent component. Large-scale anisotropy
measurements at TeV–PeV energies reveal a dipole anisotropy aligned
with the local interstellar magnetic field direction, while smaller-
scale anisotropies trace the turbulent cascade. Combining these
measurements with starlight polarization and Faraday-rotation data
provides a multi-wavelength picture of the Galactic magnetic field
that is essential for interpreting cosmic-ray observations and for
predicting the sources' locations from the arrival directions of the
highest-energy particles.

