---
domain_id: AA-13-212
title: Stellar Nuclear Reactions
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-stellar
evidence_labels: [EXPERIMENTALLY ESTABLISHED, DIRECTLY OBSERVED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/13_STELLAR_ASTROPHYSICS/stellar_nuclear_reactions.md
document_type: document
last_reviewed: 2026-11-24
---

# Stellar Nuclear Reactions

## Abstract

Stellar nuclear reactions are the thermonuclear processes that power
stars and synthesize the elements. This treatise covers the physics of
nuclear reactions in stellar interiors: the Coulomb barrier and
quantum tunneling, reaction rates and their temperature dependence,
screening corrections, the major reaction chains (pp-chain, CNO cycle,
triple-alpha, and advanced burning stages), weak interactions
(neutrinos, beta decay), and the experimental and theoretical
foundation (laboratory cross sections, LUNA, theory). It also covers
nucleosynthesis — the origin of the elements — and the observational
evidence (solar neutrinos, meteoritic abundances, spectroscopy).
Nuclear reactions are the energy source that makes stars shine and the
origin of all elements heavier than lithium.

**Keywords:** nuclear fusion, pp-chain, CNO cycle, triple-alpha,
Coulomb barrier, quantum tunneling, reaction rates, nucleosynthesis,
neutrinos, solar neutrino problem, stellar burning stages

## 1. Definition and Scope

Stellar nuclear reactions are the fusion and weak-interaction processes
occurring in stellar interiors that convert light nuclei into heavier
ones, releasing energy and synthesizing elements. They range from
hydrogen burning (pp-chain, CNO) through helium burning (triple-alpha),
carbon/oxygen/neon burning, silicon burning, to the r-process and
s-process for heavy elements. This treatise covers the physics
(tunneling, cross sections, rates), the major reaction chains, the
weak interactions that produce neutrinos, and the observational
evidence. It does not cover explosive nucleosynthesis in detail
(see 25_TRANSIENT_ASTRONOMY and 38_ELEMENTAL_AND_ISOTOPIC_ORIGINS).

## 2. Historical Origins

- **1920** — Eddington proposed nuclear energy as the stellar power
  source.
- **1928–1929** — Gamow developed the quantum tunneling theory of
  nuclear reactions; Atkinson & Houtermans (1929) applied it to
  stellar fusion.
- **1938–1939** — Bethe identified the pp-chain and CNO cycle as the
  solar energy source.
- **1940s–1950s** — Hoyle predicted the triple-alpha process and the
  Hoyle resonance in ¹²C; B²FH (1957) established nucleosynthesis theory.
- **1960s–present** — Laboratory measurements of cross sections
  (NACRE, STARLIB); solar neutrino detection (Davis 1968 onward);
  LUNA underground measurements; theory of advanced burning.

## 3. Development of Understanding

The field developed through:

- **Quantum mechanics** — Gamow tunneling explained how fusion occurs
  at stellar temperatures (~10⁷–10⁹ K) far below the classical barrier.
- **Nuclear physics** — cross-section measurements and theory
  (resonances, S-factors) determined reaction rates.
- **Stellar models** — Bethe's chains explained the Sun's luminosity;
  later stages explained red giants, supernovae, and element origins.
- **Neutrino astronomy** — solar neutrino fluxes tested the theory
  directly.
- **Meteoritic and spectroscopic abundances** — confirmed nucleosynthetic
  predictions.

## 4. Fundamental Physical Principles

- **Coulomb barrier** — positively charged nuclei repel via Coulomb
  force; classical fusion requires T ~ 10¹⁰ K. [THEORETICALLY DERIVED]
- **Quantum tunneling** — nuclei penetrate the barrier with probability
  exp(−2πη), where η = Z₁Z₂e²/(ℏv) is the Sommerfeld parameter.
- **Maxwell–Boltzmann distribution** — only the high-energy tail of
  thermal nuclei can fuse; the rate is exponentially sensitive to T.
- **Screening** — electrons in the plasma screen nuclear charges,
  enhancing rates by a factor ~exp(U_e/kT).
- **Weak interactions** — beta decay and electron capture produce
  neutrinos and change isotopes.
- **Conservation laws** — baryon number, charge, energy, and angular
  momentum constrain reactions.

## 5. Mathematical Foundations

### 5.1 Coulomb Barrier and Tunneling

The classical Coulomb barrier for two nuclei with charges Z₁e, Z₂e:

$$E_C = \frac{Z_1 Z_2 e^2}{4\pi\epsilon_0 r}$$

At nuclear contact r ~ 1–10 fm, E_C ~ 1–10 MeV — far above thermal
energies kT ~ 1 keV at 10⁷ K. Fusion proceeds by quantum tunneling.

The tunneling probability through the Coulomb barrier is approximately:

$$P \approx \exp\left(-2\pi\eta\right), \quad
\eta = \frac{Z_1 Z_2 e^2}{4\pi\epsilon_0 \hbar v}$$

where v is the relative velocity. This is the Gamow factor.

### 5.2 Reaction Rate

The reaction rate per pair of nuclei is:

$$\langle\sigma v\rangle = \left(\frac{8}{\pi\mu}\right)^{1/2}
\frac{1}{(kT)^{3/2}}\int_0^\infty S(E)\exp\left(-\frac{E}{kT}
- \frac{b}{E^{1/2}}\right)dE$$

where μ is the reduced mass, S(E) is the astrophysical S-factor
(σ(E) = S(E)/E · exp(−2πη)), and b = 2πη√E = 2πZ₁Z₂e²/(ℏv)√(μ/2E)...
more precisely b = (2μ)^{1/2}πZ₁Z₂e²/(ℏ(2E)^{1/2})... The integral is
dominated by the Gamow peak at E_0 = (bkT/2)^{2/3}.

**Dimensional check:** ⟨σv⟩ has units m³/s (volume per time per pair);
σ is m², v is m/s. ✓

### 5.3 Temperature Dependence

For non-resonant reactions, the rate scales as:

$$\varepsilon \propto T^{\nu} \quad \text{with} \quad
\nu \approx \frac{\tau}{3} - \frac{2}{3}$$

where τ = 3E_0/kT is the Gamow peak parameter. For pp-chain, ν ~ 4;
for CNO, ν ~ 15–20; for triple-alpha, ν ~ 30–40. This extreme
temperature sensitivity makes advanced burning stages explosive and
thermostatic.

### 5.4 Screening Correction

In a plasma, surrounding electrons screen nuclear charges, enhancing
the tunneling probability. The Salpeter screening factor is:

$$f = \exp\left(\frac{U_e}{kT}\right), \quad
U_e \approx \frac{Z_1 Z_2 e^2}{4\pi\epsilon_0 r_D}$$

where r_D is the Debye radius. Screening enhances rates by factors of
~1.1–2 in stellar cores — important for precision solar models.

### 5.5 Nuclear Energy Release

For a reaction Q = Δmc²:

$$Q = (\sum m_{\text{reactants}} - \sum m_{\text{products}})c^2$$

For 4p → ⁴He: Q ≈ 26.7 MeV (including annihilation of 2 positrons and
the kinetic energy carried by neutrinos ~0.6 MeV which escapes).

**Worked example — solar luminosity:** The Sun burns ~6 × 10⁸ kg/s of
hydrogen (L☉/26.7 MeV ≈ 3.8e26/4.3e-12 ≈ 9e37 reactions/s × 4m_p ≈
6e8 kg/s). Over 10 Gyr, this consumes ~6e8 × 3e17 s ≈ 1.9e26 kg ≈
10% of the Sun's mass — consistent with the hydrogen reservoir.

## 6. Physical Mechanisms — The Major Reaction Chains

### 6.1 The Proton–Proton Chain (pp-chain)

Dominates in stars with T_c ≲ 1.8 × 10⁷ K (M ≲ 1.3 M☉, including the
Sun). Three branches:

**pp-I (dominant in Sun, ~85%):**
1. p + p → d + e⁺ + ν_e (Q = 1.44 MeV; slow, rate-limiting)
2. d + p → ³He + γ (Q = 5.49 MeV)
3. ³He + ³He → ⁴He + 2p (Q = 12.86 MeV)
Net: 4p → ⁴He + 2e⁺ + 2ν_e + ~26.2 MeV (26.7 minus neutrino energy)

**pp-II (~15% in Sun):**
³He + ⁴He → ⁷Be + γ; ⁷Be + e⁻ → ⁷Li + ν_e (electron capture, 90%);
⁷Li + p → 2⁴He

**pp-III (~0.02% in Sun):**
⁷Be + p → ⁸B + γ; ⁸B → ⁸Be* + e⁺ + ν_e; ⁸Be* → 2⁴He

The pp-chain is slow because the initial p+p step is a weak interaction.
It produces the low-energy solar neutrinos detected by radiochemical
and water-Cherenkov detectors. [DIRECTLY OBSERVED]

### 6.2 The CNO Cycle

Dominates in stars with T_c ≳ 1.8 × 10⁷ K (M ≳ 1.3 M☉). CNO-I cycle:

¹²C(p,γ)¹³N(β⁺ν)¹³C(p,γ)¹⁴N(p,γ)¹⁵O(β⁺ν)¹⁵N(p,α)¹²C

Net: 4p → ⁴He + 2e⁺ + 2ν_e + ~25.0 MeV. The bottleneck is
¹⁴N(p,γ)¹⁵O, so ¹⁴N accumulates — explaining the high N abundance in
CNO-processed material. [THEORETICALLY DERIVED; OBSERVATIONALLY INFERRED] CNO-II, CNO-III cycles operate at higher T.

The CNO cycle requires pre-existing C, N, O ("metals"); Population III
stars (Z = 0) can only use pp-chain. CNO is ~10⁴× faster than pp at
T ~ 2 × 10⁷ K but much more temperature-sensitive.

### 6.3 Triple-Alpha Process

Helium burning requires the triple-alpha reaction (³α → ¹²C) because
two-body ⁴He+⁴He is endothermic (⁸Be is unstable). The process:

1. ⁴He + ⁴He ⇌ ⁸Be (very short-lived, ~10⁻¹⁶ s)
2. ⁸Be + ⁴He → ¹²C* + γ (resonant, via the Hoyle state)
3. ¹²C* → ¹²C + γ (or ¹²C + e⁺e⁻)

The Hoyle state (7.654 MeV in ¹²C) is a resonance that makes the
reaction rate high enough. [EXPERIMENTALLY ESTABLISHED]
Q ≈ 7.27 MeV per ¹²C formed.

Subsequent reactions:
- α-capture on ¹²C → ¹⁶O (Q ~ 7.16 MeV)
- α-capture on ¹⁶O → ²⁰Ne, etc. — producing elements up to ~⁵⁶Ni
- ¹²C(α,γ)¹⁶O competes with triple-alpha; the ¹²C/¹⁶O ratio depends on
  temperature and reaction rates — crucial for stellar yields.

Triple-alpha dominates in red giants, horizontal branch stars, and
asymptotic giant branch (AGB) stars.

### 6.4 Advanced Burning Stages

For massive stars, successive burning stages occur:

- **Carbon burning** — ¹²C + ¹²C → ²⁰Ne + ⁴He or ²³Na + p or ²³Mg + n
  (T ~ 5–10 × 10⁸ K, ~10³ yr)
- **Neon burning** — ²⁰Ne(γ,α)¹⁶O, ¹⁶O(α,γ)²⁰Ne photodisintegration
  and captures (T ~ 1.2–1.5 × 10⁹ K)
- **Oxygen burning** — ¹⁶O + ¹⁶O → ²⁸Si + ⁴He or ³¹P + p or ³¹S + n
  (T ~ 1.5–2.3 × 10⁹ K, ~1 yr)
- **Silicon burning** — photodisintegration and rearrangement to Fe-peak
  elements (T ~ 3–4 × 10⁹ K, ~days)
- **Iron peak** — ⁵⁶Ni → ⁵⁶Co → ⁵⁶Fe; beyond Fe, fusion is endothermic
  and the star collapses. [THEORETICALLY DERIVED]

### 6.5 Neutron Capture Processes

- **s-process** (slow neutron capture) — in AGB stars; produces
  elements up to ~Bi (Z ~ 83); timescale ~years between captures;
  produces ~half of heavy elements beyond Fe. [MULTI-OBSERVATION SUPPORTED]
- **r-process** (rapid neutron capture) — in supernovae/neutron-star
  mergers; produces elements up to U and beyond; timescale ~seconds;
  produces the other half of heavy elements.
- **p-process** — proton capture or photodisintegration produces
  proton-rich isotopes.

### 6.6 Weak Interactions

- **Beta decay** — converts neutrons to protons or vice versa; produces
  neutrinos/antineutrinos.
- **Electron capture** — in dense cores, electrons are captured by
  nuclei (e.g., ⁷Be + e⁻ → ⁷Li + ν_e); important in late burning stages.
- **Neutrino losses** — neutrinos escape freely, carrying away energy;
  important for cooling and for detecting burning stages.
  [DIRECTLY OBSERVED]

## 7. Classification Systems

### 7.1 By Burning Stage

- **Hydrogen burning** — pp-chain or CNO (main sequence).
- **Helium burning** — triple-alpha (red giant, horizontal branch).
- **Carbon/oxygen/neon burning** — massive stars (late stages).
- **Silicon burning** — massive stars (final stages before collapse).
- **Neutron capture** — s-process (AGB), r-process (supernovae/mergers).

### 7.2 By Reaction Type

- **Fusion** — light nuclei combine (pp, CNO, triple-alpha, advanced).
- **Photodisintegration** — (γ,n), (γ,p), (γ,α) at high T.
- **Electron capture** — in dense cores.
- **Beta decay** — isotopic transmutation.

### 7.3 By Astrophysical Site

- **Main sequence** — pp-chain/CNO.
- **Red giants/horizontal branch** — triple-alpha.
- **AGB stars** — triple-alpha + s-process.
- **Massive stars** — all burning stages.
- **Supernovae** — explosive burning, r-process.
- **Neutron-star mergers** — r-process.
- **Big Bang nucleosynthesis** — H, He, Li, Be (see 20_COSMOLOGY).

## 8. Observational Evidence

- **Solar neutrinos** — SNO, Super-Kamiokande, Borexino detect pp-chain
  and CNO neutrinos; confirm solar models and nuclear rates.
- **Spectroscopy** — surface abundances of CNO-processed material,
  s-process elements in AGB stars.
- **Meteoritic abundances** — presolar grains preserve isotopic
  signatures of AGB stars and supernovae.
- **Stellar populations** — chemical evolution of galaxies.
- **Supernova nucleosynthesis** — spectra of supernovae show freshly
  synthesized elements.
- **Neutron-star merger GW170817** — kilonova spectrum showed r-process
  elements (Sr, etc.). [DIRECTLY OBSERVED]

## 9. Experimental Methods and Instrumentation

- **Laboratory accelerators** — LUNA (Laboratory for Underground
  Nuclear Astrophysics, Gran Sasso), TRIUMF, CERN; measure cross
  sections at stellar energies.
- **Solar neutrino detectors** — SNO (heavy water), Super-Kamiokande
  (water Cherenkov), Borexino (scintillator), Homestake (chlorine).
- **Gamma-ray spectroscopy** — detect gamma rays from nuclear de-
  excitation in supernova remnants.
- **Meteorite analysis** — presolar grains, isotopic ratios.
- **Stellar spectroscopy** — high-resolution spectroscopy for
  abundances.

## 10. Theoretical Models

- **Reaction rate libraries** — NACRE, STARLIB, JINA REACLIB;
  compilations of experimental and theoretical rates.
- **Nuclear reaction networks** — hundreds of isotopes coupled;
  solved in stellar evolution codes.
- **S-factor theory** — extrapolates cross sections to stellar energies.
- **Screening theory** — Salpeter, Graboske, Ichimaru.
- **Explosive nucleosynthesis** — post-processing of hydrodynamic
  simulations.

## 11. Important Discoveries

- **pp-chain and CNO** — Bethe (1938–39).
- **Triple-alpha and Hoyle state** — Hoyle (1954); confirmed by
  laboratory measurements.
- **Solar neutrino problem** — Davis (1968) detected deficit; resolved
  by neutrino oscillations (SNO 2001–02).
- **Nucleosynthesis theory** — B²FH (1957).
- **s-process in AGB stars** — Clayton, Fowler, Hull (1961).
- **r-process site** — neutron-star mergers confirmed by GW170817
  (2017); supernovae also contribute.
- **CNO neutrinos** — Borexino (2020) first detection.
- **Presolar grains** — Nittler, Alexander, etc.

## 12. Major Scientific Contributors

Hans Bethe, George Gamow, Fred Hoyle, Margaret Burbidge, Geoffrey
Burbidge, William Fowler, Fred Hoyle, E. Margaret Burbidge, Geoffrey
Burbidge, William A. Fowler (B²FH); Claude P. Rolfs, Maurizio
Busso, Brad Meyer, Friedrich-Karl Thielemann, Michael Wiescher
(experimental); John Bahcall (solar models).

## 13. Important Objects and Systems

- **The Sun** — pp-chain benchmark; neutrino source.
- **Red giants** — triple-alpha site.
- **AGB stars** — s-process site; e.g., IRC+10216.
- **Supernovae** — explosive nucleosynthesis; e.g., SN 1987A.
- **Neutron-star mergers** — GW170817, AT2017gfo.
- **Meteoritic presolar grains** — stardust.
- **Population III stars** — hypothetical first stars.

## 14. Representative Case Studies

1. **The Sun** — pp-chain benchmark; SNO measured the ⁸B neutrino flux
   confirming oscillations; Borexino measured pp-chain neutrinos
   directly.
2. **SN 1987A** — nearest supernova in modern era; gamma-ray lines
   confirmed ⁵⁶Co → ⁵⁶Fe decay; neutrino burst detected.
3. **GW170817/AT2017gfo** — neutron-star merger kilonova; spectrum
   showed Sr and other r-process elements; confirmed r-process site.
4. **AGB star IRC+10216** — carbon star with strong s-process
   signatures; molecular lines reveal nucleosynthetic products.

## 15. Current Research

- LUNA measurements of key reactions at stellar energies.
- CNO neutrino detection and precision solar models.
- r-process site confirmation and yields.
- s-process in AGB stars and post-AGB stars.
- Explosive nucleosynthesis in supernovae.
- Nuclear physics for neutron-star mergers and supernovae.
- Population III nucleosynthesis predictions.
- Chemical evolution of galaxies.

## 16. Competing Theories

- **r-process site** — neutron-star mergers vs. rare supernovae
  (collapsars, magnetorotational supernovae); both may contribute.
  [CONTESTED]
- **Solar abundance problem** — revised solar metallicity creates
  tension with helioseismology.
- **Screening corrections** — different screening models affect
  predicted rates.
- **Triple-alpha rate** — affects carbon production and stellar
  yields.
- **CNO vs. pp in intermediate-mass stars** — transition mass is
  somewhat uncertain.

## 17. Uncertainties and Limitations

- Reaction rates at stellar energies are extrapolated from laboratory
  measurements; some carry large uncertainties. [STRONGLY SUPPORTED INCOMPLETE]
- Screening corrections are approximate.
- The r-process site(s) are not fully established.
- The exact yields of supernovae are uncertain.
- Neutrino oscillation parameters affect solar neutrino interpretation.
- Nuclear physics far from stability is uncertain.

## 18. Unsolved Problems

- What are the exact reaction rates for key processes at stellar
  energies?
- What is the relative contribution of different r-process sites?
- How do supernovae synthesize elements, and what are the yields?
- What is the nuclear physics of neutron-star mergers?
- How did the first stars (Population III) synthesize elements?
- What is the role of neutrinos in supernova explosions?
- How do the light elements (Li, Be, B) form?

## 19. Interdisciplinary Relationships

Connects to stellar structure (207), stellar evolution (216), compact
objects (15), supernovae (25), cosmology (Big Bang nucleosynthesis,
20), particle physics (neutrinos, weak interactions), nuclear physics
(laboratory), and galactic chemical evolution (18). Nuclear reactions
are the bridge between microscopic physics and macroscopic stellar
properties.

## 20. Future Research Directions

LUNA and next-generation underground facilities; CNO neutrino
precision measurements; r-process observations of neutron-star mergers;
improved supernova simulations with full nuclear networks; Population
III star predictions for JWST; links to exoplanet chemistry.

## 21. Comprehensive Synthesis

Stellar nuclear reactions are the energy source and element factory of
the universe. Quantum tunneling allows fusion at stellar temperatures;
the Coulomb barrier and Maxwell–Boltzmann distribution set the
temperature sensitivity. The pp-chain powers low-mass stars; CNO
powers massive stars; triple-alpha produces carbon in giants; advanced
burning produces elements up to Fe; neutron capture produces heavier
elements. Weak interactions produce neutrinos that escape and carry
information. Laboratory measurements, solar neutrinos, and meteoritic
grains confirm the theory. The field connects nuclear physics, stellar
astrophysics, and cosmology.

## 22. Bibliography

**Books**
- Clayton, D.D. (1983), *Principles of Stellar Evolution and
  Nucleosynthesis*, Univ. of Chicago Press.
- Rolfs, C.E. & Rodney, W.S. (1988), *Cauldrons in the Cosmos*, Univ.
  of Chicago Press.
- Iliadis, C. (2007), *Nuclear Physics of Stars*, Wiley.
- Arnould, M., Goriely, S., Takahashi, K. (2007), "The r-process of
  stellar nucleosynthesis: astrophysics and nuclear physics
  achievements and mysteries", Phys. Rep. 450, 97. [VERIFIED review]

**Review articles**
- Rolfs & Rodney (1988) — classic.
- Wiescher, M. et al. (2010), "The critical role of nuclear physics in
  stellar evolution", Annu. Rev. Nucl. Part. Sci. 60, 381.
- Longland, R. et al. (2010), "Charged-particle thermonuclear reaction
  rates: III. Nuclear physics input", Nucl. Phys. A 841, 1.
- Iliadis, C. (2015), "Nuclear physics of stars", Wiley.
- Käppeler, F. et al. (2011), "The s-process: nuclear physics,
  stellar models, and observations", Rev. Mod. Phys. 83, 157.
- Cowan, J.J., Sneden, C., Lawler, J.E., Aprahamian, A., Wiescher, M.
  (2021), "Origin of the heaviest elements: the rapid neutron-capture
  process", Rev. Mod. Phys. 93, 015002.

**Original papers**
- Bethe, H.A. (1939), "Energy production in stars", Phys. Rev. 55, 434.
- Gamow, G. (1928), "Zur Quantentheorie des Atomkernes", Z. Phys. 51,
  204.
- Hoyle, F. (1954), "On nuclear reactions occurring in very hot
  stars. I. The synthesis of elements from carbon to nickel", ApJS
  1, 121.
- Burbidge, E.M., Burbidge, G.R., Fowler, W.A., Hoyle, F. (1957),
  "Synthesis of the elements in stars", Rev. Mod. Phys. 29, 547.
- Bahcall, J.N. & Pinsonneault, M.H. (1995), "Solar models with
  helium and heavy-element diffusion", Rev. Mod. Phys. 67, 781.
- Aharmim, B. et al. (SNO, 2013), "Combined analysis of all three
  phases of solar neutrino data from the Sudbury Neutrino Observatory",
  Phys. Rev. C 88, 025501.
- Agostini, M. et al. (Borexino, 2020), "Experimental evidence of
  neutrinos produced in the CNO fusion cycle in the Sun", Nature 587,
  577.
- Abbott, B.P. et al. (LIGO/Virgo, 2017), "GW170817: observation of
  gravitational waves from a binary neutron star inspiral", Phys. Rev.
  Lett. 119, 161101.
- Drout, M.R. et al. (2017), "Light curves of the neutron star merger
  GW170817/SSS17a: comprehensive modeling of the kilonova", Science
  358, 1570.

**Catalogues/data**
- NACRE/STARLIB reaction rate libraries; JINA REACLIB; solar neutrino
  flux measurements; meteoritic databases (Lodders & Palme 2009).

## 23. Glossary

- **pp-chain**: proton–proton chain (low-mass H burning).
- **CNO cycle**: catalytic H burning via C/N/O.
- **Triple-alpha**: ³α → ¹²C.
- **Hoyle state**: resonance in ¹²C enabling triple-alpha.
- **Coulomb barrier**: electrostatic repulsion between nuclei.
- **Quantum tunneling**: penetration of the barrier.
- **Gamow peak**: energy window for fusion.
- **S-factor**: astrophysical factor for cross-section extrapolation.
- **Screening**: plasma enhancement of reaction rates.
- **s-process**: slow neutron capture (AGB).
- **r-process**: rapid neutron capture (supernovae/mergers).
- **p-process**: proton capture/photodisintegration.
- **Neutrino**: weakly interacting particle carrying energy.
- **Electron capture**: nucleus + e⁻ → nucleus' + ν_e.
- **Beta decay**: n → p + e⁻ + ν̄_e or p → n + e⁺ + ν_e.
- **B²FH**: Burbidge, Burbidge, Fowler, Hoyle (1957) nucleosynthesis.

## 24. Equation and Symbol Index

- P ≈ exp(−2πη), η = Z₁Z₂e²/(ℏv) — tunneling probability
- ⟨σv⟩ = (8/πμ)^{1/2}(kT)^{-3/2}∫S(E)exp(−E/kT−b/√E)dE — reaction rate
- ε ∝ T^ν, ν ~ 4 (pp), ~15–20 (CNO), ~30–40 (3α) — temperature dependence
- f = exp(U_e/kT) — screening factor
- Q = Δmc² — energy release
- 4p → ⁴He + 2e⁺ + 2ν_e + 26.7 MeV — pp-chain net
- 4p → ⁴He + 2e⁺ + 2ν_e + 25.0 MeV — CNO net
- 3⁴He → ¹²C + γ + 7.27 MeV — triple-alpha
- L☉/26.7 MeV → ~6 × 10⁸ kg/s H consumption

Symbols: Z₁, Z₂ (charge numbers), μ (reduced mass, kg), E (J or MeV),
kT (J or keV), T (K), σ (m²), v (m/s), S(E) (MeV·b or J·m²),
η (Sommerfeld parameter), b (Gamow parameter), f (screening factor),
Q (MeV), ν (neutrino), ε (W/kg).

## 25. Suggested Further Study

1. Derive the tunneling probability and Gamow peak.
2. Compute the pp-chain and CNO energy release.
3. Study the triple-alpha process and the Hoyle state.
4. Read Clayton's *Principles* chapters on nucleosynthesis.
5. Explore solar neutrino flux predictions and measurements.
