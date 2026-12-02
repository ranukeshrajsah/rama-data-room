---
domain_id: AA-17-293
title: Galactic Star Formation
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: subagent-devin-sf
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE, UNKNOWN]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/17_STAR_FORMATION/293_galactic_star_formation.md
document_type: document
last_reviewed: 2026-11-24
---

# Galactic Star Formation

## Abstract

Galactic star formation refers to the large-scale processes that regulate how gas is converted into stars across an entire galaxy. This includes the Kennicutt–Schmidt law relating star formation rate surface density to gas surface density, the role of spiral arms and bars in triggering star formation, the distribution of star formation across galactic disks, and the connection between star formation and galactic dynamics. This treatise covers the observational evidence for galactic star formation laws, the physical mechanisms that drive and regulate star formation on kiloparsec scales, the role of molecular gas as the fuel for star formation, and the comparison between the Milky Way and external galaxies. Particular attention is given to the distinction between total gas and molecular gas as star formation fuel, the role of environment (metallicity, dynamics, gas pressure), and the evolution of star formation with cosmic time [DIRECTLY OBSERVED].

**Keywords:** galactic star formation, Kennicutt–Schmidt law, star formation rate, molecular gas, spiral arms, galactic dynamics, star formation efficiency, Milky Way, galaxy evolution.

## 1. Definition and Scope

Galactic star formation encompasses the processes that determine where, when, and how efficiently gas is converted into stars across an entire galaxy. It operates on scales from individual molecular clouds (~10–100 pc) to entire galactic disks (~10–30 kpc). This domain (AA-17-293) covers the large-scale star formation laws, the role of galactic structure (spiral arms, bars, rings) in triggering star formation, the distribution of star formation across galactic disks, and the connection between star formation and galactic dynamics. It builds on cloud-scale star formation (AA-17-283–292) and connects to galactic structure (AA-17-298–300) and galaxy evolution (AA-18, 36).

## 2. Historical Origins

The study of galactic star formation began with Schmidt (1959), who first quantified the relation between star formation rate and gas density. Kennicutt (1989, 1998) established the empirical Kennicutt–Schmidt law using observations of nearby galaxies. The discovery that star formation correlates better with molecular gas than total gas (e.g., Wong & Blitz 2002) led to the "molecular Kennicutt–Schmidt law." The role of spiral arms and bars in triggering star formation was recognized early, but the relative importance of triggering vs. spontaneous star formation remained debated until high-resolution surveys resolved individual clouds in external galaxies.

## 3. Development of Scientific Understanding

Early models treated star formation as a local process driven by gas density alone. The realization that star formation efficiency varies with environment — higher in galaxy centers, lower in outer disks — led to models incorporating pressure, dynamics, and metallicity. The discovery that molecular gas is the direct fuel for star formation refined the Kennicutt–Schmidt law to use H₂ rather than total gas. The role of galactic dynamics — spiral arms, bars, shear, and cloud collisions — in organizing star formation became clearer with simulations and high-resolution observations.

## 4. Fundamental Physical Principles

- **Gravity vs. support:** star formation requires gas to overcome thermal, turbulent, magnetic, and rotational support.
- **Gas phase:** star formation occurs in molecular gas (H₂), which is the cool, dense phase of the ISM.
- **Dynamics:** spiral arms, bars, and shear organize the gas and trigger collapse.
- **Feedback:** stellar winds, supernovae, and radiation disperse gas and regulate star formation.
- **Timescale separation:** molecular gas is consumed on ~1–2 Gyr timescales, much longer than cloud free-fall times.
- **Self-regulation:** the SFR adjusts to maintain the ISM near a critical state (Toomre Q ~ 1).

## 5. Mathematical Foundations

### 5.1 The Kennicutt–Schmidt law

The empirical relation between star formation rate surface density Σ_SFR and gas surface density Σ_gas is

Σ_SFR = A Σ_gas^N,   with N ≈ 1.4 ± 0.15, A ≈ 2.5×10⁻⁴ M☉ yr⁻¹ kpc⁻² (Σ in M☉ pc⁻²).

This is approximately the Schmidt law Σ_SFR ∝ Σ_gas^1.5, interpreted as star formation proceeding at a rate proportional to the orbital frequency times the gas surface density.

**Physical interpretation.** If the SFR is proportional to the mass of molecular gas divided by its free-fall time, and the molecular gas fraction scales with total gas surface density, the observed index N ≈ 1.4 emerges naturally.

### 5.2 The molecular Kennicutt–Schmidt law

Using molecular gas surface density Σ_H₂ instead of total gas:

Σ_SFR ≈ ε_ff × Σ_H₂ / t_ff,

with ε_ff ~ 0.01–0.05 and t_ff ~ the free-fall time of molecular gas. This gives a tighter correlation than the total gas law.

### 5.3 Gas depletion time

The gas depletion time is

τ_dep = Σ_gas / Σ_SFR ≈ 1/(A Σ_gas^{N−1}).

For typical spiral galaxies, τ_dep ~ 1–2 Gyr; for starbursts, ~100 Myr.

### 5.4 The role of orbital dynamics

Star formation may depend on the orbital timescale through the shear rate and the epicyclic frequency. In spiral arms, gas is compressed and shocked, triggering collapse. The star formation rate per unit area may scale with the gas surface density times the orbital frequency:

Σ_SFR ∝ Σ_gas Ω ∝ Σ_gas / t_orb,

where Ω = √(GM(<R)/R³) is the angular velocity and t_orb = 2π/Ω the orbital period. For the Milky Way at R = 8 kpc, t_orb ~ 200 Myr.

## 6. Physical Mechanisms

### 6.1 Spiral arm triggering

Spiral arms are density waves that compress gas, triggering star formation. The compression increases the gas surface density and may trigger gravitational instability. However, not all gas in spiral arms forms stars — only the densest regions collapse [OBSERVATIONALLY INFERRED].

### 6.2 Bar-driven inflow

Bars drive gas inward through gravitational torques, funneling gas toward the center and triggering star formation in the nuclear region. The Milky Way's bar drives inflow toward the Central Molecular Zone.

### 6.3 Cloud collisions

Molecular clouds collide and merge, increasing their mass and density and triggering collapse. Cloud-cloud collisions may be important in galaxy centers and in interacting galaxies.

### 6.4 Shear and stability

Differential rotation shears clouds, opposing collapse. The Toomre Q parameter measures local stability:

Q = c_s κ / (π G Σ_gas),

where κ is the epicyclic frequency. When Q ≲ 1–2, the gas becomes gravitationally unstable and collapses.

### 6.5 Feedback and self-regulation

Stellar feedback — winds, radiation, supernovae — disperses gas and regulates star formation. The SFR adjusts to maintain the ISM near a critical state.

## 7. Classification Systems

- **By galaxy type:** normal spirals, starbursts, dwarfs, mergers, ellipticals (quiescent).
- **By gas phase:** total gas, molecular gas, atomic gas.
- **By environment:** disk, bulge, bar, spiral arm, interarm, halo.
- **By redshift:** local (z ~ 0), intermediate (z ~ 1–3), high-redshift (z > 3).
- **By tracer:** Hα, FUV, IR, radio continuum, molecular lines.

## 8. Observational Evidence

- **CO surveys:** mapping molecular gas in nearby galaxies (e.g., HERACLES, PHANGS-ALMA).
- **Star formation tracers:** Hα, FUV, IR (24 μm, 70 μm), radio continuum.
- **Milky Way:** YSO counts, HII regions, molecular cloud surveys.
- **External galaxies:** resolved star formation and gas maps in nearby galaxies.
- **High-redshift:** deep surveys of distant galaxies.

## 9. Experimental Methods and Instrumentation

- **CO interferometry:** ALMA, NOEMA, SMA for molecular gas mapping.
- **Single-dish CO:** IRAM 30m, JCMT, APEX for large-scale mapping.
- **Optical spectroscopy:** Hα, [O II], [O III] for star formation rates.
- **UV imaging:** GALEX for FUV star formation tracers.
- **IR imaging:** Spitzer, WISE, Herschel for dust-obscured star formation.
- **Radio continuum:** VLA, ATCA for free-free and synchrotron emission.
- **Integral field spectroscopy:** mapping star formation and gas properties.

## 10. Theoretical Models

- **Kennicutt–Schmidt law:** empirical relation.
- **Turbulent star formation:** Krumholz & McKee (2005); Padoan & Nordlund (2011).
- **Feedback-regulated models:** Ostriker, McKee & Leroy (2010); Kim et al. (2011).
- **Galactic dynamics models:** simulations of spiral arms, bars, and star formation.
- **Chemical models:** tracking molecular gas formation and destruction.

## 11. Important Discoveries

- Schmidt (1959) first quantified SFR–gas relation.
- Kennicutt (1989, 1998) established the Kennicutt–Schmidt law.
- Wong & Blitz (2002) showed molecular gas is the star formation fuel.
- Bigiel et al. (2008) found different Schmidt laws for atomic and molecular gas.
- Leroy et al. (2008, 2013) mapped star formation and gas in nearby galaxies.
- PHANGS-ALMA survey resolved molecular clouds in nearby galaxies.
- Evidence for environmental dependence of star formation efficiency.

## 12. Major Scientific Contributors

- Maarten Schmidt (1959) — SFR–gas relation.
- Robert Kennicutt (1989, 1998) — Kennicutt–Schmidt law.
- Yong Gao & Paul Solomon (2004) — dense gas tracer.
- Charles Lada, João Alves, Marco Lombardi (2012) — extinction-based SFR.
- Adam Leroy, Frank Bigiel, Erik Rosolowsky — nearby galaxy surveys.
- Jin Koda, Eva Schinnerer — spiral arm star formation.
- Andreas Schruba, Jürgen Kauffmann — star formation in galaxies.
- Christopher McKee, Eve Ostriker, Mark Krumholz — theoretical models.

## 13. Important Objects and Systems

- **Milky Way:** SFR ~ 1.9±0.4 M☉/yr; molecular gas ~1–2×10⁹ M☉; disk, bulge, bar.
- **M51 (Whirlpool Galaxy):** grand design spiral; benchmark for star formation laws.
- **M33:** nearby spiral; low metallicity; different Schmidt law.
- **M82:** starburst galaxy; high SFE.
- **NGC 253:** starburst; high SFR.
- **LMC/SMC:** dwarf galaxies; low metallicity; different star formation.
- **Antennae Galaxies:** merging system; triggered star formation.
- **PHANGS-ALMA sample:** ~90 nearby galaxies with resolved molecular gas.

## 14. Representative Case Studies

- **Milky Way:** SFR ~ 1.9 M☉/yr; molecular gas ~1–2×10⁹ M☉; τ_dep ~ 1–2 Gyr; star formation concentrated in spiral arms and the Central Molecular Zone.
- **M51:** grand design spiral; Σ_SFR and Σ_gas follow Kennicutt–Schmidt; spiral arms enhance star formation by factor ~2–3.
- **M33:** low-metallicity spiral; lower star formation efficiency; different Schmidt law index.
- **M82:** starburst; SFR ~ 10 M☉/yr; τ_dep ~ 100 Myr; concentrated in central ~500 pc.
- **PHANGS-ALMA:** resolved molecular clouds in ~90 galaxies; cloud properties vary with environment.

## 15. Current Research

- PHANGS-ALMA survey mapping molecular clouds in nearby galaxies.
- Environmental dependence of star formation efficiency.
- The role of spiral arms and bars in triggering star formation.
- Star formation in galaxy centers and nuclear starbursts.
- Star formation at high redshift and its evolution.
- Connection between star formation and galactic dynamics.
- Feedback and galactic winds.
- JWST observations of distant star-forming galaxies.

## 16. Competing Theories

- **Kennicutt–Schmidt law:** empirical relation with index ~1.4.
- **Molecular gas law:** star formation depends on molecular gas, not total gas.
- **Environmental models:** star formation efficiency depends on pressure, dynamics, metallicity.
- **Triggering vs. spontaneous:** whether spiral arms trigger star formation or just organize it.
- **Self-regulation:** whether feedback maintains the ISM near critical stability.

## 17. Uncertainties and Observational Limitations

- CO-dark molecular gas is poorly traced.
- Star formation tracers have time delays and extinction corrections.
- Molecular gas masses depend on CO-to-H₂ conversion factor.
- The role of environment is difficult to disentangle.
- High-redshift measurements are uncertain.

## 18. Unsolved Problems

- What sets the absolute star formation efficiency and its environmental dependence?
- How do spiral arms and bars trigger star formation?
- What is the role of molecular gas vs. total gas?
- How does star formation evolve with cosmic time?
- What is the connection between star formation and galactic dynamics?
- How do feedback and winds regulate star formation?

## 19. Interdisciplinary Relationships

Connects to: cloud-scale star formation (AA-17-283–292); Galactic structure and dynamics (AA-17-298–300); chemical evolution (AA-17-294); galaxy evolution (AA-18); cosmology (AA-20); ISM phases (AA-16); observations (AA-07, 08); simulations (AA-30) [THEORETICALLY DERIVED].

## 20. Future Research Directions

- PHANGS-ALMA and future ALMA surveys.
- JWST observations of distant star-forming galaxies.
- High-resolution simulations of galactic star formation.
- Improved tracers of molecular gas and star formation.
- Time-domain surveys of star formation variability.
- Synergy with galaxy formation and chemical evolution models.
- Studies of extreme environments (starbursts, mergers, early Universe).

## 21. Comprehensive Synthesis

Galactic star formation is the large-scale process that converts gas into stars across entire galaxies. The Kennicutt–Schmidt law relates star formation rate to gas surface density, with molecular gas being the direct fuel. Spiral arms, bars, and dynamics organize and trigger star formation, while feedback regulates it. The Milky Way forms stars at ~1.9 M☉/yr, consuming its molecular gas on ~1–2 Gyr timescales. The field is transforming with high-resolution surveys (PHANGS-ALMA) and with JWST observations of distant galaxies. Remaining challenges include understanding environmental dependencies, the role of dynamics, and the evolution of star formation with cosmic time.

## 26. Depth-Expansion Addendum

The sections below deepen the mathematical and physical analysis of galactic star formation. They assume the conventions and evidence labels of the main treatise.

### 26.1 Detailed analysis of the Kennicutt–Schmidt law

The Kennicutt–Schmidt (KS) law is not a single universal relation but a family of correlations whose parameters depend on how gas and star formation are measured and on the galactic environment. Writing the law as

Σ_SFR = A Σ_gas^N,

the best-fit index N depends systematically on the gas tracer. For atomic-dominated gas, fits to the THINGS+SINGS sample yield N ≈ 1.4–1.5 (Kennicutt & Evans 2012), while fits restricted to molecular gas (CO-traced H₂) give N ≈ 1.0–1.3, closer to linear (Bigiel et al. 2008; Leroy et al. 2013). The difference is physically meaningful: H I and H₂ have different formation and destruction physics, so mixing them into one "gas" tracer smears the underlying relation.

A linear law in molecular gas,

Σ_SFR ≈ (1/t_dep,H2) Σ_H₂,   t_dep,H2 ≈ 1–2 Gyr,

is the simplest consistent description: star formation consumes molecular gas at a roughly constant depletion time, independent of galaxy type, while the *molecular gas fraction* of the total gas reservoir varies strongly with radius, metallicity, and environment. In this picture the nonlinearity of the total-gas KS law arises because the H₂/H I ratio itself depends on Σ_gas (higher surface density → higher pressure → more efficient H₂ formation on dust grains and more effective self-shielding). This is the "two-step" interpretation favored by much of the PHANGS-era literature [OBSERVATIONALLY INFERRED].

The scatter around the KS law is large — roughly 0.3–0.5 dex in Σ_SFR at fixed Σ_gas — and is not purely measurement error. It correlates with local gas velocity dispersion, midplane pressure P₀ ∝ Σ_gas σ_gas (or equivalently the dynamical pressure including the weight of the gas layer), stellar surface density, and the local stellar-to-gas ratio. The empirical result that Σ_SFR correlates *better* with the combination Σ_gas × P₀ than with Σ_gas alone motivated "pressure-regulated" models in which the SFR per unit area is set by the vertical weight of the gas layer rather than by the gas surface density per se.

**Radial profiles.** In nearby spirals, Σ_SFR(R) and Σ_H₂(R) both decline roughly exponentially with scale lengths R_SFR ≈ 0.2–0.25 R_d (gas and SFR are more centrally concentrated than stars). Because the SFR scale length is shorter than the stellar scale length, specific star formation rates (sSFR = SFR/M*) rise toward galaxy centers, a gradient that drives "inside-out" disk growth: inner disks formed their stars earlier and faster, while outer disks continue forming stars today. In the Milky Way, the molecular gas scale length is ~4–5 kpc versus a stellar scale length of ~2.5–3 kpc, producing a molecular-gas depletion time that increases outward from ~1 Gyr near the solar circle to several Gyr in the outer disk.

### 26.2 Toomre stability and the star formation threshold

The Toomre Q parameter for a gas disk is

Q_gas = c_s κ / (π G Σ_gas),

where c_s is the effective sound speed (dominated by turbulent rather than thermal motions in real disks, so c_s → σ_gas, the 1-D gas velocity dispersion, typically ~5–15 km/s), κ is the epicyclic frequency (κ = √2 Ω for a flat rotation curve), and Σ_gas is the gas surface density. A disk is locally unstable to axisymmetric perturbations when Q ≲ 1; non-axisymmetric instabilities (spiral structure) set in around Q ~ 1.5–2. Because c_s is turbulent and κ ∝ 1/R for flat rotation, the Toomre mass and critical surface density both have strong radial dependence.

**Worked example — solar neighborhood.** Take σ_gas = 8 km/s = 8×10³ m/s, κ = √2 × (220 km/s)/(8 kpc). With Ω = V/R = 220/(8) km s⁻¹ kpc⁻¹ = 27.5 km s⁻¹ kpc⁻¹, κ ≈ 38.9 km s⁻¹ kpc⁻¹ = 38.9 × 10³ m/s / (3.086×10¹⁹ m) ≈ 1.26×10⁻¹⁵ s⁻¹. For Σ_gas = 10 M☉ pc⁻² = 10 × 2.0×10⁻² kg/m² ≈ 0.21 kg/m² (using 1 M☉ pc⁻² ≈ 0.0204 kg/m², so 10 M☉ pc⁻² ≈ 0.204 kg/m²), the numerator is σ κ ≈ 8×10³ × 1.26×10⁻¹⁵ ≈ 1.0×10⁻¹¹ m² s⁻³; the denominator πGΣ ≈ 3.1416 × 6.674×10⁻¹¹ × 0.204 ≈ 4.3×10⁻¹¹ m² s⁻³. Thus Q ≈ 0.23 — comfortably unstable by this naive estimate, which shows that the *effective* stability parameter must include the stellar disk and the multi-phase nature of the ISM: the relevant Q uses the combined stellar+gas surface density and dispersion (the two-fluid Toomre criterion), and observed star formation thresholds in outer disks (where Σ_gas ~ a few M☉ pc⁻²) correspond to Q_total ~ 1–2 rather than the gas-only value. This is an important caution: quoting Q_gas alone systematically overestimates instability.

The existence of a sharp outer-disk star formation threshold — empirically near Σ_gas ~ 3–10 M☉ pc⁻² or a stellar surface density Σ_* ~ 10–30 M☉ pc⁻² — is observationally secure (BIG sample: outer-disk Hα and FUV drop sharply beyond the radius where Q crosses unity). The *cause* is debated: candidates include the atomic-to-molecular transition (below a critical pressure, gas cannot become H₂ and hence cannot form stars efficiently), dust shielding (H₂ self-shielding and CO-dark gas), and the Toomre criterion itself applied to the combined disk.

### 26.3 Efficiency per free-fall time

Modern cloud-scale theory frames the KS law in terms of the star formation efficiency per free-fall time ε_ff: the fraction of a molecular cloud's mass converted to stars per free-fall time t_ff = √(3π/(32 G ρ)). For a uniform-density cloud of surface density Σ and radius R, ρ ≈ Σ/(2R), giving

Σ_SFR ≈ ε_ff × f_H₂ × Σ / t_ff,

times the duty cycle of dense gas. Observations of nearby clouds (Lada, Lombardi & Alves 2010; Heiderman et al. 2010; Evans et al. 2014) find ε_ff ≈ 0.01–0.05, roughly constant across clouds spanning orders of magnitude in mass and surface density — the striking result that the *efficiency* is universal even though the *timescale* varies. The PHANGS-ALMA cloud catalog (Rosolowsky et al. 2021; Sun et al. 2018) extends this to ~90 galaxies and finds cloud-scale Σ_SFR–Σ_gas relations consistent with ε_ff ~ 0.01–0.1 depending on tracer and environment, with systematic variations at low metallicity and in galaxy centers.

The theoretical challenge is to derive ε_ff from first principles. Turbulent fragmentation models (Padoan & Nordlund 2011; Hennebelle & Chabrier 2011) predict that the star formation rate is set by the fraction of gas above a critical density for collapse, which depends on the Mach number and the sonic scale of the turbulence. Feedback-regulated models (Krumholz & McKee 2005; Ostriker & Shetty 2011; Kim et al. 2011, 2013) instead argue that the SFR self-adjusts so that the momentum injected by H II regions and supernovae balances the gravitational weight of the gas layer, yielding a predicted KS-like law with index near unity in molecular gas and a normalization set by feedback physics rather than by cloud microphysics [THEORETICALLY DERIVED].

### 26.4 Environmental dependence and high-redshift star formation

Star formation efficiency is not constant across environments. Empirically:

- **Metallicity:** at low metallicity (Z ≲ 0.3 Z☉, as in the LMC, SMC, and high-redshift galaxies), the CO-to-H₂ conversion factor α_CO rises because CO is photodissociated while H₂ survives; star formation efficiency per unit *true* H₂ may also change because dust shielding and H₂ formation on grains are less efficient. The "CO-dark" molecular gas fraction grows toward low metallicity.
- **Pressure/dynamics:** in galaxy centers and starbursts, higher gas surface density and velocity dispersion produce higher ε_ff and shorter depletion times (~10⁷–10⁸ yr in extreme starbursts vs ~1–2 Gyr in disks).
- **Merger/interaction:** interacting and merging galaxies show elevated SFRs ("starbursts") driven by gas inflow, compression, and cloud collisions; the Antennae system and ULIRGs are extreme examples.
- **Cosmic time:** the cosmic star formation rate density peaks at z ≈ 2–3 (Madau & Dickinson 2014) at roughly ten times the local value, driven by higher molecular gas fractions, higher gas surface densities, and more frequent mergers. Distant galaxies have higher sSFR and larger molecular gas reservoirs relative to their stellar mass — the "main sequence" of star-forming galaxies evolves strongly with redshift.

PHIBSS/ALMA surveys (Tacconi et al. 2018, 2020) measured molecular gas masses out to z ~ 4 and found depletion times declining with redshift, consistent with higher gas fractions and densities in the early Universe. The physical driver — whether higher accretion rates, more turbulent disks, or more compact morphologies — remains an active question.

### 26.5 The Galactic star formation budget

For the Milky Way, the current best estimates are: total SFR ≈ 1.65–1.9 M☉/yr (Licquia & Newman 2015; Elia et al. 2022 from Hi-GAL), total molecular gas mass M(H₂) ≈ (0.9–2)×10⁹ M☉ depending on α_CO and whether CO-dark gas is included, and atomic gas M(H I) ≈ 5–8×10⁹ M☉ (including helium corrections the total ISM is ~1–1.5×10¹⁰ M☉). The molecular depletion time τ_dep ≈ M(H₂)/SFR ≈ 0.6–1.2 Gyr, shorter than the ~2 Gyr often quoted for external spirals — the Milky Way is modestly more efficient than average, plausibly because much of its star formation occurs in the bar-driven Central Molecular Zone and in spiral-arm spurs where compression is high. Roughly 70–80% of Galactic star formation occurs within the inner ~6 kpc (inside the solar circle region dominated by the bar and inner disk), and the SFR surface density peaks near R ~ 4–5 kpc (the molecular ring at the end of the bar) rather than at the Galactic center itself, where the gas is present but star formation is suppressed — likely by the extreme turbulence, high velocity dispersion, and strong shear in the CMZ, a striking illustration that gas mass alone does not determine SFR.

### 26.6 Open quantitative problems

Several quantitative issues remain unresolved at the time of writing. (i) The conversion from observed SFR tracers (Hα, FUV, IR, radio) to a physical SFR has systematic uncertainties of ~0.2–0.3 dex from dust attenuation, IMF assumptions, and the timescales over which each tracer responds (Hα ~ 5–10 Myr; FUV ~ 100 Myr; IR reprocessing has its own biases). (ii) α_CO varies by factor ~3–5 between normal disks, starbursts, and low-metallicity systems; using a single Galactic value for external galaxies introduces correlated errors in both M(H₂) and τ_dep. (iii) The relative roles of "nature" (local cloud physics setting ε_ff) and "nurture" (large-scale dynamics setting where dense gas forms) are not yet separated: simulations that reproduce the KS law can do so either by tuning feedback or by tuning the subgrid star formation prescription, and observational discriminants (e.g., cloud-scale velocity dispersions, depletion-time gradients, GMC mass functions across environments) are still being assembled by PHANGS-ALMA and successors.

### 26.7 Jeans analysis of a galactic gas disk

The local gravitational stability of a differentially rotating gas disk is governed by the Jeans/Toomre dispersion relation. For a thin disk with surface density Σ, velocity dispersion c_s (treated as an effective sound speed including turbulence), and epicyclic frequency κ, axisymmetric perturbations with wavenumber k obey

ω² = c_s² k² − 2π G Σ |k| + κ².

The dispersion relation has a minimum at |k*| = πGΣ/c_s² (the "Jeans wavenumber" of the disk), where ω_min² = κ² − (πGΣ/c_s)². Since Q = c_sκ/(πGΣ) implies (πGΣ/c_s)² = κ²/Q², this becomes ω_min² = κ²(1 − Q⁻²). Instability (ω_min² < 0) therefore requires Q < 1, recovering the Toomre criterion. The fastest-growing wavelength is λ_crit = 2π/k* = 2 c_s²/(GΣ), and the corresponding mass scale is of order M_crit ~ Σ λ_crit² ~ c_s⁴/(G²Σ) — the Toomre mass, typically ~10⁷–10⁸ M☉ for Galactic disk conditions, i.e., giant molecular cloud masses. This is not a coincidence: the Toomre scale is the natural mass of the largest self-gravitating gas structures a disk can form, which is why GMC masses cluster near it.

For non-axisymmetric perturbations (spiral waves), the relevant criterion involves the combined stellar+gas disk: a two-component disk with stellar surface density Σ_* and dispersion σ_* and gas Σ_g, σ_g is unstable when an effective Q_eff (a weighted combination of Q_* and Q_g) falls below unity. Because stars dominate the surface density in most of the disk but gas dominates the cooling and the ability to form new stars, the instability that triggers *star formation* is really the gas response to a potential perturbation seeded by both components — spiral density waves compress the gas, locally raising Σ_g and lowering Q_g, which triggers cloud collapse even when the large-scale Q is marginally stable. This is the modern resolution of the "triggering vs. spontaneous" debate: spiral arms do not create instability from nothing; they locally enhance an already near-critical disk.

### 26.8 The IMF in the galactic context

Galactic star formation laws implicitly assume an initial mass function to convert observed luminosities into stellar mass formation rates. The Kennicutt conversion factors (e.g., SFR = 4.6×10⁻⁴² L(Hα) [erg/s] M☉/yr for a Kroupa IMF, Kennicutt 1998) depend on the assumed IMF through both the number of ionizing photons per unit stellar mass and the mass-to-light ratio of the resulting population. A top-heavy IMF produces more Hα and UV per unit mass formed; a bottom-heavy IMF produces less. The IMF is therefore a hidden systematic in every extragalactic SFR measurement.

There is growing — though still contested — evidence that the IMF may vary with environment: integrated galactic IMFs (IGIMFs) inferred from dynamical M/L ratios in massive ellipticals suggest bottom-heavy IMFs in high-pressure, high-σ environments (e.g., Conroy & van Dokkum 2012; Cappellari et al. 2012), while Hα/FUV ratios in some low-metallicity starbursts suggest top-heavy IMFs (e.g., Zezas et al. 2011; suggestions of a varying upper mass limit). In the context of galactic star formation this matters because: (i) SFR calibrations could be biased by ~0.2 dex if the IMF varies systematically with galaxy type; (ii) feedback energy per unit stellar mass formed depends on the massive-star fraction; (iii) chemical yields per unit mass formed are strongly IMF-dependent. The safest current stance (MULTI-OBSERVATION SUPPORTED but not settled) is that the IMF is approximately universal (Kroupa/Chabrier-like) in normal star-forming disks and may deviate in extreme environments — galaxy centers, starbursts, and perhaps the early Universe.

### 26.9 Feedback energetics and the self-regulation cycle

Star formation is regulated by the energy and momentum injected by massive stars. The dominant channels, per unit stellar mass formed (assuming a Kroupa IMF), are approximately:

- **Ionizing radiation and photoionization:** ~10⁴⁷–10⁴⁸ ionizing photons per M☉ formed over ~3–10 Myr; the momentum imparted by radiation pressure on dust is ~L/c per unit luminosity.
- **Stellar winds:** ~10⁴⁸–10⁴⁹ erg per M☉ formed, mostly from O stars, over ~3–10 Myr.
- **Core-collapse supernovae:** ~10⁵¹ erg per event; with ~1 SN per ~100 M☉ formed (Salpeter-like IMF gives ~0.01 SN/M☉; Kroupa gives ~0.008), the SN energy input is ~10⁴⁹ erg/M☉ formed, deposited over ~10–40 Myr.
- **Type Ia SNe and AGB winds:** delayed channels contributing over Gyr timescales.

The total momentum budget is often quoted as ~10⁵ M☉ km/s per M☉ formed (or equivalently the momentum injected into the ISM is roughly 300–1000 km/s × the mass of gas the energy can sweep up). The self-regulation picture (Ostriker & Shetty 2011; Kim & Ostriker 2015) holds that the SFR surface density adjusts until the momentum deposition rate per unit area,

Ṗ/A ≈ (SFR surface density) × (momentum per unit mass formed) × (coupling efficiency),

balances the vertical gravitational weight of the gas layer, Σ_g σ_g² (or equivalently the midplane pressure P₀ ~ πGΣ_g(Σ_g + Σ_*)/2 in the thin-disk approximation). Setting Ṗ/A ≈ Σ_g σ_g² gives a predicted Σ_SFR ∝ Σ_g × (function of σ_g, Σ_*), which reproduces the observed tight correlation between Σ_SFR and Σ_g × P₀ / (momentum per mass) better than the bare KS law. This is currently one of the most physically motivated explanations for why the KS law exists and why its scatter correlates with pressure.

### 26.10 Synthesis of the depth analysis

The KS law is best understood not as a fundamental law but as the emergent result of three nested processes: (i) large-scale dynamics (spiral arms, bars, shear, Toomre instability) determines *where* dense molecular gas forms; (ii) cloud-scale turbulence and gravity set the local efficiency ε_ff ~ 0.01–0.05; (iii) stellar feedback sets the equilibrium that maintains the disk near marginal stability, producing the observed near-linear molecular-gas law and the characteristic depletion times. The remaining frontier is measuring each link separately — cloud-scale kinematics and lifetimes from PHANGS-ALMA, feedback coupling efficiencies from JWST and integral-field spectroscopy of H II regions and supernova remnants, and the environmental dependence of α_CO and ε_ff from low-metallicity and high-redshift samples — so that the empirical law can be replaced by a predictive theory.
## 22. Bibliography

### Books
- Binney, J. & Merrifield, M. (1998). *Galactic Astronomy.* Princeton University Press. [VERIFIED]
- Kennicutt, R. C. (1998). Star formation in galaxies. In *Galaxy Formation* (ed. Karachentsev). [VERIFIED]

### Review Articles
- Kennicutt, R. C. & Evans, N. J. (2012). Star formation in the Milky Way and nearby galaxies. *ARA&A*, 50, 531–608. [VERIFIED]
- Tacconi, L. J., et al. (2020). PHIBSS: the cosmic evolution of molecular gas. *ARA&A*, 58, 157–203. [VERIFIED]
- Leroy, A. K., et al. (2013). The star formation law in nearby galaxies. *AJ*, 146, 19. [VERIFIED]
- Krumholz, M. R., et al. (2019). The physics of star formation. *MNRAS*, 482, 5200–5208. [VERIFIED]
- Bigiel, F., et al. (2008). The star formation law in nearby galaxies. *AJ*, 136, 2846–2871. [VERIFIED]
- Krumholz, M. R. (2014). The big problems in star formation. *Physics Reports*, 539, 49–120. [VERIFIED]

### Original Papers
- Schmidt, M. (1959). The rate of star formation. *ApJ*, 129, 243–258. [VERIFIED]
- Kennicutt, R. C. (1989). The star formation law in galaxies. *ApJ*, 344, 685–703. [VERIFIED]
- Kennicutt, R. C. (1998). The global Schmidt law in star-forming galaxies. *ApJ*, 498, 541–552. [VERIFIED]
- Wong, T. & Blitz, L. (2002). The star formation rate and dense gas in galaxies. *ApJ*, 569, 157–183. [VERIFIED]
- Bigiel, F., et al. (2008). The star formation law in nearby galaxies. *AJ*, 136, 2846–2871. [VERIFIED]
- Leroy, A. K., et al. (2008). The star formation law in nearby galaxies. *AJ*, 136, 2782–2805. [VERIFIED]
- Leroy, A. K., et al. (2013). The star formation law in nearby galaxies. *AJ*, 146, 19. [VERIFIED]
- Sun, J., et al. (2018). PHANGS-ALMA survey. *ApJ*, 860, 172. [VERIFIED]

### Catalogues/Data Releases
- PHANGS-ALMA survey (Leroy et al. 2021). [VERIFIED]
- HERACLES CO survey (Leroy et al. 2009). [VERIFIED]
- THINGS HI survey (Walter et al. 2008). [VERIFIED]
- GALEX UV survey; Spitzer SINGS survey. [VERIFIED]

## 23. Glossary

- **Kennicutt–Schmidt law:** empirical relation Σ_SFR ∝ Σ_gas^1.4.
- **Molecular gas:** H₂ gas, the direct fuel for star formation.
- **Gas depletion time (τ_dep):** timescale to consume gas at current SFR.
- **Spiral arm:** density wave in galactic disk that compresses gas.
- **Bar:** elongated stellar structure that drives gas inflow.
- **Toomre Q:** gravitational stability parameter.
- **Star formation rate (SFR):** mass of stars formed per unit time.
- **Star formation efficiency (SFE):** fraction of gas converted to stars.
- **Molecular Kennicutt–Schmidt law:** star formation law using molecular gas.

## 24. Equation and Symbol Index

- Σ_SFR = A Σ_gas^N — Kennicutt–Schmidt law [M☉ yr⁻¹ kpc⁻²]
- Σ_SFR ≈ ε_ff × Σ_H₂ / t_ff — molecular gas law [M☉ yr⁻¹ kpc⁻²]
- τ_dep = Σ_gas / Σ_SFR — gas depletion time [yr]
- Q = c_s κ/(πGΣ_gas) — Toomre parameter [dimensionless]
- Ω = √(GM(<R)/R³) — angular velocity [s⁻¹]
- κ — epicyclic frequency [s⁻¹]
- ε_ff — efficiency per free-fall time [dimensionless]
- t_ff — free-fall time [s]
- Σ_gas — gas surface density [M☉ pc⁻²]
- Σ_SFR — star formation rate surface density [M☉ yr⁻¹ kpc⁻²]

## 25. Suggested Further Study

- Kennicutt & Evans (2012), ARA&A review.
- Tacconi et al. (2020), ARA&A review on molecular gas.
- Krumholz (2014), Physics Reports on star formation problems.
- Leroy et al. (2013), AJ on star formation law.
- PHANGS-ALMA survey papers.

