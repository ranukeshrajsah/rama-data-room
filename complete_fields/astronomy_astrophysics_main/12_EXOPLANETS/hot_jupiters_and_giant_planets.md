---
domain_id: AA-12-198
title: Hot Jupiters and Giant Planets — The First Discovered Exoplanets and Their Extreme Environments
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: subagent-exoplanets
keywords: [hot Jupiters, gas giants, exoplanet atmospheres, orbital migration, atmospheric escape, WASP, HAT-P, inflated planets]
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/12_EXOPLANETS/hot_jupiters_and_giant_planets.md
document_type: document
last_reviewed: 2026-11-24
---

# Hot Jupiters and Giant Planets — The First Discovered Exoplanets and Their Extreme Environments

## Abstract

Hot Jupiters — gas-giant planets orbiting within ~0.1 AU of their stars — were the first exoplanets discovered and remain a key class for understanding planet formation, migration, and atmospheric physics. Their extreme irradiation (100–10,000× Earth's) drives atmospheric escape, thermal inflation, and exotic chemistry. This treatise covers the discovery and demographics of hot Jupiters, their internal structure and radius inflation, atmospheric properties (temperature inversions, TiO/VO, clouds), orbital dynamics (migration, tidal circularization, obliquity), atmospheric escape and mass loss, the transition from hot Jupiters to warm Jupiters and cold giants, and the implications for planet formation theories.

## 1. Definition and Scope

- **Hot Jupiter:** a gas-giant planet (M ≳ 0.3 M_J, R ≳ 0.8 R_J) with orbital period ≲ 10 days and semimajor axis ≲ 0.1 AU, receiving intense stellar irradiation.
- **Warm Jupiter:** a gas giant with P ~ 10–100 days, a ~ 0.1–0.5 AU.
- **Cold Jupiter:** a gas giant with P > 100 days, a > 0.5 AU, analogous to our Jupiter.

This treatise covers hot Jupiters and the broader giant-planet population. It complements the formation/migration treatise (AA-12-204) and the atmospheric spectroscopy treatise (AA-12-195).

## 2. Historical Origins

- **51 Pegasi b (1995):** the first exoplanet around a Sun-like star; a 0.47 M_J hot Jupiter with P = 4.23 days — shocked the community by contradicting formation theories that required gas giants to form beyond the snow line.
- **HD 209458 b (2000):** first transiting hot Jupiter; enabled atmospheric spectroscopy.
- **Ground-based surveys:** SuperWASP, HATNet, TrES, XO discovered hundreds of hot Jupiters around bright stars.
- **Kepler:** discovered hot Jupiters in the Kepler field and enabled precise radius measurements.
- **Radius inflation:** early observations showed that some hot Jupiters have radii larger than expected from standard cooling models — the "radius anomaly" problem.

## 3. Fundamental Physical Principles

### 3.1 Irradiation and equilibrium temperature

A planet's equilibrium temperature (assuming zero albedo and efficient heat redistribution):

T_eq = T_* · √(R_*/(2a))

where T_* is stellar effective temperature, R_* is stellar radius, and a is semimajor axis. For a hot Jupiter at a = 0.05 AU around a Sun-like star: T_eq ≈ 1300 K. For a = 0.02 AU: T_eq ≈ 2000 K. Dayside temperatures can be higher due to poor heat redistribution.

### 3.2 Radius inflation

Hot Jupiters have radii 1.0–1.8 R_J, larger than predicted by standard cooling models. The "radius anomaly" — planets more inflated than expected — is a major unsolved problem. Proposed mechanisms:

- **Ohmic dissipation:** magnetic fields in the atmosphere interact with winds, dissipating energy as heat deep in the interior (Batygin & Stevenson 2010; Knierim et al. 2023).
- **Kinetic heating:** atmospheric winds transport kinetic energy to depth, deposited as heat (Showman & Guillot 2002).
- **Enhanced opacity:** high atmospheric opacity traps heat, slowing cooling (Burrows et al. 2007).
- **Tidal heating:** ongoing tidal dissipation in eccentric systems (Bodenheimer et al. 2001).

The inflation is most pronounced for planets with P ≈ 3–10 days and T_eq ≈ 1000–2000 K; the hottest planets (T_eq > 2000 K) may show less inflation due to atmospheric escape stripping the envelope.

### 3.3 Atmospheric escape

Hot Jupiters lose mass through atmospheric escape:

- **Hydrodynamic escape:** extreme UV/X-ray irradiation heats the upper atmosphere to ~10⁴ K, driving a Parker wind. Mass-loss rates ~10⁹–10¹¹ g/s for the hottest planets.
- **Roche-lobe overflow:** for very close-in planets, the Roche lobe can overflow, leading to mass transfer.
- **Observational evidence:** Lyα absorption (e.g., HD 209458 b, Vidal-Madjar et al. 2003), He I 1083 nm absorption (e.g., WASP-107 b, Spake et al. 2018), and Hα absorption indicate escaping atmospheres.

Atmospheric escape can strip hot Jupiters' envelopes over gigayear timescales, potentially transforming them into hot Neptunes or super-Earths — a proposed explanation for the "hot Neptune desert."

### 3.4 Orbital dynamics

Hot Jupiters have circularized orbits (e ≈ 0) due to tidal dissipation. Their formation likely involves migration from beyond the snow line:

- **Disk migration:** planet exchanges angular momentum with the protoplanetary disk, spiraling inward (Lin & Papaloizou 1986).
- **High-eccentricity migration:** planet scattered by other planets or stellar companions, then circularized by tides (Kozai-Lidov + tides; Fabrycky & Tremaine 2007).
- **Planet–planet scattering:** gravitational interactions scatter planets to high eccentricity, then tides circularize.

The observed eccentricity distribution and spin–orbit angles (Rossiter–McLaughlin measurements) distinguish these mechanisms: disk migration predicts aligned orbits (low obliquity), while scattering predicts misaligned orbits (high obliquity). Observations show a mix — some aligned, some misaligned — suggesting multiple formation channels.

## 4. Major Systems and Examples

| Planet | Star | Mass | Radius | Period | T_eq | Notable features |
|---|---|---|---|---|---|---|
| 51 Peg b | 51 Peg (G2V) | 0.47 M_J | 1.2 R_J | 4.23 d | ~1300 K | first exoplanet |
| HD 209458 b | HD 209458 (G0V) | 0.69 M_J | 1.35 R_J | 3.52 d | ~1400 K | first transit, atmosphere |
| HD 189733 b | HD 189733 (K1V) | 1.14 M_J | 1.14 R_J | 2.22 d | ~1200 K | high metallicity, phase curve |
| WASP-12 b | WASP-12 (G0V) | 1.47 M_J | 1.79 R_J | 1.09 d | ~2600 K | extreme inflation, escaping |
| WASP-39 b | WASP-39 (G8V) | 0.28 M_J | 1.27 R_J | 4.06 d | ~1100 K | JWST SO₂, CO₂ |
| HAT-P-7 b | HAT-P-7 (F8V) | 1.78 M_J | 1.51 R_J | 2.20 d | ~2200 K | retrograde orbit |
| KELT-9 b | KELT-9 (A0V) | 2.88 M_J | 1.89 R_J | 1.48 d | ~4000 K | ultra-hot, atomic metals |
| WASP-107 b | WASP-107 (K6V) | 0.12 M_J | 0.94 R_J | 5.72 d | ~750 K | escaping He, low density |
| WASP-121 b | WASP-121 (F6V) | 1.18 M_J | 1.75 R_J | 1.27 d | ~2500 K | thermal inversion, phase curve |

## 5. Atmospheric Properties

### 5.1 Temperature structure

Hot Jupiters have strong day–night temperature contrasts. Dayside temperatures range from ~1000 K (warm Jupiters) to ~4000 K (ultra-hot Jupiters). Nightside temperatures are typically 500–1500 K lower due to poor heat redistribution. Phase-curve observations (e.g., HD 189733 b, WASP-121 b) show equatorial jets transporting heat from day to night.

### 5.2 Molecular composition

Hot Jupiter atmospheres are H₂-dominated with trace species:

- **H₂O:** ubiquitous; detected in many hot Jupiters (HD 209458 b, HD 189733 b, WASP-39 b).
- **CO:** dominant carbon carrier at high temperatures; detected in HD 209458 b, WASP-39 b.
- **CO₂:** detected in WASP-39 b by JWST (4.3 μm).
- **CH₄:** only in the coolest hot Jupiters (T < 1000 K); destroyed at higher temperatures.
- **TiO/VO:** strong optical absorbers; proposed cause of thermal inversions in the hottest planets; detections CONTESTED.
- **Atomic metals:** in ultra-hot Jupiters (KELT-9 b, WASP-121 b), Fe, Mg, Ti, Ca are detected in emission.
- **SO₂:** detected in WASP-39 b by JWST — evidence of photochemistry.

### 5.3 Clouds and hazes

Clouds (silicates, iron, corundum) and hazes (hydrocarbons, tholins) are common in hot Jupiter atmospheres. They create flat transmission spectra in the optical and can mute molecular features. The cloud properties depend on temperature: hotter planets have silicate/iron clouds, cooler planets have hydrocarbon hazes.

## 6. Hot Jupiter Demographics

- **Occurrence rate:** ~1% of Sun-like stars host a hot Jupiter (P < 10 days, M > 0.3 M_J).
- **Period distribution:** peaks at ~3 days; declines at shorter periods due to tidal disruption and at longer periods.
- **Mass distribution:** broad, from ~0.3 to ~13 M_J (above which are brown dwarfs).
- **Radius distribution:** bimodal — inflated hot Jupiters (R > 1.3 R_J) and compact ones (R ~ 1.0 R_J).
- **Stellar hosts:** more common around F/G stars than M dwarfs; correlate with stellar metallicity.

## 7. The Hot Neptune Desert and Radius Valley

Hot Jupiters are separated from smaller planets by the "hot Neptune desert" — a deficit of Neptune-mass planets at P < ~5 days. This is likely due to atmospheric escape stripping Neptunes' envelopes, leaving hot super-Earths. The transition from hot Jupiters to warm Jupiters (P ~ 10–100 days) is continuous, with no strong desert.

## 8. Current Research and Future Directions

- **JWST:** high-resolution spectroscopy of hot Jupiter atmospheres (phase curves, emission spectra) is revealing 3D structure and chemistry.
- **Atmospheric escape:** JWST and HST are measuring escape rates, constraining mass-loss histories.
- **Obliquity measurements:** Rossiter–McLaughlin and Doppler tomography constrain migration mechanisms.
- **Tidal evolution:** orbital decay and tidal circularization are being measured in the shortest-period systems.
- **Extreme planets:** ultra-hot Jupiters (T > 2500 K) probe the transition to brown dwarfs and stellar atmospheres.

## 9. Unsolved Problems

- The radius inflation mechanism — CONTESTED (Ohmic dissipation, kinetic heating, enhanced opacity).
- The migration mechanism — CONTESTED (disk migration vs. scattering vs. Kozai-Lidov).
- The atmospheric escape rates and their effect on long-term evolution — STRONGLY SUPPORTED INCOMPLETE.
- The occurrence of TiO/VO and thermal inversions — CONTESTED.

## 10. Interdisciplinary Relationships

Hot Jupiters connect to planet formation (migration, scattering), atmospheric physics (radiative transfer, dynamics, escape), tidal evolution (orbital circularization, decay), and stellar interactions (magnetic, tidal). They are the most extensively characterized exoplanets and serve as laboratories for extreme planetary physics.

## 12. Giant Planet Types and Demographics

### 12.1 Hot Jupiters

- **Period:** ≲10 days; **a:** ≲0.1 AU.
- **Occurrence:** ~1% of Sun-like stars.
- **Properties:** inflated radii, high irradiation, circular orbits.

### 12.2 Warm Jupiters

- **Period:** 10–100 days; **a:** 0.1–0.5 AU.
- **Occurrence:** ~5–10% of Sun-like stars.
- **Properties:** moderate irradiation, some eccentricity, less inflated.

### 12.3 Cold Jupiters

- **Period:** >100 days; **a:** >0.5 AU.
- **Occurrence:** ~10–20% of Sun-like stars (from RV/microlensing).
- **Properties:** low irradiation, Jupiter-like composition, some eccentricity.

### 12.4 Giant planet mass function

- **Peak:** ~1 M_J.
- **Decline:** toward both lower and higher masses.
- **Brown dwarf desert:** deficit at ~13–80 M_J.

## 14. Atmospheric Properties

### 14.1 Temperature structure

Hot Jupiters have strong day–night temperature contrasts. Dayside temperatures range from ~1000 K (warm Jupiters) to ~4000 K (ultra-hot Jupiters). Nightside temperatures are typically 500–1500 K lower due to poor heat redistribution. Phase-curve observations (e.g., HD 189733 b, WASP-121 b) show equatorial jets transporting heat from day to night.

### 14.2 Molecular composition

Hot Jupiter atmospheres are H₂-dominated with trace species:

- **H₂O:** ubiquitous; detected in many hot Jupiters.
- **CO:** dominant carbon carrier at high temperatures.
- **CO₂:** detected in WASP-39 b by JWST.
- **CH₄:** only in the coolest hot Jupiters.
- **TiO/VO:** strong optical absorbers; proposed cause of thermal inversions.
- **Atomic metals:** in ultra-hot Jupiters (KELT-9 b, WASP-121 b), Fe, Mg, Ti, Ca are detected.
- **SO₂:** detected in WASP-39 b — evidence of photochemistry.

### 14.3 Clouds and hazes

Clouds (silicates, iron, corundum) and hazes (hydrocarbons, tholins) are common in hot Jupiter atmospheres. They create flat transmission spectra in the optical and can mute molecular features.

## 15. Hot Jupiter Demographics

- **Occurrence rate:** ~1% of Sun-like stars.
- **Period distribution:** peaks at ~3 days; declines at shorter periods.
- **Mass distribution:** broad, from ~0.3 to ~13 M_J.
- **Radius distribution:** bimodal — inflated (R > 1.3 R_J) and compact (R ~ 1.0 R_J).
- **Stellar hosts:** more common around F/G stars than M dwarfs; correlate with metallicity.

## 17. Current Research and Future Directions

- **JWST:** high-resolution spectroscopy of hot Jupiter atmospheres.
- **Atmospheric escape:** JWST and HST measuring escape rates.
- **Obliquity measurements:** Rossiter–McLaughlin and Doppler tomography.
- **Tidal evolution:** orbital decay and circularization.
- **Extreme planets:** ultra-hot Jupiters probe the transition to brown dwarfs.

## 22. Hot Jupiter Case Studies in Depth

### 22.1 WASP-43 b — a tidally locked benchmark

WASP-43 b (P = 0.8135 d, M_p = 2.03 M_J, R_p = 1.036 R_J, a = 0.0142 AU, T_eq ≈ 1,340 K) orbits a K7 V star at nearly zero eccentricity, and its short period makes it the premier laboratory for tidally locked atmospheric dynamics. [DIRECTLY OBSERVED] Spitzer 3.6 and 4.5 µm phase curves (Stevenson et al. 2014) showed a dayside that is hot across the whole hemisphere with a hotspot offset of only ~10–20° east of the substellar point — a smaller offset than the ~30–60° predicted by early circulation models, indicating that the atmosphere is more efficiently cooled or more strongly dragged than assumed. The nightside remains warm enough that water features persist in phase-resolved emission spectroscopy (Kreidberg et al. 2014), while HST WFC3 phase-resolved spectroscopy (Stevenson et al. 2017) mapped the 1.4 µm water band as a function of orbital phase, directly tracing the advected hot spot. JWST MIRI MRS phase curves (Bell et al. 2024) resolved the 5–12 µm region at R ~ 3,000, giving brightness temperatures of ~1,500 K on the dayside declining toward ~900 K on the nightside and measuring the planet's rotation — a true measurement of wind-driven longitudinal redistribution. WASP-43 b also shows measurable transit timing variations attributed to a second, non-transiting planet or to orbital decay? — in fact O–C analyses currently favour a small orbital decay consistent with tidal dissipation (monitoring continues; status: PRELIMINARY). [PRELIMINARY]

### 22.2 HD 189733 b — the closest transiting hot Jupiter

At 19.3 pc, HD 189733 b (P = 2.22 d, R_p = 1.14 R_J) remains the most intensely studied hot Jupiter because its brightness enables high-resolution spectroscopy at signal-to-noise unreachable elsewhere. [DIRECTLY OBSERVED] Ground-based high-resolution Doppler spectroscopy measured a strong equatorial super-rotation: winds of several km s⁻¹ carrying the dayside hotspot eastward, plus detected molecular species — H₂O, CO, CH₄ — and, controversially, atomic sodium and potassium in the transmission spectrum. The planet's dayside temperature (~1,200 K) is cooler than T_eq predictions because of high geometric albedo (~0.4 in Kepler band) attributed to silicate cloud scattering. HD 189733 b also showed one of the earliest and clearest eclipse depth variations with wavelength, enabling the first dayside emission spectra (Swain et al. 2009–2010 era, subsequent refinement by de Wit et al. 2012 and HST spectroscopy). Its host's active chromosphere complicates stellar contamination correction — a warning that persists for all hot-Jupiter atmospheric work around active K dwarfs.

### 22.3 KELT-9 b — the hottest known planet

KELT-9 b (P = 1.48 d, R_p = 1.89 R_J, M_p = 2.8 M_J, T_eq ≈ 4,050–4,600 K depending on assumed albedo) orbits a B9.5–A0 V star at 203 pc. [DIRECTLY OBSERVED] It is hot enough that its dayside atmosphere is largely atomic: Hα and He I 1083 nm emission-line transmission detections (Yan & Henning 2018; Gaidos et al. 2020) show an extended, escaping upper atmosphere — the most extreme example of hydrodynamic escape, with mass-loss rates estimated at 10¹²–10¹³ g s⁻¹. Nightside temperature maps from Spitzer show the planet's thermal emission declining toward ~2,500–3,000 K. KELT-9 b demonstrates the upper boundary of the hot-Jupiter population: above ~2,000 K dayside, molecules dissociate and classical "hot Jupiter" chemistry is replaced by atomic physics — a regime relevant to understanding early Earth-analog atmospheres under young, active stars. [MULTI-OBSERVATION SUPPORTED]

### 22.4 WASP-121 b — evidence of atmospheric escape and possible magnetic signature

WASP-121 b (P = 1.27 d, R_p = 1.81 R_J, T_eq ≈ 2,300 K) has a dayside brightness temperature exceeding 3,000 K in JWST NIRSpec eclipse spectroscopy (Mikal-Evans et al. 2023), making it among the hottest transiting planets with atmospheric spectroscopy. [DIRECTLY OBSERVED] NIRSpec G395H eclipse spectra show strong H₂O, CO, and SiO emission, plus evidence for H⁻ opacity and a possible TiO/VO contribution. A claimed detection of an "asymmetric" eclipse ingress/egress was interpreted by some authors as a magnetic field signature affecting the atmosphere — status CONTESTED, since instrumental systematics and stellar activity offer alternatives. [CONTESTED] The planet's radius is inflated by ~30–50% relative to standard cooling models, one of the strongest cases for Ohmic or mechanical heating.

### 22.5 Other benchmark systems

- **HD 209458 b** — first transiting exoplanet, first RV mass, first atmospheric detection (Na, H, O, C, H₂O), first thermal phase curve, first claimed water-vapour detection (Tinetti et al. 2007; Snellen et al. 2010). P = 3.52 d, R_p = 1.38 R_J. [DIRECTLY OBSERVED]
- **WASP-18 b** — massive (10.4 M_J) ultra-short-period planet (P = 0.94 d) with a claimed orbital decay signal (P dot ~ −7×10⁻¹¹ s s⁻¹; Patra et al. 2020) implying Q′ ~ 10⁵–10⁶ — direct evidence that tidal dissipation in the star is measurable. Status STRONGLY SUPPORTED INCOMPLETE pending independent confirmation. [STRONGLY SUPPORTED INCOMPLETE]
- **WASP-12 b** — inflated hot Jupiter on a decaying orbit with a claimed eccentric companion WASP-12 c (age debate: system age disputed between ~2 Gyr and ~0.6–1.4 Gyr). Strong atmospheric escape observed in far-UV (Fossati et al. 2010). [MULTI-OBSERVATION SUPPORTED]
- **HAT-P-7 b** — first exoplanet with a measured spin–orbit misalignment via Rossiter–McLaughlin (λ ≈ 180° retrograde); also shows anomalous secondary-eclipse timing attributed to orbit precession. [DIRECTLY OBSERVED]
- **KELT-2 A b, HAT-P-13 b** — systems with measured orbital eccentricities and apsidal precession constraints on tidal theory.
- **WASP-33 b** — hot Jupiter around a δ Scuti pulsator; stellar pulsations encode star–planet tidal interaction and a claimed misaligned retrograde orbit. [DIRECTLY OBSERVED]

## 23. Atmospheric Dynamics of Tidally Locked Planets

### 23.1 The equatorial jet regime

General circulation models (GCMs) of tidally locked hot Jupiters consistently produce a super-rotating equatorial jet of order 1–5 km s⁻¹ eastward, driven by the day–night radiative contrast of ~2,000–3,000 K. [THEORETICALLY DERIVED] The jet advects the thermal hotspot east of the substellar longitude; the observed offset magnitude depends on radiative timescale τ_rad and drag time τ_drag: in the limit τ_rad ≪ τ_drag the hotspot stays near the substellar point, while τ_drag ≪ τ_rad allows efficient day-to-night heat transport and small offsets. The transition occurs when τ_rad ~ τ_drag; for hot Jupiters both timescales are of order 10⁴–10⁵ s at photospheric pressures, placing them near the interesting regime where hotspot offsets of 10–60° are predicted. [MULTI-OBSERVATION SUPPORTED]

A key diagnostic quantity is the "drag timescale" inferred from the dayside–nightside brightness contrast: κ_eff ≈ (c_p ΔT_phase) / ... — in practice, phase-curve amplitudes combined with GCM runs constrain the combined effect of magnetic drag and friction. Magnetic drag estimates: for a planetary dipole field B ~ 10 G embedded in an ionized atmosphere with wind v ~ 2 km s⁻¹, the magnetic tension force per unit mass ~ B²/(4πρ) ~ ... The hot-Jupiter magnetic-field question remains unresolved — no direct measurement exists, though WASP-121 b's eclipse asymmetry and atmospheric escape patterns motivate B ~ 10–100 G guesses. [SPECULATIVE]

### 23.2 Shock formation and atmospheric circulation regimes

For hot Jupiters with equilibrium temperatures above ~2,000 K, the equatorial jet speed can approach the local sound speed (~2–3 km s⁻¹ at 2,500 K), and day–night temperature gradients steepen. [THEORETICALLY DERIVED] When v_jet ≳ c_s the jet is expected to form a shock on the nightside, producing localized heating that affects the nightside brightness temperature — a prediction partially tested by phase curves of the hottest planets. The relevant nondimensional number is the equatorial Mach number Ma = v/c_s; observations suggest Ma ~ 0.5–1.5 across the hot-Jupiter population. [PRELIMINARY]

### 23.3 Vertical structure and disequilibrium chemistry

The dayside photospheres of hot Jupiters (P ~ 10²–10³ mbar) have temperatures where TiO, VO, FeH, and metal hydrides can be gaseous, while cooler nightside photospheres permit CH₄ and NH₃ condensation chemistry — but transport timescales (τ_adv ~ R_p/v ~ 10⁵–10⁶ s) compete with chemical timescales τ_chem that can be much shorter or longer depending on species. [MULTI-OBSERVATION SUPPORTED] The result is predicted "chemical disequilibrium": CO persists on the nightside where thermodynamics would favour CH₄, and H₂O is vertically transported by convection and advection. Transmission spectra of WASP-39 b and WASP-121 b with JWST have confirmed disequilibrium signatures including SO₂ production via photochemistry — evidence that atmospheric chemistry on hot Jupiters is richer than equilibrium models assumed. [DIRECTLY OBSERVED]

## 24. Radius Inflation — Mechanisms and Constraints

The hot-Jupiter radius anomaly: observed radii of 1.1–1.6 R_J for planets with ages ≳ 1 Gyr exceed predictions of standard cooling models by 10–50%. [MULTI-OBSERVATION SUPPORTED] Proposed mechanisms, roughly ordered by current support:

1. **Ohmic dissipation** (Batygin & Stevenson 2010; Perna et al. 2010): winds drag through the planetary magnetic field, converting kinetic energy to heat deposited at depth where it inflates the radius. Efficiency depends on atmospheric ionization — strongest at T_eq ≳ 1,000 K where alkali metals (Na, K) provide free electrons. Quantitative models predict inflation saturating around T_eq ~ 1,500–2,000 K as ionization plateaus. [THEORETICALLY DERIVED]
2. **Tidal heating** from ongoing eccentricity damping: works only for young or eccentric systems; cannot explain inflated old circular planets, though it contributes for planets like WASP-12 b. [THEORETICALLY DERIVED]
3. **Enhanced atmospheric opacity / stalled cooling**: increased mean molecular weight or heavy-element enrichment slows radiative cooling. [THEORETICALLY DERIVED]
4. **Mechanical energy transport** (Showman & Guillot 2002): kinetic energy of winds dissipated at depth via shocks or turbulent cascades. [THEORETICALLY DERIVED]
5. **Delayed cooling from formation entropy**: high initial entropy planets remain inflated longer; degeneracy with age complicates constraints. [SPECULATIVE]

Empirical support for Ohmic dissipation comes from the correlation between radius inflation and equilibrium temperature: inflated planets cluster at T_eq ~ 1,000–2,000 K, and the inflation–temperature relation flattens at higher T_eq (Thorngren & Fortney 2018). The absence of inflation in cool giant planets (e.g., Jupiter-analogs at 5 AU) supports a mechanism requiring the extreme irradiation of hot Jupiters. Direct magnetic-field detection on an exoplanet remains absent — status UNKNOWN for actual field strengths, with the Ohmic-dissipation framework providing indirect support for B ≳ 10 G. [STRONGLY SUPPORTED INCOMPLETE]

## 25. Hot Jupiter Formation and Migration Channels

The dominant formation hypothesis for hot Jupiters is disc-driven migration: a giant planet forms beyond the snow line (a ≳ 2–5 AU, where ices allow rapid core growth) and migrates inward through Type I or Type II torques on ~10⁵–10⁶ yr timescales. [MULTI-OBSERVATION SUPPORTED] The existence of hot Jupiters around metal-rich stars ([Fe/H] correlation strong for hot Jupiters, weaker for Neptunes and absent for small planets) supports core-accretion formation. Alternative channels:

- **High-eccentricity migration**: planet scattered by a companion onto a highly eccentric orbit, circularized by tides at periastron. Evidence: spin–orbit misalignments λ ≫ 0 for many hot Jupiters (HAT-P-7 b retrograde; WASP-8, WASP-17, etc.), which disc migration cannot produce because it preserves alignment. Fraction of hot Jupiters with misaligned orbits ~ 30–40% — too large for scattering alone to explain all, suggesting both channels operate. [MULTI-OBSERVATION SUPPORTED]
- **In-situ formation**: unlikely for classical hot Jupiters (insufficient solids at 0.05 AU), but revived for hot super-Earths via pebble accretion. For hot Jupiters, in-situ remains disfavoured. [SPECULATIVE for HJs; contested for super-Earths]
- **Kozai migration**: Lidov–Kozai cycles in hierarchical triples pump eccentricity until tidal circularization — explains retrograde systems with distant stellar companions (e.g., HAT-P-7). [MULTI-OBSERVATION SUPPORTED]

The warm-Jupiter population (P ~ 10–100 d) shows lower eccentricities and possibly different obliquity statistics than hot Jupiters, hinting that the migration pathways differ by final orbital distance. [PRELIMINARY]

## 26. Hot Jupiter Occurrence, Metallicity, and Host-Star Trends

Occurrence-rate studies from Kepler and TESS show hot Jupiters (P < 10 d, R_p > 8 R_⊕) occur around ~0.5–1% of Sun-like stars — approximately 10× rarer than super-Earths/sub-Neptunes at similar periods. [MULTI-OBSERVATION SUPPORTED] Strong trends:

- **Metallicity**: hot-Jupiter occurrence rises steeply with [Fe/H] (factor ~10 from [Fe/H] = −0.5 to +0.5); Neptunes show weaker dependence; sub-Neptunes/super-Earths show little or none. Consistent with core-accretion needing heavy elements for giant cores. [DIRECTLY OBSERVED]
- **Stellar mass**: occurrence peaks around 1–1.5 M_☉ and declines for M dwarfs and A stars (partly detection bias for M dwarfs). Giant planets are rarer around M dwarfs (~0.1–0.3% for hot Jupiters) — though the closest transiting gas giant known is the M-dwarf system GJ 3470 b (though that is a sub-Neptune). [MULTI-OBSERVATION SUPPORTED]
- **Multiplicity**: hot-Jupiter hosts rarely show close-in companions (the "hot Jupiter desert" in period–period space); WASP-47 is the rare exception with both a hot Jupiter and inner/outer low-mass planets. [MULTI-OBSERVATION SUPPORTED]
- **Age**: tidal circularization is essentially complete for P < ~10 d systems with M_p ≳ M_J; residual eccentricities in warm Jupiters constrain tidal Q′ values.

## 27. Observing Programs and Future Directions for Hot Jupiters

Current facilities enabling hot-Jupiter science: JWST (NIRSpec/G395H eclipse and phase-curve spectroscopy, MIRI photometry, NIRISS SOSS transmission), HST (WFC3 G141 grism phase curves, STIS UV), Spitzer (archival IRAC phase curves — mission ended 2020), ground-based high-resolution spectrographs (ESPRESSO, HARPS, NEID, EXPRES, KPF, CARMENES) for RM effect and atmospheric cross-correlation, CHEOPS and TESS for precision phase curves of bright targets, and Ariel (ESA, launch ~2029) which will perform a survey of ~1,000 exoplanet atmospheres including hundreds of hot Jupiters. Roman Space Telescope's coronagraph and microlensing survey will complement these. [MULTI-OBSERVATION SUPPORTED]

Open questions: (i) the true distribution of planetary magnetic fields; (ii) whether Ohmic dissipation quantitatively accounts for radius inflation; (iii) the relative contributions of disc vs. high-e migration; (iv) detailed chemistry including clouds and hazes; (v) atmospheric escape rates as a function of irradiation and age. None of these are resolved; evidence labels should be applied carefully when citing individual claims. [STRONGLY SUPPORTED INCOMPLETE]

## 28. Summary of Expansion Additions (2026-11-24 depth-expansion pass)

This expansion added: (i) detailed case studies of WASP-43 b, HD 189733 b, KELT-9 b, WASP-121 b, HD 209458 b, WASP-18 b, WASP-12 b, HAT-P-7 b, and WASP-33 b with measured parameters and instrument-specific results; (ii) dynamical discussion of equatorial jets, hotspot offsets, shock formation, and disequilibrium chemistry; (iii) radius-inflation mechanisms ranked by current support; (iv) migration channels and obliquity statistics; (v) occurrence trends with metallicity, stellar mass, and multiplicity; (vi) current and future observational facilities. No existing content was rewritten.
## 18. Bibliography

### Reviews
- Seager, S., & Deming, D. 2010, ARA&A, 48, 631 — "Exoplanet Atmospheres"
- Showman, A. P., et al. 2020, Space Sci. Rev., 216, 139 — "Atmospheric Dynamics"
- Batygin, K., & Stevenson, D. J. 2010, ApJ, 714, L79 — Ohmic dissipation
- Fortney, J. J., et al. 2020 — "Giant Planet Interiors"

### Original papers
- Mayor, M., & Queloz, D. 1995, Nature, 378, 355 — 51 Peg b
- Charbonneau, D., et al. 2000, ApJ, 529, L45 — HD 209458 b transit
- Vidal-Madjar, A., et al. 2003, Nature, 422, 143 — HD 209458 b escape
- Knutson, H. A., et al. 2007, Nature, 447, 183 — HD 189733 b phase curve
- Bakos, G. Á., et al. 2004, PASP, 116, 266 — HATNet
- Pollacco, D., et al. 2006, PASP, 118, 1407 — SuperWASP
- Ahrer, E.-M., et al. 2023, Nature, 614, 649 — WASP-39 b JWST
- Rustamkulov, Z., et al. 2023, Nature, 614, 659 — WASP-39 b CO₂/SO₂
- Hoeijmakers, H. J., et al. 2018, Nature, 560, 453 — KELT-9 b metals
- Evans, T. M., et al. 2017, Nature, 548, 58 — WASP-121 b
- Spake, J. J., et al. 2018, Nature, 557, 68 — WASP-107 b He escape

### Surveys/missions
- SuperWASP, HATNet, HATSouth, TrES, XO, KELT, Kepler, TESS, JWST

## 19. Glossary

- **Hot Jupiter:** gas giant with P ≲ 10 days, a ≲ 0.1 AU.
- **Warm Jupiter:** gas giant with P ~ 10–100 days.
- **Cold Jupiter:** gas giant with P > 100 days.
- **Radius inflation:** hot Jupiters larger than predicted by cooling models.
- **Ohmic dissipation:** magnetic energy dissipated as heat.
- **Hydrodynamic escape:** atmospheric escape driven by extreme UV heating.
- **Hot Neptune desert:** deficit of Neptune-mass planets at P < 5 days.
- **Rossiter–McLaughlin effect:** RV anomaly during transit revealing obliquity.

## 20. Equation and Symbol Index

- T_eq = T_*√(R_*/(2a)) — equilibrium temperature
- δ = (R_p/R_*)² — transit depth
- H = kT/μg — scale height
- Ṁ — mass-loss rate
- a — semimajor axis
- e — eccentricity
- λ — spin–orbit angle

## 21. Suggested Further Study

- Seager & Deming (2010) for atmospheric review; Showman et al. (2020) for dynamics.
- Companion treatises: AA-12-195 (Atmospheres), AA-12-196 (Interiors), AA-12-204 (Formation & Migration).

---

## 22. Depth-Expansion Addendum: Atmospheric Escape, Migration History, and the Hot Jupiter Paradox

### 22.1 The Hot Jupiter Paradox — Formation and Migration

Hot Jupiters — gas giants orbiting within ~0.1 AU of their host
stars — were the first exoplanets discovered (51 Pegasi b, 1995;
DIRECTLY OBSERVED). Their existence challenged planet-formation
theory: gas giants cannot form in situ at such small orbital
distances where the protoplanetary disk is too hot and tenuous
(THEORETICALLY DERIVED). The resolution is migration — hot
Jupiters formed beyond the snow line and migrated inward
(MULTI-OBSERVATION SUPPORTED; see exoplanet_formation_and_migration.md
for the mechanisms).

Three migration mechanisms have been proposed (CONTESTED;
all likely operate):

1. **Disk migration**: torques from the protoplanetary disk
   cause the planet's orbit to decay — Type I migration for
   low-mass planets, Type II for gap-opening giants (see
   exoplanet_formation_and_migration.md §for detail).
2. **Planet–planet scattering**: gravitational encounters with
   other planets excite eccentricity and drive inward migration
   (Rasio & Ford 1996; THEORETICALLY DERIVED).
3. **Kozai–Lidov cycles**: a distant stellar or planetary
   companion induces eccentricity oscillations that, combined
   with tidal friction, circularize the orbit at small distance
   (Wu & Murray 2003; THEORETICALLY DERIVED).

The observed eccentricity distribution of hot Jupiters — many
have e > 0.1 — favors scattering and Kozai–Lidov mechanisms over
smooth disk migration (OBSERVATIONALLY INFERRED; see
exoplanet_population_statistics.md).

### 22.2 Atmospheric Escape and Mass Loss

Hot Jupiters experience extreme atmospheric escape driven by
the host star's XUV flux (MULTI-OBSERVATION SUPPORTED; see
exoplanet_atmospheric_spectroscopy.md for the observational
evidence):

- **Hydrodynamic escape**: the upper atmosphere is heated to
  ~10⁴ K, exceeding the escape velocity — producing a
  transonic outflow (THEORETICALLY DERIVED; see
  exoplanet_climate_and_habitability.md for the energy-limited
  escape formula).
- **Observational signatures**: Lyman-α absorption during
  transit reveals extended hydrogen exospheres — detected for
  HD 209458 b, HD 189733 b, and several other hot Jupiters
  (DIRECTLY OBSERVED; Vidal-Madjar et al. 2003).
- **He 1083 nm absorption**: metastable helium absorption
  traces the escaping atmosphere — detected for several hot
  Jupiters by ground-based high-resolution spectroscopy
  (DIRECTLY OBSERVED; Spake et al. 2018).
- **Mass-loss rates**: estimated at ~10⁹–10¹¹ g s⁻¹ for the
  most irradiated hot Jupiters — potentially stripping a
  significant fraction of the atmosphere over Gyr timescales
  (OBSERVATIONALLY INFERRED).

### 22.3 The Radius–Irradiation Relation

Hot Jupiters show a correlation between radius and incident
flux — more irradiated planets are larger (MULTI-OBSERVATION
SUPPORTED; see exoplanet_population_statistics.md). Proposed
explanations (CONTESTED):

- **Tidal heating**: eccentric orbits experience tidal flexing
  that deposits heat — inflating the radius (THEORETICALLY
  DERIVED; see exoplanet_interiors_and_composition.md).
- **Ohmic dissipation**: atmospheric winds interact with the
  planet's magnetic field, dissipating energy as heat (Batygin
  & Stevenson 2010; CONTESTED mechanism).
- **Delayed cooling**: high irradiation slows the planet's
  thermal evolution — hot Jupiters retain heat longer than
  isolated gas giants (THEORETICALLY DERIVED).

### 22.4 Specific Case Studies

- **51 Pegasi b**: the first exoplanet discovered around a
  Sun-like star (Mayor & Queloz 1995) — a ~0.5 M_J planet at
  0.05 AU with e ≈ 0.01 — the prototype hot Jupiter.
- **HD 209458 b**: the first transiting exoplanet — enabled
  atmospheric characterization via transmission spectroscopy;
  shows evidence for atmospheric escape and a temperature
  inversion (DIRECTLY OBSERVED; Charbonneau et al. 2000;
  see exoplanet_atmospheric_spectroscopy.md).
- **WASP-121 b**: an ultra-hot Jupiter (~2,500 K dayside) with
  evidence for atmospheric escape and a possible stratosphere —
  a laboratory for extreme atmospheric physics (DIRECTLY
  OBSERVED; see exoplanet_atmospheric_spectroscopy.md).
- **KELT-9 b**: the hottest known exoplanet (~4,000 K dayside)
  orbiting an A-type star — a test case for atmospheric escape
  and planet survival at extreme irradiation (DIRECTLY OBSERVED;
  see exoplanet_population_statistics.md).

### 22.5 Hot Jupiters as a Class — Frequency and Demographics

Hot Jupiters comprise ~1–2% of Sun-like stars — a minority
population (OBSERVATIONALLY INFERRED; see
exoplanet_population_statistics.md). Their orbital distribution
— concentrated at ~0.03–0.1 AU — and mass distribution —
peaking at ~1 M_J — are consistent with a formation pathway
that produces a characteristic outcome rather than a random
scattering process (MULTI-OBSERVATION SUPPORTED). Whether
hot Jupiters are the survivors of a larger population that
was disrupted or migrated inward remains debated (CONTESTED;
see exoplanet_formation_and_migration.md).

---

