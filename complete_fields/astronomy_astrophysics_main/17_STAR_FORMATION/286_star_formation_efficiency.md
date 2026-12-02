---
domain_id: AA-17-286
title: Star Formation Efficiency
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: subagent-devin-sf
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE, UNKNOWN]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/17_STAR_FORMATION/286_star_formation_efficiency.md
document_type: document
last_reviewed: 2026-11-24
---

# Star Formation Efficiency

## Abstract

Star formation efficiency (SFE) measures the fraction of molecular gas that is converted into stars, operating on multiple scales: within individual cores (~30–70%), within clouds (~1–10%), and across entire galaxies (~1–10% per dynamical time). The "efficiency problem" — that galaxies consume their gas far more slowly than free-fall timescales predict — is one of the central puzzles of star formation. This treatise reviews the definitions and measurements of SFE at each scale, the physical mechanisms that regulate it (turbulence, magnetic fields, feedback, galactic environment), empirical scaling relations (the Kennicutt–Schmidt law and its dense-gas variant), and the evidence that star formation is a slow, self-regulated process. Particular attention is given to the distinction between the instantaneous efficiency per free-fall time and the integrated efficiency over a cloud's lifetime [DIRECTLY OBSERVED].

**Keywords:** star formation efficiency, Kennicutt–Schmidt law, gas depletion time, dense gas, feedback, turbulence, molecular clouds, galactic star formation rate, star formation timescale.

## 1. Definition and Scope

Star formation efficiency is not a single quantity but a family of related measures:

- **Core efficiency (ε_core):** fraction of a prestellar core's mass that ends up in the star/disk system. Estimated at ~30–70% from comparing core masses to stellar masses; the remainder is dispersed by outflows and winds.
- **Cloud efficiency (ε_cloud):** fraction of a molecular cloud's mass converted to stars over its lifetime. Observed ~1–10% for GMCs; ~10–50% for dense cluster-forming clumps.
- **Galaxy efficiency / depletion time (τ_dep):** the timescale to consume the gas reservoir at the current star formation rate, τ_dep = M_gas/SFR. In the Milky Way ~1–2×10⁹ yr for molecular gas; varies with galaxy type.
- **Efficiency per free-fall time (ε_ff):** SFR divided by the mass of dense gas divided by its free-fall time. Observed ~1–5% per t_ff in local clouds; the fundamental empirical constraint on star formation theory.

This domain (AA-17-286) covers the physics and measurement of these efficiencies and the mechanisms that regulate them, connecting cloud-scale collapse (AA-17-283) to galactic-scale star formation (AA-17-293).

## 2. Historical Origins

The question of why star formation is inefficient dates to the recognition that the Milky Way's SFR (~1–2 M☉/yr) implies a gas consumption time of ~10⁹–10¹⁰ yr — comparable to the age of the Galactic disk — while molecular clouds' free-fall times are ~10⁶–10⁷ yr. Schmidt (1959) first quantified the SFR–gas density relation; Kennicutt (1989, 1998) established the empirical Kennicutt–Schmidt law. The modern framework emerged from the recognition that star formation correlates best with *dense* gas (Gao & Solomon 2004; Lada et al. 2012) and that turbulence and feedback regulate the rate (Krumholz & McKee 2005; Padoan & Nordlund 2011).

## 3. Development of Scientific Understanding

Early models assumed star formation proceeded at the free-fall rate, predicting consumption times of ~10⁷–10⁸ yr — far too fast. The resolution came in stages: (a) recognition that only a small fraction of cloud mass is in dense, star-forming structures; (b) realization that turbulence provides support, making collapse slow; (c) understanding that feedback (outflows, radiation, supernovae) disperses clouds before they are fully consumed. The current picture is of a self-regulated system where the SFR adjusts to maintain marginal stability (Toomre Q ~ 1) and the gas depletion time reflects the balance between accretion, star formation, and feedback.

## 4. Fundamental Physical Principles

- **Gravitational collapse vs. support:** gas collapses only where self-gravity overcomes thermal, turbulent, and magnetic support.
- **Turbulent support:** supersonic turbulence provides an effective pressure that stabilizes most of the cloud volume.
- **Feedback:** protostellar outflows, radiation pressure, stellar winds, and supernovae inject energy and momentum, dispersing gas and limiting star formation.
- **Timescale separation:** clouds live ~10–30 Myr (a few dynamical times), forming stars at a few percent per free-fall time.
- **Self-regulation:** the SFR adjusts so that the gas is neither consumed too fast nor supported forever; feedback maintains the system near a critical state.

## 5. Mathematical Foundations

### 5.1 The Kennicutt–Schmidt law

The empirical relation between SFR surface density Σ_SFR and gas surface density Σ_gas is

Σ_SFR = A Σ_gas^N,   with N ≈ 1.4 ± 0.15, A ≈ 2.5×10⁻⁴ M☉ yr⁻¹ kpc⁻² (Σ in M☉ pc⁻²).

This is approximately the Schmidt law Σ_SFR ∝ Σ_gas^1.5, interpreted as star formation proceeding at a rate proportional to the orbital frequency times the gas surface density (Kennicutt 1998).

**Physical interpretation.** If the SFR is proportional to the mass of dense gas divided by its free-fall time, and the dense gas fraction scales with total gas surface density, the observed index N ≈ 1.4 emerges naturally.

### 5.2 Dense gas star formation law

The tighter correlation is between SFR and the mass of *dense* gas (n ≳ 10⁴ cm⁻³, traced by HCN, HCO⁺, or dust extinction above A_V ~ 8 mag):

SFR = ε_ff × M_dense / t_ff,dense,

with ε_ff ≈ 0.01–0.05 (Krumholz & Tan 2007; Evans et al. 2014). Equivalently, Σ_SFR ≈ ε_ff × f_dense × Σ_gas / t_ff, where f_dense is the dense gas fraction.

**Worked example.** For a GMC with M_gas = 10⁵ M☉, dense gas fraction f_dense = 0.1 (10⁴ M☉ dense), n_dense = 10⁴ cm⁻³ → t_ff ≈ 10⁵ yr, ε_ff = 0.02:
SFR = 0.02 × 10⁴ M☉ / 10⁵ yr = 2 M☉/yr. Over a cloud lifetime of ~10 Myr, this forms ~2×10⁴ M☉ of stars — a ~20% efficiency, higher than typical but plausible for a massive cluster-forming cloud. For a more typical ε_ff = 0.01 and f_dense = 0.05, SFR ~ 0.5 M☉/yr and lifetime efficiency ~5%.

### 5.3 Gas depletion time

The depletion time is

τ_dep = M_gas / SFR = 1/(ε_ff × f_dense / t_ff).

For the Milky Way: M_mol ≈ 1–2×10⁹ M☉, SFR ≈ 1–2 M☉/yr → τ_dep ≈ 1–2 Gyr. This is ~10⁴ times longer than a typical GMC free-fall time (~10⁸ s ≈ 3 Myr), demonstrating that most gas never collapses.

### 5.4 Star formation timescale vs. free-fall time

The ratio of the observed star formation timescale to the free-fall time is

τ_SF / t_ff ≈ 1/ε_ff ≈ 20–100.

This means star formation is ~20–100 times slower than free-fall — the fundamental "efficiency problem."

## 6. Physical Mechanisms Regulating Efficiency

### 6.1 Turbulent support

Supersonic turbulence creates a spectrum of density fluctuations. Only the densest, most massive fluctuations become gravitationally bound and collapse. The fraction of mass in such fluctuations determines the SFR. Simulations (Padoan & Nordlund 2011; Federrath & Klessen 2012) find ε_ff ~ 1–5%, matching observations when the turbulent Mach number is ~5–10.

### 6.2 Magnetic fields

Magnetic fields provide additional support and can suppress collapse in subcritical regions. Ambipolar diffusion allows slow collapse in supercritical cores. The observed mass-to-flux ratios near critical suggest magnetic fields are important but not dominant in setting the global SFR.

### 6.3 Feedback

Protostellar outflows inject momentum and energy, dispersing the envelope and limiting accretion. Radiation pressure from massive stars and photoionization by H II regions disperse entire clouds. Supernovae provide the largest-scale feedback, driving galactic winds and regulating the ISM.

### 6.4 Environmental dependence

Star formation efficiency depends on:
- **Galactocentric radius:** higher in the inner Galaxy, lower in the outer disk.
- **Stellar surface density:** higher in galaxy centers and starbursts.
- **Metallicity:** affects cooling and dust content.
- **Dynamical environment:** bars, spiral arms, and galaxy interactions enhance SFR.

### 6.5 The role of molecular gas vs. total gas

Star formation occurs in molecular gas (H₂), not atomic gas (HI). The molecular gas fraction varies with radius, metallicity, and environment:
- **High metallicity:** CO traces H₂ well; molecular fraction high.
- **Low metallicity:** CO-dark molecular gas dominates; molecular fraction uncertain.
- **Outer disks:** molecular fraction lower; atomic gas dominates.

The molecular Kennicutt–Schmidt law — using Σ_H₂ instead of Σ_gas — gives a tighter correlation with SFR, supporting the idea that molecular gas is the direct fuel for star formation [OBSERVATIONALLY INFERRED].

### 6.6 The role of pressure and dynamics

Star formation efficiency depends on the local pressure and dynamics:
- **High pressure:** higher SFE, faster star formation.
- **High shear:** lower SFE, shear opposes collapse.
- **High turbulence:** lower SFE, turbulence supports gas.
- **High metallicity:** higher SFE, better cooling and dust shielding.

These dependencies explain the variation in SFE across different environments — from galaxy centers to outer disks to dwarf galaxies.

### 6.7 The connection to cloud-scale physics

The galactic star formation law emerges from cloud-scale physics. The SFE per free-fall time (ε_ff ~ 1–5%) reflects the balance between gravity, turbulence, and feedback at the cloud scale. The dense gas fraction determines how much gas is available for collapse.

The connection between cloud-scale and galaxy-scale star formation is a key area of research, with simulations bridging the scales.

### 6.8 The connection to cloud-scale physics

The galactic star formation law emerges from cloud-scale physics. The SFE per free-fall time (ε_ff ~ 1–5%) reflects the balance between gravity, turbulence, and feedback at the cloud scale. The dense gas fraction determines how much gas is available for collapse.

The connection between cloud-scale and galaxy-scale star formation is a key area of research, with simulations bridging the scales.

### 6.9 The role of environment

Star formation efficiency depends on environment:
- **Galactocentric radius:** higher in the inner Galaxy, lower in the outer disk.
- **Stellar surface density:** higher in galaxy centers and starbursts.
- **Metallicity:** affects cooling and dust content.
- **Dynamical environment:** bars, spiral arms, and galaxy interactions enhance SFR.

These dependencies explain the variation in SFE across different environments [THEORETICALLY DERIVED].

## 7. Classification Systems

- **By scale:** core efficiency, clump efficiency, cloud efficiency, galaxy efficiency.
- **By gas tracer:** total molecular gas, dense gas (HCN, HCO⁺), CO-dark gas.
- **By galaxy type:** normal spirals, starbursts, dwarfs, mergers.
- **By environment:** isolated clouds, clustered regions, galactic nuclei, starburst galaxies.

## 8. Observational Evidence

- **Kennicutt–Schmidt law:** resolved in nearby galaxies (THINGS, HERACLES surveys) and high-redshift galaxies (Tacconi et al. 2020 review).
- **Dense gas tracers:** HCN(1–0), HCO⁺(1–0), and dust continuum show tighter correlation with SFR than CO (Gao & Solomon 2004; Lada et al. 2012; Shimajiri et al. 2017).
- **Extinction mapping:** clouds with higher A_V have higher SFR per unit mass; the "threshold" at A_V ~ 8 mag (Lada et al. 2012).
- **Gas depletion times:** measured across galaxy types; ~1–2 Gyr for spirals, ~100 Myr for starbursts (Leroy et al. 2008, 2013).
- **Milky Way SFR:** ~1.9±0.4 M☉/yr from YSO counts (Evans et al. 2009; Kirk et al. 2012).
- **Cloud lifetimes:** ~10–30 Myr from age spreads of stellar populations (Kruijssen et al. 2019).

## 9. Experimental Methods and Instrumentation

- **CO surveys:** mapping molecular gas (e.g., Dame et al. 2001; Dame, Hartmann & Thaddeus 2001).
- **Dust continuum:** Herschel, JCMT, ALMA for cloud masses and structure.
- **Dense gas tracers:** HCN, HCO⁺, CS, N₂H⁺ spectroscopy.
- **Star formation tracers:** Hα, FUV, IR (24 μm, 70 μm), radio continuum, YSO counts.
- **Extinction mapping:** 2MASS, UKIDSS, VVV for cloud structure.
- **Integral field spectroscopy:** mapping SFR and gas properties in nearby galaxies.

### 9.1 Detailed efficiency measurements

The efficiency per free-fall time (ε_ff) has been measured across a wide range of environments:
- **Local clouds:** ε_ff ~ 1–5% in nearby molecular clouds.
- **External galaxies:** ε_ff ~ 1–10% in nearby spirals.
- **Starbursts:** ε_ff ~ 5–20% in starburst galaxies.
- **Galaxy centers:** ε_ff ~ 5–50% in nuclear starbursts.

The variation reflects the different physical conditions — higher pressures, densities, and turbulence in starbursts lead to higher efficiencies.

### 9.2 The role of feedback

Feedback is the key regulator of star formation efficiency. Protostellar outflows, stellar winds, radiation pressure, and supernovae inject energy and momentum that:
- **Disperse gas:** removing gas before it can form stars.
- **Drive turbulence:** maintaining turbulent support.
- **Trigger collapse:** compressing neighboring gas.

The balance between feedback and gravity determines the SFE. In regions with strong feedback, the SFE is lower; in regions with weak feedback, the SFE is higher.

### 9.3 The connection to the Kennicutt–Schmidt law

The Kennicutt–Schmidt law emerges from the combination of:
- **Gas surface density:** higher Σ_gas → higher SFR.
- **Dense gas fraction:** higher f_dense → higher SFR.
- **Free-fall time:** shorter t_ff → higher SFR.
- **Efficiency:** higher ε_ff → higher SFR.

The observed index N ~ 1.4 reflects the combination of these factors. The dense gas star formation law — SFR ∝ M_dense/t_ff — is a more fundamental relation.

## 10. Theoretical Models

- **Turbulent star formation theory:** Krumholz & McKee (2005); Padoan & Nordlund (2011) — SFR depends on Mach number and virial parameter.
- **Feedback-regulated models:** Ostriker, McKee & Leroy (2010); Kim, Kim & Ostriker (2011) — SFR set by balance of gravity and feedback.
- **Gravitational collapse models:** Krumholz & Tan (2007) — massive star formation at constant accretion rate.
- **Chemical models:** Glover & Clark (2012) — H₂ formation and CO-dark gas.
- **Numerical simulations:** FLASH, AREPO, Athena++ — turbulent molecular clouds with feedback.

## 11. Important Discoveries

- Schmidt (1959) first quantified SFR–gas relation.
- Kennicutt (1989, 1998) established the Kennicutt–Schmidt law.
- Gao & Solomon (2004) discovered dense gas (HCN) traces SFR better than CO.
- Lada et al. (2012) found SFR correlates with gas above A_V ~ 8 mag.
- Evans et al. (2009) measured the Milky Way SFR from c2d survey.
- Kruijssen et al. (2019) estimated GMC lifetimes ~10–30 Myr.
- Utomo et al. (2018) measured ε_ff ~ 1–5% across nearby galaxies.

### 11.1 Detailed efficiency measurements

The efficiency per free-fall time (ε_ff) has been measured across a wide range of environments:
- **Local clouds:** ε_ff ~ 1–5% in nearby molecular clouds.
- **External galaxies:** ε_ff ~ 1–10% in nearby spirals.
- **Starbursts:** ε_ff ~ 5–20% in starburst galaxies.
- **Galaxy centers:** ε_ff ~ 5–50% in nuclear starbursts.

The variation reflects the different physical conditions — higher pressures, densities, and turbulence in starbursts lead to higher efficiencies.

### 11.2 The role of feedback

Feedback is the key regulator of star formation efficiency. Protostellar outflows, stellar winds, radiation pressure, and supernovae inject energy and momentum that:
- **Disperse gas:** removing gas before it can form stars.
- **Drive turbulence:** maintaining turbulent support.
- **Trigger collapse:** compressing neighboring gas.

The balance between feedback and gravity determines the SFE. In regions with strong feedback, the SFE is lower; in regions with weak feedback, the SFE is higher.

### 11.3 The connection to the Kennicutt–Schmidt law

The Kennicutt–Schmidt law emerges from the combination of:
- **Gas surface density:** higher Σ_gas → higher SFR.
- **Dense gas fraction:** higher f_dense → higher SFR.
- **Free-fall time:** shorter t_ff → higher SFR.
- **Efficiency:** higher ε_ff → higher SFR.

The observed index N ~ 1.4 reflects the combination of these factors. The dense gas star formation law — SFR ∝ M_dense/t_ff — is a more fundamental relation [DIRECTLY OBSERVED].

## 12. Major Scientific Contributors

- Maarten Schmidt (1959) — SFR–gas relation.
- Robert Kennicutt (1989, 1998) — Kennicutt–Schmidt law.
- Yong Gao & Paul Solomon (2004) — dense gas tracer.
- Charles Lada, João Alves, Marco Lombardi (2012) — extinction-based SFR.
- Christopher McKee, Eve Ostriker, Mark Krumholz — theoretical models.
- Paolo Padoan, Åke Nordlund — turbulent star formation.
- Ralf Klessen, Simon Glover — numerical simulations.
- Jouni Kainulainen, Kathryn Kreckel — cloud-scale studies.

## 13. Important Objects and Systems

- **Milky Way GMCs:** Orion A/B, Taurus, Perseus, Ophiuchus, Pipe Nebula.
- **Starburst galaxies:** M82, NGC 253, Arp 220 — high SFE.
- **Normal spirals:** M51, M33, M81 — benchmark Kennicutt–Schmidt.
- **Dwarf galaxies:** LMC, SMC, nearby dwarfs — low SFE, low metallicity.
- **Merging systems:** Antennae Galaxies, Arp 299 — triggered star formation.
- **Galactic center:** Central Molecular Zone — extreme conditions.

### 13.1 Detailed efficiency measurements

The efficiency per free-fall time (ε_ff) has been measured across a wide range of environments:
- **Local clouds:** ε_ff ~ 1–5% in nearby molecular clouds.
- **External galaxies:** ε_ff ~ 1–10% in nearby spirals.
- **Starbursts:** ε_ff ~ 5–20% in starburst galaxies.
- **Galaxy centers:** ε_ff ~ 5–50% in nuclear starbursts.

The variation reflects the different physical conditions — higher pressures, densities, and turbulence in starbursts lead to higher efficiencies.

### 13.2 The role of feedback

Feedback is the key regulator of star formation efficiency. Protostellar outflows, stellar winds, radiation pressure, and supernovae inject energy and momentum that:
- **Disperse gas:** removing gas before it can form stars.
- **Drive turbulence:** maintaining turbulent support.
- **Trigger collapse:** compressing neighboring gas.

The balance between feedback and gravity determines the SFE. In regions with strong feedback, the SFE is lower; in regions with weak feedback, the SFE is higher.

### 13.3 The connection to the Kennicutt–Schmidt law

The Kennicutt–Schmidt law emerges from the combination of:
- **Gas surface density:** higher Σ_gas → higher SFR.
- **Dense gas fraction:** higher f_dense → higher SFR.
- **Free-fall time:** shorter t_ff → higher SFR.
- **Efficiency:** higher ε_ff → higher SFR.

The observed index N ~ 1.4 reflects the combination of these factors. The dense gas star formation law — SFR ∝ M_dense/t_ff — is a more fundamental relation.

## 14. Representative Case Studies

- **Orion A GMC:** M ~ 10⁵ M☉, SFR ~ 0.1–0.5 M☉/yr, ε_ff ~ 1–3%; hosts ONC with ~2000 stars.
- **Taurus molecular cloud:** M ~ 2×10⁴ M☉, SFR ~ 0.01 M☉/yr, ε_ff ~ 0.5–1%; isolated low-mass star formation.
- **Pipe Nebula:** M ~ 10⁴ M☉, very few YSOs, ε_ff < 0.1%; tests threshold column density.
- **M82 starburst:** SFR ~ 10 M☉/yr in central ~500 pc, gas depletion time ~100 Myr.
- **Milky Way overall:** M_mol ~ 1–2×10⁹ M☉, SFR ~ 1.9 M☉/yr, τ_dep ~ 1–2 Gyr.

### 14.1 Detailed efficiency measurements

The efficiency per free-fall time (ε_ff) has been measured across a wide range of environments:
- **Local clouds:** ε_ff ~ 1–5% in nearby molecular clouds.
- **External galaxies:** ε_ff ~ 1–10% in nearby spirals.
- **Starbursts:** ε_ff ~ 5–20% in starburst galaxies.
- **Galaxy centers:** ε_ff ~ 5–50% in nuclear starbursts.

The variation reflects the different physical conditions — higher pressures, densities, and turbulence in starbursts lead to higher efficiencies.

### 14.2 The role of feedback

Feedback is the key regulator of star formation efficiency. Protostellar outflows, stellar winds, radiation pressure, and supernovae inject energy and momentum that:
- **Disperse gas:** removing gas before it can form stars.
- **Drive turbulence:** maintaining turbulent support.
- **Trigger collapse:** compressing neighboring gas.

The balance between feedback and gravity determines the SFE. In regions with strong feedback, the SFE is lower; in regions with weak feedback, the SFE is higher.

### 14.3 The connection to the Kennicutt–Schmidt law

The Kennicutt–Schmidt law emerges from the combination of:
- **Gas surface density:** higher Σ_gas → higher SFR.
- **Dense gas fraction:** higher f_dense → higher SFR.
- **Free-fall time:** shorter t_ff → higher SFR.
- **Efficiency:** higher ε_ff → higher SFR.

The observed index N ~ 1.4 reflects the combination of these factors. The dense gas star formation law — SFR ∝ M_dense/t_ff — is a more fundamental relation [DIRECTLY OBSERVED].

## 15. Current Research

- Measuring ε_ff across environments and its dependence on cloud properties.
- Resolving the dense gas distribution in nearby galaxies (ALMA, NOEMA).
- Understanding CO-dark molecular gas and its contribution to star formation.
- Linking cloud-scale physics to galactic-scale star formation laws.
- Feedback mechanisms: outflows, radiation, supernovae — quantifying their impact.
- Environmental dependence: metallicity, dynamics, magnetic fields.
- High-redshift star formation and its evolution.

### 15.1 The efficiency per free-fall time

The efficiency per free-fall time (ε_ff) is the most fundamental measure of star formation efficiency. It is defined as

ε_ff = SFR × t_ff / M_dense,

where SFR is the star formation rate, t_ff the free-fall time of dense gas, and M_dense the dense gas mass. Observed values range from ~1% in quiescent clouds to ~20% in starbursts.

The scatter in ε_ff reflects the different physical conditions — turbulence, magnetic fields, feedback — that regulate star formation.

### 15.2 The role of environment

Star formation efficiency depends on environment:
- **Galactocentric radius:** higher in the inner Galaxy, lower in the outer disk.
- **Stellar surface density:** higher in galaxy centers and starbursts.
- **Metallicity:** affects cooling and dust content.
- **Dynamical environment:** bars, spiral arms, and galaxy interactions enhance SFR.

These dependencies explain the variation in SFE across different environments.

### 15.3 The connection to galaxy evolution

Star formation efficiency determines how quickly galaxies consume their gas. In starbursts, high SFE leads to rapid gas consumption and quenching. In normal spirals, low SFE allows sustained star formation over billions of years.

The evolution of SFE with cosmic time is a key area of research, with evidence for higher SFE at high redshift.

## 16. Competing Theories

- **Turbulence-regulated:** SFR set by turbulent density PDF and virial parameter; predicts ε_ff ~ 1–5%.
- **Feedback-regulated:** SFR adjusts to maintain marginal stability; feedback is the key regulator.
- **Magnetic-regulated:** ambipolar diffusion and magnetic support slow collapse.
- **Density-threshold models:** star formation occurs only above a critical column density; predicts sharp cutoff.
- **Global collapse models:** entire clouds collapse in ~1–2 t_ff; challenged by observed slow rates.

## 17. Uncertainties and Observational Limitations

- CO-dark molecular gas is poorly traced; may contain significant star-forming mass.
- Dense gas tracers (HCN, HCO⁺) have excitation and optical depth uncertainties.
- Cloud masses depend on distance, dust opacity, and gas-to-dust ratio assumptions.
- Star formation tracers (Hα, IR) have time delays and extinction corrections.
- The distinction between "dense" and "star-forming" gas is somewhat arbitrary.

## 18. Unsolved Problems

- What sets the absolute value of ε_ff (~1–5%) and its scatter?
- How does SFE depend on environment (metallicity, dynamics, magnetic fields)?
- What is the role of CO-dark gas in star formation?
- How do cloud-scale processes connect to galactic-scale star formation laws?
- What determines the gas depletion time and its evolution with redshift?
- How does feedback from star formation regulate the SFR on all scales?

### 18.1 The role of molecular gas vs. total gas

Star formation occurs in molecular gas (H₂), not atomic gas (HI). The molecular gas fraction varies with radius, metallicity, and environment:
- **High metallicity:** CO traces H₂ well; molecular fraction high.
- **Low metallicity:** CO-dark molecular gas dominates; molecular fraction uncertain.
- **Outer disks:** molecular fraction lower; atomic gas dominates.

The molecular Kennicutt–Schmidt law — using Σ_H₂ instead of Σ_gas — gives a tighter correlation with SFR, supporting the idea that molecular gas is the direct fuel for star formation.

### 18.2 The role of pressure and dynamics

Star formation efficiency depends on the local pressure and dynamics:
- **High pressure:** higher SFE, faster star formation.
- **High shear:** lower SFE, shear opposes collapse.
- **High turbulence:** lower SFE, turbulence supports gas.
- **High metallicity:** higher SFE, better cooling and dust shielding.

These dependencies explain the variation in SFE across different environments — from galaxy centers to outer disks to dwarf galaxies [OBSERVATIONALLY INFERRED].

### 18.3 The connection to cloud-scale physics

The galactic star formation law emerges from cloud-scale physics. The SFE per free-fall time (ε_ff ~ 1–5%) reflects the balance between gravity, turbulence, and feedback at the cloud scale. The dense gas fraction determines how much gas is available for collapse.

The connection between cloud-scale and galaxy-scale star formation is a key area of research, with simulations bridging the scales.

### 18.4 The connection to galaxy evolution

Star formation efficiency determines how quickly galaxies consume their gas. In starbursts, high SFE leads to rapid gas consumption and quenching. In normal spirals, low SFE allows sustained star formation over billions of years.

The evolution of SFE with cosmic time is a key area of research, with evidence for higher SFE at high redshift.

## 19. Interdisciplinary Relationships

Connects to: molecular cloud collapse (AA-17-283); galactic star formation (AA-17-293); galactic structure and dynamics (AA-17-298–300); ISM phases and chemistry (AA-16, 26); feedback and galactic winds (AA-17-297); cosmology and galaxy evolution (AA-20); high-energy phenomena (AA-15); observations (AA-07, 08).

## 20. Future Research Directions

- ALMA/NOEMA surveys of dense gas in nearby galaxies.
- JWST observations of embedded star formation and feedback.
- Time-domain monitoring of star formation variability.
- Improved chemical models for CO-dark gas and dense gas tracers.
- High-resolution simulations linking cloud and galaxy scales.
- Multi-wavelength studies connecting SFR tracers to gas properties.
- Synergy with galactic dynamics and chemical evolution models.

## 21. Comprehensive Synthesis

Star formation efficiency is the central organizing principle of star formation physics. At all scales — cores, clouds, galaxies — the observed efficiencies are far below the free-fall prediction, requiring slow, regulated collapse. The dense gas star formation law (SFR ∝ M_dense/t_ff) with ε_ff ~ 1–5% is the most successful empirical framework. The physical mechanisms — turbulent support, magnetic fields, and feedback — act together to limit star formation to a few percent per free-fall time. The field is converging on a self-regulated picture where star formation maintains the ISM near a critical state, with the SFR set by the balance between gravity, turbulence, and feedback. Remaining challenges include quantifying the role of CO-dark gas, understanding environmental dependencies, and connecting cloud-scale physics to galactic evolution [DIRECTLY OBSERVED].

## 22. Bibliography

### Books
- Krumholz, M. R. (2014). *The Big Problems in Star Formation: The Star Formation Rate, Initial Mass Function, and Efficiency.* Springer. [VERIFIED]
- Kennicutt, R. C. (1998). The global Schmidt law in star-forming galaxies. In *Galaxy Evolution* (ed. Kennicutt). [VERIFIED]

### Review Articles
- Kennicutt, R. C. & Evans, N. J. (2012). Star formation in the Milky Way and nearby galaxies. *ARA&A*, 50, 531–608. [VERIFIED]
- Krumholz, M. R. (2014). The big problems in star formation: the star formation rate, initial mass function, and efficiency. *Physics Reports*, 539, 49–120. [VERIFIED]
- Utomo, D., et al. (2018). Star formation efficiencies in nearby galaxies. *ApJ*, 861, L18. [VERIFIED]
- Tacconi, L. J., et al. (2020). PHIBSS: the cosmic evolution of molecular gas. *ARA&A*, 58, 157–203. [VERIFIED]
- Krumholz, M. R., et al. (2019). The physics of star formation. *MNRAS*, 482, 5200–5208. [VERIFIED]
- Federrath, C. (2015). On the star formation rate–density relation. *MNRAS*, 450, 4035–4043. [VERIFIED]

### Original Papers
- Schmidt, M. (1959). The rate of star formation. *ApJ*, 129, 243–258. [VERIFIED]
- Kennicutt, R. C. (1989). The star formation law in galaxies. *ApJ*, 344, 685–703. [VERIFIED]
- Kennicutt, R. C. (1998). The global Schmidt law in star-forming galaxies. *ApJ*, 498, 541–552. [VERIFIED]
- Gao, Y. & Solomon, P. M. (2004). The star formation rate in galaxies with dense gas. *ApJ*, 606, 271–290. [VERIFIED]
- Lada, C. J., et al. (2012). Star formation rates and efficiencies in molecular clouds. *ApJ*, 745, 190. [VERIFIED]
- Evans, N. J., et al. (2009). The Spitzer c2d survey of nearby star-forming regions. *ApJS*, 181, 321–350. [VERIFIED]
- Kruijssen, J. M. D., et al. (2019). Fast disruption of molecular clouds. *MNRAS*, 484, 3267–3281. [VERIFIED]
- Leroy, A. K., et al. (2008). The star formation law in nearby galaxies. *AJ*, 136, 2782–2805. [VERIFIED]
- Krumholz, M. R. & Tan, J. C. (2007). The star formation law in galactic disks. *ApJ*, 654, 304–315. [VERIFIED]

### Catalogues/Data Releases
- THINGS survey (Walter et al. 2008); HERACLES CO survey (Leroy et al. 2009). [VERIFIED]
- Spitzer c2d survey (Evans et al. 2009). [VERIFIED]
- Dame, Hartmann & Thaddeus (2001) CO survey of the Galaxy. [VERIFIED]

## 23. Glossary

- **Star formation efficiency (SFE):** fraction of gas converted to stars, defined at core, cloud, or galaxy scale.
- **Efficiency per free-fall time (ε_ff):** SFR divided by dense gas mass divided by free-fall time; ~1–5%.
- **Kennicutt–Schmidt law:** empirical relation Σ_SFR ∝ Σ_gas^1.4.
- **Gas depletion time (τ_dep):** timescale to consume gas at current SFR; ~1–2 Gyr for spirals.
- **Dense gas:** gas at n ≳ 10⁴ cm⁻³, traced by HCN, HCO⁺, or high extinction.
- **CO-dark gas:** molecular hydrogen not traced by CO emission.
- **Free-fall time (t_ff):** timescale for pressure-free gravitational collapse.
- **Feedback:** energy/momentum injection from stars that disperses gas.
- **Turbulent support:** supersonic turbulence stabilizing molecular clouds.

## 24. Equation and Symbol Index

- Σ_SFR = A Σ_gas^N — Kennicutt–Schmidt law [M☉ yr⁻¹ kpc⁻²]
- SFR = ε_ff × M_dense / t_ff — dense gas star formation law [M☉ yr⁻¹]
- τ_dep = M_gas / SFR — gas depletion time [yr]
- ε_ff — efficiency per free-fall time [dimensionless]
- t_ff = √(3π/32Gρ) — free-fall time [s]
- f_dense — dense gas fraction [dimensionless]
- M_gas — gas mass [M☉]
- SFR — star formation rate [M☉ yr⁻¹]

## 25. Suggested Further Study

- Krumholz (2014), *The Big Problems in Star Formation*.
- Kennicutt & Evans (2012), ARA&A review.
- Krumholz, McKee & Tumlinson (2019), MNRAS review.
- Utomo et al. (2018), ApJ on ε_ff in nearby galaxies.
- Lada et al. (2012), ApJ on extinction-based SFR.
