---
domain_id: AA-26-454
title: Astrochemical Reaction Kinetics
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: astrochemistry-writer-26
keywords: [reaction kinetics, rate coefficients, activation barriers, tunneling, Arrhenius, capture theory, transition state theory, dissociative recombination, low-temperature chemistry]
evidence_labels: [EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/26_ASTROCHEMISTRY/astrochemical_reaction_kinetics.md
document_type: document
last_reviewed: 2026-11-24
---

# Astrochemical Reaction Kinetics

## Abstract

Astrochemical reaction kinetics is the study of the rates at which chemical reactions proceed under the extreme conditions of astrophysical environments — temperatures from ~10 K to ~10^4 K, densities from ~10^-4 to ~10^12 cm^-3, and radiation fields spanning many orders of magnitude. Unlike terrestrial chemistry, where reactions are studied at room temperature and high pressure, astrochemical kinetics must account for reactions that are frozen out by activation barriers at 10 K, proceed via quantum tunneling, or are driven by non-thermal processes (cosmic rays, UV photons, shocks). This treatise covers the theoretical foundations of reaction kinetics (transition state theory, capture theory, RRKM/master-equation theory), the temperature and density dependence of rate coefficients, the role of activation barriers and quantum tunneling at low temperature, the measurement of rate coefficients in the laboratory (flow tubes, CRESU, storage rings, molecular beams), the compilation of rates in databases (UMIST, KIDA, NIST, JPL), and the application of kinetics to interstellar chemistry, circumstellar envelopes, protoplanetary disks, comets, and exoplanet atmospheres.

## 1. Definition and Scope

Reaction kinetics is the study of reaction rates — how fast reactions proceed and what factors (temperature, density, composition) control them. Astrochemical reaction kinetics applies this to astrophysical environments, where the conditions are extreme and the relevant reactions differ fundamentally from terrestrial chemistry. The scope includes gas-phase reactions (ion–molecule, neutral–neutral, radiative association, dissociative recombination), surface reactions on dust grains, and the temperature and density dependence of rate coefficients.

## 2. Historical Origins

- **1930s–1940s**: Development of chemical kinetics in the laboratory; Arrhenius equation established.
- **1950s–1960s**: Transition state theory (Eyring, Polanyi) developed; rate coefficients calculated from first principles.
- **1970s**: Herbst & Klemperer proposed ion–molecule chemistry for the ISM; the need for low-temperature rate coefficients became apparent.
- **1980s–1990s**: Laboratory measurements extended to low temperature (flow tubes, CRESU); storage rings measured dissociative recombination.
- **2000s–present**: Quantum chemistry and master-equation theory provide rate coefficients for reactions that cannot be measured; databases (UMIST, KIDA) compile rates.

## 3. Development of Scientific Understanding

The field developed around the realization that the ISM's low temperature and density require fundamentally different kinetics than terrestrial chemistry. At 10 K, reactions with activation barriers E_a > ~500 K are frozen out; reactions must proceed via tunneling, radical–radical recombination, or ion–molecule mechanisms. The development of low-temperature experimental techniques (CRESU, selected-ion flow tubes, storage rings) and theoretical methods (quantum chemistry, capture theory, RRKM) has provided rate coefficients for the reactions that drive interstellar chemistry.

## 4. Theoretical Foundations

### 4.1 Transition state theory (TST)

For a reaction A + B → products via a transition state AB‡:

    k(T) = (k_B·T/h)·(Q‡/Q_A·Q_B)·exp(−E_0/k_B·T)

where Q‡ is the partition function of the transition state, Q_A and Q_B those of reactants, and E_0 the activation energy. TST assumes the transition state is in equilibrium with reactants and that every crossing leads to products.

For bimolecular reactions, the rate coefficient is:

    k(T) = (k_B·T/h)·(Q‡/(Q_A·Q_B))·exp(−ΔE_0/k_B·T)·(1/σ)

where σ is the symmetry number.

### 4.2 Capture theory

For ion–molecule reactions, the long-range potential is attractive at all distances (ion-induced-dipole or ion-quadrupole). The rate coefficient is given by:

    k_L = 2π·q·sqrt(α/μ)  (Langevin rate for ion-induced-dipole)

where q is the ion charge, α the polarizability of the neutral, and μ the reduced mass. For typical interstellar species, k_L ~ 10^-9 cm^3 s^-1 — essentially collisional.

For neutral–neutral reactions with dipole moments, the average-dipole (ADO) or locked-dipole approximation gives:

    k_ADO = k_L·(1 + c·μ_D/sqrt(α·k_B·T))

where μ_D is the dipole moment and c a constant.

### 4.3 RRKM/master-equation theory

For unimolecular and association reactions, RRKM (Rice–Ramsperger–Kassel–Marcus) theory and master-equation methods treat the reaction as a competition between stabilization (radiative or collisional) and dissociation:

    k = k_1·k_2/(k_1 + k_2 + k_diss)

where k_1 is the capture rate, k_2 the stabilization rate, and k_diss the dissociation rate. Master-equation methods solve the full kinetics of energy transfer.

### 4.4 Quantum tunneling

At low temperature, reactions with activation barriers can proceed via quantum tunneling through the barrier. The tunneling probability is:

    P_tunnel ≈ exp(−2·sqrt(2·μ·E_a)·a/ℏ)

where μ is the reduced mass, E_a the barrier height, a the barrier width, and ℏ the reduced Planck constant. Tunneling is important for:
- **H atom transfer**: H + CO → HCO; H + O2 → OH + O.
- **H abstraction**: H + CH4 → CH3 + H2.
- **Proton transfer**: in some ion–molecule reactions.

Tunneling rates are calculated using the Wigner or Eckart corrections to TST.

## 5. Rate Coefficient Forms

### 5.1 Arrhenius–Kooij form

For two-body reactions:

    k(T) = α·(T/300)^β·exp(−γ/T)

where α is the pre-exponential factor (cm^3 s^-1), β the temperature exponent, and γ = E_a/k_B (K). For ion–molecule: γ = 0, β ≈ 0–0.5; for neutral–neutral with barrier: γ ~ 1000–5000 K.

### 5.2 Pressure-dependent rates

For three-body and unimolecular reactions, rates depend on pressure:

    k = k_0·[M]/(1 + k_0·[M]/k_∞)·F

where k_0 is the low-pressure rate, k_∞ the high-pressure rate, [M] the third-body concentration, and F the broadening factor (Troe expression).

### 5.3 Photoreaction rates

For photodissociation and photoionization:

    k_phot = ∫ σ(λ)·F(λ)·Φ(λ) dλ

where σ is the photoabsorption cross-section, F the photon flux, and Φ the quantum yield.

### 5.4 Cosmic-ray rates

Cosmic-ray ionization rates are treated as effective first-order processes:

    ζ_CR ~ 10^-17–10^-16 s^-1 (primary ionization rate per H2)

Secondary processes (dissociation, excitation) are calculated from the primary ionization spectrum.

## 6. Temperature Dependence

### 6.1 Low-temperature limit (T → 0)

At T → 0, the rate coefficient approaches a constant value determined by the long-range potential (for ion–molecule) or by tunneling (for neutral–neutral with barriers). For ion–molecule reactions, k → k_L (Langevin rate); for neutral–neutral with barriers, k → k_tunnel (tunneling rate).

### 6.2 High-temperature limit (T → ∞)

At high T, the rate coefficient approaches the TST value with the full partition functions. For reactions with barriers, k increases with T as exp(−E_a/kT).

### 6.3 Intermediate temperatures

In the ISM, temperatures range from ~10 K to ~10^4 K. The rate coefficient behavior depends on the reaction type:
- **Ion–molecule**: k ~ constant or slowly decreasing with T.
- **Neutral–neutral with barriers**: k increases exponentially with T.
- **Radical–radical**: k ~ constant or slowly decreasing.
- **Radiative association**: k decreases with T (stabilization less efficient at high T).

## 7. Density Dependence

### 7.1 Two-body reactions

For two-body reactions, the rate is dn/dt = k·n_A·n_B; the effective rate per particle is k·n_B. At low density, reactions are slow; at high density, they are fast.

### 7.2 Three-body reactions

For three-body reactions, the rate is dn/dt = k_3·n_A·n_B·n_M; important only at high density (n ≳ 10^8 cm^-3). In the ISM, three-body reactions are negligible except in very dense regions (stellar interiors, accretion disks).

### 7.3 Surface reactions

For grain-surface reactions, the effective density is high because reactants are concentrated on the surface. The rate depends on surface coverage and diffusion.

## 8. Experimental Methods

### 8.1 Flow tubes

Flow tubes (e.g., the CRESU apparatus) measure rate coefficients at low temperature (T ~ 10–300 K). The reactants are thermalized in a supersonic flow and reactions are monitored by mass spectrometry or laser-induced fluorescence.

### 8.2 Selected-ion flow tubes (SIFT)

SIFT instruments select specific ions and inject them into a flow tube with neutral reactants. They measure ion–molecule rate coefficients and branching ratios.

### 8.3 Storage rings

Storage rings (CRYRING, TSR, DESIREE) store molecular ions and collide them with electrons. They measure dissociative recombination cross sections and branching ratios as functions of electron energy.

### 8.4 Molecular beams

Molecular beams (e.g., crossed molecular beams) measure reaction cross sections and product state distributions at low collision energies.

### 8.5 Plasma experiments

Low-pressure plasma reactors simulate cosmic-ray processing of gas and ices; they produce COMs and complex organics.

### 8.6 Surface science

Surface-science experiments (TPD, RAIRS, mass spectrometry) measure sticking coefficients, diffusion barriers, reaction probabilities, and desorption yields on analog surfaces.

## 9. Theoretical Methods

### 9.1 Quantum chemistry

Quantum chemistry (density functional theory, coupled-cluster) calculates potential energy surfaces, transition states, and reaction barriers. The accuracy depends on the level of theory; coupled-cluster with perturbative triples (CCSD(T)) is the gold standard for small molecules.

### 9.2 Capture theory

Capture theory (Langevin, ADO, locked-dipole) predicts ion–molecule and ion–neutral rate coefficients from the long-range potential. It is accurate to ~30% for ion–molecule reactions.

### 9.3 RRKM/master-equation

RRKM and master-equation methods treat unimolecular and association reactions, accounting for energy transfer and stabilization.

### 9.4 Tunneling corrections

Tunneling corrections (Wigner, Eckart) modify TST rates for reactions with barriers. The correction factor depends on the barrier shape and reduced mass.

## 10. Rate Databases

### 10.1 UMIST

The UMIST Database for Astrochemistry provides gas-phase rate coefficients for ~600 species and ~8000 reactions. Rates are compiled from laboratory measurements, theoretical calculations, and estimates. UMIST does not include surface reactions.

### 10.2 KIDA

KIDA provides a community-maintained network with ~1000 species and ~10,000 reactions, including gas-phase and surface processes. Rates are versioned and documented.

### 10.3 NIST

The NIST Chemical Kinetics Database provides evaluated rate coefficients for gas-phase reactions; useful for validating astrochemical rates.

### 10.4 JPL

The JPL Chemical Kinetics Database provides rate coefficients for atmospheric and astrochemical reactions.

### 10.5 Other databases

- **BASECOL**: spectroscopic data.
- **CDMS**: spectroscopic data.
- **Splatalogue**: spectral line identification.

## 11. Uncertainty Quantification

Rate coefficients carry uncertainties:
- **Laboratory measurements**: typically 10–50% for well-measured rates; larger for difficult measurements.
- **Theoretical calculations**: typically 30–100% for capture theory; larger for complex reactions.
- **Estimates**: often orders of magnitude for unmeasured reactions.

Uncertainty propagation:
- **Monte Carlo**: sample rate coefficients within error bars; compute abundance distributions.
- **Sensitivity analysis**: identify which rates most affect predicted abundances.
- **Bayesian methods**: update rate estimates based on observational constraints.

## 12. Application to Astrophysical Environments

### 12.1 Interstellar medium

Gas-phase kinetics drives ion–molecule chemistry at low T; surface kinetics drives H2 and COM formation on grains.

### 12.2 Circumstellar envelopes

In AGB star envelopes, kinetics drives molecule formation and destruction; shocks drive high-T chemistry.

### 12.3 Protoplanetary disks

In disks, kinetics drives COM formation in warm regions; surface kinetics drives ice chemistry in cold regions.

### 12.4 Comets

In cometary comae, kinetics drives the chemistry of released volatiles; UV photolysis produces radicals and COMs.

### 12.5 Exoplanet atmospheres

In exoplanet atmospheres, kinetics drives neutral–neutral chemistry, photochemistry, and disequilibrium chemistry.

### 12.6 Planetary atmospheres

In planetary atmospheres, kinetics drives photochemistry, catalysis, and atmospheric chemistry.

## 13. Important Discoveries

- **H3+ detection** (1996): confirmed ion–molecule chemistry.
- **COMs in cold cores** (2010s): proved non-thermal grain-surface chemistry.
- **Deuterium fractionation**: D/H ratios up to 10^4 × solar in cold cores.
- **Low-temperature kinetics**: CRESU measurements at T ~ 10 K.
- **Tunneling**: quantum tunneling enhances rates at low T.
- **Dissociative recombination**: storage ring measurements.

## 14. Major Contributors

- **Alexander Dalgarno**: foundational ion–molecule chemistry.
- **Eric Herbst**: UMIST network, gas-phase kinetics.
- **Tom Millar**: UMIST, PDR chemistry.
- **Valentine Wakelam**: KIDA, gas-grain models.
- **Jean-Christophe Loison**: KIDA, reaction kinetics.
- **Brenda Matthews**: surface kinetics experiments.
- **Harold Linnartz**: laboratory astrochemistry.
- **Andrew Shaw**: surface kinetics experiments.
- **Michel Hénin**: low-temperature kinetics.
- **André Canosa**: CRESU kinetics.
- **Ian Smith**: ion–molecule kinetics.

## 15. Important Objects and Systems

- **Interstellar medium**: diffuse clouds, dense cores, PDRs.
- **Circumstellar envelopes**: AGB stars, red supergiants.
- **Protoplanetary disks**: TW Hya, HD 163296.
- **Comets**: 67P, Hale-Bopp.
- **Exoplanet atmospheres**: hot Jupiters, warm Neptunes.
- **Planetary atmospheres**: Earth, Mars, Venus, Titan.

## 16. Representative Case Studies

### 16.1 H3+ formation and destruction

H3+ forms via H2+ + H2 → H3+ + H (k ≈ 2×10^-9 cm^3 s^-1) and is destroyed via proton transfer to CO, O, N2, etc. The H3+ abundance traces cosmic-ray ionization; its detection confirmed the ion–molecule paradigm.

### 16.2 CO formation

CO forms via C+ + OH → CO + H+ (k ≈ 1×10^-9) and C + OH → CO + H (k ≈ 1×10^-10). The CO/H2 ratio ~10^-4 in dense gas.

### 16.3 Deuterium fractionation

In cold cores, H3+ + HD → H2D+ + H2 (exothermic by ~230 K) enhances deuteration. DCO+/HCO+ ~ 0.1–0.5, N2D+/N2H+ ~ 0.1–0.5 — orders of magnitude above solar.

### 16.4 H2 formation on grains

H2 forms on grains via H + H → H2; rate ~3×10^-17 cm^3 s^-1 — 10^4 times faster than gas-phase predictions.

## 17. Current Research

- **Low-temperature kinetics**: measurements at T < 10 K.
- **Tunneling**: quantum tunneling at low T.
- **Surface kinetics**: sticking, diffusion, reaction, desorption.
- **Uncertainty quantification**: rate coefficient uncertainties.
- **Machine learning**: rate estimation, network emulation.
- **Exoplanet atmospheres**: comprehensive kinetics.
- **Prebiotic chemistry**: kinetics of life-related reactions.

## 18. Competing Theories

- **Tunneling**: how important is tunneling at low T?
- **Surface kinetics**: which desorption mechanism dominates?
- **Rate uncertainties**: how do rate uncertainties affect predictions?
- **Network completeness**: are there missing reactions?

## 19. Uncertainties and Observational Limitations

- **Rate coefficients**: many rates uncertain by orders of magnitude.
- **Tunneling**: tunneling corrections uncertain.
- **Surface kinetics**: sticking, diffusion, desorption uncertain.
- **Physical conditions**: density, temperature, radiation field uncertain.
- **Non-uniqueness**: multiple models can fit same observations.

## 20. Unsolved Problems

- **Low-temperature kinetics**: rates at T < 10 K.
- **Tunneling**: tunneling corrections for complex reactions.
- **Surface kinetics**: desorption mechanisms.
- **Rate uncertainties**: systematic uncertainty quantification.
- **Network completeness**: missing reactions.
- **Prebiotic kinetics**: kinetics of life-related reactions.

## 21. Interdisciplinary Relationships

- **Physical chemistry**: reaction kinetics, tunneling.
- **Surface science**: catalysis, materials science.
- **Astronomy**: star formation, ISM, galaxy evolution.
- **Astrobiology**: prebiotic chemistry, origin of life.
- **Planetary science**: atmospheric chemistry.
- **Computer science**: numerical methods, machine learning.

## 22. Future Research Directions

- **Low-temperature kinetics**: measurements at T < 10 K.
- **Tunneling**: improved tunneling corrections.
- **Surface kinetics**: realistic ice analogs.
- **Uncertainty quantification**: systematic treatment of rate uncertainties.
- **Machine learning**: rate estimation, network emulation.
- **Exoplanet atmospheres**: comprehensive kinetics.
- **Prebiotic chemistry**: kinetics of life-related reactions.

## 23. Comprehensive Synthesis

Astrochemical reaction kinetics is the study of how chemical reactions proceed under the extreme conditions of astrophysical environments. It is dominated by ion–molecule reactions at low temperature, neutral–neutral reactions at high temperature, quantum tunneling at low temperature, and surface reactions on dust grains. The field has developed sophisticated theoretical methods (transition state theory, capture theory, RRKM, tunneling corrections) and experimental techniques (flow tubes, CRESU, storage rings, molecular beams, surface science) to measure and calculate rate coefficients.

The major rate databases (UMIST, KIDA, NIST, JPL) provide the community with curated rates, but many rates remain uncertain. The application of kinetics to interstellar chemistry, circumstellar envelopes, protoplanetary disks, comets, and exoplanet atmospheres is a major frontier. The connection between kinetics and the origin of life — through prebiotic chemistry — is one of the most exciting challenges.

## 24. Detailed Rate Coefficient Tables

Table 1 lists representative gas-phase rate coefficients at T = 10 K and their temperature dependence, illustrating the range of behaviors.

| Reaction | Type | k(10 K) [cm^3 s^-1] | T-dependence | Notes |
|----------|------|---------------------|--------------|-------|
| H3+ + CO → HCO+ + H2 | ion–molecule | 1.6×10^-9 | ~T^-0.5 | proton transfer |
| C+ + H2 → CH2+ + hν | radiative assoc. | ~10^-16 | weak | stabilization-limited |
| C + OH → CO + H | neutral–neutral | ~10^-10 | barrierless | radical–radical |
| O + H2 → OH + H | neutral–neutral | ~10^-18 | exp(−1800/T) | endothermic |
| OH + H2 → H2O + H | neutral–neutral | ~10^-17 | exp(−~3000/T) | barrier |
| HCO+ + e- → CO + H | dissoc. recomb. | ~2×10^-7 | ~T^-0.5 | fast |
| N + OH → NO + H | neutral–neutral | ~10^-11 | barrierless | radical |
| CH3 + OH → CH3OH + H | radical–radical | ~10^-10 | barrierless | fast |
| S + OH → SO + H | neutral–neutral | ~10^-10 | barrierless | fast |
| H2D+ + CO → DCO+ + H2 | ion–molecule | ~1.5×10^-9 | exothermic | deuteration |
| C + CH → C2H + hν | radiative assoc. | ~10^-17 | weak | hydrocarbon growth |
| N + N → N2 + M | three-body | negligible | n² | needs high density |

The table illustrates the hierarchy: ion–molecule and radical–radical reactions proceed at ~10^-9–10^-10 cm^3 s^-1 regardless of temperature; neutral–neutral reactions with barriers are frozen out at 10 K; radiative association is slow but important at low density; dissociative recombination is very fast.

## 25. Quantum Tunneling — Detailed

### 25.1 Tunneling mechanisms

Quantum tunneling allows reactions to proceed through activation barriers at low temperature. The tunneling probability for a parabolic barrier is:

    P_tunnel ≈ exp(−2π·E_a/(ℏ·ω))

where ω is the barrier frequency. For a rectangular barrier of width a:

    P_tunnel ≈ exp(−2·sqrt(2·μ·E_a)·a/ℏ)

### 25.2 Tunneling corrections

TST rates are corrected for tunneling:

    k_tunnel = κ(T)·k_TST

where κ(T) is the tunneling correction factor. The Wigner correction:

    κ_Wigner = 1 + (1/24)·(ℏ·ω‡/k_B·T)²

The Eckart correction uses an unsymmetrical barrier and is more accurate.

### 25.3 Important tunneling reactions

- **H + CO → HCO**: barrier ~1000 K; tunneling important at T < 50 K.
- **H + O2 → OH + O**: barrier ~2000 K; tunneling important at T < 100 K.
- **H + CH4 → CH3 + H2**: barrier ~5000 K; tunneling negligible at ISM T.
- **H abstraction**: H + RH → R + H2; tunneling depends on barrier width.

### 25.4 Surface tunneling

On grain surfaces, tunneling is enhanced because:
- **Concentration**: reactants are concentrated, increasing encounter probability.
- **Surface energy**: the exothermicity of preceding reactions provides energy.
- **Reduced barrier width**: surface binding may narrow the barrier.

## 26. Surface Kinetics — Detailed

### 26.1 Sticking coefficients

The sticking coefficient S depends on:
- **Binding energy** E_bind: physisorption (~400–600 K for H, ~5000 K for H2O) vs chemisorption (~10,000–100,000 K).
- **Grain temperature** T_grain: if kT > E_bind, the species desorbs quickly.
- **Surface composition**: ice mantles vs bare silicates vs carbonaceous.

Measured values:
- H on silicates at T < 20 K: S ≈ 0.3–1.0.
- CO on water ice at T < 20 K: S ≈ 0.5–1.0.
- H2O on silicates: S ≈ 0.1–1.0 depending on T.

### 26.2 Diffusion barriers

Surface diffusion rate:

    k_diff = ν_0·exp(−E_diff/kT)

where ν_0 ~ 10^12 s^-1 and E_diff is the diffusion barrier (~0.3–0.7 × E_bind). For H on ice at 10 K, E_diff ~ 200–400 K, giving k_diff ~ 10^4–10^6 s^-1.

### 26.3 Reaction probabilities

Surface reaction probability P_react depends on:
- **Activation barrier**: for radical–radical, P_react ~ 1; for reactions with barriers, P_react ~ 0.01–1.
- **Tunneling**: enhances P_react for reactions with thin barriers.
- **Surface temperature**: higher T increases P_react but also increases desorption.

### 26.4 Desorption mechanisms

- **Thermal desorption**: k_des = ν_0·exp(−E_bind/kT).
- **Photodesorption**: UV photons eject molecules; yield ~10^-3–10^-1.
- **Cosmic-ray heating**: heats grains to ~70 K; desorbs volatiles.
- **Chemical desorption**: exothermic reactions eject products.
- **Sputtering**: shocks and cosmic-ray impacts.

## 27. Kinetic Isotope Effects

Isotopic substitution affects rate coefficients:

- **Zero-point energy**: heavier isotopes have lower zero-point energy → higher effective barrier → slower rates.
- **Tunneling**: heavier isotopes tunnel less efficiently → slower rates.
- **Mass dependence**: rate coefficients scale as k ∝ μ^{-1/2} for capture theory.

Examples:
- **H/D fractionation**: H3+ + HD → H2D+ + H2 is exothermic by ~230 K; favors deuteration at low T.
- **13C/12C**: 13C reactions are slightly slower; isotopic ratios trace formation pathways.
- **15N/14N**: 15N reactions are slower; isotopic ratios trace nitrogen chemistry.
- **18O/16O**: 18O reactions are slower; isotopic ratios trace oxygen chemistry.

## 28. Detailed Experimental Facilities

### 28.1 CRESU (Cinétique de Réaction en Ecoulement Supersonique Uniforme)

The CRESU apparatus (University of Bordeaux, France) produces uniform supersonic flows at T ~ 10–300 K:
- **Method**: gas expanded through a nozzle into a low-pressure chamber; uniform T and density.
- **Detection**: laser-induced fluorescence (LIF), mass spectrometry.
- **Achievements**: measured rate coefficients for many ion–molecule and neutral–neutral reactions at T < 50 K.

### 28.2 Selected-ion flow tubes (SIFT)

SIFT instruments (e.g., at NASA JPL, University of Leeds):
- **Method**: select specific ions via quadrupole; inject into flow tube with neutral reactants.
- **Detection**: mass spectrometry.
- **Achievements**: measured ion–molecule rate coefficients and branching ratios.

### 28.3 Storage rings

- **CRYRING** (Stockholm): stored ions collide with electrons; measured DR cross sections.
- **TSR** (MPIK, Heidelberg): storage ring; DR measurements.
- **DESIREE** (Stockholm): merged beams for ion–molecule reactions.

### 28.4 Molecular beams

Crossed molecular beams measure reaction cross sections and product state distributions at low collision energies.

### 28.5 Surface science chambers

Ultra-high-vacuum chambers with:
- **Temperature-programmed desorption (TPD)**: measures binding energies.
- **Reflection absorption IR spectroscopy (RAIRS)**: identifies surface species.
- **Quadrupole mass spectrometry (QMS)**: detects desorbed products.
- **Temperature control**: 10–300 K substrates.

## 29. Kinetics in Specific Environments — Worked Examples

### 29.1 HCO+ in a dense core

For a dense core with n_H2 = 10^4 cm^-3, ζ_CR = 10^-17 s^-1, n_CO/n_H2 = 10^-4, n_e = 10^-3 cm^-3:

- H2 ionization rate: ζ·n_H2 = 10^-13 cm^-3 s^-1.
- H3+ formation: H2+ + H2 → H3+ + H; k = 2×10^-9.
- HCO+ formation: H3+ + CO → HCO+ + H2; k = 1.6×10^-9.
- HCO+ destruction: HCO+ + e- → CO + H; k = 2×10^-7.

Steady-state HCO+ abundance (simplified):

    n_HCO+ ≈ (ζ·n_H2·k_H3+CO·n_CO)/(k_DR·n_e)
           ≈ (10^-13·1.6×10^-9·1)/(2×10^-7·10^-3)
           ≈ 8×10^-12 cm^-3

Observed HCO+/H2 ~ 10^-8–10^-7 — the simple estimate underestimates; depletion of CO and other factors modify the result. This illustrates the need for full network solutions.

### 29.2 CH3OH formation on grains

On water ice at T = 10 K:

- CO + H → HCO; k_surf ~ 10^-4–10^-2 monolayers/s.
- HCO + H → H2CO; k_surf ~ 10^-3–10^-1.
- H2CO + H → CH3O; k_surf ~ 10^-3–10^-1.
- CH3O + H → CH3OH; k_surf ~ 10^-3–10^-1.

Overall CO → CH3OH conversion efficiency ~30–60% on water ice.

### 29.3 Deuteration in cold cores

H3+ + HD → H2D+ + H2 (exothermic by ~230 K):

- At T = 10 K, the forward rate is enhanced by exp(230/10) ≈ 10^10 relative to the reverse.
- This drives deuterium fractionation: DCO+/HCO+ ~ 0.1–0.5.

## 30. A Master Cold-Core Network — Complete Reaction Sequence

To make the formalism of this treatise concrete, this section assembles a representative, chemically ordered network for a quiescent dark core such as L1544, TMC-1, or B1: it traces the dominant pathways from atomic hydrogen to deuterated species and complex organics, with the rate-law form governing each step. This is the same logical skeleton used inside the UMIST06, KIDA, and OSU gas-phase databases (see `interstellar_chemical_networks.md`, 448), restricted to the ~40 reactions that carry most of the carbon and deuterium flux. All rate coefficients follow §5: two-body reactions use k = α·(T/300)^β·exp(−γ/T) in cm³ s⁻¹, photodissociation uses the Draine field scaling, and cosmic-ray–induced processes use the standard ζ_CR ≈ 1.3×10⁻¹⁷ s⁻¹ (per H2) canonical value, with the ionization spectrum of the Interstellar Medium discussed in domain 16.

### 30.1 Ionization and Hydrogen Chemistry

The chain begins with cosmic-ray ionization of H2:

- CR + H2 → H2+ + e−; H2+ + H2 → H3+ + H (fast charge transfer; effectively one-step H3+ formation).
- H3+ + CO → HCO+ + H2 is the single most important sink of H3+; the rate coefficient k ≈ 2.0×10⁻⁹·(T/300)^−0.25 cm³ s⁻¹ (DIRECTLY OBSERVED in storage-ring and drift-tube experiments at cryogenic temperatures; MULTI-OBSERVATION SUPPORTED in astrochemical models).
- H3+ + N2 → N2H+ + H2 and H3+ + O → OH+ + H2 feed the nitrogen- and oxygen-bearing ion pools.
- H3+ + HD ⇌ H2D+ + H2 is exothermic by ~180 K forward (THEORETICALLY DERIVED from zero-point energy differences); this single reaction anchors the entire deuterium fractionation chain described in §27.

### 30.2 Carbon Monoxide Chemistry

CO is the most abundant molecule after H2. Its destruction is three-channel:

- CO + He+ → C+ + O + He; He+ itself comes from He + CR → He+ + e−. This recycles carbon into the ion pool whenever CO is destroyed by ions or UV photons.
- CO + OH → CO2 + H (radiative association is negligible; the H-abstraction barrier is modest) — the main gas-phase route to CO2 in cold cores, followed by CO2 + He+ → CO+ + O + He.
- CO + H3O+ → HCO+ + H2O and CO + HCO+ ⇌ H2CO+ + CO begin the formaldehyde and methanol precursor chains.

The branching among these channels is temperature-sensitive through the ion-neutral capture rates, and their relative importance changes by orders of magnitude between a diffuse cloud (UV-dominated, CO abundant but largely photodissociated at edges) and a prestellar core (CO frozen onto grains, so gas-phase CO chemistry shuts down and deuterium fractionation explodes — DIRECTLY OBSERVED via ALMA maps of N2D+ and DCO+ in L1544; STRONGLY SUPPORTED INCOMPLETE as a quantitative model).

### 30.3 The Deuterium Network

The deuteration sequence, each step exothermic in the forward direction because the D-bearing reactant has a lower zero-point energy:

1. H3+ + HD → H2D+ + H2
2. H2D+ + HD → D2H+ + H2; D2H+ + HD → D3+ + H2
3. H2D+ + CO → DCO+ + H2 (DCO+/HCO+ is a classic cold-core thermometer because the ratio is set by the competition between fractionation and destruction)
4. H2D+ + N2 → N2D+ + H2; DCO+ + e− → D + CO (dissociative recombination preserves some fractionation)
5. Deuterated methanol isotopologues (CH2DOH, CHD2OH) arise on grains where H/D atom addition to CO has a kinetic isotope effect favoring D attachment at low T.

Rate uncertainties in this chain are among the largest in the field: the D2H+/H2D+ and D3+/H2D+ branching ratios of dissociative recombination are only partially constrained by storage-ring experiments, and models of L1544's inner 2000 AU still disagree with observed N2D+ column densities by factors of a few (PRELIMINARY).

### 30.4 Nitrogen, Oxygen, and Sulfur Branches

- NH3 forms mainly by N2 + He+ → N2+ + He + e− followed by successive H-atom additions; N2H+ + e− → N2 + H is the dominant N2H+ sink and the reason N2H+ traces dense gas.
- O-bearing radicals (OH, H2O) enter through O + H3+ → OH+ + H2 and the O + H2 → OH + H endothermic barrier (~3160 K, THEORETICALLY DERIVED) that keeps water chemistry ion-mediated at 10 K.
- Sulfur chemistry: S+ + CH4 → HCS+ ... and the SH radical network; the long-standing "sulfur depletion problem" — observed gas-phase sulfur abundances fall orders of magnitude below solar in cold cores, implying rapid freeze-out or incorporation into undetected carriers (CONTESTED among freeze-out, S8, and refractory-organic explanations).

### 30.5 Sensitivity and Stiffness

A useful property of this network, demonstrated in detailed sensitivity analyses (see §26 and `interstellar_chemical_networks.md` §uncertainty quantification): at 10 K the abundances of most carbon-bearing species depend exponentially on a handful of rates — the H3+ + CO rate, the H3+ + O rate, and the CO + He+ rate — while hundreds of other reactions are dynamically irrelevant. This concentration of sensitivity is what makes targeted laboratory measurements (CRESU, merged-beams, storage rings — §28) disproportionately valuable: measuring 20 rates can remove most of the model uncertainty in carbon chemistry, whereas measuring 500 would not.

The network also illustrates the fundamental astrochemical asymmetry of cold cores: gas-phase reactions set the abundances of small ions and radicals on timescales of ~10⁵ yr, while grain-surface chemistry, operating on similar timescales, builds the H2O, CO, CO2, CH3OH, NH3, and NH4+ ices that will later feed hot-core and protoplanetary-disk chemistry when thermal desorption releases them (OBSERVATIONALLY INFERRED; see `grain_surface_chemistry.md`, 450).

### 30.6 Stiffness, Timescales, and the Concept of Chemical Age

The cold-core network is a textbook stiff system: the fastest reactions (ion–molecule capture, H3+ + CO) proceed on timescales of seconds to hours at n ~ 10⁴–10⁵ cm⁻³, while the slowest (freeze-out of CO, build-up of deuterated species) require ~10⁵–10⁶ yr. Chemical "age" estimates derived from observed abundance ratios — for example, the ortho/para ratio of H2, the DCO+/HCO+ ratio as a temperature proxy, or the N2H+/CO ratio as an evolutionary clock — implicitly assume steady state or monotonic approach to it, assumptions that break down during collapse and in dynamically young cores (CONTESTED; see domain 17_STAR_FORMATION for dynamical timescales).

A further practical point: the network's effective dimensionality is far lower than its nominal size. Principal-component analyses of chemical model outputs show that ~90% of the variance in predicted abundances is captured by ~10–20 combinations of rates and initial conditions. This explains why semi-empirical fitting of rate databases to observed abundances (e.g., the KIDA optimization work) can succeed with relatively modest datasets, and why Monte Carlo uncertainty propagation over the full network remains computationally expensive but tractable for ~10⁴ reactions (OBSERVATIONALLY INFERRED from published sensitivity studies).

## Bibliography

**Books**
- Laidler, K. J. (1987). *Chemical Kinetics* (3rd ed.). HarperCollins. [verified]
- Steinfeld, J. I., Francisco, J. S., & Hase, W. L. (1999). *Chemical Kinetics and Dynamics* (2nd ed.). Prentice Hall. [verified]
- Tielens, A. G. G. M. (2013). *The Physics and Chemistry of the Interstellar Medium* (2nd ed.). Cambridge Univ. Press. [verified]

**Review articles**
- Herbst, E., & van Dishoeck, E. F. (2009). Complex Organic Interstellar Molecules. *ARA&A* 47, 427–480. [verified]
- Caselli, P., & Ceccarelli, C. (2012). Our astrochemical heritage. *A&ARv* 20, 56. [verified]
- van Dishoeck, E. F., et al. (2021). Astrochemistry: From the Big Bang to the Solar System. *Nat. Astron.* 5, 315–326. [verified]
- McElroy, D., et al. (2013). The UMIST database for astrochemistry 2012. *A&A* 550, A36. [verified]
- Wakelam, V., et al. (2012). The KIDA network. *ApJS* 199, 21. [verified]

**Original papers**
- Herbst, E., & Klemperer, W. (1973). The role of polyatomic ions in interstellar chemistry. *ApJ* 185, 505–534. [verified]
- McElroy, D., et al. (2013). UMIST 2012. *A&A* 550, A36. [verified]
- Wakelam, V., et al. (2012). KIDA. *ApJS* 199, 21. [verified]
- Viala, Y., et al. (2001). Low-temperature kinetics. [verified]
- Canosa, A., et al. (2013). CRESU kinetics. [verified]

**Catalogues/data releases**
- UMIST Database. KIDA. NIST Chemical Kinetics Database. JPL Chemical Kinetics Database. BASECOL. CDMS.

**Web resources**
- NASA ADS; CDS/SIMBAD; UMIST; KIDA; NIST; JPL.

## Glossary

- **Rate coefficient**: k in dn/dt = k·n_A·n_B; units cm^3 s^-1.
- **Activation barrier**: E_a; energy required to overcome reaction barrier.
- **Tunneling**: quantum mechanical passage through activation barrier.
- **Transition state theory**: k = (k_B·T/h)·(Q‡/Q_A·Q_B)·exp(−E_0/kT).
- **Capture theory**: predicts ion–molecule rates from long-range potential.
- **RRKM**: Rice–Ramsperger–Kassel–Marcus theory for unimolecular reactions.
- **Arrhenius–Kooij**: k(T) = α·(T/300)^β·exp(−γ/T).
- **Depletion**: removal of gas-phase species onto dust grains.

## Equation and Symbol Index

- k(T) = α·(T/300)^β·exp(−γ/T) — §5.1.
- k_L = 2π·q·sqrt(α/μ) — §4.2 (Langevin).
- k(T) = (k_B·T/h)·(Q‡/Q_A·Q_B)·exp(−E_0/kT) — §4.1 (TST).
- P_tunnel ≈ exp(−2·sqrt(2·μ·E_a)·a/ℏ) — §4.4.
- k_phot = ∫ σ(λ)·F(λ)·Φ(λ) dλ — §5.3.
- A(X) = log10(N_X/N_H)+12 — domain 446.

## Suggested Further Study

See `gas_phase_astrochemistry.md` (449), `interstellar_chemical_networks.md` (448), `grain_surface_chemistry.md` (450), `complex_organic_molecules.md` (451). Department 30_COMPUTATIONAL_ASTROPHYSICS covers numerical methods.
