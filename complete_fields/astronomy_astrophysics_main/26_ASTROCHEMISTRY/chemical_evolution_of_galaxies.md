---
domain_id: AA-26-457
title: Chemical Evolution of Galaxies
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: astrochemistry-writer-26
keywords: [chemical evolution, galactic chemical evolution, metallicity, mass-metallicity relation, chemical enrichment, star formation history, galactic archaeology, stellar populations]
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, THEORETICALLY DERIVED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/26_ASTROCHEMISTRY/chemical_evolution_of_galaxies.md
document_type: document
last_reviewed: 2026-11-24
---

# Chemical Evolution of Galaxies


## Abstract

Chemical evolution is the study of how galaxies enrich their gas and stars with heavy elements over cosmic time through nucleosynthesis, star formation, gas accretion, and outflows. The chemical composition of a galaxy — its metallicity and detailed elemental abundances — encodes its star-formation history, gas flows, and feedback processes. This treatise reviews the theoretical framework of galactic chemical evolution (GCE) models, the observed mass–metallicity relation and its redshift evolution, the radial metallicity gradients in disk galaxies, the [α/Fe]–[Fe/H] diagram as a star-formation timescale diagnostic, the role of gas accretion and outflows, the chemical signatures of accreted satellite galaxies, and the connection between chemical evolution and the formation of stars, planets, and life. The field combines stellar spectroscopy, nebular spectroscopy, chemical evolution models, and cosmological simulations to reconstruct the chemical history of galaxies from the early universe to the present day.

## 1. Definition and Scope

Chemical evolution is the study of how the chemical composition of a galaxy changes over time. The key processes:

- **Nucleosynthesis**: stars produce heavy elements (metals) through fusion, neutron capture, and explosive processes.
- **Star formation**: stars form from gas enriched by previous generations of stars.
- **Gas accretion**: pristine gas accretes onto galaxies, diluting metallicity.
- **Outflows**: supernova-driven winds expel metals from galaxies.
- **Mixing**: gas is mixed within and between galaxies.

The scope includes the mass–metallicity relation, radial metallicity gradients, the [α/Fe]–[Fe/H] diagram, chemical tagging, galactic archaeology, and the connection to cosmology and planet formation.

## 2. Historical Origins

- **1957**: B²FH paper established nucleosynthetic origins of elements.
- **1970s**: Tinsley (1978) developed the first quantitative chemical evolution models; Schmidt (1963) proposed the star-formation law.
- **1980s**: Chiappini, Matteucci & Gratton (1997) developed the two-infall model for the Milky Way disk.
- **1990s**: Large spectroscopic surveys (Edvardsson et al. 1993) mapped the [α/Fe]–[Fe/H] diagram; Searle & Zinn (1978) proposed halo accretion.
- **2000s–present**: APOGEE, GALAH, Gaia-ESO provide detailed abundances for ~10^6 stars; JWST probes high-z metallicity.

## 3. Theoretical Framework

### 3.1 The basic equations

The evolution of gas mass and metallicity in a galaxy is governed by:

    dM_gas/dt = −SFR + Ṁ_in − Ṁ_out
    d(M_gas·Z)/dt = −Z·SFR + Σ_i ∫ y_i(τ)·SFR(t−τ) dτ + Z_in·Ṁ_in − Z·Ṁ_out

where M_gas is the gas mass, SFR the star-formation rate, y_i the yield of element i, Ṁ_in the gas inflow rate, Ṁ_out the outflow rate, and Z_in the metallicity of infalling gas.

### 3.2 The closed-box model

In the simplest model (no inflow/outflow), the metallicity is:

    Z = y·ln(M_gas(0)/M_gas(t)) = y·ln(1/f_gas)

where y is the net yield and f_gas the gas fraction. This model underpredicts enrichment because real galaxies accrete pristine gas and drive metal-rich outflows.

### 3.3 The leaky-box model

Adding outflows:

    Z = (y/λ)·ln(1 + λ·(1−f_gas)/f_gas)

where λ is the outflow efficiency (mass loading factor). Outflows reduce metallicity by expelling metals.

### 3.4 The infall model

Adding inflow of pristine gas:

    dM_gas/dt = −SFR + Ṁ_in
    Z evolves as gas is diluted by pristine inflow and enriched by stellar yields.

The Milky Way disk is well-described by a two-infall model: rapid early infall forming the halo/thick disk, followed by slower infall forming the thin disk.

### 3.5 Time-delay model

Because Fe is produced partly by SNe Ia with delay times ~0.1–10 Gyr while α elements come promptly from ccSNe, the [α/Fe]–[Fe/H] diagram traces star-formation timescale:

- **High-α sequence**: rapid early enrichment; [α/Fe] ~ +0.3.
- **Low-α sequence**: delayed SNe Ia dilution; [α/Fe] ~ 0.

## 4. Observational Diagnostics

### 4.1 The mass–metallicity relation

The gas-phase metallicity (typically O/H) correlates with stellar mass:

    12 + log(O/H) = a + b·log(M*/M⊙)

with slope b ~ 0.3–0.4 at z ~ 0, steepening at high z. The relation reflects:
- **Deeper potential wells**: massive galaxies retain metals better.
- **Higher star-formation efficiency**: massive galaxies convert gas to stars more efficiently.
- **Outflows**: low-mass galaxies lose metals more easily.

The relation evolves with redshift: at z ~ 2, galaxies are ~0.3–0.5 dex more metal-poor at fixed mass.

### 4.2 Radial metallicity gradients

Disk galaxies show radial metallicity gradients:

    d[O/H]/dR ≈ −0.04 to −0.07 dex/kpc (Milky Way)

The gradients reflect:
- **Inside-out formation**: inner disk forms first, enriched earlier.
- **Radial migration**: stars move radially, mixing abundances.
- **Gas flows**: radial gas flows transport metals.

### 4.3 The [α/Fe]–[Fe/H] diagram

The [α/Fe] vs [Fe/H] diagram is a powerful diagnostic of star-formation history:

- **High-α sequence**: [α/Fe] ~ +0.3, [Fe/H] ~ −1 to 0; rapid early enrichment.
- **Low-α sequence**: [α/Fe] ~ 0, [Fe/H] ~ −0.5 to +0.5; delayed SNe Ia.
- **Transition**: "knee" at [Fe/H] ~ −1; marks the onset of SNe Ia.

### 4.4 Chemical tagging

Chemical tagging uses detailed abundance patterns to associate field stars with disrupted clusters/streams. Stars from the same cluster have identical chemistry; field stars with similar chemistry may have originated from the same cluster.

## 5. Chemical Evolution in the Milky Way

### 5.1 The halo

The stellar halo is metal-poor ([Fe/H] ~ −2 to −1) and α-enhanced ([α/Fe] ~ +0.3). It formed early (~10–13 Gyr ago) from rapid star formation and accretion of dwarf galaxies.

### 5.2 The thick disk

The thick disk is intermediate ([Fe/H] ~ −0.7, [α/Fe] ~ +0.3). It formed early (~8–10 Gyr ago) from rapid star formation, possibly triggered by a major merger.

### 5.3 The thin disk

The thin disk spans [Fe/H] ~ −0.5 to +0.5 with a radial gradient of ~−0.05 dex/kpc. It formed over ~8 Gyr with declining star-formation rate and ongoing gas accretion.

### 5.4 The bulge

The bulge is metal-rich ([Fe/H] ~ 0 to +0.5) and α-enhanced ([α/Fe] ~ +0.3). It formed early (~10 Gyr ago) from rapid star formation, possibly in a bar-driven starburst.

## 6. Chemical Evolution in Other Galaxies

### 6.1 Dwarf galaxies

Dwarf galaxies are metal-poor and show steep mass–metallicity relations. They have bursty star-formation histories and strong outflows.

### 6.2 Starburst galaxies

Starburst galaxies have high star-formation rates and metal-rich gas. They drive strong outflows that enrich the circumgalactic medium.

### 6.3 Elliptical galaxies

Elliptical galaxies are metal-rich and α-enhanced. They formed early from rapid star formation and subsequent quenching.

### 6.4 High-redshift galaxies

At z > 2, galaxies are more metal-poor and show stronger outflows. JWST is probing the earliest chemical enrichment.

## 7. Gas Flows and Feedback

### 7.1 Gas accretion

Galaxies accrete pristine gas from the cosmic web and from satellite galaxies. The accretion dilutes metallicity and fuels star formation.

### 7.2 Outflows

Supernova-driven winds and AGN feedback expel gas and metals:
- **Mass loading factor**: Ṁ_out/SFR ~ 0.1–10 depending on galaxy mass.
- **Metal loading factor**: metals are preferentially expelled; Z_out > Z_gas.
- **Effects**: reduce metallicity, enrich circumgalactic medium, quench star formation.

### 7.3 Radial flows

Gas flows radially in disk galaxies, transporting metals and angular momentum. The flows affect metallicity gradients and star-formation histories.

### 7.4 Galactic fountains

Gas is expelled from the disk, cools in the halo, and returns — a "galactic fountain" that mixes metals and fuels star formation.

## 8. Chemical Tagging and Galactic Archaeology

### 8.1 Chemical tagging

Chemical tagging uses detailed abundance patterns to associate stars with their birth clusters/streams. Stars from the same cluster have identical chemistry; field stars with similar chemistry may have originated from the same cluster.

### 8.2 Galactic archaeology

Galactic archaeology uses stellar abundances to reconstruct the formation history of the Galaxy:
- **Stellar ages**: from isochrones, asteroseismology.
- **Chemical abundances**: from spectroscopy.
- **Kinematics**: from Gaia astrometry.

### 8.3 Accreted satellites

The Gaia-Enceladus/Sausage-Elixir merger (~10 Gyr ago) contributed stars to the halo and thick disk. Chemical tagging identifies accreted satellites by their distinct chemistry.

## 9. The Connection to Planet Formation and Life

### 9.1 Metallicity and planet formation

Stellar metallicity correlates with planet formation:
- **Giant planets**: occurrence rate rises steeply with [Fe/H]; core-accretion models explain this.
- **Terrestrial planets**: less metallicity-dependent; may form around metal-poor stars.
- **Habitable zones**: metallicity affects the availability of heavy elements for planet formation.

### 9.2 Chemical evolution and habitability

Chemical evolution affects habitability:
- **Metallicity**: higher metallicity → more heavy elements → more planets.
- **C/O ratio**: affects atmospheric chemistry of forming planets.
- **N/O ratio**: affects nitrogen availability.
- **Galactic environment**: spiral arms, molecular clouds, supernovae.

### 9.3 The Galactic habitable zone

The "Galactic habitable zone" is the region of the Galaxy where conditions are suitable for life:
- **Not too close to the Galactic Center**: high radiation, frequent supernovae.
- **Not too far out**: low metallicity, fewer heavy elements.
- **In the disk**: sufficient metals for planet formation.

## 10. Observational Evidence

### 10.1 Stellar spectroscopy

- **APOGEE** (SDSS-IV): ~700,000 red giants; [Fe/H], [α/Fe], detailed abundances.
- **GALAH**: ~600,000 stars; up to 30 elemental abundances.
- **Gaia-ESO**: ~100,000 stars; detailed abundances.
- **LAMOST**: ~10 million stars; low-resolution abundances.
- **4MOST, WEAVE**: upcoming; ~20 million spectra planned.

### 10.2 Nebular spectroscopy

- **H II regions**: optical emission lines; gas-phase abundances.
- **Planetary nebulae**: optical/IR lines; nucleosynthetic yields.
- **Supernova remnants**: optical/IR/X-ray lines; explosive nucleosynthesis.

### 10.3 High-redshift observations

- **JWST**: NIRSpec, NIRCam — metallicity at z > 6.
- **ALMA**: [C II], [O III] lines — metallicity at high z.
- **VLT, Keck**: rest-optical spectroscopy of high-z galaxies.

## 11. Chemical Evolution Models

### 11.1 One-zone models

Simple models treating the galaxy as a single zone; predict average metallicity and abundance ratios.

### 11.2 Multi-zone models

Models with radial and/or vertical structure; predict metallicity gradients and abundance distributions.

### 11.3 Hydrodynamic models

Cosmological simulations (EAGLE, IllustrisTNG, FIRE) with chemical evolution; predict galaxy scaling relations and chemical abundances.

### 11.4 Chemical tagging models

Models predicting the distribution of chemical abundances in the Galaxy; used to identify accreted satellites.

## 12. Important Discoveries

- **Mass–metallicity relation** (1970s–present): metallicity correlates with mass.
- **Radial metallicity gradients** (1980s–present): metallicity declines with radius.
- **[α/Fe]–[Fe/H] diagram** (1990s–present): star-formation timescale diagnostic.
- **Gaia-Enceladus merger** (2018): accreted satellite identified chemically.
- **High-z metallicity** (2000s–present): galaxies are metal-poor at high z.
- **Chemical tagging** (2010s–present): field stars associated with clusters.

## 13. Major Contributors

- **Beatrice Tinsley**: chemical evolution theory.
- **Francesca Matteucci**: GCE models.
- **Cristina Chiappini**: two-infall model.
- **John Norris**: chemical tagging.
- **Sean Ryan**: GALAH survey.
- **David Lambert**: stellar abundances.
- **Ann Boesgaard**: metal-poor stars.
- **Timothy Beers**: metal-poor surveys.
- **Héctor Méndez**: abundance analysis.
- **Jorge Meléndez**: solar twins.

## 14. Important Objects and Systems

- **Milky Way**: halo, thick disk, thin disk, bulge.
- **Dwarf galaxies**: Draco, Ursa Minor, I Zw 18.
- **Starburst galaxies**: M82, NGC 253.
- **Elliptical galaxies**: M87, NGC 4472.
- **High-z galaxies**: LBGs, DLAs, JWST sources.
- **Stellar streams**: Gaia-Enceladus, Sequoia.

## 15. Representative Case Studies

### 15.1 The Milky Way's chemical history

The Milky Way's halo formed early (~10–13 Gyr ago) from rapid star formation and accretion. The thick disk formed ~8–10 Gyr ago from rapid star formation, possibly triggered by a major merger. The thin disk formed over ~8 Gyr with declining star formation and ongoing gas accretion. The bulge formed early (~10 Gyr ago) from rapid star formation.

### 15.2 The mass–metallicity relation

The mass–metallicity relation reflects the balance of star formation, gas accretion, and outflows. Low-mass galaxies have lower metallicity because they lose metals more easily; massive galaxies have higher metallicity because they retain metals better.

### 15.3 The Gaia-Enceladus merger

The Gaia-Enceladus/Sausage-Elixir merger (~10 Gyr ago) contributed stars to the halo and thick disk. Chemical tagging identifies accreted satellites by their distinct chemistry; the merger is a major event in the Milky Way's formation history.

### 15.4 High-redshift metallicity

At z > 2, galaxies are more metal-poor and show stronger outflows. JWST is probing the earliest chemical enrichment; the mass–metallicity relation evolves with redshift.

## 16. Current Research

- **Chemical tagging**: identifying accreted satellites and dissolved clusters.
- **High-z metallicity**: JWST and ALMA measurements.
- **GCE models**: improved models with feedback, radial flows, mergers.
- **Stellar archaeology**: detailed abundances of metal-poor stars.
- **Exoplanet metallicity**: connection to planet formation.
- **Habitability**: chemical evolution and habitable zones.

## 17. Competing Theories

- **Thick disk formation**: merger vs secular evolution.
- **Bulge formation**: monolithic collapse vs secular evolution.
- **Halo formation**: accretion vs in-situ.
- **Outflows**: which mechanism dominates — supernovae vs AGN?
- **Radial flows**: how important are radial gas flows?

## 18. Uncertainties and Observational Limitations

- **Stellar abundances**: non-LTE effects, 3D models.
- **Nebular abundances**: temperature fluctuations, dust depletion.
- **High-z metallicity**: small samples, selection effects.
- **GCE models**: many free parameters.
- **Feedback**: uncertain efficiency of supernovae and AGN.
- **Selection effects**: magnitude-limited surveys.

## 19. Unsolved Problems

- **Thick disk formation**: how did the thick disk form?
- **Bulge formation**: how did the bulge form?
- **Halo formation**: how much of the halo is accreted vs in-situ?
- **Outflows**: which mechanism dominates?
- **Radial flows**: how important are radial gas flows?
- **High-z metallicity**: how does metallicity evolve at z > 6?
- **Habitability**: how does chemical evolution affect habitability?

## 20. Interdisciplinary Relationships

- **Stellar astrophysics**: stellar yields, stellar populations.
- **Galaxy formation**: cosmological simulations, structure formation.
- **ISM physics**: gas dynamics, feedback.
- **Planet formation**: metallicity and planet occurrence.
- **Astrobiology**: habitability, chemical evolution.
- **Cosmology**: chemical enrichment of the universe.

## 21. Future Research Directions

- **4MOST, WEAVE**: all-sky chemical tagging.
- **JWST**: high-z metallicity.
- **ELT, GMT, TMT**: high-resolution spectroscopy.
- **GCE models**: improved models with feedback.
- **Cosmological simulations**: chemical evolution in simulations.
- **Exoplanet metallicity**: connection to planet formation.
- **Habitability**: chemical evolution and habitable zones.

## 22. Comprehensive Synthesis

Chemical evolution is the study of how galaxies enrich their gas and stars with heavy elements over cosmic time. The field combines stellar spectroscopy, nebular spectroscopy, chemical evolution models, and cosmological simulations to reconstruct the chemical history of galaxies. The mass–metallicity relation, radial metallicity gradients, and the [α/Fe]–[Fe/H] diagram are key diagnostics of star-formation history and gas flows.

The Milky Way's chemical history is well-constrained: the halo formed early, the thick disk formed ~8–10 Gyr ago, the thin disk formed over ~8 Gyr, and the bulge formed early. Other galaxies show similar patterns but with different star-formation histories and feedback. High-redshift galaxies are more metal-poor and show stronger outflows.

Chemical evolution connects stellar astrophysics, galaxy formation, ISM physics, planet formation, and astrobiology. The metallicity of a galaxy affects the availability of heavy elements for planet formation and the potential for life. The field is at a pivotal moment: new surveys (4MOST, WEAVE) and facilities (JWST, ELT, GMT, TMT) will provide unprecedented data.

## 23. Detailed GCE Model Comparisons

### 23.1 One-zone models

One-zone models treat the galaxy as a single well-mixed zone. They predict:
- Average metallicity vs time.
- Abundance ratios ([α/Fe], [s/Fe], [r/Fe]).
- Gas fraction vs time.

Advantages: simple, fast, easy to interpret. Disadvantages: no spatial structure, no radial gradients.

### 23.2 Two-infall model (Chiappini et al. 1997)

The two-infall model for the Milky Way disk:
- **First infall**: rapid (~1 Gyr), forms halo and thick disk; high [α/Fe].
- **Second infall**: slower (~8 Gyr), forms thin disk; low [α/Fe].
- **Star formation**: Schmidt law SFR ∝ σ_gas^k with k ~ 1–2.
- **Outflows**: metal-enriched winds; mass loading factor ~1–10.

The model reproduces the [α/Fe]–[Fe/H] diagram, the age-metallicity relation, and the G-dwarf problem (the deficit of low-metallicity stars compared to the closed-box prediction).

### 23.3 Multi-zone models

Multi-zone models include radial and vertical structure:
- **Radial zones**: predict metallicity gradients.
- **Vertical zones**: predict thick/thin disk differences.
- **Accretion**: include satellite accretion.

### 23.4 Hydrodynamic models

Cosmological simulations (EAGLE, IllustrisTNG, FIRE) include chemical evolution:
- **Star formation**: from gas following Schmidt law.
- **Feedback**: supernovae and AGN inject energy and metals.
- **Chemical enrichment**: metals tracked from stellar yields.
- **Gas flows**: accretion, outflows, radial flows.

Hydrodynamic models predict galaxy scaling relations and chemical abundances; they are computationally expensive but include realistic physics.

## 24. Element-by-Element Evolution

### 24.1 α elements (O, Ne, Mg, Si, S, Ca, Ti)

Produced promptly by ccSNe; [α/Fe] decreases with [Fe/H] as SNe Ia contribute Fe. The [α/Fe]–[Fe/H] diagram traces star-formation timescale.

### 24.2 Iron-peak elements (Cr, Mn, Fe, Co, Ni)

Produced by ccSNe (prompt) and SNe Ia (delayed). The [Fe/H]–[α/Fe] relation reflects the balance of ccSNe and SNe Ia.

### 24.3 s-process elements (Sr, Y, Zr, Ba, La, Pb)

Produced by AGB stars; delayed by ~Gyr. [s/Fe] increases with [Fe/H] as AGB stars contribute.

### 24.4 r-process elements (Eu, Gd, Dy, actinides)

Produced by neutron-star mergers and possibly rare ccSNe; [r/Fe] is roughly constant at low [Fe/H] (r-process universality) and decreases at high [Fe/H].

### 24.5 Light elements (Li, Be, B)

- **Li**: Big Bang + cosmic-ray spallation + stellar fusion.
- **Be, B**: cosmic-ray spallation; Be/B ratio ~ linear with time.

### 24.6 Carbon and nitrogen

- **C**: produced by massive stars and AGB stars; [C/Fe] roughly constant.
- **N**: produced by CNO cycle in massive stars and AGB stars; [N/Fe] increases with [Fe/H] (secondary N).

## 25. Chemical Tagging — Detailed

### 25.1 The concept

Stars from the same cluster have identical chemical abundances (they formed from the same gas). Field stars with similar chemistry may have originated from the same cluster; chemical tagging uses this to identify dissolved clusters and accreted satellites.

### 25.2 Applications

- **Dissolved clusters**: field stars with similar chemistry may have originated from the same cluster.
- **Accreted satellites**: stars from accreted dwarf galaxies have distinct chemistry.
- **Stellar streams**: stars in streams have similar chemistry.

### 25.3 Limitations

- **Abundance precision**: need ~0.05 dex precision to distinguish clusters.
- **Cluster chemistry**: clusters may have internal abundance spreads.
- **Selection effects**: magnitude-limited surveys bias the sample.

## 26. The Mass–Metallicity Relation — Detailed

### 26.1 Form and redshift evolution

The mass–metallicity relation (MZR) relates gas-phase oxygen abundance to stellar mass:

    12 + log(O/H) = a + b·log(M*/M⊙)

At z ~ 0, the relation is approximately:
- **Slope**: b ~ 0.3–0.4 dex per dex in mass.
- **Intercept**: 12 + log(O/H) ~ 8.7 at log(M*/M⊙) = 10.
- **Scatter**: ~0.1 dex.

The relation evolves with redshift:
- **z ~ 1**: galaxies are ~0.2 dex more metal-poor at fixed mass.
- **z ~ 2**: ~0.3–0.5 dex more metal-poor.
- **z > 3**: ~0.5–1.0 dex more metal-poor (preliminary).

### 26.2 Physical drivers

The MZR reflects the balance of:
- **Star formation**: converts gas to stars; produces metals.
- **Gas accretion**: dilutes metallicity; fuels star formation.
- **Outflows**: expel metals; reduce metallicity.
- **Feedback**: supernovae and AGN inject energy and metals.

Low-mass galaxies have lower metallicity because:
- **Shallow potential wells**: lose metals more easily.
- **Lower star-formation efficiency**: less gas converted to stars.
- **Stronger outflows**: mass loading factor higher.

Massive galaxies have higher metallicity because:
- **Deep potential wells**: retain metals better.
- **Higher star-formation efficiency**: more gas converted to stars.
- **Weaker outflows**: mass loading factor lower.

### 26.3 Fundamental metallicity relation

The fundamental metallicity relation (FMR) adds star-formation rate:

    12 + log(O/H) = f(M*, SFR)

At fixed mass, higher SFR → lower metallicity (more dilution by inflowing gas). The FMR reduces the scatter of the MZR.

## 27. Radial Metallicity Gradients — Detailed

### 27.1 Observed gradients

Disk galaxies show radial metallicity gradients:
- **Milky Way**: d[O/H]/dR ≈ −0.05 dex/kpc inside solar circle; flattening beyond ~12 kpc.
- **M31**: d[O/H]/dR ≈ −0.02 dex/kpc.
- **M33**: d[O/H]/dR ≈ −0.06 dex/kpc.
- **Other galaxies**: −0.01 to −0.1 dex/kpc.

### 27.2 Physical drivers

Gradients reflect:
- **Inside-out formation**: inner disk forms first; enriched earlier.
- **Radial migration**: stars move radially; mix abundances.
- **Gas flows**: radial gas flows transport metals.
- **Star formation**: higher SFR in inner disk; more enrichment.

### 27.3 Gradient evolution

Gradients may flatten over time:
- **Inside-out formation**: gradient steepens early.
- **Radial migration**: flattens gradient over time.
- **Gas flows**: flatten or steepen depending on direction.

## 28. The [α/Fe]–[Fe/H] Diagram — Detailed

### 28.1 The two sequences

The [α/Fe] vs [Fe/H] diagram shows two sequences:
- **High-α sequence**: [α/Fe] ~ +0.3, [Fe/H] ~ −1 to 0; thick disk, halo.
- **Low-α sequence**: [α/Fe] ~ 0, [Fe/H] ~ −0.5 to +0.5; thin disk.

### 28.2 The "knee"

The transition between sequences ("knee") at [Fe/H] ~ −1 marks:
- **Onset of SNe Ia**: delayed Fe enrichment.
- **End of rapid star formation**: thick disk formation.
- **Start of quiescent evolution**: thin disk formation.

### 28.3 Timescale diagnostic

The [α/Fe] ratio traces star-formation timescale:
- **High [α/Fe]**: rapid star formation; ccSNe dominate.
- **Low [α/Fe]**: slow star formation; SNe Ia contribute Fe.
- **Timescale**: ~1 Gyr (SNe Ia delay time).

## 29. Chemical Evolution in Specific Galaxy Types — Detailed

### 29.1 The Milky Way

The Milky Way is the best-studied galaxy:
- **Halo**: metal-poor, α-enhanced; formed early.
- **Thick disk**: intermediate; formed ~8–10 Gyr ago.
- **Thin disk**: metal-rich; formed over ~8 Gyr.
- **Bulge**: metal-rich, α-enhanced; formed early.
- **Satellite galaxies**: dwarf spheroidals, Magellanic Clouds.

### 29.2 Dwarf galaxies

Dwarf galaxies are metal-poor and show steep mass–metallicity relations:
- **Ultra-faint dwarfs**: M* ~ 10^3–10^5 M⊙; [Fe/H] ~ −2 to −3.
- **Classical dwarfs**: M* ~ 10^6–10^8 M⊙; [Fe/H] ~ −1.5 to −0.5.
- **Star formation**: bursty; strong outflows.
- **Examples**: Draco, Ursa Minor, Sculptor, Fornax.

### 29.3 Starburst galaxies

Starburst galaxies have high star-formation rates:
- **M82**: nearby starburst; strong outflows.
- **NGC 253**: nearby starburst; molecular outflow.
- **Arp 220**: ultraluminous infrared galaxy; extreme starburst.
- **High-z starbursts**: submillimeter galaxies at z > 2.

### 29.4 Elliptical galaxies

Elliptical galaxies are metal-rich and α-enhanced:
- **Old populations**: formed early; quenched.
- **High metallicity**: [Fe/H] ~ 0 to +0.5.
- **α-enhanced**: [α/Fe] ~ +0.2 to +0.3.
- **Examples**: M87, NGC 4472, Centaurus A.

### 29.5 High-redshift galaxies

At z > 2, galaxies are more metal-poor:
- **LBGs**: Lyman-break galaxies; [M/H] ~ −1 to −0.5.
- **DLAs**: damped Lyman-α absorbers; [M/H] ~ −2 to solar.
- **JWST sources**: z > 6; preliminary abundances.
- **Evolution**: mass–metallicity relation evolves with redshift.

## 30. Chemical Tagging and Galactic Archaeology — Detailed Methods

Section 27–29 described gradients and the [α/Fe]–[Fe/H] diagram; here the techniques that turn abundance patterns into forensic evidence about where a star formed.

### 30.1 The Chemical Tagging Premise

The core hypothesis (Freeman & Bland-Hawthorn 2002, concept first proposed; TESTED observationally with mixed results): stars formed together in a single molecular cloud share a nearly identical elemental abundance pattern — because they formed from well-mixed gas on timescales short compared with the galactic enrichment that would differentiate the pattern — and can therefore be grouped after they disperse. If true, chemical tagging would let astronomers reconstruct disrupted dwarf galaxies purely from abundance patterns.

The practical requirements are stringent: abundance precision of ~0.01–0.05 dex per element for 15–30 elements, which spectrographs like GALAH (HERMES, R ≈ 28,000), APOGEE (IR, R ≈ 22,500), and Gaia-ESO (UVES/FLAMES, R ≈ 47,000) now achieve for hundreds of thousands of stars. Differential analysis (measuring a target against a nearly identical reference star) pushes precision below 0.01 dex for individual lines (STRONGLY SUPPORTED INCOMPLETE).

### 30.2 What Chemical Tagging Has Found

- The Gaia-Enceladus merger (also called Gaia-Sausage): a major accretion event ~8–10 Gyr ago that deposited ~half the Milky Way's halo stars. Its members are identified by high [α/Fe] and distinctive [Al/Fe], [Ni/Fe] patterns, and a characteristic age–metallicity relation. Chemical tagging confirmed what kinematics suggested: the merger stars are chemically coherent enough to be recognized as a single population across the halo (DIRECTLY OBSERVED; e.g., APOGEE and GALAH analyses identifying chemically tagged Enceladus stars).
- The Helmi streams and Sequoia are additional accreted structures identified kinematically and confirmed chemically — Sequoia stars show [α/Fe] slightly higher than Enceladus at the same [Fe/H] (DIRECTLY OBSERVED).
- Within the thin disk, chemical tagging struggles: the "chemical birth radius" relation shows that radial migration has blurred initial abundance gradients, so present-day abundances correlate only loosely with formation radius. Age–metallicity relations within narrow bins show scatter consistent with ~0.1 dex intrinsic spread — either real inhomogeneity or measurement floor (CONTESTED).
- The s-process elements (Ba, La, Ce) show enormous star-to-star scatter at fixed [Fe/H] because AGB enrichment is stochastic on small scales — chemical tagging must therefore use only r-/α-elements or model s-process contributions explicitly (STRONGLY SUPPORTED INCOMPLETE).

### 30.3 Element Groups as Clocks and Probes

The power of chemical tagging rests on the time-ordering of nucleosynthetic sources:

- α-elements (O, Mg, Si, Ca, Ti): dominated by core-collapse supernovae on ~10–30 Myr timescales; they trace the *instantaneous* star formation rate.
- Fe-peak elements (Fe, Ni, Cr): dominated by both CCSNe and Type Ia SNe on ~0.1–1 Gyr delay times; the [α/Fe] ratio is effectively a clock reading the time since the last major starburst.
- s-process (Sr, Y, Zr, Ba, La): AGB stars on ~0.1–3 Gyr timescales; sensitive to the IMF's intermediate-mass population.
- r-process (Eu, Dy, Ba component): neutron-star mergers or rare CCSNe on ~Gyr timescales; Eu abundance is the cleanest r-process tracer because s-process contamination is minimal at low metallicity.
- Neutron-capture odd-Z elements (Na, Al, K, Sc): produced partly in rotating massive stars and AGB; Na and Al show strong star-to-star anticorrelations in globular clusters that remain incompletely explained (CONTESTED — proton-capture "multiple populations" in globular cluster interiors vs. pre-enrichment scenarios).

### 30.4 Dwarf Galaxies and the Field

Chemical tagging extends beyond the Milky Way: ultra-faint dwarf galaxies (Segue 1, Draco II, Reticulum II) show [α/Fe] plateau at ~0.3–0.4 dex extending to very low [Fe/H], indicating star formation quenched before Type Ia enrichment — direct evidence that these systems formed few stars and were environmentally quenched (DIRECTLY OBSERVED via high-resolution spectroscopy of individual red giants). The mass–metallicity relation of dwarf galaxies is offset by ~0.3–0.5 dex below the star-forming sequence, interpreted as evidence for gas loss in shallow potential wells (OBSERVATIONALLY INFERRED; see §26).

### 30.5 Future Directions

The main open problem is quantifying the "chemical homogeneity scale": how large was a star-forming molecular cloud complex, and how long did it retain abundance coherence? If the scale is ~10²–10⁴ M⊙ (consistent with giant molecular cloud complexes), chemical tagging can recover hundreds of disrupted clusters; if ~10⁶ M⊙ (proto-galactic scale), only ancient mergers are taggable. Current evidence favors the former for disk stars and the latter for halo building blocks (PRELIMINARY). Upcoming surveys — WEAVE, 4MOST, and the Gaia DR4 astrometry combined with spectroscopic follow-up — will increase tagged samples from ~10⁵ to ~10⁶ stars, sufficient to test these hypotheses decisively.

### 30.6 Chemical Evolution in the Early Universe — JWST Constraints

JWST is now probing galaxy chemical evolution at z > 6, when the universe was <1 Gyr old:

- **Early enrichment**: JWST/NIRSpec has detected rest-frame optical emission lines (Hα, [O III], [N II], [S II]) in galaxies at z ~ 7–13, enabling metallicity estimates via strong-line calibrations. Preliminary results suggest metallicities of ~0.1–0.5 Z⊙ in galaxies with stellar masses ~10⁸–10⁹ M⊙ at z ~ 8 — consistent with rapid early enrichment but with significant uncertainties due to calibration extrapolation (PRELIMINARY; CONTESTED among strong-line methods).
- **α-enhancement at high z**: the [α/Fe] ratio in early galaxies should be high because Type Ia SNe have not yet contributed Fe; JWST observations of [O III]/Hβ and other line ratios are being used to test this prediction, though direct α-element measurements require rest-frame near-IR spectroscopy of individual stars (not yet feasible at z > 6) (SPECULATIVE).
- **The metallicity floor**: the lowest-metallicity star-forming galaxies at z > 6 appear to have metallicities ~0.01–0.1 Z⊙, suggesting that Population III stars enriched the ISM before these galaxies formed — consistent with the standard hierarchical picture (OBSERVATIONALLY INFERRED; PRELIMINARY).
- **Population III signatures**: no unambiguous Population III star has been detected; their chemical signature would be extremely metal-poor gas ([Fe/H] < −4) with unique abundance patterns (e.g., high [C/Fe], [O/Fe] from pair-instability supernovae). JWST may detect Population III galaxies via their strong He II λ1640 emission and low metallicity (SPECULATIVE; PRELIMINARY).

### 30.7 The Role of Galactic Environment

Chemical evolution is not uniform across a galaxy:

- **Bulge vs. disk**: the bulge formed rapidly with high [α/Fe]; the disk formed slowly with solar [α/Fe]; the thick disk is intermediate. This reflects different star formation histories and gas accretion patterns (OBSERVATIONALLY INFERRED).
- **Spiral arms**: ongoing star formation in spiral arms produces localized enrichment; radial gradients are steeper in the inner disk where star formation is more concentrated (OBSERVATIONALLY INFERRED).
- **Galactic center**: the Galactic Center has super-solar metallicity ([Fe/H] ~ +0.3–0.5) and extreme star formation history; its chemical evolution may be dominated by the central black hole's feedback and the central molecular zone's unique conditions (OBSERVATIONALLY INFERRED).
- **Halo**: the halo is old, α-enhanced, and metal-poor; it preserves the chemical signature of the early Milky Way and accreted dwarf galaxies (OBSERVATIONALLY INFERRED).

## Bibliography

**Books**
- Pagel, B. E. J. (1997). *Nucleosynthesis and Chemical Evolution of Galaxies*. Cambridge Univ. Press. [verified]
- Matteucci, F. (2021). *The Chemical Evolution of the Milky Way*. Springer. [verified]
- Binney, J., & Tremaine, S. (2008). *Galactic Dynamics* (2nd ed.). Princeton Univ. Press. [verified]

**Review articles**
- Tinsley, B. M. (1980). Evolution of the galaxies and synthesis of the elements. *Fund. Cosmic Phys.* 5, 287–388. [verified]
- Matteucci, F. (2012). Chemical evolution of the Milky Way. *EAS Publ. Ser.* 54, 45–62. [verified]
- Chiappini, C., Matteucci, F., & Gratton, R. (1997). The chemical evolution of the Galaxy. *ApJ* 477, 765–782. [verified]
- Nomoto, K., Kobayashi, C., & Tominaga, N. (2013). Nucleosynthesis in Stars. *ARA&A* 51, 457–509. [verified]
- Frebel, A. (2018). Stellar Archaeology. *ARA&A* 56, 63–114. [verified]

**Original papers**
- Tinsley, B. M. (1978). Stellar lifetimes and chemical evolution. *ApJ* 222, 14–24. [verified]
- Chiappini, C., Matteucci, F., & Gratton, R. (1997). The chemical evolution of the Galaxy. *ApJ* 477, 765–782. [verified]
- Edvardsson, B., et al. (1993). The chemical evolution of the Galactic disk. *A&A* 275, 101–152. [verified]
- Searle, L., & Zinn, R. (1978). Compositions of halo clusters. *ApJ* 225, 357–379. [verified]
- Abdurro'uf et al. (2022). SDSS-IV APOGEE DR17. *ApJS* 259, 35. [verified]
- Buder, S., et al. (2021). GALAH DR3. *MNRAS* 506, 150. [verified]

**Catalogues/data releases**
- SDSS-IV APOGEE DR17. GALAH DR3. Gaia-ESO DR5. LAMOST DR7. JWST archive. ALMA archive.

**Web resources**
- NASA ADS; CDS/SIMBAD; SDSS; GALAH; Gaia-ESO; LAMOST; JWST archive.

## Glossary

- **Chemical evolution**: study of how galaxy composition changes over time.
- **Mass–metallicity relation**: metallicity correlates with stellar mass.
- **Radial metallicity gradient**: metallicity declines with radius.
- **[α/Fe]–[Fe/H] diagram**: star-formation timescale diagnostic.
- **Chemical tagging**: associating stars with birth clusters by chemistry.
- **Galactic archaeology**: reconstructing galaxy formation history.
- **Outflows**: supernova/AGN-driven winds expel gas and metals.
- **Infall**: accretion of pristine gas.

## Equation and Symbol Index

- dM_gas/dt = −SFR + Ṁ_in − Ṁ_out — §3.1.
- d(M_gas·Z)/dt = −Z·SFR + Σ y_i·SFR(t−τ) + Z_in·Ṁ_in − Z·Ṁ_out — §3.1.
- Z = y·ln(1/f_gas) — §3.2 (closed box).
- Z = (y/λ)·ln(1 + λ·(1−f_gas)/f_gas) — §3.3 (leaky box).
- 12 + log(O/H) = a + b·log(M*/M⊙) — §4.1.
- d[O/H]/dR ≈ −0.05 dex/kpc — §4.2.
- A(X) = log10(N_X/N_H)+12 — domain 446.

## Suggested Further Study

See `cosmic_elemental_abundances.md` (446), `isotopic_abundances.md` (455), `gas_phase_astrochemistry.md` (449), `prebiotic_chemistry_in_space.md` (456). Departments 18_GALAXIES and 36_COSMIC_HISTORY cover galaxy formation and cosmic history.
