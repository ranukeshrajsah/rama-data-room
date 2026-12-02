---
domain_id: AA-12-196
title: Exoplanet Interiors and Composition — Mass–Radius Relations, Internal Structure, and Bulk Composition
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: subagent-exoplanets
keywords: [exoplanet interiors, mass-radius relation, planetary composition, core-mantle, equation of state, internal structure, atmospheric escape]
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/12_EXOPLANETS/exoplanet_interiors_and_composition.md
document_type: document
last_reviewed: 2026-11-24
---

# Exoplanet Interiors and Composition — Mass–Radius Relations, Internal Structure, and Bulk Composition

## Abstract

Exoplanet interiors determine a planet's bulk composition, thermal evolution, magnetic field, and habitability. With only mass and radius measured for most planets, interior structure must be inferred through mass–radius relations, equation-of-state models, and formation theory. This treatise covers the mass–radius diagram and its degeneracies, the internal structure of rocky planets (iron core, silicate mantle, water layer), gas giants (H/He envelope, heavy-element core), and intermediate planets (sub-Neptunes, super-Earths), the equations of state for planetary materials, atmospheric escape and mass loss, tidal heating and internal heat sources, magnetic field generation, and the compositional inferences drawn from density measurements. It synthesizes results from Kepler, TESS, RV follow-up, and atmospheric spectroscopy to constrain the diversity of planetary interiors.

## 1. Definition and Scope

Exoplanet interiors concern the internal structure, composition, and thermal state of planets. For most exoplanets, only mass (M_p) and radius (R_p) are measured; density ρ = 3M_p/(4πR_p³) provides a first-order constraint on bulk composition. Interior models then infer the detailed structure (core, mantle, envelope) by solving the equations of hydrostatic equilibrium, mass conservation, and energy transport.

This treatise covers the mass–radius relation, internal structure models for different planet types, equations of state, atmospheric escape, tidal heating, and magnetic fields. It complements the atmospheric spectroscopy treatise (AA-12-195) and the formation treatise (AA-12-204).

## 2. Historical Origins

- **Solar system analogs:** interior models for Earth, Jupiter, and ice giants (e.g., PREM for Earth, Guillot for Jupiter) provided the framework for exoplanet interiors.
- **First exoplanet densities:** 51 Peg b's mass (~0.47 M_J) and radius (~1.2 R_J) gave a density ~0.6 g/cm³ — clearly a gas giant. HD 209458 b's transit radius (~1.35 R_J) confirmed its gas-giant nature.
- **Rocky exoplanets:** Kepler-10 b (Batalha et al. 2011) was the first rocky exoplanet with a measured mass and radius; its density (~8.8 g/cm³) indicated an Earth-like iron–silicate composition.
- **Radius valley:** Fulton et al. (2017) discovered the bimodal radius distribution separating rocky super-Earths (~1.3 R_⊕) from volatile-rich sub-Neptunes (~2.4 R_⊕) — the first major compositional dichotomy in exoplanet interiors.
- **Water worlds:** Kepler-138 d's low density (~1.9 g/cm³) suggested a water-rich composition (Jontof-Hutter et al. 2015); K2-18 b's density (~2.7 g/cm³) is consistent with a water ocean or thick H/He envelope.

## 3. Fundamental Physical Principles

### 3.1 The mass–radius relation

The mass–radius (M–R) relation is the primary diagnostic of bulk composition. For a uniform-density planet, R ∝ M^{1/3}; for differentiated planets, the relation depends on the equation of state and internal structure. Key regimes:

- **Rocky planets (M ≲ 10 M_⊕):** R ∝ M^{0.27–0.3} for Earth-like compositions; compression increases with mass, flattening the relation. An Earth-mass planet with Earth composition has R ≈ R_⊕; a 10 M_⊕ planet with Earth composition has R ≈ 1.5–1.8 R_⊕.
- **Gas giants (M ≳ 50 M_⊕):** R ∝ M^{0.1–0.2} for Jupiter-like composition; degeneracy with age and irradiation. Jupiter's radius is roughly constant for M ≳ 0.5 M_J due to electron degeneracy pressure.
- **Ice giants (Uranus/Neptune-like):** intermediate between rocky and gas giants; H/He envelope over icy/rocky core.

The M–R relation is degenerate: a planet with a thick H/He envelope and a rocky core can have the same density as a water-rich planet with a small core. Breaking this degeneracy requires atmospheric spectroscopy, formation models, or additional constraints (e.g., TTVs for multiple planets).

### 3.2 Internal structure equations

The structure of a planet is described by four differential equations:

1. **Hydrostatic equilibrium:** dP/dr = −G m(r) ρ(r)/r²
2. **Mass conservation:** dm/dr = 4π r² ρ(r)
3. **Energy transport:** dT/dr = −(3κ ρ L)/(16π σ r² T³) (radiative) or dT/dr = ∇_ad T/P (convective)
4. **Energy generation:** dL/dr = 4π r² ρ ε(r)

where P is pressure, T is temperature, ρ is density, m(r) is enclosed mass, κ is opacity, L is luminosity, σ is Stefan–Boltzmann constant, and ε is energy generation rate.

These equations are integrated from the center (r = 0) to the surface (r = R_p), with boundary conditions at the surface (P = P_surf, T = T_eff) and center (m = 0). The equation of state P(ρ, T, composition) closes the system.

### 3.3 Equations of state

Planetary interiors span enormous pressure ranges: Earth's center ~360 GPa, Jupiter's center ~4 TPa, super-Earths ~1–10 TPa. The equation of state (EOS) relates pressure, density, and temperature for each material:

- **Rocky materials:** silicates (MgSiO₃, SiO₂), iron (Fe), and their high-pressure phases (bridgmanite, post-perovskite, iron alloys). EOS from shock-wave experiments and ab initio calculations (e.g., DFT, ANEOS).
- **Ices:** H₂O, NH₃, CH₄ ices at high pressure form superionic phases; relevant for water worlds and ice giants.
- **H/He envelope:** hydrogen and helium at megabar pressures; EOS from laboratory experiments (e.g., Z-machine) and ab initio calculations; relevant for gas giants and sub-Neptunes.
- **Metallic hydrogen:** at pressures >~1.4 Mbar, hydrogen becomes metallic; relevant for Jupiter-mass planets.

The choice of EOS significantly affects inferred compositions; different EOS models can yield factor-of-2 differences in inferred water fractions.

## 4. Internal Structure of Different Planet Types

### 4.1 Rocky planets (super-Earths, Earth-mass)

Rocky planets are differentiated into an iron core, silicate mantle, and possibly a water/volatile layer. The core mass fraction (CMF) is inferred from the planet's mass and radius:

- **Earth:** CMF ≈ 0.32, density 5.51 g/cm³.
- **Mercury:** CMF ≈ 0.7, density 5.43 g/cm³ (iron-rich).
- **Mars:** CMF ≈ 0.2, density 3.93 g/cm³.
- **Exoplanet examples:** Kepler-10 b (density ~8.8 g/cm³ → CMF ~0.5–0.7, iron-rich); LHS 1140 b (density ~7 g/cm³ → Earth-like); TRAPPIST-1 planets (densities ~4–6 g/cm³ → rocky with possible water).

The mass–radius relation for rocky planets is relatively tight: planets with Earth-like composition follow R ≈ R_⊕ (M/M_⊕)^{0.27} for M ≲ 10 M_⊕. Deviations from this relation indicate water, iron enrichment, or H/He envelopes.

### 4.2 Sub-Neptunes and mini-Neptunes

Sub-Neptunes (1.5–4 R_⊕, ~5–20 M_⊕) are the most common exoplanet type. Their densities (~1–3 g/cm³) are too low for pure rock but too high for pure gas giant. Possible compositions:

- **Rocky core + H/He envelope:** a ~5–10 M_⊕ rocky core with a ~1–5% H/He envelope by mass can reproduce observed radii.
- **Water world:** a rocky core with a thick water layer (H₂O, possibly superionic) can produce similar densities.
- **Gas dwarf:** a more massive H/He envelope over a smaller core.

The degeneracy between these compositions is the "sub-Neptune composition problem." Atmospheric spectroscopy (detecting H₂O, CH₄, CO₂) can break it: a H/He-dominated atmosphere implies a gas dwarf, while a high-metallicity atmosphere implies a water world or evaporated core.

### 4.3 Gas giants (hot and cold Jupiters)

Gas giants have H/He envelopes comprising ~70–90% of their mass. Their radii are determined by electron degeneracy pressure and thermal evolution:

- **Jupiter:** R ≈ 11.2 R_⊕, M ≈ 318 M_⊕, density ~1.33 g/cm³.
- **Hot Jupiters:** inflated radii (R ≈ 1.2–1.8 R_J) due to stellar irradiation; the inflation mechanism ( Ohmic dissipation, kinetic heating, enhanced opacity) is CONTESTED.
- **Cold Jupiters:** radii ~1 R_J; density increases with mass.

The M–R relation for gas giants shows a "Jupiter radius maximum" around 1–2 M_J; more massive planets (brown dwarfs) contract. Irradiation can inflate radii by ~20–50%.

### 4.4 Ice giants and intermediate planets

Ice giants (Uranus, Neptune analogs) have H/He envelopes over icy/rocky cores. Intermediate planets (2–6 R_⊕, 10–50 M_⊕) span the transition between sub-Neptunes and gas giants. Their compositions are poorly constrained; possible scenarios include:

- **Rocky core + thick H/He envelope** (gas dwarf)
- **Icy core + thin H/He envelope** (ice giant analog)
- **Water-rich planet** with superionic water layer

## 5. Atmospheric Escape and Mass Loss

Atmospheric escape is a key process shaping exoplanet interiors:

- **Photoevaporation:** high-energy stellar photons (XUV) heat the upper atmosphere, driving hydrodynamic escape. Important for close-in planets (P ≲ 100 days) and small planets; can strip H/He envelopes from sub-Neptunes, transforming them into rocky super-Earths — a proposed explanation for the radius valley.
- **Core-powered mass loss:** the planet's internal heat drives convection that can remove the envelope; important for intermediate-mass planets.
- **Roche-lobe overflow:** for very close-in planets, the planet's Roche lobe can overflow, leading to mass transfer.
- **Jeans escape:** for small planets with low gravity, thermal escape can remove light atoms/molecules.

Atmospheric escape rates depend on stellar XUV flux, planetary mass, radius, and atmospheric composition. The radius valley (Fulton et al. 2017) is likely shaped by photoevaporation: planets below ~1.8 R_⊕ lose their H/He envelopes and become rocky, while planets above retain them.

## 6. Internal Heat Sources

Planetary interiors are heated by several processes:

- **Stellar irradiation:** external heating dominates for close-in planets.
- **Internal heat:** primordial heat from formation, radioactive decay (K, U, Th), tidal heating (for eccentric or close-in planets), and Ohmic dissipation (for magnetic planets).
- **Tidal heating:** gravitational interactions with the star or other planets can dissipate orbital energy as heat; important for hot Jupiters (e.g., HD 209458 b) and moons.
- **Ohmic dissipation:** magnetic fields in the atmosphere interact with winds, dissipating energy as heat; proposed mechanism for hot-Jupiter inflation.

Internal heat affects the planet's thermal evolution, radius inflation, and atmospheric composition (outgassing).

## 7. Magnetic Fields and Dynamics

Planetary magnetic fields are generated by dynamo action in conductive interiors (metallic hydrogen in gas giants, liquid iron in rocky planets). Magnetic fields affect:

- **Atmospheric escape:** magnetic fields can protect atmospheres from stellar wind erosion or enhance escape through polar cusps.
- **Star–planet interactions:** magnetic interactions between star and planet can produce radio emission and affect orbital evolution.
- **Habitability:** magnetic fields may protect surface life from stellar wind and cosmic rays.

Direct detection of exoplanet magnetic fields is very challenging; indirect signatures include radio emission (e.g., from electron cyclotron maser instability) and auroral emission.

## 8. Major Results and Systems

- **Kepler-10 b:** first rocky exoplanet with measured mass and radius; density ~8.8 g/cm³ → iron-rich composition.
- **Kepler-138 d:** density ~1.9 g/cm³ → water world candidate.
- **K2-18 b:** density ~2.7 g/cm³ → water ocean or thick atmosphere.
- **TRAPPIST-1 planets:** densities ~4–6 g/cm³ → rocky with possible water; TTV masses constrain compositions.
- **WASP-39 b:** JWST spectrum shows solar-metallicity H/He atmosphere with clouds.
- **GJ 1214 b:** featureless spectrum → high metallicity or thick clouds.
- **HAT-P-11 b:** density ~1.6 g/cm³ → sub-Neptune with H/He envelope.
- **55 Cnc e:** density ~6.7 g/cm³ → rocky with possible diamond/graphite (CONTESTED).

## 9. Current Research and Future Directions

- **JWST:** atmospheric spectroscopy is constraining compositions of transiting planets; emission spectra of directly imaged planets provide additional constraints.
- **Mass–radius refinement:** Gaia DR4/DR5 will provide improved stellar radii, refining planet radii and densities.
- **Interior models:** new EOS for high-pressure ices and H/He; machine-learning emulators for fast interior modeling.
- **Formation models:** connecting observed compositions to formation locations and migration histories.
- **Tidal heating:** JWST phase curves constrain tidal heating in eccentric systems.

## 10. Unsolved Problems

- The composition of sub-Neptunes (H/He vs. water vs. rock) — CONTESTED; atmospheric spectroscopy is helping but not definitive.
- The inflation mechanism of hot Jupiters — CONTESTED (Ohmic dissipation, kinetic heating, enhanced opacity).
- The occurrence of water worlds — STRONGLY SUPPORTED INCOMPLETE.
- The role of magnetic fields in atmospheric escape and habitability — STRONGLY SUPPORTED INCOMPLETE.

## 11. Interdisciplinary Relationships

Interiors connect to planetary formation (accretion, migration), atmospheric science (escape, outgassing), geophysics (dynamo, tectonics), and astrobiology (habitability, biosignatures). Interior models are constrained by mass–radius data and atmospheric spectroscopy, and they inform formation models.

## 12. Interior Structure Modeling in Detail

### 12.1 The four structure equations

The structure of a planet is described by four coupled differential equations:

1. **Hydrostatic equilibrium:** dP/dr = −G m(r) ρ(r)/r²
2. **Mass conservation:** dm/dr = 4π r² ρ(r)
3. **Energy transport:** dT/dr = −(3κ ρ L)/(16π σ r² T³) (radiative) or dT/dr = ∇_ad T/P (convective)
4. **Energy generation:** dL/dr = 4π r² ρ ε(r)

where P is pressure, T is temperature, ρ is density, m(r) is enclosed mass, κ is opacity, L is luminosity, σ is Stefan–Boltzmann constant, and ε is energy generation rate.

### 12.2 Boundary conditions

- **Center:** m(0) = 0; L(0) = 0; P(0) = P_c; T(0) = T_c.
- **Surface:** P(R) = P_surf; T(R) = T_eff; ρ(R) = ρ_surf.

### 12.3 Integration

The equations are integrated from center to surface using Runge–Kutta or similar methods. The equation of state P(ρ, T, composition) closes the system.

### 12.4 Interior structure codes

- **ExoPlex:** fast interior model for rocky planets.
- **MESA:** stellar evolution code adapted for planets.
- **CMS (Concentric MacLaurin Spheroids):** for rapidly rotating planets.
- **MAGIC:** magnetohydrodynamic interior models.

## 13. Equations of State in Detail

### 13.1 Rocky materials

- **Silicates:** MgSiO₃ (perovskite, post-perovskite), SiO₂; EOS from shock-wave experiments and ab initio calculations.
- **Iron:** Fe and Fe alloys; EOS from DAC experiments and DFT.
- **High-pressure phases:** bridgmanite, post-perovskite, iron alloys.

### 13.2 Ices

- **H₂O:** ice Ih, II, III, V, VI, VII, X; superionic phases at high P–T.
- **NH₃:** ammonia ices; relevant for icy planets.
- **CH₄:** methane ices; relevant for ice giants.

### 13.3 H/He envelope

- **Hydrogen:** molecular H₂ at low pressure; metallic H at >~1.4 Mbar.
- **Helium:** He at various pressures.
- **EOS:** from laboratory experiments (Z-machine) and ab initio calculations.

### 13.4 EOS uncertainties

Different EOS models can yield factor-of-2 differences in inferred water fractions and core masses. The choice of EOS is a major source of systematic uncertainty.

## 14. Atmospheric Escape and Mass Loss in Detail

### 14.1 Photoevaporation

High-energy stellar photons (XUV) heat the upper atmosphere, driving hydrodynamic escape. The mass-loss rate depends on:
- Stellar XUV flux
- Planetary mass and radius
- Atmospheric composition
- Magnetic field

Photoevaporation is most important for close-in planets (P ≲ 100 days) and small planets; can strip H/He envelopes from sub-Neptunes, transforming them into rocky super-Earths.

### 14.2 Core-powered mass loss

The planet's internal heat drives convection that can remove the envelope. Important for intermediate-mass planets; depends on core mass and envelope fraction.

### 14.3 Roche-lobe overflow

For very close-in planets, the planet's Roche lobe can overflow, leading to mass transfer. Important for ultra-short-period planets.

### 14.4 Jeans escape

For small planets with low gravity, thermal escape can remove light atoms/molecules. Important for Mars-mass planets and moons.

## 15. Tidal Heating and Internal Heat

### 15.1 Tidal dissipation

Gravitational interactions with the star or other planets dissipate orbital energy as heat. Tidal heating is important for:
- Hot Jupiters (e.g., HD 209458 b)
- Eccentric planets
- Moons (e.g., Europa, Enceladus)

### 15.2 Radiogenic heating

Radioactive decay of K, U, Th produces heat; important for rocky planets and moons. Earth's internal heat is ~50% radiogenic.

### 15.3 Ohmic dissipation

Magnetic fields in the atmosphere interact with winds, dissipating energy as heat. Proposed mechanism for hot-Jupiter inflation.

### 15.4 Primordial heat

Residual heat from formation and differentiation; important for young planets.

## 16. Magnetic Fields and Dynamics

### 16.1 Dynamo action

Planetary magnetic fields are generated by dynamo action in conductive interiors:
- **Gas giants:** metallic hydrogen in the interior.
- **Rocky planets:** liquid iron in the core.

### 16.2 Magnetic field effects

- **Atmospheric escape:** magnetic fields can protect atmospheres or enhance escape through polar cusps.
- **Star–planet interactions:** magnetic interactions can produce radio emission and affect orbital evolution.
- **Habitability:** magnetic fields may protect surface life from stellar wind and cosmic rays.

### 16.3 Radio emission

Magnetized planets may emit cyclotron radiation at radio frequencies; searches are ongoing but no confirmed detections.

## 17. Interior Composition Inferences in Detail

### 17.1 Rocky planet compositions

For rocky planets, the mass–radius relation constrains the core mass fraction (CMF):

- **Earth-like:** CMF ≈ 0.32, density 5.51 g/cm³.
- **Iron-rich:** CMF ≈ 0.5–0.7, density 6–8 g/cm³ (e.g., Kepler-10 b, Mercury analogs).
- **Water-rich:** CMF ≈ 0.1–0.3 + water layer, density 2–4 g/cm³.

The mass–radius relation for rocky planets is relatively tight: R ≈ R_⊕ (M/M_⊕)^{0.27} for Earth-like composition. Deviations indicate water, iron enrichment, or H/He envelopes.

### 17.2 Sub-Neptune compositions

Sub-Neptunes (1.5–4 R_⊕) show a wide range of densities:

- **H/He envelope:** a ~5–10 M_⊕ rocky core with a ~1–5% H/He envelope by mass.
- **Water world:** a rocky core with a thick water layer (H₂O, possibly superionic).
- **Gas dwarf:** a more massive H/He envelope over a smaller core.

The degeneracy between these compositions is the "sub-Neptune composition problem." Atmospheric spectroscopy can break it: a H/He-dominated atmosphere implies a gas dwarf, while a high-metallicity atmosphere implies a water world or evaporated core.

### 17.3 Gas giant compositions

Gas giants have H/He envelopes comprising ~70–90% of their mass:

- **Jupiter:** R ≈ 11.2 R_⊕, M ≈ 318 M_⊕, density ~1.33 g/cm³.
- **Hot Jupiters:** inflated radii (R ≈ 1.2–1.8 R_J) due to stellar irradiation.
- **Cold Jupiters:** radii ~1 R_J; density increases with mass.

The M–R relation for gas giants shows a "Jupiter radius maximum" around 1–2 M_J; more massive planets (brown dwarfs) contract.

### 17.4 Ice giants and intermediate planets

Ice giants (Uranus, Neptune analogs) have H/He envelopes over icy/rocky cores. Intermediate planets (2–6 R_⊕, 10–50 M_⊕) span the transition between sub-Neptunes and gas giants.

## 18. Worked Examples of Interior Modeling

### 18.1 Earth

- Mass: 5.97×10²⁴ kg; Radius: 6,371 km; Mean density: 5.51 g/cm³.
- Core: ~32% of mass, radius ~3,500 km, density ~12 g/cm³.
- Mantle: ~67% of mass, radius ~2,900 km, density ~4.5 g/cm³.
- Crust: ~1% of mass, density ~3 g/cm³.

### 18.2 Jupiter

- Mass: 1.90×10²⁷ kg; Radius: 69,911 km; Mean density: 1.33 g/cm³.
- Core: ~10–20 M_⊕ (uncertain), radius ~0.2 R_J.
- Envelope: H/He, metallic hydrogen at depth.
- Central pressure: ~4 TPa; central temperature: ~20,000 K.

### 18.3 Kepler-10 b

- Mass: 4.6 M_⊕; Radius: 1.4 R_⊕; Density: ~8.8 g/cm³.
- Composition: iron-rich rocky planet; CMF ~0.5–0.7.
- No atmosphere detected; likely airless.

### 18.4 K2-18 b

- Mass: 8.6 M_⊕; Radius: 2.6 R_⊕; Density: ~2.7 g/cm³.
- Composition: sub-Neptune with H/He envelope or water ocean.
- Atmosphere: CH₄, CO₂ detected by JWST.

### 18.5 TRAPPIST-1 planets

- Masses: ~0.8–1.6 M_⊕; Radii: ~0.9–1.1 R_⊕; Densities: ~4–6 g/cm³.
- Composition: rocky with possible water; TTV masses constrain compositions.

## 23. Mass-Radius Relations and the Composition Inference Problem

### 23.1 The fundamental degeneracy

The mass-radius relation for exoplanets is famously degenerate: a given (M, R) point can be fit by multiple compositions because rock, ice, and gas have similar bulk densities at planetary pressures. [THEORETICALLY DERIVED] For example, a 5 Earth-mass, 2 Earth-radius planet has density ~2.5 g cm-3 - consistent with (a) a rocky core + 5 wt% H/He, (b) a water-rich world with 30 wt% H2O, or (c) an iron-poor rocky planet with a small volatile envelope. Discriminating requires either atmospheric spectroscopy (mean molecular weight, H2O/CH4 features) or dynamical constraints (TTVs for mass precision, obliquity for internal structure). [MULTI-OBSERVATION SUPPORTED]

### 23.2 The Zeng et al. (2016) mass-radius grids

Zeng et al. (2016) computed mass-radius relations for planets with pure compositions (iron, rock, water, H/He) and mixtures, providing the standard reference grid. [THEORETICALLY DERIVED] Key results: Earth-mass rocky planets have R ~ 1 Earth radius; adding 1 wt% H/He increases radius by ~10-20%; adding 10 wt% water increases radius by ~20-30% at 5 Earth masses. The grids assume thermal equilibrium and specific EOS choices; uncertainties in high-pressure ice phases and H/He EOS propagate to ~5-10% radius uncertainties. [MULTI-OBSERVATION SUPPORTED]

### 23.3 The Fulton gap and the "radius valley" constraint on composition

The radius valley at ~1.8-2.0 Earth radii (see companion treatise AA-12-206) implies that planets below the valley are predominantly rocky while those above retain H/He envelopes. [MULTI-OBSERVATION SUPPORTED] Interior models by Rogers & Seager (2010) and others show that the valley can be explained by photoevaporation stripping envelopes from planets that started with 1-10 wt% H/He. The valley's location depends on core mass: more massive cores retain envelopes to larger radii. [MULTI-OBSERVATION SUPPORTED]

## 24. Equation of State at Planetary Pressures

### 24.1 Rock EOS

Silicate rock EOS at megabar pressures is constrained by shock-compression experiments (e.g., MgSiO3 perovskite) and ab initio calculations. [DIRECTLY OBSERVED] The PREM-based models (Seager et al. 2007) assume a two-layer (core+mantle) structure; more detailed models include phase transitions (perovskite to post-perovskite at ~120 GPa, iron melting). The bulk modulus K0 ~ 100-200 GPa and its pressure derivative K0' ~ 4-6 determine compressibility. [MULTI-OBSERVATION SUPPORTED]

### 24.2 Water EOS and high-pressure ices

Water at pressures 0.1-10 Mbar exists in phases I-X: ice VII (2-20 GPa), ice X (>~70 GPa, symmetric hydrogen bonds), and superionic phases at high T. [DIRECTLY OBSERVED] The water EOS is critical for ocean worlds: a 5 Earth-mass planet with 20 wt% water has a mantle of high-pressure ice that may be superionic (conducting) at depth, affecting magnetic field generation and heat transport. Haldemann et al. (2020) computed mass-radius relations including these phases; uncertainties in the ice X/superionic boundary propagate to ~5% radius errors. [MULTI-OBSERVATION SUPPORTED]

### 24.3 H/He envelope EOS

The H/He EOS at 1-1000 bar (photosphere) to Mbar (deep interior) is less certain than rock/water because hydrogen metallization and helium immiscibility are active research areas. [MULTI-OBSERVATION SUPPORTED] The Saumon et al. (1995) and Chabrier & Debras (2021) EOSs differ by ~10-20% in radius for hot Jupiters - a major uncertainty for interpreting inflated planets. Heavy-element enrichment (metallicity) of the envelope further complicates: even 10x solar metallicity changes radius by ~5-10%. [MULTI-OBSERVATION SUPPORTED]

## 25. Interior Dynamics: Convection, Magnetic Fields, and Heat Transport

### 25.1 Convection regimes

Rocky planets may have solid-state convection (mantle) or magma-ocean convection depending on temperature. [THEORETICALLY DERIVED] Sub-Neptunes with H/He envelopes have convection in the envelope driven by stellar irradiation; the radiative-convective boundary depth depends on opacity. Super-Earths may have stagnant-lid or plate-tectonic regimes depending on water content and mantle rheology - a key uncertainty for habitability. [SPECULATIVE]

### 25.2 Magnetic field generation

Magnetic fields require a convecting, electrically conducting region. [THEORETICALLY DERIVED] For rocky planets, a liquid iron outer core can generate dynamo fields if convection is driven by thermal or compositional buoyancy; the critical Rayleigh number Ra_c ~ 10^3-10^4 for onset. For sub-Neptunes, the H/He envelope is convecting but weakly conducting; the rocky core may be solid (no dynamo) unless a magma ocean exists. For ocean worlds, a superionic water layer may conduct but convection is uncertain. [MULTI-OBSERVATION SUPPORTED]

### 25.3 Heat transport and tidal heating

Tidal heating from orbital eccentricity or obliquity can dominate interior heat flux for close-in planets. [THEORETICALLY DERIVED] The tidal heating rate scales as (k2/Q) times (G M_p^2 R_p^5 / a^6) times e^2 for eccentricity tides; for TRAPPIST-1 planets, tidal heating may be significant despite small e because of the compact system. Interior models must include this to predict surface temperatures and habitability. [MULTI-OBSERVATION SUPPORTED]

## 26. Composition Diagnostics Beyond Mass-Radius

### 26.1 Atmospheric spectroscopy

Transmission and emission spectroscopy can measure mean molecular weight mu: H2-dominated atmospheres (mu ~ 2) have large scale heights and strong features; high-mu atmospheres (H2O, CO2, N2) have smaller scale heights and muted features. [DIRECTLY OBSERVED] The detection of H2O, CH4, CO2, or CO in transmission constrains the volatile inventory. For sub-Neptunes, the presence of a H/He envelope vs. pure water atmosphere is distinguishable by the spectrum's slope and feature depths. [MULTI-OBSERVATION SUPPORTED]

### 26.2 Polarimetry and phase curves

Phase curves and polarimetry constrain the Bond albedo and atmospheric composition. [DIRECTLY OBSERVED] High albedo suggests clouds (silicates, water, or sulfides); low albedo suggests clear atmospheres or dark surfaces. The phase-curve shape constrains heat redistribution efficiency, which depends on atmospheric thickness and composition. [MULTI-OBSERVATION SUPPORTED]

### 26.3 Interior seismology

For transiting planets, transit timing and duration variations can probe interior structure via the Love number k2. [THEORETICALLY DERIVED] The apsidal precession rate and tidal deformation depend on k2, which is sensitive to the presence of a liquid layer or magma ocean. Measurements are currently limited to a few systems (e.g., WASP-18 b, WASP-12 b) but will improve with JWST precision. [PRELIMINARY]

## 27. Case Studies in Interior Composition

### 27.1 TRAPPIST-1 planets

The seven TRAPPIST-1 planets have masses 0.3-1.4 Earth masses and radii 0.77-1.13 Earth radii, densities 0.6-1.0 times Earth's. [DIRECTLY OBSERVED] Interior models suggest: (i) all are rocky with possible water fractions up to ~10 wt% for the outer planets; (ii) the inner planets (b, c) may have lost their water due to photoevaporation; (iii) planet e may be a "water world" with a subsurface ocean. The system's resonant chain suggests migration from beyond the snow line, delivering volatiles. [MULTI-OBSERVATION SUPPORTED]

### 27.2 Kepler-138 d

Kepler-138 d (P = 23.1 d, M_p = 0.64 Earth masses, R_p = 1.51 Earth radii, density ~2.1 g cm-3) is too low-density for rock alone. [DIRECTLY OBSERVED] Models require either ~20 wt% water or a small H/He envelope. The system's other planets (b, c) are denser, suggesting planet d formed beyond the snow line and migrated inward, or that it accreted water-rich material. [MULTI-OBSERVATION SUPPORTED]

### 27.3 WASP-107 b

WASP-107 b (P = 5.7 d, M_p = 0.12 Jupiter masses ~ 38 Earth masses, R_p = 0.94 Jupiter radii ~ 10.5 Earth radii, density ~0.13 g cm-3) is an extremely low-density sub-Saturn. [DIRECTLY OBSERVED] Interior models require a massive H/He envelope (~50-70% by radius) with a small rocky core (~5-10 Earth masses). The planet's low gravity and high irradiation drive strong atmospheric escape (He I 1083 nm detected). Its interior is dominated by the envelope; the core composition is poorly constrained. [MULTI-OBSERVATION SUPPORTED]

## 28. Summary of Expansion Additions (2026-11-24 depth-expansion pass)

This expansion added: (i) mass-radius degeneracy discussion and Zeng et al. (2016) grids; (ii) equation-of-state detail for rock, water/ice phases, and H/He envelopes; (iii) interior dynamics including convection, magnetic field generation, and tidal heating; (iv) composition diagnostics via spectroscopy, polarimetry, and seismology; (v) case studies of TRAPPIST-1, Kepler-138 d, and WASP-107 b. No existing content was rewritten.

## 29. Bulk-Density Statistics and Population-Level Constraints

The distribution of exoplanet bulk densities as a function of mass and radius provides population-level constraints on composition that individual systems cannot. [MULTI-OBSERVATION SUPPORTED] Kepler and TESS samples show that: (i) planets with R_p < 1.6 R_earth are predominantly rocky with densities consistent with Earth-like iron-silicate compositions; (ii) planets at 1.6-3.5 R_earth show a wide density spread from ~1 to ~7 g cm-3, reflecting the rocky-to-sub-Neptune transition; (iii) planets above ~4 R_earth are almost universally low-density gas/ice giants. The transition radius depends on orbital period: at shorter periods photoevaporation strips envelopes, pushing the rocky-to-volatile boundary to larger radii. [MULTI-OBSERVATION SUPPORTED]

The "density valley" - the minimum-density planets at each radius - traces the maximum volatile content consistent with a given core mass. Planets below this valley are necessarily rocky; planets above it require volatiles. The valley's shape in mass-radius space is a direct test of formation models: core-accretion predicts a correlation between core mass and envelope mass fraction that may differ from pebble-accretion predictions. [STRONGLY SUPPORTED INCOMPLETE]

For individual systems, the precision of mass and radius measurements determines how tightly composition can be constrained. TTV masses (typical 5-20% precision) combined with transit radii (1-3% precision) give density precisions of 10-25%, sufficient to distinguish rocky from water-rich but not to uniquely determine composition. RV masses (10-30% precision for small planets) are less precise but applicable to non-transiting systems. The combination of both techniques - RV for mass and transit for radius - remains the gold standard for exoplanet interiors. [MULTI-OBSERVATION SUPPORTED]

The mean density alone cannot distinguish between a differentiated planet (dense core + volatile envelope) and an undifferentiated planet of the same bulk composition. Differentiation depends on formation history: planets that accreted slowly may remain undifferentiated, while those that experienced magma oceans or giant impacts will differentiate. [SPECULATIVE] The degree of differentiation affects magnetic field generation, heat transport, and atmospheric outgassing - all critical for habitability. Future missions that can measure Love numbers or tidal dissipation may constrain interior structure beyond mass-radius. [PRELIMINARY]
## 19. Bibliography

### Reviews
- Seager, S., et al. 2007, ApJ, 669, 1279 — "Mass–Radius Relationships"
- Fortney, J. J., et al. 2007, ApJ, 659, 1661 — "Planetary Radii"
- Rogers, L. A. 2015, ApJ, 801, 41 — "Most 1.6–2.0 R⊕ Planets Are Not Rocky"
- Dorn, C., et al. 2015, A&A, 577, A83 — "Interior characterization"
- Unterborn, C. T., et al. 2018, Nat. Astron., 2, 297 — "Exoplanet interiors"

### Original papers
- Batalha, N. M., et al. 2011, ApJ, 729, 27 — Kepler-10 b
- Fulton, B. J., et al. 2017, AJ, 154, 109 — radius valley
- Jontof-Hutter, D., et al. 2015, ApJ, 806, 5 — Kepler-138 d
- Grimm, S. L., et al. 2018, A&A, 613, A68 — TRAPPIST-1 masses
- Kreidberg, L., et al. 2014, Nature, 505, 69 — GJ 1214 b
- Benneke, B., et al. 2019, Nat. Astron., 3, 813 — GJ 3470 b
- Madhusudhan, N., et al. 2023, ApJ, 956, L13 — K2-18 b
- Carter, A. L., et al. 2023, ApJ, 951, L20 — HIP 65426 b

### EOS/data
- ANEOS; DFT calculations; PREM; Guillot models; Exoplanet interior modeling codes (ExoPlex, MESA)

## 20. Glossary

- **Mass–radius relation:** R vs. M diagnostic of bulk composition.
- **Core mass fraction (CMF):** fraction of planet mass in iron core.
- **Equation of state (EOS):** P(ρ,T) relation for planetary materials.
- **Scale height:** vertical extent of atmosphere, H = kT/μg.
- **Photoevaporation:** atmospheric escape driven by stellar XUV.
- **Core-powered mass loss:** mass loss driven by internal heat.
- **Metallic hydrogen:** high-pressure conducting phase of hydrogen.
- **Superionic water:** high-pressure water phase with mobile protons.

## 21. Equation and Symbol Index

- ρ = 3M/(4πR³) — mean density
- dP/dr = −Gmρ/r² — hydrostatic equilibrium
- dm/dr = 4πr²ρ — mass conservation
- H = kT/μg — scale height
- R ∝ M^{1/3} — uniform-density scaling
- CMF — core mass fraction

## 22. Suggested Further Study

- Seager et al. (2007) for mass–radius theory; Rogers (2015) for sub-Neptune compositions.
- Companion treatises: AA-12-195 (Atmospheres), AA-12-197 (Super-Earths), AA-12-198 (Giant Planets), AA-12-200 (Ocean Worlds), AA-12-204 (Formation).

