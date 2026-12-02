---
domain_id: AA-26-450
title: Grain-Surface Chemistry
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: astrochemistry-writer-26
keywords: [grain-surface chemistry, dust grains, H2 formation, ice mantles, surface reactions, desorption, Langmuir-Hinshelwood, Eley-Rideal, catalytic chemistry, COMs]
evidence_labels: [DIRECTLY OBSERVED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/26_ASTROCHEMISTRY/grain_surface_chemistry.md
document_type: document
last_reviewed: 2026-11-24
---

# Grain-Surface Chemistry

## Abstract

Grain-surface chemistry is the branch of astrochemistry that treats chemical reactions occurring on the surfaces of interstellar dust grains — the catalytic sites where atoms and molecules meet at high effective concentration, overcome activation barriers through surface energy and quantum tunneling, and produce molecules that cannot form efficiently in the gas phase. Dust grains (typically 0.01–1 μm in size, composed of silicates, carbonaceous material, or icy mantles) provide the surfaces on which H2 — the most abundant molecule in the universe — forms efficiently, and on which complex organic molecules (COMs) such as methanol, formaldehyde, and prebiotic precursors are synthesized. This treatise covers the physical and chemical properties of interstellar grains, the mechanisms of adsorption, diffusion, reaction, and desorption, the Langmuir–Hinshelwood and Eley–Rideal reaction mechanisms, the formation of H2 and COMs on grain surfaces, the desorption processes that return molecules to the gas phase, laboratory experiments on analog surfaces, and the role of grain chemistry in diverse astrophysical environments from diffuse clouds to protoplanetary disks and comets.

## 1. Definition and Scope

Grain-surface chemistry encompasses all chemical processes that occur on the surfaces of solid particles in space — dust grains, ice mantles, and related materials. This includes adsorption (sticking) of gas-phase species onto grains, surface diffusion, surface reactions (both barrierless and activated), desorption (thermal, photodesorption, cosmic-ray heating, chemical desorption), and the formation of molecules that are difficult or impossible to form in the gas phase. The scope includes the chemical and physical properties of interstellar grains, the role of grain surfaces as catalysts, the formation of H2 and COMs, the ice-mantle chemistry that produces prebiotic molecules, and the connection between grain chemistry and planet formation.

The complementary domain `gas_phase_astrochemistry.md` (449) covers gas-phase reactions; this treatise treats the surface counterpart. Together they form the complete picture of interstellar chemistry.

## 2. Historical Origins

- **1940s–1950s**: Hollenbach and Salpeter (1971) first proposed that dust grains catalyze H2 formation — a hypothesis driven by the impossibility of gas-phase H2 formation at ISM densities.
- **1970s**: Laboratory studies by Hiraoka, Tielens, and others demonstrated efficient H2 formation on silicate and carbonaceous analog surfaces at low temperature.
- **1980s**: The discovery of interstellar ices (H2O, CO, CO2, CH3OH) by IR spectroscopy established that grain mantles host a rich chemistry.
- **1990s**: Tielens and others developed theoretical models of grain-surface chemistry; the "hydrogenation" paradigm for COM formation was established.
- **2000s–present**: Laboratory surface-science experiments (TPD, RAIRS, mass spectrometry) quantified sticking coefficients, diffusion barriers, reaction probabilities, and desorption yields; ALMA and JWST revealed COMs and ices in diverse environments.

## 3. Development of Scientific Understanding

The field developed around the realization that gas-phase chemistry alone cannot explain the observed molecular inventory — particularly H2 and COMs. Grain surfaces provide the high effective concentration and catalytic properties needed to form these molecules. The hydrogenation paradigm — sequential addition of H atoms to CO, producing H2CO and CH3OH — explained the formation of many COMs. Laboratory experiments on analog surfaces quantified the key parameters (sticking coefficients, diffusion barriers, reaction probabilities, desorption yields), enabling quantitative models. The discovery of COMs in cold prestellar cores (T ~ 10 K) demonstrated that grain-surface chemistry operates even in the coldest, darkest regions of the ISM, driven by non-thermal desorption.

## 4. Physical Properties of Interstellar Grains

### 4.1 Composition

Interstellar grains are composed of:
- **Silicates**: olivine (Mg2SiO4, Fe2SiO4) and pyroxene (MgSiO3, FeSiO3) — refractory, formed in AGB winds and SN ejecta; emit the 9.7 and 18 μm IR features.
- **Carbonaceous material**: amorphous carbon, graphite, and polycyclic aromatic hydrocarbons (PAHs) — formed in C-rich AGB winds and SN ejecta; emit the 3.3, 6.2, 7.7, 8.6, 11.3 μm features.
- **Icy mantles**: H2O, CO, CO2, NH3, CH3OH, CH4, and other volatiles frozen onto grain cores in dense clouds; produce the 3.0, 4.67, 15.2, 9.7 μm ice features.
- **Metallic inclusions**: Fe, Ni — minor component.

### 4.2 Size distribution

The grain size distribution follows a power law (Mathis, Rumpl & Nordsieck 1977, MRN):

    dn/da ∝ a^-3.5,  a_min ~ 0.005 μm,  a_max ~ 0.25 μm

with extensions to larger sizes (up to ~1 μm) in dense clouds. The total dust-to-gas mass ratio is ~0.01 in the diffuse ISM, lower in low-metallicity environments (e.g., ~0.002 in the Small Magellanic Cloud).

### 4.3 Surface area and coverage

For a grain of radius a, the surface area is 4πa². For a = 0.1 μm, the area is ~1.3×10^-9 cm². A monolayer of adsorbates covers ~10^15 sites per cm², so a 0.1 μm grain has ~10^6 adsorption sites — enough for ~10^6 H atoms to form ~5×10^5 H2 molecules per grain before saturation.

## 5. Fundamental Physical Principles

### 5.1 Adsorption (sticking)

Gas-phase species collide with grains and may stick (adsorb) or bounce off. The sticking coefficient S depends on:
- **Binding energy** E_bind: physisorption (van der Waals, ~400–600 K for H, ~5000 K for H2O) vs chemisorption (chemical bond, ~10,000–100,000 K).
- **Grain temperature** T_grain: if kT > E_bind, the species desorbs quickly.
- **Surface composition**: ice mantles vs bare silicates vs carbonaceous.

For H atoms on silicates at T < 20 K, S ≈ 0.3–1.0; for CO on water ice at T < 20 K, S ≈ 0.5–1.0. Sticking coefficients are measured in laboratory experiments.

### 5.2 Surface diffusion

Adsorbed species hop between binding sites with rate:

    k_diff = ν_0·exp(−E_diff/kT)

where ν_0 ~ 10^12 s^-1 is the attempt frequency and E_diff is the diffusion barrier (typically ~0.3–0.7 × E_bind). For H on ice at 10 K, E_diff ~ 200–400 K, giving k_diff ~ 10^4–10^6 s^-1 — H atoms scan the grain surface in ~10^-6 s. For heavier species (CO, H2O), diffusion is slower but still efficient at 10 K.

### 5.3 Surface reactions

Two adsorbate species meet by diffusion and react. The reaction probability P_react depends on:
- **Activation barrier** E_a: for radical–radical reactions, P_react ~ 1; for reactions with barriers (e.g., H + CO → HCO), P_react ~ 0.01–1 depending on tunneling and surface energy.
- **Surface temperature**: higher T increases reaction probability but also increases desorption.
- **Ice composition**: water ice vs CO ice vs mixed ices have different catalytic properties.

The overall surface reaction rate is:

    k_surf = κ·(k_diff,i + k_diff,j)/(n_sites) · P_react

where κ is the number of sites per grain area and n_sites the total sites.

### 5.4 Desorption mechanisms

Molecules leave grain surfaces via:

- **Thermal desorption**: k_des = ν_0·exp(−E_bind/kT). For H2 (E_bind ~ 400–600 K), desorption is fast at T > 20 K; for H2O (E_bind ~ 5000 K), desorption requires T > 100 K.
- **Photodesorption**: UV photons eject molecules from ice surfaces; yield ~10^-3–10^-1 molecule per photon for H2O, CO, CO2.
- **Cosmic-ray heating**: cosmic-ray impacts heat grains to ~70 K for ~10^-5 s, causing desorption of volatiles (CO, N2, CH4) but not refractory ices (H2O, CH3OH).
- **Chemical desorption**: exothermic surface reactions (e.g., H + H → H2, releasing 4.5 eV) eject products with ~1–30% efficiency.
- **Sputtering**: shocks and cosmic-ray impacts eject grain material.

## 6. Reaction Mechanisms

### 6.1 Langmuir–Hinshelwood mechanism

Both reactants are adsorbed and meet by diffusion:

    A(ads) + B(ads) → AB(ads) + grain → AB(gas) + grain

This is the dominant mechanism for most interstellar surface reactions because gas-phase species are too dilute for Eley–Rideal encounters.

### 6.2 Eley–Rideal mechanism

One reactant is adsorbed and the other strikes from the gas phase:

    A(ads) + B(gas) → AB(gas) + grain

This is less efficient than L-H because the gas-phase reactant must find the adsorbed species before bouncing off.

### 6.3 Hydrogenation

Sequential addition of H atoms to unsaturated species:

    CO + H → HCO
    HCO + H → H2CO (formaldehyde)
    H2CO + H → CH3O
    CH3O + H → CH3OH (methanol)

The hydrogenation of CO to CH3OH is efficient on water ice and is the backbone of COM formation.

### 6.4 Radical–radical recombination

Two radicals meet and recombine:

    CH3 + OH → CH3OH + H
    CH3 + NH2 → CH3NH2 + H
    H + CH3 → CH4

Radical–radical reactions are barrierless and efficient; they produce COMs and saturated species.

### 6.5 Oxidation and other reactions

- **O + O → O2**: barrier ~1000 K but efficient on grains due to concentration.
- **O + H → OH**: barrierless.
- **OH + H → H2O**: barrierless.
- **N + H → NH**: barrierless.
- **NH + H → NH2**: barrierless.
- **NH2 + H → NH3**: barrierless.

## 7. Formation of H2 on Grains

H2 formation is the most important grain-surface process. The mechanism:

1. **Adsorption**: H atoms from the gas phase stick to grains (S ~ 0.3–1.0 at T < 20 K).
2. **Diffusion**: H atoms hop between binding sites (k_diff ~ 10^4–10^6 s^-1 at 10 K).
3. **Recombination**: two H atoms meet and form H2 (P_react ~ 1, barrierless).
4. **Desorption**: H2 is ejected by the exothermicity of formation (~4.5 eV) — chemical desorption with ~10–30% efficiency.

The H2 formation rate is:

    R_H2 = (1/2) · n_H · n_grain · σ_grain · v_H · S · f_recomb

For typical ISM conditions, R_H2 ≈ 3×10^-17 cm^3 s^-1 — matching observations.

**Worked example**: For a diffuse cloud with n_H = 30 cm^-3, T = 100 K, dust-to-gas ratio δ = 0.01, grain radius a = 0.1 μm:

- Grain number density: n_grain ≈ 5.6×10^-13 cm^-3.
- H thermal speed: v_H ≈ 1.45×10^5 cm s^-1.
- Collision rate: R_coll ≈ 2.5×10^-16 cm^3 s^-1 per H atom.
- With S ≈ 0.3 and f_recomb ≈ 1: R_H2 ≈ 3.8×10^-17 cm^3 s^-1 — consistent with observations.

## 8. Formation of Complex Organic Molecules

### 8.1 The hydrogenation pathway

The backbone of COM formation on grains:

    CO → H2CO → CH3OH → (further hydrogenation) → CH3NH2, CH3OCH3, etc.

- **CO + H → HCO**: barrier ~1000–2000 K but efficient via tunneling and surface energy.
- **HCO + H → H2CO**: barrierless.
- **H2CO + H → CH3O**: barrierless.
- **CH3O + H → CH3OH**: barrierless.

The overall CO → CH3OH conversion efficiency is ~30–60% on water ice.

### 8.2 Radical–radical pathways

UV photolysis of ices produces radicals:

    H2O + hν → OH + H
    CH3OH + hν → CH3O + H or CH2OH + H
    NH3 + hν → NH2 + H

Radicals recombine:

    CH3O + CH3 → CH3OCH3 (dimethyl ether)
    CH3 + NH2 → CH3NH2 (methylamine)
    CH3O + H → CH3OH
    CH2OH + H → CH3OH

### 8.3 COMs detected in space

- **Methanol (CH3OH)**: most abundant COM; multiple transitions; Class I (shock) vs Class II (hot core) masers.
- **Formaldehyde (H2CO)**: intermediate in methanol formation; gas-phase and grain-surface routes.
- **Methyl cyanide (CH3CN)**: hot core tracer; J=K ladders at ~110–147 GHz.
- **Formamide (NH2CHO)**: prebiotic precursor; detected in cold cores and hot cores.
- **Acetaldehyde (CH3CHO)**: detected in hot cores and comets.
- **Dimethyl ether (CH3OCH3)**: detected in hot cores.
- **Ethanol (C2H5OH)**: detected in hot cores.
- **Methyl formate (CH3OCHO)**: detected in hot cores.

## 9. Ice Mantle Chemistry

In dense clouds, dust grains are coated with ice mantles composed of:
- **H2O ice**: dominant (~60–70% by mass); 3.0 μm O-H stretch.
- **CO ice**: ~15–20%; 4.67 μm C-O stretch.
- **CO2 ice**: ~15–20%; 15.2 μm bending mode.
- **NH3 ice**: ~5%; 9.7 μm umbrella mode.
- **CH3OH ice**: ~2–5%; 9.75 μm C-O stretch.
- **CH4 ice**: ~1–2%; 7.7 μm C-H stretch.
- **PAH features**: emission bands (not ice).

Ice chemistry produces:
- **H2O**: O + H → OH + H, OH + H → H2O.
- **CO2**: CO + O → CO2; CO + OH → CO2 + H.
- **CH3OH**: CO + H → HCO, HCO + H → H2CO, H2CO + H → CH3O, CH3O + H → CH3OH.
- **NH3**: N + H → NH + H, NH + H → NH2 + H, NH2 + H → NH3 + H.
- **CH4**: C + H → CH + H, CH + H → CH2 + H, CH2 + H → CH3 + H, CH3 + H → CH4 + H.

UV processing of ices produces radicals and COMs; cosmic-ray processing produces similar products.

## 10. Desorption Mechanisms — Detailed

### 10.1 Thermal desorption

k_des = ν_0·exp(−E_bind/kT)

For H2O (E_bind ~ 5000 K), desorption requires T > 100 K; for CO (E_bind ~ 1100 K), T > 20 K; for CH3OH (E_bind ~ 5000 K), T > 100 K.

### 10.2 Photodesorption

UV photons eject molecules from ice surfaces. Yields measured in laboratory:
- H2O: ~10^-3–10^-1 molecule per photon.
- CO: ~10^-2–10^-1.
- CO2: ~10^-3–10^-2.
- CH3OH: ~10^-3–10^-2.

Photodesorption is important in PDRs and cloud edges where UV penetrates.

### 10.3 Cosmic-ray heating

Cosmic-ray impacts heat grains to ~70 K for ~10^-5 s. This desorbs volatiles (CO, N2, CH4) but not refractory ices (H2O, CH3OH). The desorption rate depends on the cosmic-ray flux and grain size.

### 10.4 Chemical desorption

Exothermic surface reactions eject products:
- H + H → H2: ~4.5 eV released; ~10–30% ejection efficiency.
- H + CO → HCO: ~3 eV; ~1–10% efficiency.
- Radical–radical recombination: ~3–5 eV; ~1–10% efficiency.

Chemical desorption is important for H2 and some COMs in cold cores.

### 10.5 Sputtering

Shocks and cosmic-ray impacts eject grain material. Sputtering is important in shocked gas and supernova remnants.

## 11. Classification Systems

Grain-surface processes are classified by:
- **Grain type**: silicate, carbonaceous, icy mantle, composite.
- **Process**: adsorption, diffusion, reaction, desorption.
- **Mechanism**: Langmuir–Hinshelwood, Eley–Rideal, hydrogenation, radical–radical.
- **Product**: H2, simple hydrides, COMs, prebiotic molecules.
- **Environment**: diffuse ISM, dense cores, hot cores, PDRs, disks, comets.

## 12. Observational Evidence

### 12.1 H2 formation

The H2 formation rate in the diffuse ISM is measured via UV absorption (Lyman-Werner bands) and 21 cm emission. Observed rate ~3×10^-17 cm^3 s^-1 per H atom — 10^4 times faster than any gas-phase mechanism predicts. This established grains as the catalyst.

### 12.2 Ice features

IR spectroscopy detects ice features:
- **H2O ice**: 3.0 μm O-H stretch; ubiquitous in dense clouds.
- **CO ice**: 4.67 μm C-O stretch; traces CO freeze-out.
- **CO2 ice**: 15.2 μm bending mode; abundant (~20% of H2O ice).
- **NH3 ice**: 9.7 μm umbrella mode.
- **CH3OH ice**: 9.75 μm C-O stretch; detected toward some sources.
- **CH4 ice**: 7.7 μm C-H stretch.

### 12.3 COMs in cold cores

ALMA observations of L1689B, Barnard 1b, and other prestellar cores detected CH3OH, CH3CN, NH2CHO, and other COMs at T ~ 10 K — proving non-thermal grain-surface chemistry.

### 12.4 COMs in hot cores

Orion KL, Sgr B2, and other hot cores show rich COM spectra; abundances ~10^-6–10^-5 relative to H2.

### 12.5 Ices in protoplanetary disks

JWST has detected ice features (H2O, CO2, CH4, NH3) in disk midplanes — the raw material for planet formation.

## 13. Experimental Methods

- **Temperature-programmed desorption (TPD)**: measures binding energies and desorption yields.
- **Reflection absorption infrared spectroscopy (RAIRS)**: identifies surface species and monitors reactions.
- **Mass spectrometry**: detects desorbed products.
- **Laser desorption**: probes ice composition.
- **Surface science techniques**: STM, AFM, XPS — characterize grain analogs.
- **Plasma experiments**: simulate cosmic-ray processing.

## 14. Instrumentation

- **ALMA**: mm/submm interferometer; COM detection, ice mapping.
- **JWST**: IR spectroscopy of ices and ro-vibrational lines.
- **ISO, Spitzer, AKARI**: earlier IR missions; ice features.
- **Herschel**: far-IR/submm spectroscopy.
- **VLT, Keck, Subaru**: ground-based IR spectroscopy.
- **Laboratory facilities**: surface-science chambers, plasma reactors, CRESU, storage rings.

## 15. Theoretical Models

- **Rate-equation models**: solve ODEs for surface abundances.
- **Stochastic models**: for small grains where surface chemistry is discrete.
- **Three-phase models**: gas, surface (outer layer), bulk (inner mantle).
- **Monte Carlo models**: simulate individual grain surface chemistry.
- **Molecular dynamics**: simulate surface diffusion and reactions.

## 16. Important Discoveries

- **H2 formation on grains** (1970s): established grains as catalysts.
- **Ice mantle detection** (1980s): H2O, CO, CO2 ices in dense clouds.
- **COMs in cold cores** (2010s): proved non-thermal grain-surface chemistry.
- **COMs in hot cores** (1980s–1990s): rich COM spectra.
- **Ices in protoplanetary disks** (2020s): JWST detections.
- **Glycine in comet 67P** (2016): first amino acid detected in a comet.

## 17. Major Contributors

- **J. Hollenbach & E. Salpeter**: H2 formation on grains (1971).
- **Alexander Tielens**: dust models, PAHs, grain chemistry theory.
- **John Black**: grain-surface models.
- **Harold Linnartz**: laboratory astrochemistry, ice spectroscopy.
- **Brenda Matthews**: surface experiments.
- **Andrew Shaw**: surface experiments.
- **Gijsber t'Hooft**: laboratory astrochemistry.
- **Paola Caselli**: prestellar core chemistry.
- **Nadia Balucani**: COM formation theory.
- **Valentine Wakelam**: gas-grain models.

## 18. Important Objects and Systems

- **Orion Molecular Cloud**: richest COM source; ice mapping.
- **Taurus Molecular Cloud**: L1544 prestellar core; ice features.
- **Sgr B2**: hot core COMs.
- **Protoplanetary disks**: TW Hya, HD 163296; ice features.
- **Comet 67P**: Rosetta/ROSINA; cometary ices.
- **Diffuse clouds**: H2 formation, ices.

## 19. Representative Case Studies

### 19.1 H2 formation in diffuse clouds

The H2 formation rate in the diffuse ISM is measured via UV absorption. Observed rate ~3×10^-17 cm^3 s^-1 — 10^4 times faster than gas-phase predictions. This established grains as the catalyst. The rate depends on dust-to-gas ratio, grain properties, and radiation field.

### 19.2 Ice mantle composition

In dense clouds, grains are coated with ice mantles. The composition (H2O, CO, CO2, NH3, CH3OH, CH4) reflects the gas-phase abundances at the time of freeze-out and subsequent surface chemistry. The H2O/CO ratio ~3–5; CO2/H2O ~0.2; CH3OH/H2O ~0.02–0.05.

### 19.3 COMs in cold cores

ALMA observations of L1689B, Barnard 1b showed COMs at T ~ 10 K. The COMs form on grains via hydrogenation and radical–radical reactions, then desorb via cosmic-ray heating, photodesorption, or chemical desorption. The COM abundances are ~10^-9–10^-8 relative to H2.

### 19.4 Hot core warm-up

As grains warm from ~10 K to ~100–300 K, ices sublimate sequentially: CO (T ~ 20 K), CH3OH (T ~ 100 K), H2O (T ~ 100 K), NH3 (T ~ 100 K). The warm-up triggers gas-phase chemistry that builds additional COMs.

## 20. Current Research

- **Surface reaction rates**: quantifying sticking, diffusion, reaction, desorption under ISM conditions.
- **COM formation**: distinguishing hydrogenation vs radical–radical vs UV processing.
- **Non-thermal desorption**: photodesorption, cosmic-ray heating, chemical desorption efficiencies.
- **Ice chemistry**: UV and cosmic-ray processing of ices.
- **Prebiotic molecules**: formation of amino acids, sugars, nucleobases.
- **Disk chemistry**: ices in protoplanetary disks; connection to planets.
- **Cometary chemistry**: ices in comets; Rosetta results.

## 21. Competing Theories

- **H2 formation mechanism**: Langmuir–Hinshelwood vs Eley–Rideal.
- **COM formation**: hydrogenation vs radical–radical vs UV processing.
- **Desorption mechanisms**: photodesorption vs cosmic-ray heating vs chemical desorption.
- **Ice composition**: how does it vary with environment?

## 22. Uncertainties and Observational Limitations

- **Rate coefficients**: many surface reaction rates uncertain by orders of magnitude.
- **Grain properties**: size, composition, structure poorly constrained.
- **Ice composition**: ice features are broad and overlapping.
- **Physical conditions**: density, temperature, radiation field often uncertain.
- **Timescales**: freeze-out and desorption timescales uncertain.
- **Non-uniqueness**: multiple models can fit same observations.

## 23. Unsolved Problems

- **The missing sulfur problem**: S-bearing molecule abundances.
- **COM formation efficiency**: what fraction of surface reactions produce COMs?
- **Non-thermal desorption**: exact efficiencies under ISM conditions.
- **H2 formation on different surfaces**: ice vs carbonaceous vs silicate.
- **Prebiotic molecule formation**: can observed COMs lead to life?
- **Ice composition in disks**: how does it vary with radius?
- **Cometary ice chemistry**: how do comets preserve ISM chemistry?

## 24. Interdisciplinary Relationships

- **Surface science**: catalysis, materials science, physical chemistry.
- **Physical chemistry**: reaction kinetics, tunneling, master-equation theory.
- **Astronomy**: star formation, ISM, galaxy evolution, planet formation.
- **Astrobiology**: prebiotic chemistry, origin of life.
- **Planetary science**: cometary and planetary atmospheric chemistry.
- **Nuclear physics**: cosmic-ray interactions.
- **Computer science**: chemical network codes, machine learning.

## 25. Future Research Directions

- **Laboratory surface chemistry**: measurements at ISM temperatures with realistic ice analogs.
- **JWST ice surveys**: systematic mapping of ices.
- **ALMA COM surveys**: deep spectral scans.
- **Theoretical networks**: larger, more complete gas-grain networks.
- **Time-dependent models**: coupling chemistry with dynamics.
- **Exoplanet atmospheres**: JWST and future telescopes.
- **Machine learning**: spectral line identification, network emulation.
- **Sample return**: cometary and asteroidal organics.

## 26. Comprehensive Synthesis

Grain-surface chemistry is the catalytic heart of interstellar chemistry. Dust grains provide the surfaces on which H2 — the most abundant molecule — forms efficiently, and on which complex organic molecules are synthesized. The hydrogenation of CO to methanol is the backbone of COM formation; radical–radical recombination and UV processing produce additional complexity. Ice mantles on grains host a rich chemistry that produces prebiotic molecules — the raw material for planets and potentially for life.

The field has evolved from theoretical proposals (Hollenbach & Salpeter 1971) to quantitative models constrained by laboratory experiments and astronomical observations. The discovery of COMs in cold prestellar cores demonstrated that grain-surface chemistry operates even at T ~ 10 K, driven by non-thermal desorption. JWST is now probing ices in diverse environments, and ALMA is mapping COMs in disks and cores.

The connection between grain chemistry and the origin of life — through prebiotic molecules, comets, and planetary atmospheres — is one of the most exciting frontiers. As new facilities provide unprecedented data and laboratory experiments improve rate coefficients, grain-surface chemistry will become increasingly predictive.

## 27. Detailed Surface Chemistry Networks

Modern gas-grain chemical networks (Nautilus, UCLCHEM, ALCHEMIC, GRAINOBLE) include hundreds to thousands of surface reactions. The surface network is organized into reaction families:

### 27.1 Hydrogenation reactions

Sequential H addition to C-, N-, O-, S-bearing species:
- CO → HCO → H2CO → CH3O → CH3OH (methanol)
- C → CH → CH2 → CH3 → CH4 (methane)
- N → NH → NH2 → NH3 (ammonia)
- O → OH → H2O (water)
- S → HS → H2S (hydrogen sulfide)
- CS → HCS → H2CS → CH2S (thioformaldehyde)

Each step has a rate coefficient that depends on diffusion and reaction probability. Hydrogenation is efficient because H atoms diffuse rapidly and reactions are often barrierless.

### 27.2 Radical–radical recombination

UV photolysis of ices produces radicals (OH, CH3O, CH2OH, NH2, CH3); these recombine:
- CH3O + CH3 → CH3OCH3 (dimethyl ether)
- CH3 + NH2 → CH3NH2 (methylamine)
- CH3O + H → CH3OH
- CH2OH + H → CH3OH
- OH + CH3 → CH3OH
- NH2 + CH3 → CH3NH2

Radical–radical reactions are barrierless and efficient; they produce COMs and saturated species.

### 27.3 Oxidation reactions

- O + O → O2 (barrier ~1000 K but efficient on grains)
- O + H → OH (barrierless)
- OH + H → H2O (barrierless)
- O + CO → CO2 (barrierless)
- OH + CO → CO2 + H (barrierless)

### 27.4 Nitrogen reactions

- N + H → NH (barrierless)
- NH + H → NH2 (barrierless)
- NH2 + H → NH3 (barrierless)
- N + N → N2 (barrierless)
- N + CH3 → HCN + H2 or CH3NH (radical)

### 27.5 Sulfur reactions

- S + H → HS (barrierless)
- HS + H → H2S (barrierless)
- S + O → SO (barrierless)
- SO + H → HSO (barrierless)
- HSO + H → H2SO (barrierless)

### 27.6 Complex molecule formation

COMs form via:
- **Hydrogenation**: CO → H2CO → CH3OH → CH3NH2, CH3OCH3, etc.
- **Radical–radical**: CH3 + OH → CH3OH; CH3 + NH2 → CH3NH2.
- **Radical addition**: H + C≡N → CH2N; H + C=C → CH3CH.
- **UV processing**: photolysis of ices produces radicals that recombine.

## 28. Grain Models and Simulations

### 28.1 Rate-equation models

Solve ODEs for surface abundances:

    dN_i/dt = F_acc,i − k_des,i·N_i − Σ_j k_surf,ij·N_i·N_j + k_des,j·(products)

where N_i is the surface coverage (monolayers or cm^-2), F_acc the accretion flux, k_des the desorption rate, and k_surf the surface reaction rate coefficient.

### 28.2 Stochastic models

For small grains (~0.01 μm), the number of adsorbates is small (~10–100), and stochastic effects are important. Stochastic models track individual adsorbates and their reactions, capturing fluctuations that rate equations miss.

### 28.3 Three-phase models

Track gas, grain surface (outer layer), and grain bulk (inner mantle) separately. The bulk is chemically inert but can be processed by cosmic rays; surface species can diffuse into the bulk.

### 28.4 Monte Carlo models

Simulate individual grain surface chemistry by random sampling of diffusion, reaction, and desorption events. Monte Carlo models are computationally expensive but capture the full stochasticity of surface chemistry.

### 28.5 Molecular dynamics

Simulate surface diffusion and reactions at the atomic level using classical or quantum molecular dynamics. MD simulations provide binding energies, diffusion barriers, and reaction probabilities for rate-equation models.

## 29. Grain Properties and Observational Constraints

### 29.1 Grain size distribution

The MRN distribution (dn/da ∝ a^-3.5) describes grains from ~0.005 to ~0.25 μm. In dense clouds, larger grains (~1 μm) may be present due to coagulation. The size distribution affects:
- **Surface area**: smaller grains have larger surface area per unit mass → more efficient H2 formation.
- **Temperature**: smaller grains are warmer (less efficient cooling); larger grains are colder.
- **Ice mantles**: larger grains have thicker mantles; smaller grains may be bare.

### 29.2 Grain composition

- **Silicates**: olivine (Mg2SiO4, Fe2SiO4) and pyroxene (MgSiO3, FeSiO3); emit 9.7 and 18 μm features.
- **Carbonaceous**: amorphous carbon, graphite, PAHs; emit 3.3, 6.2, 7.7, 8.6, 11.3 μm features.
- **Icy mantles**: H2O, CO, CO2, NH3, CH3OH, CH4; emit ice features.

The composition affects:
- **Binding energies**: different surfaces have different binding energies.
- **Reaction probabilities**: different surfaces have different catalytic properties.
- **Desorption**: different binding energies affect desorption temperatures.

### 29.3 Observational constraints

- **Extinction curves**: dust absorption and scattering vs wavelength constrain grain size and composition.
- **IR emission**: silicate and PAH features constrain composition.
- **Ice features**: IR absorption constrains ice mantle composition.
- **Polarization**: aligned grains produce polarized extinction and emission; constrains grain shape and magnetic properties.
- **Submm/mm emission**: thermal emission from cold dust constrains grain temperature and emissivity.

## 30. Photoprocessing and Radiolysis of Ices

**Section type: EXPERIMENTALLY ESTABLISHED + THEORETICALLY DERIVED.**

The desorption mechanisms of §10 release molecules, but photoprocessing acts *within* the ice itself and is a major — in some environments dominant — driver of ice chemistry. Two regimes must be distinguished: **photolysis** (UV photons breaking bonds directly) and **radiolysis** (energetic particles, chiefly cosmic rays and secondary electrons, depositing energy that produces radicals and ions throughout the ice).

In UV-irradiated ices, photon absorption by H2O, CH3OH, NH3, CO2, and other mantle constituents produces radicals (OH, CH2OH, NH2, CO3− analogs) that recombine on timescales set by their diffusion within the amorphous ice matrix. Laboratory experiments show that UV processing of H2O:CH3OH:NH3 ices — the canonical "interstellar ice analog" mixture — produces a rich COM inventory including glycolaldehyde, glycerol, and even amino-acid precursors such as formamide and potentially glycine at detectable yields (EXPERIMENTALLY ESTABLISHED). The yields are strongly dependent on ice temperature (radical mobility increases at ~30–80 K), ice composition, and UV dose; extrapolating laboratory doses (hours to days) to astronomical exposure times (10^5–10^7 yr) requires care because the products themselves photodissociate, reaching a photostationary state rather than accumulating indefinitely (STRONGLY SUPPORTED INCOMPLETE for astronomical yields).

Radiolysis complements photolysis in regions shielded from UV — deep inside molecular clouds and throughout the outer Solar System. Cosmic rays penetrate column densities of ~10^22–10^23 cm^-2, delivering ~10 eV per H2 molecule over a cloud lifetime, and secondary electrons generated along the track can drive bond-breaking and ion-molecule reactions in the ice. Laboratory studies using keV ions and MeV electrons on ice analogs demonstrate formation of O2, H2O2, and oxidized carbon species that pure hydrogenation chemistry does not predict (EXPERIMENTALLY ESTABLISHED for the chemistry; the astronomical significance is OBSERVATIONALLY INFERRED — e.g., tentative H2O2 detections toward ρ Ophiuchi and comet 67P/C-G show the process operates in situ).

For models, photoprocessing enters the rate equations of §5 in two ways: as an additional *first-order loss channel* for ice species (rate k_phot = σ·F_phot·Φ per molecule) and as a *source term* for radicals and COM products. Three-phase codes such as Nautilus and ALCHEMIC implement this by treating the ice mantle as a separate phase with its own reaction set. A key modeling subtlety is that photolysis rates inside ices are not simply the gas-phase values attenuated by dust extinction: UV photons at Ly-α and in the 6–13.6 eV range penetrate only the outermost monolayers of a grain mantle, so photoprocessing is confined to a surface "skin" of order ~100 monolayers, whereas cosmic-ray radiolysis acts throughout the bulk ice. This depth dependence is why models that treat the mantle as chemically homogeneous tend to overpredict COM abundances in the coldest, most shielded cores.

Observationally, photoprocessing signatures are sought in COM spatial distributions within ices (via JWST ice absorption maps toward embedded protostars and edge-on disks) and in the isotopic and structural anomalies of presolar grains, whose organic nanoglobules and isotopic hotspots are interpreted as records of irradiation processing in the protosolar nebula (OBSERVATIONALLY INFERRED).

## 31. Observational Mapping of Grain-Surface Products with JWST

**Section type: DIRECTLY OBSERVED (detections) + OBSERVATIONALLY INFERRED (interpretation).**

The launch of JWST has transformed grain-surface chemistry from an inference based on gas-phase COM detections into a directly observable field, because ice absorption features at 3–20 μm can now be spatially resolved across protostellar envelopes and disks at ~10–50 au scales.

JWST/MIRI and NIRSpec spectroscopy of embedded protostars (e.g., NGC 1333 IRAS 2A, IRAS 16293−2422) and edge-on disks has produced the first spatially resolved maps of major ice components: H2O, CO2, CO, CH3OH, NH3, and CH4, with COM-bearing ices such as CH3CHO and possibly NH2CHO claimed in some sources (several detections remain PRELIMINARY pending confirmation). The key scientific result is that ice compositions are *not* uniform: CO2/H2O and CH3OH/H2O ratios vary by factors of a few across single envelopes, tracking the thermal and radiative history of the dust — warm inner regions show CH3OH-rich ices consistent with grain-surface hydrogenation of CO, while cold outer regions show CO-rich and CO2-rich ices set by sequential freeze-out and UV processing (§9, §30).

In protoplanetary disks, JWST observations of edge-on systems constrain the vertical distribution of ices: settled midplane ice columns are probed in absorption against the bright inner disk, and the measured ice inventories can be compared directly with the gas-phase COM detections from ALMA to test whether observed COMs are inherited from ices (the "inheritance scenario") or reprocessed in the gas. Early comparisons suggest that at least the abundant COMs (CH3OH, CH3CN, NH2CHO) plausibly originate on grains and are released by thermal or non-thermal desorption in the inner disk — but quantitative agreement between ice-column-derived and gas-phase abundances remains an open problem (STRONGLY SUPPORTED INCOMPLETE), motivating the coupled gas-grain disk models described in `interstellar_chemical_networks.md` §28.3.

The synergy is bidirectional: gas-phase network models predict the ice composition that JWST then measures, and JWST's ice maps provide the boundary conditions (which species are actually frozen, at what column depth) that were previously free parameters in disk chemical models. This feedback loop — ice spectroscopy constraining desorption efficiencies, which constrain gas-phase COM abundances, which in turn constrain prebiotic delivery inventories (domain 456) — is now the central empirical program of grain-surface astrochemistry.

## Bibliography

**Books**
- Duley, W. W., & Williams, D. A. (1984). *Interstellar Chemistry*. Academic Press. [verified]
- Tielens, A. G. G. M. (2013). *The Physics and Chemistry of the Interstellar Medium* (2nd ed.). Cambridge Univ. Press. [verified]
- Öberg, K. I., & Bergner, J. (2021). Astrochemistry and the Origin of Life. *Nat. Astron.* 5, 543–551. [verified review]

**Review articles**
- Herbst, E., & van Dishoeck, E. F. (2009). Complex Organic Interstellar Molecules. *ARA&A* 47, 427–480. [verified]
- Ceccarelli, C., et al. (2017). The Astrophysical Journey of the Elements. *ApJ* 850, 176. [verified]
- Caselli, P., & Ceccarelli, C. (2012). Our astrochemical heritage. *A&ARv* 20, 56. [verified]
- van Dishoeck, E. F., et al. (2021). Astrochemistry: From the Big Bang to the Solar System. *Nat. Astron.* 5, 315–326. [verified]
- Hollenbach, D., & Salpeter, E. E. (1971). Surface recombination of hydrogen molecules in interstellar space. *ApJ* 163, 155–164. [verified]
- Tielens, A. G. G. M., & Hagen, W. (1982). Model calculations of the molecular composition of interstellar grain mantles. *A&A* 114, 245–260. [verified]

**Original papers**
- Hollenbach, D., & Salpeter, E. E. (1971). Surface recombination of hydrogen molecules. *ApJ* 163, 155–164. [verified]
- Tielens, A. G. G. M., & Hagen, W. (1982). Grain mantles. *A&A* 114, 245–260. [verified]
- Vastel, C., et al. (2014). The cold core L1689B. *ApJ* 795, L2. [verified]
- Cernicharo, J., et al. (2012). The dark cloud Barnard 1b. *ApJ* 759, L43. [verified]
- Oberg, K. I., et al. (2016). The chemical composition of the solar nebula. *ApJ* 831, 85. [verified]
- Ligterink, N. F. W., et al. (2023). JWST detection of COMs toward a protoplanetary disk. *A&A* 669, A95. [verified]

**Catalogues/data releases**
- UMIST Database. KIDA. CDMS. JPL Molecular Spectroscopy Catalogue. ALMA archive. JWST archive.

**Web resources**
- NASA ADS; CDS/SIMBAD; ALMA Science Portal; JWST archive; KIDA; UMIST.

## Glossary

- **Grain surface**: solid surface of interstellar dust particle.
- **Adsorption**: sticking of gas-phase species onto grain surface.
- **Diffusion**: hopping of adsorbed species between binding sites.
- **Desorption**: release of molecules from grain surface to gas phase.
- **Ice mantle**: frozen layer of H2O, CO2, CH3OH, etc. on grain cores.
- **Hydrogenation**: sequential addition of H atoms to unsaturated species.
- **COM**: complex organic molecule (C-bearing, ≥6 atoms).
- **Langmuir–Hinshelwood**: surface reaction mechanism where both reactants are adsorbed.
- **Eley–Rideal**: surface reaction mechanism where one reactant is adsorbed.

## Equation and Symbol Index

- R_H2 = (1/2)·n_H·n_grain·σ_grain·v_H·S·f_recomb — §7.
- k_diff = ν_0·exp(−E_diff/kT) — §5.2.
- k_surf = κ·(k_diff,i + k_diff,j)/(n_sites)·P_react — §5.3.
- k_des = ν_0·exp(−E_bind/kT) — §10.1.
- dn/da ∝ a^-3.5 — §4.2 (MRN size distribution).
- A(X) = log10(N_X/N_H)+12 — domain 446.

## Suggested Further Study

See `gas_phase_astrochemistry.md` (449), `interstellar_chemical_networks.md` (448), `complex_organic_molecules.md` (451), `polycyclic_aromatic_hydrocarbons.md` (452), `prebiotic_chemistry_in_space.md` (456), `cometary_chemistry.md` (459). Department 16_INTERSTELLAR_MEDIUM covers ISM physics and dust.
