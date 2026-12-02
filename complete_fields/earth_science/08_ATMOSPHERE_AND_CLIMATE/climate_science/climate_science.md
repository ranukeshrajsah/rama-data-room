---
title: Climate Science
corpus_id: earth_science
corpus_path: complete_fields/earth_science/08_ATMOSPHERE_AND_CLIMATE/climate_science/climate_science.md
document_type: document
last_reviewed: 2026-11-24
---
# Climate Science

```yaml
id: 08_ATMOSPHERE_AND_CLIMATE/climate_science/climate_science
title: Climate Science
department: 08_ATMOSPHERE_AND_CLIMATE
subject: climate_science
authoring_agent: AG-12
date: 2026-11-24
word_count: 5012
status: draft
units: SI (noted conversions where relevant)
```






## 1. Introduction

Climate science is the study of the long-term statistical behavior of the Earth system — its mean state, its variability, and its response to perturbations over decadal to millennial timescales. Where meteorology concerns itself with weather (the atmosphere's state at a given time and place), climate science asks: what is the distribution of weather over time, what governs its mean, and how will that mean and distribution change as the composition of the atmosphere and the configuration of the surface change?

The central tool of modern climate science is the coupled atmosphere–ocean–land–cryosphere model, constrained by observations and physical theory. This treatise covers the components of the climate system, Earth's energy balance, radiative transfer and the greenhouse effect, radiative forcing, feedbacks, climate sensitivity, the carbon cycle, ocean heat content and sea-level rise, modes of climate variability, climate extremes, climate models, projection scenarios, attribution science, tipping elements, and mitigation and adaptation, closing with an assessment of geoengineering.

## 2. The Climate System: Components and Interactions

Climate is determined by interactions among five major components, often called "spheres":

1. **Atmosphere:** the gaseous envelope (~1% of Earth's mass) — the fastest-responding component, with weather timescales of days to weeks.
2. **Ocean:** the dominant heat reservoir (~93% of Earth's heat storage, ~71% of surface area) — responds on timescales from months (mixed layer) to millennia (deep circulation).
3. **Cryosphere:** ice sheets, glaciers, sea ice, snow cover, and permafrost — high albedo, latent heat sinks for phase changes, and long response times.
4. **Land surface:** vegetation, soils, and the terrestrial carbon cycle — mediates surface energy fluxes and carbon exchange.
5. **Biosphere:** living organisms — influences albedo (vegetation), carbon fluxes, and aerosol production.

The **energy flows** connecting them include: shortwave solar radiation; longwave infrared radiation; sensible heat (dry convection); latent heat (evaporation/condensation, transpiration, sublimation); momentum fluxes (wind stress); and mass fluxes (water, carbon, aerosols). The **carbon cycle** couples atmosphere, ocean, and biosphere on timescales from seasons to millions of years.

The climate system is characterized by **feedbacks** (processes that amplify or damp the initial perturbation) and **variability** (natural modes of oscillation and random fluctuations). Its response to forcing involves fast components (atmosphere, land surface, mixed-layer ocean: months to years) and slow components (deep ocean, ice sheets, carbon cycle: centuries to millennia).

## 3. Earth's Energy Balance

### 3.1 Incoming solar radiation

Earth intercepts solar radiation over its cross-sectional area πR² (R ≈ 6371 km). The **solar constant** S₀ ≈ 1361 W m⁻² at the top of the atmosphere (TOA), varying by ±3.4% over the 11-year solar cycle (mostly in UV, absorbed mainly in the stratosphere). Averaged over the whole sphere, the incoming flux is S₀/4 ≈ 340 W m⁻².

### 3.2 Albedo and absorbed radiation

Not all incoming radiation is absorbed. The planetary **albedo** α ≈ 0.29 (range 0.28–0.31 depending on cloud cover and surface state) reflects ~29% of incoming shortwave. Absorbed flux ≈ 0.71 × 340 ≈ 241 W m⁻².

Albedo is distributed among:
- **Clouds:** ~40–50% of planetary albedo (high albedo, ~0.4–0.8 depending on thickness).
- **Ice and snow:** ~10–15% (albedo 0.8–0.9).
- **Aerosols and atmospheric Rayleigh scattering:** ~10% (Rayleigh scattering ∝ λ⁻⁴ makes the sky blue and adds ~4–8 W m⁻² to planetary albedo).
- **Surface:** ~5–10% (varies from 0.05 for ocean to 0.8 for snow/ice).

### 3.3 Outgoing longwave radiation

Earth emits as a graybody with effective temperature T_eff = 255 K (from Stefan–Boltzmann balance: σT⁴ = (1−α)S₀/4). The actual surface temperature is ~288 K because the atmosphere is partially opaque to infrared; the difference (33 K) is the greenhouse effect. The TOA energy budget:

- Incoming shortwave: +340 W m⁻² (S₀/4)
- Reflected shortwave: −100 W m⁻² (albedo)
- Absorbed shortwave: +240 W m⁻²
- Outgoing longwave: −240 W m⁻²
- **Net TOA imbalance:** ~+0.7–1.0 W m⁻² (Earth's current energy imbalance, measured by CERES and ocean heat content)

The surface energy budget partitions absorbed solar into: sensible heat (~20%), latent heat (~80%), and net longwave emission (~−40 W m⁻²). Roughly 50% of surface solar absorption is re-radiated as longwave, ~30% as latent heat, ~20% as sensible heat.

### 3.4 Latent heat transport

About half of poleward heat transport is latent — water evaporates in the tropics, is transported as vapor, and condenses at higher latitudes, releasing heat. The **latent heat flux** LᵥE (Lᵥ ≈ 2.5×10⁶ J kg⁻¹) dominates the surface energy budget over oceans and vegetated land.

## 4. Radiative Transfer and the Greenhouse Effect

### 4.1 Basic radiative transfer

Radiative transfer through the atmosphere is governed by the transfer equation along a path:

  dI_ν/ds = −κ_ν ρ I_ν + j_ν

where I_ν is intensity at wavenumber ν, κ_ν is the absorption coefficient, and j_ν is emission. For thermal infrared, the source function approaches the Planck function B_ν(T):

  B_ν(T) = (2hν³/c²) / (exp(hν/kT) − 1)

and the emitted flux from a blackbody is σT⁴ (Stefan–Boltzmann law, σ = 5.67×10⁻⁸ W m⁻² K⁻⁴).

### 4.2 Greenhouse gases

The atmosphere is largely transparent to shortwave solar (window ~0.3–1.0 μm) but absorbs strongly in infrared bands. Key absorbers:

- **H₂O vapor:** broad rotational-vibrational bands; strongest greenhouse gas; ~2–4% concentration; highly variable.
- **CO₂:** 15 μm bending mode (ν₂), asymmetric stretch (ν₃), symmetric stretch (ν₁); ~421 ppm.
- **CH₄:** ~7.7 μm and ~3.3 μm bands; ~1.9 ppm.
- **N₂O:** ~7.8 μm, ~4.5 μm bands; ~335 ppb.
- **O₃:** 9.6 μm band; stratospheric and tropospheric.
- **CFCs and HFCs:** strong IR absorption in atmospheric windows.

The **greenhouse effect** arises because these gases absorb outgoing longwave from the surface, warm the atmosphere, and re-emit both upward (to space) and downward (back to surface). The surface receives ~340 W m⁻² downwelling longwave, of which ~324 W m⁻² is atmospheric back-radiation — the direct warming mechanism.

### 4.3 Radiative forcing

**Radiative forcing (RF)** is the change in net TOA flux per unit change in a driver, evaluated at the tropopause after stratospheric adjustment:

  RF = ΔF = F_new − F_old   [W m⁻²]

For a well-mixed greenhouse gas, RF can be approximated by

  RF ≈ α ln(C/C₀)

where α is the forcing efficiency and C/C₀ is the concentration ratio. For CO₂, α ≈ 5.35 W m⁻² per ln(C/C₀); doubling CO₂ gives RF ≈ 3.7 W m⁻². For CH₄, RF ≈ 4×10⁻⁴ W m⁻² per ppb increase; N₂O ≈ 3×10⁻³ W m⁻² per ppb (per-ppb efficiencies from Myhre et al. 1998/IPCC; note CH₄ also has chemical feedbacks not captured here).

**Effective radiative forcing (ERF)** includes rapid adjustments (clouds, aerosols, lapse rate) and is the preferred metric for IPCC assessments. Current total anthropogenic ERF ≈ 2.7 W m⁻² (AR6), dominated by well-mixed GHGs (~3.8 W m⁻²) partially offset by aerosols (~−1.1 W m⁻²) and land-use albedo (~−0.15 W m⁻²).

### 4.4 Aerosol radiative effects

Aerosols affect radiation directly (scattering/absorption of shortwave, absorption of longwave) and indirectly (as cloud condensation nuclei modifying cloud albedo and lifetime — the **Twomey effect** and **Albrecht effect**). Sulfate aerosols cool; black carbon (soot) absorbs and warms; dust scatters and absorbs depending on mineralogy. The net aerosol forcing is negative but highly uncertain (−0.5 to −1.5 W m⁻²), making it the largest uncertainty in historical forcing.

### 4.5 Ozone forcing

Stratospheric ozone depletion reduces stratospheric absorption (cooling the stratosphere) and slightly increases UV reaching the surface (warming). Tropospheric ozone is a greenhouse gas and oxidant; its production from NOₓ and VOCs is a pollution-driven forcing.

## 5. Climate Feedbacks

Feedbacks amplify or damp the initial forcing response. The total feedback parameter λ determines climate sensitivity:

  ΔT = RF / λ

where λ = λ₀ + Σ λᵢ (Planck feedback λ₀ ≈ −3.2 W m⁻² K⁻¹ is the dominant negative feedback from increased OLR as temperature rises).

### 5.1 Water vapor feedback

The strongest positive feedback. Warmer air holds more moisture (~7% per °C per Clausius–Clapeyron); increased H₂O vapor amplifies warming by ~1.5–2×. The feedback is partially offset by the lapse-rate feedback (tropospheric warming reduces the vertical temperature gradient, decreasing OLR) — the combined water-vapor–lapse-rate feedback is net positive (~+1.5 W m⁻² K⁻¹).

### 5.2 Ice-albedo feedback

Melting snow and ice expose darker surfaces (ocean, vegetation, soil) with lower albedo, increasing absorbed solar and amplifying warming. Concentrated in polar regions and seasonal snow zones; contributes ~+0.3 W m⁻² K⁻¹ globally but is larger regionally.

### 5.3 Cloud feedback

The largest uncertainty. Low clouds (stratocumulus) tend to decrease with warming (positive feedback, ~+0.5 W m⁻² K⁻¹), while high clouds (cirrus) may increase (positive) or decrease (negative). Net cloud feedback is likely positive but uncertain (~+0.4 ± 0.4 W m⁻² K⁻¹). Cloud feedback is the primary reason ECS estimates span 2.5–4°C.

### 5.4 Other feedbacks

- **Lapse-rate feedback:** tropospheric warming reduces OLR → positive ~+0.5 W m⁻² K⁻¹.
- **Carbon-cycle feedback:** warming releases CO₂ from soils/ocean and reduces uptake → positive ~+0.1–0.4 W m⁻² K⁻¹.
- **Aerosol–cloud feedback:** complex, likely negative short-term, uncertain long-term.
- **Vegetation feedback:** changes in evapotranspiration and albedo.
- **Permafrost carbon feedback:** thawing releases CH₄ and CO₂ → potentially large positive feedback over centuries.

## 6. Climate Sensitivity

### 6.1 Definitions

- **Equilibrium Climate Sensitivity (ECS):** global mean surface temperature change at equilibrium (after all feedbacks and slow responses) per doubling of CO₂. Best estimate ~3°C (likely range 2.5–4°C, AR6).
- **Transient Climate Response (TCR):** warming at the time of CO₂ doubling in a 1% per year CO₂ increase experiment. Best estimate ~1.8°C (1.4–2.2°C).
- **Climate sensitivity parameter:** ΔT = ECS × ln(C/C₀)/ln 2.

### 6.2 Energy balance approach

ECS can be estimated from the energy balance: ECS = F₂ₓ / λ, where F₂ₓ ≈ 3.7 W m⁻² is the forcing for doubled CO₂ and λ is the total feedback parameter (~−1.2 W m⁻² K⁻¹ for ECS ~3°C).

### 6.3 Paleoclimate constraints

Past warm periods provide empirical constraints on ECS:
- **Last Glacial Maximum (LGM, ~21 ka):** CO₂ ~180 ppm, temperature ~−4 to −6°C globally; combined forcing ~−6 to −8 W m⁻² → ECS ~3°C.
- **Pliocene (~3 Ma):** CO₂ ~400 ppm, temperature ~+2–3°C → ECS ~3°C.
- **Mid-Pliocene Warm Period** and **Eocene** provide high-CO₂ analogs.

### 6.4 Model and observational constraints

CMIP6 models give ECS range 1.8–5.6°C (median ~3.2°C); emergent constraints from observed warming, ocean heat uptake, and volcanic eruptions narrow this. The discrepancy between model ECS (~3.3°C) and some observationally constrained estimates (~2.5°C) remains debated.

## 7. The Carbon Cycle and Atmospheric CO₂

### 7.1 Reservoirs and fluxes

Carbon reservoirs (GtC): atmosphere (~870 GtC as CO₂), ocean (~38,000 GtC dissolved inorganic carbon), land (~2,000 GtC vegetation + ~1,500 GtC soil), and geological (~10⁷–10⁸ GtC in sediments/fossil fuels).

Annual fluxes (GtC yr⁻¹):
- Atmosphere → ocean: ~90 (physical solubility pump + biological pump)
- Ocean → atmosphere: ~92
- Atmosphere → land: ~120 (GPP)
- Land → atmosphere: ~118 (respiration + disturbances)
- Fossil fuel + land-use emissions: ~10–11

The **airborne fraction** — the fraction of emitted CO₂ remaining in the atmosphere — has been ~44% over 1959–2020, remarkably stable despite rising emissions, implying roughly proportional increases in ocean and land uptake. However, the airborne fraction may be increasing as sinks saturate.

### 7.2 Ocean carbon pump

The **solubility pump** dissolves CO₂ in cold polar waters (higher solubility) and transports it to depth. The **biological pump** fixes carbon in surface phytoplankton, exports it as organic matter, and remineralizes it at depth. Together they sequester ~25% of anthropogenic emissions.

### 7.3 Land carbon cycle

Terrestrial ecosystems absorb ~30% of emissions via photosynthesis, but this sink is vulnerable to drought, fire, deforestation, and permafrost thaw. The Amazon may be approaching a tipping point where it shifts from sink to source.

### 7.4 CO₂ fertilization and saturation

CO₂ fertilization increases photosynthesis (~10–20% per doubling) but is offset by nutrient limitation (N, P), water stress, and acclimation. Models suggest terrestrial sink saturation this century.

## 8. Ocean Heat Content and Sea-Level Rise

### 8.1 Ocean heat content (OHC)

The ocean absorbs ~90% of excess heat from anthropogenic forcing. OHC in the upper 2000 m has increased by ~10²³ J since 1971 (~0.6 W m⁻² globally averaged, or ~10²² J per decade recently). Heat penetrates to ~2000 m on decadal timescales; the deep ocean (>2000 m) absorbs on centennial timescales. OHC is measured by Argo floats, expendable bathythermographs (XBTs), and satellite altimetry (thermosteric sea level).

### 8.2 Thermal expansion

Warming water expands: the **thermosteric** contribution to sea-level rise is ~40% of total. The expansion coefficient α ≈ 2×10⁻⁴ K⁻¹ at 20 °C, smaller at depth.

### 8.3 Ice-sheet and glacier melt

- **Greenland Ice Sheet:** losing ~270 Gt yr⁻¹ (2002–2021 average); surface melt and submarine melt at outlet glaciers.
- **Antarctic Ice Sheet:** losing ~150 Gt yr⁻¹; West Antarctica unstable (marine ice sheet instability), East Antarctica gaining slightly from increased snowfall.
- **Glaciers:** losing ~200 Gt yr⁻¹ globally.
- **Sea ice:** declining ~13% per decade in September Arctic extent; Antarctic sea ice more variable.

### 8.4 Total sea-level rise

Global mean sea level rose ~20 cm (1901–2018), ~3.7 mm yr⁻¹ recently. Projections for 2100 under SSP2-4.5: ~0.5 m; SSP5-8.5: ~0.8–1.0 m; low-confidence tails exceed 2 m if ice-sheet instabilities trigger.

### 8.5 Other contributions

Land-water storage changes, groundwater depletion (adds to sea level), and glacial isostatic adjustment (rebound after ice retreat) modify regional sea-level patterns.

## 9. Climate Variability

Natural variability operates on timescales from months to centuries and must be distinguished from forced trends.

### 9.1 ENSO (El Niño–Southern Oscillation)

The dominant interannual mode (2–7 year period). El Niño: weakened trade winds, warm SST anomalies in the eastern tropical Pacific, deep convection shifts eastward, global teleconnections (drought in Australia, floods in Peru, mild winters in North America). La Niña: opposite. ENSO modulates global mean temperature by ~±0.1°C and redistributes heat.

### 9.2 PDO (Pacific Decadal Oscillation)

A ~20–30 year Pacific-wide SST pattern modulating ENSO amplitude and North American climate. Warm phase: warm eastern Pacific, wet California; cool phase: opposite.

### 9.3 AMO (Atlantic Multidecadal Oscillation)

North Atlantic SST anomaly with ~60–80 year period, linked to AMOC strength. Warm AMO: more Atlantic hurricanes, wetter Sahel, altered European climate.

### 9.4 NAO (North Atlantic Oscillation)

The difference in sea-level pressure between the Icelandic Low and Azores High. Positive NAO: stronger westerlies, mild wet winters in Europe, cold dry Greenland. Negative NAO: blocking, cold European winters, more Greenland melt... actually negative NAO brings cold air to Europe and reduces Greenland melt.

### 9.5 IOD (Indian Ocean Dipole)

East-west SST gradient in the Indian Ocean; positive IOD (warm west, cool east) enhances Indian monsoon; negative suppresses it. Independent of ENSO but often co-occurs.

### 9.6 MJO (Madden–Julian Oscillation)

The dominant intraseasonal mode (30–90 day period), an eastward-propagating envelope of convection over the Indian Ocean and western Pacific. MJO modulates monsoon onset/breaks, tropical cyclogenesis, and US precipitation.

### 9.7 Other modes

- **Southern Annular Mode (SAM/AO):** pressure anomaly at 60°S; positive SAM: stronger westerlies, isolation of Antarctica.
- **Atlantic Meridional Overturning Circulation (AMOC):** northward heat transport; weakening observed (~15% since 1950); affects European climate, hurricane tracks, sea level (US east coast).
- **Pacific Decadal Oscillation, Interdecadal Pacific Oscillation:** Pacific decadal variability.
- **Quasi-Biennial Oscillation (QBO):** stratospheric wind reversal every ~28 months; affects tropical convection and polar vortex.
- **Interdecadal Pacific Oscillation (IPO):** Pacific basin-scale decadal mode.

## 10. Climate Extremes

Climate change is altering the frequency, intensity, and duration of extremes:

### 10.1 Heatwaves

Prolonged periods of anomalously high temperatures. Attribution studies show human influence has increased the probability and intensity of many heatwaves by orders of magnitude (e.g., the 2021 Pacific Northwest heatwave was ~150× more likely). Heatwave frequency has doubled in some regions since 1980.

### 10.2 Drought

Agricultural and meteorological drought. Climate change increases evaporative demand (~7% per °C), but precipitation changes are regionally variable. Mediterranean, southwestern US, and parts of Africa face increased drought risk; some regions (high latitudes) may see increased precipitation.

### 10.3 Floods and heavy precipitation

Atmospheric moisture capacity increases ~7% per °C (Clausius–Clapeyron). Extreme precipitation events are intensifying (~7–15% per °C in many regions). Flash floods from convective extremes are increasing; river floods depend on snowmelt timing and antecedent conditions.

### 10.4 Tropical cyclones

Hurricane intensity is increasing (~5% per decade for the strongest storms); rapid intensification is becoming more common. Frequency trends are uncertain; total ACE (accumulated cyclone energy) may increase. Sea-level rise amplifies storm surge damage.

### 10.5 Wildfires

Hotter, drier conditions extend fire seasons; fire weather indices have increased in many regions. Attribution to climate change is strong for recent mega-fires (e.g., Australia 2019–20, California 2020, 2021).

### 10.6 Compound extremes

Simultaneous or sequential extremes (heat-drought-flood, heat-storm) are more damaging than individual events. Climate change may increase compound event frequency through correlated drivers.

## 11. Climate Models

### 11.1 Model structure

Climate models discretize the Earth system into grid cells (horizontal ~50–100 km, vertical ~30–100 levels) and time steps (~minutes to hours). They solve:

- Primitive equations for atmosphere and ocean dynamics
- Radiative transfer (two-stream approximation)
- Cloud microphysics and convection parameterization
- Boundary-layer and surface schemes
- Carbon cycle (emissions, uptake, vegetation dynamics)
- Ice-sheet and glacier models (in Earth system models)

### 11.2 Model hierarchy

- **Energy balance models (EBMs):** 0-D or 1-D; fast; used for paleoclimate and simple projections.
- **Atmosphere-only models (AGCMs):** prescribed SSTs; used for attribution and process studies.
- **Coupled GCMs:** interactive atmosphere-ocean; core of CMIP.
- **Earth system models (ESMs):** include carbon cycle, chemistry, aerosols, dynamic vegetation, ice sheets.
- **Regional climate models (RCMs):** nested domains with higher resolution (~10–25 km); used for regional projections.
- **Convection-permitting models:** ~1–4 km resolution; explicitly resolve deep convection; used for extremes.

### 11.3 CMIP and model intercomparison

The **Coupled Model Intercomparison Project (CMIP)** coordinates global model experiments. CMIP6 (2015–2019) produced ~100 models from ~30 modeling centers, forming the basis of AR6 projections. Model evaluation uses historical simulations (1850–2014) compared to observations.

### 11.4 Model uncertainty

Sources: (1) scenario uncertainty (future emissions), (2) model structural uncertainty (different parameterizations), (3) internal variability (chaotic noise), (4) initial condition uncertainty. Multi-model ensembles quantify spread; emergent constraints reduce uncertainty.

## 12. Climate Projections and Scenarios

### 12.1 Scenario framework

The **Shared Socioeconomic Pathways (SSPs)** describe plausible futures of population, economic growth, energy use, land use, and policy. Combined with **Representative Concentration Pathways (RCPs)** for radiative forcing, the SSP-RCP matrix produces scenarios:

| Scenario | Radiative forcing 2100 | CO₂ concentration | Description |
|---|---|---|---|
| SSP1-1.9 | ~1.9 W m⁻² | ~420 ppm | Sustainability; strong mitigation |
| SSP1-2.6 | ~2.6 W m⁻² | ~450 ppm | Low emissions |
| SSP2-4.5 | ~4.5 W m⁻² | ~540 ppm | Middle of the road |
| SSP3-7.0 | ~7.0 W m⁻² | ~700 ppm | Regional rivalry |
| SSP5-8.5 | ~8.5 W m⁻² | ~936 ppm | Fossil-fueled development |

### 12.2 Projected changes

Under SSP2-4.5 (mid-range), by 2100:
- Global mean surface temperature: +1.8–2.6°C (likely range)
- Arctic amplification: 2–4× global mean
- Sea-level rise: 0.4–0.7 m
- Precipitation: wetter tropics/high latitudes, drier subtropics
- Extreme heat: ~5–10× more frequent
- Heavy precipitation: ~7% more intense per °C
- Ocean acidification: pH decline ~0.3 units

Under SSP5-8.5 (high emissions): +3.3–5.7°C, ~1 m sea-level rise, extreme events beyond historical experience.

### 12.3 Near-term vs. long-term

The next few decades are dominated by scenario uncertainty; the end of century is dominated by emissions choices. Even under strong mitigation, committed warming from past emissions (~1.5°C additional) is locked in.

### 12.4 Climate indices

Operational climate monitoring uses standardized indices:

- **Niño 3.4 index:** SST anomaly in the central equatorial Pacific (5°N–5°S, 170°W–120°W); ENSO threshold ±0.5°C.
- **Ocean heat content (OHC) indices:** 0–700 m and 0–2000 m integrals; the most robust metric of planetary energy imbalance.
- **Degree days:** heating/cooling degree days quantify energy demand; cooling degree days increasing ~2–3% per decade in midlatitudes.
- **Aridity index:** ratio of precipitation to potential evapotranspiration; declining in subtropics.
- **Standardized Precipitation Index (SPI)** and **Standardized Precipitation Evapotranspiration Index (SPEI):** drought metrics at 3, 6, 12, 24-month timescales.
- **Arctic sea ice extent** (September minimum), **Greenland melt extent**, and **glacier mass balance** as cryospheric indicators.

### 12.5 Decadal prediction

Near-term (1–10 year) climate prediction is an emerging capability combining initialized ocean-atmosphere states with emission scenarios. Skill is highest for regional temperatures and ENSO, lower for precipitation. Decadal predictions are used for infrastructure planning, water management, and disaster preparedness.

## 13. Attribution Science

Attribution science determines whether observed changes are consistent with natural variability alone or require anthropogenic forcing:

- **Detection:** is the observed change statistically distinguishable from natural variability?
- **Attribution:** what combination of forcings best explains the change?

Methods: (1) fingerprinting — spatial/temporal patterns unique to each forcing; (2) multi-model detection and attribution (M&D); (3) Bayesian optimal fingerprinting; (4) storyline approaches for extremes; (5) single-event attribution (e.g., "the 2021 heatwave was made X times more likely").

Key findings (AR6): it is unequivocal that human influence has warmed the atmosphere, ocean, and land; human influence is the dominant driver of observed warming since 1950; individual extreme events show varying attribution (some made much more likely, some not). Natural forcings (solar, volcanic) explain <10% of observed warming.

## 14. Tipping Elements and Irreversible Changes

Tipping elements are large-scale Earth system components that can cross thresholds into qualitatively different states. Candidate tipping elements include:

### 14.1 Ice sheets

- **West Antarctic Ice Sheet (WAIS):** marine ice sheet instability; retreat of Pine Island/Thwaites glaciers could commit 3+ m sea-level rise over centuries.
- **Greenland Ice Sheet:** surface melt and outlet glacier retreat; committed loss if warming exceeds ~1.5–2°C sustained.
- **East Antarctic Ice Sheet:** currently stable but vulnerable to marine ice cliff instability.

### 14.2 Ocean circulation

- **AMOC:** northward heat transport; weakening observed; collapse would cause European cooling, shifted rainfall patterns, sea-level rise on US east coast. Threshold uncertain (~1–3°C warming).
- **Southern Ocean overturning:** affects global heat uptake and CO₂ sequestration.

### 14.3 Permafrost carbon

Thawing permafrost (~1,500 GtC) could release CO₂ and CH₄, amplifying warming. Arctic amplification (2–4× global mean) accelerates thaw.

### 14.4 Amazon rainforest

Deforestation + climate change could push the Amazon past a tipping point where it shifts from rainforest to savanna, releasing ~100 GtC and altering regional climate. Drought and fire are the proximate triggers.

### 14.5 Coral reefs

Mass bleaching from marine heatwaves; ~70–90% loss projected at 1.5–2°C warming. Reefs are among the most vulnerable ecosystems.

### 14.6 Other tipping elements

- **Arctic sea ice loss:** summer ice-free Arctic projected by mid-century under high emissions.
- **Atlantic meridional overturning:** see above.
- **Boreal forest dieback:** insect outbreaks and fire.
- **West African monsoon:** rainfall shifts.
- **Jet stream blocking:** persistent extreme weather patterns.

## 15. Mitigation and Adaptation

### 15.1 Mitigation

Reducing greenhouse gas emissions and enhancing sinks:

- **Energy transition:** renewables, electrification, efficiency, nuclear, carbon capture and storage (CCS).
- **Carbon pricing:** carbon tax or cap-and-trade; internalizes externality.
- **Methane reduction:** short-lived but potent; livestock, rice, waste, fossil fuel leaks.
- **Land use:** reforestation, avoided deforestation, soil carbon, blue carbon (mangroves, seagrass).
- **Negative emissions:** direct air capture (DAC), bioenergy with CCS (BECCS), enhanced weathering, ocean alkalinity enhancement.

The remaining carbon budget for 1.5°C (~500 GtCO₂ from 2020) is ~10–15 years at current emission rates — the window for 1.5°C is nearly closed.

### 15.2 Adaptation

Reducing vulnerability to climate impacts:

- **Infrastructure:** sea walls, resilient buildings, early warning systems.
- **Agriculture:** drought-resistant crops, irrigation, crop diversification.
- **Water:** desalination, water reuse, groundwater management.
- **Health:** heat action plans, vector-borne disease surveillance.
- **Ecosystems:** protected areas, corridors, assisted migration.
- **Finance:** climate risk insurance, loss and damage funds.

Adaptation limits exist: some impacts (e.g., sea-level rise exceeding coastal defenses, heat stress beyond human tolerance) cannot be adapted to.

### 15.3 Loss and damage

Compensation for unavoidable impacts on vulnerable countries — a contentious but increasingly central issue in climate negotiations.

## 16. Geoengineering Assessment

Geoengineering (climate intervention) aims to counteract warming by either reducing incoming solar radiation or removing CO₂:

### 16.1 Solar radiation management (SRM)

- **Stratospheric aerosol injection (SAI):** injecting SO₂ or other aerosols into the stratosphere to mimic volcanic cooling. Feasible technically but: (1) does not address ocean acidification or CO₂ accumulation; (2) termination shock if stopped abruptly; (3) regional climate impacts uncertain; (4) governance challenges; (5) moral hazard risk. The 1991 Pinatubo eruption cooled ~0.5°C for 1–2 years.
- **Marine cloud brightening:** seeding marine stratocumulus to increase albedo. Highly uncertain efficacy and side effects.
- **Space-based reflectors:** orbital mirrors/sunshades — technically immature.

### 16.2 Carbon dioxide removal (CDR)

- **Direct air capture:** chemically scrubbing CO₂ from air; expensive (~$100–600/tCO₂) but scalable in principle.
- **Enhanced weathering:** spreading silicate rocks to accelerate natural CO₂ uptake; slow (decades to centuries), uncertain.
- **Ocean alkalinity enhancement:** adding minerals to surface ocean to increase CO₂ uptake; risks to marine ecosystems.
- **Bioenergy with CCS (BECCS):** growing biomass, burning for energy, capturing CO₂; land-use competition and water demands.
- **Afforestation/reforestation:** proven but limited by land availability and permanence.

### 16.3 Assessment

CDR is safer and more permanent than SRM but is expensive and slow. SRM is cheap and fast but risky and does not address root causes. Most assessments conclude: mitigation (emission reduction) is the primary solution; geoengineering is a supplement, not a substitute, and carries profound governance and ethical challenges.

## 17. Observational Records and Reanalysis

### 17.1 Instrumental record

The instrumental climate record begins with surface thermometer and barometer networks (mid-18th century, Hadley Centre begins 1850) and expands with:

- **Surface networks:** ~10,000 stations reporting temperature, precipitation, pressure, humidity.
- **Radiosondes:** ~800–900 launches per day globally since ~1958; provide vertical profiles to ~30 km.
- **Ships and buoys:** SST (sea surface temperature), air–sea fluxes; the ICOADS dataset integrates ship reports since 1662.
- **Satellites:** since 1979, provide global coverage of radiation, clouds, precipitation, sea level, and atmospheric composition. Key missions: ERBE/CERES (Earth radiation budget), TRMM/GPM (precipitation), AVHRR/MODIS (clouds, land), GRACE (mass change), Jason/Sentinel (altimetry), AIRS/IASI/CrIS (temperature/humidity profiles), OCO-2/3 (CO₂ columns).

### 17.2 Reanalysis datasets

Reanalysis combines observations with a forecast model to produce a physically consistent, gap-free estimate of the atmospheric state. Major products:

- **ERA5** (ECMWF): 1950–present, ~31 km horizontal, hourly, 137 vertical levels — the current standard for climate applications.
- **MERRA-2** (NASA GMAO): 1980–present.
- **JRA-55** (JMA): 1958–present.
- **NCEP/NCAR Reanalysis**: 1948–present, coarser resolution.

Reanalysis is not a direct observation but a model-data fusion; biases in data-sparse regions (pre-satellite era, Southern Ocean, upper troposphere) must be accounted for.

### 17.3 Paleoclimate records

Pre-instrumental climate is reconstructed from proxy archives (ice cores, tree rings, speleothems, marine sediments, corals, lake sediments, pollen) — treated in detail in the companion paleoclimate treatise. Key products: temperature reconstructions (HadCRUT, Berkeley Earth, NOAA), CO₂ reconstructions (Law Dome, ice cores), sea-level reconstructions (tide gauges + satellite altimetry since 1993).

### 17.4 Data homogeneity and bias correction

Raw observations contain inhomogeneities (station moves, instrument changes, urbanization, time-of-observation changes). Homogenization algorithms (e.g., Pairwise Homogenization Algorithm, SNHT) detect and remove artificial breaks; satellite records require inter-calibration across instrument generations. The instrumental temperature record has been extensively validated against independent estimates (marine, satellite, reanalysis) and shows ~1.1–1.3°C warming since pre-industrial.

## 18. Climate and Society

### 18.1 Impacts

Climate change affects food security, water resources, health, infrastructure, ecosystems, and economic activity. The IPCC AR6 WGII reports "widespread and pervasive" impacts already observed, with risks escalating non-linearly with warming.

### 18.2 Vulnerability and equity

Vulnerability is highest in low-income countries, small island states, and communities dependent on climate-sensitive livelihoods. Climate change is a risk multiplier for existing inequalities; adaptation finance remains far below needs (~$100 billion/year pledged vs. estimated $300–500 billion needed by 2030).

### 18.3 Tipping points in human systems

Social tipping points — rapid shifts in behavior, technology adoption, or policy — may accelerate mitigation. Conversely, climate impacts can trigger conflict, migration, and institutional stress, creating feedbacks between climate and society.

## Open Questions

1. **ECS uncertainty:** Can emergent constraints and paleoclimate data narrow ECS below ±0.5°C? Why do some observationally constrained estimates fall below model medians?
2. **Cloud feedbacks:** What is the sign and magnitude of net cloud feedback? Can high-resolution models and satellite observations resolve the competition between low-cloud decrease and high-cloud increase?
3. **Ice-sheet instability:** How close are WAIS and Greenland to marine ice cliff instability thresholds? What is the committed sea-level rise if warming is limited to 1.5°C?
4. **AMOC stability:** Is the observed weakening due to natural variability or anthropogenic forcing? What is the collapse threshold and timescale?
5. **Tipping cascades:** Can tipping elements interact to produce cascades (e.g., permafrost → AMOC → Amazon)? What is the probability of crossing multiple thresholds?
6. **Carbon cycle feedbacks:** Will the land and ocean sinks saturate this century? How will permafrost thaw and Amazon dieback affect the airborne fraction?
7. **Compound extremes:** How will climate change alter the frequency and severity of compound events (heat-drought, flood-storm, heat-wave + wildfire)?
8. **Geoengineering governance:** Who decides whether and how to deploy SRM? What are the transboundary impacts and liability frameworks?
9. **Loss and damage:** How should climate finance be structured to compensate vulnerable nations for unavoidable impacts?
10. **Carbon removal scalability:** Can DAC, BECCS, and enhanced weathering scale to GtCO₂ yr⁻¹ within decades without unacceptable side effects?

## Further Reading

- IPCC AR6 WGI (2021). *Climate Change 2021: The Physical Science Basis*. Cambridge University Press.
- IPCC AR6 WGII (2022). *Climate Change 2022: Impacts, Adaptation and Vulnerability*. Cambridge University Press.
- IPCC AR6 WGIII (2022). *Climate Change 2022: Mitigation of Climate Change*. Cambridge University Press.
- Kasting, J. F., & Catling, D. C. (2018). *Atmospheric Evolution on Inhabited and Lifeless Worlds*. Cambridge University Press.
- Pierrehumbert, R. T. (2010). *Principles of Planetary Climate*. Cambridge University Press.
- Wallace, J. M., & Hobbs, P. V. (2006). *Atmospheric Science: An Introductory Survey* (2nd ed.). Academic Press.
- Hartmann, D. L. (2016). *Global Physical Climatology* (2nd ed.). Elsevier.
- Solomon, S., et al. (2007). *IPCC AR4 WG1: The Physical Science Basis*. Cambridge University Press.
- Knutti, R., & Sedláček, J. (2013). "Robustness and uncertainties in the new CMIP5 climate model projections." *Nature Climate Change* 3, 369–373.
- Sherwood, S. C., et al. (2020). "An assessment of Earth's climate sensitivity from energy balance estimates." *Reviews of Geophysics* 58, e2019RG000678.
